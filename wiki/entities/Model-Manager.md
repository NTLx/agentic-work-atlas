---
type: entity
title: Model Manager
aliases:
  - Model Manager
definition: "Dan Shipper提出的任务委托、模型选择、质量评估及编辑角色；效果取决于实际任务和成本风险"
created: 2026-04-10
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - management
  - skills
related_entities:
  - '[[Allocation-Economy]]'
  - '[[Agentic-Engineering]]'
  - '[[Taste]]'
source_raw:
  - '[[The Knowledge Economy Is Over. Welcome to the Allocation Economy.]]'
  - '[[Management as AI superpower]]'
---

# Model Manager（模型管理者）

> [!definition] 定义
> Dan Shipper在2024年文章中提出的角色：向AI模型分配任务、选择适当执行者、评估和编辑输出。不是所有个人贡献者必然成为正式管理者，也不意味着领域知识不再重要。

## 核心能力

| 能力（Shipper原框架） | 操作化（本库综合） |
|---|---|
| Coherent vision | 明确目标、上下文、约束、交付物及验收标准 |
| Clear taste | 能解释偏好、质量问题与可接受差异，不以主观满意替代事实和安全 |
| Evaluating talent | 用代表性任务测试模型、工具与组合成本；选择、分解或不委托 |
| Knowing when to get into the details | 根据风险、证据和可逆性设置检查点、升级及最终验收 |

## 委托决策

[[Management as AI superpower]]中Mollick提出三个变量：人工基准时间H、单次达到质量门槛的概率p、每次请求/等待/评估的总过程时间A。以下是本库在明确假设下的形式化，并与GDPval原论文附录A.2.1一致，而不是Mollick文章中独立验证的通用公式：

- 一次尝试后，若识别为不合格便由人从头完成：期望时间为 A + (1-p)H；相对人工节省 pH-A。若A小于pH且风险可接受，才有预期时间收益。
- 若每次尝试独立、p及A固定且大于零，最多尝试n次后人工兜底：期望时间为 A[1-(1-p)^n]/p + (1-p)^n H。无限重试的A/p是理想数学极限，不是生产策略。
- p应以真实任务和独立验收校准，而非直接用benchmark胜出率；若误收错误、纠正代价非H、迭代学习或并行等待存在，须改变模型。区分人工投入、端到端时延、模型/工具成本及风险损失；不应重复计入A已经包含的审查时间。

## 关键数据点

- Shipper [2024-01-19原文](https://every.to/chain-of-thought/the-knowledge-economy-is-over-welcome-to-the-allocation-economy) L38–96：四种能力、逐步委托微技能及采用惯性是观点，非人员绩效试验。
- Mollick [2026-01-27原文](https://www.oneusefulthing.org/p/management-as-ai-superpower) L16–59：四天创业课堂原型及相较以往整学期进展约一个数量级为教师估计；未报告样本量、匹配对照或商业结果。
- [GDPval v1](https://arxiv.org/html/2510.04374v1) A.2.1：220题gold子集人工基准均值404分钟（经专家复核的自报），专家评分时间均值109分钟（监测首轮比较），非每题固定7h和1h。原论文以模型胜率作为代理，Table 2 GPT-5一次+兜底速度/成本1.12x/1.18x，无限重试模型1.39x/1.63x，未计人工交付审查或灾难性错误。非实测工作流。
- [GPT-5.2发布表](https://openai.com/index/introducing-gpt-5-2/) 2025-12-11：Thinking/Pro胜或平70.9%/74.1%，明确胜出49.8%/60.0%，强制分胜负61.0%/67.6%，不同评分口径。Mollick约72%和1h检查为情景近似，不可直接等同p或实测节省3h。

## 前提与局限性

2026-11-29回读两项本地Raw全文及canonical正文，核GDPval v1附录A.2.1与发布表。medium/mixed：委托框架及明确数学假设可复核，生产效果需验证。专家知识有助于规格、检测和纠错，不是被委托替代的必要剩余物；模型自评、权限与责任不同于人类管理。优先进行低风险、可恢复、可验收任务的小样本对照；设有限预算、真实终态及独立检查。未复算GDPval逐题数据、测实际工作流或课堂效果。新增论文及官方发布材料待正式来源晋升。

## 关联概念

- [[Allocation-Economy]]、[[Dan-Shipper]]、[[Ethan-Mollick]]
- [[Agentic-Engineering]]、[[Taste]]、[[Judgment]]、[[Decision-Quality]]
- [[Agent-Verification]]、[[Input-Output-Outcome]]
