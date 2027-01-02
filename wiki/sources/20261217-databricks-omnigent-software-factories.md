---
type: source-summary
title: "How Databricks runs 700+ software factories on Omnigent"
canonical_url: "https://www.databricks.com/blog/how-databricks-runs-700-software-factories-omnigent"
author: "Databricks"
published: 2026-12-17
created: 2027-01-02
updated: 2027-01-02
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - software-factory
  - agent-orchestration
  - agent-harness
source_locator:
  - "How a factory runs with Omnigent"
  - "Choose the right multi-agent coordination strategy"
  - "Automations：从事件和计划触发工作"
  - "Workflows：显式执行顺序、依赖与验收"
  - "Self-updating Kanban boards"
  - "Cross-harness memory 与双层反馈循环"
---

# Databricks：从单次 Prompt 到可持续运行的软件工厂

## 核心定义

文章区分三种自动化层次：Prompt 完成一次任务；Automation 在事件或计划触发时重复启动任务；Software Factory 则运行完整生产线——接收工作、执行、验证、交给人审批，并从先前反馈中持续改进。Databricks 将 Omnigent 描述为跨 Harness 的统一运行层，组合多 Agent 编排、事件触发、工作流、运行看板和跨 Harness Memory。

## 工厂运行结构

- **人类**设定方向、优先级、权限与预算，并批准最终交付。
- **Orchestrator**拆分工作并将子任务交给隔离的 Worker；Worker 各有 Harness 与 Sandbox。
- **Automations**从 Jira、Slack、PagerDuty、PR 等事件或计划触发运行。
- **Workflow**明确步骤、依赖与停止条件，防止 Agent 随机调整顺序或跳过验证。
- **Kanban**从实际 Session 状态自动更新，让人查看运行中、阻塞和待审任务。
- **Cross-harness memory**让不同模型与 Harness 共享可迁移经验，避免某个工具中的失败教训无法被另一个工具复用。

文章识别三种协调模式：Orchestrator-worker 适合超出单一上下文窗口的分解任务；Fan-out 适合在隔离环境中并行尝试并按确定性信号比较；Long-lived specialist 适合需要跨任务累积状态、持续监控和稳定职责的工作。

## 工作流与反馈机制

迁移工厂的示例展示了明确依赖图：只有上游依赖通过后，目标才进入自己的工作流；每个目标在独立 worktree 中依次执行迁移、构建测试、Review 和人工批准 Merge。每一步可查看输入、动作、输出与时间。

跨 Harness Memory 则包含两个反馈循环：内环在新任务开始前检查过往尝试，避免重复已失败路径；外环按主题汇总运行结果、基准变化、验证发现和 PR 结果，提出 Prompt、Rules 与 Policies 的修订，需人类批准后才应用。文章称其内部基准中 Memory 使通过率达到无状态运行的三倍，同时 Token 少 31%、运行快 26%；这些数字是 Databricks 内部测试，方法和任务分布未在文章中充分展开。

## 结果数据与解读边界

Databricks 声称已运行 700+ 工厂，上月合并 46,000 个 PR；可靠性工厂 10 天合并 650+ PR、包含 150 个 Bug Fix 和 2,000 个测试，92% 无需额外人工迭代；On-call 工厂自动定位并修复 65% 告警问题；Support 工厂自主解决 58% 升级工单。上述均为厂商自报案例，缺少统一分母、基线、任务难度、返工和独立质量审计，不能直接当作普遍自动化率或净生产率。

尤其要区分“无额外人工迭代”与“无需人工批准”：文中明确保留人类决定哪些内容发布。PR 数量也不是价值指标；需结合变更质量、回滚、事故、长期维护成本和业务结果。

## 与既有知识的关系

这篇文章补充 [[Enterprise-AI-Factory]]、[[Agent-Harness]]、[[Agentic-Engineering-Patterns]]、[[Organization-as-Agent-Harness]] 和 [[Verifiable-Agent-Engineering]]。它提供了“工厂”从概念走向运行机制的具体分解：事件入口、隔离执行、显式工作流、确定性验收、人类审批、跨运行反馈。

**综合判断**：软件工厂不是把更多 Agent 放进一个 Kanban，也不是让 Orchestrator 无限递归委派。它是把重复工作形成可观察、可验证、可恢复的生产线，并明确哪些决策由人、哪些由模型、哪些由 Harness 和环境负责。真正可复制的资产是任务边界、权限、依赖、验收和反馈机制，而非单纯的并发 Session 数量。
