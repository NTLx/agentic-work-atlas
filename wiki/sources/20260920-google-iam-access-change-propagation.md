---
type: source-summary
title: "Access change propagation in Google Cloud IAM"
canonical_url: "https://docs.cloud.google.com/iam/docs/access-change-propagation"
raw_state: full
raw_storage: r2
source_locator:
  - "eventual-consistency boundary for access changes"
  - "policy change typically ≈2 min, potentially 7+ min"
  - "group membership changes can take minutes to hours or longer"
created: 2026-09-20
updated: 2026-12-02
tags:
  - source-summary
  - agent-security
  - verification
evidence_level: high
claim_type: extracted

capture_url: "https://docs.cloud.google.com/iam/docs/access-change-propagation"
---

# Access change propagation in Google Cloud IAM

## 编译摘要

### 1. 浓缩

- **核心结论 1：revoke request 与 deny-effective 是两个时间点。**
  - Google 明确把 IAM 访问变更定义为 eventual consistency；近期撤销的角色或权限在传播完成前仍可能被使用。
- **核心结论 2：传播时间依赖变更路径。**
  - 直接 policy 变更通常约 2 分钟、可能 7 分钟以上；group / nested-group membership 变化可能达到数小时或更久。
- **核心结论 3：撤销链需要记录具体 authority surface。**
  - 同样是“撤销访问”，policy、group、nested group 的传播对象与时间特征不同，不能只有一个 revoked=true。

### 2. 质疑

- 官方数字是平台级经验范围，不是 hard SLA，也不是 Agent 工具调用的 p95/p99。
- IAM deny-effective 只覆盖未来授权判断，不覆盖已经进入目标系统的请求或外部 effect。
- 不能把最慢 group propagation 直接外推到所有 Google Cloud 权限撤销。

### 3. 对标

- 对 EX-005：提供 authority-stop propagation 的生产平台边界，强化 revoke_requested_at → deny_effective_at 必须分开记录。
- 对 [[Agent-Security]]：权限撤销指标需要带 surface/type，而不能把 role/policy/group/session 混成一个状态。
- 对 EX-005（吸收原 CR-004）：应同时记录策略更新时间与真实 deny-effective observation，避免只凭配置写入时间推断生效。

## 关联概念

- [[Agent-Security]]
- [[Long-Lived-Credential-Risk]]
- [[Distinct-Principal-Identity]]
- [[Agent-Observability]]

## 历史证据摘记（非原文）

> 本来源此前被误标为全文，实际只有历史证据摘记或压缩摘要。本节保留当时的证据笔记；历史索引哈希校验的是旧摘记正文，而非本次归档全文。旧摘记及其哈希继续保留于历史记录。

### Access change propagation in Google Cloud IAM

> Canonical source: https://docs.cloud.google.com/iam/docs/access-change-propagation
> Accessed: 2026-09-20.

#### Source locator

- IAM access changes are eventually consistent; recent grants or revocations might not be effective everywhere immediately.
- Direct allow/deny policy changes typically propagate in about 2 minutes and can take 7 minutes or longer.
- Group membership changes typically take several minutes and can take hours or longer; nested-group changes can also take hours or longer.
- Removing a principal from a group generally propagates more slowly than adding one.

#### Evidence boundary

These are platform propagation estimates, not Agent-specific revoke measurements and not hard upper bounds. They measure when authorization state becomes effective across IAM, not whether already-sent requests, existing connections, queued work or committed external effects have stopped or been reversed.


> 原文恢复：https://docs.cloud.google.com/iam/docs/access-change-propagation。本次保存当前官方文档正文及表格，不宣称与 2026-09-20 的历史页面完全相同；旧索引哈希与版本链保留在 Registry。
