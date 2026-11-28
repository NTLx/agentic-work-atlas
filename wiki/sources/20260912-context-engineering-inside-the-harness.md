---
type: source-summary
title: "Context Engineering Inside the Harness: 4 Mechanisms That Beat Context Overflow and Goal Loss on Long-Horizon Tasks"
source_raw:
  - "[[20260912-context-engineering-inside-the-harness]]"
canonical_url: "https://www.marktechpost.com/2026/09/12/context-engineering-inside-the-harness-4-mechanisms-that-beat-context-overflow-and-goal-loss-on-long-horizon-tasks/"
raw_state: full
created: 2026-09-17
updated: 2026-11-29
tags:
  - source-summary
  - context-engineering
  - agent-harness
  - compaction
  - memory
evidence_level: low
claim_type: mixed
---

# Context Engineering Inside the Harness：长程任务的四种上下文机制

> MarkTechPost / Asif Razzaq，2026-09-12；本地Raw全文回读，二手综合，low/mixed。回核两篇LangChain第一方文章及Anthropic原文，其他平台历史阈值仅保留为原文转述，未逐项验证当前行为。

## 编译摘要

### 1. 浓缩

- 作者将长程Agent故障归为窗口溢出、目标丢失与状态不连续，归纳四机制：预算与卸载、压缩、todo recitation、跨会话记忆。模型能力、任务与Harness共同影响表现，不能由长任务本身推出确定性失败。Chroma及Manus统计为转述，未本轮独立重核；200K窗口60步交互示意不是实际实验。
- [LangChain 2026-01-28 Context Management](https://www.langchain.com/blog/context-management-for-deepagents)确认20K工具输出卸载、10行预览、历史写入参数卸载及达到阈值后摘要等实现；强制10–20%触发以提高实验信号、测试被摘要事实恢复及目标延续，是诊断方法不是生产阈值。原始历史可恢复不保证检索成功或摘要准确。
- [LangChain 2026-07-29 v0.7](https://www.langchain.com/blog/deep-agents-v0-7)确认默认todo改opt-in及85%默认摘要阈值。单独todo实验三类任务/三模型，关闭todo略高reward、低成本；仍建议长多步、较弱模型、进度UI按需启用。完整v0.7 vs v0.6.12比较三类任务/四模型，组合移除默认系统prompt、工具描述缩43%、todo opt-in，默认turn base input约6K→2K（−65%）；并非总任务消耗或todo单项效果。Luna token−34%、cost−15%、reward+4%，Sonnet4.6成本增加，厂商trace归因两个难任务。各模型reward差异置信区间跨0，非证明等效；Luna/Opus token及Luna cost降幅有统计证据。未复核完整实验报告/轨迹。
- [Anthropic 2025-09-29原文](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)确认compaction、结构化笔记、子Agent摘要及按需检索/预取组合建议。摘要可能遗漏重要细节；示例1–2K token及5个最近读取文件是历史实现，不作跨版本合同。
- 其余Claude Code自动记忆200行/25KB、5K重读与skill配额、AgentCore抽取、OpenAI/Claude API压缩参数等为原文转述，未回核各自版本或接口，不作可执行配置说明。原文ETH Zurich 20/23%成本为LLM生成仓库context文件的两个评测，不是所有外部记忆重载成本；未核论文，暂不采用为量化结论。

### 2. 质疑

- 上下文压缩、卸载、todo与持久记忆均有成本及失效模式。卸载前后须测任务终态、关键约束遗漏、恢复、时效、实际成本和延迟；原始历史保留需符合授权与保留规则，不等于永远保存全部内容。
- 四机制是二手作者分类，不是必需的架构阶梯；各产品默认行为可变。模型评审或针检索不代替完整业务验收。未复跑厂商实验、核AWS/Manus/Chroma/ETH等全部上游或实测当前产品。

### 3. 对标

- [[Context-Engineering]]、[[Agent-Harness]]：入口、活动工作集、状态及恢复分工。
- [[Compaction]]、[[Context-Rot]]、[[Progressive-Disclosure]]：控制信息量并验证可恢复性。
- [[Plan-as-Agent-Checkpoint]]、[[Memory-Architecture]]、[[Agentic-Memory-Dosage]]：目标与长期记忆按实际任务配置，不能用单一阈值或强制todo。
- [[Agentic-Workflow-Token-Efficiency]]：分别核base input、全任务token、实际费用及成功交付。

### 关联概念

- [[Context-Engineering]]
- [[Agent-Harness]]
- [[Context-Rot]]
- [[Compaction]]
- [[Progressive-Disclosure]]
- [[Plan-as-Agent-Checkpoint]]
- [[Memory-Architecture]]
- [[Agentic-Memory-Dosage]]
