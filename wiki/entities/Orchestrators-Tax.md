---
type: entity
title: Orchestrator's Tax
aliases:
  - Orchestrator's Tax
  - Orchestrators Tax
  - 编排者税
definition: "Rahul Garg提出的候选机制：多Agent协调者保留不必要的上下文可能带来后续干扰及成本，隔离与认知局部性需按实际任务检验"
created: 2026-07-29
updated: 2027-01-01
evidence_level: low
claim_type: mixed
tags:
  - agentic-engineering
  - multi-agent
  - context-engineering
related_entities:
  - "[[Agent-Orchestration]]"
  - "[[Context-Rot]]"
  - "[[Harness-Engineering]]"
  - "[[CLAUDE-md]]"
  - "[[Agentic-Workflow-Token-Efficiency]]"
source_raw:
  - "[[20261215-anthropic-evidence-scaling-agent-teams]]"
  - "[[20260728-fowler-orchestrator-tax]]"
---

# Orchestrator's Tax（编排者税）

> [!definition] 定义
> Rahul Garg在2026-07-16提出的探索性观点：多Agent系统的成本不仅来自重复工作与调用，还来自协调者保留无关上下文所造成的潜在后续干扰。子Agent隔离可以保护主线程工作记忆，但相对并行提速的贡献尚未独立测量。

## 关键数据点

- [原文](https://martinfowler.com/articles/orchestrator-tax.html) L97–136：一次.NET重构派发四个子Agent，前三个耗时约12、5.5、7分钟，第四个仍运行。约12分钟与假设串行约25分钟的比较只覆盖前三个任务，非完整项目提速测量。
- 两次状态检查将大量JSONL transcript、工具输出等引入主线程。作者没有逐调用Token账单；轮询比四Agent重复定向更贵的排序来自模型自评。后续输入费用取决于缓存、裁剪及计价机制，不是Token只计费一次的普遍规律。
- 两个任务重复理解相同架构；一个Agent执行仓库级stash操作，未发生实际损坏，但存在并发修改风险。

## Cognitive locality 与控制边界

作者建议依共享心智模型、文件及惯例组织任务，减少重复定向。其CLAUDE.md样例偏好每批2–4个Agent、5个以上先考虑整合，避免无必要轮询、轻量查询拉完整记录及并发仓库级Git操作；重叠文件所有权是整合信号。阈值来自Claude Sonnet 5的个人工作流，并非普适常数。

后续会话发现父线程激活的Skill未自动传给子Agent；作者将通用派发确认改为明确相关Skill及路径，仅在批量超阈值或文件所有权不明时确认。应核实际运行时的技能加载合同，而非推断所有产品均如此。缺信息可通过窄修复解决，真正的授权、不可逆动作和合规审批仍需强制控制。

## 与其他架构的区别（本库综合）

[[20261019-meta-thin-orchestrator-data-agents]] 的中央路由器不承担领域推理；Garg的主Agent仍有设计理解与委派判断。两者共享减少不必要上下文的候选原则，但非同一实现或独立因果验证。状态查询可返回简短结构化进度、错误、证据指针和下一动作；必要时读取详细记录，不能因追求少Token而丢失故障证据、验收条件及审计记录。持久状态、访问授权与并发写入限制由运行层落实，而非只写提示。

- Anthropic 的新增内部受控实验与遥测（[[20261215-anthropic-evidence-scaling-agent-teams]]，Figures 5、9–12）显示扩展收益因任务而异，并记录一天 61,435 次审批请求的反例。这为协调开销的现实重要性提供补充证据，但未隔离主线程上下文污染的因果贡献；不能据此验证 Garg 的批量阈值。

## 前提与局限性

2026-11-29回核Garg官网正文L74–189及本地Raw头部（历史日期07-28与官网07-16不符，保留Raw）；已校准Source也明确单例、模型自评及阈值限制。第四种harness是作者扩展Böckeler分类的观点；cognitive locality与Context-Rot的目标函数仅为本库候选权衡，不是实测最优解。low/mixed：未获调用日志、账单、对照组或运行原配置；编排者并非所有架构唯一持久理解点。应按真实工作测全部尝试成本、主线程上下文体积、任务成功、重复工作、状态查询延迟及审查负担，保留有效证据。

## 关联概念

- [[Agent-Orchestration]]、[[Context-Rot]]
- [[Harness-Engineering]]、[[CLAUDE-md]]
- [[Agentic-Workflow-Token-Efficiency]]
