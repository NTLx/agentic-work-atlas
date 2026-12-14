---
type: entity
title: Shared Understanding
aliases:
  - Shared Understanding
  - 共同理解
  - 共享理解
definition: "参与者围绕同一任务形成可行动的一致心智模型，覆盖目标、用户、问题、概念、流程、证据、约束和决策权；共享文档只是载体，不是理解一致的证明。"
created: 2026-12-13
updated: 2026-12-14
evidence_level: medium
claim_type: mixed
tags:
  - organization
  - AI-Agent
  - context-engineering
  - agentic-engineering
related_entities:
  - "[[Context-Engineering]]"
  - "[[Agent-Legibility]]"
  - "[[Human-Agent-Teams]]"
  - "[[Conceptual-Model]]"
  - "[[User-Story-Mapping]]"
  - "[[Decision-Quality]]"
  - "[[Software-Factory]]"
source_raw:
  - "[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]"
  - "[[20261120-figma-workflow-lab-specs-figma-agent]]"
  - "[[20261122-lenny-sherif-mansour-first-principles-pm]]"
---

# Shared Understanding（共同理解）

> [!definition] 定义
> 多个参与者（人类或 Agent）围绕同一任务形成可行动的一致心智模型，至少理解相同的目标、用户、问题、关键概念、流程、证据、约束、成功条件和决策权。共同理解不要求意见完全一致，但要求事实、术语和分歧边界可被识别。

## 关键数据点

- [[20261122-lenny-sherif-mansour-first-principles-pm]]（01:24–11:25）：PM 通过客户、产品/市场和商业三类上下文帮助团队共享判断背景；这是组织实践者自述，不是因果评估。
- [[20261120-figma-workflow-lab-specs-figma-agent]]：PRD、流程图、设计帧、原型和技术约束可聚合为可共同审阅的 Spec，但仍需工程师和设计师评论、纠正与确认。
- [[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L646–926）：Story Map 用于建立完整任务模型，故事文本和地图不能替代参与者之间的讨论；Agent 也可以作为流程参与者。

## 共享材料不等于共享理解

文档、Story Map、Spec、知识库、聊天记录和共享工作区都可以承载上下文，但访问同一材料不保证参与者以相同方式解释它。

- **共同访问**：参与者可以读取相同内容。
- **共享记忆**：系统保存了可供后续检索的内容。
- **共享理解**：参与者能以一致的任务模型解释重要概念、约束和决策，并据此采取相容行动。

前两者是实现条件或基础设施，不是第三者的证明。不同参与者可以对方案持有不同意见；关键是他们是否知道彼此的假设、证据和分歧，以及哪些决定已经获得授权。

## Vacation Photo Effect：文档的意义依赖共同经历

[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L812–842）以旅行照片解释协作工件：共同经历者能从简短记录唤起丰富情境，未参与者却不能从同一记录恢复相同理解。文档有提示记忆与传递信息的作用，但共享阅读材料并非共享经历的证明。

**工程推论**：对新成员、异步或跨会话 Agent，应提供可重建的事实、决策依据、术语、关键场景与反例，验证参与者能否形成相容行动。只增加文档长度、改善措辞或加载全部历史并不足够；高风险约束仍应由明确 Spec、测试和 Policy 保障。该类比不构成记忆机制或协作效果的定量实证。

## 共同理解的最小内容

| 要素 | 应明确的问题 |
|---|---|
| 目标 | 最终要帮助谁完成什么任务？ |
| 问题 | 当前痛点、现有替代和证据是什么？ |
| 概念与术语 | 关键实体、状态和词汇是否有一致定义？ |
| 流程 | 参与者、步骤、分支、失败和交接是什么？ |
| 约束 | 权限、风险、数据、时间、资源和不可违反条件是什么？ |
| 证据 | 哪些是已验证事实，哪些是假设、意见或待验证项？ |
| 决策权 | 谁能提出、确认、批准、执行或撤销？ |
| 成功条件 | 什么可观察结果才能证明任务完成或用户受益？ |

## 形成机制

- **外化**：用 Story Map、Spec、概念模型、示例和决策记录表达重要上下文。
- **对话**：针对关键假设、例外和不确定性进行讨论，不以静态文档替代协作。
- **复述**：让参与者独立说明目标、约束和成功条件，检查是否存在语义偏差。
- **反例**：用边界场景、失败案例和替代路径检查模型是否覆盖真实任务。
- **行动验证**：观察参与者在相同场景下是否作出符合约定的选择，之后再以实际用户结果检验。
- **维护**：当证据、产品、权限或策略变化时更新模型，并明确哪些旧判断失效。

## 多 Agent 系统中的特殊风险

多个 Agent 可能读取同一份知识库，却因 system prompt、工具、任务局部上下文、记忆摘要或模型差异而形成不同解释。若共享术语没有稳定定义，Agent 之间可能出现重复工作、接口不兼容、错误升级、状态误读或相互覆盖。

可用以下方式检查：

1. 让不同 Agent 独立复述目标、角色、关键实体、约束和验收标准。
2. 给出相同场景与反例，比较它们识别的状态、责任和下一步是否一致。
3. 对高风险概念使用结构化 Schema、类型、测试和机器可检查的不变量。
4. 将真实分歧记录为待决问题，而不是通过强行合并措辞隐藏。
5. 在任务执行和验收中持续检查语义是否漂移。

这不是要求所有 Agent 加载相同的全部上下文。应提供任务所需的最小充分上下文，并验证它们对关键内容的理解；共享理解与 [[Context-Engineering]]、[[Context-Minimalism]] 相互补充。

## 多来源依据与综合

- [[20261122-lenny-sherif-mansour-first-principles-pm]]（01:24–11:25）将 PM 的职责之一描述为填补客户、产品/市场、商业三类上下文缺口，使工程师、设计师和 Agent 能够在共享背景下作出更多日常决策。该访谈是组织实践者自述，不证明共享上下文单独导致决策速度或质量提升。
- [[20261120-figma-workflow-lab-specs-figma-agent]] 展示把 PRD、流程图、设计帧、交互原型和技术约束汇聚到可共同审阅的 Spec；工程师与设计师仍需评论、纠正和确认未决事项。它证明共享工件可以提供交接面，不证明链接被打开就产生共同理解。
- [[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L646–926）将 User Story Mapping 视为理解完整用户故事和协作讨论的工具，并讨论 Agent 作为流程参与者。作者特别强调地图和故事文本不能替代真正的对话；这属于实践者经验。

## 前提与局限性

- 共同理解是任务范围内的可操作状态，不是所有成员持有完全相同的心理表征。
- 复述一致不证明事实正确；共同偏见也可能被多人或多 Agent 同时继承。仍需外部证据、反例和独立验证。
- 共享上下文不意味着扩大权限。敏感信息仍需最小授权和访问审计。
- 低风险简单任务不必强制执行完整的对齐仪式；按任务复杂度、协作人数、后果和语义歧义选择验证深度。
- 目前没有对 Story Map、Spec、复述测试或多 Agent 共享上下文的统一效果量化；以上是跨来源综合的工程建议。

## 关联概念

- [[Context-Engineering]]、[[Agent-Legibility]] — 让上下文可获取、可定位、可验证。
- [[Human-Agent-Teams]] — 在共享工作环境中持续交接。
- [[Conceptual-Model]] — 让关键概念、关系与规则一致。
- [[User-Story-Mapping]] — 以用户旅程形成任务模型。
- [[Decision-Quality]]、[[Software-Factory]] — 将共同理解转化为决策、执行与验收。
