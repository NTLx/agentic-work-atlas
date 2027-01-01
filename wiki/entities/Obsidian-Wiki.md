---
type: entity
title: Obsidian-Wiki
aliases:
  - Obsidian Wiki
definition: "以 Markdown 知识库为基础的 Agent 记忆与知识编译框架，通过可复用 Skills、CLI 和可选的 Web/MCP 入口，支持知识摄入、查询及跨会话维护"
created: 2026-05-13
updated: 2027-01-02
evidence_level: medium
claim_type: mixed
tags:
  - knowledge-management
  - AI
  - agent
  - obsidian
related_entities:
  - "[[LLM-Wiki]]"
  - "[[GBrain]]"
  - "[[Progressive-Disclosure]]"
  - "[[Andrej-Karpathy]]"
source_raw:
  - "[[深度解析LLM Wiki  Obsidian-Wiki  GBrain：Agent时代知识的“自组织”与“自进化”]]"
  - "[[20270102-obsidian-wiki-official-readme]]"
---

# Obsidian-Wiki

> [!definition] 定义
> **Obsidian-Wiki** 是一个以 Markdown vault 为核心、供多个 AI Agent 使用和维护的知识库框架。官方 README 将它描述为把知识整理成可链接、可复用的 Markdown 页面，并通过 Skills、CLI、会话钩子和可选 Web/MCP 接入支持跨会话使用。它不要求必须通过 Obsidian 客户端访问知识库。

## 关键数据点

- **Skills**: 当前官方 README 列出 42 个 Skills；该数量是 2027-01-02 捕获版本的文档声明。
- **会话集成**: 安装流程默认注册两个会话 Hook，并可把查找、保存知识的规则加入 Agent 的全局说明；README 也说明可跳过这些设置。
- **接口**: 支持以 Markdown 文件为知识存储，通过 CLI 或本地 Web viewer 操作，并提供 Agent/MCP 接入方式。
- **知识治理**: README 列有 lint、去重、交叉链接和状态查看等操作；是否适配具体使用环境需要单独核验。
- **历史摄入**: README 描述了 Claude、Codex、Copilot、Hermes、OpenClaw、Pi 等会话历史来源；具体兼容性取决于 Agent 和当前版本。
- **项目方评测**: README 报告了一个 38 页 vault 上的结构问题问答小样本比较，并提醒样本量有限，不能外推为普遍效果。

## 前提与局限性

- 知识仍以本地 Markdown vault 为核心；README 将项目说明为文件夹而非同步或备份服务，使用者需要自行管理同步和备份。
- 当前能力及 Agent 兼容范围来自项目方文档，本次没有逐项安装运行验证。
- 项目方评测仅覆盖一个 38 页 vault，且每个问题和条件重复运行次数很少；其正确率和速度数字不能直接代表一般任务效果。
- 功能数量和兼容清单会随官方仓库变化；本条目按固定 commit 的 README 记录。

## 关联概念

- [[LLM-Wiki]] — Obsidian-Wiki 是 LLM Wiki 理念的工程化实现
- [[GBrain]] — 并行的 LLM Wiki 工程化方案，侧重混合检索和图谱关系
- [[Progressive-Disclosure]] — 渐进式披露在 Obsidian-Wiki 中的具体实现
- [[Andrej-Karpathy]] — LLM Wiki 概念提出者
- [[Knowledge-Compilation]] — Obsidian-Wiki 的 Ingest 流程本质是知识编译
- [[Memex]] — LLM Wiki 的思想先驱
