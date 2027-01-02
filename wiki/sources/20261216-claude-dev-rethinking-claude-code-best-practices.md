---
type: source-summary
title: "Rethinking Claude Code best practices"
canonical_url: "https://claude.dev/blog/rethinking-claude-code-best-practices/"
author: "Lydia Hallie"
published: 2026-12-16
created: 2027-01-02
updated: 2027-01-02
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - agent-harness
  - agent-security
  - verification
source_locator:
  - "Remove unnecessary instructions：重新审计 CLAUDE.md"
  - "Auto Mode、allow rules 与 classifier 的边界"
  - "Deny rules、sandbox 与不可逆操作保护"
  - "Acceptance tests、verify skill、hooks 与 CI"
  - "Cloud sessions、review 与 session orchestration"
---

# Anthropic：Rethinking Claude Code best practices——把长时自治建立在 Harness 与环境上

## 核心变化

Lydia Hallie 总结 Claude Code 团队实践的变化：早期最佳实践主要围绕 Prompt 和上下文，开发者需要频繁提醒、批准命令和纠正 Agent；随着模型能够持续工作数小时并并行运行多个 Session，最佳实践转向 setup、权限、隔离、验证和编排。当人类退出某个环节，必须由模型、Harness 或执行环境中的其他机制接管，而不是让控制缺口自然出现。

文章将治理责任拆成四类：Steering（模型理解目标并规划）、Approving（权限模式处理日常批准）、Checking（测试、Hooks、CI 和独立 Review）、Orchestrating（主 Session 与多个工作 Session 协作）。

## 关键实践

### 1. 消除过时的 Prompt 仪式

随着模型升级，旧版 CLAUDE.md 中的目录导览、全大写 IMPORTANT/MUST、逐步操作指令、旧模型错误补丁，可能变成噪声甚至诱导错误路径。应保留模型无法从代码中观察到的事实、项目特有约束和测试命令；真正的硬规则应尽量转化为可执行控制。文章建议通过 prompt-audit 检查规则是否仍然必要，并说明保留规则的原因。

### 2. 将日常批准与硬性禁止分开

Auto Mode 使用独立 classifier 对大量命令进行风险判断，允许常见安全操作并阻止部分危险命令，但它仍是模型判断而非形式化保证。文章引用一项 1,053 名付费测试者的受控实验：人工参与者识别特意植入危险命令的比例约 14%，Auto Mode 阻止同类命令约 89%。这只比较特定实验中的识别表现，不说明真实会话中的危险命令频率或整体安全率。

旧的宽泛 allow rules 可能绕过 classifier；因此需要审计权限。对读取密钥、丢弃未提交工作、强制重置、删除数据、合并或发布等难以撤销的操作，应使用 deny rules 或环境隔离。Sandbox 限制命令可触及的文件、凭据和网络范围；权限控制不能只依赖对话中的“不要做”。

### 3. 把正确性检查变成执行路径的一部分

文章强调先定义验收标准，再让 Agent 实现；提供可运行的应用环境、快速测试和验证脚本；用 Stop Hook 在任务结束前运行检查；CI 对每个 PR 执行同一验证；独立 Reviewer 关注 CI 未覆盖的失败模式。测试、Hooks 与 CI 能确定性检查的事情，不应仅靠 Prompt 反复提醒。

### 4. 长时 Session 与多 Session 编排

云端长任务需要受限环境、最小网络域、假测试凭据、可重复 setup 和清晰的完成标准。一个主 Session 可按任务建立独立 Session/Worker，各自使用独立 worktree 或 sandbox；协调模式包括分解任务、并行尝试、跨 Session 查阅历史。作者特别指出云端 Project Thread 未必继承仓库中的 deny rules 与 hooks，因此必须用 CI 和项目级完成标准补足。

## 与既有知识的关系

本文直接补强 [[Agent-Harness]]、[[Verifiable-Agent-Engineering]]、[[Agent-Security]]、[[Claude-Code-Automation]] 和 [[Agent-Containment]]。它与 [[20261208-claude-dev-unhobbling-agent-harnesses]] 的共同点是：模型变强后应重新审计旧提示和脚手架；差别是本文把重点放在长时间无人监督时的权限、环境和验证责任转移。

## 批判与边界

这是一篇 Anthropic 自家工具的最佳实践文章，兼有产品功能介绍和团队经验，不能直接当作所有 Harness 的通用安全基准。Auto Mode 的分类器、云端 Session、Project Thread 权限继承等行为均与具体版本和产品配置相关，实施时必须核对当前文档。厂商展示的案例和统计不能替代独立红队评测。

文章中的“模型承担 steering”与“硬规则交给环境”并不矛盾：模型负责理解目标和处理开放问题，环境负责限制不可接受的动作，测试与 CI 负责判定可检查的结果。即使测试通过，也不能自动证明需求本身正确；测试 Oracle 和发布授权仍需独立保护。

**综合判断**：长时 Agent 自治不是减少治理，而是把治理从人工逐步盯守迁移到更稳定的 Harness、Environment 和 Verification。应删掉的是过时的过程性提示，不是不可逆动作保护、权限边界和独立验收。
