---
type: entity
title: Retrieval-as-a-Subagent
aliases:
  - retrieval as a subagent
  - agentic retrieval
  - 检索子代理
definition: "将检索规划、查询、证据充分性评价、有限重试及合并封装为可独立调用的检索工作单元"
created: 2026-07-14
updated: 2026-12-31
evidence_level: medium
claim_type: mixed
tags:
  - architecture
  - context-engineering
  - RAG
related_entities:
  - "[[Agent-Harness]]"
  - "[[Context-Engineering]]"
  - "[[Agent-Loops]]"
  - "[[Deterministic-Retrieval]]"
  - "[[Context-Rot]]"
source_raw:
  - "[[20261211-databricks-instructed-retriever-2-enterprise-search]]"
  - "[[20260713-microsoft-ships-ai-agents-enterprise-scale]]"
---

# Retrieval-as-a-Subagent

## Databricks IR-2：主 Agent 与检索预算/候选重排的解耦（2026-12）

[[20261211-databricks-instructed-retriever-2-enterprise-search]]（Beyond documents、Wide & Deep、Results）描述专用检索小模型作为工具/子代理，统一服务 **workspace assets、documents、enterprise apps**，执行 `query generation → candidate retrieval → dedup/rerank → top-ranked evidence`，避免把大量原始搜索结果倒给主 Agent。**Wide** 在并行路径展开多组查询，**Deep** 在每条路径读前轮结果并生成后续查询，W×D 如 **10×1** 及 **5×2** 只在需要时使用，前者主要扩广度，后者深挖线索。作者自报 Wide 额外延迟约 **0.5 秒**，每多一步 Deep 约 **4 秒**；不同工作负载不保证固定时延。

厂商自定义 IR Search Index（公开和内部测试混合）声称 IR-2 10×1 可接近 Opus 5.5，5×2 达本轮综合最高；但对比模型的 thinking 关闭或降至最低 effort，且没有开放完整再现环境，**不可将图中低价/最高 IR Search Index 说成第三方评审的“全球最好的 RAG”**。重要工程约束是 `retrieval is not authorization`：检索子代理需只读、尊重数据源与用户权限、返回真实引用/版本/不足状态、预算和早停，防止外部返回文本注入高权限命令。LLM WiKi 如评估添加 MCP 检索层应先建立包含同名 PR、旧 Schema、权限缺失和摘要冒充 Raw 的 hard negatives；并和 BM25/路径精确搜索 + metadata 的**低成本 baseline**在相同问题上 A/B 比较。


> [!definition] 定义
> 将检索规划、查询执行、结果充分性评价、有限重试及多源合并封装为一个可独立调用的检索工作单元；可以用Agent、固定流程或混合方式实现，并向调用方明确返回证据与不足。

## 核心机制

一次检索只执行预定查询；迭代检索可根据结果精化查询、选择其他获准来源、去重或合并。经典RAG并不必然是单索引one-shot，也可以有多查询、重排或fallback。对明确单源问题，直接确定性检索往往是更简单的候选方案。结构化无结果/不充分/超预算/源失败状态是接口设计，不自动保证调用方拒答或无幻觉。

## 关键数据点

ByteByteGo 2026-07-13与Microsoft Marco Casalaina访谈（本地Raw）描述Foundry IQ检索子循环及四类IQ上下文服务、MCP入口。其“最清晰生产实现”是访谈评价，不是比较排名。[Microsoft Build 2026官方说明](https://devblogs.microsoft.com/foundry/build-smarter-agents-faster-with-foundry-iq/)区分知识库和部分数据源GA、其他连接器/安全功能preview及Web IQ limited access，不能将所有功能视为同一成熟度或所有IQ直接使用完全相同协议/实现。厂商称相对single-shot RAG召回最多改善54%，未在该公告披露完整口径与样本分布；非通用准确率、费用或端到端业务效果。

## 实施边界

检索与工具发现均可按需执行，但检索工具不自动授权执行工具。源权限、租户范围、数据用途、引用及输出传播需要独立控制；返回内容作为数据而非高权限指令。设有限查询、成本、时间及停止条件，必要时返回部分证据或请求澄清，不能把来源不可访问等同事实不存在。可把[[Deterministic-Retrieval]]作为可靠候选源，按代表性简单/复杂任务比较证据召回、精确率、答案质量、失败原因、延迟及成本，保留独立验收。

## 前提与局限性

2026-11-29完整回读本地访谈Raw及Microsoft Build公告L20–29、58–102，核实官方当前公开的相应历史产品声明；未调用服务、核实际权限、比较所有IQ接口或复算厂商评测，未将宣传性结论升级为实证。high/extracted→medium/mixed（自报设计和综合工程建议），补充官方来源待晋升。

## 关联概念

- [[Agent-Harness]]、[[Context-Engineering]]、[[Agent-Loops]]
- [[Deterministic-Retrieval]] — 可组合的候选检索方式
- [[RAG-vs-LLM-Wiki]] — 不同知识访问方式的取舍
