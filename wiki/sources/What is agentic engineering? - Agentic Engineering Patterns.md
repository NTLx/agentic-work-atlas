---
type: source-summary
title: "What is agentic engineering? - Agentic Engineering Patterns"
created: 2026-05-24
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - coding-agent
  - software-engineering
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/"
---

# What is agentic engineering? — Agentic Engineering Patterns

> Simon Willison，[原文](https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/)创建2026-03-15、修改03-16（历史Raw日期04-10）；本轮核本地全文及现网页正文。作者的工程定义及指南，非实测生产率研究。

## 编译摘要

### 1. 浓缩

- 作者将agentic engineering定义为借助coding agents开发软件；coding agent具备写与执行代码工具，循环调用工具、反馈结果、向目标迭代。不是所有Agent定义必须执行代码，也不是Agent一定达成目标。
- 运行代码能取得实际反馈、测试及迭代；仍需人明确问题、权衡方案、提供工具及检查结果。运行成功不是完整业务正确或生产就绪。无法执行某环境代码时，仍可读写、静态分析或由有权执行者返回证据；不得把未运行的测试称通过。
- 作者认为LLM不会自动从过去错误学习，但更新instructions及harness可以保存经验。区分固定权重、运行时状态及后续训练；写入规则不证明已加载、遵循或跨任务提升。
- 作者沿用Karpathy 2025-02 Vibe Coding原意：不审查的原型级生成，与经审查验证提升到生产标准的方式区分。不是任何AI写代码都叫vibe coding，也不是用coding agent就自动生产级。本文为持续更新的指南，非统一行业术语标准。

### 2. 质疑与对标

- [[Code-Execution]]、[[Coding-Agents]]、[[Agentic-Engineering]]：工具能力、运行证据、开发方法、最终产品质量分别评价。
- [[Agentic-Engineering-vs-Vibe-Coding]]、[[Vibe-Coding]]：验证、审查及责任的差异，而非按工具品牌或代码作者判断。
- [[Agent-Harness]]、[[Verifiable-Agent-Engineering]]、[[Continual-Learning]]：实际反馈、独立验收、权限与经验复用分开。未测试工具或衡量生产率/质量；low/mixed用于观点及定义。

## 关联概念

- [[Agentic-Engineering]]
- [[Coding-Agents]]
- [[Vibe-Coding]]
- [[Agent-Harness]]
- [[Verifiable-Agent-Engineering]]
- [[Agentic-Engineering-vs-Vibe-Coding]]
- [[Code-Execution]]
