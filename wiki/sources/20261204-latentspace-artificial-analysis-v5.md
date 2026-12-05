---
type: source-summary
title: "Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt"
created: 2026-12-05
updated: 2026-12-05
published: 2026-12-04
canonical_url: "https://lspace.beehiiv.com/podcast/s/latent_space_the_ai_engineer_podcast/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt"
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - agent-evaluation
  - model-selection
  - agent-harness
  - AI-Agent
source_locator:
  - "00:00–11:41：Artificial Analysis 的定位、模型能力/速度/成本三轴，以及从单次模型调用转向任务级评测。"
  - "11:41–38:08：Intelligence Index v5、私有/留出测试集、benchmark contamination 与任务分布。"
  - "44:16–44:29：Stirrup 作为部分评测使用的 reference harness。"
  - "51:29 起：Optima 与面向企业自有任务的 custom evaluation。"
  - "1:23:27 起：Progress Index 与跨版本能力趋势。"
  - "1:35:26 起：Decision Index 与专用决策模型。"
  - "1:54:20–2:01:15：实体机器人预览、robotics lab 与未来评测方向。"
---

# 核心结论

这期访谈真正讨论的不是“哪家模型在榜单上排名第一”，而是**如何把模型评测从公开题库上的单一分数，重建为对真实任务、Agent 执行环境、质量、速度和成本的多维测量系统**。

最重要的三个结论：

1. **Leaderboard 是筛选工具，不是采购结论。** Intelligence Index 用固定权重压缩多类能力，适合快速比较候选模型；但最终选择仍要回到企业自己的任务分布、验收规则、成本和延迟。
2. **Benchmark 本身也是需要治理的测量装置。** 私有测试集、留出答案、题目轮换、版本记录、参考 Harness 和评分器治理分别解决不同问题；任何单一措施都不能保证评测完整性。
3. **真正的比较对象最终应是完整工作系统。** 模型、effort、Harness、工具、上下文、预算、重试、评分器和任务分布共同决定结果。只比较模型名称或 token 单价会产生错误采购判断。

本期由 Artificial Analysis 团队介绍其 Intelligence Index v5、Agentic Benchmark、Stirrup、Optima、Progress Index、Decision Index 和机器人评测探索。节目页面发布日期为 2026-12-04；Transcript 有 813 个带时间戳片段，覆盖 00:00–02:03:33。网页没有提供一致的说话人标签，Raw 保留原始时间戳与转录文本，不补造说话人。

## 1. 从模型榜单到任务级测量

访谈把模型比较拆成三个不能相互替代的维度：

- **Intelligence / Quality**：任务完成质量、推理能力、交付物质量，以及是否满足验收标准。
- **Time / Speed**：完成同一任务所需时间。模型更聪明但显著更慢，不一定适合高频工作流。
- **Cost**：完成任务的实际成本，而不是只看输入/输出 token 的标价。

三者应一起观察 Pareto frontier，而不是把一个综合分数当作所有工作流的最优解。高 effort 往往能提高复杂任务表现，但也可能显著增加 token、时间和费用；同一模型的不同 effort 配置本身就应视作不同的运行配置。

**采购含义**：先确定质量与风险门槛，再比较达到门槛的方案的单位成功任务成本、尾延迟和容量。token 价格只是成本模型的一个输入，完整 Agent 任务还包含上下文、工具调用、重试、缓存、人工审查、升级和失败返工。

Artificial Analysis 的 v5 发布文章给出过一个历史快照：Claude Opus 5.5 从 low effort 到 max effort，Intelligence Index 分数由 35 提高到 58，单个 Index task 成本由约 `$0.98` 增至 `$10.04`。该例说明 effort 的质量—成本曲线可能很陡；它不是当前价格，也不能外推为所有模型的固定规律。

## 2. Intelligence Index v5：复合指标的价值与边界

### 2.1 v5 的结构

Artificial Analysis 于 2026-10-27 发布 Intelligence Index v5，首次将 60% 的 Index 权重建立在私有测试集或留出答案上。它将四类能力各设为 25%，避免单一类别完全支配总分。

截至 2026-12-05，官方方法页显示当前版本为 **v5.0.2**，包含九项评测：

| 类别 | 评测 | 权重 | 当前方法页的私有/留出属性 |
|---|---|---:|---|
| Knowledge Work | AA-Briefcase v1.1 | 15% | Private |
| Knowledge Work | AutomationBench-AA | 5% | Private held-out |
| Knowledge Work | GDP.pdf | 5% | Public |
| Coding | FrontierCode-AA 2.0 | 15% | Private |
| Coding | Terminal-Bench 4.1 | 10% | Public |
| Science | Terminal-Bench-Science 0.1 | 15% | Public |
| Science | CritPt v2 Hard Subset | 10% | Private |
| General | AA-Omniscience v1.1 | 15% | Private |
| General | HLE-Diamond | 10% | Public |

AA-Omniscience 的 15% 再分为 Accuracy 10% 与 Non-Hallucination 5%。私有/留出项目合计 60%。这个结构覆盖知识工作、代码、科学和通用知识，但官方也明确说明 Intelligence Index 主要是**英文、文本型**评测；少数任务会给视觉输入，视觉、语音和多语言能力另行评测。

### 2.2 版本不能混用

v5 发布文章（2026-10-27）列出 Terminal-Bench 4.0；当前 v5.0.2 方法页已更新为 Terminal-Bench 4.1。官方版本历史说明：

- v5.0.1 对 CritPt v2 采用作者提供的评分稳健性改进，并重评已有模型结果。
- v5.0.2 将 Terminal-Bench 4.0 更新为 4.1，仍是 66 个任务，但使用更新的 verifier 以提高可靠性和抵抗 reward hacking 的能力；同时更新 FrontierCode 的轨迹扫描与 LLM judge review，并重评已有尝试。

因此，复述“v5 的权重”时必须说明采用的是发布时 v5.0，还是当前 v5.0.2；不能把不同版本的任务实现、评分和结果混成同一基准。

### 2.3 Index 与 Progress Index 的职责不同

访谈中的 Progress Index 不是另一个普通排行榜：

- **Intelligence Index**：以当前固定的一组评测和权重计算加权分数；评测集会随版本演进，因此跨版本分数不应直接比较。适合“今天选哪个模型”。
- **Progress Index v1**：将当前及已退役评测中的 task-level 结果放到同一尺度，使用 Item Response Theory（IRT）估计任务难度与模型能力。模型能力分数与任务难度相同时，模型被估计为有 50% 概率完成该任务。适合“过去几年模型能力如何变化”。

这是两个不同的测量问题：一个优化当下决策相关性，一个优化跨时间可比性。不能要求同一个榜单同时最大化这两种目标。

## 3. Benchmark integrity：私有测试集是控制，不是保证

访谈强调公开 benchmark 的污染与饱和问题。风险至少包括：

- 测试题、答案或实现被直接纳入预训练数据；
- 模型或训练流程针对已知 benchmark 格式、提示词和评分规则进行定向优化；
- RL 环境或奖励信号过度贴合测试任务，学到的是任务分布中的捷径；
- 公开仓库、历史提交、数据镜像或其他间接来源暴露测试答案；
- 评测集长期不变，模型在反复测量中逐渐适应固定题目，而非泛化到目标工作。

Artificial Analysis 的 v5 组合采用私有测试集、held-out split、题目清理与版本更新等措施。例如 AA-Omniscience v1.1 删除已饱和或公开集合题目、补充新问题并修订歧义题，同时提供经校准的公开子集；FrontierCode 2.0 将任务保持私有，避免代码任务泄漏。

但**private ≠ uncontaminated**，也不等于独立验证。私有题目能降低直接泄漏风险，却牺牲外部可复现性；测试提供方仍需说明任务生成、版本、评分、抽样与留出边界，并允许足够的外部方法审查。模型厂商也可能通过相似任务、合成数据或反馈信号间接适应测试分布。

因此，完整的 benchmark governance 应同时包含：

1. 明确的训练、公开调参、验证与最终 holdout 边界；
2. 题目/答案/评分器的版本和访问审计；
3. 公开方法与适当公开子集，以支持外部理解和方法复核；
4. 新题轮换与旧题保留策略，避免把版本变化误当成模型进步；
5. 对被测模型可利用的外部数据、仓库、工具和网络路径进行检查；
6. 评分器与参考答案的独立校准，不能只相信 benchmark 作者的分数。

## 4. Agentic Benchmark：从回答正确转向交付物正确

### 4.1 AA-Briefcase：评估知识工作产物

AA-Briefcase 是本期最值得关注的评测之一。官方 v1.1 方法说明给出：

- 91 个任务，分布于 4 个场景；
- 每个场景模拟多周的复杂业务项目，包含多个相互关联的任务和数千份输入材料；
- 每周约 2–5 个任务，材料包括 Slack 导出、表格、PDF、访谈稿、市场研究、标准文件、应用商店页面、董事会材料和邮件等；
- 模型输出可检查的最终交付文件；
- 评分结合 rubric 与 pairwise comparison，覆盖任务成功、分析质量和呈现质量。

一个重要细节：虽然场景在叙事和资料上具有跨周连续性，当前每个任务仍在独立 run 中完成，不继承模型此前提交的产物；后续任务会提供标准化 base-case 文件维持可运行性。它不是一个让同一 Agent 真正连续运行数周、持续与用户交互的生产模拟。

当前方法使用 Stirrup 在按周构建的 E2B sandbox 中运行；任务最多 500 turns，提供代码执行工具，sandbox 无互联网访问，模型只能使用提供的资料。Rubric 和 pairwise 评分采用三人 judge panel，并对每个检查项固定/平衡抽样 judge，以降低单一评分器或同源偏好造成的影响。

**重要意义**：知识工作不能只靠最终答案的事实匹配衡量。分析是否充分、交付物是否完整、结构是否清晰、是否满足业务目的，都是独立质量维度。但 LLM judge 和 pairwise judge 仍然需要人类锚点、评分一致性与分布外校准。

### 4.2 代码与科学任务的可验证终态

v5 还把 Agentic Coding 和 Science 提升为重要组成部分：

- FrontierCode-AA 2.0：132 个真实开源仓库任务，每项运行三次；以测试和 rubric 判断变更是否达到维护者愿意合并的标准，任何 blocking check 失败即记零，任务保持私有。
- Terminal-Bench-Science：70 个科学研究任务，覆盖五个领域，以终端工作流执行；任务通过依赖完整测试集，而非仅看模型的文字解释。
- Terminal-Bench 4.1：66 个终端任务，三次重复；当前版本更新 verifier，以增强可靠性和抵抗 reward hacking 的能力。
- CritPt v2 Hard Subset：从 70 个研究级物理问题中取 40 个较难题，五次重复，使用官方评分服务。

这些任务将评测从“模型知道什么”扩展为“Agent 能否在受限环境中完成一项可复核工作”。但不同 benchmark 的任务、工具、attempt、effort、预算和 verifier 不同，不能只按 headline score 横向解释。

## 5. Stirrup：参考 Harness 与生产 Harness 不是同一个问题

访谈中（44:16–44:29），Artificial Analysis 表示其多个、但并非全部评测使用 Stirrup；Stirrup 被设计为尽量少带立场的 reference harness，减少运行框架差异对模型比较的干扰。

Stirrup 的公开仓库将其描述为轻量、可定制的 Agent 构建框架，包含代码执行、MCP、上下文管理、文档输入输出和多模型 Provider 支持。它是可检查的开源工程产物，不只是访谈中的口头概念。

需要区分两个实验目标：

- **固定 reference harness 比模型**：尽量控制执行环境，观察模型在共同运行框架下的相对能力。
- **固定业务任务比完整生产系统**：允许模型与各自生产 Harness、工具、上下文和治理策略配对，比较用户实际得到的结果。

前者更接近模型能力对照，后者更接近系统采购决策。固定 Harness 不能自动证明分数可迁移到 Claude Code、Codex、企业自研 Harness 或其他生产 Agent。反过来，生产系统的分数也不能在没有消融/交叉实验时归因于模型本身。

## 6. Optima：公共榜单之后的企业自有评测

访谈介绍 Optima 作为面向企业的 custom evaluation 工具。当前官方产品页说明其工作方式：

1. 提供自己的任务上下文、样例、数据或运行 trace，也可接入自己的 coding agent；
2. 生成/编辑任务与 grading rubric；
3. 选择 Q&A、文档输入、Agentic 或交互类任务；
4. 在多个模型间运行，也允许企业自有 Agent 通过 HTTP 参加同一轮；
5. 使用 objective grading、rubric judge 或 pairwise judge 评估；
6. 同时比较性能、cost per task 和 time per task。

这将模型选择分为两个阶段：

- 公共 Intelligence Index 用于快速缩小候选范围；
- 企业自己的任务集用于决定具体工作流应该采购、部署和路由哪个模型。

**但 custom benchmark 也不是自动可信。** 从少量样例生成任务和 rubric，可能把样例偏差复制进测试集；如果生产 trace 同时用于生成题目、调参和最终评分，还会形成隐性泄漏。企业应保留独立 holdout、审查任务代表性、校准 judge、冻结评测版本，并把失败样本回流为新一轮测试而不是直接移动旧基线。

## 7. Decision Index：专用决策模型与通用推理模型

访谈将 decision models 视为独立类别：对于结构化分类、抽取、路由和筛选任务，模型可能通过固定选项与概率输出获得更低成本和更低延迟，不必每次都调用最强的通用推理模型。

访谈中仍把 Decision Index v2 描述为即将发布；但官方 v2 公告日期为 2026-11-08，早于节目页面的 2026-12-04 发布日期。当前官方方法页已显示 v2.1。由此可知节目页面发布日期不能当作访谈录制时间，相关路线图陈述必须按访谈时点理解。

v2 的主要改动包括 Decision Score：同时评价正确性和置信度校准；并引入私有 AA-Paperclip 文档决策/抽取任务、AA-Symmetry 等评测。当前 v2.1 将决策模型的质量扩展为正确性、校准与表达变化下的一致性。它体现了一个关键区别：对于自动路由或低风险高频决策，**置信度是否可信、何时应该弃权或升级**可能与原始准确率同样重要。

## 8. Robotics：Agent 评测向物理世界延伸

访谈后段（1:54:20–2:01:15）展示了模型通过 coding-agent Harness 控制实体机器人手臂的研究预览，并讨论机器人实验室、工具制造和更广泛的物理操作评测。

后续官方 AA-Robotics-Sim v0.1（2026-12-01 更新）将模型放入模拟 Unitree G1 人形机器人环境：十个家庭/轻工业任务，每项先进行五轮练习，再在十个新场景评测；模型可保存自己的 notes、code 和 skills，再迁移到不同房间、灯光与任务细节。该项目属于独立的 research preview，不是 Intelligence Index v5 的组成部分，也不能据此推断机器人能力已达到生产部署水平。

## 9. 批判性评估与适用边界

### 评测体系的价值

- **任务分布比榜单名称重要**：一个 benchmark 是否值得信任，首先取决于它是否代表目标工作。
- **模型、Harness 与评分器必须分开**：固定 reference harness 有助于模型对照；生产 Harness 需要另行评估。
- **质量、时间、成本共同构成选择依据**：模型最强不等于工作流最优；token 单价最低也不等于单位成功任务成本最低。
- **跨时间比较需要单独的测量尺度**：不断更新的 Intelligence Index 与保持尺度的 Progress Index 服务于不同决策。

### 仍然存在的限制

1. **私有集与可复现性存在权衡**：60% 私有/留出提高了直接污染的门槛，但外部研究者无法完整复跑全部 Index。
2. **评分器仍可能偏差**：多 judge panel 降低单一 judge 的影响，不消除 rubric 设计偏差、模型家族偏好或 judge 与被测模型的共同误差。
3. **复合权重包含价值判断**：四类各 25% 是一个有用的设计选择，不是自然定律；不同企业的工作负载分布可能完全不同。
4. **固定 Harness 不等于真实生产**：实际系统还包含自有工具、数据、权限、网络、记忆、重试、监控与人工接管。
5. **公开榜单不等于可靠性认证**：分数不能单独证明安全、隐私、稳定性、合规、长周期可维护性或实际 ROI。
6. **厂商自述需分级**：访谈中的客户增长、业务模式、内部流程与产品路线图是受访者自述；官方方法文档能核对评测设计，但不等于独立审计。

## 10. 跨来源综合：把模型选择变成可验证的决策流程

结合现有 Wiki，可以将企业模型选择组织为三层评测：

| 层级 | 目标 | 合适的测量 |
|---|---|---|
| Public shortlist | 快速发现值得测试的模型 | Intelligence Index、专项公开 benchmark |
| Workload fit | 判断模型是否适合自己的工作流 | 自有任务集、真实样例、独立 holdout、rubric/客观验收 |
| Production system | 判断完整系统能否可靠交付 | 生产 Harness、权限/工具/数据、端到端结果、成本/延迟、人工升级与回归 |

每次评测至少冻结或记录：

- 任务样本、分布与版本；
- 模型版本、effort、API 参数和推理配置；
- Harness、工具、权限、上下文和网络边界；
- 预算、turn/token 上限、重试与 fallback 策略；
- 评分器、rubric、judge 版本和 reference；
- 成功率、失败严重性、cost per accepted task、time per accepted task；
- 新题 holdout 与历史回归集之间的关系。

这与 [[Evaluation-Integrity]] 的 reference integrity、scope contract 和评测器治理相连；与 [[Agent-Harness]] 的模型/Harness 交互相连；与 [[Enterprise-AI-Model-Sourcing]] 的 workload routing 和成本判据相连；与 [[Verifiable-Agent-Engineering]] 的可检查终态、轨迹与证据回溯相连。

**最终判断**：公共排行榜负责缩小搜索空间，企业自己的评测负责形成采购结论，生产遥测负责发现部署后的分布漂移。三者不能互相替代。

## 11. 值得继续研究的问题

- 同一模型在不同 Harness、工具与预算下的排名变化有多大？需要固定任务的交叉实验，而不是凭个别榜单推断。
- 如何对 private benchmark、LLM judge panel 和 pairwise ranking 做外部审计，同时不泄漏最终测试集？
- 如何将真实企业 trace 转化为合法、去敏、具有代表性且保留独立 holdout 的评测集？
- 多周知识工作 benchmark 如何真正测量跨周状态积累，而不是每个任务独立运行？
- 对结构化决策模型，置信度校准、弃权与人工升级如何共同决定实际业务收益？
- 单位成功任务成本应如何纳入人工复核、重试、返工、故障恢复和容量闲置？

## 参考资料与核验

- [Artificial Analysis：Announcing Intelligence Index v5（2026-10-27）](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5/)
- [Artificial Analysis：Intelligence Benchmarking Methodology（当前 v5.0.2）](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- [Artificial Analysis：Progress Index v1](https://artificialanalysis.ai/evaluations/artificial-analysis-progress-index)
- [Artificial Analysis：Optima](https://artificialanalysis.ai/optima)
- [Artificial Analysis：Decision Index v2 公告（2026-11-08）](https://artificialanalysis.ai/articles/decision-index-v2/)
- [Artificial Analysis：Decision Index 方法论](https://artificialanalysis.ai/methodology/decision-index)
- [Artificial Analysis：AA-Robotics-Sim v0.1（2026-12-01）](https://artificialanalysis.ai/articles/aa-robotics-sim)
- [ArtificialAnalysis/Stirrup（MIT License）](https://github.com/ArtificialAnalysis/Stirrup)

