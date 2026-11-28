---
type: entity
title: Friction as Design Signal
aliases:
  - Friction as Design Signal
  - 摩擦作为设计信号
definition: "将开发过程的困难、反复失败或理解阻力当作待诊断的反馈；验证其来自必要约束、设计缺陷或可消除成本后决定如何处理。"
created: 2026-05-22
updated: 2026-11-28
tags:
  - Software-Engineering
  - AI-Agent
  - human-skill
evidence_level: low
claim_type: mixed
related_entities:
  - "[[Essential-Complexity]]"
  - "[[Ownership]]"
  - "[[Judgment]]"
  - "[[Agentic-Engineering]]"
  - "[[Technical-Debt-Avoidance]]"
  - "[[Vibe-Coding]]"
  - "[[YAGNI]]"
  - "[[AI-Restraint]]"
  - "[[Code-as-Conceptual-Infrastructure]]"
  - "[[Zero-Friction-Scope-Creep]]"
source_raw:
  - "[[Why I Don’t Vibe Code]]"
  - "[[20260531-thoughts-hmmz]]"
---

# Friction as Design Signal（摩擦作为设计信号）

> [!definition] 定义
> 将开发过程的困难、反复失败或理解阻力当作待诊断反馈。摩擦是信号候选，不是架构错误或学习效果的证明。

## 关键数据点

- [[Why I Don’t Vibe Code]]：Jacob Harris 2026-03-05个人观点，回读本地Raw全文。他用LLM处理ImageMagick参数等小任务；自述通过close reading、暂停、散步、ADR理解设计理由、审视初始假设。引Brooks的essential/accidental complexity区分，承认模型可能改善；并非手工流程与Agent对照实验。对真实社会、事故及心理学的举例未独立核验，不用作工程效果证据。
- [[20260531-thoughts-hmmz]]：已核销个人经历，低摩擦生成伴随非计划项目及维护负担，未提供注意力/项目价值的匹配对照。此处仅引为承诺与范围筛选的候选机制。
- 不能由难写代码直接断定架构错误，由流畅生成断定没有理解，或由人工停顿断定学习改善。摩擦可能来自新手、工具错误、必要复杂性、错误抽象、目标不清或协作权限。

## 前提与局限性

| 信号 | 先核验 | 候选处理 |
|---|---|---|
| 重复操作或工具失败 | 环境、文档、输入、权限 | 修工具、自动化或简化 |
| 难以描述行为或写测试 | 任务合同、真实边界、反例 | 澄清、建模、最小验证 |
| 反复重写或复杂度增长 | 实际失败、现有抽象、替代设计 | 缩小范围，必要时记录决策 |
| 责任或维护不清 | owner、用户影响、预算 | 设权限、验收及停止条件 |

- 同类失败反复出现应诊断而非无条件延长循环。只保留有可观察收益的停顿、审查或门禁；以测试、实际状态、维护成本和学习迁移检查效果。
- ADR适于有重要取舍或长期影响的决策，不要求所有任务先写ADR、逐行人工理解或固定四类摩擦。Agent可辅助诊断及重构；不因生成成本低而扩大范围。
- 未有本概念的直接对照效果证据；保留低证据候选方法。避免将痛苦、努力或速度视作质量代理。

## 关联概念

- [[Essential-Complexity]]、[[Code-as-Conceptual-Infrastructure]] — 建模及边界。
- [[Ownership]]、[[Judgment]]、[[Agentic-Engineering]] — 诊断与验收。
- [[Technical-Debt-Avoidance]]、[[Vibe-Coding]]、[[YAGNI]]、[[AI-Restraint]]、[[Zero-Friction-Scope-Creep]] — 可选控制及范围管理。
