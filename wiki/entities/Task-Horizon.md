---
type: entity
title: Task Horizon
aliases:
  - Task Horizon
  - 任务视野
  - Horizon Length
  - AI Task Horizon
  - Long-Horizon Execution
  - 长程任务执行
definition: "给定任务集、评测设置及成功概率阈值，模型或Agent能完成的任务对应的人类参考时长之估计；非模型持续运行时间或可替代岗位尺度。"
created: 2026-06-06
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - ai-capability
  - AI-frontier
  - agentic-engineering
related_entities:
  - "[[Recursive-Self-Improvement]]"
  - "[[Anthropic]]"
  - "[[Coding-Agents]]"
  - "[[Agentic-Engineering]]"
  - "[[SWE-Bench]]"
  - "[[CORE-Bench]]"
  - "[[AI-Capability-Gap]]"
  - "[[Agent-Adoption-Curve]]"
source_raw:
  - "[[20260604-anthropic-recursive-self-improvement]]"
  - "[[how-agents-are-transforming-work]]"
---

# Task Horizon（任务视野）

> [!definition] 定义
> 给定任务集、评测设置及成功概率阈值，模型或Agent能完成的任务所对应的人类参考完成时长之估计。它描述特定任务难度与可靠性关系，不是模型实际墙钟运行时间、持续自治时长、所有领域能力或岗位替代尺度。

## 关键数据点

- 第93轮核[METR Time Horizons](https://metr.org/time-horizons/)（页面最后更新2026-09-08且已停止主动更新）：以任务的人类参考完成时间与Agent成功数据拟合logistic curve，求50%或80%预测成功概率交点。TH1.1较TH1.0扩大任务集；主要软件/ML/安全、独立明确且可自动判分的任务，不覆盖全部真实工作。多数人类时长取成功专家完成时长几何均值，部分用专家估计/QA时长；缺少项目背景可能高估熟悉业务的专家耗时。页面明确现任务集超过16h测量不可靠；未核新一代测量或复算拟合。
- [METR 2026-01-22研究笔记](https://metr.org/notes/2026-01-22-time-horizon-limitations/)以Opus4.5 50%-horizon约4h49min、bootstrap 95% CI 1h49min–20h25min说明误差，非当前排名或运行时间。历史区间常有约2倍尺度，视觉电脑任务在其引用后续研究中时长估计低40–100倍；后续领域研究本轮未核原文。域间分数及轻微排名差异不宜泛化。
- [[20260604-anthropic-recursive-self-improvement]] 第86轮核2026-06报告转述历史趋势：Opus3约4min、Sonnet3.7约90min、Opus4.6约12h，50%可靠性及约4个月翻倍为历史估计。不是Anthropic独立实测连续运行；未复算各点及趋势或确认与现TH1.1完全同版本。不可机械外推。
- [[how-agents-are-transforming-work]] 第60轮已核编译回读：2026-05个人用户随机0.1%样本，LLM估计请求人类工作时长；至少一次超过30min/1h/8h的用户比例80.6/70.2/25.6%，非成功或每天使用。内部日活P99到6月每日累计60+h agent turns可并行重叠，非自然日或节省人类工时。两样本与METR能力测量不同，不能互证。
- [[20260708-towards-autonomous-software-dev]] 第93轮核[EvoClaw](https://arxiv.org/html/2603.13428v1) §4–5：98依赖里程碑，持续工作区与独立canonical reset对比；15配置中连续最高Score38.03%、最高Resolve13.37%，独立Score>80%。Score按每里程碑修复/回归的调和均值，非同一解决率曲线；需求由外部DAG给出。累积状态与回归风险不能仅以参考时长解释，也不直接证明通用时间衰减规律。

## 前提与局限性

| 维度 | 适用证据 |
|---|---|
| 参考任务难度 | 同任务域、人类时间估计、成功阈值和区间 |
| 实际运行时长 | 墙钟、等待、并发、资源及停止/恢复 |
| 连续演化 | 版本、历史依赖、累计回归及多任务终态 |
| 生命周期自治 | 实际职责、权限、监督与独立准入 |
| 工作收益 | 采用率、合格成果、人工审查及总成本 |

- 50%概率不是生产SLO；阈值、任务抽样、长任务稀少、基线估计及拟合不确定性都影响结果。80%时间视野也不保证任意短任务成功；多次相关任务不能默认独立。
- 按实际任务质量与风险选择委派范围，隔离单次成功、持久复用与累计可靠性，不把长时长请求当自治提升证据。未重新拟合METR、核全部领域研究、执行EvoClaw或取得OpenAI用户级数据。medium/mixed。

## 关联概念

- [[SWE-Bench]]、[[CORE-Bench]] — 任务评测。
- [[Software-Development-Autonomy-Levels]]、[[Coding-Agents]] — 职责及连续执行。
- [[Recursive-Self-Improvement]]、[[AI-Capability-Gap]] — 能力变化及边界。
- [[Allocation-Economy]]、[[Agent-Adoption-Curve]] — 使用与真实收益。
