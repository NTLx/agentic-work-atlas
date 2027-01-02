# Entity / Topic / Source 关系审计

审计日期：2027-01-02
初始审计基线：`main` / `b23ac48d3c3af2752a8a3d032969088f8a27cf10`
P2 收尾基线：`origin/main` / `76f8bfc7ca606a5e4f4c6062e458d6be63b34ca5`
P2 收尾分支：`maintenance/p2-relationship-finalization`

> 本报告前半部分保留 PR #6 之前的审计快照。下方「P2 最终收尾复核」记录后续校正与最终决策；旧快照中的待办、计数和状态以该节为准。

## 结论摘要

本轮先完成全库结构与关系盘点，并对 Topic 组织能力、Entity 复核队列、Registry 边界和来源引用做了定向内容审查。结论如下：

1. 发现并移除一条明确错误的证据边：`wiki/entities/Agent-Observability.md` 将研究日志 `[[2026-07-15]]` 放进了 `source_raw`。研究日志不是 Raw 或 Source Summary，不能充当来源证据。其余页面内容、日期、Schema、Registry 和工具未修改。
2. 有 3 个当前被正式知识页引用的 Source Summary 没有对应 Registry 记录。它们构成明确的来源登记缺口，涉及 5 条 `source_raw` 引用。原文是否已在 R2 中留存，不能由本次本地扫描证明。
3. Topic 总体已形成跨来源组织结构；全量结构盘点未发现可确认的“纯文章分类”空壳。少数关系表示不一致，例如 Pro-Worker Topic 的 Entity 关系写在正文而不在正式 `related_entities` 元数据中。
4. Entity 价值工具给出 73 个复核候选，但它们均有一条来源且未被 Topic/Comparison 正式承载；这只是筛选条件，不是低价值结论。队列中大多数已有 Entity 引用，当前没有充分证据支持批量合并或删除。
5. `Entity.topics` 在 8 个 Entity 中出现，但不是当前 Schema 定义的字段；其中 1 项目标甚至是 Entity。该问题需要先确认正式关系表达方式，暂不改 Schema 或批量清理。
6. R2 对象没有经过 Cloudflare 认证回读。本报告不将 Registry 中的路径、长度或摘要元数据表述为已独立核验的对象内容或 SHA-256。

## 范围与方法

### 盘点范围

- Entity：412 页
- Topic：38 页
- Source Summary：593 页
- Comparison：21 页
- Raw/Source Registry：592 条记录（452 full、137 index、3 removed）；其中登记为 R2 full 的有 449 条、R2 index 有 16 条

### 使用的项目规范与工具

- `schema/knowledge.md`：Entity、Topic、Source Summary、证据和关系规范
- `schema/compile.md`、`schema/source-summary-template.md`、`schema/frontmatter-spec.md`
- `docs/tooling.md`、`docs/diagnostics.md`
- `tools/wiki-lint.py`、`tools/entity-audit.py`、`tools/compile_registry.py`
- 对全量 frontmatter、Wikilink、Registry 记录做本地关系扫描；逐一检查 38 个 Topic 的结构与来源/Entity 关系，并重点阅读多源综合页、单来源 Topic 及异常关系页
- 对 Entity 运行既有价值审计，并抽查候选的定义、来源数量、入链类型和正文边界

### 证据边界

本轮不是对 593 篇 Source Summary 及其全部原始材料逐条复演。Source Summary 的“结论是否被原文充分支持”只在明确异常和代表性页面上作内容核查；全量统计证明的是引用和结构状态，不等同于完整事实核验。R2 只检查了仓库 Registry 元数据，未调用 Cloudflare 对象接口。若后续整改需要证明某个私有 Raw 的实际内容、对象版本或哈希，必须使用 Cloudflare 插件认证回读后再报告结果。

## 发现与分类

### A. 已修复：研究日志被误登记为原始证据

文件：[wiki/entities/Agent-Observability.md](../../wiki/entities/Agent-Observability.md)

该页原先在 `source_raw` 中包含 `[[2026-07-15]]`，解析目标是 `wiki/research/research-logs/2026-07-15.md`。该日志标注为历史推演/研究记录，不是 Raw 或 Source Summary。`wiki-lint` 当时只检查目标是否存在以及是否被 Registry 标成 removed，因此这个错误链接没有触发 Blocking。

已移除这一条 `source_raw`。页面的其他来源、正文和 `updated` 均未改动。移除后全库扫描未发现其他 `source_raw` 指向非 Raw/Source Summary 的目标。

**建议**：经确认后，在 Lint 中把 `source_raw` 的目标类型校验纳入回归测试。该改动不需要新增 Schema 字段，但需要明确链接兼容范围并检查现有合法 Raw/Source Summary 链接。

### B. 待处理：3 个 Source Summary 未登记到 Registry

以下页面是当前 Source Summary，但未找到对应 Registry `summary_path`：

- `wiki/sources/20250710-metr-early-2025-ai-experienced-os-dev-study.md`：标为 `raw_state: index`，但缺少 index 所需的 `original_raw_file`、`original_body_sha256`、`indexed_at`，且没有 Registry 记录。
- `wiki/sources/20260227-cui-three-field-experiments-ai-coding-productivity.md`：同样标为 `raw_state: index`，缺少上述 index 元数据及 Registry 记录。
- `wiki/sources/20261123-gemini-api-file-slicing.md`：没有 `raw_state`，也没有 Registry 记录。

这些页被以下 5 个正式知识页的 `source_raw` 引用：

- `wiki/topics/AI-Labor-Bottleneck-Shift.md`：METR 与 Cui 两项
- `wiki/topics/Evaluation-Integrity.md`：METR
- `wiki/comparisons/Labor-AI-Empirical-Calibration.md`：Cui
- `wiki/entities/Agentic-Workflow-Token-Efficiency.md`：Gemini API file slicing
- `wiki/entities/Context-Engineering.md`：Gemini API file slicing

这是可复现的 Registry 完整性缺口；现有 `compile_registry.py status` 为 `pending=0`，但该命令主要从 Registry/Raw 方向检查，不会反向发现所有未登记 Source Summary。

**建议**：先核对授权和实际原文留存，再按现有协议逐页决定 Git full、R2 full、index 或保留合法来源索引并注明缺口。对 `index` 记录，必须有可验证的原始对象、原文哈希和登记时间；不可凭现有摘要推造。若私有 R2 原文是唯一可用材料，先取得 Cloudflare 连接并完成认证回读。

已检查 Registry 中的 removed 记录：其中一条旧 Source Summary 路径已删除，但其 `retire_reason` 说明内容迁移到新来源页；这是有记录的退役，不计为当前缺陷。

### C. Topic 组织能力：总体成立，存在元数据与正文关系口径差异

全量结构结果：

- 38 个 Topic 均有 `source_raw`。
- 36 个 Topic 有至少 2 项 `source_raw`；`CEO-Hands-On-AI` 与 `Pro-Worker-AI-and-Labor-Policy` 各有 1 项。
- 37 个 Topic 有非空 `related_entities`。
- Topic frontmatter / 正文共提及 260 个不同 Entity；其中 248 个出现在正式 `related_entities`，另 12 个只在正文出现。

代表性内容检查未显示 Topic 只是来源文章索引：

- `wiki/topics/Verifiable-Agent-Engineering.md`：66 个来源、36 个承载 Entity，正文约 34.8k 字符，围绕验证机制组织多来源证据。
- `wiki/topics/Agent-Security.md`：39 个来源、10 个 Entity，正文约 17.6k 字符，包含威胁边界和工程控制综合。
- `wiki/topics/Organization-as-Agent-Harness.md`：32 个来源、28 个 Entity，围绕组织与 Agent 控制面形成机制综合。
- `wiki/topics/Evaluation-Integrity.md`：33 个来源、6 个 Entity，集中讨论评测有效性、污染和可核验边界。
- `wiki/topics/AI-Management-Mindset-Transfer.md`：虽只有 3 个来源，仍有对照证据、反证、边界及管理/Agent 区分，不是分类目录。
- `wiki/topics/Agentic-AI-Ecosystem.md` 与 `wiki/topics/Building-Effective-Agents.md` 也形成跨来源关系和综合结构。

单来源 Topic 需要区分“来源数量少”和“没有知识组织”：`Pro-Worker-AI-and-Labor-Policy` 没有正式 `related_entities`，但正文组织了 4 个 Entity 和政策维度，研究日志记录其为完整工具包；不应因形式字段空缺直接判为孤立或空壳。`CEO-Hands-On-AI` 有正文结构、外部引用和局限说明，当前主要是 Source/Registry 追溯待核，不是已证实的分类页。

**建议**：保留 Topic 的当前定义。若用户批准关系规范化，可讨论是否仅以 `Topic.related_entities` 作为机器可读承载关系，并逐页把已经存在的正文 Entity 链接补入元数据；这属于知识组织约定变更，不能在本轮审计中自动重写。

### D. Entity 价值与孤立性：73 个复核候选，不等于 73 个问题

`tools/entity-audit.py` 对 412 个 Entity 的当前分类为：

- keep：326
- keep-actor：11
- strengthen：2
- review：73
- merge-or-demote：0
- 工具发现的疑似重复：0

73 个 review 候选的共同触发条件是单一 `source_raw` 且没有 Topic/Comparison 入链。其余关系并不相同：37 个有至少 3 个 Entity 入链，34 个有 1–2 个，只有 2 个没有 Entity 入链；这 2 个是 `Genomic-Reanalysis` 和 `Institutional-Knowledge`，仍有来源或正文关系，不可直接称为全图孤立。队列按证据等级分布为 low 13、medium 52、high 8，说明证据等级和页面价值不能互相替代。

代表性复核点：

- `wiki/entities/Genomic-Reanalysis.md`：主题定义清晰，显式说明 LLM 不是必要条件；正式 `source_raw` 只有 OpenAI rare-disease diagnosis 一项，正文把 Welland et al. 研究标成候选、待正式晋升。建议核实是否补入合法 Source/Registry 记录，不能把待晋升引用计作正式证据。
- `wiki/entities/Institutional-Knowledge.md`：没有 Entity 入链或 Topic 承载，但正文与来源层存在关系，概念本身可复用。建议由 Topic 维护者判断是否需要承载，不建议自动删除。
- `wiki/entities/EnvHarness.md` 与 `wiki/entities/EnvRigger.md`：各只有一个来源且连接较少，但定义是不同机制，当前材料不足以合并。
- `wiki/entities/Agentic-Memory-Dosage.md`、`wiki/entities/Constraint-Infrastructure.md`、`wiki/entities/Three-Layer-Agent-Memory.md` 等页面虽只列单个 Source Summary，却有多个 Entity 入链、具体边界和独立查询价值；source_count=1 不等于低价值或证据不足。
- `wiki/entities/Anthropic-Institute.md`、`wiki/entities/Epoch-AI.md`、`wiki/entities/Google-DeepMind.md` 是组织/行动者页；是否独立保留取决于后续复用和架构价值，不应仅因单源降级。

全库网络盘点未发现无任何 Entity 关系的完全孤立 Entity。139 个 Entity 没有 Topic/Comparison 入链但存在 Entity 网络入链；这体现 Entity 层的连接，不能被解释为 Topic 已经承载。Source-only 入链也是证据关联，不代表 Topic 组织或独立证据数量。

重复检测器报告 0 个候选，但独立 alias 扫描发现一个大小写无关的别名重叠：`wiki/entities/Agentic-RAG.md` 的 `Agentic Retrieval` 与 `wiki/entities/Retrieval-as-a-Subagent.md` 的 `agentic retrieval`。两页定义分别是动态检索策略选择、以及封装为独立工作单元的检索子代理，概念不同，不应合并；建议确认后移除或收窄后一页的宽泛别名，以免 Obsidian 搜索歧义。

### E. 未定义 `topics` 属性：8 个 Entity、10 个值

Schema 当前把 Topic→Entity 承载关系定义在 Topic 的 `related_entities`，没有定义 Entity 的 `topics` 反向字段。实际出现于：

- `wiki/entities/AI-Identity-Bifurcation.md`
- `wiki/entities/AI-Use-Intentionality.md`
- `wiki/entities/Agent-Observability.md`
- `wiki/entities/Augmentation-Trap.md`
- `wiki/entities/Cache-Augmented-Generation.md`
- `wiki/entities/Decision-Centric-Architecture.md`
- `wiki/entities/Evals-as-PRD.md`
- `wiki/entities/Systems-Thinker-Demand.md`

其中 7 个值能在 Topic `related_entities` 找到对应关系；`Agent-Observability.md` 的 `[[Context-Engineering]]` 实际解析为 Entity，而非 Topic。该字段是未定义元数据，且可能被读者当作权威反向关系。

**设计决策待批准**：继续以 Topic 为唯一关系权威并移除 Entity `topics`；或在 Schema 中正式定义双向关系及 lint 一致性规则。第一种改动更小，也贴合当前模型，但会删去已有导航元数据；应先确认再动。

### F. 诊断工具的统计口径有误导风险

`tools/entity-audit.py` 中：

- `source_count` 是 `len(source_raw)`，不是去重后的独立原始来源数，也没有按 Registry source identity 合并版本。
- `graph_in` 包括所有 Wiki 页面入链，因此 Source Summary 引用也会增加它；不能等同于知识整合或证据条数。
- `topic_in` 只统计 Topic `related_entities` 元数据，漏掉 Topic 正文中存在的直接 Entity 链接；Comparison 入链则扫描正文 Wikilink，二者口径不一致。

全库有 248 个正式 Topic 元数据承载 Entity 和 260 个 Topic 页面实际提及 Entity，12 个差异说明 `topic_in=0` 不代表页面完全未被 Topic 正文引用。`docs/diagnostics.md` 已区分知识图谱连接与 Topic/Comparison 整合层，因此应把工具输出名称和计算口径对齐，而非将普通入链解释成独立证据。

Registry 中还存在同一 canonical URL 的不同捕获/载体组合，现有摘要已说明其来源身份相同：

- `wiki/sources/20260728-openai-scientific-computing-agentic-ai.md` 与 `wiki/sources/20260728-openai-scientific-computing-field-report.md`：官方网页与同报告 PDF。
- `wiki/sources/20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing.md` 与 `wiki/sources/20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript.md`：旧索引捕获与完整访谈文本。

当前没有发现某个 Entity/Topic 在同一 `source_raw` 列表中把上述同一来源重复计作两项；这是统计实现的边界风险，不是本轮已发现的重复证据结论。

### G. Source Summary 未被其他页面引用：19 个 active 页面

全量反向链接扫描找到 19 个未被其他 Wiki 页面引用的 active Source Summary（另有 1 个 retired 页面，不列作问题）。其中 18 页仍有指向 Entity/Topic 的出链；`wiki/sources/20261110-martinfowler-long-horizon-agents-durable-execution.md` 没有 Entity/Topic 出链，只连到研究日志。

未入链列表：

- `wiki/sources/2026-eu-ai-act-compliance-autonomous-agents.md`
- `wiki/sources/202602-ai-agent-frameworks-langgraph-crewai-autogen-comparison.md`
- `wiki/sources/20260330-reward-hacking-equilibrium-finite-evaluation.md`
- `wiki/sources/20260605-how-anthropic-uses-claude-gtm-engineering.md`
- `wiki/sources/20260608-connector-observability-directory.md`
- `wiki/sources/20260609-magnetar-ai-analysts.md`
- `wiki/sources/20260617-google-amie-research-arc.md`
- `wiki/sources/20260617-openai-lifescibench.md`
- `wiki/sources/20260624-gemini-3-5-flash-computer-use.md`
- `wiki/sources/20260702-agent-assisted-sglang-development.md`
- `wiki/sources/20260703-fable-field-guide-finding-unknowns.md`
- `wiki/sources/20260709-github-durable-owner.md`
- `wiki/sources/20260811-databricks-genie-grounding-governance.md`
- `wiki/sources/20260822-anthropics-approach-to-teaching-and-learning-ai.md`
- `wiki/sources/20260825-apple-ontological-boundary-negotiation.md`
- `wiki/sources/20260914-ieee-jalapeno-llm-chip-design.md`
- `wiki/sources/20260915-claude-small-business-workflows.md`
- `wiki/sources/20261002-google-provably-private-federated-learning.md`
- `wiki/sources/20261110-martinfowler-long-horizon-agents-durable-execution.md`

未被引用不自动代表无价值或错误：其中一些可能是待综合材料、研究线索或历史依据。建议按内容贡献、授权状态和后续问题逐页裁决；不要只为产生入链而强行加到 Topic。

## 整改规划（待用户确认）

以下是建议顺序。审计报告不授权执行这些后续改动；涉及 Schema、Registry、诊断口径或知识关系约定的项目需先确认设计。

1. **来源登记闭环**：复核 3 个未登记 Source Summary 的授权、原始对象与来源身份；确认 Git/R2/index 的正确存储状态，再按现有协议补 Registry。缺少原文或 R2 授权时保留缺口并请求所需材料，不推造哈希。
2. **来源边目标校验**：为 `source_raw` 增加 Raw/Source Summary 目标类型检查和回归测试，确认现有链接规则后再改 `wiki-lint`。
3. **Topic 承载关系设计**：决定是否保持 Topic `related_entities` 为唯一权威、清理/校正 8 个 Entity `topics` 字段，并是否为正文已存在的 12 个关系补元数据。先写明确迁移规则，再小批量预览。
4. **诊断指标语义**：明确 Entity/Topic/Comparison 的正式入链、正文提及、来源入链和 Registry 去重身份；据此调整 `entity-audit.py` 的名称/说明和测试。不得把 source link 或普通引用数称为独立证据数。
5. **小批量知识关系复核**：先处理 73 个 Entity 复核队列中高影响主题和低证据推断页；逐页决定保留、补正式来源/Topic 承载、澄清边界或后续再审。优先审核 `Genomic-Reanalysis` 与 `Institutional-Knowledge`，但不预设删除或合并。
6. **别名和未入链 Source 复核**：确认 `Agentic Retrieval` 别名是否收窄；对 19 个 Source Summary 做价值/后续研究裁决，只有知识本身支持时才建立关系。

## 验证记录

以下均为本分支本地实际执行结果：

- `uv run python tools/wiki-lint.py`：退出码 0；Blocking 0、Low Evidence 159、Stale Core 7、Tag Warning 124。
- `uv run --with pytest==9.2.0 pytest -q --junitxml=/tmp/opencode/p2-relationship-tests-final.xml`：131 passed。
- `uv run python tools/compile_registry.py status`：pending=0、compiled=592、skipped=0。
- `uv run python tools/entity-audit.py`：Entity 412；复核候选 73；合并/降级 0；工具重复候选 0。
- `bash tools/quartz-local.sh build`：成功；Quartz v5.6.0（版本由仓库脚本固定），解析 1100 个输入文件并生成 3475 个输出文件。
- `git diff --check`：通过。

本轮未改变 Schema、Registry、诊断工具、索引或 Source Summary；仅移除一条错误 `source_raw` 引用并新增本审计报告。CI、PR、合并和部署尚未发生；报告所列 R2 原文未做认证回读。

## P2 最终收尾复核

### 来源身份、原文留存与证据强度

复核确认，`source_raw` 指向 Source Summary 表示证据导航，不表示 Raw 已留存。来源/捕获身份、`evidence_level` 和原文归档状态分别描述不同事实。Registry 仍只登记 `full`、`index`、`removed`；合法且未纳入归档管理的 Summary 可以省略 `raw_state`，但必须给出来源身份、`source_locator` 和「原文未归档」说明，不创建 Registry 条目或归档元数据。这类来源不进入 Raw 归档计数，亦不因未归档而降低其证据等级。

三个待核来源的版本及留存结论：

- **METR**：`20250710-metr-early-2025-ai-experienced-os-dev-study.md` 汇总 [2025-07-10 原始研究](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) 与 [2026-02-24 实验设计更新](https://metr.org/blog/2026-02-24-uplift-update/)；两者均链接官方 URL、作者和定位。官方页面带 METR 版权声明，但该声明本身不能裁定私有留存权限；本项目没有找到明确私有归档许可或授权。Git Raw、Registry 均无对应项；Cloudflare `List Objects` 对完整对象前缀返回 0 个 key。保留为未归档 Summary。
- **Cui 等**：`20260227-cui-three-field-experiments-ai-coding-productivity.md` 区分 [DOI 出版版本](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535)（Published Online 2026-02-27；*Management Science* 72(11), 9408–9420）与作者网站上的 2025 工作论文 PDF。[INFORMS 开放获取政策](https://www.informs.org/content/download/425687/4763331/file/Section-13-%20Publications.pdf#page=45)规定作者可发布 AAM，但不据此推断本项目有权私有保存 VOR 或该工作论文。未发现本项目留存授权、Git Raw、Registry 或 R2 对象；Cloudflare 对完整对象前缀返回 0 个 key。保留为未归档 Summary。
- **Gemini API file slicing**：`20261123-gemini-api-file-slicing.md` 指向 [Google Blog 2026-11-23 发布文](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/)，作者 Rohan Doshi 与 Ben Caine。未发现该页面授予本项目完整原文私有归档的明确许可或授权；Git Raw、Registry 均无对应项；Cloudflare 对完整对象前缀返回 0 个 key。补充了明确未归档说明。

Cloudflare 核验仅为经授权 API 的对象列表查询；三次 `List Objects` 均成功且各自返回空 `result`。没有下载对象字节，因此没有进行对象内容回读或 SHA-256 校验。三个来源均未写入 R2，也未补造 Registry 记录。

### Entity Audit 的 4 个零可识别来源 Entity 与 16 条引用

最新 `entity-audit.py` 统计为 412 Entity：独立来源数 `0=4`、`1=163`、`2+=245`；作品级身份未确认引用 16 条；无效或不可解析目标 0。四个零可识别来源 Entity 是：

- `Collingridge-Dilemma`
- `Dario-Amodei`
- `Frontier-Developer-Obligations`
- `Societal-Resilience`

四者均引用同一个有效 Source Summary：`20260610-ai-exponential-policy.md`。它是个人文章、官方公告与框架笔记构成的历史复合捕获，登记的 `source_identity` 是捕获哈希，而不是一个外部作品身份。因此，工具不将其推算为一条或多条独立作品；这不等于 `source_raw` 目标无效，也不能证明每项主张均充分取证。强行填单一 `canonical_url` 会把多个来源误写成一个作品，本轮未修改该映射。

16 条未确认作品级身份的引用按 6 个 Summary 分组：

| Source Summary | 被引用 Entity 数 | 复核判断 |
|---|---:|---|
| `20260610-ai-exponential-policy.md` | 6 | 个人文章、公告和框架材料的复合捕获，无单一作品身份；保持原样 |
| `20260702-ai-layoffs-reversed.md` | 3 | 企业调查、招聘研究、媒体报道及工会材料的复合摘编；不应以一个作品计数 |
| `20260618-cio-conference-ai-practices.md` | 2 | 18 节会议演讲/圆桌笔记合集，不是单一逐字作品或效果研究 |
| `20260706-goodharts-law-tyranny-of-metrics.md` | 2 | 课程讲读捕获与外部理论补证；未找到可确认的课程永久链接或作品 ID |
| `the-ai-jobs-transition-framework-for-the-eu.md` | 1 | 正文可定位到唯一官方 PDF 和发布页，但结构化 archive identity 仍是 R2 capture hash；现有模型没有独立字段表示 work identity 与 capture identity，本轮不改 Registry 或添加新关系字段 |
| `Agent Memory _ The 5-Layer Playbook.md` | 2 | 单独的本地 PDF 捕获，无可确认外部 canonical URL；捕获身份不自动等于作品身份 |

这 16 条均是可解析的 Source Summary 目标，不是 16 个死链或 16 份独立缺证结论。EU framework 一例存在可见的结构化作品身份缺口，但修复它需要先决定如何区分外部作品身份与归档捕获身份；避免为少数案例扩张 Schema，本轮保留并记录，不将其按单个 capture 冒充 canonical work。

### Topic 关系与规则固化

正式 Topic 承载关系以 `Topic.related_entities` 为唯一声明；Entity 的反向归属从该字段派生，正文 Wikilink 仅表示提及/导航。8 个 Entity 的旧 `topics` 字段已在此前合并变更中核对并移除。当前 Schema 已记录该规则，`wiki-lint` 对新出现的 Entity `topics` 字段报 Blocking，并有回归测试。未新增关系类别或独立索引。

### 实施结果与未改范围

- 三个未归档 Summary 的 `source_raw` 兼容性保持，且不会增加 Raw/Registry 计数。
- Lint 新增未归档 Summary 的身份、定位、明确未归档说明校验；带 `full` / `index` / `removed` 声明的 Summary 必须匹配 Registry，并遵循 `removed/skipped` 的合法生命周期组合。三种状态均有兼容测试。
- 未为 16 条引用批量修改 Entity 或 Source Summary；未提升 evidence level、刷新日期、补造作品身份、创建 Registry、写入 R2 或增加 Source Summary 入链。
- 未强行关联 19 个未入链 Source Summary；未根据 73 个单来源统计降级、合并或删除 Entity。
- 设计仍无独立关系数据库、关系类型系统或新索引层。

本节为本轮最终收尾记录。Cloudflare 核验只调用经授权的对象列表接口；没有下载对象字节，因此没有进行对象内容回读或 SHA-256 校验。

### 最终本地验证

- `uv run --with pytest==9.2.0 pytest tests/test_wiki_lint.py -q`：50 passed。
- `uv run --with pytest==9.2.0 pytest -q`：145 passed。
- `uv run python tools/wiki-lint.py`：退出码 0；Blocking 0、Low Evidence 159、Stale Core 7、Tag Warning 124；Raw 全文计数 452。
- `uv run python tools/compile_registry.py status`：pending=0、compiled=592、skipped=0；Registry 状态仍为 full=452、index=137、removed=3。
- `bash tools/quartz-local.sh build`：成功；仓库脚本固定 Quartz v5.6.0 和 commit `c133b7950103698a4fdeb8262f14642c1523d9da`，解析 1100 个输入并生成 3474 个页面/资源。
- 对本地产物执行与 CI 相同的发布边界和预期页面检查：通过。
- Quartz 的 `npm ci` 报告 4 条依赖安全公告（2 moderate、2 high）；按本轮范围不升级依赖，作为既有独立事项保留。
