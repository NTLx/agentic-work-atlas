---
type: entity
title: Alert Closed Loop
aliases:
  - Alert Closed Loop
  - 告警闭环
  - 风险告警闭环
definition: "从风险信号到可追踪通知、责任方接收、评估授权、实际处置、外部结果核验和复盘的责任链；通知成功与结果改善需分别验证。"
created: 2026-07-30
updated: 2026-11-29
tags:
  - ai-deployment
  - organizational-change
  - healthcare-ai
related_entities:
  - "[[Escalation-Based-Human-Oversight]]"
  - "[[AI-Deployment-Valley-of-Death]]"
  - "[[Integration-Wall]]"
  - "[[Input-Output-Outcome]]"
  - "[[Agent-Observability]]"
source_raw:
  - "[[20260729-nejm-ai-triggered-rapid-response-mortality]]"
  - "[[20260819-anthropic-claude-tag-oncall]]"
evidence_level: medium
claim_type: mixed
---

# Alert Closed Loop（告警闭环）

> [!definition] 定义
> 从风险信号到可追踪通知、责任方接收、评估授权、实际处置、外部结果核验和复盘的责任链。闭环是设计目标，不等于每个告警必须触发干预或已有因果收益；不处置也可经合适评估成为合理终态。

## 关键数据点

- [[20260729-nejm-ai-triggered-rapid-response-mortality]] 第89轮核新闻稿及[论文摘要](https://pubmed.ncbi.nlm.nih.gov/42932707/)。11医院准实验分批前后队列，2022-10至2024-08成人内外科住院EDI≥60；23132（前10803、后12329），后组5746/12329通知RRT（46.6%，并非全激活）。RRT激活25.3→37.5%，差+12.2pp（95%CI 11.0–13.4）；未调整院内死亡23.1→18.6%，差−4.5pp（CI −5.6至−3.5），调整OR .82（.74–.91）。18%为调整优势下降，不是因果风险下降。升级照护1.0→1.1%，差+.1pp（CI −.18至.37），调整OR1.34（.97–1.85）；新闻稿称ICU转入无显著增加，不证明容量无影响或等效。未核全文/复算及各组件贡献，非LLM临床自主性验证。
- [[20260919-google-sre-ai-operator-handoff]] 第89轮核官方原段：L2关键缓解人审/L3特定轻微事件自主，未识别RCA或超安全边界升级，综合整个调查历史至incident UI；按需context与独立Actuation Agent、preflight、风险降级、LRO轮询和紧急暂停。数千事件为自报，无同条件接手对照、全部外部post-state或在途撤销验证。
- [[20260327-azure-sre-agent-audit-mitigation-metrics]] 第89轮核四文档：IncidentId/TraceId/CallId等控制面关联、RBAC及审批，snapshot可重复，按distinct incident核指标；Intent Met自动评分不代替真实恢复或质量独立验收。
- [[20260610-aws-agentic-handoff-contract]] 第89轮核官方指南：版本化packet、receiver能力/可用性及独立人类升级触发；成功/延迟/完整性为观测建议，非效果实测。
- [[20260819-anthropic-claude-tag-oncall]] 保留既有来源关系；本轮未重核其原文，不以其量化结论补足上列证据。

## 前提与局限性

| 环节 | 可检查的责任与结果（综合建议） |
|---|---|
| 识别 | 信号来源、版本、时效、覆盖和误报漏报 |
| 通知 | 实际送达、重复、优先级、延迟及失败 |
| 接收 | 有能力且有权限的责任方、接受/拒收、可用性 |
| 评估 | 可恢复的调查证据、风险、未知项及决策 |
| 处置 | 授权、实际动作、在途与副作用、必要人工升级 |
| 核验与复盘 | 权威状态/结局、未处置理由、工作量、不良后果与后续改进 |

- 按唯一事件、通知、接收、实际处置、真实结局分别统计；不要直接用不同分母的比率推转化，也不将自动状态或告警解除等同真实恢复。处理超时先核在途结果，通知失败不抹除已完成工作。必要时独立审查/回滚。
- 医疗、软件SRE及企业流程的共同结构是综合设计假设，不共享相同风险、时间、权限、效果量或自治门槛。组织资源及临床决策依专业流程；不从观察研究得出干预阈值、治疗建议或单因素因果。
- 不预设失败多数来自某节点或复盘必被删；实测告警负担、接手重复调查、未响应、处置与结局。未复现临床研究或运行SRE产品，维持medium/mixed。

## 关联概念

- [[Escalation-Based-Human-Oversight]]、[[Three-State-Protocol]] — 升级、接收与交付。
- [[AI-Deployment-Valley-of-Death]]、[[Integration-Wall]] — 工作流与实际部署。
- [[Input-Output-Outcome]]、[[Agent-Observability]]、[[Agent-Verification]] — 真实结果、观测及验收。
