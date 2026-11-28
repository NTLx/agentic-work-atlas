---
type: entity
title: Sequence Packing
aliases:
  - 序列打包
definition: "将多条训练序列组织进长度预算内以减少padding或无效计算的技术；须正确处理样本边界、位置和loss mask，实际收益取决于实现及数据。"
created: 2026-05-10
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - training
  - AMD
related_entities:
  - "[[Dual-Tier-LLM-Architecture]]"
  - "[[Hardware-Sovereignty]]"
  - "[[Specialized-Small-Models]]"
  - "[[Enterprise-AI-Model-Sourcing]]"
  - "[[Verifiable-Agent-Engineering]]"
source_raw:
  - "[[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]"
---

# Sequence Packing（序列打包）

> [!definition] 定义
> 将多条训练序列组织进长度预算内以减少padding或无效计算。不同框架的拼接、切分、注意力隔离及无padding实现不同，不保证显存、速度或质量固定改善。

## 关键数据点

- [HF TRL SFTTrainer文档](https://huggingface.co/docs/trl/en/sft_trainer)（2026-11-29查阅，未固定历史版本）：SFTConfig支持packing=True，以max_length定义长度，并区分bfd、bfd_split、wrapped策略；后两种可切分，wrapped可能截断样本边界。padding-free路径依实现/attention backend支持；训练与eval packing可分别配置。不能把旧max_seq_length或一组配置当所有版本兼容的命令。
- [[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]] 已核Source及Raw §5.4、§8：作者将短病例拼到2048 token，报告Unsloth kernels+packing组合使Tier1 266,854条语料约50分钟完成（5小时是预估而非实际未packing基线），约6倍不是packing单因素实测。GPU峰值约70%、11.3–16s/step、Unsloth约64GB/192GB；另报告1339 steps，若均属同次运行约4.2–6小时，与50分钟矛盾，未获日志区分。不可作为单卡训练预算。
- 6,800 vs 120 cases/hr约56.7倍是合成数据生成吞吐，非SFT训练加速；96,941合成样本约占语料36%，不是266,854独立真实患者。未证实临床效果或Tier2完整训练。

## 前提与局限性

- 保持目标语义：样本边界、EOS、position IDs、attention mask、label/loss mask及长样本切分正确；仅拼接不能保证跨样本无注意力或标签泄漏。按具体框架版本查实现，并用小样本比较packed与unpacked的有效token和loss。
- 比较相同数据、训练目标、有效token数、batch/梯度累积、硬件、精度和版本，记录tokens/s、显存峰值、wall time、截断比例、独立评测结果。不把steps减少直接等同训练成本同倍下降。
- 长度较短且差异大时可能更节省；注意力计算、内核支持、packing算法和额外处理成本均影响收益。配合LoRA/量化/内核优化时应分开消融，避免归因混淆。
- 本轮查文档并回读已核原型章节，未运行训练、验证框架边界行为或获得原型日志。吞吐提升不能代替数据治理、专业评审及任务验收。

## 关联概念

- [[Dual-Tier-LLM-Architecture]]、[[Specialized-Small-Models]] — 可选训练管线。
- [[Hardware-Sovereignty]]、[[Enterprise-AI-Model-Sourcing]] — 资源与采购。
- [[Verifiable-Agent-Engineering]]、[[Evaluation-Set]] — 质量与真实验收。
