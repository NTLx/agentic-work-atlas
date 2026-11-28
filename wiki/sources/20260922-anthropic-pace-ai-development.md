---
type: source-summary
title: "Measurements for understanding the pace of AI development inside frontier labs"
canonical_url: "https://www.anthropic.com/institute/measuring-pace-of-ai-development"
raw_state: index
original_raw_file: "20260922-anthropic-pace-ai-development.md"
original_body_sha256: "ba0f61fc8f9e47a68674eee66afbfbc79a33b19f7d17e389ad48ff3f3e7a56f6"
indexed_at: "2026-09-22"
created: 2026-09-22
updated: 2026-11-29
tags:
  - source-summary
  - ai-rd-automation
  - agent-oversight
  - frontier-labs
evidence_level: medium
claim_type: mixed
source_locator:
  - "(1) Measuring AI-led AI R&D：Automation Index、AL0–AL5 与 August 2026 snapshot"
  - "(2) Measuring oversight of AI agents：coverage、review latency、escalation rate"
  - "(3) Measuring compute allocation：July 13–20 compute snapshot"
  - "Appendix / Measuring AI-led R&D：15k granular tasks、542-node frozen tree、judge/human comparison"
  - "Appendix / Oversight of agents：persistent identity 与 open communication"
---

# Measurements for understanding the pace of AI development inside frontier labs

> Marina Favaro、Phillie Wright。[官方正文及Appendix](https://www.anthropic.com/institute/measuring-pace-of-ai-development)于2026-11-29回核。网页未明确发布日期，保留本地剪藏日09-22及历史索引/hash。

## 编译摘要

### 1. R&D Automation Index

- 2026-07每周从模型研发各部门随机抽20%员工，Claude基于Slack与内部文档抽取约15000细粒度任务，整理为542节点、378叶节点固定树。每人每周权重1、均分其任务，不是实测工时、经济价值或任务计数。独立Claude judge按Epoch AI的AL0–5评分，回溯月仅可见该月及之前证据。
- 2026-08固定篮子中约26%工作权重AL4（AI leads，人监督），90%以上AL3+（collaborates或更高），无测量子集AL5（无需人工参与）。不能转述为26%员工/工时/所有实际工作已自主完成，或模型自主研发继任者。AL4例：人触发并决定上线；AL5例：系统自行发现、修复、验证、上线，仍可接受反馈。
- 人员不看模型证据及评分独立评级，作者报告模型—人完全一致59%、人—人35%、模型—人相差≤1级97%；是评分一致性非准确率。冻结7月篮子便于比较但可能漏新任务；作者另以1月篮子检查2–7月新颖任务数无上升，受粒度限制，不证研发结构永不变。

### 2. 监督与资源投入

- 2026-08最常用内部平台约30000个同时存在的research/engineering agents。该平台动作100%通过online monitor、100%被offline monitor ingest，前者通常秒级，人工在一周内审查被阻断动作；超过10亿决策中约0.002%被阻断（约1/47000）。离线每周约10万transcripts被flag、经多个分类器复查后约50最高优先级项升级人审；约每千transcripts 1–2条被flag。决策、动作、transcript和人工工单不可混为一个分母。覆盖不等于召回率、有效审查或所有危险行为可检测。
- 7月13–20日动态算力快照，AI R&D算力约6%用于安全、AI-driven AI R&D算力约12%用于安全；分类以主要目的为准，安全与能力同等计后者，不含独立safeguard classifier算力。约1万训练/评估运行抽约14%，向算力大者加权；推理会话不可见时以团队或默认研发归类。标签best effort，非审计完成。
- 作者报告人与分类器聚合估计约1–2个百分点差，非逐项准确率。资源占比不是安全效果、人员投入或会计支出；单周不能推趋势。第三方监督为计划，既有独立红队另有报告，本轮未回读。

### 3. 对标与局限

- [[Recursive-Self-Improvement]]：任务篮子、执行角色和自主度是过程测量，非完整RSI标量。
- [[Agent-Observability]]、[[Distinct-Principal-Identity]]、[[Escalation-Based-Human-Oversight]]：独立身份、可归因操作、覆盖、延迟及升级分别验收；不把少阻断或少人工升级当低风险。
- 需要统一任务分类、版本和权重、可复核来源、独立裁判及真实安全评测才可跨实验室比较。未取内部任务、分类、轨迹及算力数据，未复算统计或恢复原索引全文hash，维持medium/mixed。

### 关联概念

- [[Recursive-Self-Improvement]]
- [[Agent-Observability]]
- [[Distinct-Principal-Identity]]
- [[Escalation-Based-Human-Oversight]]
