---
type: entity
title: CLAUDE.md
aliases:
  - CLAUDE.md
  - Claude 项目上下文文件
  - 项目级 Agent 记忆
  - 架构上下文文档
definition: "Claude Code按范围及加载规则读取的持久Markdown指令文件，可承载架构决策和工作流约束；属于上下文而非强制权限策略"
created: 2026-05-13
updated: 2026-11-29
tags:
  - AI-Agent
  - documentation
  - Software-Engineering
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Claude-Code-CLI]]"
  - "[[Agentic-Engineering]]"
  - "[[AI-Native-Startup]]"
  - "[[Context-Engineering]]"
  - "[[Agent-Harness]]"
  - "[[Multi-Layer-Memory]]"
  - "[[Compound-Engineering]]"
  - "[[Technical-Debt-Avoidance]]"
  - "[[Three-Layer-Agent-Memory]]"
  - "[[Capability-Map]]"
  - "[[Orchestrators-Tax]]"
source_raw:
  - "[[The-Founders-Playbook-05062026_v3]]"
  - "[[20260127-claude-coding-notes]]"
  - "[[The Anatomy of an Agent Harness]]"
  - "[[20260413-llm-wiki]]"
  - "[[20260528-agentic-ai-2026-landscape]]"
  - "[[20260728-fowler-orchestrator-tax]]"
---

# CLAUDE.md

> [!definition] 定义
> **CLAUDE.md** 是可跨会话复用的 Agent 上下文文件（也有组织、用户及本地作用域）：它把架构原则、业务规则、范围边界、禁止项、验证方式和会话惯例写成可被 Claude Code 自动读取的文件，让每次 coding-agent 会话不必从零重新猜测系统应该如何演化。

## 为什么重要

AI 编码降低了“写代码”的摩擦，也放大了“系统漂移”的风险。没有持久上下文时，每次新会话都可能重新推导技术选择、目录结构、业务边界和实现风格；单个改动看似能运行，多个会话叠加后就会形成互相冲突的局部设计。

CLAUDE.md 的价值不在于给模型更多提示词，而在于把人类已经做过的判断固定成项目可读的外部记忆。它把“为什么这样设计”“哪些东西不要做”“什么证据才算完成”从口头上下文移动到代码库内部，成为 [[Context-Engineering|上下文工程]] 和 [[Agent-Harness|agent harness]] 的一部分。

## 关键数据点

- 《The Founder's Playbook》把 CLAUDE.md 视为 AI-native MVP 的第一批构建产物：先定义架构原则、依赖取舍和阶段性约束，再让 Claude Code 在这些边界内执行。
- 同一来源指出，缺少 specs、architectural decisions 和 context files 时，创始人会在每次会话中反复解释代码库，AI 生成的变更也会偏离原始愿景。
- Karpathy 的 Claude Coding Notes 提醒，简单把偏好写进 CLAUDE.md 并不能消除模型的概念性错误；该案例说明少量指令未消除错误；不能证明指令文件在所有任务中必要，也不是验证层替代品。
- 《The Anatomy of an Agent Harness》以持久文件作为长期上下文例子；文件化用户指令与模型自动记忆仍是不同机制。
- LLM Wiki 方法把 CLAUDE.md / AGENTS.md 视为 schema：它规定知识库结构、工作流和维护约束，使 LLM 从通用聊天者变成受约束的知识维护者。
- [[20260528-agentic-ai-2026-landscape]] 报告 OpenRank Top100 项目中92个存在相关标记，Claude Code痕迹81%；文件树包含配置或忽略规则，非实际运行率、遵守率或CONTRIBUTING被替代的证据。[[20260728-fowler-orchestrator-tax]] 是 Rahul Garg 在 martinfowler.com 发表的单案例，建议长期指令尽量陈述必要事实，2–4并行Agent等阈值仅适用于作者当时设置。

## 应该写什么

| 层面 | 内容 | 作用 |
|------|------|------|
| 架构原则 | 框架选择、模块边界、依赖取舍、弃用方案 | 防止 Agent 重新发明不一致的结构 |
| 业务规则 | 领域词汇、边缘案例、权限规则、不可违反的不变量 | 把领域专知转成可执行约束 |
| 范围边界 | 当前阶段做什么、不做什么、何时允许扩展 | 抑制零摩擦范围蔓延 |
| 工作流约束 | 分支、测试、lint、review、提交惯例 | 让 Agent 的产出可验证、可接收 |
| 稳定决策 | 已生效且跨会话复用的约束及理由 | 临时日志和未确认假设应另存并按需检索 |

## 反模式

- **把 CLAUDE.md 当万能 prompt**：它能改善上下文，但不能替代测试、类型检查、代码审查和安全扫描。
- **只写做法，不写原因**：如果只记录“用 X 框架”，Agent 仍不知道何时不能换框架；真正有价值的是 trade-off 和放弃路径。
- **无限堆积规则**：上下文文件过长会变成噪声源。稳定约束应进入 CLAUDE.md，临时任务细节应进入 issue、计划文件或会话记录。
- **单文件覆盖一切**：大型项目可按实际复杂度采用目录级 CLAUDE.md 或局部规范，以便在确有必要时补充局部约束；是否改善漂移仍需验证。
- **写后不维护**：过期上下文可能引入错误决策；需以来源、版本及实际状态校准。

## 与相邻概念的边界

| 概念 | 区别 |
|------|------|
| [[Claude-Code-CLI]] | Claude Code 是执行环境；CLAUDE.md 是它读取的项目上下文 |
| [[Context-Engineering]] | Context Engineering 是整体信息架构；CLAUDE.md 是其中的项目级、文件化载体 |
| [[Agent-Harness]] | Harness 管理工具、记忆、验证和安全；CLAUDE.md 是长期记忆和 prompt construction 的输入 |
| [[Compound-Engineering]] | Compound Engineering 强调经验沉淀复用；CLAUDE.md 是把沉淀写回代码库的常见机制 |
| [[Technical-Debt-Avoidance]] | 技术债预防依赖验证和设计判断；CLAUDE.md 负责让这些判断跨会话可见 |

## 官方机制回核（2026-11-29）

依据[Claude Code官方Memory文档](https://code.claude.com/docs/en/memory) L139–183、199–225、251–278、362–429、455–499：CLAUDE.md与auto memory为不同机制，前者由用户维护指令，后者由模型记录经验，均不构成强制配置。组织、用户、项目及本地文件有不同作用域；工作目录及祖先文件启动加载，祖先到子级内容拼接而非覆盖；子目录按需加载。`.claude/rules/`可按paths匹配文件，匹配时机及版本限制以文档为准。`@path`导入会展开内容（递归最多4跳），项目外导入涉及额外授权。

现行文档明确直接读取AGENTS.md要求v2.1.277及以上并启用相应内置插件；默认当工作目录及祖先无CLAUDE.md、.claude/CLAUDE.md、CLAUDE.local.md时读取AGENTS.md，组织/用户CLAUDE.md不阻止回退。可配置两者共同读取；早期版本或部分会话仍需通过CLAUDE.md的`@AGENTS.md`导入。直接读取与导入在InstructionsLoaded hook、额外目录和外部导入授权等方面有区别。不要仅靠文件存在推断已加载，可在具体会话检查`/context all`与`/memory`。这不构成对本库实际部署配置的验证。

Auto memory通常按仓库在本机保存，同仓库worktree共享但不自动跨机器/云环境；启动时MEMORY.md索引最多200行或25KB（先达到者），详细主题按需读取；主会话auto memory默认不加载到普通子Agent，fork例外，子Agent可配置自己的记忆。限制针对MEMORY.md，不是所有CLAUDE.md通用200行上限。当前官方文档指出启动加载的CLAUDE.md超过4MiB会被跳过，子目录和路径规则另有限制；实际应精简而非逼近上限。后台与被其他Claude Code启动的会话有auto memory限制。不能把这套机制视为自动跨Agent/跨机器知识同步。

## 前提与局限性

- CLAUDE.md 的有效性依赖团队持续维护；它不是一次性初始化文件。指令文件加载不等于模型遵循；权限、敏感操作、业务不变量由真实工具控制、hook及独立测试强制实施。此前核对官方机制；第133–134轮复读六项关联来源的已审查摘要及其证据边界，校正案例归因。官方产品说明与效果主张分开，整体medium/mixed；未在实际Claude Code会话重测加载、遵守或减少漂移的效果。
- 它适合记录稳定约束、重要权衡和可复用惯例，不适合承载所有临时任务上下文。
- 它可能减少 Agent 猜测，不能保证模型理解正确；关键行为仍需要测试、lint、review 和运行时验证闭环。
- 在多人或多 Agent 项目中，CLAUDE.md 还需要权限、变更审查和版本控制，否则会成为新的治理盲区。

## 关联概念

- [[Claude-Code-CLI]] - 主要读取和执行这类项目上下文的编码 Agent
- [[Context-Engineering]] - 设计 Agent 每次推理看到什么、何时看到
- [[Agent-Harness]] - 将长期记忆、工具、验证和安全护栏组织成可运行系统
- [[AI-Native-Startup]] - CLAUDE.md 是 AI 原生 MVP 防止架构漂移的基础设施
- [[Compound-Engineering]] - 把有效做法写回系统，形成复利
