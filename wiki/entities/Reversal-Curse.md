---
type: entity
title: Reversal-Curse
aliases:
  - 反转诅咒
  - Reversal Curse
  - 逆向问题失败
definition: "LLM 训练中见过'A 是 B'（如 Oasis 在 Boardwalk 首演）却难以从 B 反向查询 A 的现象；知识画像研究提供部分自然事实上的 recall 不对称证据，但不排除训练泛化失败"
created: 2026-08-13
updated: 2026-11-29
evidence_level: high
claim_type: mixed
tags:
  - llm-memory
  - factuality
  - evaluation
related_entities:
  - "[[Knowledge-Profiling]]"
  - "[[Verifiability]]"
  - "[[Memory-Architecture]]"
source_raw:
  - "[[20260215-recall-bottleneck-parametric-factuality]]"
  - "[[20260812-google-recall-bottleneck-factuality]]"
---

# Reversal Curse（反转诅咒）

> [!definition] 定义
> **Reversal Curse（反转诅咒）** 指 LLM 记住了 "A 是 B"（ordered pair）却难以从 B 查询 A 的现象（Berglund et al., 2023预印本，2024 v4）。这是行为方向不对称，不能直接推出权重内部的存储方式。

## 再框架：从"学习失败"到"取用失败"

既有解释集中于 pre-training 侧：自回归目标（factorization curse）、训练动态、数据不对称，解法多为 pre-training 修改或架构改动。知识画像研究（ICML 2026）给出新证据，提出在 WikiProfile 自然事实中取用不对称是一种重要解释：

- **识别-生成分离**：在 open-ended generation 中12/13模型反向更难（Gemini-2.5-Flash例外）；多选中9/13反向更易，4/13相近（§5.2）。识别可以利用选项及其他线索，因此与开放生成的差异支持取用障碍解释，但不证明双向知识已编码，也未排除真实训练关系的差异。
- **thinking 可缓解**：例如GPT-5反向收益19pp、直接12pp；不意味着所有模型或所有反向查询都适用。

## 含义

- 对评测：准确率把 encoding 与 recall 混为一谈，reversal curse 是这一混淆的典型样本。
- 对 RAG/Agent：reversal 类查询不可简单归因于"模型没学"，可尝试检索、改写、直接/反向双向索引并验证答案；成本优势须实际比较（设计建议）。

## 关键数据点

- Berglund et al. [arXiv:2309.12288v4](https://arxiv.org/abs/2309.12288v4) 摘要：对 GPT-3/Llama-1 单向虚构陈述微调后反向查询失败；GPT-4 名人亲属问答正向79%、反向33%。在上下文给定正向关系时可推导反向。不同实验不能与 WikiProfile 直接合并；原始论文待正式来源晋升。
- 识别-生成分离：多选识别中反向问题不再更难（甚至更易），开放生成中反向显著更难
- thinking 对反向问题的收益大于直接问题

## 前提与局限性

- 识别-生成分离基于 WikiProfile（Wikipedia 单跳事实）；复杂多跳场景未验证。
- "recall 而非双向编码缺失"是对既有机制（factorization curse 等）的重解释，非严格证伪——两者可在不同条件中共存。
- WikiProfile 论文及其官方博客不是独立复现；其自然事实实验与原始 Reversal Curse 的受控微调实验并非相同问题。原始反转论文仅核摘要，未复跑。

## 关联概念

- [[Knowledge-Profiling]] — 提供分离 encoding/recall 的诊断框架
- [[Verifiability]] — 识别（可验证、多选）vs 生成（开放 recall）的能力分层
- [[Memory-Architecture]] — 存储与取用分离是记忆系统设计的基础区分
- [[Structured-Agent-Memory]] — 结构化匹配解决"取用"维度，与"存储"正交