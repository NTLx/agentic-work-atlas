---
type: entity
title: Human-Governor-Agent-Operator
aliases:
  - Human Governor Agent Operator
definition: "按任务能力、风险和责任分配治理、判断、执行及监督职责；实际授权、独立判断、干预与终态需分别验证。"
created: 2026-04-09
updated: 2026-11-28
tags:
  - AI-Agent
  - Enterprise-Architecture
  - organization
evidence_level: medium
claim_type: mixed
related_entities:
  - '[[Agent-First-Enterprise]]'
  - '[[Machine-Readable-Processes]]'
  - "[[Escalation-Based-Human-Oversight]]"
  - "[[Human-Signal]]"
source_raw:
  - '[[Enabling agent-first process redesign]]'
  - "[[20260601-stanford-enterprise-ai-playbook]]"
  - "[[Every Agentic Engineering Hack I Know (June 2026)]]"
  - "[[20260613-anthropic-public-record]]"
  - "[[20260730-palantir-responsible-ai-hallucinations-ontology]]"
---

# Human-Governor-Agent-Operator

> [!definition] 定义
> 按任务能力、风险与责任分配治理、判断、执行和监督职责的候选模式。人类设定目标、授权与约束，Agent在范围内执行；人仍可执行，Agent也可提出判断，分工并非互斥身份。

## 治理与有效监督（本库综合）

| 职责 | 真实验收 |
|---|---|
| 任务与政策 | 明确实际目标、权限、失败代价、第三方影响与不可接受行为 |
| 执行 | 必要约束由资源端及运行时落实，保持状态、预算、停止与恢复能力 |
| 监督 | 验证升级信息、接收者权限与能力、可用时间、独立判断与实际干预 |
| 责任 | 记录批准及最终效果，区分建议、批准、实际执行、恢复与知识晋升 |

风险接受不能替代必要安全约束，决策者的职业损失与他人实质损害不同。逐条审批、按类授权、阶段检查、例外升级与独立验证可互补，不预设人退出常规操作是目标。低置信度只是候选升级信号，需结合真实风险、来源缺失、策略冲突、异常与未知状态，且验证漏检与误拒。审批不能补救已执行且不可逆的动作。

## 关键数据点

- [Anthropic 2026-03 auto mode](https://www.anthropic.com/research/claude-code-auto-mode) 报告93%权限提示获批准；[后续研究](https://claude.com/resources/articles/auto-mode-default-in-claude-code) 报告97%，计划审批拒绝39%。不同阶段及提示对象，不是危险请求误放率或匹配时间序列。在1053名付费测试者的受控测试中，每会话插入一条模拟危险权限提示，不执行危险动作；人工阻止143/1053（13.6%），auto mode阻止937/1053（89%）。提示较早约17%，此前≥50提示约5%，属该实验；人工与分类器均可能漏检。5–6月生产分析仅在选择加入数据使用且安全流水线标记的会话中，模型再判严重非明确请求行为，7+严重度manual 6.3% vs auto 2.4%，非全会话风险或随机生产对照。
- [Chen等 v1](https://arxiv.org/html/2604.04918v1)（2026-04-06）48人现场网页受控研究，Table 3四监督策略问题动作发生率Action Confirmation 88.5%、Risk Gated 90.1%、Supervisory Co-Execution 60.4%、Structurally Enriched 74.5%；总体差异p<.001，干预成功p=.407、最终攻击成功p=.162。Table 4高后果/低后果任务分别91.2/65.8%发生、12.8/29.4%发生后干预成功、79.5/46.5%最终成功；任务域、流程和风险类型混杂，原文明确不能识别后果等级单独作用。非真实生产事故率或普遍高风险审批最差；计划层减少暴露不保证纠错。
- [[20211213-human-ai-interaction-selective-prediction]] AAAI 2022，198人分类任务：仅告知转交61.9% vs 无消息58.4%，模型错误子集仅展示预测41.9% vs 其他条件均值50.6%；转交呈现会改变人的判断，不证明所有任务隐藏建议最佳。
- [[20261027-anthropic-agents-judgment-calls]] 50名使用者四项选择86%匹配人为倾向；随机化倾向非使用AI，匹配非错误。先形成独立标准或判断、再看正反证据是候选机制，须按实际任务测试。
- [[Enabling agent-first process redesign]]、Stanford案例及E100历史编译描述分工变化；本轮未重核E100原始来源，撤出88%/两个月/500%等未经本轮核验的收益断言。Palantir审核队列是虚构例（第66轮）；Matt的个人工作台见[[Human-Signal]]，非组织效果。

## 前提与局限性

2026-11-28回核上述Anthropic网页、Chen v1 Table 3–4及讨论、Bondi v2 HTML；未复跑实验、取实际组织数据或核验生产权限。四层橡皮图章化解释（tempo、偏差正常化、快慢思考、有限理性）与模拟/实践培训是历史综合假说，非联合因果模型或固定能力门槛。用实际错误、正常任务成功、干预机会/成功、误拒、耗时、负荷、真实损害及恢复评价。模拟是否迁移需验证，不能仅以经验年限替代能力。按风险设计监督，不强制审批或全自治，不新增组织政策。

## 关联概念

- [[Agent-First-Enterprise]]、[[Machine-Readable-Processes]]、[[Escalation-Based-Human-Oversight]]
- [[Human-Signal]]、[[Human-Owns-Output]]、[[Decision-Quality]]
- [[Validation-Pipeline]]、[[Constraint-Infrastructure]]
