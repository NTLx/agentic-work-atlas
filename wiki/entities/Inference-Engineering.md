---
type: entity
title: Inference-Engineering
aliases:
  - Inference Engineering
  - 推理工程
definition: "在明确模型、硬件、工作负载与质量约束下，设计、优化及运营模型推理服务，使真实任务延迟、可靠性、容量与全成本满足合同。"
created: 2026-08-13
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - ai-infra
related_entities:
  - "[[Token-Supply-Chain]]"
  - "[[Generation-Verification-Asymmetry]]"
  - "[[Self-Hosted-Models]]"
  - "[[Model-Distillation]]"
  - "[[AI-Deployment-Invisible-Costs]]"
source_raw:
  - "[[20260803-latent-space-inference-engineering-baseten]]"
---

# Inference-Engineering（推理工程）

> [!definition] 定义
> 在明确模型、硬件、工作负载与质量约束下，设计、优化及运营模型推理服务，使真实任务延迟、可靠性、容量与全成本满足合同。市场品类及学科独立性为产业判断。

## 关键数据点

| 机制 | 实际作用及必要验证 |
|---|---|
| KV prefix caching与路由 | 重用兼容的已缓存前缀状态，未命中部分仍prefill；测token命中、冷启动、排队、显存、版本与租户边界 |
| Prefill/decode分离 | 分开调度输入计算与生成，调节TTFT/ITL及尾延迟；需测KV搬运、两侧负载、故障及总有效吞吐 |
| Speculative decoding | 草稿或MTP预测多个token、目标模型验证及正确校正；测接受率、额外算力、批量、实际速度和分布保真 |
| 量化 | 权重/激活/KV的表示及运算精度选择各有代价；测精度、任务回归、内存、kernel支持及延迟 |
| 结构化输出 | 约束语法或格式，不保证事实、工具语义及权限；独立校验参数、执行和真实终态 |
| 并行与调度 | tensor/expert/pipeline并行、batching、并发与负载均衡；比较显存、互联开销、尾延迟、容量和资源成本 |

- [[20260803-latent-space-inference-engineering-baseten]] 第88轮回核访谈、[官方部署文章](https://www.baseten.co/blog/how-we-built-the-worlds-fastest-api-for-glm-52/)及[视觉嫁接文章](https://www.baseten.co/blog/glm-52-with-vision/)。06-22 GLM-5.2组合优化报告>280 TPS，平均TTFAT 7.9s（reasoning 7.1s、TTFT 0.8s）；PD对照报告2× TPS而未给充分总吞吐/成本口径；BFCL FP8/NVFP4在误差范围非正式等效检验。20%量化吞吐及误差抵消为嘉宾局部比较，不能推广。融资1.5B美元、估值13B美元，纠正旧混淆。
- [vLLM APC](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) 2026-11-26文档：同token前缀完整缓存块复用，仅减少prefill；[PD分离](https://docs.vllm.ai/en/latest/features/disagg_prefill/) experimental强调尾ITL并称不提高吞吐。具体实现与厂商TPS不同，不能简单宣布矛盾或必然性能收益。
- [经典投机解码论文](https://arxiv.org/html/2211.17192v2) ICML 2023：正确采样及校正条件下保持目标分布，Table4 T5-XXL翻译/摘要不同配置实测walltime加速1.4–3.4×。并非所有方法同等保证，不等于业务事实校验或总计算下降。
- Baseten视觉适配器技术文章50M projector、66k图像问答、冻结Kimi K2.6视觉编码器及GLM主体、SFT与RL，报告MMMU-Pro 55%；旧编译MMLU Pro及几百万参数有误。冻结权重不是完整文本服务回归证明；未核完整评测、许可或部署。
- [[20260730-jeff-dean-1-rule-building-ai]] 第87轮核历史TPU原研究摘要及访谈：数据搬运/批量/硬件专用化需按任务测量；历史能效不是当前LLM性能。[[20260728-openrouter-evaluate-llm-provider-performance]] 第81轮核路由、延迟、吞吐及成本口径，不能从高TPS直接推出任务低成本。

## 前提与局限性

- 先固定模型版本、上下文/输出长度分布、量化、采样、并发、硬件及实际质量门槛，分冷/热请求。测端到端延迟（包括排队、prefill、reasoning、decode、工具及网络）、TTFT、TTFAT、ITL、每请求生成速率、总goodput、失败及恢复。总成本包括空闲、峰值容量、数据搬运、运维、失败与回退，按验收任务计。
- 优化可能交互或退化，先测最小配置再逐项对照；不同任务应有不同SLO，不能把局部TPS、cache token命中或权重压缩率当收益。安全、租户隔离、API兼容、许可证、版本及回滚是生产约束。
- KV持久化属状态复用或压缩，不自动增加参数知识。训练speculator、适配器与部署优化可联动，但不同机制和验收边界应分开。
- 本轮未运行模型、核全部厂商轨迹、复现benchmark或实际收费；维持medium，未提供当前版本配置教程或普遍最优架构。

## 关联概念

- [[Token-Supply-Chain]]、[[Self-Hosted-Models]]、[[AI-Deployment-Invisible-Costs]]
- [[Generation-Verification-Asymmetry]]、[[Agent-Verification]]
- [[Model-Distillation]]、[[Continual-Learning]]、[[Context-Engineering]]
