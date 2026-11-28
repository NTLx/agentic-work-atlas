---
type: entity
title: Conceptual Model (概念模型)
aliases:
  - 概念模型
  - Conceptual Model
definition: "对问题领域中概念、关系、规则、边界及行为的目的性表示；可由代码、规格、测试和共同语言承载，并随证据修订。"
created: 2026-05-13
updated: 2026-11-28
tags:
  - programming-theory
  - software-design
  - conceptual-model
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Code-as-Conceptual-Infrastructure]]"
  - "[[Vocabulary-Building]]"
  - "[[Bounded-Context]]"
  - "[[Ubiquitous-Language]]"
  - "[[Cognitive-Debt]]"
  - "[[Essential-Complexity]]"
source_raw:
  - "[[What Is Code?]]"
---

# Conceptual Model

> [!definition] 定义
> 对问题领域中概念、关系、规则、边界及行为的目的性表示。代码可以承载模型，也可能与实际领域或团队理解不一致；模型不等同于代码本身。

## 关键数据点

- [[What Is Code?]]（Unmesh Joshi 2026-05-12）本地Raw相关章节回读：区分可执行指令与概念模型；零售与web词汇映射、类型、接口、不变量、Future组合和snapshot isolation伪规格是作者设计例子，非LLM准确率或生产率测量。
- [Fowler Bounded Context (2014)](https://martinfowler.com/bliki/BoundedContext.html)及[Ubiquitous Language (2006)](https://martinfowler.com/bliki/UbiquitousLanguage.html)解释DDD的模型一致性与领域协作；此为对原始术语的补充核验，非Agent实证。
- 模型可以通过命名、数据结构、约束、状态转换、接口、规格和测试表达；表达正确不等于领域模型正确。Agent可以利用这些线索，不保证拥有共享理解。

## 前提与局限性

- 明确模型的用途及适用范围，核对关键业务实体、关系、合法状态、事件、不变量、边界及例外。通过用户/领域证据、测试、数据与真实行为检查；以最小有用表示为准。
- 需要区别概念模型、存储表示、API合同及实现细节。同一概念可能有多个有效表示，也可能在不同上下文含义不同。
- 按任务寿命、风险及协作成本决定建模深度；无须为一次性脚本引入全套DDD。良好命名和测试提供部分约束，不能替代授权、独立验证或真实领域反馈。
- 现有证据是工程论述；未测命名、模型质量对Agent表现的独立效应。

## 关联概念

- [[Code-as-Conceptual-Infrastructure]]、[[Vocabulary-Building]]、[[Bounded-Context]]、[[Ubiquitous-Language]] — 模型的承载、发现和适用范围。
- [[Cognitive-Debt]]、[[Essential-Complexity]] — 理解与真实约束。
