---
type: entity
title: User Story Mapping
aliases:
  - User Story Mapping
  - 用户故事地图
definition: "以用户活动和任务的完整顺序组织故事，再逐层拆解步骤并规划可成功交付的发布切片；核心用途是建立共同理解和选择发布范围，而非生成平面需求清单。"
created: 2026-12-13
updated: 2026-12-14
evidence_level: medium
claim_type: mixed
tags:
  - product-management
  - context-engineering
  - AI
  - agentic-engineering
related_entities:
  - "[[Shared-Understanding]]"
  - "[[Problem-Solution-Fit]]"
  - "[[Product-Market-Fit]]"
  - "[[Context-Engineering]]"
  - "[[PM-in-AI-Era]]"
  - "[[Software-Factory]]"
source_raw:
  - "[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]"
---

# User Story Mapping（用户故事地图）

> [!definition] 定义
> 以用户活动和任务的完整顺序组织故事，再逐层拆解具体步骤，并据此识别依赖、遗漏和可发布切片。它是建立共同理解、讨论方案和规划发布的协作工具，不是平面 backlog、完整实现规格或用户需求已验证的证明。

## 关键数据点

- [[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L646–762）展示横向组织用户活动与任务、纵向拆解细节，并据此选择可让用户完成有意义任务的最小成功发布切片。
- 同一来源（附件 L766–926）将地图定位为共同讨论工具，并讨论把 Agent 显式建模为流程参与者；共享地图不等于共享理解。
- [Jeff Patton 的 Claude story-mapping plugin 复盘](https://jpattonassociates.com/story-mapping-claude-plugin/) 补充了问题、收益、指标、风险、发布策略与发布后学习等内容；这是作者自述，不是独立效果评测。

## 核心结构

| 维度 | 组织方式 | 作用 |
|---|---|---|
| 横向 | 用户活动与任务的先后顺序 | 看见从开始到完成的完整故事 |
| 纵向 | 对活动和任务逐层拆解 | 展开具体行为、选择、细节与例外 |
| 发布切片 | 横跨完整旅程，为各必要步骤选择可用方案 | 交付能够让用户完成有意义目标的最小成功版本 |

地图首先要呈现完整故事，再讨论优先级和发布范围。若直接从需求卡片开始，团队容易只看到局部任务，忽略用户必须经过的前置步骤、失败路径和跨角色交接。

## 使用方法

1. 明确目标用户、情境和要完成的任务；区分实际观察与待验证假设。
2. 按用户完成任务的顺序列出主要活动和步骤。
3. 向下拆解具体故事、选择、替代路径、失败和异常。
4. 找出关键依赖和缺失环节，讨论哪些步骤构成一次完整的用户成功。
5. 设计可逐步交付的发布切片，优先寻找最小成功版本，而非仅仅最小功能。
6. 发布后回到真实使用，核对用户是否完成任务、哪些步骤失败、哪些假设需要修正。

## 当前旅程与未来故事：先观察，再设计

[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L660–668、L748–762）提出 good / better / best：为各步骤列出不同复杂度和效果的方案，再横跨完整任务选择最小成功发布切片。练习先映射实际发生的早晨、识别痛点，再重组卡片想象更好的未来；Patton 将前者称为 Journey Map、后者称为 Story Map。这个教学区分的实质是已观察的现状与待验证的未来设计，不是 UX 术语的排他定义。AI 生成的未来故事不能替代用户观察。

## 用户故事模板不是目的

常见的角色—需求—收益句式可以作为初学者的检查脚手架，提醒团队说明谁在什么情境下想完成什么、为什么有价值。但不应机械要求每条故事都遵守同一句式。

- 故事的价值在于促成关于用户、目标、约束和例外的讨论。
- 写出格式正确的故事，不代表团队理解了用户。
- 对复杂任务，Who / What / Why、场景、示例和反例可能比固定句式更清晰。
- 地图不是 Spec：地图呈现任务故事和发布切片；Spec 负责数据、行为、约束和验收。

## AI 与 Agent 工作流

Agent 可以参与生成和维护故事地图，但生成地图本身不证明需求正确或团队已经达成共同理解。

把 Agent 作为工作流参与者建模时，应明确其：

- 角色、目标与负责的步骤；
- 所需输入、可访问上下文和权限；
- 可以作出的判断与必须升级的决策；
- 输出、失败状态、重试和交接条件；
- 与人类用户、操作人员和其他 Agent 的依赖。

地图因此可以同时表达用户旅程与人机协作流程。它不赋予 Agent 人类身份或责任；授权、审批和最终问责仍由独立 Policy 决定。

## 与相邻工件的边界

| 工件 | 主要问题 |
|---|---|
| User Story Map | 用户要完成什么完整任务，过程如何展开，哪些发布切片有意义？ |
| PRD / Product Brief | 为什么要做、目标人群和产品方向是什么？ |
| Spec | 数据、行为、设计、约束和验收条件具体是什么？ |
| Plan | 如何拆解与执行已确认的工作？ |
| State | 实际完成了什么，有哪些产物、证据和未决事项？ |

Story Map 与 Figma Specs 可以组合使用：前者帮助对齐用户任务和发布切片，后者把已确认的上下文转化为可审阅的实施契约。两者都不能自动证明共享理解或业务价值。

## 前提与局限性

- [[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L646–926）Jeff Patton 解释地图结构、发布切片、用户故事模板的局限，以及把 Agent 作为流程参与者的可能性。访谈提供实践者方法，不是受控效果研究。
- [Jeff Patton：Story-mapping Claude plugin](https://jpattonassociates.com/story-mapping-claude-plugin/) 是其对自己插件开发过程的复盘，补充了问题、收益、指标、风险、发布与学习等要素；属于作者自述，不是独立评测。
- 故事地图不能代替用户访谈、行为数据、原型测试、可用性评估、技术验证或商业模型。
- 线性地图对并行任务、复杂权限、异步 Agent、循环和长时间运行流程表达有限；必要时补充状态机、依赖图、时序或权限模型，不强迫所有复杂度进入一张图。
- 地图可能让参与者对同一术语形成不同解释；必须通过讨论、复述、场景演练和实际结果检查理解是否一致。

## 关联概念

- [[Shared-Understanding]] — 地图最重要的协作目标。
- [[Problem-Solution-Fit]]、[[Product-Market-Fit]] — 问题与采用验证。
- [[Context-Engineering]]、[[Conceptual-Model]] — 上下文、概念与流程表达。
- [[PM-in-AI-Era]]、[[Software-Factory]] — 产品决策与 Agent 生产流程。
