---
type: entity
title: Unified Model Strategy
aliases:
  - Unified Model Strategy
  - 统一模型战略
  - One Model Strategy
definition: "集中相关模型研发、算力和组织资源以构建共享通用模型的战略选择；不要求所有产品、任务或工具使用同一模型。"
created: 2026-05-30
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI
  - organization
  - Google-DeepMind
related_entities:
  - "[[Model-Distillation]]"
  - "[[World-Model]]"
  - "[[Continual-Learning]]"
  - "[[Agentic-Engineering]]"
  - "[[AI-Ready-Organization]]"
  - "[[Organizational-Shape-Moat]]"
source_raw:
  - "[[20260529-gemini-co-leads-origins]]"
---

# Unified Model Strategy（统一模型战略）

> [!definition] 定义
> 集中相关模型研发、算力和组织资源以构建共享通用模型的战略选择。须区分研究组织、训练基础设施、模型权重、部署端点及产品接口的统一，不意味着所有专业能力都纳入单个模型。

## 关键数据点

- [Google DeepMind成立公告](https://deepmind.google/blog/announcing-google-deepmind/)（2023-04-20）：Google Research的Brain团队与DeepMind合并为Google DeepMind，目标为集中人才和算力、简化决策与增强协作；并非Google Research整体合并。Google[2024-04-18组织调整公告](https://blog.google/company-news/inside-google/company-announcements/building-ai-future-april-2024/)回顾合并并称加速Gemini研发，属管理层因果归因，未提供量化反事实。
- [[20260529-gemini-co-leads-origins]] 已核访谈，本轮重读Raw 00:00:45–00:12:33。Dean回忆半页memo及伦敦/美国8小时时差，Gemini命名来自两团队协作隐喻；未获得memo或决策记录，不说半页memo单独促成合并。Kavukcuoglu区分早期探索与资源密集研发，Shazeer回顾Pathways的多模态、稀疏及通用性愿景，未证明某一规模阈值。
- One Box是受访者对通用模型支持多个产品的描述，不意味着Google全部服务共享一套权重或运行时。Dean提到科学数据等更多模态；Kavukcuoglu将Omni联合训练视为构建世界模型的方向，承认与Genie的具体关系未想清楚，不能据此判定Veo没有物理知识或Omni已具有准确因果模拟。
- [[Demis Hassabis: Agents, AGI & The Next Big Scientific Breakthrough]]（本轮核转写）：Hassabis提出通用模型调用专业工具（例如AlphaFold），并认为训练资源集中有利于前沿模型；其通用与专用能力权衡是架构判断，非信息容量定理。二者不冲突：统一模型研发与异构运行时可以并存。

## 前提与局限性

- 资源集中可能减少重复训练与基础设施维护，也可能降低探索多样性、增加协调及单点依赖；按共享任务、决策权、接口稳定性与真实瓶颈评估，不以组织规模直接确定合并。
- 比较共享训练、独立实验、共享服务平台和多模型采购等不同决策层；用实际研发周期、有效实验、资源使用、质量及失败恢复衡量结果。保留独立探索与专业能力的必要路径。
- 证据为真实组织公告及参与者回忆，不是组织干预的受控研究；未获得内部预算、模型训练记录或合并反事实，不保证其他企业复制收益。

## 关联概念

- [[Model-Distillation]]、[[World-Model]]、[[Continual-Learning]] — 训练与能力演进。
- [[Tool-Use-Architecture]]、[[Layered-AI-Sourcing]] — 共享模型与专业系统可并存。
- [[Agentic-Engineering]]、[[AI-Ready-Organization]]、[[Organizational-Shape-Moat]] — 组织和工程决策。
