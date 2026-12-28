---
type: entity
title: AI-Perception-Survey
aliases:
  - AI 感知调查
definition: "直接询问用户对 AI 能力、工作影响和未来期望的调查方法"
created: 2026-06-30
updated: 2026-12-28
evidence_level: high
claim_type: extracted
tags:
  - ai-labor
related_entities:
  - "[[Labor-Market-Impact]]"
  - "[[AI-Autonomy]]"
source_raw:
  - "[[20260626-anthropic-economic-index-june-2026-report]]"
  - "[[20261202-anthropic-wellbeing-ai-use]]"
---

# AI-Perception-Survey

> [!warning] 证据身份与边界
> 本页提取的是 Anthropic Economic Index 约 9,700 名 Claude 用户的调查结果与方法，不是对全体 AI 用户或劳动力市场的代表性测量；主观预期与遥测暴露度的差异也不构成因果证据。

## 定义

直接询问用户对 AI 能力、工作影响和未来期望的调查方法。Anthropic Economic Index Survey于2026年4月启动，将回复与5月中旬至6月初的使用数据关联；最终匹配样本约9,700人。2026-11-28复核[原报告 Perceptions](https://www.anthropic.com/research/economic-index-june-2026-report) Figure 3.1–3.9及相关脚注；未复算底层调查。

## 关键数据点

- **该调查中的预期**：近六成受访者选择未来12个月较高的任务可执行比例档，超过三分之一预期AI能独立完成多数或几乎全部工作任务；是预期，不是能力预测已实现。
- **主观报告与观察值**：自报exposure（AI当前可独立完成个人任务的分档估计）与按职业映射的observed exposure（实际看到Claude执行的职业任务份额）不同；自报系统性较高，不能直接定为夸大能力。分档中点、职业内任务差异及样本选择均影响比较。
- **相关观察**：自动化会话占比高与预期更乐观相关；68%自报学到更多、57%感到技能价值提高，前者随自动化占比大致不变。均非实际工资、就业或能力结果，不能排除技能退化（Figure 3.7）。早期职业者更担忧失业。
- **样本差异**：匹配样本中女性仅12%；控制职业后女性较男性Claude Code及自动化会话占比分别低6.3和7.3个百分点。是该样本条件相关性（Figure 3.8），不是性别因果效应或能力差异。
- **未来希望**：受访者希望 AI 增强工作、自动化苦差事并共享经济收益。

## 调查方法

- 链接调查回复与使用数据（隐私保护）。
- 每人随机抽样最多20个会话。
- 排除少于5个会话的受访者。

## Anthropic Wellbeing 研究：从 AI 态度扩展到使用主动性与生活指标（2026-12）

[[20261202-anthropic-wellbeing-ai-use]] 将用户调查与 AI 辅助访谈、个人 Claude.ai / Claude Code 使用数据结合，测量生活满意度、能力感、自我认知、关系和 AI 使用主动性。主动性与四项 Wellbeing 指标呈正相关，但自我认知和关系的关联在回答风格偏差检查后更稳健；能力感和生活满意度相关性较不稳健。研究团队自建题项，内部一致性有限，且样本仅为自愿参加的活跃 Claude 用户。

该研究说明主观感知、行为遥测和生活结果是不同测量层次；调查结果不能替代客观技能评估，也不能据此推断因果或推广到全体 AI 用户。

## 前提与局限性

- 调查样本偏向计算机和管理职业（占受访者53%），可能不具代表性。
- 自报、观察和理论暴露度测量对象不一；存在选择、分类与分档中点影响，不能把差异全部归因于自报偏差。
- 调查仅限于 Claude 用户，不代表更广泛人群。

## 关联概念

- [[Labor-Market-Impact]]：调查结果为劳动力市场影响提供主观证据。
- [[AI-Autonomy]]：自动化使用与乐观情绪相关。
- [[AI-Use-Rhythm]]：同一报告的时间分布与主观调查；不能由相关观察推出使用模式改变感知。
