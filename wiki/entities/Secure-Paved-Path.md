---
type: entity
title: Secure-Paved-Path
aliases:
  - Secure Paved Path
  - 安全铺装路径
  - Paved Path Security
definition: "将适用的安全控制嵌入默认开发与交付路径，使遵守控制更容易、绕行需要明确授权；实际安全取决于强制执行、覆盖范围、证据与恢复能力。"
created: 2026-07-30
updated: 2026-11-28
tags:
  - software-engineering
  - security
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Operational-Responsibility]]"
  - "[[Agent-Verification]]"
  - "[[Constraint-Infrastructure]]"
source_raw:
  - "[[20260730-palantir-secure-rapid-software-development-sscs]]"
---

# Secure-Paved-Path（安全铺装路径）

> [!definition] 定义
> 将安全控制嵌入默认开发与交付路径，降低正常安全操作的摩擦，并对例外路径施加相应授权和验收。Palantir的SSCS项目是实例，而非该概念唯一来源或所有默认路径已安全的证明。

## 威胁模型先行：Palantir案例

[[20260730-palantir-secure-rapid-software-development-sscs]]（2024-11-12）描述SolarWinds事件后的供应链治理：梳理代码从开发者、源码、构建、制品到生产的真实流动，识别重复路径及工具风险，邀请跨业务工程师评审风险与控制，再优先处理影响较大的项目。作者以APT和设备可能受损为威胁假设，提出量化风险，但没有公布统一评分公式或风险值。

五个区块：Source Control & Software Design、Third-Party Dependencies、Builds & Artifact Publishing、Artifact Storage、Artifact Deployment。共享所有权有助收集现场证据，不替代明确审批、执行与责任分配。

## 关键机制及验证边界

| 控制 | 能够提供的证据或边界 | 不等于 |
|---|---|---|
| 签名 | 验证指定密钥对特定内容的签名；需身份绑定、密钥管理、验证策略 | 真实意图、代码正确、法律不可否认性 |
| provenance | 核查制品摘要、材料、构建者与声明的关系 | 内容安全、实际授权或完整合规 |
| 临时构建环境 | 减少环境残留及部分跨运行干扰 | 网络隔离、无缓存污染、hermetic或可复现构建 |
| hermetic构建 | 限制未声明或外部输入 | 动作授权或结果语义正确 |
| 最小权限与默认门禁 | 限定资源、身份、动作和任务范围 | 只靠Prompt、文档或配置存在即可强制执行 |

[SLSA v1.2 Build要求](https://slsa.dev/spec/v1.2/build-requirements)明确Build L3的隔离、每次临时环境、密钥与缓存保护要求；明确隔离不等于hermetic，且L3不阻止生产者主动选择不安全的构建。签名和来源必须在消费端依据可信策略验证。未评定Palantir实际SLSA等级。

## Config-as-Code的传播风险

中央配置可减少重复维护，但错误规则也可传播到大量仓库。将配置分发工具自身纳入威胁模型，明确谁能改什么、影响范围及审批条件；按风险做灰度、真实生效回读和恢复验证，保留现行强制门禁。不把多人review或固定灰度比例视为所有风险的充分条件。

## 关键数据点

- Palantir原文自报GHE实例约10,000仓库；中央仓库一行YAML可传播配置至选定仓库，包括安全控制。是潜在风险案例，不是已发生的批量失控事故。
- 原文报告使用临时CircleCI节点及GitHub Enterprise、Artifactory、Apollo；其列出的八项SSCS目标（包括默认门禁、签名、最小权限、hermetic目标、provenance）并无完整达成率和独立测试。
- 2026-11-28回核本地Raw L1–95、[Palantir原文](https://blog.palantir.com/how-palantir-enables-a-secure-rapid-software-development-environment-2f918b021568)及SLSA规范，未实施、评估或独立审计这些控制。

## 前提与局限性

自托管与托管服务各有供应链、人员和故障风险；Palantir对其FedRAMP/IL5/IL6环境的叙述不等同所有自托管系统合规或安全。实际适用法规和合同不能随意裁剪。默认路径须有可观察覆盖、例外授权、失效处理及恢复能力；规模小可使用现有分支保护、CI和最小授权等机制，不要求独立平台。对Wiki，仅沉淀工程原则，未修改实际系统。

## 关联概念

- [[Operational-Responsibility]] — 共同参与与明确实际责任。
- [[Constraint-Infrastructure]] — 声明与执行点的区别。
- [[Agent-Verification]] — 产物、实际状态及证据验收。
- [[Agent-Infra]] — 控制传播、故障域及平台选择。
