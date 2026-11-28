---
type: entity
title: YAGNI
aliases:
  - YAGNI
  - You Aren't Gonna Need It
  - 你不需要它
definition: "Extreme Programming 的渐进设计原则：不为尚未使用的推定未来功能提前引入复杂性，同时维护当前系统的可修改性。"
created: 2026-04-21
updated: 2026-11-28
tags:
  - agile
  - software-engineering
  - design-principle
evidence_level: medium
claim_type: mixed
related_entities:
  - '[[Laziness-Virtue]]'
  - '[[Martin-Fowler]]'
  - '[[Agentic-Engineering]]'
  - '[[AI-Lacks-Laziness]]'
  - '[[Technical-Debt-Avoidance]]'
  - '[[AI-Restraint]]'
source_raw:
  - "[[20260414-martin-fowler-fragments]]"
---

# YAGNI

> [!definition] 定义
> You Aren't Gonna Need It：不为推定的未来功能提前引入当前不需要的复杂性；不等于拒绝规划、重构、测试或必要的基础设计。

## 关键数据点

- [Martin Fowler 2015-05-26原文](https://martinfowler.com/bliki/Yagni.html)：XP Simple Design/incremental design脉络，脚注归因Kent Beck和Chet Hendrickson在C3项目的对话。区分提前功能的构建、价值延迟、携带及修正成本。保险定价示例是假设，不是实测ROI；脚注所引2/3为外部产品实验的推断，未核原研究，不推广为未来需求失效率。
- Fowler明确将有利于可修改性的重构、自测试代码和持续交付视为渐进设计的支撑，不是违反YAGNI；无额外复杂性的准备也不必拒绝。他承认延后可能导致昂贵修改。
- [[20260414-martin-fowler-fragments]] 本地Raw回读：playlist generator作者发现一个不必要功能，简化为约两打行代码；未使用Agent执行，关于LLM是否会过度复杂化是反事实问题，不是24行精确测量或人机对照。

## 前提与局限性

- 对新增功能、抽象、配置及扩展点，核对当前需求、依赖、可逆性及实际维护成本；比较现在实现、推迟实现、只保持可修改性三种方案。
- 优先保留必要安全、数据完整性、迁移、公共接口及测试合同；不可逆决定或长交付周期可能需要提前投入。按实际代价判断而非只按当前是否有调用者。
- Agent生成便宜不等于维护免费，亦不证明模型天然过度设计。以最小满足任务的变更、风险检查、回归和真实结果验收；不要以最少代码行作为目标。
- 原始原则与个人案例属工程启发，未验证普遍成本优势。

## 关联概念

- [[Laziness-Virtue]]、[[AI-Lacks-Laziness]]、[[Martin-Fowler]] — 设计简洁性观点。
- [[Agentic-Engineering]]、[[Technical-Debt-Avoidance]]、[[AI-Restraint]]、[[Friction-as-Design-Signal]] — 范围与验收。
