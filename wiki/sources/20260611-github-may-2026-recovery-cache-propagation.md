---
type: source-summary
title: "GitHub availability report: May 2026 — account recovery and cache propagation"
source_raw:
  - "[[20260611-github-may-2026-recovery-cache-propagation]]"
canonical_url: "https://github.blog/news-insights/company-news/github-availability-report-may-2026/"
raw_state: full
source_locator:
  - "May 26 service-account suspension incident"
  - "12:16 restore → 12:20 exemption → 12:48 cache-flush redeploy → 12:56 full recovery"
  - "temporary hidden content restored; no data loss reported"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - agent-security
  - incident-response
evidence_level: medium
claim_type: mixed
---

# GitHub availability report: May 2026 — account recovery and cache propagation

## 编译摘要

### 1. 浓缩

- **核心结论 1：authority recovery 与 full recovery 不是同一时间点。**
  - GitHub 在 12:16 UTC 恢复服务账号，但直到 12:48 才通过 redeploy 刷新缓存状态，12:56 才确认完全恢复。
- **核心结论 2：防止再次触发与恢复当前状态也是两个动作。**
  - 12:20 加入 automated review exemption 解决 recurrence path，但它没有自动刷新此前已缓存的 account state。
- **核心结论 3：恢复验证需要检查业务可见后果。**
  - 事故期间少量 issue、PR、comment、discussion 被隐藏；GitHub随后恢复内容和 search index，并报告无数据丢失。

### 2. 质疑

- 这是 GitHub Actions/账号系统事故，不是 Agent dangerous-action rollback 实验。
- 时间线说明 recovery 有中间态，但不能给出 Agent revoke latency 或外部 compensation 成功率。
- “无数据丢失”与内容恢复是该事故的具体结果，不能外推为一般缓存/权限事故。

### 3. 对标

- 对 EX-005：提供 production anchor，证明 authority state、policy exemption、cache refresh 与 full recovery confirmation 可以分步发生。
- 对 [[Agent-Security]]：recovery 事件链至少应区分 authority restored/denied、dependent-state refresh、business-state verification 与 final close。
- 对 CR-004：只有服务 status 或账户状态不足以证明 recovery；应能关联依赖缓存和业务对象状态。

## 原文回核（2026-11-29）

回读本地定位Raw及[GitHub官方May 2026报告](https://github.blog/news-insights/company-news/github-availability-report-may-2026/) L499–505，仅核本页对应5月26日事故段。实际影响区间10:40–12:56 UTC（正文，区别于报告标题的事故起始/持续时间）；10:40–12:16所有新排队runs无法启动；12:16–12:56需下载actions的runs仍失败。根因自动账号审核误暂停Actions服务账号，Pages、Copilot code review/coding agent、Octoshift及Enterprise Importer受依赖影响。账号12:16恢复，12:20加入豁免，12:48重部署刷新缓存，12:56确认恢复；从账号恢复至完全恢复40分钟。作者另报告内容及搜索索引恢复，无数据丢失；未给内容恢复的独立时间点，不能认定与12:56完全同步。预防包括服务账号allowlist与诊断/缓存传播改进；不据此建议无条件豁免所有自动安全控制。medium/mixed（公司事后报告），未独立核状态页、日志、受影响对象分母或后续整改效果；非Agent撤销/补偿实测。

本库综合：故障恢复按authority、policy、dependent state、服务健康、真实业务对象及最终关闭分别留证；不只检查API返回或恢复账号。缓存更新与下游重试可能延长恢复；以具体业务结果验收，未知结果保留待核状态，不重复执行不确定副作用。

## 关联概念

- [[Agent-Security]]
- [[Operational-Responsibility]]
- [[Alert-Closed-Loop]]
- [[Agent-Observability]]
