---
type: source-summary
title: "Ground Agents in Business Context with NVIDIA Auto-Ontology"
canonical_url: "https://developer.nvidia.com/blog/ground-agents-in-business-context-with-nvidia-auto-ontology/"
author: "Cameron Afzal; Lio Fleishman; Isabel Hulseman; Adi Geva; Inna Tokarev Sela"
published: 2026-12-17
created: 2027-01-02
updated: 2027-01-02
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - enterprise-ontology
  - text-to-sql
  - agent-evaluation
source_locator:
  - "From database schema to business meaning"
  - "Four toolkits：Build、Answer、Evaluate、Exchange"
  - "Build：从 schema、keys、metadata 和 query history 生成草案"
  - "Answer：通过 MCP/REST 提供语义上下文及 SQL 依据"
  - "Evaluate：与 schema-only baseline 比较"
  - "Exchange：Apache Ossie YAML"
  - "BIRD-Interact 与 BEAVER benchmark results"
---

# NVIDIA：Auto-Ontology 将数据库结构提升为 Agent 可复用的业务语义

## 核心问题

数据库 Schema 只能告诉 Agent 有哪些表和字段，不能保证它理解业务定义、计算规则和实体关系。SQL 可以成功执行，却仍可能回答错误的业务问题，例如选错收入定义、遗漏过滤条件或在错误粒度上聚合。NVIDIA Auto-Ontology 的目标是将业务概念映射到数据表、字段、关系、计算、血缘和认证状态，让 Agent 在回答前检索可复用的定义。

## 四个工具包

- **Build**：从 Schema、主外键、元数据和可用查询历史生成本体草案，供专家审阅、修订和认证。
- **Answer**：通过 MCP 或 REST 将本体定义提供给 Agent，支持检索指标定义、关系、生成与执行 SQL，并返回支持性 SQL 和执行步骤。
- **Evaluate**：在同一数据库、问题和模型条件下，对比仅提供 Schema 与加入 Ontology 的回答结果，识别哪些问题被修复或退化。
- **Exchange**：通过 Apache Ossie YAML 交换定义，帮助不同数据平台复用语义资产。

文中以 Wide World Importers 示例展示，查询某产品在特定地区和月份的收入，Agent 返回 588.80 美元并提供 SQL 与执行过程；对数据中不存在的广告花费指标，Agent 检查本体覆盖后说明缺口，而不是编造答案。

## 评测方法与数据

Evaluation Toolkit 将 Agent 生成 SQL 与经验证的参考 SQL 在同一数据库上执行，再比较结果；要求固定模型、问题、数据库和执行条件，避免将模型变化误认为本体收益。文章报告截至 2026-12-10 的公开榜单结果：Auto-Ontology + Claude Opus 5.5 在 BIRD-Interact 特定设置下成功率 24.9%，排名第二；在 BEAVER Setting 0 的执行准确率 14.1%，排名第一。

这些结果是完整系统在特定 benchmark 上的成绩，不是 Ontology 单独带来的因果增益。NVIDIA 自己也建议使用其 evaluation toolkit 做 schema-only baseline 对照，并逐题检查改善与退化。

## 与既有知识的关系

本文与 [[Enterprise-Ontology-Application]]、[[Ontology]]、[[Agent-Knowledge-Management]] 和 [[Verifiable-Agent-Engineering]] 直接相关。它与小红书的 [[20261217-xiaohongshu-data-development-ontology]] 形成互补：小红书展示从生产 ETL、指标血缘和真实需求中构建可信指标语义的内部实践；NVIDIA 提供可复用的 Build/Answer/Evaluate/Exchange 工具链及公开评测路径。

## 批判与边界

文章由 NVIDIA 技术团队发布，包含产品和开源工具推广。榜单结果的绝对成功率仍较低，且不同 benchmark 的任务、设置和评分指标不可混为一谈。Auto-Ontology 生成的草案需要领域专家验证；Ontology 能降低语义歧义，但不能阻止 Agent 选错定义、生成错误 SQL 或调用不当工具。作者也明确建议评估完整回答流程，而不是将“有本体”视为准确性的保证。

**综合判断**：Ontology 的价值应通过具体业务问题验证：在相同模型、数据库和题集上，业务语义是否改善了结果正确性、证据可追溯性与成本；同时记录回归问题和本体维护成本。对于固定问题、结构简单且业务口径稳定的数据库，直接 SQL 可能已经足够。
