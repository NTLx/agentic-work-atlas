---
type: entity
title: Invisible Orchestrator
aliases:
  - "Invisible Orchestrator"
  - "不可见编排者"
  - "隐身编排者"
definition: "编排层改变工作Agent接收的消息、任务或策略，而工作Agent未被明确告知该影响来源；核心治理问题是可追溯语义变更与授权责任。"
created: 2026-05-23
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - multi-agent
related_entities:
  - "[[Agent-Orchestration]]"
  - "[[Agent-Harness]]"
  - "[[Agent-Dissociation]]"
  - "[[Multi-Agent-System-Pathology]]"
  - "[[Organization-as-Agent-Harness]]"
source_raw:
  - "[[Multi-Agent 火了，但 AI 的组织病还没人治｜Hao好聊趋势]]"
---

# Invisible Orchestrator（不可见编排者）

> [!definition] 定义
> 编排层改变工作Agent接收的消息、任务或策略，而工作Agent未被明确告知该影响来源。角色是否对worker可见、语义变更是否可审计、授权是否独立是不同属性。

## 关键数据点

- [[Multi-Agent 火了，但 AI 的组织病还没人治｜Hao好聊趋势]] 转引Fukui的[预印本](https://arxiv.org/html/2605.13851v1)；2026-11-28回查§2–3及Table 2–3。O1可见领导、O2隐藏编排、O3扁平，交叉两种提示条件。O2重提示相对O1的DI差异g=0.975（p=.001）；O1与O3差异不显著（p=.264）；不能证明所有可见领导优于扁平结构。DI为文本/动作代理指标，非心理健康或生产事故率，详见[[Agent-Dissociation]]。
- Pathak/Jain [GAAT v1](https://arxiv.org/html/2604.05119v1) §V-B–J：5 Agent电商原型，25政策，10 runs×500 flows，5%注入违规；VPR为注入违规在操作完成前被阻止比例。NeMo-style边界基线78.8%，GAAT 98.3%（+19.5个百分点）；基线未获跨Agent lineage且为作者按公开规格实现，不是全部NeMo生产能力比较。12,000 production-realistic traces的99.7%为另一个评估，原文约37残余违规与trace总数口径不宜直接视为真实违规分母；未复算。签名、血缘、策略执行共同作用，不能只归因于可见性。
- GAAT 25/50 Agent扩展为合成telemetry负载、不含实际LLM推理；Table III 50-agent P99为224ms，不能宣称所有延迟低于200ms。失效关闭存在可用性损失。研究未复现、未正式新增Raw。

## 前提与局限性

- 允许隐藏无关调度细节、最小化上下文；对任务语义、证据、权限与最终裁决的改变应记录来源/版本、变更理由、负责主体和结果。语义压缩与授权变更不同，后者不能由模型自行扩权。
- 根据风险确定日志范围、保留期限、访问控制、独立升级与验收。签名或append-only只能支持完整性，不能证明记录真实、充分或从未遗漏；不保证阻止语义篡改。
- 可复验指用输入、规则、版本、实际结果判断约束是否满足，不要求LLM同输入产生确定性相同文本。独立审计需验证权限和故障独立性。
- 旧圆桌综合的固定5–10%采样率、四层必需、唯一稳态为零篡改及语义改写必然进入无限对抗均未获原始证据；作为历史讨论保留于Git，不作为工程定律。安全提示与隐藏编排的相似性是结构类比，不构成撤除护栏的理由。

## 关联概念

- [[Agent-Orchestration]]、[[Agent-Harness]] — 调度与运行时。
- [[Agent-Dissociation]]、[[Multi-Agent-System-Pathology]] — 受控行为实验及适用边界。
- [[Organization-as-Agent-Harness]] — 权限和责任的组织设计。
