---
type: entity
title: Refusal
aliases:
  - Refusal
  - 拒绝
definition: "人或评审系统根据任务目标、证据和约束拒绝不适合的候选产物并给出可核验的诊断；此处指质量判断，不等同模型安全拒答。"
created: 2026-04-10
updated: 2026-11-28
tags:
  - AI-era
  - human-skill
  - decision-making
evidence_level: low
claim_type: mixed
related_entities:
  - "[[Judgment]]"
  - "[[Taste]]"
  - "[[Specificity]]"
  - "[[Competent-Output]]"
  - "[[Ownership]]"
source_raw:
  - "[[Good Taste the Only Real Moat Left]]"
  - "[[Taste for Makers]]"
---

# Refusal（拒绝）

> [!definition] 定义
> 人或评审系统根据任务目标、证据和约束拒绝不适合的候选产物并给出可核验的诊断。本页讨论质量判断，不等同模型安全拒答、权限拒绝或[[AI-Restraint]]的运行时控制。

## 关键数据点

- [[Good Taste the Only Real Moat Left]]：Raj Nandan Sharma 2026-04-08观点文章，主张用注意、拒绝与精确诊断衡量品味；建议生成10–20个版本、逐个说明失败原因、加约束修改并实际发布观察。10–20是练习建议，7/10是修辞，不是评分实验、输出分布或最优样本量。
- [[Taste for Makers]]：2026-11-28回核[Paul Graham官方文章](https://paulgraham.com/taste.html)（2002-02）；作者讨论简单、解决正确问题、重设计、借鉴与创作环境。是跨领域经验论述而非AI评审对照试验。精确批评可能仍然错误，人的责任或品味并不保证优于模型。
- Sharma强调实际构建、领域约束及承担后果，反对将人局限于选择器；不能推出拒绝是唯一稀缺能力或AI无法原创。

## 前提与局限性

- 先确认目标和可核验约束，再区分事实/逻辑缺陷、风险违规、任务适配不足与风格偏好。拒绝理由可包含具体证据、缺口、影响及修订验收条件。
- 按任务成本及价值比较直接修订、生成候选、接受、延迟或拒绝；无需机械生成多个版本、拒绝多数或追求更挑剔。
- 用实际结果、用户反馈、独立评审或复验校准判断；不以理由长度、细节数量、自信或拒绝率代替判断质量。未有可泛化阈值或训练效应数据。

## 关联概念

- [[Judgment]]、[[Taste]]、[[Specificity]] — 质量与适配判断。
- [[Competent-Output]]、[[Ownership]] — 产物价值与责任。
- [[AI-Restraint]] — 相邻但不同的系统行为控制。
