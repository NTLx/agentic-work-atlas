---
type: entity
title: Thin-Harness-Fat-Skills
aliases:
  - Thin Harness Fat Skills
definition: "一种 Agent 架构取向：把领域知识和可复用工作方法尽量封装为 Skills，同时让 Harness 聚焦跨任务的上下文、权限、工具、验证与运行时控制；‘薄/厚’是复杂度放置的权衡，不是普遍定律。"
created: 2026-05-13
updated: 2026-12-29
tags:
  - AI
  - agent
  - architecture
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[GBrain]]"
  - "[[Harness-Engineering]]"
  - "[[Agent-Harness]]"
  - "[[Progressive-Disclosure]]"
  - "[[LLM-Wiki]]"
  - "[[Agent-Workflow-Patterns]]"
  - "[[Latent-Space-vs-Deterministic]]"
source_raw:
  - "[[深度解析LLM Wiki  Obsidian-Wiki  GBrain：Agent时代知识的“自组织”与“自进化”]]"
  - "[[The Anatomy of an Agent Harness]]"
  - "[[20260803-google-agent-skills-build-test-scale]]"
  - "[[2608.19880-envharness-agent-learning]]"
  - "[[20261204-x-poteto-agent-instructions-ablation]]"
---

# Thin-Harness-Fat-Skills

> [!definition] 定义
> 将领域知识和可复用方法放在可独立维护的 Skill 中，同时将跨任务的控制、运行时保障和公共能力保留在 Harness。这是复杂度放置策略，不是要求平台只剩调度器。

## 关键数据点

### 证据与层级

- [[GBrain]] 与知识系统案例提供这种设计取向；不证明知识覆盖必然是最大瓶颈或新增Skill的边际价值必然高于平台优化。
- [[20260803-google-agent-skills-build-test-scale]] 描述Google内部OWNERS、EVAL、lint、链接及提交/每周评测。维护责任转移而非消失；这些内部约定不是所有Skill的通用格式。已回查 [Agent Skills specification](https://agentskills.io/specification)：SKILL.md必需，脚本/参考材料/资产可选，allowed-tools仍为实验性字段。声明不等于运行时强制权限。
- [[2608.19880-envharness-agent-learning]] 讨论通过环境包装及阶段/契约改变交互条件；只支持 Harness 有必要承载跨任务控制的可能性，不证明某种厚度普遍最佳。

## Skill 是否真正带来质量增量，应与其文字长度分开测量（2026-12）

[[20261204-x-poteto-agent-instructions-ablation]] 将 Agent-facing 文本分为：重复代码事实、可用编译器/Lint/Test 强制执行的规则、不可机械化的判断。作者建议先把可执行项搬到可信控制层，再通过匿名化的 A/B/C 指令消融评测 Skill/规则的增量，而不是假设 Skills 越多越有效。

**本库综合**：Skill 可以同时包含提示词、脚本、引用和工具入口；移除整个 Skill 可能改变可用能力，不能被称为“只删文字”。应保持工具/环境/执行权限和安全门禁不变，先实验性关闭明确的文字层，再依据真实质量、成本、失败路径和关键不变量决定保留或撤回。原帖未报告可复现性能数据。

## 前提与局限性

### 设计决策

| 问题 | 优先放置 |
|---|---|
| 领域解释、任务方法、示例、可复用知识 | Skill；按需加载、独立验证及维护 |
| 权限、预算、关键禁止动作、状态恢复、公共验证 | 运行时或资源端的可信控制；不能仅靠Skill自行约束 |
| 确定性计算、结构校验 | 使用实际适配的脚本或公共组件；可由Skill引用 |
| 语义路由、上下文选择、异常诊断 | 按需由Harness或Skill承担；用代表任务测误选、遗漏和成本 |

薄/厚不是产品分类：Claude Code、OpenClaw、GBrain等可能同时使用通用Harness及领域Skill；不以品牌或组件数量推断安全、性能和可维护性。Skill也可能包含确定性代码，Harness也可能含模型判断；与 [[Latent-Space-vs-Deterministic]] 的连接是职责/可验证性而非固定二分。

优先复用既有可信控制与已验证Skill；只有实际重复、冲突、成本或风险证据说明需要迁移职责时才改变分层。知识密集、实时控制、多Agent等场景应分别测量任务成功、权限、延迟、失败恢复、维护成本及独立回归；不能通过把代码改放到Skill来绕过强制控制。

## 关联概念

- [[Harness-Engineering]]、[[Agent-Harness]] — 公共能力与运行时保障。
- [[Progressive-Disclosure]]、[[LLM-Wiki]] — 按需知识装载与持久编译。
- [[Agent-Workflow-Patterns]]、[[Latent-Space-vs-Deterministic]] — 按工作结构和风险分配职责。
