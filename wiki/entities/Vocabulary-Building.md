---
type: entity
title: Vocabulary Building
aliases:
  - 词汇构建
  - Vocabulary Building
definition: "在解决真实任务的过程中发现、校准并表达领域词汇与技术抽象，使其语义、规则及适用范围可讨论、可实现、可验证。"
created: 2026-05-13
updated: 2026-11-28
tags:
  - programming-theory
  - domain-driven-design
evidence_level: low
claim_type: mixed
related_entities:
  - "[[Conceptual-Model]]"
  - "[[Ubiquitous-Language]]"
  - "[[Programming-Languages-as-Thinking-Tools]]"
  - "[[Cognitive-Debt]]"
  - "[[Bounded-Context]]"
source_raw:
  - "[[What Is Code?]]"
  - "[[Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next]]"
---

# Vocabulary Building（词汇构建）

> [!definition] 定义
> 在解决真实任务的过程中发现、校准并表达领域词汇与技术抽象，使其语义、规则及适用范围可讨论、可实现、可验证；不等于增加命名或建立新框架。

## 关键数据点

- [[What Is Code?]]（Joshi 2026-05-12）本地Raw §Vocabulary in Code、§Bounded Contexts and Local Vocabularies、§Programming Languages As Thinking Tools：作者将编码视为领域与技术词汇的映射及新抽象发现，以Spring、Future API、snapshot isolation伪规格为例。TDD、迭代重构和领域反馈是作者建议，非效果测量。
- [Fowler对Ubiquitous Language的说明](https://martinfowler.com/bliki/UbiquitousLanguage.html)支持通过领域对话校准模型，不等于LLM专用词表。旧关联Cherny访谈编译主要讨论代码生产与Agent管理，未见直接支持词汇构建的论证；保留原关联来源供回溯，本轮未复查访谈全文，不用于本页证据升级。
- 类型、可执行语义、测试及规则是可检查的约束；名词本身只是线索。清晰词汇降低歧义是合理设计假设，未量化其Agent收益。

## 前提与局限性

- 从具体用例、数据和现有系统发现实际词义；写明关键概念的关系、例外及边界，再用最小实现与反例检验。优先复用已有术语和成熟工具。
- 词汇可由人工或Agent协作提出，验收依据是实际语义和行为；不要求全程手工编写、固定TDD流程或预先构建DSL。
- 过度命名、反复重命名及提前泛化可能制造成本；按任务风险和维护需求决定投入。未有本概念的对照效果数据。

## 关联概念

- [[Conceptual-Model]]、[[Ubiquitous-Language]]、[[Bounded-Context]] — 目标和边界。
- [[Programming-Languages-as-Thinking-Tools]]、[[Cognitive-Debt]] — 表达能力及理解差距。
