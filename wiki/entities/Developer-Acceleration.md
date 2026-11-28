---
type: entity
title: Developer Acceleration
aliases:
  - Developer Acceleration
  - 开发者加速
definition: "AI辅助开发与研发中的执行活动、任务完成、人工投入及实际交付效率变化；活动量与运行时长不等于生产力。"
created: 2026-05-30
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - developer-productivity
  - coding-agents
related_entities:
  - "[[Coding-Agents]]"
  - "[[Agentic-Engineering]]"
  - "[[Agent-Generated-PRs]]"
  - "[[Agent-Harness]]"
  - "[[Jevons-Paradox-for-Knowledge-Work]]"
source_raw:
  - "[[20260530-cursor-developer-habits-report]]"
  - "[[20260908-openai-research-acceleration-agentic-productivity]]"
---

# Developer-Acceleration（开发者加速）

> [!definition] 定义
> AI辅助软件与研发工作中的执行活动、任务完成、人工投入及实际交付效率的变化。Cursor报告和OpenAI内部研究提供不同层次的活动数据；不能用代码量或Agent运行时间直接定义生产力。

## 关键数据点

| 指标 | 历史观测 | 证据边界 |
|---|---|---|
| 每开发者周新增行数 | Cursor春季报告同比约翻倍 | 代码规模非价值 |
| 每PR新增行数 | P75同比约2.5倍 | 非均值、中位或合并速度 |
| Mega PR | ≥1000行变更，2026-01跳升 | 非工作能力或审查质量证明 |
| 平均会话工具调用 | 03-01 113.63→05-16 145.08 | 约+28%，非任务难度测量 |
| 已接受AI行60分钟留存 | 76.6%→80.6% | 非批准率、正确率或长期质量 |
| Agent-workdays/人类工作日 | OpenAI 2026-08中旬3.1 | 运行时长，不是产出倍数 |
| 成功的4–8小时任务含干预 | 过去6个月超过一半 | 成功任务条件比例，非失败率 |

Cursor数据沿用[[20260530-cursor-developer-habits-report]]第59轮回核：选择退出的数据不纳入，非固定队列或行业随机样本。OpenAI [2026-09-06官方报告](https://openai.com/index/research-acceleration-view-inside-openai/) §1–3及方法附录明确API价格折算中位研究者日均超过600美元、P90超过7000美元，非内部实际推理成本；研究者包括基础设施、项目管理及支持角色，覆盖大部分而非全部Agent使用。并发图描述每日峰值并计入子Agent，不等于典型人员全天稳定四并发。任务难度以预计人类工时代理，成功率图排除结果不确定及少于50会话或50独立用户的点；并非随机对照。

## 从运行时到真实结果

[[20260908-openai-research-acceleration-agentic-productivity]]是Tunguz对同一官方数据的二手解释。脚注以两班夜间工作和50% yield假设推导约2倍交付；干预比例来自成功任务，并非全任务废品率或半数价值损失。运行时可以重叠，干预可能补充信息、审批、纠错或协作，未披露其耗时与反事实结果。因此不把3.1工时、50%干预或2倍产出混为同一个实测指标。

官方还报告实验次数与Codex采用同时上升，并指出可用计算资源也增长；实验活动与研究进展的因果关系未隔离。安全控制及任务可用性也会改变运行规模，不因利用率提高而降低控制。

## 前提与局限性

2026-11-28回核OpenAI正文及通用方法附录、Tunguz原文与脚注，沿用已核Cursor数据。未取得图表详细弹窗方法、逐任务记录、真实成本或独立复算。组织指标应按可比任务记录投入、实际完成、人工干预及返工、审查和维护成本、业务结果与安全。不能从活动增长推断全部开发者获益，也不能从干预次数推断失败。未更改任何执行或计费系统。

## 关联概念

- [[Coding-Agents]]、[[Agentic-Engineering]] — 执行方式。
- [[Agent-Generated-PRs]]、[[Agent-PR-Review]] — 产物与审查。
- [[AI-Developer-Power-User-Gap]]、[[Jevons-Paradox-for-Knowledge-Work]] — 分布与需求。
- [[Input-Output-Outcome]]、[[Agent-Harness]]、[[Agent-Verification]] — 指标与真实验收。
