---
type: source-summary
title: "Azure SRE Agent: governed mitigations, audit events, and incident metrics"
source_raw:
  - "[[20260327-azure-sre-agent-audit-mitigation-metrics]]"
canonical_url: "https://learn.microsoft.com/en-us/azure/sre-agent/audit-agent-actions"
raw_state: full
source_locator:
  - "Application Insights customEvents: tool, CLI, incident lifecycle and approval events"
  - "TraceId / CorrelationId / ThreadId / CallId plus IncidentId and incident timestamps"
  - "diagnose → permission check → execute/propose → verify; incident outcome metrics"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - agent-security
  - verification
evidence_level: high
claim_type: extracted
---

# Azure SRE Agent: governed mitigations, audit events, and incident metrics

> 本地Raw为多文档摘编。本轮回核Microsoft Learn [Audit](https://learn.microsoft.com/en-us/azure/sre-agent/audit-agent-actions)（更新03-27）、[Mitigations](https://learn.microsoft.com/en-us/azure/sre-agent/execute-mitigations)、[Incident platforms](https://learn.microsoft.com/en-us/azure/sre-agent/incident-platforms)及[Track incident value](https://learn.microsoft.com/en-us/azure/sre-agent/track-incident-value)（更新10-28）。以下是文档声明，不是运行测试。

## 编译摘要

### 1. 浓缩

- Application Insights customEvents记录九类事件，含工具调用、模型生成、session、路由、handoff、incident、CLI、审批及响应。共享TraceId/SpanId/ParentSpanId/ThreadId/CorrelationId/LogTimestamp；ToolStart/ToolEnd以CallId配对，IncidentActivitySnapshot含IncidentId、平台、状态、响应计划、自治级别、时间及mitigated/assisted标识。字段存在只证明可尝试关联控制面记录，不保证跨外部系统完整join。
- 执行机制区分诊断、候选处置、权限、执行或审批及核验。默认Reader；显式managed identity RBAC写权限，ReadOnly/Review/Autonomous模式、management locks、删除/Key Vault命令限制。文档描述特定CLI guardrails，未实测替代调用、间接副作用或权限变更竞态。Azure Activity Log为ARM层操作记录，不是任意业务目标的权威效果账本。
- incident平台可触发调查，connectors提供出站数据及动作；文档列Azure Monitor/PagerDuty/ServiceNow并称每次仅一个平台活跃。response plan按事件匹配自治模式；文档的默认计划可全自主，并不意味着默认Reader允许写入。
- Track incident value说明每次处理incident记录snapshot；Dashboard称Incidents reviewed按distinct incident计，区分agent mitigated/assisted/human mitigated/pending。Audit示例KQL直接count() snapshot，若同一IncidentId多次出现会重复计数；需按事件语义/时间/ID明确最新状态、去重及分母，不能直接将示例当唯一事件成功率。
- 10-28文档Intent Met为自动1–5分，待用户操作的scheduled task给3；Overview近30日可混合incident、scheduled task、对话。不是独立业务验收或真实成功率；TTM、hours saved及quality卡片的存在不证明因果效率增益。Incident platforms与Track incident value对human mitigated描述略异，不假设各统计分类必然互斥；按实际导出核定义。

### 2. 质疑

- 没有公开实际incident级端到端导出，不能证明CallId/IncidentId贯通目标系统effect receipt、权威post-state、revoke-after-send、unknown commit、回滚与独立复核。日志含参数/输出，保留与访问权限另验。
- 产品提供审计与控制机制的直接文档证据；实际可靠性、安全、效率及真实恢复仍待验证。不能只因低成功率就增加自治权限，须先定位能力、授权、数据与验收缺陷。未测试API、KQL、真实权限或获取日志，保留high/extracted仅用于文档化schema/机制，效果不据此定级。

### 3. 对标

- EX-005 / CR-004：保留控制面关联键、执行开始结束、授权与真实副作用回执；再查目标系统最终状态和独立恢复证据。
- [[Agent-Security]]、[[Agent-Observability]]、[[Operational-Responsibility]]：审计记录、权限和效果分层。
- [[Alert-Closed-Loop]]：pending、assisted与autonomous处理须追踪真实处置及结局，统计以明确事件粒度为基础。

## 关联概念

- [[Agent-Security]]
- [[Agent-Observability]]
- [[Operational-Responsibility]]
- [[Alert-Closed-Loop]]
