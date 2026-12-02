---
type: source-summary
title: "ELT-Bench-Verified: Benchmark Quality Issues Underestimate AI Agent Capabilities"
canonical_url: "https://arxiv.org/abs/2603.29399"
raw_state: index
source_locator:
  - "100 tasks; 81 transformation-failure tasks audited"
  - "82.7% contain benchmark-attributable error"
  - "Fleiss kappa 0.851 / 0.755; 30 unreliable GT columns removed"
  - "same agent/model SRDT 46/203 → 66/203 data models (22.66% → 32.51%)"
created: 2026-09-20
updated: 2026-12-02
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: high
claim_type: mixed
original_raw_file: "20260331-elt-bench-verified.md"
original_body_sha256: "27ad0356cc18bb9ac52a7aa6ac5ae34607351023dd32faae3b9162d7c1f8768b"
indexed_at: "2026-12-02T17:45:57+08:00"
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

## 历史证据摘记（非原文）

> 本来源此前被误标为全文，实际只有历史证据摘记或压缩摘要。本节保留当时的证据笔记；original_body_sha256 校验的是该摘记正文，而非原网页或 PDF 全文。完整原文待合法恢复，未重新验证来源内容。

### ELT-Bench-Verified

> Canonical source: https://arxiv.org/abs/2603.29399
> Version used: v2, 2026-04-02.

#### Source locator

- Benchmark contains 100 ELT pipeline tasks.
- With the upgraded model, 96 tasks pass extraction/loading; 87 fail transformation; 81 produce transformation outputs but fail column-level evaluation and form the main audit scope.
- Auditor-Corrector methodology combines LLM-driven root-cause analysis with independent human validation.
- Three annotators achieve:
  - Fleiss kappa 0.851 for high-level attribution;
  - Fleiss kappa 0.755 for the full 14-category taxonomy.
- 82.7% of the 81 audited failed transformation tasks contain at least one benchmark-attributable error.
- Error classes include:
  - rigid evaluation scripts penalizing semantically equivalent values;
  - ambiguous data-model specifications;
  - ground-truth calculation errors.
- For 30 columns across 24 tasks flagged as ground-truth calculation errors, three data engineers independently reconstruct SQL using only specification, schemas and source data.
- Pairwise exact-match agreement across those engineers averages 57.8%, indicating no reliable authoritative correction for the affected columns.
- The verified benchmark therefore:
  - refines comparison logic for booleans, floats, formats, NULLs and ordering;
  - removes the 30 unreliable ground-truth columns rather than inventing replacements.
- Using the same SWE-Agent with Claude Sonnet 4.5, transformation success rises from 22.66% to 32.51%, a 9.85 percentage-point increase attributable to benchmark correction in that comparison.

#### Evidence boundary

The 82.7% figure applies to the 81 transformation-failure tasks in the audit scope, not all 100 tasks. Benchmark correction changes evaluation logic and removes unreliable ground-truth columns; it is not a randomized reference-only intervention. The 22.66% to 32.51% comparison holds agent/model setup fixed, but does not by itself prove a universal ranking effect across all agents. Low agreement on the 30 ground-truth columns is evidence for ambiguity, not a license to replace them by majority vote.
