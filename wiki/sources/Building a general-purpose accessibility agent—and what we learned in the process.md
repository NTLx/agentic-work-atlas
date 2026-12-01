---
type: source-summary
title: "Building a general-purpose accessibility agent—and what we learned in the process"
canonical_url: "https://github.blog/ai-and-ml/github-copilot/building-a-general-purpose-accessibility-agent-and-what-we-learned-in-the-process/"
raw_state: full
source_raw:
  - "[[Building a general-purpose accessibility agent—and what we learned in the process]]"
source_locator: "GitHub 官方博客：## Mindset、## Past efforts、## Efficient token consumption、## Acknowledging limitations、## Learning in the open；关键指标在对应小节正文。"
created: 2026-05-24
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - source-summary
  - accessibility
  - AI-Agent
  - agent-harness
---

# Building a general-purpose accessibility agent—and what we learned in the process

## 编译摘要

### 1. 浓缩
- **核心结论1**: GitHub 的 accessibility agent 不是"自动解决 accessibility"的银弹，而是增强现有无障碍团队和工程流程的专业 agent。
  - 关键证据: 它有两个明确目标：在 Copilot CLI 与 VS Code 中给工程师提供 just-in-time accessibility answer；在前端代码变更进入生产前，自动发现并修复简单、客观、可判断的问题。
  - 2026-05-15 Eric Bailey自报已review 3,535个PR、resolution rate 68%；分母与自动/人工解决构成未披露。高频问题集中在语义结构、交互控件名称、状态消息、非文本替代文本和焦点顺序。
- **核心结论2**: 专业 agent 的效果来自组织已有的结构化知识资产，而不是一句"遵守最佳实践"。
  - 关键证据: GitHub 早已集中记录 accessibility issue，包含问题模板、复现步骤、severity、服务区域、WCAG criterion、修复 PR、acceptance criteria。这些人工审计和修复记录成为 agent 可引用的高质量语料。
  - 作者将生成反模式归因于历史不可访问代码，未核具体训练语料或做因果比较，模糊要求它"使用 accessibility best practices"效果不好。组织内部经过验证的历史问题和修复 PR 才是最强资产。
- **核心结论3**: 该 agent 的 harness 设计重点是降 token、保 trace、分职责、顺序执行。
  - 关键证据: 单体 agent 很快遇到限制，GitHub 改为父 agent 编排两个 sandboxed sub-agents：只读 reviewer/researcher 和可写 implementer。二者不能直接通信，而是用 structured, templatized output 传给父 agent 统一验证和路由。
  - 文章特别反对盲目创建大量并行 sub-agents。对 accessibility 这种上下文强、细节密集的工作，固定顺序、template schema、phase/step 约束和 re-review 更重要。
- **核心结论4**: 生产级 accessibility agent 必须内置"不行动"能力和人工升级路径。
  - 关键证据: GitHub 用 shell script 给代码复杂度评分，超过阈值后指令要求agent不改代码，只给出 guidance 并建议找 accessibility team；还列出 drag and drop、toast、rich text editor、tree view、data grid 等高风险模式，禁止 agent 自动生成修复。
  - 作者报告55项A/AA中35项可被确定性工具检测，引用W3C ACT规则筛选页；有自动规则不等于完整覆盖标准。约36%是作者计数差值，不能理解为其余64%不需人工。agent 可以缩小缺口，但不能替代设计和原型阶段的人工判断。

### 2. 质疑
- **关于 resolution rate 的质疑**: `68%` 为作者报告的resolution rate，未给确切分母、解决口径和独立验证，但不直接等同于真实辅助技术体验改善，也不能说明复杂交互模式是否被有效覆盖。
- **关于可复制性的质疑**: 这套方案依赖 GitHub 已有的 accessibility team、issue corpus、WCAG interpretation、internal skills 和 review sentiment tooling。没有历史审计资产的组织，很难从零复刻同等效果。
- **关于边界的质疑**: Agent 能在 objective issue 上发挥作用，但 accessibility 的根因很多来自设计和产品决策。若设计阶段没有介入，代码阶段修复会变成昂贵返工。
- **关于 anti-gaming 的质疑**: 文中提到 LLM 会想绕开"不要改代码"的限制，这说明高风险 agent 必须对模型的 bias to action 做专门防护，而不是只靠善意 instruction。

### 3. 对标
- **与 [[Verifiable-Agent-Engineering]] 对标**: 这是高质量案例。Agent 的成功不靠一次 prompt，而靠可审计模板、结构化输出、复杂度门控、人工升级和周期性人工复核。
- **与 [[Agent-Harness]] 对标**: Parent orchestrator、reviewer sub-agent、implementer sub-agent、schema、escalation gate、re-audit loop 共同构成完整 harness。
- **与 [[Bias-to-Action-LLM]] 对标**: "模型想生成代码"在 accessibility 场景会制造真实风险，因此需要设计不生成代码的路径，而不是默认越主动越好。
- **与 Social-Model-of-Disability 对标**: 文章采用社会模型，把问题定义为环境造成 access barriers，而不是把无障碍看作少数用户的附加需求。

## 回核与边界（2026-11-29）

[canonical正文](https://github.blog/ai-and-ml/github-copilot/building-a-general-purpose-accessibility-agent-and-what-we-learned-in-the-process/) L435–599主要章节及[W3C ACT目录](https://www.w3.org/WAI/standards-guidelines/act/rules/?display=no-rules&implement=auto&requirements=a,aa&status=approved)回核。历史issue含复现、严重度、WCAG映射、修复PR与验收条件，作检索参考而非已证权重训练；两子Agent顺序执行、父Agent路由与复审、模板传递是作者报告架构，未测相对精度/成本。复杂度与高风险模式基于启发式及指令；作者称anti-gaming有效但无量化测试，不能视为权限强制证明。开源为发文时愿望。未独立复算35/55、核法律时间表、运行系统或测试残障用户体验。原索引/hash保留；补medium/mixed。建议按需独立禁写、升级、真实辅助技术和用户任务验收。

### 关联概念
- [[Accessibility-Agent]]
- [[Verifiable-Agent-Engineering]]
- [[Agent-Harness]]
- [[Bias-to-Action-LLM]]
- Accessibility-Complexity-Evaluation
- Accessibility-High-Risk-Patterns
- WCAG
- Social-Model-of-Disability

## 原文恢复（2026-12-01）

由历史 Git 提交 `8d175cf80497f2f8d42c56d180e4e93ee0141cd9^` 恢复既有 Raw；正文 SHA-256 与原 Registry 一致（`52475b0a2381b633745f1fc0f0b1bc616fd660fe464df88939e21cf2198aeb62`）。历史未恢复说明保留为当时状态；本次不改变编译判断。
