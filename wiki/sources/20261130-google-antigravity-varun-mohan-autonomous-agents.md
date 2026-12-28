---
type: source-summary
title: "How agents are reshaping software engineering"
canonical_url: "https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/"
raw_state: full
raw_storage: r2
author: "Google; interviewee: Varun Mohan"
published: 2026-11-30
created: 2026-12-28
updated: 2026-12-28
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - agent-orchestration
  - agent-swarm
  - coding-agents
  - harness-engineering
source_locator:
  - "Interview: day-to-day shift from autocomplete/single-file interaction to repository-scale task delegation"
  - "Interview: Antigravity Plugin Marketplace (>50 developer tools, cloud services and MCP servers) and Remote Agents in cloud VMs"
  - "Interview: Gemini 4 Neon, Carbon, Hydrogen role differentiation"
  - "Interview: Orchestrator dynamically switches Carbon/Hydrogen; Terminal-Bench 4.0 performance claim"
  - "Interview: /swarm isolated workspaces and verifier agents"
  - "Interview: agent-verifiable codebases: fast deterministic tests, compiler/lint signals, isolated environments, reusable skills and living specs"
  - "Interview: Google internal adoption and five-week /swarm shaping period; Swarm UI"
  - "Interview: advice to delegate ambitious tasks with explicit verification"
---

# 自主 Agent 如何重塑软件工程：从代码补全到可验证的任务级交付

> [!info] 来源与证据边界
> 本文是 Google 对 Google Antigravity 负责人 Varun Mohan 的访谈，发表于 2026-11-30。内容同时包含工程实践观点、产品能力介绍和 Google 自述数据。有关 Orchestrator、模型能力、内部使用规模和性能数字均属于厂商陈述，不是独立第三方评测。完整访谈正文已归档至 Cloudflare R2。

## 1. 核心转变：工程师从逐行写代码转向定义和验收任务

早期 Coding Assistant 主要是单轮补全和短对话：开发者在单文件范围内提示模型，再手工串联每一步。自主 Agent 将工作单位提升到整个任务或仓库：工程师可以交付跨文件、跨步骤的目标，让 Subagents 处理检索、修改、测试等工作。

这不是简单地“少写代码”，而是工程师的主要控制点上移：
- 从逐行实现转向任务定义、范围拆分和架构判断；
- 从手工执行每个步骤转向授权 Agent 执行长链路工作；
- 从逐段检查代码转向审查可验证的最终结果；
- 从同步盯守转向异步监控与有条件介入。

Antigravity 的 Plugin Marketplace 据称可让 Agent 从 50 多种开发工具、云服务和 MCP Server 获取上下文；Remote Agents 则在云端 VM 独立执行重构或功能开发，用户可通过移动端或桌面浏览器异步查看进度，之后审查测试结果和 PR。

**本质判断**：自主性增加并不会消除工程管理，而是把管理重点从“每一步怎么做”转向“目标、权限、反馈回路和验收条件是否正确”。

## 2. 长任务中的动态模型路由：不是一次性选模型

访谈将 Antigravity 的模型分工描述为：
- **Gemini 4 Neon**：覆盖广泛代码库的日常主力；
- **Carbon**：承担最重的推理与验证；
- **Hydrogen**：快速执行，提供四档可调思考强度。

Mohan 批评一种静态路由方式：在第一轮提示时预测任务难度，然后整段会话锁定同一模型。长任务中的复杂度会变化，新依赖和意外摩擦可能在执行中出现，初始难度判断无法覆盖全程。

Antigravity 的 Orchestrator 据称可在同一任务内动态切换 Carbon 与 Hydrogen：Carbon 先梳理架构和规划，Hydrogen 执行编码、更新依赖和测试；遇到意外困难时，再由 Carbon 介入。

Google 给出的 Terminal-Bench 4.0 结果是：Orchestrator 达到接近 Carbon 的成功率，同时任务完成快 19%、配额消耗少 24%。**这应作为 Google 的产品性能主张记录**；访谈没有给出足以独立复算的完整实验设置、样本量、置信区间和基线细节，不能外推为通用收益。

### 关键架构含义

路由决策应能在执行中根据新证据更新，而不只是入口处做一次模型分类。路由对象也不必仅是“任务”，还可以是任务阶段、子问题、验证强度和异常恢复路径。

但动态路由必须保留可解释的升级条件、预算边界和回退机制，否则模型切换会增加状态复杂度与不可预测性。

## 3. Swarm：跨越单会话边界的并行协作

当任务超出单个 Session 的承载范围，例如涉及数十个文件的迁移，Antigravity 使用 `/swarm` 协调并行 Agent：
- Worker 在隔离工作区执行，降低编辑互相冲突的风险；
- Verifier Agent 运行测试并质疑代码差异；
- 可由 Carbon 负责架构和验证，较快模型并行完成常规修改。

Google 所描述的 Swarm UI 包含：
- 实时消息板；
- Agent roster；
- 可交互的 trajectory graph；
- 随时检查并引导任一 Agent 的能力。

Google 称，内部五周的多 Package 迁移和跨子系统根因调查测试直接影响了 `/swarm` 的设计；工程师不希望面对不透明的黑盒，因此产品增加可观察、可干预的界面。

**与 [[20261201-x-philipp-schmid-agent-swarms.md]] 的互证关系**：两篇材料都强调隔离 Worker、共享消息板和独立验证。Schmid 更偏概念模型和四组件归纳；Google 访谈补充了产品化的 Agent roster、轨迹可视化、运行时人工介入，以及 Swarm 在真实代码库中的形成背景。

## 4. Agent 可验证性：代码库需要为反馈回路而设计

Mohan 提出一个关键判断：Agent 的可靠性取决于它能够获得怎样的验证反馈。若测试套件需要 45 分钟才能运行，或本地环境脆弱，Agent 就很难有效自我纠错。

因此，面向 Agent 的代码库应强化以下基础设施：

| 工程能力 | 对 Agent 的作用 |
|---|---|
| 快速、确定性测试 | 缩短反馈周期，支持高频修正 |
| 清晰的 Compiler / Lint 信号 | 提供机器可判定的错误反馈 |
| 隔离测试环境 | 降低并行执行和测试污染 |
| 可复用 Skills | 将工具使用、领域流程和约束稳定提供给 Agent |
| Living Specs | 提供持续更新的需求、接口和行为上下文 |

这将“代码库质量”的评价维度扩展为：人类可维护性之外，还要考虑 Agent 能否理解、执行、验证和安全修改。

**重要区分**：可测试不等于正确。测试套件可能不完整、断言可能错误、规范可能过期。Agent 能快速通过测试，只能说明它满足了现有 Oracle（验收依据），不能自动证明业务意图正确。高影响变更仍需独立审查、外部证据和受保护的验收基线。

## 5. Benchmark 与真实生产工程之间的差距

访谈指出，传统 Coding Benchmark 通常是干净、封闭、无歧义的任务：一个孤立 Bug，加上一套预先写好的测试。

真实生产工程则包含：
- Diff 之外的隐式契约；
- 跨服务依赖；
- 大规模运行时的性能权衡；
- 不完整或含糊的需求；
- 需要判断何时应该澄清而不是继续执行的情况。

因此，Benchmark 成绩不足以代表 Agent 能否承担生产级工程任务。真正的评估需要将任务放进真实仓库和环境，检查行为保持、跨模块影响、回归、性能、权限边界以及人类介入成本。

Google 称超过 100,000 名员工每天使用 Antigravity 与 Gemini 4，并将大规模生产仓库中的内部使用视为产品验证场。该数字是 Google 的内部规模陈述，访谈未提供独立审计口径。

## 6. 工程师角色：架构、产品判断与验证结果审查

Mohan 认为，语法级编码不是软件工程的最终目标。工具处理重复样板和基础连接工作后，工程师可以将更多时间用于：
- 定义系统架构；
- 做产品判断；
- 拆解困难问题；
- 审查经过验证的结果。

对初次使用 Agent-first 工具的开发者，他建议不要只尝试小任务，而应给出有雄心的目标，同时明确提供验证产出的方式。其核心不是盲目放权，而是扩大任务规模的同时，确保模型能检查自己的结果。

## 7. 本库综合：从 Agentic Engineering 到 Agent-Ready Codebase

### 7.1 将“可验证性”提升为代码库的一等质量属性

代码库的 Agent Readiness 可以用一组可观察指标衡量：
- 测试执行时长、确定性、重试率和 Flaky Test 比例；
- 编译、Lint、类型检查是否能机器读取并定位；
- 测试环境是否隔离、可重复创建和销毁；
- 关键业务行为是否有 living spec 和明确 owner；
- Agent 能否通过 Skills 获得准确、最小且及时的仓库上下文；
- 验收 Oracle 是否受保护，是否能检测规范与实现同时漂移。

建议把这些指标纳入工程基线，而不是仅凭“Agent 能否写出代码”判断仓库是否适合 Agent。

### 7.2 动态模型路由应以阶段状态和异常信号为依据

静态路由只在任务复杂度稳定时足够。长任务可按阶段分配模型：规划/架构、常规实现、复杂问题处理、独立验证。但切换应由明确状态和证据触发，例如依赖复杂度上升、连续测试失败、计划偏离或高风险改动，而非无限制地升级模型。

### 7.3 Swarm 需要可观察性与人工控制面

Swarm UI 的价值不只是展示 Agent 数量，而是让操作者知道：
- 当前有哪些 Agent、各自 owner 和状态；
- 每个 Agent 正在执行什么、依据什么证据；
- 消息如何影响其他 Agent 的计划；
- 哪些变更已通过验证、哪些仍待处理；
- 操作者如何暂停、纠偏或撤销。

这与 [[Agent-Swarm]] 的共享消息板和独立 Verifier 架构形成补充：运行时可视化是治理界面，不能代替底层消息协议、权限隔离和独立验收。

### 7.4 异步执行要求更强的交付契约

Remote Agent 在用户离线时执行，必须有清晰的任务范围、可恢复状态、资源预算、超时和取消语义；PR 与测试报告应作为可审查交付物，而非仅报告“任务完成”。外部副作用和生产环境操作应保持独立授权。

### 7.5 生产级验收应超越测试通过

建议验收链至少区分：
1. 语法、类型、Lint 与构建；
2. 单元、集成和端到端测试；
3. 行为保持与跨模块契约；
4. 安全、权限、数据和副作用审查；
5. 独立 Verifier 对照原始目标复核；
6. 人类审查高风险决策与最终发布。

验证者应尽可能独立于产出者，且不能允许同一变更静默修改被用来证明正确性的测试 Oracle。

## 8. 关联知识

- [[Agentic-Engineering]]：工程师从编码执行转向任务定义、架构判断和结果验收。
- [[Agent-Harness]] / [[Harness-Engineering]]：测试、Skills、环境、工具和反馈回路构成 Agent 的工程 Harness。
- [[Agent-Orchestration]]：动态模型路由和任务内重新规划。
- [[Agent-Swarm]]：跨 Session 并行执行、隔离工作区、消息板和 Verifier。
- [[Agent-Verification]]：验证独立性、Oracle 保护与多层验收。
- [[Coding-Agents]]：从代码补全到仓库级自主执行。
- [[Agent-Observability]]：Agent roster、trajectory graph 和可干预运行状态。
- [[TDD-for-Agents]]：快速、确定性测试与自我纠错反馈回路。

**综合判断**：自主 Agent 并没有降低软件工程对严谨性的要求，而是把严谨性从人类逐步执行的流程，迁移到任务契约、模型路由、仓库可验证性、隔离执行和独立验收之中。真正的 Agent-Ready Engineering，不是让 Agent 获得更大的权限，而是让它在明确边界内持续行动，并且每一步重要结果都能被可靠验证。
