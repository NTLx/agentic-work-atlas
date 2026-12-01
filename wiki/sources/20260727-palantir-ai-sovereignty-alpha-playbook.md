---
type: source-summary
title: "AI Sovereignty is Your Alpha: How to Avoid Transferring Your Alpha to a Hosted Model Provider"
canonical_url: "https://blog.palantir.com/ai-sovereignty-is-your-alpha-how-to-avoid-transferring-your-alpha-to-a-hosted-model-provider-774a1b35bf98"
raw_state: full
source_raw:
  - "[[20260727-palantir-ai-sovereignty-alpha-playbook]]"
source_locator: "Palantir 官方博客：§1 Contractually Protect Your Alpha（含 ZDR）、§2 Track and Permit Only Services、§3 Clamp Down on Unilateral Changes、§4 Mitigate Risk of Operational Disruption、Key Takeaways。"
created: 2026-07-30
updated: 2026-11-28
tags:
  - source-summary
  - enterprise-ai
  - ai-sovereignty
evidence_level: low
claim_type: mixed
---

# AI Sovereignty is Your Alpha — Palantir 采购风险检查

> Palantir，2026-07-27。供应商买方治理建议，附非法律意见声明。保留low证据等级：机制候选及合同检查范围，不是供应商普遍不当使用或真实泄露的案例调查。

## 编译摘要

作者将alpha指组织专有知识及工作技艺在AI输入、输出和使用过程中形成的数据资产。提出四类控制：合同限制数据用途及留存；逐服务核覆盖范围与allow-list；控制条款及产品配置变更；维护运营连续性和地区限制。使用数据、保留、训练/改进、访问与再利用是不同事项；处理输入不等于向第三方披露或训练。作者关于通常被提取转售的论述缺独立案例，不作为已证事实。

robust ZDR在§1.1是作者拟定的严格目标：避免持久日志、人审、训练/服务改进，内存仅保留处理请求所需时间。不是业界统一术语或全部任务的必要条件。§2列举beta/特定工具配置、安全或法律例外、文件/图像、缓存、模型方与托管方不同条款、DPA/BAA适用范围、自动升级及认证范围。逐条应结合实际合同及官方功能文档，不认为每家每项均存在、任何例外均违法或任何ZDR标签无效。

## 现行公开文档的实例（2026-11-28）

[Anthropic API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)明确区分Legacy ZDR、HIPAA readiness与beta EFS ZDR；不同云托管模式的数据处理方不同。功能表规定Legacy ZDR下标准Messages API可适用，Agent Skills、code execution、message threads等不适用；Managed Agents有self-hosted例外，且部分符合条件功能仅保留文档规定的技术数据。模型范围亦有限制。Legacy ZDR下调用不合格功能通常不自动阻断；HIPAA安排对许多不合格功能有拒绝机制，但部分客户端工具不阻断且仍不在覆盖范围。法律要求及安全标记可能引起额外留存（文档称被标记内容最长可达2年）。实际组织合同/账户配置是重要依据，不从公开表推断某租户已启用、供应商违反约定或任何功能永久适用。

## 本库综合与验收

按实际数据类别、允许用途、处理方、模型、工具、端点、区域、缓存/日志/文件及留存/删除规则核对有效条款；按需要落实最小权限、版本审查、出站/路由约束、变更告警及合法替代/停止路径。合同、配置、真实运行、异常及退出分别核验。保留服务必要安全控制，误报及业务中断通过批准的申诉、支持或合规替代处理，不建议关闭或规避安全机制。条款冻结、通知、责任及迁移保障为谈判候选；能否取得、法律效力及适用性需专业审查，不强制所有组织拥有相同议价能力。

## 前提与局限性

回核[原文](https://blog.palantir.com/ai-sovereignty-is-your-alpha-how-to-avoid-transferring-your-alpha-to-a-hosted-model-provider-774a1b35bf98) §1–4及Key Takeaways；Anthropic文档仅作具体合同差异实例，未全面核所有供应商、OpenAI所有ZDR端点（当前检索结果未充分展示对应正文）、实际租户、留存或法律条款。无泄露实测、成本效益或安全审计。数据治理与业务连续性同为重要约束，主权可通过不同部署方式实现，不等于单一物理位置或绝对无风险。不改原Raw/index或实际政策。

## 关联概念

- [[Alpha-Transfer]]、[[Reverse-Information-Paradox]]、[[Moats-in-AI-Era]]
- [[Zero-PHI-Policy]]、[[Policy-as-Code-for-Agent-Governance]]
- [[Exit-Sovereignty]]、[[Hardware-Sovereignty]]、[[Tacit-Knowledge-Lock-In]]

## 原文恢复（2026-12-01）

由历史 Git 提交 `8d175cf80497f2f8d42c56d180e4e93ee0141cd9^` 恢复既有 Raw；正文 SHA-256 与原 Registry 一致（`12978d42efd6ccb039476c4718fcc08de05395ac6a5bb626fcd356a1189ce614`）。历史未恢复说明保留为当时状态；本次不改变编译判断。
