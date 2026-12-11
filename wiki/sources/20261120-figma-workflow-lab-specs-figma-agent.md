---
type: source-summary
title: "Workflow lab: Turning context into a plan with Specs and the Figma agent"
created: 2026-12-11
updated: 2026-12-11
canonical_url: "https://www.figma.com/blog/workflow-lab-specs-and-the-figma-agent/"
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - source-summary
  - design
  - AI-Agent
  - context-engineering
  - agentic-engineering
source_locator:
  - "The problem：分散的 PRD、FigJam 流程图、Figma 设计和工程决策"
  - "Starting with the data：Hex Connector、候选城市数据及地图 code layers"
  - "Gathering context on the canvas：技术规格、设计注释、交互原型、设计系统与 skill"
  - "Reviewing the plan and handing it off：工程师审阅、评论、设计师补齐决策"
  - "The path to production：Figma MCP、Codex 与最终测试/上线"
---

# Workflow lab：将分散的上下文转化为可交接的实施计划

来源：Johnny Dallas（Figma Software Engineer），Figma Blog，2026-11-20。原文是围绕虚构 marketplace 应用 Pickup 的示范工作流，不是实际客户案例或对照实验。Specs 在文章发布时处于 open beta。私有 R2 保存官方网页完整文章文字、链接与图注，不保存媒体二进制。

## 核心判断

Figma 的 Specs 并非仅把 Markdown 放到设计画布上。其产品方向是把业务需求、数据、设计对象、可运行交互原型、工程约束与团队决策聚合成一个人和 Agent 都可以消费、审阅和引用的实施上下文。相比聊天中临时拼接附件和提示词，这提供了一种持久化、可共同编辑的跨角色交接面。

但上下文聚合不等于需求正确，也不等于全部引用数据已被授权或实际读取。Agent 生成的计划是候选意图契约：必须由责任人纠正、确认未决问题，并在下游实现和验证时重新检查来源版本与行为。

## 1. The problem：跨角色的上下文碎片

虚构的 Pickup 团队要设计新的配送功能。已有 PRD、FigJam 流程图、Figma 设计稿、code layers（由运行代码支持的画布内交互原型）和组件；这些材料分布于不同对象，缺少哪些决定、还需谁提供输入并不清楚。工程师首先要做的是找出欠缺的信息，而非尽快开始生成代码。

这将协作瓶颈定位在 [[Context-Engineering]] 和问题定义，而非简单的设计稿到代码转换。需求、设计行为、实施细节及运行约束属于不同证据，不应相互覆盖。

## 2. Starting with the data：先解决未知，再生成实现

工程师从 PRD 发现试点城市未定。通过 Hex Connector 让 Figma agent 获取用量数据，生成按城市比较使用量、订单量的 Spec，并生成前四个城市的地图 code layers。团队在共享画布上检查数据与地图，选择示范中的 Bengaluru。

- 数据连接器把外部证据引入协作面，地图原型把候选决策变成可观察对象。
- 人类团队负责选择试点，而非 Agent 自动决定产品方向。
- 此处为虚构场景，无真实数据集、统计方法、需求预测或城市比较结果可独立验证。用量与订单量也不充分证明真实商业试点最优；还可能需供应、成本、地域与合规约束。

## 3. Gathering context：从单文档到多种可引用工件

工程师将技术规格与已有 FigJam 生命周期图放在一起，补入已经由设计和工程确认的带注释界面、Bengaluru 地图交互 code layer、组件示例和设计系统使用说明。选择相关画布对象后，使用团队预先配置的 build-implementation-plan Skill 让 Agent 生成新的 Spec。

不同对象贡献的上下文并不相同：

| 工件 | 表达内容 | 尚需检查 |
|---|---|---|
| PRD / 技术 Spec | 目标、数据存储、系统行为、发布与监测 | 未决条件、版本、权责 |
| FigJam 图 | 角色和流程关系 | 分支、异常、状态完整性 |
| 注释设计帧 | 视觉与具体要求 | 响应式、状态、无障碍 |
| Code layer | 可交互示例、动画及行为 | 原型是否代表生产契约 |
| 组件及设计系统指导 | 复用规则与使用场景 | 版本和真实代码映射 |
| 外部数据报告 | 决策依据 | 数据来源、口径、权限 |
| Skill | 可复用的计划生成指令 | 不替代本任务事实与验收 |

重要区别：**Skill 描述如何生成，Spec 描述要解决什么、依据什么及如何验收。** 将二者混为一个通用提示词会丢失任务特定证据与决策责任。

## 4. Reviewing the plan：计划是审查面，而非生成即通过

工程师核对计划中的设计系统、测试、可观测性、渐进发布、构建交付任务表及指回原对象的引用。发现错误后先留言要求 Agent 提出修正，由工程师审阅；另一个问题需要设计师判断，于是直接在对应文字位置邀请其修改。

综合判断：Spec 的价值不是更长的文档，而是可定位证据、可修正冲突、可归属责任的共享工件。应保留已确认事项与未决问题的区别；重要变更应触发再确认。图形原型不能自动替代行为不变量，评论解决也不等于测试已通过。

## 5. The path to production：从画布交接到 Coding Agent

示范中工程师将 Spec 链接交给 Codex，通过 Figma MCP 访问计划及其关联设计帧、code layers、组件等上下文。文章明确保留实施后的人类 review 和测试，再向用户发布；并未展示生产实现结果、部署回执、代码质量或提效数据。

这对 [[Software-Factory]] 的 Demand & Contract 层有直接意义：可共享的设计与技术上下文可以成为工单的输入，而无需让工程师重复解释所有细节。对 [[Plan-as-Agent-Checkpoint]]，该场景扩展了计划的用途：不仅是同一 Agent 的跨会话恢复，还能跨产品、设计、工程和不同 Agent 交接。

## 6. 综合设计原则（推论，不是 Figma 已实现的保证）

- **引用而非无限复制**：持久 Spec 连接相关事实；下游 Agent 按需解析，重要引用应固定版本或验证新鲜度。单链接易用不等于每个引用都被访问或内容不变。
- **区分三类工件**：需求和设计合同定义目标；任务状态、证据和产物反映执行事实；批准与发布权由独立控制面决定。不要让可编辑 Spec 自行授权高风险操作。
- **最小必要上下文**：连接器及 MCP 只提供完成当前任务所需对象或字段；权限、数据外传和供应链留存另行治理。与 [[Agent-Data-Minimization]] 互补。
- **用可验证结果结束交接**：对照最新 Spec 与实际产品，运行交互、组件一致性、错误/边界状态、测试和监测检查；记录精确版本与验收结果，而非把 Agent 成功读取文档视为业务完成。

## 证据边界与关联

该材料是厂商工作流演示，支持对产品机制及可行交接模式的理解，不支持 Figma 必然成为软件工厂控制面、Markdown 一定优于其他载体、或使用该组合必然减少返工。真实团队是否受益应以缺失需求率、交接往返、实现偏差、独立验收率和总周期做同任务对照。未执行此类评测，也未实测 Figma/Codex 的实际接口权限、数据可见性和版本一致性。

相关：[[AI-Era-Designer-Role]]、[[Plan-as-Agent-Checkpoint]]、[[Context-Engineering]]、[[Software-Factory]]、[[Verifiable-Agent-Engineering]]、[[Agent-Data-Minimization]]。
