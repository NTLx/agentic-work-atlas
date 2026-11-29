---
type: entity
title: Agent Swarm
aliases:
  - Agent Swarm
definition: "多个Agent通过并行或交互协作执行任务的架构族；是否扩展有效计算、降低时延或提升质量需按工作负载验证。"
created: 2026-04-09
updated: 2026-11-29
tags:
  - AI-Agent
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
---

# Agent Swarm

> [!definition] 定义
> 多个Agent通过并行或交互协作执行任务的架构族。固定层级、独立并行聚合、动态消息网络均可实现；并行不保证提速、正确性或降低成本。

## 关键数据点

- [[OpenClaw + CodexClaudeCode Agent Swarm The One-Person Dev Team Full Setup]]：Elvis Sun 2026-02-23个人自报，过去四周峰值94 commits/天、平均约50、7 PRs/30分钟，订阅约190美元/月；未提供独立质量、收入归因、成本全量或匹配单Agent基线。16GB Mac mini约4–5 Agent开始swap，128GB设备是当时购买计划，非已证解决方案。10分钟cron、最多3次重启、三模型review及5–10分钟人审为个人配置；作者称部分PR不读代码，不视为生产推荐。
- 原文使用Git worktree/tmux及任务登记、CI、通知；worktree隔离修改路径而非权限或进程边界。原案例运行时关闭审批/沙箱，且编排者持有管理API和只读生产数据库，存在实际授权、凭据和客户信息传递风险。不复制其危险启动参数或固定硬件与模型路由。
- [[20260917-dwarkesh-noam-brown-agent-swarms-rsi]] 第87轮核访谈重点段及OpenAI公告：Navier–Stokes约1万并发组、130B输出token/2.7M消息、88h至解出+17h形式化；全部尝试300B输出token/4.9M消息，人工转移资源、更新模型与交叉提示。Brown明确无单Agent/千Agent匹配消融、未测1万协调效率；某些5.6基准4 Agent约半时长/2倍资源为转述未重核图。动态消息与预设通信先验并存，非独立复现或拓扑普遍优劣证明。
- [[Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next]] 为个人/公司访谈观点；本轮仅回读编译，不能用作当前模型选型排名。[[Multi-Agent-System-Pathology]] 相关研究需按具体任务/提示/模型解释。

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
