---
type: source-summary
title: "Agent Engineering: A New Discipline"
created: 2026-06-17
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - agent-harness
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://www.langchain.com/blog/agent-engineering-a-new-discipline"
---

# Agent Engineering: A New Discipline

## 编译摘要

LangChain团队2025-12-09发布（本库2026-06-17剪藏），将Agent工程定义为迭代改进非确定性LLM应用，使其达到可靠生产体验的实践。核心是构建、测试、发布、观察、改进、重复。它描述一组现有团队责任，不是必须增设的岗位，也不是经验证唯一的生命周期模型。

### 1. 三类能力与工作方式

产品：定义任务、用户需求、行为与评价标准；工程：工具、交互界面、持久执行、暂停/恢复及记忆；数据科学：评测、监测、A/B及错误分析。角色可重叠，职责明确比固定人数或组织结构重要。长prompt是文中例示，不是质量目标。Clay获客、LinkedIn招聘及Vanta/Cloudflare是供应商列举案例，未披露成效对照或系统失败率；不能据此断言整项职业已可替代。

### 2. 发布与验证边界（本库综合）

作者强调通过真实使用发现未预料的输入，以trace及生产评测识别失败，将案例纳入回归集。99.99% uptime为说明可用性与行为正确性区别的假设例子，非测量值。每个输入均为边缘案例及传统方法失效是修辞；自然语言也有代表性分布，确定性组件、接口、权限、不变量、测试及版本管理仍然适用。trace展示可观测输入、输出、工具动作和部分解释，不等于模型内部完整因果决策过程。

先建立风险相称的离线评测和明确验收；上线探索仅限已授权范围，使用灰度、影子评测、可逆操作、预算与异常升级；高风险任务不得以收集生产反馈为由跳过验证。生产数据采样需考虑隐私、留存、代表性与标注质量；避免把生产错误直接写入训练或指令而不经审核。速度不保证改进，发布前后需独立留出集及下游结果比较，必要时回滚。与[[Verifiable-Agent-Engineering]]、[[Compound-Engineering]]互补，而非替代软件工程。

## 回核

2026-11-29完整回读本地Raw及[官方正文](https://www.langchain.com/blog/agent-engineering-a-new-discipline) L9–81（2025-12-09）。三类职责、六步循环、案例和产品推广语境与Raw一致。供应商称天而非季度迭代，没有样本分母、独立质量或ROI数据；不确认因果或普适效果。medium→low/mixed，未运行LangSmith或独立核客户效果，原Raw不改。

### 关联概念

- [[Agentic-Engineering]]、[[Agent-Harness]]
- [[Compound-Engineering]]、[[Verifiable-Agent-Engineering]]
- [[Agent-Verification]]、[[Rubric-Based-Evaluation]]
