---
type: source-summary
title: "How six teams evaluate new models"
canonical_url: "https://claude.com/resources/articles/how-teams-evaluate-new-models"
author: "Sara Mote"
published: 2026-12-17
created: 2027-01-02
updated: 2027-01-02
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - model-evaluation
  - agent-evaluation
  - inference-cost
source_locator:
  - "Build your eval from real work：Rogo 与 Walleye Capital"
  - "Re-test every effort level：Optiver、Deloitte、Factory"
  - "Score more than pass or fail：Box 与 Deloitte"
  - "Check the eval, not just the model：Optiver 与 Rogo"
---

# Anthropic：六支团队如何评测新模型——从真实工作到成本质量前沿

## 核心方法

Anthropic 汇总 Optiver、Rogo、Deloitte、Walleye Capital、Factory 和 Box 的实践，提出四项共同做法：从真实工作建立 Eval；新模型到来时重新扫描所有 effort level；除准确率外评估成本、延迟和重复性；持续审查 Eval 本身并在基准饱和后更新题目。

这些实践的重点不是寻找一个跨任务的“最佳模型排行榜”，而是为具体工作确定可接受质量、最低成本配置和可靠性边界。

## 六家团队的实践

- **Rogo**：BigFinance Bench 包含 928 个开放式金融研究任务，由 52 名金融专业人员撰写 15,656 条评分标准，并由 12 名高级 Reviewer 独立审查。平均每题约 17 项加权标准，评价来源选择、金融概念运用和分析严谨性，而不仅是最终数字。
- **Walleye Capital**：在真实代码仓库、真实市场数据和实际工作环境中测试数据分析、Alpha 建模和投资组合优化，用于确定哪些步骤可委托、哪些需要人类紧密参与。
- **Optiver**：在交易实习生考试的 88 道题上，每个 effort level 对模型重复五次。文章报告 Opus 5.5 medium 得分 75.7%，高于 Opus 5 extra-high 的 75.0%，且输出 Token 少 53%；在 Agentic Coding Suite 中，Opus 5.5 在相同 high effort 下达到相近判定质量，Agent turn 少 31%、输出 Token 少 21%。
- **Deloitte**：按代码审查与业务分析设置质量标准，寻找持续满足标准的最低 effort；同时统计人工复核和返工时间，避免只看模型价格。
- **Factory**：内部评测发现 Opus 5.5 medium 与 Opus 5 high 质量相当，输出 Token 少 20–25%，因此调整默认配置。
- **Box**：用专家设计的加权 Rubric 评估交付物，记录 Token、成本、完成时间和工具调用，并跨重复运行测量一致性；Rubric 还包含对无依据自信陈述的惩罚。

Deloitte 还强调同时统计缺陷漏报与误报：只奖励发现 Bug 会鼓励过度报警，只惩罚误报则可能奖励沉默。

## Eval 本身也需要治理

Optiver 的市场数据测试包含纳秒级时间戳，模型若将其转为普通浮点数会引入精度损失。文章称 Opus 5.5 识别出异常规律、回查原始时间戳并重新计算，获得 96.3% 分数，高于 Opus 5 的 93.2%，同时输出 Token 少 39%。随着模型能够解决原先最难的失败案例，Optiver 计划提升题目难度；Rogo 也会退役所有模型都能通过的任务，并加入新能力题。

因此 Eval 是需要持续维护的产品，而非一次性基准报告。固定题集若长期不变，可能在模型能力提升后失去区分力。

## 与既有知识的关系

本文直接补强 [[Evaluation-Integrity]]、[[Verifiable-Agent-Engineering]] 和 [[Agent-Verification]]。它与 [[20260507-zhang-harness-aware-agent-evaluation]] 的共同点是：评测必须与真实工作、运行环境和 Harness 绑定；单看模型分数不足以推断端到端交付质量。

## 批判与边界

这是一篇 Anthropic 汇编的客户案例，六家团队的任务、模型版本、评分方式、工具环境和统计口径并不统一，不能把各处数字横向排名或视为独立复现实验。文中多项 Opus 5.5 对 Opus 5 的比较属于客户内部评测或厂商转述，无法仅凭文章排除任务集、模型配置和 Harness 变化的影响。

**综合判断**：模型升级后应重新评估“质量—成本—延迟—方差”前沿，而不是默认沿用旧 effort 或一味选择最高档。评测要覆盖真实输入、过程证据、错误类型和重复运行；当基准饱和时应更新问题，但保留历史版本以便追踪能力变化。
