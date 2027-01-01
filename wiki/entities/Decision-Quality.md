---
type: entity
title: Decision Quality
aliases:
  - Decision Quality
definition: "在不确定性下明确目标、备选、证据、约束、风险和责任并选择适当行动的能力；决策过程、速度、权限和结果分别评价。"
created: 2026-04-09
updated: 2026-12-28
tags:
  - ai-agent
  - decision-making
  - organization
  - delegation
evidence_level: medium
claim_type: mixed
related_entities:
  - '[[Judgment]]'
  - '[[Taste]]'
  - '[[Ownership]]'
  - '[[AI-First]]'
  - '[[Allocation-Economy]]'
source_raw:
  - "[[20261027-anthropic-agents-judgment-calls]]"
  - "[[20261027-verge-anthropic-ipo-safety-governance]]"
  - "[[20261122-lenny-sherif-mansour-first-principles-pm]]"
  - '[[Management as AI superpower]]'
  - '[[20260413-why-ai-first-strategy-wrong]]'
  - '[[Knowledge Work Is Dying—Here’s What Comes Next]]'
  - "[[20261202-addyosmani-ambition-agent-bottleneck.md]]"
---

# Decision Quality

> [!definition] 定义
> 在已知信息与不确定性下，明确目标、备选方案、证据、约束、风险和责任，选择并验证适当行动的能力。包括AI委托，但不限于人与模型的任务分配。决策过程质量、决策速度、授权及实际结果分别评价。

## Agent 时代的决策瓶颈：从生成更多转向选择与淘汰（2026-12）

[[20261202-addyosmani-ambition-agent-bottleneck.md]] 指出，构建成本下降后，组织的稀缺能力转向判断哪些结果值得发布、哪些实验应停止。Decision Quality 不只是“更快做决定”，而是让决定基于预先定义的指标、风险、用户证据和维护成本。

建议追踪 Evidence-to-Decision Time，并为实验预先登记成功阈值、观察窗口和 Kill Date。未达阈值默认终止，避免低成本原型无意间变成永久维护承诺。

## 决策合同（本库综合）

| 环节 | 检查重点 |
|---|---|
| 目标与备选 | 真实问题、利益相关者、保持现状或非AI方案、成本与风险 |
| 证据 | 来源/时点、适用性、相反证据、关键假设及不确定性 |
| 判断 | 可逆性、专业能力、风险容忍度、实际比较；高影响价值取舍宜保留独立初始判断 |
| 授权 | 建议、拟议、批准与执行区分，明确有权责任人及必要控制 |
| 验收 | 预定义判据、实际结果、外部副作用、恢复、未决项与复验 |

正确决策可能遇到不利随机结果，侥幸成功也不证明判断合理。验证成本须与任务价值和失败代价权衡，不能仅比较模型生成时间或批准次数。低风险常规判断可适当委托，不要求所有决定经PM或人工逐项批准。

## 关键数据点

- [[20261027-anthropic-agents-judgment-calls]]：[官方研究](https://www.anthropic.com/research/agents-judgment-calls) 2026-10-27，61名分析师中50实际使用Agent；四项分析选择86%匹配实验随机指定的Agent倾向。48名事后调查者77%至少一次复述Agent论证，15%曾注明来源，52%认为最终建议更多体现自己判断。已事先表达偏好者面对相反倾向改变选择60%、同向6%；并非所有人的前测。研究强化Agent倾向，随机化倾向而非是否使用；跟随建议不等于判断错误。使用组严重方法错误3/50、未使用6/11，中位65 vs90分钟；自选组经验不同，不能据此归因于AI或泛化依赖率。
- [[20261122-lenny-sherif-mansour-first-principles-pm]]历史编译02:14–07:10、01:04:05–01:11:37及2019决策速度文章提出共享背景、理解分歧、复述和明确decision owner；本轮未重核原访谈，作为候选方法而非效率实证。
- [[Management as AI superpower]]历史编译的委托公式以人工基准、执行、检查和成功概率为局部经济启发；未重新核原公式及其假设。[[20260413-why-ai-first-strategy-wrong]]的10–20%效率为作者估计，已有来源注明无充分对照，不能据此认为AI-assisted收益必然低。[[Knowledge Work Is Dying—Here’s What Comes Next]]为作者价值判断，不证明所有知识工作消亡。
- [[20260718-ai-mania-eviscerating-decision-making]]：作者称其团队观察的AI项目1.5年0%成功，未给项目N、抽样与成功定义；约300次职业交流非项目分母。Token排行、未回电和相互夸大绩效为作者轶事，缺独立验证；可提示Goodhart与信息反馈失真风险，不能推导全行业失败。
- [[20260730-palantir-responsible-ai-black-box-explainability]]：工具调用记录解释已观测执行，非模型选择因果；[[20260730-palantir-responsible-ai-hallucinations-ontology]]：grounding、专用计算与审批是候选互补控制，不是正确性保证。

## 前提与局限性

2026-11-28重核Anthropic官方研究HTML、Ludicity canonical与本地Raw、Palantir两篇原文；未复跑研究、获得原始样本或重新核所有历史关联来源。人签字不证明独立判断；多Agent和多人也可能共享偏差。高影响决策先记录独立评价条件、核正反证据和敏感性，实际批准及终态分开。允许标准化任务按受控策略执行，保留异议、例外、回归与撤销。不因采用AI或反AI立场先验判定价值。未修改组织制度或实际工作流。

## 关联概念

- [[Judgment]]、[[Taste]]、[[Ownership]]、[[Allocation-Economy]]
- [[Evaluation-Integrity]]、[[Validation-Pipeline]]、[[Goodharts-Law]]
- [[Organization-as-Agent-Harness]]、[[AI-First]]、[[Human-Governor-Agent-Operator]]
- [[Decision-Centric-Architecture]]、[[Agent-Observability]]
