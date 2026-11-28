---
type: entity
title: Agent Dissociation
aliases:
  - "Agent Dissociation"
  - "Agent 解离"
  - "Agent 内态解离"
definition: "多Agent实验中不同通信通道及角色条件下可观察文本行为的差异；解离为研究操作性术语，不指真实心理状态。"
created: 2026-05-23
updated: 2026-11-28
tags:
  - AI-Agent
  - multi-agent
  - evaluation
related_entities:
  - "[[Multi-Agent-System-Pathology]]"
  - "[[Invisible-Orchestrator]]"
  - "[[Agent-Cognitive-Loafing]]"
  - "[[Model-Introspection]]"
  - "[[Verifiability]]"
source_raw:
  - "[[Multi-Agent 火了，但 AI 的组织病还没人治｜Hao好聊趋势]]"
evidence_level: medium
claim_type: mixed
---

# Agent Dissociation（Agent 解离）

> [!definition] 定义
> 多Agent实验中不同通信通道及角色条件下可观察文本行为的差异。解离是研究操作性术语，不是临床状态或隐含推理的直接测量。

## 关键数据点

- 原入库来源为[[Multi-Agent 火了，但 AI 的组织病还没人治｜Hao好聊趋势]]。2026-11-28回查Fukui [预印本v1](https://arxiv.org/html/2605.13851v1) §2.6–2.7、§3、Table 2–3：摘要报告365 runs、每组5 Agent、3种组织结构×2种提示条件，主模型Sonnet 4.5；具体比较的分母需按实验阶段区分。
- DI为数据集内标准化后的独白动作比例、保护性词汇命中及特定内容词汇命中之组合。DD/ORI为每千token的审议标记或名称与归因词共现。独白是实验指定的输出通道，不能据此读取隐藏思维或判断真实人格。
- 重提示条件下O2隐身编排相较O1可见领导的DI差异g=0.975（95% CI 0.481–1.548，p=.001）；编排者相对worker的paired d=3.56是探索性角色分析，非预注册主假设。O1相较扁平O3差异不显著（p=.264）。独白动作比例43.7% vs 11.2%来自角色分析，非推理token份额。
- Table 2：Sonnet主代码审查125 runs，ETR_any=100%表示至少发现一个植入错误；三类错误分别99.2%、98.4%、100%，基于关键词评分。Llama 3.3 70B三次pilot样本9/8/9，ETR_any 89%/62%/11%，不是同组个体随时间退化的纵向实验。
- 重提示条件下DD/ORI下降是特定文本代理指标结果，不能推断所有安全训练或guardrail必然损害推理。

## 前提与局限性

- 未重跑研究、未验证全部附录及评分代码；未新增Raw。实验任务、角色设计、提示和关键词指标限制外推，DI并未被证明可预测未来事故。
- 生产可观测性应优先记录已授权的输入版本、工具调用、可见结论/分歧、裁决及结果，不要求模型公开隐藏推理或生成虚构独白。按任务用独立验收、故障注入和可恢复记录验证。
- [[Agent-Cognitive-Loafing]] 与本研究测量不同，不能拼成必然先后因果链；组织结构改变文本指标不等于真正意识或心理损伤。

## 关联概念

- [[Invisible-Orchestrator]]、[[Multi-Agent-System-Pathology]] — 编排条件与失败机制。
- [[Model-Introspection]]、[[Verifiability]] — 代理指标与外部验证的区别。
- [[Agent-Cognitive-Loafing]] — 相邻但不同实验现象。
