---
type: entity
title: "AI-Use-Intentionality"
aliases:
  - AI 使用主动性
  - Intentionality of AI Use
definition: "使用者对 AI 使用是否出于有意识的选择、是否感到能够控制使用数量与频率、以及是否能够自主暂停的自我报告构念；不是临床量表、依赖诊断或客观行为指标。"
created: 2026-12-28
updated: 2026-12-28
evidence_level: medium
claim_type: extracted
tags:
  - AI-use
  - human-agency
  - wellbeing
related_entities:
  - "[[AI-Autonomy]]"
  - "[[AI-Perception-Survey]]"
  - "[[Cognitive-Offloading]]"
  - "[[Augmentation-Trap]]"
topics:
  - "[[Skill-Atrophy-and-Knowledge-Debt]]"
source_raw:
  - "[[20261202-anthropic-wellbeing-ai-use]]"
---

# AI-Use-Intentionality（AI 使用主动性）

## 定义与测量边界

Anthropic 2026 年对 Claude 用户的研究将 AI-use intentionality 作为自我报告指标，主要覆盖三个方面：

1. **Deliberate choice**：使用 AI 是否是有意识的选择。
2. **Perceived control**：是否觉得自己能够控制使用多少、多久。
3. **Ability to abstain**：是否能够轻松地完整一天不使用 AI。

该构念不等同于使用时长、实际行为控制能力、AI 自主性、成瘾或临床依赖。它是主观报告，不能单独作为个人健康判断或产品风险分类。

## 关键数据点（Anthropic 2026-12）

在 2,192 名 Claude.ai 用户的 2026 年 3 月调查中，73% 的参与者在该五分量表上得分至少 3.5。具体题项中，86% 表示使用 AI 是有意识的选择，76% 觉得能够控制使用量与频率，69% 认为自己可以轻松完整一天不使用 AI；38% 同时表示有时会出于习惯打开 AI。

主动性与四项 Wellbeing 指标呈正相关：自我认知 r=0.36、关系 r=0.29、能力感 r=0.21、生活满意度 r=0.17。控制年龄和性别后相关性仅小幅变化；回答风格偏差检查后，自我认知与关系的关联相对稳健，能力感和生活满意度的关联较不稳健。主动性与年龄相关（r=0.26），控制四项 Wellbeing 指标后为 r=0.20。

这些结果是观察性关联，不说明主动性改善 Wellbeing，也不说明 Wellbeing 更高的人一定更主动。原研究使用自建题项，内部一致性有限（整体量表 Cronbach's alpha 0.60–0.69），且作者认为仍需改进 autonomy 测量。

## 产品与组织应用（本库综合）

可以将主动性作为研究维度，而非单一 KPI。评估时至少区分：
- 用户是否明确选择 AI 参与某个任务；
- 用户能否改变、暂停或退出 AI 使用；
- 用户是否理解 AI 的能力边界；
- 最终决策权和责任是否清晰；
- 是否保留不使用 AI 的可行替代路径。

产品日志可辅助测量行为，但不能仅凭打开频率、会话长度或 token 用量推断主动性。主观量表、行为数据和任务结果应分别记录并相互校验。

## 前提与局限性

Anthropic 研究是付费招募的 Claude.ai 活跃用户观察性样本，没有非 Claude 用户对照组；仅 624 人完成六个月追踪。量表为自建题项且并非完整标准化心理测量工具。不能从该研究推断 AI 使用导致或预防心理健康问题，也不能将主动性得分直接用于诊断、员工考核或年龄分层决策。

## 关联概念

- [[AI-Autonomy]]：AI 执行任务的自主程度，与人类选择使用 AI 的主动性不是同一变量。
- [[AI-Perception-Survey]]：主观态度与使用意图的调查维度。
- [[Cognitive-Offloading]]：将认知任务交给工具，不必然意味着失去使用主动性。
- [[Augmentation-Trap]]：主观增强感与独立能力之间仍需分别测量。
