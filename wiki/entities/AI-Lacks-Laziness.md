---
type: entity
title: AI Lacks Laziness
aliases:
  - AI Lacks Laziness
  - AI 缺乏懒惰美德
  - AI 不懒惰
definition: "Cantrill提出的风险假设：若AI生成流程不承担或不优化后续维护成本，低生成成本可能诱发不必要复杂性；不是模型固有属性。"
created: 2026-04-21
updated: 2026-11-28
evidence_level: low
claim_type: mixed
tags:
  - software-engineering
related_entities:
  - '[[Laziness-Virtue]]'
  - '[[AI-Restraint]]'
  - '[[Martin-Fowler]]'
  - '[[YAGNI]]'
  - '[[Cognitive-Debt]]'
  - '[[Agentic-Engineering-Patterns]]'
source_raw:
  - "[[20260414-martin-fowler-fragments]]"
---

# AI Lacks Laziness

> [!definition] 定义
> Cantrill提出的风险假设：若AI生成流程不承担或不优化后续维护成本，低生成成本可能诱发不必要复杂性。这里的懒惰是工程比喻，不是模型心理属性。

## 关键数据点

- Bryan Cantrill [The peril of laziness lost](https://bcantrill.dtrace.org/2026/04/12/the-peril-of-laziness-lost/)（2026-04-12）原文把生成规模与维护简洁性的冲突作为警告。作者认为模型不会自然优化未来维护者时间；未提供模型对照、总体成本或长期质量测量。其项目批评与代码行数未独立核验。
- [[20260414-martin-fowler-fragments]]（2026-04-14）转引该观点，并报告作者手工简化playlist generator的个案。LLM可能过度设计是反事实担忧，不能把该个案计为一次Agent失败。
- [Willison Writing code is cheap now](https://simonwillison.net/guides/agentic-engineering-patterns/code-is-cheap/)（初发2026-02-23）区分生成与交付好代码的成本，同时主张有边界地探索低成本候选。两种观点可并存，不证明所有生成增加维护成本。

## 前提与局限性

| 检查点 | 处理 |
|---|---|
| 当前需求 | 删除、推迟或复用不必要新增项 |
| 变更范围 | 最小满足行为合同；不混入无关重构 |
| 长期成本 | 检查抽象、依赖、配置、迁移与维护 |
| 验证 | 以真实结果和回归证据确认，避免为减少代码量牺牲正确性 |

- 模型运行有token、时间、配额和系统成本，人类也可能过度设计。不能将人类/AI划分为简洁与膨胀两个固定阵营。
- 允许Agent提出删除、合并、复用或不变更方案；只在真正降低总成本且满足约束时采纳。未验证通过某种奖励或提示即可可靠改善维护性。
- 保留低证据风险假设，按具体模型、任务、流程及长期结果测试，不作为模型普遍定律。

## 关联概念

- [[Laziness-Virtue]]、[[YAGNI]]、[[AI-Restraint]] — 简洁与停止条件。
- [[Martin-Fowler]]、[[Cognitive-Debt]]、[[Agentic-Engineering-Patterns]] — 来源及工程约束。
