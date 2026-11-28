---
type: entity
title: Minimal Pair Evaluation
aliases:
  - Minimal Pair Evaluation
  - 最小对比对评估
  - Minimal-Pair Study
definition: "保持任务与运行配置尽可能一致，构造仅在待研究处理或少数相关因素上变化的配对样本，以减弱混淆并估计限定处理效应。"
created: 2026-07-08
updated: 2026-11-28
tags:
  - evaluation-methodology
  - agentic-engineering
  - benchmark
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Code-Cleanliness-Agent-Footprint]]"
  - "[[Agent-Harness]]"
  - "[[Agentic-Workflow-Token-Efficiency]]"
source_raw:
  - "[[202605-code-cleanliness-coding-agents-minimal-pair.pdf]]"
---

# Minimal-Pair-Evaluation（最小对比对评估）

> [!definition] 定义
> 保持任务与运行配置尽可能一致，构造仅在待研究处理或少数相关因素上变化的配对样本，以减弱混淆并估计限定处理效应。匹配不自动保证完全等价或单因素因果识别。

## 关键数据点

- [Trivedi、Schmitt 2026-05-19](https://arxiv.org/html/2605.20049v1) §2–3：6对仓库，3个私有Slopify（降级）、3个公开Vibeclean（清理）；Table 1报告SonarQube告警与认知复杂度密度。既有测试与外部行为检查用于约束变换，不能证明全状态行为等价；处理同时改变多个结构/风格属性。
- 同一任务给两侧相同外部行为描述，不指定文件与函数；隐藏测试通过公共接口评分。参考实现须在两侧通过，未修改基线须不通过，失败两轮后人工改写或舍弃；作者选择任务与人工审核有选择偏差。
- 33任务（6 calibration、14 multi-module、13 cognitive-hotspot），两侧各10次，660次试验；同对sandbox除挂载源码树外相同，固定Sonnet 4.6 + Claude Code，Agent未被告知侧别（不意味着代码差异不可推断）。10项指标含1个隐藏测试比例与9个操作足迹指标。
- §3过滤偏离各任务/侧中位数50%以上的运行（报告9.7%），Table 2–3按任务均值之和聚合；需保留过滤前数据与敏感性分析才能判断尾部和失败成本。§5明确引用早期标识符、注释、静态告警等minimal-pair研究，非Sonar首次发明通用配对方法。

## 前提与局限性

- 事先定义处理变量、单位、共同任务合同、可比环境、重复次数、主要指标与排除规则；对随机性较强的Agent报告任务内和任务间分布、配对差异、原始及过滤结果，必要时报告区间。
- 若同时改变架构、依赖、测试、文档和命名，只能估计组合处理差异；不能靠命名为minimal pair宣称已隔离单因素。原论文未检查全部既有回归与产物整洁度。
- 保持独立验收，区分通过测试比例、完整任务成功、操作足迹及实际成本。避免将任务作者或评估工具与被测方案共源的偏差忽略。
- 原论文为厂商研究，单配置、短任务；未下载实验数据、恢复旧PDF或重新运行。跨语言、架构、文档、测试密度等迁移是待验证设计，不是已证实结论。

## 关联概念

- [[Code-Cleanliness-Agent-Footprint]] — 本研究的结果及指标口径。
- [[Agentic-Workflow-Token-Efficiency]]、[[Agent-Harness]]、[[Agent-Verification]] — 实际工作流对照验收。
