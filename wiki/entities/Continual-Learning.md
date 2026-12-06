---
type: entity
title: Continual Learning
aliases:
  - Continual Learning
  - 持续学习
  - 连续学习
definition: "在随时间变化的数据、任务或环境中持续获得和更新能力，同时保持必要旧能力及学习新任务的能力；区分模型参数更新与系统层记忆适配。"
created: 2026-05-08
updated: 2026-12-06
tags:
  - AI
  - AGI
  - machine-learning
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Demis-Hassabis]]"
  - "[[Jagged-Intelligence]]"
  - "[[World-Model]]"
  - "[[Multi-Layer-Memory]]"
  - "[[Agent-Knowledge-Management]]"
  - "[[Scientific-Discovery-AI]]"
  - "[[Model-Distillation]]"
  - "[[Unified-Model-Strategy]]"
source_raw:
  - "[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]"
  - "[[Demis Hassabis: Agents, AGI & The Next Big Scientific Breakthrough]]"
  - "[[20260529-gemini-co-leads-origins]]"
  - "[[20260911-dwarkesh-recursive-self-improvement-debate]]"
  - "[[20261009-latentspace-periodic-synthesis-superintelligence]]"
---

# Continual Learning（持续学习）

> [!definition] 定义
> 在随时间变化的数据、任务或环境中持续获得、更新并利用知识，同时保持必要旧能力及学习新任务的能力。应明确学习对象、更新机制、任务分布与评价边界；模型参数学习不等于应用保存状态。

## 关键数据点

- Wang等[A Comprehensive Survey of Continual Learning](https://arxiv.org/abs/2302.00487)（2023-01-31预印本，IEEE TPAMI DOI 10.1109/TPAMI.2024.3367329）摘要将稳定性—可塑性、任务内/间泛化及资源效率作为目标，灾难性遗忘为核心挑战。Dohare等[Loss of plasticity in deep continual learning](https://www.nature.com/articles/s41586-024-07711-7)（2024）摘要及相关说明区分旧任务退化与新任务学习能力衰退；作者实验显示某些标准深度学习方法在持续学习条件中丧失可塑性。非所有模型/更新方式必然失败；本轮未核全部实验或复现。
- [[Demis Hassabis: Agents, AGI & The Next Big Scientific Breakthrough]] 第83轮核ASR：持续学习、长期推理、记忆与一致性为研究挑战，是否需要新架构突破仍有不确定性；睡眠/海马体启发及DQN历史为访谈回忆，未核神经科学及算法论文。固定权重不等于系统无状态。
- [[20260529-gemini-co-leads-origins]] 第82轮核转写：Kavukcuoglu分别讨论更灵活架构愿望、模型参与实验研发及不更新权重的知识库式学习；2027是预测，并非已实现在线自更新或架构必要条件。
- [[20260911-dwarkesh-recursive-self-improvement-debate]] 本轮定点核Raw L410–614：Millidge/O’Neill讨论部署数据进入下一代训练及模块化LoRA/cartridge，Schulman指出真实反馈奖励及商业激励问题。O’Neill描述连续小样本SFT及on-policy distillation可能遗忘，RL写入显式知识亦有困难；为研究者经验/观点，无公开匹配实验或统一结论。不得由访谈断定各厂商未经授权训练、在线更新已普及或RL普遍优于SFT。完整长访谈尚未核销。
- [[20261009-latentspace-periodic-synthesis-superintelligence]] 已核编译回读（00:53:16–01:06:06）：团队描述保存实验状态、对话、计算、仪器条件和负结果，以及按时间冻结当时可见证据训练决策；为数据与训练流程设计，不是每次物理实验结束即更新权重的验证。负结果需绑定具体条件。

- [[20260717-schema-harness-arc-agi]] 第85轮核[正式论文](https://arxiv.org/html/2609.39140v1) Appendix D.3：MazeBench单条轨迹学得运动规则后24852动作、至少35次compaction，在新房间保留58个顶层函数及类、补入几何并完成38步预测匹配路径。这是可执行外部知识的长程复用实例，不是跨独立任务、在线参数更新或普遍持续学习证据。

## Post-training：采样式 SFT 与密集自蒸馏的分界（2026-12）

[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]（22:09–38:36）把 SFT、on-policy self-distillation 与大规模 RL 放在同一研究图景中，但三者的优化对象不同，不能简单排成替代关系。

- **Finetuning with Sampling**：论文通过 MCMC 改变 off-policy 专家轨迹的采样分布，使训练样本更贴近参考模型当前分布，再进行 SFT。作者在化学、数学推理和医学问答等任务中报告，这种 SFT 可与若干 RL / on-policy 基线竞争，并在部分设置中取得更好的泛化或较少遗忘。[原论文](https://arxiv.org/abs/2610.02140)
- **Denser ≠ Better**：作者发现 SDPO 在教师信号稳定且对齐时能加速域内专门化，但在持续 post-training 中可能出现更差的 OOD 泛化、较强遗忘甚至 collapse；GRPO 在其设置中学习更保守、保留旧能力更好。密集 token 级监督也可能放大参数/响应漂移和格式伪影。[原论文](https://arxiv.org/abs/2607.01763)
- **MiMo-V2.6**：节目另以更大训练吞吐、更多样的 Agent 环境和 grader compute 说明 RL scaling 的另一条路线。[论文](https://arxiv.org/abs/2610.11959)。这不是上述 SFT 采样实验的直接对照。

**综合判断**：on-policy 本身不足以保证持续学习。教师稳定性、采样分布、监督粒度、奖励可信度、任务序列及旧/新能力验收共同决定结果。不能由单篇论文推出“SFT 普遍优于 RL”或“self-distillation 是持续学习默认解”。

**证据边界**：以上均为作者报告的特定模型、数据和任务结果；本轮未独立复现，也不代表所有模型家族、持续学习顺序或部署分布。

## 前提与局限性

| 机制 | 更新对象 | 验收 |
|---|---|---|
| 上下文内适配 | 当前推理信息及临时状态 | 当前任务、上下文重置后是否保留 |
| 外部记忆/Wiki/Skills | 可版本化知识、规则、经验 | 召回、时效、冲突、跨会话实际复用 |
| 适配器等模块 | 可训练或可替换模块 | 新任务增益、旧任务回归、模块冲突及回滚 |
| 周期性训练与蒸馏 | 模型版本及训练资产 | 独立holdout、旧/新能力、数据及全成本 |
| 在线参数学习 | 部署过程中模型参数 | 非平稳反馈、遗忘、可塑性、权限、版本控制 |

- 外部系统层学习可有实际效果，不必冒充权重学习；周期性训练也可能属于持续学习设置。区分何处更新、多久更新、更新对谁生效、效果是否持久，而非以单一时间尺度或是否更新权重判断价值。
- 经验进入长期层前须核授权、出处、时间、适用条件及验证；正确性与执行成功分别审查。错误或过时经验需可修订、撤销与重新评估；必要的遗忘也可能是合理目标。保留独立旧任务、新任务及分布变化测试，比较可塑性、稳定性和成本。
- 未复训模型或验证线上持续学习系统。跨代回流、运行时记忆及权重更新不存在本轮可证明的固定成熟顺序；不把生物类比、专家身份或预测当实证。

## 关联概念

- [[Multi-Layer-Memory]]、[[Agent-Knowledge-Management]]、[[LLM-Wiki]]、[[Context-Engineering]] — 外部知识与适配。
- [[Model-Distillation]]、[[Specialization-Compounds]]、[[Recursive-Self-Improvement]] — 训练与改进。
- [[World-Model]]、[[Scientific-Discovery-AI]]、[[Evaluation-Set]] — 预测、经验与验收。
