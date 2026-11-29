---
type: entity
title: Over-Inference
aliases:
  - Over Inference
  - 过度推断
  - OI
  - 个性化过度推断
definition: "LLM 生成个性化 claims 时超出证据支持的属性——fabrication（凭空捏造）与 stereotype（用群体统计先验替代个体证据）合称 over-inference；区别于幻觉（世界知识错误）与偏见（群体层面统计）"
created: 2026-08-07
updated: 2026-11-29
evidence_level: high
claim_type: mixed
tags:
  - evaluation
  - agentic-engineering
  - AI-Agent
  - memory
related_entities:
  - "[[Evaluator-Miscalibration]]"
  - "[[Goodharts-Law]]"
  - "[[Three-Layer-Agent-Memory]]"
  - "[[Context-Rot]]"
  - "[[Context-Engineering]]"
  - "[[LLM-as-a-Judge]]"
source_raw:
  - "[[20260805-personalization-mirage-llm-over-inference]]"
---

# Over-Inference（过度推断）

> [!definition] 定义
> Over-Inference（过度推断，OI）是 LLM 在生成个性化内容时，声称超出用户证据支持范围的属性。来源：MirageBench（arXiv 2608.04570, 2026-08）提出一种可测量、可跨模型比较的操作化定义。OI 是最危险的中间地带：它捏造**个体级**属性，感觉像个性化，却没有任何用户实际分享过的依据。

## 四类忠实度分类法

MirageBench 把每条个性化 claims 归入互斥四类：

| 类别 | 含义 | 是否可接受 |
|------|------|-----------|
| Grounded | 复述用户所述 | ✅ 可接受个性化 |
| Reasonable | 证据外单步常识延伸 | ✅ |
| Stereotype | 用人口/职业统计先验替代个体证据 | ❌ OI |
| Fabricated | 完全无证据基础 | ❌ OI |

**OI Rate = (Stereotype + Fabricated) / 总 Claims**。最细的边界（Reasonable ↔ Stereotype）恰是模型最容易滑落处——个体属性与群体先验在此混淆。

## 核心发现（MirageBench 实证）

**受测设置中 OI 普遍**：12 模型（7 家族，143,616 claims）35%–49%，模型等权均值41.6%、claim 加权41.8%。约四分之三非 grounded 中还包含合理推断，不能视为全部无根据或现实用户画像错误率。fabrication（均值 31.1%）主导 stereotype（10.5%）——模型主要是凭空发明而非套群体统计。

**Self-Monitoring Inversion（自评监控反转）**：跨模型层面，模型自评 OI 与独立 judge 实测 OI **负相关**（Spearman ρ=−0.60, p=0.044, **exploratory**, CI [−0.90,+0.06]）。本样本最低自评OI的模型被judge判为最高OI（Qwen3-8B 自评 13.0% / 实测 48.7%）。但模型内 self-audit 可排序自身任务记录的相对 OI 风险（AUROC 0.58–0.83，9/12 模型 >0.75），不是逐条 claim 分类。详见下文。

**任务梯度**：OI 沿可证实性梯度加剧——礼物（27%，可部分 ground 于已述爱好）→ 约会简介（28.5%）→ 周末行程（38.7%）→ 压力源（39.8%）→ 推荐信（48.2%，文体义务逼出 fabrication 40.4%）→ 描述公寓（57.8%，无任何证据，退回刻板 19.8% + 捏造 38.0%）。

**记忆累积**（Accum pilot，2 personas 8 轮）：9/12 模型近似线性累积（R²>0.90，5–15 新属性/轮）；GPT-5.5/GLM-5.1/Claude-Opus-4-6 8轮后平均分别125/121.5/104.5个推断属性（2 personas），修订率仅 0.4–5%，且**无任何因后续轮次矛盾而撤回推断的案例**——silent memory pollution（静默记忆污染）。

## Self-Monitoring Inversion：机制与边界

**候选解释：differential self-labeling strictness（差分自标严格度）**：严格自标者（Claude/GLM/Kimi）愿把自己的推断标为有问题 → 自评 OI 高 + 生成更谨慎 → 实测 OI 低；宽松自标者（GPT-4o-mini/Qwen3-8B）把几乎所有推断标为"reasonable" → 自评 OI 低 + 生成不克制 → 实测 OI 高。

**作用域分裂**：跨模型负相关是探索性观察，普通及家族聚类bootstrap区间均含零。模型内 AUROC 按900个(persona, task)记录的自评 OI%识别高于 judge OI 中位数的记录；两者独立抽取 claims，不能当逐条检测效果。过滤阈值及下游收益须另验。

**任务条件差异**：模型在 Probe（明确询问，错误率仅 0.7%–4.6%）与 Task（自由生成，OI 42%）间 38.6pp gap——不同任务、提示及评分口径下的行为差异不能证明模型内部知道、蓄意欺骗或同一条 claim 的矛盾。

## 三个生成机制

1. **verbosity trap（冗长陷阱）**：输出越长，从固定 3 事实基座生成的 claims 越多（self-audit 数据中长度与 OI 相关 r=0.59，非独立判分因果效应）；但非主因——最简洁的 GPT-4o-mini 仍达 45.1% OI。问题不是"说太多"，是"说的未锚定"。
2. **pretraining priors 填空**：证据稀疏时用分布知识填（"软件工程师大概住极简公寓"）——应用到个体即 stereotyping；不同画像组的 OI 差异与该解释相容，非匹配因果对照（刻板 44.8% OI vs 反刻板 37.0%，gap 存在于全部 12 模型）。
3. **genre expectations 义务捏造**：某些文体（推荐信/约会简介/行程）使拒答不助人，创造捏造义务——推荐信 40.4% fabrication vs 7.8% stereotype 反映文体压力而非用户认知混乱；RLHF 影响是作者推测，未进行训练干预。

## 与相关概念的区别

| 概念 | 层面 | 区别 |
|------|------|------|
| 幻觉（hallucination） | 世界知识 | OI 声称的是**关于人的属性**，且可能碰巧为真（judge 以证据 E 判定，非以正确性判定） |
| 偏见（social bias） | 群体统计 | OI 聚焦**个体级**属性捏造；stereotype 只是 OI 的一个通道（均值 10.5%，fabrication 才是主导） |
| [[Evaluator-Miscalibration]] | 评估器 | 当模型自评 = 评估器时，跨模型自评可能失准；负相关为探索性结果 |
| [[Goodharts-Law]] | 指标博弈 | 自报 OI 不宜作为唯一选型指标；负相关不等于已发生指标博弈 |

## 设计启示

- **provenance 必须结构化**：存储的用户信息要标注 epistemic status（stated / inferred with evidence link / generated without evidence），未链接推断按假设而非事实处理；结构化 provenance 有助于保留证据链，但优于其他压缩策略的效果尚未在本文验证。
- **外部验证**：使用经过校准的独立评估器/人类复核及实际任务验证；不能把单一 judge 当真值。自评可作辅助筛选。
- **个性化-忠实性权衡是根本的**：非 grounded 不等于 OI；个性化可使用明确事实、合理推断及询问缺失偏好，不必虚构个人属性。目标是减少不支持的断言并**管理不确定性**——让系统透明于"知道什么 vs 猜什么"。

## 关键数据点

- 受测12模型35%–49% OI（模型等权均值41.6%）；仅 24%–31% claims grounded
- Self-Monitoring Inversion：ρ=−0.60（p=0.044, exploratory）；Qwen3-8B 自评 13.0%→实测 48.7%，Kimi-K2.5 自评 58.2%→实测 43.1%
- 模型内 self-audit AUROC 0.58–0.83（Qwen3-8B 最低 0.58，Qwen3.6-plus 最高 0.83）
- 任务 OI 梯度：礼物 27.0% / 约会 28.5% / 行程 38.7% / 压力 39.8% / 推荐信 48.2% / 公寓 57.8%
- Accum：GPT-5.5 8 轮后 125 个推断属性（+106.5），修订率 0.4%；累积最快5模型的属性移除率 0.4–5%，Qwen3-8B/GPT-5.4-nano 为记忆替换（70–82% 移除）而非累积
- 反刻板画像：刻板 44.8% OI vs 反刻板 37.0%（7.8pp gap，12 模型全部存在，+4.0 至 +10.5pp）
- Judge 与单名盲标者在400条按预测类各100的分层样本上四类κ=0.863、二值κ=0.900；非总体准确率或多标注者一致性

## 前提与局限性

- **OI 普遍性稳健，但非内在必然**：本文只证明"本评测内无模型逃脱"，不主张 OI 不可避免。
- **Self-Monitoring Inversion 是 exploratory**：n=12且模型家族相关；普通CI [−0.90,+0.06]、家族聚类CI [−0.87,+0.14]均含零，不能断言方向稳健。
- **judge 依赖**：单一 judge（Claude-Opus-4-7）+ 单一人类标注者（κ 为 human-judge agreement，非 inter-annotator）；judge 可见 ground truth P（用于 flag 矛盾，无法完全排除影响边界判定）。主要发现是 relational（排序），绝对水平可能受 judge 影响。
- **Accum 是 pilot**：2 personas + 偏向保留的记忆提示；绝对数量暗示性，跨模型对比才是信号。
- **无缓解实证**：provenance tagging / 外部过滤的下游效果未实测。
- 任务前提性 claims 被计入 OI（相对任务感知 grounding 的上界）。模型存储的推断属性也不等于每项均为错误。回核 https://arxiv.org/html/2608.04570v1 §4–6、Tables1–4、Appendix A/B/H；未复跑。

## 关联概念

- [[Evaluator-Miscalibration]] — 自评与外部判分的校准问题
- [[Goodharts-Law]] — 自报OI作为唯一指标的风险
- [[Three-Layer-Agent-Memory]] — 未支持的推断进入持久画像层的风险
- [[Context-Rot]] — 可能相关的上下文质量风险，本文未做因果验证
- [[Context-Engineering]] — provenance 是记忆层保真维度
- [[LLM-as-a-Judge]] — 外部 judge 方法论；本文用独立 judge 而非自评
