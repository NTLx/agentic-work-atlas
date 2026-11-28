---
type: entity
title: Features Are Cheap Paradox
aliases:
  - Features Are Cheap Paradox
  - Features Cheap Paradox
  - Cheaper Features
  - Feature Economics Phase Change
definition: "当部分功能的实现成本下降时，选择、验证、整合与持续维护仍有成本；更多功能不必然带来更多价值。"
created: 2026-08-20
updated: 2026-11-28
tags:
  - product-strategy
  - agentic-engineering
evidence_level: low
claim_type: mixed
related_entities:
  - "[[Jevons-Paradox-for-Knowledge-Work]]"
  - "[[Captain-Mindset]]"
  - "[[Just-Do-Less]]"
  - "[[Capability-Overhang]]"
  - "[[Taste-vs-Judgment]]"
  - "[[Simon-Willison]]"
source_raw:
  - "[[20260820-talking-postgres-simon-willison-ai]]"
---

# Features Are Cheap Paradox（Feature 廉价悖论）

> [!definition] 定义
> 当部分功能的实现成本下降时，选择、验证、整合与持续维护仍有成本；更多功能不必然带来更多价值。这里的悖论是工程启发而非经济学定理。

## 关键数据点

- [[20260820-talking-postgres-simon-willison-ai]]：[官方转写](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison/transcript) 00:51:19–00:52:29，Willison明确建议低成本生成后加强编辑选择，借Winchester Mystery House比喻无节制扩张；01:04附近强调可验证目标和管理经验。为个人实践判断，不是功能成本、职业稀缺性或用户过载的量化研究。
- [Writing code is cheap now](https://simonwillison.net/guides/agentic-engineering-patterns/code-is-cheap/)（初发2026-02-23）区分初步代码生成与满足错误处理、文档、测试、适当非功能需求等完整交付成本，并鼓励低成本试验。不能简化成一律少做。
- 旧页5%用户使用功能数的统计未给可靠分母或原始研究，本轮撤回；[[Capability-Overhang]]仍待单独核验。[[Jevons-Paradox-for-Knowledge-Work]]是候选需求扩张类比，不证明功能增加或价值不增必然发生。

## 前提与局限性

- 比较当前任务目标、候选功能的增量收益与完整生命周期成本；成本下降可能使原不值得做的功能变得值得，也可能使低价值功能挤占验收资源。
- 以用户行为、真实结果、反例及维护负担决定保留、扩展、延后或移除，而非按生成难度、功能数量或固定配额判断。
- 试验与生产承诺分别验收；不因可撤销原型的低成本而自动授权上线。不同领域和团队的瓶颈仍需实测。
- 保留低证据产品原则，不声称判断力已取代所有工程技能。

## 关联概念

- [[Zero-Friction-Scope-Creep]]、[[Just-Do-Less]]、[[YAGNI]] — 选择与范围。
- [[Jevons-Paradox-for-Knowledge-Work]]、[[Capability-Overhang]] — 候选类比。
- [[Captain-Mindset]]、[[Taste-vs-Judgment]]、[[Simon-Willison]] — 编辑选择与责任。
