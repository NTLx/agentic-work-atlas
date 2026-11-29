---
type: entity
title: Role Merging
aliases:
  - 角色融合
  - 角色边界模糊
definition: "AI辅助下不同职能的人员承担传统分工之外的部分任务，可能改变协作方式及职责范围；使用行为、实际交付与正式岗位变化须分别验证。"
created: 2026-06-12
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - organization
  - claude-code
related_entities:
  - "[[Claude-Code-CLI]]"
  - "[[Agent-Loops]]"
  - "[[Knowledge-Work]]"
  - "[[Task-Crossover]]"
  - "[[Cross-Disciplinary-Generalist]]"
source_raw:
  - "[[20260608-reflecting-on-year-of-claude-code]]"
  - "[[20260616-why-is-meta-destroying-its-engineering]]"
  - "[[20260630-loop-engineering-andrew-ng]]"
  - "[[20260727-openai-work-at-the-frontier.pdf]]"
---

# Role Merging（角色融合）

> [!definition] 定义
> AI辅助下不同职能的人员承担传统分工之外的部分任务，可能改变协作方式及职责范围。它不是组织必须消除职能或所有人都写代码的规律；请求、实际交付、责任与岗位制度须分开。

## 关键数据点

- [[20260608-reflecting-on-year-of-claude-code]] 第94轮回读本地全文：Boris Cherny与Cat Wu描述Claude Code团队设计师提交按钮修改PR、PM改应用、财务做预测、数据科学家使用；工程师可参与产品、法务、安全与营销协作及端到端交付。非各角色独立胜任全部工作或无需专业审查；设计师更高生产率为Cat个人观察，没有工时、质量、采用及对照。
- [[20260727-openai-work-at-the-frontier]] 第94轮核原PDF及附录：逾80万美国个人账号消息、8职业组，非通用43.5%跨界、全部16.8%。Fig.5不同任务来源合同：设计引入35.2%/外流1.7%，工程18.5/7.4%，营销24.3/8.9%；外流是其它7职业各自消息占比等权均值，非真实交接流量。中间消息量用户2–5席18.9% vs101+席16.3%为未调整消息权重，席位非公司人数，重度用户无单调模式。
- [[202609-openai-work-at-the-frontier-task-recurrence]] 4–7月逾150万消息，Fig.4同人跨界23.6 vs8.4%复用，职业内与通用差异亦约15–17pp；同事3.1 vs2.5%非因果传播；首次观察Fig.5总体18.5%，任务间差异大。说明部分使用复现，未直接测岗位、能力、工作交接、质量或生产率。详见[[Task-Crossover]]。
- [[20260616-why-is-meta-destroying-its-engineering]] 已核编译回读：部分基础设施团队受访者称30–50%人员转入ADO，报道估约6500人，非全体工程师或独立HR统计；动机、强制程度、长期职业发展及事故归因未确认。任务重分配可能扩大或收缩职责，不能按职业标签将数据工作先验定为降级。Meta与Anthropic不是匹配组织对照。
- [[20260630-loop-engineering-andrew-ng]] 回读既有编译：分钟级代码反馈、开发者反馈、外部用户反馈为作者框架，约一小时个人应用试验非组织能力测量。角色调整仍取决于业务目标、专业上下文及实际验证。

## 前提与局限性

- 分别记录新任务尝试、采用、复用、最终责任、原职责及交接变化、独立质量和总成本。团队中角色可扩展、共享、重新专业化或保留分工；不默认工具可用就转移发布、法律、安全或财务授权。
- 在需要专业责任的场景保留有权审查者、明确范围及验收；跨职能交付可通过协作达成，不要求一个人包办。是否有益需测等待、返工、质量、学习与负担。
- 个人访谈、媒体报道、平台消息研究为不同证据，未复核企业内部记录、正式岗位及长期结果；维持medium/mixed。

## 关联概念

- [[Task-Crossover]]、[[Cross-Disciplinary-Generalist]] — 使用类别与个人能力。
- [[Knowledge-Work]]、[[Agent-Loops]]、[[Claude-Code-CLI]] — 工作方式。
- [[Agent-Verification]]、[[Labor-Market-Impact]] — 独立结果与经济影响。
