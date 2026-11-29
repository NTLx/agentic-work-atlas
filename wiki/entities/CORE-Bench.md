---
type: entity
title: CORE-Bench
aliases:
  - CORE-Bench
  - Computational Reproducibility Agent Benchmark
  - 计算可复现性智能体基准
definition: "评估 Agent 根据研究论文的代码与计算环境复现指定研究结果的基准；不等同通用推理、实际科学发现或任务视野测量。"
created: 2026-06-06
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - benchmark
  - reasoning
  - AI-evaluation
related_entities:
  - "[[SWE-Bench]]"
  - "[[Task-Horizon]]"
  - "[[Agentic-Engineering]]"
source_raw:
  - "[[20260604-anthropic-recursive-self-improvement]]"
---

# CORE-Bench

> [!definition] 定义
> Computational Reproducibility Agent Benchmark：评估Agent使用研究代码和数据取得指定计算结果的基准，不等同通用推理、科学假设验证或任务视野测量。

## 任务构造

[原论文arXiv:2409.11363v2](https://arxiv.org/html/2409.11363v2)（2026-06-22修订，初稿2024-09-17）§2、Table 3：从CodeOcean预筛选90篇可复现论文，45训练/45测试；同一论文在三个难度复用相同问题，270任务、181个独特问题（每论文1–8个）。Easy提供已运行输出；Medium提供Dockerfile及README；Hard需自行安装依赖、找命令并运行。全部问题正确才计该任务成功；作者人工复现每个capsule三次，以预测区间评价随机数值（17/181问题有随机答案）。因此结果评价与执行轨迹、真正独立复现及科研有效性须区分。

## 关键数据点

| 测试集，Table 5 | Easy | Medium | Hard |
|---|---:|---:|---:|
| CORE-Agent / GPT-4o | 60.00% | 57.78% | 21.48% |
| CORE-Agent / GPT-4o-mini | 44.44% | 32.59% | 16.30% |
| AutoGPT / GPT-4o | 35.56% | 37.78% | 6.67% |
| AutoGPT / GPT-4o-mini | 8.89% | 2.22% | 2.22% |

2024年模型快照，CORE-Agent三次运行均值、AutoGPT一次；每任务2小时、API费用上限4美元，不含全成本。附录C Table A3的Easy GPT-4o数字60.60%与Table 5的60.00%不一致，本页保留主表，未复算。Hard GPT-4o的附录C.3–4以至少一次成功与每次成功区分：三次pass@3 31.1%，pass^∧3 8.89%；与主表三次平均pass@1不是同一统计量。不能用重复尝试中的最好结果代替持续可靠性。

## 前提与局限性

2026-11-29回核v2摘要、§2–3关键段、Table5、§4.1–4.3及附录C.2–4、A.4；未重新运行、核全部附录/任务或复算数据。选择已可复现论文意味着不能估计实际发表论文总体可复现性。CORE-Agent通过程序检查report.json键及针对训练集失败调整提示，不能证明所有改进由某单一机制产生。环境、依赖、评分、预算及模型/harness均影响成绩。

Anthropic [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) L46–53将该基准2024年约20%至十五个月后饱和概括为能力增长例子，并非低个位数（旧Raw摘编错误）；未给逐点可比成绩、设置及独立饱和验证，故不将其当作完整增长曲线。[[20260604-anthropic-recursive-self-improvement]]已修正该口径。保持medium/mixed，原论文待正式来源晋升。

## 关联概念

- [[SWE-Bench]] — 不同软件任务与验收
- [[Task-Horizon]] — 人类参考时长与成功率，非本基准指标
- [[Agentic-Engineering]] — 执行环境及可复现证据
