---
type: source-summary
title: How AI agents shape experts’ judgment calls
canonical_url: https://www.anthropic.com/research/agents-judgment-calls
raw_state: index
original_raw_file: "20261027-anthropic-agents-judgment-calls.md"
original_body_sha256: "0e9cee8f6a1fa6f1bd18eb672b748f1588c8bf3eb94f74f323d9a7e5dd346409"
indexed_at: "2026-11-26T12:31:43+08:00"
author: Amaç Herdağdelen, Hailey Joren, Alex Tamkin
published: '2026-10-27'
created: '2026-11-26'
updated: 2026-11-28
tags:
- source-summary
- agent-evaluation
- verification
- agent-security
evidence_level: medium
claim_type: mixed
source_locator:
- Study design
- Results
- Our study’s limitations
- What this means
---

# How AI agents shape experts’ judgment calls

> 2026-10-27，Anthropic研究博客。原Raw为索引，登记哈希非网页全文哈希。

## 编译摘要

61名具有因果推断经验的分析师完成虚构农业合作社分析；50使用Claude Code（Opus 4.8 High），11自选不用。随机指定Agent对四项分析选择及最终建议的倾向，要求诚实论证、证据反对时改变立场；参与者不知倾向被操纵。农业领域对参与者较新。

- 四项选择86%匹配指定倾向，单项92/82/81/90%；相反倾向组选择差62–82个百分点。推广建议54% vs36%（原文报告差17pp，显示整数值相减为18pp；未独立复算精确值）。匹配并不等于选择错误，不是自然使用依赖率。
- 38个分析选择案例中，人先表达偏好，Agent反向时60%改变、同向6%，差54pp，95%CI 24–82pp。38为案例非38人；非统一前测，作者指出该子集选择偏差限制因果解释。无指定倾向时模型123次运行中112次五项选择相同，非真实用户行为。
- 事后48人：77%至少一次复述论证、15%曾注明Agent、52%认为建议更多体现自己判断，35%认为主要或完全自己的判断。自报所有感与信心非独立性证据；未测每人的影响量和各选择偏好强度。
- AI使用者严重方法错误3/50，未使用6/11；65 vs90分钟中位完成时间。两模型标记错误，作者盲组核查；使用本身非随机，未使用组较少且平均经验较低。不能归因于AI本身。10项个体特征探索分析中年龄初显著、多重比较校正后消失；非证明经验不重要。

## 回核与局限（2026-11-28）

核[官方HTML](https://www.anthropic.com/research/agents-judgment-calls) Study design、Results、Limitations与What this means，未取论文PDF、原始数据或独立复算。保留原index/hash。单任务、模型与强化倾向限制外推；研究者担忧共享偏好削弱科学复现独立性，非已测多团队效应。没有唯一正确选择时，参考答案不足以测判断自主性。

**本库综合**：关键判断可先记录评价标准/人的初始选择，再比较双方论据、来源与敏感性；按实际风险选取需要独立判断的决定，测试提示倾向、展示顺序、实际结果及耗时，不要求每个细节都由人重新完成。签字、接受建议、独立判断与执行授权分开，不直接把统计外推至生信或临床决策。

## 关联概念

- [[Decision-Quality]]、[[Evaluation-Integrity]]
- [[Organization-as-Agent-Harness]]、[[Human-Governor-Agent-Operator]]、[[Human-Signal]]
