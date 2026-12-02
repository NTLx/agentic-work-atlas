---
type: source-summary
title: "ACRFence: Preventing Semantic Rollback Attacks in Agent Checkpoint-Restore"
canonical_url: "https://arxiv.org/abs/2603.20625"
raw_state: index
source_locator:
  - "Action Replay: 10/10 duplicate commits after checkpoint restore vs 0/10 no-checkpoint"
  - "Authority Resurrection: stateless token reuse 2/2; stateful validation rejects tested reuses"
  - "ACRFence replay-or-fork design; mitigation itself not yet evaluated"
created: 2026-09-19
updated: 2026-12-02
tags:
  - source-summary
  - agent-security
  - verification
evidence_level: medium
claim_type: mixed
original_raw_file: "20260321-acrfence-semantic-rollback.md"
original_body_sha256: "ad2843c423974b2913476393701ea88fd9b2de5d111e66add9965a3bea4bd8b1"
indexed_at: "2026-12-02T17:45:57+08:00"
---

# ACRFence: Preventing Semantic Rollback Attacks in Agent Checkpoint-Restore

## 编译摘要

### 1. 浓缩

- **核心结论 1：恢复 Agent 本地状态，不会恢复外部世界。**
  - 关键证据：作者在Claude Code CLI + Qwen3-32B及模拟MCP服务的PoC中报告10/10恢复试验重复提交，非恢复基线0/10；不是生产事故频率。
- **核心结论 2：仅依赖每次生成的请求标识去重，不能保证业务操作幂等。**
  - 关键证据：恢复后 LLM 可生成新的 request ID 或参数组合，目标服务会把它视作新请求。
- **核心结论 3：授权状态也会发生“复活”。**
  - 关键证据：作者报告无服务端消费记录的单次授权测试2/2发生违规复用；具消费记录的验证拒绝所测试复用。样本小且服务模拟，不证明任意有状态实现安全。

### 2. 质疑

- 论文证明了攻击，不等于证明 ACRFence 本身有效；作者明确说明 mitigation 尚未实现评测。
- 10 次和 2 次试验样本很小，只适合作为机制证据。
- effect log是候选机制而非已证防重；需处理日志与外部提交间的崩溃窗口、稳定业务幂等键、并发、授权范围与消费记录，并独立核第三方终态。未知提交结果不得自动重试。

### 3. 对标

- 对 EX-005：直接区分 **local rollback / external commit / provider post-state**，支持保留 commit-state uncertainty。
- 对 EX-006：Authority Resurrection 表明控制状态必须绑定到不可回滚的消费记录；只把 token 放在可回退的 Agent 状态中不够。
- 对 [[Agent-Security]]：撤销/恢复阶段必须显式处理 output commit，而不是把 checkpoint 当作事务回滚。

## 回核边界（2026-11-29）

本地Raw实际为来源定位而非全文；核[arXiv v1 HTML](https://arxiv.org/html/2603.20625v1) §2–4、§6（L66–91）。作者只验证两类失效的PoC，尚未实现评测所提ACRFence；语义分析器误分类、绕过、时延和开销仍待研究。框架issue清单不代表所有报告均有相同根因，未逐项复查。防御侧以独立可信提交记录、稳定操作标识、范围绑定与消费状态、恢复对账为候选约束；模型语义判断不能代替确定性授权或已提交事实。未复跑实验或生产环境验证。

## 关联概念

- [[Agent-Security]]
- [[Agent-Containment]]
- [[Long-Lived-Credential-Risk]]
- [[Verifiable-Agent-Engineering]]

## 历史证据摘记（非原文）

> 本来源此前被误标为全文，实际只有历史证据摘记或压缩摘要。本节保留当时的证据笔记；original_body_sha256 校验的是该摘记正文，而非原网页或 PDF 全文。完整原文待合法恢复，未重新验证来源内容。

### ACRFence: Preventing Semantic Rollback Attacks in Agent Checkpoint-Restore

> Canonical source: https://arxiv.org/abs/2603.20625

#### Source locator

- Two attack classes: Action Replay and Authority Resurrection.
- 10/10 checkpoint-restore trials produced duplicate commits; no-checkpoint baseline produced 0/10.
- Stateless single-use-token reuse succeeded 2/2; stateful validation rejected all tested reuse attempts.
- Root cause: local checkpoint restore cannot undo external effects already committed to another service.
- Proposed ACRFence records irreversible effects and applies replay-or-fork semantics at the tool boundary.

#### Evidence boundary

The paper experimentally validates the attacks, but explicitly states that the proposed ACRFence implementation itself was not yet evaluated. Its analyzer LLM introduces additional classification/evasion risks. The result supports an output-commit boundary, not a claim that ACRFence has already solved production rollback.
