#!/usr/bin/env python3
"""
Agentic Work Atlas 校验与同步门禁。

本脚本保证 LLM Wiki 作为普通 Obsidian/Quartz Markdown 可正常工作：
- 校验 YAML frontmatter 与 ISO 日期字段
- 检测会触发 Obsidian MathJax 的裸露美元符号（raw 原文正文除外）
- 用真实文件校验 wikilink 与 source_raw 目标
- 检查 index.md 统计漂移
- 检查 entity/comparison 必填元数据
- 报告仍缺少摘要覆盖的 raw 文件（历史 raw 编译摘要或同名 source summary 二者满足其一）

用法:
  uv run python tools/wiki-lint.py
  uv run python tools/wiki-lint.py --fix-index
  uv run python tools/wiki-lint.py --write-report
  uv run python tools/wiki-lint.py --fix-index --write-report
  uv run python tools/wiki-lint.py --fix-index --write-report --as-of YYYY-MM-DD
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Iterable
from urllib.parse import urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
WIKI = ROOT / "wiki"
RAW = ROOT / "raw"
INDEX = ROOT / "index.md"
LINT_REPORT = WIKI / "lint-report.md"
RECENT_SUMMARY_TITLE = "## 最近思考结论摘要"
RECENT_SUMMARY_MAX_ROWS = 5

COUNT_LABELS = {
    "Entity 页面": ("entities", WIKI / "entities"),
    "Topic 页面": ("topics", WIKI / "topics"),
    "Comparison 页面": ("comparisons", WIKI / "comparisons"),
    "Raw 文章": ("raw", RAW),
    "Source Summary": ("sources", WIKI / "sources"),
    "Output 作品": ("outputs", WIKI / "outputs"),
    "Research 日志": ("research", WIKI / "research" / "research-logs"),
}

STANDARD_ENTITY_SECTIONS = (
    "## 关键数据点",
    "## 前提与局限性",
    "## 关联概念",
)

DATE_FIELDS = ("published", "created", "updated", "date", "validated_at")
ZERO_WIDTH = ("\ufeff", "\u200b", "\u200c", "\u200d", "\u2060")
TAG_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9]*(?:[-/][A-Za-z0-9]+)*$")
EVIDENCE_LEVELS = {"high", "medium", "low"}
CLAIM_TYPES = {"extracted", "synthesized", "mixed"}
RELATION_PREDICATES = {
    "is_a",
    "part_of",
    "depends_on",
    "enables",
    "contradicts",
    "supersedes",
}


@dataclass(frozen=True)
class Issue:
    category: str
    path: Path
    line: int | None
    message: str
    blocking: bool = True

    def rel(self) -> str:
        return self.path.relative_to(ROOT).as_posix()


def load_compile_registry():
    spec = importlib.util.spec_from_file_location("compile_registry", ROOT / "tools" / "compile_registry.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


COMPILE_REGISTRY = load_compile_registry()


def markdown_files() -> list[Path]:
    files = [INDEX, ROOT / "README.md"]
    files.extend(sorted(RAW.glob("*.md")))
    files.extend(sorted(RAW.glob("*.pdf")))
    files.extend(sorted(WIKI.rglob("*.md")))
    return [p for p in files if p.exists()]


def wiki_link_files() -> list[Path]:
    files = [INDEX]
    files.extend(sorted(WIKI.rglob("*.md")))
    return [p for p in files if p.exists() and p != LINT_REPORT]


def wiki_targets() -> tuple[set[str], set[str]]:
    files = markdown_files()
    stems = {p.stem for p in files}
    rels = {p.relative_to(ROOT).with_suffix("").as_posix() for p in files}
    # Also include raw non-markdown files (e.g. PDFs) as valid source_raw targets
    for p in RAW.iterdir():
        if p.is_file() and p.suffix.lower() != ".md":
            stems.add(p.stem)
    return stems, rels


def frontmatter(text: str) -> tuple[str | None, int]:
    if not text.startswith("---\n"):
        return None, 0
    end = text.find("\n---", 4)
    if end == -1:
        return None, 0
    return text[4:end], text[:end].count("\n") + 1


def load_frontmatter(path: Path) -> tuple[dict, Issue | None]:
    text = path.read_text(encoding="utf-8", errors="replace")
    raw, _ = frontmatter(text)
    if raw is None:
        return {}, None
    try:
        data = yaml.safe_load(raw) or {}
    except yaml.YAMLError as exc:
        return {}, Issue("frontmatter", path, 1, f"YAML 解析失败: {exc}")
    if not isinstance(data, dict):
        return {}, Issue("frontmatter", path, 1, "frontmatter 必须是 YAML mapping")
    return data, None


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    return text


def strip_fenced_code(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def strip_code_preserve_lines(text: str) -> str:
    lines = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            lines.append("")
            continue
        if in_fence:
            lines.append("")
        else:
            lines.append(remove_inline_code(line))
    return "\n".join(lines)


def remove_inline_code(line: str) -> str:
    out: list[str] = []
    in_code = False
    code_ticks = 0
    i = 0
    while i < len(line):
        if line[i] == "`":
            j = i
            while j < len(line) and line[j] == "`":
                j += 1
            run = j - i
            if not in_code:
                in_code = True
                code_ticks = run
            elif run >= code_ticks:
                in_code = False
                code_ticks = 0
            i = j
            continue
        if not in_code:
            out.append(line[i])
        i += 1
    return "".join(out)


def has_bare_dollar(line: str) -> bool:
    in_code = False
    code_ticks = 0
    i = 0
    while i < len(line):
        if line[i] == "`":
            j = i
            while j < len(line) and line[j] == "`":
                j += 1
            run = j - i
            if not in_code:
                in_code = True
                code_ticks = run
            elif run >= code_ticks:
                in_code = False
                code_ticks = 0
            i = j
            continue
        if line[i] == "$" and not in_code and (i == 0 or line[i - 1] != "\\"):
            return True
        i += 1
    return False


def split_wikilink(raw: str) -> str:
    value = raw.replace(r"\|", "|")
    target = value.split("|", 1)[0].strip()
    target = target.split("#", 1)[0].strip()
    if target.endswith(".md"):
        target = target[:-3]
    elif target.endswith(".pdf"):
        target = target[:-4]
    return target.strip("/")


def target_exists(target: str, stems: set[str], rels: set[str]) -> bool:
    if not target:
        return True
    return target in stems or target in rels


def source_raw_target_index() -> dict[str, list[Path]]:
    """Index concrete files by the short and path forms accepted by wikilinks."""
    targets: dict[str, list[Path]] = {}
    for candidate in dict.fromkeys(markdown_files()):
        for key in (
            candidate.stem,
            candidate.relative_to(ROOT).with_suffix("").as_posix(),
        ):
            targets.setdefault(key, []).append(candidate)
    return targets


def source_raw_target_for_registry(
    target: str, registry_by_stem: dict[str, list[tuple[str, dict]]]
) -> tuple[Path | None, bool, bool]:
    """Resolve source_raw to the registered Raw or Source Summary when possible.

    The boolean identifies a removed registry record. Registry storage state is
    needed because Git full sources resolve to Raw while R2 and indexed sources
    resolve to their Source Summary, often sharing the same short link stem.
    """
    basename = target.rsplit("/", 1)[-1]
    entries = registry_by_stem.get(basename, [])
    if len(entries) != 1:
        return None, False, False

    raw_file, entry = entries[0]
    state = COMPILE_REGISTRY.raw_state(entry)
    if state == "removed":
        return None, True, True
    if state == "full" and COMPILE_REGISTRY.raw_storage(entry) == "git":
        expected = RAW / raw_file
    else:
        summary_path = entry.get("summary_path")
        expected = ROOT / summary_path if isinstance(summary_path, str) else None
    if expected is None or not expected.is_file():
        return None, False, True

    expected_target = expected.relative_to(ROOT).with_suffix("").as_posix()
    if target not in {expected.stem, expected_target}:
        return None, False, True
    return expected, False, True


def line_number(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def is_table_separator(line: str) -> bool:
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def check_recent_research_summary(path: Path | None = None) -> list[Issue]:
    """Block research agendas whose recent-summary table exceeds five rows."""

    agenda = path or WIKI / "research" / "research-agenda.md"
    if not agenda.is_file():
        return []

    lines = agenda.read_text(encoding="utf-8", errors="replace").splitlines()
    heading_index = next(
        (index for index, line in enumerate(lines) if line.strip() == RECENT_SUMMARY_TITLE),
        None,
    )
    if heading_index is None:
        return []

    table_started = False
    header_seen = False
    separator_seen = False
    data_rows: list[int] = []

    for index in range(heading_index + 1, len(lines)):
        stripped = lines[index].strip()
        if not table_started:
            if not stripped:
                continue
            if not stripped.startswith("|"):
                break
            table_started = True
        if not stripped or not stripped.startswith("|"):
            break
        if not header_seen:
            header_seen = True
        elif not separator_seen:
            if not is_table_separator(stripped):
                break
            separator_seen = True
        else:
            data_rows.append(index + 1)

    if len(data_rows) <= RECENT_SUMMARY_MAX_ROWS:
        return []
    return [
        Issue(
            "research-summary",
            agenda,
            data_rows[RECENT_SUMMARY_MAX_ROWS],
            "research recent-summary exceeds 5 rows",
        )
    ]


def check_frontmatter_and_dates(paths: Iterable[Path]) -> list[Issue]:
    issues: list[Issue] = []
    iso = re.compile(r"^\d{4}-\d{2}-\d{2}$")

    for path in paths:
        if path.suffix.lower() == ".pdf":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        data, err = load_frontmatter(path)
        if err:
            issues.append(err)
            continue

        raw, _ = frontmatter(text)
        if raw:
            for i, line in enumerate(raw.splitlines(), 2):
                stripped = line.strip()
                if not stripped or stripped.startswith("#"):
                    continue
                value = ""
                if stripped.startswith("- "):
                    value = stripped[2:].lstrip()
                elif ":" in stripped:
                    value = stripped.split(":", 1)[1].lstrip()
                if value.startswith('"') and value.count('"') > 2 and not re.search(r'\\"', value):
                    issues.append(
                        Issue(
                            "frontmatter",
                            path,
                            i,
                            "双引号标量内疑似包含未转义双引号，Quartz/YAML 可能解析失败",
                        )
                    )

        for field in DATE_FIELDS:
            if field not in data:
                continue
            value = data[field]
            if value is None:
                issues.append(Issue("date", path, None, f"{field} 不能为空"))
            elif isinstance(value, (date, datetime)):
                continue
            elif not isinstance(value, str) or not iso.match(value):
                issues.append(Issue("date", path, None, f"{field} 必须为 YYYY-MM-DD: {value!r}"))

    return issues


def check_hidden_chars(paths: Iterable[Path]) -> list[Issue]:
    issues: list[Issue] = []
    for path in paths:
        if path.is_relative_to(RAW):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for char in ZERO_WIDTH:
            pos = text.find(char)
            if pos >= 0:
                issues.append(Issue("hidden-char", path, line_number(text, pos), f"发现隐藏字符 U+{ord(char):04X}"))
    return issues


def check_dollars(paths: Iterable[Path]) -> list[Issue]:
    issues: list[Issue] = []
    for path in paths:
        if path.is_relative_to(RAW):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        in_fence = False
        for i, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            if has_bare_dollar(line):
                issues.append(Issue("mathjax", path, i, "发现裸露 $，需用反引号包裹或反斜杠转义"))
    return issues


def check_wikilinks(paths: Iterable[Path]) -> list[Issue]:
    issues: list[Issue] = []
    stems, rels = wiki_targets()

    for path in paths:
        text = path.read_text(encoding="utf-8", errors="replace")
        # Strip YAML frontmatter — source_raw check already validates those targets
        if text.startswith("---"):
            end = text.find("---", 3)
            if end != -1:
                # Replace frontmatter with blank lines to preserve line numbers
                fm_lines = text[: end + 3].count("\n") + 1
                text = "\n" * fm_lines + text[end + 3 :]
        stripped = strip_code_preserve_lines(text)
        for match in re.finditer(r"!?\[\[([^\]]+)\]\]", stripped):
            raw = match.group(1)
            target = split_wikilink(raw)
            if not target_exists(target, stems, rels):
                issues.append(
                    Issue(
                        "wikilink",
                        path,
                        line_number(stripped, match.start()),
                        f"链接目标不存在: [[{raw}]]",
                    )
                )
    return issues


def as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def check_relations(paths: Iterable[Path]) -> list[Issue]:
    issues: list[Issue] = []
    entity_stems = {p.stem for p in (WIKI / "entities").glob("*.md")}

    for path in paths:
        data, err = load_frontmatter(path)
        if err or not data:
            continue
        if data.get("type") != "entity":
            if "relations" in data:
                issues.append(Issue("relations", path, None, "relations 只允许出现在 type: entity 页面"))
            continue
        relations = data.get("relations")
        if relations is None:
            continue
        if not isinstance(relations, dict):
            issues.append(Issue("relations", path, None, "relations 必须是 mapping"))
            continue
        for pred, targets in relations.items():
            if pred not in RELATION_PREDICATES:
                issues.append(
                    Issue(
                        "relations",
                        path,
                        None,
                        f"非法 predicate: {pred!r}（白名单: {', '.join(sorted(RELATION_PREDICATES))}）",
                    )
                )
            for item in as_list(targets):
                if not isinstance(item, str) or not item.startswith("[[") or not item.endswith("]]"):
                    issues.append(
                        Issue("relations", path, None, f"relations.{pred} 必须是 wikilink 短链接: {item!r}")
                    )
                    continue
                target = split_wikilink(item[2:-2])
                if target not in entity_stems:
                    issues.append(
                        Issue("relations", path, None, f"relations.{pred} 目标必须指向实体 Entity: {item}")
                    )
    return issues


def check_tag_quality(paths: Iterable[Path]) -> list[Issue]:
    issues: list[Issue] = []
    for path in paths:
        data, err = load_frontmatter(path)
        if err or not data:
            continue
        tags = [str(tag) for tag in as_list(data.get("tags"))]
        unique_tags = set(tags)
        if len(unique_tags) > 5:
            issues.append(
                Issue("tag", path, None, f"tags 超过 5 个: {len(unique_tags)} 个唯一标签", blocking=False)
            )
        for tag_text in sorted(unique_tags):
            occurrences = tags.count(tag_text)
            if occurrences > 1:
                issues.append(
                    Issue("tag", path, None, f"重复 tag 声明: {tag_text!r}（{occurrences} 次）", blocking=False)
                )
            if tag_text.startswith("visibility/"):
                continue
            if not TAG_PATTERN.match(tag_text):
                issues.append(Issue("tag", path, None, f"非 kebab-case tag: {tag_text!r}", blocking=False))
    return issues


def check_singleton_tags(paths: Iterable[Path]) -> list[Issue]:
    tag_paths: dict[str, list[Path]] = {}
    for path in paths:
        data, err = load_frontmatter(path)
        if err or not data:
            continue
        page_tags = {
            str(tag)
            for tag in as_list(data.get("tags"))
            if not str(tag).startswith("visibility/")
        }
        for tag_text in page_tags:
            tag_paths.setdefault(tag_text, []).append(path)

    issues: list[Issue] = []
    for tag, owners in sorted(tag_paths.items()):
        if len(owners) == 1:
            issues.append(
                Issue(
                    "tag",
                    owners[0],
                    None,
                    f"一次性 tag 仅出现 1 次: {tag!r}",
                    blocking=False,
                )
            )
    return issues


def check_evidence_schema(paths: Iterable[Path]) -> list[Issue]:
    issues: list[Issue] = []
    for path in paths:
        data, err = load_frontmatter(path)
        if err or not data:
            continue
        evidence_level = data.get("evidence_level")
        if evidence_level is not None and evidence_level not in EVIDENCE_LEVELS:
            issues.append(Issue("evidence", path, None, f"evidence_level 必须为 high/medium/low: {evidence_level!r}"))
        claim_type = data.get("claim_type")
        if claim_type is not None and claim_type not in CLAIM_TYPES:
            issues.append(Issue("evidence", path, None, f"claim_type 必须为 extracted/synthesized/mixed: {claim_type!r}"))
    return issues


def check_low_evidence_pages(paths: Iterable[Path]) -> list[Issue]:
    issues: list[Issue] = []
    for path in paths:
        data, err = load_frontmatter(path)
        if err or not data:
            continue
        if data.get("evidence_level") == "low":
            issues.append(
                Issue(
                    "low-evidence",
                    path,
                    None,
                    f"低证据知识 {path.stem} 需明确证据边界，并区分原始事实、综合判断与推断；高影响结论应补充可靠来源或验证路径",
                    blocking=False,
                )
            )
    return issues


def inbound_wikilink_counts(paths: Iterable[Path]) -> dict[Path, int]:
    path_list = [path.resolve() for path in paths]
    by_stem: dict[str, list[Path]] = {}
    by_target: dict[str, Path] = {}
    for path in path_list:
        by_stem.setdefault(path.stem, []).append(path)
        target = path.with_suffix("").as_posix()
        by_target[target] = path
        try:
            relative = path.relative_to(ROOT).with_suffix("").as_posix()
        except ValueError:
            relative = None
        if relative:
            by_target[relative] = path
        for parent in path.parents:
            if parent.name == "wiki":
                by_target[path.relative_to(parent).with_suffix("").as_posix()] = path
                break

    def resolve_target(target: str, source: Path) -> Path | None:
        normalized = target.replace("\\", "/").strip("/")
        if not normalized:
            return None
        if "/" in normalized:
            exact = by_target.get(normalized)
            if exact:
                return exact
            if normalized.startswith("wiki/"):
                return by_target.get(normalized[5:])
            return None

        candidates = by_stem.get(normalized, [])
        if len(candidates) == 1:
            return candidates[0]
        same_directory = [candidate for candidate in candidates if candidate.parent == source.parent]
        return same_directory[0] if len(same_directory) == 1 else None

    counts: dict[Path, int] = {}
    for path in path_list:
        text = path.read_text(encoding="utf-8", errors="replace")
        stripped = strip_code_preserve_lines(text)
        seen_in_file: set[Path] = set()
        for match in re.finditer(r"!?\[\[([^\]]+)\]\]", stripped):
            target = resolve_target(split_wikilink(match.group(1)), path)
            if target is not None and target != path:
                seen_in_file.add(target)
        for target in seen_in_file:
            counts[target] = counts.get(target, 0) + 1
    return counts


def parse_iso_date(value) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return None
    return None


def check_stale_core_pages(
    paths: Iterable[Path],
    today: date | None = None,
    stale_days: int = 90,
    min_inbound: int = 5,
) -> list[Issue]:
    path_list = list(paths)
    counts = inbound_wikilink_counts(path_list)
    today = today or date.today()
    issues: list[Issue] = []

    for path in path_list:
        if path.name in {"index.md", "lint-report.md", "research-agenda.md"}:
            continue
        data, err = load_frontmatter(path)
        if err or not data:
            continue
        updated = parse_iso_date(data.get("updated"))
        if not updated:
            continue
        age = (today - updated).days
        inbound = counts.get(path.resolve(), 0)
        if age >= stale_days and inbound >= min_inbound:
            issues.append(
                Issue(
                    "stale-core",
                    path,
                    None,
                    f"核心页 {path.stem} 已 {age} 天未更新，入链 {inbound} 条",
                    blocking=False,
                )
            )
    return issues


def check_source_raw() -> list[Issue]:
    issues: list[Issue] = []
    stems, rels = wiki_targets()
    try:
        registry = COMPILE_REGISTRY.load_registry(ROOT)
    except (json.JSONDecodeError, ValueError):
        registry = {"items": {}}
    registry_by_stem: dict[str, list[tuple[str, dict]]] = {}
    for raw_file, entry in registry.get("items", {}).items():
        registry_by_stem.setdefault(Path(raw_file).stem, []).append((raw_file, entry))
    target_index = source_raw_target_index()
    for path in sorted(WIKI.rglob("*.md")):
        data, err = load_frontmatter(path)
        if err or not data:
            continue
        for item in as_list(data.get("source_raw")):
            if not isinstance(item, str) or not item.startswith("[[") or not item.endswith("]]"):
                issues.append(Issue("source_raw", path, None, f"source_raw 必须使用 wikilink 短链接: {item!r}"))
                continue
            target = split_wikilink(item[2:-2])
            if not target_exists(target, stems, rels):
                issues.append(Issue("source_raw", path, None, f"source_raw 目标不存在: {item}"))
                continue
            resolved, removed, has_registry_record = source_raw_target_for_registry(
                target, registry_by_stem
            )
            if removed:
                issues.append(
                    Issue("source_raw", path, None, f"source_raw 引用了已移除 Evidence: {item}")
                )
                continue
            if has_registry_record and resolved is None:
                issues.append(
                    Issue(
                        "source_raw",
                        path,
                        None,
                        f"source_raw 目标与 Registry 存储位置不一致: {item}",
                    )
                )
                continue

            candidates = [resolved] if resolved is not None else target_index.get(target, [])
            if len(candidates) != 1:
                issues.append(
                    Issue(
                        "source_raw",
                        path,
                        None,
                        f"source_raw 目标类型无法唯一解析: {item}",
                    )
                )
                continue

            target_path = candidates[0]
            is_raw_file = target_path.is_relative_to(RAW)
            is_source_summary = target_path.parent == WIKI / "sources"
            if target_path.suffix.lower() == ".pdf" and is_raw_file:
                continue
            target_meta, target_err = load_frontmatter(target_path)
            if target_err or not (
                (is_raw_file and target_meta.get("type") == "raw")
                or (is_source_summary and target_meta.get("type") == "source-summary")
            ):
                actual_type = target_meta.get("type") if target_meta else None
                actual_type = actual_type or "未声明来源类型"
                issues.append(
                    Issue(
                        "source_raw",
                        path,
                        None,
                        f"source_raw 目标必须是 Raw 或 Source Summary，实际为 {actual_type}: {item}",
                    )
                )
    return issues


def check_source_summary_state() -> list[Issue]:
    """Keep source identity, archive state, and evidence navigation distinct."""
    issues: list[Issue] = []
    try:
        registry_items = COMPILE_REGISTRY.load_registry(ROOT).get("items", {})
    except (json.JSONDecodeError, ValueError):
        # Registry consistency reports malformed authority data separately.
        registry_items = {}

    for path in sorted((WIKI / "sources").glob("*.md")):
        data, err = load_frontmatter(path)
        if err or not data or data.get("type") != "source-summary":
            continue

        relative_path = path.relative_to(ROOT).as_posix()
        matching_records = [
            (raw_file, entry)
            for raw_file, entry in registry_items.items()
            if entry.get("summary_path") == relative_path
        ]
        if not matching_records:
            matching_records = [
                (raw_file, entry)
                for raw_file, entry in registry_items.items()
                if Path(raw_file).stem == path.stem
            ]

        if "raw_state" not in data:
            if matching_records:
                issues.append(
                    Issue(
                        "source-summary-state",
                        path,
                        None,
                        "Source Summary 省略 raw_state，但已有 Registry 归档记录",
                    )
                )
                continue

            canonical_url = data.get("canonical_url")
            valid_url = False
            if isinstance(canonical_url, str):
                try:
                    parsed = urlsplit(canonical_url.strip())
                    valid_url = parsed.scheme in {"http", "https"} and bool(parsed.netloc)
                except ValueError:
                    valid_url = False
            source_identity = data.get("source_identity")
            valid_identity = isinstance(source_identity, str) and bool(source_identity.strip())
            locator = data.get("source_locator")
            has_locator = (
                isinstance(locator, str) and bool(locator.strip())
                or isinstance(locator, list)
                and any(isinstance(item, str) and item.strip() for item in locator)
            )
            text = path.read_text(encoding="utf-8", errors="replace")
            if not (valid_url or valid_identity):
                issues.append(
                    Issue(
                        "source-summary-state",
                        path,
                        None,
                        "未归档 Source Summary 必须具有可识别的 canonical_url 或 source_identity",
                    )
                )
            if not has_locator:
                issues.append(
                    Issue(
                        "source-summary-state",
                        path,
                        None,
                        "未归档 Source Summary 必须记录 source_locator",
                    )
                )
            if "原文未归档" not in text:
                issues.append(
                    Issue(
                        "source-summary-state",
                        path,
                        None,
                        "未归档 Source Summary 必须明确说明“原文未归档”",
                    )
                )
            archive_fields = (
                "raw_file",
                "raw_storage",
                "raw_object_key",
                "object_sha256",
                "object_size",
                "body_sha256",
                "original_raw_file",
                "original_body_sha256",
                "indexed_at",
                "status",
                "archived_at",
                "compiled_at",
                "updated_at",
                "retired_at",
                "retire_reason",
            )
            if any(field in data for field in archive_fields):
                issues.append(
                    Issue(
                        "source-summary-state",
                        path,
                        None,
                        "省略 raw_state 的 Source Summary 不得声明 Raw 存储或索引归档元数据",
                    )
                )
            continue

        state = data.get("raw_state")
        if not isinstance(state, str) or state not in {"full", "index", "removed"}:
            issues.append(
                Issue(
                    "source-summary-state",
                    path,
                    None,
                    f"Source Summary raw_state 必须匹配现有 Registry 状态 full/index/removed: {state!r}",
                )
            )
            continue
        if len(matching_records) != 1:
            issues.append(
                Issue(
                    "source-summary-state",
                    path,
                    None,
                    f"Source Summary 声明 raw_state={state}，但 Registry 记录数量为 {len(matching_records)}",
                )
            )
            continue

        raw_file, entry = matching_records[0]
        registry_state = COMPILE_REGISTRY.raw_state(entry)
        registry_storage = COMPILE_REGISTRY.raw_storage(entry)
        summary_storage = data.get("raw_storage", "git")
        registry_status = entry.get("status")
        status_is_valid = registry_status == "compiled" or (
            state == "removed" and registry_status == "skipped"
        )
        if not status_is_valid:
            issues.append(
                Issue(
                    "source-summary-state",
                    path,
                    None,
                    f"Source Summary 声明 raw_state={state}，但 Registry status={registry_status!r} 与该状态不兼容 ({raw_file})",
                )
            )
        if state != registry_state or summary_storage != registry_storage:
            issues.append(
                Issue(
                    "source-summary-state",
                    path,
                    None,
                    f"Source Summary 归档声明与 Registry 不一致: Summary={state}/{summary_storage}, Registry={registry_state}/{registry_storage} ({raw_file})",
                )
            )
        recorded_path = entry.get("summary_path")
        if recorded_path and recorded_path != relative_path:
            issues.append(
                Issue(
                    "source-summary-state",
                    path,
                    None,
                    f"Source Summary 路径与 Registry 不一致: {recorded_path}",
                )
            )

    return issues


def check_entities() -> list[Issue]:
    issues: list[Issue] = []
    for path in sorted((WIKI / "entities").glob("*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        data, err = load_frontmatter(path)
        if err:
            continue

        if "topics" in data:
            issues.append(
                Issue(
                    "entity",
                    path,
                    None,
                    "Entity 不得声明 topics；正式 Topic 承载关系由 Topic.related_entities 派生",
                )
            )

        tags = {str(t) for t in as_list(data.get("tags"))}
        is_person = "person" in tags

        for field in ("title", "aliases", "definition", "source_raw"):
            if field not in data or data[field] in (None, "", []):
                issues.append(Issue("entity", path, None, f"Entity 缺少必填字段: {field}"))

        if is_person:
            for field in ("validated_source", "validated_at"):
                if field not in data or data[field] in (None, "", []):
                    issues.append(Issue("entity", path, None, f"作者 Entity 缺少字段: {field}"))
        else:
            for section in STANDARD_ENTITY_SECTIONS:
                if section not in text:
                    issues.append(Issue("entity", path, None, f"概念 Entity 缺少章节: {section}"))

    return issues


def check_comparisons() -> list[Issue]:
    issues: list[Issue] = []
    for path in sorted((WIKI / "comparisons").glob("*.md")):
        data, err = load_frontmatter(path)
        if err:
            continue
        if "updated" not in data or data["updated"] in (None, ""):
            issues.append(Issue("comparison", path, None, "Comparison 缺少 updated 字段"))
    return issues


def count_md(directory: Path) -> int:
    count = len(list(directory.glob("*.md")))
    if directory == RAW:
        count += len(list(directory.glob("*.pdf")))
    return count


def actual_counts() -> dict[str, int]:
    counts = {key: count_md(path) for _, (key, path) in COUNT_LABELS.items()}
    try:
        registry = COMPILE_REGISTRY.load_registry(ROOT)
    except (json.JSONDecodeError, ValueError):
        return counts  # registry-consistency reports the blocking defect
    counts["raw"] += sum(
        COMPILE_REGISTRY.raw_storage(entry) == "r2"
        and COMPILE_REGISTRY.raw_state(entry) == "full"
        and not (RAW / raw_file).exists()
        for raw_file, entry in registry["items"].items()
    )
    return counts


def check_index_counts() -> list[Issue]:
    issues: list[Issue] = []
    if not INDEX.exists():
        return [Issue("index", INDEX, None, "index.md 不存在")]

    text = INDEX.read_text(encoding="utf-8", errors="replace")
    counts = actual_counts()
    for label, (key, _) in COUNT_LABELS.items():
        match = re.search(rf"\| {re.escape(label)} \| (\d+) 个 \|", text)
        if not match:
            issues.append(Issue("index", INDEX, None, f"索引概览缺少计数行: {label}"))
            continue
        current = int(match.group(1))
        if current != counts[key]:
            issues.append(Issue("index", INDEX, line_number(text, match.start()), f"{label} 计数漂移: index={current}, actual={counts[key]}"))
    return issues


def fix_index_counts(as_of: date | None = None) -> bool:
    text = INDEX.read_text(encoding="utf-8")
    original = text
    counts = actual_counts()

    for label, (key, _) in COUNT_LABELS.items():
        text = re.sub(rf"\| {re.escape(label)} \| \d+ 个 \|", f"| {label} | {counts[key]} 个 |", text)
    today = (as_of or date.today()).isoformat()
    text = re.sub(r"^updated: \d{4}-\d{2}-\d{2}$", f"updated: {today}", text, count=1, flags=re.M)

    if text != original:
        INDEX.write_text(text, encoding="utf-8")
        return True
    return False


def check_registry_consistency() -> tuple[list[Issue], list[Path], list[Path], list[Path], list[dict]]:
    registry_path = ROOT / "state" / "raw-registry.json"
    issues: list[Issue] = []
    if not registry_path.exists():
        issues.append(
            Issue(
                "registry-consistency",
                registry_path,
                None,
                "缺少 authority registry 文件: state/raw-registry.json",
            )
        )
    try:
        registry = COMPILE_REGISTRY.load_registry(ROOT)
    except (json.JSONDecodeError, ValueError) as exc:
        issues.append(Issue("registry-consistency", registry_path, None, str(exc)))
        return issues, [], COMPILE_REGISTRY.raw_files(ROOT), [], []
    recorded_raw_files = set(registry.get("items", {}))
    registry, anomalies, candidates = COMPILE_REGISTRY.reconcile_registry(ROOT, registry=registry)

    compiled: list[Path] = []
    pending: list[Path] = []
    skipped: list[Path] = []

    for raw_path in COMPILE_REGISTRY.raw_files(ROOT):
        if raw_path.name not in recorded_raw_files:
            pending.append(raw_path)
            issues.append(Issue("registry-consistency", raw_path, None, "raw 缺少 registry 记录"))
            continue
        entry = registry["items"].get(raw_path.name)
        if entry is None:
            pending.append(raw_path)
            issues.append(Issue("registry-consistency", raw_path, None, "raw 缺少 registry 记录"))
            continue
        status = entry.get("status", "pending")
        raw_state = entry.get("raw_state", "full")
        if raw_state != "full":
            # reconcile_registry reports the state drift; do not also classify
            # an indexed/retired artifact as pending compilation work.
            continue
        if status == "compiled":
            compiled.append(raw_path)
        elif status == "skipped":
            skipped.append(raw_path)
        else:
            pending.append(raw_path)

    # R2 full records are compiled sources, not missing Git files. The
    # offline gate checks their metadata; authenticated object checks are separate.
    for raw_file, entry in registry["items"].items():
        if (COMPILE_REGISTRY.raw_storage(entry) == "r2"
                and COMPILE_REGISTRY.raw_state(entry) == "full" and not (RAW / raw_file).exists()):
            compiled.append(ROOT / entry["summary_path"])
    for summary in sorted((WIKI / "sources").glob("*.md")):
        meta, err = load_frontmatter(summary)
        if err or meta.get("raw_storage") != "r2":
            continue
        entry = registry["items"].get(summary.name, {})
        if COMPILE_REGISTRY.raw_storage(entry) != "r2":
            issues.append(Issue("registry-consistency", summary, None, "R2 summary 缺少对应 Registry 记录"))

    for anomaly in anomalies:
        issues.append(
            Issue(
                "registry-consistency",
                RAW / anomaly["raw_file"],
                None,
                f"registry 异常: {anomaly['raw_file']} ({anomaly['reason']})",
            )
        )

    for candidate in candidates:
        severity = candidate.get("severity", COMPILE_REGISTRY.candidate_severity(candidate["reason"]))
        issues.append(
            Issue(
                "registry-consistency",
                RAW / candidate["raw_file"],
                None,
                f"需重编译候选: {candidate['raw_file']} ({candidate['reason']})",
                blocking=severity == "blocking",
            )
        )

    return issues, compiled, pending, skipped, candidates


def collect_issues(
    as_of: date | None = None,
) -> tuple[list[Issue], dict[str, int], list[Path], list[Path], list[dict]]:
    paths = markdown_files()
    issues: list[Issue] = []
    issues.extend(check_frontmatter_and_dates(paths))
    issues.extend(check_recent_research_summary())
    issues.extend(check_hidden_chars(paths))
    issues.extend(check_dollars(paths))
    issues.extend(check_wikilinks(wiki_link_files()))
    issues.extend(check_relations(wiki_link_files()))
    issues.extend(check_source_raw())
    issues.extend(check_source_summary_state())
    issues.extend(check_tag_quality(wiki_link_files()))
    issues.extend(check_singleton_tags(wiki_link_files()))
    issues.extend(check_evidence_schema(wiki_link_files()))
    issues.extend(check_low_evidence_pages(wiki_link_files()))
    issues.extend(check_stale_core_pages(wiki_link_files(), today=as_of))
    issues.extend(check_entities())
    issues.extend(check_comparisons())
    issues.extend(check_index_counts())

    registry_issues, compiled, pending, skipped, candidates = check_registry_consistency()
    issues.extend(registry_issues)

    stats = actual_counts()
    stats["raw_compiled"] = len(compiled)
    stats["raw_pending"] = len(pending)
    stats["raw_skipped"] = len(skipped)
    lifecycle_counts = {"full": 0, "index": 0, "removed": 0}
    try:
        registry = COMPILE_REGISTRY.load_registry(ROOT)
    except (json.JSONDecodeError, ValueError):
        registry = {"items": {}}
    for entry in registry.get("items", {}).values():
        raw_state = entry.get("raw_state", "full")
        lifecycle_counts[raw_state] = lifecycle_counts.get(raw_state, 0) + 1
    stats["raw_r2"] = sum(COMPILE_REGISTRY.raw_storage(entry) == "r2" and COMPILE_REGISTRY.raw_state(entry) == "full" for entry in registry.get("items", {}).values())
    stats["raw_r2_index"] = sum(COMPILE_REGISTRY.raw_storage(entry) == "r2" and COMPILE_REGISTRY.raw_state(entry) == "index" for entry in registry.get("items", {}).values())
    stats["raw_full"] = lifecycle_counts.get("full", 0)
    stats["raw_indexed"] = lifecycle_counts.get("index", 0)
    stats["raw_removed"] = lifecycle_counts.get("removed", 0)
    return issues, stats, pending, skipped, candidates


def group_issues(issues: Iterable[Issue]) -> dict[str, list[Issue]]:
    grouped: dict[str, list[Issue]] = {}
    for issue in issues:
        grouped.setdefault(issue.category, []).append(issue)
    return grouped


def md_escape_code(value: str) -> str:
    return value.replace("`", "'").replace("\n", " / ")


def render_report(
    issues: list[Issue],
    stats: dict[str, int],
    pending: list[Path],
    skipped: list[Path],
    candidates: list[dict],
    as_of: date | None = None,
) -> str:
    today = (as_of or date.today()).isoformat()
    blocking = [i for i in issues if i.blocking]
    status = "PASS" if not blocking else "FAIL"
    grouped = group_issues(issues)

    lines = [
        "---",
        "type: lint-report",
        'title: "Agentic Work Atlas Lint 报告"',
        f'date: "{today}"',
        f'status: "{status}"',
        "tags:",
        "  - lint-report",
        "  - wiki-maintenance",
        "---",
        "",
        f"# Agentic Work Atlas Lint 报告 - {today}",
        "",
        f"> [!summary] 状态",
        f"> 门禁: **{status}**",
        f"> 阻断问题: **{len(blocking)}**",
        "",
        "## 统计",
        "",
        "| 类别 | 数量 |",
        "|------|------|",
        f"| Raw 来源 | {stats['raw']} |",
        f"| Raw 已编译 | {stats['raw_compiled']} |",
        f"| Raw 待编译 | {stats['raw_pending']} |",
        f"| Raw 已跳过 | {stats['raw_skipped']} |",
        f"| Raw 全文保留 | {stats['raw_full']} |",
        f"| 其中 R2 全文（离线元数据） | {stats.get('raw_r2', 0)} |",
        f"| Raw 索引化 | {stats['raw_indexed']} |",
        f"| 其中 R2 私有摘录（离线元数据） | {stats.get('raw_r2_index', 0)} |",
        f"| Raw 已移除 | {stats['raw_removed']} |",
        f"| Entity | {stats['entities']} |",
        f"| Topic | {stats['topics']} |",
        f"| Comparison | {stats['comparisons']} |",
        f"| Output | {stats['outputs']} |",
        "",
    ]

    if pending:
        lines.extend(["## 待编译 Raw", ""])
        for path in pending:
            lines.append(f"- `{md_escape_code(path.relative_to(ROOT).as_posix())}`")
        lines.append("")

    if skipped:
        lines.extend(["## 已跳过 Raw", ""])
        for path in skipped:
            lines.append(f"- `{md_escape_code(path.relative_to(ROOT).as_posix())}`")
        lines.append("")

    if candidates:
        lines.extend(["## 需重编译候选", ""])
        for item in candidates:
            lines.append(f"- `{item['raw_file']}` - `{item['reason']}`")
        lines.append("")

    lines.extend(["## 检查项", "", "| 检查项 | 问题数 |", "|--------|--------|"])
    for category in (
        "frontmatter",
        "date",
        "hidden-char",
        "mathjax",
        "wikilink",
        "relations",
        "source_raw",
        "tag",
        "evidence",
        "low-evidence",
        "stale-core",
        "entity",
        "comparison",
        "index",
        "research-summary",
        "registry-consistency",
    ):
        lines.append(f"| `{category}` | {len(grouped.get(category, []))} |")
    lines.append("")

    if issues:
        lines.extend(["## 问题明细", ""])
        for category, items in sorted(grouped.items()):
            lines.extend([f"### {category}", ""])
            for issue in items:
                loc = f"{issue.rel()}:{issue.line}" if issue.line else issue.rel()
                lines.append(f"- `{md_escape_code(loc)}` - `{md_escape_code(issue.message)}`")
            lines.append("")
    else:
        lines.extend(["## 问题明细", "", "未发现阻断问题。", ""])

    lines.extend(
        [
            "## 运行命令",
            "",
            "```bash",
            f"uv run python tools/wiki-lint.py --fix-index --write-report"
            + (f" --as-of {today}" if as_of else ""),
            "```",
            "",
            "*本报告由 `tools/wiki-lint.py` 生成。*",
            "",
        ]
    )
    return "\n".join(lines)


def print_summary(
    issues: list[Issue],
    stats: dict[str, int],
    pending: list[Path],
    skipped: list[Path],
    candidates: list[dict],
) -> None:
    blocking = [i for i in issues if i.blocking]
    print("Agentic Work Atlas Lint")
    print("=" * 60)
    print(
        f"Raw 全文（Git + R2）: {stats['raw']}（全文 {stats['raw_full']}，R2 {stats.get('raw_r2', 0)}（离线元数据），索引 {stats['raw_indexed']}（含 R2 摘录 {stats.get('raw_r2_index', 0)}），"
        f"已移除 {stats['raw_removed']}；已编译 {stats['raw_compiled']}，"
        f"待编译 {stats['raw_pending']}，已跳过 {stats['raw_skipped']}）"
    )
    print(f"Entity: {stats['entities']} | Topic: {stats['topics']} | Comparison: {stats['comparisons']} | Output: {stats['outputs']} | Research: {stats['research']}")
    print(f"阻断问题: {len(blocking)}")

    grouped = group_issues(issues)
    for category in sorted(grouped):
        print(f"- {category}: {len(grouped[category])}")

    if pending:
        print("\n待编译 Raw:")
        for path in pending[:20]:
            print(f"- {path.relative_to(ROOT).as_posix()}")
        if len(pending) > 20:
            print(f"... 另有 {len(pending) - 20} 个")

    if skipped:
        print("\n已跳过 Raw:")
        for path in skipped[:20]:
            print(f"- {path.relative_to(ROOT).as_posix()}")
        if len(skipped) > 20:
            print(f"... 另有 {len(skipped) - 20} 个")

    if candidates:
        print("\n需重编译候选:")
        for item in candidates[:20]:
            print(f"- {item['raw_file']} ({item['reason']})")
        if len(candidates) > 20:
            print(f"... 另有 {len(candidates) - 20} 个")

    if issues:
        print("\n前几个问题:")
        for issue in issues[:30]:
            loc = f"{issue.rel()}:{issue.line}" if issue.line else issue.rel()
            print(f"- [{issue.category}] {loc}: {issue.message}")


def main() -> int:
    parser = argparse.ArgumentParser(description="检查并同步 Agentic Work Atlas")
    parser.add_argument("--fix-index", action="store_true", help="更新 index.md 计数和 updated 日期")
    parser.add_argument("--write-report", action="store_true", help="写入 wiki/lint-report.md")
    parser.add_argument(
        "--as-of",
        default=None,
        help="将报告作为截至该日期 YYYY-MM-DD 的快照生成（默认今天）",
    )
    args = parser.parse_args()

    as_of: date | None = None
    if args.as_of:
        try:
            as_of = date.fromisoformat(args.as_of)
        except ValueError:
            parser.error(f"--as-of 必须是 YYYY-MM-DD，收到: {args.as_of!r}")
    as_of = as_of or date.today()

    if args.fix_index:
        changed = fix_index_counts(as_of=as_of)
        if changed:
            print("已更新 index.md 计数")

    issues, stats, pending, skipped, candidates = collect_issues(as_of=as_of)
    print_summary(issues, stats, pending, skipped, candidates)

    if args.write_report:
        report = render_report(issues, stats, pending, skipped, candidates, as_of=as_of)
        LINT_REPORT.write_text(report, encoding="utf-8")
        print(f"\n已写入 {LINT_REPORT.relative_to(ROOT).as_posix()}")

    return 1 if any(i.blocking for i in issues) else 0


if __name__ == "__main__":
    sys.exit(main())
