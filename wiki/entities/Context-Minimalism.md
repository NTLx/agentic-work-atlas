---
type: entity
title: Context Minimalism
aliases:
  - 上下文极简主义
  - Context Minimalist
definition: "Boris Cherny 提出的按需拉取上下文设计偏好：提供充分任务约束及工具，让模型选择获取补充信息；它是 Context Engineering 的候选策略，不是其必然替代阶段。"
created: 2026-06-12
updated: 2026-12-29
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - context-engineering
  - claude-code
related_entities:
  - "[[Claude-Code-CLI]]"
  - "[[Agent-Verification]]"
  - "[[Agent-Harness]]"
source_raw:
  - "[[20260608-reflecting-on-year-of-claude-code]]"
  - "[[20261204-x-poteto-agent-instructions-ablation]]"
---

> [!definition] 定义
> Context Minimalism 是一种 agent 设计哲学：只告诉模型它需要知道的最小信息，让模型自己决定如何获取更多上下文。减少不必要的预填充上下文可能降低干扰，但必须保留关键目标、证据、约束与权限；按需读取也需要可达性和检查。

## 关键数据点

- 历史访谈中 Boris 按 Sonnet 3.5、Opus 4 和当时模型说明个人工作方式变化；并非跨模型对照或所有任务的最优上下文策略。
- 核心原则: "tell the model only what it needs to know and let it figure out the rest"
- 实践: Claude Code 的 harness 越来越 lean，给用户更多空间放自己的 prompt
- 关键前提: 模型需要有"拉取上下文的方式"（工具、文件系统、API 等）

## poteto：把上下文精简变成消融实验（2026-12）

[[20261204-x-poteto-agent-instructions-ablation]] 提议审计 AGENTS.md、Skills、Cursor Rules 和架构/规格文本，把纯粹重复代码的解释删除、可机械化的规则先迁移至 CI/Lint/Types/Tests，并通过 A（完整规则）、B（领域指令）、C（最小根指令）三条件盲法消融验证剩余文本的实际增量。

**证据边界**：该帖提供 Prompt 而非实验数据；其建议的 1–2 个任务×每组 3 次重复不足以证明普遍有效，也不能因文件在这几次任务中未被打开就认定没价值。最小上下文必须保留目标、授权、必要证据和不可机械化的判断；精简后同样需要安全/质量门禁和代表任务回归。

## 前提与局限性

- **依赖模型推理能力**: 如果模型推理能力不足，过少 context 可能导致幻觉或错误决策
- **"minimal" 边界模糊**: 什么是最小必要信息没有明确标准，依赖开发者判断
- **Claude 特定建议**: 这是 Claude Code 团队基于 Claude 模型能力的建议，不一定适用于所有模型
- **需要工具支撑**: 模型必须有拉取上下文的工具（文件读取、搜索等），否则 minimal = 无知

## 关联概念

- [[Claude-Code-CLI]] — Context minimalism 的实践载体
- [[Agent-Harness]] — 精简 Harness 可与按需检索组合，但运行控制与权限检查不应因精简而移除
- [[Agent-Verification]] — 按需取证可以辅助验证，证据充分性和独立判定仍需另验
