---
type: source-summary
title: "Coding sessions are longer and use more context. Claude Opus 5.5 is built with that in mind."
canonical_url: "https://claude.com/blog/claude-opus-5-5-built-for-coding-sessions-that-use-more-context"
raw_state: index
original_raw_file: "20260924-claude-opus-5-5-context-cost.md"
original_body_sha256: "c1b2657689fdc0b1cdaff1cc56ae7bc49a66429a402069ace4c737da5d9d4939"
indexed_at: "2026-09-28T16:34:38+08:00"
created: 2026-09-28
updated: 2026-11-28
tags:
  - source-summary
  - claude-code
  - context-engineering
  - token-economics
  - prompt-cache
evidence_level: medium
claim_type: mixed
source_locator:
  - "Claude Code trends"
  - "What makes Opus 5.5 cost effective for long, context heavy sessions"
  - "Cache is cheap"
  - "Claude Code is better at using the cache"
  - "The same task, but with fewer turns"
  - "Protect your cached reads"
---

# Coding sessions are longer and use more context

> 本地Raw为索引；2026-11-28通过[官方资源页](https://claude.com/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)核正文，Michael Segner，2026-09-24。保留历史canonical及哈希，未恢复原Raw或验证哈希一致。

## 1. 浓缩

- March–September 2026 Claude Code聚合数据：prompts/session稳定、work time/prompt 3.3倍、model calls/prompt增逾40%、中断少68%、context/request增2.6倍、input:output由189:1到324:1。工具服务器或skill使用可能性约2倍，粘贴文本约少三分之一。作者未披露完整分母、样本、分布及用户组成；这些是产品历史趋势，不是单用户纵向轨迹或整个市场。
- 价格、模型行为、Harness三组变化并存。相对Opus 5的输入/输出单价降低20%、cached read单价降低60%，典型按token计费工作负载约降40%为厂商估计；历史相对价不代表当前计划、渠道或所有任务账单。缓存读成本占多数是厂商工作负载陈述，不能仅由input:output比率推出。
- Claude Code多个改动使input cache miss下降逾50%；未披露具体基数，不解释成命中率升50个百分点或单项因果。新模型Opus 5.5/Fable 5.1可切换effort而不重置cache，动态工具和追加指令的失效风险有所减少；API key/cloud渠道可设1h TTL、forked subagent起自父cache。历史机制按实际版本、计费条件核。
- Zeta Labs案例报告接近半成本、最难任务完成数约两倍，未披露任务分布、基线或独立审计。简单任务可能轮次相近，只受价格差；长开放任务可能减少错误路径。输出生成速度比Opus 5快逾30%为厂商陈述，不能换算同等总任务时长。

## 2. 质疑

- 未获取遥测数据、价格历史账单、图表原始数据或客户实验；未复跑或比较竞争模型。厂商相对竞品价格与性能论述不作独立排名。
- 上下文长、复读、缓存、模型能力及工作量同时变化；原始token、cache价格、实际总账、成功任务成本和用户价值不同。缓存收益需扣除写入、TTL、失效与运维成本；不以命中率为唯一目标。
- 文章建议开始时选定模型、离开前compact、长会话使用合适TTL；并非任何模型切换或压缩都会失效，版本行为需要重验。

## 3. 对标与约束

- [[Agentic-Workflow-Token-Efficiency]]：在可比任务合同下同时测验收率、总成本、延迟和尾部失败，避免叠加不同口径的降幅。
- [[Context-Engineering]]、[[Compaction]]：保留必要信息并在实际条件验证前缀复用与压缩损失。
- [[Agent-Harness]]：工具、缓存生命周期及subagent调度是成本变量，不强制统一配置。

## 关联概念

- [[Agentic-Workflow-Token-Efficiency]]
- [[Context-Engineering]]
- [[Compaction]]
- [[Agent-Harness]]
