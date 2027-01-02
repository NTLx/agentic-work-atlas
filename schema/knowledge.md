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

### 人物独立页准入与退役

- **默认不建人物 Entity**：一般文章作者、访谈嘉宾与主持人、产品从业者、单篇观点提供者，只在 Source Summary 的作者/受访者元数据、正文归因或关联概念页中留名；人物知名度、职位、采访频率和被提及次数都不自动构成独立节点价值。
- **准入原则**：人物本身必须具备长期独立查询与追踪价值，并原则上满足下列至少两项：①持续提出重要理论、方法或体系性贡献；②多篇独立来源形成可复核的贡献与观点演化；③其不同贡献跨核心 Topic 形成实质知识桥梁；④其决策、研究与实践具有明确的长期追踪必要性。**重要原始理论提出者**可作为有充分证据支持的例外，不以来源数量机械排除。权威头衔只是来源验证线索，不是独立建档标准。
- **晋升核验**：新人物页写明独立存在的理由，使用可信来源核实身份及关键贡献，维护 `validated_source` / `validated_at`，区分本人自述、第三方证据与可复现结果。单纯重复 Source Summary 中的作者履历和观点不得晋升。
- **退役协议**：首先检查相关 Source、Topic、Entity 中的知识价值与归属，必要时将独有的可复用知识融合回概念/主题页；在原来源保留真实作者、访谈对象和贡献者署名。再清理 `related_entities`、`source_raw`、正文 Wikilink 及其他路径引用，避免死链、悬空 YAML 链接和伪造概念归属。人物页从当前工作树删除而由 Git 历史保留；不得删除其原始来源、真实作品、引用证据或为退役制造占位 Entity。退役后运行确定性检查、审查 diff，并确认原有知识仍可从来源及概念页找回。
- **裁决优先级**：独立知识价值 > 链接数/知名度；历史人物页面即使有多条互引，也要看这些链接是否仅是互相堆叠的元数据。低引用量可作为审查信号，不可单独作为自动删除条件。

## 证据与认识

重要判断明确说明判断、证据、适用边界；可在自然段落中表达，不创建独立 Claim 数据层。引用 Raw / Source Summary 时指出真正的原文位置（章节、页码、时间戳等），同源转载、摘要与 Wiki 转述不算独立证据。推理、类比、Skill 输出不是 Evidence。厂商自述与独立验证不同。

保留现有可选 `evidence_level: high | medium | low` 和 `claim_type: extracted | synthesized | mixed`。high 需要可检查且充分的独立验证/证据或可复核方法，medium 支持有限结论，low 表示不足、不可核验或强推断。页面标签不能替代逐项证据判断。冲突记录各方证据、时间、对象和条件；新证据推翻旧认识时明确修正，不掩盖不确定性。日期准确、重要时效事实回查权威来源。

## 页面格式

保持现有文件路径与类型，不批量重命名历史页。Raw 和 Source Summary 使用同 stem；新概念、主题、对比采用 kebab-case（现有专名与历史文件兼容）。Frontmatter 使用有效 YAML；中文正文，原文专名不改。日期字段 YYYY-MM-DD；知识正文改变时更新 updated。

Entity 保留 type、title、aliases、definition、created、updated、tags、source_raw；概念页的标准章节为「关键数据点」「前提与局限性」「关联概念」。作者页使用真实权威来源验证身份，保留 validated_source / validated_at。Topic、Comparison、Output 使用既有类型与元数据，Comparison 必须有 updated。Research 格式见 [[research]]。

Source Summary 保留 type: source-summary、title、created、updated、tags、canonical_url（无单一真实 URL 时使用 source_identity）、可回溯原文的 source_raw 或 R2/兼容索引元数据、适用的证据等级与来源定位。证据身份说明来源或捕获物是什么，`evidence_level` 描述证据支持强度，`raw_state` 仅描述原文留存状态；三者不可互相推断。合法来源可以只保留 Source Summary 作为来源定位和证据导航，不要求原文一定归档。此类 Summary 省略 `raw_state`，必须记录真实来源身份、`source_locator` 和明确的「原文未归档」说明，不得填写虚假的哈希、存储位置或归档状态，也不进入已归档 Raw 计数。稳定知识页可以用 `source_raw` 引用这类 Summary，但该引用不表示 Raw 已留存。已有自动化 lineage 原样记录，不猜造。正文建议依照编译认知活动组织，不规定标题数或篇幅。历史 index 的 original_body_sha256 若只是登记记录/摘录的哈希，明确说明，不冒充完整正文。

## Obsidian 与 Quartz

本库以 Obsidian Flavored Markdown 为知识载体，Quartz 是 Web 派生视图；双向链接体验必须保持。

- 内部页面用真实文件名 Wikilink，显示别名用 `[[Agent-Harness|Agent Harness]]`；aliases 便于发现，不是目标文件名。表格中的管道需要转义。可按需链接标题或块，但必须同时检查目标与渲染兼容性。
- 使用有语义的自然链接和相关页面关系；Obsidian / Quartz 从出链派生反向链接，不为制造双向关系机械复制 A→B 与 B→A。
- 正式 Topic 承载关系只由 Topic frontmatter 的 `related_entities` 声明；Entity 的 Topic 归属从这些声明派生，不在 Entity 上维护反向 `topics`。正文 Wikilink 只表示提及或导航，不自动构成正式承载关系。
- 保持 related_entities；已有可选 relations 仅限 Entity → Entity，predicate 为 is_a、part_of、depends_on、enables、contradicts、supersedes。仅在方向有实质推理价值时使用，不强制扩张。
- 标签用于跨页面导航，优先搜索并复用已有语义等价标签；采用小写 kebab-case（保留 visibility/ 控制标签），通常不超过 5 个。避免单复数、缩写与全称、近义词造成重复分类；只有具有明确跨页面检索价值的新主题才新增标签。不为消除一次性标签警告而制造无意义引用或标签。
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

Source Summary 使用 `type: source-summary`、同 stem 文件名、`canonical_url` 或 `source_identity` 与来源定位。合法但未纳入归档管理的 Summary 省略 `raw_state`，须有可识别来源身份、`source_locator` 和明确的「原文未归档」说明；不创建 Registry 项、不填写归档元数据。Git `full` 的 summary 使用单条 `source_raw: ["[[原文文件名]]"]`；R2 `full` 的 summary 使用 `raw_storage: r2`、同 stem 与 canonical URL 或 source_identity 关联 Registry，省略指向不存在的本地 Raw 的 source_raw，不重复存放对象地址和哈希；`index`（缺少可保存的原文全文的历史或例外来源）移除失效的 `source_raw`，必须记录 `original_raw_file`、`original_body_sha256`（与 Registry 一致）、`indexed_at` 与 canonical URL 或 source_identity；有私有摘录存档时同时标注 `raw_storage: r2`，不得计入全文；`removed` 保留退役原因，不再作为独立证据。稳定页的 `source_raw` 使用不含路径的来源文件名短链接，Git `full` 对应 Raw，R2 `full` 与 `index` 对应同名 Source Summary（R2 通过 Registry 按需认证读取）；未归档 Summary 也可作为证据导航目标，但不意味着 Raw 已留存；不得继续引用 removed 来源作为 Evidence。Raw frontmatter 使用 `type: raw`、`source`（真实 URL、来源标签或来源列表）、可知的 `author` / `published`、`created` 与 tags。作者存在验证 Entity 才使用真实链接，否则纯文本。Raw 保留格式与捕获范围见 [[compile]]。
