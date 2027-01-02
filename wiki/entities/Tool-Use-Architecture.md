---
type: entity
title: Tool-Use Architecture
aliases:
  - Tool-Use Architecture
  - 工具使用架构
definition: "通用模型或控制程序根据任务调用独立的专用模型、确定性程序及外部服务的架构；不要求全部选择由LLM完成或采用特定协议。"
created: 2026-05-08
updated: 2027-01-02
tags:
  - AI
  - agi
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Demis-Hassabis]]"
  - "[[Scientific-Discovery-AI]]"
  - "[[Agent-Orchestration]]"
  - "[[Model-Context-Protocol-MCP|MCP]]"
  - "[[Specialized-Small-Models]]"
  - "[[Thin-Harness-Fat-Skills]]"
  - "[[Continual-Learning]]"
source_raw:
  - "[[Demis Hassabis: Agents, AGI & The Next Big Scientific Breakthrough]]"
  - "[[Building an MCP Ecosystem at Pinterest]]"
  - "[[20260617-huggingface-agentic-resource-discovery]]"
  - "[[20261217-agentic-resource-discovery-ard-1-0]]"
---

# Tool-Use Architecture（工具使用架构）

> [!definition] 定义
> 通用模型或控制程序根据任务调用独立的专用模型、确定性程序及外部服务。工具边界、选择、执行权限、验证及部署是独立职责，不等于必须采用多个Agent或MCP。

## 关键数据点

- [[Demis Hassabis: Agents, AGI & The Next Big Scientific Breakthrough]]（2026-04-29本地ASR）：访谈末尾建议通用系统调用AlphaFold等专业系统，而非将所有专业数据纳入同一模型；他猜测后者可能损害语言能力，也提出通用模型帮助训练专业工具。是研究方向及权衡判断，没有给出对照训练、信息容量上限或AGI必要性证明。
- [[Building an MCP Ecosystem at Pinterest]] 已核编译回读：领域server、中心registry、授权与运行观测的企业案例；每月调用数及估计节省不是工具架构单因素ROI。企业可按权限、所有者及使用关系划分服务；不必一项能力一个server。
- [[20260617-huggingface-agentic-resource-discovery]] 是 ARD 草案发布初期与 HF Discover 的历史快照；[[20261217-agentic-resource-discovery-ard-1-0]] 记录 2026-12 发布的 1.0 版本及其与 AI Catalog 的对象模型对齐。规范发布不证明当前全行业采用，也不证明发现结果可信、适用或已获运行时授权。
- [[Agent-Optimized-CLI]] 第80轮核原文：多步高层接口在部分Hub任务省token，简单底层调用有反例，无MCP对照；选择接口须实测。[[MachinaCheck]] 第82轮核：确定性库存查询与模型推理分离，仍需核几何与最终结果。
- [[Specialized-Small-Models]] 第80轮特定葡语OCR实验支持局部适配收益，不证明参数规模或共享训练无关；与[[Unified-Model-Strategy]]组织研发集中不构成逻辑冲突。

## 前提与局限性

| 逻辑职责 | 实施与验证 |
|---|---|
| 能力发现与选择 | 稳定任务可直接路由；未知能力按需发现，评估漏选和误选 |
| 接口与执行 | 参数、输出、版本、超时、错误、副作用及幂等边界清楚 |
| 权限与数据 | 工具授权独立于模型意图及工具描述；限定可用范围与外传 |
| 证据与结果 | 核工具真实状态、结果解释、任务验收及必要审查 |
| 成本与可靠性 | 计选择、调用、等待、重试、维护及整个任务质量 |

- 专用工具可提供强约束与独立能力，也可能引入网络、接口、数据一致性及错误传播成本。只对稳定需求封装，不假设专用系统始终更好。
- 统一模型并不排斥工具；MCP只是可选连接协议，不保证语义兼容、权限正确或结果可信。确定性控制也可选择工具，薄Harness不是所有场景的固定要求。
- 此轮核访谈相关原文，Pinterest/ARD仅回读既核编译，未复验实现或API；组织分工类比不作机器学习因果证据。保持medium。

## 关联概念

- [[Scientific-Discovery-AI]]、[[Demis-Hassabis]] — 科研工具与观点。
- [[Agent-Orchestration]]、[[Model-Context-Protocol-MCP]]、[[Agent-Optimized-CLI]] — 控制与接口。
- [[Specialized-Small-Models]]、[[Unified-Model-Strategy]]、[[Thin-Harness-Fat-Skills]] — 架构选择。
- [[Tool-Latency-Bottleneck]]、[[Agent-Verification]] — 延迟、授权与验收。
