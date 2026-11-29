---
type: entity
title: Recursive Language Model
aliases:
  - Recursive Language Model
  - RLM
  - Recursive Language Models
definition: "将输入外置到可操作环境，由模型生成代码检查、变换、分解输入及程序化调用子模型的推理时计算范式"
created: 2026-10-03
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - agent-harness
  - context-engineering
  - architecture
related_entities:
  - "[[Agent-Harness]]"
  - "[[Context-Engineering]]"
  - "[[Agent-Swarm]]"
  - "[[Agent-Verification]]"
source_raw:
  - "[[20261002-latentspace-rlm-alex-zhang]]"
---

# Recursive Language Model（RLM）

> [!definition] 定义
> Zhang、Kraska、Khattab提出的推理时计算范式：将输入prompt作为外部可操作状态，模型用代码检查、变换、分解输入，并可由代码调用子模型；结果也可保存在程序变量中。它不是新的Transformer网络结构，也不是普通工具调用循环的同义词。

## 核心机制

- 输入外置：原始长文本不必全部进入根模型上下文，REPL提供符号化句柄和按需读取。
- 程序化控制：模型生成代码执行筛选、循环、切分与聚合，子模型调用可由代码在循环中触发，不必逐次由根模型口述。
- 状态及输出：中间结果和最终输出可以在程序变量中构建，避免所有细节回填根模型。原始输入外置与工具输出截断、历史压缩是不同设计。
- 递归是接口性质；2026-01的v2实验最大递归深度为1，子调用是普通LM，而非无限层嵌套。并不要求所有子调用共享可写状态、持久Agent或消息总线。

## 关键数据点

回核[Recursive Language Models v2](https://arxiv.org/html/2512.24601v2)（2026-01-28），§1–2、Table 1、§3.2、§6关键段。Table 1中GPT-5根模型（子调用GPT-5-mini）在BrowseComp+ 1K（输入6–11M tokens）得91.3、平均成本0.99美元，summary agent为70.5/0.57美元，RLM无子调用为88.0/0.44美元；CodeQA得62.0，普通GPT-5基线24.0（超窗口样本处理口径须留意）。Qwen3-Coder-480B-A35B的CodeQA有子调用56、无子调用66；说明子调用收益并非单调。该表是指定模型、任务与当时价格下的作者报告；各任务评分定义不同，不宜直接合并为准确率，也不等于所有工作负载性价比更高。

## 组合泛化与工程应用

将全局问题分解为可求解的局部任务是设计目标；能否分解、局部输入是否充分、是否能正确聚合，需要独立检验。对于简单查找、固定映射、确定性计算，直接检索或代码执行可能更经济。多模型搜索可以嵌入RLM但不构成必要条件。系统层负责外部访问授权、隔离、超时、递归/调用预算、状态一致性及结果验收；不能将外部数据或生成代码视为自动可信。未来可训练模型更善于利用这种接口，不等于已证明能把所有运行时行为内化到forward pass。

## 前提与局限性

本轮已核上述原始论文核心段及表格；未复算全部评测、重跑代码或穷尽附录。原论文讨论更难真实任务、异步调用及更深递归作为未来工作。旧库访谈[[20261002-latentspace-rlm-alex-zhang]]的8–30倍长度迁移、PrimeAgent/IPython及locally in-distribution来自既有摘要；本轮canonical transcript入口访问失败，原Raw已索引化，未把旧摘要当作已核原文，保留待核状态，不把这些数字纳入当前已核实验。medium/mixed；新增论文待正式晋升。由于关联访谈尚未完整回核，本Entity本轮暂不计首次核销。

## 关联概念

- [[Agent-Harness]]、[[Context-Engineering]] — 外置状态及可执行控制表示
- [[Agent-Swarm]] — 并行搜索是可选组成，不等同RLM
- [[Agent-Verification]] — 独立验收与停止条件
