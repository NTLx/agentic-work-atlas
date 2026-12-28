---
type: source-summary
title: "RAG vs CAG: We Measured Accuracy and Cost at 3 Sizes"
canonical_url: "https://openrouter.ai/blog/insights/rag-vs-cag/"
raw_state: full
raw_storage: r2
raw_object_key: "raw/2026/12/20261202-openrouter-rag-vs-cag/54f23399103204be1a1ecb4db11257bac025f1e7e9c3ae7e99deee784e54fbaa.md"
raw_sha256: "54f23399103204be1a1ecb4db11257bac025f1e7e9c3ae7e99deee784e54fbaa"
author: "OpenRouter"
published: 2026-12-02
created: 2026-12-28
updated: 2026-12-28
evidence_level: medium
claim_type: extracted
tags:
  - RAG
  - CAG
  - prompt-caching
  - retrieval
  - evaluation
source_locator:
  - "How we tested: synthetic outdoor product catalog; 80 / 600 / 3,000 products; 40 questions per size"
  - "Accuracy table: Plain RAG, Hybrid RAG, CAG on GPT-6 Luna / DeepSeek V4.1 Flash"
  - "Question-type breakdown: single fact, two-hop, whole-catalog"
  - "Cost table: per 1,000 questions at three catalog sizes"
  - "DeepSeek provider routing table: default, session_id, session_id + provider.sort=price"
  - "Limitations: synthetic data, single run per configuration, two tested models"
---

# OpenRouter：RAG vs CAG——三个规模下的准确率与成本实测

> [!info] 来源与证据边界
> OpenRouter 于 2026-12-02 发布；实验实际运行日期为 2026-11-08。使用合成户外用品商品目录，在约 9K、66K、330K token 三种规模上，每种规模提出同样的 40 个问题。模型为 GPT-6 Luna 与 DeepSeek V4.1 Flash，reasoning effort 设为 low。每种配置仅运行一次，数据是特定模型、路由、价格和合成数据集上的工程实验，不是独立复现或普遍性能基准。

## 1. 核心结论

CAG（Cache-Augmented Generation）在三个目录规模、两种模型上均取得更高或相近的准确率，尤其明显改善跨文档 two-hop 问题；但成本随完整上下文规模增长。Hybrid RAG（向量召回 + 关键词召回 + rerank）在中大型数据集上成本更稳定，适合数据集较大或变化频繁的场景。

两者都不擅长依靠模型直接完成全目录计数。实验中让模型调用查询目录的工具后，才在大目录上将 40 道题全部答对。

## 2. RAG 与 CAG 的工作方式

- **Plain RAG**：将文档切块并生成 embeddings；每个问题检索语义最相近的 chunks，再经 reranker 选出少量上下文。
- **Hybrid RAG**：在向量召回之外加入 keyword search（BM25），再合并、rerank。关键词检索尤其适合 SKU、编号等精确字符串。
- **CAG**：将全部文档按固定顺序放在 prompt 前部，每次请求携带相同前缀，利用 provider prompt cache 降低重复输入成本。它减少检索系统组件，但没有消除上下文长度、缓存路由和输出推理成本。

| 维度 | RAG | CAG |
|---|---|---|
| 模型可见内容 | 每题选出的少量 chunks | 每题完整文档集合 |
| 主要工程组件 | Embedding index、检索、rerank | 固定 prompt 前缀、缓存与路由 |
| 单题输入成本 | 对文档总量相对稳定 | 随文档规模增长，缓存可降低重复前缀成本 |
| 适用数据集 | 大型、频繁变化的数据集 | 能舒适放入上下文、较少变化的数据集 |
| 主要失效模式 | 召回遗漏、精确字符串匹配失败、跨文档链路断裂 | 长上下文推理与计数困难、缓存未命中、路由变化 |

## 3. 实验设计

合成户外用品目录，每个商品页面包含名称、SKU、价格、重量、保修期等字段，部分商品包含兼容关系。

| 目录规模 | 商品数 | Token 数 |
|---|---:|---:|
| Small | 80 | 8,871 |
| Medium | 600 | 66,053 |
| Large | 3,000 | 329,303 |

每个规模 40 题：Single fact 16 题（8 道 SKU、8 道商品名称）；Two-hop 12 题（跨两个商品页面）；Whole-catalog 12 题（需要跨大量商品记录聚合或计数）。

RAG 中每个商品页作为一个 chunk；使用 mongodb/voyage-4-lite 生成 embeddings，mongodb/rerank-3-lite 进行 rerank。Plain RAG 从向量召回 30 页并 rerank 至 5 页；Hybrid RAG 从向量和关键词检索各取 15 页，合并后 rerank 至 5 页。CAG 将整个目录放入 system message。大目录额外测试了可通过两个工具查询和筛选目录的模型。

## 4. 准确率：CAG 优势主要来自跨文档问题

下表每格先列 GPT-6 Luna，后列 DeepSeek V4.1 Flash；分母均为 40。

| 目录 | Plain RAG | Hybrid RAG | CAG |
|---|---:|---:|---:|
| 80 商品（约 9K tokens） | 23 / 23 | 26 / 26 | 40 / 40 |
| 600 商品（约 66K tokens） | 10 / 10 | 17 / 17 | 31 / 35 |
| 3,000 商品（约 330K tokens） | 9 / 9 | 17 / 16 | 31 / 32 |

大目录按题型拆分（GPT-6 Luna / DeepSeek V4.1 Flash）：

| 题型 | Plain RAG | Hybrid RAG | CAG |
|---|---:|---:|---:|
| Single fact（16） | 8 / 8 | 16 / 16 | 16 / 15 |
| Two-hop（12） | 0 / 0 | 1 / 0 | 11 / 12 |
| Whole-catalog（12） | 1 / 1 | 0 / 0 | 4 / 5 |

### 4.1 精确标识符：向量语义召回的盲点

大目录中 Plain RAG 能答对全部 8 道商品名称题，却答不对任何一道 SKU 题。SKU（如 CX-15350）语义信息很少，正确页面在 3,000 个候选中排名约 690–2,384，无法进入向量 top-30。小目录中仍能命中 5/8 SKU 题。

BM25 对每道 SKU 题都将正确页面排第一，因此 Hybrid RAG 在所有规模上都答对全部 16 道 single-fact 题。这不是“向量检索无用”，而是不同召回信号覆盖不同查询类型。

### 4.2 两跳问题：单轮检索缺少动态扩展

问题可能先提到 trekking pole，再询问它兼容的 backpack 的保修期。单次检索会优先召回 trekking pole 页面，但第二个 backpack 页面未必与原问题直接相似。大目录中该页面排名 18–799，未进入最终上下文。

CAG 将所有页面置于上下文，因而能完成这类跨页面关联。RAG 若要处理此类问题，需要 query decomposition、multi-hop retrieval、iterative retrieval 或 agentic search，而不是只扩大单次 top-k。

### 4.3 全目录聚合：上下文完整不等于可靠计算

RAG 只发送 5 个页面，无法对数百个记录进行可靠计数。CAG 虽然看到了完整目录，大目录仍仅答对 4–5/12 道全目录题。工具查询方案通过结构化 lookup/filter/sort，在大目录上两种模型均答对全部 40 题。

**重要区分**：检索负责提供相关证据，长上下文负责扩大可见信息，工具查询负责确定性筛选和聚合；不能将后两者都交给语言模型凭上下文“数出来”。

## 5. 成本：缓存不改变随上下文规模增长的成本结构

下表为每 1,000 个问题的平均成本，RAG 包含 embedding 与 reranking 成本；CAG 包含首次写入缓存请求。GPT-6 Luna / DeepSeek 默认路由：

| 目录 | Luna Plain RAG | Luna Hybrid RAG | Luna CAG | DeepSeek Plain RAG | DeepSeek Hybrid RAG | DeepSeek CAG |
|---|---:|---:|---:|---:|---:|---:|
| 80 商品 | \$0.15 | \$0.13 | \$0.13 | \$0.20 | \$0.17 | \$0.73 |
| 600 商品 | \$0.15 | \$0.14 | \$0.92 | \$0.20 | \$0.20 | \$4.09 |
| 3,000 商品 | \$0.15 | \$0.14 | \$8.70 | \$0.22 | \$0.21 | \$21.92 |

每道 RAG 问题约发送 650–710 tokens，三种规模差别不大；CAG 每道问题携带整个目录，绝大部分输入以缓存价格计费，但输入规模依旧影响总成本。首次 CAG 请求负责写入缓存，大目录首次请求在两种模型上均约 \$0.08；RAG 的一次性 embedding 建库成本则未计入表格。

GPT-6 Luna 在超过 272K tokens 后输入与缓存输入价格翻倍，是 330K 规模 CAG 成本陡增的特定定价因素。不同模型和供应商的缓存价格、上下文价格与输出推理价格可能完全不同，不能照搬该成本数字。

## 6. DeepSeek CAG：缓存命中率取决于供应商路由

DeepSeek 默认路由将 CAG 请求分发到 11 家 provider；每家 provider 的缓存相互独立。大目录默认路由缓存输入比例为 75%，而 GPT-6 Luna 的请求都由 OpenAI 提供，缓存比例为 97%。

OpenRouter 的 sticky routing 默认根据首条 system/developer 消息和首条非 system 消息判断请求关联性。CAG 的 system 前缀固定，但 user question 每次变化；若不指定 session_id，请求可能被视为不同会话。默认 sticky routing 也要检测到 cache hit 后才激活。

使用固定 session_id 后，请求被固定到单一 provider：

| DeepSeek CAG（3,000 商品） | Providers | 缓存输入 | 正确数 | 每 1,000 题成本 | Lookup 题成本 |
|---|---:|---:|---:|---:|---:|
| Default routing | 11 | 75% | 32/40 | \$21.92 | \$20.16 |
| 固定 session_id | 1 | 97% | 38/40 | \$15.85 | \$6.31 |
| session_id + provider.sort=price | 1 | 95% | 30/40 | \$7.35 | \$1.97 |

固定 session_id 后 lookup 题成本约下降 3 倍；剔除首次缓存写入请求后约下降 7 倍。第三种路由使用更便宜 provider，lookup 成本比默认路由低约 10 倍，但正确数从 38 降至 30。该 provider 运行 FP4 量化版本；单次实验无法证明精度下降由量化导致。若需要控制精度，应使用 quantizations 过滤，而不是只按价格路由。

计数类问题可能触发长达三分钟的推理，主要成本来自 output tokens，prompt caching 不会降低输出 token 费用。应同时观察 cached_tokens、provider、input cost、output cost 和正确率。

## 7. 工程选型建议

- **小规模、低频变更、可放入上下文**：先试 CAG；固定文档顺序和前缀，使用稳定 session_id，验证缓存命中与总成本。
- **大规模或频繁变化的数据集**：优先 Hybrid RAG；向量召回覆盖语义查询，BM25 覆盖 SKU、编号、专有名词，再 rerank。
- **跨文档、多跳问题**：若数据集能放入上下文可用 CAG；否则采用 Agentic / iterative retrieval，多轮定位关联文档。
- **全局计数、聚合、筛选、排序**：调用 SQL 或专用数据查询工具，不依赖 RAG top-k 或 LLM 对长上下文进行精确计数。
- **成本敏感的 CAG**：固定前缀与 session_id；检查 provider sticky routing、量化约束、缓存命中率及 output token。只看缓存比例不够，还需看正确率和最终账单。

## 8. 本库综合：RAG、CAG 与 Tool Query 应视为互补层

这篇实验不支持“CAG 替代 RAG”。更合理的架构不是二选一，而是按问题结构选择证据获取路径：

1. **Small static corpus → CAG**：以完整上下文换取跨文档可见性，适合小型稳定知识包。
2. **Large / changing corpus → Hybrid RAG**：检索缩小上下文，关键词召回补足精确匹配。
3. **Multi-hop / ambiguous query → Agentic Retrieval**：分解问题、检索中间实体，再继续检索。
4. **Exact counts / filters / joins → Deterministic Tool Query**：将计算交给数据库或领域工具，模型负责解释结果。

### 对 LLM Wiki 的启示

LLM Wiki 当前采用 Markdown 文件、实体与主题索引、Raw 归档和 Agent 通过 ServerFS 访问的模式。它不是本文的合成商品目录，不能直接用本文成本或准确率推断 Wiki 适合 CAG 还是 RAG。

可迁移的架构判断：
- 规模较小、更新频率低、目标明确的局部知识包，可以按任务构建 CAG prompt，不必为每次查询都检索。
- 全库知识探索仍需要索引、主题、实体和检索；仅将全库文档塞进上下文不是可扩展方案。
- 精确查找某个实体、文件、版本、来源或 frontmatter 字段，应使用确定性文件/元数据查询，不依赖纯语义向量。
- 跨实体推理需要迭代检索与关系扩展，而不是把 top-k 相似段落视为完整证据链。
- 对数量、分布、Raw 编译状态、索引完整性等全局问题，应通过 registry、文件系统或结构化查询计算。

**综合判断**：CAG 是一种利用 prompt caching 降低“重复完整上下文”边际成本的策略，不是新的通用知识库检索范式。RAG、CAG、Agentic retrieval 和 deterministic query 分别解决不同问题，系统应按查询类型组合，而不是按单一准确率或单次 token 成本选型。

## 9. 相关知识

- [[Agentic-RAG]]：多跳与迭代检索。
- [[Deterministic-Retrieval]]：精确查询与工具约束。
- [[Context-Engineering]]：上下文组织、缓存与成本管理。
- [[GraphRAG]]：关系和全局问题的知识图谱检索。
- [[Knowledge-Graph]]：实体关系和跨文档连接。
