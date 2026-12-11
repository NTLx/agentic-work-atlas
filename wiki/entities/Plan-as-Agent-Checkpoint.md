---
type: entity
title: Plan as Agent Checkpoint
aliases:
  - Plan as Agent Checkpoint
  - 计划即 Agent 检查点
  - Agent 可读计划
  - plan.md
definition: "通过持久化任务意图、约束、已核状态、证据及下一步辅助跨会话恢复和交接；计划文件是候选检查点而非权威执行状态或授权。"
created: 2026-06-04
updated: 2026-12-11
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - context-engineering
related_entities:
  - "[[Agentic-Engineering]]"
  - "[[Compound-Engineering]]"
  - "[[Human-Signal]]"
  - "[[Context-Engineering]]"
  - "[[Machine-Readable-Processes]]"
  - "[[Verifiability]]"
source_raw:
  - "[[20261120-figma-workflow-lab-specs-figma-agent]]"
  - "[[Every Agentic Engineering Hack I Know (June 2026)]]"
  - "[[20260702-anthropic-harnesses-long-running-agents]]"
---

# Plan as Agent Checkpoint（计划即 Agent 检查点）

> [!definition] 定义
> 通过持久化任务意图、约束、已核状态、证据及下一步辅助跨会话恢复和交接。计划文件是检查点的一种载体，不是权威执行状态、已完成证明或自动授权。

## 关键数据点

- [[Every Agentic Engineering Hack I Know (June 2026)]] 已核Raw及同题作者文章：Matt Van Horn用ce-plan并行调查、生成方案/文件/约定/验收，ce-work执行及新会话重读；除一行修改外先plan.md是个人规则，Proof支持团队审阅。没有匹配前后时间、质量、恢复或实际采用率；不将固定计划粒度、工具及会话数当规范。
- [[20260702-anthropic-harnesses-long-running-agents]] 第72轮已核官方2025-11-26原文：初始化与编码会话初始用户提示不同、同system/tools/harness；网页demo 200+ feature清单、progress文件、Git及增量验证。不是200+独立会话、JSON比Markdown更安全的受控实证或强提示足以防测试篡改；Puppeteer仍有原生modal盲区。
- [[20260816-earendil-pi-compaction]] 第91轮：现文档区分summary、firstKeptEntryId、保留历史及分支摘要，默认reserve16384/keep20000（版本相关）；摘要投影不是工作区快照、权限或实际进度。原始历史存储也不保证恢复完整。 
- [[20260717-schema-harness-arc-agi]] 第85轮核正式论文Appendix D.3：单条MazeBench轨迹在24852动作及至少35次compaction后复用先前程序规则，38步匹配预测；这是可执行知识的持久复用个案，不是计划文件本身或跨任务普适收益。
- [[20260919-google-sre-ai-operator-handoff]]、[[20260610-aws-agentic-handoff-contract]] 第89轮核：交接调查状态与接收方责任、实际状态核验及权限分别处理。无固定packet对照；指南为规范而非效果。

## Figma：计划作为跨角色的实施契约（2026-11）

[[20261120-figma-workflow-lab-specs-figma-agent]]（Gathering context on the canvas；Reviewing the plan and handing it off；The path to production）展示虚构 Pickup 团队从 PRD、Hex 数据、FigJam 流程、带注释设计帧、交互 code layers、组件及设计系统生成可共同审阅的实施 Spec，再通过 MCP 把链接交给 Codex。工程师修正计划、邀请设计师补齐判断，并保留实施后的 review/test。

**综合判断**：跨 Agent/角色的交接不应只传递 prompt 或摘要，而应包含带来源定位的任务契约。Skill 是可复用的生成过程指导；Spec 是任务特定的目标、约束、证据和未决决定；执行状态与审批另行管理。下游应按任务最小化读取引用，核版本、授权及真实实现，不把链接可访问或计划已生成当成执行完成。此为厂商虚构演示，未证明交接效率或生产质量改善。

## 前提与局限性

| 最小必要内容 | 恢复时核验 |
|---|---|
| 目标及约束 | 最新用户意图、范围、风险、授权是否变化 |
| 基线 | 仓库/分支/版本、文件revision及实际外部状态 |
| 已做工作 | 实际产物、命令/证据、通过与未执行的验证 |
| 未决问题 | 不确定、失败、阻塞、在途动作及恢复方式 |
| 下一步与验收 | 可观察终态、独立判据及必要审批 |

- 计划描述意图，进度记录描述已观测结果；两者可在一文件中明确分区，也可用版本化任务状态/日志，不必引入独立数据库或固定plan.md。接手先核当前事实，再更新失效假设；不可根据旧计划重做已提交动作或扩大授权。
- 按任务风险、长度、可逆性选择粒度。简单低风险任务可直接执行，开放探索允许更新目标与候选。过长计划或过时检查点会增加返工；不要将文档更新当业务进展。
- 真正的恢复证据是后续会话实际继续任务、避免重复、满足约束并通过验收；文件存在、摘要成功或模型复述不够。需测接手延迟、遗漏/重复、最终成功与总成本。未做独立跨会话对照；medium/mixed。

## 关联概念

- [[Context-Engineering]]、[[Compaction]]、[[Machine-Readable-Processes]] — 上下文及持久状态。
- [[Agentic-Engineering]]、[[Compound-Engineering]]、[[Human-Signal]] — 任务及协作。
- [[Verifiability]]、[[Agent-Verification]]、[[Three-State-Protocol]] — 实际结果与交付。
