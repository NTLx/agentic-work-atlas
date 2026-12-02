---
title: "知识结构与 Obsidian 规范"
type: schema-subdoc
---

# 知识结构与 Obsidian 规范

## 页面职责

- Raw：原始材料的长期文本副本，不保存 Agent 分析。
- Source Summary：来源的深度解读与证据地图，而非原文替代品。
- Entity：可独立理解、查询、复用的概念、方法或重要 Actor。
- Topic：围绕问题组织多源机制、边界、冲突和综合判断。
- Comparison：解释具有真实比较价值的对象、区别及选择条件。
- Research：尚未充分验证的问题、假说、证据缺口与研究记录。
- Output：面向实际读者或任务的知识应用；不自动成为事实源。

优先补充已有页面。新 Entity 至少具备两项独立信号：多源复用、主题承载、稳定概念、冲突整合、高查询价值、经验证的 Actor 价值。单篇内部细节、偶然提及、同义术语通常留在来源或既有页。合并/降级必须保留有价值内容、修复全部依赖并可从 Git 恢复；入链少不是删除的充分条件。

## 证据与认识

重要判断明确说明判断、证据、适用边界；可在自然段落中表达，不创建独立 Claim 数据层。引用 Raw / Source Summary 时指出真正的原文位置（章节、页码、时间戳等），同源转载、摘要与 Wiki 转述不算独立证据。推理、类比、Skill 输出不是 Evidence。厂商自述与独立验证不同。

保留现有可选 `evidence_level: high | medium | low` 和 `claim_type: extracted | synthesized | mixed`。high 需要可检查且充分的独立验证/证据或可复核方法，medium 支持有限结论，low 表示不足、不可核验或强推断。页面标签不能替代逐项证据判断。冲突记录各方证据、时间、对象和条件；新证据推翻旧认识时明确修正，不掩盖不确定性。日期准确、重要时效事实回查权威来源。

## 页面格式

保持现有文件路径与类型，不批量重命名历史页。Raw 和 Source Summary 使用同 stem；新概念、主题、对比采用 kebab-case（现有专名与历史文件兼容）。Frontmatter 使用有效 YAML；中文正文，原文专名不改。日期字段 YYYY-MM-DD；知识正文改变时更新 updated。

Entity 保留 type、title、aliases、definition、created、updated、tags、source_raw；概念页的标准章节为「关键数据点」「前提与局限性」「关联概念」。作者页使用真实权威来源验证身份，保留 validated_source / validated_at。Topic、Comparison、Output 使用既有类型与元数据，Comparison 必须有 updated。Research 格式见 [[research]]。

Source Summary 保留 type: source-summary、title、created、updated、tags、canonical_url（无单一真实 URL 时使用 source_identity）、可回溯原文的 source_raw 或 R2/兼容索引元数据、适用的证据等级与来源定位。已有自动化 lineage 原样记录，不猜造。正文建议依照编译认知活动组织，不规定标题数或篇幅。历史 index 的 original_body_sha256 若只是登记记录/摘录的哈希，明确说明，不冒充完整正文。

## Obsidian 与 Quartz

本库以 Obsidian Flavored Markdown 为知识载体，Quartz 是 Web 派生视图；双向链接体验必须保持。

- 内部页面用真实文件名 Wikilink，显示别名用 `[[Agent-Harness|Agent Harness]]`；aliases 便于发现，不是目标文件名。表格中的管道需要转义。可按需链接标题或块，但必须同时检查目标与渲染兼容性。
- 使用有语义的自然链接和相关页面关系；Obsidian / Quartz 从出链派生反向链接，不为制造双向关系机械复制 A→B 与 B→A。
- 保持 related_entities；已有可选 relations 仅限 Entity → Entity，predicate 为 is_a、part_of、depends_on、enables、contradicts、supersedes。仅在方向有实质推理价值时使用，不强制扩张。
- 合理使用 YAML properties、tags、Callout（如 `> [!note]`）、Markdown 表格、代码块、公式等。复杂嵌入、块链接和插件专属语法先确认 Quartz 支持；不依赖仅 Obsidian 插件可运行的内容。金额等非公式美元符号用代码或转义处理。
- Source Summary 是公开知识页的证据导航，Raw 不属于 Web 发布面；不得使用 transclusion 将 Raw、Research 日志、Schema 或运行状态引入公开页面。
- 检查 Wikilink、别名、YAML、渲染及公开范围。图谱、搜索、目录、反向链接由当前 Quartz 配置生成，不创建第二份图谱事实源。

确定性校验见 [[audit]]。示例（现有命名、字段、类型兼容）：

```yaml
---
type: entity
title: "Agent Harness"
aliases:
  - Agent Harness
definition: "概念的一句话定义"
created: 2026-12-01
updated: 2026-12-01
tags:
  - agent
related_entities:
  - "[[Context-Engineering]]"
source_raw:
  - "[[来源文件名]]"
---
```

Source Summary 使用 `type: source-summary`、同 stem 文件名、`canonical_url` 或 `source_identity`、`raw_state` 及来源定位。Git `full` 的 summary 使用单条 `source_raw: ["[[原文文件名]]"]`；R2 `full` 的 summary 使用 `raw_storage: r2`、同 stem 与 canonical URL 或 source_identity 关联 Registry，省略指向不存在的本地 Raw 的 source_raw，不重复存放对象地址和哈希；`index`（缺少可保存的原文全文的历史或例外来源）移除失效的 `source_raw`，必须记录 `original_raw_file`、`original_body_sha256`（与 Registry 一致）、`indexed_at` 与 canonical URL 或 source_identity；有私有摘录存档时同时标注 `raw_storage: r2`，不得计入全文；`removed` 保留退役原因，不再作为独立证据。稳定页的 `source_raw` 使用不含路径的来源文件名短链接，Git `full` 对应 Raw，R2 `full` 与 `index` 对应同名 Source Summary（R2 通过 Registry 按需认证读取）；不得继续引用 removed 来源作为 Evidence。Raw frontmatter 使用 `type: raw`、`source`（真实 URL、来源标签或来源列表）、可知的 `author` / `published`、`created` 与 tags。作者存在验证 Entity 才使用真实链接，否则纯文本。Raw 保留格式与捕获范围见 [[compile]]。
