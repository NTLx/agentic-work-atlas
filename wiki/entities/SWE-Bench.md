---
type: entity
title: SWE-Bench
aliases:
  - SWE-Bench
  - SWE-bench
  - Software Engineering Benchmark
definition: "给定真实软件问题及仓库基线，以指定测试检查候选补丁是否解决任务的基准家族；分数依赖版本、任务、执行设置和测试有效性。"
created: 2026-06-06
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - benchmark
  - software-engineering
  - AI-evaluation
related_entities:
  - "[[CORE-Bench]]"
  - "[[Task-Horizon]]"
  - "[[Coding-Agents]]"
  - "[[Agentic-Engineering]]"
  - "[[Evaluation-Integrity]]"
source_raw:
  - "[[20260604-anthropic-recursive-self-improvement]]"
  - "[[20260708-openai-swe-bench-pro-audit]]"
---

# SWE-Bench

> [!definition] 定义
> 给定真实软件问题及仓库基线，以指定测试检查候选补丁是否解决任务的基准家族。分数依赖版本、任务、执行设置和测试有效性，不直接衡量修复耗时、业务价值或长期自主维护。

## 关键数据点

- 第93轮核[官方FAQ](https://www.swebench.com/SWE-bench/faq/)：原始2294项、Lite300、Verified500、Multimodal100（截图/UI）、Multilingual300（9语言42仓库）。Docker中应用补丁运行测试，分别记录总数、submitted、completed、resolved、unresolved、empty patch、errors；FAQ的resolution rate分母为submitted，报告应显式说明全任务覆盖与失败处理。Pro为不同数据集，不直接等同原始或Verified。
- [OpenAI Verified审计](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) 2026-02-23：500项中选择模型常失败的27.6%子集，至少59.4%被审题存在拒绝功能正确解的测试；非全部500题59.4%。测试窄/宽及题目/参考补丁再现提示训练污染，未获完整训练数据；作者停止报告Verified并当时建议Pro。
- [[20260708-openai-swe-bench-pro-audit]] 第93轮核07-08原文：731公开题→自动筛286→Codex调查加研究员终判200（27.4%）、5工程师/题审249（34.1%），全731为分母、深审非随机全样本。人工与管线问题类别74%重合，低覆盖为最常见问题9.4% vs4.1%，多标签不相加。错拒、错放、提示不足/误导及gold patch偏差均需核。作者撤回Pro推荐；约30%为作者估计，非无偏全库坏题率或其它split结果。
- [[20260708-towards-autonomous-software-dev]] 第93轮补核EvoClaw v1：连续评测使用累积工作区及独立快照；最佳综合Score38.03%、最高完全解决率13.37%来自不同配置。Recall/Precision调和均值非SWE-bench二元解决率，独立设置>80%不能与13.37%直接算同指标下降。见[[Software-Development-Autonomy-Levels]]。
- [[20260604-anthropic-recursive-self-improvement]] 第86轮核历史报告关于基准饱和的描述，未复算完整时间序列；饱和可能受任务难度、污染及测量上限影响，不证明普遍开发能力。

## 前提与局限性

- 按同一版本、任务子集、工具/Harness、模型、预算、采样及重复数比较；区分无效运行与真正失败，披露分母和统计不确定性。公开题目可能训练暴露，不能用得分单独判生产能力。
- 先检查需求是否完整、测试是否真实约束业务、参考方案是否非唯一实现、环境可运行及失败原因；保留独立留出/真实任务、回归、权限、安全与全部成本。
- 本轮核官方FAQ及两次OpenAI审计、EvoClaw相关章节，未运行基准、复核全部任务/标注或测试数据、重算分数或验证训练污染。新增官方资料仅补证，medium/mixed。

## 关联概念

- [[CORE-Bench]]、[[Task-Horizon]] — 不同评测合同。
- [[Evaluation-Integrity]]、[[Agent-Verification]] — 基准质量与独立验收。
- [[Coding-Agents]]、[[Software-Development-Autonomy-Levels]] — 执行与责任。
