---
type: entity
title: Input-Output-Outcome
aliases:
  - Input Output Outcome
definition: "按任务边界区分投入资源、工作活动、交付产物与实际结果的价值评估框架；产出不自动等于可归因的结果。"
created: 2026-05-11
updated: 2026-12-14
evidence_level: medium
claim_type: mixed
tags:
  - business
  - ai-labor
related_entities:
  - "[[PM-in-AI-Era]]"
  - "[[Product-Market-Fit]]"
  - "[[Problem-Solution-Fit]]"
  - "[[Knowledge-Work]]"
  - "[[Allocation-Economy]]"
  - "[[AI-Capability-Gap]]"
  - "[[Alignment-Tax]]"
  - "[[Organizational-Shape-Moat]]"
  - "[[AI-Ready-Organization]]"
source_raw:
  - "[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]"
  - "[[The layoffs will continue till we learn to use AI]]"
---

# Input-Output-Outcome（输入-输出-结果）

> [!definition] 定义
> 按任务边界区分投入资源、工作活动、交付产物与实际结果的价值评估框架。交付有价值不等于影响已发生，观察到影响也不等于归因成立。

## 关键数据点

- [[The layoffs will continue till we learn to use AI]]（Arnav Gupta 2026-05-06）本地完整Raw：把产品公司的code视为input、feature为output、用户付费为outcome；是针对特定价值链的比喻，不是通用会计分类。
- 原文90–100% AI代码、PR/diff 2–5倍、每天100M token/`$100`/人及年`$30k`都是作者观察或假设，没有样本、账单、价格结构或归因设计。年`$30k`隐含每月25个计费日、每年300天；并非行业均值或当前价格。裁员抵消Token成本、减少协调节点是作者解释假设，不能从支出与裁员共现识别因果。
- 原文销售36% faster、5%销售额费率为虚构例子；速度提升和周期缩短口径不同，作者63天、57额外订单的换算未经验证。撤回旧页用其作现实收益/报价依据；按实际成交、产能及定价数据评估。
- [OECD 2024-10-06 Results chain](https://www.oecd.org/en/publications/development-co-operation-tips-tools-insights-practices_be69e0cf-en/managing-for-sustainable-development-results_8e326a5d-en.html) 区分inputs、activities、outputs、outcomes、impacts，并重视环节间关系及学习。此为发展项目管理框架，对AI工作是迁移应用，非AI ROI实证。

## 产品价值交换：Output → Outcome → Impact（2026-12）

[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L176–212）补充了一个产品视角的三层区分，与本页的完整投入—活动—产出—结果—影响链互补：

| 层次 | 含义 | 示例 | 验收问题 |
|---|---|---|---|
| **Output** | 团队交付了什么 | 功能、页面、Agent、版本 | 是否按约定交付？ |
| **Outcome** | 用户实际获得什么收益 | 更快完成任务、减少错误、解决原本无法完成的问题 | 目标用户是否真的受益？ |
| **Impact** | 组织由此获得什么长期价值 | 收入、留存、成本改善、使命推进、持续经营能力 | 用户价值是否转化为组织价值，且能否合理归因？ |

Jeff 强调 Impact 往往滞后于用户 Outcome。用户先看到、尝试、实际使用、持续使用并愿意推荐，组织才有机会取得持续价值；这条行为链可帮助识别触达、激活、采用、留存和推荐环节，但不是固定漏斗，也不证明某一环节导致了收入。

**边界**：用户受益不会自动保证组织取得商业回报，定价、渠道、竞争、实施成本和时间窗仍会影响结果；反过来，短期收入也不必然证明用户获得可持续收益。产品三分法不应与 OECD 的投入—活动—产出—结果—影响术语层级混为一谈。

## 前提与局限性

| 层级 | AI工程示例（依任务边界） | 核验 |
|---|---|---|
| Input | token、人员时间、工具费用 | 实际计费与资源 |
| Activity | 调用、生成、评审、部署 | 工作记录及处理时间 |
| Output | 通过验收的补丁、功能、报告 | 行为合同与终态 |
| Outcome | 用户实际采用、流程耗时、质量或风险变化 | 匹配基线及观察窗口 |
| Impact | 长期净收益、韧性与负外部性 | 独立跟踪、归因和完整成本 |

- 代码可以是某阶段输出、下一阶段输入；内部自动化、科研、咨询或开源项目同样可使用此框架，不局限收入或软件产品。按任务目标定义结果，不强行货币化。
- 预先定义目标、基线、时间窗与反事实或合理比较；记录失败、回滚、返工、审核与维护。用每次成功验收的成本及后续结果分别判断，不将相关性当因果ROI。
- 使用量、提交量与已发布数量都可用于运营诊断，但不是价值替代；对长期基础设施、风险降低与探索按适当周期评估。按真实计费合同区分用量、订阅及结果付费，不用定价方式直接判断价值。
- 未核作者企业账单、裁员数据或行业估算；外部框架仅补充定义，非统一实证。

## 关联概念

- [[Goodharts-Law]]、[[Alignment-Tax]]、[[AI-Capability-Gap]] — 指标、协调及任务转换。
- [[Knowledge-Work]]、[[Allocation-Economy]]、[[Organizational-Shape-Moat]]、[[AI-Ready-Organization]] — 组织价值评估。
