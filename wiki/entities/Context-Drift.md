---
type: entity
title: Context Drift
aliases:
  - Context Drift
  - 上下文漂移
definition: "在同一适用范围内，供 Agent 使用的指令、Skill、文档、记忆、代码或运行状态因变更与维护不同步而出现过时或相互矛盾的信息，使任务从初始上下文即可能面临不明确的权威与行动依据。"
created: 2026-12-15
updated: 2026-12-23
evidence_level: medium
claim_type: mixed
tags:
  - context-engineering
  - knowledge-management
  - verification
related_entities:
  - "[[Context-Rot]]"
  - "[[Context-Engineering]]"
  - "[[Knowledge-Compilation]]"
  - "[[AGENTS-md]]"
  - "[[Policy-as-Code-for-Agent-Governance]]"
  - "[[Shared-Understanding]]"
source_raw:
  - "[[20261223-patrick-kelly-context-drift-video]]"
  - "[[20261126-patrick-kelly-context-drift]]"
  - "[[20260812-github-ai-first-contributors]]"
  - "[[20260611-openai-harness-engineering]]"
---

# Context Drift（上下文漂移）

> [!definition] 定义
> 本页采用 Patrick Kelly 的语义：分布式上下文来源随时间发生不同步，导致 Agent 面临过时信息或同一作用域内的矛盾。与 [[Context-Rot]] 不同，问题可能在新会话第一轮就存在；不是上下文长度、目标漂移或模型参数变化的同义词。合法特化、时间不同的事实及观点争议不必然构成冲突。

## 关键数据点

**同一实验的多媒介来源（2026-12）**：[[20261223-patrick-kelly-context-drift-video]] 保存 Patrick Kelly 的 YouTube 完整英文转录（00:00–05:38）；其口播与 [[20261126-patrick-kelly-context-drift]] 是同一作者、同一 470 次 Gemini 沙盒实验，**不可作为独立复现累计证据**。视频强调“思考 token 下降约 19%”，原文章同时明确说明变化位于正常运行波动范围；应以更完整实验限定描述其实际含义。视频元数据未给发布日期，勿借用 DEV 文章发布日期。真实高风险冲突仍需确定性授权门与实际核验，不能以被动 MCP 日志替代。

- [[20261126-patrick-kelly-context-drift]]（What broke、Giving the agent an escape hatch）：470 次 Gemini 3.8 Flash / Gemini Pro 沙盒任务。自报思考摘要中 73% 指出冲突（分母未明），无提示聊天报告 0/110，matching tasks 中 Skill 胜根指引 95%–100%（分母未明），旧 helper 场景 9/15 加 wrapper 让测试通过而未指出差异。report_inconsistency 工具记录 150/152（98.7%），Flash 自报零误报（负例分母未明）；不是全库漂移发现率、裁决正确率或修复率。无关 50K 历史及一致重复的规则违例为零，不推翻长上下文退化研究。47% 思考 token 增量和约 -19% 匹配条件波动均非总成本或显著性结论。
- 补研 [Reporails](https://dev.to/reporails/opus-5-the-cost-of-instruction-conflicts-ama) 另报位置移动对冲突规则遵循有较大影响；模型、任务及方法不同，无统一优先级或安全结论。
- [[20260812-github-ai-first-contributors]] 的 AGENTS.md 收敛与 [[20260611-openai-harness-engineering]] 的文档目录/持续检查实践提供单源和维护机制支持（既有编译证据，非 Context Drift 定量实验）。

## 三类职责与治理闭环（本库综合）

| 职责 | 机制 |
|---|---|
| Sensor | 检索/结构检查/任务中发现矛盾或过时证据，受限追加报告 |
| Resolver | 核对实体、作用域、时点、权威、版本和实际行为；确认裁决或待决 |
| Gate | 在资源端按授权及不变量强制允许/阻断；高风险未知时升级 |

单一权威定义处、显式引用、作用域、有效版本/废止标识可降低重复维护；保留原文和历史，不强行去除不同观点或合法缓存。使用最小可发现目录和按需上下文，避免因过度精简漏掉权威规则。冲突事件记录实际定位/版本、受影响动作、所选依据和待决状态；脱敏、去重、受限写入、责任人、修订及回归。感知不是裁决，裁决不是授权，记录成功不是修复。工具不应自行升级权限或修改自身治理。Style 等低风险可异步处理；影响正确性需核验；不可逆、高风险、授权不明的动作应停止相关执行并升级，资源端策略不依赖模型自报。

## 前提与局限性

- 现有实验为作者自报，未独立复现；无完整各条件分母、负例与总成本。无证据证明所有 Agent 会静默选边、最新/更局部的来源必然正确、日志工具免费或全面消除漂移。
- 上下文来源的版本、作用域和权威需明确，不用文件日期自动替代有效期；代码是已实现行为证据而非天然规范。需要区分真实冲突与合法例外、不同时间或不同主张。
- 检测、报告、正确裁决、阻断与修复分别验收；可机器判定的关键约束优先结构检查/测试/政策，语义判断按风险升级。
- 新页基于独立诊断机制、稳定查询价值及 Wiki 维护复用建立；不主张所有知识库均需要新增状态层或统一复杂 Schema。

## 关联概念

- [[Context-Rot]] — 输入长度、干扰与利用效率；可与来源漂移并存。
- [[Context-Engineering]]、[[AGENTS-md]] — 来源选择、发现规则与运行时加载。
- [[Knowledge-Compilation]] — 持久知识修正与证据回查。
- [[Shared-Understanding]] — 共同来源与相容行动仍需检验。
- [[Policy-as-Code-for-Agent-Governance]] — 权限、不可逆动作及强制控制。
