---
type: topic
title: Agentic Engineering Patterns
description: "Simon Willison 的 Agentic Engineering 指南系列，定义 AI 编程代理时代的工程范式"
created: 2026-04-10
updated: 2026-12-29
evidence_level: medium
claim_type: mixed
tags:
  - ai-agent
  - coding-agents
  - best-practices
related_entities:
  - '[[Agentic-Engineering]]'
  - '[[Coding-Agents]]'
  - '[[Code-Execution]]'
  - '[[Compound-Engineering]]'
  - '[[Dominator-Analysis]]'
  - '[[Simon-Willison]]'
  - '[[Technical-Debt-Avoidance]]'
  - '[[Vibe-Coding]]'
  - '[[Harness-Engineering]]'
  - '[[Agent-Harness]]'
  - '[[Agent-Legibility]]'
  - '[[AI-First]]'
  - '[[Agentic-Workflow-Token-Efficiency]]'
  - '[[Laziness-Virtue]]'
  - '[[AI-Lacks-Laziness]]'
  - '[[AI-Restraint]]'
  - '[[YAGNI]]'
  - '[[ITBench]]'
  - "[[Plan-as-Agent-Checkpoint]]"
  - "[[Human-Signal]]"
  - "[[20260611-openai-harness-engineering]]"
  - "[[Skill-Internalization]]"
  - "[[AI-Native-Engineering-Org]]"
  - "[[Intelligence-Premium]]"
  - "[[Agent-Optimized-CLI]]"
  - "[[ALIGN-Framework]]"
  - "[[Agent-Environment-Misalignment]]"
source_raw:
  - "[[20261208-x-poteto-software-factory-concrete-techniques]]"
  - "[[20261129-lenny-simon-willison-coding-is-solved]]"
  - "[[20261108-latentspace-stanford-ai-native-engineering-mihail-eric]]"
  - "[[20261015-meta-forum-ai-native-engineering]]"
  - "[[20261008-claude-effective-agent-automations]]"
  - "[[20261008-google-aqua-production-agent-quality]]"
  - "[[20261013-oreilly-when-architecture-decisions-actually-apply.md]]"
  - "[[20261013-pydantic-the-code-is-the-graph.md]]"
  - "[[20261013-google-gemini-4-argon-adk-python-optimization.md]]"
  - '[[What is agentic engineering? - Agentic Engineering Patterns]]'
  - '[[20260410-code-is-cheap]]'
  - '[[20260410-hoard-things-you-know]]'
  - '[[20260410-better-code]]'
  - '[[20260410-anti-patterns]]'
  - '[[20260413-why-ai-first-strategy-wrong]]'
  - "[[Validating agentic behavior when “correct” isn’t deterministic]]"
  - "[[The Anatomy of an Agent Harness]]"
  - "[[Improving token efficiency in GitHub Agentic Workflows]]"
  - "[[20260414-martin-fowler-fragments]]"
  - "[[Agent pull requests are everywhere. Here's how to review them.]]"
  - "[[The PR you would have opened yourself]]"
  - "[[ITBench-AA Frontier Models Score Below 50% on the First Benchmark for Agentic Enterprise IT Tasks — by Artificial Analysis and IBM]]"
  - "[[Coding agents in the social sciences]]"
  - "[[Using LLMs to secure source code]]"
  - "[[Every Agentic Engineering Hack I Know (June 2026)]]"
  - "[[20260601-mercado-libre-github-copilot]]"
  - "[[Running an AI-native engineering org]]"
  - "[[Open and closed models are on different exponentials]]"
  - "[[Designing the hf CLI as an agent-optimized way to work with the Hub]]"
---

# Agentic Engineering Patterns

## Lauren：把 Software Factory 标签还原成七层可执行工程机制（2026-12）

[[20261208-x-poteto-software-factory-concrete-techniques]] 将 Agent 开发环境拆成 **Codebase shape → Static analysis → Testing → Formal methods → Runtime verification → Feedback loop → Agent judgment**。工程师应让不合法状态难以表达、过期模式难以复制、机器可判定故障可重跑和拒绝；剩余不可机械判定的目标、例外和审查用规则/Skills 交给 Agent，但要实证评测。对应 12 月 4 日的 [[20261204-x-poteto-agent-instructions-ablation]]，这篇补足了代码结构、AST codemod、形式化方法、生产模拟/回放、mutation testing 等具体工具，而不是第二份独立的性能实验证据。

**判断（综合）**：将反复提醒 Agent 的规则迁入由代码仓库或可信运行环境执行的约束，是改善可复现性的一条工程路径；把规则写进代码不等于规则正确。应先复现失败、定义受保护的不变量及负例，再做最小可执行检查，并以 CI、真实环境和独立验收检验。**证据边界**：作者声称改善 Token 效率和避免 vendor lock-in，但原帖没有给出对照基准；系统总成本、误报率、规则维护和安全独立性必须另测。“less unit tests”只是作者主张，不代表单元测试应普遍弱化。


## 从代码生成到可观测闭环：Willison 的个人实践（2026-11）

- **判断（综合）**：可自动化的工程单元正在从单次代码生成扩展到目标明确、工具可用、反馈可观测的迭代循环。工程师的杠杆来自知道什么可行、选择任务与反馈环境、界定终止条件，并校验现实结果；循环次数或持续时间本身不是成功标准。
  - **证据**：[[20261129-lenny-simon-willison-coding-is-solved]]（访谈中五台设备定位报警声的案例，约 1.5 小时、报告定位约 40 cm；另一游戏案例约 12 小时、模拟约 1,000 场战斗，作者主观评价更有趣）；[[20260410-code-is-cheap]]（代码生成成本与工程成本的区别）；[[20261015-meta-forum-ai-native-engineering]]（运行状态感知和隔离验证）。后两来源支撑相邻机制，不是对该访谈实验结果的独立复现。
  - **边界**：定位与游戏分别依赖真实传感反馈和代理指标；模拟结果不能替代独立用户体验。访谈的个人效率、自报模型能力与游戏效果未独立复现，不外推为所有工程任务均可自治完成。
- **判断（综合）**：安全修复也必须区分候选发现、有效性分诊、修复验证、发布和实际部署状态；只有风险暴露得到核验才算闭环。
  - **证据**：[[20261129-lenny-simon-willison-coding-is-solved]]（受访者报告一次发布修复约 13 个安全问题，并指出大量已部署设备的更新困难）。
  - **边界**：提示注入抵抗能力改善不是权限隔离或安全证明；不将访谈转述的行业事件及模型版本视作独立已核实事实。参见 [[Agent-Security]]。


## Stanford CS146S：从 Coding Agent 演示迈向真实工程能力（2026-11）

[[20261108-latentspace-stanford-ai-native-engineering-mihail-eric]]（访谈 **00:51–24:04、32:18–46:42、1:41:22–2:00:37**）对比 Stanford CS146S 的 2025/2026 两次课程：早期练习已可被 Agent 一次性完成，2026 年改为从真实开源仓库中发现任务、提出变更，由实际维护者反馈是否值得合并；课程继续教授 Agent loop、Context Engineering、Skills、Spec、CI/CodeReview、安全、背景 Agent 和 Software Factory。其前提是传统编程/算法基础，**不是 AI 替代计算机科学教育**。

- **判断（综合）**：AI-Native 工程能力的强信号是需求意图、架构研究、备选方案、受控实现、独立验证、维护者批准与长周期可维护性，而不是生成代码行数。长代码库推荐 `research → alternatives → human decision → plan/spec → implementation → verification`。
- **证据**：[[20261108-latentspace-stanford-ai-native-engineering-mihail-eric]]；[CS146S 官网](https://themodernsoftware.dev/) 确认课程方向及先修条件。
- **边界**：2026 课程当时刚开始，尚无充分学期成果和学生工作表现统计；“初级工程师需接近高级工程师水平”是受访者观点，而非可观测劳动力市场基准。软件工厂趋于自主也是方向预测，未实证普适。



## Meta Forum：让 Agent 能看环境，并用独立验证收敛循环（2026-10）

[[20261015-meta-forum-ai-native-engineering]] 给出两项不同于“只改 Prompt”的工程模式。其一，用模拟器 live view hierarchy、目标 view 路径和直接查询真实状态的工具替代对 UI 的猜测；其二，使用共享代码库的独立 sandbox build flavor，通过插件/socket 架构使原型代码被生产构建**彻底排除**，而非只通过 feature flag 隐藏。

- **判断（跨来源综合）**：可靠的 coding agent Harness 至少应有实际状态感知、可重复运行的行为检查、与生产隔离的试验面，以及人类的终态审查。把“写完/编译通过”当完成会把瓶颈转移到人工返工。
- **证据**：[[20261015-meta-forum-ai-native-engineering]]（「Adapting the Environment to the Models」「Finding Real Bugs With AI Stress Testing」）。团队用滚动、媒体加载和频繁导航的可复现场景发现并验证内存问题，生产反馈调查仍由工程师区分 bug 与有意取舍。
- **与规则验证对照**：[[20261015-tessl-repo-verifiers]] 提供 diff 范围内的 repo 语义规则检查；Meta 的 UI navigation、构建隔离、压力测试和生产反馈调查属于更宽的运行/行为验证。两者互补，**不是两个独立的 Meta 成效证据**。
- **边界**：Meta 的案例不证明所有平台都能采用该插件/socket 架构；sandbox build isolation 不涵盖所有身份和网络权限。其性能改善是团队自报，未提供可复现的公开样本。



## 定时执行内环：游标、显式读源失败和发送确认（2026-10）

[[20261008-claude-effective-agent-automations]] 用 Claude Managed Agents 的 Daily Brief 参考实现总结六个可靠性原则：每来源 bookmark 而不是固定窗口；上游失败保留游标并通知；发送前复核最新事实；目标端 ACK 后才推进 ledger/bookmark；每轮重新读取只读偏好；最小凭证和执行预算。

- **判断**：可靠定时 Agent 需要把读取进度、交付确认与可恢复状态分别记录，不允许因一次工具调用“已启动”而提前宣告成功。
- **证据**：[[20261008-claude-effective-agent-automations]]（Read from where you left off、Don't mistake a failed read for a quiet day、Confirm the post landed、Memory/Guardrails）。
- **边界**：是 Anthropic 托管平台的参考实现，并不自动证明跨工具幂等或能够原样用于 ChatGPT/n8n。

## 生产质量外环：故障簇必须回指原 Trace 和部署版本（2026-10）

[[20261008-google-aqua-production-agent-quality]] 中的 AQuA 设计在请求路径外抽样、评估、按失败机制聚类、验证原始 Trace、追踪持久化缺陷，并用对应 revision 的源码定位根因。Google 的 32-session 旅行 Agent 演示从 42 条 finding 得到 6 个经核验的问题簇，修改两处提示后在回放集将通过数从 5 提高到 13；未修复的工具契约问题继续保留。

- **判断**：生产 Agent 的外环应监控业务不变量和多轮约束保持，而不仅是 HTTP/工具调用成功；任何修复结论必须具备 source revision、证据轨迹、前后测试与失败保留。
- **证据**：[[20261008-google-aqua-production-agent-quality]]（Sweep and verify、Diagnose against deployed code、Revision 2、Findings you can trust）。
- **边界**：这是有限规模示例和静态 replay，不可代替动态外部状态下的故障恢复、随机生产样本与专家校准。



> **作者**：Simon Willison
> **定位**：识别能产生实际结果、且不会因工具进步而过时的模式

## 核心定义

**Agentic Engineering** 是使用 Coding Agents 辅助开发软件的实践。

### Agent 定义

> **Agents run tools in a loop to achieve a goal**

- 调用 LLM，传入 prompt 和工具定义
- 执行 LLM 请求的工具
- 将结果反馈给 LLM
- 循环直到目标达成

### Coding Agents

能**编写和执行代码**的 agents：

- Claude Code
- OpenAI Codex
- Gemini CLI

---

## 指南章节

### Principles（原则）

| 章节 | 核心观点 |
|------|---------|
| **What is agentic engineering** | Code Execution 是决定性能力 |
| **Writing code is cheap now** | 生成候选代码的边际成本下降；优质软件仍有验证、集成和维护成本 |
| **Hoard things you know** | 囤积可运行代码示例作为资产 |
| **AI should help produce better code** | 用助手预防技术债务 |
| **Anti-patterns** | 不要提交未审查的代码 |

### Working with Coding Agents

| 章节 | 核心观点 |
|------|---------|
| **Using Git** | Agent 深度理解 Git，可处理复杂操作 |
| **Subagents** | 并行代理处理独立任务 |

### Testing and QA

- Red/green TDD
- First run the tests
- Agentic manual testing
- **[[Dominator-Analysis|Dominator Analysis]] 轨迹验证**：在成功终点与 essential states 可定义、且执行状态可观察的任务中，将已确认成功轨迹构造成参考图，提取候选必经状态并容忍部分路径差异；它不是通用 Agent 行为验证器，也不能单独检查未建模副作用、权限违规或最终状态回退。
- **少量 trace 建模**：作者报告以 2–10 条已确认成功的执行轨迹构建参考图（作者称 ground truth），再用 PTA / Dominator Tree 提取候选必经状态。VS Code 自定义扩展测试中，PTA / Dominator Tree 四项指标均为 100%，CUA accuracy / precision / recall / F1 分别为 82.2% / 83.3% / 60.0% / 69.8%；69.8% 是 CUA 的 F1，不是 Agent 自评。另一项 Not a Bug 失败归因任务中，CUA F1 为 0%，Trust Layer 为 52.2%。这些均为作者报告的特定场景结果，样本量与独立划分未披露，未独立复算；参考图也不等于真实任务完整 ground truth。
- **来源**: [[Validating agentic behavior when “correct” isn’t deterministic|GitHub Blog: Validating Agentic Behavior]]

### Cost and Observability

- **[[Agentic-Workflow-Token-Efficiency|Token Efficiency]]**: 生产级 Agentic Workflow 不能只问“能否完成任务”，还要问每次自动触发是否在消耗不可见成本。
- **可优化系统**: GitHub 的实践显示，API 代理记录、每日 token 审计、MCP 工具裁剪和 CLI 替代，能把 Agent 工作流从黑盒花费变成可优化系统。
- **确定性前置**: 许多 agent turns 只是数据读取，不需要推理。把 PR diff、文件列表、issue 元数据等提前用 CLI 写入工作区，可以把确定性读取移出 LLM 循环。
- **[[Agent-Optimized-CLI|工具表面压缩]]**: Hugging Face 的 `hf` CLI 说明，Agent-native 工具界面本身就是工程模式。把输出格式、错误语义、下一步提示和常见工作流封装进 CLI，可以减少 Agent 为“怎么用工具”付出的推理。
- **Skill 作为命令地图**: auto-generated skill 不一定直接减少总 token，但能减少 Agent probing `--help` 的次数，把更多 token 花在执行任务而不是发现命令。
- **质量混淆**: token 下降不必然代表效率提升，也可能是工作做少了；需要同时看模型层级、工作负载、turn 数、工具完成率和结果质量。

---

## 核心洞察

### Code Execution 是关键

> [!important] 决定性能力
> 没有 Code Execution，LLM 输出价值有限。
> 有了 Code Execution，Agent 可以迭代出**可验证工作的软件**。

### 代码成本范式转变

```
传统：生产几百行代码需要一天
现在：编码代理降低候选代码的生成门槛，但实际成本仍取决于任务、工具、返工与验收
```

**影响**：
- 重估所有权衡决策
- 重新评估有证据支持的代码异味修复；避免为低成本生成而引入无必要的重构
- 异步代理后台重构

### 知识囤积

收集可运行代码示例的价值：

- 维护博客/TIL 记录解决方案
- GitHub repos 作为概念验证
- HTML tools 集合
- 用 prompt 指引 Agent 组合现有示例

### 复合工程

```
项目完成 → 回顾 → 记录有效做法 → 未来运行使用
```

小改进复合，编码助手意味着**可以兼得新功能 + 高质量**。

### 个人级 Agentic Engineering 操作系统

Matt Van Horn 的工作流把多个模式组装成个人级生产系统：

| 层 | 机制 | 作用 |
|----|------|------|
| 输入 | 语音、截图、issue、完整会议转写、最新研究 | 降低表达摩擦，保留原始上下文 |
| 规划 | [[Plan-as-Agent-Checkpoint|计划即 Agent 检查点]] | 外化目标、代码库模式、文件范围和验收标准 |
| 执行 | 四到六个并行会话，按任务分配不同模型 | 扩大执行吞吐 |
| 判断 | [[Human-Signal|Human Signal]] | 人类提供方向、品味、优先级和重定向 |
| 复利 | 笔记知识库、历史计划、Skill、CLI | 让一次工作降低下一次成本 |

这套系统的核心不是“无 IDE”或某个终端，而是任务状态、知识和重复做法都被外化为 Agent 可调用资产。

它也暴露了 Agentic Engineering 的风险边界。作者主张几乎不读计划并跳过权限确认，这能提高个人吞吐，但不能直接迁移到团队、生产环境或高风险系统。并行 Agent 越多，越需要权限隔离、验证证据、终止条件和人类责任。

### 从个人技巧到 AI 原生工程组织

[[Running an AI-native engineering org]] 把 Agentic Engineering 从个人工作流推进到组织层。Claude Code 团队的经验不是“所有人写更多代码”，而是代码生成便宜后，瓶颈迁移到 verification、code review、security 和 product taste。

这补充了一个组织级模式：

- 计划从六个月路线图转向 JIT planning、PR 讨论、原型和内部用户反馈。
- PM、工程、设计、内容边界变薄，但法律、安全、trust boundary 和产品判断仍需专家审查。
- 指标可以看 PR cycle time、onboarding ramp 和 AI-assisted commits，但最终仍要看质量、可靠性和产品问题是否被解决。

因此 [[AI-Native-Engineering-Org]] 是 Agentic Engineering 的组织化版本：AI 进入默认工作环境后，团队必须重写验证、计划、review 和责任机制。

### Coding agents 与智能溢价

[[Open and closed models are on different exponentials]] 从经济侧解释了为什么 coding agents 会成为闭源前沿模型的强市场。软件工程任务复杂、杠杆高、相对可验证，边际智能差异会直接改变返工量和完成概率。

这意味着 Agentic Engineering 的模型选择不能只看单次 API 成本。高价值 coding agent 工作流中，企业实际购买的是模型能力、工具链、harness、上下文和服务基础设施的组合。如果边际智能能显著降低失败率，[[Intelligence-Premium|智能溢价]] 就成立；如果任务稳定可验证且达到质量阈值，开源或专门化模型可能更优。

### AI 也需要懒惰和克制

[[20260414-martin-fowler-fragments]] 补充了一个反向原则：AI 不应把所有摩擦都解释为“需要生成更多代码”。Fowler 通过 [[YAGNI]] 经验提醒，很多好设计来自少做、晚做或不做。

[[Laziness-Virtue]] 在这里不是程序员笑话，而是质量控制机制：人类时间有限，所以会主动寻找更少代码、更低认知负担和更清楚抽象。[[AI-Lacks-Laziness]] 指出，LLM 默认没有这种未来维护痛感，容易把系统做大而不是做好。

同一组 fragments 也强调 [[AI-Restraint|克制]]：在错误代价不对称的场景里，正确行为可能是延迟行动、要求更多证据或转人工。Agentic Engineering 因此不只是让 agent 更能做事，也要设计 agent 何时不做。

---

## 与 Vibe Coding 的区别

| 维度 | Vibe Coding | Agentic Engineering |
|------|-------------|---------------------|
| 代码质量 | 原型级 | 生产级 |
| 审查程度 | 无 | 深度审查 |
| 验证方式 | 凭感觉 | 自动测试 |
| 目标 | 快速原型 | 可工作软件 |

> [!warning] 保持区分
> 不要把 Vibe Coding 扩展为"任何 LLM 生成代码"。
> 保持原意：**未经审查、原型质量的 LLM 生成代码**。

## Agent PR 的证据负担

Agentic Engineering 不能把生成成本下降变成 review 成本转嫁。[[Agent-PR-Review|Agent PR Review]] 和 [[Agent-Generated-PRs|Agent-Generated PRs]] 共同指向一个规则：AI 可以帮你更快产出 PR，但不能让维护者替你完成理解、验证和责任承担。

好的 Agent PR 至少要留下四类证据：

- 它为什么解决正确问题，而不是只解决表面 issue。
- 它如何被验证，包括测试、运行截图、数值对比或可复现实验。
- 它是否显式披露 agent-assisted，避免维护者误判上下文。
- 它是否足够小，能被人类在合理时间内审查。

这把 Agentic Engineering 与 Vibe Coding 再次区分开：前者降低生成摩擦，但提高证据标准；后者把“看起来能跑”当成完成。

---

## 相关主题

- [[Coding-Agents]] - 工具层面
- [[Agent-Workflow-Patterns]] - 架构模式
- [[ACI-Agent-Computer-Interface]] - 接口设计

## Agentic Engineering 到 Harness Engineering 的演进

| 阶段 | 核心问题 | 解决方案 | 来源 |
|------|---------|---------|------|
| **Agentic Engineering** | Agent 如何有效运行工具循环？ | Code Execution + TDD + Git Fluent | Simon Willison |
| **AI-First** | 如何围绕 AI 重建组织？ | 流程重设计 + 全职能 AI 原生 | CREAO / Peter Pang |
| **Harness Engineering** | 如何让 Agent 成为主要构建者？ | Monorepo + 自愈循环 + 6 阶段 CI/CD | OpenAI (2026.02) + CREAO |
| **Agent Harness** | Harness 的技术架构是什么？ | 12 组件 + 7 架构决策 + 脚手架隐喻 | Akshay Pachaar (综合分析) |

> [!quote] CREAO CTO Peter Pang
> "You build the system. The prompts are disposable."

## 参见

- Raj-Nandan-Sharma - AI Agent 实践文章作者
- [[Simon-Willison]] - Agentic Engineering 指南作者
- [[Technical-Debt-Avoidance]] - Agentic Engineering 核心模式：用助手预防技术债务
- [[Harness-Engineering]] - 让 Agent 成为主要构建者的完整系统框架
- [[Agent-Harness]] - Harness 的 12 组件 + 7 架构决策技术框架
- [[AI-First]] - 组织级 AI 优先范式
- [[Agentic-Workflow-Token-Efficiency]] - Agentic Workflow 的成本可观测与优化方法
- [[Agent-Optimized-CLI]] - 把 CLI 设计成 Agent 原语而非人类终端皮肤
- [[Laziness-Virtue]] - 用有限时间倒逼简化的工程美德
- [[AI-Lacks-Laziness]] - AI 默认缺少简化压力带来的质量风险
- [[Plan-as-Agent-Checkpoint]] - 让长任务跨会话恢复并围绕验收标准执行
- [[Human-Signal]] - 人类在并行 Agent 系统中提供方向、判断和终止信号
- [[Skill-Internalization]] - 将重复做法和优秀外部结构编译为可复用 Skill

---

> **来源**：Simon Willison, [Agentic Engineering Patterns Guide](https://simonwillison.net/guides/agentic-engineering-patterns/)
>
> **案例来源**：Peter Pang (CREAO CTO), [Why Your "AI-First" Strategy Is Probably Wrong](https://x.com/intuitiveml/status/2043545596699750791), 2026-04-13

---

### 长时 Agent 改造现有代码库：探索与筛选

Google 描述 Gemini 4 Argon 对约 205,000 行 ADK Python 代码库运行 11 小时：加入仓库 skills 与持续目标后，Agent 阅读 12 份规则、运行基准并提出六项优化；维护者最终合并两项、拒绝四项。报告的长会话 session preparation 开销下降约 40%，冷导入快 21%，但外部 session store 不适用部分优化，首个模型请求时间基本不变。此案例支持“Agent 扩大候选方案空间，维护者按公开 API、边缘情形、可读性和独立基准做减法”，而不是把长时无人值守运行等同于无人审查。

来源：[[20261013-google-gemini-4-argon-adk-python-optimization]]。

---

### 动态 Agent 工作流与普通代码表达

Pydantic 的观点文章主张以普通 Python 控制流表达 Agent 编排：函数、循环、异常和 `asyncio.gather` 能表示分支、重试与并发，避免 graph runtime 维护第二套状态表示。它指出并行分支若共同修改可快照状态，需要语义合并，而类型系统无法证明 reducer 的不变量。该论证是框架作者的设计立场，所谓“typed/snapshotted/parallel 三选二”是类比而非形式化定理；外部 durability engine、确定性回放与副作用边界仍不可省略。固定流程、显式状态机或审计要求更强的任务仍可能适合 graph runtime。

来源：[[20261013-pydantic-the-code-is-the-graph]]。

---

### 架构决策：相关性、适用性与执行强度

O’Reilly 文章区分了“检索到相关 ADR”与“该决定对当前 artifact 有权威性”，并把适用范围、生命周期和优先级视为判断条件。作者报告的小型实验中，架构敏感任务的首次合规从 15 次运行中的 6 次升至 10 次，但任务完成率基本不变；样本很小，宜作为机制线索。即使决定适用，也只有可由可观察证据稳定判断的禁令适合确定性阻断；更宽泛的正向架构方向应作为指导。阻断还需给出适用决策、scope 和触发证据，且不得将决策上下文误作扩大任务范围的授权。

来源：[[20261013-oreilly-when-architecture-decisions-actually-apply]]。
