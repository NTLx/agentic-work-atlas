---
type: entity
title: Public-only Constraint
aliases:
  - Public-only Constraint
  - 公开频道约束
definition: "Shopify River拒绝私聊、在公司公开频道运行的交互约束；为授权范围内观察、检索、复用协作记录提供条件，不等于放开底层数据权限"
created: 2026-05-18
updated: 2026-11-29
tags:
  - organization
  - AI-Agent
  - culture
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Lehrwerkstatt]]"
  - "[[Osmosis-Learning]]"
  - "[[River-Agent]]"
  - "[[Agent-Native]]"
  - "[[Organization-as-Agent-Harness]]"
  - "[[Agent-Knowledge-Management]]"
source_raw:
  - "[[Learning on the Shop floor]]"
  - "[[OpenClaw + 6 个 Agent 运转半个月，从聊天到干活的完整工程实践]]"
---

# Public-only Constraint

> [!definition] 定义
> **Public-only Constraint** 是一种组织设计约束：River的实现拒绝DM并引导公司公开频道，目标是让协作过程可观察和复用。迁移到其他组织需按数据分类、访问授权与敏感任务例外设计；公开频道不等于互联网公开、可访问所有源数据或自动获得复用权。

## 关键数据点

- Shopify 的 River Agent 被设计为只在公开频道中工作，员工可以围观、搜索和复用他人的 Agent 交互。
- 公开交互可使提示、纠偏和审查样本更易发现；仍需筛选、核验、适用范围和时效治理。
- 这是学习基础设施候选机制，不证明员工独立技能、协作效率或安全一定提升。

## 前提与局限性

- 需要足够高的心理安全感，否则公开交互会抑制试错。
- 不适用于包含个人隐私、商业机密或合规限制的任务。
- 公开频道会制造噪音，必须配合搜索、标签和知识整理机制。

## 组织学习的三个转变

Public-only Constraint 不是"把聊天搬到公开频道"那么简单。它改变了组织知识的三个维度：

| 维度 | 私聊模式 | 公开频道模式 |
|------|---------|------------|
| 知识存储 | 个人或受限团队记录，也可授权归档 | 在授权范围内可搜索、引用及复用的记录 |
| 学习路径 | 课程、文档、导师或受限协作 | 增加观察真实工作流的机会 |
| 知识类型 | 均可含显性知识及未表达的经验 | 过程记录可揭示部分原本不易观察的经验 |

Shopify 的 River Agent 数据说明了这一点：Lütke在2026-05-09报告过去30天5,938名员工在4,450个频道与River协作（非旁观人数）；两个月PR合入率36%→77%，作者称未换模型/再训练并归因于员工改进instructions、memory、skills。未证明全部改进发生于公开频道、公开约束的独立因果效果或员工学习增益。

## 与组织 Harness 的连接

Public-only Constraint 本质上是把组织通信规则变成了 Agent harness 的一部分。传统 harness 写在代码里（权限、路由、调度），Public-only Constraint 把 harness 写进了**组织交互协议**里：不让 Agent 私聊，就是把学习、审计和知识扩散嵌入运行环境。

这与 [[Organization-as-Agent-Harness|组织即 Agent Harness]] 的理念一致：组织的通信规则、知识管理流程和协作模式本身就是 Agent 的运行时约束。这一约束增加可观察性，但也可能扩大敏感内容传播面；结合权限、脱敏、保留与例外机制，可为 [[Osmosis-Learning|渗透式学习]] 和 [[Lehrwerkstatt|教学工坊]] 提供部分制度条件。

## 回核与实施边界

2026-11-29回读本地《Learning on the Shop floor》全文；OpenClaw个人案例定向回读共享技能及线程协议，仅支持组织记录/复用机制，未证明拒绝DM或全员公开。保留medium/mixed，非独立实验。综合建议：区分频道可见性、源资源权限、Agent工具调用授权及结果再传播；按需对输出脱敏，敏感任务使用受控空间并仅分享获准总结，允许纠错、删除及保留期，禁止用学习目标扩张员工监控。评估真实复用率、知识检索成功、独立完成任务表现、心理安全和披露事件；不以可见消息量或PR合入率代替学习效果。

## 关联概念

- [[Lehrwerkstatt]] — Public-only Constraint 是教学工坊的核心制度条件。
- [[Osmosis-Learning]] — 公开过程让员工通过观察自然学习。
- [[River-Agent]] — Shopify 实践该约束的 Agent 载体。
- [[Agent-Native]] — 面向 Agent 重新设计组织流程。
- [[Organization-as-Agent-Harness]] — 组织通信规则本身就是 Agent harness 的一部分。
- [[Agent-Knowledge-Management]] — 公开交互沉淀为可复用的组织知识资产。
