---
type: source-summary
title: "τ³-Bench: Fixing Airline + Retail"
canonical_url: "https://taubench.com/blog/tau3-task-fixes.html"
raw_state: index
raw_storage: r2
source_locator:
  - "27 airline + 26 retail task fixes"
  - "expected-action / ambiguity / constraint / fallback / loophole repairs"
  - "airline pass^1 +14–20pp; selected pass^4 +22pp example"
created: 2026-09-20
updated: 2026-12-02
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: high
claim_type: mixed
original_raw_file: "202602-tau3-task-fixes.md"
original_body_sha256: "1afaa4edb740520b4b53eb9d15ec5a0ccbd7516e10f14873c5d7ae698451d474"
indexed_at: "2026-12-02T17:45:57+08:00"
---

# τ³ task-reference fixes

## 编译摘要

### 1. Wrong expected actions can make correct behavior score as failure

The official audit documents tasks whose expected actions contradicted the domain policy or available tools.

This is direct benchmark-maintenance evidence that a false negative can originate in the reference contract, not the agent.

### 2. Task validity and reference validity interact

Other fixes changed ambiguity, impossible constraints, fallback behavior and policy loopholes. The maintainers report repairs to 27/50 airline tasks and 26/114 retail tasks, drawing substantially on external audit feedback and community contributions.

Three models were rerun with four trials per task: airline pass^1 increased by 14–20 percentage points; retail changed by −0.4 to +5.5 points; GPT-5.2 high airline pass^4 increased from 50% to 72%. These are maintainer-reported version comparisons; because the tasks, simulation and evaluator can all change, the shifts are not fixed-trace reference-only effects or proof of model improvement. Official text rechecked at https://taubench.com/blog/tau3-task-fixes.html (L11–72), local Raw L1–34; dynamic detailed task table and trajectories not independently inspected.

### 3. Versioning matters

A benchmark score without task/evaluator version can become uninterpretable after task definitions change.

The minimum comparison identity should therefore bind:

~~~text
benchmark version
  + task id
  + policy / environment version
  + evaluator / expected-action version
  + model / trial
~~~

### 4. 对标

- 对 [[Verifiable-Agent-Engineering]]：reference truth needs versioned task/policy lineage.
- 对 [[Evaluation-Integrity]]：benchmark maintenance can materially change measured capability without changing the model.

## 关联概念

- [[Verifiable-Agent-Engineering]]
- [[Evaluation-Integrity]]

## 历史证据摘记（非原文）

> 本来源此前被误标为全文，实际只有历史证据摘记或压缩摘要。本节保留当时的证据笔记；original_body_sha256 校验的是该摘记正文，而非原网页或 PDF 全文。完整原文待合法恢复，未重新验证来源内容。

### τ³-Bench: Fixing Airline + Retail

> Canonical source: https://taubench.com/blog/tau3-task-fixes.html
> Published by τ-bench, February 2026.

#### Source locator

- Official audit reports 27 airline tasks fixed and 26 retail tasks fixed.
- Fix categories include incorrect expected actions, ambiguous user instructions, impossible/contradictory constraints, missing fallback behaviors, policy-loophole prevention, plus data/tool fixes in the detailed list.
- Examples include removing compensation/cancellation actions that contradicted policy, fixing unsupported refund methods, resolving impossible payment constraints and clarifying ambiguous exchange requests.
- After fixes:
  - airline pass^1 increased by 14.0–20.0 percentage points depending on model;
  - retail pass^1 changes ranged from -0.4 to +5.5 points;
  - GPT-5.2 high airline pass^4 rose from 50.0% to 72.0%.
- Updated tasks are reported as live on the leaderboard and trajectories available in the visualizer.

#### Evidence boundary

This is a multi-change benchmark repair: task text, expected actions, constraints, fallback behavior and loopholes can all change model/user behavior as well as scoring. Therefore before/after score changes are not a fixed-trace reference-only causal experiment. Policy, task definition and evaluator remain in the same benchmark-maintainer ecosystem.

> 历史捕获存档：已从 Git 历史按原对象与正文 SHA-256 恢复至私有 R2。Historical evidence note, not full source. 原索引状态不变，原文全文仍待恢复；原始字节可由私有对象的历史 frontmatter 与正文重建。
