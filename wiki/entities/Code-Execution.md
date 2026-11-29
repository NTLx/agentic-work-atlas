---
type: entity
title: Code Execution
aliases:
  - Code Execution
definition: "Agent 在获授权的运行环境中直接执行程序、脚本或测试并获得真实反馈的能力；支持迭代和验证，但不等同业务正确、权限充足或生产就绪。"
created: 2026-04-10
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - coding-agents
related_entities:
  - '[[Agentic-Engineering]]'
  - '[[Coding-Agents]]'
source_raw:
  - '[[What is agentic engineering? - Agentic Engineering Patterns]]'
---

# Code Execution（代码执行）

> [!definition] 定义
> Agent在获授权的运行环境中直接执行程序、脚本或测试并获得真实反馈的能力。它为编程及数据任务提供观察和迭代手段，但不是任务正确、生产就绪或安全性的充分条件。

## 关键数据点

- [[What is agentic engineering? - Agentic Engineering Patterns]] 第90轮核本地全文及[原文](https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/)（创建2026-03-15、修改03-16，Raw标04-10）：Willison以write and execute code区分coding agents，工具循环反馈使软件有机会得到实际验证。作者定义及工程观点，非生产率对照或全部Agent的必要条件。没有目标环境执行能力时静态审查、人工或有权执行者反馈仍有价值。
- [[20260218-forge-formal-policy-enforcement]] v4 Appendix C：Copilot Chat案例用编辑后扫描结果及因果覆盖约束push；scanner漏报、未覆盖动作与观测完整性仍限制保证。命令被拦截不等于修复完成，未重跑。
- [[20260715-agent-user-permissions-interface-enforcement]] 调查明确分开用户规格、策略派生、运行时执行及继续控制；代码工具能力不等于有权运行任意代码。见[[Custom-Policy-Guardrails]]。
- [[20260820-talking-postgres-simon-willison-ai]] 第77轮已核个人示例与TDD观点；先确认测试能识别原缺陷、再验证修复与回归，不能以测试数量代替覆盖或真实正确性。[[20260730-jeff-dean-1-rule-building-ai]] 第87轮回读微基准skill实践，无匹配收益量，需固定基线及更广泛回归。

## 前提与局限性

| 证据 | 合同 |
|---|---|
| 运行能力 | 实际环境、权限、依赖、硬件及命令版本 |
| 执行结果 | exit status、stdout/stderr、产物及实际副作用 |
| 任务验证 | 独立测试、失败复现、修复后回归、业务验收 |
| 生产准入 | 权限、隔离、变更审查、成本、安全及必要回滚 |

- Agent可直接执行也可由独立服务或有权执行者完成，须区分谁提交命令、在哪运行、哪些证据已核、哪些未执行。测试环境与生产条件可能不同；成功退出仅说明命令执行状态，不能推出任务完成。
- 按风险限制文件、网络、凭据、资源和写权限；生成代码视作未审查输入，真实外部效果、未知提交、撤销与恢复另核。不要以模型承诺、伪造日志或测试自己生成的oracle代替独立验收。
- 固定权重不因项目错误自动改变，外部规则、测试和Skills可持久化经验，但须核实际加载、遵循与跨任务效果。Vibe Coding与Agentic Engineering区分审查/验证方式而非工具品牌；执行反馈不自动使产物达到生产标准。
- 本轮核定义性文章与相关已核研究编译，未运行工具、生产代码或测性能，medium/mixed。

## 关联概念

- [[Agentic-Engineering]]、[[Coding-Agents]]、[[Vibe-Coding]] — 开发方式与质量。
- [[TDD-for-Agents]]、[[Agent-Verification]]、[[Verifiability]] — 运行及独立验收。
- [[Agent-Containment]]、[[Agent-Security]]、[[Transparent-Tool-Handoff]] — 环境与执行边界。
