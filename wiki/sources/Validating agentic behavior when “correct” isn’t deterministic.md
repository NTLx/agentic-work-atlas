---
type: source-summary
title: "Validating agentic behavior when 'correct' isn’t deterministic"
created: 2026-05-24
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - source-summary
raw_state: full
raw_storage: r2
canonical_url: "https://github.blog/ai-and-ml/generative-ai/validating-agentic-behavior-when-correct-isnt-deterministic/"
---

# Validating agentic behavior when 'correct' isn’t deterministic

## 编译摘要

### 1. 浓缩
- **核心结论1**: 作者批评依赖固定状态序列的测试设计在非确定性 UI 中可能出现误判；断言和模型判分并非天然要求固定路径，直接验证结果的断言仍适用。对于 agentic 系统，正确性应该定义为"可靠达成关键结果"而非"遵循固定路径"。
  - 关键证据: GitHub Copilot Coding Agent 在相同任务中，loading screen 出现与否、快捷键 vs 菜单操作等不同路径都能成功完成任务，但传统 CI 管线会报 false negative。
- **核心结论2**: Dominator analysis（支配者分析）在合并后的参考图上提取支配成功终点的节点，得到候选必经里程碑；图构造依赖感知哈希/SSIM及多模态 LLM 判断。图内支配关系可确定性计算，不证明参考图正确或任务真实的全部必经状态。
  - 关键证据: 作者报告 VS Code 自定义扩展测试中 CUA accuracy/precision/recall/F1 为82.2/83.3/60.0/69.8%，PTA/Dominator Tree 四项100%；另一 Not a Bug 失败归因目标中 CUA F1=0%、Trust Layer=52.2%。两个指标不可混用。
- **核心结论3**: 该原型使用2–10条已确认成功的执行轨迹构建参考图（作者称 ground truth），通过三层次等价性检测（感知哈希/SSIM → 多模态 LLM 语义分析 → 保守合并）和前缀树接受器（PTA）实现可解释的结构化验证。
  - 关键证据: 算法输出 coverage metric 和具体失败原因（如 "State 'Search Results' never reached after 'Search Dialog'"），不是黑盒 pass/fail。

### 2. 质疑
- **关于"Dominator analysis 通用性"的质疑**: 假设 agent 执行的 state space 可以被有限观察覆盖。对于 open-ended 探索型任务（如"研究 X 主题"），没有明确的 essential states，dominator 方法可能不适用。
- **关于"LLM 依赖"的质疑**: 三层次等价性检测依赖多模态 LLM 来做语义判断，这意味着 Trust Layer 的可扩展性直接受 LLM API 延迟和成本制约——本质上是用一个非确定性组件去验证另一个非确定性系统。
- **关于数据可靠性**: 实验在"VS Code extension test suite"这一特定场景中进行，样本量和场景多样性未披露。100% 是作者报告的特定测试结果，样本量及独立划分未披露，不能据此称小样本精确规模或普遍可靠。

### 3. 对标
- **跨域关联1**: Dominator analysis 本质上是一种 **结构不变性提取**——与 [[Ontology|Ontology]] 中 TBox（概念规则层）与 ABox（实例数据层）的分离逻辑一致：提取不变的骨架结构，容忍实例层的变异。
- **跨域关联2**: 这个验证框架与 [[Agentic-Engineering|Agentic Engineering]] 的测试环节直接对接——提供轨迹结构证据，不是生产充分条件。
- **跨域关联3**: "Essential states" 的概念与 [[Decision-Quality|Decision Quality]] 中的"清晰"维度类似——正确性不取决于路径细节，而取决于是否穿过关键决策节点。

## 回核与边界

本轮完整回读 Raw L1–239（2026-05-07 GitHub 工程博客）。新轨迹按 essential states 的相对顺序做子序列匹配，额外状态可通过；因此不能检测所有额外副作用、最终状态回退、非法路径、时间超限。负向约束、时限、多模态抽象及在线学习均属未来工作。候选必经状态须经规格、有效替代路径、负样本及真实结果复核；保留人工审查与直接状态断言。未运行原型或复算指标。

### 关联概念
- [[Dominator-Analysis]]
- [[Agentic-Engineering]]
- [[Ontology]]
- [[Decision-Quality]]
