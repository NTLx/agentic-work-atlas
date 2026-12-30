---
type: source-summary
title: "The State of Production AI in 2026"
canonical_url: "https://vercel.com/blog/the-state-of-production-ai-in-2026"
author: "John Phamous, Aaron Winston, Harpreet Arora (Vercel)"
created: 2026-12-30
updated: 2026-12-30
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - enterprise-ai
  - model-economics
  - agentic-engineering
source_locator:
  - "There is no single leader / Closed-weight labs still win most dollars：spend 分布"
  - "Open-weight takes and holds the majority of token volume：开放权重与分层团队"
  - "US-headquartered inference providers take 96 cents：模型原产地和推理服务地点"
  - "The biggest teams used more AI and spent the same：复合模型组合、团队规模"
  - "Agents now drive almost 90% of spend / Business agents work weekdays：严格识别与形状估计"
  - "Most models lose half their spend share / What we are watching in 2027：换代速度、未来展望"
  - "Methodology & data：窗口、价格口径、Agent proxy、样本排除"
---

# Vercel：2026 年生产 AI 网关使用分化的定量证据

## 1. 数据对象和不可混用的分母

> 文件名前缀 `20261230` 为本次剪藏日期；原文是 2026 年年度报告，未在已获原文中确认具体发布日，不以剪藏日期冒充发布日。


[Vercel 原文](https://vercel.com/blog/the-state-of-production-ai-in-2026) 是 **AI Gateway Production Index — 2026 Year in Review**，使用 Vercel AI Gateway **2025-12-01 至 2026-11-30** 有付费请求团队的匿名聚合流量，非所有 AI 供应商、非全球实际生产部署、非企业内部 AI Token 真实采购全景。还排除了 11 月下旬一次异常新团队高峰。其口径：
- **Token** = 输入、输出、推理，以及缓存输入，不是仅 billed output；
- **Spend** = 使用模型所经服务商**公开标价逐请求估算**，**包括自带密钥 BYOK**，**不是实际账单/合同折扣、净收入或推理毛利**；
- **Team size** 按当月 token 分层，不是员工人数；“典型”=该分层团队中位数；
- **Open-weight** 按 AI Gateway 目录公开权重标签；不等于免费、实际自托管、开放源码或数据在本地；
- **Host location** = 推理服务供应商**总部所在地**，不是流量实际运行的物理数据中心；
- **Agent** 两个完全不同统计：软件主动标注为 agent 的 **identified agents** 与长输入、重用上下文、高频调用、短输出的 **agent-shaped requests** 推断；后者可能包含非 Agent 自动处理。作者的 Agent 占比**排除三家最大团队**，尤其不能把它当作全 Gateway 所有请求比例。

## 2. 双重竞争：闭源吃费用、开放权重吃规模

**2026-11 Gateway 厂商支出份额**：
- Anthropic 自 2025-12 的 **69%→40%**（绝对支出增长 **8 倍**）；
- OpenAI 份额 **9%→13%**（金额增 **21 倍**）；
- Google **14%→8%**（金额增 **7.5 倍**）；
- 三家合计 2025-12 约九成→2026-11 约三成中的**六成**；
- Z.ai + Moonshot 从不足 **2%→25% spend**。

这些是**单个平台 list-price 估算的支出占比**，并不说明某一家厂商收入、实际客户数量或全球模型份额。Anthropic 占比下降同时绝对支出上升：份额丢失不等于需求衰退。新付费团队初次选择 2026-11 Anthropic **39%**、Google **31%**、OpenAI **16%**，强调**新用户获客与存量消耗竞争不是同一个市场**。

**Open-weight token 比例**：2025-12 为 **7%**，到 2026-11 为 **62%**，9 月高点超过 **75%**；大客户（当月 >10B tokens）开放权重占 **63.7% tokens / 33.6% spend**，而月 <10M tokens 小客户仅 **9.3% tokens / 2.0% spend**。开放模型占高 token volume 不等于占高实际付费。2026-11 仅约**四分之一**团队使用开放权重，不意味着“62% 企业选了开放模型”：极高流量团队显著改变 token 权重。

## 3. 推理服务的价值链：模型产地≠算力/计费归属

Vercel 表述“中国开发的开放权重模型在美国总部推理供应商上发生 96% 的账面 Gateway spend”。这是一条**通过其路由平台、按服务商总部分类的资金流代理指标**；既不表示 **96% 真正在美国机房推理**，也不表示中国厂商只拿 4% 全球利润，更不能据此推定数据合规。应把开源权重来源、推理供应商法律主体、真实物理区域、Token 单价、可迁移性、数据驻留与服务 SLA 分开评价。

## 4. 真正的规模收益：更多模型选择与路由能力

作者追踪**同时在 2025-12 与 2026-11 付费的团队**（survivor cohort），大客户典型团队请求数增长约 **40%** 而标价支出大致持平；小客户请求数约 **6 倍**、支出约 **5 倍**。最高流量团队 11 月典型组合 **21 models / 6 labs**，平均公开输出价格每百万 token 约 **4.36 美元**；最低流量团队约 **2 models / 1 lab**，约 **8.57 美元**。这不证明模型数量多**导致**省钱：需求、团队专业能力、平均上下文、缓存/混合流量、模型类别都不同。核心是**将真实负载有效路由到更经济但能力达标的模型**，而不是机械增加模型数量。

## 5. “Agent 消耗近九成支出”的统计误读（重要）

Vercel 2026-11：
- 可直接归属的 **identified agents**：约 **1/8 requests、30% spend**，这是有明确自标识的下界；
- 行为模式归类的 **agent-shaped workload**：约 **2/3 requests、89% estimated spend**，这不等于 89% 调用有经过审计的 Agent 身份；
- 两项指标都**排除三家最大客户团队**；较为接近 Agent 产品使用量的实际数字取决于分类器精度与误报，作者未公开完整误报率；
- 工作日平均 Agent 请求高于周末约 1/3，说明企业 Agent 工作仍受人类任务发起与审查周期约束，但不说明所有 Agent 都不能独立运行。

因此应分别标记 `agent_identified` 和 `agent_inferred`，追踪误分类，避免把行为推断比例当作纯粹事实。自动化大量重用上下文也可能被误归为 Agent。

## 6. 模型更新速度与实际企业基础设施的权衡

Vercel 在“Most models lose half their spend share within a month of a successor’s launch”指出模型对后继版本替换快，模型比较不应长期绑定一个商标版本；同一团队多模型组合若缺少质量评测、可观测成本、模型版本记录、可靠 fallback，广度可能只是运营复杂度。文末 2027 展望包括西方开放权重模型竞争、Google 的算力/数据/工具整合、“每个正确完成任务的成本”可能下降，以及非文本模型进入生产和企业智能资产积累；这些属于**作者展望**，不能写成已验证事实。

## 7. 与 Wiki 既有知识的结合

- [[Enterprise-AI-Model-Sourcing]]：由“闭源/开放能力比”转为**不同客户规模和任务形状**的分层比较；大客户 21 models 非模型组合规模 KPI。
- [[Layered-AI-Sourcing]]：动态路由是否真正使系统成本下降要用端到端成功率、人工修复与合规边界验证，不能照搬 Vercel Gateway 的单价比例。
- [[Intelligence-Premium]]：高价值 Agent 的边际能力溢价与小模型大量低价 token 成长能同时成立；不要用 token 量替代价值贡献。
- [[20261208-factory-enterprise-intelligence-index]]：Factory 为 Agent 任务的 pass × credits；Vercel 为 Gateway usage distribution × list price；两个不同观察量，不要把成本与成功率直接相乘得出供应商排名。
- [[Evaluation-Integrity]]：新增需求是模型流量榜的**分母、识别方法、价格代理和数据分层**，与任务 grader 的 false pass/false fail 是不同评价器问题。

## 8. 未来可证伪校验

公开原文可复核指标定义，但缺少原始请求级日志、团队构成、真实发票、模型/场景级成功率、Agent-shaped classifier 误分类、物理部署区域，因此不能对每项结论作独立复算或因果归因。若用来指导自家 NewAPI/Token Plan，可按匿名、授权的**实际路由统计**检查每类任务的正式模型配比、成本、成功、人工接管、缓存和供应商故障；不移植 Vercel 的具体比例作为本单位目标，也不能由“低价模型占大多数 token”推断应默认路由所有高风险任务。

**判断**：2026 年生产 AI 的竞争至少分成**最高能力任务、最大规模算力价格、模型路线组合与可靠 Agent 闭环**多种不同胜负判据。分清流量、估算费用、实际账单和完成任务的总成本，比单看榜单更重要。
