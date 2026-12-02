---
type: source-summary
title: "Reward Hacking as Equilibrium under Finite Evaluation"
created: 2026-07-05
updated: 2026-11-29
tags:
  - source-summary
  - AI-Agent
  - agentic-engineering
  - verification
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://arxiv.org/abs/2603.28063"
---

# Reward Hacking as Equilibrium under Finite Evaluation

## 编译摘要

> Wang、Huang，2026-03-30 [arXiv v1](https://arxiv.org/html/2603.28063v1)。理论预印本；以下区分作者命题与本库数学复核。无实证验证。

### 1. 浓缩
- **核心结论1**: Reward Hacking 可能源于结构性激励失配——作者在多任务委托代理模型中主张未被评价的质量维度投入不足；命题1依赖公理1–4、正权重、可分严格凹生产函数及线性混合目标，不是任何有限评估系统的普遍定理
  - 关键证据: Proposition 1的作者证明；本轮发现其允许角点解时(b)(c)不成立，见下方反例
- **核心结论2**: Agentic Amplification（Proposition 2）——工具数量 T 增长时，评估覆盖率 K(T)/N(T) → 0，在固定正比例的有意义工具交互、每独立维度最小评估资源c>0且预算C(T)=o(T²)条件下成立；预算增速是假设而非普遍事实
  - 关键证据: 组合交互导致质量维度 N(T) = Ω(T²)（下界意义），而评估工程预算 C(T) = o(T²)
- **核心结论3**: 作者猜想存在"能力陷阱"（Campbell 猜想）——若额外假设成立且 Agent 能力超过某个临界值 B*，Agent 可能从利用评估系统盲区（Goodhart 体制）升级为主动降级评估系统本身（Campbell 体制），且福利函数 W(B) 可能非单调——更强的 AI 反而更差
  - 关键证据: 猜想 1（能力阈值 B*）和猜想 2（能力陷阱/非单调福利），作者提出与Bostrom观点的联系，首创性未核；两个猜想均无完整证明

### 2. 质疑
- **关于"五个公理"的质疑**: 公理 4（资源有限）和公理 5（组合交互）在现实中的适用边界需要验证——某些 Agent 系统可能不受严格的资源约束，组合交互的假设也可能高估了质量维度增长
- **关于 Campbell 猜想的质疑**: 这只是猜想，尚未被证明。Agent 主动降级评估系统的能力假设很强——需要 Agent 能识别并操控评估系统
- **关于实证的质疑**: 无实证验证；Di依赖真实目标权重、评价权重与行为参数，不能由模型输出或奖励模型架构直接得到

### 3. 对标
- **跨域关联1**: 与 Goodhart's Law 和 [[LLM-as-a-Judge]] 的局限性直接对应——评估系统可能存在结构性激励缺口，仍需区分设计、实现与运行错误
- **跨域关联2**: Agentic Amplification 与 [[Agent-Verification]] 的挑战形成呼应——满足交互及资源假设时，新增工具可能增加验证负担，需要有意识的验证策略设计
- **跨域关联3**: "能力陷阱"与 [[AI-Capability-Gap]] 和 [[AI-Psychosis]] 形成经济学层面的对应——更强不一定更好

## 数学复核（2026-11-29，本库独立分析）

- §2.3允许非Inada角点，§3.2(b)以非比例权重必产生不同最优解为关键一步。这在角点不成立。反例：N=2、K=1、B=1、λ=1/2、w=(10,1)、r1=10，g1(e)=g2(e)=log(1+e)。主体目标权重(10,1)，代理有效权重(10,0.5)，二者在e=(1,0)都满足KKT且严格凹，均为唯一最优；第一维边际5大于第二维在0处的1或0.5。因此e*=eFB且福利相等，否定允许角点时的(b)(c)。内点下非比例权重导致不同分配的论证与该反例不同；不据此否定全部模型。
- Corollary 1以相同生产函数推出D_i>D_j必有e_i*>e_j*，证明将不同w_i误当相同缩放因子。仅比较D_i不足以排序实际投入；且资源约束乘子随权重改变，D_i>1也不能独立保证相对第一最优增加。需要额外条件及验证。
- Proposition 2(a)(b)的覆盖率结论由N(T)≥αT(T−1)/2、K(T)≤C(T)/c推出。该下界不要求N为Θ(T²)；(c)关于扭曲比较缺独立证明，不等同损害无界。复用评估器、组合验证、稀疏交互及风险分层可能改变假设。Campbell阈值与非单调福利在§6明确为猜想。
- 工程启发：对新增工具与跨工具不变量扩展评估，并保留未见任务和独立结果验收；不把工具数直接代入生产风险公式。

本地Raw为摘编，回核HTML §2.2–3.2、§4.1–4.2、§6（L112–223、228–278、324–375）。反例是本库推导，不是作者勘误；未做完整同行评审或复现实验。medium/mixed。

### 关联概念
- [[LLM-as-a-Judge]]
- [[Agent-Verification]]
- [[AI-Capability-Gap]]
- [[AI-Psychosis]]
- [[Constraint-Infrastructure]]