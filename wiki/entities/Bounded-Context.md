---
type: entity
title: Bounded Context (限界上下文)
aliases:
  - 限界上下文
  - Bounded Context
definition: "DDD中明确某个内部一致的模型适用范围及其与其他模型关系的战略设计模式；不是部署、权限或Agent上下文窗口的同义词。"
created: 2026-05-13
updated: 2026-11-28
tags:
  - domain-driven-design
  - software-architecture
related_entities:
  - "[[Ubiquitous-Language]]"
  - "[[Vocabulary-Building]]"
  - "[[Conceptual-Model]]"
  - "[[Code-as-Conceptual-Infrastructure]]"
  - "[[Integration-Wall]]"
source_raw:
  - "[[What Is Code?]]"
evidence_level: medium
claim_type: mixed
---

# Bounded Context

> [!definition] 定义
> DDD中的战略设计模式：明确某个内部一致的模型的适用范围，以及与其他模型的关系。语义边界并不自动成为进程、网络、权限或上下文窗口的边界。

## 关键数据点

- [Fowler 2014-01-15说明](https://martinfowler.com/bliki/BoundedContext.html)：大组织的单一模型统一困难；不同上下文可以拥有独立概念和共有概念的不同模型，通过显式映射集成。边界可能来自团队语言、历史、文化或表示方式；同一应用中内存与关系数据库模型也可能不同。
- [[What Is Code?]] 本地Raw §Bounded Contexts and Local Vocabularies 将此用于局部词汇及AI coding；是设计观点，未测Agent错误减少程度。
- 例：订单中的Product指可销售对象，物流可能更关心重量和包装，计费关心税务规则。此为本库示例；不要据此假定每个系统均需三个服务。

## 前提与局限性

- 找到概念、规则、生命周期、团队责任或表示差异，按需求确定边界，记录跨边界映射及依赖。内部一致性和集成正确性分别验证。
- 目录、模块、文档、测试可帮助表达语义边界；DDD不要求每个上下文一个微服务或数据库。相反，部署分割也不证明存在语义边界。
- 提供Agent相关上下文和接口约束可减少猜测的机会，但实际收益需测试；权限隔离、数据安全及事务一致性需另行实施。
- 多边界的翻译、同步、运维成本需与统一模型成本比较；避免无实际差异的过度拆分。

## 关联概念

- [[Ubiquitous-Language]]、[[Vocabulary-Building]]、[[Conceptual-Model]] — 本地语义。
- [[Code-as-Conceptual-Infrastructure]]、[[Integration-Wall]] — 设计及集成。
