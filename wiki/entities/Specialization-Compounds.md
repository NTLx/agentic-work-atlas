---
type: entity
title: Specialization Compounds
aliases:
  - Specialization Compounds
  - 专门化会复利
  - 专门化层级
  - 逐级专门化
definition: "从相关领域已有训练的模型出发再做目标域适配，可能比直接适配通用起点更有效；属于经验性训练路径假设而非数学复利定律。"
created: 2026-05-24
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - enterprise-AI
  - model-selection
related_entities:
  - "[[Distributional-Alignment]]"
  - "[[Specialized-Small-Models]]"
  - "[[Evaluation-Set]]"
  - "[[Deployment-Product-Flywheel]]"
  - "[[Hardware-Sovereignty]]"
  - "[[Layered-AI-Sourcing]]"
  - "[[Verifiability]]"
source_raw:
  - "[[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]]"
  - "[[Improving token efficiency in GitHub Agentic Workflows]]"
---

# Specialization Compounds（专门化会复利）

> [!definition] 定义
> 从相关领域已有训练的模型出发再做目标域适配，可能比直接适配通用起点更有效。所谓复利是经验性比喻，不表示每次训练必然增加能力或按固定速率增长。

## 关键数据点

- [DharmaOCR论文](https://arxiv.org/html/2604.14314v1) Table 1、§7.2，比对同架构起点及目标域SFT+DPO：

| 起点 | OCR综合分 | 退化率 |
|---|---:|---:|
| Qwen2.5-VL-7B | 0.906 | 1.01% |
| olmOCR-2-7B | 0.927 | 0.40% |
| Qwen2.5-VL-3B | 0.793 | 1.41% |
| Nanonets-OCR2-3B | 0.921 | 0.20% |

- 以上为Table 1与§7.2口径；Table 2的olmOCR-2-7B DPO退化率另列0.60%，原论文内部不一致，未获原始轨迹判定。3B通用起点SFT单独分数0.819，高于SFT+DPO的0.793，且vanilla退化率0.60%低于训练后的1.41%；故训练阶段并非所有指标单调改善。
- 两组起点的已有训练数据、目标、预算和能力可能不同，不是独立随机操纵「分布距离」；同架构与共同下游流程仅部分控制变量。作者提出三级（通用→OCR→特定域）及未来第N级，是候选设计，不是已验证多阶段增长曲线。
- [[Improving token efficiency in GitHub Agentic Workflows]] 已核编译：工作流、工具、上下文调整可减少运行成本，但不改变权重训练历史，不作为训练复利的证据。

## 前提与局限性

- 将现成专家起点、直接适配、逐级适配、无需训练的检索/工具/提示等纳入代表性评测；记录训练数据来源、预算、超参、版本及适配前后结果，避免只报告最佳checkpoint。
- 对真实失败进行授权收集、去重及核验；训练集与独立holdout分开，分别评估域内、长尾、域外、关键错误、退化和全成本。重复适配可能过拟合、遗忘或累积错误。
- 评测可由组织自持或受可信约束的外部方案提供，不强制产权或本地部署。数据回流本身不证明持续提升；按可复验增益决定是否进一步训练。
- 证据来自厂商单一领域两组模型对比，未复训、未核全部训练数据重合或独立验证，不推出普遍层级定律。

## 关联概念

- [[Distributional-Alignment]]、[[Specialized-Small-Models]] — 起点与目标任务。
- [[Evaluation-Set]]、[[Verifiability]]、[[Deployment-Product-Flywheel]] — 反馈及独立验收。
- [[Hardware-Sovereignty]]、[[Layered-AI-Sourcing]] — 部署选择而非必要条件。
