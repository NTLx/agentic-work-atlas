---
type: entity
title: Capability Overhang
aliases:
  - Capability Overhang
  - capability overhang
  - Capability overhang
definition: "给定模型、工具、环境、成本及验收条件下可实现任务能力与实际采用的候选落差，不代表统一使用率定律"
created: "2026-08-17"
updated: 2027-01-01
evidence_level: low
claim_type: mixed
tags:
  - design
  - ai-era
  - openai
related_entities:
  - "[[OpenAI-Design-Team]]"
  - "Broad-Spectrum-User（forward reference，单源待建）"
  - "[[Just-Do-Less]]"
source_raw:
  - "[[20261215-openai-enterprise-ai-adoption-frontier-gap]]"
  - "[[20260816-openai-head-of-design-best-time]]"
  - "[[20260918-oneusefulthing-the-overhang]]"
---

# Capability Overhang（能力悬垂）

> [!definition] 定义
> 在给定模型、工具、环境、成本及验收条件下，可实现的任务能力与实际采用之间可能存在落差。Silber从产品体验角度描述这一现象，Mollick从个人及组织实践角度讨论其价值。两者均未测量统一的能力利用率。

## 诊断与设计（本库综合）

| 层次 | 候选障碍 | 可能干预与验收 |
|---|---|---|
| 产品可达性 | 能力难发现、操作负担、缺少合适界面 | 简单默认、按需暴露、可组合组件；测任务发现率与完成质量 |
| 采用与工作设计 | 缺领域知识、探索机会、授权、验证或合适工作流 | 任务试验、培训及受控委托；测真实净收益与独立技能 |
| 现实可行性 | 能力不足、成本过高、隐私或外部副作用 | 明确可执行任务集，允许不采用；不能把所有未使用能力视为浪费 |

分层暴露是候选策略，不要求按客户端或用户身份固定划分，也不一定消除模式选择。简单默认需要保留可发现性、控制权、清晰成本与异常路径。产品和采用层相互影响，不直接归为两类必然存在的债务。宽用户谱并非overhang的必要条件；垂直产品、高级用户及早期产品也可能有落差。

## 关键数据点

- [[20260816-openai-head-of-design-best-time]]：2026-08-16访谈39:41–41:39，Silber称多数用户仅取得潜在价值一小部分，同时强调其已经获得价值。以桌面app、Codex、ChatGPT Work作为当时分层实验入口，目标是让更多用户无需选择模式；非当前产品承诺或实际覆盖率。
- [[20260918-oneusefulthing-the-overhang]]：2026-09-18文章以Zork 3D、Eco书库重建、Blender预告片为个人展示案例；约5000本识别、27000架位及45min预告片见既核Source。选择任务及人工反馈存在，未核真值、人工对照或全成本。deep/wide knowledge、taste、agency是作者候选互补能力，不是互斥完备、永久人类独有或必要充分条件。

- [[20261215-openai-enterprise-ai-adoption-frontier-gap]] 报告 2026 年 11 月头部企业与典型企业每活跃用户输出 Token 比值为 8.1；浏览器/计算机工具、Plugins 与 Skills 的采用亦存在差异。该报告测量使用强度而非可实现任务能力的分母，支持采用异质性，不直接测量能力悬垂或未实现 ROI。

## 前提与局限性

2026-11-29核[Lenny官方节目页](https://www.lennysnewsletter.com/p/openais-head-of-design-this-is-the)及[PodcastShelf转录](https://podcastshelf.com/en/podcasts/lennys-podcast/openais-head-of-design-this-is-the/transcript) L171–196，复读[Mollick原文](https://www.oneusefulthing.org/p/the-overhang) L16–54关键段及既校准Source。官方全文参数页不可访问，未复听音频、运行案例或核实际用户分布。low/mixed，两位作者观点并非两项独立采用率研究。撤回Excel 95%/5%、vibe coder 5%/80%、固定采用barbell比例及ChatGPT独有、Notion/Cursor/Figma无此问题的断言。以可验收任务集、资源及观察窗口定义潜力，不把潜力直接当生产率。

## 关联概念

- Ian Silber、[[OpenAI-Design-Team]]、[[Just-Do-Less]]
- [[Systems-Thinking]]、[[Model-Manager]]、[[Taste]]
- [[AI-Adoption-Barbell]]、[[Vibe-Coding]] — 候选关联，非共同统计规律
