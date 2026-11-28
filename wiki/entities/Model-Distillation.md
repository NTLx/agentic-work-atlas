---
type: entity
title: Model Distillation
aliases:
  - Model Distillation
  - 模型蒸馏
  - Knowledge Distillation
definition: "利用教师模型的概率分布、输出或其他监督信号训练学生模型以迁移特定能力的技术；压缩是常见目标而非必要定义，不保证能力或成本优势。"
created: 2026-05-30
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI
  - machine-learning
related_entities:
  - "[[Adversarial-Distillation]]"
  - "[[Continual-Learning]]"
  - "[[World-Model]]"
  - "[[Agentic-Engineering]]"
  - "[[Token-Supply-Chain]]"
source_raw:
  - "[[20260529-gemini-co-leads-origins]]"
  - "[[20260727-vectoral-token-relay-market]]"
---

# Model Distillation（模型蒸馏）

> [!definition] 定义
> 利用教师模型的概率分布、输出或其他监督信号训练学生模型以迁移特定能力。压缩是常见目标，但学生不一定参数更少，也可使用原训练数据或额外数据；不保证继承全部能力。

## 关键数据点

- Hinton、Vinyals、Dean [Distilling the Knowledge in a Neural Network](https://arxiv.org/html/1503.02531v1)（2015-03-09）§2：使用提高softmax温度的软目标训练学生，可同时用真实标签的交叉熵；合并时按温度平方补偿软目标梯度量级。教师可为ensemble或单模型，transfer set可以无标签也可以是原训练集。论文明确承接早期模型压缩研究。
- §3 MNIST：两个1200单元隐层教师67个测试错误，两个800单元隐层学生硬标签146个错误、加温度20软目标74个错误。§4.1 Table1语音：约85M参数单模型baseline帧准确率58.9%、WER10.9%；10个同架构ensemble 61.1%/10.7%，蒸馏单模型60.8%/10.7%。这里主要减少ensemble推理开销，不是学生必然小于每个教师。§6 Table5使用全数据训练的教师给3%数据生成软目标，学生57.0%帧准确率、同3%硬标签44.5%、全数据硬标签58.9%；不表示总数据投入只需3%。
- [[20260529-gemini-co-leads-origins]] 本地转写00:19:02–00:21:31：Vinyals称下一代Flash可超过前代Pro，Dean称基本精神与原论文相同、可用单一强教师，未披露训练配方、模型尺寸或统一评测。00:12:33段回忆50模型/3亿图片蒸馏历史；2015论文§5 JFT为1亿图、61专家、ensemble top1 25.0%→26.1%，并非该回忆的同一组实证。保留差异，不能互相替代或推断代际提升全部由蒸馏导致。
- [[20260728-bytebytego-llm-search-integration-depth]] 本轮核Instacart[官方SRL案例](https://company.instacart.com/tech-innovation/building-the-intent-engine-how-instacart-is-revamping-query-understanding-with-llms)：离线教师加RAG和校验生成训练集，LoRA适配8B学生；F1 95.7% vs 95.8%，precision/recall有取舍。属于生成标签的训练路径，不等同于取得全logits或经典温度蒸馏。未披露完整成本与训练细节。
- [[20260727-vectoral-token-relay-market]] 第81轮核：匿名论坛关于蒸馏产业规模及收益未获独立验证；合法与未经授权的训练、凭据访问及合同分别审查，不能将蒸馏本身等同欺诈。

## 前提与局限性

- 软分布、采样输出、隐藏表示或在线教师反馈提供不同信息量。训练目标、教师质量、学生容量、数据覆盖、错误传播与部署约束共同决定效果；输出SFT、强化学习、量化和提示工程不自动等同蒸馏。
- 真实标签、其他教师、额外数据及不同优化可能使学生在某些指标超过教师；教师分数不是一般数学上界。容量限制不证明存在已知代际进步上限，撤回无依据的信息论地板及固定压缩规律。
- 蒸馏需要计入教师生成、数据验证、训练、学生服务、失败及维护成本；推理时预算仍须独立测量。用代表性holdout评估域内/域外、错误、拒绝、安全及总成本。
- 访谈中人类词数与模型token训练量约千倍是粗略类比，且Noam提出人类已有先验；没有同口径学习实验，不是数据效率测量。
- 本轮核原论文指定章节及访谈转写，未复训、核Gemini内部配方或证明所有小模型更快更便宜。[[Adversarial-Distillation]] 是不同的组织行为概念，不推断技术蒸馏不存在信任与激励问题。

## 关联概念

- [[Specialization-Compounds]]、[[Distributional-Alignment]]、[[Specialized-Small-Models]] — 训练路径与任务适配。
- [[Continual-Learning]]、[[World-Model]] — 不同的学习与表征问题。
- [[Agentic-Engineering]]、[[Token-Supply-Chain]]、[[Adversarial-Distillation]] — 成本、授权及概念区分。
