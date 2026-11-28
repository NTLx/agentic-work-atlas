---
type: entity
title: Dual-Tier LLM Architecture
aliases:
  - 双层 LLM 架构
  - 分层模型路由
definition: "按任务、缓存命中、能力需求或成本选择两条模型执行路径的架构；模型规模、人工审查、部署位置和风险授权是独立设计变量。"
created: 2026-05-10
updated: 2026-11-29
tags:
  - AI-Architecture
  - Multi-Agent
  - model-selection
related_entities:
  - "[[Agent-Orchestration]]"
  - "[[Agentic-Engineering]]"
  - "[[Corrective-RAG]]"
  - "[[Sequence-Packing]]"
  - "[[Layered-AI-Sourcing]]"
  - "[[Evaluation-Set]]"
  - "[[Verifiable-Agent-Engineering]]"
source_raw:
  - "[[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]"
  - "[[MachinaCheck Building a Multi-Agent CNC Manufacturability System on AMD MI300X]]"
  - "[[20260728-bytebytego-llm-search-integration-depth]]"
evidence_level: medium
claim_type: mixed
---

# Dual-Tier LLM Architecture（双层 LLM 架构）

> [!definition] 定义
> 按任务、缓存命中、能力需求或成本选择两条模型执行路径。可采用不同模型、不同推理预算或离线教师与在线学生；不要求两个不同规模模型或均微调，也不把风险直接等同复杂度。

## 关键数据点

- [[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]：回读已核Source及Raw §3.2、§5.4、§8。作者原型用加权复杂度阈值0.5选择9B或27B路径，报告一个路由案例与人工覆盖，未验证权重、阈值、误分流率或独立临床效用。此为历史原型描述，不作诊疗规则。所有临床输出仍需专业审查；高复杂/低置信度另有HITL，远程fallback须受数据权限约束。266,854条语料非独立真实患者，Tier2完整训练未充分展示。
- [[20260728-bytebytego-llm-search-integration-depth]]：回核[Instacart官方Intent Engine](https://company.instacart.com/tech-innovation/building-the-intent-engine-how-instacart-is-revamping-query-understanding-with-llms) SRL段。离线RAG教师生成并校验标签，既填充高频缓存又形成LoRA训练集；在线cache miss走已微调的Llama-3-8B学生，不是请求时训练。Fig5学生相对教师/基线precision 96.4% vs 95.4%、recall 95% vs 96.2%、F1 95.7% vs 95.8%，非严格等效检验。A100约700ms→合并adapter加H100约300ms；FP8进一步省10%延迟但召回略降，选择未量化。作者称底部2%查询的SRL A/B平均scroll depth少6%、相关投诉减半；无完整分母/区间，不能从中推出所有tail流量占2%。rewrite覆盖50%→95%+及precision 90%+是另一查询理解任务，非SRL学生指标。
- [[MachinaCheck]]：单一Qwen2.5-7B加确定性解析/数据库，是异构流水线而非两个LLM层的实证。不能与复杂度路由混同。
- [[20260606-the-minimill-of-ai]] 第80轮核验个人本地/云路由报告，正文吞吐+25%与导语三倍有冲突，无独立质量/成本对照。

## 前提与局限性

| 路由信号 | 候选执行路径 | 必须核验 |
|---|---|---|
| 可复用输入及缓存 | 已验证缓存 vs 在线生成 | 新鲜度、命中、错误与更新成本 |
| 任务能力与预算 | 轻量模型 vs 深度路径 | 分流误差、真实质量、升级及失败成本 |
| 数据及权限 | 允许的本地/远程端点 | 不允许的fallback应阻断 |
| 风险及证据不足 | 独立检查/人工接管/拒绝 | 审查覆盖及真实终态，不由模型大小决定 |

- 先设业务合同和硬约束，再比较单模型、双路径、缓存、规则及人工基线；不预设复杂路由更优。分别测路由错误、每条路径及全系统验收、延迟分布、返工、缓存失效、全部成本和关键失败。
- 高风险且容易的任务也可能需要审查，低风险且复杂的任务可探索；模型升级不是授权，不保证正确。路由器不能以自身置信度代替校准。
- 本轮回核原型相关章节及厂商公开SRL结果，未运行原型、训练或复算A/B，不作临床建议或通用最优架构证明。

## 关联概念

- [[Agent-Orchestration]]、[[Agentic-Engineering]]、[[Corrective-RAG]] — 工作流与上下文。
- [[Sequence-Packing]]、[[Model-Distillation]]、[[Specialized-Small-Models]] — 可选训练机制。
- [[Layered-AI-Sourcing]]、[[Evaluation-Set]]、[[Verifiable-Agent-Engineering]] — 采购及验收。
