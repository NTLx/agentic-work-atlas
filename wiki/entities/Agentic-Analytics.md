---
type: entity
title: Agentic Analytics
aliases:
  - Agentic Analytics
  - Agentic Data Analytics
  - 代理式数据分析
definition: "以Agent作为数据分析入口或执行者，通过可靠数据、业务语义、受控工具、可追溯证据与验收支撑任务；技术栈按实际风险与需求选择。"
created: 2026-06-05
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - data-analytics
  - enterprise-ai
  - context-engineering
related_entities:
  - "[[Context-Engineering]]"
  - "[[Enterprise-AI-Learning-Gap]]"
  - "[[Machine-Readable-Processes]]"
  - "[[Knowledge-Compilation]]"
  - "[[Thin-Harness-Fat-Skills]]"
  - "[[Captain-Mindset]]"
  - "[[Company-Brain]]"
source_raw:
  - "[[20261008-nvidia-kdd-data-agent-harness]]"
  - "[[20260603-anthropic-self-service-data-analytics]]"
  - "[[20260727-langchain-agent-data-stack]]"
  - "[[20260925-databricks-spglobal-genie-mcp]]"
  - "[[20261022-latentspace-moshi]]"
---

# Agentic Analytics（代理式数据分析）

> [!definition] 定义
> 以Agent作为数据分析入口或执行者，通过可靠数据、业务语义、受控工具、可追溯证据及验收支撑任务。不同领域的风险与语义复杂度决定最低充分架构；不要求所有系统具备固定层数、技术栈或完整本体。

## 分析合同（本库综合）

| 职责 | 需独立验证的内容 |
|---|---|
| 数据基础 | 实体身份、grain、join cardinality、缺失/重复、时间、单位及币种、版本与刷新状态 |
| 业务语义 | 指标定义、维度、过滤、例外、适用范围、权威来源和责任；澄清歧义 |
| 执行接口 | 仅必要且获授权的查询、计算、文档读取；参数、预算、实际资源端限制及失败处理 |
| 验证 | 固定快照的数值/查询判据、语义正确、正常效用、权限和未知问题；防止循环验证 |
| 交付 | 实际查询、数据日期、来源、假设、未覆盖项、必要专业复核；生成答案非真实业务决策 |
| 改进 | 纠错候选、影响范围、留出回归、独立批准、实际生效及撤销 |

来源标注、认证、语义映射和授权是不同控制。结果有引用也可能错误；SQL成功不证明使用正确粒度或业务规则。不是每个分析问题都有唯一真值（预测、因果、情景及建议依假设）。依据实际问题选择确定性测试、对照、专家判断或不确定性表达。

## 关键数据点

[[20260603-anthropic-self-service-data-analytics]]（2026-06-03）厂商自报95%业务分析查询由Claude自动化、aggregate约95%准确；未披露该两指标完整分母和在线准确率估计。内部离线eval无Skill≤21%，引入后aggregate>95%、部分域约99%；直接grep数千SQL文件后准确率在任一方向变化<1pp，错误题约80%答案已在corpus，不能由原文推知所有检索均无用。自动生成语义定义曾比小型人审语义层差。离线准确率上线约95%→一月约65%是历史漂移案例；约90%数据模型PR同时改Skill，hook flags变更，不证明每次规则正确或必然强制阻断。对抗审查准确率原文称+6%（相对或pp未明），Token+32%、延迟+72%；非匹配生产TCO。三次连续文档加长净负、换便宜reviewer损失准确率且无明显提速。保留负结果及风险分层，非固定审查次数或普遍提升。

[[20260727-langchain-agent-data-stack]]（第61轮）约40倍请求量、30天近100% provisioned用户及约2200 conversations，非相同质量、成本的净产能对照；evals当时为计划。dbt、semantic model、guides、endorsement、实现追溯和反馈提供另一实例，不与Anthropic离线准确率混算。

[[20261008-nvidia-kdd-data-agent-harness]]：固定小模型竞赛，SQLite统一结构化访问，schema scout预检、受限工具、按需prose_helper、视频预处理、单一原子输出、trace及选择性重复尝试。作者称KGMON第二；赛事最终榜第二队名为NV Data Explorer、final score 0.6109（A .5782/B .6167），未获得队名映射证据，不将其分数归给KGMON。排名/综合分非生产准确率。未见单因素消融数值，不能证明少工具是成绩的唯一原因。单一接口非完整权限隔离，原子文件写入非整个分析事务；temperature=0及多数一致非正确性证明。

## 语义、组合与权限

[[20260901-databricks-genie-ontology-data-stack]]：六类渐进治理（数据基础、元数据、语义、可信资产、访问、评估）；人明确建模核心概念，长尾从受治理资产检索与推断。产品所称Ontology不必然是OWL形式本体；主外键是informational而非强制约束，需要实测唯一性、引用、grain及跨源身份。Chat benchmark验证SQL答案与Agent mode LLM judge不同，按权限/时间/版本绑定oracle，详见该页。

[[20260925-databricks-spglobal-genie-mcp]]：SME按dataset group维护表语义、可信例子及benchmark，managed MCP ask/poll，FastMCP代理按商品/跨域组合，LLM路由后综合。商品域分割是当地选择，不保证跨域语义一致或正确路由、所有权限继承、认证传播及安全。对委派身份、poll IDs归属、跨域聚合、查询预算、取消、缓存/衍生结果和审计按实际实现核验；不把协议层的工具命名或proxy视为隔离。厂商自报months→days、SME认可SQL等，缺完整样本/数值、独立效果或权限测试。

[[20261022-latentspace-moshi]]既有编译描述交易信息清洗、语义组织、用户上下文及push/pull注意力路由。本轮仅回看实体历史段落，未重核访谈；“4秒300个新东西”等不作为性能实证。相关性/推荐与答案准确、真实交易决策不同；源分歧或时间差非直接交易信号。

## 前提与局限性

2026-11-28回核Anthropic本地Raw（短摘编）和官方正文/方法，NVIDIA正文/赛事榜、Databricks两篇官方正文及Genie Ontology本地Raw，LangChain沿61轮。未获得内部真实数据、eval样本、模型与权限配置、完整竞赛复现、逐工具性能或独立收益对照。固定eval切片与按依赖重跑、真实查询证据及独立oracle有助定位回归；离线通过仍可能线上沉默失败，需按风险处理、复验和人工签核。统一来源不意味着将所有数据物理搬迁；以现有最小可用工具及语义资产开始，不新增实际基础设施。

## 关联概念

- [[Context-Engineering]]、[[Knowledge-Compilation]]、[[Company-Brain]] — 来源选择与可复用知识。
- [[Build-First-Business-Ontology]]、[[Machine-Readable-Processes]] — 语义及验证边界。
- [[Validation-Pipeline]]、[[Agent-Verification]] — 真实结果及独立验收。
- [[Enterprise-AI-Learning-Gap]]、[[Thin-Harness-Fat-Skills]]、[[Captain-Mindset]] — 经验、执行与责任。
