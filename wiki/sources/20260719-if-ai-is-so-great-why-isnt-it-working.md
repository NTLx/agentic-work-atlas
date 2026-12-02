---
type: source-summary
title: "If AI is so great, why isn't it working?"
created: 2026-07-27
updated: 2026-11-29
tags:
  - source-summary
  - ai-deployment
  - ai-failure
  - agentic-engineering
  - organizational-change
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://www.varickagents.com/blog/if-ai-is-so-great-why-isn-t-it-working"
---

# If AI is so great, why isn't it working?

## 编译摘要

Daniel Kornum（Varick Agents）以其自报过去12个月与100余名美国大型企业高管的对话，提出流程与业务逻辑是企业AI落地的重要约束。文章是服务商经验及商业主张，无访谈抽样、编码或客户成效数据；现官网日期为2026-04-29，历史Raw标07-19，保留Raw并记录差异。

### 1. 失败率并非同一统计量

| 来源 | 原始口径与边界 |
|---|---|
| Project NANDA 2025-07初步报告 | 综合300余公开项目、52组织访谈及153名高管会议调查。任务型工具成功按用户/高管报告持续生产率或损益改善定义；5%与95%为作者估计，样本及成功定义变化，不是代表性总体项目失败率。 |
| BCG 2024 | 企业成熟度四类：25%早期、49%概念验证、22%规模化价值、4%最高成熟度。4%不代表其他96%项目失败。 |
| RAND 2024-08-13 | 65名资深数据科学家和工程师访谈识别五类失败机制；80%以上为引用外部估计，非本研究测得。仅使用预训练LLM的提示工程不在其研究范围。 |
| Deloitte/IBM/McKinsey等 | 文章所引6%一年ROI、75%未达预期、80%以上无EBIT影响等未逐条恢复原研究与分母，不能合并。 |

核[Project NANDA报告镜像](https://intelligengroup.com/MIT_State_of_AI_2025_Report.pdf) pp2–3、6–7关键段（PDF零基页1方法说明截图）、[BCG原文](https://www.bcg.com/publications/2024/wheres-value-in-ai)及[RAND官网报告](https://www.rand.org/pubs/research_reports/RRA2680-1.html)。三者时期、对象、成功定义与研究方法不同，没有模型代际同口径失败率时间序列。RAND明确列技术能力不足为可能根因之一，不能推出模型已无关。

### 2. 软件工程的证据与边界

- [GitHub 2022-09-07研究公告](https://github.blog/news-insights/research/research-quantifying-github-copilots-impact-on-developer-productivity-and-happiness/)（2024-05更新）所称约55%为指定编程任务用时比较，非全部真实生产任务、质量或维护成本。
- [Anthropic内部工作研究](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) 2025-08调查132名工程/研究人员、53访谈及Claude Code使用数据，报告约50%自评生产率提升、60%工作使用Claude、多数仅可完全委托0–20%；不能将这些数据解释为任务耗时统一下降80%。本文引用的80%未找到对应证据。
- Google 75%新代码、销售配额/财务周期/营销贡献等为作者转引，未独立核原始口径。工程工作也可能缺乏规格、可靠测试与确定性构建；财务等领域可以有结构化对账及明确校验。Bounded、Checkable、Structured、Verifiable是任务设计属性，不是某职业独占优势。

### 3. 可复用工作方法（本库综合）

作者建议先审计实际工作流，按判断需求分解确定性代码和模型调用，共享基础设施、保留模型可替换性、持续维护。85%代码/15%LLM、30–70%流程偏差、4周审计、5–10步及6个月部署路径是作者经验或建议，无统一分母、抽样或对照，不作为固定设计规范。

与[[20260825-enterprise-ai-workflow-redesign]]相互参照：先核真实案例、输入和结果，测异常与返工；为人机交接设置权限、验收及异常路径；按任务选择规则、模型或人工，独立比较质量调整后的完整成本、周期及下游效果。共享控制面不要求所有Agent共用一个进程、身份或上下文，也不能仅凭路由层认定模型可无损替换。作者同时销售企业AI部署服务，需独立验证。

## 回核

2026-11-29完整回读本地Raw及[Varick官网正文](https://www.varickagents.com/blog/if-ai-is-so-great-why-isn-t-it-working) L6–129相关段；核上述原始报告的关键方法和结果、GitHub公告索引及Anthropic正文L49–75。NANDA为第三方镜像，方法页截图成功，另页截图失败；未验证原始字节、完整微数据或复算，也未核所有转引。medium→low/mixed；原研究待正式来源晋升。

### 关联概念

- [[AI-Deployment-Valley-of-Death]]、[[AI-Ready-Organization]]
- [[Grindability-vs-Verifiability]]、[[Verifiability]]
- [[Machine-Readable-Processes]]、[[Agent-Orchestration]]、[[Building-Effective-Agents]]
