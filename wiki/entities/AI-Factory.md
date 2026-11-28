---
type: entity
title: AI Factory
aliases:
  - "AI Factory"
  - "AI 工厂"
  - "企业 AI 工厂"
  - "P&G AI Factory"
definition: "企业将重复的AI开发、测试、部署与运行支持抽象为可复用能力的设计；平台化程度取决于真实重复成本、风险及维护收益。"
created: 2026-05-23
updated: 2026-11-28
tags:
  - enterprise-AI
  - AI-deployment
  - platform
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Business-Embedded-AI-Organization]]"
  - "[[Organization-as-Agent-Harness]]"
  - "[[Integration-Wall]]"
  - "[[Deployment-Product-Flywheel]]"
  - "[[Model-Context-Protocol-MCP]]"
  - "[[Golden-Case]]"
source_raw:
  - "[[How Procter & Gamble Uses AI to Unlock New Insights From Data  Thomas H. Davenport and Randy Bean]]"
  - "[[Inside PG AI Factory and the Push to Operationalize AI at Scale]]"
  - "[[Building an AI Factory at Procter & Gamble - Case - Faculty & Research - Harvard Business School]]"
---

# AI Factory（企业 AI 工厂）

> [!definition] 定义
> 企业将重复的AI开发、测试、部署及运行支持抽象为可复用能力的设计；P&G的AI Factory为特定企业平台及组织实践，不是GPU工厂、单一模型服务或所有企业必备独立平台。

## P&G的形成与职责

约2021年提出，Goldman称此前全球算法项目缺少标准基础设施、生产支持和部署方法，工程人员需重复准备环境。Factory提供数据源、工具、方法和安全协议，AI engineering负责实际生产化、可靠运行及下游产品集成，data science负责算法与业务问题探索；职责可在不同团队或同一团队承担。平台降低重复工程的目标不等于免去用例的适配、授权、验证和运维。P&G [公开招聘材料](https://www.pgcareers.com/us/en/us-datascience)也描述可组合模型及共享生产平台，属于同一企业自述，不增加独立实证数。

## 关键数据点

| 指标 | 来源口径及边界 |
|---|---|
| 部署时间约缩短6个月 | MIT SMR 2025-12-17转引Goldman，未给基线、样本、分布、质量或成本；不是部署周期为6个月 |
| Pampers My Perfect Fit 90% | [P&G CIO官方文章](https://canary.us.pg.com/blogs/keys-to-successful-digital-transformation/)定义为尺码推荐准确率；MIT SMR描述为防漏推荐准确率，指标含义不同，不能作为实际漏尿下降90% |
| 巴西缺货次数减少15% | MIT SMR订单拆分、装车调度案例自报；无分母、期间和独立对照 |
| 新香型创建速度5倍 | MIT SMR数字套件案例自报，仍结合实验及快原型；非全研发周期或实际上市时间 |
| Project Genie覆盖800+客服代表 | CIO原文称改善处理时间，未给具体降幅；覆盖人数非活跃人数或全部问题正确率 |
| 能力建设 | MIT SMR自报4000+高管参加八周课程、15周分析师认证；CDO 2026-05-28另报Formula AI已教育20,000+员工；不同项目与人群不能相加为独立员工数或能力提升率 |

MIT SMR称2025-12平台已纳入Agent监控、注册、A2A/MCP连接能力；Agentic AI业务用例仍描述为pilots及早期成功。注册、协议支持和监测并不证明所有连接、权限、发布及恢复控制已经强制落实。CDO [2026-06-08访谈摘要](https://www.cdomagazine.tech/aiml/procter-gamble-vp-jeff-goldman-on-driving-algorithmic-superiority-and-mitigating-model-risk)描述独立model risk组织和公式错误的生产前控制，未披露验收规则及覆盖率。

## 最小充分实现（本库综合）

先识别实际重复成本和高频交付问题，复用既有数据、接口、CI、权限和运维能力。以可比用例记录部署周期、人工投入、真实业务结果、失败/恢复与平台维护成本，确定何时抽象共用能力。共享平台的责任、版本、隔离、预算和故障域必须明确；规模小可先以文档、已有自动化及少量共用组件实现，不按组织规模或用例数硬设门槛。必要安全要求不能延期；单次部署更快非长期净收益，允许保留特殊流程。

## 前提与局限性

2026-11-28回读四份P&G相关Raw及公开CDO文章、P&G官方博客/招聘材料、HBS公开案例引用；MIT SMR直访受robots限制，主要以本地历史正文核对其数字；HBS 625-015案例页面直访403且未取得23页案例正文。三篇报道与同企业管理者及企业材料并非多个独立效果研究。未获取P&G实际部署、权限、费用、业务实验及长期收益，不根据教学案例收录推断成熟度。证据high降medium（设计自述与效果证据分开）。未修改任何实际平台。

## 关联概念

- [[Business-Embedded-AI-Organization]]、[[AI-Ready-Organization]] — 组织与真实问题。
- [[Integration-Wall]]、[[Deployment-Product-Flywheel]]、[[Golden-Case]] — 部署与复用。
- [[Validation-Pipeline]]、[[Agent-Infra]]、[[Constraint-Infrastructure]] — 真实控制和验收。
