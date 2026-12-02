---
type: source-summary
title: "开放权重模型如何改变 AI 版图"
created: 2026-06-22
updated: 2026-11-29
tags:
  - source-summary
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://blog.bytebytego.com/p/how-open-weight-models-changed-the"
---

# 开放权重模型如何改变 AI 版图

> ByteByteGo，[2026-06-16原文](https://blog.bytebytego.com/p/how-open-weight-models-changed-the)。第146轮完整回读本地Raw及官网相关段，回核四份模型技术报告。medium/mixed：二手技术综述与本库综合判断，不是模型间独立性能研究。

## 编译摘要

- Borrow-and-Build是作者对开放技术传播的观察。Kimi K2报告明确采用类似DeepSeek-V3的MoE/MLA架构，GLM-5报告采用DeepSeek Sparse Attention；这支持公开设计与方法的复用，不证明K2或GLM-5直接继承前代团队发布的模型权重。公开技术报告、训练代码、权重与数据是不同传播载体。
- MoE是所选大型开放权重旗舰的常见设计，而非所有开放模型的共同架构。Qwen3报告明确同时包含dense和MoE。原文把attention、专家稀疏度及训练策略作为差异化维度；不能推出架构创新空间已耗尽或训练数据是唯一差异。
- 稀疏专家选择发生在token级别而非按用户问题固定分派；专家不保证对应可解释学科。GQA减少KV头数量，MLA通过低秩潜在表示减少缓存，DSA稀疏选取相关token进行注意力计算；这些机制可组合，并非三个必然互斥的类别。

## 原始报告校准

| 模型（历史版本） | 总参数 / 激活参数 | 依据 |
|---|---|---|
| DeepSeek-V3 | 671B / 37B | [技术报告v2](https://arxiv.org/html/2412.19437v2) |
| Kimi K2 | 1.04T / 32.6B（正文约32B） | [技术报告v1](https://arxiv.org/html/2507.20534v1) §2.3 Table 2 |
| Qwen3-235B-A22B | 235B / 22B | [技术报告v1](https://arxiv.org/html/2505.09388v1) §2 |

DeepSeek-V3正式训练2.788M H800 GPU小时，按2美元/GPU小时估算5.576M美元（其中预训练2.664M GPU小时、5.328M美元），不含此前研究及消融等，不是完整研发成本或审计支出。K2报告MuonClip含QK-Clip，15.5T tokens预训练无loss spike为作者报告；K2共384 routed experts、每token 8 routed及1 shared，V3为256/8/1；Qwen3 MoE为128/8/0，且有六种dense规格。GLM-5[技术报告v1](https://arxiv.org/html/2602.15763v1) §2.1.1、§3.6明确在自身mid-training base上适配DSA，继续使用既有slime基础设施，非首次发明slime；Table 3同时有改善及下降的长上下文分数，不保证所有任务精度提升。

## 质疑与对标

激活参数是每token前馈计算量的重要代理，不直接决定真实吞吐或请求成本。总权重驻留/分片与量化、KV缓存、注意力计算、专家通信、内存带宽、batch、上下文长度、生成长度、利用率、硬件与服务SLO共同决定实际经济性。总参数也不是事实知识容量或法律/医疗能力的线性指标。不能由激活数相似推出K2与较小模型成本相同，或以参数规模替代任务评测。

[[Closed-Frontier-Models-vs-Open-Model-Economy]]、[[Enterprise-AI-Model-Sourcing]]、[[Agentic-Engineering]]、[[AI-Ready-Organization]]：开放权重不自动等于完整开源、许可无限制或可复现训练；逐版本核许可及依赖、用实际硬件和任务质量/成本/SLO进行验收，明确部署维护及迁移成本。

## 回核边界（2026-11-29）

本地Raw为完整文章文字摘录（未保留所有插图），核官网L29起及训练段L105–116；V3 §1 Table1 L190–196，K2摘要及§2.3 L124–148、270–284，Qwen3 §2 L58、90–102，GLM-5 §2.1.1 L199–210及§3.6 L388–406。未核Llama全部变体、每一项训练策略、许可证全文、当前模型版本或硬件实测，不作市场份额或全局架构趋势的量化判断。技术报告补证待正式晋升。
