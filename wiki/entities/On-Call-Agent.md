---
type: entity
title: On-Call Agent
aliases:
  - On-Call Agent
  - On-Call First Responder
  - agent on-call
  - CI/CD on-call agent
definition: "辅助生产事故检测、分诊、调查、处置建议、恢复验收与复盘的Agent；执行权限与生产责任需按实际部署分别控制。"
created: 2026-08-19
updated: 2026-11-28
tags:
  - agentic-engineering
  - sre
  - ci-cd
  - on-call
  - incident-response
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Claude-Tag]]"
  - "[[Alert-Closed-Loop]]"
  - "[[Operational-Responsibility]]"
  - "[[Agent-Harness]]"
  - "[[Lessons-MD-Self-Improvement]]"
  - "[[Skills-as-Products]]"
source_raw:
  - "[[20260819-anthropic-claude-tag-oncall]]"
---

# On-Call Agent

> [!definition] 定义
> 辅助生产事故检测、分诊、调查、缓解建议、恢复验收及复盘的Agent；按实际授权参与值守流程，不必常驻Slack或独立拥有生产写权限，不替代责任人。

## 执行合同（本库综合）

| 阶段 | 验收与责任 |
|---|---|
| 检测与分流 | 确定性监测与适用的Agent语义判断互补，必要强制通知不得被Agent任意抑制；区分未触发、误通知、漏通知及未确认接收 |
| 调查 | 获授权查真实状态，记录时间、范围、证据及反证；候选根因不冒充确认结论 |
| 决策/执行 | 建议、PR、审批、实际动作分别记录，绑定资源、权限、版本及预期结果 |
| 验证 | 回读关键业务状态、监测窗口及回归；错误率恢复不自动证明所有任务恢复 |
| 复盘与交接 | 记录已证事实、未决事项、候选lesson，保护数据范围，独立审核规则晋升 |

## 关键数据点

[[20260819-anthropic-claude-tag-oncall]]：2026-08内部团队自报首次分析中位14分钟，最快首份报告4分钟指出根因，单次人工回退后3分钟回读恢复。最近有报告的事故均由Claude出首份SITREP，不说明所有事故均检测成功。没有完整样本、误报漏报、实际MTTR、成本或独立对照。自动渐进部署为单独Claude Code Agent，主要修复仍是人review、merge、deploy；开源kit明确不自动缓解。

[公开回放协议](https://raw.githubusercontent.com/anthropics/oncall-kit/main/eval/replay.md)规定5–10未用于挖掘playbook的已解决事故；应覆盖故障类型与高严重性通知，盲化初始输入、只读调查、独立会话判分并由人确认。四类等级：正确、部分正确、错误、有害；最后一类包括错误缓解与误通知/漏通知。安装门槛为正确+部分正确至少70%且无有害；shadow退出为连续至少10次有帮助且全程无有害，最多两周必须评审（可延长、修复或放弃）。这些是参考kit默认门槛，非生产安全概率或普适上线标准。

## 回放及运行评估

协议要求检查证据链接可打开且指向相应事实，及不知背景者能理解；跟踪首次诊断耗时、人工同意率、升级率、值守/误通知、无记录核验即接受建议的比例、逃逸坏变更。实际运行还应记录真实恢复时间、漏报及未知覆盖。回放输入虽盲化，但若真实连接能读取事后日志、PR或复盘，可能泄漏答案；本库综合建议按事故时点约束可访问证据，核验留出集未进入技能和记忆。新会话判分不自动独立，人工确认仍可能有共同盲点。小样本零有害不意味着零风险。系统迁移后应使用迁移后的案例并按风险重新验收，不只按日历晋升。

## 前提与局限性

2026-11-28回核Anthropic CI文章、kit README及replay全文，未运行模板、验证hooks、检测器或实际事故。可按工具能力记录缺口，MCP与Slack均非必要技术栈；高风险动作需真实资源端授权、事故指挥与恢复，不能仅靠Prompt。8倍代码量为另一厂商报告的历史口径，不证明必须采用Agent值守。与医疗告警闭环仅为结构类比，不能外推到临床判断。未改变Wiki实际任务或通知机制。

## 关联概念

- [[Claude-Tag]]、[[Agent-Harness]] — 实现与执行合同。
- [[Operational-Responsibility]]、[[Alert-Closed-Loop]] — 责任与状态反馈。
- [[Lessons-MD-Self-Improvement]]、[[Skills-as-Products]] — 候选知识及审批。
- [[Agent-Verification]]、[[Validation-Pipeline]] — 真实结果与回归。
