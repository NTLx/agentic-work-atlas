---
type: source-summary
title: "Agent Memory: 4 Designs Tested Across 12 Sessions"
canonical_url: "https://openrouter.ai/blog/tutorials/agent-memory/"
raw_state: full
raw_storage: r2
author: "OpenRouter"
published: 2026-12-04
created: 2026-12-29
updated: 2026-12-29
evidence_level: medium
claim_type: mixed
tags:
  - agent-memory
  - memory-system
  - context-engineering
  - retrieval
  - evaluation
source_locator:
  - "What is agent memory?: 短期/长期记忆定义，跨会话记忆与单会话 compaction 的区分"
  - "What are the main ways to give an agent memory?（含正文图表）: Full history / Summary notes / Retrieval / Notes plus retrieval 四种设计与 prompt token 构成"
  - "How did each design do on the same 12 sessions? — How we set up the test / The results: 12 会话、2 seeds、19 项植入事实与干扰项、8 道问法改写的精确答案题、notes 提示词、五种设置总表"
  - "Why do agents get counts wrong across sessions?: 计数题 22/30、四类错误答案、第六种 JSON 三段式记忆（43/48、2/6 计数正确、24–79 条事件）"
  - "What does each memory design cost?: 每组问题请求成本、后台 notes/embedding 成本、Haiku 5.5 超过 100K tokens 的价格跳档"
  - "How to build agent memory that holds up / Next steps / FAQ: 七条编号建议（原 HTML 含空 li 跳号）、StateAccessor 运行状态与跨会话记忆分离、与 RAG 的区别"
---

# OpenRouter：跨会话 Agent Memory 四种设计实测（12 个会话）

> [!info] 来源与证据边界
> OpenRouter 官方博客于 2026-12-04 发布，署名 OpenRouter（Organization），无个人作者。属于厂商自办、机制说明透明的合成对比实验：2 个随机种子、3 个模型、每个设计 48 个精确匹配判分答案。原文未提供公开数据集、生成脚本或原始日志下载链接（外链均为模型页与 OpenRouter 自家文档）。实验结果支持方向性机制判断，不构成跨场景的性能排名或独立复现证据。完整原文私有留存于 R2（`raw_state: full`），经 Registry 与 canonical URL 关联。

## 1. 核心判断

- **跨会话记忆的差距主要不在“记住事实”，而在 prompt 体积与计数责任划分。** 在 8 道精确答案题上，Summary notes、Retrieval、Notes plus retrieval 均为 47/48，Full history 为 46/48；但 Full history 中位 prompt 为 97,341 tokens，约为 Summary notes（639 tokens）的 152 倍（作者称约 150 倍、不足 1%）。
- **稳定偏好、规则、一次性配置、更新后的事实和干扰项辨别全部被各记忆设计答对；跨会话事件计数是最薄弱环节。** 计数题在全部记忆运行中仅答对 22/30（分母口径见第 5 节核算）；把事件写成 LLM 维护的 append-only JSON 日志反而更差。
- **作者给出的默认工程路径**：先用 Summary notes 承载跨会话 durable facts，用户追问旧聊天精确细节时叠加 Retrieval，跨会话计数与总额交给应用代码写入数据库表并由 Agent 调用查询工具；单次运行的断点恢复（run state）与跨会话记忆分开。
- **本库综合**：这与 [[20261202-openrouter-rag-vs-cag]] 的结论同构——长上下文或检索负责提供证据，精确筛选、聚合与计数应交给确定性工具（见 [[Deterministic-Retrieval]]）。但原文低估了把模型改写后的 notes 注入 system prompt 的提示注入风险，也未交代 Full history 是否计入 prompt caching。

## 2. 四种设计与实验方法（原文事实）

### 2.1 概念边界

- **Short-term memory**：当前 session 的 transcript，每次请求都放进 messages 数组发送。
- **Long-term memory（agent memory）**：应用从先前会话保存并在后续请求中重新加入 prompt 的信息；LLM 跨 API 调用本身没有记忆。原文明确区分：跨会话携带事实不同于单条长任务内的上下文压缩（compaction），也不同于 [[20261202-openrouter-rag-vs-cag]] 讨论的文档库缓存。

| 设计 | 会话间工作 | 每次请求注入内容 | 会话间增长特征 |
|---|---|---|---|
| Full history | 不做事，直接追加新会话 | 全部历史消息 | prompt 随会话线性增长 |
| Summary notes | 会话后由模型重写一份短记忆文件 | memory file（放入下一会话 system prompt） | 文件长度大致恒定，但可能漏数字、超字数 |
| Retrieval | 消息到达时做 embedding，提问时取向量最近邻 | 与当前问题最近的 top-k 原始消息 | 单次 prompt 大小稳定，向量索引增长 |
| Notes plus retrieval | 两者都做 | memory file + 检索消息 | 单次 prompt 大小大致稳定 |

正文图表（`https://openrouter.ai/blog/images/agent-memory-designs-prompt-size.png`，已目视核对）补充了结果表中未列出的 token 区间：Summary notes 文件约 170–340 words（500–1,200 tokens）；Retrieval 每题取 top 4 条消息（8 题合计 27 条不同消息），约 750–1,050 tokens；Notes plus retrieval 合计约 1,000–1,600 tokens；Full history 为 95K–130K tokens（随 tokenizer 而变）。

### 2.2 测试设置

- **语料**：人工编写的开发者与 coding assistant 合成对话，12 个会话、2 个随机种子版本，每版约 345,000 字符（按 tokenizer 不同为 95,000–130,000 tokens）；每会话 24 轮普通编码问答，在固定位置植入事实、更新与干扰项。
- **目标事实**：repo 包管理偏好 `pnpm`；禁止直推 `main`、须对 `develop` 开 PR；staging 数据库 `pg-stg-07.internal:6543`；session 3 测试框架从 Jest 改为 Vitest；session 7 居住地 Lisbon 改为 Berlin；v2 发布日 March 18；session 1、3、9 三次 staging 部署因构建步骤 OOM 失败。
- **干扰项**：production 数据库主机名、一位在 Lisbon 的同事、v1 发布日、旧 Jest 配置、一次 production 部署失败、两次成功的 staging 部署。
- **提问与评分**：session 13 提出 8 道与原文措辞不同的精确答案题（偏好、规则、主机端口、更新后测试框架、更新后时区城市、staging 失败次数、v2 日期、失败原因），代码按 exact match 判分。
- **模型与参数**：Claude Haiku 5.5、GPT-6 Luna、DeepSeek V4.1 Flash，统一 `reasoning.effort: "low"`。No memory 加上四种记忆设计共 5 个 setup；每设计答案数为 3 模型 × 2 seeds × 8 题 = 48。
- **Notes 提示词**（原文逐字保留在 Raw）要求保留 durable facts/preferences/rules/不含凭据的配置细节及带计数的事件、用新值替换变更事实、250 words 以内、只输出记忆文件。
- **Retrieval 实现**：用 `mongodb/voyage-4` 通过 OpenRouter embeddings API 嵌入所有历史消息，每题取最近 4 条并标注 session 编号。作者提醒：生产环境中检索到的历史 transcript 必须作为不可信 user/context 数据传入，与可信 system 指令隔离。

## 3. 结果与成本（原文事实）

| 设计 | 正确数 | Claude Haiku 5.5 | GPT-6 Luna | DeepSeek V4.1 Flash | 中位 prompt tokens | 中位耗时 |
|---|---:|---:|---:|---:|---:|---:|
| No memory | 0 / 48 | 0 / 16 | 0 / 16 | 0 / 16 | 261 | 2.4 s |
| Full history | 46 / 48 | 16 / 16 | 15 / 16 | 15 / 16 | 97,341 | 4.9 s |
| Summary notes | 47 / 48 | 16 / 16 | 15 / 16 | 16 / 16 | 639 | 3.6 s |
| Retrieval | 47 / 48 | 16 / 16 | 15 / 16 | 16 / 16 | 785 | 3.0 s |
| Notes plus retrieval | 47 / 48 | 15 / 16 | 16 / 16 | 16 / 16 | 1,163 | 3.6 s |

- 作者明确指出 46 与 47 的 1 题差距属于噪声；真正的差异是 token 量。
- 四种记忆设计在稳定偏好、两处更新、staging 主机、发布日期和失败原因上全部答对（含成功排除干扰项）。计数之外的少数失分都来自 Claude Haiku 5.5：两次把 push 问题答成“no”但漏掉 `develop` 分支（一次在 Notes plus retrieval，另一次在后来的 JSON 设计）。
- 成本对比（1 组问题 = 1 次请求回答全部 8 题）：

| 设计 | 每组问题请求成本 | 12 个会话后台成本 | 随会话堆积趋势 |
|---|---|---|---|
| No memory | \$0.00007–\$0.00021 | 无 | 持平 |
| Full history | \$0.012–\$0.066 | 无 | 每会话增长 |
| Summary notes | \$0.00011–\$0.00037 | 每模型写 notes \$0.015–\$0.031 | 大致不变 |
| Retrieval | \$0.00018–\$0.00051 | 每 seed 嵌入约 600 条消息与问题 \$0.006 | prompt 不变，索引增长 |
| Notes plus retrieval | \$0.00013–\$0.00043 | 上述两项之和 | 大致不变 |

- Full history 请求成本分别为 GPT-6 Luna \$0.012、DeepSeek V4.1 Flash \$0.022、Claude Haiku 5.5 \$0.066。Haiku tokenizer 把同一历史算成约 130,000 tokens（高于另两者的约 95,000），越过其 100,000-token 价格档，输入单价从 \$0.10/M 升至 \$0.50/M；四种设计中只有 Full history 跨档。
- Summary notes 每次重写约花 \$0.001–\$0.003 读取整场会话（GPT-6 Luna 约 \$0.0013/会话），12 会话总写入成本约等于 session 13 一次 Full history 请求。作者承认成本区间重叠较大，主要受回答/推理长度与 DeepSeek 实际 provider 影响。

## 4. 为什么跨会话计数失败：两种不同失效路径

原文把计数错误拆成两类机制，这比总分更有解释价值：

1. **相似事件混淆（Full history / Retrieval）**：staging 失败发生在 session 1、3、9，干扰项有 production 失败和 staging 成功部署。Full history 下 GPT-6 Luna 与 DeepSeek V4.1 Flash 在 seed 2 都答了 4——把明确排除的 production 失败算了进去；Retrieval 下 GPT-6 Luna 也犯了一次同样错误。说明即使原始证据在上下文里，模型仍可能跨来源/环境误合并同类事件。
2. **摘要丢数值（Summary notes）**：提示词已明确要求 “events worth tracking (with counts)”，GPT-6 Luna 的 notes 却写成 “Staging builds have had reported OOM failures”——保留了事件语义，丢掉了次数，最终回答 “unknown”。这是有损压缩对可聚合维度（cardinality）的结构性丢失，不是偶发笔误。Notes plus retrieval 因同时带有原始消息，是唯一计数 6/6 全对的设计。

**第六种设置：结构化 JSON 记忆更差。** 作者追加测试了三段式 JSON 文件：Facts（变更即覆盖的当前值）、Rules、Events（append-only，每会话每个值得记录的事件一条，绝不合并或删除）。结果：

- 总分降到 **43/48**（低于纯 Summary notes 的 47/48），计数仅在 **2/6** 次运行答对，错答为 2、1、4 和 “unknown (at least 2 logged)”。
- 12 个会话后事件日志增长到 **24–79 条**，模型跨会话用不同措辞记录同类失败，导致后续模型既难去重也难稳定筛选（漏记、重记同时发生）。
- 中位 prompt 涨到 **3,297 tokens**（约为 Summary notes 的 5 倍），12 会话写文件成本每模型 \$0.017–\$0.060。

作者据此建议：跨会话计数/求和（如部署失败、工单量）由应用代码写入数据库表，Agent 用工具查询，不让模型在摘要或事件散文里做账本。

## 5. 质疑与独立核算（本库分析）

- **“22/30”的分母口径混合了五种记忆设置。** 按原文逐项列出的计数失误，前四种设计 24 次运行共错 4 次（Full history 2 次 + Retrieval 1 次 + Summary notes 1 次 + Notes plus retrieval 0 次），即应为 **20/24**；再加上第六种 JSON 设计的 2/6（错 4 次），五种记忆设置合计才是 **22/30**。原文在讨论“四种设计”的段落里直接写 “Across all memory runs, it was right 22 times out of 30”，读者若不后读 JSON 段落会误以为四种设计共 30 次计数运行。以上为本库算术重构，原文未显式解释这一口径。
- **植入项数量自述与逐项列举对不上。** 原文称植入了 19 个 facts/updates/distractors，但正文列出的目标事实按文字倍数相加为 9 项（1 偏好 + 1 规则 + 1 主机 + 2 更新 + 1 日期 + 3 staging 失败），干扰项为 7 项（5 个单项 + 2 次 staging 成功），合计 **16**；剩余 3 项未说明是否为未列出的植入项。
- **统计功效与合成偏差**：仅 2 个随机种子、8 道题、事实植入位置固定、干扰项类别显式。笔记长度指令要求 <250 words，实际却漂移到 170–340 words——说明提示词里的软上限并不可靠，若长度是硬约束需代码校验与重写。exact match 评分把“漏写 develop 分支”与“事实记错”混在一起，既测记忆也测回答完整度。
- **模型与摘要器角色耦合**：两种 notes 设计中各模型自己写 notes 再自己答，模型间差异混合了“记录者能力”与“读者能力”。作者建议用便宜模型写 notes、强模型回答，但明确承认未测试该组合。Retrieval 条件也较有利：8 道题都是措辞完整、目标明确的独立问题，每题取 top 4 就覆盖 27 条不同消息；真实多轮指代、话题切换和隐含追问下的召回率未测。
- **成本比较未交代 prompt cache 假设**：Full history 的逐会话追加具有稳定前缀，理论上易受 prompt cache 影响，但文章未说明缓存命中/价格口径（其两天前发布的 [[20261202-openrouter-rag-vs-cag]] 却专门证明缓存路由对成本的决定性影响）。因此“Full history 发送约 150 倍 tokens”是稳健事实，而“账单贵 60–100 倍、延迟 4.9s vs 3.6s”只能视为该次运行条件下的观测。反过来，把每次重写的 memory file 放进 system prompt 也会改变前缀缓存，放置位置与缓存失效成本值得单独测（参见 [[Compaction]] 中的前缀缓存张力）。
- **数据库方案的适用前提**：让应用代码把事件写进 DB 表，前提是“什么算一次可计数事件”在代码层可确定性识别（如工具调用返回的 deploy status）。对散落在自由文本对话里的隐式纠正、非结构化失败或需要语义判断的事件，写表前仍可能需要模型抽取——只是抽取与去重责任移到了可审计、可对账的离线/写入管线，而非查询时靠模型读散文计数。

## 6. 跨来源关联与增量认识

### 6.1 按注入机制而非按“记忆类型”选型

[[Multi-Layer-Memory]] 与《[[Agent Memory _ The 5-Layer Playbook]]》按认知职能（工作/情景/语义/程序/遗忘）分层，本文按“下一轮 prompt 里放什么”区分四种注入机制。两套分类正交：Summary notes 同时压缩了语义事实、偏好和程序规则，Retrieval 负责按需回取情景原文。尤其值得注意的是，《5-Layer Playbook》一类经验总结常建议“在记忆里记录带计数的事件”，而本文的直接证据表明：**仅靠提示词让 LLM 维护带计数笔记或 append-only 事件列表都不可靠**——这强化了 [[Memory-Architecture]] 中“按信息类型选载体，动态可聚合状态留指针/工具”的原则。

### 6.2 与 Anthropic 组件框架及 RAG/CAG 实验的互证

- [[20261106-anthropic-components-of-agent-memory]] 区分 transcript、memory notes、representations 与 injected context；本文的 Full history / Retrieval 对应 transcript 的全量回放与按需回取，Summary notes 对应 notes 层。本文的增量是把四种注入组合放在同一可判分测试里比较 token 量级，并证明 notes 与 retrieval 对“更新类事实”都不弱（Jest→Vitest、Lisbon→Berlin 全对，支持 [[Staleness-Problem]] 中“替换旧值 + 给检索结果标注时间/会话号”的做法）。
- [[20261202-openrouter-rag-vs-cag]] 发现全目录计数只有 lookup/filter/sort 工具能做到 40/40，而 CAG/RAG 都失败；本文在跨会话记忆场景复现了同方向现象（同一发布方的两组独立实验，机制互证，但仍非外部机构复现）。两篇共同支持 [[Deterministic-Retrieval]]：概率/长上下文机制负责提供候选证据，确定性状态与查询负责精确计数和聚合。

### 6.3 被原文低估的安全不对称：system prompt 通道的 notes 清洗风险

原文专门提醒 Retrieval 的历史消息要作为不可信上下文与 system 指令隔离，防止旧工具输出或粘贴文本被当成策略执行（参见 [[Shared-Memory-Contamination]] 与 [[Prompt-Injection-Risk]]）。但它忽略了 Summary notes 的提权路径：**notes 同样改写自包含外部不可信文本的历史 transcript，却被放进下一轮 system prompt**。如果某次旧会话的工具输出含有恶意指令，经模型摘要压缩后可能以更高权限、去语境化的“规则/事实”形式持久化进 system prompt。原文没有测试这种 notes 介导的间接提示注入；工程上至少应保持 notes 来源/范围可追溯、区分用户明确规则与外部文本摘要，并对进入高信任通道的条目做约束检查（本库推理，非原文实测结论）。

### 6.4 单次运行状态与长期记忆分离

原文建议用 OpenRouter Agent SDK 的 `StateAccessor` 保存单次运行的 `ConversationState`（含完整消息历史），用于崩溃、部署或人工审批后恢复，但跨会话记忆仍配 Summary notes 而非重放保存消息（产品自述，未独立测试其 SDK 接口）。这一拆分对应通用 harness 原则：执行检查点追求精确可恢复，跨会话记忆追求小而有效的上下文工作集；两者混用会让 Full history 的 token 膨胀问题借“恢复”之名回流（与 [[Compaction]]、[[Agent-Harness]] 的状态外置思路一致）。
