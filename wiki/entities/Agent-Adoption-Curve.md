---
type: entity
title: Agent Adoption Curve
aliases:
  - Agent Adoption Curve
  - 智能体采纳曲线
  - 开发者先行非开发者反超
  - Agent S-Curve
definition: "不同用户群随时间采用Agent工具、扩展任务及改变使用强度的观测框架；开发者先行是特定案例而非普适曲线。"
created: 2026-06-26
updated: 2026-11-28
evidence_level: medium
claim_type: synthesized
tags:
  - agent-adoption
  - ai-deployment
related_entities:
  - "[[Task-Horizon]]"
  - "[[Standard-AI-Product-Adoption]]"
  - "[[AI-Capability-Gap]]"
  - "[[AI-Ready-Organization]]"
  - "[[Agentic-Engineering]]"
  - "[[AI-Labor-Bottleneck-Shift]]"
source_raw:
  - "[[how-agents-are-transforming-work]]"
  - "[[20260806-openai-chatgpt-work-adoption]]"
---

# Agent Adoption Curve（智能体采纳曲线）

> [!definition] 定义
> 不同用户群随时间采用Agent工具、扩展任务类型及改变使用强度的观测框架。OpenAI Codex曾出现开发者先行、非开发者用户数增长更快的模式，未证明普适S曲线或最终全组织覆盖。

## 关键数据点

[OpenAI 2026-06-25官方文章](https://openai.com/index/how-agents-are-transforming-work/)：

| 指标 | 时间与历史口径 |
|---|---|
| 工程师Codex使用份额跨过半数 | 2025-12，平均工程师产品使用 |
| 法务、财务、招聘跨过半数 | 2026-04附近 |
| 平均工程师Codex输出Token份额 | 2026-06约99% |
| 平均法务或招聘人员份额 | 同期超过85% |
| 平均员工Codex输出Token份额 | 同期超过85% |
| 公司周输出Token总份额 | 99.8%，重度用户权重大 |
| 非开发者周用户数增长 | 2025-08至2026-06初，个人137x、组织189x、内部12x |
| 活跃内部用户中位combined output tokens | 2025-11至2026-06，Research56x、Support32x、Engineering27x、Legal13x |

增长倍数受基数、活跃定义、产品能力及群体构成影响。中位增长不是每月增长倍数。平均人员份额与总Token份额不同，不能解读为99.8%员工或任务使用Codex。职业/工作类别热图以部门输出Token为分母（Finance/Biz Ops工程编码31%，Product/Marketing/Ops 25%），非已完成工程任务、生产质量或人员转岗比例。

五月个人样本中80.6%/70.2%/25.6%至少一次请求被估计对应超过30min/1h/8h人类工作；基于随机0.1%个人用户请求和LLM估计，不是实际任务完成、持续自治或成功率。内部日活P99每日Agent turns累计60+小时为并行时长，不是自然日长度或实际节省工时。见[[how-agents-are-transforming-work]]。

## 宏观采用维度

[[20260806-openai-chatgpt-work-adoption]]：2026-08-06 Signals公告反映个人Free/Go/Plus/Pro消息，非组织Work账户；工作场景doing倾向为非工作两倍以上，不是任务实际完成率。Q2的144国消息人均排名变化、126国多媒体份额（全球7.8%，巴西/哥伦比亚超过10%）、111国自报年龄分类消息提供不同覆盖口径。全球35+正文说消息份额同比高5%，未明确相对或百分点；图以各国Q2 2025为基线展示百分点，法国/捷克明确超过10个百分点。不能混为收入、人数或全球统一加权百分点增幅。排名变化不直接量化绝对采用差距。

## 前提与局限性

自然语言、任务委派、产品可用性、价格、权限及工作需求可能共同影响采用。非技术人员跨职能尝试可能增加，并不表示无需专业判断、技术素养或生产授权。数据来自同一厂商，不能当跨组织独立互证，未拟合S曲线或证明自然语言界面为唯一因果。2026-11-28回读两篇Raw及当前官方HTML、图注与公开热图，未取论文PDF、Signals原始CSV/数据字典、用户级样本或独立复算；保留历史口径而非11月实时使用状态。按实际用户、任务成功、权限、投入和结果测量扩散，不从活动量推出必然覆盖。

## 关联概念

- [[Task-Horizon]]、[[Developer-Acceleration]] — 请求难度、运行与交付。
- [[AI-Adoption-Barbell]]、[[AI-Capability-Gap]] — 分化及认知。
- [[Standard-AI-Product-Adoption]]、[[AI-Ready-Organization]] — 实际部署。
- [[AI-Labor-Bottleneck-Shift]]、[[Agentic-Engineering]] — 角色与工作边界。
