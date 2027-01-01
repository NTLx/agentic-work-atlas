---
type: entity
title: Agent Workflow Patterns
aliases:
  - Agent Workflow Patterns
definition: "构建Agentic系统的可组合控制流模式；按任务选择固定流程、动态委派及自主执行，不是必须逐级升级的成熟度阶梯。"
created: 2026-04-10
updated: 2026-12-28
tags:
  - ai-agent
  - architecture
evidence_level: medium
claim_type: mixed
related_entities:
  - '[[Coding-Agents]]'
  - '[[ACI-Agent-Computer-Interface]]'
source_raw:
  - "[[20261127-n8n-fault-tolerance]]"
  - "[[20261108-n8n-turbodocx-contract-workflow]]"
  - "[[20261113-anthropic-building-always-on-agents]]"
  - '[[building-effective-agents-complete]]'
  - '[[20260902-google-ai-agents-challenge-patterns]]'
---

# Agent Workflow Patterns（Agent 工作流模式）

## 确定性文档流程与异步授权（2026-11）

[[20261108-n8n-turbodocx-contract-workflow]] 描述合同模板、周期队列、Slack 审批、签署回调与 SharePoint 归档的组合；LLM 仅作为可变内容起草的可选扩展，不是已验证的自主 Agent。

- **综合判断**：稳定业务规则与法律条款留在确定性模板和程序；AI 仅处理获授权的不确定内容。将审批绑定合同对象、内容版本、签署人、审批人和有效期；签署完成由事件恢复任务，外部回执与归档状态独立验收。
- **证据**：原文 What you'll build、Steps 1–7、Why this works。单签署人教程，非生产级验证。
- **边界**：队列状态过滤不保证原子认领；人工点击不自动证明版本及身份授权；签署、归档、状态更新的跨服务失败需要幂等和对账。没有实测其安全性、并发和补偿能力。

## Always-on 的事件循环是一种组合型工作流，而不是持续运行的模型（2026-11）

Anthropic [[20261113-anthropic-building-always-on-agents]]（「The cycle behind the always-on agent」「How everything fits together」）提出：来源消息/webhook/background job 写入 durable inbox；worker 在新或恢复的 session 完成 brief run；timer 只负责到期再投事件；memory 保留必需进度；permission gate 可将工具调用暂停到用户答复；outbox 负责可能存在也可能不需要的用户通知。

- **判断（综合）**：该结构与现有 Routing/Chaining/Orchestrator Patterns 正交：**触发层、模型推理层、跨 run 状态层、授权层、通知层**需分别描述和验证。对频繁进来的消息可由 Worker 合并一次 run，对中途事件则可延后/纳入/中断重启，具体行为应由任务类别与副作用风险决定。
- **边界**：Inbox 的 at-least-once 重放与外部副作用 Exactly-once 不等价；原文未提供全套事务设计，应由业务 idempotency key/回执承担。
- **证据**：[[20261113-anthropic-building-always-on-agents]]（Event inbox、Timers、Permissions）。



> **核心理念**：从简单开始，只在需要时增加复杂性

## 近期连接（2026-08）

本概念作为"模式层"被以下近期 entity 引用，与 [[Agent-Harness|Agent Harness]]（运行时层）形成"模式+运行时"的两层结构：
- [[Building-Effective-Agents]] 在"从模式到 Harness"章节把工作流模式映射到 Anthropic 五层模型
- [[Agent-Environment-Misalignment]] 与本概念的 INFERRULES / WRAPSTEP 同构：环境接口也是一种工作流模式

## 2026-09 参赛实践：四种可组合模式

Google 从优秀参赛作品中提炼出四个工作流模式的工程化变体：

| 模式 | 作用 | 关键边界 |
|------|------|----------|
| 双向 MCP | Agent 既调用自己的工具，也把受限推理暴露给其他 Agent | 对外 surface 必须鉴权，返回值应有范围 |
| 事件驱动并行 | 共享 typed event 让独立分支同时响应 | 只有无依赖分支适合并行，需处理幂等与重试 |
| 同标准 fallback | 主模型和降级模型共享同一验证函数 | 任何路径都不能绕过质量门 |
| 分层路由 | regex/廉价分类先处理可判定请求，再升级复杂任务 | 路由误判可能挡住需要深推理的请求 |

这些模式来自Google匿名优秀参赛作品的观察总结，非排名因果或统一性能比较；同一质量门仍可能共享盲区。双向MCP指应用同时承担client/server角色，不是协议权限扩展。工作流设计应安排状态、并发、降级及验证，使所有路径满足实际授权与验收契约。

## 容错与恢复工作流：从失败路由到业务终态（2026-11）

[[20261127-n8n-fault-tolerance]] 将重试、熔断、checkpoint、fallback、bulkhead 与人工升级视为不同故障的专用模式，而非统一的“失败重试”开关。Agent 流程还需处理成功返回但业务结果错误的 silent/semantic failure。

- Retry：只对可恢复且可安全重试的错误使用；有最大次数、总 deadline、退避和 jitter。
- Circuit breaker：依赖持续失败时停止新请求，明确排队、拒绝或 fallback 去向。
- Checkpoint：只保存已验证的进度、action ID 与外部回执；恢复前重新核验权威状态。
- Fallback：备用模型和主模型共享同一验收门；模型切换不等于质量保证。
- Human escalation：对副作用不确定、不可逆或业务校验失败的操作预设人工路径。

本库补充：把执行状态、外部副作用状态和业务验收状态分离；timeout 进入 outcome-unknown，先对账，不直接重复写。多模型共识不等于独立验证。参见 [[Agent-Observability]]、[[Agent-Verification]]。

## 定义

**Agent Workflow Patterns** 是可组合的Agentic控制流模式。Anthropic 2024-12-19文章区分预定义代码路径workflow和由模型动态决定过程的agent；两者可混合，不是线性成熟度。2026-11-28回读既有已回核[[building-effective-agents-complete]]、[[20260902-google-ai-agents-challenge-patterns]]与Always-on编译，保留历史设计模式，不当作当前SDK接口清单。

## 架构层级

### 基础构建块：Augmented LLM

```
LLM + 检索 + 工具 + 记忆
```

基础能力：
- 生成搜索查询
- 选择合适工具
- 决定保留什么信息

---

## Workflow 模式

### 1. Prompt Chaining（提示链）

```
输入 → LLM → 输出 → LLM → 输出 → ...
        ↑             ↑
      步骤1         步骤2
```

**适用场景**：任务可清晰分解为固定子任务

**示例**：
- 生成营销文案 → 翻译成其他语言
- 写大纲 → 验证大纲 → 写文档

### 2. Routing（路由）

```
      输入
        ↓
    分类/路由
    ↙    ↘
专用处理A  专用处理B
```

**适用场景**：不同类别需要不同处理

**示例**：
- 客服：一般问题/退款/技术支持 → 不同流程
- 简单问题给 Haiku，难题给 Sonnet

### 3. Parallelization（并行化）

```
      输入
    ↙   ↘   ↘
  LLM1 LLM2 LLM3
    ↘   ↙   ↙
     聚合结果
```

**两种形式**：
- **Sectioning**：任务拆分为独立子任务
- **Voting**：同一任务多次运行取共识

**示例**：
- Guardrails：一个处理用户查询，一个检查安全
- 代码审查：多个 prompt 审查不同方面

### 4. Orchestrator-Workers（编排者-工作者）

```
      Orchestrator（编排者）
         ↓ 分解任务
    ↙    ↓    ↘
Worker1 Worker2 Worker3
    ↘    ↙    ↙
     合成结果
```

**适用场景**：无法预测子任务的复杂任务

**示例**：
- 编码：多文件修改，每个文件改动取决于任务
- 搜索：多源信息收集与分析

### 5. Evaluator-Optimizer（评估者-优化者）

```
Generator（生成者）
    ↓ 输出
Evaluator（评估者）
    ↓ 反馈
Generator ← 改进
    ↓ 循环
```

**适用场景**：
- 有清晰评估标准
- 迭代改进有可衡量价值
- 人类能提供有用反馈

**示例**：
- 文学翻译：捕捉细微差别
- 复杂搜索：多轮搜索分析

---

## 自主 Agent

```
用户指令 → Agent 规划执行 → 循环操作 → 检查点/结果
```

**适用场景**：
- 开放性问题，无法预测步数
- 无法硬编码固定路径
- 任务级能力、授权和反馈经验证，错误可控

**关键设计**：
- 工具集和文档清晰
- 停止条件（如最大迭代次数）
- 沙箱测试 + 护栏

---

## 核心原则

> [!important] 三大原则
> 1. **简单性**：保持设计简单
> 2. **透明性**：明确展示 Agent 规划步骤
> 3. **精心设计 ACI**：通过文档和测试优化工具接口

## 选择指南

| 需求 | 推荐模式 |
|------|---------|
| 固定子任务 | Prompt Chaining |
| 不同类别处理 | Routing |
| 速度/多视角 | Parallelization |
| 动态子任务 | Orchestrator-Workers |
| 迭代改进 | Evaluator-Optimizer |
| 开放任务 | Autonomous Agent |

---

## 关键数据点

- Anthropic根据与数十个团队合作经验推荐简单、可组合模式；未披露匹配框架对照或成功率。
- Coding agents与customer support是该文作者举例，不是当前市场或跨领域排名。
- 五种 Workflow 模式：Prompt Chaining、Routing、Parallelization、Orchestrator-Workers、Evaluator-Optimizer
- Parallelization 有两种形式：Sectioning（拆分子任务）和 Voting（多次运行取共识）

## 前提与局限性

- 模式选择应遵循"从简单开始，只在需要时增加复杂性"原则
- 自主Agent仅在动态决策有净收益、权限及反馈可控时采用。用匹配任务比较单次调用、固定流程、独立并行及动态委派，测同质量成本、延迟、错误与恢复。Voting不可代替独立事实核验；evaluator可能被过拟合；fallback必须验证实际终态。
- 框架（如 Claude Agent SDK、Rivet、Vellum）可能增加抽象层，使调试变难
- 单次LLM调用、retrieval及examples是作者推荐的起点，不是经普遍统计验证的多数比例。Always-on的持久化、重放、授权和通知是正交运行时问题，不要求每项功能独立微服务。

## 关联概念

- [[Coding-Agents]] - Workflow 的主要执行者
- [[ACI-Agent-Computer-Interface]] - 工具接口设计
- [[Agentic-Engineering]] - 更广泛的工程实践
