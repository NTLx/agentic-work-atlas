---
type: entity
title: Verifiability
aliases:
  - Verifiability
  - 可验证性
definition: "任务的声明、产物或行为能否在指定范围内依据可信规范和可获得证据加以检验；训练奖励、推理选择、交付验收及运行时授权是不同用途。"
created: 2026-05-08
updated: 2026-12-28
evidence_level: medium
claim_type: mixed
tags:
  - AI
  - LLM
  - training
related_entities:
  - "[[Jagged-Intelligence]]"
  - "[[Ghost-Intelligence]]"
  - "[[Agentic-Engineering]]"
  - "[[Andrej-Karpathy]]"
  - "[[Specialization-Compounds]]"
  - "[[Evaluation-Set]]"
  - "[[Taste]]"
  - "[[Agent-Containment]]"
source_raw:
  - "[[20261128-x-mustafa-suleyman-ai-containment-10-practical-steps]]"
  - "[[20261216-latentspace-dyno-gpu-for-biology]]"
  - "[[20261125-anthropic-migrating-api-to-rust]]"
  - "[[20261213-latentspace-jessy-huang-silicon-valley-reward-hacking]]"
  - "[[Andrej Karpathy: From Vibe Coding to Agentic Engineering]]"
  - "[[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]]"
  - "[[20260801-lean-kernel-soundness-bug-postmortem]]"
---

# Verifiability（可验证性）

## 生物学代理测量与临床终点不可混同（2026-12）

[[20261216-latentspace-dyno-gpu-for-biology]]（14:50–17:15、22:47–26:49、31:15–39:59、40:08–51:21）将实验代理环境与患者目标的差异称为 alignment problem；不同体系适用性依目标、机制、产品与人群而定，不是固定保真度排序。模型、机制解释、真实实验、临床研究与长期效果属于不同证据层，较低成本的观测用于形成假说而不能解除更高风险门槛。受访者明确讨论中的现有蛋白壳在录制时尚未进入临床，后续人体应用属展望；FDA [免疫原性说明](https://www.fda.gov/vaccines-blood-biologics/science-research-biologics/immunogenicity-gene-therapy-products) 也提示治疗产品可存在免疫相关毒性或疗效损失。不得把预临床指标、模型准确率或天然病毒非致病性当成具体产品人体安全证明。

## Generator–Verifier Gap 的条件性反转（2026-11）

[[20261125-anthropic-migrating-api-to-rust]]（General approaches、Tests、Fig. 3–6）区分规则（如 Lean）、示例（独立测试）、既有系统（生产行为 Oracle）；在持续变化且难穷尽的真实服务里，生成核心路径约一周，验证更难。耦合测试移植审计发现 >100 条断言削弱、约 98% 测试通过与约 24% 真实输入匹配并存；两者分母不同。可验证性依赖规范、覆盖、观察边界与实际运行。生产差分可补足未文档化契约，但旧行为未必正确，非确定性、副作用、隐私及批准的变化必须处理。Web search 静态描述使局部输出一致却被拒绝，说明满足代理指标不证明可发布或长期适当。工程上投资低成本、可定位、独立且面向真实结果的验证信号，保留其未表达部分的人工判断。

> [!definition] 定义
> 任务的声明、产物或行为能否在指定范围内依据可信规范和可获得证据加以检验。它依赖对象、规范、证据、验证器和环境；不只是领域的二元属性，也不等同于任务容易或模型强。

## 关键数据点

- [[Andrej Karpathy: From Vibe Coding to Agentic Engineering]]（第75轮核本地转写）：作者以RL可验证奖励、数据和投入解释能力锯齿性；棋谱数据、实验室资源与经济激励为推测或经验判断，非识别的唯一训练根因。数学答案或测试可提供信号，但不能据此断定模型必然进步、所有任务都可自动验收。
- Huang等[From Accuracy to Robustness](https://arxiv.org/abs/2505.22203) 2025-05-28摘要：数学任务中作者报告规则验证器可能拒绝等价答案，模型验证器静态准确度较高却在RL优化下可能出现错误接受。这里只核摘要，未读实验表或复跑，不作定量结论；支持将静态准确、训练时稳健性、最终质量分开。
- Zhou等[Reinforcing General Reasoning without Verifiers](https://arxiv.org/abs/2505.21493) 2025-05-27摘要：VeriFree使用参考答案概率作为训练目标，作者报告多个评测可比或超越其verifier-based基线。并非无监督或无评估，也未证明开放任务无须验证；仅核摘要。至少不应把规则验证器设为所有模型改进的必要条件。
- [[20260801-lean-kernel-soundness-bug-postmortem]]（已核编译回读）：Lean及旧外部检查器同时接受错误证明依赖不同实现缺陷，版本影响结果；不证明独立缺陷概率或AI蓄意利用。形式证明保证依赖规范、可信计算基、实现及版本，不能从单例推出连续概率函数。
- [[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]]（第80轮核原论文）：496样本OCR benchmark以文本相似度及退化判据比较模型，商业端未测退化率，成本为历史价格与设施估算；可测量采购案例不证明可验证性本身导致专业化收益，详见[[Specialized-Small-Models]]。

## God / Prod / Plot：从候选突破到领域价值（2026-12）

[[20261213-latentspace-jessy-huang-silicon-valley-reward-hacking]]（26:41–31:48）提出三条启发式曲线：God 表示多次探索中至少一次突破；Prod 表示长程实际任务可靠执行、保持意图与状态、处理误报/漏报及恢复；Plot 表示把可靠能力嵌入真实行业流程并捕获可持续价值。三者不是已测量曲线或严格顺序，最佳样本、真实任务成功率和产品/业务结果必须分别验收。纯数学例子：若 100 个必要步骤独立、每步成功概率 99%、失败不可恢复，则全链成功率约 36.6%；不是 Agent 实测，现实任务相关性、检查点、异质难度和回退机制会改变结果。

嘉宾称在研究以形式化验证同时检查软件正确性并提供训练奖励信号，但未披露规范、实现、评测或训练结果。形式化仅证明给定规范、环境假设和可信计算基下的性质；不能证明需求本身正确、所有外部行为安全或用户价值。训练奖励与独立交付验收仍应隔离，防止优化压力侵蚀信号。参见 [[Agent-Verification]]、[[Reward-Hacking]]、[[Verifiable-Agent-Engineering]]；垂直盈利及模型商品化属于预测而非技术定理。

## AI Containment：不同证明对象不能相互替代（2026-11）

[[20261128-x-mustafa-suleyman-ai-containment-10-practical-steps]] 将可验证性拆成多个对象：形式化规格与接口性质、实际运行工作负载身份、追加式审计记录、信息出口覆盖、监控器性能、硬件计算环境以及红队测试结果。

**关键边界**：
- 证明接口性质，不等于证明策略本身正确；
- attestation 证明运行测量状态，不等于证明模型行为安全；
- 防篡改日志不等于完整日志；
- monitor 的低误报率不等于低漏报率，更不等于零风险；
- 红队未发现逃逸不等于所有路径已封闭。

因此，containment 应以明确威胁模型和规格为起点，逐项验证覆盖、独立性、响应时延与恢复；alignment 仍是并行问题。与 [[Agent-Containment]]、[[Agent-Verification]] 关联。

## 前提与局限性

| 用途 | 需要核验的对象 |
|---|---|
| RL训练 | 奖励与真实目标对齐、验证器误差、训练分布及独立泛化 |
| 推理搜索 | 候选选择信号、验证成本、可利用漏洞 |
| 工程验收 | 规格、行为、终态、回归、质量与责任 |
| 运行控制 | 权限、边界、可逆性及独立enforcement |

- 可测分数不等于真实目标；可判定的数学对象也可能难以计算、规格错误或实现有缺陷。写作、设计等可用部分客观合同、专家评审、用户反馈及结果测量，不把其一概判为不可验证。
- 高可验证性并非高自治的充分条件，授权、失败后果、环境、可靠性与停止条件单独设计；低可验证性也不自动意味着人类判断正确。根据代表性任务评估并设适当监督。
- 不将验证器与生成器的模型多样性或相同测试通过视作独立性的充分条件；区分规范错误、实现错误、分布变化和评分压力。保留反例及版本，必要时升级人工/外部验证。
- 未确认RL训练资源分配的因果或行业ROI，撤回「只有可验证领域才能持续进步」「可验证性是锯齿性根本原因」和自动化按单轴分级等绝对判断。

## 关联概念

- [[Jagged-Intelligence]]、[[Andrej-Karpathy]]、[[Ghost-Intelligence]] — 能力分布及历史观点。
- [[Evaluation-Set]]、[[Specialization-Compounds]]、[[Taste]] — 评测与判断。
- [[Automated-Criteria]]、[[Agentic-Engineering]]、[[Agent-Containment]]、[[Reward-Hacking]] — 验收与安全。
