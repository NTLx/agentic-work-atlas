---
type: entity
title: Zero-Friction Scope Creep
aliases:
  - Zero-Friction Scope Creep
  - 零摩擦范围蔓延
  - 无摩擦范围蔓延
definition: "低生成成本可能削弱项目范围筛选，导致超出目标的新增工作、维护或审查负担；为条件性风险而非必然结果。"
created: 2026-06-01
updated: 2026-11-28
tags:
  - ai-agent
  - attention
  - software-engineering
related_entities:
  - "[[Friction-as-Design-Signal]]"
  - "[[Vibe-Coding]]"
  - "[[AI-Restraint]]"
  - "[[Cognitive-Surrender]]"
  - "[[Constraint-Driven-Engineering]]"
  - "[[YAGNI]]"
source_raw:
  - "[[The-Founders-Playbook-05062026_v3]]"
  - "[[20260531-thoughts-hmmz]]"
evidence_level: low
claim_type: mixed
---

# Zero-Friction Scope Creep（零摩擦范围蔓延）

> [!definition] 定义
> 低生成成本可能削弱项目范围筛选，导致超出目标的新增工作、维护或审查负担；为条件性风险，不是成本下降必然导致失控。

## 关键数据点

- [[The-Founders-Playbook-05062026_v3]]：本轮核本地Raw MVP章节「Zero-friction scope creep」及相邻技术债、false PMF段落。Anthropic厂商指南以新增功能从一个sprint缩短至一个下午作示例，强调逐项可辩护的扩展可能令产品偏离方向；建议书面定义做什么、不做什么及足以改变范围的真实用户证据。不是受控成本、范围变化或PMF研究，本轮未通读全手册。
- [[20260531-thoughts-hmmz]] 已核编译：作者自述大量非计划项目、维护意愿低、降低订阅额度后使用又增加，也提到若干工具确有用途。未有对照、实际项目收益或注意力测量。
- [[Features-Are-Cheap-Paradox]]：低构建成本与高筛选/维护成本可以共存。探索也可能发现真实需求，不能因范围扩张就认定无价值。

## 前提与局限性

- 定义初始任务、完成判据、排除项、预算和维护责任；将额外候选放入独立待评估清单，按用户或任务证据决定是否改变范围。
- 分别衡量探索、交付和长期维护；区分未经授权扩张、经验证的需求变化及明确批准的研究。低风险可丢弃原型可有较宽探索空间。
- 如候选积压、原目标未完成、审查成本增长或维护者不明确，先核实原因；不自动将功能数量、token或会话时长视为失败。
- 时间盒和发布门槛是可选控制，不要求每新增一项必须删一项。避免浪漫化人为障碍或禁止必要探索。
- 两原来源为厂商建议与个人经验，未测发生率及控制有效性，保留低证据。

## 关联概念

- [[Friction-as-Design-Signal]]、[[YAGNI]]、[[AI-Restraint]]、[[Constraint-Driven-Engineering]] — 范围及诊断。
- [[Vibe-Coding]]、[[Cognitive-Surrender]]、[[Features-Are-Cheap-Paradox]] — 邻近风险与候选机制。
