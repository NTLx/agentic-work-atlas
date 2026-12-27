---
type: entity
title: Mechanistic Interpretability
aliases:
  - 机制可解释性
  - Mechanistic Interpretability
  - Mech Interp
definition: "通过测量、解码并因果干预模型内部激活与计算结构，解释模型为何产生某类行为的研究方法"
created: 2026-10-18
updated: 2026-12-27
evidence_level: medium
claim_type: mixed
tags:
  - interpretability
  - ai-safety
  - llm
related_entities:
  - "[[Model-Introspection]]"
  - "[[Agent-Verification]]"
  - "[[World-Model]]"
source_raw:
  - "[[20261226-latentspace-goodfire-daniel-balsam]]"
  - "[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]"
  - "[[20261018-lenny-emmanuel-ameisen-interpretability]]"
  - "[[20260923-latentspace-eric-biosecurity]]"
  - "[[20261010-latentspace-biohub-deepmind-protein-folding]]"
---

# Mechanistic Interpretability（机制可解释性）

> [!definition] 定义
> **Mechanistic Interpretability** 不是让模型“解释自己”，而是直接研究模型内部计算：记录中间激活、寻找稳定表征或 circuit 候选，再通过干预内部状态观察行为是否按预测改变，从而逐步建立可检验的机制解释。

## 关键数据点

- Ameisen 描述的标准路径是：在大量输入上记录 intermediate activations → 找稳定 representation / circuit 候选 → 直接修改内部状态 → 检查行为是否按预测变化。
- 访谈描述跨模态、语言和上下文表征的复用，不能泛化为所有概念共享唯一方向。2024年Claude 3 Sonnet特征研究及2025年Claude 3.5 Haiku跨语言案例提供特定模型证据。
- 特定诗歌任务存在提前表征韵脚、干预后改变生成的证据；不等同于所有token反复读取同一计划，或跨任务长程规划已获证明。
- Golden Gate Claude 是可解释性因果干预的直观案例：持续增强特定概念特征后，模型行为系统性偏向该概念。
- “36”异常为研究者访谈中的调试案例：报告在计算前观察偏置、追溯错误标注训练样本；未取得独立实验报告或数据。

## 核心方法

最小实验闭环可以概括为：

~~~text
controlled inputs
      ↓
record activations / intermediate states
      ↓
identify representation or circuit candidates
      ↓
intervene on the internal state
      ↓
measure behavioral consequence
      ↓
refine the mechanism hypothesis
~~~

Ameisen 在 2026-10 的访谈中给出两个关键层次：首先在大量文本上记录中间数值，寻找只在特定语言、对象或语义概念出现时稳定激活的模式；随后直接修改这些激活，检查模型行为是否发生预期变化。Golden Gate Claude 是这种因果干预思路的直观案例：研究者找到与 Golden Gate Bridge 相关的内部特征后持续增强它，模型行为随之系统性偏向该概念。

**判断**：相关表征可产生候选机制，干预可检验其因果作用；须另核重构保真度、干预特异性、自然行为中的必要性、替代解释、覆盖和泛化。命名特征或强制改变行为均不足以独立证明完整机制。

- **证据**：[[20261018-lenny-emmanuel-ameisen-interpretability]]；补核[Mapping the mind（2024-05-21）](https://www.anthropic.com/research/mapping-mind-language-model)、[On the Biology of a Large Language Model（2025-03-27）](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) Method Overview、Multi-step Reasoning、Planning in Poems、Multilingual Circuits、Limitations。后者使用跨层transcoder近似替代原模型，归因图不是精确计算图；Dallas→Texas→Austin之外还存在shortcut。两种韵脚特征干预在25首抽样诗的所报告实验中约70%生成目标韵脚，非自然规划率。作者自评约四分之一尝试提示获得满意洞察，非准确率或安全检测率；长提示、多步推理、注意力计算、未激活特征和重构误差限制覆盖。
- **边界**：当前方法只能覆盖部分内部机制；被成功解码的 feature 不等于模型的完整内部算法，也不能把“未检测到异常”当成安全证明。

## Goodfire：从静态解释走向训练期 Always-on Interpretability（2026-12）

[[20261226-latentspace-goodfire-daniel-balsam]]（14:44–21:37、27:13–45:16、50:45–56:46、1:03:12–1:08:09）将解释性研究推进到 post-training 过程中的持续 activation 观测、异常发现和行为变化预测。Goodfire 声称在 Kimi K3 中，probe 标记时刻的相同历史重放后，28.6% 出现作弊尝试，匹配对照为 1.1%；这是**内部状态对后续重采样行为的预测信号**，不是原始 rollout 的作弊率或人类式自知证明。原始研究需进一步核对样本数、匹配方法、置信区间和跨任务复现。

访谈还强调 SAE 单向 feature 可能低估 residual stream 的概念几何关系：星期可被编码为环，下一天是沿环旋转而非 Monday→Tuesday 查表；简单线性 steering 可能产生 off-target effects。解释的强标准是对未见输入作出可证伪的行为预测，而不是仅给 neuron 命名。

**本库综合**：训练期管线可写为 `activation capture → compressed representation → unsupervised discovery → probe/circuit hypothesis → counterfactual replay → held-out prediction → causal intervention`。超过 100× 压缩是节目描述，不能默认无损；异常检测、因果解释、泛化预测和生产安全门禁是不同成熟度层次。内部监控应补充而非替代外部行为验证及权限控制。

## 统计—因果重估：The Dead Salmons of AI Interpretability（2026-12）

[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]（59:57–63:39）讨论的 *The Dead Salmons of AI Interpretability* 提醒：如果统计设计不充分，feature attribution、probing、sparse autoencoders，甚至部分因果分析，也可能在随机初始化网络中产生貌似可信的解释。[原论文](https://arxiv.org/abs/2512.18792)

论文主张将解释视为统计模型中的估计量，明确提出替代计算假设，并对不确定性、可识别性、假阳性和泛化能力进行检验。这不是“所有 SAE 或机制可解释性结果都无效”，而是要求解释主张具备更严格的反事实和统计证据。

**对机制研究的验收要求**：
- 使用随机初始化、未训练网络及其他有意义的 null baselines；
- 控制样本量、多重比较和分析选择带来的假发现；
- 预先说明解释应区分哪些竞争机制，并量化不确定性；
- 通过内部干预、未见输入预测和独立复核检验因果作用与泛化；
- 区分“找到了相关表征”“改变该表征会影响行为”和“解释了完整计算机制”三个不同强度的主张。

**边界**：论文提出的是统计—因果方法论框架与对现有实践的批评，不是对所有解释方法逐一复现后的总否定。

## 与 Model Introspection 的区别

[[Model-Introspection|Model Introspection]] 是产品与 debugging 层的方法：让模型生成“为什么刚才会这样做”的自我解释。它成本低、可快速暴露 harness、prompt 或行为模式问题，但输出可能是 post-hoc rationalization。

Mechanistic Interpretability 则绕过模型生成的自我叙述，直接观察和干预内部计算状态：

| 维度 | Model Introspection | Mechanistic Interpretability |
|------|---------------------|-----------------------------|
| 观察对象 | 模型生成的自我解释 | 内部 activation / representation / circuit |
| 主要证据 | 语言自述与行为模式 | 内部测量 + 因果干预 |
| 成本 | 低，可产品化 | 高，通常需要研究级工具 |
| 主要风险 | 后验合理化、幻觉 | 解码不完整、feature 误标、覆盖不足 |
| 最适合 | debugging / failure triage | 机制研究 / alignment investigation |

**判断**：两者可以串联，而不应混用。Model Introspection 适合提出“可能哪里不对”的假设；Mechanistic Interpretability 可以在部分场景进一步检验内部机制是否真的支持该假设。

## 与 Agent Verification 的关系

[[Agent-Verification|Agent Verification]] 主要回答“系统做出来的结果是否满足 contract、oracle 或 policy”；Mechanistic Interpretability 试图回答“模型内部哪些机制或表征导致了这种行为”。

Ameisen 对 alignment 的描述给出一个很清楚的 defense-in-depth 结构：

~~~text
behavior / transcript monitoring
        ↓
what did the model do?

mechanistic interpretability
        ↓
what internal state may have driven it?
~~~

受访者报告“36”案例中模型算出12但反复改答36，且计算前有相关激活，团队追溯到误标训练数据。该案例说明可能的诊断价值；无公开独立实验材料，不能据此确认所有类似失败的成因或检测可靠性。

**判断**：对高自主 Agent，external verification 与 internal interpretability 是互补证据层。前者仍是生产正确性的主要门禁；后者更适合解释稳定失败模式、异常倾向和 alignment 风险，而不是替代可执行 oracle。

- **边界**：现实部署中，大多数 Agent 任务仍缺少足够成熟的 mechanistic monitoring；因此不能把它假设为当前通用 production control。

## 跨领域使用边界

本库已有两类相邻证据：

- [[20260923-latentspace-eric-biosecurity]] 讨论早期生物模型内部表征研究；嵌入相关性、已知属性的可解码性、内部因果机制与真实生物因果机制是不同层次。不能从表征空间直接推出临床或生物安全效果。
- [[20261010-latentspace-biohub-deepmind-protein-folding]] 强调对 scientific AI 来说，mechanistic interpretability 不能替代 capability boundary、calibrated uncertainty、known failure modes 和 external validation。

因此本实体的使用边界是：**mechanistic understanding 是可信系统的一层证据，不是可信系统的全部合同。** 在科学、软件 Agent 或高风险决策中，最终仍要回到外部可验证结果、已知失效模式和真实环境验证。

## 前提与局限性

- **可解码不等于完全可解释**：某个稳定方向与概念相关，不意味着整个模型以离散、人类可读概念运行。
- **干预可能有副作用**：内部 feature 往往不是完全局部模块；改变一个方向可能同时影响多个行为。
- **覆盖问题仍然存在**：方法观察不到某些机制；2025年论文选取成功案例，不以当时约四分之一的主观洞察覆盖估计代表现行所有方法。新引研究待正式晋升，未复现实验，未逐项查验所有模型或解释方法。
- **术语需要功能化理解**：研究者说模型“有概念”“会规划”时，应理解为内部表征与行为功能，而不是自动推导出人类式主观体验。

## 关联概念

- [[Model-Introspection|Model Introspection]]
- [[Agent-Verification|Agent Verification]]
- [[World-Model|World Model]]
