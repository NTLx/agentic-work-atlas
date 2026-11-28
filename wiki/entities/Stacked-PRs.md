---
type: entity
title: Stacked-PRs
aliases:
  - Stacked Pull Requests
  - stack
  - 堆叠 PR
definition: "把较大变更按逻辑关注点拆为有序依赖的多个PR，分别审查、按依赖顺序集成并验证实际版本；GitHub native stack为特定实现。"
created: 2026-08-13
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - code-review
  - agentic-engineering
related_entities:
  - "[[Git-Fluent-Agents]]"
  - "[[Agent-PR-Review]]"
  - "[[Agent-Generated-PRs]]"
  - "[[Agent-Unit-of-Work]]"
  - "[[Agent-Harness]]"
source_raw:
  - "[[20260804-stacked-prs-giant-ai-generated]]"
---

# Stacked-PRs（堆叠 PR）

> [!definition] 定义
> 按逻辑关注点将较大变更拆为有序依赖的多个PR，使每层可分别理解与审查、按依赖顺序集成。不限AI生成，也不要求GitHub专用扩展；GitHub native stack是特定平台实现。

## 结构与审查

[[20260804-stacked-prs-giant-ai-generated]]以购物助手为例：

| 层 | 关注点 | 依赖 |
|---|---|---|
| L1 | 数据模型、种子数据、校验 | main |
| L2 | 产品查询API与契约 | L1 |
| L3 | Chat与API接线、失败行为 | L2 |
| L4 | UI与引用、状态 | L3 |

自顶向下理解完整意图、自底向上审核依赖及检查点是作者建议；可按专业分工但不强制每层不同owner或Agent。每层的diff、累计变更、集成状态和部署边界分别考虑。无法安全独立交付的中间状态需保护或保持不发布。按需求耦合、回归、CI资源和冲突成本选择单PR、独立PR或stack，不按行数硬拆。

## 当前GitHub合同（2026-11-28）

- [合并文档](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-stacked-pull-requests)：从最低未合并层向上、可合并连续组；不能孤立合并中间层。要求下层审批与检查通过、线性历史、栈基分支保护；merge queue中下层移出会移出其上各层。
- [CI文档](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/optimizing-ci-for-stacked-pull-requests)：每个PR按栈基触发工作流，提供stack.number/size/position/base.ref/base.sha；可为最低未合并层或顶层选取适用昂贵检查。触发条件、实际checkout、检查对象及覆盖需分别核验；不能将省CI等同放宽必要门禁。
- 8月教程警告Web rebase重置committer并产生未签名提交；当前合并文档明确Rebase stack生成签名提交，并在diff未变时保留审批（含dismiss stale approvals配置）。这是公开文档时间/操作口径差异；未测实际账户或确定变化日期，不将当前stack专用按钮结论推广至普通rebase或所有签名策略。签名仍要按组织策略验收。
- [gh-stack README](https://github.com/github/gh-stack)现描述sync、rebase、push、submit。sync包含fetch、协调远端栈、更新trunk、按条件级联rebase、push及PR/stack同步；非交互分歧可成功退出而未推送/更新，故必须回读实际终态。冲突时文档描述恢复原分支并要求交互处理。push默认原子Git分支更新并使用lease保护，允许显式关闭原子性；submit的PR/stack API动作不在Git push原子范围内。不要把命令成功、部分提交或PR存在当全栈完成。未安装或执行CLI。

## 关键数据点

1721行diff、四层购物助手是演示例；Gartner 2028年各SDLC阶段50%增长为转引预测，本轮未重核、非stack效果。没有匹配团队的总审查时间、合并周期、返工、CI或维护成本数据。原教程命令与当前README有差异，以实际版本及官方命令合同为准，不照抄旧命令。

## 前提与局限性

线性栈简化依赖表达但不消除交叉耦合、共享状态或冲突。重写提交后检查实际SHA、签名、权限、审批及新基线，受影响测试重新验收。仅检查各层不能证明完整应用与部署正确；运行时仍需实际集成/恢复测试。2026-11-28回读本地Raw L1–192（摘编）、GitHub canonical及当前文档、README关键章节，CLI命令参考页超时；未测试仓库、验证所有命令或改变实际分支。按现有Git/CI选择最小充分流程。

## 关联概念

- [[Git-Fluent-Agents]]、[[Agent-Unit-of-Work]] — 依赖与变更粒度。
- [[Agent-PR-Review]]、[[Agent-Generated-PRs]] — 风险分层审查。
- [[Validation-Pipeline]]、[[Secure-Paved-Path]] — 版本绑定及门禁。
- [[Agent-Harness]]、[[History-Rewriting]] — 执行合同与提交重写。
