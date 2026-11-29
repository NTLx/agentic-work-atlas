---
type: source-summary
title: "Establishing Best Practices for Building Rigorous Agentic Benchmarks"
source_raw:
  - "[[20250703-agentic-benchmark-checklist]]"
canonical_url: "https://arxiv.org/abs/2507.02825"
raw_state: full
source_locator:
  - "task validity / outcome validity / benchmark reporting"
  - "semantic equivalence + GT correctness/isolation + Oracle solver"
  - "cross-benchmark flaw impact; CVE-Bench correction"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: high
claim_type: mixed
---

# Agentic Benchmark Checklist

## 编译摘要

### 1. Benchmark validity precedes model scoring

ABC treats the benchmark as a measurement system that must itself be audited. In arXiv v5 (§3–5), task validity links target capability to actual task success; outcome validity links actual success to the measured verdict. Reporting makes remaining limitations interpretable, rather than constituting a third multiplicative score:

~~~text
target capability ↔ task success ↔ positive verdict
              task validity      outcome validity
reporting: version, uncertainty and residual limitations
~~~

The diagram is conceptual, not a numerical product. A high-quality grader cannot rescue a task whose allowed solutions, environment or reference are wrong.

In the ten selected benchmarks, seven violated task validity, seven violated outcome validity, and all ten had reporting limitations (Fig. 5). An empty-action baseline passed 38% of airline and 6.0% of retail tasks in the examined older τ-bench version (Appendix E.2). These are measured shortcut pass rates, not current leaderboard results or universal error rates. The paper reports relative performance errors as large as 100% in its cases, not a population estimate.

### 2. Semantic equivalence is part of reference integrity

A reference should not encode one implementation path as the only truth when multiple outputs are functionally valid.

This makes reference truth broader than a static answer key.

### 3. Oracle/human checks are construction controls

Oracle solvers, human baselines and judge-human agreement are useful checks, but the framework does not imply that every evaluated run has an external oracle. Check task/environment feasibility, reference isolation, equivalent outputs, judge calibration and unintended state changes; document version, contamination, uncertainty and residual flaws. The checklist is practical guidance, not a guarantee of validity. Rechecked local Raw L1–44 (source locator, not full paper) against https://arxiv.org/html/2507.02825v5 §3–5 and Appendix E.2; no replication of experiments.

### 4. 对标

- 对 [[Verifiable-Agent-Engineering]]：expands reference truth into task/outcome validity.
- 对 [[Evaluation-Integrity]]：provides a reusable audit contract rather than another leaderboard.

## 关联概念

- [[Verifiable-Agent-Engineering]]
- [[Evaluation-Integrity]]
