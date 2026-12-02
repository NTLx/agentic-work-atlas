---
type: source-summary
title: "How Microsoft Ships AI Agents at Enterprise Scale"
created: 2026-07-14
updated: 2026-11-29
tags:
  - source-summary
  - agent-harness
  - production-agents
  - evaluation
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://blog.bytebytego.com/p/how-microsoft-ships-ai-agents-at"
---

# How Microsoft Ships AI Agents at Enterprise Scale

## 编译摘要

### 1. 浓缩

ByteByteGo 2026-07-13对Microsoft Core AI产品VP Marco Casalaina的访谈报道。文章称80,000+企业在Foundry构建应用、M365 Copilot服务20M+用户、第一方Agent月活年内增长6倍；为报道规模口径，非付费活跃Agent、实际成功率或独立审计。受访者认为Harness与模型同样重要，列推理、运行时、可观测治理、身份、上下文五层；Opus 4.8接入重新调整Harness和复测为其案例，未公布对照结果。不能据此推断生产故障几乎都不是模型问题、传统软件确定性或架构普遍最优。

上下文部分提出Foundry/Fabric/Web/Work IQ及多源迭代检索：规划、查询、评价、精化/切源、有限失败返回。工具发现也是按需上下文候选；不等于工具授权。身份和行动面分离，Entra、Work IQ和工具边界的分类器是厂商描述；不能仅凭命名身份、分类器或目录记录证明最小权限、完整审计及无注入风险。

评估部分描述生产流量抽样、部署前门控、任务特定rubric、基于trace草拟准则和Agent Optimizer生成候选并评分。自动优化是产品主张，未给效果量或足够独立验收证据；评分器、数据与变更权限须保护，先独立留出集验收再受控发布。Chronicle、未来Agent自我改进属于受访者例示与预测。

### 2. 官方交叉核查

[Microsoft Build 2026 Foundry IQ公告](https://devblogs.microsoft.com/foundry/build-smarter-agents-faster-with-foundry-iq/) L20–29、58–102：知识库/部分来源及MCP server为GA；Work IQ、Fabric IQ等多源连接能力为preview，Web IQ作为MCP知识源有limited access，不能混为同一成熟度。公告称相对single-shot RAG召回最多改善54%、相对既有方案answer quality最多改善20%；未在此公告给完整分母及效果定义，非普适提升、独立复现或业务ROI。

[Microsoft Ignite 2026公告](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/)公开搜索摘要提到Serverless预计2026-12 GA；仅作历史版本区分提示，未全面核新版本，不将7月访谈视为当前产品能力清单。具体接口、权限、SLA、收费及成熟度应在部署时按正式文档与运行验证。

### 3. 对标与局限

- [[Retrieval-as-a-Subagent]]、[[Context-Engineering]]：有限检索恢复、来源授权和证据充分性；不把一次检索失败当作无事实或所有RAG固有缺陷。
- [[Distinct-Principal-Identity]]、[[Agent-Verification]]：区分识别、访问授权、执行、审计及结果验收；分类器不代替硬控制。
- [[Rubric-Based-Evaluation]]、[[Harness-Engineering]]：固定目标与保护评分标准，控制候选发布、隐私及回滚；不能把模型评分优化等同遗传算法或已证自我改进。

## 回核

2026-11-29完整回读本地Raw（L1–末尾）；官方Build公告关键段及Ignite更新搜索摘要交叉核查。保留历史访谈身份和日期；未独立核80k/20M/6x规模、所有功能、内部日志、原访谈录音及产品效果，未运行SDK或服务。medium/mixed（厂商访谈及官方功能说明），外部补充待正式晋升。

### 关联概念

- [[Agent-Harness]]、[[Harness-Engineering]]、[[Context-Engineering]]
- [[Retrieval-as-a-Subagent]]、[[Rubric-Based-Evaluation]]
- [[Distinct-Principal-Identity]]、[[Agent-Orchestration]]、[[Agent-Verification]]
- [[Forward-Deployed-AI-Enablement]]、[[Building-Effective-Agents]]
