---
type: entity
title: Evaluation Set
aliases:
  - Evaluation Set
  - 评测集
  - AI 评测集
definition: "把真实业务判断、边界案例和验收规则显式化为可复用测试样本，用来评估、迭代和迁移 AI 系统行为的关键资产"
created: 2026-05-23
updated: 2026-12-31
tags:
  - ai-evaluation
  - ai-deployment
  - enterprise
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Forward-Deployed-Engineer]]"
  - "[[Ode-with-Anthropic]]"
  - "[[Tacit-Knowledge-Lock-In]]"
  - "[[Integration-Wall]]"
  - "[[Hardware-Sovereignty]]"
  - "[[Distributional-Alignment]]"
  - "[[Specialized-Small-Models]]"
  - "[[Transparent-Tool-Handoff]]"
source_raw:
  - "[[20261214-anthropic-agent-infrastructure-prerequisites]]"
  - "[[20261208-factory-enterprise-intelligence-index]]"
  - "[[20261216-latentspace-dyno-gpu-for-biology]]"
  - "[[20261128-latentspace-g2i-gabe-greenberg-training-data-market]]"
  - "[[20261109-latentspace-handshake-frontier-labs-data]]"
  - "[[The Return of the Deployment Company]]"
  - "[[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]]"
  - "[[20260730-palantir-responsible-ai-evals-prototype-to-production]]"
  - "[[20260730-lenny-anthropic-first-technical-pm-dianne-penn]]"
  - "[[20260901-google-ai-evaluations-trust]]"
  - "[[20260901-databricks-genie-ontology-data-stack]]"
  - "[[20260930-openrouter-golden-eval-production-traffic]]"
  - "[[20260930-openrouter-agent-regression-testing]]"
  - "[[20261102-latent-space-legora-legal-agents]]"
  - "[[20261204-latentspace-ode-anthropic-ai-services]]"
---

# Evaluation Set（评测集）

## 已结案流程的冻结快照是专家监督数据的候选来源（2026-12）

[[20261214-anthropic-agent-infrastructure-prerequisites]]（What each component does / 2、5、6）用**假设制造业应付账款异常 Agent**说明，业务团队日常结案流程已留下输入/决策/处理结果：按真实案例发生时点截取发票、采购单、收货单、供应商条款等输入，**结案理由与事后信息必须隐藏，不让模型在工具中直接读到 gold answer**；结案结果单独存为 grader/reference，专家按统一 schema 核对并增补边界案例。作者建议先向 SME 要 5 条可讨论的手写案例，随着受授权历史数据可用逐渐扩张；单一演示不要求一开始建上万条。要考虑老案例处理不规范、条款已变、患者/供应商敏感性和 gold answer 本身错误，**冻结不等于质量保证**。利用同一可信 runtime/隔离后的工具调用环境跑历史案例，traces 可让专家找出例如 API 参数 whitespace 导致全部调用失败的问题；一类失败可提出新 eval，但调参时**保留独立 holdout**。这是构建组织 Evals 的方法建议，不代表真实用该方案可获得的提升倍数或统一业务成功率。


## FEII：企业任务评测池应同时用业务频次与资源消耗加权（2026-12）

[[20261208-factory-enterprise-intelligence-index]]（“Grounding evaluation in real engineering work”“Production telemetry”“Task selection and QA”）公布匿名外部客户工程活动的分布：**Feature implementation 占 19.6% sessions、42.8% Factory credits**；**超过 100 assistant turns 的会话少于 10%，却占 62.4% credits**。这说明按每类会话数量做等权评测可能低估长程工程的成本和故障。作者 61 题按 Terminal-Bench 4.1 **26**、DeepSWE 1.1 **14**、DevOps-Gym **6**、SlopCodeBench **10**、SkillsBench 1.1 **5** 组配，筛选了 30+ 个公开套件并做静态、no-op/reference、rollout 审核。

**关键限制**：这些数据源于 Factory 生态、跨多周滚动窗口但未披露原始客户/数据量；其目标分类中 PR feedback 和 Documentation 实际**未找到适合的公共题**，所以 61 题既不是全企业任务的代表样本，更不是其他行业的自然基准。**本库综合**：自身业务的 Eval Set 应分别维护 `case frequency`、`execution cost`、`business risk`、`verifier trust`，将经验证可解的难题与实际常见题分层，稳定版本并保留独立 holdout，而不把供应商 credits 直接换算为 API 美元或人力成本。跨模型比较应同时锁定 Harness/运行版本与模型 effort。参见 [[Evaluation-Integrity]]。


## Dyno：领域专家任务、真实测量与安全评测（2026-12）

[[20261216-latentspace-dyno-gpu-for-biology]]（1:36:11–1:45:53）自报为前沿模型实验室提供领域评测，并回顾私有招聘模拟任务上模型相对历史应聘者的表现提升；测试分布、预算、样本、版本及控制未完全披露，不构成科研能力的全面超人证明。领域团队对任务真实性、难度、专家工时、真实证据与风险的判断是评测资产。**综合**：明确任务与测量对象、正负参照、数据来源/QC、版本及独立盲测；比较固定任务和资源下的模型/Harness 表现，区分模拟题、实际实验、真实决策与长期临床价值。专有业务任务与敏感科研评测必须按授权与风险隔离，不能把评测任务发布或通过当成执行权限。

## G2i：任务难度带、采购成本与评测集的专有价值（2026-11）

[[20261128-latentspace-g2i-gabe-greenberg-training-data-market]]（00:00–00:15、06:46–07:55、18:45–24:52）将训练环境拆成 task、seed data、verifier，并强调任务应位于模型当下可学习的能力边缘。非独占货架数据可以分摊固定成本，针对专有能力缺口的任务则可能有独占溢价；AHT（Average Handling Time）用于估价，但复杂任务工时和 rubric 数量不直接证明训练收益。

- **判断（综合）**：以固定模型/Harness/预算的难度扫描、真实 rollout、训练消融与独立 held-out 测试决定任务是否值得采购、制作或训练。分离训练集、开发评测及独立验收集；企业优先自持业务语义、关键评测与授权，而不必自建所有数据供给能力。
- **证据**：[[20261128-latentspace-g2i-gabe-greenberg-training-data-market]]（06:46–07:55、18:45–24:52）；与 [[20261109-latentspace-handshake-frontier-labs-data]] 的专业任务环境、训练试验及保留评测相互对照。
- **边界**：两篇均为供应商访谈。难度随模型、工具、预算变化；易题可能仍用于覆盖或课程学习，难题并非天然只能用于评测。没有独立实验证明最优难度阈值、数据独占溢价或训练增益。

## 前沿实验室购买的并非孤立标签，而是可回放的专业任务世界（2026-11）

[[20261109-latentspace-handshake-frontier-labs-data]]（**01:35–31:30、2:28:36–2:43:42**）展示 Handshake AI 的数据供给从 RLHF/简单标签演变成 `work tools + consistent seeded data + expert-created task + environment rollout + rubric + QA/heldout` 的可执行组合。现实银行数据常难以直接获取/去标识，专家必须参与合成资料的跨文件一致性校验；简单生成形似可信的电子表格并不足够。

- **判断（综合）**：对企业来说，最有价值的资产是**自有、覆盖长程业务任务与禁止行为的私有 Benchmark**，而不是一批只适合某模型 Prompt 的 Golden Q&A。先定义业务 task 和正负验收，再比较闭源 Agent、开源模型/微调及 Harness 迭代。训练数据需经过真实模型 `pilot/ablation + holdout` 验证，否则只是“专家觉得好”的数据。
- **证据**：[[20261109-latentspace-handshake-frontier-labs-data]]；[ATLAS-Finance 公共任务/环境](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Finance) 和[执行代码](https://github.com/Handshake-AI-Research/ATLAS-Finance)提供可检查的特定设计实例。
- **边界**：访谈中的部分采购方训练只用不足 10% 的采购数据属于供应商转述，**不是全行业复用率**；企业自有 Benchmark 不意味着每家企业都需自训基础模型。



> [!definition] 定义
> **Evaluation Set（评测集）** 是把真实业务判断、边界案例和验收规则显式化为可复用测试样本的资产。它不只是模型评分工具，也是企业工作流知识的载体：谁有权访问、导出和复用评测集，谁就掌握了 AI 系统持续迭代的关键控制点。

## 关键数据点

- Caffein Chen 文章将 FDE 的共同假设概括为：AI 商业化不能只靠 SaaS 式自助上手，需要有人进入客户现场，把客户隐性知识编码进评测集。
- 保险理赔例子说明，真正的业务规则常常不在 SOP 里，而在资深员工对例外、争议、客户等级和签核习惯的判断中。
- 文章建议企业在签 FDE 合同时明确评测集 IP、合同终止后的删除或移交、导出格式、是否可被供应商用于同业客户。
- 在 on-prem 或内部能力建设场景中，评测集、提示配置和交互日志留在企业内部，是保持数据主权和模型迁移能力的基础。
- DharmaOCR 案例说明，评测集也是模型采购的判别器：只有在真实任务 benchmark 上比较质量、成本和稳定性，企业才能发现专门化小模型是否优于更大的通用模型。

## 运行时生命周期：评测集作为迭代引擎

Palantir AIP Evals 文（2024-10）把评测集从"资产"升级为"迭代引擎"，给出单元测试范式的完整生命周期：

1. **构建 Test Bench**：用 ontology 历史数据生成 Object Set-backed Test Cases（如用专家标注的历史召回决策作 ground truth）。
2. **定义 Evaluators**：内置 no-code 比较器（如 Exact Boolean Match）/ 自定义 Python/TypeScript / LLM-as-judge。
3. **重复运行**：Palantir虚构示例将每个case配置为3次运行；不是默认或统计充分样本数。
4. **Drill-down 迭代**：aggregate 指标定位失败案例 → 检查 inputs/intermediate outputs/final response → 三种修复路径（改 prompt / 补数据 / 加 tool handoff）→ re-run 防回归。

虚构Titan示例：41.3%→修prompt→93.3%；某失败case算出高于1.865的值，人工复核1.864，引入Calculator后该case通过，未报告最终全套通过率。历史召回决定与是否应升级专家审查不是天然同一标签。

Anthropic 产品团队的 "evals are the new PRDs"（[[20260730-lenny-anthropic-first-technical-pm-dianne-penn]]）从 PM 工作流侧确认同一趋势：用户反馈 → 读失败轨迹 → 凝结为 eval set → 可度量改进，evals可作为明确行为需求的验收合同；Penn明确每个模型仍有PRD。两个案例分别提供产品和评测机制视角，不构成独立效果复验（见[[Evals-as-PRD]]及第47轮校准的源摘要）。

⚠️ 边界：ground truth 来自人类历史决策时，历史判断可能有偏差、标签目标可能改变；应以独立证据校准。重复次数、pass@k与单次成功率须明确区分，按风险和方差设计（参见 [[Evaluator-Miscalibration]]）。

## 评测题目设计的信号质量

Google Developer Relations（2026-09）补充了评测集的题目设计约束：题目必须足够难以越过 baseline ceiling，每个 prompt 测试独立能力，grader 只评分 prompt 明确要求的结果；除非路径本身是需求，否则应评估最终目的而不是固定工具调用轨迹。[[Rubric-Based-Evaluation|基于评价标准的评估]] 因而不只是写 scorer，还要先保证测试题目产生可区分、低重叠的信号。

**判断**：评测集的信号质量首先取决于题目是否能区分工具增量、覆盖独立能力并避免把未声明的要求偷偷交给 grader。
- **证据**：[[20260901-google-ai-evaluations-trust]]
- **边界**：这些规则来自实践指南，不是带对照组和置信区间的因果研究；显式业务/安全合同（可来自授权政策或系统要求而非仅用户prompt）规定的交互、审批或停机可进入路径rubric；不得事后增加未声明的偏好。

## 评测集的业务语义治理

Databricks Genie Ontology（2026-09）把评测集推进到业务语义治理：每个优先业务域要维护代表性问题、expected answer、authoritative source、ground truth、acceptance criteria、人工 review 和阈值。回答失败后，修复应回到真正承载错误的 Page、Metric View、元数据、权限、认证状态或 Agent instructions，而不是盲目改 prompt。

**判断**：评测集不仅定义题目测什么，还要定义在什么业务语义、权限上下文和权威来源下算对。
- **证据**：[[20260901-databricks-genie-ontology-data-stack]]
- **边界**：Databricks 的闭环来自厂商产品材料，没有独立证明每个治理动作在不同企业中的因果效果；同一问题因权限不同而有不同答案时，评测集需记录权限上下文。

## Golden Set：把生产分布变成版本化回归契约（2026-10）

OpenRouter 的 production-derived golden eval 教程（[[20260930-openrouter-golden-eval-production-traffic]]）补上了评测集从“业务资产”变成“可复现部署契约”的完整构造路径。关键不是随机抽一批线上请求，而是同时保存**真实分布**与**高风险尾部**：

```text
Golden eval contract
= production-distribution sample
+ risk-weighted tail
+ reviewed expected behavior
+ rubric / evaluator
+ provenance metadata
+ frozen baseline
```

生产流量给出真实用户频率与失败模式，但纯频率采样会让低频、高损失 case 被 head traffic 淹没。可分别覆盖observed distribution与critical tail；风险过采样后的总体通过率不等于部署分布平均成功率，应分别报告分层表现与关键门禁；synthetic case 更适合作为有 provenance 的补洞层，而不是静默混入真实流量。

**第一轮 eval 也在验证 oracle 本身。** 来源要求 domain expert 标注 expected behavior，并用reviewer disagreement提示可能的rubric歧义、证据不足、多解或标注差异；baseline 失败应继续区分真实系统失败、错误/含糊的 expected answer、以及 evaluator defect。也就是说，评测文件并不会因为被命名为 golden 就自动成为 ground truth。

另一个重要增量是版本治理：

```text
Eval Result
= f(dataset version,
    rubric/evaluator version,
    baseline version,
    system configuration)
```

**判断**：dataset、rubric 与 baseline 应被视为同一个 provenance unit。若三者在不同时间静默漂移，分数变化就无法归因。真实流量进入评测集时的 PII scrub、截断、重写等 transformation 也应记录，因为它们可能改变 case 难度与语义。

最后要区分两个时间尺度：**跨 product epoch 要 refresh golden set；单次 candidate comparison 内必须冻结 set/rubric/baseline。** 前者适应分布漂移，后者保证实验可比性，并不矛盾。

- **证据**：[[20260930-openrouter-golden-eval-production-traffic]]，production sampling、dedup/cluster、expected outputs、first evaluation、Git/CI 与 cross-model benchmarking 段落。
- **边界**：来源是平台教程；20–50、100–1000 等样本规模和刷新周期是经验建议，不是普适阈值。生产流量也会继承历史偏差和既有盲区，真实分布不等于完整分布。

## Locked case set：可比性本身是一等资产（2026-10）

[[20260930-openrouter-agent-regression-testing]] 把评测集的版本治理进一步精确化：**评测集可以长期演化，但在一次 regression comparison 内必须被冻结。** 如果测试过程中顺便重写 case，candidate 与 baseline 的 measurement condition 已经不同，历史结果不再可比。

```text
长期生命周期：
production drift
  → refresh / add cases
  → new eval-set version

单次实验：
exact eval-set version
  → freeze
  → baseline run
  → candidate run
  → compare
```

**判断**：case-set edit 应视为 experiment/schema boundary，而不是无害的测试维护。新版本需重跑基线；保留未改变的锚定case可作有范围的纵向比较，不必废弃全部历史结果。

这条规则与上一节 Golden Set 的 refresh 要求构成两个时间尺度：

- **between epochs**：根据生产分布、新失败和产品行为更新 Evaluation Set；
- **within an epoch/comparison**：冻结 case、rubric 与 execution envelope，避免 treatment 与 measurement 同时变化。

来源还补充一个重要的 evaluation provenance 边界：Agent 的 execution fixture 不只包含题目本身，也包含 concrete model、tool schema/results、retrieval/context、judge、inference parameters，以及 `AGENTS.md` / `CLAUDE.md` / skills 等隐式 instruction source。若这些变量未记录，所谓“同一评测集”也未必是在测试同一个系统条件。

- **证据**：[[20260930-openrouter-agent-regression-testing]]，locked case set、three kinds of change、model-swap 与 hermetic run 讨论。
- **边界**：structural path 不应因为容易断言就被写进所有 case；只有路径本身属于业务契约时才应成为 oracle，否则会把实现细节误写成产品要求。

## Trace-blind regime：当生产轨迹原则上不可见（2026-11）

[[20261102-latent-space-legora-legal-agents]] 给 production-derived golden set 补了一个重要退化场景：在高度机密的法律工作中，Agent 供应商可能原则上不能查看客户的真实 traces。Legora CTO Jacob Lauritzen 表示，律所处理的数据经常属于律所客户而非律所自身，因此供应商基本看不到真实任务内容和完整执行轨迹（26:45–27:31）。这意味着“从 production traffic 采样 → scrub → golden set”并不是所有企业 Agent 都能采用的默认路径。

Legora 的替代方案是组合多种弱信号：

```text
expert-authored project worlds
+ practice-area × task heat map
+ task / failure-mode coarse labels
+ cheap online LLM metric
+ feature-flag comparison
→ approximate production distribution
→ regression signal
```

离线部分把法律工作建模成完整 project world，例如 10,000-file data room 的 due diligence，并分别评估 red-flag discovery、analysis、draft quality 等子任务；评价团队由 engineers、lawyers 与 legal engineers 混合组成（8:44–10:55）。在线部分不保存完整客户轨迹，而用低成本 LLM 形成粗粒度指标，在 rollout 时通过 feature flags 比较是否改善或显著退化（26:45–26:57）。对于真实任务，团队更倾向只保留 task type、practice area、已知 failure class 等压缩标签；仅删除姓名的“synthetic trace”仍可能泄露语义，因此他们主动选择更安全但信息量更低的表示（27:39–28:34）。

**判断**：Evaluation Set 存在一条 **distribution fidelity ↔ privacy exposure** frontier。真实 production trace 最接近部署分布，但也是最敏感的学习资产；当 trace 不可见时，评测集必须依赖领域专家构造和低带宽线上信号，因而需要显式承认 coverage debt，而不是把 synthetic world 当成天然等价的 production distribution。

这也补充了一个新的 provenance 维度：评测结果不仅要记录 dataset/rubric/system version，还应记录 case 的来源级别，例如 `real trace / transformed trace / coarse telemetry / expert-authored / synthetic`。不同来源对应不同的分布可信度和隐私风险，不能静默混为同一种 ground truth。

- **证据**：[[20261102-latent-space-legora-legal-agents]]（8:44–10:55；26:25–28:34）。
- **边界**：来源是 Legora CTO 的一手访谈，未披露 online LLM evaluator 的 calibration、律师一致性指标或 expert-authored worlds 对真实生产分布的覆盖率；这些机制说明可行架构，不证明其评测已无偏。

## Evals 决定自治度，而不只是模型排名（2026-12）

[[20261204-latentspace-ode-anthropic-ai-services]]（1:00:10–1:03:15）补充了评测集的另一项用途：**决定生产系统应该采用多大程度的 Agent 自主性。**

访谈描述的项目方法是：

1. 为每个客户任务建立 eval set；
2. 从最简单的确定性 pipeline 开始；
3. 逐步比较受限模型步骤与可自主选择工具的 Agent；
4. 只有当 Agent 在 eval 上超过较简单方案时，才增加自主性。

这把 eval 从“模型采购的比较工具”扩展为“架构复杂度的验收门槛”。比较时应固定或记录任务分布、模型版本、工具、权限、上下文、预算和评分器，并同时观察质量、成本、时间、失败严重性与人工接管；否则不能判断提升来自模型、Harness 还是任务条件变化。

**判断**：默认选择满足业务约束的最简单系统。Agent 的自主性是一项需要通过任务证据购买的复杂度，不是项目目标本身。

**证据边界**：该流程来自服务商访谈，未公开具体 eval 集、评分器校准、holdout 设计或对照数据；可作为工程方法线索，不能当作其所有项目均已通过独立验证的证明。

## 前提与局限性

- 评测集的价值取决于样本是否覆盖真实工作流、边界案例和失败模式；只收集 demo 成功案例会制造虚假的可靠性。
- 评测集不是中立资产。它可能间接包含客户数据、商业规则和敏感决策逻辑，因此也会成为合规和商业秘密问题。
- 评测集可导出并不等于可迁移。若格式、标注规范、业务语义和运行环境都绑定在单一供应商平台上，迁移成本仍然很高。

## 关联概念

- [[Forward-Deployed-Engineer]] — FDE 在现场提取和维护评测集
- [[Tacit-Knowledge-Lock-In]] — 评测集如果不可导出，会成为新的供应商锁定机制
- [[Integration-Wall]] — 评测集必须覆盖真实生产约束，而不是只验证沙盒能力
- [[Hardware-Sovereignty]] — 本地部署可能支持企业控制评测集与日志；仍依赖实际数据流、权限、供应商遥测与备份治理
- [[Distributional-Alignment]] — 评测集把训练历史是否贴近部署任务变成可观察证据
- [[Specialized-Small-Models]] — 小模型是否足以进入生产，取决于评测集上的质量、稳定性和成本表现
