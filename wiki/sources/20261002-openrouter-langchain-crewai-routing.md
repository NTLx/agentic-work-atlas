---
type: source-summary
title: "LangChain vs CrewAI: Orchestration Compared to OpenRouter-Native Routing"
canonical_url: "https://openrouter.ai/blog/insights/langchain-vs-crewai-orchestration-compared-to-openrouter-native-routing/"
raw_state: index
original_raw_file: "20261002-openrouter-langchain-crewai-routing.md"
original_body_sha256: "53197cd88a9a48472b9cd18c4306165113484c79fc3b605062a16f14da4eae2b"
indexed_at: "2026-10-17T15:17:21+08:00"
source_published: "2026-10-02"
source_locator:
  - "Three layers that get called one name / Tl;dr：workflow orchestration、model routing、provider routing 的区分"
  - "LangChain and LangGraph / CrewAI / Comparison：两种工作流编排模型及职责对照表"
  - "OpenRouter-native routing：models 有序回退、回退触发条件与回答质量边界"
  - "The OpenRouter Agent SDK：工具循环、参数验证、停止条件与持久化边界"
  - "Choosing a layer / Conclusion：各层适用条件及作者建议"
created: 2026-10-17
updated: 2026-11-29
tags:
  - source-summary
  - agent-orchestration
  - model-routing
evidence_level: medium
claim_type: mixed
---

# LangChain vs CrewAI: Orchestration Compared to OpenRouter-Native Routing

> Raw 生命周期：网页全文未保留；以下证据索引基于 2026-10-02 可访问的 canonical 页面。原文正文经 HTML 正文容器提取、空白规范化后计算 SHA-256，见 Registry 与本页元数据。

## 编译摘要

### 1. 浓缩

- **核心结论 1：多模型 Agent 系统至少包含工作流编排、模型路由和 provider 路由三个不同决策层；选模型或服务端点不等于拆解任务、维护状态或委派工作。**
  - 关键证据：原文 “Three layers that get called one name” 将 workflow orchestration 定义为 planning/state/memory/delegation，将 model routing 定义为选择处理某次调用的模型及错误回退，将 provider routing 定义为选择该模型背后的服务端点。
- **核心结论 2：LangGraph 与 CrewAI 都覆盖工作流编排，但控制表达不同；OpenRouter 原生 `models` 列表只做错误触发的模型回退，不判断首个模型答案质量。**
  - 关键证据：比较表与 “OpenRouter-native routing” 段落分别描述 LangGraph 的显式图状态、持久化和人工中断，CrewAI 的角色化 agents、tasks、crews 与 flows，以及 OpenRouter 的有序模型列表；作者明确说明成功返回的低质量答案不会触发 fallback。
- **核心结论 3：OpenRouter Agent SDK 被定位为直接 API 与完整编排框架之间的有限工具循环；若需要持久化显式图状态、检查点或复杂团队协调，需相应编排能力；SDK自身亦可持久化对话状态与审批。**
  - 关键证据：“The OpenRouter Agent SDK” 描述工具参数验证、执行、对话状态、streaming 和 stop conditions，同时指出它不提供 durable graph/checkpointer 或跨团队协调，但原文同时描述 requireApproval 与 StateAccessor。

### 2. 质疑

- **分类有用但不是互斥产品边界**：文章把 routing 与 orchestration 分层，有助于估算复杂度；实际系统仍可能在 framework、gateway 与应用代码中重复实现 fallback、重试、状态和审批，具体职责取决于接口能力与配置。
- **比较带有 OpenRouter 的销售视角**：作者是 OpenRouter，文章把其产品列为模型与 provider 路由基线，并重点介绍自家 Agent SDK。框架特性主要援引各自文档，未提供同一任务、同一模型、同一负载下的独立性能、成本或可靠性评测。
- **版本敏感**：LangChain、CrewAI、SDK 和 provider 集成快速变化；文中对特定 integration 的 beta 状态、参数透传能力与产品边界只代表 2026-10-02 页面描述，复用前需回到当前官方文档。
- **fallback 的可靠性边界**：错误驱动回退能处理服务错误，却不等于质量路由；质量检查需要另一个评估步骤/信号，并带来额外成本、延迟和误判风险。文中的 `maxCost` 也不是硬性预算上限：步骤完成后才检查，默认还会有一次最终回答生成；外部工具成本及并发开销需另核。
- **“框架开销”不是普遍浪费**：只有流程明确且无需持久状态、人工审批、工具循环或委派时，直接请求才可能是更小的实现；在需要可观测、恢复和控制的场景中，显式编排本身就是必要机制。

### 3. 对标与约束

- **与 [[Agent-Orchestration]] 对标**：既有页面主要讨论谁负责拆解、监控和汇总任务；本文补上编排之外的两层基础设施决策，避免把“多模型”误当成“多 Agent 编排”。
- **综合判断**：选择系统边界时，可分别问“谁决定下一步做什么”“谁决定本次调用哪个模型”“谁决定由哪个服务端点执行”。这三问能定位控制权与故障责任，但不是要求每层都由不同产品承担。
- **适用边界**：本文是平台厂商的架构说明和产品比较，不是通用 benchmark；它适合做职责拆分与方案初筛，不能单独支持关于框架性能、成本优势或供应商中立性的结论。

## 证据边界

- 提取事实来自 OpenRouter 官方博客页面的对应章节与比较表；产品行为仍需以 API/SDK 当前文档和实际请求验证。
- 作者的分层框架、选型建议与“从小开始”属于综合/编辑判断；OpenRouter 的产品能力描述具有供应商利益相关性。
- 第146轮已重取canonical公开正文，保留原始index/hash；该哈希为历史规范化正文，并非网页原始HTML，不声称已恢复历史字节。

## 回核补证与路由合同（2026-11-29）

原文L34–38、78–129、130–165：服务端models列表与应用侧with_fallbacks职责不同。SDK的schema参数校验不是业务授权；requireApproval可暂停工具调用、StateAccessor可保存消息/批准/工具结果，不等于事务性业务检查点、外部动作exactly-once或团队级恢复。Auto Exacto在文中为工具调用的provider排序，不切换model；质量审查步骤独立于错误回退。Fusion等是另行能力，不能笼统说整个OpenRouter只做错误回退。

- [Model Fallbacks](https://openrouter.ai/docs/guides/routing/model-fallbacks) L154–156、320–332、476–480：默认多种错误可触发回退，包括上下文校验、moderation、限流及不可用；按最终使用模型计价并返回model字段，免费候选回退至付费候选可能收费。Anthropic Messages接口另有fallbacks参数，最多3个、不能与models并用、仅model字段无逐次参数override。错误回退不是对成功返回的低质量答案的自动修复，也不可据此绕过业务安全策略。
- [Provider Selection](https://openrouter.ai/docs/guides/routing/provider-selection) L2375–2385：require_parameters默认false，部分不支持的参数可能被忽略；tools、response format、verbosity按文档有支持端点偏好，但没有支持端点时仍可能忽略，不保证整个候选模型列表满足合同。严格结构化输出/工具能力应先验证、实际输出再校验，失败不得冒充成功。
- 同页L2753–2762：zdr:true筛选推理端点，Safety Retention端点仍可能合格，须核实际账户设置或guardrail是否ZDR-only；server tools后端本身不受zdr筛选。Advisor/Subagent内层模型请求传递provider偏好不等于工具后端全程零留存。不能将ZDR选项理解为所有第三方工具、外部缓存及日志均不保留。
- 本库建议：工作流选下一步、model选择与质量验证、provider可用性与权限约束分别验收。回退前固定不可降级的合规/能力/成本边界，记录实际模型、provider、失败类别、消耗及终态；不因多个层级各自重试造成不可控放大。硬预算需独立预授权/配额及中止机制，而非仅事后stop rule。

以上为截至本轮可见官方文档及工程判断，未调用API、部署SDK或对LangGraph/CrewAI所有现行版本做运行测试；不改现有网关或自动化。新增文档待正式来源晋升。

## 关联概念

- [[Agent-Orchestration]]
- [[Agent-Harness]]
