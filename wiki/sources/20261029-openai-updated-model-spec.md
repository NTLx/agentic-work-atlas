---
type: source-summary
title: "An updated Model Spec for more capable and beneficial AI"
canonical_url: "https://openai.com/index/updated-model-spec/"
raw_state: index
original_raw_file: "20261029-openai-updated-model-spec.md"
original_body_sha256: "075f539c8baf2d8fb6298a7fd26f2e4de05ae6f3ff433e5c0f6770e3f6439651"
indexed_at: "2026-11-30T09:30:34Z"
created: 2026-11-30
updated: 2026-11-30
tags:
  - source-summary
  - governance
  - agent-security
evidence_level: medium
claim_type: mixed
source_locator:
  - "Organizing the Spec around core values"
  - "New and retired sections"
  - "What comes next"
---

# OpenAI Model Spec：价值、意图与授权的分层

> OpenAI，2026-10-29；[公告](https://openai.com/index/updated-model-spec/)；[同日版本规范](https://model-spec.openai.com/2026-10-29.html)。2026-11-30 阅读公告及定向回核规范的上下文、监督、agency、副作用条款，未逐条审查全部规范。规范是目标行为的第一方证据，不是现有模型遵从率或安全效果证明。

**原文保留边界**：官方公告及版本化规范可回查；Registry 哈希为临时来源登记正文的哈希，并非原网页全文哈希。

## 编译摘要

### 1. 浓缩

- **行为规范从细粒度规则的集合转向明确阐释价值与权衡。** 公告列出五项价值：忠实于人的意图、减轻伤害、诚实透明、支持人的自主性、关照受影响者；具体约束仍存在，许多默认行为可由有权主体覆盖，不能把价值理解为任意覆盖规则的权限。
- **意图解释与指令授权是不同问题。** 更新的 chain of command 与上下文条款分别处理指令冲突和意图推断；历史信息可以辅助判断，却不因相关性自动拥有指令权。规范同日版强调保持可纠正性、在约定自治范围内行动、对不可信数据默认不授予指令权。使用上下文应考虑来源、时效、受众及用户控制。
- **模型应增强人的选择能力并处理真实副作用。** 新增有关自主性与社会规范的默认指导，扩展副作用条款，减少具体文风规定，仍保持客观性等更强默认要求。官方承认实际模型尚未完全达到规范；公告未报告新训练方法的结果。

### 2. 质疑

- 价值解释有助覆盖未预见场景，但价值之间可能冲突；从抽象价值到具体行为仍需可重复案例、冲突处理及授权检查。不能由规则精简推出对齐效果提升。
- 推断真实意图不能成为越过授权或隐性替用户决定的理由；个性化记忆的相关性、真实性、权限、时效不同。第三方材料与受信策略应有明确来源区别。
- 对行为规范的遵从不能替代模型外权限、预算、审批、隔离与实际效果核验。文章无违规率、跨模型版本对照、对抗评测或长期部署数据。

### 3. 对标

- **规范与强制执行（综合）**：在企业 Agent 中，将行为目标、可信指令层级、用户可纠正的上下文推断、外部工具权限、风险门与审计回执分别设计；参见 [[Agent-Security]]、[[Policy-as-Code-for-Agent-Governance]]。模型可以提出有价值的风险判断，执行权仍由独立的可信系统检查。
- **人的自主性（综合）**：用实际选择权、撤销能力、可理解的证据和真实干预机会评估人机治理，而非只计批准点击率。关联 [[Human-Governor-Agent-Operator]]。
- **上下文工程（综合）**：将历史记忆视作带来源和时间属性的证据而非隐式授权；在任务相关性与隐私之间做最小必要选择。适用于长期记忆、RAG 和组织知识系统，具体实现需按工作流验收。

### 关联概念

- [[Agent-Security]]
- [[Policy-as-Code-for-Agent-Governance]]
- [[Human-Governor-Agent-Operator]]
- [[Agent-Containment]]
- [[Context-Engineering]]

编译方式：三步编译法；Skill: none；direct execution。证据等级 medium 指可核的规范目标与未验证的部署效果并存。
