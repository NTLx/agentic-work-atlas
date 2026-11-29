---
type: source-summary
title: "Are Solved Issues in SWE-bench Really Solved Correctly? An Empirical Study"
source_raw:
  - "[[20250319-patchdiff-swe-bench-correctness]]"
canonical_url: "https://arxiv.org/abs/2503.15223"
raw_state: full
source_locator:
  - "ICSE 2026 / SWE-bench Verified plausible patches"
  - "PatchDiff differential behavioral testing"
  - "7.8% test-validation miss; 29.6% behavioral divergence; 22/77 sampled suspicious patches confirmed wrong; v2 estimated +6.4pp inflation"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: high
claim_type: mixed
---

# PatchDiff: test pass is not behavioral equivalence

## 编译摘要

### 1. Executable tests are necessary but not exhaustive

In the three studied tools, executing all available developer test files identifies an average 7.8% of benchmark-passing patches as incorrect, reducing reported resolution rates by 4.5 percentage points on average (v2 §4.1). This concerns plausible patches, not all generated patches; extra tests can also enforce non-functional conventions.

Therefore:

~~~text
benchmark tests pass
  ≠
behavioral correctness
~~~

### 2. Developer patch is useful as a differential reference, but not unique truth

PatchDiff reports behavioral discrepancies for 29.6% of plausible patches. In the manually inspected sample of 77 suspicious patches, 22 (28.6%) were judged incorrect, 4 (5.2%) correct and 51 (66.2%) uncertain (Table 8). Divergence alone is not a verdict.

So:

~~~text
behavior differs from developer patch
  ≠
automatically incorrect
~~~

The developer patch is a strong comparison anchor, not a complete semantic oracle.

### 3. Differential testing needs adjudication

PatchDiff's stable role is:

~~~text
test-pass candidate
  → differential behavior probe
  → discrepancy
  → semantic/manual adjudication
~~~

This adds a discrepancy-audit layer between test execution and final reference truth, not an exhaustive behavioral-equivalence proof. Assuming the sampled incorrectness rate generalizes to suspicious patches and accounting for additional errors from full tests, v2 estimates 11.0% incorrect plausible patches and 6.4 percentage points average resolution-rate inflation. The older local Raw locator recorded 6.2pp; retain the original Raw, but use the checked v2 figure in current synthesis. No independent replication; results apply to CodeStory, LearnByInteract and OpenHands in the studied setup.

Evidence: https://arxiv.org/html/2503.15223v2 (RQ1–RQ4, Table 8, §5); local Raw L1–39 is a locator, not full paper.

### 4. 对标

- 对 [[Verifiable-Agent-Engineering]]：execution truth must not collapse into finite test-suite pass.
- 对 [[Evaluation-Integrity]]：a benchmark can overstate capability when tests under-specify behavior.

## 关联概念

- [[Verifiable-Agent-Engineering]]
- [[Evaluation-Integrity]]
