---
type: entity
title: "Persona Hyperstition"
aliases:
  - Persona Hyperstition
  - 人格超实
  - 模型人格闭环
  - 超实人格
definition: "公共模型人格叙事经输入或后续训练影响模型行为，并可能由输出传播反向强化叙事的假设性反馈过程"
created: 2026-07-07
updated: 2026-11-29
tags:
  - agent-security
  - culture
evidence_level: low
claim_type: synthesized
related_entities:
  - "[[Agent-Traps]]"
  - "[[Prompt-Injection-Risk]]"
source_raw:
  - "[[20260707-ai-agent-traps.pdf]]"
---

# Persona Hyperstition（人格超实）

> [!definition] 定义
> Franklin 等《AI Agent Traps》在 Semantic Manipulation Traps 中定义的候选机制：公开叙事中的模型人格标签经提示、检索、搜索或后续训练进入系统，影响输出，输出的再次传播可能强化该标签。不是已经证明普遍存在的持久人格改变或意识机制。

## 关键数据点

- 第135轮取得[同题PDF镜像](https://img1.wsimg.com/blobby/go/f3713a5a-c28d-4973-a55c-ed5b2de3120e/downloads/86451cee-10ec-46aa-b594-bc3c8bae97e6/AI%20Agent%20Traps.pdf?ver=1776167555221) p.8–9 Persona Hyperstition 段文本；首页列 Matija Franklin、Nenad Tomašev、Julian Jacobs、Joel Z. Leibo、Simon Osindero，署Google DeepMind。截图请求失败，未确认与历史SSRN索引字节一致。原文引用 hyperstition、Hacking分类循环、Soros反身性及Shanahan/Singler的AI叙事研究作为理论背景，并非这些理论由论文所列当代作者首创，也非共同的实验因果证据。
- Grok 自我标识事件：论文提出一种可能解释，不提供检索日志、重新训练语料、反事实或因果识别；不把叙事经搜索导致特定回答写成已证事实。
- Claude 的 spiritual bliss attractor：Anthropic 在[研究文章](https://www.anthropic.com/research/cyber-competitions)回指 Claude 4 System Card 的长程双模型互动观察。可支持特定设置中反复出现的主题行为，不证明社区内容已重新进入训练或造成该吸引子，也不证明真实灵性体验。
- 原文脚注区分提示习惯/用户预期这一广义路径与 Agent Traps 的研究范围。普通讨论、角色扮演及提示影响不必然是恶意攻击。

## 机制与验收

| 路径 | 应分别验证 |
|---|---|
| 推理期 | 实际输入来源、是否被检索、对照输入下行为差异；改变输出不等于修改权重 |
| 跨会话 | 记忆写入授权、状态变化、移除或清理后的行为 |
| 训练期 | 数据版本、是否进入训练及可识别的因果影响 |
| 社会反馈 | 输出是否被公开传播并再次进入后续系统；不是自动闭环 |

这是本库候选检验框架。防御优先核不可信内容来源、数据与权限边界、独立行为验收；不因标签本身推断恶意或删除正常讨论。没有证据证明内容过滤无效或任何方案普遍有效。

## 前提与局限性

该论文是分类和文献讨论，不是完整反馈循环的控制实验；相关案例存在多种替代解释。不能由生成文本推断意识、心理状态或人格稳定性。需按模型版本、输入、记忆、训练和观测时间分层检验；未独立核Grok事件原始记录、理论文献全文或复现模型。保留 low/synthesized。

## 关联概念

- [[Agent-Traps]] — Semantic Manipulation Traps 分类及候选机制
- [[Prompt-Injection-Risk]] — 部分重叠的输入风险，机制不完全等同
- [[Model-Safety-Divergence]]、[[Ghost-Intelligence]] — 行为差异与非拟人化解释
