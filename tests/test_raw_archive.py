"""Offline tests for the private Raw contract. No Cloudflare credentials needed."""
import hashlib
import importlib.util
import io
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
URL = "https://example.com/article"
NAME = "20261119-example.md"
STAMP = "2026-12-02T10:00:00+08:00"
RAW = f"---\ntype: raw\nsource: {URL}\n---\n\n完整原文\n".encode()


@pytest.fixture
def archive_module(monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / "tools"))
    import raw_archive
    return raw_archive


@pytest.fixture
def setup_source(tmp_path, archive_module):
    root = tmp_path / "repo"
    (root / "raw").mkdir(parents=True)
    summary = root / "wiki" / "sources" / NAME
    summary.parent.mkdir(parents=True)
    summary.write_text(
        f"---\ntype: source-summary\ncanonical_url: {URL}\nraw_state: full\nraw_storage: r2\n---\n\nStudy.\n",
        encoding="utf-8",
    )
    source = tmp_path / "private.md"
    source.write_bytes(RAW)
    return root, source, summary


class ExistingObject(Exception):
    response = {"ResponseMetadata": {"HTTPStatusCode": 412}}


class MemoryS3:
    def __init__(self):
        self.objects = {}
        self.puts = 0
        self.gets = 0

    def put_object(self, *, Bucket, Key, Body, ContentType, IfNoneMatch):
        assert Bucket == "llm-wiki-raw"
        assert ContentType == "text/markdown; charset=utf-8"
        assert IfNoneMatch == "*"
        self.puts += 1
        if Key in self.objects:
            raise ExistingObject()
        self.objects[Key] = Body

    def get_object(self, *, Bucket, Key):
        assert Bucket == "llm-wiki-raw"
        self.gets += 1
        return {"Body": io.BytesIO(self.objects[Key])}


def test_archive_roundtrip_idempotency_and_offline_reconcile(archive_module, setup_source):
    module = archive_module
    root, source, _ = setup_source
    client = MemoryS3()
    entry = module.archive(client, root, source, NAME, URL)
    digest = hashlib.sha256(RAW).hexdigest()
    assert entry["raw_object_key"] == f"raw/2026/11/20261119-example/{digest}.md"
    assert entry["object_sha256"] == digest
    assert entry["body_sha256"] == hashlib.sha256("完整原文\n".encode()).hexdigest()
    assert entry["object_size"] == len(RAW)
    assert module.verified_bytes(client, entry) == RAW
    assert not list((root / "raw").iterdir())
    assert module.archive(client, root, source, NAME, URL) == entry
    assert client.puts == 2 and len(client.objects) == 1
    state, anomalies, candidates = module.registry.reconcile_registry(root)
    assert state["items"][NAME] == entry
    assert not anomalies and not candidates
    assert module.registry.bootstrap_registry(root)["items"][NAME] == entry


def test_corruption_and_missing_object_never_mark_compiled(archive_module, setup_source):
    module = archive_module
    root, source, _ = setup_source
    entry = module.registry.r2_compiled_entry(NAME, RAW, URL, STAMP)
    client = MemoryS3()
    client.objects[entry["raw_object_key"]] = RAW[:-1] + b"x"
    with pytest.raises(ValueError, match="SHA-256"):
        module.archive(client, root, source, NAME, URL)
    assert not module.registry.registry_path(root).exists()
    client.objects.clear()
    with pytest.raises(KeyError):
        module.verified_bytes(client, entry)


def test_private_input_and_conflicting_summary_fail_before_upload(archive_module, setup_source):
    module = archive_module
    root, source, summary = setup_source
    client = MemoryS3()
    local = root / "raw" / NAME
    local.write_bytes(RAW)
    with pytest.raises(ValueError, match="outside the checkout"):
        module.archive(client, root, local, NAME, URL)
    with pytest.raises(ValueError, match="public raw"):
        module.archive(client, root, source, NAME, URL)
    local.unlink()
    summary.write_text(summary.read_text().replace("raw_storage: r2", "raw_storage: git"))
    with pytest.raises(ValueError, match="metadata mismatch"):
        module.archive(client, root, source, NAME, URL)
    assert client.puts == 0


def test_index_recovery_version_conflict_and_legacy_guards(archive_module, setup_source):
    module = archive_module
    root, source, _ = setup_source
    client = MemoryS3()
    state = module.registry.empty_registry(STAMP)
    state["items"][NAME] = {
        "raw_file": NAME, "status": "compiled", "raw_state": "index",
        "body_sha256": "0" * 64, "canonical_url": URL,
        "summary_path": f"wiki/sources/{NAME}", "indexed_at": STAMP, "updated_at": STAMP,
    }
    module.registry.save_registry(root, state)
    entry = module.archive(client, root, source, NAME, URL)
    assert entry["raw_state"] == "full"
    assert entry["body_sha256"] != "0" * 64
    state = module.registry.load_registry(root)
    with pytest.raises(ValueError):
        module.registry.ensure_entry(state, NAME, entry["body_sha256"], STAMP)
    with pytest.raises(ValueError):
        module.registry.mark_compiled(state, NAME, entry["summary_path"], entry["body_sha256"], STAMP)
    with pytest.raises(ValueError):
        module.registry.set_raw_state(state, NAME, "index", now=STAMP)
    source.write_bytes(RAW + b"new version\n")
    with pytest.raises(ValueError, match="version differs"):
        module.archive(client, root, source, NAME, URL)
    assert client.puts == 1


@pytest.mark.parametrize("field,value", [
    ("object_sha256", "x" * 64), ("body_sha256", None),
    ("raw_object_key", "elsewhere"), ("object_size", True),
    ("raw_state", "index"), ("archived_at", "2026-12-02"),
    ("summary_path", "wiki/sources/other.md"),
])
def test_bad_r2_metadata_is_blocking(archive_module, field, value):
    module = archive_module
    entry = module.registry.r2_compiled_entry(NAME, RAW, URL, STAMP)
    entry[field] = value
    with pytest.raises(ValueError):
        module.registry.validate_r2_entry(NAME, entry)


def test_r2_lint_counts_and_conflicts(archive_module, setup_source, monkeypatch):
    root, source, summary = setup_source
    archive_module.archive(MemoryS3(), root, source, NAME, URL)
    spec = importlib.util.spec_from_file_location("r2_wiki_lint", ROOT / "tools" / "wiki-lint.py")
    lint = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, lint)
    spec.loader.exec_module(lint)
    monkeypatch.setattr(lint, "ROOT", root)
    monkeypatch.setattr(lint, "RAW", root / "raw")
    monkeypatch.setattr(lint, "WIKI", root / "wiki")
    monkeypatch.setattr(lint, "COUNT_LABELS", {"Raw 文章": ("raw", root / "raw")})
    assert lint.actual_counts()["raw"] == 1
    issues, compiled, pending, skipped, candidates = lint.check_registry_consistency()
    assert not issues and compiled == [summary]
    assert not pending and not skipped and not candidates
    (root / "raw" / NAME).write_bytes(RAW)
    assert any(i.blocking for i in lint.check_registry_consistency()[0])
    (root / "raw" / NAME).unlink()
    summary.unlink()
    assert any(i.blocking for i in lint.check_registry_consistency()[0])


def test_fetch_never_writes_into_repo_or_overwrites(archive_module, setup_source, monkeypatch, tmp_path):
    module = archive_module
    root, source, _ = setup_source
    client = MemoryS3()
    module.archive(client, root, source, NAME, URL)
    monkeypatch.setattr(module, "client_from_env", lambda: client)
    args = ["--root", str(root), "fetch", NAME]
    assert module.main(args + [str(root / "raw" / NAME)]) == 1
    assert module.main(args + [str(source)]) == 1
    target = tmp_path / "retrieved.md"
    assert module.main(args + [str(target)]) == 0
    assert target.read_bytes() == RAW
    assert module.main(args + [str(target)]) == 1


@pytest.mark.parametrize("state", ["full", "index"])
def test_non_url_capture_roundtrip(archive_module, setup_source, state, monkeypatch):
    module = archive_module
    root, source, summary = setup_source
    body = "Historical captured text.\n"
    digest = hashlib.sha256(body.encode()).hexdigest()
    identity = module.registry.capture_identity(digest)
    source.write_text(
        f"---\ntype: raw\nsource: user-supplied document\nsource_identity: {identity}\n"
        f"capture_scope: retained text, not inferred external source\n---\n\n{body}",
        encoding="utf-8",
    )
    index = (
        f"original_raw_file: {NAME}\noriginal_body_sha256: {digest}\nindexed_at: \"{STAMP}\"\n"
        if state == "index" else ""
    )
    summary.write_text(
        f"---\ntype: source-summary\nsource_identity: {identity}\nraw_state: {state}\n"
        f"raw_storage: r2\n{index}---\n\nStudy.\n", encoding="utf-8",
    )
    client = MemoryS3()
    entry = module.archive(client, root, source, NAME, None, source_identity=identity, state=state)
    assert entry["source_identity"] == identity and "canonical_url" not in entry
    assert entry["raw_state"] == state and module.verified_bytes(client, entry) == source.read_bytes()
    assert module.archive(client, root, source, NAME, None, source_identity=identity, state=state) == entry
    assert len(client.objects) == 1
    registry, anomalies, candidates = module.registry.reconcile_registry(root)
    assert registry["items"][NAME] == entry and not anomalies and not candidates
    assert module.registry.bootstrap_registry(root)["items"][NAME] == entry
    spec = importlib.util.spec_from_file_location("capture_wiki_lint", ROOT / "tools" / "wiki-lint.py")
    lint = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, lint)
    spec.loader.exec_module(lint)
    monkeypatch.setattr(lint, "ROOT", root)
    monkeypatch.setattr(lint, "RAW", root / "raw")
    monkeypatch.setattr(lint, "WIKI", root / "wiki")
    monkeypatch.setattr(lint, "COUNT_LABELS", {"Raw 文章": ("raw", root / "raw")})
    assert lint.actual_counts()["raw"] == (1 if state == "full" else 0)
    issues, compiled, pending, skipped, candidates = lint.check_registry_consistency()
    assert not issues and compiled == ([summary] if state == "full" else [])
    assert not pending and not skipped and not candidates
    summary.write_text(summary.read_text().replace(identity, "capture:sha256:" + "0" * 64))
    assert module.registry.reconcile_registry(root)[1]
    bad = dict(entry, source_identity="capture:sha256:" + "0" * 64)
    with pytest.raises(ValueError):
        module.registry.validate_r2_entry(NAME, bad)


def test_capture_rejects_missing_scope_or_ambiguous_identity(archive_module):
    r = archive_module.registry
    body = "Capture.\n"
    identity = r.capture_identity(hashlib.sha256(body.encode()).hexdigest())
    raw = f"---\ntype: raw\nsource: local notes\nsource_identity: {identity}\n---\n\n{body}".encode()
    with pytest.raises(ValueError):
        r.r2_compiled_entry(NAME, raw, None, STAMP, source_identity=identity)
    with pytest.raises(ValueError):
        r.r2_compiled_entry(NAME, RAW, URL, STAMP, source_identity=identity)
    with pytest.raises(ValueError):
        r.r2_compiled_entry(NAME, RAW, URL, STAMP, state="index")


def test_web_index_capture_roundtrip(archive_module, setup_source):
    module = archive_module
    root, source, summary = setup_source
    source.write_bytes(RAW.replace(b"type: raw\n", b"type: raw\ncapture_scope: historical excerpt\n"))
    digest = hashlib.sha256("完整原文\n".encode()).hexdigest()
    summary.write_text(
        f"---\ntype: source-summary\ncanonical_url: {URL}\nraw_state: index\nraw_storage: r2\n"
        f"original_raw_file: {NAME}\noriginal_body_sha256: {digest}\nindexed_at: \"{STAMP}\"\n---\n\nStudy.\n",
        encoding="utf-8",
    )
    client = MemoryS3()
    entry = module.archive(client, root, source, NAME, URL, state="index")
    assert entry["raw_state"] == "index" and entry["indexed_at"] == STAMP
    assert module.verified_bytes(client, entry) == source.read_bytes()
    assert module.archive(client, root, source, NAME, URL, state="index") == entry
