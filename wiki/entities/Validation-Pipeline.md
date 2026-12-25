---
type: entity
title: Validation Pipeline
aliases:
  - Validation Pipeline
  - 验证管线
  - No Mistakes Pipeline
definition: "把需求、实现、审查、测试、发布及生产反馈连接为有明确验收条件、独立检查、版本绑定与真实终态证据的交付过程。"
created: 2026-06-22
updated: 2026-12-25
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - verification
  - code-review
related_entities:
  - "[[Agent-Verification]]"
  - "[[Agent-PR-Review]]"
  - "[[Agentic-Engineering]]"
  - "[[Captain-Mindset]]"
  - "[[Adversarial-Distillation]]"
source_raw:
  - "[[20261224-latentspace-greptile-daksh-gupta]]"
  - "[[20260620-l8-principal-agentic-workflow]]"
  - "[[20260914-iouri-khramtsov-ai-code-quality]]"
---

# Validation Pipeline（验证管线）

> [!definition] 定义
> 将需求、实现、变更审查、运行测试、发布及生产反馈连接为可验证的交付过程。No Mistakes是作者的一种实现；不要求固定工具、人类不看diff或所有任务都以PR为终点。

## Greptile：将验证器视为软件工厂的独立 Gate（2026-12）

[[20261224-latentspace-greptile-daksh-gupta]]（05:23–11:58、40:44–44:08、49:39–53:06、58:51–63:06、73:28–79:02）提出 Reviewer 独立于 Writer、同时验证既有用户合同未被破坏、未来风险未升高、作者意图已实现。Greptile 自称把代码库理解缓存为跨文件/类/服务关系图减少重复推理，但这些语义缓存必须绑定实际 revision、验证未过期，不能替代行为测试。评测重视真实严重缺陷的 Recall、无效 finding 的 Precision、时延、单个真实完成结果的成本；固定风险子集与独立标签是对照前提。

**本库综合**：受信需求与验收标准不来自待验代码或自我解释；Reviewer、自动修复器与代码托管 Gate 的权限分离不等于错误互不相关。合并结果绑定当次 commit/制品、CI/安全测试及策略，关键动作由资源端门禁强制。厂商 [Validation Bench](https://validationbench.com/) 的 69.8% 严重/关键缺陷检出属于 **Greptile 自建基准的自报结果**，不说明银行支付流程等高风险变更已达自动放行要求。Review→修复→复审可重复，但必须限制循环成本并防止 CI gaming。

## No Mistakes历史实现

[[20260620-l8-principal-agentic-workflow]]中Kun Chen描述：建分支/commit→独立worktree→分析会话意图→基于最新main rebase→新上下文审查→E2E及记录证据→相关文档→lint→push及PR→持续处理CI/冲突。低风险时作者选择少看diff，高风险进一步复核，最终需其判断。Worktree分离文件目录，不隔离凭据、网络、仓库元数据或共享服务；rebase或自动修复后必须重新绑定版本及验收。PR合并和生产发布是不同状态。

## 生命周期控制

| 阶段 | 核验重点 |
|---|---|
| 需求与设计 | 目标、限制、可判定验收、反例及不变量 |
| 实现前后 | 真实故障复现、需求导出的测试、单元/集成/属性/差分/E2E等适用检查 |
| 变更审查 | 按风险选取静态规则、语义审查和独立专家；保护oracle、验证器与审批条件 |
| 发布 | 绑定实际commit/制品、环境及配置；验证授权、兼容、灰度及恢复 |
| 生产 | 可操作监测、真实用户/业务终态、事故分诊、修复与复验 |

[[20260914-iouri-khramtsov-ai-code-quality]]将实践分为需求审查、单元测试、人工测试、E2E、专项AI检查、PR review和生产监测七层。先写测试有助绑定需求，不保证oracle独立；>95% coverage是作者目标而非可靠性证明，E2E也有覆盖缺口。不同模型可能共享错误需求和盲点。

## 关键数据点

- Kun Chen自报日常交付40–50项变更（转录单位不明确，Raw头注称commit），非独立测量或管线的因果效果。
- Iouri Khramtsov自报个人产出约2–3倍（原文开头写2-2x，正文明确2-3x），额外AI质量检查估计5–15分钟，无独立任务分母、缺陷率或总成本对照。
- [[20261015-meta-forum-ai-native-engineering]]：每项已发布结果仍有工程师签核；八周达到核心功能对齐、某次内存与page faults约减半为不同的团队自报指标。
- [Claude Code团队2026-11-16验证文章](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)自报约90%代码由Claude编写并review；39条可靠性检查通常按diff触发其中3–10条，检查持续失败3轮升级给人。候选规则来自至少两次PR中的可识别模式，3个Agent尝试反证后由人审批；另一路复放3个bug finder、至少2个识别才视为可检出的历史缺陷。以上是局部策略，并非普适阈值或独立安全保证。

## 验证器的验证（本库综合）

将发布门禁与被判定变更隔离，受保护分支的REVIEW.md、独立规则与必要资源端授权不能由待验对象随意降级。绑定实际SHA、制品与配置，旧通过证据不自动覆盖新版本。以真实历史事故、拒绝变更和大小匹配的稳定变更评估漏报、误报及重要性，分离调优集与冻结集，并观察原始发现到最终评论的召回损失。差分测试基线可能有历史错误，属性测试依赖不变量，E2E依赖环境和断言；不能互相替代。

Claude Code文中commit gate的off/observe/enforce包含例外（解释未验证、同会话阻止两次后放行下一次）；因此不能当成不可绕过的安全门禁，也不能直接用于不可逆生产操作。新规则observe只能在现有必要控制继续生效且不产生未授权副作用时使用。规则或测试退役需明确影响及审批，不能让待验变更自行删测试以通过。证据含输入、预期、实际结果、版本及未覆盖范围；不能把截图/日志、模型判分或lint单独当作完整正确性证明。

## 前提与局限性

2026-11-28回核第56轮L8原转录、Iouri canonical、Meta Forum及Claude Code验证文章；未运行其管线、独立重现性能或完整验证器评测，新文仅作补充证据未晋升Raw。按任务风险、现有基础设施、验证成本与真实效果配置，不强制No Mistakes、E2E优先于所有单元测试或所有PR相同review。PR持续监控需预算、停止条件、权限和冲突处理。本轮未改变Wiki验证工具或生产系统。

## 关联概念

- [[Agent-Verification]]、[[Agent-PR-Review]] — 任务及PR验收。
- [[Captain-Mindset]]、[[AI-Native-Engineering-Org]] — 委派与责任。
- [[Secure-Paved-Path]]、[[Operational-Responsibility]] — 安全门禁与运行反馈。
- [[Skill-Chains]]、[[Adversarial-Distillation]] — 候选检查和学习机制。
