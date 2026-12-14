---
type: entity
title: Problem-Solution Fit
aliases:
  - Problem-Solution Fit
  - 问题-方案契合
definition: "通过目标用户的实际行为及轻量方案测试，建立问题与拟议解决方式的初步契合证据"
created: 2026-05-13
updated: 2026-12-14
evidence_level: medium
claim_type: mixed
tags:
  - Startup-Methodology
related_entities:
  - "[[User-Story-Mapping]]"
  - "[[Shared-Understanding]]"
  - "[[Product-Market-Fit]]"
  - "[[AI-Native-Startup]]"
  - "[[AI-Native-Shipping]]"
  - "[[Taste]]"
  - "[[Competent-Output]]"
source_raw:
  - "[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]"
  - "[[The-Founders-Playbook-05062026_v3]]"
  - "[[Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next]]"
---

# Problem-Solution Fit

> [!definition] 定义
> **Problem-Solution Fit（PSF）** 是早期产品发现阶段的判断：特定用户在特定情境下确有值得解决的问题，拟议方案相对现有替代方式具有可信价值，证据足以支持下一次有界投入。它不是已经证实市场需求、规模化交付或盈利的结论。

## 关键数据点

以下为证据分层，而非已验证的量化阈值。

| 要验证的对象 | 优先观察 | 不足以单独成立的信号 |
|---|---|---|
| 问题真实性 | 已发生的任务、频率、损失、现有绕行方式、为何现在要解决 | 创始人或模型生成的合理故事 |
| 方案契合 | 用户面对具体方案时的核心任务表现、相对替代方案的改善、实际试用及投入 | 访谈者的礼貌赞同、原型已生成 |
| 市场契合 | 同类用户重复采用、真实购买或相应承诺、持续使用 | 单人成功、一次付费或点击量 |

高频并非必要条件：低频但高后果、强时效或必须合规的任务也可能值得解决。是否继续取决于目标人群、替代方案、投入和风险。

## 在 AI 时代的内涵

### 用户接近与发布后验证：问题和方案都要回到真实行为（2026-12）

[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L176–310）强调，问题真实性不能只由需求文档、管理层判断或 AI 汇总得出；团队需要持续接触真实用户，理解任务情境、替代方案和困难。每周接触客户是 Jeff 的经验尺度，不是通用阈值。

方案契合也不能以 Demo 能运行或功能已上线为准。发布后要观察目标用户是否找到它、是否完成任务、是否重复使用，以及未采用者遇到什么阻碍。用户访谈提供主观解释，行为和任务数据提供客观线索，两者需交叉验证。AI 可以整理证据，但不能把模型生成的用户画像当作新采集的用户证据。

Story Map 可把问题、任务步骤、角色和候选发布切片放在同一视图中，帮助发现遗漏并形成共同讨论；它不能代替问题验证、原型测试或实际采用证据。参见 [[User-Story-Mapping]]、[[Shared-Understanding]]。



生成原型的成本下降可以使方案测试更早、更便宜；也可能使团队更容易把构建活动误当作需求证据。不是必须在写任何代码之前完成 PSF：轻量、可逆且有明确测量目标的原型本身可以用于发现，避免将未经验证的假设提前固化为昂贵的生产系统。

AI 可以帮助提出反例、整理访谈、比较现有方案和设计测试，但模型的支持或反对意见都不构成独立市场证据。将反证落实到真实用户的行为、替代方案、放弃原因和可观察结果；不能靠让另一个模型扮演反方证明假设。

## 退出条件与下一步

- 明确目标角色、任务、情境、现有做法及其局限，记录不符合假设的人群。
- 选择最低成本且有区分力的测试（访谈、概念方案、人工服务或原型），提前约定失败或修正条件。
- 检查用户是否付出与场景相称的真实成本或承诺，以及方案能否解决核心任务。企业用户的需要与采购者、合规和部署决策须分开。
- 仅在证据足以支持下一轮投入时扩大范围；[[Product-Market-Fit]] 需要进一步验证重复采用、留存和市场条件。阶段可以重叠或回退，不是单向流程。

## 前提与局限性

- [[The-Founders-Playbook-05062026_v3]]（2026-05-06，Idea/MVP）：厂商创业指南明确包含访谈与轻量原型；五访谈/试用为练习，非统计充分性。上述证据分层与退出条件为基于该框架的操作性综合，不是受控研究。
- [[Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next]]（2026-05-04 访谈）：模型能力、产品体验和增长拐点的回顾并未测量 PSF 的充分条件；不据此推断模型迭代可替代需求验证。
- [[20261025-lenny-86-minute-guide-finding-pmf]]：已编译的 PULL 框架可作为需求发现的候选方法；本轮未重新取得原始 transcript，不作为新的独立验证。

## 关联概念

- [[Product-Market-Fit]] — 区分初步契合与重复采用、购买及留存。
- [[AI-Native-Startup]]、[[AI-Native-Shipping]] — 快速试探降低部分实验成本，不改变证据要求。
- [[Taste]]、[[Competent-Output]] — 方向判断与交付质量分别验收。
