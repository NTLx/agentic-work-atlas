---
type: entity
title: Golden Case
aliases:
  - Golden Case
  - 黄金用例
  - AI 黄金用例
definition: "真实任务中有可核验价值、值得探索复用的AI应用模式；局部价值与目标环境可迁移性须分别验证。"
created: 2026-05-22
updated: 2026-11-28
tags:
  - AI-adoption
  - enterprise
  - workflow
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Forward-Deployed-Engineer]]"
  - "[[Deployment-Product-Flywheel]]"
  - "[[AI-Native-Product-Operating-System]]"
  - "[[Problem-Solution-Fit]]"
  - "[[Product-Market-Fit]]"
  - "[[Integration-Wall]]"
  - "[[AI-Ready-Organization]]"
  - "[[Machine-Readable-Processes]]"
source_raw:
  - "[[当我们谈论 FDE 时，我们在谈论什么？]]"
---

# Golden Case（黄金用例）

> [!definition] 定义
> 本库沿用yan5xu提出的用例发现概念：在真实任务中有可核验价值、值得探索复用的AI应用模式。已验证局部价值与可扩散性是不同结论，不要求FDE身份、全面流程重写或永久有效。

## 关键数据点

- [[当我们谈论 FDE 时，我们在谈论什么？]]（2026-05-21）将价值发现、现场解决问题和能力回流作为产品化FDE的目标；第10个与第1个客户的投入比较为启发式，不是已观察到的学习曲线或可比客户实验。
- [Stripe FDA岗位](https://stripe.com/careers/listing/forward-deployed-ai-accelerator-marketing/8406140?gh_jid=8406140)描述每位Accelerator对应25–45名营销人员，发现现有高价值用法、开发工具、辅导、文档化及跨群体复用；将持续改变工作流及从AI开始的程度列为目标。岗位允许办公室或远程方式。不是已达到的覆盖、收益、持续性或全员AI-first必要性的实证。
- [[Forward-Deployed-Engineer]]第56轮核对OpenAI 2026-10-22厂商案例：共用Codex harness移除约90%各项目定制代码，某次首团队两个月、第二团队一天；不同任务与环境不构成匹配对照，不等于全部部署成本下降90%。[[AI-Factory]]第63轮的P&G业务结果是企业自报，不能直接认定已满足下表所有条件。
- [Flybridge](https://www.flybridge.com/ideas/the-bow/why-95-of-startups-get-the-forward-deployed-engineer-role-completely-wrong)以复杂问题、合同扩展潜力、产品化及模块平台作为初创公司选择FDE的条件；95%为标题观点，成本和合同门槛为投资者经验，非行业抽样结果。

## 识别、验收与迁移（本库综合）

| 阶段 | 判据 |
|---|---|
| 候选 | 真实需求及责任人、风险与现有流程、可测目标；高频或高价值，既有人工workaround是有用信号而非必要条件 |
| 局部验证 | 明确同任务基线、实际结果、失败与人工补救、全成本、必要授权及可恢复性；局部小改也可有真实净收益 |
| 复用候选 | 区分通用机制和客户专有资料、版本、许可、权限、数据语义及依赖；不复制敏感经验 |
| 目标环境验收 | 以目标用户及实际工作流重新检验收益、正常成功、关键错误、交接、运维和恢复；保留不适用或应停止情形 |
| 持续复验 | 记录后续使用和效果，随模型、业务、法规、成本变化修订、撤回或退役 |

推广单位可以是文档、Skill、模板、程序或共用平台；先复用现有能力，不因个案成功强制抽象或增加服务。对比部署effort须控制任务范围、环境及质量，包含审查、集成、支持和后续维护，不能仅比较首轮实现时间。客户不能外带的知识不应进入跨客户模板；授权复用与产品反馈可同时发生。

## 前提与局限性

2026-11-28回读yan5xu本地Raw L1–369、Stripe职位、Flybridge原文；原微信不可达，未检查配图、所有引用、Stripe实际推广日志或匹配收益。OpenAI/P&G沿56/63轮回核，不重复计数。Golden Case为启发式而非经验证的六条件定义；未证明业务模式、FDE计费、现场常驻与真实价值有单因果。未验证实际案例迁移或创建新流程。

## 关联概念

- [[Forward-Deployed-Engineer]]、[[Deployment-Product-Flywheel]] — 交付与复用。
- [[Problem-Solution-Fit]]、[[Product-Market-Fit]] — 需求与可持续价值。
- [[Integration-Wall]]、[[AI-Ready-Organization]]、[[Machine-Readable-Processes]] — 目标环境条件。
- [[Validation-Pipeline]]、[[Skills-as-Products]] — 验收及资产维护。
