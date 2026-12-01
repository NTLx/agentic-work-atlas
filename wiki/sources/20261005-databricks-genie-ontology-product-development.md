---
type: source-summary
title: "How Genie Ontology powers product development at Databricks"
canonical_url: "https://www.databricks.com/blog/how-genie-ontology-powers-product-development-databricks"
raw_state: full
source_raw:
  - "[[20261005-databricks-genie-ontology-product-development]]"
created: 2026-10-21
updated: 2026-11-28
tags:
  - source-summary
  - ontology
  - enterprise-AI
  - product-development
evidence_level: low
claim_type: mixed
source_locator:
  - "Genie Ontology 与 OntoRank 机制：开篇第 3–4 段"
  - "资产选择、跨系统搜索、SQL 与权限：Genie finds the right data"
  - "引用与 ontology snippet provenance：Review Genie’s citations"
  - "定时任务与 Agent 分享：Schedule the workflow; Turn the conversation into a shareable agent"
  - "通用 Agent 时间/token 主张：Genie finds the right data 后半部分；无独立 benchmark"
---

# How Genie Ontology powers product development at Databricks

> Nicole Esibov，2026-10-05。Databricks内部PM案例与产品演示，保留low效果证据、原index及哈希。

## 编译摘要

周度采用分析利用已有Google Doc模板；Genie查认证metric views、Pages、learned snippets，再搜索Drive/Jira并运行usage SQL，形成待审核文档。OntoRank依据认证、使用、作者等信号排序；引用展示来源和语义信息。作者追问增长原因、预测趋势、定时报告、生成共享Agent及follow-up ticket。未给分析准确、因果识别、预测误差、复用率、节省时间、成本或实际写入完整日志。认证与权威排序不是事实正确或风险授权；预测须明确假设、时间窗及回测，不能由相关资料确定因果。

## 当前文档新增的权限边界（2026-11-28）

[Genie Ontology官方文档](https://docs.databricks.com/aws/en/genie/genie-ontology)更新于2026-11-25：modeled knowledge（受治理语义）优先于learned snippets，冲突未解决可澄清；snippet权威评分还考虑新鲜度。不能直接编辑learned snippet，需改源资产或定义更权威的modeled knowledge。普通snippets按Unity Catalog源资产权限过滤，**External knowledge sources (Beta)生成的snippets对账户所有用户可见**；这项功能与Genie Search索引Google Drive/Jira/Confluence不同，不能将例外推广至全部外部文档。Genie Code不使用Genie Search内容。文档明确ontology snippets不支持customer-managed keys。当前配置、许可、范围、刷新延迟、撤销传播、缓存及衍生内容须另验；并非已发现客户实际数据泄露，也不能仅凭10月演示的permission-aware描述批准全部功能。

## 本库综合

将权威事实、自动学习候选、实际数据查询和文档证据分层；对错误/冲突追溯源及版本，独立验证修订效果。按用户和运行身份核实真实权限，尤其共享Agent、后台schedule及外部写入；原交互成功不证明复用者或后台身份得到同样合法结果，也不授权写入。对定时任务核依赖变化、实际终态、失败和通知，保留适当成本/风险控制。已有可靠指标定义及数据接口优先，不因产品功能引入新架构。

## 回核与局限

[原文](https://www.databricks.com/blog/how-genie-ontology-powers-product-development-databricks)正文、Genie finds the right data、citations、forecast、schedule及shareable agent段，并核11-25官方文档HTML。历史截图及完整session视频未重放，未取得实际租户、原始数据、query日志、评分器、调度与写入授权或独立测试；不确认所有功能历史和当前同一状态。无对照支持通用Agent必然更慢或昂贵。与[[20260901-databricks-genie-ontology-data-stack]]第62轮互补而非独立效果互证。

## 关联概念

- [[Enterprise-Ontology-Application]]、[[Ontology]]、[[Agentic-Analytics]]
- [[20260901-databricks-genie-ontology-data-stack]]、[[Company-Brain]]
- [[Validation-Pipeline]]、[[Decision-Quality]]

## 原文恢复（2026-12-01）

由历史 Git 提交 `27815b2dc8e9531665b8d73f2fb013bcc708ad85` 恢复既有 Raw；正文 SHA-256 与原 Registry 一致（`8f112a1e40e1241f21118e131f16ace15c4758f05773dd22293a26118efc6761`）。历史未恢复说明保留为当时状态；本次不改变编译判断。
