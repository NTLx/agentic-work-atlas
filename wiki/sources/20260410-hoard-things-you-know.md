---
type: source-summary
title: "Hoard things you know how to do"
created: 2026-05-24
updated: 2026-11-29
evidence_level: low
claim_type: mixed
tags:
  - source-summary
  - AI-Agent
  - agentic-engineering
  - coding-agents
  - knowledge-management
raw_state: full
raw_storage: r2
canonical_url: "https://simonwillison.net/guides/agentic-engineering-patterns/hoard-things-you-know-how-to-do/"
---

# Hoard things you know how to do

## 编译摘要

### 1. 浓缩

Simon Willison主张积累实际验证过的技术能力及其证据，而不是仅收藏资料。他以博客/TIL、千余GitHub仓库（发文自述）、HTML工具和research仓库为先例库，供自己及coding agents查找与组合。

2024年3月，他将PDF.js页面渲染及Tesseract.js浏览器OCR两个已有片段交给Claude 3 Opus，生成可用PoC；作者报告之后又迭代数次，数分钟得到个人长期使用的工具。该例早于Claude Code发布，不是coding agent自主搜索/验证的实测结果。现原文保留完整示例prompt，后续例示跨项目测试、Rust/Wasm等复用方式。

### 2. 质疑与边界

工作示例只能证明特定条件下的可行性；须核版本、环境、许可证、数据权限、安全及失效条件。PoC与生产方案分开。重组需要重新验证新需求、接口、错误路径、性能和依赖，不能把旧示例运行过当作新系统已通过。原文“技巧只需发现一次”是作者的工作原则，不保证未来任何类似任务无需重新学习。

### 3. 对标与可执行应用（综合）

[[Memex]]、[[Knowledge-Compilation]]、[[Context-Engineering]]与[[Compound-Engineering]]：用问题、适用条件、已验证示例、复现命令、来源/版本、失败边界组成可检索的经验记录；记录反例及失效条件，不按仓库数量衡量价值。用实际复用任务独立验收并比较全成本，区分文本知识、运行证据和新任务迁移。

## 回核

2026-11-29回读本地中文Raw全文（首发2026-02-26、修改03-16为历史元数据）及[作者正文](https://simonwillison.net/guides/agentic-engineering-patterns/hoard-things-you-know-how-to-do/) L7–54（含完整prompt与迭代说明）。未实际运行OCR、核全部仓库或独立测量收益；个人实践与建议low/mixed，不将其当通用效果实验。保持原Raw。

### 关联概念

- [[Multi-Layer-Memory]]、[[Context-Engineering]]、[[Compound-Engineering]]
- [[Knowledge-Compilation]]、[[Agentic-Engineering]]、[[Coding-Agents]]、[[Memex]]
