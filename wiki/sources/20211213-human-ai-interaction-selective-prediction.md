---
type: source-summary
title: "Role of Human-AI Interaction in Selective Prediction"
source_raw:
  - "[[20211213-human-ai-interaction-selective-prediction]]"
canonical_url: "https://arxiv.org/abs/2112.06751"
raw_state: full
source_locator:
  - "fixed-receiver human experiment"
  - "factorial manipulation: show deferral status / show AI prediction"
  - "human judgement accuracy changes with handoff message"
created: 2026-09-19
updated: 2026-11-28
tags:
  - source-summary
  - governance
  - verification
evidence_level: high
claim_type: mixed
---

# Role of Human-AI Interaction in Selective Prediction

> Bondi等，AAAI 2022；预印本2021-12-13，v2 2022-05-16。high证据对应局部受控实验，非生产Agent外推。

## 编译摘要

基于Serengeti相机陷阱动物/空图分类，以模型分数区间选择交由人判断的样本。历史平衡数据个体人准确率96.1%、模型97.2%、理想选择oracle99.4%；作者选1% deferral budget。不是人机实验实际端到端准确率。实验198名Prolific参与者，每人80幅已defer图（各条件20），平衡TP/FP/TN/FN，因此该子集模型准确率50%；随机分配图像条件，不向人披露所有图已defer。2×2×2被试内ANOVA：是否显示转交、是否显示模型预测、模型是否正确。

| 实验结果 | 口径 |
|---|---|
| DO仅转交状态61.9% vs NM无信息58.4% | p<.001；全部实验图 |
| 显示/不显示转交状态60.4%/57.4% | p<.001 |
| 显示/不显示预测57.8%/60.2% | p=.003 |
| 模型错误图PO仅预测41.9% vs 其他条件均值50.6% | p<.001；条件子集 |
| PO相对NM，模型错误图-8.7pp、正确图+5.1pp | 不对称影响 |
| conformity均值0.08 | 图像层面呈现预测后与模型一致比例的增量，非逐人观察到8%改变 |
| 低/高自信conformity .116/.045 | p=.014，非自信的随机干预 |

作者另观察两位领域专家，结果细节不同；不能断言所有任务隐藏预测最佳。人和模型可能在相同困难样本出错，离线人/模型准确率不能直接确定实际协作质量。

## 回核与局限（2026-11-28）

本地Raw L1–41为定位摘要，核[论文v2 HTML](https://arxiv.org/html/2112.06751v2) Deferral Mechanism、Experiment Design、Results及Discussion。未下载聚合数据或复算ANOVA、未分析PDF。分类与固定接收者，不测多步工作流、接收者选择、队列负荷、实际授权及长期学习。对EX-003只作为消息呈现的局部因果证据。**本库综合**：高影响转交可比较独立先判、告知原因、展示原证据、再呈现模型建议的不同顺序，并核实际成功、时间和错误；不隐藏必须提供的事实，不一律剥夺建议。

## 关联概念

- [[Escalation-Based-Human-Oversight]]、[[Human-Governor-Agent-Operator]]
- [[Human-Signal]]、[[Decision-Quality]]
