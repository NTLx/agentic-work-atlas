---
type: entity
title: Zero-PHI Policy
aliases:
  - 零 PHI 策略
  - Zero-PHI
definition: "将敏感健康信息的识别、最小化及去标识检查前移至模型和工具调用边界的隐私设计目标，不等于已证明零残留或满足合规义务"
created: 2026-05-10
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - Privacy
  - ai-safety
related_entities:
  - "[[Agent-Orchestration]]"
  - "[[Agentic-Engineering]]"
  - "[[Hardware-Sovereignty]]"
  - "[[Corrective-RAG]]"
  - "[[Reflexion]]"
  - "[[Verifiable-Agent-Engineering]]"
  - "[[Long-Lived-Credential-Risk]]"
source_raw:
  - "[[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]"
---

> [!definition] 定义
> Zero-PHI 是 OncoAgent 作者提出的隐私设计目标：在 Ingestion 中识别替换患者相关标识，将处理后的表示存入状态，作者称丢弃原文。目标是下游模型不接收 PHI；实现效果取决于识别覆盖、真实数据路径、权限和测试，不是零泄露或设计即合规的证明。

## 关键数据点

- **执行位置**: 作者称 Ingestion 首步在 LLM 前；原文拓扑却是 Router → Ingestion → RAG，须确认 Router、日志、checkpoint、工具及异常路径是否接触原始数据
- **脱敏范围**: 患者姓名、出生日期、MRN 号码、地址、机构标识符
- **替换方式**: 用临床中性占位符替换
- **合规标准**: HHS HIPAA 去标识指导区分 Expert Determination 与 Safe Harbor；仅替换示例字段不足以满足要求。Safe Harbor 还需满足规定标识符处理和无实际知情等条件；不能由节点名推断合规。
- **作者设计**: 处理后表示进入 AgentState，作者称丢弃原文；没有验证 UI、日志、checkpoint、缓存或外部服务的残留
- **OncoAgent 位置**: 原文 Router 在 Ingestion 前；Zero-PHI 在 RAG 前。不得假定所有节点和工具均不见 PHI；本地推理也有 Featherless.ai fallback，须按授权阻断不允许的外传
- **状态管理**: thread_id 关联 PatientMemoryStore，非身份认证或访问隔离证明

## 为什么它不是普通脱敏

普通脱敏常发生在日志、导出或人工审查阶段，默认系统内部仍能看见原始数据。Zero-PHI 的差异在于把隐私边界前移到 Agent 执行图的入口：目标是约束所有模型调用、检索、校验、格式化及持久化路径的可见数据。

这会改变系统设计：

- 不仅依赖 prompt，而将最小化与检查落实到运行时边界。
- 通过前置处理减少模型接触 PHI 的机会；残余标识和再识别风险仍需测试。
- 日志、trace、RAG query、重试及 fallback 均需覆盖测试，不能假定自动脱敏。
- 人工接管仍可通过受控系统查看原始病历，而不是让模型上下文携带原文。

因此 Zero-PHI 是 [[Verifiable-Agent-Engineering]] 的一个数据边界模式：先减少 Agent 能犯错的空间，再谈模型安全。

## 前提与局限性

- **前提**: 需按数据类型与适用法域选择可靠识别与去标识方法；正则/NER 有漏检和误检，不能只验证已知示例。
- **前提**: 脱敏不能损害临床语义，占位符需要保持上下文可理解性
- **局限性**: 确定性规则可能遗漏非标准格式的 PHI
- **局限性**: 仅覆盖健康信息领域，其他敏感数据类型需要类似但不同的策略
- **局限性**: 如果脱敏破坏关键临床上下文，例如年龄、时间线、病灶位置或家族史，系统可能降低医疗推理质量
- **局限性**: Zero-PHI 不能替代访问控制、审计、保留期限、数据出域审查和专业责任；去标识与临床效用应分别验证。
- **回核依据**: OncoAgent Raw §3.1、§3.6、§5.4、§6.1及已校准 Source；[HHS 去标识指导](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html)（术语与法规勘误，待正式来源晋升）。未运行原型、核实际网络或判断具体系统合规。

## 关联概念

- [[Agent-Orchestration]] — Zero-PHI 节点是 Agent 编排中的数据预处理环节
- [[Agentic-Engineering]] — 隐私前置是 Agentic 工程中处理敏感数据的最佳实践
- [[Hardware-Sovereignty]] — 本地部署降低数据出域风险，Zero-PHI 降低模型上下文风险
- [[Corrective-RAG]] — 去标识化后的查询进入检索与评分流程
- [[Reflexion]] — Critic 的输入必须纳入同一数据边界验收
- [[Verifiable-Agent-Engineering]] — Zero-PHI 是把隐私约束变成可验证工程边界的例子
