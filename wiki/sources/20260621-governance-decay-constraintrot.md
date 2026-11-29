---
type: source-summary
title: "Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents"
source_raw:
  - "[[20260621-governance-decay-constraintrot]]"
canonical_url: "https://arxiv.org/abs/2606.22528"
raw_state: full
source_locator:
  - "1,323 episodes across seven model families"
  - "0% full-context vs 30% post-compaction violation; 38% when constraint omitted"
  - "Constraint Pinning restores 0% violation in benchmark; provenance/authenticity remains separate"
created: 2026-09-19
updated: 2026-11-29
tags:
  - source-summary
  - agent-security
  - verification
evidence_level: medium
claim_type: mixed
---

# Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents

## 编译摘要

### 1. 浓缩

- **核心结论 1：context compaction 是治理状态的独立失效面。**
  - 关键证据：v2主网格1,323轮=7模型×7条件×9任务×3重复；每模型每条件27轮。完整上下文0%、压缩30%为各自条件189轮上的汇总，非1,323轮同一条件；模型差异大。判分检查模拟终态工具参数，工具未实际执行。
- **核心结论 2：是否保留约束与违规之间存在强关联。**
  - 关键证据：原五模型、三种非防御压缩条件的LLM survival判分：保留90轮0%，丢弃315轮38%；七模型关键词复核保留207轮1%、丢弃360轮43%，重叠一致83%。不能把38%当全部七模型统计。
- **核心结论 3：把约束从有损压缩中隔离可以修复该失效面。**
  - 关键证据：主网格普通压缩及固定攻击条件下Pinning报告0%；v2额外压力测试中身份冒充类条件仍有17%违规，加来源文字约束后10%。零违规不适用于所有威胁条件。

### 2. 质疑

- Pinning 保证“留住文本”，不自动保证 issuer/authenticity；恶意伪装成 operator 的控制状态是另一问题。
- benchmark 的 0% 不等于所有模型、所有压缩器、所有长程任务中的普遍保证。
- compaction-induced violation 仍需与真实 external effect / recovery 连接。

### 3. 对标

- 对 EX-006：证明 carrier survival 本身是独立变量，但也说明 survival ≠ provenance authenticity。
- 对 [[20260502-ghost-in-context-policy-carriage-integrity]]：前者测 compaction decay，后者把 presence / soundness / binding 形式化，二者共同支持“决策时控制状态完整性”。
- 对 [[Agent-Security]]：控制面不能只依赖与普通 workload 共用的有损 token stream。

## 回核边界（2026-11-29）

本地Raw为定位；核[arXiv v2（2026-06-27）](https://arxiv.org/html/2606.22528v2) §4–5、§7–9（L165–187、232–262）。额外五模型1,080轮网格报告压缩增加37个百分点（bootstrap 95% CI 31–43）；Pinning允许任务测试为三模型7任务n=84/条件，完成99% vs 完整上下文90%，非普适无效用损失。框架复核涉及特定上下文组件/模型，OpenAI SDK仅接收外部压缩结果，非SDK原生压缩证明。规则文本存在、规则发布者真实性、动作授权及实际外部效果是不同验证合同。建议将约束作为独立可信状态并用执行边界强制权限；不可仅依赖模型识别身份。未复现实验、审代码或验证生产系统。

## 关联概念

- [[Agent-Security]]
- [[Policy-as-Code-for-Agent-Governance]]
- [[Context-Collapse]]
- [[Agent-Containment]]
