---
type: entity
title: Company-Brain
aliases:
  - Company Brain
  - 公司大脑
  - Context Layer
  - 上下文层
  - Organization Brain
definition: "让获授权的人和Agent能够检索、理解、核验并适当更新组织知识的设计视角；按实际来源、权限、时效及反馈验收，不绑定特定存储。"
created: 2026-06-23
updated: 2026-12-18
evidence_level: medium
claim_type: mixed
tags:
  - knowledge-management
  - organizational-design
  - context-engineering
  - AI-native-org
related_entities:
  - "[[Context-Engineering]]"
  - "[[Knowledge-Compilation]]"
  - "[[Progressive-Disclosure]]"
  - "[[LLM-Wiki]]"
  - "[[Skill-Chains]]"
  - "[[Agent-Harness]]"
  - "[[AI-Native-Engineering-Org]]"
  - "[[Agentic-Analytics]]"
source_raw:
  - "[[20261217-latentspace-langchain-state-of-agent-engineering]]"
  - "[[20260608-become-ai-native-org]]"
  - "[[20260727-langchain-agent-data-stack]]"
  - "[[20260902-meta-organizational-second-brain]]"
---

# Company-Brain（组织知识基础设施）

> [!definition] 定义
> 让获授权的人和Agent能够检索、理解、核验并适当更新组织知识的设计视角。LCA的folder/Markdown是一个实现；不要求复制公司所有信息、唯一存储技术或完美覆盖。

## 知识生命周期

| 阶段 | 可验证合同（本库综合） |
|---|---|
| Capture | 按实际授权与保留策略收集必要源材料，记录身份、来源和时间；允许覆盖缺口 |
| Curate | 区分事实、观点、决定、历史与候选经验，检查冲突、敏感性和有效范围 |
| Store | 以适当结构保存权威版本、来源及权限；索引/向量与原文可互补 |
| Execute | 按任务和访问权限加载最小充分上下文，核验当前规则及真实业务状态 |
| Experience | 记录实际结果、纠正及待证假说；候选反馈可受控保存，晋升知识和规则需独立验证 |

[[20260608-become-ai-native-org]]的原型与提案链只支持咨询方实例：约3–4min生成假想提案草稿，人工审核发送；未证明所有组织视野完整或客户价值增长。Capture/Curate/Store/Execute/Experience是组织描述，非必需每小时cron、全部痕迹永久回流或无差别共享。原始未审反馈可以隔离记录，不自动成为可信知识或操作指令。避免丢失有价值反例或泄露敏感信息。

## LangChain GTM Agent：真实业务状态与可复用语义分离（2026-12）

[[20261217-latentspace-langchain-state-of-agent-engineering]]（22:24–29:07）进一步披露其内部 GTM Agent 集成客户对话、CRM、Slack、数仓，兼具问答与主动提醒；自述约 50 个 Skill、3 名全职工程人员，公司约 400 人，均为粗估。该实践建立在前置数据工程、dbt 语义及受控访问之上；与 [[20260727-langchain-agent-data-stack]] 同源互补，非独立效果验证。

Skill 保留来源字段、口径及查询方式；快速变化的状态从权威系统按需读取，适合分析的源经授权进仓库，按数据新鲜度、权限、成本、查询模式混用，避免复制一切或缓存过期为真。将私有账户数据与可审核的业务流程经验分离；业务实际结果的外部反馈与 trace 关联后才能诊断，有效复用必须经过验证。共享知识不等于共享访问/写入权。内部产品需要实际 owner、维护及价值验收，但不能按该公司规模推导其他组织固定投入比例。

## 两种专业领域实现

**Meta合规Second Brain**（[[20260902-meta-organizational-second-brain]]）：200+文件区分position、taxonomy/vocabulary、routing index、gateway，YAML显式依赖；高频高密度的组织立场进wiki，长尾情境证据用RAG按需检索。recipes引用知识并描述程序，checkpoint及escalation保留专家决策。提取反馈与归因分离，最小编辑→独立上下文审查与lint→原场景盲回放/回归→专家批准→加入测试集。作者以材料是否含答案区分知识缺口、程序错误及专家歧义；还需检查检索遗漏、陈旧冲突、权限、模型执行和判据本身，不能强制唯一归因。路由规则非资源授权，fresh context非无共享偏差，旧回归集也可能失效。

**LangChain数据栈**（[[20260727-langchain-agent-data-stack]]）：dbt表/列及grain定义、语义模型、Git管理workspace guides、endorsements、dbt实现追溯、observability反馈。endorsement由数据团队维护，变更需review，是来源偏好信号而非访问授权、数据正确或时效证明；覆盖不足/过度均需治理。文章明确evals与自动化context suggestions为后续计划，不将当前反馈等同回归门禁。

## 关键数据点

- Meta 2026-09-02自报重构后每turn消耗Token约降80%，非整任务、总成本或匹配质量实证；六周三个sprint、专家称几乎总是有用、单次评估days→minutes、zero regressions，缺样本、判据、失败重试、完整测试集及独立对照。30秒review为作者概括，非普适验收时限。
- LangChain 2026-07-27自报Agent约承接3人数据团队可直接处理量40倍的请求，近100% provisioned用户（约公司1/3）过去30天使用、约2200 conversations、月均23/用户，六周迁离旧BI；约70% read-only/30% Agent access。权限与活跃口径近似且不同，不能说全公司均用Agent，40x不是等质量问题的净产能/成本测量。80%高频覆盖是建议，不是达成率。
- 以上不同案例支持可读、可版本化、来源明确的知识与反馈回路设计，非独立验证同一系统收益。

## 前提与局限性

2026-11-28复核Meta官方正文、LangChain Raw及官方正文；LCA沿60轮转录。未取得私有知识库、评估样本、内部权限/治理日志或独立复跑。存储、检索、授权、证据与知识晋升是不同职责；Markdown可配语义索引，向量库可含可读原文及权限，LLM Wiki也支持人阅读与编辑，非互斥类别。共享上下文范围以任务和风险决定，不默认所有人/Agent可访问所有组织知识。撤销需处理源、索引、缓存、衍生知识和版本；Git可回滚文件非自动撤销业务后果。现有Wiki结构优先，未引入新Schema或基础设施。

## 关联概念

- [[Knowledge-Compilation]]、[[LLM-Wiki]]、[[Progressive-Disclosure]]、[[RAG-vs-LLM-Wiki]] — 知识与检索。
- [[Context-Engineering]]、[[Context-Rot]]、[[Shared-Memory-Contamination]] — 时效、来源及污染。
- [[Skill-Chains]]、[[Lessons-MD-Self-Improvement]]、[[Validation-Pipeline]] — 反馈晋升与验收。
- [[AI-Native-Engineering-Org]]、[[Agentic-Analytics]] — 组织与领域应用。
