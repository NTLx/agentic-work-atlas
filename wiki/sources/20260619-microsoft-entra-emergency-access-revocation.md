---
type: source-summary
title: "Revoke user access in an emergency in Microsoft Entra ID"
source_raw:
  - "[[20260619-microsoft-entra-emergency-access-revocation]]"
canonical_url: "https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access"
raw_state: full
source_locator:
  - "disable account + revoke refresh tokens + disable devices"
  - "existing access token may remain valid until expiry; default ≈1 hour"
  - "application-issued sessions require application-side revocation/synchronization"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - agent-security
  - verification
evidence_level: high
claim_type: mixed
---

# Revoke user access in an emergency in Microsoft Entra ID

## 编译摘要

### 1. 浓缩

- **核心结论 1：identity revoke 不等于所有 session 立即死亡。**
  - Entra 可以阻止新登录并撤销 refresh token，但现有 access token 可能持续到过期；非CAE客户端默认生命周期约1小时，可能受CTL配置影响；CAE支持的会话另有机制。
- **核心结论 2：应用 session 有自己的 owner。**
  - 应用自己签发的 session token 需要应用自身终止；若依赖同步 disabled state，结束时间取决于应用配置与同步机制。
- **核心结论 3：撤销状态具有层级和所有权。**
  - account、refresh token、access token、device 与 application session 是不同对象，不能把其中一个变成 inactive 当作全链完成。

### 2. 质疑

- 这是用户/身份平台文档，不是 Agent 工具调用的 revoke-after-send 实测。
- 默认 access-token 生命周期不是所有应用和 Conditional Access 场景的固定值。
- 即使 session 被终止，也不代表已经提交的 API/业务 effect 被撤销。

### 3. 对标

- 对 EX-005：补强 authority owner / session owner 分离；permission stop 自身就可能跨多个时钟和系统。
- 对 [[Agent-Security]]：至少要记录 account disable、refresh-token revoke、access-token expiry/CAE、application-session revoke 四类状态，而不是单一 revoked。
- 对 CR-004：需要能把 identity event 继续 join 到应用 session 与目标系统 action receipt，才可判断真实阻断时间。

## 原文回核与验收边界（2026-11-29）

回读本地定位Raw及[Microsoft Learn正文](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access) L31–150（最后更新2026-06-19）。禁用账号、撤销refresh token、设备禁用、应用deprovision分别处理不同对象；应用自己签发的cookie由应用控制，Entra不能直接撤销。文档称自动provisioning通常20–40分钟运行一次，非撤销完成SLA；设备离线仍可访问本地数据。另核[CAE官方说明](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation) L31–105：支持的资源/客户端可依据关键事件提前拒绝未过期token并发claim challenge；关键事件传播可能延迟至15分钟，CAE会话token可长达28小时，不等于28小时的撤销延迟，也非所有客户端/资源组合支持。不能把这些文档口径直接外推到Agent身份、应用专有凭证或业务效果。

本库综合：紧急停止验收须记录身份禁用、凭证撤销、资源端拒绝、应用会话结束、在途执行及外部结果；分别测量各阶段延迟，覆盖缓存、离线、重试与独立凭证。已提交业务动作是否可取消或补偿须查目标系统合同及receipt；已读取或复制的数据也不因撤销消失。high仅用于官方明确描述的平台语义，综合推论为mixed；未操作任何账号、测试租户或验证实际传播时长，CAE补充来源待正式晋升。

## 关联概念

- [[Agent-Security]]
- [[Long-Lived-Credential-Risk]]
- [[Distinct-Principal-Identity]]
- [[Agent-Observability]]
