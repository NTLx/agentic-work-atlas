---
type: entity
title: Reflexion
aliases:
  - Reflexion
  - Reflexion Agent
definition: "Shinn等提出的语言反馈强化框架，通过Actor、Evaluator、Self-Reflection及跨尝试语言经验记忆改进后续决策，不更新权重"
created: 2026-05-10
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI-Architecture
  - Multi-Agent
related_entities:
  - "[[Agent-Orchestration]]"
  - "[[Agentic-Engineering]]"
  - "[[Corrective-RAG]]"
  - "[[Zero-PHI-Policy]]"
  - "[[Evaluation-Set]]"
  - "[[Verifiable-Agent-Engineering]]"
source_raw:
  - "[[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]"
---

# Reflexion

> [!definition] 定义
> Shinn等2023年提出的语言反馈强化框架：Actor执行任务，Evaluator提供反馈，Self-Reflection根据轨迹和反馈生成语言经验，记入episodic memory供后续尝试使用；不更新模型权重。普通生成—批评—重试若没有该记忆机制，不必称为原论文的Reflexion。

## 核心机制

原论文§3区分Actor、Evaluator、Self-Reflection三个角色及轨迹短期记忆、语言经验长期记忆；角色不要求三个独立服务或三种不同模型。反馈可为外部环境信号、规则或模型判断，记忆通常限制为1–3条经验（不是固定重试次数）。语言反馈不是正确性oracle，反馈和反思可能有共同错误。

## 关键数据点

[原论文v4](https://arxiv.org/html/2303.11366v4)（2023-10-10）§3、§4.3 Table 1–2：HumanEval Python报告GPT-4单样本80.1%、Reflexion 91.0%；MBPP Python则80.1%→77.1%。作者的pass@1是最终输出评价，Reflexion过程可多次生成与测试，不是等计算预算对照。自生成测试可能误判，错误反馈也可能导致原本正确方案被修改。未复算样本或检验新模型上的收益。

## 与OncoAgent的关系

本库既校准的[[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]描述的是医疗辅助原型中的Specialist/Critic、schema、安全、LLM entailment、有限重试及fallback/HITL；可视为相邻反馈工程设计，而非原Reflexion架构的完整定义。固定控制流和确定性检查不代表LLM蕴涵判断确定，也不保证隐私、安全或临床正确。原型没有独立大规模临床验证，不能以组件通过代替临床验收。

## 前提与局限性

2026-11-29回核原论文§3、§4.3核心段及Table1–2、摘要，并回读已校准OncoAgent Source（非本轮重新验证原型）。原论文不规定普适三层Critic或两次重试；生产设计应按任务设置独立oracle、反馈来源和时效、记忆纠错、预算及失败状态。关键权限、安全控制由工具/运行层执行，不靠反思自行保证；通过真实任务、全部尝试成本、错误接受/错误拒绝评估收益。不承诺收敛或错误率必然下降。medium/mixed；原Reflexion论文待正式来源晋升。

## 关联概念

- [[Agent-Orchestration]]、[[Agentic-Engineering]] — 跨尝试经验及反馈
- [[Corrective-RAG]] — 检索修正是相邻机制
- [[Zero-PHI-Policy]] — 数据边界必须独立落实
- [[Evaluation-Set]]、[[Verifiable-Agent-Engineering]] — 独立验收
