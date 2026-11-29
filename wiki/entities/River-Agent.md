---
type: entity
title: River Agent
aliases:
  - River Agent
  - River
definition: "Shopify 内部 AI Agent，遵循公开频道工作约束，让员工在真实协作过程中观察、学习和复用 Agent 实践"
created: 2026-05-18
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - organization
  - shopify
related_entities:
  - "[[Public-only-Constraint]]"
  - "[[Lehrwerkstatt]]"
  - "[[Osmosis-Learning]]"
  - "[[Tobi-Lütke]]"
  - "[[Agent-Native]]"
  - "[[Organization-as-Agent-Harness]]"
source_raw:
  - "[[Learning on the Shop floor]]"
  - "[[OpenClaw + 6 个 Agent 运转半个月，从聊天到干活的完整工程实践]]"
---

# River Agent

> [!definition] 定义
> **River Agent** 是 Shopify 用于内部协作和工程辅助的 AI Agent。据Lütke自述，它可在Slack读取/运行/编写代码、开PR、查询数据仓库及生产trace，拒绝DM，以公司公开频道提供可观察协作样本。实际工具授权与访问范围未核。

## 关键数据点

- River 在 Shopify 的公开频道中运行，使员工能够观察他人如何与 Agent 协作。
- 2026-05-09自报过去30天5,938名员工在4,450个频道与River协作；非旁观人数。
- 发文前一周主monorepo开1,870个PR；该周全部合入PR约1/8由River撰写且人审，非River自身合入率。
- 两个月River PR合入率36%→77%；作者称未换模型或再训练，归因于员工改进instructions、memory、skills；未披露可匹配分母或其他同期变化。
- 公开交互让经验从个人窗口流向组织空间，支撑 [[Osmosis-Learning|渗透式学习]]。

## River 的组织学习机制

River 不只是一个 AI Agent，它是 Shopify 组织学习的基础设施。除了个人任务执行，公开记录可提供组织学习机会，需进一步验证复用与学习结果。

| 维度 | 个人效率工具 | River（组织学习基础设施） |
|------|------------|----------------------|
| 交互可见性 | 私有窗口 | 公开频道 |
| 知识流向 | 个人记忆 | 组织可搜索资产 |
| 学习路径 | 培训课程 | 观察真实工作流 |
| 改进机制 | 用户自己优化 prompt | 全员协作优化 instructions/memory/skills |

River 的实践提供了一种工程假设：**Agent 成熟度不只取决于模型能力，也取决于组织如何设计协作环境**。相同模型可因运行环境、数据和反馈不同而表现不同；该案例没有对照私聊模式，不能单独归因公开化或量化进化速度。

## 前提与局限性

- 公开学习依赖可发现性、信任及参与；受限协作也可通过授权分享、总结及导师反馈产生组织收益。
- 对敏感任务需要例外处理，否则公开约束会与安全、隐私或合规要求冲突。
- Agent 公开运行后需要持续整理，否则公共频道会积累噪音。
- 可复制性取决于组织是否有强工程文化和高层明确背书。

## 回核与边界

2026-11-29完整回读本地Lütke Raw；支持人员模仿日志查询、新人回看请求和checkout仓库Skill被12个其他团队复用是作者举例，非独立学习或质量测试。OpenClaw个人系统仅为共享技能、记忆、线程协议的相邻案例，本轮定向复核，不等同River的公司级公开约束。保留medium/mixed；未获取内部日志、权限矩阵、质量或独立员工评估。实际使用需分别核资源授权、输出传播、版本、纠错与任务结果，学习效益测独立保持/迁移，PR合入需配套缺陷/回滚/review负担。

## 关联概念

- [[Public-only-Constraint]] — River 的核心运行约束。
- [[Lehrwerkstatt]] — River 让工作场所变成教学工坊。
- [[Osmosis-Learning]] — 员工通过观察 River 交互自然学习。
- [[Tobi-Lütke]] — Shopify 公开 AI 学徒制实践的倡导者。
- [[Agent-Native]] — River 是 Agent-Native 组织的典型案例。
- [[Organization-as-Agent-Harness]] — River 展示了组织如何成为 Agent 的运行时环境。
