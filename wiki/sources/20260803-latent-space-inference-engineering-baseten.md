---
type: source-summary
title: "Inference Engineering (Latent Space / Baseten)"
canonical_url: "https://www.latent.space/p/inference-eng"
raw_state: full
source_raw:
  - "[[20260803-latent-space-inference-engineering-baseten]]"
source_locator: "Latent Space Inference Engineering（2026-08-03）：00:00:00 / 00:03:18 / 00:28:22 / 00:32:15 分别定位 200K-token KV-cache routing、speculative decoding、quantization 与推理加速；另涵盖 production-ready serving。"
created: 2026-08-13
updated: 2026-11-29
tags:
  - source-summary
  - inference-engineering
  - ai-infra
evidence_level: medium
claim_type: mixed
---

# Inference Engineering（推理工程）—— Latent Space 对话 Baseten

> Philip Kiely、Ali Taha，Latent Space 2026-08-03。2026-11-29回核[canonical transcript](https://latent.space/p/inference-eng/)核心技术段与公司技术文章、现版vLLM文档及原始投机解码论文相关部分。历史索引、hash与定位保留；未恢复旧全文或重听101分钟音频。

## 编译摘要

### 1. 浓缩与一手补证

- 融资口径：节目标题及导语误称13B Series F；[Baseten官方公告](https://www.baseten.co/blog/announcing-our-series-f/)原发2026-06-22、更新11-02，融资1.5B美元、估值13B美元。估值及书籍传播不证明技术优势或行业品类成熟度。
- 00:01:26–00:07:29：200K-token请求是主持人假设，cache-aware routing复用相同前缀的中间状态，未命中部分仍需计算；专用部署可能改善流量可预测性及定制能力，不保证成本更低。投机解码以草稿候选及目标模型校验加速，不是验证业务事实。格式约束不证明参数语义、权限及副作用正确。
- [vLLM APC文档](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/)（2026-11-26页面）明确复用前缀已缓存的完整blocks，前缀token变化使后续块重新计算；仅减少prefill，不直接加快新token的decode。缓存命中率按token而非请求数，需同时测队列、显存、租户隔离和cache miss。现版[PD分离文档](https://docs.vllm.ai/en/latest/features/disagg_prefill/)标experimental，重点为分别调节TTFT/ITL和尾部ITL，并明确不提高吞吐；不可将该实现说明外推为所有系统的性能定律。
- [Leviathan等ICML 2023](https://arxiv.org/html/2211.17192v2)摘要及Appendix A Table4：经典精确投机采样在正确采样/校正条件下保持目标分布；T5-XXL翻译与摘要实验不同草稿/温度配置实际walltime加速约1.4–3.4×。并非所有speculator或近似接受方式都严格保持分布，也不保证逐次输出相同、总算力下降或任务正确。收益取决于接受率、草稿开销、批量及硬件。
- 00:11:26–00:32:15：新模型生产支持涉及runtime、格式、量化、草稿及异常诊断；GLM-5.2层选择/误差抵消与约20%吞吐为嘉宾对另一量化版本的比较，自报且无完整对照/证明，不能推出更多量化一般更好。重复输出及跨集群差异可能有采样、精度、并行和实现原因，不因同权重就保证逐字一致。
- 补核[Baseten 06-22 GLM-5.2部署文章](https://www.baseten.co/blog/how-we-built-the-worlds-fastest-api-for-glm-52/)：Blackwell、自定义engine/DSA、FP8转NVFP4、Dynamo KV路由及PD分离、MTP组合。报告Artificial Analysis当日>280 TPS，TTFAT平均7.9s中7.1s为reasoning、0.8s为TTFT；非全部流量或当前速度。厂商称BFCL跨次分数在误差范围内，未给完整统计或正式等效检验；PD匹配部署比较报告2× TPS，未披露充分硬件、流量及总吞吐/成本口径，不与vLLM文档的吞吐表述混同，也不能把各项收益直接相乘。
- 00:16:11–00:18:56视觉嫁接。核[Baseten技术文章](https://www.baseten.co/blog/glm-52-with-vision/)原发07-22、更新11-01：冻结Kimi K2.6视觉编码器及GLM语言主体，仅训练50M参数双层MLP projector，66k公开图像问答SFT两轮再RL；报告MMMU-Pro 55%（非旧编译MMLU Pro 56%；访谈约56%的说法与技术文章有差异）。未公布完整文本回归/对照及不确定性，冻结权重不能单独证明服务行为完全不变；数据覆盖、许可证、runtime兼容、视觉幻觉与性能需实测。
- 00:37:19以后同硬件2–4×及更大目标为访谈估计，涉及量化、投机、PD分离、并行及kernel组合。硬件、软件版本和workload共同决定收益；长视频、mega kernel、硬件趋势及KV compaction持续学习为研究讨论，不是已解决持续学习或固定架构最优的证据。

### 2. 质疑

- 生产服务比较需固定任务及质量门槛、模型/精度、硬件、并发、长度分布、冷热缓存及采样策略；分别测TTFT、首可见答案、ITL、每用户生成速率、总有效吞吐、失败、P95/P99及全部成本。跨时段榜单、宣传倍率与实际账单不同。
- 格式约束、精确投机采样、业务验收、模型能力及权重学习分属不同合同。撤回无限生成/廉价验证类比、量化误差必抵消及KV cache持久化自动解决持续学习的推论。
- 本轮核原访谈重点段、公司当前版本文章及相关技术文档/论文；未运行endpoint、复现性能、核全部实验原始记录、完整访谈后半或验证原始索引hash。维持medium/mixed，新增来源仅补证。

### 3. 对标

- [[Inference-Engineering]]、[[Token-Supply-Chain]]：模型服务、路由、任务成本及质量分层。
- [[Generation-Verification-Asymmetry]]、[[Agent-Verification]]：数学采样校验不同于任务真值。
- [[Self-Hosted-Models]]、[[AI-Deployment-Invisible-Costs]]：部署自主权与运维、利用率和全成本取舍。
- [[Continual-Learning]]、[[Model-Distillation]]：中间状态复用、训练与能力迁移分开。

### 关联概念

- [[Inference-Engineering]]
- [[Token-Supply-Chain]]
- [[Generation-Verification-Asymmetry]]
- [[Self-Hosted-Models]]
- [[AI-Deployment-Invisible-Costs]]
- [[Continual-Learning]]
- [[Agent-Verification]]

## 原文恢复（2026-12-01）

由历史 Git 提交 `0d81f5906a12ebb42b53cdb44e5b3eae8b7c098c^` 恢复既有 Raw；正文 SHA-256 与原 Registry 一致（`9a6e1845aca2270f5f89a8b61a38da5c3d4ea4efe58919790e96805eadf739f2`）。历史未恢复说明保留为当时状态；本次不改变编译判断。此前 Source Summary 的哈希字段存在漏字符（`9a6e1845aca2270f5f89a8b61a38da5c3d4ea4efe58990e96805eadf739f2`），已依据实际正文和 Registry 校正溯源。
