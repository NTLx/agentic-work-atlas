---
type: entity
title: Show and Tell Adoption
aliases:
  - Show-and-Tell Adoption
  - Show and Tell
  - Self-Organized Adoption
  - 演示式自组织采纳
definition: "通过真实成果演示、可复用步骤分享与同事协作促进AI工具采用的候选机制；推广效果及权限边界需实际验证。"
created: 2026-08-20
updated: 2026-11-28
tags:
  - organization
  - culture
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Human-Agent-Teams]]"
  - "[[Conversation-as-Knowledge-Base]]"
  - "[[AI-Adoption-Barbell]]"
  - "[[Slop-Proxy]]"
  - [[Capability-Overhang]]
source_raw:
  - "[[20260820-slack-human-agent-teams]]"
---

# Show and Tell Adoption（演示式自组织采纳）

> [!definition] 定义
> 通过展示真实工作成果、分享可复用步骤及同事协作降低新工具采用障碍的推广方式。Slack CPO将其描述为内部自组织实践；不是所有推广都应排除培训、管理协调或必要安全规则。

## 关键数据点

[[20260820-slack-human-agent-teams]]（2026-08-19 Anthropic访谈）：
- Salesforce公司内部How I Slackbot频道分享技能、调试及工作技巧，受访者估计数千成员；会员数非实际活跃、成功复用率或业务成效。
- Slack一位PM获得DevEx负责人帮助，写canvas展示操作及过程，其他PM复用格式；团队自行组织workshop和Git仓库。原文没有对照或采用前后成功率，不能证明write-up普遍优于培训，也并非完全无组织支持。
- 作者强调价值应能被使用者感知，活动指标只能作pulse check；不表示业务结果不可度量或不能制定安全要求。

## 候选实施方式（本库综合）

选择有真实业务任务与可验证结果的示例，记录目标、输入范围、实际输出及效果、依赖、权限、版本、失败条件和适用边界；同事在获授权范围复用，记录复现与反馈，确认收益后才扩大。允许培训、专家支持、直接改善产品入口或后台集成等其他路径。共享以适当范围为前提，涉及客户、人员、秘密或内部策略应脱敏或限制访问；不能为演示而扩大原始授权。

用实际复用、任务成功、质量、时间、返工、维护与风险评估，不以展示数量、点赞、频道成员或Token消耗为绩效。未经核验的展示作为候选经验而非强制Skill；失败示例及不适用条件也可有价值。

## 前提与局限性

2026-11-28回读本地Raw L1–109及此前已核编译页；未取得独立采用数据、现场复现实验或用户反馈样本。案例有选择及厂商利益相关，不能推断所有组织传播效果、[[AI-Adoption-Barbell]]某个20%人群的迁移率或永久分层。按实际组织心理安全、时间、权限、角色及任务选择推广方式，必要合规流程可以与自愿演示并存。不创建实际频道、培训政策或新自动化。

## 关联概念

- [[Human-Agent-Teams]]、[[Conversation-as-Knowledge-Base]] — 协作和经验。
- [[AI-Adoption-Barbell]]、[[Agent-Adoption-Curve]] — 采用观察。
- [[Slop-Proxy]]、[[Goodharts-Law]] — 展示及代理指标。
- [[Skills-as-Products]]、[[Lessons-MD-Self-Improvement]] — 可验证复用。
