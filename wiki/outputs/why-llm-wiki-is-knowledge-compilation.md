---
type: output
title: "为什么 LLM Wiki 不是 RAG，而是知识编译系统"
created: 2026-05-22
updated: 2027-01-01
tags:
  - output
  - llm-wiki
  - knowledge-compilation
---

# 为什么 LLM Wiki 不是 RAG，而是知识编译系统

> **2026-11-28 勘误（原题保留）**：本文历史标题与“RAG 无积累”叙述不再作为一般性判断。RAG 是检索增强生成机制，Wiki 是持久知识资产及治理过程；两者可组合。GraphRAG 的预生成社区报告和本库 GBrain 混合架构已经构成反例。当前口径见 [[RAG-vs-LLM-Wiki]]。以下将旧二元对立收窄到无预编译的基础检索实现。

> [!summary] 核心判断
> [[LLM-Wiki|LLM Wiki]] 与 RAG 不是互斥架构。RAG 是检索增强生成机制，可结合持久索引、缓存、预计算摘要或已编译知识；LLM Wiki 强调可版本化知识资产的编译、校准、复用与退役。本文讨论的差异，限于未持久化综合结果的基础检索实现与显式知识编译工作流。

## 基础检索实现的限制：不自动沉淀综合判断

基础 RAG 的典型动作是：用户提问，系统检索相关片段，将其引入上下文，再由模型回答。它适合实时资料、临时查询和动态数据；若没有缓存、预计算或持久化综合结果，相关材料及其关系可能在后续查询中被重新检索和综合。是否重复理解取决于具体检索与记忆架构，不是 RAG 的定义性限制。

在未配置综合结果持久化或预计算知识层的基础实现中，一次回答结束后，检索片段和模型当时形成的综合判断通常不会沉淀为可治理资产；下次相似查询可能需要重新检索和综合。RAG 系统也可以通过缓存、摘要、索引或知识图谱持久化中间结果。

这是未配置综合结果持久化的基础检索实现的限制，不是 RAG 定义的限制。检索索引本身可持久，检索也可以面向预编译知识。

## LLM Wiki 的关键是持久中间层

[[RAG-vs-LLM-Wiki|RAG vs LLM Wiki]] 的核心差异在于：LLM Wiki 会在 raw source 和用户查询之间建立一个持久的 Wiki 层。

这个 Wiki 层不是原文备份，也不是摘要堆积，而是被编译过的知识结构：
- entity 负责稳定概念。
- topic 负责跨文章整合。
- comparison 负责区分相邻概念。
- output 负责把 Wiki 转化为可读成果。

因此，LLM Wiki 的一次编译不是为了一次回答，而是为了降低未来所有相关回答的理解成本。

## 为什么叫知识编译

[[Knowledge-Compilation|Knowledge Compilation]] 这个类比很准确。

程序编译把源代码转化为更可执行的目标形态。知识编译则把原始文章转化为更可查询、可组合、可审查的 Wiki 形态。

这个过程至少做了四件事：
1. 删除不会改变理解的细节。
2. 提取可复用概念。
3. 建立概念之间的链接。
4. 标记前提、边界和冲突。

如果只做摘要，Wiki 会变成压缩版资料库；如果完成编译，Wiki 才会变成可运行的知识系统。

## 人类的位置没有消失

LLM Wiki 不是把理解外包给模型，而是把整理、重排、初步连接这些高摩擦劳动交给模型。人仍然负责三件事：
- 选择哪些 source 值得进入系统。
- 判断哪些概念和关系真的重要。
- 通过输出和探索反向检验 Wiki 是否有用。

这也是本库新增四动作模型的原因：`compile(source)` 负责摄取，`audit(scope)` 负责可信度，`produce(query)` 负责价值检验，`explore(topic)` 负责提出下一轮问题。

## 对 Agentic Work Atlas 的含义

对本库来说，LLM Wiki 不应该追求“存更多文章”，而应该追求“每次摄取都让未来问题更容易回答”。

这带来一个很实用的判断标准：

> 如果一篇 raw source 不能沉淀为 entity、topic、comparison 或明确的问题，它就不应该被机械编译。

同样，输出不是额外装饰。输出是 Wiki 的压力测试：如果基于现有 Wiki 写不出清楚文章，说明概念还没编译好；如果能写出文章但无法回链证据，说明 Wiki 可信度不足。

## 局限

LLM Wiki 的代价也很明确：
- 它需要高质量 source，否则只是把低质量材料结构化。
- 它需要审查，否则错误链接和虚假综合会持续累积。
- 它适合稳定知识和高频复用问题，不适合完全实时的动态资料。
- 当页面规模继续增长，可能需要 [[GBrain|GBrain]] 这类混合检索架构补足查找效率。

所以极简版本的 LLM Wiki 不应急着工程化。先证明四个动作能形成闭环，再考虑引入更重的检索、调度或自动化。

## 一句话

RAG 是在查询时获取并引入外部知识的机制；LLM Wiki 是持续编译、校准和退役知识的资产治理方式。复利取决于真实复用和证据质量，两者可共同工作。

## 本文使用的 Wiki 页面

- [[LLM-Wiki]]
- [[RAG-vs-LLM-Wiki]]
- [[Knowledge-Compilation]]
- [[Agent-Knowledge-Management]]
- [[GBrain]]

## 回填检查

| 新判断 | 支撑依据 | 处理 |
|--------|----------|------|
| RAG 与 LLM Wiki 是不同维度；旧“RAG 无积累”命题退役 | Wiki: [[RAG-vs-LLM-Wiki]]、[[Knowledge-Compilation]]、[[GraphRAG]] | 保留修正后的判断 |
| Output 是 Wiki 的压力测试 | Wiki: [[Agent-Knowledge-Management]]；实践判断仍需更多 source | 放入 research agenda |
| LLM Wiki 不应机械编译所有 raw source | Wiki: [[Knowledge-Compilation]]；Schema 收录规则 | 保留 |
| 大规模 Wiki 可能需要 GBrain 这类混合检索架构 | Wiki: [[GBrain]] | 保留 |
