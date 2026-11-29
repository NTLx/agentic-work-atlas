---
type: entity
title: Ralph Loops
aliases:
  - Ralph 循环
definition: "通过外层循环反复调用编码Agent、利用持久工作区及任务状态延续推进的技术；退出Hook是可选变体"
created: 2026-06-10
updated: 2026-11-29
evidence_level: low
claim_type: mixed
tags:
  - AI-Agent
  - agentic-engineering
related_entities:
  - "[[Agent-Harness]]"
  - "[[Agent-Loops]]"
  - "[[Harness-Engineering]]"
source_raw:
  - "[[20260419-agent-harness-engineering]]"
---

# Ralph Loops

> [!definition] 定义
> Ralph Loop是将编码Agent放入外部重复执行循环，利用持久工作区、任务目标及状态文件跨尝试推进的技术；不以退出Hook或重置全部环境为必要条件。

## 实现差异

Geoffrey Huntley的[2025-07-14原文](https://ghuntley.com/ralph/)将最简实现描述为反复启动Agent的Bash循环，主流程按每轮一项任务工作，并利用仓库与计划记录延续状态；内部仍可使用搜索或验证子Agent。原作者示例是无界循环，不能直接当生产默认。

Addy Osmani的本地[[20260419-agent-harness-engineering]] Raw（2026-04-19）则描述退出Hook重新注入目标、以新上下文读取持久状态的变体。是否真正重建会话、保留历史或清除上下文取决于具体产品实现；Hook、进程重启和上下文压缩并不等价。本轮未安装或核特定插件实现。

## 关键数据点

- Huntley原文2025-07-14，以单仓库/单外层进程/每轮一项任务为基本思路；其中合同和成本为个人转述，非完整项目成本或可复现对照。
- Osmani 2026-04-19为二手工程综合，描述Hook与文件交接，不证明所有Ralph变体都必须使用Hook。
- 本库已校准[[20260813-pl-tokens-token-efficiency]]的迭代附录在特定任务中观察到保留上下文优于每次清空，非所有Ralph方法的比较结论。

## 前提与局限性

2026-11-29回核Huntley原文L39–83及L102–115相关段、本地Osmani Raw全文的长程执行章节及已校准Dan Luu Source。作者的最终一致性、取代外包等判断不是数学收敛证明或普遍ROI。持续循环可重复错误、消耗预算、产生状态冲突或虚假完成；可靠执行需要明确任务范围、持久可验证进度、独立完成判据、调用/时间/成本上限、停滞检测、权限控制和安全中止。人工停止必须优先，不绕过审批；恢复前核实际工作区与未完成动作，不盲信handoff。low/mixed；未实际执行示例、核所有变体或复现实验，原作者文章待正式晋升。

## 关联概念

- [[Agent-Harness]]、[[Agent-Loops]]、[[Harness-Engineering]]
- [[Context-Rot]] — 是否重置取决于真实任务评估
- [[Agent-Verification]] — 循环终止依赖独立验收
