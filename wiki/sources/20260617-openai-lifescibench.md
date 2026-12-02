---
type: source-summary
title: "OpenAI LifeSciBench: 750 任务生命科学 Benchmark"
created: 2026-06-18
updated: 2026-11-29
tags:
  - source-summary
  - benchmark
  - evaluation
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://openai.com/index/introducing-life-sci-bench/"
---

# OpenAI LifeSciBench: 750 任务生命科学 Benchmark

> 回核本地完整官方博客 Raw 及 [OpenAI 2026-06-17 发布页](https://openai.com/index/introducing-life-sci-bench/) 的 Dataset construction、Validating LifeSciBench、Results、Limitations。未重跑任务或审查全部题目/评分器。

## 编译摘要

### 1. 浓缩

- LifeSciBench 评估贴近产业生命科学工作的一组独立任务：750题、7类工作流、7个生物领域、19,020 rubric criteria；173位具博士训练及行业经验的科学家参与编写。79%题目要求多步推理或决策，平均4步；1,062个附件，53%任务需要解释或综合至少一个 artifact。
- 任务接受前以可验证答案或专家共识为依据，要求相关领域评审至少90%认同；另有453名未参与编题的专家评阅任务，四类质量指标总体认可率96.5%–98.3%。这些是任务质量认可率，不是模型正确率、评审者两两一致性、评分器准确率或独立重复模型评测。
- 通过阈值为单题 rubric 得分70%；pass rate 和平均 rubric score 为不同指标。作者报告 GPT-Rosalind overall pass rate 36.1%，GPT-5.5 25.7%；科学交流71.1%（仅9题）、转化57.7%、设计优化预测30.7%、分析30.3%。在指定模型和评测设置下，文本题45.1%与含 artifacts 或 URL 题28.1%有差异；数值题14.8%、序列/结构输出24.0%。不能由题型间比较认定 artifact 是因果瓶颈。
- GPT-Rosalind 有109题通过率低于20%但至少获得50% rubric reward；局部有用与达到完整验收条件不同。撤回旧版未由所存博客定位的22.8%无模型通过及34.8%最佳通过率低于20%，待对应论文表格核验后再使用。

### 2. 质疑

- 作者构建并评估自家模型；独立任务评阅增加构建阶段的可信度，不意味着运行评分独立或排除污染、评分偏差。未核验全量 rubric、评分器及重复实验，证据级别 medium。
- 不同题型难度、输出判分严格程度、工具可达性及附件处理均可能影响结果；需要控制变量的比较才能识别机制。交流类仅9题，不能据此对科学工作整体排序。
- 任务为封闭短程工作，不直接衡量真实研发周期、实验成功率、研究方向选择、发现价值或经济收益。不得将70% rubric 阈值等同于临床、实验或生产放行标准。

### 3. 对标

- [[Evaluation-Set]]：领域专家定义验收是构建有效任务的一种方法，非必然优于所有自动生成方法。
- [[Research-Taste]]、[[Scientific-Discovery-AI]]：任务级能力与研究方向、持续实验及长期结果分开衡量。
- [[Dominator-Analysis]]：部分分数和实际成功分离，值得检验关键决策与验收依赖；此评测本身并未验证 dominator 方法。

### 关联概念

- [[Evaluation-Set]]
- [[Research-Taste]]
- [[Scientific-Discovery-AI]]
- [[Dominator-Analysis]]
