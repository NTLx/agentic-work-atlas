---
type: entity
title: AI-First
aliases:
  - AI First
definition: "以AI参与实质构建为设计假设，重新评估工作流、架构和组织职责；改造范围和模式需由任务价值、风险及验证条件决定。"
created: 2026-04-16
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - organizational-design
  - Development-Paradigm
related_entities:
  - '[[Harness-Engineering]]'
  - '[[Agentic-Engineering]]'
  - '[[Machine-Readable-Processes]]'
  - '[[Agent-First-Enterprise]]'
  - '[[Decision-Quality]]'
  - '[[Taste]]'
  - '[[AI-Ready-Organization]]'
  - '[[Organizational-Self-Awareness]]'
source_raw:
  - '[[20260413-why-ai-first-strategy-wrong]]'
---

# AI-First（AI 优先）

> [!definition] 定义
> 以AI参与实质构建为设计假设，重新评估工作流、架构和组织职责，而非仅在既有流程加入助手。该词在此沿用CREAO CTO的工程语境，不是统一的行业成熟度标准；是否采用和重构多大范围取决于任务证据。

## 关键数据点

- [[20260413-why-ai-first-strategy-wrong]]（Peter Pang，2026-04-13，Raw §AI-First Is Not the Same as Using AI / §The Results / §The Human Side）：25人Agent平台公司、10名工程师，作者自报99%生产代码由AI编写，14天内每天3–8次生产部署，旧模式预计同期零发布。参与度和付费转化上升未披露幅度、独立审计或匹配对照；不是净生产率、长期质量或组织重构的独立因果效果。
- 作者称AI辅助提升10–20%、AI-first具有乘数效应，未提供两种模式的对照数据。CTO管理时间60%→低于10%及高强度工作、员工不确定感为自述；减少会议不是已证管理成本或整体收益下降。
- 案例采用monorepo、六阶段CI/CD、三路Claude review并保留人审、feature flags、监控与回归复核。统一代码库是该公司解决跨仓可见性和集成问题的选择，不是AI-first必要条件；三路同模型review不保证错误独立，CI绿不保证需求或安全正确，开关回退不自动撤销外部效果。

## 前提与局限性

| 决策维度 | 评估方法 |
|---|---|
| 保留或重构流程 | 比较现有任务、AI辅助、流程重构等可行路径的净价值与转型成本 |
| 工程架构 | 以实际权限、跨系统可见性、测试与恢复能力为准，而非仓库数量 |
| 验证容量 | 按任务的质量门、积压、返工和风险测量；速度匹配只是容量条件 |
| 人员职责 | 依据领域经验、独立判断、责任和技能再生产分配，不预设初级/资深优劣或固定Architect/Operator比例 |

模型代际进步可能改变可行任务范围，但不由Opus版本或部署频率推定普遍组织优势。原作者一人可承担百人工作的设想是预测，不是已验证规模关系。不同组织可能只需局部改造或可靠确定性自动化；不强制全部职能AI化。

## 关联概念

- [[Harness-Engineering]]、[[Agentic-Engineering]] — 工程能力与实际验证。
- [[Machine-Readable-Processes]]、[[Agent-First-Enterprise]] — 具体工作流和组织分工。
- [[Decision-Quality]]、[[Taste]] — 方向、验收与判断；不意味着人或AI永久独占某项能力。
