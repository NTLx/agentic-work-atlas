---
type: entity
title: Operational-Responsibility
aliases:
  - Operational Responsibility
  - OR
  - 运营责任制
definition: "为生产服务明确拥有者、运行反馈、响应与修复责任，优先将可操作告警路由到有能力且获授权的响应者；具体组织分工依环境。"
created: 2026-07-30
updated: 2026-12-14
tags:
  - software-engineering
  - sre
  - organization
  - ai-ready-organization
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[AI-Native-Engineering-Org]]"
  - "[[Organization-as-Agent-Harness]]"
  - "[[Deployment-Product-Flywheel]]"
  - "[[Secure-Paved-Path]]"
source_raw:
  - "[[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]]"
  - "[[20260730-palantir-operational-responsibility]]"
  - "[[20260819-anthropic-claude-tag-oncall]]"
---

# Operational-Responsibility（生产运营责任制）

## Anthropic Platform：告警分诊与系统 owner（2026-11）

[[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]]（附件 L326–368）称 API 轮值数月 shadow 后开始让 Claude 首先区分噪声与真实告警；真实事件通知人，Agent 并行诊断、提出修复或开展获准动作。当前主要是分诊，未来更多自动处置属目标，未披露漏报、误报、MTTR 或事故率。PM 或其他团队甚至无人主动发起的 Agent 变更引发故障，仍由拥有系统的团队接 page 并负责恢复，必要时联系变更贡献者。

**本库综合**：分开告警分诊、调查、建议、获准处置、恢复验收。高严重性、未知或模型失联时确定性升级，保留原始告警、理由及误抑制记录并独立抽检；实际恢复与修复 PR、通知减少不是同一结果。自动处置须绑定权限、目标、回退及独立健康检查。系统责任不随执行者变化而消失。

> [!definition] 定义
> 为生产服务明确拥有者、运行反馈、响应及修复责任，并把可操作的告警优先路由至有能力且获授权的响应者。Palantir OR为一个实现，不是生产运维的唯一组织模型。

## Palantir实践（2024-06-18）

| 机制 | 目的及边界 |
|---|---|
| 持续部署与共享基础设施 | 缩短升级周期，减少手工协调；仍需兼容、测试、灰度、监测与恢复 |
| Production ownership | 每个部署软件片段有责任团队；deployment agreement限制前端登录/客户数据访问，同时授予适用告警访问权 |
| Paging hygiene | 尽量首次通知适当响应者，纠正误路由及不可操作告警；未知或跨域故障需分诊与升级 |
| NOC及专业支持 | 受限网络中由专门团队提供持续现场支持、远程调试协助、软件包扫描与用户初级支持；并非取消中心专业团队 |

作者强调反复出现的问题应反馈给能够根除原因的团队。不能把持续叫醒同一个人当作问责方式；应降低告警噪声、保护轮值和休息，必要时使用secondary rotation保护并发事件处置与后续改进。

## 关键数据点

- [Palantir官方文章](https://blog.palantir.com/operational-responsibility-is-the-only-way-to-deliver-software-8331676a2163)自报Apollo每天数千次升级，开发者无需主动监控、用户不受影响；无独立升级成功率、事件对照或成本数据。
- 作者对单一轮值的经验值为通常至少3名有访问权且懂系统的人员，4–5较舒适，约超过6人可能不够熟练；增设secondary时可加倍。非通用最低人数、最大人数或硬性排班公式。还举出夜间P0中断后暂停后续轮值的恢复政策。
- [[20260819-anthropic-claude-tag-oncall]]的历史编译记录提供Agent初步调查辅助的候选案例，本轮仅定向回读摘要，未重核原文、指标和事故日志，不据此断言完全替代first responder或自动根因正确。

## Agent场景的责任闭环（本库综合）

告警/任务→确认服务及影响范围→责任人确认接收→获授权的调查与处置→实际恢复及业务验收→根因/改进任务及复验。工具调用权限、风险分流、事故指挥、值守和对外承诺需要分别落实。Agent可辅助关联、收集证据、提出修复方案；告警发送、领取、修复PR、实际恢复是不同状态。共享服务或未知根因须有明确升级路线，不假设首次路由总能知道真正修复者。不要因提高告警准确率而忽视漏报及未被监测的服务。

## 前提与局限性

2026-11-28回读Raw L1–101及canonical完整正文；文章为厂商员工经验，未证明OR优于所有SRE或独立生产支持模式。原文明确同时采用中心运维、专业团队、NOC。不同团队规模、SLO、权限、数据驻留及业务风险决定分工；不存在必须取消中心团队、文化因素导致多数转型失败的证据。未测实际轮值、服务恢复或独立成本。本库不更改现有自动化、生产部署或排班。

## 关联概念

- [[AI-Native-Engineering-Org]]、[[Organization-as-Agent-Harness]] — 组织与责任分配。
- [[Secure-Paved-Path]]、[[Constraint-Infrastructure]] — 强制控制与授权。
- [[Deployment-Product-Flywheel]] — 运行反馈与产品学习。
- [[Validation-Pipeline]] — 生产终态及修复验收。
