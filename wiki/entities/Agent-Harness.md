---
type: entity
title: Agent Harness
aliases:
  - Agent Harness
  - agent harness
definition: "包装 LLM 的完整软件基础设施——编排循环、工具、记忆、上下文管理、状态持久化、错误处理和护栏，将无状态 LLM 转变为有状态的 Agent。Addy Osmani (2026) 总结公式：**coding agent = AI model(s) + harness**。"
created: 2026-05-11
updated: 2027-01-02
evidence_level: high
claim_type: mixed
tags:
  - ai-agent
  - architecture
  - infrastructure
related_entities:
  - "[[Harness-Engineering]]"
  - "[[Context-Engineering]]"
  - "[[Agent-Orchestration]]"
  - "[[Agent-Workflow-Patterns]]"
  - "[[Agent-Loops]]"
  - "[[Multi-Layer-Memory]]"
  - "[[ACI-Agent-Computer-Interface]]"
  - "[[Building-Effective-Agents]]"
  - "[[Agentic-Engineering]]"
  - "[[Multi-Agent-System-Pathology]]"
  - "[[Agent-Dissociation]]"
  - "[[Agent-Containment]]"
  - "[[Agent-Logic]]"
  - "[[Local-Bounded-Reasoning]]"
  - "[[Policy-as-Code-for-Agent-Governance]]"
  - "[[Graph-Guided-Agent-Investigation]]"
  - "[[Context-Rot]]"
  - "[[Ralph-Loops]]"
  - "[[HaaS-Harness-as-a-Service]]"
  - "[[AGENTS-md]]"
  - "[[Deterministic-Retrieval]]"
  - "[[NLAH]]"
  - "[[Agent-Ergonomics]]"
  - "[[Retrieval-as-a-Subagent]]"
  - "[[Rubric-Based-Evaluation]]"
  - "[[Distinct-Principal-Identity]]"
  - "[[Agent-Unit-of-Work]]"
  - "[[ALIGN-Framework]]"
  - "[[Agent-Environment-Misalignment]]"
  - "[[Rogue-AI-Agent]]"
  - "[[Long-Lived-Credential-Risk]]"
  - "[[Meta-Harness-Optimization]]"
  - "[[Recursive-Language-Model]]"
source_raw:
  - "[[20261208-claude-dev-unhobbling-agent-harnesses]]"
  - "[[20261229-latentspace-kwindla-daily-deepgram-pipecat]]"
  - "[[20261217-latentspace-langchain-state-of-agent-engineering]]"
  - "[[20261216-latentspace-dyno-gpu-for-biology]]"
  - "[[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]]"
  - "[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]"
  - "[[20261204-latentspace-artificial-analysis-v5]]"
  - "[[20261203-latentspace-grok-bot-1-0]]"
  - "[[20261201-latentspace-gemini4-post-training-harness]]"
  - "[[20261126-latentspace-clay-jeff-barg-gtm-agents]]"
  - "[[20261120-browser-use-browser-use-1-0]]"
  - "[[20261210-latentspace-lovable-fabian-hedin-engineering-software-factory]]"
  - "[[20261113-oreilly-what-makes-agent-self-evolving]]"
  - "[[20261113-anthropic-building-always-on-agents]]"
  - "[[20261108-latentspace-stanford-ai-native-engineering-mihail-eric]]"
  - "[[20261108-lenny-tulsee-doshi-frontier-model-pm]]"
  - "[[20260713-microsoft-ships-ai-agents-enterprise-scale]]"
  - "[[20260713-martin-fowler-fragments-july-2026]]"
  - "[[The Anatomy of an Agent Harness]]"
  - "[[Maintainability sensors for coding agents]]"
  - "[[Multi-Agent 火了，但 AI 的组织病还没人治｜Hao好聊趋势]]"
  - "[[Harness, Scaffold, and the AI Agent Terms Worth Getting Right]]"
  - "[[20260528-agentic-ai-2026-landscape]]"
  - "[[20260530-cursor-developer-habits-report]]"
  - "[[20260602-ibm-agent-logic-scalable-ai-adoption]]"
  - "[[20260419-agent-harness-engineering]]"
  - "[[20260608-paving-the-way-for-agents-in-biology]]"
  - "[[20260613-NLAH-natural-language-agent-harnesses]]"
  - "[[20260617-langchain-art-of-loop-engineering]]"
  - "[[20260617-langchain-agent-engineering-new-discipline]]"
  - "[[20260617-bayer-prince-agentic-rag]]"
  - "[[20260617-huggingface-agentic-resource-discovery]]"
  - "[[20260613-coding-agent-organizational-engineering]]"
  - "[[20260613-qoder-human-bottleneck]]"
  - "[[20260613-aliyun-agent-infra-constraint-infrastructure]]"
  - "[[20260620-l8-principal-agentic-workflow]]"
  - "[[20260702-anthropic-harnesses-long-running-agents]]"
  - "[[202605-code-cleanliness-coding-agents-minimal-pair]]"
  - "[[20260717-schema-harness-arc-agi]]"
  - "[[20260727-langchain-own-your-intelligence]]"
  - "[[20260727-github-harness-is-all-you-need]]"
  - "[[20260801-align-agent-environment-interface]]"
  - "[[20260815-autodesign-meta-harness-optimization]]"
  - "[[20260819-anthropic-claude-tag-oncall]]"
  - "[[20260902-bytebytego-rag-translator-model]]"
  - "[[20260902-meta-organizational-second-brain]]"
  - "[[20260902-google-harness-engineering]]"
  - "[[20260902-google-ai-agents-challenge-patterns]]"
  - "[[20260911-github-marketing-ops-as-code]]"
  - "[[20260911-openai-habitat-storage-scaling]]"
  - "[[20260925-latentspace-runway-world-models]]"
  - "[[20260924-github-security-lab-ai-fuzzing-taskflow]]"
  - "[[20260928-github-android-ai-security-agent]]"
  - "[[20260930-latentspace-devday-2026]]"
  - "[[20261002-latentspace-rlm-alex-zhang]]"
  - "[[20261014-latentspace-dyna-world-action-model]]"
  - "[[20261025-state-of-ai-report-2026]]"
  - "[[20260507-zhang-harness-aware-agent-evaluation]]"
  - "[[20261025-prime-agent-rust-rewrite]]"
  - "[[20261027-latent-space-anthropic-brain-hands]]"
  - "[[20261130-google-antigravity-varun-mohan-autonomous-agents.md]]"
---

# Agent Harness

## Unhobbling：模型升级之后，Harness 应主动移除失效的补丁（2026-12）

[[20261208-claude-dev-unhobbling-agent-harnesses]]（“Patching a gap”“Telling Claude how to solve problems”“Hiding or distorting resource signals”，Figs 1–10）强调 **Goldilocks zone（适度结构）会随模型能力变化**：较弱模型需要的 review ritual、固定步骤、外显推理模板和专用工具，可能在强模型上只增加成本甚至使其选择较差路径。官方自建客服台玩具任务的单项对照：退款/升级后固定再次查询订单约 **+23% cost（1.59¢→1.95¢，44 tickets）**；每个工具调用强制 review **+89%（1.81¢→3.42¢）**；必须交由 specialist 查询 **+55%（1.63¢→2.52¢）**；“be extra careful” **+11%（1.59¢→1.77¢）**，没有可推广的跨任务质量收益。不同基准不可叠加。

**重要的责任分离**：删除冗余的 prompt ceremony 不等于移除依赖真实失败状态的事务对账、资源端授权、外部不可逆动作前审批或最终验收。Claude Code 删除超过 80% system prompt 而编码评测未见可测量退化是特定厂商/版本经验，不能转为任意 Agent 都该按比例删除规则。FLT 案例中的自主 SQL+git 组织也同时更换模型、复用先前证明进度；输出 token 用量约原来的三分之一**不支持单独归因工具/角色改变**。应在新模型、真实任务、恒定执行环境中逐项 A/B，保留有效硬约束与可验证结果，参见 [[Harness-Engineering]] 和 [[Agent-Ergonomics]]。


## Pipecat：实时 Agent 的主会话回路必须与慢推理回路解耦（2026-12）

[[20261229-latentspace-kwindla-daily-deepgram-pipecat]]（**22:15–25:31、27:43–39:35、46:02–49:26**）由 Daily/Pipecat 负责人解释实时交互为何需要不同于异步 Coding Agent 的 Harness 合同：**fast voice loop** 负责低延迟首答案、语音打断/轮次检测和交谈连续性，后台同时运行深思考 LLM、规则分类器、外部工具、长上下文压缩与跨模型状态同步。STT→LLM→TTS 和原生 speech-to-speech 只代表前台回路的两种实现，均不足以描述全部编排。访谈称 Pipecat 的 vendor-neutral runtime、RTVI client-server messaging 和正在推进的 Real-Time Context Standard（RCS）关注实时事件与不同模型之间的语义/事件上下文；RCS **不是本库已验证的成熟标准**，不能从受访者自述推论其兼容性。

**跨域机制**：在 deadline-sensitive Agent 中，吞吐最大化不等于用户体验；调度应优先兑现首句/打断时间预算，允许后台任务降优先级，保护会话状态版本与多来源权限。受访者 **1:03:33–1:07:15** 自述 DGX Spark demo 将 CPU TTS 与 GPU 推理调度分开，给第一句话预填充优先级，但未公开可复现量化基准。对不需要实时人的异步 Agent，不必照搬音频运行时。Pipecat 开源治理方面，其团队于 2026-10-29 公告独立基金会筹建，访谈 **1:13:09–1:13:59** 补述多厂商委员会；法律独立性/治理成果仍须以实际章程、许可证与贡献记录核验。


## Google Antigravity：代码库可验证性是 Agent 自我纠错的基础（2026-11）

[[20261130-google-antigravity-varun-mohan-autonomous-agents.md]] 强调，Agent 可靠性取决于反馈回路：测试过慢或本地环境脆弱，会直接削弱 Agent 的自我纠错能力。Agent-ready codebase 应具备快速确定性测试、清晰的 Compiler/Lint 信号、隔离测试环境、可复用 Skills 和持续更新的 Living Specs。

**本库补充**：测试通过只证明当前实现满足当前 Oracle，不自动证明业务意图正确。需保护测试基线，防止实现与验收依据同步漂移；高风险行为仍需要独立验证与人工审查。代码库质量应同时衡量人类可维护性和 Agent 可理解、可执行、可验证性。

## LangChain：共享 Harness 与按职责隔离的运行边界（2026-12）

[[20261217-latentspace-langchain-state-of-agent-engineering]]（05:31–08:51、29:07–38:16、1:03:41–1:07:28）将 Agent Engineering 的对象归为预期、观察、改进、受治理的行为。受访者考虑把 GTM、Robin、Content Studio 的共用运行能力统一，领域业务记录和审阅 UI 保留独立；同步交互的广域工具组合、人类实时提供 context 是通用入口的优势，后台重复职责则更依赖聚焦记忆及反馈。此为待验证架构假说，非已全面上线或普适最优。

**综合**：交互入口、运行/调度单元、业务状态、知识作用域和身份授权是正交决策。统一 Harness 不意味着一个 Agent 实例、服务凭据或混合业务表。按任务质量、反馈延迟、共享/隔离风险、交接成本和恢复验证结构。持久目标需要调度/状态/审批能力但不意味着模型一直推理；成熟底座和企业拥有自身业务行为逻辑可并存。参见 [[Agent-Loops]]、[[Organization-as-Agent-Harness]]。

## Dyno Psi-Phi：领域模型与科研协调层的互补（2026-12）

[[20261216-latentspace-dyno-gpu-for-biology]]（51:23–56:36、1:01:56–1:11:54）及 [Dyno 2026 GTC 公告](https://www.dynotx.com/news/dyno-therapeutics-launches-dyno-psi-phi-an-agentic-ai-suite-for-protein-binder-design-at-nvidia-gtc-2026) 描述专业模型与 Agentic 协调层组合，使研究人员降低计算工具及跨专家沟通摩擦。公司认为专家可覆盖更多工作并提升招聘意愿，属经验而非劳动市场因果证据。研究项目状态、真实证据、工具/算力执行、领域模型及审批是不同职责；不能把模型调用成功当作实验成功或取消专家责任。对照 [[Lab-in-the-Loop]]，真实反馈可用于后续系统改进，但记录轨迹并不自动证明持续学习成功；外部数据、真实实验和高风险动作须经资质、授权及专业审查。

## Managed Agents：持久控制与按需执行解耦（2026-11）

[[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]]（附件 L219–260）描述最初将 harness 放在 sandbox 中遇到可靠性、启动延迟、凭据暴露、CPU 占用四项约束；重构为 durable server 上的 harness、独立 session storage、按需启动 sandbox，以及独立 vault 和 egress proxy 注入凭据。自报新方案平均 CPU 约为原方案三分之一，无负载、测量窗口或成本明细，不外推通用收益。

**本库综合**：分离 Agent 生命周期、会话状态、执行租约和凭据生命周期，按真实故障域与权限边界选择最小部署形态。持久状态不等于 exactly-once，需要检查点、恢复、取消、重放和外部效果对账；凭据不进入 sandbox 不等于授权安全，代理必须约束主体、scope、目的地、参数、配额、审计和撤销。先测真实失败恢复、首 token 延迟、全成本与安全边界，再决定是否物理解耦。不把访谈的逻辑架构误认为完整生产实现。

## Lovable：Fleet RAG、可分叉执行与跨模型适配（2026-12）

[[20261210-latentspace-lovable-fabian-hedin-engineering-software-factory]]（09:43–12:04、21:44–23:21、26:37–29:51）补充了面向真实产品规模的 Harness 经验：

- **Fleet-level memory**：从用户应用运行中捕获库版本不匹配和重复错误，在相关任务中检索最新文档并注入纠正知识。它把线上失败变成跨项目可复用的上下文，但仍需控制错误归因、版本适用性和知识新鲜度。
- **Forkable runtime**：Agent 与 Computer 均可分叉，多个候选并行探索后再合并。并行规模的首要约束不是启动多少 Agent，而是能否判断各候选是否真正改善目标。
- **分层验证**：Build / Type Error 易于机器判定；用户价值、转化和付费则需要产品遥测与业务结果。没有可信 Outcome Oracle 时，长程、多 Agent 自动化难以可靠扩张。
- **Model portability**：通过任务路由、Eval Set、A/B Testing 与小模型微调分配推理成本；避免把 Harness 过度优化到单一模型家族，保留快速适配能力。

**综合判断**：Harness 的优化目标不是让模型在固定工具链里表现得更像某个特定模型，而是提供可分叉、可观察、可验证且能适应模型变化的运行环境。Lovable 的描述属于公司自述，未公开完整 trace、eval set 或 100-Agent 并行任务的成功率；不应把能力案例当作通用吞吐基准。

## Reference Harness：Stirrup 与评测可比性的边界（2026-12）

[[20261204-latentspace-artificial-analysis-v5]]（44:16–44:29）中，Artificial Analysis 表示多个、但并非全部评测使用 Stirrup，并将其作为尽量少带立场的 reference harness。其[公开仓库](https://github.com/ArtificialAnalysis/Stirrup)将 Stirrup 定义为轻量、可定制的 Agent 构建框架，包含代码执行、MCP、上下文管理、文档输入输出和多 Provider 支持，采用 MIT License。

这里必须区分两种评测：

- **固定 reference harness 比模型**：控制运行框架、工具与预算，减少 runner variance，观察模型在共同环境中的相对表现。
- **生产 Harness 比完整系统**：模型与实际部署的上下文、工具、权限、记忆、重试、监控和治理策略共同运行，衡量用户真正得到的结果。

前者更接近模型能力对照，后者更接近企业采购决策。固定 Harness 的分数不能自动迁移到 Claude Code、Codex 或企业自研 Harness；生产系统的成绩也不能在缺少交叉实验时全部归因于模型。

Artificial Analysis 的官方 AA-Briefcase 方法说明其使用 Stirrup 在 E2B sandbox 中执行任务，最多 500 turns，禁用互联网并限制模型使用提供的资料。该配置是具体 benchmark contract，不代表所有评测都采用相同工具、预算或 Harness 功能。

**实践要求**：报告模型结果时同时记录 Harness 版本、工具集、权限、上下文、effort、turn/token 预算、网络边界和评分器；需要区分模型比较与系统比较时，分别设计固定 Harness 对照和生产 Harness 对照。若要归因 Harness 的作用，采用交叉实验或单层消融，不凭两套不同系统的总分推断单组件因果。


## Browser Use 1.0：持久 REPL 与工具面收敛（2026-11）

[[20261120-browser-use-browser-use-1-0]] 将 24 个浏览器动作收敛为一个持久 Python REPL，并暴露 raw Chrome DevTools Protocol（CDP）。Agent 不再只能从预定义动作菜单中选项，而是能用代码组合浏览器原语；团队仍保留无法由模型从现有原语重建的 helper，因此这不是“零工具”，而是把工具抽象压缩到更通用的执行接口。

作者报告的实验包括：32 个 helper 在 7 项任务、约 50 分钟观察后删除 16 个、增加 4 个；199 条 benchmark trace 中有 12,976 次代码调用、触达约 47 种 CDP 命令。1.0 的 BU Bench v2.1 成绩比 0.x 高 14–33 分、成本低 2.7–5.2 倍，但每模型只有一次运行且默认配置同时变化，不能将差异全部归因于工具数下降。

**Harness 设计判断**：
- 如果模型已有通用原语，优先提供清晰操作意图与受控执行环境，让模型按任务写代码；不要为每个可重写动作都新增工具 schema。
- 如果模型缺少原语、需要额外特权能力或无法稳定重建，再提供专用工具。文章的 hCaptcha 小样本中，提示方案 0/3、专用工具 6/6，说明专用工具仍有价值。
- raw CDP 提高表达力，也扩大了执行权限：网络拦截、脚本控制和页面私有 API 访问要求隔离浏览器会话、限制域名与凭据、记录高权限操作，并将不可逆副作用置于明确授权边界内。

**证据边界**：benchmark、trace 和成本数据来自 Browser Use 自身；单次运行、任务样本和默认配置变化限制因果归因。不要把“工具更少”直接等同于“更可靠”，应按真实任务成功率、成本、权限风险和模型实际 helper 使用率评估。

## Gemini 4：生产 Harness 与模型后训练的双向反馈（2026-12）

[[20261201-latentspace-gemini4-post-training-harness]]（18:04–22:21）记录 DeepMind 后训练团队与 Antigravity 产品团队的协作：生产 Harness 改进后，训练环境尝试同步适配；内部候选模型使用反馈又推动模型迭代。受访者同时强调外部工具兼容性，主持人指出联合优化可能牺牲其他 Harness 的表现。这是公司研发机制描述，非独立对照实验。

**综合判断**：生产环境匹配和跨 Harness 迁移需要同时验收。固定 Harness 比较模型、固定模型比较 Harness、联合版本比较完整系统，并在独立外部组合验证泛化；记录工具契约、权限、上下文、版本、终态、成本及人工修复。联合更新后的性能变化不能直接归因于模型或 Harness 单方。这与固定模型参数、自动搜索外层运行环境的 [[Meta-Harness-Optimization]] 不同。保留生产安全不变量，不因训练环境一致而扩大授权。

## Harness 是可进化对象，但数据遗漏与行为错误应分开诊断（2026-11）

[[20261113-oreilly-what-makes-agent-self-evolving]]（「Evaluation」「Harness modules」）指出自进化 Agent 在模型权重不变时仍可改进**指令、记忆、工具和外部运行逻辑**。作者以餐厅预算为例：如果预算没进入上下文，优化指令无效；如果 Agent 已得到预算但反复忘记筛选，才可能需要修改策略或 Tool Use；如果成功预约却误报告失败，则问题可能落在 Completion Detection。

- **判断（综合）**：`input/context correctness → decision/action correctness → observation correctness → completion proof` 应分别找证据并定位模块。与前文 Anthropic 的 Event Inbox/Timers/Memory/Permissions/Outbox 是两种**正交划分**：前者是可修改的任务能力模块，后者是跨 Run 的运行时可靠性和权限原语。
- **证据**：[[20261113-oreilly-what-makes-agent-self-evolving]] 的五模块解释；[ModularRSI](https://arxiv.org/abs/2609.14857)。
- **边界**：可以改 Prompt/Memory 不意味着 Agent 具有自行改写权限、审计/发布规则的权力；每个受控更改仍需独立回归和人工/策略准入。



## Clay：工作流生成与任务执行分层，内外 Harness 共享领域原语（2026-11）

[[20261126-latentspace-clay-jeff-barg-gtm-agents]]（17:34–27:43、42:17–54:28）记录 Clay 从单元格 Claygents 与早期 Sculptor 工具循环，转向基于 Pi、云沙箱、CLI 的编码式 Harness。Claygents 处理单个任务，Sculptor 生成并协调工作流；Audiences 供给第一方领域上下文，BullMQ 等运行基础设施承担部分持久执行。作者希望外部 Claude Code 与自家 Agent 使用 Clay 能得到近似结果，访谈时称两类入口的使用比例比预期更接近 50/50，但未公开分母。

- **综合判断**：将语义规划、可组合领域接口与确定性任务执行分层；共享授权、状态与回执，不让原生和外部 Harness 重复建设业务能力。常规分类与复杂编排按实际质量、成本、权限分层路由；任务并发受租户公平、限流和恢复约束。
- **证据**：[[20261126-latentspace-clay-jeff-barg-gtm-agents]]（24:54–27:43、32:40–36:59、42:17–54:28）。
- **边界**：相近使用比例不等于质量平权；编码式 Harness 的表达力不证明 CLI 总优于 MCP，也不能替代授权、幂等和资源隔离。部分新架构仍待广泛上线。

## Anthropic Always-on Agent：Model Loop 之外的五个持久运行时原语（2026-11）

[[20261113-anthropic-building-always-on-agents]]（原文「The cycle behind the always-on agent / The core primitives」）指出 Always-on 不代表模型进程持续推理，而是 **event → brief run/session → durable writeback → sleep** 的重复循环，外围含 **Event Inbox、Timers、Memory、Permissions、Outbox**。只有 Agent loop 不足以支撑跨 run 状态、通知、授权和崩溃恢复。

- **判断（综合）**：把 `event`、`run`、`session` 和 `memory` 分成不同对象；Inbox 是待处理输入的事实源，Timer 记录尚未到期的意图，Memory 只留无法重查的任务进度/用户规则，Permissions 负责延期批准，Outbox 负责必要的通知与发送失败恢复。这是运行时职责划分，**不要求部署五个新微服务**。
- **工程边界**：原文强调同一 inbox 同时一个 active worker，属于 **partition-level mutual exclusion**，不是整个平台禁止多 Worker。文章未提供跨表事务、Exactly-once 外部副作用、生产级可靠性指标；这些仍需要 CAS/幂等/失效注入。
- **证据**：[[20261113-anthropic-building-always-on-agents]]（Event inbox、Timers、Memory、Permissions、Outbox、How everything fits together）。



## 生产级 Harness 的核心不是 Loop 代码行数，而是系统上下文与可靠执行（2026-11）

[[20261108-latentspace-stanford-ai-native-engineering-mihail-eric]]（**24:04–38:15、1:05:24–1:12:37**）以 Stanford 的简化编码 Agent（约 200 行可演示核心调用循环）区分教学与生产环境。大型仓库需要 `research → alternatives → plan` 的上下文流、对子 Agent 的定向信息供给、清晰的真实运行环境；旧聊天意见不得被当成长期的架构决策。Mihail 对企业运行时的提醒是：CI/CD、依赖、构建、服务拓扑、旧文档和真实数据平面不可靠时，额外增加 Agent 只会扩大问题。

- **判断（综合）**：`Agent loop` 是基本交互原语；Harness 的工程价值由受保护的配置、可复查历史意图、最小权限、数据隔离、测试/回执与回滚共同决定。与同页 Tulsee Doshi 对旧 Skill/Harness 重测的建议相容：精简冗余 Prompt，不取消治理基础设施。
- **证据**：[[20261108-latentspace-stanford-ai-native-engineering-mihail-eric]]（上述时间段）；Monaco [工作区一手工程说明](https://www.monaco.com/blog/agent-developer-workspaces)。
- **边界**：200 行是原理教学，不是生产 Agent 的充分实现。各组织的 Context 与 Harness 取舍需固定任务做真实对照，不能从单一公司的架构外推最优性。



## 新模型能力可能使旧 Harness 成为限制，但治理不变量不能被一并撤销（2026-11）

[[20261108-lenny-tulsee-doshi-frontier-model-pm]]（用户原始 Transcript L510–L540）中，Tulsee Doshi 将 Harness 定义为围绕模型的 system instructions、tools、skills 和 context，并建议随着模型能力升级**持续重新测试**原有优化结构。她提出的风险是：为旧模型弱点建立的复杂外层脚手架可能对更强模型产生不必要的约束；这是一项待以真实基准验证的工程假说，而非“能力越强就越不用 Harness”的定律。

- **可执行的检验（跨来源综合）**：固定任务集、模型版本、工具权限及成本预算，比较 `base model + minimal harness` 与 `base model + existing harness` 的任务成功、长轨迹、延迟、token、错误回退；只有在完整业务质量和授权约束均不降级时，才删除确实冗余的非必要 Prompt/Skills。
- **保留边界**：Claim/Complete 真实性、最小权限、审计、来源证据、发布 ACK、跨系统状态回读及受保护的 test oracle 是系统职责，不会因为模型变强就自动无用。
- **证据**：[[20261108-lenny-tulsee-doshi-frontier-model-pm]]（L510–L540）结合本页既有 [[Agent-Orchestration]]、[[Policy-as-Code-for-Agent-Governance]] 和 [[Agent-Verification]] 的原则；原文只支持“持续重测”，不直接证明移除后的效果。



> [!definition] 定义
> **Agent Harness** 是包装 LLM 的完整软件基础设施——编排循环、工具、记忆、上下文管理、状态持久化、错误处理和护栏，将无状态 LLM 转变为有状态的 Agent。Addy Osmani (2026) 总结公式：**coding agent = AI model(s) + harness**。

## 核心区分：Agent vs Harness

Agent 是**涌现行为**——用户交互的目标导向、工具使用、自我纠正实体。Harness 是**产生该行为的机器**。当有人说"我构建了一个 Agent"，实际意思是他们构建了一个 harness 并指向一个模型。

LangChain 的 Vivek Trivedy 公式：**"If you're not the model, you're the harness."**

## Scaffold vs Harness：细粒度区分

HuggingFace（2026）对术语做了更细的拆分，以解决 ICLR 2026 后社区对 harness/scaffold 含义不收敛的困惑：

| 组件 | 定义 | 类比 |
|------|------|------|
| **Scaffold**（脚手架） | 行为定义层：系统提示、工具描述、输出解析、上下文管理——模型"看到"和"依据"的一切 | 剧本：演员按此表演 |
| **Harness**（harness，细粒度） | 执行层：调用模型、处理工具调用、决定何时停止——让 Agent "跑起来"的循环 | 导演：控制何时开拍、何时喊停 |

**两种用法并存**:
- **广义**: Harness = 模型之外的一切（Claude Code 官方文档："Claude Code serves as the agentic harness around Claude"）
- **细粒度**: Scaffold（行为定义）+ Harness（执行循环）分离，在训练管线中尤为重要——训练时 scaffold 定义 agent 如何行为，harness 管理 rollout 和梯度更新

**实践意义**: 当只关注推理侧时，广义用法足够。当需要独立推理行为（scaffold）和执行（harness）时——例如训练管线中 scaffold 不变但 harness 管理并行 rollout——区分才有价值。

## Von Neumann 类比

Beren Millidge (2023) 的精确类比：

| 计算机组件 | Agent 对应 |
|-----------|-----------|
| CPU | 原始 LLM |
| RAM（快速但有限） | 上下文窗口 |
| 磁盘（大但慢） | 外部数据库 |
| 设备驱动 | 工具集成 |
| 操作系统 | **Harness** |

> "We have reinvented the Von Neumann architecture" — Beren Millidge

## 长周期 Agent Harness 设计（Anthropic, 2026-06）

Anthropic 的 Justin Young 在 Claude Agent SDK 上实验了跨多个 context window 的长周期 Agent，发现了两个核心失败模式：

1. **One-shotting**：Agent 试图一次做太多，在半实现状态下耗尽 context，下个 session 的 Agent 必须猜测之前发生了什么
2. **Premature Declaration of Victory**：看到部分进展就宣布任务完成

解决方案是双 Agent 分工：

- **Initializer Agent**：首次运行时设置环境——`init.sh` 脚本、`claude-progress.txt` 进度文件、200+ feature 的 JSON 列表（所有 feature 初始标记为 `passes: false`）
- **Coding Agent**：每次只做一个 feature，完成后必须 git commit + 写 progress 更新。每次 session 启动时先读 git log 和 progress 文件获取上下文

关键设计决策：
- 使用 JSON 格式（而非 Markdown）存储 feature 列表——模型更不容易不恰当地修改 JSON 文件
- 强措辞指令："It is unacceptable to remove or edit tests"
- 显式要求使用浏览器自动化工具（Puppeteer MCP）做端到端测试——Agent 默认倾向于跳过验证
- Git 作为检查点机制：允许 Agent 回滚坏变更并恢复工作状态

这个案例提供了与 [[Thin-Harness-Fat-Skills]] 相关的设计实例，不证明薄 Harness 普遍最优。该案例以环境初始化、结构化 artifact 与增量约束维护跨会话进展；具体任务仍可能需要其他状态、授权或验证机制。

## 2026-09 补充：Harness 也控制证据入口与组织记忆

四篇新材料把 Harness 的边界从“包裹模型的运行时”推进到三个相互连接的层面：

- ByteByteGo 说明 embedding、chunk、metadata、版本和 reranker 决定哪些证据有机会进入上下文；更强的生成模型不能保证恢复缺失证据；可通过额外检索或澄清补足。
- Meta 的 Organizational Second Brain 把组织知识、专家 recipes、依赖图、评估和专家反馈编排成可审计的知识运行时，并通过回归测试让纠正产生持久收益。
- Google 的 harness 实践把 sandbox、失败日志回送、测试节点和 kill switch 组合成可停止的 repair loop；Challenge 案例则展示了双向 MCP、事件并行、统一验证和分层路由等可组合模式。

综合判断：Agent Harness 不只是让模型“能调用工具”，而是规定它能看到哪些证据、能触碰哪些状态、如何从失败中恢复，以及哪些结果才允许离开系统。

## Harness 是评测对象与归因的控制变量（2026-10 / 2026-12）

最初经 [[20261025-state-of-ai-report-2026]]（PDF 第8页/slide 7）认识到 Harness 的影响；现回溯一手论文 [[20260507-zhang-harness-aware-agent-evaluation]]（§4.2 Table 2、Appendix B/E）。固定 100 个 SWE-bench Verified 分层任务、三模型×三 Harness、每格两次运行。GLM-5.1 的通过率从 52.5% 升至 65.5%，其余两个模型均 +8.5 个百分点。根据表内 9 格重新计算平均 Harness 方差 18.48、模型方差 2.37（百分点平方），比值 7.796875；9 个模型对/配置对组合有 6 次严格排名反转。年度报告与论文是同一证据链。

- **归因（综合）**：比较模型时锁定并披露 Harness；比较生产 Agent 时评价完整 model×harness×环境；研究 Harness 时固定模型或使用至少 2×2 交叉对照，单组件归因另做消融。披露 ETCSOVG（Execution、Tool、Context、Scheduling、Observability、Verification、Governance）只是配置清单，不要求新增架构层。
- **闭环诊断**：作者提出 Stability、Context Drift、Control Lag，建议记录异常恢复率、任务相关上下文留存及异常检测到纠正信号送达的步数。它们未在网格实验中量化；诊断共变不等于因果。详见 [[Verifiable-Agent-Engineering]]。
- **边界与反例**：H2 的模型间方差 1.17，小于 H1 的 1.72，H3 则增至 4.22 pp²。较强控制既可吸收模型差异，也可暴露它；选取的模型/配置/任务集决定方差范围，7.8 不是普适常数。固定步数不等于固定成本，强 Harness 不总是便宜或最优。原文为预印本，尚无本库独立运行复现。

## Harness 作为生产安全控制平面：Brain / Hands 分离（Anthropic，2026-10）

[[20261027-latent-space-anthropic-brain-hands]] 给出了 Harness 边界的一个生产级安全实例：**Agent 的 reasoning/state loop（brain）与代码执行环境（hands）不必共置在同一个 sandbox。** Anthropic 嘉宾描述其 managed-agent harness 运行在 durable server，sandbox/container 只在需要执行时按需创建；Agent state 也独立保存。最初这一结构主要解决启动延迟与 sandbox 失效导致整个 Agent 一起死亡的问题，但随后显现出更强的安全价值（Transcript 1:03:28–1:05:15）。

更关键的是权限并不跟着模型一起进入 execution environment：长期 credential 存在独立 vault，Agent 只看到 placeholder；真正 secret 在请求 egress 时由 proxy 注入。sandbox 还能配置 domain allowlist 或完全禁网（1:05:15–1:07:50）。

~~~text
model + durable harness/state    <- control plane
             |
             v
      ephemeral sandbox          <- execution plane
             |
             v
   egress / auth proxy ---------- secret vault
             |
             v
      approved external target
~~~

**判断**：Harness 的系统责任不仅是“让模型调用工具”，还包括把 **reasoning、execution、credentials、network authority** 放进不同信任域。模型能力越强，越不能把这些外部安全语义简单训练进模型后删除；它们属于可审计、可撤回的 deterministic control plane。

- **证据**：[[20261027-latent-space-anthropic-brain-hands]]（1:03:28–1:07:50；19:45–22:01）。
- **边界**：这是 Anthropic 自身 managed-agent 架构的一手描述，并非独立安全审计；proxy、vault、授权传播和 allowlist 配置本身仍是高价值攻击面。详见 [[Agent-Containment]] 与 [[Long-Lived-Credential-Risk]]。

## Harness 作为能力孵化层：边界会向模型内部移动（2026-09）

Runway 的 video agent 提供了软件 coding agent 之外的一条独立证据：当前系统仍由 LLM 在外部 orchestrate image/video models 与工作流工具，但 Anastasis Germanidis 预期部分规划、剪辑和生成流程会逐渐进入 omni model，并把这一现象概括为“能力先由 harness 做出来，随后成为模型的一部分”（[[20260925-latentspace-runway-world-models]]，01:11:41–01:23:12）。

**判断**：Harness 不只是固定的运行时外壳，也可以是**能力原型层 / curriculum discovery layer**。当外部 orchestration 反复证明某种任务结构有效，它就可能成为后续训练、post-training 或统一模型吸收的候选；模型能力增强后，Harness 的价值不会归零，而是继续上移到新的边界。
- **证据**：[[20260925-latentspace-runway-world-models]]；访谈以 reasoning chain 与 multi-shot video workflow 为例，描述显式 scaffold/orchestration 先出现、随后部分行为被模型原生学习的演化路径。
- **边界**：**可内化的是能力模式，不是所有系统责任。** 权限、审计、工具访问、确定性验证、状态持久化、成本控制和安全边界具有外部系统语义，即使模型更强也不能仅靠训练“吸收”后删除。

这给 Harness Engineering 增加了一个时间维度：

~~~text
外部 harness 发现/验证任务结构
        ↓
高频稳定模式进入训练或 post-training
        ↓
部分能力成为模型原生行为
        ↓
harness 上移，负责新的工具、状态、验证和治理边界
~~~

因此，判断一个 harness 组件是否“技术债”，不能只问模型以后会不会更强，还要问：**它承担的是可学习的认知模式，还是必须独立存在的系统约束？**

## 安全自动化中的 Harness：判断与执行分离（2026-09）

GitHub Security Lab 的 Fuzzing Taskflow（[[20260924-github-security-lab-ai-fuzzing-taskflow]]）提供了一个高风险技术域的 Harness 实例：LLM 负责选择 fuzz target、设计 harness、判断 coverage gap 的下一步；MCP tools 负责运行 fuzzer、编译、读取 coverage 与保存 crash；跨阶段状态落在 SQLite，而不是只存在模型上下文里。

**判断**：高自治 Harness 的关键不是让模型拥有更多原始执行自由，而是把系统拆成：

```text
LLM judgment
    ↓
窄的可审计执行 primitives
    ↓
外部持久状态
    ↓
客观反馈 / stop condition
    ↓
高语义风险结果再交人类复核
```

这个结构同时降低了上下文依赖和执行面的不可见性。文章中的 coverage plateau 是外部停止条件；漏洞 verdict / patch 标记为 review required，则把不可可靠自动判定的语义边界留给人。

- **证据**：[[20260924-github-security-lab-ai-fuzzing-taskflow]]，“The architecture in one minute”“The coverage-feedback loop”“Triage and vulnerability reports”。
- **边界**：当前实现仍可能运行由模型选择的 host build/fuzzing command；作者因此要求 disposable environment。**工具封装不等于 containment**，仍需 sandbox / least privilege。

### Domain threat model 也可以成为 Harness（2026-10 补充）

后续 Android 审计实践（[[20260928-github-android-ai-security-agent]]）把同一 Taskflow Agent 从 coverage loop 推到逻辑漏洞搜索：先枚举并分类 mobile entry points，再把 Android 特有的 vulnerability classes 与组件上下文喂给后续阶段；同时组合 strict checklist-style prompt、broad exploratory prompt 与 repeated runs。

**判断**：Agent Harness 不只规定模型“能调用什么工具”，还可以把专家的 **attack-surface decomposition、domain taxonomy 与 search policy** 编译成可执行结构。对高专业度探索任务，一个有价值的 harness 形态是：

~~~text
raw code / repository
    ↓
domain-specific entry-point inventory
    ↓
known-class coverage + open-ended search
    ↓
candidate findings
    ↓
evidence escalation / expert adjudication
~~~

这里 strict 与 broad 两条路径不是互相替代：前者减少已知类别漏检，后者保留跨组件发现空间；多次运行则用搜索冗余对冲模型非确定性。**系统可以允许 discovery path 多样化，但要让最终 evidence gate 更严格。**

- **证据**：[[20260928-github-android-ai-security-agent]]，“Creating targeted audit taskflows for Android apps”。
- **边界**：来源没有报告 strict/broad branch 的独立贡献、run 数的边际收益或 false-negative denominator；因此只能支持这种 harness 结构具有实际产出，不能量化它相对单 prompt 或人工审计的增益。

## Model × Harness 协同与事件驱动 Runtime（2026-09）

OpenAI DevDay 后的 Computer Use / API 访谈（[[20260930-latentspace-devday-2026]]）把 Harness 的作用推进到两个更硬的层面。

第一，Ari Weinstein 明确表示 OpenAI 的 Computer Use 模型会在其发行中的 harness 上训练，因此 model 与 harness 不是完全可交换的两层；特定 representation、tool surface、action substrate 和 recovery loop 可能直接进入训练分布。Computer Use 的近期进步也同时来自模型更会重试/调试，以及 harness 引入 accessibility、DOM、Playwright 与生成代码等多种执行路径。

第二，API runtime 正从同步 turn loop 走向异步、双向、事件驱动：async function calling 允许模型在工具运行时继续工作，mid-turn steering 允许工具结果或新指令在 reasoning 中途进入，WebSockets 则承担持续双向通道。与此同时，长寿命 thread 需要 cache pre-warming、长 cache window 与 compaction 共同维持状态和成本。

**判断**：生产 Agent Harness 的竞争力越来越来自 **model-training interface × runtime scheduling × context lifecycle** 的协同设计，而不是单独堆更多工具。Harness 既是模型能力的使用环境，也可能成为能力训练分布的一部分。

- **证据**：[[20260930-latentspace-devday-2026]]（00:05:20–00:12:02；00:16:03–00:23:21；00:32:35–00:38:56）。
- **边界**：官方 harness 的协同优势来自 OpenAI 一手陈述，来源没有提供同模型在第三方 harness 上的系统对照；平台化也可能提高切换成本，因此不能推出“官方 harness 总是更优”。

Decisions API 又展示了另一类 Harness primitive：高频局部判断可以用受约束、并行、低 time-to-first-decision 的 serving path 处理，而把长程 reasoning 留给更强模型。初版仍使用 Luna 权重，因此这里更准确的稳定抽象是 **decision-serving primitive**，而不是断言出现了新的 foundation-model 范式。

## Harness 作为组合泛化器：RLM 的计算归纳偏置（2026-10）

Alex Zhang 对 [[Recursive-Language-Model|Recursive Language Model（RLM）]] 的定义补充了 Harness 的另一条设计轴。主流 coding-agent harness 常把完整工具轨迹持续追加到主模型上下文，即 **trajectory as a prompt**；RLM 则把原始上下文外置为可寻址状态，让模型以代码作为主要控制语言，程序化切分问题、调用 subagent、聚合结果，必要时递归调用自身（[[20261002-latentspace-rlm-alex-zhang]]，transcript 00:31:01–00:49:15，“Why Claude Code, Codex, and Pi Are So Similar”至“Long Context, Composition, and Locally In-Distribution Tasks”）。

访谈中最值得沉淀的不是“递归”这个动作，而是 **Harness 可以规定模型采用什么计算结构**。Zhang 报告，在若干训练任务中，检索、聚合、数学和写作等表面不同的问题会收敛为相似的高层程序；在短任务学到的策略还可以迁移到更长任务。RLM 将这种目标描述为 **locally in-distribution**：整个问题可以是 OOD，但每个局部模型调用尽量保持在模型熟悉的分布内。

> **判断（综合判断）**：Harness 不只是模型外的运行时，也可以成为一种 **计算归纳偏置（computational inductive bias）**。真正有结构差异的 Harness，可能通过 state representation、decomposition language、subagent topology 和 aggregation program 改变模型可学习、可泛化的任务形态。
>
> **证据**：[[20261002-latentspace-rlm-alex-zhang]]（transcript 00:36:42–00:44:23，“Harnesses as Compositional Generalizers”；00:31:01–00:36:41，“Why Claude Code, Codex, and Pi Are So Similar”；00:44:24–00:49:15，RLM 定义与 locally in-distribution 讨论）；第一作者对 RLM 训练现象、trajectory-as-a-prompt 与 locally in-distribution 的说明。
>
> **边界**：访谈没有给出完整 benchmark、方差和失败分布；“8–30× 更长任务”等数字应视为作者报告的特定实验结果。局部调用处于训练分布内也不保证 decomposition、共享状态和最终 aggregation 正确。

这一视角还把 Model / Harness 边界变成可研究对象：如果某些高层程序长期稳定，它们可能被 post-training 吸收为模型原生能力；但权限、审计、真实工具执行、持久状态、成本控制和确定性验证仍具有外部系统语义，不应因为模型更强就默认内化。

## 通用执行 Harness 与领域控制层的产品分工（2026-10）

Cresta 的 Conductor 展示了一种垂直 Agent builder 的分层实践（[[20261005-claude-cresta-agent-builder]]）：Claude Agent SDK 作为通用执行 Harness，承担上下文收集、工具调用及代码编写/运行；CX-specific control plane 则将对话数据、领域规则、工作流、evals、runtime、可观测性和反馈接到其上。

**判断（综合判断）**：当底层通用 Harness 已能可靠执行多步开发任务时，垂直产品可把差异化投资集中在领域证据、业务规则、风险边界和迭代评估。历史对话能帮助提出“何处需确定性、何处可灵活”的候选边界，但不能单独证明规则完备；固定任务回归还应检查结果、执行路径、产物质量与资源使用，并在模型或框架更新时复跑。
- **证据**：[[20261005-claude-cresta-agent-builder]]， “Building Conductor on the Claude Agent SDK”“Making the important decisions easier”“How Cresta evaluates Conductor”。
- **边界**：这是 Anthropic 发布的单一厂商案例，没有独立对照或评估数据；Cresta 所称早期用例初始部署时间约减半是自报结果，不能当作普遍效果。文中虽列出资源评估维度，却没有给出成本数值。

## Physical Agent Harness：把小时级 workflow 与毫秒级控制分层（2026-10）

Dyna Robotics 的 Dyna-2 访谈（[[20261014-latentspace-dyna-world-action-model]]）把 Harness 从软件工具编排推进到物理世界的**时间尺度分层**。World Action Model 负责连续、高频、低层的动作轨迹；但完整洗衣流程还需要判断“哪一步完成了”“设备正在等待什么”“等待期间是否应去做别的任务”“何时恢复某个流程”。Dyna 因此在低层模型外放置高层 agentic harness，用它组合技能和管理长时程状态。

~~~text
hour-scale goal / workflow state
          ↓
planner / agent harness
          ↓ select & sequence skills
World Action Model
          ↓ continuous trajectory
physical environment
          ↓ observation / completion / failure
replan / continue
~~~

**判断**：Physical Agent 的 Harness 可以被理解为 **temporal abstraction layer**。它把小时级决策从 10–20 Hz 量级的连续控制中剥离，让不同时间尺度各自由更适合的组件承担。把所有 long-horizon cognition 都训练进低层 policy，在当前系统中既样本低效，也难以调试与验证。

这也给“长时程自治”增加了一个重要边界：hour-long autonomy 不是 foundation model 单项能力，而是 **model + harness + sensors + hardware + execution feedback + recovery** 的系统属性。真实环境不会像软件工具一样稳定等待；硬件过热、执行器漂移、传感器缺失和物理时延都会直接进入 Agent loop。

Dyna 的任务适配流程进一步显示 physical harness 与 verification 是同一闭环：收集少量机器人示范 → fine-tune → 真机 rollout → 观察失败 → 定向补数据 → 再运行。此时真实硬件既是执行环境也是最终 oracle，而硬件吞吐反过来限制研究吞吐。

- **证据**：[[20261014-latentspace-dyna-world-action-model]]（Transcript L260-L316、L400-L440）。访谈明确区分低层连续轨迹与高层 workflow reasoning，并以洗衣机等待/切换步骤说明高层 harness 的必要性。
- **边界**：这是 Dyna 的系统设计与一手部署经验，不证明所有 robotics stack 都应采用同样的层级边界；未来更强的 end-to-end policy 可能吸收部分 sequencing，但安全、状态、恢复和真实硬件约束仍具有外部系统语义。

## 非工程流程中的 Harness：GitHub Marketing Ops（2026-09）

GitHub APAC 的活动自动化显示，Harness 可以包住一个营销运营流程，而不只包住 LLM 调用：Issue form 定义输入，Issue 保存状态与审计历史，label 提供事件入口，Actions/平台 API 或 CLI 负责确定性执行，`AGENTS.md` 与 `SKILL.md` 提供规则和市场化能力，人负责决定与 sign off。

这组设计把 Copilot 放在“理解对话、起草计划”的位置，把可重复的副作用留在可审查的执行系统中。`DRY_RUN` 是回滚前的演练开关；测试、PR/CODEOWNERS、secret scanning 和数据政策约束变更；定时 workflow 还必须对失败发出可见信号。文章记录的五天静默失败说明：Harness 的 observability 不是附加监控，而是自动化流程的组成部分。

> **判断（综合判断）**：面向组织工作的 Harness，核心边界是“模型提出候选动作，系统控制状态变化与权限，人类承担关键决策”；把确定性约束留在模型外，通常比把整条流程交给模型更容易验证。
>
> **证据**：GitHub 案例使用 Issue、label、Actions、runbook、Skills、dry-run 和人工 sign off 串联活动全生命周期（见 [[20260911-github-marketing-ops-as-code]]）。
>
> **边界**：这是单一厂商、单一营销团队的案例；其效果和安全性依赖 API/CLI 的能力、权限隔离、数据政策与监控实现，不能仅由“代码化”标签推出。

## 平台化 Harness：Habitat 的“少做”与集中控制（2026-09）

OpenAI 的 Habitat 展示了更靠近基础设施的一种 Harness：产品团队不直接管理底层数据库，而是通过服务层获得受限的 object/edge API；服务统一处理路由、访问控制、审计、可观测性、容量和数据安全。复杂查询不扩散到在线热路径，而通过 CDC 流向隔离的 Rockset 视图。

这个系统的关键不是“能力最多”，而是“默认工作量可预测”。OpenAI 通过 loop delay、CPU profiling 和线上实验定位 Statsig 配置抖动、LIFO 连接池反馈回路等尾延迟问题，再用 jitter、FIFO、Envoy/Istio 和受限接口拆除它们。Python 先承担快速交付，Rust 后来承担大部分生产流量，Agent 参与降低了重写成本，但边界、验证、流量切换和回滚仍由工程系统与人决定。

> **判断（综合判断）**：当 Agent 或产品调用者的自由度会把不可控成本传给共享后端时，Harness 应把高风险表达力收窄为少量可审计原语，并为例外能力设置隔离出口；“少做”本身是一种规模化能力。
>
> **证据**：Habitat 的受限 NoSQL API、CDC→Rockset 逃生舱、集中安全控制，以及从 Python 到 Rust 的渐进迁移（见 [[20260911-openai-habitat-storage-scaling]]）。
>
> **边界**：这是 OpenAI 自述的单个平台案例；接口约束的收益取决于 workload、SLO、数据库能力与组织边界，不能推出所有系统都应服务化或改用 Rust。

## 三层工程

| 层级 | 范围 |
|------|------|
| **Prompt Engineering** | 设计模型接收的指令 |
| **Context Engineering** | 管理模型看到什么、何时看到 |
| **Harness Engineering** | 以上两者 + 完整应用基础设施 |

Harness 不只是 prompt 的包装，而是支持任务执行、状态与反馈的外部机制集合。

## 12 类候选组件（综合分类，非最低配置）

### 1. 编排循环 (Orchestration Loop)

心跳。实现 Thought-Action-Observation (TAO) 循环，也称 ReAct 循环：组装 prompt → 调用 LLM → 解析输出 → 执行工具调用 → 反馈结果 → 重复。

Anthropic 称其运行时为"dumb loop"——这是对某类简化运行时的描述；外部确定性逻辑、检索、规划和验证同样可以承担任务计算。

### 2. 工具层 (Tools)

Agent 的手。定义为 schema（名称、描述、参数类型）注入 LLM 上下文。处理：注册、schema 验证、参数提取、沙箱执行、结果捕获、格式化为 LLM 可读的观察。

### 3. 记忆 (Memory)

多时间尺度运作：
- **短期记忆**：单次会话内的对话历史
- **长期记忆**：跨会话持久化（[[CLAUDE-md|CLAUDE.md]] / MEMORY.md、JSON Stores、Sessions）

Claude Code 三级层次：轻量索引（~150 字符/条目，始终加载）→ 详细主题文件（按需加载）→ 原始记录（仅通过搜索访问）。关键原则：**Agent 将自己的记忆视为"提示"，行动前验证实际状态。**

### 4. 上下文管理 (Context Management)

核心问题：**[[Context-Rot|上下文腐烂（Context Rot）]]**——上下文长度、位置、任务和模型共同影响表现；特定位置效应不能外推固定30%下降。详见已校准的 [[Context-Rot]]。

生产策略：
- **压缩 (Compaction)**：接近限制时总结对话历史
- **观察掩码 (Observation Masking)**：隐藏旧工具输出，保留工具调用可见
- **即时检索 (JIT Retrieval)**：维护轻量标识符，动态加载数据
- **上下文重置 (Context Reset)**：对于超长任务，销毁当前会话并根据紧凑的“移交文件（Hand-off file）”重建新鲜上下文（Anthropic 模式）。
- **子 Agent 委派**：每个子 Agent 广泛探索但仅返回 1,000-2,000 token 摘要

目标：找到**最小的高信号 token 集合**，最大化期望结果的可能性。

### 5. Prompt 构建 (Prompt Construction)

分层组装：系统 prompt → 工具定义 → 记忆文件 → 对话历史 → 当前用户消息。

Codex 官方文档所述 AGENTS.md 发现/合并是项目指引机制，默认累计32 KiB、可配置；Prompting Guide 说明指引注入为 user-role 消息。不能据此构造通用的工具定义/消息权限优先级栈。详见 [[AGENTS-md]]（2026-11-28核对官方文档）。

### 6. 输出解析 (Output Parsing)

现代 harness 依赖原生 tool calling，模型返回结构化 tool_calls 对象。检查工具调用、输出类型和任务状态；无工具调用不等于任务完成（还可能需要追问、失败恢复、继续或独立验收）。

### 7. 状态管理 (State Management)

LangGraph：类型化字典流过图节点，super-step 边界检查点。Claude Code：**git commits 作为检查点，进度文件作为结构化草稿本。**

### 8. 错误处理 (Error Handling)

若十步在此前均成功的条件下每步成功概率均为0.99，且全步成功才算完成，则端到端约90.4%；实际任务需估计条件概率、重试与恢复，不能固定套用。

四种错误类型：瞬态（退避重试）、LLM 可恢复（返回错误作为 ToolMessage）、用户可修复（中断等待人工）、意外（上报调试）。Stripe 生产 harness 限制重试不超过两次。

### 9. 护栏与安全 (Guardrails & Safety)

三级：输入护栏、输出护栏、工具护栏。"绊线"机制触发时立即停止 Agent。

Anthropic 架构分离：模型决定尝试什么，工具系统决定允许什么。Claude Code 独立门控 ~40 个离散工具能力。

### 10. 验证循环 (Verification Loops)

区分玩具 demo 与生产 Agent 的关键。三种方式：基于规则的反馈（测试/linter/类型检查器）、视觉反馈（Playwright 截图）、LLM-as-Judge（单独子 Agent 评估输出）。

Boris Cherny：**给模型验证自身工作的方式，质量提升 2-3x。** 在生物学等高精度领域，这层演化为**[[Deterministic-Retrieval|确定性检索层]]**（如 gget-virus），将混乱的界面操作转化为机器可验证的可靠步骤（Anthropic, 2026）。

### 11. 子 Agent 编排 (Subagent Orchestration)

Claude Code 三种执行模型：Fork（父上下文字节级复制）、Teammate（独立终端窗格 + 文件邮箱通信）、Worktree（独立 git worktree + 隔离分支）。

### 12. 安全执行环境 (Sandboxed Execution)

安全隔离与实际执行权限取决于工具和运行时；读写并发需按一致性、资源冲突和事务边界设计。

## 7 个架构决策

### 1. 单 Agent vs 多 Agent

Anthropic 和 OpenAI 都说：先最大化单 Agent。多 Agent 增加开销（额外 LLM 调用、上下文丢失）。优先使用足够简单的架构；是否拆分按任务独立性、上下文、权限隔离、质量和成本测量，而非固定工具数量。

Hao 好聊趋势的 multi-agent 组织病文章补充了第二个理由：多 Agent 不只是增加工程开销，也会引入 [[Multi-Agent-System-Pathology|组织病理]]。harness 可以治理动作、权限和上下文，但如果 Agent 需要彼此讨论、形成共识或接受不可见编排，还会出现从众、责任稀释和 [[Agent-Dissociation|内态解离]] 这类更深问题。

### 2. ReAct vs Plan-and-Execute

ReAct 每步交织推理和行动（灵活但每步成本高）。Plan-and-Execute 分离规划与执行。LLMCompiler 报告比顺序 ReAct **快 3.6x。**

### 3. 上下文窗口管理策略

五种生产方案：基于时间的清除、对话总结、观察掩码、结构化笔记、子 Agent 委派。ACON 研究通过优先推理痕迹而非原始工具输出，实现 **26-54% token 减少同时保持 95%+ 准确率。**

### 4. 验证循环设计

计算验证提供可复现的判定，但其可靠性依赖测试规格、oracle、输入与覆盖，不能等同完整 ground truth。推理验证（LLM-as-Judge）捕获语义问题但增加延迟。Martin Fowler 框架：**guides（前馈，行动前引导）vs sensors（反馈，行动后观察）。**

生产级 harness 的问题不只是“有没有 sensor”，而是 sensor 是否分布在正确时间尺度、是否会给 Agent 太多噪声，以及反馈文本本身是否足够可执行。

### 5. 权限与安全架构

权限、可用性和延迟应分别测量；最小权限、短期授权与可程序化策略可能同时减少等待和风险，不是必然二选一。

### 6. 工具作用域策略

更多工具往往意味着更差的性能。Vercel 从 v0 中**移除 80% 工具**后效果更好。Claude Code 通过懒加载实现 **95% 上下文缩减。** 原则：暴露当前步骤所需的最小工具集。

### 7. Harness 厚度

多少逻辑放在 harness 中 vs 模型中。Anthropic 押注薄 harness + 模型改进。图框架押注显式控制。Anthropic 定期从 Claude Code 的 harness 中删除规划步骤，因为新模型版本内化了该能力。

IBM Research 的 [[Agent-Logic|agent logic]] 给这个问题增加了企业侧边界：在强结构工作流中，harness 不应只做模型调用和工具循环，还应承载知识图谱、程序分析、策略执行、图遍历和验证逻辑。判断标准不是”harness 越厚越好”，而是稳定、可验证、低熵的企业约束应留在模型外，开放、语义、跨上下文的部分才交给 LLM。

[[NLAH|Natural-Language Agent Harnesses (NLAH)]] 提出了另一种可能：把驾驭策略从代码中外置为可执行的自然语言文档。论文v2 Table 5在Basic条件逐项添加模块：文件状态在SWE/OSWorld均有正增益，多候选搜索分别−1.6/+2.8个百分点，压缩−1.0/−8.3；只说明该配置的条件增量，不能推出普遍优劣。详见 [[NLAH]]。

## 脚手架隐喻

建筑脚手架是临时基础设施，使工人能够到达无法触及的楼层。它不做建筑工作，但没有它工人到不了高层。该隐喻仅适用于可替代的认知辅助。随着模型改进应重测并删除无净收益的脚手架；授权、审计、持久状态和验收等外部责任仍需实现。

Manus 在六个月内重建了五次，每次重写都移除了复杂性。复杂工具定义变成通用 shell 执行。"管理 Agent"变成简单的结构化交接。

**共进化原则**：模型现在在训练时将特定 harness 纳入循环。Claude Code 的模型学会了使用它被训练的特定 harness。更改工具实现可能因这种紧密耦合而降低性能。

**面向未来的测试**：固定任务、风险、资源预算与评测合同，对不同模型及机制组合比较质量、成本、恢复和安全；不能用性能单指标证明设计正确。

## Harness 即平台：Cursor Automations 与 SDK

Cursor 2026 春季报告揭示了 harness 演化的下一个阶段：**从开发者工具变成可编程平台**。

- **Cursor Automations**: 自动化工作流（安全审查为首个强用例），采用增长迅速
- **SDK runs**: 将 Cursor 的 agent 基础设施作为可编程平台，按公司自定义方式构建和维护软件
- **平台化信号**: harness 不再只是单个开发者的编码助手，而是整个团队的软件构建系统
- **HaaS (Harness-as-a-Service)**: 从构建底层 API 转向构建 Harness 运行时 API。开发者不再从零构建循环，而是基于成熟的 Harness SDK 进行场景化配置。

> [!tip] 演化路径
> 单 Agent harness → 多 Agent harness → 自动化 harness → harness 即平台（SDK + Automations） → HaaS (Harness-as-a-Service)

## Microsoft Foundry 五层生产架构（2026-07）

Microsoft Core AI VP Marco Casalaina 描述了生产级 Agent Harness 的五层架构：

| 层级 | 功能 | Microsoft 实现 |
|------|------|---------------|
| **Inference** | 统一模型接口，模型可替换 | 支持 11,000+ 模型（OpenAI/Anthropic/xAI/DeepSeek/MAI） |
| **Agent Runtime** | 编排循环、工具调用、对话状态 | 框架中立（LangChain/LangGraph/CrewAI 可互换） |
| **Observability** | 跨项目 fleet 可见性、健康评分、drift 检测 | Foundry Control Plane → Azure Monitor |
| **Identity** | Agent 作为独立 principal 的身份和审计 | Entra 扩展（目录条目、角色分配、邮箱） |
| **Context** | 多源检索 + 行动面 | 四个 IQ 服务通过 MCP 调用 |

关键架构模式：[[Retrieval-as-a-Subagent]]（上下文层）、[[Distinct-Principal-Identity]]（身份层）、[[Rubric-Based-Evaluation]]（评估层）。

核心判断：**"The harness matters as much as the model"**——Claude Opus 4.8 发布后，GitHub Copilot CLI 团队必须重新调优 harness 并重新运行评估才能上线。

## 关键数据点

以下除明确标注本轮核对者外，均为既有材料中的历史案例数字；未重核原实验、版本或榜单，不用作当前选型阈值。不同实验的分母、指标、基准与任务不可混用。

- LangChain 仅改变 harness（同一模型、同一权重）就从 Top 30 外跃升至 TerminalBench 2.0 第 5 名
- 独立研究项目通过让 LLM 自身优化 harness 实现 76.4% 通过率，超越手工设计系统
- Vercel 移除 80% 工具后效果更好
- Claude Code 通过懒加载实现 95% 上下文缩减
- LLMCompiler 比顺序 ReAct 快 3.6x
- ACON 实现 26-54% token 减少，保持 95%+ 准确率
- 十步条件成功率均为99%且必须全部成功时，数学示例约90.4%，非实测
- 验证循环使质量提升 2-3x（Boris Cherny）
- Claude Code 独立门控 ~40 个离散工具能力
- Cursor Automations 采用增长迅速，安全审查为首个强自动化用例；SDK runs 展示 harness 向可编程平台的演化（Cursor, 2026 春季）
- Cursor 持续改进 agent harness 以优化跨模型和提供商的 token 缓存（Cursor, 2026 春季）
- Anthropic VirBench（120个查询）：无专用工具六个系统平均准确率范围16.9%–91.3%；加工具后均超过90%，GPT-5.5最高99.7%。两端点不是同一系统配对改善；[原文](https://www.anthropic.com/research/agents-in-biology)（2026-11-28核对）。
- Manus 六个月内重建五次

## 前提与局限性

- Harness 有效性高度依赖具体模型——更换 harness 可能只是针对特定 benchmark 优化，而非通用能力提升
- "薄 harness"假设模型能持续内化当前 harness 功能，但新能力可能只是增加新的复杂性维度
- 共进化原则暗示模型和 harness 的锁定效应——更换 harness 可能改变性能；是否需要训练应通过实际回归判断
- 12 组件框架是对多个框架的综合抽象，实际实现中组件边界可能模糊
- 大部分数据来自框架自述（Anthropic、OpenAI、LangChain），独立验证有限

## 关联概念

- [[Harness-Engineering|Harness Engineering]] — Agent Harness 的工程实践视角，强调团队如何构建和维护 harness
- [[Context-Engineering|Context Engineering]] — Harness 的第 4 和第 5 组件，管理模型看到什么
- [[Agent-Orchestration|Agent Orchestration]] — Harness 的第 1 和第 11 组件，管理多 Agent 协作
- [[Agent-Loops|Agent Loops]] — Harness 心跳，TAO/ReAct 循环的调度范式
- [[Multi-Layer-Memory|Multi-Layer Memory]] — Harness 第 3 组件，多时间尺度记忆系统
- [[Agent-Workflow-Patterns|Agent Workflow Patterns]] — Harness 架构模式集合
- [[ACI-Agent-Computer-Interface|ACI]] — 工具层的接口设计原则
- [[Building-Effective-Agents|Building Effective Agents]] — Anthropic 的 harness 构建指南
- [[Agentic-Engineering|Agentic Engineering]] — 在 harness 之上实现的工程范式
- [[Agentic-Workflow-Token-Efficiency|Agentic Workflow Token Efficiency]] — 上下文管理策略的 token 优化
- [[Multi-Agent-System-Pathology]] — 多 Agent harness 成功后暴露的群体认知和组织治理风险
- [[Agent-Infra]] — Agent Harness 概念在生态层面的扩展，从单个 harness 到整个 Agent 基础设施层
- [[Agent-Logic]] — 企业级 harness 中运行在模型外的工作流专用逻辑层
- [[Context-Rot]] — Harness 必须应对的上下文衰减现象
- [[Ralph-Loops]] — 实现长程任务的一种 Harness 循环技术
- [[HaaS-Harness-as-a-Service]] — Harness 的交付与平台化范式
- [[AGENTS-md]] — Harness 的核心配置与约束文件规范
- [[Deterministic-Retrieval]] — 在特定领域 Harness 中至关重要的确定性感知层
- [[NLAH]] — 将驾驭策略从代码中外置为自然语言文档的新范式
- [[Sleep-Token]] — Harness 基础设施使能的离线 Token 产出模式
- [[Constraint-Infrastructure]] — Harness 方法论的基础设施化落地，将约束原则映射为可编程的平台能力
- [[Code-Cleanliness-Agent-Footprint]] — 代码整洁度作为 harness 运行的"地形复杂度"维度

## 四层循环堆叠模型（2026-06 更新）

LangChain（Vivek Trivedy）提出的四层模型是 Agent Harness 的分析框架，不是最优结构：

### 四层结构

| 层级 | 功能 | 必要性 |
|------|------|--------|
| **Agent loop** | 基础循环：感知-思考-行动 | 必须 |
| **Verification** | 验证层：检查输出是否正确 | 必须 |
| **Event-driven** | 事件驱动：处理外部事件和中断 | 可选 |
| **Hill climbing** | 自我改进：从错误中学习并优化 | 可选 |

### 关键洞察

1. **Verification 是必须的，其他层是可选的**：没有验证的 Agent 是危险的——它可能自信地输出错误结果
2. **验证深度取决于风险等级**：可用失败后果、检测难度、影响范围及发生概率进行风险分类；未定义量纲与权重时不能视为量化公式
3. **四层模型是工具箱，不是最优结构**：每层可选，根据场景决定
4. **企业需要标准化验证策略**：预定义风险等级 + 标准化流程 + 异常处理

### 验证深度框架

| 风险等级 | 失败成本 | 检测难度 | 影响范围 | 验证深度 |
|---------|---------|---------|---------|---------|
| 低风险 | 可逆 | 显性 | 局部 | 基本验证（编译/测试） |
| 中风险 | 部分可逆 | 中等 | 多个系统 | 标准验证 + 人工审查 |
| 高风险 | 不可逆 | 隐性 | 全局 | 深度验证 + 多层检查 + 事后审计 |

### Harness-Bench 测试结果

- 配置级差异导致 23.8 分的性能差距
- 可观测性是关键因素
- 简单循环 + 良好提示可能就够了（Simon Willison 视角）

## 大规模 Agent 重写中的 Harness 结构（2026-10）

Prime Agent 将迁移任务编排成有限状态机：Planner 固化 feature 规格、旧版 TypeScript 行为和 parity verifier；Implementer 在专属 worktree 并行实现；独立 Reviewer 对 PR 做对抗检查；Verifier 在 fresh sandbox 编译并运行 parity/tests。root agent 负责任务拓扑、调度与合并，不写产品代码。性能优化则把 baseline 与候选变更放到同一 sandbox 交替测量，并以 parity 为合并条件（[[20261025-prime-agent-rust-rewrite]]，“Orchestration of Finite State Machines”“Hillclimbing performance”）。

**判断**：当实现可以大规模并行生成时，Harness 的关键价值是把任务规格、依赖、状态转换、独立验证器与失败返工路径显式化；并行吞吐必须受这些契约约束。

- **证据**：[[20261025-prime-agent-rust-rewrite]]；厂商披露的 Prime Agent Rust 迁移流程。
- **边界**：该流程依赖可执行的旧实现作为 ground truth；作者也报告 parity 覆盖外的问题由 dogfood 和内部日常使用发现，后续仍有数周人工定向、审查和修复。厂商案例不证明同一并发规模适用于缺少行为 oracle 的任务。

## Personal Bot 作为轻量入口，路由到专业 Harness（2026-12）

[[20261203-latentspace-grok-bot-1-0]]（38:44–45:46）将 Grok Bot 描述为相对轻量的 Harness：接收自然语言意图、汇聚个人/团队上下文、调用 Skills，并把重型编码任务交给 Cursor Cloud Agents。受访者称每个 Bot 有自己的云端计算机、Linux VM、终端和浏览器；官方 [Grok Bot 1.0 发布说明](https://x.ai/news/grok-bot-1-0)确认了浏览器及复杂任务能力，但本轮未独立验证 VM 的隔离、资源边界和全部插件兼容性。

**综合判断**：可将产品入口与执行 Harness 分开：入口负责意图澄清、上下文检索、路由和结果沟通；专业 Harness 负责领域工具、状态管理、验证和失败恢复。一个轻量个人 Agent 可以成为多个专业 Agent 的前门，不必复制所有执行能力。模型进步可能减少临时 Prompt/Skill 脚手架，但身份、权限、隔离、审计和责任边界不是可随模型升级一并删除的“能力补丁”。与 [[Personal-AI-Assistant]]、[[Human-Agent-Teams]] 互补。

## 模型升级与长时自治：重新分配 Harness 职责（2026-12）

[[20261216-claude-dev-rethinking-claude-code-best-practices]] 提醒：模型能力提升后，Harness 不应继续堆积旧模型需要的目录说明、逐步提示和全大写强调；但长时间无人监督会提高权限、隔离和验证的重要性。模型负责目标理解与规划，Harness/环境负责拒绝不可接受动作、限制凭据和网络范围，测试/CI 负责独立验收。应定期验证旧规则是否仍然有用，而不是无差别删除所有规则。

[[20261217-databricks-omnigent-software-factories]] 展示跨 Harness 的工厂运行方式：Orchestrator-worker、Fan-out 和 Long-lived specialist 各自适用于不同工作形态；独立 worktree/sandbox、显式 workflow、状态看板与跨 Harness memory 共同支撑规模化执行。跨 Harness memory 的价值在于共享可迁移经验，不意味着所有 Agent 应共享身份、权限或业务状态。厂商报告的通过率、Token 和 PR 数字需按其内部口径理解，不能外推为普遍效果。
