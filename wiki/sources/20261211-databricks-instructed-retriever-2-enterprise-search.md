---
type: source-summary
title: "Instructed-Retriever-2: frontier-quality search across enterprise data"
canonical_url: "https://www.databricks.com/blog/instructed-retriever-2-frontier-quality-search-across-enterprise-data"
author: "The Databricks AI Research Team"
published: 2026-12-11
created: 2026-12-31
updated: 2026-12-31
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - RAG
  - context-engineering
  - enterprise-ai
source_locator:
  - "Beyond documents：Workspace assets / content / external enterprise apps"
  - "Training：ontology-generated realistic questions、hard negatives、compact fine-tuning and IFEval"
  - "Wide & Deep：W×D 并行广度、顺序深度与 reranking"
  - "Results：IR Search Index、对比思考设置、10×1 与 5×2"
  - "Finding the right result：same words wrong diff / status update instead of rules"
  - "Serving：推理执行优化与成本时延"
---

# Databricks Instructed-Retriever-2：把 Agent 检索独立为专用、可控制算力的服务

## 产品与核心架构

[Databricks 2026-12-11 官方研究文章](https://www.databricks.com/blog/instructed-retriever-2-frontier-quality-search-across-enterprise-data)提出专门优化的 Instructed-Retriever-2（IR-2），作为主 Agent 的检索工具/子代理：执行 **query generation + candidate retrieval + reranking**，然后把**少量已排好序的证据**交给主 Agent，而非将 Slack/Jira/文档/元数据数百条原始命中直接塞进主 Agent 上下文。检索服务覆盖三种数据域：① workspace assets（表、dashboard、Genie Agent）；② documents（含表格/图的半结构化内容，配合 `ai_prep_search` 预处理）；③ enterprise apps（Slack、Jira、Confluence、Google Drive 等，经连接器/MCP 获取）。该模型已被厂商称部署在 Genie Agents 与 Genie One，用量达每天数十亿 token；未公开独立运行账本、真实不同客户 SLA/访问错误率及训练权重，不据此推断可本地 self-host。

该问题和普通 RAG 的区别不在“是否用了向量库”而在**谁分配检索预算，谁识别真正相关的结果，哪些数据会传到主模型**。专用检索模型可能比大型生成模型更便宜更快；但检索后的权限、原始来源可信度、答案引用、最终动作授权仍是独立控制层。

## 训练：一套有限混合数据教会三个领域的检索

Databricks 把 **query generation**（依据自然语言意图和可检索元数据创建多样查询）与 **reranking**（区分真正能回答问题的文档和标题相似但问题不同的 hard negatives）作为主要技能。Workspace 和 enterprise apps 缺少真实公开训练数据，所以先从企业意图和主题的**通用 ontology**合成问题，再用 discriminator 筛选真实且有挑战性的样本；配合小规模高质量混合训练，缓解多个领域之间的互相遗忘及模型基本 instruction following 的回退。厂商声称其训练后 **IFEval 与基座模型分数接近且差异处于置信区间**；这只能支持某个通用遵循指令指标未显著下降，不能证明所有模型原有能力都未退化。文章未提供权重、全部数据、污染排除、外部审计和完全可复现脚本。

**对比已存知识**：[[Deterministic-Retrieval]] 用专用规则/工具固定可准确查询的对象；IR-2 则针对**仍需语义判断的候选排序**训练模型，尤其考虑不同数据域的 metadata 和语言不一致。混合架构可以先用访问权限约束数据源，语义 search 扩展候选，再以领域规则或经过基准验证的 reranker 排序，不应把两者混为“完全确定性检索”。

## Wide & Deep：在搜索层做独立的 test-time scaling

**Wide**：一次生成多组查询同时对不同候选路径搜索，增加 coverage，理论上延迟接近最大分支耗时而非路径数之和，但会增加并发 API/算力成本；文章 FAQ 自报通常额外约 **0.5 秒**。

**Deep**：每一并行路径根据已检索结果追加后续查询，例如第一轮发现真实服务名称或项目标识后再搜，适合名称/版本/权限/暗号分散的证据；文章 FAQ 自报**每次额外深度约 4 秒**。最终把所有已执行步骤的命中合并、去重并 rerank。示例 W×D=3×4，部分分支在第 2、3、4 步自行终止，而非固定 12 次完整查询。模型主要以 `query rewriting + iterative recall + hard negative rerank` 改善结果，**无必要对每道简单问题都使用 5×2 或 10×1**。

**停止条件（本库综合）**：采用源访问控制、W/D 上限、预算、证据已足够的早停策略；区别未命中、权限拒绝、查询超预算、版本过旧和数据连接失败。检索子代理只返回证据及位置，不能因此获得执行或写权限；共享结果进入上下文时仍需防 prompt injection。

## 评测口径：自报领先，不是独立“最佳检索模型”结论

Databricks 用**公开 + 内部** benchmark（覆盖三种数据域）组成自定义 **IR Search Index**，平均多个任务上的 query generation 与 reranking 质量；厂家称：
- IR-2 **single-pass** 比 GLM-5.3、GPT-6 Luna、Claude Sonnet 5、Qwen3.8-27B、Claude Haiku 5.5 等轻量/高效模型在其 IR 指数上更高且延迟约其一半或更低。
- **10×1**（十条广度、单步）达到 Claude Sonnet 5.5 / Opus 5.5 附近、优于 GPT-6.2 Sol；作者称比 Opus 与 Sol 快 **1.6–2 倍**，按其估价每次查询成本更低。
- **5×2**（五路广度、两步深度）在这次测试中得到**最高综合 IR Search Index**，并领先 Opus 5.5、Sol 于 enterprise/workspace 两域。**Content search 得分 58.8**，仅比 Opus 和 Sol 低约 0.2，比 Gemini 4 Neon 低约 1.1；这恰好说明“所有域都绝对第一”不成立。
- 比较时对有 thinking 的模型**关闭思考或采用最低可用 effort**。因此结果**不能等价于同算力、同推理预算、同数据/工具权限条件下的全面 frontier 模型比较**。IR Search Index 是厂商定义，且混合内部数据、延迟硬件、并发、成本计价细节不是全部可重复；尚无第三方独立验证。
- IFEval 接近基座不证明其他语言、复杂推理或多工具动作性能无退化。

**重要纠偏**：厂商图表里的“低成本”是其测试与价格模型下的**每次搜索调用成本**，不是跨工具、索引预处理、数据治理、缓存失效、API 限额与最终答案全成本。IR index 仅度量检索环节，无法推导无幻觉率或 Agent 的端到端业务成功率。

## 失败案例：检索“几乎对了”比检索不到更隐蔽

**Same words, wrong diff**：用户问 function/tool invocation tracking rollout/kill switch，多个其他模型排在前面的 PR 描述的是**model request tracking**；该 PR 一样有 rollout 百分比和 kill switch，词汇高度重合却是不同技术变更，导致模型凭错 PR 回答。IR-2 则将真正含 function-call telemetry 的 PR 放首位（原文 Finding the right result / Same words, wrong diff）。

**A status update instead of the rules**：用户想判定“补齐用户未买齐唱片”的促销资格，多个模型把与该活动同名的**状态更新页**排第一，只有没有重复营销措辞的内部**资格规则文档**能判断用户评分 tier 不构成资格门槛。IR-2 在举例的候选集合中将规则页排首位。上述是供应商精选的两个 case studies，不是随机统计失败频率；其关键警示是 **lexical overlap、项目相同、看似完整的答案均不代表检索到了正确的 authoritative evidence**。

**跨项目可迁移机制**：LLM WiKi 中 `source-summary`、`entity`、`topic` 与 `schema` 可能使用同一关键词，但其**权威性与事实责任不同**：追溯原文章/原始数据，优先 Raw/一手报告；查询“当前系统应怎么做”则优先 live schema/执行配置；讨论概念/经验则选择经过证据治理的 Topic/Entity，而不是单纯靠 Embedding 与题目词面最相近。

## 对 LLM WiKi 的直接架构启示（本库推导，未改架构）

现有 LLM WiKi Markdown + Registry + Obsidian/Quartz 负责内容与声明性语义；若未来跨规模加入知识 MCP 或检索层，**先评测简单 baseline（文件路径/精确匹配 + metadata + 本体/links + BM25/向量候选）**，再判断是否需要 IR-2 类专用检索子代理。合理分工是：
`intent → authorized source selection → parallel/iterative search when needed → metadata/version/authority checks → dedup/rerank → cited evidence with sufficiency status → main Agent reasoning`。
保留失败/歧义与超预算状态和原文定位；为每种用户任务建立 golden questions 与 hard negatives（同名不同版本、旧版 Schema、摘要冒充原文、Title 近似但政策不同、权限无法访问）。按 `evidence recall, citation support, correctness, latency, cost, access violations` 比较；只有当增益**显著且可重复**，才值得引入检索模型基础设施及额外运维层。

关联 [[Retrieval-as-a-Subagent]]、[[Deterministic-Retrieval]]、[[Enterprise-Ontology-Application]]、[[20261210-databricks-genie-snomed-industry-ontologies]]、[[Evaluation-Integrity]]、[[RAG-vs-LLM-Wiki]]。**不应把使用 Databricks 商业托管检索模型当成建立自托管 MCP 的前提条件**。
