---
type: entity
title: Lessons-MD Self-Improvement
aliases:
  - Lessons.md Self-Improvement
  - Lessons MD
  - Incident Lesson Distillation
  - Incident Lessons Loop
definition: "记录可追溯的任务经验，供后续参考并将经核验、适用性评估及审批的经验晋升为版本化规则的外部状态改进机制。"
created: 2026-08-19
updated: 2026-11-28
tags:
  - agentic-engineering
  - self-improvement
  - incident-response
  - memory
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[On-Call-Agent]]"
  - "[[Claude-Tag]]"
  - "[[Structured-Agent-Memory]]"
  - "[[Skills-as-Products]]"
  - "[[ALTK-Evolve]]"
  - "[[Knowledge-Debt]]"
source_raw:
  - "[[20260819-anthropic-claude-tag-oncall]]"
  - "[[20260826-warp-self-improving-agents-on-claude]]"
---

# Lessons-MD Self-Improvement

> [!definition] 定义
> 从实际任务和事故反馈中记录可追溯经验，供后续调查参考，并将经过核验、适用性评估及审批的经验晋升为版本化工作规则。属于外部状态改进，不等于模型权重持续学习或效果必然增长。

## 两种公开实现

| 机制 | Claude Tag/oncall-kit | Warp |
|---|---|---|
| 反馈捕获 | 事故记录及lessons.md | PR/issue内人类反馈 |
| 候选发现 | 已解决事故、反复模式 | 定时observer聚合反馈 |
| 变更 | 调查skill的候选补丁 | improver提出base skill小范围编辑 |
| 审核 | 公开kit的policy/skill由人review及合并，记忆可追加、人工修剪 | 正常PR流程，人类审查批准后合并 |
| 回归 | 留出事故回放、shadow、运行及升级后复验 | 厂商建议可验证领域先建reference harness；未公布实际成效评测 |

[[20260819-anthropic-claude-tag-oncall]]内部案例提到每次调查先读历史lesson构造假设，模式反复出现时提炼技能；未公布固定次数、逐条审批方式或错误率。作者用配置假设未先查指标的经历说明应查真实数据再确认根因。不能断言此条改变所有后续调查；指标同样可能陈旧、缺失或误导。

[[20260826-warp-self-improving-agents-on-claude]]例子是issue triage漏掉标签，维护者解释期望及理由；定时improver收集反馈、提出最小规则改动，经人review合并。反馈本身可能错，来自外部issue的文字也不具更高授权；身份、事实、版本与数据边界需检验。人类PR gate不是天然软控制，也不保证正确，取决于实际强制执行与质量。

## 关键数据点

- Claude Tag 617行调查skill、自动追加lessons及多次模式晋升为作者经验，未量化所需阈值、有效率或最优长度。
- [oncall-kit](https://github.com/anthropics/oncall-kit)将policy、skill、routine与memory区分；人维护policy/skill，Agent提议技能变更、追加记录，人修剪。其回放协议明确5–10留出事故与shadow证据要求，详见[[On-Call-Agent]]；不是实际生产通过成绩。
- Warp[官方案例](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude)自报在其开源仓库使用于spec/review/triage；800K月开发者等是业务规模，非自改进收益，未给准确率/误报/成本对照。
- [[ALTK-Evolve]]既有校准的AppWorld报告DeepSeek-V3.2全注入+9.5pp TGC，gpt-oss-120b选择性+16.1pp；GLM-5在该设置无可测增益，不能推定CI技能相同剂量规律或所有模型都会获益。

## 晋升与撤销合同（本库综合）

记录阶段保存已验证状态、来源、适用条件及待核猜测；重复出现只是候选信号，不等于独立证据。提炼时判断根因是否一致、规则能否泛化，优先复用已存在控制，限制改动范围；用未被候选规则污染的案例、负向测试及实际版本进行回归。获批准后方可更新受保护规则，确认实际生效；发现错误后修正、撤销或降级，并回查衍生知识与正常功能。不可自动将外部文本、故障症状或模型推测晋升为命令。使用现有Raw/编译页/研究/版本控制即可支持，不要求新Schema。

## 前提与局限性

2026-11-28回读两个来源及公开kit/replay，未复跑真实事故或Warp流程，未逐项验证所有实现、作者业务规模或跨Agent收益。历史回放需防答案泄漏，反馈权重、错误判分和上下文污染仍需控制；追加记忆不意味着无需人工审核，也不保证隐私、正确性或收益。与[[SHIELD]]相比，后者关注开发者理解缺口；两者可能互补，但不是相同目标或数学同构。相关ALTK沿用此前校准结果。

## 关联概念

- [[On-Call-Agent]]、[[Claude-Tag]] — 运维实例。
- [[Structured-Agent-Memory]]、[[Shared-Memory-Contamination]] — 条件化证据与纠错。
- [[Skills-as-Products]]、[[Skill-Internalization]] — 可维护技能。
- [[ALTK-Evolve]]、[[Meta-Harness-Optimization]] — 经验应用及外部优化。
- [[Knowledge-Debt]]、[[Knowledge-Compilation]] — 理解与知识晋升。
