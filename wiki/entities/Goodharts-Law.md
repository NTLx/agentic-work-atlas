---
type: entity
title: "Goodhart's Law（古德哈特定律）"
aliases:
  - 古德哈特定律
  - 指标的暴政
  - Proxy Metric Gaming
definition: "代理度量受到选择或控制压力时，其与实际目标的统计或因果关系可能恶化；不要求蓄意作弊，也不等于所有目标指标必然失效。"
created: 2026-07-09
updated: 2026-11-28
source_raw:
  - "[[20260706-goodharts-law-tyranny-of-metrics]]"
  - "[[20260922-latentspace-john-platt]]"
tags:
  - entity
  - goodharts-law
  - metrics
  - evaluation
evidence_level: medium
claim_type: mixed
---

# Goodhart's Law（古德哈特定律）

> [!definition] 定义
> 代理度量受到选择或控制压力时，其与实际目标的统计或因果关系可能恶化。不要求蓄意作弊，不等于所有目标指标必然失效。

## 关键数据点

- [[20260706-goodharts-law-tyranny-of-metrics]]（万维钢2026-07-06，本地Raw全文为讲读节选）：以软件修bug数的假想案例、NHS急诊与推荐系统二手案例说明目标替代。未独立核NHS/推荐系统原始研究；假想案例不是企业实测。
- [Manheim与Garrabrant](https://arxiv.org/abs/1803.04585)（2018-03-13提交）正文开头及分类章节追溯Goodhart 1975货币管理语境，并指出Campbell定律、Lucas critique是相关但不完全相同的命题。Strathern 1997 p.308常用表述由文献索引及二手材料确认；本轮未核Goodhart/Strathern/Campbell/Lucas原著全文。
- 四种候选机制（同一问题可兼具多种）：回归型——极端代理分数选择到真实信号和噪声；极端型——超出原校准区域后关系变化；因果型——干预改变代理与目标的关系；对抗型——目标不同的行为者利用代理。该分类是理论分析，并非四类发生率实测。

## 在Agent与科研中的应用

- Benchmark高分可能受分布、泄漏、评分器漏洞或测量误差影响；公开rubric本身不必然导致gaming。以PR数、Token数或lint数量作奖惩的风险取决于任务和控制方式。
- [[20260922-latentspace-john-platt]] 已有编译定位00:15:01–00:18:13及00:35:11–00:37:28：Platt自述ERA评分修订与contrail竞赛标签偏差案例。此轮仅回读编译，未恢复原访谈/复核竞赛数据，保留待核状态；不将轶事作为实证。
- [[Reward-Hacking]] 属可能相关的优化失配，不能把所有Goodhart现象归因于策略性作弊、意图或奖励机制。

## 前提与局限性

- 先定义实际目标、代理与适用分布、可预见的优化压力；分别跟踪真实结果、质量底线、成本及代理指标。
- 对噪声用重复测量和不确定性；对分布变化用外部/新样本；对因果变化用对照及实际结果；对对抗性漏洞用独立验收、边界控制及未暴露的验证集。均为候选治理方法，非固定四步处方。
- 多指标、动态指标及独立验证也可能有偏差或增加成本；定期重估代理而非随意换指标，不能以隐藏规则代替明确任务合同。
- 理论及二手例证支持风险识别，不提供本库场景普遍失败概率。既有Campbell别名为错误同义关系，本轮撤除。

## 关联概念

- [[LLM-as-a-Judge]]、[[Evaluator-Miscalibration]]、[[Agent-Verification]] — 测量与独立验收。
- [[Reward-Hacking]]、[[Slop-Proxy]]、[[Input-Output-Outcome]] — 相关风险及价值度量。
