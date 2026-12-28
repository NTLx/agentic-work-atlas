---
type: entity
title: Cache-Augmented Generation
aliases:
  - CAG
  - Cache-Augmented Generation
  - 缓存增强生成
definition: "将相对稳定的文档集合以固定顺序放入模型提示词的前缀，并利用服务商的 prompt caching 降低重复上下文输入成本的生成策略；不等同于 RAG，也不自动解决长上下文推理、全局聚合或缓存路由问题。"
created: 2026-12-28
updated: 2026-12-28
evidence_level: medium
claim_type: extracted
tags:
  - CAG
  - prompt-caching
  - retrieval
  - context-engineering
related_entities:
  - "[[Agentic-RAG]]"
  - "[[Deterministic-Retrieval]]"
  - "[[Context-Engineering]]"
  - "[[GraphRAG]]"
  - "[[Knowledge-Graph]]"
topics:
  - "[[Agent-Knowledge-Management]]"
source_raw:
  - "[[20261202-openrouter-rag-vs-cag]]"
---

# Cache-Augmented Generation（CAG）

## 定义

CAG 将完整或较完整的文档集合按固定顺序放在 prompt 的稳定前缀中，每次请求重复相同前缀，依赖模型服务商的 prompt cache 降低后续请求的输入成本。它减少了按问题进行检索的必要性，但要求语料能舒适放入模型上下文，且前缀、缓存键、provider 路由和缓存有效期符合服务商机制。

CAG 不是“缓存检索结果”的同义词，也不是 RAG 的通用替代品。Prompt caching 只降低重复前缀的输入成本，不会自动降低输出推理成本或保证模型正确使用全部上下文。

## 与 RAG 的区别

| 维度 | RAG | CAG |
|---|---|---|
| 上下文输入 | 每次检索少量相关片段 | 每次携带完整固定语料前缀 |
| 主要机制 | Embedding / keyword retrieval / rerank | Prompt prefix + provider cache |
| 成本随语料规模 | 检索输入相对稳定，另有索引成本 | 缓存命中后仍随上下文规模增长 |
| 更新方式 | 更新索引与相关文档 | 更新前缀可能需要重建缓存 |
| 多跳问题 | 单轮 top-k 容易漏掉间接关联；可迭代检索 | 只要上下文可见，跨文档连接更直接 |
| 全局聚合 | top-k 不适合全库计数 | 完整上下文也不保证可靠计数，应调用工具 |

## OpenRouter 三种规模实验（2026-12）

[[20261202-openrouter-rag-vs-cag]] 在合成商品目录的 80 / 600 / 3,000 商品规模上，每个规模测试 40 道问题。CAG 在两个模型上总体准确率更高，优势主要来自 two-hop 问题；Hybrid RAG 通过 BM25 修复 SKU 精确匹配。大目录 CAG 仍只能答对 4–5/12 道全目录计数题，而结构化工具查询在大目录上答对 40/40。

GPT-6 Luna 的 CAG 成本从 9K tokens 规模的 \$0.13/千题上升到 330K tokens 的 \$8.70/千题；Hybrid RAG 在三种规模约 \$0.13–\$0.14/千题。DeepSeek 默认路由的缓存命中受 11 家 provider 分流影响；固定 session_id 后缓存比例从 75% 提升到 97%，但第三方低价 provider / FP4 路由在单次测试中准确率下降。实验为合成数据、每种配置单次运行，不能视为普遍 benchmark。

## 适用边界

适合：
- 文档集较小、变化较少且能舒适放入上下文；
- 同一稳定语料会被连续查询；
- 问题需要在多份文档间建立联系，而单轮检索经常遗漏关联证据。

不适合单独承担：
- 大规模、频繁更新或超出上下文预算的知识库；
- 全局计数、精确聚合、筛选和排序；
- 对精确标识符要求高、但没有确定性索引/查询工具的场景；
- 对缓存命中和 provider 选择无法观测或控制的成本敏感场景。

## 工程实践

1. 固定文档顺序与 prompt 前缀，避免无关动态内容插入缓存前缀。
2. 对同一逻辑会话使用稳定 session_id（遵循 provider 的具体路由合同）。
3. 监控 cached input tokens、provider、输入/输出成本、首请求缓存写入成本和正确率。
4. 限制量化版本或 provider 时，验证质量变化，不应只按最低价格路由。
5. 将全局统计、精确过滤、关联查询交给 SQL 或专用工具。
6. 语料更新时明确缓存失效、版本与并发更新策略。

## 与其他检索机制的关系

- [[Agentic-RAG]]：在大语料、多跳或不确定查询中动态分解和迭代检索。
- [[Deterministic-Retrieval]]：精确标识符、版本、元数据与可验证查询。
- [[Context-Engineering]]：管理固定前缀、上下文预算、缓存和成本。
- [[GraphRAG]] / [[Knowledge-Graph]]：提供显式实体关系与跨文档连接。
