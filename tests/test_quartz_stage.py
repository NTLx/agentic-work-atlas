"""Publication allowlist regression tests."""
import importlib.util
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "tools" / "quartz-stage.py"
spec = importlib.util.spec_from_file_location("quartz_stage", MODULE)
stage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stage)


def test_public_pages():
    for name in (
        "index.md",
        "wiki/entities/Foo.md",
        "wiki/topics/Bar.md",
        "wiki/comparisons/C.md",
        "wiki/sources/S.md",
        "wiki/outputs/O.md",
        "wiki/research/2026--report.md",
    ):
        assert stage.allowed(Path(name)), name


def test_private_and_runtime_paths_denied():
    for name in (
        "README.md",
        "raw/secret.md",
        "schema/knowledge.md",
        "docs/tooling.md",
        "state/registry.md",
        "tools/test.md",
        "wiki/lint-report.md",
        "wiki/research/research-logs/secret.md",
        "wiki/entities/lint-report.md",
        "wiki/entities/.hidden.md",
        "wiki/entities/nested/.draft.md",
        "wiki/entities/asset.pdf",
        ".agents/skills/sample.md",
        "wiki/other/unknown.md",
    ):
        assert not stage.allowed(Path(name)), name


def test_excluded_research_links_become_plain_text_in_public_stage():
    source = (
        "See [[2026-08-23]] and [[research-logs/2026-08-24#Review|review log]].\n"
        "Keep [[Public-Topic]] linked.\n"
        "`[[2026-08-23]]` remains code.\n"
        "`raw/source.md`; see [[2026-09-05]] for the internal log.\n"
        "```markdown\n[[2026-08-23]]\n```\n"
    )

    result = stage.rewrite_excluded_research_links(
        source, {"2026-08-23", "2026-08-24", "2026-09-05"}
    )

    assert result == (
        "See 2026-08-23 and review log.\n"
        "Keep [[Public-Topic]] linked.\n"
        "`[[2026-08-23]]` remains code.\n"
        "`raw/source.md`; see 2026-09-05 for the internal log.\n"
        "```markdown\n[[2026-08-23]]\n```\n"
    )
