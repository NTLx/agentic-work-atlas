---
type: entity
title: OpenClaw
aliases:
  - Open Claw
  - OpenClaw Agent
  - OpenClaw 项目
definition: "源于Peter Steinberger 2025年11月Clawd项目、2026年1月更名的开放个人Agent运行时；本地或自管Gateway连接模型、工具与消息渠道"
created: 2026-08-21
updated: 2026-11-29
tags:
  - agent
  - agent-infra
  - open-source
related_entities:
  - "[[Agent-Harness]]"
  - "[[Harness-Engineering]]"
  - "[[Agent-Native]]"
  - "[[Agentic-Memory-Dosage]]"
  - "[[Agent-Loops]]"
source_raw:
  - "[[20260819-valley101-e249-token-economic-pivot]]"
  - "[[20260528-agentic-ai-2026-landscape]]"
  - "[[20260409-ai-capability-gap-ai-psychosis]]"
  - "[[20260630-loop-engineering-andrew-ng]]"
  - "[[20260617-langchain-art-of-loop-engineering]]"
  - "[[20260613-qoder-human-bottleneck]]"
  - "[[20260611-loss-function-development]]"
  - "[[20260811-vasuman-ai-adoption-is-a-myth]]"
  - "[[20260713-agentic-misalignment-summer-2026]]"
  - "[[20260618-cio-conference-ai-practices]]"
evidence_level: medium
claim_type: mixed
---

# OpenClaw

> [!definition] 定义
> 开放个人Agent运行时。Peter Steinberger的[2026-01-29发布文](https://openclaw.ai/blog/introducing-openclaw)回顾2025年11月Clawd、Moltbot至OpenClaw的名称演进；本地或自管Gateway可连接模型、工具及消息渠道。本地部署不等于所有推理、联网和数据处理留在本机。

## 关键数据点

- [基金会公告](https://openclaw.ai/blog/introducing-openclaw-foundation)声明由美国501(c)(3)非营利组织维护MIT许可的开放独立项目，Peter加入OpenAI后仍承担技术维护，OpenAI为支持者与捐助方。未独立核法人登记、资助或治理效果；不能写成OpenAI产品或推断公司整体战略。
- [[20260819-valley101-e249-token-economic-pivot]] 等历史讨论把其视为Agent普及信号；用户量、地区传播速度、开发周期及Raft开销不是已审计OpenClaw指标。[[20260613-qoder-human-bottleneck]]转述627次单日提交，活动量非产出质量或真实提交间隔。[[20260528-agentic-ai-2026-landscape]]等生态观察非运行率或采纳因果证据。
- [[20260630-loop-engineering-andrew-ng]]、[[20260617-langchain-art-of-loop-engineering]]：heartbeat/cron与反馈循环是候选持续执行机制，不代表任务自动产生、正确执行或被授权。历史访谈案例不当作当前默认功能。

## 当前架构核验（2026-11-29）

| 层次 | 官方文档描述 | 应验收的边界 |
|---|---|---|
| 运行时 | Gateway及会话、工具、渠道 | 实际身份、执行位置、权限、终态和日志 |
| 记忆 | 默认Memory Core使用持久文件与SQLite索引；不同记忆插件可有独立存储 | 写入授权、来源、时效、检索范围、删除与原始记录 |
| 晋升 | 来源分类、session kind、supersession；文档称cron/heartbeat/subagent不产生可晋升的持久记忆候选，已召回材料不重新抽取 | 防止运行时噪声和自我引用；验证实际版本、配置与旁路文件写入 |
| 安全 | 一个Gateway对应一个互信边界；默认会话可见性较广 | 互不信任用户用独立Gateway，最好独立OS用户或宿主；限制跨会话访问、工具及密钥 |

依据[Memory architecture](https://docs.openclaw.ai/concepts/memory-architecture)（设计原则、Provenance、Recall-loop prevention）与[Security trust model](https://docs.openclaw.ai/gateway/security/trust-model)（Scope、Gateway and node trust）。这是当前文档合同，不是实际部署安全测试。旧页“记忆仅压缩、不持久”“企业能力缺失”等无版本泛化撤回；不将当前机制倒写为历史版本。

## 前提与局限性

复读原页十项关联Source的相关内容及先前裁决（经济访谈、生态、能力差异、loop、Qoder、loss function、采用、misalignment及CIO实践）；没有重访所有历史原文，移除跨产品表格、地区比较及未经核实的量化指标。新机制以官方文档为准，未安装、审源码、实测安全或核全部企业能力。新增公告/文档待正式晋升。

## 关联概念

- [[Agent-Harness]]、[[Harness-Engineering]]、[[Agent-Native]]
- [[Agent-Loops]]、[[Agentic-Memory-Dosage]]、[[Memory-Architecture]]
- [[Prompt-Injection-Risk]]、[[Agent-Verification]]
