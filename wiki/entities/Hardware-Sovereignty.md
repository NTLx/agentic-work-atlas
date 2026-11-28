---
type: entity
title: Hardware Sovereignty
aliases:
  - 硬件主权
definition: "组织对AI计算、模型运行、数据路径及关键依赖具备实际控制、选择、替换及退出能力；部署位置不是充分条件。"
created: 2026-05-10
updated: 2026-11-28
tags:
  - infrastructure
  - Privacy
  - Enterprise-AI
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Zero-PHI-Policy]]"
  - "[[Agent-First-Enterprise]]"
  - "[[Layered-AI-Sourcing]]"
  - "[[Evaluation-Set]]"
source_raw:
  - "[[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]"
  - "[[MachinaCheck Building a Multi-Agent CNC Manufacturability System on AMD MI300X]]"
  - "[[The Return of the Deployment Company]]"
  - "[[20260831-the-price-of-entry-to-the-frontier]]"
---

# Hardware Sovereignty（硬件主权）

> [!definition] 定义
> 组织对AI计算、模型运行、数据路径及关键依赖具备实际控制、选择、替换及退出能力。自托管、专用云或混合部署是候选方式；本地位置、硬件所有权或开放权重均不自动保证主权、安全和合规。

## 关键数据点

- [[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]（HF社区技术预印本，2026-05）：作者自报MI300X 192GB运行训练/RAG/推理/UI，Tier1显存约64GB，保留Featherless.ai远程fallback。56x为合成病例生成吞吐6800 vs 120 cases/hr（约56.7x），6x为50min相对5h初始估计，非匹配硬件比较或ROI；1339 steps、11.3–16s/step与50min缺运行口径解释，不能合并为经验证的训练性能。未完成大规模临床验证、代码/权重发布为当时计划。不能认定严格air-gap、临床适用或已验证Zero-PHI。
- [[MachinaCheck Building a Multi-Agent CNC Manufacturability System on AMD MI300X]]既有编译为黑客松演示的本地几何解析和模型推理；本轮仅回读编译与Raw首段，不核销，不据此验证无出站数据、正确率或客户NDA适用性。
- [[The Return of the Deployment Company]]第64轮：云方案有示例金额、本地方案未完整核算，不能推出自托管普遍更经济。[[20260831-the-price-of-entry-to-the-frontier]]历史编译提示模型可得性、地域、配额及访问权；本轮未重核其原文，不确认当前限制。
- [[20260727-palantir-ai-sovereignty-alpha-playbook]]提出按服务核验合同及数据保留、地域和退出机制。其robust ZDR是作者建议的严格合同目标，而非行业统一定义。现[Anthropic API及数据保留文档](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)区分Legacy ZDR、HIPAA readiness与beta EFS ZDR，模型/功能/处理方及例外不同；非合格功能在部分安排下不会自动阻断。不能按品牌或单一ZDR标签批准全部服务。

## 验收维度（本库综合）

| 维度 | 实际检查 |
|---|---|
| 可得性 | 模型/许可/硬件/配额及兼容性、能力与负载 |
| 数据控制 | 实际传输、缓存、日志、备份、远程维护、插件及fallback；按数据类别与用途授权 |
| 执行控制 | 身份、密钥、隔离、出站规则、版本与运行证据 |
| 运营能力 | 可靠性、容量、维护、人员、升级、恢复及全成本 |
| 退出能力 | 可获取资产和许可、替代环境、同任务回归及接管演练 |

[HHS云计算指导](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html)允许在满足适用要求（含BAA、风险分析与措施）时使用云服务处理ePHI；[去标识指导](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html)区分Expert Determination与Safe Harbor。删除几个显式标识符不等于满足去标识要求，模型本地运行也不能替代端到端审查。其他法域及具体合同需分别核验；不提供个案合规结论。严格禁止外部传输的任务应在不允许外送时停止或本地降级，不能以可用性为由自动扩大权限。

## 前提与局限性

2026-11-28回核OncoAgent Raw L1–383及canonical、Palantir主权文章、Anthropic官方功能范围与HHS指导；Caffein沿64轮。未运行模型、抓包、核真实合同、测去标识、成本或恢复。证据high降medium：部署可行性的案例与合规/质量/经济性证据分开。非所有组织需192GB GPU、独立集群或多供应商；按真实任务、数据及退出风险采用最小充分方案，不改实际基础设施。

## 关联概念

- [[Zero-PHI-Policy]]、[[Layered-AI-Sourcing]]、[[Exit-Sovereignty]]
- [[Agent-First-Enterprise]]、[[Evaluation-Set]]、[[Tacit-Knowledge-Lock-In]]
- [[Integration-Wall]]、[[Constraint-Infrastructure]]、[[Validation-Pipeline]]
