---
type: entity
title: Agent Ergonomics
aliases:
  - Agent Ergonomics
  - Agent 人体工学
  - AXI
definition: "面向Agent实际任务和控制循环优化工具接口、发现、输出、错误、授权及可核验终态的设计视角；AXI为其中一个作者提出的CLI设计指南。"
created: 2026-06-22
updated: 2026-12-30
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
related_entities:
  - "[[ACI-Agent-Computer-Interface]]"
  - "[[Agent-Harness]]"
  - "[[Tool-Use-Architecture]]"
  - "[[Agentic-Engineering]]"
  - "[[Agentic-Workflow-Token-Efficiency]]"
source_raw:
  - "[[20261208-claude-dev-unhobbling-agent-harnesses]]"
  - "[[20261208-latentspace-jan-curn-apify-state-of-agentic-commerce]]"
  - "[[20261203-latentspace-grok-bot-1-0]]"
  - "[[20261119-latentspace-linear-cristina-cordova-gtm-100m-arr]]"
  - "[[20261120-browser-use-browser-use-1-0]]"
  - "[[20261110-latentspace-resend-designing-for-agents]]"
  - "[[20260620-l8-principal-agentic-workflow]]"
  - "[[20261022-latentspace-modal-d]]"
---

# Agent Ergonomics（Agent 易用性）

## 模型能力升级后的工具表达能力与真实资源信号（2026-12）

[[20261208-claude-dev-unhobbling-agent-harnesses]]（“Narrow tools”“Undersized token budgets”“No sense of time”）提示，过多重叠单用途工具限制模型组合动作，通用原语（例如有清晰权限界限的 SQL/CLI）可让模型自主配置协作；但涉及特权、安全、可靠的领域算法仍应有受限专用工具。更易遗漏的是 Agent 所见的资源信号本身：作者对 18 个客服班次中每班最后五个 ticket 的比较，显示 **6,000-token 可见倒数**仅解决 **37/90（41%）**，而 **40,000-token 倒数**解决 **90/90（100%）**；倒数仅作提示、没有实际硬截断，Agent 因感知预算不足而提前写下无人接管的 handoff。真实 elapsed time 与 deadline 能帮助调度和收尾，虚构/过小的预算却会诱发提前停止。

**本库综合**：把真实上限、是否可以续办/交接和系统失败原因作为 Agent 可读取的状态信号；使用预算/耗时、最终业务动作是否执行、下游是否消费交接、验证是否通过一起衡量 AX。不要据此取消防资源滥用的硬配额或把 toy 任务的 59pp 提升外推所有场景。


> [!definition] 定义
> 面向Agent实际任务优化接口的可发现性、可理解性、可授权执行、效率与终态验收。应兼顾人类复核、权限和兼容性，不要求放弃面向人的界面。AXI（Agent eXperience Interface）是Kun Chen提出的具体设计指南，不是整个领域的同义词或通用标准。

## AXI的十项原则（作者指南）

[AXI原文](https://axi.md/)组织为紧凑输出、最小默认字段、带提示的截断、预计算聚合、明确空结果、结构化错误和退出码/幂等、opt-in会话上下文、内容优先、情境下一步提示、统一按需帮助。可按接口需求采用，不必强制TOON、CLI、固定字段数量或每次注入会话hook。TOON约40%节省为作者设计主张，依内容、tokenizer、字段选择和格式，不能视为端到端成本改善。

## Intent Reflection：长任务执行前先验证意图（2026-12）

[[20261203-latentspace-grok-bot-1-0]]（16:43–19:37）介绍一个极简 Skill `In Your Own Words`：让 Agent 先用自己的话复述用户意图，以检查它是否理解了目标。随着模型更擅长生成代码，失败瓶颈可能从“能否实现”转向“是否实现了用户真正想要的东西”。对长时间运行或高返工成本任务，启动前可要求 Agent 明确目标、约束、假设、未决问题和验收方式，再由用户纠正。

Matt 还指出，用户掌握领域词汇有助于表达需求；与 Agent 互动可以成为学习概念和建立专业判断的过程。**综合判断**：Intent Reflection 是高风险/长周期任务的低成本预检，不应机械应用于每个简单请求；复述本身不是理解证明，仍需用具体约束和可观察结果验收。

## 关键数据点

GitHub [作者公开研究](https://raw.githubusercontent.com/kunchenguid/axi/main/bench-github/published-results/STUDY.md)（2026-03-21）：同一仓库17任务、5配置、每任务5重复，共425次。执行及judge均Claude Sonnet 4.6，成功按LLM判分，非生产终态oracle。

| 配置 | 成功率 | 平均API成本 | 平均时长 |
|---|---:|---:|---:|
| gh-axi | 100% | `$0.050` | 15.7s |
| gh CLI | 86% | `$0.054` | 17.4s |
| MCP eager | 87% | `$0.148` | 34.2s |
| MCP ToolSearch | 82% | `$0.147` | 41.1s |
| MCP code-mode | 84% | `$0.101` | 43.4s |

主表与后文ToolSearch段87% vs98%表述不一致，保留主表82% vs87%，未核逐运行记录。AXI贡献概述误写两组各7配置，GitHub研究实际5配置。

浏览器研究：14任务×7配置×5重复=490次，公开网站读取及导航、同执行/判分模型。AXI 100%、`$0.074`、21.5s、4.5 turns；普通MCP 99%、`$0.100`、26s、6.2 turns；compressed MCP与code-mode也100%，dev-browser 99%、`$0.078`。工具能力、专用命令、输出字段及上下文配置均可能不同，不能隔离协议本身的因果贡献。ProgramBench是L8视频中另一个Skill测试，不是AXI这两组评测。详见[[20260620-l8-principal-agentic-workflow]]。

## 兼容性、发现与业务终态

- [[20261022-latentspace-modal-d]] 54:53–57:08：区分Agent构建/运行应用与自由选择或推荐服务的测试。CEO将旧语法生成归因于历史训练数据和示例，未独立隔离因果。API版本、迁移文档、机器可读事实与真实任务回归需分别维护；imperative与declarative按控制循环选择。
- [[20261110-latentspace-resend-designing-for-agents]] 05:02–06:54、37:55–49:53、58:28–1:12:14：原编译记录定价滑块与Markdown表示、过大返回、不同入口及权限的厂商案例；可发现或被推荐不等于理解、授权、实际交付。统一事实源是本库候选建议，不能由单次案例证明所有模型均有收益。80+工具与2-tool Code Mode未做匹配比较。
- [[20261119-latentspace-linear-cristina-cordova-gtm-100m-arr]] 20:00–34:40：MCP让Agent读写Issue，不自动建立产品护城河；创建Issue、接受、实际完成、人类复核与业务成效各自计量。厂商观点非内建Agent普适优势。
- 本轮对Resend及Linear仅回读已有编译相关段落，未重新取得完整访谈；不新增该两来源的核销。

## Apify：AX 的分发层（2026-12）

[[20261208-latentspace-jan-curn-apify-state-of-agentic-commerce]]（20:17–21:58）中，Apify CEO 称团队已持续建设约两年的 Agent Experience：通过 MCP 提供纯文本可调用能力，配合 Agent Skills、客户端连接器和合作平台集成（访谈举例为 Lovable），让创作者发布的 Actor 更容易进入不同 Agent 工作流。Jan 将软件快速生成后的新瓶颈概括为分发和获得受众。

**综合判断**：Agent Ergonomics 不应只评估单个工具 schema 是否简洁，还应关注 Agent 能否发现工具、跨客户端接入、理解授权和价格、获得可用结果，并完成任务。分发面是 AX 的生态维度，但并非所有产品都需要建立 Marketplace；当工具供给和用户需求足够分散时，统一入口才可能形成价值。

**可操作的评估建议（本库综合，非访谈实测）**：观察 discovery-to-first-success 转化、首次成功调用耗时、不同客户端的有效使用率、调用后的任务完成率，以及集成带来的创作者收入和用户留存；不能以连接器数量代替这些结果。

**边界**：访谈没有提供 AX 投入的对照实验、集成前后使用增量或任务级成功率；以上是基于公司策略提出的评估框架。

## Browser Use 1.0：从动作菜单到通用执行原语（2026-11）

[[20261120-browser-use-browser-use-1-0]] 将 24 个预定义浏览器动作收敛为一个持久 Python REPL 与 raw CDP，展示了工具接口从“逐个动作封装”转向“提供通用原语、由模型组合”的设计方向。

- **接口设计判断**：当模型能够从已有原语可靠重写某个 helper 时，专用封装未必值得常驻；若缺少必要原语、需要额外特权能力或专用工具显著提高成功率，则应保留。工具设计应依据真实调用、重写、失败、任务结果和权限风险，而不是追求最少工具数。
- **使用证据**：作者在 7 项任务中观察到 32 个 helper 约 50 分钟后删除 16 个、增加 4 个；详细 trace、benchmark 与 raw CDP 安全边界见 [[Agent-Harness]]。这些是单一项目的自报观察。
- **反例与边界**：hCaptcha 小样本中，提示方案 0/3、专用工具 6/6，说明专用工具仍可能提供模型无法稳定重建的能力。BU Bench 的提升也不能单独归因于工具面收敛，因为每模型只有一次运行且默认配置同时变化。

## 本库综合：任务级验收

同一权限、任务、模型与数据快照，分别测试成功判据、终态、误操作、完整性、总费用、延迟、工具调用数及恢复。截断应可见并可在权限内回查；空结果区分未找到、未授权、请求失败及未完整查询，不泄露不可见对象。提示下一步不等于授予新权限。优先改进既有原生工具合同，确有重复成本或功能缺口才引入包装层；不为降低Token牺牲证据与执行正确性。

## 前提与局限性

2026-11-28回核L8本地Raw、AXI及GitHub研究方法和结果，未复跑、逐轨迹核查、测试授权写入或验证当前所有实现。单模型和LLM judge存在偏差；浏览器公开读取任务非复杂业务写入。低成本、成功率和安全需分别验收，不能以工具推荐或API调用成功替代。工具设计有持续维护成本，按真实使用和净收益选取。

## 关联概念

- [[ACI-Agent-Computer-Interface]]、[[Tool-Use-Architecture]] — 接口合同与执行。
- [[Agentic-Workflow-Token-Efficiency]]、[[Progressive-Disclosure]] — 工作集与按需信息。
- [[Agent-Harness]]、[[Capability-Map]]、[[Agent-Infra]] — 任务与工具发现。
