---
type: source-summary
title: "ARD 1.0 released"
canonical_url: "https://agenticresourcediscovery.org/updates/2026/12/17/ard-10-released/"
author: Agentic Resource Discovery
created: 2027-01-02
updated: 2027-01-02
tags:
  - source-summary
  - agent-infra
  - mcp
  - governance
evidence_level: medium
claim_type: extracted
source_locator:
  - "Release note, 2026-12-17: ARD 1.0 scope and alignment with AI Catalog"
  - "Release note: result object, well-known document paths, identifier/trust rules and JSONPath filters"
---

# ARD 1.0 released

**原文未归档。** 本页定位 Agentic Resource Discovery 官方 1.0 发布说明。访问日期为 2027-01-02；未创建 Raw 或 Registry 记录。

## 版本变化

ARD 1.0 于 2026-12-17 发布，定义 MCP servers、agents、skills 与 data 在联邦 registry 间的描述、发现和搜索。1.0 的主要变化是与 AI Catalog 共用对象模型：ARD entry 是固定到特定 AI Catalog 版本、并增加 `representativeQueries` 等发现字段的 catalog entry。

- 查询与列表返回包含 `identifier`、`type`，以及 `url` 或 `data` 的完整 catalog entry。
- 消费者可读取 `/.well-known/ai-catalog.json` 与 `/.well-known/ard.json`；新发布者应使用 `ai-catalog.json`。
- `urn:air:<publisher>:<name>[:<kind>]` 可绑定发布者身份；其他绝对 URI 在 schema 上可接受，但带 conformance warning，且没有该发布者绑定。
- 信任包采用 AI Catalog 的 contributor-based `trustManifests`；过滤路径改用 JSONPath RFC 9535。
- 发布说明称 AWS、SAP、Vercel 加入参与方；这不是实际部署数量或采用率测量。

## 适用边界

这是规范版本发布说明，不证明目录中的能力真实可用、质量合格、发布者无恶意或调用已获授权。发现、身份/来源声明、信任元数据、运行时认证授权和执行结果仍须分别核验；也没有证据证明所有既有 ARD 实现已迁移到 1.0。

## 与 Wiki 的关系

本页更新 [[MCP-Registry]] 与 [[Tool-Use-Architecture]] 中 ARD 的版本说明。2026-06 的 [[20260617-huggingface-agentic-resource-discovery]] 保留为发布初期草案与 Hugging Face Discover 记录，不改写为 1.0 现状。
