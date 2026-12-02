---
type: source-summary
title: "AI researchers debate how close we are to recursive self-improvement"
canonical_url: "https://www.dwarkesh.com/p/john-beren-charlie"
source_locator:
  - "00:00:00–00:18:39：RSI 失败情景、模型判断/self-checking、代码生成与生产率的差距"
  - "00:28:06–00:45:24：自动化 AI 研究员的训练、目标定义、长程 RL 与 AGI"
  - "00:45:24–01:18:03：sim-to-real、部署数据、hive mind、持续学习与灾难性遗忘"
  - "01:18:03–01:28:32：RL 的高信噪比、Move 37、熵坍缩与时间预测分歧"
raw_state: full
raw_storage: r2
created: "2026-09-13"
updated: "2026-11-29"
tags:
  - source-summary
  - agentic-engineering
evidence_level: low
claim_type: mixed
transcript_url: "https://www.dwarkesh.com/p/john-beren-charlie?showTranscript=true"
---

# AI researchers debate how close we are to recursive self-improvement

> 2026-09-11 Dwarkesh Patel圆桌，John Schulman、Beren Millidge、Charlie O’Neill；本地Raw保存约97分钟的公开转写。本轮回核主要章节及结尾预测，未重听音频、核全部转写措辞或逐项验证嘉宾引用的外部研究。观点与情景不作实证。

## 编译摘要

### 1. 浓缩

- 00:00–00:18:39：Millidge提出持续sim-to-real gap、泛化及持续学习困难作为可能停滞原因；Schulman强调判断、自检及工程瓶颈；O’Neill区分沿当前范式增量改进与发现新范式。固定目标的优化与目标选择并非同一任务。Schulman认为行为规范和目标定义仍需要人类判断；这不是人类永远垄断选题的实证。
- 00:18:39–00:28:06：关于蒸馏与竞争，Schulman区分环境难度与现实性；匹配难题基准不保证匹配真实多目标协作，蒸馏需要代表性prompt分布。有关特定供应商训练数据、模型内部配置及中转数据交易为嘉宾推测，未核证据与授权，不作事实。蒸馏能否保持领先或超越教师不是简单理论上界。
- 00:28:06–00:45:24：研究员训练的候选机制包括人类反馈、构造多步练习环境、基于先前研发失败设计任务，以及从简化目标逐步恢复现实约束。Schulman强调先检验直觉是否有信号，再提高环境现实性；领域训练也可能降低现场适应成本。可验证任务的泛化程度不确定，不能从环境扩容推出自主研究完成。
- 00:45:24–01:18:03：部署轨迹可在后续版本预训练或mid-training使用，也可通过外部记忆、LoRA/cartridge等进行局部适配；不等于每个线上实例即时更新权重。O’Neill转述连续小样本SFT/on-policy distillation的遗忘及旧能力退化、RL写入特定知识困难，以及Cursor在线更新与回归门的案例，未给实验或独立记录；Schulman指出自然反馈的奖励代理与商业激励。非平稳组织任务和累积式研究有所不同，但分类不完备。主持人关于人类与模型样本效率的数量级比较、12×数据与3.7×架构小规模结果及各嘉宾模型参数推测均未获实验数据；不外推至前沿规模。
- 01:18:03–01:28:32：Millidge认为mid-training warm-start与奖励信号、O’Neill认为较大采样组及任务视野迁移是RL进展候选解释；Schulman关注输出多样性减少，Millidge认为环境及评分器覆盖可影响此问题。约80% warm-start、视野翻倍、相变及RL熵坍缩均为讨论/转述，未复核相应实验，不作固定比例或训练定律。创造性搜索与输出多样性是不同评测对象。
- 01:28:32–结束：普通远程白领、AI研究者10×产出及全部计算机认知工作的回答明显不同；O’Neill对研究者10×估5–10年，Schulman约2年，Millidge强调少量实验反馈循环也可能大幅改善。估计依赖任务定义、接口、长期适应及人的责任，非共同概率分布或截至某日必达。预测用于识别分歧而非排名。

### 2. 质疑

- 跨代训练回流、推理时适配、外部记忆、在线参数更新及自主构建继任者分别测；不能由讨论断定厂商已用某类用户数据、模型容量必然足够、RL一定优于SFT或持续学习存在固定成熟顺序。
- 研究执行、问题定义、环境构造、独立结果判定、资源投入和真实部署效果须分别核验。Benchmark目标可简化，但简化有效性必须回到现实任务；目标、奖励、评估与发布权限不应由候选自由改写。
- 本轮对现有编译主张及主要原段完成核验，未逐字重放全长转写、查全部外引论文或运行训练。来源为圆桌讨论，medium降low（保留观点归属），不把多位嘉宾的共同讨论作多组独立实验。

### 3. 对标

- [[Recursive-Self-Improvement]]、[[Research-Taste]]：区分自主执行、跨任务改进、研究方向及改进器本身。
- [[Continual-Learning]]、[[Model-Distillation]]：更新对象、数据覆盖、稳定性及反馈权限。
- [[Agent-Verification]]、[[Agent-Harness]]、[[Task-Horizon]]：环境代表性、真实终态及持续能力；独立验证与搜索预算是工程条件，不保证递归增长。

## 关联概念

- [[Recursive-Self-Improvement]]
- [[Continual-Learning]]
- [[Task-Horizon]]
- [[Agent-Verification]]
- [[Agent-Harness]]
- [[Research-Taste]]
- [[Taste]]
