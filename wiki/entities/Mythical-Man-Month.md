---
type: entity
title: Mythical Man Month
aliases:
  - Mythical Man Month
  - Mythical Man-Month
  - The Mythical Man-Month
  - 人月神话
definition: "Fred Brooks 1975 年软件工程论文集；Brooks 法则为有条件的项目调度警示，迁移至多Agent协调需检验任务可分性、依赖及实际开销。"
validated_source: "https://www.pearson.com/en-us/subject-catalog/p/Brooks-Mythical-Man-Month-The-Essays-on-Software-Engineering-Anniversary-Edition-2nd-Edition/P200000000149/9780201835953"
validated_at: "2026-11-28"
created: "2026-08-19"
updated: 2027-01-01
evidence_level: low
claim_type: mixed
tags:
  - entity
  - software-engineering
related_entities:
  - "[[Harness-Engineering]]"
  - "[[Multi-Agent-System]]"
source_raw:
  - "[[20261215-anthropic-evidence-scaling-agent-teams]]"
  - "[[20260815-engineers-history-reinvention]]"
---

# Mythical Man-Month（《人月神话》）

## 关键数据点

- [出版方书目](https://www.pearson.com/en-us/subject-catalog/p/Brooks-Mythical-Man-Month-The-Essays-on-Software-Engineering-Anniversary-Edition-2nd-Edition/P200000000149/9780201835953)确认1975初版、1995周年版，收录No Silver Bullet及反思；本轮未阅读全书或第3章外科手术式团队全文，不由其标题推出小团队必然更优。
- 2026-11-28核[第2章原书节选](https://www.cs.virginia.edu/~evans/greatworks/mythical.pdf)印刷页16–26，并核页17、18、24、25截图。Brooks在页25提出追加人手可能使延期更严重，并明确承认该法则是强简化；页16–19区分可无通信分割、不可分割、需协调和复杂交互任务。页22–25的调度图是示例推演，不是测量数据。
- 页18的 n(n−1)/2 以每个子任务必须和所有其他子任务分别协调为前提；它是完全无向图的潜在边数，在单边成本相当等额外假设下可作成本模型。并非实际消息数、token量、延迟或失败率的普遍二次方定律。
- [[20260815-engineers-history-reinvention]]：David Horn将管理经验类比Agent协调；这是个人评论而非Agent扩容实验。

- [[20261215-anthropic-evidence-scaling-agent-teams]]（Figures 9–15）提供针对 AI 团队的新增受控证据：14 项任务拟合扩展因子 0.38–0.91，单台显微镜的物理容量限制增员收益；报告亦记录过度审批个案。这支持按任务测量并行收益与协调负担，但没有检验延期项目临时增员是否造成进一步延期，不能视为 Brooks 法则的直接复现。

## 前提与局限性

- 将额外Agent的上下文装载、工具竞争、共享状态冲突、交接、集成、验收与返工分别计量。模型启动快不等于无需上下文传递；共享模型/工具也可能共源失败。
- 先判断任务依赖、关键路径、并行收益与协调成本，再决定增员、重新排程、缩小范围或串行推进。全连接、星形、队列与共享状态等拓扑各有代价；不要仅凭Agent数或潜在连边预测完成时间。
- 经典人类团队观察及示例不直接建立AI系统效应。本页将原书出处从二手转述升级为定位核验，但AI迁移仍保留低证据；未实测。

## 关联概念

- David Horn、[[Essential-Complexity]] — 历史观点与设计困难。
- [[Harness-Engineering]]、[[Agent-Orchestration]]、[[Multi-Agent-System-Pathology]]、[[Orchestrators-Tax]] — 协调与运行时成本。
- [[Peter-Naur]]、[[Software-Development-Autonomy-Levels]] — 相邻工程问题。
