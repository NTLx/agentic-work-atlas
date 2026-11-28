---
type: entity
title: Deployment-Product Flywheel
aliases:
  - Deployment-Product Flywheel
  - 部署-产品飞轮
  - FDE 飞轮
definition: "将已验证局部部署中可合法复用的机制沉淀为共用产品能力，使相近任务可能减少重复工程；实际复用及净收益须独立验证。"
created: 2026-05-22
updated: 2026-11-28
tags:
  - AI-deployment
  - product-management
  - enterprise
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Forward-Deployed-Engineer]]"
  - "[[Golden-Case]]"
  - "[[Integration-Wall]]"
  - "[[AI-Ready-Organization]]"
  - "[[Ontology]]"
  - "[[Evaluation-Set]]"
  - "[[Tacit-Knowledge-Lock-In]]"
source_raw:
  - "[[当我们谈论 FDE 时，我们在谈论什么？]]"
  - "[[Forward Deployed Engineer：AI 时代的新宠岗位，到底干什么？]]"
  - "[[The Return of the Deployment Company]]"
  - "[[20260730-palantir-ontology-connecting-agents-to-decisions]]"
  - "[[20260901-openai-ai-native-company-workflows]]"
---

# Deployment-Product Flywheel（部署-产品飞轮）

> [!definition] 定义
> 将已验证的局部部署经验中可合法复用的机制沉淀为共用产品能力，使相近任务可能减少重复工程。局部成功、共用能力形成、下一次真实复用与净经济收益须分别验证。

## 关键数据点

- [[当我们谈论 FDE 时，我们在谈论什么？]]第64轮：gravel road→paved road、首/第十客户投入比较为作者启发式，非可比样本或固定学习曲线。产品化有额外维护和验证成本，单次交付也可有价值。
- [[Forward-Deployed-Engineer]]第56轮：OpenAI 2026-10-22自报共用Codex harness使每项目约90% bespoke code可移除，某用例第一团队两个月、第二团队一天；范围与环境未匹配，不是全部部署平均周期或90%成本降幅。[[The-OpenAI-Deployment-Company]]的build/prove/generalize是厂商方法，不证明全面成效。
- [[20260730-palantir-ontology-connecting-agents-to-decisions]]（2026-04-28）提出data/logic/action/security及decision lineage：决策时的上下文、选项、数据版本、应用与行动记录可供组织学习、提炼提示原则或训练；训练用途为设计设想，非已实现自动完整记录、供应商自动获得客户语料或收益实证。Onyx为虚构示例。外部系统写回不享有Ontology内部事务全部保证，详见来源页当前官方合同。
- [[20260901-openai-ai-native-company-workflows]]既有编译描述Basis onboarding skill、Clay workspace/subagent、Exa测试与人工审核的内部复用；本轮未重核原文，不新增核销。内部经验复用不直接证明跨客户产品化。

## 复用合同（本库综合）

1. 核对局部任务结果、约束与失败，记录实际版本、来源及可复现条件。
2. 识别其他目标环境共享问题；明确专有资产、许可、授权和不可迁移依赖。不能从日志存在推断可用于训练或跨客户复用。
3. 选择已有功能、文档、Skill、组件或产品化；不为抽象而抽象。保护评测及适用边界，实际验证目标环境。
4. 比较范围、质量、权限、异常与恢复条件相近的后续部署的时间、成本、人工、维护及业务结果；记录产品化投入，观察复用率与失败，不以代码行、客户数或平台采纳单独推断复利。
5. 按需要修改、撤回或退役；客户能够实际接管与供应商通用能力积累可以同时发生。

决策语料的来源、权限、保留及再利用目的应区分。记录成功决策并不意味着该决策正确，已观察结果也不自动给出反事实；候选规则/训练数据须校准、去偏、独立验证并保持审批与撤销能力。

## 前提与局限性

2026-11-28回核Palantir原文及Foundry事务、测试和分支文档，OpenAI公告/站点，其他已核资料沿56/64轮；未取得真实客户日志、迁移演练、独立成本及收益对照。飞轮为候选机制，不是必然正反馈或每个项目需平台团队。Git式版本控制不等同跨系统原子动作或自动回滚。未改变实际产品、权限或学习流程。

## 关联概念

- [[Forward-Deployed-Engineer]]、[[Golden-Case]]、[[Integration-Wall]]
- [[AI-Ready-Organization]]、[[Ontology]]、[[Evaluation-Set]]
- [[Tacit-Knowledge-Lock-In]]、[[Alpha-Transfer]]、[[Validation-Pipeline]]
