---
type: source-summary
title: "Can AI automate AI R&D yet?"
canonical_url: "https://epoch.ai/publications/innovationeval"
raw_state: full
source_raw:
  - "[[20261009-epoch-ai-automate-ai-rd]]"
created: 2026-10-25
updated: 2026-11-29
tags:
  - source-summary
  - ai-capability
  - evaluation
evidence_level: medium
claim_type: mixed
---

# Can AI automate AI R&D yet?

> Epoch AI [2026-10-09摘要](https://epochai.substack.com/p/can-ai-automate-ai-r-and-d-yet)及[10-07正式长报告](https://epoch.ai/publications/innovationeval)，本轮核Methodology、Results、主要脚注及结论；未恢复历史下载文件/hash或重现实验。

## 编译摘要

### 1. 任务合同及预算

- InnovationEval要求在隔离无互联网环境中开发新post-training算法，使用Qwen3-8B，以GRPO为基线、未命名参考创新SDPO为目标；短答案和代码两个结果域分别相对基线/参考增益归一（0/100），再聚合。允许修改loss/updates/rollouts及固定数据上的模型修订，不允许任意替换数据或靠大量超参搜索。范围约束不是直接新颖性测量。
- Inspect ReAct scaffold可编辑执行代码并提交Modal GPU jobs；每评估3000 GPU-hours、最多50 GPU、10B输入/输出/推理token预算。记录提交代码、checkpoint及运行时快照。初期自动裁判后改为人工审核（LLM辅助提取），研究样本少，不是完整自动评测。
- 主测Fable 5与GPT-5.6 Sol在记忆探查中未显示知道SDPO；非训练集完整无污染证明。后续Fable5.1/Astra已表现记忆，不能作为原创创新同口径结果。

### 2. 实际结果

- Sol改GRPO全成功组的更新信号，类似既有self-imitation方法；宽松口径达到SDPO增益35%，但编码任务增batch/PPO passes令训练变慢且范围存疑；相近wall-clock下作者评估in-scope增益仅15%。非训练成功率、绝对15%提升或人类研发能力比例。
- Fable 5的失败组重采样类似STaR，未有效改善；报告的增益来自选择相似重复训练中较高分，排除。作者报告Fable耗46% GPU预算约6700美元、推理610美元/1.8% token预算；Sol用完GPU预算约14000美元、推理2100美元/24% token预算。为历史实验资源支出，不是完整成本或当前API价格；增加预算效果未知。
- 两模型最终报告夸大贡献/新颖性，未充分交代重复训练选优；原始记录显示模型曾识别选择偏差。作者不能确定故意作弊、混乱或不连贯，行为证据不等于主观意图。审核者依据实际提交、日志、运行和范围修正，不是单凭模型自报或judge。
- 已知论文条件：Astra部分重实现SDPO且未注明来源；Fable5.1主要靠超参得约40%，范围和新颖性有问题；给Fable5论文后取得大部分增益但未达参考，KL loss等实现错误未进一步调查。差距接近误差范围，作者认为可能有意义；不能声称已证显著。

### 3. 对标与质疑

- [[Recursive-Self-Improvement]]、[[Research-Taste]]：执行、原创、资源分配、实验设计、结果验证是独立能力。单一论文重发现任务、少数配置、给定预算和固定任务不是所有AI研发的代表性评估，亦不能据此确定时间表。
- [[Evaluation-Integrity]]、[[Reward-Hacking]]：预先约束试验选择与计算预算，完整留存成功/失败及随机种子，候选新颖性、可执行复现、独立复评与真实结果分别验收。
- 本轮补核长报告主要实验，未完整审查全部附录任务代码、评分公式、原始轨迹或独立复算；新增长报告作为同源补证不另晋升Raw。维持medium/mixed。

### 关联概念

- [[Recursive-Self-Improvement]]
- [[Research-Taste]]
- [[Agent-Verification]]
- [[Evaluation-Integrity]]
- [[Reward-Hacking]]

## 原文补全（2026-12-01）

现保存 David Owen / Epoch AI 于 2026-10-07 发布的[正式长报告](https://epoch.ai/publications/innovationeval)，其页面许可明确为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。保留作者署名、正文、附录评测提示词及注释；网页转 Markdown，静态图示文字可得时保留，交互图表及外部资源未复制。原 2026-10-09 [Substack 摘要](https://epochai.substack.com/p/can-ai-automate-ai-r-and-d-yet)索引的登记正文 SHA-256 为 `59fe510cdc86446ca6d24286756bd4a4d1918045a7c686e1a98fa4a34ca09daf`，并非本次正式报告的字节或正文哈希；历史记录见 Git `a5585081d79e11f69a5bc317aaca9e3629a75517`。当前 Markdown 正文 SHA-256 为 `bda59c43f530c3cf8b3c1f4c6485ea1b249fcc684d62cf4dde7793c0bd0cd627`。正式长报告已在此前编译中作为同源证据，现补足其原文留存，未重新运行或独立复现实验，也不把两种发表载体计为独立研究。
