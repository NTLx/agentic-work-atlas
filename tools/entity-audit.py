#!/usr/bin/env python3
"""
审计 Agentic Work Atlas 的 Entity 价值。

本脚本刻意与 wiki-lint.py 分离。wiki-lint.py 处理渲染和 schema 的硬错误；
Entity 审计输出需要人工判断的复核/合并队列。

用法:
  python3 tools/entity-audit.py
  python3 tools/entity-audit.py --write-report
"""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
ENTITY_DIR = ROOT / "wiki" / "entities"
GENERIC_NAME_TOKENS = {
    "agi",
    "ai",
    "agent",
    "agents",
    "agentic",
    "code",
    "coding",
    "data",
    "engineering",
    "llm",
    "model",
    "models",
    "system",
    "systems",
    "wiki",
    "work",
}

BUCKET_LABELS = {
    "keep": "保留",
    "keep-actor": "保留-人物",
    "strengthen": "增强",
    "review": "复核",
}

BUCKET_MEANINGS = {
    "keep": "多源、已有主题承载，或处于图谱中心",
    "keep-actor": "人物/作者类 Entity，已验证则保留",
    "strengthen": "审计启发式评分较低，需人工查看具体原因",
    "review": "当前无其他 Wiki 页面入链；只提示人工判断导航需要",
}


@dataclass
class Entity:
    stem: str
    path: Path
    title: str
    aliases: list[str]
    definition: str
    tags: list[str]
    independent_source_count: int
    source_identity_unknown_refs: int
    unresolved_source_refs: int
    related_count: int
    body_len: int
    topic_host_count: int
    topic_body_mention_count: int
    comparison_inbound_count: int
    entity_inbound_count: int
    source_inbound_count: int
    other_inbound_count: int
    reasons: list[str]
    score: int
    bucket: str
    evidence_level: str = ""
    claim_type: str = ""
    identity_page: bool = False


@dataclass(frozen=True)
class DuplicateCandidate:
    left: Entity
    right: Entity
    score: float
    reason: str


def frontmatter_and_body(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text
    try:
        data = yaml.safe_load(text[4:end]) or {}
    except yaml.YAMLError:
        return {}, text[end + 4 :]
    return (data if isinstance(data, dict) else {}), text[end + 4 :]


def read_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    return frontmatter_and_body(text)[0]


def as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def wikilink_targets(text: str) -> list[str]:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    targets: list[str] = []
    for match in re.finditer(r"!?\[\[([^\]]+)\]\]", text):
        target = match.group(1).replace(r"\|", "|").split("|", 1)[0].split("#", 1)[0].strip()
        if target.endswith(".md"):
            target = target[:-3]
        if target.startswith("wiki/entities/"):
            target = target.split("/")[-1]
        targets.append(target)
    return targets


def normalize_name(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def name_tokens(value: str) -> set[str]:
    return {token for token in normalize_name(value).split() if token and token not in GENERIC_NAME_TOKENS}


def normalized_names(names: set[str]) -> set[str]:
    """Return conservative canonical aliases for duplicate detection.

    A single non-generic token is too weak as an alias signal in this
    vocabulary (for example, ``harness`` or ``token`` appears in many
    unrelated concepts).  Keep only aliases with at least two meaningful
    tokens; title-token overlap remains available as a separate, stricter
    fallback below.
    """
    normalized: set[str] = set()
    for name in names:
        tokens = name_tokens(name)
        if len(tokens) >= 2:
            normalized.add(" ".join(sorted(tokens)))
    return normalized


def duplicate_candidates(rows: list[Entity]) -> list[DuplicateCandidate]:
    candidates: list[DuplicateCandidate] = []
    for i, left in enumerate(rows):
        left_names = {left.title, left.stem, *left.aliases}
        left_normalized = normalized_names(left_names)
        left_tokens = name_tokens(left.title or left.stem)

        for right in rows[i + 1 :]:
            right_names = {right.title, right.stem, *right.aliases}
            right_normalized = normalized_names(right_names)
            right_tokens = name_tokens(right.title or right.stem)

            if left_normalized & right_normalized:
                candidates.append(DuplicateCandidate(left, right, 1.0, "alias cross-match"))
                continue

            union = left_tokens | right_tokens
            if len(left_tokens & right_tokens) < 2 or not union:
                continue
            score = len(left_tokens & right_tokens) / len(union)
            if score >= 0.75:
                candidates.append(DuplicateCandidate(left, right, score, "title token overlap"))
    return candidates


def metadata_link_targets(data: dict, field: str) -> set[str]:
    values = "\n".join(str(item) for item in as_list(data.get(field)))
    return set(wikilink_targets(values))


def normalize_source_url(value: str) -> str | None:
    try:
        parsed = urlsplit(value.strip())
    except ValueError:
        return None
    if parsed.scheme.lower() not in {"http", "https"} or not parsed.netloc:
        return None
    path = parsed.path.rstrip("/") or "/"
    return urlunsplit((parsed.scheme.lower(), parsed.netloc.lower(), path, parsed.query, ""))


def source_identities_for_reference(value, registry_items: dict) -> tuple[set[str], str]:
    """Resolve one source_raw link to canonical work identities, if available.

    A canonical_key groups versions of the same work. Otherwise a canonical URL
    identifies one source. Capture hashes alone identify captured artifacts,
    not independent works, so they remain unresolved for this metric.
    """
    if not isinstance(value, str):
        return set(), "missing"
    targets = wikilink_targets(value)
    if len(targets) != 1:
        return set(), "missing"

    target = targets[0].strip()
    explicit_summary = target.startswith("wiki/sources/")
    explicit_raw = target.startswith("raw/")
    target_name = target.rsplit("/", 1)[-1]
    if target_name.lower().endswith(".md"):
        stem = target_name[:-3]
    elif target_name.lower().endswith(".pdf"):
        stem = target_name[:-4]
    else:
        stem = target_name
    if not stem:
        return set(), "missing"

    if explicit_summary:
        summary_path = ROOT / (target if target_name.lower().endswith(".md") else f"{target}.md")
    else:
        summary_path = ROOT / "wiki" / "sources" / f"{stem}.md"

    summary_meta = read_frontmatter(summary_path) if summary_path.is_file() else {}
    registry_entry = registry_items.get(f"{stem}.md", {})
    if not registry_entry:
        matching_entries = [
            entry for raw_file, entry in registry_items.items() if Path(raw_file).stem == stem
        ]
        if len(matching_entries) == 1:
            registry_entry = matching_entries[0]
    if summary_meta.get("type") == "source-summary":
        key = summary_meta.get("canonical_key")
        if isinstance(key, str) and key.strip():
            return {f"canonical_key:{key.strip()}"}, "canonical"
        url = normalize_source_url(str(summary_meta.get("canonical_url") or ""))
        if url:
            return {f"url:{url}"}, "canonical"
        url = normalize_source_url(str(registry_entry.get("canonical_url") or ""))
        if url:
            return {f"url:{url}"}, "canonical"
        return set(), "unknown"

    raw_candidates = []
    if explicit_raw:
        if target_name.lower().endswith((".md", ".pdf")):
            raw_candidates.append(ROOT / target)
        else:
            raw_candidates.extend((ROOT / f"{target}.md", ROOT / f"{target}.pdf"))
    else:
        raw_candidates.extend((ROOT / "raw" / f"{stem}.md", ROOT / "raw" / f"{stem}.pdf"))
    raw_meta = next((read_frontmatter(path) for path in raw_candidates if path.is_file()), {})
    if raw_meta.get("type") != "raw":
        return set(), "missing"

    source_values = [str(item) for item in as_list(raw_meta.get("source")) if isinstance(item, str)]
    identities = {
        f"url:{url}"
        for source in source_values
        if (url := normalize_source_url(source)) is not None
    }
    status = "canonical" if source_values and len(identities) == len(source_values) else "unknown"
    return identities, status


def independent_source_counts(data: dict, registry_items: dict) -> tuple[int, int, int]:
    identities: set[str] = set()
    unknown_refs: set[str] = set()
    unresolved_refs: set[str] = set()
    for value in as_list(data.get("source_raw")):
        resolved, status = source_identities_for_reference(value, registry_items)
        identities.update(resolved)
        if status == "unknown":
            unknown_refs.add(str(value))
        elif status == "missing":
            unresolved_refs.add(str(value))
    return len(identities), len(unknown_refs), len(unresolved_refs)


def inbound_maps(entity_stems: set[str]) -> dict[str, dict[str, set[str]]]:
    maps: dict[str, dict[str, set[str]]] = {
        name: defaultdict(set)
        for name in (
            "topic_hosts",
            "topic_body_mentions",
            "comparisons",
            "entities",
            "sources",
            "other",
        )
    }

    for path in (ROOT / "wiki").rglob("*.md"):
        if path.name == "lint-report.md":
            continue
        rel = path.relative_to(ROOT).as_posix()
        data, body = frontmatter_and_body(path.read_text(encoding="utf-8", errors="replace"))
        body_targets = set(wikilink_targets(body))

        if "/topics/" in rel and data.get("type") == "topic":
            category = "topic_body_mentions"
            for target in metadata_link_targets(data, "related_entities"):
                if target in entity_stems:
                    maps["topic_hosts"][target].add(rel)
        elif "/comparisons/" in rel and data.get("type") == "comparison":
            category = "comparisons"
            body_targets.update(metadata_link_targets(data, "related_entities"))
        elif "/entities/" in rel and data.get("type") == "entity":
            category = "entities"
            body_targets.update(metadata_link_targets(data, "related_entities"))
        elif "/sources/" in rel and data.get("type") == "source-summary":
            category = "sources"
        else:
            category = "other"

        for target in body_targets:
            if target not in entity_stems or rel == f"wiki/entities/{target}.md":
                continue
            maps[category][target].add(rel)

    return maps


def classify(
    data: dict,
    body_len: int,
    independent_source_count: int,
    topic_host_count: int,
    topic_body_mention_count: int,
    comparison_inbound_count: int,
    entity_inbound_count: int,
    source_inbound_count: int,
    other_inbound_count: int,
) -> tuple[int, str, list[str]]:
    tags = [str(t) for t in as_list(data.get("tags"))]
    tags_lower = {t.lower() for t in tags}
    related_count = len(as_list(data.get("related_entities")))
    is_person = "person" in tags_lower

    score = 35
    reasons: list[str] = []

    if is_person:
        score += 25
        reasons.append("人物/作者类 Entity")
    if independent_source_count >= 2:
        score += 20
        reasons.append("有多个可识别来源身份")
    if topic_host_count > 0:
        score += 25
        reasons.append("已有正式 Topic 承载")
    if comparison_inbound_count > 0:
        score += 15
        reasons.append("被 Comparison 引用")
    if entity_inbound_count >= 3:
        score += 10
        reasons.append("被多个 Entity 引用")
    elif entity_inbound_count >= 1:
        score += 5
        reasons.append("被 Entity 引用")
    if related_count >= 3:
        score += 8
        reasons.append("related_entities 较丰富")
    if body_len >= 1800:
        score += 5
        reasons.append("正文内容较充分")

    score = max(0, min(100, score))

    has_inbound = any(
        (
            topic_host_count,
            topic_body_mention_count,
            comparison_inbound_count,
            entity_inbound_count,
            source_inbound_count,
            other_inbound_count,
        )
    )
    if is_person:
        bucket = "keep-actor"
    elif not has_inbound:
        bucket = "review"
        reasons.append("当前无 Wiki 入链，仅提示人工判断导航需要")
    elif score >= 55:
        bucket = "keep"
    else:
        bucket = "strengthen"

    return score, bucket, reasons


def is_identity_page(data: dict) -> bool:
    """Return whether provenance is supplied by actor identity metadata.

    Person/author pages retain the established identity exception. For named
    non-person actors, require both validation fields and an actor tag, and do
    not exempt a page that already makes an explicit evidence/claim-type
    declaration; that keeps substantive organization pages auditable.
    """
    tags = {str(tag).lower() for tag in as_list(data.get("tags"))}
    if tags & {"person", "author"}:
        return True
    actor_tags = {"organization", "company", "project", "product", "tool"}
    has_validation = bool(data.get("validated_source")) and bool(data.get("validated_at"))
    has_provenance = bool(data.get("evidence_level")) or bool(data.get("claim_type"))
    return has_validation and bool(tags & actor_tags) and not has_provenance


def is_identity_row(row: Entity) -> bool:
    return row.identity_page or bool({tag.lower() for tag in row.tags} & {"person", "author"})


def load_registry_items() -> dict:
    path = ROOT / "state" / "raw-registry.json"
    if not path.is_file():
        return {}
    registry = json.loads(path.read_text(encoding="utf-8"))
    items = registry.get("items", {}) if isinstance(registry, dict) else {}
    return items if isinstance(items, dict) else {}


def audit_entities() -> list[Entity]:
    paths = sorted(ENTITY_DIR.glob("*.md"))
    stems = {p.stem for p in paths}
    inbound = inbound_maps(stems)
    registry_items = load_registry_items()
    rows: list[Entity] = []

    for path in paths:
        data = read_frontmatter(path)
        text = path.read_text(encoding="utf-8", errors="replace")
        independent_source_count, source_identity_unknown_refs, unresolved_source_refs = independent_source_counts(
            data, registry_items
        )
        score, bucket, reasons = classify(
            data,
            len(text),
            independent_source_count,
            len(inbound["topic_hosts"][path.stem]),
            len(inbound["topic_body_mentions"][path.stem]),
            len(inbound["comparisons"][path.stem]),
            len(inbound["entities"][path.stem]),
            len(inbound["sources"][path.stem]),
            len(inbound["other"][path.stem]),
        )
        rows.append(
            Entity(
                stem=path.stem,
                path=path,
                title=str(data.get("title") or path.stem),
                aliases=[str(a) for a in as_list(data.get("aliases"))],
                definition=str(data.get("definition") or ""),
                tags=[str(t) for t in as_list(data.get("tags"))],
                independent_source_count=independent_source_count,
                source_identity_unknown_refs=source_identity_unknown_refs,
                unresolved_source_refs=unresolved_source_refs,
                related_count=len(as_list(data.get("related_entities"))),
                body_len=len(text),
                topic_host_count=len(inbound["topic_hosts"][path.stem]),
                topic_body_mention_count=len(inbound["topic_body_mentions"][path.stem]),
                comparison_inbound_count=len(inbound["comparisons"][path.stem]),
                entity_inbound_count=len(inbound["entities"][path.stem]),
                source_inbound_count=len(inbound["sources"][path.stem]),
                other_inbound_count=len(inbound["other"][path.stem]),
                reasons=reasons,
                score=score,
                bucket=bucket,
                evidence_level=str(data.get("evidence_level") or ""),
                claim_type=str(data.get("claim_type") or ""),
                identity_page=is_identity_page(data),
            )
        )
    return rows


RELATIONSHIP_COLUMNS = (
    "Entity",
    "分数",
    "独立来源",
    "作品身份未确认",
    "无效或不可解析来源目标",
    "正式 Topic 承载",
    "Topic 正文提及",
    "Entity 入链",
    "Source Summary 入链",
    "Comparison 入链",
    "其他入链",
    "原因",
)


def relationship_table_line(row: Entity, issues: list[str] | None = None) -> str:
    reason = ", ".join(issues if issues is not None else row.reasons)
    return (
        f"| [[{row.stem}]] | {row.score} | {row.independent_source_count} | "
        f"{row.source_identity_unknown_refs} | {row.unresolved_source_refs} | {row.topic_host_count} | "
        f"{row.topic_body_mention_count} | {row.entity_inbound_count} | "
        f"{row.source_inbound_count} | {row.comparison_inbound_count} | "
        f"{row.other_inbound_count} | {reason} |"
    )


def render_report(rows: list[Entity]) -> str:
    today = datetime.now().strftime("%Y-%m-%d")
    buckets = defaultdict(list)
    for row in rows:
        buckets[row.bucket].append(row)
    duplicates = duplicate_candidates(rows)

    lines = [
        "---",
        "type: audit-report",
        'title: "Entity 价值审计"',
        f'date: "{today}"',
        "tags:",
        "  - audit-report",
        "  - wiki-maintenance",
        "---",
        "",
        f"# Entity 价值审计 - {today}",
        "",
        "## 概览",
        "",
        "| 分组 | 数量 | 含义 |",
        "|--------|-------|---------|",
    ]
    for bucket in ("keep", "keep-actor", "strengthen", "review"):
        lines.append(f"| {BUCKET_LABELS[bucket]} | {len(buckets[bucket])} | {BUCKET_MEANINGS[bucket]} |")

    lines.extend(
        [
            "",
            "## 增强队列",
            "",
            "该队列按启发式评分排序，提示人工查看现有证据与知识结构；分数不是正确性或证据等级，不要求为增加来源或连接而修改页面。所有入链按唯一来源页面计数；独立来源数按作品身份去重。",
            "",
            "| " + " | ".join(RELATIONSHIP_COLUMNS) + " |",
            "|" + "|".join(["--------"] * len(RELATIONSHIP_COLUMNS)) + "|",
        ]
    )
    for row in sorted(buckets["strengthen"], key=lambda r: (r.score, r.stem)):
        lines.append(relationship_table_line(row))

    provenance_rows: list[tuple[Entity, list[str]]] = []
    for row in rows:
        if is_identity_row(row):
            continue
        issues: list[str] = []
        if not row.evidence_level:
            issues.append("缺 evidence_level")
        elif row.evidence_level not in {"high", "medium", "low"}:
            issues.append(f"非法 evidence_level={row.evidence_level}")
        if not row.claim_type:
            issues.append("缺 claim_type")
        elif row.claim_type not in {"extracted", "synthesized", "mixed"}:
            issues.append(f"非法 claim_type={row.claim_type}")
        if issues:
            provenance_rows.append((row, issues))

    lines.extend(
        [
            "",
            "## Legacy provenance 队列",
            "",
            "该队列是 advisory，不改变 Entity 价值分类，也不作为 wiki-lint blocking。概念 Entity 用 evidence_level / claim_type 标记当前证据身份；已由 validated_source / validated_at 证明身份的 Person/Actor Entity 不进入本表。",
            "",
            "| " + " | ".join(RELATIONSHIP_COLUMNS) + " |",
            "|" + "|".join(["--------"] * len(RELATIONSHIP_COLUMNS)) + "|",
        ]
    )
    for row, issues in sorted(
        provenance_rows,
        key=lambda item: (
            -item[0].topic_host_count,
            -item[0].topic_body_mention_count,
            -item[0].entity_inbound_count,
            -item[0].score,
            item[0].stem,
        ),
    ):
        lines.append(relationship_table_line(row, issues))

    lines.extend(
        [
            "",
            "## 复核队列",
            "",
            "这些 Entity 当前没有被其他 Wiki 页面入链。它们可能是合理的叶节点；本队列只提示人工判断发现路径与独立知识价值，不据此要求添加链接、合并、降级或删除。",
            "",
            "| " + " | ".join(RELATIONSHIP_COLUMNS) + " |",
            "|" + "|".join(["--------"] * len(RELATIONSHIP_COLUMNS)) + "|",
        ]
    )
    for row in sorted(buckets["review"], key=lambda r: (r.score, r.stem)):
        lines.append(relationship_table_line(row))

    unresolved_rows = [
        row for row in rows if row.source_identity_unknown_refs or row.unresolved_source_refs
    ]
    lines.extend(
        [
            "",
            "## 来源身份与目标解析",
            "",
            "作品身份未确认表示目标是有效 Source Summary / Raw，但没有可用于独立来源计数的 canonical_key 或 canonical_url；无效或不可解析表示目标无法解析为 Source Summary / Raw。捕获哈希只识别捕获物，不等同于独立作品身份。",
            "",
            "| Entity | 独立来源 | 作品身份未确认 | 无效或不可解析目标 |",
            "|--------|----------|------------------|--------------------|",
        ]
    )
    for row in sorted(
        unresolved_rows,
        key=lambda r: (-r.unresolved_source_refs, -r.source_identity_unknown_refs, r.stem),
    ):
        lines.append(
            f"| [[{row.stem}]] | {row.independent_source_count} | "
            f"{row.source_identity_unknown_refs} | {row.unresolved_source_refs} |"
        )

    lines.extend(
        [
            "",
            "## 疑似重复队列",
            "",
            "这些候选只用于人工复核；不得自动合并。优先用 aliases 收敛命名，再决定是否改链或合并。",
            "",
            "| Entity A | Entity B | 相似度 | 原因 |",
            "|----------|----------|--------|------|",
        ]
    )
    for candidate in duplicates[:50]:
        lines.append(
            f"| [[{candidate.left.stem}]] | [[{candidate.right.stem}]] | {candidate.score:.2f} | {candidate.reason} |"
        )

    lines.extend(
        [
            "",
            "## 管控规则",
            "",
            "- 本工具只提供人工复核线索。评分、单来源数量或入链数都不是 Entity 有效性的结论。",
            "- 单一来源本身不能作为合并、降级或删除依据；先审查概念边界、来源质量、定义与复用价值。",
            "- 工具、产品、组织名只有在多次复用或具有直接架构重要性时才建立 Entity。",
            "- 只有 Topic.related_entities 表示正式 Topic 承载；Topic 正文提及单独计数，不与正式承载混算。",
            "- Entity 入链、Source Summary 入链、Comparison 入链与其他页面入链分别统计；Source 入链不代表 Topic 整合或独立证据数。",
            "- 独立来源数按 canonical_key 去重，其次按 canonical_url；捕获哈希或无效目标不会被误算为独立作品。",
            "",
            "```bash",
            "python3 tools/entity-audit.py --write-report",
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def report_path() -> Path:
    today = datetime.now().strftime("%Y-%m-%d")
    return ROOT / "docs" / f"entity-audit-{today}.md"


def render_summary(rows: list[Entity]) -> str:
    buckets = defaultdict(list)
    for row in rows:
        buckets[row.bucket].append(row)
    duplicates = duplicate_candidates(rows)

    lines = [
        "Entity 价值审计",
        "=" * 60,
        f"Entity 总数: {len(rows)}",
    ]
    for bucket in ("keep", "keep-actor", "strengthen", "review"):
        lines.append(f"{BUCKET_LABELS[bucket]}: {len(buckets[bucket])}")
    lines.append(f"疑似重复: {len(duplicates)}")
    provenance_count = sum(
        1
        for row in rows
        if not is_identity_row(row)
        and (
            not row.evidence_level
            or row.evidence_level not in {"high", "medium", "low"}
            or not row.claim_type
            or row.claim_type not in {"extracted", "synthesized", "mixed"}
        )
    )
    lines.append(f"Legacy provenance 待复核: {provenance_count}")

    lines.append("")
    lines.append("关系指标（入链按唯一来源页面计数；独立来源按作品身份去重）:")
    lines.append(
        "- 独立来源数分布（不是处置标准）: "
        f"0={sum(row.independent_source_count == 0 for row in rows)}, "
        f"1={sum(row.independent_source_count == 1 for row in rows)}, "
        f"2+={sum(row.independent_source_count >= 2 for row in rows)}"
    )
    lines.append(f"- 正式 Topic 承载: {sum(row.topic_host_count > 0 for row in rows)} Entity")
    lines.append(f"- Topic 正文提及: {sum(row.topic_body_mention_count > 0 for row in rows)} Entity")
    lines.append(f"- Entity 入链: {sum(row.entity_inbound_count > 0 for row in rows)} Entity")
    lines.append(f"- Source Summary 入链: {sum(row.source_inbound_count > 0 for row in rows)} Entity")
    lines.append(f"- Comparison 入链: {sum(row.comparison_inbound_count > 0 for row in rows)} Entity")
    lines.append(f"- 其他 Wiki 入链: {sum(row.other_inbound_count > 0 for row in rows)} Entity")
    lines.append(f"- 作品身份未确认的来源引用: {sum(row.source_identity_unknown_refs for row in rows)}")
    lines.append(f"- 无效或不可解析来源目标: {sum(row.unresolved_source_refs for row in rows)}")
    lines.append("")
    lines.append("无入链复核候选（不表示应合并、降级或删除）:")
    for row in sorted(buckets["review"], key=lambda r: (r.score, r.stem))[:30]:
        lines.append(
            f"- {row.stem} (独立来源={row.independent_source_count}, "
            f"正式 Topic={row.topic_host_count}, Topic 正文={row.topic_body_mention_count}, "
            f"Entity 入链={row.entity_inbound_count}, Source 入链={row.source_inbound_count})"
        )
    return "\n".join(lines)


def print_summary(rows: list[Entity]) -> None:
    print(render_summary(rows))


def main() -> int:
    parser = argparse.ArgumentParser(description="审计 Agentic Work Atlas 的 Entity 价值")
    parser.add_argument("--write-report", action="store_true", help="写入 docs/entity-audit-YYYY-MM-DD.md")
    args = parser.parse_args()

    rows = audit_entities()
    print_summary(rows)
    if args.write_report:
        path = report_path()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_report(rows), encoding="utf-8")
        print(f"\n已写入 {path.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
