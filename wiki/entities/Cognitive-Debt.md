---
type: entity
title: Cognitive Debt
aliases:
  - 认知债务
  - Cognitive Debt
definition: "软件系统演化过程中团队共享理解不足或流失，导致未来解释、判断、维护与安全变更成本上升的风险；不等同于代码缺陷或单个开发者不熟悉全部细节。"
created: 2026-05-13
updated: 2026-11-28
tags:
  - software-engineering
  - technical-debt
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Conceptual-Model]]"
  - "[[Vocabulary-Building]]"
  - "[[Technical-Debt-Avoidance]]"
  - "[[Code-as-Conceptual-Infrastructure]]"
  - "[[Ubiquitous-Language]]"
source_raw:
  - "[[What Is Code?]]"
  - "[[20260410-better-code]]"
---

# Cognitive Debt

> [!definition] 定义
> 软件系统演化过程中团队共享理解不足或流失，导致后续解释、判断、维护和安全变更更困难。生成速度超过理解形成只是可能机制；团队可以合理分工，不要求每个人理解所有细节。

## 关键数据点

- [[What Is Code?]]（Unmesh Joshi，2026-05-12，Raw §Cognitive Debt）：代码同时是指令和概念模型；LLM可能引入团队未理解的词汇与结构。该文是工程论述，不是认知债的发生率、维护成本或因果测量。
- 其引用的Margaret-Anne Storey [Triple Debt Model](https://arxiv.org/abs/2603.22106)（2026-03-23；[ACM条目](https://doi.org/10.1145/3807966)）区分技术债、团队共享理解流失与意图未外显。2026-11-28仅核原论文题录及公开索引摘要，全文HTML/ACM访问失败；不将三债关系写作已验证模型，也未新增入库来源。
- [[20260410-better-code]]：低改动成本也可用于清理命名、重复和边界；不证明AI单向增加认知债。测试通过、代码质量和理解程度需要分别测量。

## 前提与局限性

| 风险 | 候选检查 |
|---|---|
| 技术债 | 依赖、维护成本、缺陷与结构 |
| 认知债 | 能否解释关键不变量、预测变更影响、独立定位异常、完成交接 |
| 意图债（外部框架） | 是否记录目标、约束、选择理由、责任及验收 |

- 以真实变更、交接或故障复现检查理解，不用类名、LOC、文档数量或单个测试结果替代。新抽象需有实际语义和用途；必要时通过小范围修改、测试、ADR或领域协作重建理解。
- 理解可以借助AI、代码、测试与团队记忆，不必逐行手写；人或团队需能按任务承担实际维护责任。一次性可丢弃产物可采用不同理解要求，仍需考虑执行风险。
- 本库使用的是工程风险概念，不是经过校准的债务金额或技能退化指标；没有可泛化的阈值、利息公式或干预效果。

## 关联概念

- [[Conceptual-Model]]、[[Vocabulary-Building]]、[[Ubiquitous-Language]] — 共享理解的载体。
- [[Technical-Debt-Avoidance]]、[[Code-as-Conceptual-Infrastructure]] — 结构与知识治理。
- [[Cognitive-Surrender]] — 单次判断行为与团队长期理解风险不同。
