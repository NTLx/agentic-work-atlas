---
type: entity
title: Knowledge-Profiling
aliases:
  - 知识画像
  - Knowledge Profiling
  - 知识剖析
  - 五剖面
definition: "以事实（而非问题）为分析单位的 LLM 事实性诊断框架——把每条事实按行为探测得到的编码与可取用程度分为五种剖面（encoding failure / recall failure / direct recall / recall with thinking / inference without encoding），分离'没学到'与'学到了取不出'两类错误"
created: 2026-08-13
updated: 2026-11-29
evidence_level: high
claim_type: mixed
tags:
  - llm-memory
  - factuality
  - evaluation
related_entities:
  - "[[Reversal-Curse]]"
  - "[[Memory-Architecture]]"
  - "[[Structured-Agent-Memory]]"
  - "[[Verifiability]]"
  - "[[LLM-as-a-Judge]]"
  - "[[Over-Inference]]"
source_raw:
  - "[[20260215-recall-bottleneck-parametric-factuality]]"
  - "[[20260812-google-recall-bottleneck-factuality]]"
---

# Knowledge Profiling（知识画像）

> [!definition] 定义
> **Knowledge Profiling（知识画像）** 是 Calderon et al.（ICML 2026）提出的行为学事实性诊断框架：把分析单位从事后逐题准确率移到"每条事实处于什么知识状态"，按 encoding（是否通过行为性编码探测）与可及性（能否取用、是否需要 thinking）把事实分入五种剖面，从而区分"空书架"（没学到）与"丢钥匙"（学到了取不出）两类失败。

## 五种知识剖面

| 剖面 | 条件 | 干预指向 |
|------|------|---------|
| Encoding Failure（空书架） | 编码探测未通过，两个 thinking 条件均未通过知识探测 | pre-training（scaling / 数据覆盖） |
| Recall Failure（丢钥匙） | 通过编码探测，但启用 thinking 后仍未通过知识探测 | post-training / 推理时方法 |
| Direct Recall | 通过编码探测且无 thinking 时通过知识探测 | 理想状态 |
| Recall with Thinking | 通过编码探测，仅 thinking 条件通过知识探测 | 支持恢复机制解释，不证明内部因果 |
| Inference without Encoding | 未通过编码探测，仅 thinking 条件通过知识探测 | 可能是推断、猜测或编码探测漏检 |

操作化三概念：**encoding**：无 thinking 时两种 priming 任务中至少一题正确比例 >0.5；**knowledge**：四种闭卷直接/反向及两种措辞的题目均 >0.5（按论文缺失评分规则）；**recall**：通过 encoding 且通过 knowledge。另四题为多选 recognition，不用于 knowledge 判定。每题八次采样；非 thinking 条件下未测出编码却通过知识探测的罕见类别（不足0.5%）被排除。这里的编码/知识是行为定义，不是读取权重或训练数据证明。

## 核心发现：取用是瓶颈

- WikiProfile 中受测前沿模型（Gemini-3-Pro / GPT-5）行为测得编码 95–98% 的事实，却仍无法直接取用 26–34%；scaling 主要补 encoding，recall 失败随规模占比反升。
- 在该数据集和部分前沿模型中，较低 Wikipedia 页面热度和反向开放问答表现出更明显的取用差距；不能据此分类每个失败或外推所有长尾事实。
- thinking 恢复 40–65% 的已编码未直取事实，仅 5–15% 的未编码事实 → **原生 thinking 的结果支持取用促进解释**，但未排除推断。Gemma3 的 CoT prompting 提高至少一次正确的可用性却削弱稳定性，GPT-4.1 收益较温和；不能将原生 thinking 的结果推广到普通 CoT。

## 关键数据点

- 基准：WikiProfile 2,150 条维基自然事实 × 10 任务；13 个模型 × 2 thinking 条件 × 8 采样，约 450 万响应
- 前沿模型编码 95–98% 事实，仍直接取用失败 26–34%；thinking 后仍失败 11–12%
- 原生 thinking 模型恢复40–65%通过编码但未直取的事实；未通过编码探测的相应组为5–15%（Fig.8）

## 前提与局限性

- encoding-via-memorization 可能漏测或受上下文线索/猜测影响；`τ=0.5` 是设计阈值，论文附录D.2报告其他阈值下主要趋势稳健，不证明真实存储状态。4,160条抽样双裁判一致98.2%并非人类真值准确率。
- 基准限 Wikipedia 类显著事实，不覆盖企业长尾专有知识。
- 作者为 Google Research 且评测自家 Gemini 系，存在利益相关；论文及同团队博客属于一个实证证据簇。原始论文 v2 §2–5、Appendix B/D 回核：https://arxiv.org/html/2602.14080v2；未复跑。

## 关联概念

- [[Reversal-Curse]] — 被再框架为 recall 问题的相邻现象
- [[Memory-Architecture]] — 记忆系统工程层；知识画像提供事实层的诊断语言
- [[Structured-Agent-Memory]] — "知识存储 ≠ 可检索"的工程对应
- [[Verifiability]] — 识别（多选）强于生成（recall）的评测方式敏感性
- [[LLM-as-a-Judge]] — 该框架使用 prompted LLM autorater 做自动打分
- [[Over-Inference]] — 镜像现象："有却说不出来" vs "没有却说得出"