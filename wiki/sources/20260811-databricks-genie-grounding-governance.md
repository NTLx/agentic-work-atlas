---
type: source-summary
title: "How to ground Genie Agents in both structured data and documents without losing governance"
created: 2026-08-13
updated: 2026-11-29
tags:
  - source-summary
  - enterprise-ai
  - identity
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://www.databricks.com/blog/how-ground-genie-agents-both-structured-data-and-documents-without-losing-governance"
---

# How to ground Genie Agents in both structured data and documents without losing governance

> 来源与证据定级：Doyoung Jung（Databricks）2026-08-10 官方博客，厂商最佳实践类内容。取 `low`：单源（Databricks 官方）、营销/产品叙事（Genie/Unity Catalog/ABAC 皆其产品）、无独立评估或对照组；但其机制描述（row filter / column mask / volume 授权 / AIM 身份同步）具体且与技术事实可核对，故 claim_type 为 `mixed`。

## 编译摘要

### 1. 浓缩

- **核心结论1：Agent 治理契约（Governance Contract）应放在数据层（catalog），而非模型层——"Unity Catalog，不是模型，是安全边界"。**
  - 关键证据：Genie Agents 以终端用户凭证运行；object privileges / ABAC / row filters / column masks 在查询时按用户组逐行逐列过滤，每个答案离开 Lakehouse 前已在数据层被过滤。反模式：给 agent 宽泛访问、靠 prompt 在模型层过滤结果——"向审计员解释'我加了句指令说不许显示受限数据'不是可辩护的治理控制"。SQL 示例（mask_email UDF + ABAC policy `MATCH COLUMNS has_tag_value('pii','email')`；region_filter + ABAC）。
- **核心结论2：身份是治理可靠性的地基——AIM（Automatic Identity Management）+ JIT 供应让治理成为连续性而非快照。**
  - 关键证据：IdP 是事实源（Entra/Okta 同步用户/组/成员，无需 SCIM）；八月文章声称身份变化随同步反映；下一次查询立即生效的说法与11月AIM文档的缓存和令牌边界不一致，见下方补证。
- **核心结论3：结构化数据与非结构化文档纳入同一治理平面（Unity Catalog Volumes），文档授权约束可用证据范围（历史与当前访问行为见补证）。**
  - 关键证据：Volume 与表同为 securable（`GRANT READ VOLUME`）；八月文章将附加volume称为必需源（缺任一READ VOLUME不可使用Agent）；11月文档改述为仅利用有权访问的volumes，见下方补证；volume 是最小 securable 单位（不能挑文件授权）→ 设计原则"每个 volume 一个受众"；文档格式覆盖 PDF/Office/图像/Markdown。

### 2. 质疑

- **关于"catalog 即安全边界"的质疑**：Databricks 厂商博客，主张直接服务于其产品（Unity Catalog/ABAC/Genie）叙事；未与"模型层 guardrail + 最小权限 agent 身份"方案做对照基准，"catalog 是唯一安全边界"是架构主张而非实证结论。
- **关于身份依赖的边界**：作者自认"治理可靠性只与身份评估的可靠性相当"；外部暴露（MCP/API）场景下不一定能获得 end-user 身份（Service Principal 鉴权时），需 U2M/M2M/OBO 特殊处理——"以用户凭证运行"并非处处成立。
- **关于表达力上限**："零 per-user prompt engineering"隐含假设所有权限语义都可用 row filter / column mask / governed tag 表达；复杂动态规则（依赖查询内容的上下文敏感控制）与性能成本（逐行 SQL UDF）未给出基准。
- **关于粒度成本**：volume级授权需要预先规划不同受众的数据分区；是否需要不同Agent取决于版本、可见性、必要数据完整性及运维合同。
- **关于验证方式**：作者建议"通过 impersonation 测试，不是通过 inspection 测试"——承认策略正确性难以静态审阅，需以各组身份实际查询对比响应（回归测试），间接承认配置复杂性与出错面。

### 3. 对标

- **跨域关联1（身份与委托）**：终端用户委托与[[Distinct-Principal-Identity]]可组合：Agent主体身份、用户委托及数据源授权分别约束，不是互斥两极；须按实际身份链和权限上限验收（综合判断）。
- **跨域关联2（策略即代码）**：ABAC policy + governed tags 即 [[Policy-as-Code-for-Agent-Governance]] 在数据目录层的实现——执行点不在 agent runtime 而在数据层，策略随 agent 扩展自动传播（综合判断）。
- **跨域关联3（信任面收缩）**：把安全边界下沉到数据目录层，缩小 agent 的信任面——与 Zero Trust 思想（不再默认信任、每请求按身份评估）同构；Agent 只负责"如何查询"，不负责"能否看到"（综合判断）。
- **跨域关联4（AI-ready 前提）**：该模式要求组织先具备身份同步、数据打标（governed tags）、数据资产盘点——正是 [[AI-Ready-Organization]]"数据基础是第一优先级"的落地形态（综合判断）。

## 当前文档补证（2026-11-29）

全文回读本地Raw L1–190及[2026-08-10原文](https://www.databricks.com/blog/how-ground-genie-agents-both-structured-data-and-documents-without-losing-governance) L24–129。Brickstore明确为虚构零售商示例，不是实测生产客户。保持low/mixed，发布时架构描述和当前合同分别记录：

- [AWS AIM文档（2026-11-23更新）](https://docs.databricks.com/aws/en/admin/users-groups/automatic-identity-management/) L8–39、101–134：适用identity-federated workspace；Entra支持嵌套组/服务主体，Okta不支持嵌套组。组成员刷新随鉴权等事件触发：距上次同步不足10分钟不刷新，10–40分钟异步刷新（触发请求可能仍用旧组），超过40分钟先刷新再完成请求。外部identity API可按文档强制刷新，不能将其泛化为每条Genie请求实时强制同步。IdP删除后的自动停用不自动撤销personal access tokens，需按文档处理；不证明所有令牌仍可使用。撤权验收须查缓存、已有会话、实际权限、令牌、派生数据与审计。
- [AWS Genie volumes文档（2026-11-23更新）](https://docs.databricks.com/aws/en/genie-agents/volumes) L9–51、75–115：Public Preview，文件分析仅Agent mode；若无部分附加volume的READ VOLUME权限，仅使用可访问volume回答，与八月必需源叙述不同。仍按整个volume附加而非文件子集；仅managed volumes支持内容搜索，外部volume不支持；需区域能力与相应entitlement。每Agent最多10 volumes，默认每索引volume最多10,000文件（启用file events可支持更大），跳过超过100MB或500页的文件。部分地区需cross-Geo processing。无权、未索引、跳过文件与无匹配结果不应混作“事实不存在”。不能把八月产品行为或当前AWS预览推广到所有云、版本和配置。
- 权限继承并非端到端安全证明：MCP/API的服务主体、用户委托、外部工具、索引、缓存、答案再分发均须独立核权限及实际结果。基于授权身份做正反测试，覆盖变更/撤销/错误状态。未登录客户workspace、实测权限同步、越权防护或性能；新增文档待正式晋升。

### 关联概念

- [[Policy-as-Code-for-Agent-Governance]]
- [[Distinct-Principal-Identity]]
- [[AI-Ready-Organization]]
- [[Custom-Policy-Guardrails]]
- [[Agent-Verification]]
- [[Ontology]]
- [[Knowledge-Graph]]