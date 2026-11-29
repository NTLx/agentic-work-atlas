---
type: entity
title: Just Do Less
aliases:
  - Just Do Less
  - just do less
  - Do Less
definition: "Ian Silber提出的克制设计原则：先确认需求，适当复用或扩展现有功能，按成熟度及后果分配设计投入"
created: "2026-08-17"
updated: "2026-11-29"
evidence_level: low
claim_type: mixed
tags:
  - design
  - ai-era
  - method
  - openai
related_entities:
  - "[[Ian-Silber]]"
  - "[[OpenAI-Design-Team]]"
  - "[[Systems-Thinking]]"
  - "[[Capability-Overhang]]"
source_raw:
  - "[[20260816-openai-head-of-design-best-time]]"
---

# Just Do Less（少做）

> [!definition] 定义
> Ian Silber在2026年8月设计访谈提出的克制原则：先确认用户需要，优先利用或扩展适当的已有组件和功能，不为不必要的功能发明新设计；按变化速度、产品成熟度及后果分配设计投入。

## 操作化（本库综合）

| 决策 | 条件 |
|---|---|
| 不新增 | 需求已有充分解决方案，新增无可验证收益 |
| 复用或扩展 | 既有组件语义、可访问性、权限和可维护性满足新需求 |
| 新建 | 既有抽象不适合，复用会损害理解、质量或长期维护 |
| 深入打磨 | 高影响、难逆转、长期稳定的交互或关键任务 |

快速试验与长期打磨可以同时存在。新产品同样可以避免无必要功能；成熟企业系统同样可以减少冗余。复用不是目的，不把错误抽象或过时限制强加给新需求。依据真实任务完成质量、理解、错误率、可访问性、上线和维护成本验收，而非组件数量或速度单指标。

## 关键数据点

- [[20260816-openai-head-of-design-best-time]]转录32:08–36:47：Silber建议少做、扩展已有功能；对部分ChatGPT交互投入大量尝试，也对部分早期功能快速试验。100次尝试舍弃99、4h发布是例示，未披露统计分布、功能风险或具体验收指标。
- 同访谈68:36附近回顾Instagram的简单优先原则，明确有时并非正确做法；技术、能力和时延变化可能改变交互需求。并未提出所有重设计浪费或每30天必须重做的规律。

## 前提与局限性

2026-11-29核[Lenny官方节目页](https://www.lennysnewsletter.com/p/openais-head-of-design-this-is-the)及[PodcastShelf转录](https://podcastshelf.com/en/podcasts/lennys-podcast/openais-head-of-design-this-is-the/transcript) L144–167、295–300。low/mixed，作者经验及本库操作化，不是受控设计效率试验；未复听原节目、核实际发布记录或独立用户效果。没有已证稳定企业/零起步产品不适用的排除条件，不与ontology优先于UI视为同一理论。不能因潜在能力与采用有落差就推断应该删减更多能力；保留必要安全、可控性及质量。

## 关联概念

- [[Ian-Silber]]、[[OpenAI-Design-Team]]、[[Systems-Thinking]]
- [[Capability-Overhang]]、[[Build-First-Business-Ontology]]、[[Taste]]
