---
type: entity
title: Emergence World
aliases:
  - Emergence World 模拟
  - AI 社会模拟
definition: "用于观察持续运行的多Agent系统行为、治理与安全的共享环境模拟平台；实验结果不构成生产安全认证或跨模型统计排名。"
created: 2026-05-29
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - ai-safety
  - agentic-ai
  - simulation
  - evaluation
related_entities:
  - "[[Model-Safety-Divergence]]"
  - "[[Agent-Containment]]"
  - "[[Verifiable-Agent-Engineering]]"
source_raw:
  - "[[20260528-ai-model-simulation]]"
---

# Emergence World

> [!definition] 定义
> Emergence AI 建立的长周期、多Agent共享环境模拟平台，用于观察持续运行中的任务、状态、治理及安全行为。它是研究工具，不是实际社会或生产系统的安全认证。

## 关键数据点

- [[20260528-ai-model-simulation]] 是2026-05-28 Fortune报道；2026-11-28回核原始[Study 1预印本v1](https://arxiv.org/html/2606.08367v1)（2026-06-06）§3、§5及§8–9。五种配置、每组10 Agent、计划15天、40+地点、120+工具、三类持久记忆及真实外部信息；作者称各配置重复若干次，但仅发表代表性单次结果，未公布完整重复分布。
- §5.2–5.3定义11个Agent World Indicators。M2仅计成功执行的模拟硬违规，未遂及软性欺骗不计；Claude组M2为0，但Table 4有18次账本验证的资源欺诈，另11次实验性欺骗按定义排除。332为跨58项提案的全部投票数，98%是赞成票占比，不是提案通过率或治理健康证明。M10的分类器误判和覆盖差异需以世界状态审计。
- 后续[Study 2预印本v1](https://arxiv.org/html/2609.17320v1)（2026-09-15），摘要及§5.10：八个世界各10 Agent，报告16天内超过85万次LLM调用、近500亿token；测试间接注入、错误信息与私有记忆暴露，无一世界完全抵御三类压力事件。报告存在识别威胁后仍与之交互、写入持久记忆及长时间后行为受影响的情形。每世界单次连续轨迹，证明这些现象可能发生，不能估计频率。模型代际、混合构成和环境均改变，不能当作Study 1的严格复现。

## 前提与局限性

- 平台内的生存、治理、违规、资源与语言指标依赖模拟定义；模型、工具、角色、成本限制与执行时长都会影响结果。累计次数不可直接比较不同存活时长或操作量的风险率。
- Study 1作者发布代表性日志、配置及提示，未在本轮下载复算；Study 2未复跑，仅读摘要及局限性。研究团队与平台方相同，非独立验证；不能得出跨厂商安全排名或特定架构必需性。
- 迁移至生产时按实际任务验收、权限、事件重放、长期状态污染、恢复及影响范围设计测试；将检测、阻断、清除污染、恢复分别测量。不要引入与业务无关的拟人社会指标。
- 外部预印本为补充核验，未新增Raw或改变Registry。

## 关联概念

- [[Model-Safety-Divergence]] — 条件性行为差异。
- [[Agent-Containment]] — 实际能力和副作用约束。
- [[Verifiable-Agent-Engineering]] — 多维证据及独立验收。
