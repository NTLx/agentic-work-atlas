---
type: source-summary
title: "Heartbeat-Bound Hierarchical Credentials: Cryptographic Revocation for AI Agent Swarms"
canonical_url: "https://arxiv.org/abs/2605.20704"
raw_state: index
raw_storage: r2
source_locator:
  - "deterministic zombie-window bound and local heartbeat verification"
  - "90x OAuth comparison / 0.26 ms auth / 18,000+ verifications per second"
  - "49-agent four-level cascading revocation and zero tested post-revocation tool calls"
created: 2026-09-19
updated: 2026-12-02
tags:
  - source-summary
  - agent-security
  - verification
evidence_level: medium
claim_type: mixed
original_raw_file: "20260520-hbhc-cryptographic-revocation.md"
original_body_sha256: "aa77b5607fd165cf3a6571d43cfbdca4d405ecc3e714b9433df97dd3fe023e34"
indexed_at: "2026-12-02T17:45:57+08:00"
---

# Heartbeat-Bound Hierarchical Credentials: Cryptographic Revocation for AI Agent Swarms

## 编译摘要

### 1. 浓缩

- **核心结论 1：Agent shutdown 与权限失效可以被拆成可测量的时间窗口。**
  - 关键证据：HBHC 以 parent heartbeat freshness 约束后代凭据，并给出确定性 zombie-window 上界。
- **核心结论 2：撤销可以放到模型/应用上下文之外执行。**
  - 关键证据：verifier 只需缓存的公钥与本地时钟即可检查 freshness，不依赖 Agent 是否遵守 prompt。
- **核心结论 3：层级凭据的级联撤销是一种可测设计。**
  - 关键证据：作者在 49-agent、四层层级中测试级联失效，并报告测试条件下撤销后零工具调用。

### 2. 质疑

- HBHC 解决的是**未来调用权**，不是已提交副作用的 rollback；不能把“零 post-revocation call”解释为外部状态已经恢复。
- 安全上界依赖 clock skew、父密钥保护和所有目标 verifier 都实施协议。
- 与 OAuth 的 90x 比较是作者设定的协议/TTL 条件下结果，不是所有生产 OAuth 部署的统一倍数。

### 3. 对标

- 对 EX-005：提供指定 verifier 与受控层级配置下“permission stop”的机制证据，其结果不测 effect reconciliation，不能推导已经提交的副作用已恢复。
- 对 EX-006：这是 out-of-band authority carrier 的正例：权限存活依赖独立 heartbeat，而不是 Agent 对上下文规则的记忆。
- 对 [[Agent-Security]]：撤销链至少要区分 credential invalidation、in-flight stop 与 committed-effect recovery。

## 关联概念

- [[Agent-Security]]
- [[Distinct-Principal-Identity]]
- [[Long-Lived-Credential-Risk]]
- [[Least-Agency]]

## 历史证据摘记（非原文）

> 本来源此前被误标为全文，实际只有历史证据摘记或压缩摘要。本节保留当时的证据笔记；original_body_sha256 校验的是该摘记正文，而非原网页或 PDF 全文。完整原文待合法恢复，未重新验证来源内容。

### Heartbeat-Bound Hierarchical Credentials: Cryptographic Revocation for AI Agent Swarms

> Canonical source: https://arxiv.org/abs/2605.20704

#### Source locator

- Credential validity is bound to recent parent heartbeat proofs.
- Deterministic bound: W_z <= W_max + Delta_h + epsilon, under bounded clock skew and secure parent-key assumptions.
- Protocol evaluation reports 90x zombie-window reduction over OAuth 2.0, 0.26 ms full authentication, and 18,000+ verifications/s.
- LLM-backed swarm evaluation reports 0.71% tool-call overhead and zero post-revocation tool calls in the tested prompt-injection condition.
- Cascading revocation evaluated across a 49-agent, four-level hierarchy.

#### Evidence boundary

HBHC bounds future credential use; it does not undo effects that were already accepted before credential expiry. Its guarantee depends on bounded clock skew, key protection, verifier enforcement and the tested hierarchy assumptions.

> 历史捕获存档：已从 Git 历史按原对象与正文 SHA-256 恢复至私有 R2。Historical evidence note, not full paper. 原索引状态不变，原文全文仍待恢复；原始字节可由私有对象的历史 frontmatter 与正文重建。
