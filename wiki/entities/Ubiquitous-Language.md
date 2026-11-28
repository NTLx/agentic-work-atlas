---
type: entity
title: Ubiquitous Language (通用语言)
aliases:
  - 通用语言
  - Ubiquitous Language
definition: "DDD中基于领域模型、由领域参与者与开发者共同使用和持续修订的严谨语言，具有明确适用语境。"
created: 2026-05-13
updated: 2026-11-28
tags:
  - domain-driven-design
  - communication
  - software-engineering
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Bounded-Context]]"
  - "[[Vocabulary-Building]]"
  - "[[Conceptual-Model]]"
  - "[[Cognitive-Debt]]"
  - "[[Code-as-Conceptual-Infrastructure]]"
source_raw:
  - "[[What Is Code?]]"
---

# Ubiquitous Language

> [!definition] 定义
> DDD中基于领域模型、由领域参与者与开发者共同使用和持续修订的严谨语言。目的是检验及改善共享理解，而非机械统一所有名词。

## 关键数据点

- [Fowler 2006-10-31说明](https://martinfowler.com/bliki/UbiquitousLanguage.html)明确归因Eric Evans的Domain-Driven Design：领域专家的实际对话是检验语言和模型的途径，语言随团队理解演化。[Bounded Context](https://martinfowler.com/bliki/BoundedContext.html)进一步解释跨语境的同词异义。
- [[What Is Code?]] §Bounded Contexts and Local Vocabularies 将语言用于代码及LLM交互。命名与真实行为一致是候选约束，而非已经实证的Agent性能提升或人机元协议。
- reservation、allocation、hold可能是同义混用，也可能代表不同业务状态；先核语义及行为，不因名称相近即合并。

## 前提与局限性

- 用实际业务场景、例外、状态转换、测试及用户反馈检查共享词义；记录必要同义词、限定词及跨上下文映射。将关键术语落实到适当的代码、接口与文档，不强制所有媒介逐字一致。
- 语言和领域模型都可变；变更需考虑历史数据、外部合同与迁移。对不熟悉领域的Agent或新人提供适用边界及示例，不能假定有词汇就能正确推理。
- 重命名成本和实际收益需匹配；避免建立无人使用的术语表或全局统一词义。未测AI应用的独立因果收益。

## 关联概念

- [[Bounded-Context]]、[[Vocabulary-Building]]、[[Conceptual-Model]] — 语义范围与发现过程。
- [[Cognitive-Debt]]、[[Code-as-Conceptual-Infrastructure]] — 理解与维护。
