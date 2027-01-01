---
type: entity
title: Agent Swarm
aliases:
  - Agent Swarm
definition: "多个Agent通过并行或交互协作执行任务的架构族；是否扩展有效计算、降低时延或提升质量需按工作负载验证。"
created: 2026-04-09
updated: 2026-12-28
tags:
  - ai-agent
  - OpenClaw
  - Multi-Agent-System
evidence_level: medium
claim_type: mixed
related_entities:
  - '[[Agent-Loops]]'
  - '[[Boris-Cherny]]'
  - '[[Agent-Orchestration]]'
  - '[[Context-Engineering]]'
  - "[[Multi-Agent-System-Pathology]]"
  - "[[Recursive-Self-Improvement]]"
source_raw:
  - "[[Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next]]"
  - '[[OpenClaw + CodexClaudeCode Agent Swarm The One-Person Dev Team Full Setup]]'
  - "[[Multi-Agent 火了，但 AI 的组织病还没人治｜Hao好聊趋势]]"
  - "[[20260917-dwarkesh-noam-brown-agent-swarms-rsi]]"
  - "[[20261201-x-philipp-schmid-agent-swarms.md]]"
  - "[[20261130-google-antigravity-varun-mohan-autonomous-agents.md]]"
---

# Agent Swarm

> [!definition] 定义
> 多个Agent通过并行或交互协作执行任务的架构族。固定层级、独立并行聚合、动态消息网络均可实现；并行不保证提速、正确性或降低成本。

## 关键数据点

- [[OpenClaw + CodexClaudeCode Agent Swarm The One-Person Dev Team Full Setup]]：Elvis Sun 2026-02-23个人自报，过去四周峰值94 commits/天、平均约50、7 PRs/30分钟，订阅约190美元/月；未提供独立质量、收入归因、成本全量或匹配单Agent基线。16GB Mac mini约4–5 Agent开始swap，128GB设备是当时购买计划，非已证解决方案。10分钟cron、最多3次重启、三模型review及5–10分钟人审为个人配置；作者称部分PR不读代码，不视为生产推荐。
- 原文使用Git worktree/tmux及任务登记、CI、通知；worktree隔离修改路径而非权限或进程边界。原案例运行时关闭审批/沙箱，且编排者持有管理API和只读生产数据库，存在实际授权、凭据和客户信息传递风险。不复制其危险启动参数或固定硬件与模型路由。
- [[20260917-dwarkesh-noam-brown-agent-swarms-rsi]] 第87轮核访谈重点段及OpenAI公告：Navier–Stokes约1万并发组、130B输出token/2.7M消息、88h至解出+17h形式化；全部尝试300B输出token/4.9M消息，人工转移资源、更新模型与交叉提示。Brown明确无单Agent/千Agent匹配消融、未测1万协调效率；某些5.6基准4 Agent约半时长/2倍资源为转述未重核图。动态消息与预设通信先验并存，非独立复现或拓扑普遍优劣证明。
- [[Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next]] 为个人/公司访谈观点；本轮仅回读编译，不能用作当前模型选型排名。[[Multi-Agent-System-Pathology]] 相关研究需按具体任务/提示/模型解释。

## Peer Swarm：共享信息驱动动态协作（2026-12）

[[20261201-x-philipp-schmid-agent-swarms.md]] 将 Swarm 的区分点从“多个 Agent 并行”推进到 **Peer-to-Peer 信息流**：Worker 在执行期间向共享 append-only board 发布发现、@mention 同伴，并根据新线索改变工作方向，而非仅在子任务结束后向父 Agent 汇报。

文章归纳四个常见构件：Coordinator/Task Queue（任务切片、owner、DoD）、Isolated Workers（独立 context + sandbox/worktree）、Shared Message Board（增量消息、mention、park/wake）、Independent Verifier（回源/测试并将修复回流给责任 Worker）。它们是架构骨架，不是生产级协议的完整实现。

**适用性与代价**：深度研究、多模块重构、并行 bug hunt、独立质量审查等存在可分割工作且发现会改变其他任务时更有价值。文章转述 4 Agent 约 2x 速度、约 2x Token 成本；仅作特定分析结果，不是普遍定律。短小单文件任务优先单 Agent。

**本库补充**：共享板须具备消息 schema、游标/增量读取、去重、唤醒速率限制、责任归属和审计；worktree 不等于凭据/网络/副作用隔离。Verifier 应独立于产出者，依据原始目标与可观察证据验收。与 [[Agent-Orchestration]]、[[Agent-Harness]]、[[Multi-Agent-System-Pathology]] 关联。

## Google Antigravity：可观察、可干预的 Swarm 产品化（2026-11）

[[20261130-google-antigravity-varun-mohan-autonomous-agents.md]] 补充了 Swarm 的运行时控制面：隔离工作区中的并行 Agent、独立 Verifier，以及包含实时消息板、Agent roster 和交互式 trajectory graph 的 UI。用户可检查并引导 Agent，而不是面对不可见的并行执行黑盒。

与 [[20261201-x-philipp-schmid-agent-swarms.md]] 互补：前者提供 Peer Swarm 的概念骨架和四组件；本文提供真实产品化线索、复杂迁移/根因调查的内部试验背景，以及人工观察和干预机制。UI 可见性不能替代消息协议、权限隔离和独立验收。

## 前提与局限性

| 设计维度 | 候选检查 |
|---|---|
| 拆分 | 独立任务/共享依赖/合并冲突 |
| 状态 | 任务owner、版本、租约、重复运行及恢复 |
| 资源 | 并发CPU/RAM/Token/工具预算，按真实负载测试 |
| 权限 | 独立最小授权、数据隔离和副作用边界 |
| 质量 | 同任务同质量基线、独立测试、分歧及最终验收 |

- 先对比直接单Agent、固定工作流与并发方案；把总成本、墙钟时延、返工和质量一起测。模型/工具选择按当地eval，不套用2026-02个人偏好或6并发/120min TTL（原文无该配置）。
- 不要求每个任务独立node_modules、不同模型、固定专家分工或分析Agent不能编码。共识、三模型审查和CI绿灯不能替代任务级证据与风险审查。
- 并发失败及相关错误可能放大；受限通信、冲突处理、责任及终态可验收优先于数量。

## 关联概念

- [[Agent-Orchestration]]、[[Agent-Loops]]、[[Context-Engineering]] — 协作与执行。
- [[Multi-Agent-System-Pathology]]、[[Agent-Cognitive-Loafing]] — 条件性失败风险。
- [[Headless-Mode]]、[[Three-State-Protocol]] — 可选实现。
