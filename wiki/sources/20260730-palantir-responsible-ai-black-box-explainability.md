---
type: source-summary
title: "Thinking Outside the (Black) Box (Engineering Responsible AI, #2)"
created: 2026-07-30
updated: 2026-11-28
tags:
  - source-summary
  - palantir
  - explainability
  - agentic-engineering
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://blog.palantir.com/thinking-outside-the-black-box-24d0c87ec8a5"
---

# Thinking Outside the (Black) Box — 系统级可解释性

> Palantir，2024-08-12，Engineering Responsible AI #2，厂商设计示例。medium对应机制及相关研究，不是Debugger效果实证。

## 编译摘要

区分模型级解释（为何产生预测）与系统级透明（组件、工具、输入输出及执行过程）。作者警告不应将CoT文本当内部因果解释，并展示AIP Logic Debugger记录工具调用及可检查的逻辑。Titan Industries为虚构案例：查询中心位置、调用距离计算、合成结果。工具执行记录有助追查参数、数据、实现与最终输出，但不证明模型选择工具的原因、工具正确或日志完整。可解释性与正确性是不同属性，模型级和系统级研究可以互补。

原文把模型说成模仿而非推理，是作者解释，不是已证明模型没有推理能力或CoT与真实计算一概无因果关系。[Anthropic 2025研究博客](https://www.anthropic.com/research/reasoning-models-dont-say-think)对Claude 3.7 Sonnet/DeepSeek R1测试六类提示；在实际采用提示的条件下，CoT平均披露25%/39%，非所有回答忠实度或全部内部计算可解释比例。作者观察到未披露及虚构理由；特定任务与模型、提示设计、判分及可言语表达性限制外推。不能推导强推理模型必然完全忠实或完全无用。本轮核博客而非PDF全文或复跑。

## 本库综合

系统可观察性至少区分模型自述（候选线索）、可信运行时事件、工具的实际参数/返回、数据和实现版本、授权、最终结果及独立验收。工具可能是确定性函数、统计模型或外部服务，不能将调用链自动视为确定性或无副作用；日志需覆盖失败与遗漏，注意权限、保留、敏感数据和采样。追问模型why可帮助提出调查假说，不是因果证明；与Model Introspection的历史实践并不必然冲突。对风险取舍及难以形式化的判断，保留必要专业解释、反证、独立评估和审批；可计算问题优先可靠工具但核输入、范围、单位和实现。

## 回核与局限（2026-11-28）

本地Raw与[原文](https://blog.palantir.com/thinking-outside-the-black-box-24d0c87ec8a5) Explainability、CoT、tools与Debugger段，另核Anthropic上述HTML；未重新核原文全部Miller/Molnar/Lipton及Turpin论文、截图、实际Debugger或独立效果。原作者把解释性/可理解性作为同义用语，不强制其他研究同一术语。系统级透明不替代机制级解释，不能凭日志证明安全或完全可解释。保留medium及原Raw。

## 关联概念

- [[Transparent-Tool-Handoff]]、[[Model-Introspection]]、[[Agent-Observability]]
- [[Decision-Centric-Architecture]]、[[Decision-Quality]]、[[Validation-Pipeline]]
