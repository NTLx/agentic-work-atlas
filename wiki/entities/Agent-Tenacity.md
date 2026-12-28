---
type: entity
title: Agent Tenacity
aliases:
  - Agent Tenacity
  - 代理韧性
  - AI Stamina
definition: "Agent在预算、权限及验收约束内持续尝试、依据新证据修正，并在完成、无有效进展或风险超限时停止的行为能力。"
created: 2026-04-21
updated: 2026-12-28
evidence_level: medium
claim_type: mixed
tags:
  - ai-agent
  - software-engineering
  - productivity
related_entities:
  - '[[Andrej-Karpathy]]'
  - '[[Claude-Code-CLI]]'
  - '[[Agentic-Engineering]]'
  - '[[Verifiability]]'
  - '[[Slopocalypse]]'
  - '[[Dominator-Analysis]]'
source_raw:
  - "[[20261127-n8n-fault-tolerance]]"
  - "[[20260127-claude-coding-notes]]"
  - "[[20260702-anthropic-harnesses-long-running-agents]]"
---

# Agent Tenacity

> [!definition] 定义
> Agent在预算、权限和验收约束内持续尝试、依据新证据修正，并在完成、无有效进展或风险超限时停止。持续时间、工具调用数与完成质量不同。

## 关键数据点

- [[20260127-claude-coding-notes]]：Karpathy 2026年1月自述观察到约30分钟试错后成功，建议成功标准、测试及浏览器反馈；80%手动到80%Agent是其个人工作方式估计，非行业比例或速度实验。其本人亦描述假设错误、过度设计和手写能力自感下降。不能从拟人化的毅力表述推断模型心理状态或无限有效运行。
- [[20260702-anthropic-harnesses-long-running-agents]]：Justin Young [官方原文](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) 实际发布2025-11-26（本地Raw published有误）；以Opus 4.5网页demo讨论one-shotting与过早宣布完成。初始化与后续编码使用不同初始用户提示，system prompt、工具及harness相同（footnote 1），并非必须部署独立模型或服务。200+功能清单、单feature增量、Git/progress与浏览器E2E是该示例的机制，未提供匹配任务成功率、成本或最优粒度；单Agent与多Agent优劣仍是开放问题。

## 容错重试必须有界且基于新证据（2026-11）

[[20261127-n8n-fault-tolerance]] 将重试限定为临时故障的恢复手段：指数退避 + jitter，同时限制最大次数和总等待时间。Circuit breaker、checkpoint、bulkhead 和人工升级分别处理持续依赖故障、长任务恢复、资源隔离及无法安全自动处理的结果。

**本库综合**：持续尝试不等于反复调用。每次 retry 应有可说明的错误分类、前次结果核对和下一次成功概率/风险依据；重复同类失败先诊断，不增加无意义 attempt。若请求超时且副作用结果未知，应进入对账状态；若预算耗尽或无有效进展，停止并报告。对业务校验失败不能仅靠换模型重试。

## 前提与局限性

- 每次重试须说明新的证据、假设或可验证改进；重复同类失败时应诊断、缩小范围、改变方案或结束，不靠无限循环增加成功率。
- 保留实际状态与最小必要检查点；验收条件独立于执行者的完成声明。测试修改需独立审查；通过旧测试不代表真实需求完整满足。
- 控制总Token、时间、工具权限、重复副作用、回滚和升级。可按任务批量处理或逐步提交，不要求每个功能开独立session。
- 用匹配基线衡量成功率、质量、净成本、返工、不可恢复失败和独立检查，而非运行时长、commit数或自报进展。
- [[Dominator-Analysis]] 属候选路径约束方法，不保证所有开放任务存在同一必经状态；未在本轮复核其原研究。

## 关联概念

- [[Andrej-Karpathy]]、[[Claude-Code-CLI]] — 经验来源。
- [[Agentic-Engineering]]、[[Verifiability]]、[[AI-Restraint]] — 验证与停止。
- [[Slopocalypse]]、[[Dominator-Analysis]] — 低质扩散及路径约束。
