---
type: entity
title: Skill-Chains
aliases:
  - Skill Chains
  - 技能链
  - Macro Skill
definition: "按任务依赖组合多个可复用技能的执行模式；顺序调用是常见实例，质量、自治与真实交付仍需分别核验。"
created: 2026-06-23
updated: 2026-12-15
evidence_level: medium
claim_type: mixed
tags:
  - skill-engineering
  - agentic-engineering
  - workflow
related_entities:
  - "[[Skill-Internalization]]"
  - "[[Progressive-Disclosure]]"
  - "[[Validation-Pipeline]]"
  - "[[Agent-Loops]]"
  - "[[Thin-Harness-Fat-Skills]]"
  - "[[Agentic-Engineering]]"
  - "[[Skills-as-Products]]"
source_raw:
  - "[[20261125-addy-osmani-claude-ship-guide]]"
  - "[[20260608-become-ai-native-org]]"
  - "[[20260812-github-ai-first-contributors]]"
---

# Skill-Chains（技能链）

## Claude Ship：按消费方分流重复经验（2026-11）

[[20261125-addy-osmani-claude-ship-guide]]（In your repo）区分本地审查上下文 CLAUDE.md、受保护云审查 REVIEW.md、实际运行验证 skill 与 PR 维护 steward skill；本地 watch 读 checkout，云 Steward 读默认分支。不同消费方和信任边界不可混同。重复反馈先确认根因与复用价值，再选最小控制层；可机器判定的约束优先测试/类型/策略，方法性判断留在 Skill。至少两次重复是作者的规则晋升启发式，不排除单次高危问题的即时修复。规则变更需独立批准、回归和移除过时规则；不允许 Skill 修改自身授权。

> [!definition] 定义
> 将多个可复用技能按任务依赖组合成执行流程，LCA将顺序调用的组合称为macro skill。组合可以减少交接操作，但不保证自动发现、执行成功、降低幻觉或提高自治等级。

## LCA案例（2026-06-08）

[[20260608-become-ai-native-org]]本地完整转录相关段L202–228：

| 环节 | 目的及边界 |
|---|---|
| Proposal microsite | 结合获授权的客户上下文形成提案初稿 |
| Copy skill | 调整表达、品牌及语气；不能更改未经核验事实 |
| QA skill | 检查是否过度承诺、声明能否回查原会议及数据；仍可能误判或漏报 |
| 部署与通知 | 生成可访问链接、Slack提示；部署须有适当访问边界 |
| 人工审核及发送 | 受访者明确最终review、send；自动生成不等于无人审批交付 |

原演示以假想Spotify场景，约3–4分钟生成，作者说传统提案可能最多三天；比较未控制输入、团队、交付标准及总成本，不是成交或客户信任增益实证。原型另有hypothesis→build→usability test→feedback synthesis→V2五技能示例（L284–292），演示反馈不是正式生产功能或独立市场验证。

## 关键数据点

- 原文把clear goal、skills、tools、context称为Agent自主工作的四要素，将数天/数周自治当目标状态；不是四项齐备便可稳定自治的充分条件或经过验证的三阶段成熟度模型。
- AutoGPT（[[20260812-github-ai-first-contributors]]）描述按description发现技能、test PR措辞触发、pr-address处理review；是历史实现实例，触发不保证加载或执行。客户端实际注册、权限与技能版本另验；不以模板checkbox替代真实测试。
- [[Skills-as-Products]]第59轮已核通用规范与Google内部治理区别；有无Skill的任务对照、实际激活、适用版本与安全边界，链中各环节与完整链均需适用验收。

## 组合的执行合同（本库综合）

每个阶段明确输入、输出、来源、权限、成功/失败和停止条件；不得把未确认的上游状态当事实，必要时阻断、回查、重新执行或升级。保护QA判据及原始证据，按风险增加独立检查；多个模型可能共享错误，不以最后一个Agent同意当质量保证。发布、发送、真实业务写入与草稿生成分开授权，重试可能重复副作用，需按实际系统验证幂等或恢复。选择单Skill、顺序组合或程序化工作流以真实效用、错误传播、延迟和维护成本决定，不假设链必然优于单技能。

## 前提与局限性

2026-11-28回读本地LCA摘要及转录相关段（L196–228、L248、L284–292），原视频未回放；AutoGPT及规范沿用此前核验。无匹配实验、链式QA漏报/误报、完整任务成本、实际部署或成交数据。不创建新工作流或技能；已有可靠步骤优先复用。

## 关联概念

- [[Skills-as-Products]]、[[Skill-Internalization]]、[[Progressive-Disclosure]] — 生命周期及发现。
- [[Validation-Pipeline]]、[[Agent-Verification]] — 独立证据与真实终态。
- [[Thin-Harness-Fat-Skills]]、[[Agent-Loops]] — 可选编排。
- [[Company-Brain]]、[[Shared-Memory-Contamination]] — 上下文、来源与错误传播。
