---
type: source-summary
title: "How one Anthropic seller rebuilt his team's workflows with Claude Code"
created: 2026-06-13
updated: 2026-12-02
tags:
  - source-summary
  - automation
  - mcp
evidence_level: medium
claim_type: mixed
raw_state: index
raw_storage: r2
canonical_url: "https://claude.com/blog/how-anthropic-uses-claude-gtm-engineering"
original_raw_file: "20260605-how-anthropic-uses-claude-gtm-engineering.md"
original_body_sha256: "36d7bf755bec9b0b3a80156c10be293c112a3fa6e8bd08deb1e87fb200f00810"
indexed_at: "2026-12-02T17:45:57+08:00"
---

# How one Anthropic seller rebuilt his team's workflows with Claude Code

> [Anthropic官方案例](https://claude.com/resources/articles/how-anthropic-uses-claude-gtm-engineering)，2026-06-05；原blog链接重定向到此页。第139轮全文回读本地摘编及官网关键段；medium/mixed，厂商内部自报。

## 编译摘要

- Jared Sires自述2024年加入前未写过代码，曾任account executive。先从Apps Script账户用量排序等小任务起步，再用Claude Code构建CLAFTS邮件草稿系统；多个迭代与同事John Albert协作，草稿由本人复核。
- CLAFTS约4,300行、几乎由Claude Code生成；读取共享资料、第三方工具和公开文档，生成可审草稿。作者估计节省2–3小时/日、10–15小时/周（同一人近似口径），非独立工时日志、全团队平均或净ROI；读取最新版文档不保证事实正确、权限有效或及时同步。
- Daily Brief/Recap技能覆盖会前准备与跟进；Sales Plugin借Cowork分发20+技能及MCP连接器，发布数月后约80%销售组织使用（未定义频率、活跃分母或使用深度）。账户汇总技能约90秒为案例自报，非SLA。定时技能与实验中的Agent SDK链式工作流不等于全部自动执行。
- Jared角色向GTM Architect演化，参与产品设计并与高级工程师协作实现。说明领域人员可参与构建和沉淀复用资产，不证明技术壁垒消失或工程师不再必要。

## 质疑与对标

[[Software-Democratization]]、[[Claude-Code-CLI]]、[[MCP-Registry]]：从个体草稿、流程复用到团队分发是候选渐进路径；实际验收应包括资料授权和时效、邮件错误与审批、部署维护、技能采用与实际业务收益。采用比例与结果价值分别测量。高风险发送或CRM更新需独立授权，不能由草稿成功推导自动发送权限。

## 回核边界（2026-11-29）

官网L21–45、53–105；原Raw为短摘要，未改Raw。补核草稿人工复核、协作贡献、小时与使用率口径；未访问内部代码、销售日志、权限配置或工时数据，未独立测量实际效益。

## 历史证据摘记（非原文）

> 本来源此前被误标为全文，实际只有历史证据摘记或压缩摘要。本节保留当时的证据笔记；original_body_sha256 校验的是该摘记正文，而非原网页或 PDF 全文。完整原文待合法恢复，未重新验证来源内容。

### How one Anthropic seller rebuilt his team's workflows with Claude Code

Before joining Anthropic in 2024, Jared Sires had never written a line of code. As a GTM product manager, he used Claude Code to automate his inbox and sales workflows.

**Key Tools Built:**
*   **CLAFTS (Claude Drafts):** An application inside Gmail that uses the Claude API to draft replies to customer emails, matching Jared's voice and referencing latest documentation.
*   **Daily Brief & Daily Recap:** Skills that read his calendar, research meeting participants via web search, and draft follow-up emails from transcripts.
*   **Sales Plugin:** A package of 20+ skills and MCP connectors (Salesforce, Gong, BigQuery) used by 80% of Anthropic's sales organization.

Jared's role has shifted to "GTM Architect," where he designs products and works with senior engineers to implement them. He emphasizes that the technical barrier is dissolving, allowing non-technical staff to build strategic tools.

> 历史捕获存档：已从 Git 历史按原对象与正文 SHA-256 恢复至私有 R2。Historical evidence note, not full article. 原索引状态不变，原文全文仍待恢复；原始字节可由私有对象的历史 frontmatter 与正文重建。
