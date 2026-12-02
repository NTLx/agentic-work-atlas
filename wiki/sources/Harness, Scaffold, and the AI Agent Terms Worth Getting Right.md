---
type: source-summary
title: "Harness, Scaffold, and the AI Agent Terms Worth Getting Right"
created: 2026-05-27
updated: 2026-11-29
tags:
  - source-summary
  - AI-Agent
  - architecture
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://huggingface.co/blog/agent-glossary"
---

# Harness, Scaffold, and the AI Agent Terms Worth Getting Right

> Sergio Paniego、Aritra Roy Gosthipaty，[Hugging Face 2026-05-25术语文章](https://huggingface.co/blog/agent-glossary)。引发讨论的帖子为共同作者Aritra（@ariG23498），非旧摘要所称Arnav Gupta。作者明确不规定统一定义；medium/mixed。

## 编译摘要

| 术语 | 本文采用的细粒度定义 |
|---|---|
| Model | 单次模型计算；模型输出工具调用意图，不负责外部执行 |
| Scaffold | 定义行为的指令、工具描述、解析及上下文管理等 |
| Harness | 调用模型、执行工具、控制循环及停止的运行层 |
| Orchestrator | 以多个Agent为工作单元协调的较高层控制器 |
| Agent | 模型与可执行观察—行动循环的系统 |
| Policy | 在状态/观察条件下的行动分布，受模型及周边结构共同影响 |

广义Harness常指模型之外的全部系统，包含Scaffold；不能把两种口径混用或据此认定存在互斥的代码模块。Context Engineering是运行中选择及管理模型所见信息；memory可跨会话外置持久化。Tool提供可执行能力，Skill包装可复用任务知识，sub-agent拥有独立推理上下文并可调用工具；不要求sub-agent使用不同权重，也不保证skill可无修改迁移至任意实现。具体模型/框架/产品支持随版本变化，未核全部产品。

## 训练与推理

相同运行循环可用于推理、采集rollout及eval。RL环境依据动作更新状态并返回观察；trainer使用轨迹及reward更新模型参数；eval harness执行场景和记录指标，不自动更新权重。Reward是优化信号而非真实价值证明，rubric亦可能遗漏目标；生产系统策略（允许/拒绝操作）与RL policy同名但不同含义。训练与推理的上下文改变成本不同，推理提示修改也需回归和安全验收，不能认为只换文本即可安全发布。

## 质疑与对标

[[Agent-Harness]]、[[Harness-Engineering]]、[[Context-Engineering]]、[[Agent-Orchestration]]：区分模型、定义、执行实例及产品，按具体合同比较而非争夺唯一术语。同模型不同harness可能导致不同效果；文中引用Cursor/OpenAI等经验报告，非隔离各组件的受控试验。原文末尾的CLI/definition/instance区分为社区评论，并非作者新增规范。

第140轮完整回读本地Raw L1–201（含评论），核官网作者、正文L51–76、98–161及评论L219–227。当前网页与历史Raw有细节编辑，不主张字节一致。未核所有外链、训练实现或产品现状；术语用作本库交流约定而非行业标准。
