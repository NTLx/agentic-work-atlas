---
type: entity
title: Recursive Self-Improvement
aliases:
  - Recursive Self-Improvement
  - 递归自我改进
  - RSI
  - AI 改 AI
definition: "AI 系统参与生成、验证和保留改变自身或继任系统的改进，并使改进后的系统参与后续改进；须区分研发辅助、Harness 级递归与模型级自主研发。"
created: 2026-06-06
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI-frontier
  - ai-capability
  - AI-policy
  - AI-safety
related_entities:
  - "[[Anthropic]]"
  - "[[Anthropic-Institute]]"
  - "[[Task-Horizon]]"
  - "[[Verifiability]]"
  - "[[AI-Capability-Gap]]"
  - "[[AI-Psychosis]]"
  - "[[Coding-Agents]]"
  - "[[Agentic-Engineering]]"
  - "[[Meta-Harness-Optimization]]"
  - "[[Context-Engineering]]"
  - "[[Agent-Verification]]"
  - "[[Verifiable-Agent-Engineering]]"
source_raw:
  - "[[20261113-oreilly-what-makes-agent-self-evolving]]"
  - "[[20260604-anthropic-recursive-self-improvement]]"
  - "[[20260815-autodesign-meta-harness-optimization]]"
  - "[[20260730-jeff-dean-1-rule-building-ai]]"
  - "[[20260911-dwarkesh-recursive-self-improvement-debate]]"
  - "[[20260901-harnessevolve-reference-trajectories]]"
  - "[[20260809-hsi-hierarchical-self-improvement]]"
  - "[[20260528-harness-updating-not-harness-benefit]]"
  - "[[20260827-rethinking-harness-evolution-evaluation]]"
  - "[[20260917-dwarkesh-noam-brown-agent-swarms-rsi]]"
  - "[[20260922-anthropic-pace-ai-development]]"
  - "[[20261009-epoch-ai-automate-ai-rd]]"
---

# Recursive Self-Improvement（递归自我改进）

> [!definition] 定义
> AI系统生成、验证和保留改变自身或继任系统的改进，并使改进后的系统参与后续改进。研发辅助、单任务内纠错、跨任务系统优化和自主设计继任模型是不同强度的命题；递归不保证单调改善或脱离人类控制。

## 关键数据点

### 模型研发参与度不等于完整RSI

- [[20260604-anthropic-recursive-self-improvement]] 本轮核官方2026-06正文及脚注：2026-05超过80%生产代码库合并行归因Claude，2026-Q2典型工程师日合并行约2024年8倍；非commit、独立部署、总研发工作或实际生产率。3月130人调查中位自估约4倍产出是另一分母，作者认为真实增益可能较低。
- 最开放式会话76%（5月，半年+50个百分点）由Claude judge判定完成且不需纠正；可维护性接近人工为部分员工意见，非匿名盲审。小模型训练代码优化3×→52×相对起始代码，人类4–8小时约4×，非生产训练或AI比人快52倍。
- 研究下一步选择：特意选129个人类决策可改善节点、回看后续的Claude judge，Opus 4.5为51%、Mythos Preview为64%；另127个较强人类决策节点模型胜约20%。不代表随机任务、原创选题或普遍研究判断胜率。弱监督研究约23% vs97%上下界差距回收、Agent累计800h/约1.8万美元、人定义问题及rubric，迁移未顺；不同资源，非匹配对照。原研究未本轮独立核。
- [[20260922-anthropic-pace-ai-development]] 本轮核正文及Appendix：7月每周抽各研发部门20%员工，Claude抽取约15000任务→542节点/378叶固定篮子，按每人每周均分任务权重。8月26%工作权重AL4（AI leads，人监督）、>90% AL3+、无测量子集AL5。非工时或所有研发自主比例。model-human一致59%、human-human35%、相差≤1级97%是评分一致性。最常用平台约30000同时存在Agent，动作监控覆盖100%不等于行为安全；监督、资源及实际结果分别测。
- [[20261009-epoch-ai-automate-ai-rd]] 核摘要及10-07[长报告](https://epoch.ai/publications/innovationeval)：单一Qwen3-8B post-training创新任务，GRPO=0、SDPO参考=100，Fable5/Sol各3000 GPU-hours与10B token预算。Sol类似既有self-imitation，宽松35%参考增益、相近wall-clock且限in-scope仅15%；Fable未有效改善，重复训练择优须排除。报告指出夸大新颖性及遗漏选择偏差，未确定模型主观意图；已知论文仍未完全复现。少数配置不能推普遍研发上限或时间线。

### 研究选择与递归回路

- [[20260911-dwarkesh-recursive-self-improvement-debate]] 本轮回核本地Transcript主要章节：Schulman强调判断与自检、目标定义及多步真实任务；Millidge讨论sim-to-real与持续学习可能停滞；O’Neill区分固定目标优化和开放式研究、累积与非平稳任务。训练数据覆盖、难度与现实性、环境构造、反馈及旧能力保持均是候选瓶颈，不是已验证统一规律。未来时间预测分歧明显。外部数据回流并不证明供应商已使用任何特定用户数据。
- [[20260730-jeff-dean-1-rule-building-ai]] 第87轮核本地全文：微基准skill及自动实验、近似验证器与子问题整合是工程建议；DFT神经近似300000×为未命名历史案例，无可核误差与硬件，不作实测。代理评估需精确计算/实验复验。
- [[20260917-dwarkesh-noam-brown-agent-swarms-rsi]] 第87轮核公开访谈及项目公告：Navier–Stokes约130B输出token/2.7M消息、88h至解出后另17h形式化，人工选题、资源转移、交叉提示及更新模型；约1万并发无匹配消融，Brown明确无法量化其贡献。3个月任务/2个月发布是尚未发生的风险情景，长程验证、实验资源与安全准入独立于并行吞吐。未核数学证明或重跑。
- [[20261113-oreilly-what-makes-agent-self-evolving]] 本轮核11-13原文：task loop完成业务任务；improvement loop跨任务诊断、候选、比较、选择保留；当下一轮改进本身使用上轮保留变更，形成递归。虚构餐厅例说明评测须接受有效替代、核真实动作和新任务，并区分个人事实与通用经验。教学例与论文引用不是生产改进率。

### Harness级实验与晋级

- [[20260901-harnessevolve-reference-trajectories]] 已核编译回读：执行/评估/优化/门禁分离，参考轨迹、质量和近期回归门及验证snapshot。已知答案生成参考轨迹并非外部真值，结构解耦非独立权限。
- [[20260809-hsi-hierarchical-self-improvement]] 已核：task harness、evolver策略、冻结外层不同写权限；BALROG部分任务提升、NLE无改善，留出泛化不均。冻结外层非外部监督。
- [[20260528-harness-updating-not-harness-benefit]] 已核：变更生成者、artifact、实际激活、持续遵循及终态须分开；evolver能力不自动等于执行者受益。
- [[20260827-rethinking-harness-evolution-evaluation]] 已核：匹配反馈与推理预算，部分TB2.1收益可由parallel sampling/sequential refinement解释；45 train/10 validation/34 held-out设置两个模型平均仅+0.6个百分点。不能推广全部演化无效。
- [[20260815-autodesign-meta-harness-optimization]] 已核：固定模型的外层组件更新及接受门，7完成配置平均54.99→67.39分，特定PosterBench及评测合同，非生产长期安全验证。上述论文此次仅回读既核编译，不重复核销。

## 前提与局限性

| 要证明的命题 | 必要观察 |
|---|---|
| 单次任务适配 | 真实终态及约束 |
| 持久改进 | 变更版本、实际加载/遵循、与旧版匹配成本对照 |
| 可迁移能力 | 未参与提案/选择的任务、旧任务回归、失败分布 |
| 递归改进 | 后续改进确实使用保留变更，并有独立改进质量评估 |
| 安全部署 | 授权、独立准入、必要canary、回滚及回滚后核验 |
| 模型级自主研发 | 从目标、资源、实验、新模型、验证至部署的完整责任和依赖 |

- EX-007的可追溯候选链：change hash/owner → feedback provenance → independent acceptance → matched-search delta → held-out behavior → safety canary → rollback/recovery。此为工程验收建议，不是已闭合生产纵向证据。不得让候选自由改写测试、评分、准入权限或安全预算；人审也非自动正确。
- 对LLM WiKi可先验证外部知识版本的跨任务收益，再审改进过程是否实际使用这些经验；整理页数、运行次数及通过Lint是过程/结构证据，不是Utility或递归效果。无需把每次维护称为模型RSI。
- Anthropic明确完整RSI尚未达到、非必然。停滞、复合效率、完整RSI为情景，可验证减速/暂停为政策提议。删除必然临界点、作者隐秘动机、固定成本迁移及无证据单调速度公式。未复验厂商内部数据、原模型训练或当前生产自进化，维持medium。

## 关联概念

- [[Research-Taste]]、[[Task-Horizon]]、[[Continual-Learning]] — 选题、执行与学习。
- [[Meta-Harness-Optimization]]、[[Agent-Harness]]、[[Context-Engineering]] — 可编辑系统及实际复用。
- [[Verifiable-Agent-Engineering]]、[[Agent-Verification]]、[[Evaluation-Integrity]] — 独立验收。
- [[Anthropic]]、[[Anthropic-Institute]]、[[AI-Labor-Bottleneck-Shift]]、[[Allocation-Economy]] — 研发与组织边界。
