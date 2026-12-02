---
type: source-summary
title: "Fragments: July 6, 2026"
created: 2026-07-07
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - token-economics
  - software-design
  - enterprise-ai
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://martinfowler.com/fragments/2026-07-06.html"
---

# Fragments: July 6, 2026

## 编译摘要

### 1. 浓缩

- Fowler回顾第二次Future of Software Development Retreat：参与者自述相较2月已更多讨论实际部署和做法；五条并行轨道最多参加五分之一，活动本身不形成正式结论。Harness Engineering与token成本成为讨论主题，非术语全球首次出现或全行业五个月跨越生产阶段的证据。
- 架构讨论有两种假设：模型能力足以处理混乱代码，与人类开发体验和Agent体验相似。Fowler建议关注长期易变更性、同任务token成本、当前模型行为；记录了重复代码、关注点混合等观察。Verraes提出设计质量也可对冲AI可用性和价格风险。未有匹配实验或统一架构标准。
- Fowler转述404 Media的付费泄露报道：匿名公司2025年8月账单500万美元、2026年5月1500万美元、预计财年超过1.2亿美元；不是各时点年化支出，原始仪表盘、归属、财年长度及预测方法未核。Accenture非工程任务耗费及Citi/Amazon模型限制同属转述；不能推为全行业成本主因或多个独立实证。Caveman为报道候选做法，未验证质量调整后的总成本。
- 其伦理部分认同Charity Majors的参与式改善观点，同时称本人主持讨论也无突出行动建议；这是价值判断而非参与必然比退出更有效的证据。文章另含DMCA争议及历史阅读，未独立核相关事件或作事实归因。

### 2. 质疑与对标

- 自选参会者观察不能代表软件行业；“证据已存在”与“何时有效已证”不同。缺样本及部署范围，不能套用Gartner周期。
- [[Mechanical-Sympathy-for-LLMs]]、[[Friction-as-Design-Signal]]：token、文件访问、重试、耗时等可提出待检验诊断；固定同任务、模型、工具、预算、正确性及未来变更契约后比较全部尝试及维护成本。不能仅据低token认定架构好，也不能把内部圆桌模拟当真实共识。[[Harness-Engineering]]需区分提示、验证、权限与实际效果。
- [[Tokenpocalypse]]、[[Token-Maxing]]、[[AI-Deployment-Invisible-Costs]]：账单、预测、用量、边际成本及产出价值不同，需真实合同和业务分母。
- [[Agentic-Engineering]]：持久设计理由、抽象及测试可帮助交接，仍需检查生成结果是否满足真实目标；参与者经验不是普遍最优流程。

## 回核与边界

2026-11-29完整回读本地Raw及[canonical](https://martinfowler.com/fragments/2026-07-06.html)（2026-07-06，L71–130核心段）；原文后段其他话题以本地完整文本为准。未核付费404原文、账单、所有参会者帖子、伦理主张效果或独立架构实验。low/mixed（会议观察、作者观点和二手报道），保留原Raw。未从此单篇推断行业普遍性。

## 关联概念

- [[Harness-Engineering]]、[[Agentic-Engineering]]
- [[Tokenpocalypse]]、[[Token-Maxing]]、[[AI-Deployment-Invisible-Costs]]
- [[Mechanical-Sympathy-for-LLMs]]、[[Friction-as-Design-Signal]]
