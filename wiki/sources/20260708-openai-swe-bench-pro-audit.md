---
type: source-summary
title: "Separating signal from noise in coding evaluations"
source_raw:
  - "[[20260708-openai-swe-bench-pro-audit]]"
canonical_url: "https://openai.com/index/separating-signal-from-noise-coding-evaluations/"
raw_state: full
source_locator:
  - "731 tasks → 286 flagged"
  - "agent audit 200 / human audit 249; five engineers per flagged task"
  - "strict / underspecified / low-coverage / misleading prompt taxonomy"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: high
claim_type: mixed
---

# OpenAI SWE-Bench Pro audit

> OpenAI 2026-07-08，[原文](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)，本轮核全文及本地Raw定位摘编，未复跑。

## 编译摘要

### 1. 浓缩

- 731个公开split任务，先用指令、模型尝试及测试分析筛286疑似问题，再并行深审。Codex investigator多次检查仓库、环境、测试与失败，研究员终判；人工组每题5名有经验工程师，先独立看题目/测试/gold patch，再看管线及转录，低置信和分歧升级。
- agent-assisted审计判200项breaking（200/731=27.4%），人工249项（249/731=34.1%）。均以全公开集为分母但深入审查限预筛286，剩余未同样审查；不能视作随机样本估计、精确全库坏题率或审计器召回率。作者估约30%，并撤回此前采用Pro的推荐。
- 四类：测试限制未要求的实现细节、提示漏掉不可合理推断要求、测试覆盖不足使不完整解通过、提示与预期矛盾。人工对管线标出的类别有74%重合，不是总体准确率；低覆盖作为最常见问题人工9.4% vs管线4.1%（原文全benchmark口径）；人工更常多标签，不简单相加。未审全部个案或标注数据。

### 2. 质疑

- 测试既可能错拒正确解，也可能错放不完整解；gold patch是参考而非独立完备规格。仓库历史及需求沟通不能自动转成公平孤立任务。两路径共享筛选与证据，非完全独立统计样本。
- 23.3%→80.3%为原文八个月公开split前沿结果描述；非同设置纵向对照或真实软件交付率。未确认全部配置、未筛任务、私有split、置信区间及修复后表现；high/mixed仅支撑该审计记录，不推广到所有版本及当前模型。
- 另核2026-02-23[Verified审计](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)：选27.6%难解子集，至少59.4%该子集测试拒绝功能正确解；模型复现部分gold patch/题面细节提示污染，未取得训练数据证明全部污染。与Pro样本及类别不同，不混算。

### 3. 对标

- [[Evaluation-Integrity]]、[[Verifiable-Agent-Engineering]]：先审题面、独立oracle、判定和运行有效性，再解释模型能力；保留失败分母、版本及污染边界。
- [[SWE-Bench]]、[[Task-Horizon]]：单任务分数不等于长程连续维护或自治责任；真实业务仍须独立验收。

### 关联概念

- [[Verifiable-Agent-Engineering]]
- [[Evaluation-Integrity]]
- [[SWE-Bench]]
