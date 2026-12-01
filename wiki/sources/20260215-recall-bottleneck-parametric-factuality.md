---
type: source-summary
title: "Empty Shelves or Lost Keys? Recall Is the Bottleneck for Parametric Factuality"
canonical_url: "https://arxiv.org/abs/2602.14080"
raw_state: full
source_raw:
  - "[[20260215-recall-bottleneck-parametric-factuality]]"
created: 2026-08-13
updated: 2026-11-29
tags:
  - source-summary
  - llm-memory
  - factuality
  - recall
evidence_level: high
claim_type: mixed
---

# Empty Shelves or Lost Keys? Recall Is the Bottleneck for Parametric Factuality

> Raw 生命周期：本地 PDF 已降级为可恢复索引；精确引用时从 canonical URL 回到 arXiv 原文核验。

> 来源与证据定级：Calderon, Ben-David, Gekhman, Ofek & Yona（Google Research + Technion），ICML 2026 论文，arXiv:2602.14080v2。一手大规模实证：WikiProfile 基准（2,150 条自然维基事实 × 10 任务 × 8 采样 × 13 个 LLM × 2 thinking 条件，约 450 万响应）；会议收录状态沿用旧记录，未另核。取 `high` 因属一手大规模实证；但作者为 Google Research 且评测自家 Gemini 系列，存在利益相关，且单一研究未被独立复现，故 claim_type 标 `mixed`。

> 同一论文的官方博客版本见 [[20260812-google-recall-bottleneck-factuality]]，二者共享 [[Knowledge-Profiling]]、[[Reversal-Curse]] 等 entity，不重复建概念。

本轮回核 [arXiv v2](https://arxiv.org/html/2602.14080v2) §2–5、Appendix B、D。编码探测不启用 thinking，两题任一通过；知识探测四题全通过，阈值为正确比例>0.5；四多选题独立评估识别。原固定 PDF 字节未恢复，保留 index/hash；未复跑、未独立核会议收录及全部补充图。

## 编译摘要

### 1. 浓缩

- **核心结论1：在 WikiProfile 受测前沿 LLM 中，行为测得的 recall（取用）是主要瓶颈——"知识获取已近饱和，知识利用仍是瓶颈"。**
  - 关键证据：GPT-5 与 Gemini-3-Pro 编码 95–98% 的事实，但无 thinking 时仍无法直接 recall 26–34% 的事实，即使开 thinking 仍失败 11–12%；recall failure 占 GPT-5.2 错误的 70% 以上。Scaling 主要补 encoding：Gemma3 家族从 1B→27B 把 encoding failure 从 85% 降到 23%，recall failure 在剩余错误中的占比扩大（作者§5.1报告无 thinking 时最高40%、有 thinking 时33%；勿混同全部事实的错误率）。
- **核心结论2：recall 失败是系统性的，集中在长尾事实与反向问题——自然事实的生成与识别差异支持取用障碍解释，但不判定所有失败的真实存储状态。**
  - 关键证据：以Wikipedia页面浏览量顶/底20%为热度代理；Gemini-3-Pro encoding 99.5% vs 94.5%（差5pp），在通过编码探测的事实中 direct recall 84.6% vs 63.3%（差21.3pp）；小模型编码差距可能更大；12/13模型闭卷反向问题更难（Gemini-2.5-Flash例外），多选中9/13反向更易、4/13相近——"知道 A 是 B"却答不出"B 是什么"与 recall 不对称相容，但 recognition 提供选项线索，不能证伪双向编码缺失。
- **核心结论3：原生 thinking 的实验结果支持 recall 恢复机制，收益集中在 recall 最弱的场景。**
  - 关键证据：thinking-optimized 模型中，thinking 恢复 40–65% 的 encoded-but-not-directly-known 事实，non-encoded 事实仅恢复 5–15%；Gemini-3-Pro 对 rare facts 收益 20.1pp（vs popular 11.3pp），GPT-5 对 reverse 问题收益 19pp（vs direct 12pp），把 popularity gap 从 Δ=21.4 收窄到 12.5、directionality gap 从 9 收窄到 2。作者针对原生 thinking 模型用正确性稳定性反驳单纯 response diversity 解释，支持但不独立证明 recall facilitation；附录B显示 Gemma3 普通 CoT 反而削弱稳定性。

### 2. 质疑

- **关于"结论1"（recall 是瓶颈）的质疑**：encoding 用 encoding-via-memorization 操作化——在 pre-training-like 上下文中做 proposition completion，存在系统低估编码的可能（作者自认 Inference-without-Encoding profile 可能混入"已编码但被任务漏测"的情形）；`τ=0.5` 阈值为主观设定（附录 D.2 声明稳健但非独立验证）。
- **关于利益相关与评测器偏差**：作者为 Google Research，评测对象含自家 Gemini 系与竞品；自动裁判为 Gemini-2.5-Pro；4,160条六任务抽样与 GPT-5 一致98.2%，并非人类准确率。作者附录D.1采用任务对均不可判时排除，正文§4的缺失描述较简略；精确比例依评分规则及阈值。
- **关于基准外推**：WikiProfile 仅限 Wikipedia（百科式、较显著的事实），不覆盖企业专有知识、专业文档等长尾；以 single-hop 事实为主，multi-hop 推理场景的适用性未验证。
- **关于"thinking 是 recall 机制"**：排除 response diversity 的证据是"thinking 使正确率更一致"，但 multi-hop inference 对 single-hop 事实虽非必要，无法完全排除；thinking 有计算成本，何时该调用 thinking 是未解决的元认知问题（作者承认）。
- **关于数据可靠性的质疑**：成本高（完整 profiling 一个前沿模型约 `$500`），样本虽大但事实类型集中于可被维基百科验证的类型；地域/语言单一（英文维基）。

### 3. 对标

- **跨域关联1（人类记忆）**：tip-of-the-tongue（话到嘴边）与 feeling-of-knowing 现象——信息已存储但当下取不出，额外努力可桥接。论文明示此类比（原文事实）。
- **跨域关联2（组织知识系统）**：与 [[Latent-Knowledge-Demand]] 同构——"知识在场但访问摩擦高"；recall bottleneck 提示改善点不在扩容（scaling）而在"让已有知识可被取用"（post-training / 推理时方法）（综合判断）。
- **跨域关联3（评测镜像）**：与 [[Over-Inference]] 互为镜像——一项研究以提供的用户证据评估断言支持性，另一项以行为探测刻画参数事实可及性；二者均提示输出不能直接证明内部知识状态，但证据对象不同（综合判断）。
- **跨域关联4（RAG 时代）**：对"parametric knowledge 已次要、RAG 可补偿"的观点提出挑战——参数知识对流畅性、速度与跨上下文整合仍关键，recall 改善因此是实质目标（原文事实）。

### 关联概念

- [[Knowledge-Profiling]]
- [[Reversal-Curse]]
- [[Memory-Architecture]]
- [[Structured-Agent-Memory]]
- [[Verifiability]]
- [[LLM-as-a-Judge]]
- [[Over-Inference]]
- [[Latent-Knowledge-Demand]]
- [[Model-Introspection]]

## 原文恢复（2026-12-01）

历史 PDF（`20260215-recall-bottleneck-parametric-factuality.pdf`，Git `63e3eab47743353b90b4420faf7edb517573689b`）原字节 SHA-256 已核对一致：`b3543f6761395d0d65270c5e70f6534e0800b5ba58e9e250c4b91cd4dcb87fd9`。从全部 65 个物理页的 PDF 文本层生成同 stem Markdown，保留原提取文本和页定位；当前 Raw 正文 SHA-256 为 `647fa20cc7cca261a0c0d8ca80612375d92edc58d14054b48cf68e66d9a8b336`。图像内文字、仅图形表达的数据、公式与表格的空间布局不保证由文本层完整复现，核对视觉证据时仍使用该历史 PDF。此前索引说明是当时状态；本次不改变既有编译判断。
