---
type: source-summary
title: "Reducing Hallucinations with the Ontology in Palantir AIP (Engineering Responsible AI, #1)"
created: 2026-08-02
updated: 2026-11-28
tags:
  - source-summary
  - palantir
  - ontology
  - agentic-engineering
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://blog.palantir.com/reducing-hallucinations-with-the-ontology-in-palantir-aip-288552477383"
---

# Reducing Hallucinations with the Ontology in Palantir AIP

> Palantir，2024-07-09，Engineering Responsible AI #1。Titan Industries虚构教学示例，无独立benchmark或失效率，medium为设计模式而非普遍效果。

## 编译摘要

作者指出生成目标不要求输出真实，缺少信息及生成错误可导致幻觉；明确承认模型改进可能降低幻觉概率，非训练无法改善或已证明不可消除。后训练、检索、工具、约束与人审可互补，不必采用单一产品。

| 缓解机制 | 示例及边界 |
|---|---|
| Query Ontology / OAG | 访问企业对象及元数据后，虚构分销中心列表示例由错变对；权限、源事实、检索覆盖、时效及结果解释仍需核验 |
| Trusted logic handoff | 以专用距离函数替代模型估算；原文将Haversine称travel distance，但公式估计球面大圆距离，不是道路距离、时间或实际可达性，业务判据必须区分 |
| Review queue | 库存短缺提案交专家批准/拒绝；不能证明所有审批正确、独立、有权或生产写回成功 |

原文明确即使提供工具也可能因模糊工单或参数错误产生不当建议。三组例子不是三层防御的独立消融、真实生产实验或覆盖全部失败模式。错误来源还有数据质量、查询语义、工具选择与结果转述；有出处的错误仍然是错误。确定性计算也可能使用错误公式、参数或过时数据。

## 本库综合与验收

按实际失败模式核任务契约、数据及授权、计算语义和真实结果。引用、调用成功、模型解释、审批与执行各为不同状态。选择合适的独立判据，分别测正常效用、错误、误拒/误放及成本；对外部写回核状态、授权、异步结果和补偿，见[[20260730-palantir-ontology-connecting-agents-to-decisions]]第65轮。HITL需适当信息、权限、时间、否决与升级，不把签字数当安全证明。其他历史人审比例本轮未重核，不从不同研究推导“审批在高风险场景最差”的普遍因果。

## 回核与局限（2026-11-28）

本地Raw L1–119及[官方原文](https://blog.palantir.com/reducing-hallucinations-with-the-ontology-in-palantir-aip-288552477383)三组示例与结尾；未验证实际坐标、工具源码、运行日志、模型版本、测试集或真实客户结果。Haversine距离定义的校准为本库数学方法意见，未复跑案例；不否定示例具体结果但不能从其确认业务最优路线。与同系列#2透明工具交接、#3开发期eval为互补主题，#3本轮未重核，不称三篇为独立效果验证。不新增基础设施。

## 关联概念

- [[Ontology]]、[[Transparent-Tool-Handoff]]、[[Deterministic-Retrieval]]
- [[Human-Governor-Agent-Operator]]、[[Escalation-Based-Human-Oversight]]
- [[Decision-Centric-Architecture]]、[[Validation-Pipeline]]
