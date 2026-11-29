---
type: source-summary
title: "GeneBench: Assessing AI Agents for Multi-Stage Inference Problems in Genomics and Quantitative Biology"
source_raw:
  - "[[20260423-openai-genebench-target-identifiability]]"
canonical_url: "https://cdn.openai.com/pdf/6dc7175d-d9e7-4b8d-96b8-48fe5798cd5b/oai_genebench_benchmark.pdf"
raw_state: full
source_locator:
  - "103 evaluations / 10 domains"
  - "agent-visible-data recoverable target"
  - "target-identifiability + trace/leakage/shortcut/prompt-grader audits"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: high
claim_type: mixed
---

# GeneBench target identifiability

> 回核[原报告](https://cdn.openai.com/pdf/6dc7175d-d9e7-4b8d-96b8-48fe5798cd5b/oai_genebench_benchmark.pdf)（2026-04-23，31页；首页、p.6构建方法、p.24及pp.26–30示例关键段）。本地 Raw 是报告定位与证据摘记，并非 PDF 全文；本轮未重跑 benchmark。

## 编译摘要

### 1. 参考目标必须能由获准证据恢复

103 项任务跨10个领域，包含 QC、探索、建模、诊断和依赖前序决策的多阶段推断。构造者要求 staged files 与提示足以恢复评分目标；评分针对实际样本在可辩护分析下所得量，而非不可直接获知的模拟生成参数。应区分科学 estimand、有限样本 estimator 与评分 reference。

### 2. 评分容许合理分析变化，而非唯一实现

在示例 LDL-C GWAS 中，校准用药影响、选择性随访的加权与变异位点 QC 分别影响目标表型、目标人群及有效信号。通过消融检查，作者验证错误分支能与正确目标区分；合理数值和实现差异可在容差内通过。该例的权重与校准是特定数据和假设下的方案，不是所有 GWAS 的固定流程。

### 3. 发现异常不等于采取正确行动

报告首页给出 GPT-5.5 xhigh 25.0%、另行报告的 GPT-5.5 Pro 33.2% eval-level pass rate，均为特定模型、harness 和任务下的结果；不是完成率、真实科研成功率或跨设置直接排名。作者在轨迹中观察到模型能发现局部异常却未据此修改后续分析。这提示应检查异常是否实际改变分析状态、相关依赖是否重算及最终目标是否满足，而不只是记录模型提到异常。

### 4. 质疑与对标

- 构建阶段的科学、方法及目标可辨识性独立复核，连同泄漏、捷径和评分错配审计，不能替代每次运行的独立验证；最终二元评分也不能充分证明因果链中每一步都正确。
- 受控 benchmark 设计成存在可辩护的参考答案，不代表开放式研究问题均可辨识、具有唯一答案或能由同类数据解决。未验证真实研究收益，也未随机比较不同 reference 设计。
- 对 [[Verifiable-Agent-Engineering]]：目标可辨识性先于评分；对 [[Agent-Verification]]：必须区分诊断记录、状态改变及实际结果。对 [[Scientific-Discovery-AI]]：任务级推断能力不等于新科学发现。

## 关联概念

- [[Verifiable-Agent-Engineering]]
- [[Agent-Verification]]
- [[Scientific-Discovery-AI]]
