import importlib.util
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]


def load_wiki_lint():
    spec = importlib.util.spec_from_file_location("wiki_lint", ROOT / "tools" / "wiki-lint.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def write_note(path: Path, frontmatter: str, body: str = "") -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{frontmatter}---\n\n{body}", encoding="utf-8")
    return path


def write_registry(root: Path, payload: dict) -> None:
    path = root / "state" / "raw-registry.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def body_sha256(body: str) -> str:
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def test_tag_quality_reports_non_blocking_tag_hygiene_issues(tmp_path):
    wiki_lint = load_wiki_lint()
    path = write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        """title: Example
tags:
  - ai-agent
  - AI-Agent
  - AI Agent
  - workflow
  - tooling
  - agentic_engineering
  - misc
""",
    )

    issues = wiki_lint.check_tag_quality([path])

    assert issues
    assert {issue.category for issue in issues} == {"tag"}
    assert all(not issue.blocking for issue in issues)
    assert any("超过 5 个" in issue.message for issue in issues)
    assert any("非 kebab-case" in issue.message for issue in issues)
    assert not any("'AI-Agent'" in issue.message for issue in issues)


def test_singleton_tags_are_non_blocking_hygiene_signals(tmp_path):
    wiki_lint = load_wiki_lint()
    first = write_note(
        tmp_path / "wiki" / "entities" / "First.md",
        """title: First
tags:
  - stable-tag
  - one-off-tag
""",
    )
    second = write_note(
        tmp_path / "wiki" / "entities" / "Second.md",
        """title: Second
tags:
  - stable-tag
""",
    )

    issues = wiki_lint.check_singleton_tags([first, second])

    assert len(issues) == 1
    assert issues[0].category == "tag"
    assert not issues[0].blocking
    assert "one-off-tag" in issues[0].message


def test_repeated_tag_on_one_page_still_counts_as_one_singleton_owner(tmp_path):
    wiki_lint = load_wiki_lint()
    first = write_note(
        tmp_path / "wiki" / "entities" / "First.md",
        "title: First\ntags:\n  - unique-tag\n  - unique-tag\n",
    )
    second = write_note(
        tmp_path / "wiki" / "entities" / "Second.md",
        "title: Second\ntags:\n  - stable-tag\n",
    )

    issues = wiki_lint.check_singleton_tags([first, second])

    unique_tag_issues = [issue for issue in issues if "unique-tag" in issue.message]
    assert len(unique_tag_issues) == 1


def test_duplicate_tag_on_multiple_pages_is_not_a_singleton(tmp_path):
    wiki_lint = load_wiki_lint()
    first = write_note(
        tmp_path / "wiki" / "entities" / "First.md",
        "title: First\ntags:\n  - shared-tag\n  - shared-tag\n",
    )
    second = write_note(
        tmp_path / "wiki" / "entities" / "Second.md",
        "title: Second\ntags:\n  - shared-tag\n",
    )

    assert not wiki_lint.check_singleton_tags([first, second])


def test_visibility_tags_are_excluded_from_singleton_tag_diagnostics(tmp_path):
    wiki_lint = load_wiki_lint()
    pages = [
        write_note(
            tmp_path / "wiki" / "entities" / f"{name}.md",
            f"title: {name}\ntags:\n  - visibility/{visibility}\n",
        )
        for name, visibility in (("Public", "public"), ("Private", "private"))
    ]

    assert not wiki_lint.check_singleton_tags(pages)


def test_duplicate_tags_are_warned_but_unique_tags_drive_the_five_tag_limit(tmp_path):
    wiki_lint = load_wiki_lint()
    path = write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        """title: Example
tags:
  - ai-agent
  - ai-agent
  - workflow
  - tooling
  - visibility/public
""",
    )

    issues = wiki_lint.check_tag_quality([path])

    assert any("重复 tag 声明" in issue.message and "ai-agent" in issue.message for issue in issues)
    assert not any("超过 5 个" in issue.message for issue in issues)
    assert not any("visibility/public" in issue.message and "非 kebab-case" in issue.message for issue in issues)


def test_six_unique_tags_still_exceed_the_tag_limit(tmp_path):
    wiki_lint = load_wiki_lint()
    path = write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        "title: Example\ntags: [one, two, three, four, five, six]\n",
    )

    issues = wiki_lint.check_tag_quality([path])

    assert any("超过 5 个" in issue.message and "6 个唯一标签" in issue.message for issue in issues)


def test_evidence_schema_blocks_invalid_values(tmp_path):
    wiki_lint = load_wiki_lint()
    path = write_note(
        tmp_path / "wiki" / "topics" / "Example.md",
        """title: Example
evidence_level: certain
claim_type: guessed
tags:
  - ai-agent
""",
    )

    issues = wiki_lint.check_evidence_schema([path])

    assert len(issues) == 2
    assert all(issue.category == "evidence" for issue in issues)
    assert all(issue.blocking for issue in issues)


def test_low_evidence_pages_are_non_blocking_review_signals(tmp_path):
    wiki_lint = load_wiki_lint()
    path = write_note(
        tmp_path / "wiki" / "entities" / "Weak.md",
        """title: Weak
evidence_level: low
claim_type: synthesized
""",
    )

    issues = wiki_lint.check_low_evidence_pages([path])

    assert len(issues) == 1
    assert issues[0].category == "low-evidence"
    assert not issues[0].blocking
    assert "Weak" in issues[0].message
    assert "只能作为补 source 或探索线索" not in issues[0].message
    assert "区分原始事实、综合判断与推断" in issues[0].message


@pytest.mark.parametrize("evidence_level", ["medium", "high"])
def test_medium_and_high_evidence_pages_have_no_low_evidence_warning(tmp_path, evidence_level):
    wiki_lint = load_wiki_lint()
    path = write_note(
        tmp_path / "wiki" / "entities" / "Supported.md",
        f"title: Supported\nevidence_level: {evidence_level}\n",
    )

    assert not wiki_lint.check_low_evidence_pages([path])


def test_inbound_wikilink_counts_exclude_self_links_and_deduplicate_per_source(tmp_path):
    wiki_lint = load_wiki_lint()
    first = write_note(
        tmp_path / "wiki" / "entities" / "A.md",
        "title: A\n",
        "[[A]] [[B]] [[B#Section]] [[B|Display Name]]",
    )
    second = write_note(tmp_path / "wiki" / "entities" / "B.md", "title: B\n", "")

    counts = wiki_lint.inbound_wikilink_counts([first, second])

    assert counts.get(first.resolve(), 0) == 0
    assert counts[second.resolve()] == 1


def test_inbound_wikilink_counts_distinguish_same_stem_targets_by_path(tmp_path):
    wiki_lint = load_wiki_lint()
    entity_target = write_note(tmp_path / "wiki" / "entities" / "Target.md", "title: Entity Target\n")
    topic_target = write_note(tmp_path / "wiki" / "topics" / "Target.md", "title: Topic Target\n")
    source = write_note(
        tmp_path / "wiki" / "topics" / "Source.md",
        "title: Source\n",
        "[[Target]] [[wiki/entities/Target#Section|Entity Target]]",
    )

    counts = wiki_lint.inbound_wikilink_counts([entity_target, topic_target, source])

    assert counts.get(entity_target.resolve(), 0) == 1
    assert counts.get(topic_target.resolve(), 0) == 1


def test_inbound_wikilink_counts_add_distinct_source_pages(tmp_path):
    wiki_lint = load_wiki_lint()
    target = write_note(tmp_path / "wiki" / "entities" / "C.md", "title: C\n")
    source_a = write_note(tmp_path / "wiki" / "entities" / "A.md", "title: A\n", "[[C]] [[C]]")
    source_b = write_note(tmp_path / "wiki" / "topics" / "B.md", "title: B\n", "[[C]]")

    counts = wiki_lint.inbound_wikilink_counts([target, source_a, source_b])

    assert counts[target.resolve()] == 2


def test_inbound_wikilink_counts_ignore_fenced_and_inline_code(tmp_path):
    wiki_lint = load_wiki_lint()
    target = write_note(tmp_path / "wiki" / "entities" / "Target.md", "title: Target\n")
    source = write_note(
        tmp_path / "wiki" / "entities" / "Source.md",
        "title: Source\n",
        "`[[Target]]`\n\n```markdown\n[[Target]]\n```\n",
    )

    assert not wiki_lint.inbound_wikilink_counts([target, source])


def test_single_quoted_frontmatter_allows_inner_double_quotes(tmp_path):
    wiki_lint = load_wiki_lint()
    path = write_note(
        tmp_path / "wiki" / "entities" / "Quoted.md",
        """title: Quoted
source_raw:
  - '[[文章标题里的"第一处"与"第二处"]]'
""",
    )

    issues = wiki_lint.check_frontmatter_and_dates([path])

    assert not issues


class StrictFrontmatterLoader(yaml.SafeLoader):
    """Check explicit duplicate mapping keys before YAML merge expansion."""

    def construct_mapping(self, node, deep=False):
        if isinstance(node, yaml.MappingNode):
            seen = set()
            for key_node, _ in node.value:
                if key_node.tag == "tag:yaml.org,2002:merge":
                    continue
                key = self.construct_object(key_node, deep=deep)
                try:
                    hash(key)
                except TypeError:
                    continue
                if key in seen:
                    raise yaml.constructor.ConstructorError(
                        "while constructing a mapping",
                        node.start_mark,
                        f"duplicate mapping key: {key!r}",
                        key_node.start_mark,
                    )
                seen.add(key)
        return super().construct_mapping(node, deep=deep)


def test_duplicate_frontmatter_mapping_keys_are_rejected():
    for frontmatter in (
        'source_raw: ["[[first]]"]\nsource_raw: ["[[second]]"]\n',
        "metadata:\n  value: first\n  value: second\n",
    ):
        with pytest.raises(yaml.YAMLError, match="duplicate mapping key"):
            yaml.load(frontmatter, Loader=StrictFrontmatterLoader)


def test_frontmatter_yaml_merge_override_remains_valid():
    data = yaml.load(
        "defaults: &defaults\n  value: base\nmetadata:\n  <<: *defaults\n  value: explicit\n",
        Loader=StrictFrontmatterLoader,
    )
    assert data["metadata"]["value"] == "explicit"


def test_repository_frontmatter_has_no_duplicate_mapping_keys():
    # PyYAML's default loader silently accepts duplicates, but Quartz rejects
    # them. Validate actual repository frontmatter in the existing CI gate.
    wiki_lint = load_wiki_lint()
    errors = []
    for path in wiki_lint.markdown_files():
        if path.suffix.lower() != ".md":
            continue
        frontmatter, _ = wiki_lint.frontmatter(
            path.read_text(encoding="utf-8", errors="replace")
        )
        if frontmatter is None:
            continue
        try:
            yaml.load(frontmatter, Loader=StrictFrontmatterLoader)
        except yaml.YAMLError as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    assert not errors, "\n".join(errors)


def test_recent_research_summary_allows_zero_to_five_rows(tmp_path):
    wiki_lint = load_wiki_lint()
    agenda = tmp_path / "wiki" / "research" / "research-agenda.md"

    for count in (0, 5):
        rows = "\n".join(
            f"| 2026-06-{index + 1:02d} | Claim {index} | refined | note |"
            for index in range(count)
        )
        agenda.parent.mkdir(parents=True, exist_ok=True)
        agenda.write_text(
            "## 最近思考结论摘要\n\n"
            "| 时间 | Claim | Delta | 摘要 |\n"
            "|---|---|---|---|\n"
            f"{rows}\n",
            encoding="utf-8",
        )

        assert wiki_lint.check_recent_research_summary(agenda) == []


def test_recent_research_summary_over_five_rows_is_blocking(tmp_path):
    wiki_lint = load_wiki_lint()
    agenda = tmp_path / "wiki" / "research" / "research-agenda.md"
    rows = "\n".join(
        f"| 2026-06-{index + 1:02d} | Claim {index} | refined | note |"
        for index in range(6)
    )
    agenda.parent.mkdir(parents=True, exist_ok=True)
    agenda.write_text(
        "## 最近思考结论摘要\n\n"
        "| 时间 | Claim | Delta | 摘要 |\n"
        "|---|---|---|---|\n"
        f"{rows}\n",
        encoding="utf-8",
    )

    issues = wiki_lint.check_recent_research_summary(agenda)

    assert len(issues) == 1
    assert issues[0].category == "research-summary"
    assert issues[0].blocking
    assert issues[0].message == "research recent-summary exceeds 5 rows"


def test_stale_core_pages_are_non_blocking_maintenance_signals(tmp_path):
    wiki_lint = load_wiki_lint()
    core = write_note(
        tmp_path / "wiki" / "entities" / "Core-Concept.md",
        """title: Core Concept
updated: 2025-01-01
tags:
  - ai-agent
""",
    )
    ref_a = write_note(tmp_path / "wiki" / "topics" / "A.md", "title: A\n", "[[Core-Concept]]")
    ref_b = write_note(tmp_path / "wiki" / "comparisons" / "B.md", "title: B\n", "[[Core-Concept]]")

    issues = wiki_lint.check_stale_core_pages(
        [core, ref_a, ref_b],
        today=date(2026, 6, 13),
        stale_days=90,
        min_inbound=2,
    )

    assert len(issues) == 1
    assert issues[0].category == "stale-core"
    assert not issues[0].blocking
    assert "Core-Concept" in issues[0].message


def test_stale_core_threshold_ignores_self_links_and_counts_distinct_pages(tmp_path):
    wiki_lint = load_wiki_lint()
    core = write_note(
        tmp_path / "wiki" / "entities" / "Core-Concept.md",
        "title: Core Concept\nupdated: 2025-01-01\n",
        "[[Core-Concept]]",
    )
    ref_a = write_note(
        tmp_path / "wiki" / "topics" / "A.md",
        "title: A\n",
        "[[Core-Concept]] [[Core-Concept|Core]]",
    )
    ref_b = write_note(
        tmp_path / "wiki" / "comparisons" / "B.md",
        "title: B\n",
        "[[Core-Concept#Section]]",
    )

    below_threshold = wiki_lint.check_stale_core_pages(
        [core, ref_a], today=date(2026, 6, 13), stale_days=90, min_inbound=2
    )
    at_threshold = wiki_lint.check_stale_core_pages(
        [core, ref_a, ref_b], today=date(2026, 6, 13), stale_days=90, min_inbound=2
    )

    assert not below_threshold
    assert len(at_threshold) == 1
    assert "入链 2 条" in at_threshold[0].message


def test_registry_backed_raw_status_excludes_skipped_from_pending(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(tmp_path / "index.md", "type: index\ntitle: Test\nupdated: 2026-06-28\n", "")
    write_note(tmp_path / "README.md", "title: Readme\n", "")
    write_note(tmp_path / "raw" / "compiled.md", "type: raw\n", "body")
    write_note(tmp_path / "raw" / "skipped.md", "type: raw\n", "body")
    write_note(tmp_path / "wiki" / "sources" / "compiled.md", "type: source-summary\n", "## 编译摘要")
    write_registry(
        tmp_path,
        {
            "version": 1,
            "updated_at": "2026-06-28T12:30:00+08:00",
            "items": {
                "compiled.md": {
                    "raw_file": "compiled.md",
                    "status": "compiled",
                    "body_sha256": body_sha256("body"),
                    "summary_path": "wiki/sources/compiled.md",
                    "compiled_at": "2026-06-28T12:00:00+08:00",
                    "updated_at": "2026-06-28T12:00:00+08:00",
                },
                "skipped.md": {
                    "raw_file": "skipped.md",
                    "status": "skipped",
                    "body_sha256": body_sha256("body"),
                    "skip_reason_code": "off-topic",
                    "skip_note": "skip it",
                    "updated_at": "2026-06-28T12:05:00+08:00",
                },
            },
        },
    )

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "LINT_REPORT", tmp_path / "wiki" / "lint-report.md")

    issues, stats, pending, skipped, candidates = wiki_lint.collect_issues()

    assert pending == []
    assert [path.name for path in skipped] == ["skipped.md"]
    assert stats["raw_compiled"] == 1
    assert stats["raw_skipped"] == 1
    assert candidates == []
    assert not [issue for issue in issues if issue.category == "registry-consistency"]


def test_registry_consistency_reports_missing_summary(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(tmp_path / "index.md", "type: index\ntitle: Test\nupdated: 2026-06-28\n", "")
    write_note(tmp_path / "README.md", "title: Readme\n", "")
    write_note(tmp_path / "raw" / "compiled.md", "type: raw\n", "body")
    write_registry(
        tmp_path,
        {
            "version": 1,
            "updated_at": "2026-06-28T12:30:00+08:00",
            "items": {
                "compiled.md": {
                    "raw_file": "compiled.md",
                    "status": "compiled",
                    "body_sha256": body_sha256("body"),
                    "summary_path": "wiki/sources/compiled.md",
                    "compiled_at": "2026-06-28T12:00:00+08:00",
                    "updated_at": "2026-06-28T12:00:00+08:00",
                }
            },
        },
    )

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "LINT_REPORT", tmp_path / "wiki" / "lint-report.md")

    issues, stats, pending, skipped, candidates = wiki_lint.collect_issues()

    assert stats["raw_compiled"] == 1
    assert pending == []
    assert skipped == []
    assert {"raw_file": "compiled.md", "reason": "missing-summary", "severity": "blocking"} in candidates
    registry_issues = [issue for issue in issues if issue.category == "registry-consistency"]
    assert registry_issues
    assert any(issue.blocking for issue in registry_issues)
    assert 'status: "FAIL"' in wiki_lint.render_report(issues, stats, pending, skipped, candidates)


def test_registry_consistency_reports_blocking_compiled_body_drift(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(tmp_path / "index.md", "type: index\ntitle: Test\nupdated: 2026-06-28\n", "")
    write_note(tmp_path / "README.md", "title: Readme\n", "")
    write_note(tmp_path / "raw" / "compiled.md", "type: raw\n", "mutated")
    write_note(tmp_path / "wiki" / "sources" / "compiled.md", "type: source-summary\n", "## 编译摘要")
    write_registry(
        tmp_path,
        {
            "version": 1,
            "updated_at": "2026-06-28T12:30:00+08:00",
            "items": {
                "compiled.md": {
                    "raw_file": "compiled.md",
                    "status": "compiled",
                    "body_sha256": body_sha256("body"),
                    "summary_path": "wiki/sources/compiled.md",
                    "compiled_at": "2026-06-28T12:00:00+08:00",
                    "updated_at": "2026-06-28T12:00:00+08:00",
                }
            },
        },
    )

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "LINT_REPORT", tmp_path / "wiki" / "lint-report.md")

    issues, stats, pending, skipped, candidates = wiki_lint.collect_issues()

    assert stats["raw_compiled"] == 1
    assert pending == []
    assert skipped == []
    assert {"raw_file": "compiled.md", "reason": "body-changed", "severity": "blocking"} in candidates
    registry_issues = [issue for issue in issues if issue.category == "registry-consistency"]
    assert registry_issues
    assert any(issue.blocking for issue in registry_issues)
    assert 'status: "FAIL"' in wiki_lint.render_report(issues, stats, pending, skipped, candidates)


def test_registry_consistency_reports_missing_registry_entry(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(tmp_path / "index.md", "type: index\ntitle: Test\nupdated: 2026-06-28\n", "")
    write_note(tmp_path / "README.md", "title: Readme\n", "")
    write_note(tmp_path / "raw" / "orphan.md", "type: raw\n", "body")
    write_registry(
        tmp_path,
        {
            "version": 1,
            "updated_at": "2026-06-28T12:30:00+08:00",
            "items": {},
        },
    )

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "LINT_REPORT", tmp_path / "wiki" / "lint-report.md")

    issues, stats, pending, skipped, candidates = wiki_lint.collect_issues()

    assert stats["raw_compiled"] == 0
    assert pending == [tmp_path / "raw" / "orphan.md"]
    assert skipped == []
    assert candidates == []
    assert any(
        issue.category == "registry-consistency" and issue.path == tmp_path / "raw" / "orphan.md"
        for issue in issues
    )


def test_registry_consistency_reports_missing_registry_file(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(tmp_path / "index.md", "type: index\ntitle: Test\nupdated: 2026-06-28\n", "")
    write_note(tmp_path / "README.md", "title: Readme\n", "")
    write_note(tmp_path / "raw" / "compiled.md", "type: raw\n", "body")
    write_note(tmp_path / "wiki" / "sources" / "compiled.md", "type: source-summary\n", "## 编译摘要")

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "LINT_REPORT", tmp_path / "wiki" / "lint-report.md")

    issues, stats, pending, skipped, candidates = wiki_lint.collect_issues()

    assert stats["raw_compiled"] == 0
    assert pending == [tmp_path / "raw" / "compiled.md"]
    assert skipped == []
    assert candidates == []
    assert any(
        issue.category == "registry-consistency" and "raw-registry.json" in issue.message
        for issue in issues
    )


def test_registry_consistency_reports_malformed_registry_file(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(tmp_path / "index.md", "type: index\ntitle: Test\nupdated: 2026-06-28\n", "")
    write_note(tmp_path / "README.md", "title: Readme\n", "")
    write_note(tmp_path / "raw" / "compiled.md", "type: raw\n", "body")
    registry_path = tmp_path / "state" / "raw-registry.json"
    registry_path.parent.mkdir(parents=True, exist_ok=True)
    registry_path.write_text('{"version": 1, "items": {"broken.md": {"status": "bogus"}}}\n', encoding="utf-8")

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "LINT_REPORT", tmp_path / "wiki" / "lint-report.md")

    issues, stats, pending, skipped, candidates = wiki_lint.collect_issues()

    assert stats["raw_compiled"] == 0
    assert pending == [tmp_path / "raw" / "compiled.md"]
    assert skipped == []
    assert candidates == []
    assert any(
        issue.category == "registry-consistency" and issue.path == registry_path and "invalid registry file" in issue.message
        for issue in issues
    )


def test_registry_consistency_reports_malformed_registry_json(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(tmp_path / "index.md", "type: index\ntitle: Test\nupdated: 2026-06-28\n", "")
    write_note(tmp_path / "README.md", "title: Readme\n", "")
    write_note(tmp_path / "raw" / "compiled.md", "type: raw\n", "body")
    registry_path = tmp_path / "state" / "raw-registry.json"
    registry_path.parent.mkdir(parents=True, exist_ok=True)
    registry_path.write_text('{"version": 1, "items": {"broken.md": ', encoding="utf-8")

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "LINT_REPORT", tmp_path / "wiki" / "lint-report.md")

    issues, stats, pending, skipped, candidates = wiki_lint.collect_issues()

    assert stats["raw_compiled"] == 0
    assert pending == [tmp_path / "raw" / "compiled.md"]
    assert skipped == []
    assert candidates == []
    assert any(
        issue.category == "registry-consistency" and issue.path == registry_path and "Expecting value" in issue.message
        for issue in issues
    )


def test_registry_lifecycle_states_are_counted_without_becoming_pending(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    (tmp_path / "raw").mkdir()
    write_note(tmp_path / "index.md", "type: index\ntitle: Test\nupdated: 2026-06-28\n", "")
    write_note(tmp_path / "README.md", "title: Readme\n", "")
    write_note(tmp_path / "wiki" / "sources" / "indexed.md", "type: source-summary\n", "## 编译摘要")
    write_registry(
        tmp_path,
        {
            "version": 1,
            "updated_at": "2026-06-28T12:30:00+08:00",
            "items": {
                "indexed.pdf": {
                    "raw_file": "indexed.pdf",
                    "status": "compiled",
                    "raw_state": "index",
                    "body_sha256": body_sha256("indexed body"),
                    "summary_path": "wiki/sources/indexed.md",
                    "canonical_url": "https://example.com/indexed.pdf",
                    "indexed_at": "2026-06-28T12:10:00+08:00",
                    "updated_at": "2026-06-28T12:10:00+08:00",
                },
                "retired.md": {
                    "raw_file": "retired.md",
                    "status": "compiled",
                    "raw_state": "removed",
                    "body_sha256": body_sha256("retired body"),
                    "retired_at": "2026-06-28T12:20:00+08:00",
                    "retire_reason": "被一手来源替代",
                    "updated_at": "2026-06-28T12:20:00+08:00",
                },
            },
        },
    )

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "LINT_REPORT", tmp_path / "wiki" / "lint-report.md")

    issues, stats, pending, skipped, candidates = wiki_lint.collect_issues()

    assert pending == []
    assert skipped == []
    assert candidates == []
    assert stats["raw_full"] == 0
    assert stats["raw_indexed"] == 1
    assert stats["raw_removed"] == 1
    assert not [issue for issue in issues if issue.category == "registry-consistency"]
    report = wiki_lint.render_report(issues, stats, pending, skipped, candidates)
    assert "| Raw 索引化 | 1 |" in report
    assert "| Raw 已移除 | 1 |" in report


def test_source_raw_allows_indexed_evidence_and_blocks_removed_evidence(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    (tmp_path / "raw").mkdir()
    write_note(tmp_path / "wiki" / "sources" / "indexed.md", "type: source-summary\n", "")
    write_note(tmp_path / "wiki" / "sources" / "removed.md", "type: source-summary\n", "")
    write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        """type: entity
title: Example
source_raw:
  - "[[indexed.pdf]]"
  - "[[removed.pdf]]"
""",
        "",
    )
    write_registry(
        tmp_path,
        {
            "version": 1,
            "updated_at": "2026-06-28T12:30:00+08:00",
            "items": {
                "indexed.pdf": {
                    "raw_file": "indexed.pdf",
                    "status": "compiled",
                    "raw_state": "index",
                    "body_sha256": body_sha256("indexed body"),
                    "summary_path": "wiki/sources/indexed.md",
                    "canonical_url": "https://example.com/indexed.pdf",
                    "indexed_at": "2026-06-28T12:10:00+08:00",
                    "updated_at": "2026-06-28T12:10:00+08:00",
                },
                "removed.pdf": {
                    "raw_file": "removed.pdf",
                    "status": "compiled",
                    "raw_state": "removed",
                    "body_sha256": body_sha256("removed body"),
                    "retired_at": "2026-06-28T12:20:00+08:00",
                    "retire_reason": "低质量来源",
                    "updated_at": "2026-06-28T12:20:00+08:00",
                },
            },
        },
    )

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")

    issues = wiki_lint.check_source_raw()

    assert len(issues) == 1
    assert issues[0].category == "source_raw"
    assert "已移除 Evidence" in issues[0].message
    assert "removed.pdf" in issues[0].message


def test_source_raw_accepts_raw_type_target(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(tmp_path / "raw" / "evidence.md", "type: raw\n", "原始材料")
    write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        'type: entity\nsource_raw:\n  - "[[evidence]]"\n',
    )

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")

    assert wiki_lint.check_source_raw() == []


def test_source_raw_uses_registry_to_resolve_git_raw_over_same_stem_summary(
    tmp_path, monkeypatch
):
    wiki_lint = load_wiki_lint()
    write_note(tmp_path / "raw" / "evidence.md", "type: raw\n", "原始材料")
    write_note(
        tmp_path / "wiki" / "sources" / "evidence.md",
        "type: source-summary\n",
        "来源解读",
    )
    write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        'type: entity\nsource_raw:\n  - "[[evidence]]"\n',
    )
    write_registry(
        tmp_path,
        {
            "version": 1,
            "updated_at": "2026-06-28T12:30:00+08:00",
            "items": {
                "evidence.md": {
                    "raw_file": "evidence.md",
                    "status": "compiled",
                    "raw_state": "full",
                    "body_sha256": body_sha256("原始材料"),
                    "summary_path": "wiki/sources/evidence.md",
                    "canonical_url": "https://example.com/evidence",
                    "updated_at": "2026-06-28T12:10:00+08:00",
                }
            },
        },
    )

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")

    assert wiki_lint.check_source_raw() == []


def test_source_raw_rejects_research_log_target(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    (tmp_path / "raw").mkdir()
    write_note(
        tmp_path / "wiki" / "research" / "research-logs" / "meeting-notes.md",
        "type: research-log\n",
        "研究记录",
    )
    write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        'type: entity\nsource_raw:\n  - "[[meeting-notes]]"\n',
    )

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")

    issues = wiki_lint.check_source_raw()

    assert len(issues) == 1
    assert issues[0].category == "source_raw"
    assert "目标必须是 Raw 或 Source Summary" in issues[0].message
    assert "research-log" in issues[0].message


def test_unarchived_summary_is_valid_source_navigation_and_not_archived_raw(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    summary = write_note(
        tmp_path / "wiki" / "sources" / "Unarchived.md",
        """type: source-summary
title: Unarchived source
canonical_url: https://example.com/source
source_locator:
  - "Section 2"
""",
        "原文未归档；本 Summary 只提供来源定位，不表示 Raw 已留存。",
    )
    write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        'type: entity\nsource_raw: ["[[Unarchived]]"]\n',
    )
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", raw_dir)
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "COUNT_LABELS", {
        "Raw 文章": ("raw", raw_dir),
        "Source Summary": ("sources", tmp_path / "wiki" / "sources"),
    })

    assert wiki_lint.check_source_summary_state() == []
    assert wiki_lint.check_source_raw() == []
    counts = wiki_lint.actual_counts()
    assert counts == {"raw": 0, "sources": 1}


def test_unarchived_summary_requires_identity_locator_and_explicit_note(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(
        tmp_path / "wiki" / "sources" / "Incomplete.md",
        "type: source-summary\n",
        "Only a summary.",
    )
    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    messages = [issue.message for issue in wiki_lint.check_source_summary_state()]

    assert any("canonical_url 或 source_identity" in message for message in messages)
    assert any("source_locator" in message for message in messages)
    assert any("原文未归档" in message for message in messages)


def test_unarchived_summary_rejects_archive_metadata(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    write_note(
        tmp_path / "wiki" / "sources" / "FakeArchive.md",
        """type: source-summary
canonical_url: https://example.com/source
source_locator: Section 2
object_sha256: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
raw_object_key: raw/2027/01/fake/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.md
""",
        "原文未归档。",
    )
    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    issues = wiki_lint.check_source_summary_state()

    assert len(issues) == 1
    assert "不得声明 Raw 存储或索引归档元数据" in issues[0].message


@pytest.mark.parametrize("state", ["full", "index", "removed"])
def test_source_summary_archive_claim_requires_registry_record(tmp_path, monkeypatch, state):
    wiki_lint = load_wiki_lint()
    write_note(
        tmp_path / "wiki" / "sources" / "Claimed.md",
        f"type: source-summary\nraw_state: {state}\ncanonical_url: https://example.com/source\n",
        "Claimed archive state.",
    )
    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    issues = wiki_lint.check_source_summary_state()

    assert len(issues) == 1
    assert "Registry 记录数量为 0" in issues[0].message


def test_source_summary_full_index_and_removed_states_match_registry(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    summaries = tmp_path / "wiki" / "sources"
    for stem, state in (("full", "full"), ("indexed", "index"), ("removed", "removed")):
        write_note(
            summaries / f"{stem}.md",
            f"type: source-summary\nraw_state: {state}\ncanonical_url: https://example.com/{stem}\n",
            f"{state} source.",
        )
    write_registry(
        tmp_path,
        {
            "version": 1,
            "updated_at": "2026-06-28T12:30:00+08:00",
            "items": {
                "full.md": {
                    "raw_file": "full.md",
                    "status": "compiled",
                    "raw_state": "full",
                    "summary_path": "wiki/sources/full.md",
                },
                "indexed.md": {
                    "raw_file": "indexed.md",
                    "status": "compiled",
                    "raw_state": "index",
                    "body_sha256": body_sha256("indexed body"),
                    "summary_path": "wiki/sources/indexed.md",
                    "canonical_url": "https://example.com/indexed",
                    "indexed_at": "2026-06-28T12:10:00+08:00",
                },
                "removed.md": {
                    "raw_file": "removed.md",
                    "status": "compiled",
                    "raw_state": "removed",
                    "body_sha256": body_sha256("removed body"),
                    "summary_path": "wiki/sources/removed.md",
                    "retired_at": "2026-06-28T12:20:00+08:00",
                    "retire_reason": "替代来源",
                },
            },
        },
    )
    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    assert wiki_lint.check_source_summary_state() == []


def test_entity_topics_reverse_relation_is_rejected(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    path = write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        """type: entity
title: Example
aliases: [Example]
definition: Example concept.
source_raw: ["[[Source]]"]
topics: ["[[Topic]]"]
""",
        "## 关键数据点\n\n## 前提与局限性\n\n## 关联概念\n",
    )
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    issues = wiki_lint.check_entities()

    assert len(issues) == 1
    assert "正式 Topic 承载关系由 Topic.related_entities 派生" in issues[0].message


def test_relations_valid_entity_to_entity_passes(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    (tmp_path / "wiki" / "entities").mkdir(parents=True)
    write_note(tmp_path / "wiki" / "entities" / "Target-A.md", "type: entity\n", "")
    write_note(tmp_path / "wiki" / "entities" / "Target-B.md", "type: entity\n", "")
    path = write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        """type: entity
relations:
  depends_on:
    - "[[Target-A]]"
  enables:
    - "[[Target-B]]"
""",
        "",
    )
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    issues = wiki_lint.check_relations([path])

    assert issues == []


def test_relations_illegal_predicate_fails(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    (tmp_path / "wiki" / "entities").mkdir(parents=True)
    write_note(tmp_path / "wiki" / "entities" / "Target-A.md", "type: entity\n", "")
    path = write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        """type: entity
relations:
  related_to:
    - "[[Target-A]]"
""",
        "",
    )
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    issues = wiki_lint.check_relations([path])

    assert any("非法 predicate" in i.message for i in issues)
    assert all(i.blocking for i in issues)


def test_relations_missing_target_fails(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    (tmp_path / "wiki" / "entities").mkdir(parents=True)
    path = write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        """type: entity
relations:
  depends_on:
    - "[[Nonexistent-Target]]"
""",
        "",
    )
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    issues = wiki_lint.check_relations([path])

    assert any("目标必须指向实体 Entity" in i.message for i in issues)
    assert all(i.blocking for i in issues)


def test_relations_non_wikilink_target_fails(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    (tmp_path / "wiki" / "entities").mkdir(parents=True)
    write_note(tmp_path / "wiki" / "entities" / "Target-A.md", "type: entity\n", "")
    path = write_note(
        tmp_path / "wiki" / "entities" / "Example.md",
        """type: entity
relations:
  depends_on:
    - "Target-A"
""",
        "",
    )
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    issues = wiki_lint.check_relations([path])

    assert any("必须是 wikilink" in i.message for i in issues)
    assert all(i.blocking for i in issues)


def test_relations_rejected_on_non_entity_pages(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    (tmp_path / "wiki" / "entities").mkdir(parents=True)
    write_note(tmp_path / "wiki" / "entities" / "Target-A.md", "type: entity\n", "")
    path = write_note(
        tmp_path / "wiki" / "topics" / "Example.md",
        """type: topic
relations:
  depends_on:
    - "[[Target-A]]"
""",
        "",
    )
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")

    issues = wiki_lint.check_relations([path])

    assert any("只允许出现在 type: entity" in i.message for i in issues)
    assert all(i.blocking for i in issues)


def test_as_of_makes_report_deterministic(tmp_path, monkeypatch):
    wiki_lint = load_wiki_lint()
    (tmp_path / "raw").mkdir(parents=True)
    (tmp_path / "wiki" / "entities").mkdir(parents=True)
    index_path = write_note(tmp_path / "index.md", "type: index\ntitle: Test\nupdated: 2026-08-01\n", "")
    write_note(tmp_path / "README.md", "title: Readme\n", "")

    monkeypatch.setattr(wiki_lint, "ROOT", tmp_path)
    monkeypatch.setattr(wiki_lint, "RAW", tmp_path / "raw")
    monkeypatch.setattr(wiki_lint, "WIKI", tmp_path / "wiki")
    monkeypatch.setattr(wiki_lint, "INDEX", tmp_path / "index.md")
    monkeypatch.setattr(wiki_lint, "LINT_REPORT", tmp_path / "wiki" / "lint-report.md")

    # 相同 as-of：index 写出的 updated 取自 as-of 而非墙钟，重复运行幂等
    assert wiki_lint.fix_index_counts(as_of=date(2026, 8, 26))
    index_first = index_path.read_text(encoding="utf-8")
    assert "updated: 2026-08-26" in index_first
    assert not wiki_lint.fix_index_counts(as_of=date(2026, 8, 26))
    assert index_path.read_text(encoding="utf-8") == index_first

    # 相同 as-of：报告完全一致，且日期、运行命令都引用 as-of
    stats = {
        "raw": 1, "raw_compiled": 1, "raw_pending": 0, "raw_skipped": 0,
        "raw_full": 1, "raw_indexed": 0, "raw_removed": 0,
        "entities": 1, "topics": 0, "comparisons": 0, "outputs": 0, "research": 0,
    }
    report_first = wiki_lint.render_report([], stats, [], [], [], as_of=date(2026, 8, 26))
    assert 'date: "2026-08-26"' in report_first
    assert "# Agentic Work Atlas Lint 报告 - 2026-08-26" in report_first
    assert "--as-of 2026-08-26" in report_first
    assert wiki_lint.render_report([], stats, [], [], [], as_of=date(2026, 8, 26)) == report_first

    # 不同 as-of：报告日期随之变化（证明日期由 as-of 控制，而非其余状态）
    report_other = wiki_lint.render_report([], stats, [], [], [], as_of=date(2026, 8, 27))
    assert report_other != report_first
    assert 'date: "2026-08-27"' in report_other


def test_stale_core_respects_as_of(tmp_path):
    wiki_lint = load_wiki_lint()
    core = write_note(
        tmp_path / "wiki" / "entities" / "Core-Concept.md",
        "title: Core Concept\nupdated: 2026-05-29\ntags:\n  - ai-agent\n",
        "",
    )
    ref_a = write_note(tmp_path / "wiki" / "topics" / "A.md", "title: A\n", "[[Core-Concept]]")
    ref_b = write_note(tmp_path / "wiki" / "comparisons" / "B.md", "title: B\n", "[[Core-Concept]]")

    # 截止 2026-08-26 为 89 天，未达 90 天阈值
    assert not wiki_lint.check_stale_core_pages(
        [core, ref_a, ref_b], today=date(2026, 8, 26), stale_days=90, min_inbound=2
    )
    # 截止 2026-08-27 恰好 90 天，跨入 stale
    issues = wiki_lint.check_stale_core_pages(
        [core, ref_a, ref_b], today=date(2026, 8, 27), stale_days=90, min_inbound=2
    )
    assert len(issues) == 1
    assert issues[0].category == "stale-core"
    assert not issues[0].blocking
