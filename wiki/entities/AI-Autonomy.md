---
type: entity
title: AI-Autonomy
aliases:
  - AI 自主性
definition: "本库对 AI 在任务执行中自主决策程度的工作性概念；Anthropic 的 1–5 任务/产物量表与 Berkeley 的 SDLC 责任转移分级是互补框架，不能合并成单一自治分数"
created: 2026-06-30
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - ai-labor
related_entities:
  - "[[AI-Use-Rhythm]]"
  - "[[AI-Artifact-Classification]]"
  - "[[Software-Development-Autonomy-Levels]]"
source_raw:
  - "[[20260626-anthropic-economic-index-june-2026-report]]"
  - "[[20260726-berkeley-auto-software-dev]]"
---

# AI-Autonomy

> [!warning] 证据身份与边界
> Anthropic Economic Index 提供 Claude 使用遥测中的任务/产物自主性比较；Berkeley 来源提供 position paper 的 Code/Pipeline/Demand autonomy 框架。前者测观察到的产品使用模式，后者讨论 SDLC 责任如何转移；二者不能互相当作同一量表，也不能从中推出所有 AI 产品的自治能力。

## 定义

AI在任务执行中获得的自主决策空间是工作性概念。Anthropic的1–5量表是对观察到的会话中判断委托程度的分类，不是通用的权限、能力、可靠性或安全认证。具体产物类别只体现样本平均倾向。

## 关键数据点

- **在 Anthropic 样本中**，Claude Code 比 Chat/Cowork 具有更高自主性：图示31种产物中26种更高；全会话平均差为0.37点。这是产品/任务分布结果，不是模型本体的通用自治排名。
- **产物类别层面的相关性**：Chat/Cowork中各类产物的平均自主性与Token中位数相关（r=0.68），不是逐任务因果效应或按实际价格核算的成本。
- **产品与任务构成**：整体0.37点差异中约2/3由同类任务更高委托解释，约1/3由产物组合解释；仅Sonnet会话仍有0.26点差异。Claude Code中Opus占54%，Chat/Cowork为10%。这些是观察性分解及分层比较，不能隔离产品、用户选择或任务复杂度的因果贡献。
- **反例**：数据/表格产物Chat/Cowork为3.09、Claude Code为2.74；约70%的差异来自任务组合，前者偏财务建模/仪表盘，后者偏精确提取/标注。不能把产品平均排名当作每类任务的排序。

## 样本中平均自主性较高的产物

- 创建应用和网站
- 游戏开发
- 演示文稿设计
- 需要持续判断的任务

## 样本中平均自主性较低的产物

- 数学计算
- 翻译
- 问答

## 前提与局限性

- 自主性量表是主观的，可能受任务复杂度影响。
- 数据仅基于 Claude，其他 AI 工具可能不同。
- 自主性与价值、实际成功率、授权范围及后续维护责任不能互相代替。

2026-11-29回核[Anthropic Cadences](https://www.anthropic.com/research/economic-index-june-2026-report) L131–141、脚注8/11/12（2026-04-10至06-10样本）及[Berkeley博客](https://rdi.berkeley.edu/blog/auto-software-dev/) L16–52，回读两份既核Source。Berkeley三级描述SDLC责任转移：I设计实现，II测试/审计/部署，III进一步识别需求（仍受初始使命约束）；横切规格粒度、持续时间、监督方式。它不提供1–5换算、通用能力排名或成熟度认证。建议按任务分别记录委托决策、实际权限、监督、完成率、持续时间及总成本，按风险授权并独立验收，而不是最大化自治分数。未复算遥测/分类器或运行各产品，保留medium/mixed及历史索引，不恢复Raw字节。

## 关联概念

- [[AI-Artifact-Classification]]：自主性水平与产物类型相关。
- [[AI-Use-Rhythm]]：使用时间与自主性是不同观测维度，当前来源未建立从时间推断自主性的规则。
- [[Labor-Market-Impact]]：自主性可能影响劳动力市场结构。
- [[Software-Development-Autonomy-Levels]]：框架互补——本实体测任务类型的自主分布（1-5 量表），后者分 SDLC 阶段的责任转移（三级自治）。
