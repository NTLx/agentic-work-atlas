---
type: entity
title: "Agent 基础设施层"
aliases:
  - Agent Infra
  - Agent Infrastructure
definition: "支持Agent任务执行的基础设施与共享能力，包括接入、上下文与状态、工具、执行环境、编排、资源、安全与观测；按实际任务和规模组合，不要求固定技术栈或统一平台"
created: 2026-05-29
updated: 2026-12-31
evidence_level: medium
claim_type: mixed
tags:
  - agentic-ai
  - infrastructure
  - agent-infra
related_entities:
  - "[[Agent-Harness]]"
  - "[[Token-Supply-Chain]]"
  - "[[Model-Context-Protocol-MCP]]"
  - "[[Context-Engineering]]"
  - "[[Agentic-Speculation]]"
  - "[[Structured-Agent-Memory]]"
source_raw:
  - "[[20261214-anthropic-agent-infrastructure-prerequisites]]"
  - "[[20260528-agentic-ai-2026-landscape]]"
  - "[[20260613-aliyun-agent-infra-constraint-infrastructure]]"
  - "[[20260617-huggingface-agentic-resource-discovery]]"
  - "[[20260707-intelligence-is-free-data-systems-for-of-by-agents]]"
  - "[[20260911-openai-habitat-storage-scaling]]"
  - "[[20260930-databricks-agentic-apps-ai-sprawl]]"
  - "[[20261022-latentspace-modal-d]]"
---

> [!definition] 定义

## Anthropic FDE：生产 Agent 的七项能力不必对应七个新服务（2026-12）

[[20261214-anthropic-agent-infrastructure-prerequisites]]（The production-ready stack / What to request in week one）指出企业 Agent 生产化的外部依赖：①API/backend 权限与容量；②case schema、SME 数据与冻结历史真实数据；③按身份区分 eval/prod 的 MCP 网关；④隔离、版本一致的 agent runtime；⑤可搜索版本/工具输入输出的 observability；⑥独立可重复的 eval harness；⑦**release regression CI/CD**。作者询问 15 位 FDE，14 位称项目启动时尚不具备必要设施；这是供应商团队的小样本经验，不是市场失败率。采购/发票/收货/供应商合同的 Agent 是**虚构教学示例**；历史已结案案例快照需隐藏结果和后续信息，防止 Agent 直接偷看正确答案。Runtime/eval 可同构但**评测使用冻结副本与独立权限**，不能依靠网关口号忽视底层资源授权、外部写回和重试副作用。

文章最重要的**反向边界**是「When you don't need all of this」：低风险探索/单次无工具模型调用、静态只读文本或早期价值验证，可直接用 mock/prototype、短脚本或既有托管工具，不应一开始建统一企业 Agent 平台。本库判断：七项是能力/责任检查表而不是强制的七种微服务；现有 MCP、API 网关、CI、日志和 n8n 可以按需复用，只有真实瓶颈与数据安全要求证明必要时扩展。Agent 架构的厚度应由真实 workflow、运行主体与后果决定，详见 [[Forward-Deployed-AI-Enablement]]、[[Evaluation-Set]]。

> 支持Agent任务执行的基础设施与共享能力，包括接入、上下文与状态、工具、执行环境、编排、资源、安全与观测；按实际任务和规模组合，不要求固定技术栈或统一平台。

Agent Infra与[[Agent-Harness]]存在交集，前者关注支撑多个任务、实例或产品的执行能力，后者关注具体Agent的执行与验证合同。模型、任务、授权与环境共同决定实际能力，不把规模扩大等同必须新建平台。

## 2026-05历史样本：多标签分类（226个项目）

来自[[20260528-agentic-ai-2026-landscape]]，作者用模型标注description/README，多标签可重叠，参与者为报告口径，不能合计为独立人群或推断全市场份额。

| 标签 | 项目数 | 参与者 |
|------|--------|--------|
| Coding Agent | 78 | 14,019 |
| Memory | 70 | 7,609 |
| Observability | 71 | 5,463 |
| MCP | 59 | 6,651 |
| Gateway | 31 | 2,637 |

## 项目自述迁移路径

226 个项目中有 96 个改过 description，作者归纳七类项目定位变化，属于自述文本信号，不证明功能实装、收入或用户迁移：

1. **Workflow Builder → Agent Orchestrator** — Dify、Flowise、Langflow
2. **RAG / Data / Vector DB → Context / Memory Infra** — RAGFlow、Chroma、Letta
3. **Chatbot / AI Client → Agent Workspace / Personal Assistant** — LobeChat
4. **Dev Tool / IDE / Terminal → Agentic Dev Environment** — Warp、Daytona、Cline
5. **Framework → Agent Harness** — LangChain、deepagents、Mastra
6. **Tool Integration → Agent Control Plane** — Composio、LiteLLM
7. **RL / Inference / Training → Agent Workload Infra** — AReaL、verl、SGLang

## README 否定句信号

作者将否定句视为定位变化的可能信号，而非技术能力验证：

- **退潮标签**: chatbot framework、LLM wrapper、workflow builder、prompt manager
- **涌入标签**: agent runtime、harness、context、MCP、control plane

> [!quote] OpenFang README
> "Not a chatbot framework. Not a Python wrapper around an LLM. Not a multi-agent orchestrator." → 自我定位为 Agent Operating System。

## 从组件库到平台控制面：Habitat（2026-09）

OpenAI 的 Habitat 提供了 Agent Infra 从“可复用组件”长成“组织级平台”的一个工程样本。它先以 Python client library 隐藏 Cosmos DB 的细节，随着产品和服务数量增加，再迁移为独立 service，把部署、路由、访问控制、审计、数据安全、可观测性和容量管理集中到一个控制点。

Habitat的object/edge API限制在线查询范围，复杂查询经CDC进入独立Rockset视图；目标是可预测工作量而非O(1)保证。团队通过loop delay、profiling及连接池实验诊断性能与反馈问题，并用Envoy/Istio减少下游连接压力。Q2 2026两名工程师借助Codex与GPT-5.5重写Rust，9月自报承载95%生产请求及6倍CPU、15倍内存效率；未隔离Agent贡献或核验后续迁移状态。

> **判断（综合判断）**：Agent Infra 的价值不只是提供更多工具，而是把调用者与共享状态之间的危险自由度压缩成可审计、可观测、可隔离的接口；默认限制工作量、例外使用独立路径是候选设计；需核验共享故障域、访问控制、状态时效及总成本。
>
> **证据**：Habitat 的服务化、受限 API、CDC→Rockset 逃生舱与 Python→Rust 迁移（见 [[20260911-openai-habitat-storage-scaling]]）。
>
> **边界**：Habitat 是单一组织的第一方案例；其规模数据、性能收益和服务化选择不能直接外推到所有 Agent 基础设施。

## 从 Agent proliferation 到 AI sprawl：统一周边，不统一模型（2026-10）

Databricks 的企业 Agent 架构文章（[[20260930-databricks-agentic-apps-ai-sprawl]]）补充了 Agent Infra 在 fleet 规模下的一个关键分层：**Agent数量与重复建设是不同的规模风险；共享context/integration/policy/telemetry可以减少部分重复成本，但也可能扩大故障域。**

来源将平台需求概括为 choice、context、control。综合其 observability/evaluation 段落，可以进一步拆为四个 operating planes：

```text
volatile capability layer
  model / harness / tool / agent implementation
                ↓
shared operating planes
  Choice    — 统一接入，不强制单一模型/框架
  Context   — 共享业务语义、数据、文档、memory
  Control   — identity、policy、sandbox、budget、rate limit
  Evidence  — trace、eval、cost、tool activity
```

**判断**：企业 Agent 平台的标准化对象应从“统一一个 framework”转向 **统一 surrounding contract**。模型与 harness 可以快速替换；业务语义、权限、审计、评测和成本控制则应尽量由新 Agent 继承，而不是每个应用重新实现。

这也给“平台化是否值得”提供了一个更好的度量：

```text
marginal infra copies per new agent
```

重复接入成本可作为诊断信号；独立实现有时是安全隔离、法规或不同业务需求所需。是否共享按重复成本、权限和故障域实测判断。

文章还把 shared context 从“共享检索”推进到“共享语义”：sales agent 与 support agent 对 active customer、product ownership、account hierarchy 应使用同一业务定义。**同一个向量库并不等于同一个 context plane；真正的复用对象是 authoritative meaning + governed access。**

- **证据**：[[20260930-databricks-agentic-apps-ai-sprawl]]，`Context should be shared, not rebuilt`、`Choice should not create fragmentation`、`Shared infrastructure makes composition easier`。
- **边界**：来源是 Databricks 第一方产品架构，未提供不同平台方案的对照；集中 control/context plane 也会引入共享故障域与 vendor lock-in，不能只计算去重收益。

## Agent workload 的物理层：把矩形容量变成短命、突发、可复制的执行单元（Modal，2026-10）

[[20261022-latentspace-modal-d]] 给 Agent Infra 补上了此前相对薄弱的**物理计算供给层**。Erik Bernhardsson 把 GPU 采购市场的问题描述成 `capacity-shape mismatch`：上游常按未来起租、持续数年的固定“rectangle”出售容量，而真实 inference / agent / batch / training workload 会日内波动、随产品增长变化，并出现很高的 burst。

Modal CEO描述跨云容量聚合及以客户需求平滑总负载的商业逻辑；实际效果受需求相关性、资源兼容、数据位置及合同约束。于是基础设施商承担的不是简单转售 GPU，而是：

```text
long-lived rectangular commitments
          ↓ pooling / scheduling
   shared global capacity
          ↓ temporal multiplexing
bursty short-lived workloads
```

对 Agent 而言，进一步的关键原语是 **ephemeral sandbox + snapshot/fork**。访谈41:34–46:47描述当前VM/snapshot工作及多sandbox、每命令短命实例、千sandbox测试的未来设想，非已达成的100ms启动SLA或千并发CI实测。当前[官方SDK](https://modal.com/docs/sdk/py/latest/Sandbox)区分文件系统/目录快照与内存快照；复制状态不等于复制全部进程及外部系统，按版本、权限、保留及恢复能力验证。

**判断**：Agent sandbox 不应只按“安全隔离容器”理解。随着启动/复制/销毁成本下降，可把持久任务状态与可替换执行体分离，按成本和依赖决定并行度；不能以删除或恢复sandbox撤销已提交的外部副作用。Agent Infra 的容量规划因此要同时优化 containment、state portability、startup overhead 与 burst elasticity。

- **证据**：[[20261022-latentspace-modal-d]]，Transcript 12:00–13:30、31:30–34:30、40:30–48:00、1:18:00–1:24:00；Modal CEO 还称 sandboxes 已约占公司收入三分之一。
- **边界**：收入结构、可靠性和市场规模均为公司自报；“三年 rectangle”是对当前 GPU 合同结构的概括，不代表所有 provider。低 sandbox overhead 能扩大可并行空间，但不会消除依赖图、共享数据库、rate limit 与不可并行 critical path。

## 关键数据点

- 2026-05报告扫描OpenRank Top100文件树：92个至少存在一种coding-agent相关配置，Claude Code相关配置81%、Codex 69%；非实际使用频率、质量或付费份额
- 同报告平均每项目2.8种相关配置，不据此证明实际同时使用多个Agent
- AGENTS.md、CLAUDE.md、.cursor/rules 成为"给 AI 的入职文档"
- 96 个 description 变化项目中，当前含 harness 的有 6 个（4 个为新增）
- MCP是工具接入协议之一；历史深度思考中的下载量、生产采用率、注册服务器数量及RC状态本轮未重核，不作为当前事实，详见[[Model-Context-Protocol-MCP]]。协议兼容不等于授权、资源隔离或生产可用性。

## 本轮综合：最小充分基础设施（2026-11-28）

回核landscape Raw分类及配置扫描段、Habitat官方文、Modal访谈相关时间段、官方Sandbox指南及阿里云治理文章，未逐项复核历史市场规模、HF discovery协议现状及全部相关原文。将以下职责按真实需求组合，而非默认拆成独立服务：任务入口与运行合同；共享状态/业务语义及来源；资源与动作授权；执行环境、容量和生命周期；评测、审计与恢复。共享状态的真实权威、访问范围、原子更新及回滚需要单独定义。控制面可逻辑统一而分布式执行，审计与副作用发生前的强制控制不同；发现、注册、协议可用性均非授予调用权限。已有小规模可靠实现优先保留，出现可观测瓶颈再评估迁移。未修改Wiki、ServerFS或自动化的架构。

## 前提与局限性

- Agent Infra 的分类边界仍在快速变化，今天的标签可能很快过时
- description 变化可能包含"蹭热点"噪音，不全是真实需求驱动
- 多标签分类使用 LLM 自动标注，存在误分类风险

## 关联概念

- [[Agent-Harness]] — Agent Infra 的核心组件之一
- [[Token-Supply-Chain]] — Agent Infra 依赖的下游基础设施
- [[Model-Context-Protocol-MCP]] — Agent Infra 中的工具协议标准
- [[Context-Engineering]] — Agent Infra 中 Context/Memory 组件的理论基础
- [[CLAUDE-md]] — Agent Infra 中"给 AI 写入职文档"的具体实现
- [[Carbon-Silicon-Division]] — Agent Infra 支撑的分工模式
- [[Constraint-Infrastructure]] — Agent Infra 中治理和安全能力域的约束基建具体实现
- [[Agentic-Speculation]] — Agent 与数据系统交互的模式，要求数据系统作为 infra 新组件
- [[Structured-Agent-Memory]] — 多属性结构化记忆，Agent Infra 中 Memory 组件的演化方向
