---
type: source-summary
title: "Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools"
canonical_url: "https://www.nber.org/papers/w35275"
author:
  - Mert Demirer
  - Leon Musolff
  - Liyuan Yang
created: 2027-01-02
updated: 2027-01-02
tags:
  - source-summary
  - ai-agent
  - software-engineering
  - ai-adoption
  - methodology
evidence_level: medium
claim_type: extracted
source_locator:
  - "NBER Working Paper 35275，封面与摘要：May 2026，revised September 2026；工作论文，未经过同行评审"
  - "Abstract 与 §1 Introduction：研究问题、500,000+ GitHub developers、Microsoft 工具遥测、matched event-study 设计"
  - "§5.3–5.5：工具代际的 commits 活动估计、动态处理效应与稳健性检查"
  - "§6.1、Table 6：项目数、pull request 与 releases 的生产层级结果"
  - "§7 与 Appendix C：四个软件市场的 app 进入和用户使用数据"
---

# Writing Code vs. Shipping Code（NBER Working Paper 35275）

**原文未归档。** 本页定位 NBER Working Paper 35275 的官方记录及其 2026 年 9 月修订版。封面注明工作论文用于讨论，未经同行评审或 NBER 董事会审查。原文版权归作者；本项目未确认可将全文私有留存，因此没有创建 Raw、Registry 记录或归档元数据。

## 研究问题与方法

Demirer、Musolff 与 Yang 研究 AI 编码工具的不同代际如何影响软件生产链中的活动及最终输出。论文结合公开 GitHub 活动数据与 Microsoft 内部工具使用遥测，覆盖 50 万以上开发者，并以同一时期前一年活动相近的用户构造匹配对照，开展事件研究。工具分类包括 autocomplete、开发者协作的 sync agents，以及可异步完成任务的 async agents。

这是匹配观察研究，不是随机分配试验。作者通过 placebo 和多种稳健性检查支持因果解释，但工具采用、模型能力、任务组成与时期变化仍使结果不能与 RCT 直接等同。

## 主要结果

- 提交数估计随工具代际上升：autocomplete 约 30%；包含 sync agents 的累积估计约 180%；再包含 async agents 后约 240%。这些是累积工具代际估计，不表示每一代单独增加相同幅度。
- 增长沿软件生产层级衰减。论文摘要报告 async 阶段提交数约 +240%，项目数约 +80%，实际发布约 +30%；应用市场数据也显示新应用数量增加，但总用户使用量未增加。
- 作者分析了范围扩大与试验性生成两种可能解释，并认为其结果主要符合更多上游活动未进入最终输出的模式。模型中的互补性参数估计为 0.23；这是论文模型与数据下的估计，不是普适的组织参数。

## 适用边界

提交、项目、发布和市场使用是不同观察单位；不能把这些百分比直接相减，当作审核损失或净生产率。观测到活动增加不自动证明代码质量、客户价值、维护成本或企业 ROI 改善。论文的 GitHub 工具采用与开发者、工具和时期构成也不同于企业随机分配的 Copilot 实验和 METR 任务级耗时试验。

## 与 Wiki 的关系

本研究补充 [[AI-Labor-Bottleneck-Shift]] 中的生产层级分析。它与 [[20260227-cui-three-field-experiments-ai-coding-productivity]] 的任务数量估计及 [[20250710-metr-early-2025-ai-experienced-os-dev-study]] 的单任务时间估计应并列解释，不得合并为一个平均提效数字。
