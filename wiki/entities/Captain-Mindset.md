---
type: entity
title: Captain Mindset
aliases:
  - Captain Mindset
  - 船长思维
  - Sailor to Captain
definition: "通过目标定义、适当委派、风险判断与真实结果复核组织Agent工作；按任务保留直接实现和介入，不要求中间执行完全自动化。"
created: 2026-06-22
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - management
  - workflow
related_entities:
  - "[[Agentic-Engineering]]"
  - "[[AI-Capability-Management-Alignment]]"
  - "[[Role-Merging]]"
  - "[[Validation-Pipeline]]"
  - "[[Agent-Orchestration]]"
  - "[[Citizens-Agents-Experts-Framework]]"
source_raw:
  - "[[20260620-l8-principal-agentic-workflow]]"
  - "[[20260608-become-ai-native-org]]"
  - "[[20260728-openai-scientific-computing-field-report.pdf]]"
---

# Captain Mindset（船长思维）

> [!definition] 定义
> Kun Chen以船长类比描述个人Agent工程工作流：把更多注意力用于目标、规划、风险判断和结果复核，将适合的执行任务委派给Agent。不是所有工程师必须停止编码或全部中间执行无人干预。

## 工作分配

| 活动 | 候选分工 |
|---|---|
| 规划 | 明确目标、需求、适用权限、成功标准及未知项；必要时亲自探索与原型验证 |
| 执行 | Agent完成可明确委派的工作；人按风险、进展及新信息介入，不设中间零投入 |
| 验证 | 检查真实产物、状态、证据、边界及未完成事项，必要时阅读代码并复测 |
| 并行 | 按依赖、共享资源、预算、版本和可逆性协调，不为追求并行扩大任务 |
| 学习 | 从可复现反馈中形成候选规则，审核后沉淀；无效时撤销 |

作者以Lavish规划、No Mistakes验证、First Mate编排为例。管理者与Agent操作者有委派类比，但人的组织职责与模型能力、授权不同；不强制工具或层级。

## 关键数据点

- [[20260620-l8-principal-agentic-workflow]]：个人自报几乎每日交付40–50项变更（原转录单位未明确，Raw头注称commits），First Mate降低会话切换的主观体验，低风险时少看diff；非独立质量、速度或成本对照。
- [[20260608-become-ai-native-org]]的已有编译将People Own the Bookends和组织context列为咨询/产品观点；仅定向回看，未复核完整访谈，不认为所有人必须变为管理者。
- [[20260728-openai-scientific-computing-field-report.pdf]]历史编译描述科学计算中从实现转向验证与编排；本轮未重新打开PDF，不作新增实证或科学专家可替代性的判断。

## 前提与局限性

委派范围须依目标清晰度、可验证性、实际能力、授权、可逆性及风险，而非固定角色进阶或投入比例。代码理解、设计、实验、排错、直接执行和审查仍可能是最有价值的工作；摘要遗漏及相关故障需要独立证据和实际状态核验。2026-06-24深度思考的三层意图理解（执行、方向质疑、产生立场）保留为Git历史中的哲学推演，不是已证能力层级；撤回L1全部放手、L2只在质疑方向时介入、L3永久不可替代等结论。2026-11-28结合56轮L8证据、现有编译及Claude Code验证实践修订；未独立复跑或验证个人工作流。LLM WiKi本次行动采用ChatGPT直接查询、修订与验收，宿主Agent仍需先讨论。

## 关联概念

- [[AI-Capability-Management-Alignment]]、[[AI-Management-Mindset-Transfer]] — 有限委派类比。
- [[Agentic-Engineering]]、[[Role-Merging]]、[[Citizens-Agents-Experts-Framework]] — 角色与能力。
- [[Validation-Pipeline]]、[[Agent-Orchestration]] — 执行、验证及编排。
- [[Sleep-Token]] — 有界长时执行，不等于持续可靠完成。
