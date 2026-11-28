---
type: entity
title: Distributional Alignment
aliases:
  - Distributional Alignment
  - 分布对齐
  - 任务分布对齐
  - 训练历史对齐
definition: "训练经历与目标工作负载在输入、任务、输出要求和失败模式上的适配程度；是待检验的性能解释因素，不是已定义的单一距离指标。"
created: 2026-05-24
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI-evaluation
  - enterprise-AI
  - model-selection
related_entities:
  - "[[Specialized-Small-Models]]"
  - "[[Specialization-Compounds]]"
  - "[[Layered-AI-Sourcing]]"
  - "[[Evaluation-Set]]"
  - "[[Verifiability]]"
  - "[[Model-Safety-Divergence]]"
source_raw:
  - "[[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]]"
  - "[[20260528-ai-model-simulation]]"
---

# Distributional Alignment（分布对齐）

> [!definition] 定义
> 训练经历与目标工作负载在输入、任务、输出要求和失败模式上的适配程度。此处讨论任务适配，不等于模型安全对齐或已测量的统计距离。

## 关键数据点

- [[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]]：核[DharmaOCR论文](https://arxiv.org/html/2604.14314v1) §5.1、Table 1、§7.2。496个巴西葡语OCR样本，量化3B Lite综合分0.911，7B Full 0.925，Opus 4.6 0.833；综合分为编辑相似度和BLEU均值，不是完整任务正确率。商业API未测退化率；约52倍为特定价格/推理设施的成本估计。
- Nanonets-OCR2-3B与通用Qwen2.5-VL-3B经目标域SFT+DPO后分别0.921、0.793，退化0.20%、1.41%。同架构及下游流程使起点比较有意义，但已有数据、目标和训练量未独立控制，不证明任务距离是唯一原因；细节与矛盾见[[Specialization-Compounds]]。
- 论文称benchmark样本未用于本研究训练；公开样本可能与其他模型训练经历重叠，本轮未复核数据或泄漏。不得把厂商结论解释成参数规模、架构、算力或推理设置无关。
- [[20260528-ai-model-simulation]] 已核编译回读：Emergence World观察到不同配置的行为差异，未控制训练历史或测量任务分布距离，不能作为分布对齐导致安全差异的证据。

## 前提与局限性

- 先用真实目标任务、数据类型、语言、难度、边界情况和合法输出定义部署分布；对样本覆盖、任务难度、长尾与变化进行分层测试。输入相似并不保证输出规范、工具行为或安全可靠。
- 模型训练历史通常不可完全观测，不能由厂商叙述或单一benchmark分数反推具体训练距离。匹配部署环境、版本、提示、工具及预算比较多种方案，记录失败类型与不确定性。
- 任务适配也可通过检索、工具、规则、提示及工作流改善；不将其与参数训练混同。不同任务上可能有权衡，安全权限需独立控制和测试。
- 本页为特定OCR对照及采购启发，非统一因果度量；未独立复现。

## 关联概念

- [[Specialized-Small-Models]]、[[Specialization-Compounds]] — 模型与适配路径。
- [[Layered-AI-Sourcing]]、[[Evaluation-Set]]、[[Verifiability]] — 实际任务验收。
- [[Model-Safety-Divergence]] — 独立的行为风险问题，不是本概念的实证。
