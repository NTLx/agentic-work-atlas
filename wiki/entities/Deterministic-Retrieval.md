---
type: entity
title: Deterministic Retrieval
aliases:
  - 确定性检索
  - deterministic retrieval
definition: "在 Agent 工作流中，通过专门设计的工具层、结构化查询和领域规则约束数据获取路径，以提高检索的可重复性、可验证性和领域一致性；确定性机制本身不保证数据或查询结果 100% 正确。"
created: 2026-06-10
updated: 2026-12-31
evidence_level: medium
claim_type: mixed
tags:
  - deterministic-retrieval
  - Context-Engineering
  - science
related_entities:
  - "[[Agent-Harness]]"
  - "[[Context-Engineering]]"
  - "[[Scientific-Discovery-AI]]"
source_raw:
  - "[[20261210-databricks-genie-snomed-industry-ontologies]]"
  - "[[20261211-databricks-instructed-retriever-2-enterprise-search]]"
  - "[[20260608-paving-the-way-for-agents-in-biology]]"
  - "[[20260728-bytebytego-llm-search-integration-depth]]"
  - "[[20260902-bytebytego-rag-translator-model]]"
  - "[[20261202-openrouter-rag-vs-cag]]"
  - "[[20261204-openrouter-agent-memory-designs]]"
---

# Deterministic Retrieval（确定性检索）

## 本体与专用检索的分界：先识别候选，再精确解释语义集合（2026-12）

[[20261210-databricks-genie-snomed-industry-ontologies]]（Solution）把医疗概念 `IS-A` 的**多父级确定性展开**落实为 SQL closure table：在固定 SNOMED 版本下，一旦正确识别 concept ID，`ancestor_closure` 的候选患者集合不应再由 LLM 自由猜测。该有/无本体对照的合成队列 exact-match 为 **63%→86%**，但 Agent 的**自然语言映射到 concept ID**仍有概率误差，返回集合还受 EHR 编码、排除条件及数据质量限制。

[[20261211-databricks-instructed-retriever-2-enterprise-search]]（Training、Finding the right result）处理另一个问题：企业文档、表/dashboard 和 Slack/Jira 候选如何选出真正回答问题的证据。IR-2 专用小模型做 query generation 与 rerank，使用 hard negatives 分辨**词面相近却技术变更不同的 PR**和**活动同名但不包含资格规则的状态页**；该过程仍是概率排序而非确定性 Oracle。合理组合为 `policy/authority filtering → lexical/semantic candidate retrieval → semantic reranking → version / business-ontology constraints → cited answer`。必须按任务类型测覆盖、准确、延迟与权限，不引入第二个独立内容数据库只是为了自称有 Knowledge Graph。


> [!definition] 定义
> **Deterministic Retrieval** 是一种上下文工程（Context Engineering）实践。它主张：Agent 应被赋予能够“无聊地可靠”执行检索任务的特定工具，而不是让模型通过复杂的 Web 界面或模糊的自然语言描述去“撞大运”。

## 关键数据点
- VirBench作者报告六个系统无专用工具的平均准确率16.9%–91.3%，加工具后各系统超过90%、GPT-5.5最高99.7%。不同系统范围端点不是同一模型的配对增益；参见[官方正文](https://www.anthropic.com/research/agents-in-biology)（2026-11-28核对）。
- **生成侧镜像：DoorDash RAG 倒置（07-29）**：DoorDash 搜索把 RAG 用作 guardrail 而非 generator——ANN 检索 top-100 taxonomy 概念，LLM 从列表选取而非生成（"RAG defines the entire output space"），系统只产出设计已知的概念，热门菜品 carousel 触发率约 +30%（[[20260728-bytebytego-llm-search-integration-depth]]）。确定性检索约束"取什么"（输入端），RAG 倒置约束"输出什么"（输出端）——同属"把 LLM 关进无聊可靠的空间"设计家族。

## OpenRouter：精确标识符与全局聚合的确定性路径（2026-12）

[[20261202-openrouter-rag-vs-cag]] 在 3,000 商品合成目录中，Plain RAG 的向量召回无法命中 8 道 SKU 查询；BM25 将正确页面排在首位，Hybrid RAG 因而答对全部 16 道单事实题。另一方面，CAG 在大目录只能答对 4–5/12 道全目录计数题，而 lookup/filter/sort 工具查询在两种模型上答对 40/40。该结果支持按查询类型选择检索：精确 ID/元数据使用关键词或确定性查询，全局聚合使用结构化工具；语义召回不应承担精确数据库查询的全部责任。

## 跨会话事件计数：同一发布方的第二组证据（2026-12）

[[20261204-openrouter-agent-memory-designs]] 把问题从文档聚合推进到跨会话记忆：12 个合成编码会话植入 3 次 staging OOM 失败，同时布置 production 失败与 staging 成功等干扰事件。模型对“staging 部署失败过几次”的回答暴露了确定性查询缺位的两种失败路径——长上下文/向量检索把 production 失败误并入计数（答 4），摘要笔记则丢失数字只留“有过 OOM 失败”（答 unknown）。改用 LLM 维护 append-only JSON 事件日志后，事件措辞跨会话不一致、条数膨胀至 24–79 条，计数反而仅 2/6 正确、总分降至 43/48。作者因此建议由应用代码把可计数事件写入数据库表，Agent 通过查询工具获取计数。该结果与上文 RAG/CAG 目录聚合同向（同属 OpenRouter 实验，非外部独立复现）；前提是“可计数事件”能在写入侧被代码明确识别并去重，查询时才不必靠模型从散文中重算。

## 概率检索的边界

ByteByteGo 对 embedding RAG 的分析提供了本实体的反面边界：向量相似度适合快速缩小候选集，却可能把同主题不同问题、相反的否定、过时版本或不同数字排在一起。确定性检索不能被“语义命中”替代；更稳的组合是概率召回负责覆盖，metadata/版本/权限规则和结构化校验负责把候选集收敛到可用证据。

## 前提与局限性
- **前提**: 需要深度理解目标领域的业务规则（如 virology 中的过滤习惯）。
- **局限**: 构建成本高，需要为不同的垂直领域数据库定制专属工具隧道。
- **确定性不等于绝对正确**: 工具调用路径可以更确定，但上游数据、查询逻辑、版本和领域规则仍可能错误或过时；99.7% 是特定病毒序列检索实验结果，不应外推为 100% 保证。

## 关联概念
- [[Agent-Harness]]
- [[Context-Engineering]]
- gget-virus
- [[Scientific-Discovery-AI]]
