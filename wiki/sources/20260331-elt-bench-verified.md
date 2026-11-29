---
type: source-summary
title: "ELT-Bench-Verified: Benchmark Quality Issues Underestimate AI Agent Capabilities"
source_raw:
  - "[[20260331-elt-bench-verified]]"
canonical_url: "https://arxiv.org/abs/2603.29399"
raw_state: full
source_locator:
  - "100 tasks; 81 transformation-failure tasks audited"
  - "82.7% contain benchmark-attributable error"
  - "Fleiss kappa 0.851 / 0.755; 30 unreliable GT columns removed"
  - "same agent/model SRDT 46/203 → 66/203 data models (22.66% → 32.51%)"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: high
claim_type: mixed
---

# ELT-Bench-Verified

## 编译摘要

### 1. Evaluator/reference correction can change measured capability at the same agent/model configuration

The audit isolates benchmark-side defects including rigid comparison logic, ambiguous specifications and incorrect ground truth.

Among 81 selected transformation-failure tasks, 67 (82.7%) contained at least one benchmark-attributable error: 12 only benchmark errors, 55 both agent and benchmark errors; 14 only agent errors. At the column level, 33.0% of 660 mismatches were benchmark-attributable. Neither denominator equals all 100 tasks.

After correction, SWE-Agent + Claude Sonnet 4.5 moves from 46/203 to 66/203 passed target data models (SRDT 22.66% → 32.51%, +9.85pp); extraction/loading stays 96/100 tasks. Table 3 reports script-only 61/203 (30.05%) and GT-removal-only 50/203 (24.63%). The two effects interact. A second ReAct configuration moves from 41/203 to 66/203, with a different set of successful outputs. The reported re-evaluation fixes the agent/model setup, not necessarily identical traces; no universal ranking effect is established. The primary attribution of 660 columns was performed by one data engineer; independent agreement was measured on 50 sampled columns (κ=0.851 attribution, 0.755 category), not independent labeling of the entire set (§7.4).

This is direct evidence that:

~~~text
measured capability
  = f(agent output, reference, evaluator)
~~~

not agent output alone.

### 2. Human disagreement can imply that no authoritative replacement exists

For 30 suspect GT columns, three independent engineers achieved only 57.8% average pairwise exact-match agreement.

The authors removed those 30/2,494 columns across 24 tasks (retaining all 203 target data models). Low agreement supports uncertainty, not a proof that no correct interpretation exists. Do not fabricate a new answer key merely by majority vote.

### 3. Semantic equivalence belongs in the evaluator contract

The verified evaluator normalizes booleans, floating-point tolerance, percentage/decimal formats, NULL representation and row order where order is unspecified.

Therefore a strict string/value representation match can create false failures even when transformation semantics are acceptable. Normalization still requires a task-specific semantic contract; an explicitly required representation or scale must not be silently ignored. Rechecked local Raw L1–47 (locator) against https://arxiv.org/html/2603.29399v2 §2, §3.2.2, §4.2 and §5 Tables 2–4; not an independent rerun.

### 4. Corrected benchmark scores need version identity

A result should bind at least:

~~~text
task/spec version
  + GT/reference version
  + evaluator normalization rules
  + agent/model version
~~~

Otherwise pre/post-correction results can be mistaken for model progress or regression.

### 5. 对标

- 对 [[Verifiable-Agent-Engineering]]：directly strengthens versioned reference/evaluator contract.
- 对 [[Evaluation-Integrity]]：shows benchmark correction alone can materially change reported capability.

## 关联概念

- [[Verifiable-Agent-Engineering]]
- [[Evaluation-Integrity]]
