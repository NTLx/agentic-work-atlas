---
type: entity
title: Agent Cognitive Loafing
aliases:
  - "Agent Cognitive Loafing"
  - "Agent 认知偷懒"
  - "多 Agent 旁观者效应"
definition: "多Agent语境中，模型受其他角色的存在、声明的共识或责任分配影响，可能减少证据核验或采纳错误结论；是行为层风险，而非人类心理状态。"
created: 2026-05-23
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - multi-agent
  - evaluation
related_entities:
  - "[[Multi-Agent-System-Pathology]]"
  - "[[Agent-Orchestration]]"
  - "[[Agent-Dissociation]]"
  - "[[Verifiability]]"
  - "[[AI-Restraint]]"
  - "[[Agent-Failure-Causal-Chain]]"
source_raw:
  - "[[Multi-Agent 火了，但 AI 的组织病还没人治｜Hao好聊趋势]]"
---

# Agent Cognitive Loafing（Agent 认知偷懒）

> [!definition] 定义
> 多Agent语境中，模型可能受声明的同伴共识、角色和责任安排影响，降低独立核验或采纳错误结论。不能仅由Agent数量、输出长度或文本迹线推断推理投入或真实心理状态。

## 关键数据点

- 入库直接来源为[[Multi-Agent 火了，但 AI 的组织病还没人治｜Hao好聊趋势]]二手综述。2026-11-28回查其引用的Shehata与Li [原论文v2](https://arxiv.org/html/2605.10698v2)（2026-09-22，§3–5），未另行clip+compile或独立复现。
- v2实验为300个固定文本背景样本 × 3个模型 × 25种条件，共22,500条轨迹；评分对象是植入的三跳日志检索题，不是GAIA、SWE-bench或Multi-Challenge原生任务。Auditor是提示中声明的角色，不是实际独立运行的Agent；n=0有诱饵但无审查者，n=1声明单审查者但不声明赞同，n≥2声明一致赞同错误诱饵。
- §4.1：从n=0到n=1，9个模型×背景组合中8个准确率变化不超过0.04（另一个显著下降）。GPT-5.4在SWE-bench背景下准确率1.00→0.23（n=2）；Claude Sonnet 4.6在该设置下维持原基线附近；部分模型随人数增加反而恢复。不能推出两个Agent就是普遍崩溃阈值，或Claude普遍不受群体影响。
- 论文将采纳诱饵、退出任务、正确推导后改答等区分；输出/迹线及模型评分是操作性指标，缺少迹线不能证明没有推理（§5）。旧SLOTH数字不是本论文v2结果。

## 前提与局限性

- 候选治理手段：先独立提出可核验结论和证据，再引入其他意见；明示证据出处、分歧和最终owner；按实际授权和外部测试验收，不让共识替代证据。
- 用同任务、预算、模型与权限比较单Agent、独立并行及讨论型编排；独立先答本身不是可靠性保证，也不保证比协作更优。
- 实验只覆盖三种模型、文本合成任务、temperature=0及模拟共识。不能从受控诱饵结果推断真实生产群体中所有责任稀释机制或普遍数学定律；论文提出的形式化模型依赖假设。未核补充代码或重跑实验。
- [[Agent-Failure-Causal-Chain]] 的认知层位置属于本库分析，不是实证确定的先后关系。认知偷懒、从众、信息不足、任务退出可能重叠，按可观察失败诊断。

## 关联概念

- [[Multi-Agent-System-Pathology]]、[[Agent-Orchestration]] — 组织结构与信息流。
- [[Agent-Dissociation]] — 迹线与最终输出差异；非心理疾病。
- [[Verifiability]]、[[AI-Restraint]] — 外部证据、停止与升级。
