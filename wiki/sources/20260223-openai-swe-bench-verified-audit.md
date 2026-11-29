---
type: source-summary
title: "Why SWE-bench Verified no longer measures frontier coding capabilities"
source_raw:
  - "[[20260223-openai-swe-bench-verified-audit]]"
canonical_url: "https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/"
raw_state: full
source_locator:
  - "138 selected hard tasks / 64 o3 runs"
  - "at least six engineers per task + re-verification"
  - "59.4% material-issue rate inside the audited subset; contamination evidence"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: high
claim_type: mixed
---

# OpenAI SWE-bench Verified audit

## 编译摘要

### 1. Reference/test quality can dominate the remaining failures

OpenAI's audit found material prompt/test issues in 59.4% of the selected 138-task subset that o3 failed to solve consistently over 64 runs.

The relevant unit is therefore:

~~~text
selected hard-task subset
  → expert specification/test audit
  → benchmark-quality judgment
~~~

not the full 500-task benchmark. In the selected subset, 35.5% had tests enforcing particular implementation details, 18.8% tested additional functionality not stated in the prompt, and 5.1% had miscellaneous issues. These are audit-subset proportions, not whole-benchmark error rates.

### 2. Independent human review improves benchmark construction, not run-level truth

At least six engineers independently reviewed each selected task, with additional re-verification for flagged issues.

This is strong evidence that benchmark reference/test quality itself requires an oracle-audit layer. It is not evidence that every model run received an independent external verdict.

### 3. Contamination and reference validity are different failure modes

The same post reports tested frontier models reproducing human gold-patch/problem details for some tasks. This is behavioral evidence consistent with training exposure, not inspection of training corpora or a measured contamination prevalence. OpenAI stopped reporting Verified for frontier launches and recommended the public split of SWE-bench Pro; it also reports residual contamination there. This is a dated publisher recommendation, not evidence that all uses of Verified are invalid or that Pro is contamination-free.

Therefore:

~~~text
bad tests / bad specification
        ≠
training contamination
~~~

Both can corrupt a score, but by different causal paths. A model exposed to a solution may also pass an underspecified test by reproducing hidden expectations; the mechanisms can interact. Rechecked local Raw L1–32 (locator) against official audit Background, Too narrow and too wide tests, Contamination summary/examples and Discussion; no access to underlying training data or independent replication.

### 4. 对标

- 对 [[Verifiable-Agent-Engineering]]：reference truth 必须与 execution truth 分开。
- 对 [[Evaluation-Integrity]]：benchmark contamination and benchmark validity are distinct integrity dimensions.

## 关联概念

- [[Verifiable-Agent-Engineering]]
- [[Evaluation-Integrity]]
