---
type: source-summary
title: "Observability for developers building connectors"
created: 2026-06-13
updated: 2026-12-02
tags:
  - source-summary
  - mcp
  - observability
evidence_level: high
claim_type: extracted
raw_state: index
raw_storage: r2
canonical_url: "https://claude.com/blog/observability-for-developers-building-connectors"
original_raw_file: "20260608-connector-observability-directory.md"
original_body_sha256: "9211f8c1f370c43e359f17f0b301791155177e960fab9c4561b4656b3875f1dc"
indexed_at: "2026-12-02T17:45:57+08:00"
---

# Observability for developers building connectors

> [Anthropic 2026-06-08产品更新](https://claude.com/resources/articles/observability-for-developers-building-connectors)，原blog链接重定向至该页；high/extracted限发布方对发布时功能与访问条件的描述，不含实际质量效应。

## 编译摘要

- 已发布至Claude目录的connector owners可在公开beta仪表板查看活跃用户、总工具调用、目录排名、health score、错误率及延迟、按工具错误分解和按产品（Claude、Claude Code、Cowork等）调用分解。原文截图为示意数据。
- 当时要求Team或Enterprise计划的Admin/Owner权限；Enterprise Owner可通过具备Directory management或Libraries权限的自定义角色委派访问。入口为Claude Organization settings下Directory；不是所有私有MCP服务器自动具备相同监控。
- 官方称当时目录300+第三方连接器并新增在Claude内提交MCP服务器入口。目录数量不等于活跃安装数或生产可靠性；提交不等于通过审核、自动发布或安全认证。

## 质疑与对标

[[Model-Context-Protocol-MCP]]、[[MCP-Registry]]、[[Tool-Use-Architecture]]、[[Agent-Infra]]：产品目录监测不同于MCP规范、服务端日志和API gateway。采用、请求健康、端到端任务完成及用户业务效果分别评价；按工具错误不一定可定位下游依赖、鉴权或结果语义错误。应配合服务端关联ID、链路追踪、授权审计与真实终态核对；未披露指标精确定义、保留期、告警/API或原始数据，不能凭发布公告推断。

## 回核边界（2026-11-29）

全文回读本地Raw摘编，核官网L21–49，补齐公开beta、权限、已发布目录连接器及示意图限制。未登录或实测仪表板、目录审核、账户现时访问资格或连接器规模；保持历史发布口径。

## 历史证据摘记（非原文）

> 本来源此前被误标为全文，实际只有历史证据摘记或压缩摘要。本节保留当时的证据笔记；original_body_sha256 校验的是该摘记正文，而非原网页或 PDF 全文。完整原文待合法恢复，未重新验证来源内容。

### Observability for developers building connectors

Developers can now monitor their connectors' performance across Claude products and submit connectors to the directory in-app.

**Monitor, debug, and improve connectors**
Published connectors in the directory now have a dashboard showing:
*   **Adoption metrics:** Active users, total tool calls, and directory rank.
*   **Health signals:** Error rates and latency with per-tool breakdowns.
*   **Usage breakdown:** Engagement across Claude, Claude Code, and Cowork.

**Joining the directory**
Connectors are built on the Model Context Protocol (MCP). There are over 300 third-party connectors in the directory. Developers can now submit their MCP servers directly within the Claude interface under Organization settings.

> 历史捕获存档：已从 Git 历史按原对象与正文 SHA-256 恢复至私有 R2。Historical evidence note, not full article. 原索引状态不变，原文全文仍待恢复；原始字节可由私有对象的历史 frontmatter 与正文重建。
