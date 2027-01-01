---
type: topic
title: Enterprise AI Model Sourcing
description: "企业 AI 模型采购不应默认等于买最大 frontier API，而应按任务分布、评测证据、成本曲线、部署约束和组织能力分层选择"
created: 2026-05-24
updated: 2026-12-30
evidence_level: medium
claim_type: mixed
tags:
  - enterprise-ai
  - ai-deployment
  - model-selection
related_entities:
  - "[[Layered-AI-Sourcing]]"
  - "[[Specialized-Small-Models]]"
  - "[[Distributional-Alignment]]"
  - "[[Specialization-Compounds]]"
  - "[[Evaluation-Set]]"
  - "[[Agent-Harness]]"
  - "[[Hardware-Sovereignty]]"
  - "[[Sequence-Packing]]"
  - "[[Intelligence-Premium]]"
  - "[[Closed-Frontier-Models-vs-Open-Model-Economy]]"
  - "[[Alpha-Transfer]]"
source_raw:
  - "[[20261230-vercel-state-production-ai-2026]]"
  - "[[20261207-openrouter-deepseek-vs-claude]]"
  - "[[20261120-arstechnica-ai-supply-chain-canary-leaks]]"
  - "[[20261204-latentspace-artificial-analysis-v5]]"
  - "[[20261029-figma-fluent-editing-model]]"
  - "[[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]]"
  - "[[The Return of the Deployment Company]]"
  - "[[Open and closed models are on different exponentials]]"
  - "[[20260727-palantir-ai-sovereignty-alpha-playbook]]"
  - "[[20260825-openrouter-choose-best-ai-model]]"
  - "[[20260831-the-price-of-entry-to-the-frontier]]"
  - "[[20260926-latentspace-openrouter]]"
  - "[[20261203-fireworks-specialized-intelligence-index-open-models]]"
---

# Enterprise AI Model Sourcing（企业 AI 模型采购）

## Vercel 2026 生产 AI：开放权重已占 token 量多数，不意味着拿走收入多数（2026-12）

[[20261230-vercel-state-production-ai-2026]] 基于 2025-12 至 2026-11 的 **Vercel AI Gateway 付费团队请求**：按输入/输出/推理/缓存 token 计量，开放权重 share 从 **7%→62%**，却仅约**四分之一团队**使用开放权重；高于每月 10B tokens 团队中开放权重占 **63.7% token / 33.6% list-price spend**。2026-11 Anthropic 份额 **40% spend**（上年 69%）、Z.ai + Moonshot **25%**（上年不足 2%）；均仅为 Gateway **公开标价推估**，包含 BYOK，**不是厂商真实收入或企业合同价**。新团队与重度用户是两种市场，不可用 token share 直接推断商业价值。

最高消费层的中位团队约 **21 个模型、6 个实验室**，平均公开输出价格 **4.36 美元/百万 tokens**；最低量团队约 **2 个模型、1 个实验室**、**8.57 美元/百万**，横截面并未识别“多模型使成本降低”的因果效应。作者称中国开发开放模型的估计费用 **96% 流向美国总部推理供应商**，其 `host location` 按企业注册总部定义，不能据此判断数据实际处理区域/数据驻留或全球利润流。Agent share 更需区分 **identified agent 约 30% spend/1/8 requests** 与 **agent-shaped 推断 89% spend/2/3 requests**，且排除了三大团队；不应未经确认将 89% 写成“所有请求均为 Agent”。**本库综合**：模型采购按业务成功率、真实账单、路由可达性、合规、不同任务风险与可持续替换能力评估，不能拿供应商流量样本替代自身 NewAPI/Token Plan 账本。与 [[20261208-factory-enterprise-intelligence-index]] 的任务成功/成本评测属于不同度量。


## OpenRouter DeepSeek vs Claude：低价、能力、实际采用与验收分成四本账（2026-12）

[[20261207-openrouter-deepseek-vs-claude]] 给出特定历史截面：2026-11-04 厂商端点 DeepSeek V4.1 Flash 1017 的输入/输出价为每百万 0.30/1.20 美元，Claude Sonnet 5.5 为 2/10 美元；但 Claude Haiku 5.5 仅 0.10/0.50 美元，说明**不能笼统说 DeepSeek 比所有 Claude 便宜**。DeepSeek 官方端点部分时段半价，第三方 provider 的相同开放权重模型报价另有差异。AA Intelligence Index 最高 reasoning 档 Flash 为 28.6、Sonnet 为 54.5、Opus 为 59.1，这是综合评分，不是每任务成功率倍数。

**受控实验边界**：OpenRouter 在同一 Claude Code v2.1.294 账本规格任务上五个模型各跑两次，全部 10/10 hidden tests；峰值价下 Haiku 两次 0.012/0.016 美元，Flash 两次 0.019/0.020 美元。单一清晰任务不足以检验复杂模糊任务、生产可靠性与风险。文章按更高综合基准建议复杂任务选 Claude，属于**尚未在该 coding 实验验证的推断**。

**采购判定**：在允许的数据处理方/地区与必要安全策略内，按同一真实任务、相同 Harness 与可独立验收的 Oracle，对比首次通过率、审查返工、缓存读写账单、工具费、延迟、失败重试与 fallback；再决定模型分层。文章的“2026-11-24 有 30/35 个 Flash endpoint 的**供应商**在中国以外”不是推理物理位置证据；provider selection、ZDR、In-Region Routing 是三个不同控制，不能相互代替。作者兼营路由平台，平台表现与价格数据尚缺外部冻结历史快照复核。参见 [[Agent-Data-Minimization]]、[[20261204-openrouter-ai-coding-agents-usage-cost]]。


> [!summary] 核心洞察
> 企业 AI 采购的默认问题不应是“哪家 frontier API 最强”，而应是“这个工作流需要哪种模型来源、哪种部署形态、哪种评测证据和哪种组织能力”。最大模型仍然重要，但在可验证、高频、分布清楚的任务中，专门化小模型可能改写质量、成本和稳定性的排序。

## Figma：专业化编辑模型与通用模型按任务协作（2026-10）

- **判断（综合）**：领域模型的竞争力不仅来自参数或训练，还来自原生状态表示、操作工具、真实任务分布和独立验收；路由可将高频局部编辑与开放探索分配给不同模型。
  - **证据**：[[20261029-figma-fluent-editing-model]]，未发布的 Qwen 3.8 27B 后训练编辑模型 v3 在 Figma 内部编辑评测为 77.8%，Sol 6.1 为 76.9%；实际产品组合使用自有模型与第三方模型。
  - **边界**：内部任务、样本量和统计区间未公开，不能确认差异显著或推广到其他任务；GA 产品指标由模型、工具和 Harness 共同变化产生，不能单独归因于后训练。应实测质量、延迟、路由失误及全生命周期成本。

## Fireworks SII：按真实工作流比较模型与系统全成本（2026-12）

[[20261203-fireworks-specialized-intelligence-index-open-models]] 汇总 Fireworks Specialized Intelligence Index 扩充后的 134 项、20 个领域 Benchmark：部分开放模型在检索增强、工具可达或领域微调后接近甚至超过领先闭源模型，但结果依赖任务、Harness、评分与成本口径。Taktile KYBench 的中位数模型 Token 仅占总筛查费用约 4%（纳入人工复核）；Surf Finance 报告 DeepSeek V4.1 Flash 与 Fable 5.2 在其评分中处于统计相近档，但费用约 1/32。工程设计 PED-Bench 开放模型仍仅约 6%，显示不能全域替代。

**采购综合**：比较对象应是 `Model × Harness × Data × Budget × Evaluator`；按真实任务抽样，分别检查成功率、越权/伤害、耗时、重试、人工审核、部署权和全成本。不要把合作伙伴单次 Benchmark 的模型排名当作生产选择。该报告由提供开放模型推理服务的 Fireworks 发布，有商业利益且各 Benchmark 异构。

## 为什么这是模型采购问题

最大模型是候选而非默认；任务质量、价格、风险、可用性与运维均需比较。

[[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]] 提供了一个反例边界：在巴西葡萄牙语 OCR 这个具体企业域里，专门化 3B 模型在质量、成本和稳定性上同时胜出。它提供专门化可能更优的窄域供应商样本，不证明规模不重要；本轮未重新取得独立DharmaOCR对照与全成本。

这让模型采购从品牌排序变成系统设计问题。

## 新增维度：访问权与退出权

[[20260831-the-price-of-entry-to-the-frontier]] 补上了模型采购的上游约束：模型不一定继续以“任何客户都能按 token 购买”的方式存在。实验室可能通过可信伙伴计划、地区和国籍限制、政府许可或产品默认集成控制访问；SaaS 产品也可能把单一模型写进用户已经依赖的工作界面。

- **判断**：企业模型采购必须同时管理能力、价格、访问权和退出权；一个价格可接受的模型，如果被地区限制、配额、默认集成或许可门槛锁住，仍可能不是可持续的基础设施。
  - **证据**：[[20260831-the-price-of-entry-to-the-frontier]]；[Salesforce 与 Anthropic 的 Claudeforce 公告](https://www.salesforce.com/news/press-releases/2026/08/26/salesforce-and-anthropic-announce-claudeforce/)；[Anthropic 关于 Fable 5 与 Mythos 5 访问指令的声明](https://www.anthropic.com/news/fable-mythos-access)。
  - **边界**：这些材料记录的是 2026 年的具体产品合作与政府事件，不能推出所有模型都会永久采用同样的封闭策略。

因此，采购评审在原有五个变量之外，还应问：

- 访问由谁决定：供应商、产品平台、政府，还是客户自己的部署环境？
- 模型能否替换：API、prompt、工具调用、评测集和数据管线是否可迁移？
- 默认集成带来的便利，是否换来了单一供应商的架构依赖？
- 开放权重的许可、托管、安全审查、硬件和运维条件是否真的可承受？

### 数据处理链是采购的硬约束，而非价格权重（2026-11）

[[20261120-arstechnica-ai-supply-chain-canary-leaks]]（The Wild West in the age of AI）及 [Dragos 原研究](https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens) 的合成秘密实验发现具体托管方入侵、转售路径差异及与 ZDR/地域预期不符的后续访问；一些受影响请求在模型执行之前就被拒绝。报道 11 月 21 日更新转引 OpenRouter 通知涉及 MiniMax 路径并撤除相关 ZDR 标记，不能据此判定所有具名服务方为攻击者或当前状态。

**决策规则（综合）**：先按数据分类、实际供应商/分包链、处理区域、日志、保留删除、合同及入侵响应确定允许路由集合，再在集合内优化质量、价格、延迟、可靠性；所有 fallback、重试同样受限。敏感任务优先已批准直接供应商或受控本地推理，未知路径 fail closed。数据处理最小化与多供应商退出权并不冲突，退出路径需要重新核准。此为采购和运行时约束建议，尚未实测任何特定企业网关配置或供应商合规性；研究没有全行业概率估计。

### 退出权必须落实为运行时 Control Plane

[[20260926-latentspace-openrouter]] 把“退出权”从采购条款推进到实际运行时。Midha 回忆 Discord 用闭源模型做社区定制 moderation 时，provider 的 guardrail / post-training policy 会直接拒绝本来属于业务需求的输入；不同社区又有自己的规则，因此“供应商允许什么”与“企业实际需要什么”并不天然一致（Transcript 搜索锚点：“content moderation”“we need access to the weights”“custom eval”）。

**判断**：企业拥有模型退出权，不能只靠合同写“可更换供应商”。真正的退出权需要一个可执行 control plane，使工作流能在 provider policy、价格、可用性或任务适配发生变化时切换模型，并保持自己的 eval、数据策略和治理边界。
- **证据**：[[20260926-latentspace-openrouter]]；Transcript 搜索锚点：“content moderation”“You need governance”。来源同时指出 code-based LLM integration 最终需要管理模型访问、数据 policy 和团队权限。
- **边界**：这是 Discord/OpenRouter 参与者的一手经历，不能推出所有闭源 provider 都会与企业政策冲突，也不能推出所有企业都值得维护多模型 control plane；复杂度应与真实 switching need 匹配。

访谈的默认不读取/不记录不可解释为技术上无法接触或零保留。2026-11-28复核[Provider Logging](https://openrouter.ai/docs/guides/privacy/provider-logging)、[ZDR](https://openrouter.ai/docs/guides/features/zdr)及[ZDR说明](https://openrouter.ai/blog/insights/zero-data-retention/)：网关仍处理请求；端点日志、Safety Retention、内存KV缓存、响应缓存、应用日志及观测出口不同；账号级ZDR与请求provider.zdr的响应缓存行为不同。需按实际端点、产品配置、合同和数据链验证，不把路由标签当提供商履约证明。

## 五个采购变量

| 变量 | 采购问题 | 相关实体 |
|------|----------|----------|
| 任务分布 | 模型训练历史离部署任务多近？ | [[Distributional-Alignment]] |
| 专门化层级 | 起点是通用模型、领域模型，还是业务域模型？ | [[Specialization-Compounds]] |
| 评测证据 | 是否有真实工作流评测，而不是只看公开榜单？ | [[Evaluation-Set]] |
| 成本曲线 | 高频调用时 API 成本、推理成本和运维成本如何变化？ | [[Specialized-Small-Models]] |
| 部署约束 | 数据、权限、合规和运维是否要求本地化或分层？ | [[Layered-AI-Sourcing]] |

## 专门化小模型适合的位置

[[Specialized-Small-Models|专门化小模型]]不是通用模型的全面替代，而是适合进入企业 AI 组合的一层。

更适合的场景：

- 任务边界清楚，输入输出稳定。
- 有大量重复调用，推理成本会变成主要变量。
- 输出可验证，能建立客观评测和回归测试。
- 企业拥有或能合法获得足够接近部署分布的数据。
- 任务涉及数据主权、延迟或本地部署要求。

不适合默认小模型化的场景：

- 任务开放、跨域、长尾、不确定。
- 缺少真实评测集，只能靠主观感受判断质量。
- 业务需求还在探索期，过早专门化会锁死方向。
- 运维能力不足，无法持续监控、更新和回滚模型。

## 与分层 AI 来源策略的关系

[[Layered-AI-Sourcing|分层 AI 来源策略]]原本强调 on-prem、cloud API、FDE 和内部团队之间的分工。专门化小模型把这个框架再推进一步：即使同样选择“模型能力”，也要继续区分 frontier generalist、开源通用模型、领域模型和业务域专门模型。

这意味着企业模型组合可能长这样：

- frontier API 负责开放推理、快速探索和低频复杂任务。
- 专门化小模型负责高频、可验证、成本敏感的核心流程。
- FDE 或外部部署团队负责穿越早期集成约束。
- 内部团队逐步接管评测集、数据管线和模型运维。

采购能力的成熟标志，不是替某一个模型站队，而是能把不同模型放到正确工作流里。

## 开闭源模型不是同一条曲线

[[Open and closed models are on different exponentials]] 提出两种可能的经济机制，不是实测的不同指数曲线。开放权重与开源许可、API与自部署、任务能力和盈利模式应分别评价。

- 闭源前沿模型通过模型、harness、工具、serving infra 和产品分发的垂直集成，在复杂知识工作中捕获 [[Intelligence-Premium|智能溢价]]。
- 开放模型经济通过低成本、可控性、本地部署、专门化和多供应商竞争，在达到质量阈值后的任务中扩散。

可先确定质量与风险门，再比较通过门的方案的完整成本、延迟、数据及退出；不同任务的边际收益可能连续变化，不固定成两类。

## 内部微调能力也是采购变量

企业是否能选择专门化小模型，不只取决于模型开不开源，也取决于自己能否低成本地做微调、回归测试和部署。[[Sequence-Packing]] 这类训练管线优化看似底层，但会改变采购算术：如果一个企业可以在本地硬件上快速微调小模型，它就不必把所有高频、敏感、可验证任务都交给外部 API。

因此模型 sourcing 需要同时问两类问题：

- 外部能力：frontier API、FDE、系统集成商能带来什么短期能力。
- 内部能力：评测集、训练数据、微调管线、本地推理和运维团队能否沉淀为长期能力。

可以采购已验证的专门模型而不自行微调；企业仍需具备与风险匹配的验收、运行和退出能力。微调本身也不保证收益。

## 成本判据：成本/验收成功任务，而非成本/token（2026-11-28校准）

[[20260825-openrouter-choose-best-ai-model]] 的方法值得保留，但需修复统计口径和公式适用条件。

- [Chen et al., arXiv:2603.23971v1](https://arxiv.org/html/2603.23971v1) §2–5：8模型×9任务，28模型对×9=252次比较，55/252（21.8%）发生较低标价反而总API费用更高；任务内10.7%–32.1%，最高反转28倍。OpenRouter二手文32%不是全样本值；思考token跨模型差900%和同题重复最高9.7倍为样本观察，非所有调用规律。论文比较请求实际费用，不是通过验收的任务费用、重试或整个Agent的TCO。
- 历史OpenRouter例（2026-07-27标价，2,000输入/800输出）：Sonnet 5每次0.012美元，GPT-5.4 mini每次0.0051美元；假设每次独立同分布、每次同成本、无限重试至成功，期望费用c/p，强模型p=.95时弱模型保本p=.40375（约40.4%）。95%是假设，非实测模型成功率；价格也非当前报价。不能将该示例当实际采购排序。
- **主指标**：在同一任务样本、验收门与预算下，所有任务的请求、工具、人工审查、返工、升级、失败和本期归属的容量/固定运维费用合计 ÷ 验收成功任务数；零成功不报有限单位成本。另报成功率、尾延迟、错误严重性及覆盖；价格缓存/计费单位按实际账单。自部署需分摊硬件或租赁、功耗、容量闲置、维护与升级，勿重复计费。
- 有限重试、相关错误、难度选择及fallback会改变成功率和总成本；按真实策略测量，不直接套c/p。先独立验证质量、权限与SLO，再比较成本；简单直连与单模型也是有效基线。

### 从 Humans-as-Router 到 Workload Routing

[[20260926-latentspace-openrouter]] 给这个采购方法增加了运行时视角：用户很早就会“先问更快/便宜的模型，不够好再升级强模型”，即 humans as router（Transcript 搜索锚点：“humans as router”）。Agent 时代把这个问题进一步结构化：OpenClaw 的 heartbeat 与真正任务调用价值密度不同，高频 heartbeat 没必要默认购买最高价 frontier intelligence（搜索锚点：“OpenClaw”“heartbeats”）。

**判断**：成熟模型采购不应只产生一张“批准模型列表”，还应产出 **workload → minimum sufficient model capability** 的运行时策略。采购与路由因此是同一个问题的离线/在线两面：采购决定可用供给，router 决定每个动作实际消费哪一层供给。
- **证据**：[[20260926-latentspace-openrouter]]（搜索锚点：“humans as router”“OpenClaw”“heartbeats”）；[[20260825-openrouter-choose-best-ai-model]]。
- **边界**：路由器需要可靠的 workload classification、fallback 和 eval；错误降级会把成本优化变成质量损失。低 QPS 或单一稳定工作流也可能没有足够收益抵消多模型复杂度。

## 公共榜单用于 shortlist，自有任务集决定采购（Artificial Analysis V5 / Optima，2026-12）

[[20261204-latentspace-artificial-analysis-v5]] 将模型采购的评测链条具体化：

- **公共 Index**：Artificial Analysis Intelligence Index v5 将知识工作、代码、科学和通用知识各设为 25%，以九项评测形成可快速比较的候选集合。它是一个有明确任务分布和权重选择的复合指标，不是所有企业工作流的通用模型排名。
- **自有任务评测**：Optima 支持从企业自己的数据、文档、任务样例和 Agent traces 建立 custom evaluation；可用 objective grading、rubric 或 pairwise comparison 比较多个模型，也可让企业自有 Agent 通过 HTTP 参与同一评测，并观察质量、cost per task 与 time per task。
- **采购闭环**：先用公开 Index 缩小候选范围，再用具有独立 holdout 的企业任务集比较实际 Harness、工具、effort、预算和验收规则；最后以成本/验收成功任务、时间、失败严重性及人工升级共同决定路由。参见 [[Evaluation-Integrity]] 与 [[Agent-Harness]]。

**判断**：公共榜单负责降低搜索成本，企业自己的任务集负责形成采购结论，生产遥测负责发现部署后的分布漂移。Optima 一类工具降低了构建自有评测的门槛，但自动生成任务或 rubric 并不自动产生有效 ground truth；若同一批 traces 同时用于生成题目、调参和最终验收，就会形成隐性泄漏。企业仍需人工审查任务代表性、冻结 holdout、校准 judge，并保留固定回归集。

对于结构化分类、抽取、路由等高频决策，还应单独评估专用 Decision Model 的准确率、置信度校准、弃权和升级行为；不应默认用最强通用推理模型，也不能只按 token 价格选型。

## 最小采购判断矩阵

| 工作流特征 | 默认倾向 | 反例检查 |
|------------|----------|----------|
| 高频、可验证、数据敏感 | 内部专门化小模型或 on-prem | 是否缺少训练数据和运维能力 |
| 低频、开放、需要前沿推理 | frontier API | 是否会沉淀为高频核心流程 |
| 流程复杂、组织阻力大 | FDE / 部署伙伴 | 是否能把 evaluation set 和运行知识带回内部 |
| 探索期、不确定需求 | 云 API 快速试验 | 是否过早把供应商绑定成长期架构 |
| 高杠杆、边际智能改变结果 | 闭源前沿模型 + 集成 harness | 是否只是短期兴奋，缺真实评测证据 |
| 达到质量阈值、成本敏感 | 开源/专门化/本地模型 | 是否低估运维和质量责任内化 |

这个矩阵的作用不是给出固定答案，而是防止采购讨论停留在模型品牌排序。每个工作流都要同时看任务分布、证据强度、调用频率、数据边界和内部承接能力。

## 数据主权条款也是采购变量

五个采购变量之外，Palantir 的 AI 主权 playbook（2026-07-27）补上了第六个维度：选择托管路径之后，适用什么数据处理条款。核心概念是 [[Alpha-Transfer]]——企业的 prompts、responses 与使用模式承载的独特机构知识，可能经条款许可的通道转移给提供商并被转售。原作者定义的严格ZDR是特定高敏感需求下的候选约束，不是所有业务的必要条件或通用合同定义。beta、审查、缓存、条款等为待逐服务核验的风险清单；ZDR是保留策略，不等于不处理或不泄露；不训练承诺亦需独立核对合同及端点政策。

这把模型采购从"选哪个模型"扩展到"选哪种数据关系"：

- 按数据类别与风险确定保留、用途、变更、通知、迁移等合同约束；未验证的通道不直接认定为实际泄露。
- 条款需要技术门来执行：allow-list、beta header 阻断、区域路由 fail-safe——法务条款若无运行时执行，等于超链接条款（[[Policy-as-Code-for-Agent-Governance]] 的采购层镜像）。
- [[Hardware-Sovereignty]] 可提供更多运行控制，但自托管仍有管理员、遥测、网络、备份、供应链与工具调用等边界，不能视为彻底消除风险。

注意该来源为 vendor 立场（Palantir 销售主权 AI），机制清单可作检查表，论点强度需打折。

## 边界

DharmaOCR 的证据很强，但范围窄。它来自 OCR 任务、特定语言文档、特定 benchmark 和模型发布方文章。知识库应保留这个结论的边界：

> 专门化小模型已经足以挑战“最大模型默认最优”的采购假设；但每个企业域都需要自己的真实评测来决定是否成立。

没有评测集，专门化只是叙事。有评测集，采购才开始变成工程。

## 结论

企业 AI 模型采购正在从“买最强模型”转向“设计模型组合”。

这套组合的核心资产不是某个供应商账号，而是企业自己能否描述任务、构造评测、理解成本曲线、选择部署边界，并把每次模型选择的证据沉淀为下一次更好的选择。
