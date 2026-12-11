---
type: entity
title: Software Development Autonomy Levels
aliases:
  - Software Development Autonomy Levels
  - 软件开发自治分级
  - 三级自治框架
definition: "Berkeley RDI等提出的研究性分类法，按软件生命周期设计实现、测试部署、需求定义等阶段的实际责任归属划分Code/Pipeline/Demand Autonomy；并非认证或统一可靠性等级。"
created: 2026-07-28
updated: 2026-12-11
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - verification
related_entities:
  - "[[AI-Autonomy]]"
  - "[[Agent-Verification]]"
  - "[[Reward-Hacking]]"
  - "[[Agentic-Engineering]]"
  - "[[Context-Engineering]]"
  - "[[Task-Horizon]]"
  - "[[Shared-Memory-Contamination]]"
source_raw:
  - "[[20261120-runway-software-factory]]"
  - "[[20260726-berkeley-auto-software-dev]]"
  - "[[20260708-towards-autonomous-software-dev.pdf]]"
---

# Software Development Autonomy Levels（软件开发自治分级）

> [!definition] 定义
> Berkeley RDI等在2026年position paper中提出的研究性分类，按SDLC阶段实际责任从人向AI转移的范围区分Code、Pipeline及Demand Autonomy。它是描述职责及保障缺口的词汇，不是认证、法律责任判定或统一能力分数。

## 关键数据点

- [[20260726-berkeley-auto-software-dev]]、[[20260708-towards-autonomous-software-dev]] 第93轮核原博客与38页PDF核心章节；同作者研究线非独立复现。三级定义：

| 级别 | AI负责 | 人保留 |
|---|---|---|
| I Code | 设计、实现及完整PR | 需求、PR审查、测试/安全监督、部署门 |
| II Pipeline | 设计、实现、测试、审计、部署 | 高层需求及实际行为验收 |
| III Demand | 再增加需求识别、持续演化 | 初始使命约束（论文理想型） |

- 规格粒度、时间自治、监督方式为横切维度。同级可从单ticket到多周期；弱规格可让低级系统面对高级挑战，但不自动转移授权。作者认为II的充分规格及可信无人中间验证尚不能普遍规模化，是研究判断而非全行业统计。长期维护为论文主要范围，一次性脚本也有副作用及意图错位风险。
- Level-skipping：名义人审而实际不检查、自动部署或需求触发超出已有保障；作者建议level gating。实际责任、执行权限、验收及法律责任分别判断。没有必要将所有工作逐级升级。
- §3.4：generator与测试可共同错误，独立verifier也可能互不理解或共同适应错误。并非所有自编测试无效、跨模型必独立或必须人工逐行检查。产物验收与生成过程审计互补。
- [EvoClaw v1](https://arxiv.org/html/2603.13428v1) 第93轮核§4–5/Table2：98依赖里程碑、外部规划、累积工作区、隔离快照评估。15配置中连续最佳综合Score 38.03%（Opus4.6+OpenHands，Resolve 8.46%），最高Resolve 13.37%（Gemini3Pro+Gemini CLI，Score24.25%）。独立设置Score>80%是论文报告，不是解决率80→38或时间翻倍衰减定律。尚未评价III需求自主，未复跑。
- PDF转引Vericoding Dafny约82%、Lean27%、Verus44%及NL描述增益小；本轮未查该原实验，保留为待核线索，不证明语言难度或上下文无用。MAST、SWE-CI与其他实证原研究亦待分别核验。16并行Claude、低于2万美元C编译器为Anthropic Carlini演示转引，非Cursor自引及全成本。
- 规格提炼、动态软件、审计行业及团队变化是六项结构预测及十个前瞻命题，不是已发生或必然。长期人机合作及scaling为作者列出的其他观点，均未被框架本身实证排除。

## Runway Software Factory：Pipeline Autonomy 的阶段性生产案例（2026-11）

[[20261120-runway-software-factory]] 展示了自治权如何从 Code Autonomy 逐站扩展到 Pipeline Autonomy：

| 流水线阶段 | 对应自治范围 | 人类仍保留的责任 |
|---|---|---|
| Agent 写代码、修 CI | Code Autonomy | 需求、目标与验收 |
| AI Reviewer、低风险审批 | Pipeline Autonomy 的 review / approval 子集 | 高风险与关键代码审批、策略定义 |
| 浏览器 QA、主干告警修复 | Pipeline Autonomy 的测试与运维子集 | 产品不变量、异常升级与发布策略 |
| Coordinator 分派任务、排序合并 | 更广的流水线协调 | 目标优先级、架构与例外裁决 |

该案例没有证明 Demand Autonomy：决定构建什么仍是上游人类判断。它更适合说明“在清晰规格、可观察状态和独立验收存在时，流水线中的部分执行权可以转移”，而不是把 Agent PR 占比当作自治等级。

Runway 自报 Cloud Agent 合并 PR 占比从 6 月 0.1% 增至 10 月 38%，首次审批等待中位数从 2 小时以上降至约 5 分钟；同时保留只读 shadow mode、精确 commit 门禁、风险分层、人类审批、幂等动作、策略升级和回滚。它说明自治范围扩大必须伴随验证和恢复能力，而不是只增加模型权限。

**证据边界**：公司自报的 PR、审批、QA 和告警指标没有外部复现；不同指标的分母与风险结构不同，不能合并为单一自治率，也不能直接外推到不同代码库与组织。

## 前提与局限性

| 准入问题 | 候选验收（本库综合） |
|---|---|
| 范围与意图 | 任务、规格、授权、业务不变量、例外及责任方 |
| I级交付 | 实际diff、测试、独立审查及部署准入 |
| II级流水线 | 独立oracle、失败/副作用、权限、外部终态、恢复及持续回归 |
| III级需求 | 候选需求与使命匹配、资源及风险预算、冲突和独立变更门 |
| 横切时间 | 多阶段实际状态、接手、累计回归及长期维护 |

- 分级仅描述实际委派；强模型、长运行、低人工确认数不自动证明可靠自治。验证独立性取决于目标、数据、证据、权限与判定，而非角色数量或模型家族。按任务风险、可逆性和实际质量选择最小必要机制。
- 未核完整引用、现行监管期限及法律责任、真实部署或重现实验；法律须按法域事实与最新条文另核。保留medium/mixed。删除无证据作者利益动机、固定结构瓶颈和永久人类优势的推论。

## 关联概念

- [[AI-Autonomy]]、[[Coding-Agents]] — 委派与实际执行。
- [[Task-Horizon]]、[[SWE-Bench]] — 能力测量与连续维护。
- [[Agent-Verification]]、[[Reward-Hacking]]、[[Custom-Policy-Guardrails]] — 独立准入与意图。
- [[Context-Engineering]]、[[Shared-Memory-Contamination]] — 资产与状态。
