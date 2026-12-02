---
type: source-summary
title: "Claude Coding Notes (2026-01)"
created: 2026-05-24
updated: 2026-11-28
tags:
  - source-summary
  - ai-coding
  - claude-code
  - software-engineering
raw_state: full
raw_storage: r2
canonical_url: "https://x.com/karpathy/status/2015883857489522876"
---

# Claude Coding Notes (2026-01)

## 编译摘要

### 1. 浓缩

- **核心结论1**: Karpathy 自述2025年11月约80%手动及补全、12月约80% Agent编码，是个人工作流估计及相变判断，非行业比例。
  - 关键证据: "This is easily the biggest change to my basic coding workflow in ~2 decades of programming and it happened over the course of a few weeks"

- **核心结论2**: 模型仍存在显著局限性——不再犯语法错误，而是犯"概念性错误"（类似粗心初级开发者），过度复杂化代码、不清理死代码、过于迎合用户、不寻求澄清
  - 关键证据: "They will implement an inefficient, bloated, brittle construction over 1000 lines of code and it's up to you to be like 'umm couldn't you just do this instead?'"

- **核心结论3**: 作者观察Agent能持续试错，建议给成功标准、测试及反馈；不保证收敛、无预算限制或无限有效运行。
  - 关键证据: "It's a 'feel the AGI' moment to watch it struggle with something for a long time just to come out victorious 30 minutes later"
- **核心结论4**: 这次相变带来的不只是 speedup，而是 work expansion：开发者会去做原本不值得做、不会做或不敢碰的代码工作。
  - 关键证据: Karpathy 明确说速度提升很难衡量，主要效果是自己会做更多原本不会做的事；这说明 AI Coding 的组织影响不只是节省时间，也会扩大需求、实验和代码变更总量。

### 2. 质疑

- **关于"结论1"的质疑**: 工作流转变的前提是用户已配置好 Agent 环境（CLAUDE.md、工具集成），且能接受"用英语编程"的心理落差；对未适应的用户，这可能不是改进而是混乱
- **关于"结论2"的质疑**: 模型局限性是否可通过更好的 prompt/instruction 解决？Karpathy 提到"All of this happens despite a few simple attempts to fix it via instructions in CLAUDE.md"，说明简单指令无效，但系统化 instruction engineering 可能改善
- **关于数据可靠性的质疑**: 这是 Karpathy 个人体验，非量化研究；样本量为 1，推广到"double digit percent of engineers"需更多证据

### 3. 对标

- **跨域关联1**: Agent Tenacity 类似科学实验中的"反复试错"（Trial-and-error），区别是 Agent 不受情绪影响——跨域到心理学，揭示"韧性"可能是人类工作瓶颈而非智力
- **跨域关联2**: Slopocalypse 预警类似工业革命初期对"劣质产品泛滥"的担忧——历史模式：新技术降低门槛 → 初期质量下降 → 标准/规范建立 → 质量回升

### 证据边界（2026-11-28）

全文回读本地Raw；元数据published 2026-01-27，正文标2026-01-26，未复核X或时区，不擅改Raw。80%工作方式、30分钟成功及手写能力下降为个人自述；其行业比例是推测，未测速度、能力退化或ROI。作者明确质疑当时IDE消失及swarm热潮，仍在IDE监督并手动修改。声明式成功标准不是允许无条件循环；错误需求、测试过拟合、预算和真实权限仍需控制。未重新访问原站。

### 关联概念

- [[Slopocalypse]]
- [[Agent-Tenacity]]
- [[Vibe-Coding]]
- [[Agentic-Engineering]]
- [[Claude-Code-CLI]]
- [[Agentic-Engineering-Patterns]]

## 原文边界校正（2026-12-01）

旧 Raw `a2153b1e3857358cb5bd9292a6882d3429d581ee` 正文 SHA-256 `543ec5810a31ac6322d50371502f757abdb261928302d49d2014f3e66b369b4d`。本次仅分离既有剪藏中追加的 Wiki 分析或关联段落，未重抓网页、补写缺失正文或改变已核验研究判断；当前正文 SHA-256 `d81150a08e641c62631e7f2c672314d1a8ba75d038c57aebde06277417ce0694`。原帖文本保持不变，旧关联链接保留于下方；未重新确认 X 原帖完整性。
## 关联概念

- [[Andrej-Karpathy]]
- [[Claude-Code-CLI]]
- [[Vibe-Coding]]
- [[Software-2.0]]
- [[Agentic-Engineering]]
- [[AI-Psychosis]]
