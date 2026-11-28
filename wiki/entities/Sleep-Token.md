---
type: entity
title: Sleep-Token
aliases:
  - Sleep-Token
  - 睡后 Token
definition: "在用户离线期间执行预授权、有界任务并生成候选结果，按约定验收与结算；目标是减少同步协调负荷而非最大化 Token 消耗。"
created: 2026-06-13
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - agent-harness
  - workflow
  - coding-agent
related_entities:
  - "[[Agent-Harness]]"
  - "[[Coding-Agents]]"
  - "[[Agentic-Engineering]]"
  - "[[Agent-Verification]]"
source_raw:
  - "[[20260613-qoder-human-bottleneck]]"
  - "[[20260620-l8-principal-agentic-workflow]]"
---

# Sleep-Token（睡后 Token）

> [!definition] 定义
> 在用户离线期间运行预授权、有界任务，生成候选结果并在约定的验收和结算边界处理。主要目标是减少同步等待和协调负荷，而不是最大化 Token 消耗。

## 关键数据点

### 证据与边界

- [[20260613-qoder-human-bottleneck]]：QoderWork 单周自报634 issue→190判为有效缺陷→25 CR→12合入；622个未合入不等于622个坏代码被拦截。缺独立标签、净收益及长期质量数据。1:24是作者的时间杠杆描述，70% Harness 成本是未经分解的经验判断。
- [[20260620-l8-principal-agentic-workflow]]：作者的gnhf及No Mistakes是个人长时任务/验证实践，不是跨组织生产效果实验。低风险候选可在离线时生成，高影响动作仍按权限与责任合同结算。
- 离线运行与实时同步、并行任务、异步委派是可组合选择，不是固定成熟度序列。夜间不天然等价于白天；依赖时效、价格、配额、输入新鲜度和可用监督。

## 前提与局限性

### 可靠运行的条件

| 控制面 | 应核验的结果 |
|---|---|
| 工作合同 | 目标、允许动作、终止条件、风险、预算、明确的验收标准 |
| 持久状态 | 断线与重启后恢复任务、版本及待处理外部效果，而非仅恢复会话文本 |
| 执行环境 | 重新 provision 后依赖、输入、授权及隔离仍正确 |
| 验收与结算 | 测试、独立复核、结果/副作用核验、人工审批或例外升级 |
| 价值 | 合格任务吞吐、总成本、审查积压、错误与返工，而非运行小时或候选数量 |

[[Agent-Harness]] 与 [[Agent-Verification]] 分别支撑控制和验收，但事件流、无状态控制器、自动重试与自评估都不是成功保证。不可恢复或需要实时判断的任务不应默认离线执行；达到预算、依赖失效、权限变化或无法证明结果时停止、记录并升级。

## 关联概念

- [[Coding-Agents]]、[[Agentic-Engineering]] — 可验证的异步工程委派。
- [[Captain-Mindset]]、[[Kun-Chen]] — 相关个人实践，不代表普遍最佳组织方式。
