---
type: entity
title: TDD for Agents
aliases:
  - TDD for Agents
  - Red-Green TDD for Agents
  - Agent TDD
  - Test-First for AI
definition: "将测试驱动开发的先失败、后实现、再通过及重构反馈用于Agent辅助开发，以建立限定行为的可执行证据；不保证完整覆盖或发布正确。"
created: 2026-08-20
updated: 2026-11-28
tags:
  - verification
  - agentic-engineering
  - agent-verification
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Agent-Verification]]"
  - "[[Code-Cleanliness-Agent-Footprint]]"
  - "[[Explain-Test-Gold-Standard]]"
  - "[[Rubric-Based-Evaluation]]"
  - "[[Simon-Willison]]"
  - "[[Skill-Chains]]"
source_raw:
  - "[[20260820-talking-postgres-simon-willison-ai]]"
---

# TDD for Agents（Agent 时代的 TDD）

> [!definition] 定义
> 将测试驱动开发的先失败、后实现、再通过及重构反馈用于Agent辅助开发，以建立限定行为的可执行证据；不保证完整覆盖或发布正确。

## 关键数据点

- Simon Willison [Red/green TDD](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/)（初发2026-02-23）强调先运行新测试并观察失败，以避免新增测试原本就通过；这是作者采用的实践，并非他发明TDD。
- [[20260820-talking-postgres-simon-willison-ai]]：[官方节目](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison)实际发布2026-08-14；[官方转写](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison/transcript) 00:07:15–00:11:26。作者自述43分钟得到大致可用的SQLAlchemy研究原型，再调整结构；百余测试由主持人提及，作者承认尚未仔细阅读，仅抽看部分使用pytest fixtures针对Postgres、SQLite和DuckDB。希望每行代码被执行是目标，不是覆盖率测量；一周工作约一小时是个人反事实估计，不是受控生产率。
- Jessica Kerr [Adding Correctness Conditions to Code Changes](https://jessitron.com/2026/04/06/adding-correctness-conditions-to-code-changes/)（2026-04-06）提出先增加文档同步的PR检查，再优化AGENTS.md指令；作者将其类比更高层的test-first/property testing，并承认非确定性检查的限制。此为流程验证设计而非单元TDD或已测得可靠性。

## 前提与局限性

- 验收顺序：确认基线→建立真实行为判据→观察预期失败及原因→最小实现→相同判据通过→适用回归和独立检查。重构及合法规格修订按实际需求处理，不能静默削弱oracle。
- 红灯可能来自错误测试、依赖或环境；绿灯只证明已执行断言满足。不能据此保证每行、分支、异常路径、权限及生产环境都被覆盖；若覆盖是要求则实际测量。
- UI、配置、基础设施与一次性高后果任务可以采用契约、集成、E2E、dry-run、样本和终态检查；不强制每项生产改动或所有验证都称为TDD。
- 不将旧[[Code-Cleanliness-Agent-Footprint]]的文件回访统计当成TDD效果，该实验本轮未复核且非同一干预。未运行访谈原型或复测指南。

## 关联概念

- [[Agent-Verification]]、[[Validation-Pipeline]]、[[Rubric-Based-Evaluation]] — 验收合同及反馈。
- [[Explain-Test-Gold-Standard]]、[[Code-Cleanliness-Agent-Footprint]] — 不同证据维度。
- [[Simon-Willison]]、[[Skill-Chains]] — 实践及可选封装。
