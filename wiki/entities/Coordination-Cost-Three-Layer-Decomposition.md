---
type: entity
title: "协调成本三层分解"
aliases:
  - "Coordination Cost Three-Layer Decomposition"
  - "三层协议架构"
definition: "本库用于诊断跨团队协调成本的三类工作：技术契约、语义影响诊断与目标优先级裁决；自动化程度与实际收益须按场景验证"
created: 2026-07-01
updated: 2027-01-01
evidence_level: low
claim_type: mixed
tags:
  - agentic-engineering
  - organization
  - ai-agent
  - software-engineering
related_entities:
  - "[[Agentic-Engineering]]"
  - "[[Judgment]]"
  - "[[Captain-Mindset]]"
  - "[[Wisdom-Work]]"
  - "[[Validation-Pipeline]]"
  - "[[Model-Context-Protocol-MCP]]"
source_raw:
  - "[[20261215-anthropic-evidence-scaling-agent-teams]]"
  - "[[How to 10x Your Value in the AI Era — Kunal Shah]]"
---

# 协调成本三层分解

> [!definition] 定义
> 本库提出的工程协调诊断框架，将跨团队依赖分为可执行技术契约、语义影响诊断、目标与优先级裁决三类。三类并非互斥、独立或按固定自动化比例划分。

## 核心框架

| 层次 | 内容 | 候选干预 | 验收 |
|---|---|---|---|
| L1 技术契约 | 接口、类型、版本、构建、契约测试 | 程序化校验及自动执行 | 兼容性、实际运行结果、误拒漏检 |
| L2 语义诊断 | 跨域依赖、字段含义、隐含假设与影响 | 检索、依赖分析与模型辅助，领域责任人核实 | 影响识别召回、准确性、诊断及返工时间 |
| L3 优先级对齐 | 目标冲突、资源、价值取舍与责任 | 证据汇总、授权范围内决策、责任主体裁决 | 决策时间、实际结果、风险与责任记录 |

技术与语义问题更早暴露，可能减少需要升级的事件及等待时间；但也可能增加被发现的问题、验证负担或接口维护。不同层成本交叉影响；不能将耗时、人数、风险等异质指标直接相加或相乘为已验证的协调重量。对于价值及权力冲突，发现更快并不保证达成共识。领域边界、测试质量、工作流和激励需实际检验。

## 关键数据点

- [[How to 10x Your Value in the AI Era — Kunal Shah]]：2026-05访谈中CRED创始人自报AI写代码约90%，一年前可能5%；没有计量定义或审计。其员工要求减少会议及管理工作、期待三倍产出为个案转述，不是已实现效果。原访谈未给出跨团队Agent语义血缘诊断实现或CRED三层架构自然涌现证据，撤回该归因。
- [Andres Max 2026-01-30文章](https://andresmax.com/large-software-teams-ai-age/) L14–87：五人可交付十年前五十人产出是经验判断，非匹配项目实测；另举MVP团队5–7人到2–3人的例示，并承认集成、合规、支持与知识冗余需求。两组数字不能作为同一统计结果。
- [LTM SDLC AI Radar 2026](https://www.ltm.com/insights/reports/sdlc-ai-radar-2026) L250–270、419–426：报告称约73%代码变更仍需人工审查，但公开段落未给出分母、抽样或估计方法；对多Agent成熟度的判断为行业评述，不能直接量化L3或普遍组织阶段。
- [[20260921-linear-ci-bottleneck-reworked]]：Linear自报测试数增长近四倍而PR等待略超6分钟降到略超5分钟、每测试runner time约减半；支持通过优化验证关键路径和固定成本改善L1的候选机制，未识别单独AI因果效应，也未测L2/L3组织成本。

- [[20261215-anthropic-evidence-scaling-agent-teams]]（Figures 9–16）报告 14 项任务的团队扩展因子 0.38–0.91，并记录一天 61,435 次审批请求的内部反例。事实争议可由测试与记录辅助解决，职责争议仍依赖权威规则；该观察与本库三类诊断框架相容，但未分别测量 L1/L2/L3 成本，不能验证三层分类或其自动化比例。

## 前提与局限性

2026-11-29回读本地访谈Raw全文及Source，交叉核[uListen转录](https://ulisten.ai/channels/thrive-by-groww/how-to-10x-your-value-in-the-a-i-era-ft-kunal-shah_L1Npx-fBing/transcript) L254–289（26:34–28:37起相关段）、上述两份原文及Linear官方复盘。原视频访问cache miss，未核音频；未取得企业内部数据。low/mixed，本库分类不是访谈作者提出的定理或已证三层组织结构。撤回L1全自动、L2 80%、L3 100%、AI代码率>50%必要条件、摩擦趋零及人性不可逾越等无据定量或绝对结论；Red Queen仅作新问题随能力与组织变化出现的候选机制，协议网络及涌现优先为未验证假说。

## 关联概念

- [[Agentic-Engineering]]、[[Judgment]]、[[Captain-Mindset]]
- [[Validation-Pipeline]]、[[Model-Context-Protocol-MCP]]（接口协议非组织治理机制）
- [[Orchestrators-Tax]]、[[Latent-Space-vs-Deterministic]]
