import importlib.util
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_entity_audit():
    spec = importlib.util.spec_from_file_location("entity_audit", ROOT / "tools" / "entity-audit.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def make_entity(entity_audit, stem: str, title: str, aliases=None):
    return entity_audit.Entity(
        stem=stem,
        path=Path(f"wiki/entities/{stem}.md"),
        title=title,
        aliases=aliases or [],
        definition="",
        tags=["concept"],
        independent_source_count=1,
        source_identity_unknown_refs=0,
        unresolved_source_refs=0,
        related_count=0,
        body_len=100,
        topic_host_count=0,
        topic_body_mention_count=0,
        comparison_inbound_count=0,
        entity_inbound_count=0,
        source_inbound_count=0,
        other_inbound_count=0,
        reasons=[],
        score=50,
        bucket="review",
    )


def test_duplicate_candidates_detect_alias_and_token_overlap():
    entity_audit = load_entity_audit()
    rows = [
        make_entity(entity_audit, "Prompt-Injection", "Prompt Injection", ["Indirect Prompt Injection"]),
        make_entity(entity_audit, "Indirect-Prompt-Injection", "Indirect Prompt Injection", []),
        make_entity(entity_audit, "Knowledge-Graph", "Knowledge Graph", []),
    ]

    candidates = entity_audit.duplicate_candidates(rows)

    assert len(candidates) == 1
    assert candidates[0].left.stem == "Prompt-Injection"
    assert candidates[0].right.stem == "Indirect-Prompt-Injection"
    assert candidates[0].reason == "alias cross-match"


def test_duplicate_candidates_ignore_generic_domain_token_overlap():
    entity_audit = load_entity_audit()
    rows = [
        make_entity(entity_audit, "AI-Factory", "AI Factory", []),
        make_entity(entity_audit, "AI-Washing", "AI Washing", []),
        make_entity(entity_audit, "Agent-Harness", "Agent Harness", []),
        make_entity(entity_audit, "Agent-Verification", "Agent Verification", []),
    ]

    candidates = entity_audit.duplicate_candidates(rows)

    assert candidates == []


def test_duplicate_candidates_ignore_empty_normalized_non_latin_aliases():
    entity_audit = load_entity_audit()
    rows = [
        make_entity(entity_audit, "AI-Amish", "AI Amish", ["阿米什"]),
        make_entity(entity_audit, "Automated-Criteria", "Automated Criteria", ["自动化判据"]),
    ]

    candidates = entity_audit.duplicate_candidates(rows)

    assert candidates == []


def test_duplicate_candidates_ignore_aliases_that_only_share_generic_tokens():
    entity_audit = load_entity_audit()
    rows = [
        make_entity(entity_audit, "AI-Amish", "AI Amish", ["AI 阿米什"]),
        make_entity(entity_audit, "AI-Factory", "AI Factory", ["AI 工厂"]),
    ]

    candidates = entity_audit.duplicate_candidates(rows)

    assert candidates == []


def test_duplicate_candidates_ignore_single_meaningful_token_alias_collision():
    entity_audit = load_entity_audit()
    rows = [
        make_entity(entity_audit, "Agent-Harness", "Agent Harness", ["Harness"]),
        make_entity(entity_audit, "EnvHarness", "EnvHarness", ["Harness"]),
        make_entity(entity_audit, "Sleep-Token", "Sleep Token", ["Token"]),
        make_entity(entity_audit, "Token-Maxing", "Token Maxing", ["Token"]),
    ]

    candidates = entity_audit.duplicate_candidates(rows)

    assert candidates == []


def test_render_summary_counts_duplicate_candidates():
    entity_audit = load_entity_audit()
    rows = [
        make_entity(entity_audit, "Prompt-Injection", "Prompt Injection", ["Indirect Prompt Injection"]),
        make_entity(entity_audit, "Indirect-Prompt-Injection", "Indirect Prompt Injection", []),
    ]

    summary = entity_audit.render_summary(rows)

    assert "疑似重复: 1" in summary


def test_render_report_lists_strengthen_entities():
    entity_audit = load_entity_audit()
    row = make_entity(entity_audit, "Needs-Strengthening", "Needs Strengthening", [])
    row.bucket = "strengthen"
    row.score = 42
    row.independent_source_count = 2
    row.entity_inbound_count = 3
    row.topic_host_count = 1
    row.comparison_inbound_count = 0
    row.reasons = ["来源较少"]

    report = entity_audit.render_report([row])

    assert "## 增强队列" in report
    assert "| [[Needs-Strengthening]] | 42 | 2 | 0 | 0 | 1 | 0 | 3 | 0 | 0 | 0 | 来源较少 |" in report


def test_render_report_lists_legacy_provenance_gaps_but_skips_people():
    entity_audit = load_entity_audit()
    concept = make_entity(entity_audit, "Legacy-Concept", "Legacy Concept", [])
    concept.score = 36
    concept.entity_inbound_count = 7
    concept.topic_host_count = 1

    person = make_entity(entity_audit, "Example-Person", "Example Person", [])
    person.tags = ["person"]

    report = entity_audit.render_report([concept, person])

    assert "## Legacy provenance 队列" in report
    assert "| [[Legacy-Concept]] | 36 | 1 | 0 | 0 | 1 | 0 | 7 | 0 | 0 | 0 | 缺 evidence_level, 缺 claim_type |" in report
    assert "[[Example-Person]]" not in report.split("## Legacy provenance 队列", 1)[1].split("## 复核队列", 1)[0]


def test_render_report_accepts_valid_entity_provenance():
    entity_audit = load_entity_audit()
    row = make_entity(entity_audit, "Provenanced-Concept", "Provenanced Concept", [])
    row.evidence_level = "medium"
    row.claim_type = "mixed"

    report = entity_audit.render_report([row])
    provenance_section = report.split("## Legacy provenance 队列", 1)[1].split("## 复核队列", 1)[0]

    assert "[[Provenanced-Concept]]" not in provenance_section


def test_identity_page_detection_is_conservative_for_actor_entities():
    entity_audit = load_entity_audit()

    person = {"tags": ["author"], "validated_source": "https://example.com", "validated_at": "2026-01-01"}
    organization = {
        "tags": ["organization"],
        "validated_source": "https://example.com/about",
        "validated_at": "2026-01-01",
    }
    substantive_organization = {
        **organization,
        "evidence_level": "medium",
        "claim_type": "mixed",
    }

    assert entity_audit.is_identity_page(person)
    assert entity_audit.is_identity_page(organization)
    assert not entity_audit.is_identity_page(substantive_organization)


def test_inbound_maps_keeps_topic_entity_source_and_other_relations_separate(tmp_path, monkeypatch):
    entity_audit = load_entity_audit()
    wiki = tmp_path / "wiki"
    entities_dir = wiki / "entities"
    entities_dir.mkdir(parents=True)
    stems = {
        "Topic-Owned",
        "Topic-Body",
        "Entity-Only",
        "Source-Only",
        "Comparison-Only",
        "Other-Only",
        "Isolated",
    }
    for stem in stems:
        body = "\n[[Isolated]]\n" if stem == "Isolated" else "\n"
        (entities_dir / f"{stem}.md").write_text(
            f"---\ntype: entity\ntitle: {stem}\n---\n{body}", encoding="utf-8"
        )

    topics_dir = wiki / "topics"
    topics_dir.mkdir()
    (topics_dir / "Topic-One.md").write_text(
        "---\ntype: topic\nrelated_entities:\n  - '[[Topic-Owned]]'\n  - '[[Topic-Owned]]'\n---\n"
        "Formal relation also mentioned in prose: [[Topic-Owned]]. [[Topic-Body]]\n"
        "```markdown\n[[Other-Only]]\n```\n",
        encoding="utf-8",
    )
    (topics_dir / "Topic-Two.md").write_text(
        "---\ntype: topic\nrelated_entities:\n  - '[[Topic-Owned]]'\n---\n",
        encoding="utf-8",
    )

    (entities_dir / "Peer.md").write_text(
        "---\ntype: entity\ntitle: Peer\nrelated_entities:\n  - '[[Entity-Only]]'\n---\n"
        "[[Entity-Only]] and again [[Entity-Only]]\n",
        encoding="utf-8",
    )
    sources_dir = wiki / "sources"
    sources_dir.mkdir()
    for name in ("Source-One", "Source-Two"):
        (sources_dir / f"{name}.md").write_text(
            "---\ntype: source-summary\ntitle: Source\nsource_raw: ['[[Source-Only]]']\n---\n"
            "[[Source-Only]] and again [[Source-Only]]\n",
            encoding="utf-8",
        )
    comparisons_dir = wiki / "comparisons"
    comparisons_dir.mkdir()
    (comparisons_dir / "Comparison.md").write_text(
        "---\ntype: comparison\ntitle: Comparison\n---\n[[Comparison-Only]]\n",
        encoding="utf-8",
    )
    research_dir = wiki / "research" / "research-logs"
    research_dir.mkdir(parents=True)
    (research_dir / "Log.md").write_text("Research mentions [[Other-Only]].\n", encoding="utf-8")

    monkeypatch.setattr(entity_audit, "ROOT", tmp_path)
    monkeypatch.setattr(entity_audit, "ENTITY_DIR", entities_dir)
    inbound = entity_audit.inbound_maps(stems)

    assert inbound["topic_hosts"]["Topic-Owned"] == {
        "wiki/topics/Topic-One.md",
        "wiki/topics/Topic-Two.md",
    }
    assert inbound["topic_body_mentions"]["Topic-Owned"] == {"wiki/topics/Topic-One.md"}
    assert inbound["topic_hosts"]["Topic-Body"] == set()
    assert inbound["topic_body_mentions"]["Topic-Body"] == {"wiki/topics/Topic-One.md"}
    assert inbound["entities"]["Entity-Only"] == {"wiki/entities/Peer.md"}
    assert inbound["sources"]["Source-Only"] == {
        "wiki/sources/Source-One.md",
        "wiki/sources/Source-Two.md",
    }
    assert inbound["comparisons"]["Comparison-Only"] == {"wiki/comparisons/Comparison.md"}
    assert inbound["other"]["Other-Only"] == {"wiki/research/research-logs/Log.md"}
    assert inbound["sources"]["Source-Only"] and not inbound["topic_hosts"]["Source-Only"]
    assert not inbound["topic_hosts"]["Isolated"]
    assert not inbound["entities"]["Isolated"]


def test_independent_source_count_deduplicates_canonical_works(tmp_path, monkeypatch):
    entity_audit = load_entity_audit()
    sources_dir = tmp_path / "wiki" / "sources"
    sources_dir.mkdir(parents=True)

    summaries = {
        "Paper-One": "canonical_key: paper-one\ncanonical_url: https://example.org/one",
        "Paper-One-Alt": "canonical_key: paper-one\ncanonical_url: https://example.org/one-version",
        "Paper-Two": "canonical_url: https://example.org/two/",
        "Paper-Two-Section": "canonical_url: https://example.org/two/#section",
        "Paper-Dotted.15304": "canonical_url: https://example.org/arxiv/15304",
        "Capture-Only": "source_identity: capture:sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "Registry-Backed": "",
    }
    for stem, fields in summaries.items():
        (sources_dir / f"{stem}.md").write_text(
            f"---\ntype: source-summary\ntitle: {stem}\n{fields}\n---\nSummary.\n",
            encoding="utf-8",
        )
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    (raw_dir / "Composite.md").write_text(
        "---\ntype: raw\nsource:\n  - https://example.org/a\n  - https://example.org/b\n---\nRaw.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(entity_audit, "ROOT", tmp_path)

    data = {
        "source_raw": [
            "[[Paper-One]]",
            "[[Paper-One]]",
            "[[Paper-One-Alt]]",
            "[[Paper-Two]]",
            "[[Paper-Two-Section]]",
            "[[Paper-Dotted.15304]]",
            "[[Capture-Only]]",
            "[[Missing-Summary]]",
            "[[Registry-Backed]]",
        ]
    }
    registry_items = {
        "Registry-Backed.pdf": {"canonical_url": "https://example.org/registry-work"}
    }

    independent, identity_unknown, unresolved = entity_audit.independent_source_counts(data, registry_items)
    raw_composite, raw_identity_unknown, raw_unresolved = entity_audit.independent_source_counts(
        {"source_raw": ["[[Composite]]"]}, {}
    )

    assert independent == 4  # canonical_key, normalized URLs, dotted stem, and Registry URL
    assert identity_unknown == 1  # capture identity is not an independent work
    assert unresolved == 1  # missing Summary target
    assert raw_composite == 2
    assert raw_identity_unknown == 0
    assert raw_unresolved == 0


def test_single_source_does_not_change_isolated_review_to_demotion():
    entity_audit = load_entity_audit()
    data = {"tags": ["concept"], "related_entities": []}
    args = (data, 300)

    one_source = entity_audit.classify(*args, 1, 0, 0, 0, 0, 0, 0)
    no_source = entity_audit.classify(*args, 0, 0, 0, 0, 0, 0, 0)
    topic_body_only = entity_audit.classify(*args, 1, 0, 1, 0, 0, 0, 0)
    formally_hosted = entity_audit.classify(*args, 1, 1, 0, 0, 0, 0, 0)

    assert one_source[0] == no_source[0]
    assert one_source[1] == no_source[1] == "review"
    assert "单一来源" not in " ".join(one_source[2])
    assert topic_body_only[1] != "review"
    assert formally_hosted[1] == "keep"


def test_report_names_each_relationship_metric_and_has_no_demotion_queue():
    entity_audit = load_entity_audit()
    row = make_entity(entity_audit, "Metric-Entity", "Metric Entity", [])
    report = entity_audit.render_report([row])

    assert "独立来源" in report
    assert "正式 Topic 承载" in report
    assert "Topic 正文提及" in report
    assert "Entity 入链" in report
    assert "Source Summary 入链" in report
    assert "## 合并或降级队列" not in report
    assert "单一来源本身不能作为合并、降级或删除依据" in report

    summary = entity_audit.render_summary([row])
    assert "独立来源数分布（不是处置标准）" in summary
