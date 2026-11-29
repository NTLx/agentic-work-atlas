---
type: source-summary
title: "The Price of Entry to the Frontier"
canonical_url: "https://tomtunguz.com/the-great-segmentation/"
source_locator:
  - "正文开头至第 5 段：Salesforce/Anthropic、OpenAI/Cursor、Z.ai、Project Glasswing、Fable 与 GPT-5.6 的案例"
  - "正文中段：默认模型、模型不可插拔、Zero Data Retention、数据主权与供应商切换杠杆"
  - "正文末段：开放权重的规模门槛、政府管制、Nvidia 的开放生态投资与总结句"
raw_state: index
original_raw_file: "20260831-the-price-of-entry-to-the-frontier.md"
original_body_sha256: "b6a3c10da3ab0ff933db036a7d1fd7dd400daa2a12f93b6aefb10ae9988f960e"
indexed_at: "2026-09-01T15:29:30+08:00"
created: 2026-09-01
updated: 2026-11-29
tags:
  - source-summary
  - enterprise-AI
  - model-economics
evidence_level: medium
claim_type: mixed
---

# The Price of Entry to the Frontier

> Raw 生命周期：原文已降级为可恢复索引；精确引用时从 canonical URL 回到原文章节核验。

> Tomasz Tunguz（2026-08-31）认为，前沿 AI 市场正从供应链两端同时分割：上游实验室和政府通过配给、出口限制、国籍筛选与专门层级控制谁能运行最强模型；下游企业和 SaaS 产品则把一两个模型供应商做成默认选项。文章是投资人博客的时点判断，不是系统性的市场统计。

## 编译摘要

### 1. 浓缩

- **核心结论 1**：前沿模型正在从“按 token 出售的通用公用事业”变成带有白名单、黑名单和默认供应商的分层市场。
  - 关键证据：文章并列 Salesforce 将 Claude 设为 Slack 与 Agentforce 的默认模型、Anthropic 通过 Project Glasswing 配给 Mythos 5、美国政府六月曾限制 Fable 5 与 Mythos 5 的访问（后续恢复），以及 OpenAI 应政府要求向少数可信伙伴预览 GPT-5.6 模型；Salesforce 官方稿也确认 Claude 在其多项产品中作为默认模型或首选集成。
- **核心结论 2**：企业模型采购的主要治理问题不再只是价格和能力，而是访问权、供应商锁定、数据主权与可迁移性。
  - 关键证据：文章指出 SaaS 产品可能硬编码单一模型，企业同时面对 Zero Data Retention、数据主权和不愿把 IP 放入 prompt 的约束；因此买方需要为切换供应商争取杠杆。
- **核心结论 3**：开放权重是对封闭化的结构性制衡，但“开放”可能附带规模触发的安全审查、商业许可或托管方门槛；开放生态投资则可能扩大反制力量。
  - 关键证据：文章以 Z.ai 的不同许可/审查门槛和 Nvidia 对 Hugging Face、Poolside、Nemotron 的投资为例，提出“open until you scale”；这些例子的细节主要依赖文章列出的外部链接，未在本次编译中逐一独立核验。

### 2. 质疑

- **关于“市场正在分割”的质疑**：文章用少数近期合作、访问限制和许可变化串起一个结构性趋势，但没有给出市场覆盖率、供应商份额、企业采购样本或时间序列，不能据此断言整个市场已经完成分割。
- **关于案例时序的质疑**：文章发布于 2026-08-31，却把 OpenAI/Cursor 的 11 月 12 日写成“cut access on November 12”；脚注更接近“终止通知自 11 月 12 日生效”。这不是当时已完成事件。OpenAI 8月28日公告称11月12日是拟议终止日期，11月12日更新又明确临时延长访问，撤回已按期终止的表述。
- **关于“默认模型等于锁定”的质疑**：默认集成会提高切换成本，但 Salesforce 官方稿同时提到 Claude 可通过 Amazon Bedrock 位于 Salesforce Trust Boundary 内，且产品可用性受客户协议与地区影响；默认项并不自动等于不可替换或所有客户都只能使用一个供应商。
- **关于开放权重的质疑**：开放权重、开源许可、可商业使用和可由大型托管商自由提供不是同一件事。文章把许可证门槛、托管商审查和开放生态投资放在同一条反制叙事中，仍需分别核对法律和商业含义。
- **关于政府管制的质疑**：Anthropic 官方声明确认其收到美国政府针对 Fable 5 与 Mythos 5 的出口管制指令；这证明政府能够成为访问控制方，但单一事件不能推出未来所有 frontier model 都会采用同样的国籍或地区限制。

### 3. 对标与旁逸

- **与 [[Enterprise-AI-Model-Sourcing]] 对标**：现有采购框架按任务分布、评测、成本、部署和内部承接能力选择模型；本篇补上一个上游变量：模型是否可得、在哪些地区/组织可得、是否被产品默认绑定，以及买方能否保留切换权。
- **与 [[Closed-Frontier-Models-vs-Open-Model-Economy]] 对标**：既有对比强调闭源前沿模型的智能溢价和开放模型的成本/控制权优势；本篇说明双方竞争的不只是性能和经济曲线，也包括访问制度、许可条件和产品分发入口。
- **与 [[Layered-AI-Sourcing]] 对标**：当访问权成为稀缺性，分层采购不能只按工作流价值分层，还要把供应商的可用性、地区约束、默认集成、数据边界和退出路径写进架构决策。
- **与 [[Tacit-Knowledge-Lock-In]] 对标**：单一默认模型本身形成的是产品与接口层锁定；当业务规则、评测集和流程调优又沉淀在供应商侧时，锁定会进一步变成知识资产层锁定。后一个判断是跨来源综合，不是本文直接测量的结果。

**综合判断**：企业需要把模型采购看成一份“能力 + 访问权 + 数据关系 + 退出权”的组合合同。frontier API 即使价格下降，只要访问由配额、地区、默认集成或政府许可控制，企业仍可能失去架构选择权；反过来，开放权重只有在许可证、硬件、运维和安全门槛都可承受时，才真正构成替代路径。

## 证据边界与溯源

- 原始来源为 Tomasz Tunguz 的博客，canonical URL 为 https://tomtunguz.com/the-great-segmentation/；本轮重取canonical正文与脚注；历史Raw处于index状态，不声称恢复历史Markdown/哈希或图片。
- Salesforce 官方发布稿确认 Claudeforce、Salesforce in Claude 的 37 个预置销售技能，以及 Claude 在 Slack AI、Agentforce 等产品中的默认/首选集成：https://www.salesforce.com/news/press-releases/2026/08/26/salesforce-and-anthropic-announce-claudeforce/。
- Anthropic 官方声明确认 2026-06-12 收到美国政府指令，暂停 Fable 5 与 Mythos 5 对外国国民的访问：https://www.anthropic.com/news/fable-mythos-access。
- 本轮已回核部分外链及后续一手公告；具体修订如下，未核未取得的全部交易合同、实时账户访问或监管终态。

## 后续官方补证与勘误（2026-11-29）

原文2026-08-31 L11–44，区分历史文章观察、后续事件及不确定性：

- [Salesforce公告](https://www.salesforce.com/news/press-releases/2026/08/26/salesforce-and-anthropic-announce-claudeforce/) L31–34、48–62确认Slack默认Claude及列举Agentforce相关功能，Salesforce in Claude当时为pilot；Bedrock Trust Boundary为其声明的部署选择，非整个CRM只支持单一模型或实际零留存证明。
- [OpenAI Cursor公告](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/) L13–25：8月28日提出终止直接供模合同，11月12日为拟议日期；11月12日更新宣布临时延长访问，未给新截止日。原文以过去时声称已于11月12日切断不成立；这也不证明今日任何账户、未来模型或其他接入方式均可用。
- [Anthropic 6月12日声明](https://www.anthropic.com/news/fable-mythos-access) L37、52：政府指令针对境内外外国国民，实际为合规暂停所有客户；[6月30日恢复公告及7月1日更新](https://www.anthropic.com/news/redeploying-fable-5) L38–46称出口限制解除、Fable恢复全球可用、Mythos恢复一组获准美国机构并谋求扩大伙伴。原博客“Fable返回时仅限美国”与官方发布冲突；本轮不采用其1.1倍溢价为普遍适用条件。未核所有地区实时供给、后续限制及法律争议。
- [GPT-5.6预览公告](https://openai.com/index/previewing-gpt-5-6-sol/) L609–612、645–648：Sol/Terra/Luna是能力层级，不是专门政府变体；应政府要求先面向有限伙伴预览，计划进一步公开。历史预览不代表永久配给，也不是当前模型访问状态。
- [GLM-5.3固定revision许可证](https://huggingface.co/zai-org/GLM-5.3/blob/187fb9fff6319062325ff825627ef6db084d9bc6/LICENSE) §2 L225–230、241–246明确：被许可方或关联方经营MaaS，且连续任意12个月合计收入超过100亿美元，则任何商业使用前须通过安全审查；特定功能/框架内嵌终端产品及纯转发第三方托管模型排除在MaaS定义外。不是所有收入过门槛企业都须审查，也不是已证明付费许可或商业禁用；[GLM-5.3-Flash当前LICENSE](https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE) L266–278为MIT。核具体权重版本和用途，不能推广为全开放权重生态趋势；非个案法律意见。
- [NVIDIA SEC 8-K（2026-09-02）](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000078/nvda-20260902.htm) Item8.01 L59–64：8月文章提到的13B美元Hugging Face事项，后续正式协议约11.9B收购价及最高约1B员工股权留任计划，预计2027上半年交割且有监管批准等条件；不写为已收购或单纯投资13B。开放平台和支持其他芯片厂商是公司承诺，非已经验收的长期行为。Poolside的6B许可+1B投资为[媒体报道](https://bloomberg.com/news/articles/2026-08-20/nvidia-to-pay-ai-startup-poolside-a-6-billion-license-newcomer-says)，未取得完整合同；[WIRED 3月11日报道](https://www.wired.com/story/nvidia-investing-26-billion-open-source-models/) L71–77的26B为五年开放模型及相关研发/基础设施计划，非全部投入Nemotron的已实现支出。

本库判断：访问权、成本、质量和可移植性都可能是约束，不能从案例推出市场已经全面分割或开放权重保证独立。采购验收需实际合同、可用端点、用途/地域/主体授权、数据保留、迁移演练及退出路径。保留medium/mixed、历史index/hash；新增官方材料待正式来源晋升，未独立核最新交割状态、全部法律条款或实际服务。

## 关联概念

- [[Enterprise-AI-Model-Sourcing]]
- [[Closed-Frontier-Models-vs-Open-Model-Economy]]
- [[Layered-AI-Sourcing]]
- [[Tacit-Knowledge-Lock-In]]
- [[Hardware-Sovereignty]]
- [[Self-Hosted-Models]]
