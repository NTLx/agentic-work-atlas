---
type: entity
title: Latent Knowledge Demand
aliases:
  - "Latent Knowledge Demand"
  - "隐性知识需求"
  - "隐藏知识需求"
definition: "因检索、等待、社交或权限等摩擦未被观察到的知识需求；降低访问成本可能释放既有需求或产生新需求，需按真实任务验证。"
created: 2026-05-23
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - knowledge-system
  - enterprise-AI
  - AI-adoption
related_entities:
  - "[[AI-Factory]]"
  - "[[Agent-Knowledge-Management]]"
  - "[[LLM-Wiki]]"
  - "[[Knowledge-Compilation]]"
  - "[[Progressive-Disclosure]]"
source_raw:
  - "[[From Strategy to Shelf How P&G Is Deploying AI]]"
  - "[[How Procter & Gamble Uses AI to Unlock New Insights From Data  Thomas H. Davenport and Randy Bean]]"
---

# Latent Knowledge Demand（隐性知识需求）

> [!definition] 定义
> 因检索、等待、社交或权限等摩擦而未被观察到的知识需求。降低访问成本可能释放既有需求，也可能产生新需求、重复提问或低价值试用；需用实际任务和结果区分。

## 关键数据点

- [[From Strategy to Shelf How P&G Is Deploying AI]]：Alfredo Colas在2026年1月播客及4月文章摘要中称某中央团队将领域知识提供给员工后，第一个月查询量超过过去10年团队收到的查询总量。未给绝对数、活跃员工、问题定义、人工/系统计数方式、质量、重复或持续使用数据；是访问摩擦假说的案例，不足以证明所有新增查询都是旧需求、访问完全无摩擦或业务价值同比增长。
- [[How Procter & Gamble Uses AI to Unlock New Insights From Data  Thomas H. Davenport and Randy Bean]]描述askPG的内部非结构化资料、insightsPG的业务数据入口；未证明所有员工获得相同权限、所有知识完备或分析结果正确。不能确认上述中央团队数据库就是askPG。
- [P&G CIO官方博客](https://canary.us.pg.com/blogs/keys-to-successful-digital-transformation/)明确Project Genie为800+客服代表提供信息，改善处理时间；未给具体降幅、活跃覆盖或答案准确率。该项目与中央团队数据库不可擅自认作同一用例。
- [[20260727-langchain-agent-data-stack]]（第61轮回核）：约40倍请求量为相对3人数据团队直接承接量的自报，非同任务净产能或潜在需求占比；存在被抑制需求只是候选解释。

## 评估与应用（本库综合）

比较上线前后匹配的可访问用户、真实问题、不同入口的请求计数、去重后的任务、等待/完成时间、成功解决率、错误纠正、转人工、业务结果及全成本。将原来无法查询、原本人工解决、新增工作方式、失败后反复提问分别识别；同一用户的多轮会话不自动等于多个业务任务。共享知识需遵守真实授权、敏感性、来源、时效、冲突及撤销，不能把低检索摩擦理解为扩大访问权。缺少可靠来源时可识别知识空白并反馈，不能自动编造答案或直接晋升推测。

## 前提与局限性

2026-11-28回读P&G相关Raw和[Wharton文章](https://knowledge.wharton.upenn.edu/article/from-strategy-to-shelf-how-pg-is-deploying-ai/)、[播客页面](https://knowledge.wharton.upenn.edu/podcast/where-ai-works/from-strategy-to-shelf-ai-in-the-consumer-goods-sector/)及CIO博客；未听播客音频或取得查询日志、权限/质量、前后比较及独立业务结果。MIT SMR直访受限，以本地原始剪藏为基础。知识需求可存在于尚未形成可靠知识资产的组织，需求存在与供给可满足不同。知识编译、传统检索、专家答疑、数据入口可互补，不将Wiki作为唯一方式。保持medium支持宽泛机制假说，不等于已量化因果或永久需求。

## 关联概念

- [[AI-Factory]]、[[Agent-Knowledge-Management]]、[[Company-Brain]]
- [[LLM-Wiki]]、[[Knowledge-Compilation]]、[[Progressive-Disclosure]]
- [[Agentic-Analytics]]、[[Jevons-Paradox-for-Knowledge-Work]]
