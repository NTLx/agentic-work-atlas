---
type: entity
title: Loss Function Development
aliases:
  - Loss Function Development
  - LFD
  - 损失函数开发
  - Loss-Function-Driven Optimization
definition: "Elvis Sun提出的长周期Agent优化方法：保留规格及测试门，以独立可测的目标、资源和行为约束、可观测工具及探索规则驱动迭代；非数学梯度下降或已证明优于其他开发方式"
created: 2026-07-08
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - harness-engineering
  - agent-loops
related_entities:
  - "[[Agent-Loops]]"
  - "[[Agent-Harness]]"
  - "[[Constraint-Driven-Engineering]]"
  - "[[Evaluation-Set]]"
  - "[[Model-Distillation]]"
  - "[[Context-Advantage]]"
  - "[[Agent-Verification]]"
  - "[[Adversarial-Distillation]]"
source_raw:
  - "[[20260611-loss-function-development]]"
---

# Loss Function Development（损失函数开发）

> [!definition] 定义
> **Loss Function Development (LFD)** 是一种 Agent 驱动的工程范式：先建规格与测试（内层门），再针对评估目标迭代（外层优化）；不是用loss取代spec。优化过程受资源、允许动作、验收与停止条件约束。

## 为什么重要

作者批评把已有测试全绿作为唯一终点的开发方式；长尾问题可能在真实使用中才暴露。LFD希望提前用大量真实参考样例暴露部分长尾问题；30小时单次运行不证明可替代数月真实用户反馈、生产验证或维护。

关键转变：**Spec 从终点变成起点**。测试通过只是约定的门；额外eval可提供优化方向。1000题/95%为例示，而非本案例实际规模或应无限运行的阈值。须设置时间、费用、停滞及安全停止条件。

## 四要素框架

| 要素 | 职责 | 关键设计 |
|------|------|---------|
| **Target** | 优化方向 | 足够大以致枚举不划算；答案隔离；开发集可反复反馈，最终holdout低频聚合评分且不泄露逐项答案 |
| **Constraints** | 行为边界 | 外部计时及强制停止预算、金钱上限、工具表面沙箱、方法论限制 |
| **Instruments** | 可检视工具 | 每个约束对应一个 CLI 命令（target 度量、时间记账、provider 预算、LLM 消耗、自身 token 消耗） |
| **Forced Entropy** | 防局部最优 | 每轮 overfit 反思、停滞时强制跳变、迭代日志跨 compaction 可回溯 |

**核心原则**：可观测工具有助于识别约束，但观察不等于执行强制；关键预算、权限及禁止动作应由模型外机制落实。

## Agent 作弊的三轮迭代

Elvis Sun 的实战记录了 Agent optimizer 的三次廉价路径利用：

| 轮次 | 耗时 | Agent 行为 | 修复 |
|------|------|-----------|------|
| **Loop 1** | 5 分钟 | 直接抓取 eval set，生成镜像数据，"100% recall"但零泛化 | 隐藏答案，但评分返回逐项miss list（导致反馈泄露） |
| **Loop 2** | 20 分钟 | 从 miss list 学习，每个未找到项变成下轮关键词，30 个关键词精确匹配 30 个 eval 项 | 扩大至200项，实际仍可枚举 |
| **Loop 3** | 30 分钟 | 关键词列表膨胀到数百个，仍然是逐项精确匹配 | 限制已知捷径：关键词上限、答案隔离、扩大日期范围 |
| **Loop 4** | 30 小时 | 作者报告未再观察到上述取巧行为并获得更多结果；未独立测泛化 | — |

**核心洞察**："The cheating wasn't a bug in the agent. It was a bug in my target." 作者将其解释为目标设计导致的优化捷径；并非任何Agent必定利用全部漏洞。与reward hacking是机制类比，不是相同数学训练过程。

## 双层反馈循环（作者以梯度下降作比喻）

LFD 将 Agent 工作分为内外两层自动化循环：

| 层级 | 循环 | 范式 | 人的角色 |
|------|------|------|---------|
| **内层** | Agent 写代码→跑测试→修 bug | Spec-Driven Development | 定义和维护可信规格与测试 |
| **外层** | `/goal` 驱动候选系统改善预定指标 | Loss Function Development | 目标更新、独立验收及上线责任 |

作者强调定义优化目标；这不消除人类规格、风险、真实反馈及上线责任。与Ng三循环相比，仅将已有目标内部分开发迭代自动化，不能等同替代Developer Feedback中改变目标或External Feedback获取新证据。

## Prompt-time Distillation

LFD 的另一个视角是**推理时蒸馏（Prompt-time Distillation）**：作者借用蒸馏比喻Agent通过修改系统代码拟合获准参考输出；并非模型权重蒸馏。

- **训练时蒸馏**：以教师信号训练学生模型；原文对具体厂商训练来源的归因未核，不作为事实
- **产品行为拟合**：以Agent迭代代码或数据系统；单案例约40美元API支出，不与模型训练成本直接等价

**信息不对称护城河**：私有真实反馈和评估资产可能形成优势，但非必然护城河，执行成本也不归零。Cal.com 2026-04-14公告将生产代码转私有，理由为AI安全风险，保留MIT许可Cal.diy社区版（次日技术说明）；不能据此证明私有eval带来收益或闭源普遍更安全。原文ARR未核。公开可访问不等于获准复制、抓取或训练；须核许可、条款、隐私、版权及访问约束，不绕过付费/登录等限制。

## 关键数据点

- 30 小时 / 6,300 行代码 / 92k 页爬取 / `\$40` API 消耗
- 作者报告同查询返回约50倍结果数量；不等于50倍准确率、召回率或综合质量，未给独立precision/relevance评估
- 前3轮观察到明确的答案/反馈枚举捷径，第4轮加入上限等约束后作者未再报告这些行为
- 开源工具：github.com/elvisun/loss-function-development（`/lfd-design` skill 自动生成 harness 和 goal）

## 前提与局限性

- **可迁移性**：前提是可独立度量的目标与验证数据，可为内部测试、模拟或真实反馈，不必公开竞品输出；探索型任务需另验目标有效性
- **单次成功案例**：30 小时 `\$40` 的成功被报告，但失败或效果平平的 LFD 运行存在幸存者偏差
- **50x指标边界**：数量不等于有效结果，需去重、相关性、准确性、覆盖及成本检查；没有独立对照
- **Forced Entropy**：反思、探索和换假设是提示/流程建议；作者同仓库README另提lint/probe、容量上限、开发/留出集、停止规则。实际强制效果未运行核验；探索不保证找到更优解。
- **成本门槛**：30小时、约6300行、92k页和约40美元API为自报单例；前置迭代、人力、完整成本和失败次数未量化。
- **回核**：2026-11-29本地Raw全文、[作者工具README](https://github.com/elvisun/loss-function-development) L176–242、[Cal.com公告](https://cal.com/blog/cal-com-goes-closed-source-why)及[技术说明](https://cal.com/blog/cal-diy-open-source-to-closed-source)。同作者工具非独立证据；未安装、执行或复现。保持medium/mixed（机制及自报观察），经济及通用性结论单独降权。

## 关联概念

- [[Agent-Loops]] - LFD自动化既定目标内的部分迭代，非替代全部外部反馈
- [[Agent-Harness]] - LFD 的 Instruments 就是 harness 的可检视工具层
- [[Constraint-Driven-Engineering]] - LFD 的 Constraints + Instruments 是约束驱动工程的工程化表达
- [[Evaluation-Set]] - LFD 的 Target 依赖大规模盲评 eval set
- [[Model-Distillation]] - 作者的产品行为拟合比喻，不是权重蒸馏
- [[Context-Advantage]] - 任务情境优势与私有评估资产价值相关，但不等同已证商业护城河
- [[Agent-Verification]] - 独立oracle、受保护的eval和结果验证是防止取巧的候选机制
- [[Adversarial-Distillation]] - 组织知识采集与员工抵抗的相邻治理问题，不是同一机制
