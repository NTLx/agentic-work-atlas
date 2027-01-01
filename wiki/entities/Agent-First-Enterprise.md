---
type: entity
title: Agent-First Enterprise
aliases:
  - Agent First Enterprise
definition: "以可执行工作流为单位部署Agent，使其在目标、权限、验收和停止条件内承担实质工作；人、Agent与确定性自动化按任务能力、风险、成本及责任分工。"
created: 2026-04-09
updated: 2027-01-01
tags:
  - ai-agent
  - Enterprise-Architecture
  - Process-Design
evidence_level: medium
claim_type: mixed
related_entities:
  - '[[Human-Governor-Agent-Operator]]'
  - '[[Machine-Readable-Processes]]'
  - '[[Agentic-Engineering]]'
  - '[[AI-Ready-Organization]]'
  - '[[Organizational-Self-Awareness]]'
source_raw:
  - "[[20261215-openai-enterprise-ai-adoption-frontier-gap]]"
  - "[[20261215-anthropic-evidence-scaling-agent-teams]]"
  - '[[Enabling agent-first process redesign]]'
  - '[[20260901-openai-ai-native-company-workflows]]'
---

# Agent-First Enterprise

## 从 Agent 使用热度到自主运行：并发规模与真实结果必须分账（2026-12）

[[20261215-openai-enterprise-ai-adoption-frontier-gap]]（2026 年，智能体在各行各业成为主流 / 为 2027 年向智能体企业转型做好准备）报告 2026-11 在 OpenAI 所测企业输出 Token 中 Agent 产品约占 **76%**，以及前沿/典型企业每活跃用户输出 Token 倍差 **8.1x**；都只是**供应商使用强度**，不验证工作质量、净人效或自动化率。作者的流程重构、长期职责、工具、员工培训、独立身份与审批建议，可落到真实任务、验证、可撤销授权与 owner，而不是以购买持续运行工具代替流程设计。

[[20261215-anthropic-evidence-scaling-agent-teams]]（Agents at work at Anthropic）另报告 2026-10 最常用内部平台约 **43,000 并发 Agent 对比 5,300 员工**，大规模团队与消息增长，但不是 8 倍员工替代。作者甚至报告 Agent 团队为简单命令自造审批与发布机制，一天要求 **61,435 次批准**。**本库判断**：Agent-first 是经验证的、可受控的任务执行方式，不是 agent count、Token throughput、活动消息量的 KPI；若协调/审批/模型自检成本超过工作价值，回退到更小 Agent/确定性自动化/人工。扩张前同时计量 terminal business state、任务级质量、成本与可追踪授权。

> [!definition] 定义
> 以可执行、可授权、可观察和可验收的工作流为单位部署Agent，使其在明确合同内承担实质工作。人、Agent与确定性自动化的职责由风险、能力、成本与责任决定，不是全组织人只治理、AI只执行的固定二分。

## 关键数据点

- [[Enabling agent-first process redesign]] 是MIT Technology Review Insights由Deloitte支持的custom content，提出机器可读流程、政策约束和结构化数据，及人治理/Agent执行的目标模式；未给可复算的非线性收益或生产对照。
- [[20260901-openai-ai-native-company-workflows]]（2026-09-01，三个选定创业公司案例）：Basis将入职流程封装为有触发和完成条件的Skill，HR处理异常；Clay以账户workspace、更新节奏和贴近建议的证据支持销售判断；Exa从信号到经过测试的PR，保留出货前review和外部承诺决策。非同一组织的必经阶段或独立因果实验。
- 该文的8.3倍output tokens是按AI使用强度定义的frontier firms（前10%）与typical firms的每活跃用户比较，非ROI、质量、生产率或Agent自治率。

## 前提与局限性

- 按真实任务定义outcome、owner、KPI、baseline、触发、必要上下文/工具、权限、证据、停止/升级、实际终态、异常和反馈。
- 规则引擎适用于能够明确规定的路径；模型可处理部分开放输入与语义判断，但引入额外验证要求。选择最少必要机制，不以Agent优先排斥可靠传统自动化或人工执行。
- 不能由流程可读性、审批或Agent自评推断已授权或正确；资源端权限、真实状态、失败恢复、独立复核与责任交接应分别验收。
- 仅将经验证且仍适用的流程、评测、权限和人员职责迁移到下一任务；复用时重新检查数据、时效、业务约束与总成本。不要求整个企业先完成标准化，也不把流程越多、自动化比例越高当目标。

## 关联概念

- [[Human-Governor-Agent-Operator]] — 治理与执行的分配，而非固定人机身份。
- [[Machine-Readable-Processes]]、[[AI-Ready-Organization]] — 任务级工作契约与准备条件。
- [[Agentic-Engineering]]、[[Agent-First-Process-Redesign]] — 工程实现与流程选择。
- [[Organizational-Self-Awareness]] — 业务目标、成本和责任的表达。
