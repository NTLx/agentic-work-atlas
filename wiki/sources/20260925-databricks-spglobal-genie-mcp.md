---
type: source-summary
title: "From Data to Dialogue: How S&P Global Energy Made Its Structured Data Estate Conversational with Databricks Genie Agents and MCP"
canonical_url: "https://www.databricks.com/blog/data-dialogue-how-sp-global-energy-made-its-structured-data-estate-conversational-databricks"
raw_state: index
original_raw_file: "20260925-databricks-spglobal-genie-mcp.md"
original_body_sha256: "1097ae46d403d1aa54452c52fef255b28b42dc3eb34cf2c1d5679a48719ca751"
indexed_at: "2026-09-28T16:34:39+08:00"
created: 2026-09-28
updated: 2026-11-28
tags:
  - source-summary
  - agentic-analytics
  - mcp
  - semantic-layer
  - enterprise-data
evidence_level: medium
claim_type: mixed
source_locator:
  - "The challenge: Structured data is easy to store, hard to converse with"
  - "The architecture: Genie Agents as the semantic layer, MCP as the contract"
  - "Layer 1: SMEs curate one Genie Agent per dataset group"
  - "Layer 2: Every Genie Agent is automatically an MCP server"
  - "Layer 3: Composing group Genie Agents into commodity bundles with a FastMCP proxy"
  - "What changed for the business"
  - "Lessons learned and best practices"
---

# From Data to Dialogue

> Databricks/S&P Global Energy，2026-09-25，厂商与客户共同案例。架构自述可定位；收益和治理未经独立实测，evidence medium。

## 编译摘要

以数据组为粒度，SME选择native或Lakehouse Federation表，维护定义、字段说明、可信资产和SQL例子，创建窄范围Genie Agent；不是所有行业必须一Agent一数据组。联邦查询减少新ETL，不能由此保证无缓存、网络传输、源负载、性能或身份传播问题。

每个Genie Agent暴露managed MCP，原文描述genie_query_space提交自然语言查询、genie_poll_response以conversation/message ID轮询结果及SQL。实际运行依版本、认证、资源端授权、SQL warehouse与任务生命周期；返回ID并不授予读取他人结果权限，超时与取消不等价。作者通过FastMCP proxy组合多个数据组endpoint，prefix命名空间，LLM选择路由或fan-out并综合结果。原代码为illustrative snippet，查询工具名称示例有query_space/query_agent差异，不作为当前可直接运行接口；无部署代理/auth实测。

Unity Catalog权限、native/federated治理及审计为作者所述设计；代理须验证实际最终用户身份或委派范围、资源端执行、轮询ID归属、租户隔离、缓存/衍生数据、聚合与撤销、审计和查询预算。MCP标准与工具命名不独立提供这些保证。跨域结果还需核验时间、粒度、单位、实体、重复与缺失，不能仅凭局部SQL通过推断整体结论。

## 数据与证据边界（2026-11-28）

[canonical](https://www.databricks.com/blog/data-dialogue-how-sp-global-energy-made-its-structured-data-estate-conversational-databricks) L38–137及Layer 1–3、What changed、Lessons回核，保留index及原hash。作者称此前交付需数月/完整开发周期，现新数据域数日上线；缺匹配工作量、实际周期分布、成本、样本或独立收益。Benchmarks允许多种问法与verified answers，SME curation时追踪对生成SQL的认可；未公布认可率、跨域正确率、错误与重试分母，非全部答案准确或真实业务信任的直接度量。未运行代理、查询、基准或验证端到端权限。证据由high降medium，保留具体设计而撤回窄Agent必然优于全域、继承治理等已证明结论。

**本库综合**：业务语义维护、发布授权、工具接入、跨域组合、独立质量验收可分别落实职责，按实际需求选择单域入口、原生查询或代理组合。SME确认定义不代替数据事实和安全验收；避免为复用强制再建一层。

## 关联概念

- [[Agentic-Analytics]]、[[Model-Context-Protocol-MCP]]
- [[Context-Engineering]]、[[Machine-Readable-Processes]]、[[Validation-Pipeline]]
