---
type: entity
title: Simon Willison
aliases:
  - Simon Willison
definition: "独立开源开发者和技术博主，Django共同创建者、Datasette及LLM项目创建者，关注AI辅助编程与安全"
created: 2026-04-10
updated: 2026-11-29
tags:
  - person
  - open-source
  - agentic-engineering
related_entities:
  - '[[Agentic-Engineering]]'
  - '[[Coding-Agents]]'
  - '[[Claude-Code-CLI]]'
  - '[[Explain-Test-Gold-Standard]]'
  - '[[TDD-for-Agents]]'
  - '[[Features-Are-Cheap-Paradox]]'
  - '[[Slop-Proxy]]'
source_raw:
  - '[[What is agentic engineering? - Agentic Engineering Patterns]]'
  - '[[20260410-code-is-cheap]]'
  - '[[20260410-hoard-things-you-know]]'
  - '[[20260410-better-code]]'
  - '[[20260410-anti-patterns]]'
  - '[[20260820-talking-postgres-simon-willison-ai]]'
validated_source: "https://simonwillison.net/about/"
validated_at: "2026-11-29"
---

# Simon Willison

独立开源开发者、技术博主，Django共同创建者，Datasette及LLM（CLI与Python库）创建者。博客自2002年写作，关注LLM、coding agents与AI安全。身份见[作者About页](https://simonwillison.net/about/)及[PyCon US 2025讲者页](https://us.pycon.org/2025/speaker/profile/26/)；不以影响力评价代替证据。

## 核心观点与项目

- [[Agentic-Engineering]]：使用coding agents开发软件；实际执行、反馈、规格和验收是其指南重点，而不是所有AI生成代码自动达到生产标准。
- [[20260410-code-is-cheap]]：降低生成代码的边际成本，不等于消除好代码的验证、集成和维护成本。
- [[20260410-hoard-things-you-know]]：积累可工作的先例，供未来任务组合使用；作者的2024年浏览器PDF OCR案例是个人实践。
- [[20260410-better-code]]：尝试低成本验证、重构及改进指令，明确Compound Engineering归因于Every团队，非Willison首创。
- [[20260410-anti-patterns]]：提交者先审查代码及PR描述，并提供实际验证证据，不能将初审成本无条件转嫁他人。
- [[20260820-talking-postgres-simon-willison-ai]]：以能解释实现作为其个人发布信心判据，兼顾TDD及真实结果；Slop Proxy是其引用/回忆的说法，不认定其首创。

## 关键数据点

- 2002年以来写作个人博客（第一方自述、PyCon履历交叉确认）；Django共同创建者、Datasette与LLM项目见上述身份来源。
- Agentic Engineering Patterns为持续修订指南，相关章节本地记录首发2026-02-23、02-26、03-04、03-10、03-15，不把4月剪藏日期当首发。
- 2024年3月Claude 3 Opus根据两个已有示例生成OCR原型，作者报告数分钟并经数次迭代；非所有项目的平均用时。

## 前提与局限性

2026-11-29核About页L5–10及披露L50–58（作者公开赞助及Prime Radiant工作关系）、PyCon履历；完整回读五篇本地指南Raw及已校准Talking Postgres Source（本轮未重听访谈，历史回核范围见其页）。指南是个人经验与建议，不是独立生产率或安全实验；未核全部项目、国籍、Django精确创建日期或所有术语首创。身份信息与观点分离，避免将观点采纳直接等同效果。没有运行其工具或复现实验。

## 关联概念

- [[Agentic-Engineering]]、[[Coding-Agents]]、[[Claude-Code-CLI]]
- [[Explain-Test-Gold-Standard]]、[[TDD-for-Agents]]、[[Features-Are-Cheap-Paradox]]、[[Slop-Proxy]]
- [[Memex]] — 可复用经验与关联知识的相邻实践
