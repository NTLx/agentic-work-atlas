---
type: entity
title: Explain Test Gold Standard
aliases:
  - Explain Test Gold Standard
  - Could I Explain This
  - Simon Willison Gold Standard
  - 可解释性金标准
definition: "Willison用于自查是否理解并愿意为AI辅助代码负责的个人发布判据：能否向他人解释其实际工作方式；不能替代正确性验证。"
created: 2026-08-20
updated: 2026-11-28
tags:
  - verification
  - agentic-engineering
  - code-review
evidence_level: low
claim_type: mixed
related_entities:
  - "[[Agent-Verification]]"
  - "[[Rubric-Based-Evaluation]]"
  - "[[Code-Cleanliness-Agent-Footprint]]"
  - "[[Simon-Willison]]"
source_raw:
  - "[[20260820-talking-postgres-simon-willison-ai]]"
---

# Explain Test Gold Standard（可解释性自查）

> [!definition] 定义
> Simon Willison用于自查是否理解并愿意为AI辅助代码负责的个人发布判据：能否向他人解释其实际工作方式。它是理解与责任线索，不是正确性、意图一致性或可维护性的充分证明。

## 关键数据点

- [[20260820-talking-postgres-simon-willison-ai]] [官方转写](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison/transcript) 00:22:51–00:23:22：受访者强调署名责任，能向他人讲清实现时才对发布更有信心；未限定听众必须同等资历，也没有量化评分或普遍发布标准。
- 00:30:49–00:33:28：作者自述对大变更主动挑细节、修改、互动试验以促使自己认真理解；未比较盲读与修改的效果。无需为证明理解而强行改写每行。
- 00:34:21附近作者提到未审查、未合并的Datasette性能分支，说明候选性能增益与可发布不同；数字为访谈自报，本轮未复测。
- 将此原则用于SQL、文档或任务轨迹是本库迁移建议，非已验证普适性。解释能力与[[Code-Cleanliness-Agent-Footprint]]旧统计之间的相关性未经测量。

## 前提与局限性

- 按风险解释目标、重要行为、边界、失败处理、关键取舍及所依据证据；用反例、实际测试、交接或修改任务核实理解。可以由人或Agent提供解释，真实性需独立检查。
- 流畅解释可能遗漏关键依赖或事后合理化；测试也可能缺失真实合同。二者互补，不把解释、测试通过或署名单独用作发布授权。
- 粒度随风险、变更规模与读者任务调整。重复机械代码不需要同样解释深度，不强制每行人工审查或重写。
- 未有理解测验、维护结果或对照效果证据，保留低证据实践。

## 关联概念

- [[Agent-Verification]]、[[Rubric-Based-Evaluation]]、[[TDD-for-Agents]] — 相互补充的验收证据。
- [[Slop-Proxy]]、[[Ownership]]、[[Simon-Willison]] — 贡献与责任。
- [[Code-Cleanliness-Agent-Footprint]] — 相邻工程问题，不是相关性证据。
