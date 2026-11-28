---
type: entity
title: Human Signal
aliases:
  - Human Signal
  - 人类信号
  - 人类方向信号
definition: "个人多Agent工作流中人提供方向、品味、优先级及反应-重定向反馈的候选角色；实际协作质量及产出需验证。"
created: 2026-06-04
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - judgment
related_entities:
  - "[[Human-Governor-Agent-Operator]]"
  - "[[Judgment]]"
  - "[[Taste]]"
  - "[[Ownership]]"
  - "[[Plan-as-Agent-Checkpoint]]"
  - "[[Zero-Friction-Scope-Creep]]"
source_raw:
  - "[[Every Agentic Engineering Hack I Know (June 2026)]]"
---

# Human Signal（人类方向信号）

> [!definition] 定义
> Matt Van Horn对个人多Agent工作流中人类提供方向、品味、优先级及反应-重定向反馈的称呼。是可选协作角色，不要求人停止执行，也非经过验证的生产力乘法模型。

## 关键数据点

- [[Every Agentic Engineering Hack I Know (June 2026)]] Raw L105–114、227–231：作者日常4–6个cmux会话（有时更多），分别规划、构建、研究、修复；自报更专注方向后交付更多，未给匹配任务、真实人时、质量或长期维护数据。第21节承认沉迷构建、无用户与忽略关系的风险；第22节为本文协作写作自述，不是效用实验。
- 作者的计划文件有助任务交接，但不能保证真实已完成状态、依赖、版本及权限，不能以不读计划或广泛跳过审批作为普适策略。Git只能恢复已记录且可恢复的状态，不自动撤销外部动作（第60轮）。
- [[20211213-human-ai-interaction-selective-prediction]] 及 [[20261027-anthropic-agents-judgment-calls]] 指出人类信号也受AI呈现影响；不能将人类反馈当独立正确oracle。Chen监督实验及审批测试见[[Human-Governor-Agent-Operator]]。

## 最小协作合同（本库综合）

按任务复杂度与风险明确目标、边界、验收和停止条件；反馈区分主观偏好、可复查事实及授权。根据实际队列、依赖冲突、审查质量、错误传播和返工选择并发规模；需要时直接人工执行或顺序处理，不按固定4–6会话配置。将经验作为待核候选，复用前验证来源、版本与适用性。高影响选择保留独立判断并核反证，低风险细节不必阻塞；真正终态通过测试、事实、用户及运行结果核验。以净有效交付及人力/成本衡量，而非输出量或反馈次数。

## 前提与局限性

2026-11-28回读Raw L1–402及[作者LinkedIn同题版](https://www.linkedin.com/pulse/every-agentic-engineering-hack-i-know-june-2026-matt-van-horn-e2dkc/)（2026-06-04，原X剪藏发布06-02）；核第1/2/5/12/21/22等关键段。个人经验非普适最优工作流，未核项目全部PR、当前工具版本、权限或真实生产力。撤出“有用结果=执行量×信号质量”的量化表述，保留为非定量假说。未修改实际工作台。

## 关联概念

- [[Human-Governor-Agent-Operator]]、[[Judgment]]、[[Taste]]、[[Ownership]]
- [[Plan-as-Agent-Checkpoint]]、[[Zero-Friction-Scope-Creep]]、[[Decision-Quality]]
