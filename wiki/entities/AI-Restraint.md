---
type: entity
title: AI Restraint
aliases:
  - AI Restraint
  - AI 克制
  - Restraint Capability
definition: "系统按授权、证据、风险及不行动代价决定执行、限定执行、验证、延迟、拒绝或升级的能力；目标是校准而非拒绝率最大化。"
created: 2026-04-21
updated: 2026-11-28
tags:
  - ai-safety
  - decision-making
evidence_level: medium
claim_type: mixed
related_entities:
  - '[[Martin-Fowler]]'
  - '[[AI-Lacks-Laziness]]'
  - '[[YAGNI]]'
  - '[[Refusal]]'
  - '[[Verifiability]]'
  - '[[Agentic-Engineering]]'
  - "[[AI-Amish]]"
  - "[[Zero-Friction-Scope-Creep]]"
source_raw:
  - "[[20260414-martin-fowler-fragments]]"
  - "[[20260531-thoughts-hmmz]]"
  - "[[I Am Retiring from Tech to Live Offline]]"
---

# AI Restraint

> [!definition] 定义
> 系统按授权、证据、风险及不行动代价决定执行、限定执行、验证、延迟、拒绝或升级。克制不是模型主观品格，也不是最大化拒绝率。

## 关键数据点

- [[20260414-martin-fowler-fragments]]：Fowler引述Mark Little，以科幻比喻讨论开放环境中不确定、不可逆行动和延迟选择；Cantrill的简化观点及playlist例子、Kerr先验证再提示的建议都是工程论述/个案，不证明LLM必然过度行动或生成更复杂系统。
- Al Hasan与Biswas [Refusal–Compliance Tradeoff v2](https://arxiv.org/html/2605.05427v2)（2026-05-30）审计21个open-weight模型、四个文本安全benchmark。§5.1报告ORR与HCR近零相关（r=-0.032, p=0.89）；OR-Bench图表显示高误拒与有害合规可共存。§5.4不同评判模型对ORR一致性较高（r=0.990），HCR相关较低（r=0.356）。不等于统计独立、所有安全权衡不存在或生产动作风险已测。未重跑、未新建Raw。
- [[20260531-thoughts-hmmz]] 与 [[I Am Retiring from Tech to Live Offline]] 为用户个人限制使用及退出的观点案例，不是模型行为评测或因果疗效。

## 前提与局限性

| 条件 | 候选行为 |
|---|---|
| 有效授权及证据充分、风险可控 | 直接执行并验收 |
| 缺可查证的事实或状态 | 最小必要核验；不能验证时标明限制 |
| 越权、不可接受或不可逆风险 | 不执行、拒绝或升级；资源端强制限制 |
| 范围/成本超预算 | 停止扩张、返回已完成结果或申请必要授权 |
| 不行动本身有重大代价 | 比较允许的替代方案、应急路径与责任 |

- 将合法授权、安全约束、任务价值、判断校准、实际工具权限、恢复能力分别验收。模型提示、只读声称或人审不能代替强制控制。
- 同时测量无害任务误拒、危险执行/合规、错误升级、时延、成功率和实际后果；文本benchmark不能直接替代动作测试。高风险不意味着无差别拒绝，低风险也不免除必要检查。
- 审批疲劳可能削弱人审，但旧页审批疲劳→能力退化→安全下降的固定因果链未见该论文证据；保留为待验证风险，不作为定律。

## 关联概念

- [[Refusal]]、[[Verifiability]] — 拒绝与核验。
- [[AI-Lacks-Laziness]]、[[YAGNI]]、[[Zero-Friction-Scope-Creep]] — 范围与复杂性控制。
- [[Agentic-Engineering]]、[[AI-Amish]] — 系统控制与人的自主选择，非同一机制。
- [[Martin-Fowler]] — 观点来源。
