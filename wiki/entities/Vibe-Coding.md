---
type: entity
title: Vibe Coding
aliases:
  - Vibe Coding
definition: "Karpathy提出的直觉驱动、以自然语言和运行反馈生成及调整软件的实践；狭义指不深入审查代码的原型式开发，不能以AI生成比例判断生产质量。"
created: 2026-04-10
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - coding-agents
  - programming
related_entities:
  - '[[Agentic-Engineering]]'
  - '[[Harness-Engineering]]'
  - '[[Code-Execution]]'
  - '[[Andrej-Karpathy]]'
  - '[[Software-2.0]]'
  - '[[AI-Capability-Gap]]'
  - '[[AI-Psychosis]]'
  - '[[Software-3.0]]'
  - '[[Jagged-Intelligence]]'
  - "[[Essential-Complexity]]"
  - "[[Friction-as-Design-Signal]]"
  - "[[Ownership]]"
  - "[[Founder-Mode]]"
  - "[[Guillermo-Rauch]]"
source_raw:
  - '[[Andrej Karpathy: From Vibe Coding to Agentic Engineering]]'
  - '[[What is agentic engineering? - Agentic Engineering Patterns]]'
  - '[[20260413-llm-wiki]]'
  - '[[20260413-why-ai-first-strategy-wrong]]'
  - '[[20260409-ai-capability-gap-ai-psychosis]]'
  - "[[20260127-claude-coding-notes]]"
  - "[[用Agent评测思路管理AI Coding —— 31万行代码AI重构的实践]]"
  - "[[Why I Don’t Vibe Code]]"
  - "[[20260530-ceo-knee-deep-building-ai]]"
  - "[[vibe-coding成瘾之后重建AI与生活的边界]]"
  - "[[20260810-railcode-vibe-coded-website]]"
---

# Vibe Coding（氛围编程）

> [!definition] 定义
> Karpathy于2025年2月提出的直觉驱动、以自然语言和运行反馈生成及调整软件的实践。狭义指不深入审查代码的原型式开发；广义社区用法不统一。与经过审查和验证的Agentic Engineering区别在工作方法及质量合同，而非是否使用AI或工具品牌。

## 关键数据点

- [[Andrej Karpathy: From Vibe Coding to Agentic Engineering]] 第75轮已核2026-04-29访谈转写：作者区分扩大软件可及性与保持专业质量标准，Software 3.0为提示及上下文接口框架；MenuGen是候选产品简化路径，非所有应用消失。10×观察无匹配口径，作者并不主张品味永远只能由人承担。
- [[What is agentic engineering? - Agentic Engineering Patterns]] 第90轮核：Willison沿用2025-02原意，区分未审查原型与达到生产标准的软件，工具循环不是生产级保证。不将Claude Code的具体发布日期作为概念证据。
- [[20260127-claude-coding-notes]] 第72轮已核个人自述：2025-11约80%手动/补全至12月约80% Agent编码，过度抽象、死代码及概念错误为作者观察，不是全体模型或行业数据。
- [[用Agent评测思路管理AI Coding —— 31万行代码AI重构的实践]] 第92轮核本地全文及官方原文索引：31万行是代码库规模，90%+ AI辅助代码无计量口径；团队统一分层/领域标准、Rule/Skill、主R打样两个复杂包、SOP迁移十余核心包、Pre-PR及人工风险测试。零专项排期非零成本；团队扩张、旧架构及探索需求同时发生，不能单因归AI导致腐化或声称全库逐行重写。详见Source。
- [GitClear 2025报告网页摘要](https://www.gitclear.com/ai_assistant_code_quality_2025_research) 211M变更行2020–2024，报告moved/refactoring约25%（2021）至低于10%（2024）、copy/paste 8.3%→12.3%。为代码变更类别的历史统计，不是按Vibe Coding/Spec分组的对照或AI因果识别；未核完整PDF方法、原数据及重算。
- [[20260810-railcode-vibe-coded-website]] 第91轮核原站缓存摘录及中文转载：作者以过山车为seed，不同强度及至少4有时10候选，拒绝过度游戏，保留分叉并排比较，生成色彩playground直接操作，近上线才拆组件。个人自报、非盲评、无成本/质量对照。可以保留探索结构及候选血缘，不证明最佳分支数、品味乘法公式或仅人类可判断。
- [[Why I Don’t Vibe Code]] 第75轮已核个人观点：理解现实约束、适当摩擦、所有权及长期维护需重视，非拒绝全部AI辅助。[[20260530-ceo-knee-deep-building-ai]] 已核：Graham/Rauch主张直接体验、Rich Ziade批评隐性指令；原型不自动进入生产backlog，需按真实价值与风险验收。
- [[vibe-coding成瘾之后重建AI与生活的边界]] 第92轮回读本地全文：作者自述三个月高投入、生活觉察/记忆体验变化，日记及每周记录帮助反思；无临床评估或对照，不认定成瘾、神经机制及与短视频的强弱比较。时间边界、Skill复用、允许停止为个人候选策略，无效果实测；未独立访问公众号。

## 前提与局限性

| 场景 | 可选工作方式 |
|---|---|
| 低风险探索 | 快速候选、分叉、对比、可撤销实验 |
| 目标逐渐明确 | 捕获决定、约束及例子，逐步形成可更新规格 |
| 长期或高风险交付 | 可理解架构、独立测试、权限、责任、维护及发布门 |

- 原型也可能包含有价值实现，经过实际审查可晋升生产；使用自然语言不必排除测试、代码阅读或规格。复杂度、生命周期、风险和可验证性决定最小必要治理，不能将一次性脚本一概视为低风险。
- 2026-07-10/17本库深度思考的三条路径、规则/模式/品质层、判断者/参与者、否决权/可视化/场景约束、对话中捕获规格均保留为历史设计假说：探索中可以识别新目标及例子，规格也可先行或迭代。没有定理证明三路径永久共存、品质不可传达、形式系统缺少方向感知，或Gödel不完备性推出软件探索必然依赖外部主体。撤回“数学必然”及GitClear作为因果证明；历史完整表述留Git版本，未更改相关研究文档。
- 比较候选、设计价值、交付质量及资源/注意力成本，不把自由生成、拒绝数量或审查深度当质量代理。未复现案例、全部来源或心理研究；high降medium。

## 关联概念

- [[Software-2.0]]、[[Software-3.0]]、[[Andrej-Karpathy]] — 概念来源及接口。
- [[Agentic-Engineering]]、[[Harness-Engineering]]、[[Code-Execution]] — 开发及实际验证。
- [[Taste]]、[[Essential-Complexity]]、[[Friction-as-Design-Signal]]、[[Ownership]] — 探索、约束与责任。
- [[AI-Capability-Gap]]、[[Founder-Mode]] — 能力校准与组织边界。
