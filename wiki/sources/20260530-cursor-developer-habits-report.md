---
type: source-summary
title: "The Cursor Developer Habits Report — Spring 2026"
created: 2026-05-30
updated: 2026-11-28
tags:
  - source-summary
  - agentic-engineering
  - developer-productivity
  - coding-agents
raw_state: full
raw_storage: r2
canonical_url: "https://cursor.com/cn/insights"
---

# The Cursor Developer Habits Report — Spring 2026

## 编译摘要

### 1. 开发活动与工作单元

Cursor春季遥测报告显示每开发者每周新增代码行同比约翻倍，每PR新增行数同比约2.5倍；现行图表明确后者是P75而非均值或中位数。Mega PR定义为至少1000行变更；2026-01出现跳升。平均每会话工具调用从03-01的113.63至05-16的145.08（约+28%）；说明调用活动增多，不能单独证明任务变复杂或效率提高。

已接受AI代码行在60分钟后仍存在的比例从01-07的76.6%到05-16的80.6%，增加4个百分点（原文近似76%→81%）。不是PR通过率、首次实现正确率或部署后缺陷率。更长存活期也不能证明质量，删除可能是有益修正。

### 2. 模型经济性与上下文

原报告按七个模型族比较平均request成本、accepted added line成本及CursorBench/任务成本。平均每request历史差异近9倍（Opus 4.7为`$1.57`、Composer 2.5为`$0.18`）；每接受新增行约7倍（Opus 4.6 1.19¢、Composer 2.5 0.18¢）。不是匹配任务的总成本或收益对照；行数并非价值，模型选择、缓存、任务、工具与用户分布可能不同。CursorBench为内部评测，不推导生产质量或当前模型价格。

输入占非缓存input/output token量90%+；输入的价格等效成本占input/output成本从约半数升至近70%，分母不含所有缓存、基础设施及人员成本。cache-read主导总token活动，不代表主导货币成本，也不证明上下文复用导致质量上升。需按真实任务的输入/缓存/输出、延迟、正确率及全部工作成本优化。

### 3. Power user分布与自动化

AI lines/spend/tokens的Gini分别0.77/0.75/0.72，描述不同活动量的集中度，非生产力或收入分布。P99 lines为活跃用户中位46倍，merged PR为活跃PR作者中位15倍，两者分母不同；绝对差距扩大不必然意味着相对差距同速扩大，不能将分位组视为固定人群。未识别技能、模型、工作内容、项目及成本的因果贡献。Automations与SDK增长/security review为作者定性观察，未给可复算规模及质量。

## 证据回核与约束（2026-11-28）

本地Raw L1–105；原入口 https://cursor.com/cn/insights 的同站[现行Insights Lab](https://cursor.com/insights)索引将报告标为July 2026，[独立春季报告](https://cursor.com/insights/developer-habits)含原有五主题、可访问图表数据及方法学。历史剪藏/发布字段为2026-05-30；保留原日期，不宣称已确认首次发布或修订日期。时间序列多用7/28/30日滚动平均；聚合产品与工程遥测排除Privacy Mode用户选择退出的数据（含ZDR），未公开每指标全部样本、缺失与固定队列信息。不是全量用户或行业随机样本。未重跑统计、CursorBench或取得原始数据；不将春季报告与现在入口的11月榜单混算。

**本库综合**：生成、接受、保留、合并、生产交付与业务结果需分别观测；评测质量、返工、维护、实际成本及安全。活动集中不是效用集中。对上下文与模型选型以同任务真实效果权衡，不由活动量推出应采用更复杂架构。

## 关联概念

- [[Developer-Acceleration]]、[[AI-Developer-Power-User-Gap]]
- [[Context-Engineering]]、[[Agentic-Workflow-Token-Efficiency]]
- [[Agent-Harness]]、[[Coding-Agents]]、[[Agent-Generated-PRs]]、[[Agent-PR-Review]]
