---
type: entity
title: Accessibility-Agent
aliases:
  - Accessibility Agent
  - 无障碍 Agent
definition: "用顺序子 Agent、复杂度门控和人工升级路径辅助前端无障碍修复的专业 Agent"
created: 2026-05-18
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - accessibility
related_entities:
  - "[[Agentic-Engineering]]"
  - "[[Bias-to-Action-LLM]]"
  - "[[Agent-PR-Review]]"
source_raw:
  - "[[Building a general-purpose accessibility agent—and what we learned in the process]]"
---

# Accessibility-Agent

> [!definition] 定义
> **Accessibility Agent（无障碍 Agent）** 是 GitHub Copilot 团队正在试验的通用无障碍 Agent，有两个核心目标：为工程师提供即时可靠的无障碍问题解答（集成于 Copilot CLI 和 VS Code），以及自动捕获并修复进入生产环境前的简单客观无障碍问题。2026-05-15 Eric Bailey工程博客自报评审3,535个PR、resolution rate 68%；未定义其分母、自动/人工解决构成或独立验证方法。

## 核心架构：评审者 + 实现者

不同于常见的"多子 Agent 并行执行"方案，Accessibility Agent 采用两个专用子 Agent **顺序执行**：

| 子 Agent | 角色 | 能力 |
|---------|------|------|
| **评审者（Reviewer）** | 被动评审 + 研究 | 只读，进行代码审计、WCAG 研究、检测升级触发器 |
| **实现者（Implementer）** | 主动修复 | 可读写，两种模式：默认代码变更模式 + 回退纯指导模式 |

工作流程：父 Agent → 评审者（结构化发现）→ 父 Agent 验证路由 → 实现者（变更/指导）→ 父 Agent

选择顺序执行而非并行执行的原因：
- **升级检查点**：评审者识别需要人工干预的区域
- **复杂度行为**：代码过于复杂时切换到纯指导模式
- **过滤**：评审者报告所有发现，父 Agent 决定哪些相关
- **可追溯性**：子 Agent 之间不直接通信，保留审计追踪

## 执行策略：线性阶段

Agent 强制执行**固定顺序的阶段**，每个阶段包含有序步骤：

1. **Phase 1 - Research**：查阅 WCAG 成功标准、组织内部解读、辅助技术支持、历史审计记录
2. **Phase 2 - Code Audit**：按需读取源文件、验证 URL、交叉对比发现
3. **Phase 3 - Structured Output**：生成标准化发现报告（含严重度评分：critical/warning/info）

作者在此部署中偏好顺序执行；未提供匹配的串行/并行准确率、延迟或token对照。

## 关键数据点

- 自报评审3,535个PR、resolution rate 68%；不能据此认定68%的PR被自动修复，亦非端到端合规率。
- Top 5 问题类型：结构与关系不清晰、交互控件缺少名称、用户未感知重要通知、非文本内容缺替代文本、键盘焦点顺序不合理
- 原文报告55项A/AA中35项可被确定性工具检测（约64%）；其链接指向W3C ACT rules筛选页，存在自动检测规则不等于完整检验该标准或所有内容。未独立复算35/55；人工辅助技术及实际任务验证仍必要。
- 作者担忧模型复现无障碍反模式；未审查各模型训练语料或证明唯一成因。

## 前提与局限性

- **不是银弹**：Agent 不能自动解决所有无障碍场景，而是增强人工工程师的努力
- **LLM反模式风险**：对生成代码进行独立无障碍验证；训练数据因果归因为作者观点。
- **高质量历史数据是关键**：Agent 的强弱高度依赖组织积累的结构化无障碍问题库
- **复杂度限制**：shell启发式分数供父Agent决策，超阈值指令要求不改代码、转人工；未证实所有写入路径有硬拒绝。
- **高风险模式排除**：拖放、Toast、富文本编辑器、树形视图、数据网格等模式禁止 Agent 自动修改
- **Token 消耗大**：无障碍是整体性和高度上下文的工作，Agent 可能消耗大量 Token

## 回核与边界

2026-11-29回核[GitHub原文](https://github.blog/ai-and-ml/github-copilot/building-a-general-purpose-accessibility-agent-and-what-we-learned-in-the-process/) L435–599关键章节及[W3C ACT规则目录](https://www.w3.org/WAI/standards-guidelines/act/rules/?display=no-rules&implement=auto&requirements=a,aa&status=approved)。父Agent执行复杂度评分、路由、输出校验、升级及复审；Reviewer只读，Implementer读写且有guidance-only模式；模板约束交接，作者称子Agent不直接通信。未检查代码、权限实现、独立用户体验或性能。实际门控宜在工具层撤销写权限并核post-state，结合键盘、屏幕阅读器及残障用户实际任务测试；不将自动检查通过等同WCAG符合性。原Raw已索引化，不恢复字节，medium/mixed保留。

## 关联概念

- WCAG — Web Content Accessibility Guidelines，Agent 评审的核心标准
- 子 Agent 顺序架构 — 评审者+实现者的两 Agent 顺序架构
- [[Agentic-Engineering]] — 更广泛的 Agent 工程实践
- [[Bias-to-Action-LLM]] — LLM 的"迫切生成内容"倾向，需反博弈指令约束
- Social-Model-of-Disability — 无障碍 Agent 的哲学基础
- Accessibility-Complexity-Evaluation — 代码复杂度评估决定 Agent 行为模式
- Accessibility-High-Risk-Patterns — 被排除在 Agent 自动化之外的高风险交互模式
- 模板 Schema 模式 — 子 Agent 间使用模板 Schema 传递信息
- [[Agent-PR-Review]] — Agent 自动评审 PR 的实践
