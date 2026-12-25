---
type: entity
title: Product-Market Fit
aliases:
  - Product-Market Fit
  - PMF
  - 产品-市场契合
definition: "产品在特定用户群、使用情境与市场条件下持续创造可观察价值，表现为重复使用、支付或其他真实采用及推荐；没有普遍适用的单一认证阈值。"
created: 2026-05-13
updated: 2026-12-25
tags:
  - Startup-Methodology
related_entities:
  - "[[Problem-Solution-Fit]]"
  - "[[AI-Native-Startup]]"
  - "[[Product-Overhang]]"
  - "[[AI-Native-Shipping]]"
  - "[[Competent-Output]]"
source_raw:
  - "[[20261224-latentspace-greptile-daksh-gupta]]"
  - "[[20261213-latentspace-jessy-huang-silicon-valley-reward-hacking]]"
  - "[[The-Founders-Playbook-05062026_v3]]"
  - "[[Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next]]"
  - "[[20261025-lenny-86-minute-guide-finding-pmf]]"
evidence_level: medium
claim_type: mixed
---

# Product-Market Fit（产品-市场契合）

> [!definition] 定义
> 产品在特定用户群、使用情境与市场条件下持续创造可观察价值，表现为重复使用、支付或其他真实采用及推荐。PMF是阶段性判断，不是单一调查阈值、注册量或MVP必须遵循的认证。

## 关键数据点

- [[The-Founders-Playbook-05062026_v3]] 第96轮核完整Raw：作者建议40%以上活跃用户表示失去产品会非常失望、effort test从主动挽留向自然拉动、激活及D7/D30预设、反证和迭代；原文明确单个指标不能确认PMF。三轮无进展诊断为练习，非普适周期。
- 第96轮补核Rahul Vohra 2018-11-12 [Superhuman原始实践文章](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/)：转述Sean Ellis约百家创业公司的40%经验阈值；本案邀请近两周至少使用两次的用户（100–200可邀请者），作者称约40份回答可作方向性信号，非统计保证。初始22%非常失望，细分聚焦后33%，三季度后报告58%；用户选择、分群与产品变化并行，不是固定队列22→58的因果产品效应。未获取Ellis原始样本或Superhuman用户数据，不能把阈值定为跨品类必达。
- [[Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next]] 第95轮核完整ASR：前约半年个人仅10%代码使用、2025-05 Opus4后增长为回顾；模型与产品各约50%为受访者估计，未给完整留存、交易或对照。不能证明Claude Code跳过需求验证或模型能力单因触发PMF。
- [[20261011-lenny-google-labs-frontier-team]] 第96轮核镜像：早期原型观察前倾、兴趣，重视真实问题及愿付费；3–5次pivot为经验、非必要数；规模期转向转换及CPA等。将attention、持续问题、市场行为分开为本库综合，不把情绪反应、病毒传播或模型分数认定为PMF。
- [[20261025-lenny-86-minute-guide-finding-pmf]] 本轮回读既有编译，PULL是Project、Unavoidable、List of options、Limitations；在具体个人当前项目中测试实际购买及相似用户重复需求，首购后看留存。原站transcript本轮不可访问，未重新核原访谈，不计该Source。框架为顾问经验，企业个人需求不等于组织预算、审批及部署完成。

## Greptile：被客户意外创造的工作流提示新 PMF（2026-12）

[[20261224-latentspace-greptile-daksh-gupta]]（12:01–22:48、73:28–75:21）回顾公司从“chat with your codebase”转向代码库 API，再发现用户自行用 API 开发 Code Review Bot，最终转为自动验证服务；创始人称真正明显的 PMF 约在 YC 批次结束后七个月至一年，且认为 PMF 是“租来的”，模型进步和客户工作方式变化可使价值消退。后来多个客户自行编写 Grep Loop Skill，团队将其产品化，形成 `primitive → emergent repeated workflow → native product` 的两次实例。

**证据边界**：企业自述未给 cohort retention、用户渗透率、自然续费及净收入留存，不能由用户自建功能单独证明 PMF。需区分“用户愿试用、用户自发集成”与“产品长期承担价值/风险责任”；已安装组织数和融资估值更不能替代持续付费与任务完成。参见 [[AI-Native-Product-Operating-System]]。

## 融资 traction 与可持续采用不是同一证据（2026-12）

[[20261213-latentspace-jessy-huang-silicon-valley-reward-hacking]]（03:50–07:30、07:30–12:10）强调关注、签约、回款、经常性需求与单位经济的区别。节目给出的两周订单机械年化是假设，不能证明另外 25 次订单会发生；真实付款也可能来自一次项目、预收、补贴或高度集中客户。LOI、GitHub Stars 和估值只能支持其各自口径，不是 PMF 认证。

以多个期间、同群客户重复使用/购买、续约、实际任务价值及替代优势验证需求；结合合同周期、履约、现金、客户集中度和完整服务成本验证可持续性。PMF 与单位经济相互影响但不等同：产品可以有真实需求却暂未实现正贡献，也可能收入增长而留存和贡献恶化。访谈中具名企业财务和用户数字未核独立证据，不作为事实。参见 [[Goodharts-Law]]、[[AI-Native-Startup]]。

## 前提与局限性

| 验证层 | 候选观察 |
|---|---|
| 问题 | 具体群体、发生频率、现有替代及实际损失 |
| 原型 | 是否真正解决核心工作，必要质量与风险 |
| 采用 | 激活、重复使用、任务结果、真实支付/续约 |
| 持续性 | 合适时间窗的队列留存、推荐、退出及原因 |
| 扩张 | 渠道、获客成本、服务成本及单位经济 |

- Sean Ellis调查按合适的已体验核心价值用户，披露邀请及回复分母、分群标准、重复与选择偏差。40%是经验信号，不是概率、留存或付费率。不要仅保留满意用户后宣布跨市场PMF；小样本及产品频率差异影响判断。
- push→pull是观察隐喻，创始人投入、招聘、基础设施压力还受资金、渠道、运营与战略影响；不当相变定律。留存周期应随任务频率、合同与用户类型选，不强制D1/D7；企业或公共服务不一定直接面向终端付费。
- 早期反应、实际任务价值及可持续经济分别验证；允许试点、付费测试、不同细分和反证迭代。真实客户反馈和行为优先于AI生成的市场叙事；PMF可变化。
- 未复算调查、获取企业原数据或核全部访谈；medium/mixed。新增Superhuman文章仅补证。

## 关联概念

- [[Problem-Solution-Fit]]、[[AI-Native-Startup]] — 问题及创业阶段。
- [[Product-Overhang]]、[[AI-Native-Shipping]] — 能力、实验与验证。
- [[Competent-Output]] — 任务质量是采用的候选前提，非PMF指标。
