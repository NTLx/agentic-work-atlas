---
type: entity
title: Corrective RAG
aliases:
  - Corrective RAG
  - CRAG
definition: "评估检索结果质量并据此选择知识精炼、补充检索或拒答等动作的 RAG 纠错模式"
created: 2026-05-10
updated: 2026-11-29
tags:
  - RAG
  - AI-Architecture
  - Multi-Agent
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Agent-Orchestration]]"
  - "[[Agentic-Engineering]]"
  - "[[Dual-Tier-LLM-Architecture]]"
  - "[[Reflexion]]"
  - "[[Zero-PHI-Policy]]"
  - "[[Evaluation-Set]]"
  - "[[Verifiable-Agent-Engineering]]"
  - "[[Sufficient-Context]]"
source_raw:
  - "[[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]"
  - "[[20260606-google-agentic-rag]]"
---

> [!definition] 定义
> Corrective RAG (CRAG) 的原始方法（Yan 等，2024，arXiv:2401.15884v3，§4）用轻量检索评价器判断检索质量，按 Correct / Incorrect / Ambiguous 触发知识精炼、外部检索补充或组合操作；不局限于二元文档分类，也不保证消除幻觉。OncoAgent 是借用 CRAG 思路的领域原型，而非原论文的同一实现。

## 关键数据点

以下参数来自 OncoAgent 技术原型 §3.3、§4.1–4.3、§8，非通用 CRAG 规范：

- **四阶段流水线**: 召回（Bi-Encoder top-15）→ 距离门控（cosine distance 阈值0.10）→ 重排序（Cross-Encoder top-5）→ 上下文裁剪（max 6,000 字符）
- **拒答策略**: 作者设计在距离门控失败时不调用 Specialist 并返回预设拒答；不能由此保证整个系统零幻觉或域外识别零漏报
- **OncoAgent 实践**: 作者称更换文档评分模型后 grading 成功率0→100%，子宫癌 triage 测试的 RAG confidence 0→2.3+；未给完整样本/校准，不是临床正确率或概率
- **并行评分延迟**: 3-5 篇文档 < 5 秒
- **距离阈值校准**: 医学查询 ~0.06-0.09，域外查询 ~0.11-0.15，硬阈值 0.10
- **知识库来源**: §4.1 报告138个 NCCN 详情页、77份医生指南 PDF、70+指南；§8 的138 PDFs口径不一致；主要为英文 NCCN，未确认 ESMO 已覆盖
- **嵌入与存储**: 使用医学向量模型和本地 ChromaDB，作者按临床术语适配性选择，未证明通用 embedding 普遍不可用
- **失败路径**: 文档评分不合格时最多触发一次 query reformulation；仍失败时进入安全拒答，而不是让生成模型硬答

## 工程价值

CRAG 的价值不只是“检索更准”，而是把 RAG 从“找一些上下文给模型”改成可验证流水线：

1. 先用召回扩大候选集。
2. 再用距离门控筛掉明显域外内容。
3. 再用 cross-encoder 或 judge 评分判断语义相关性。
4. 如果证据不足，重写查询或拒绝回答。
5. 最后才把上下文交给生成模型。

这有助于拦截部分检索错误，但评价器本身可能误判或漏判。对医疗、法律、金融和合规问答来说，最危险的不是“没有答案”，而是“拿错证据回答得很自信”。

## 从相关性纠错到充分性闸门

Google 的 agentic RAG 把这条路线再往前推了一步：即使文档相关，也可能还不够回答原问题。[[Sufficient-Context|Sufficient Context]] 处理的是“拿对了第一段，但还没拿够”的问题；CRAG 处理的是“拿错了文档”的问题。

两者组合后，RAG 的验证链更完整：

1. 先判断候选证据是否相关。
2. 再判断相关证据是否已经足够闭合原问题。
3. 如果仍然不足，就继续检索、重写查询或拒答。

## 前提与局限性

- **前提**: 嵌入、重排和评价器需按目标语料及任务独立校准；领域模型是一种选择，不是普遍前提。
- **前提**: 需要足够的文档覆盖度；知识库外的查询只能返回安全拒绝
- **局限性**: 距离阈值需要针对特定领域进行校准，不同领域的最优阈值不同
- **局限性**: 一次重试是 OncoAgent 实现设置；其它实现按成本、时延、风险及缺口设置停止规则。
- **局限性**: 相关性、来源真实性、时效、充分性与最终答案正确性不同；CRAG 不能保证生成模型正确解释证据。高风险临床原型未完成大规模专家验证，不作为诊疗工具。
- **证据定位**: 回读 OncoAgent 原始摘录及已校准摘要、Google Agentic RAG；原始 CRAG 论文 https://arxiv.org/html/2401.15884v3 摘要/§4用于术语勘误，待正式来源晋升；未复跑。
- **局限性**: 如果知识库本身过时、缺失或来源混杂，评分流程只能暴露缺口，不能凭空补齐权威知识

## 关联概念

- [[Agent-Orchestration]] — CRAG 常作为多 Agent 系统中的检索节点
- [[Dual-Tier-LLM-Architecture]] — CRAG 为不同层级的模型提供质量可控的上下文
- [[Agentic-Engineering]] — CRAG 是 Agentic 工程中提升 RAG 质量的核心模式之一
- [[Reflexion]] — CRAG 处理上下文质量，Reflexion 处理生成结果质量
- [[Zero-PHI-Policy]] — 医疗场景中，CRAG 查询应先经过隐私前置处理
- [[Evaluation-Set]] — CRAG 阈值和评分器需要用真实失败样本校准
- [[Verifiable-Agent-Engineering]] — CRAG 是“上下文可验证”的代表机制
- [[Sufficient-Context]] — CRAG 之后的下一层验证：证据是否已经足够回答
