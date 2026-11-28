---
type: entity
title: Claude Tag
aliases:
  - Claude Tag
  - Anthropic Claude Tag
  - Claude On-Call
definition: "Anthropic的Slack协作Agent产品，支持频道上下文、事件与定时routine、按配置连接外部工具；CI/CD on-call为特定应用，实际权限依部署。"
created: 2026-08-19
updated: 2026-11-28
tags:
  - agentic-engineering
  - on-call
  - mcp
  - claude-tag
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Agent-Harness]]"
  - "[[Model-Context-Protocol-MCP]]"
  - "[[Distinct-Principal-Identity]]"
  - "[[On-Call-Agent]]"
  - "[[Lessons-MD-Self-Improvement]]"
  - "[[Skills-as-Products]]"
  - "[[Human-Agent-Teams]]"
  - "[[AI-Native-SDLC]]"
source_raw:
  - "[[20260819-anthropic-claude-tag-oncall]]"
  - "[[20260820-slack-human-agent-teams]]"
  - "[[20260822-the-ai-native-sdlc-playbook]]"
  - "[[20260822-claude-code-guide-for-startups]]"
---

# Claude Tag

> [!definition] 定义
> Anthropic的Slack协作Agent产品，支持频道上下文、定时routine、事件响应及按配置连接外部工具。CI/CD on-call是其内部团队的一个用例，不是产品唯一用途或默认权限模型。

## 2026-08-18 CI团队案例

| 组成 | 实际描述与边界 |
|---|---|
| 身份 | 管理员为频道配置独立service account及连接权限；独立账号不自动证明最小权限、授权或完整审计 |
| 上下文 | 频道记忆、相关告警频道、repo中政策/技能/事故记录；不保证全部记忆完整、正确或获准共享 |
| 调查 | orchestrator启动子Agent按依赖和数据源查询，合成SITREP；多源可能共享同一错误或状态 |
| 调度 | Slack自然语言routine负责何时何地执行；策略阈值和路由由版本化政策定义，不以频道指令改变资源端授权 |
| 修复 | 主要提供建议和PR供值守者review/merge/deploy；另有作者以自身权限配置的Claude Code渐进部署Agent，非Tag或公开kit默认自治 |

## 关键数据点

- [Anthropic官方文章](https://claude.com/resources/articles/ai-ci-cd-on-call)自报最近有SITREP的事故均由Claude撰写首份报告，通常15分钟内；开事故到首次基于证据的分析中位14分钟，最快首次报告4分钟指出根因。非全事故覆盖率、根因正确率或MTTR。
- 单次约44个测试未运行事件中，工程师要求同事回退flag，Claude在3分钟后报告跳过规则移除且错误率回到基线；不等于Claude自动回退或普适恢复时限。
- 617行shadow divergence调查skill是作者从单次协作调查中提炼的实例，不是所有技能的长度要求或完整验证协议。
- [产品页](https://claude.com/product/tag)于2026-11-28核对仍描述Slack内Team/Enterprise可用；实际工作区、连接与权限需配置，未验证任何账号。

## 公开oncall-kit与内部配置区别

[oncall-kit README](https://github.com/anthropics/oncall-kit)为参考实现，受监控系统只读，无自动mitigation；允许按权限发消息、page、记录和提出PR，实际执行修复由人完成。只读不是完全无写入或无外部影响。政策ONCALL.md由人通过PR修改；技能由Claude提议、人审合并；routine在频道设置；事故记忆可追加、人工修剪。安装需阶段批准并先shadow；缺连接可记录能力缺口，不是整个系统空载。具体凭据、撤销、跨频道数据隔离和发布权限需独立验收。未核全部hooks及连接器实现或部署。

## 前提与局限性

2026-11-28回读本地Raw L1–138、官方文章、产品页和kit README/replay协议。身份模型独立文章直访失败，不声称验证完整身份机制。报告耗时、根因、最终恢复、事故覆盖、误报/漏报、成本和人类负担分别测量；未获得内部事故样本、独立复跑或MTTR改善数据。产品和模板会变化，按实际版本核验。不更改现有自动化。

## 关联概念

- [[Agent-Harness]]、[[Model-Context-Protocol-MCP]]、[[Distinct-Principal-Identity]] — 接入与权限边界。
- [[On-Call-Agent]]、[[Operational-Responsibility]] — 生产调查与责任。
- [[Lessons-MD-Self-Improvement]]、[[Skills-as-Products]] — 经验及政策晋升。
- [[Human-Agent-Teams]]、[[Agent-Orchestration]]、[[AI-Native-SDLC]] — 协作与执行。
