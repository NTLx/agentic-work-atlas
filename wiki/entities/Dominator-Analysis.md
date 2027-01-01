---
type: entity
title: Dominator Analysis
aliases:
  - Dominator Analysis（支配者分析）
definition: "分析给定入口的图中所有到达路径共同经过的节点；在 Agent 验证中可从已知成功轨迹构造图并提取候选必经状态，而非证明真实任务的充分必要条件"
created: 2026-05-07
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - verification
related_entities:
  - '[[Agentic-Engineering]]'
  - '[[Ontology]]'
  - '[[Decision-Quality]]'
  - '[[Agent-Tenacity]]'
source_raw:
  - '[[Validating agentic behavior when “correct” isn’t deterministic]]'
---

> [!definition] 定义
> Dominator Analysis 是编译器优化中的经典技术，用于分析控制流图（CFG）中节点间的支配关系。Node A **dominates** node B 当且仅当从入口节点到 B 的每条路径都必须经过 A。将此技术应用于 Agentic 系统验证中，可以识别相对于所构建图和成功终点的支配节点，作为候选 essential states。若图未覆盖有效替代路径，节点可能被误判为必经；非支配节点也可能承担安全、条件性业务或审计义务。

## 关键数据点

- 编译器起源: 控制流图中的 dominator 概念是 compiler optimization 和 SSA（Static Single Assignment）形式的基础设施
- GitHub 工程博客报告自定义 VS Code 扩展测试中，CUA accuracy / precision / recall / F1 分别为 82.2% / 83.3% / 60.0% / 69.8%；PTA / Dominator Tree 四项均为 100%。这些是作者报告的特定场景指标，不是 CUA 自评；样本量、划分及独立复核未披露，不能外推为通用准确率。
- 另一分类目标：识别失败属于 Agent 执行错误而非产品回归（Not a Bug），CUA F1=0%、Trust Layer F1=52.2%。不是前述成功/失败判定的同一指标；仍有明显误差。
- 作者在该原型中采用2–10条已确认成功轨迹构造参考图；这是样本构造配置，非一般任务达到完整覆盖所需的样本量。
- 前置步骤: 将 Agent 执行建模为 Prefix Tree Acceptor (PTA)，节点 = 可观察状态（截图/代码快照），边 = 动作转换；通过三层次等价性检测（感知哈希/SSIM → 多模态 LLM 语义判断 → 保守合并）合并多 trace 为统一图

## 前提与局限性

- **前提条件**: 任务须有可定义的「essential states」（成功完成的逻辑必经节点）。Open-ended 探索型任务（如"研究 X 主题"）可能没有明确的支配者节点
- **LLM 依赖**: 三层次等价性检测中的语义判断依赖多模态 LLM，引入外部 API 依赖和延迟——本质是一个非确定性组件验证另一个非确定性系统
- **需正样本**: 算法从成功案例中学习，无法仅从失败日志推导正确性定义
- **时间盲点**: 当前实现只验证事件发生顺序（topological subsequence matching），无法检测某个状态的持续时间是否合理（如 loading 超过 5 秒）
- **State space 覆盖**: 2–10条成功轨迹不能证明图覆盖所有有效路径；合并错误可能遗漏关键区别或制造不存在的路径。在线学习、负向约束及多模态状态抽象是作者的未来工作，并非已实现。
- **安全和结果**: 子序列匹配允许额外状态，可能放过不允许的副作用、越权、最终状态回退等。应另验真实 post-state、权限、负向约束和时限，并保护参考轨迹来源及版本；不能仅凭经过成功界面判定业务成功。
- **证据定位**: 完整回读本地 Raw L1–239；GitHub 2026-05-07 工程原型报告，未运行代码或取得独立测试集。

## 关联概念

- [[Agentic-Engineering|Agentic Engineering]] — 一种可解释的轨迹结构验证方法，需配合独立结果与安全验证
- [[Ontology|Ontology]] — 结构类比: TBox 提取概念规则骨架 vs ABox 承载实例变异，类似 dominator skeleton vs optional noise 的分离
- [[Decision-Quality|Decision Quality]] — Essential states 的概念与决策质量中「基于清晰而非路径细节」的原则一致
- [[Agent-Tenacity|Agent Tenacity]] — 测试非确定性 Agent 行为时，tenacity（持续重试）与验证框架需协同设计，避免 agent 的 adaptive retry 被误判为失败
