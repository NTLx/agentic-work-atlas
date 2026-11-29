---
type: entity
title: Software 2.0
aliases:
  - Software 2.0
definition: "Karpathy于2017年提出的学习型软件范式：用数据、目标和网络架构限定搜索空间，通过训练获得模型权重表示的程序"
created: 2026-04-13
updated: 2026-11-29
tags:
  - AI-Agent
  - neural-networks
  - programming-paradigm
  - deep-learning
related_entities:
  - '[[Andrej-Karpathy]]'
  - '[[Vibe-Coding]]'
  - '[[Agentic-Engineering]]'
  - '[[Coding-Agents]]'
  - '[[AI-Capability-Gap]]'
  - '[[AI-Psychosis]]'
  - '[[Software-3.0]]'
  - '[[Conceptual-Model]]'
source_raw:
  - '[[Andrej Karpathy: From Vibe Coding to Agentic Engineering]]'
  - '[[20260413-llm-wiki]]'
  - '[[20260409-ai-capability-gap-ai-psychosis]]'
  - '[[What Is Code?]]'
evidence_level: medium
claim_type: mixed
---

# Software 2.0

> [!definition] 定义
> Andrej Karpathy在2017年提出的学习型软件范式：用目标行为、数据及神经网络架构限定程序搜索空间，通过训练优化获得权重表示的程序。不是用LLM直接生成传统源代码，也不是提示词编程的同义词。

## 三种范式的区别

| 范式 | 行为表达方式 | 主要工程工作 |
|---|---|---|
| Software 1.0 | 显式源代码与规则 | 设计、实现、测试、运行与维护 |
| Software 2.0 | 通过优化得到的模型权重 | 数据、目标、架构、训练、评测与部署 |
| [[Software-3.0]] | 通过提示与上下文配置既有LLM的行为 | 任务规格、上下文、工具、运行约束及验收 |

Karpathy将训练类比编译；原文明确数据集**和神经网络架构**共同构成类比中的源码，最终网络对应编译产物。优化目标与真正期望行为可能有差距，训练不保证满足全部规格。模型的推理、输出文本以及由输出生成的传统软件是不同对象。固定权重的推理可以确定，普通代码也可以随机、并发或依赖外部状态；不能按概率性/确定性简单二分。

## 关键数据点

- [Software 2.0原文](https://karpathy.medium.com/software-2-0-a64152b37c35)（2017-11，L53–65、74–117）：训练目标、网络架构、反向传播及SGD搜索；视觉、语音、游戏、数据库索引等是作者举例。其讨论固定形状网络前向计算的时间及内存、易于硬件实现等优势，同时明确动态计算图例外、不透明、静默失败、数据偏差及对抗样本问题。90%与99%准确率取舍为说明性例子；不适用于所有模型、可变长度自回归推理、Agent工具循环或动态资源调度。未核例举的各研究。
- [YC AI Startup School演讲](https://www.youtube.com/watch?v=LCEmiRjPEtQ)（2025-06-17演讲、06-19发布）[第三方转录](https://ulisten.ai/channels/y-combinator/andrej-karpathy-software-is-changing-again_LCEmiRjPEtQ/transcript) L43–59、136–155：三种编程方式并存，按具体功能选择；Tesla部分跨摄像头及跨时间融合迁入网络、删除C++为个人经验，非整个控制栈迁移的证明。作者提倡渐进自主与人工验证，而非一律完全自动。
- [[Andrej Karpathy: From Vibe Coding to Agentic Engineering]]及[作者发布的整理稿](https://karpathy.bearblog.dev/sequoia-ascent-2026/)（2026-04-30，作者明确为LLM辅助整理并阅读）：Software 3.0使用提示、上下文、工具等，Agentic Engineering仍需专业质量纪律。MenuGen从传统应用到直接模型输出是设计情景，非业务功能全部替代。[[What Is Code?]]关于代码是共享领域概念模型的观点归Unmesh Joshi，不是2017年定义的延伸定理。

## 前提与局限性

2026-11-29核2017原文、YC活动视频索引及转录、Sequoia作者整理稿，复读既核四项Source Summary。原始定义可由作者文献确认，工程收益与未来外推仍属条件性，medium/mixed。未重新听演讲音频、复核所有历史Raw或复现训练、评价和部署；不把固定资源/速度、模型全面替代代码或程序员不再需要编程作为普遍事实。任务选择取决于规格可表达性、数据、风险、模型性能、资源与维护成本。新增原始文献待正式晋升。

## 关联概念

- [[Andrej-Karpathy]]、[[Software-3.0]]、[[Vibe-Coding]]
- [[Agentic-Engineering]]、[[Coding-Agents]]、[[Conceptual-Model]]
- [[Latent-Space-vs-Deterministic]]、[[Verifiability]]
