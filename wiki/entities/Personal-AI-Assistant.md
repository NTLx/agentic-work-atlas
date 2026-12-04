---
type: entity
title: Personal AI Assistant
aliases:
  - Personal AI Assistant
  - 个人 AI 助理
  - 持续助理
  - Persistent Assistant
definition: "支持个人跨会话或跨任务协作的 AI 助理，可能组合持久记忆、目标、反馈、主动服务与有界执行"
created: 2026-06-06
updated: 2026-12-04
evidence_level: medium
claim_type: mixed
tags:
  - AI-product
  - AI-relations
  - memory-system
related_entities:
  - "[[Dreaming]]"
  - "[[Memory-Architecture]]"
  - "[[OpenAI]]"
  - "[[Claude-Cowork]]"
  - "[[Claude-Code-CLI]]"
  - "[[Context-Engineering]]"
  - "[[Multi-Layer-Memory]]"
  - "[[Memex]]"
  - "[[Exit-Sovereignty]]"
source_raw:
  - "[[20261203-latentspace-grok-bot-1-0]]"
  - "[[20260604-openai-dreaming-memory]]"
  - "[[20261004-lenny-openai-head-chatgpt-new-era]]"
---

# Personal AI Assistant（个人 AI 助理）

> [!definition] 定义
> 面向个人的 AI 助理，可通过持久状态、记忆、用户授权与反馈支持跨会话或跨任务协作。持续性、主动性、执行权限与可用性是不同设计轴，不要求所有助理具有24/7运行或多年记忆，也不预设其成为所有LLM产品的稳态形态。

## 关键数据点

- [[20260604-openai-dreaming-memory]]：2026-06发布的 Dreaming 记忆整理与 summary 管理机制支持跨会话个性化；记忆摘要不是原始来源全集，纠正、不再提及和完全删除不同。现行功能按账号与配置变化。
- [[20261004-lenny-openai-head-chatgpt-new-era]]：Sottiaux 2026-10-04 访谈描述持续 Agent、目标、偏好、后台执行和多客户端协作；承认初始发布并不完善。DevDay 停机提醒为个人自报案例，受访者拒绝让 Dot 自主修复，恰好说明感知、通知与授权处置不同。官方[Dots产品页](https://chatgpt.com/features/dots/)为产品描述，不证明长期可用性、准确记忆、设备覆盖或安全效果。
- Claude Cowork 与 Claude Code 为相邻工作场景，不因共享Agent能力就等同具备永久个人身份和全部跨设备状态。

## Grok Bot 1.0：个人上下文扩展到团队协作（2026-12）

[[20261203-latentspace-grok-bot-1-0]]（6:24–14:35、36:01–44:21）将个人助理的价值从单轮问答扩展为跨应用上下文、会议参与和主动跟进：连接日历、邮件、文档、社交平台等来源后，Bot 可以主动收集相关信息、提醒遗漏事项，并将个人任务交给专业 Agent。共享 Team Bot 又把个人助理带入 Slack、Teams 和会议，成为多人共同使用的协作入口。

**综合判断**：个人助理可同时具备个人和团队场景，但这不意味着个人记忆应默认共享。个人数据、团队知识、共享决策和外部业务状态应按权威来源、主体权限及可见范围分离；主动性要有触发依据、提醒控制、动作授权和退出机制。一个全能助理还是多个专业助理，应由任务边界、数据隔离和管理成本决定。

## 设计与验收维度

| 维度 | 应分别检验 |
|---|---|
| 身份与状态 | 持续目标、上下文范围、来源、版本与跨会话恢复 |
| 记忆 | 相关性、时效、纠错、访问与删除传播 |
| 执行 | 可用工具、真实授权、调度条件、终态回执、停止和副作用 |
| 主动性 | 触发依据、通知价值、频率、误报与用户退出 |
| 可用性与经济 | 任务延迟、资源预算、失败恢复、实际净效用 |
| 用户控制 | 审核、导出/迁移可行性、撤销授权、隐私与责任 |

上述为本库设计框架，不是加总效用公式或必要充分条件。按需工具也可拥有持久状态、订阅模式与高监管风险；助理亦可按量计费。切换成本由数据可迁移性、工作流依赖和合同决定，而非持续记忆天然不可迁移。界面可隐藏无关配置，但重要风险、授权、成本及状态仍须可见、可干预。

## 前提与局限性

现有发布、访谈和使用案例不足以证明个人助理一定降低总注意力成本、增加长期福利或形成商业锁定。持续身份也不意味着跨 Agent/账号共享所有记忆；用户修改记忆不等于训练授权，端到端加密亦非所有实现的既有属性。需按具体服务的机制、权限、合同及结果验证。

## 关联概念

- [[Dreaming]]、[[Memory-Architecture]]、[[Memory-Summary-Page]]、[[Multi-Layer-Memory]]、[[Context-Engineering]]
- [[Memex]]、[[Exit-Sovereignty]]、[[Co-Existence]]
- [[Claude-Cowork]]、[[Claude-Code-CLI]]、[[OpenAI]]、[[Delegative-UI]]
