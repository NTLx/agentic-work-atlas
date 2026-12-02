---
type: source-summary
title: "Anti-patterns: things to avoid"
created: 2026-05-24
updated: 2026-11-29
evidence_level: low
claim_type: mixed
tags:
  - source-summary
  - AI-Agent
  - coding-agents
  - agentic-engineering
  - code-review
raw_state: full
raw_storage: r2
canonical_url: "https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/"
---

# Anti-patterns: things to avoid

## 编译摘要

### 1. 浓缩

Simon Willison在2026-03-04指南章节中批评将未经自己审查的Agent生成代码提交给协作者：提交者应先确保产物值得他人投入审核时间。作者提出四项PR特征：确认功能工作、改动适于有效审查、说明上层目标并链接相关issue/规格、审查Agent生成的PR描述。建议提供手动测试记录、实现选择理由及必要的截图/视频。

### 2. 质疑与边界

该文是工程规范性建议，不是关于AI PR质量或最佳PR大小的实测。审查责任适用于所有提交者；不因AI生成而提高或降低正确性标准。小PR也不能隐瞒整体设计、依赖或回滚风险。展示证据并非一定可信：截图可以选择性展示，测试本身可能错误，需核实际运行和结果。作者要求提交者先做初审，并不否定使用Agent或CI辅助验证、专业协作者审查与明确的能力边界。

### 3. 对标与可执行应用（综合）

[[Agent-PR-Review]]、[[Verifiability]]、[[Explain-Test-Gold-Standard]]及[[Slop-Proxy]]：按变更范围提供需求与可复现验证、真实运行结果、未覆盖事项、风险及回滚路径，避免报告自称通过而没有证据；人工和模型参与者均不能以署名或文字替代验收。视风险决定独立审查，不强制每个变更都需要截图、录屏或全量手测。评估review耗时、返工、缺陷与真实交付，而非只计PR数。

## 回核

2026-11-29回读本地中文Raw全文及[作者站点同文](https://feeds.simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/) L8–25；原Raw标2026-03-04，保持日期与文件名。没有作者量化实证或独立团队对照，low/mixed。以上门控是本库应用建议，不冒充作者发布的工具或实测策略。

### 关联概念

- [[Agentic-Engineering]]、[[Agent-PR-Review]]、[[Agent-Generated-PRs]]
- [[Verifiability]]、[[Code-Execution]]、[[Context-Engineering]]、[[Refusal]]
