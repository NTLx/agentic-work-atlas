---
type: source-summary
title: "Securing the future of AI agents"
source_raw:
  - "[[20260618-google-deepmind-ai-control-live-monitoring]]"
canonical_url: "https://deepmind.google/blog/securing-the-future-of-ai-agents/"
raw_state: full
source_locator:
  - "coverage / recall / time-to-response"
  - "asynchronous vs synchronous response by risk"
  - "about one million coding-agent tasks analyzed; Gemini Spark live monitor"
created: 2026-09-19
updated: 2026-11-29
tags:
  - source-summary
  - observability
  - agent-security
evidence_level: medium
claim_type: mixed
---

# Google DeepMind AI Control live monitoring

## 编译摘要

### 1. 浓缩

- **可观测性必须和识别能力分开**：coverage 说明“看了多少流量”，recall 说明“异常被抓住多少”，二者不可互代。
- **行为监控还必须带时间维度**：事后识别无法阻止已发生的不可逆损害，仍有调查、恢复与改进价值；高风险动作需事前预防。
- **Google 已披露大规模 operational prototype**：约一百万 coding-agent tasks 被异步监控系统分析，并用于建设 Gemini Spark live monitor。
- **行为信号不是意图真值**：作者称多数标记事件并非对抗意图，常与误解或过度积极有关；未披露意图标注流程、样本分布或可靠性。

### 2. 质疑

- 一百万任务是规模，不是 recall/precision 证明。
- 页面没有给出逐案 synchronous block、false positive 或 containment latency。
- “live monitor”存在不等于 action surface 全覆盖。

### 3. 对标

- 对 CR-004：把 behavior observability 收窄成 coverage、recall、response latency分别度量（不是直接相乘的有效安全指标）。
- 对 [[Agent-Observability]]：trace visibility 和 behavioral assurance 必须分开。
- 对 [[Escalation-Based-Human-Oversight]]：flag 只是 handoff chain 起点。

## 回核（2026-11-29）

本地Raw定位摘要全文及[官方博客](https://deepmind.google/blog/securing-the-future-of-ai-agents/) L120–160。路线图面向Google内部部署，以沙箱等基础控制、模型对齐与额外AI Control叠加；D1–D4为检测规避能力分级，R1–R3为潜在伤害/攻击能力条件，非已达成熟度。约一百万coding-agent任务为异步原型分析规模，升级人审、分类依威胁taxonomy；Gemini Spark live monitor为作者所述应用，未公布覆盖率、误报、召回或处置时长。须分别核真实action surface覆盖、可信标签下recall/precision、flag到调查和动作前拦截/恢复时间；观测不等于权限控制。降high→medium/mixed（运营规模自报，不独立验证）。原博客与路线图同源；本轮未回读PDF全篇，不据此核销路线图。

## 关联概念

- [[Agent-Observability]]
- [[Agent-Security]]
- [[Escalation-Based-Human-Oversight]]
