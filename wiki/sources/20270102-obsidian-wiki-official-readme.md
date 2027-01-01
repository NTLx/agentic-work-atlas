---
type: source-summary
title: "Obsidian-Wiki 官方 README（仓库快照）"
created: 2027-01-02
updated: 2027-01-02
tags:
  - source-summary
  - obsidian
  - agent-memory
raw_state: full
raw_storage: r2
canonical_url: "https://raw.githubusercontent.com/Ar9av/obsidian-wiki/a3a7f1cf52b05ad095f30efd3ee34586492d7feb/README.md"
---

# Obsidian-Wiki 官方 README（仓库快照）

## 来源与版本

来源是 [Ar9av/obsidian-wiki](https://github.com/Ar9av/obsidian-wiki) 官方仓库的根目录 README。归档对象固定到 Git commit `a3a7f1cf52b05ad095f30efd3ee34586492d7feb`，避免后续 `main` 更新改变本次证据。README 所链接的仓库许可证为 MIT。Raw 对象保存此 README 文件的完整 Markdown 正文；仓库内其他文件和 README 外链图片不属于该对象。

## 编译摘要

- 项目把自身定位为由 AI Agent 使用和维护的数字知识库：知识以 Markdown 文件留在用户目录中，通过链接和维护流程持续编译、查询。
- README 当前列出 42 个 Skills；安装流程默认注册两个会话 Hook，并可为 Agent 添加查找和保存知识的规则。这些是项目文档中的功能声明。
- 文档描述的操作包括摄入、会话历史处理、查询、lint、去重和交叉链接。除 Obsidian 客户端外，也提供 CLI、本地 Web viewer 和 Agent/MCP 接入方式。
- README 将其定位为本地文件夹而非同步或备份服务；数据同步和备份由使用者另行管理。
- README 报告了一项 38 页知识库上的结构问题问答比较，并给出耗时、正确率和调用数。项目方明确提示该研究样本较小：每个实验条件每个问题只有两次运行，且有一次 Agent 未按要求使用 CLI。

## 证据边界

这是项目方的当前说明文档，适合核对其公开宣称的功能和接口；本次没有独立运行全部 Skills、检查所有 Agent 兼容路径或复算其评测。该小规模评测不能证明其他 vault、Agent 或任务中的普遍收益。当前功能计数绑定于上述 README 快照，不应当作长期不变的项目属性。

## 关联概念

- [[Obsidian-Wiki]]
- [[LLM-Wiki]]
