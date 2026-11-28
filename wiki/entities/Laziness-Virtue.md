---
type: entity
title: Laziness Virtue
aliases:
  - Laziness Virtue
  - 懒惰美德
  - Three Virtues of a Programmer
definition: "以必要的当前投入减少未来重复劳动、认知和维护成本的工程价值取向；并不等于少写代码或回避工作。"
created: 2026-04-21
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - software-engineering
  - programming
related_entities:
  - '[[Martin-Fowler]]'
  - '[[AI-Lacks-Laziness]]'
  - '[[YAGNI]]'
  - '[[Cognitive-Debt]]'
  - '[[Agentic-Engineering-Patterns]]'
source_raw:
  - "[[20260414-martin-fowler-fragments]]"
---

# Laziness Virtue

> [!definition] 定义
> 以必要的当前投入减少未来重复劳动、认知和维护成本的工程价值取向；简化、自动化、复用和文档均可服务于这一目标。

## 关键数据点

- [Perl 官方词汇表](https://perldoc.perl.org/perlglossary#laziness)（衍生自 Programming Perl 第四版）对三美德的解释：laziness 是愿意费力减少总劳动，包括写节省他人劳动的程序及文档；impatience 是对计算机低效的不满，促使程序预先满足需求；hubris 是对作品的自豪，促使编写及维护不招致批评的程序。它们是趣味性工程价值表达，非人格或绩效测量。未核最早版本。
- Bryan Cantrill [The peril of laziness lost](https://bcantrill.dtrace.org/2026/04/12/the-peril-of-laziness-lost/)（2026-04-12）把这一原则扩展至抽象美学及未来维护者的时间；作者同时引用过度抽象和重复复制两类问题。文中代码行数与项目批评属于作者举例及转述，未复查项目，不作质量或AI因果证据。
- [[20260414-martin-fowler-fragments]] 已核编译：Fowler以自己的playlist generator简化个案说明YAGNI，未实际用Agent进行该修改。Cantrill的模型行为批评是观点，参见[[AI-Lacks-Laziness]]。

## 前提与局限性

- 衡量解决任务的完整成本：设计、实现、理解、验收、运行及维护，而非当前工时、代码行数或抽象数量。
- 对重复模式可考虑工具化；仅有一个真实需求时优先简单实现。必要的重构、测试及文档可能增加当前工作却降低后续成本；是否值得取决于真实使用与维护条件。
- 避免把简洁等同于最少字符、把预期复用当事实或以不做必要验证来节约成本。不同任务的总成本最优解可能不同。
- 经典原则及作者扩展是定性工程论述，未实测其AI迁移收益。

## 关联概念

- [[AI-Lacks-Laziness]]、[[YAGNI]]、[[Friction-as-Design-Signal]] — 范围与复杂度判断。
- [[Martin-Fowler]]、[[Cognitive-Debt]]、[[Agentic-Engineering-Patterns]] — 工程反馈与长期成本。
