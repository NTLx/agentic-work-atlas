---
type: entity
title: Mechanical Sympathy for LLMs
aliases:
  - Mechanical Sympathy for LLMs
  - LLM 机械同理心
definition: "Fowler在2026年FOSE回顾中借用Mechanical Sympathy倡议，基于实际模型与运行环境的行为证据做工程判断，而非推测未来能力"
created: 2026-07-07
updated: 2026-11-29
tags:
  - LLM
  - Software-Engineering
  - Agentic-Engineering
evidence_level: low
claim_type: mixed
related_entities:
  - "[[Agentic-Engineering]]"
  - "[[Harness-Engineering]]"
  - "[[AI-Capability-Gap]]"
  - "[[Token-Supply-Chain]]"
source_raw:
  - "[[20260706-martin-fowler-fragments]]"
  - "[[20260728-openrouter-evaluate-llm-provider-performance]]"
  - "[[20260813-pl-tokens-token-efficiency]]"
---

# Mechanical Sympathy for LLMs（LLM 机械同理心）

## 定义

Fowler在2026-07-06的FOSE Europe回顾中借用Mechanical Sympathy，主张理解当前LLM的实际工作方式，避免仅凭对未来能力的推测做工程决策。原文将架构仍有价值与强模型可以处理复杂代码列为并存假设；没有证明一种普适结论。Martin Thompson在软件性能工程中推广相似的机器行为理解类比；本轮未确认术语首创时间，原Fowler术语词条无法直接访问。

## 工程应用（本库综合）

| 层面 | 可检验实践 |
|---|---|
| 认知 | 固定模型版本、任务、预算及工具，重复观察实际结果，记录不确定性 |
| 设计 | 测量不同结构、命名和上下文策略对成功率、修改成本及未来维护的影响 |
| 运行 | 区分模型、服务端点、缓存、重试、路由、工具与权限等因素；按真实负载检验 |
| 教育 | 在真实任务中练习解释失效原因、选择方案及独立验收，而非只积累提示直觉 |

Fowler提议将同一变更的token消耗作为设计质量候选信号，并明确指出好架构需要长期观察。LLM生成重复代码和关注点混合是作者观察，不证明所有模型或架构必然如此。[[Harness-Engineering]]可以将经验证的行为特征落实为测试、边界与诊断工具，但观测与硬门控不同。

## 关键数据点

2026-07-06 FOSE Europe回顾中出现该倡议，未证首创；同一变更token成本为讨论中的候选指标，无独立效果数字。

## 前提与局限性

- 回读本地[[20260706-martin-fowler-fragments]] Raw全文及[canonical](https://martinfowler.com/fragments/2026-07-06.html) L71–108。Laura Tacho的DX/AX圆是讨论中的假设；没有普遍等价性证明。
- 回读已校准的[[20260728-openrouter-evaluate-llm-provider-performance]]、[[20260813-pl-tokens-token-efficiency]]；前者区分端点吞吐与TTFT，后者研究特定编程任务语言选择，不能直接证明架构、token和维护质量因果关系。
- 撤回旧文“07-10 roundtable（Fowler/Hickey/Tacho共识）”归因及-7–8%、Cpk约0.3、file revisitation -34%作为本概念效果证据。未找到该日期对应的圆桌原始记录或对应原始实验，不能认定真实专家共识；若属本库模拟圆桌，只能作综合推演；行为路径可作诊断候选，但重复读文件也可能是认真核验，不等于低质量、低置信或Goodhart抗性。不得把内部模拟对话冒充专家意见。
- 2026-11-29校准为low/mixed：方法倡议及相邻研究，不是统一机制或验证成熟度。未重跑模型/路由或对比架构，不使用未经匹配的行为指标排名。

## 关联概念

- [[Harness-Engineering]]、[[Agentic-Engineering]] — 实际运行反馈、工程控制及验收
- [[AI-Capability-Gap]] — 当前能力与未来预测分离
- [[Token-Supply-Chain]] — 端点和成本口径
- [[Friction-as-Design-Signal]] — 候选诊断信号，须验证其解释力
