---
type: source-summary
title: Can we trust LLMs to judge whether a research idea is novel?
canonical_url: https://allenai.org/blog/novelty-bench
raw_state: index
original_raw_file: "20261027-ai2-novelty-bench.md"
original_body_sha256: "beb83ab9d78e20f41f8c6f3d18d298d889071c1312124dda52f4cac4a8c6d3b5"
indexed_at: "2026-11-26T12:31:43+08:00"
author: Ai2
published: '2026-10-27'
created: '2026-11-26'
updated: '2026-11-29'
tags:
- source-summary
- agent-evaluation
- evaluation
- verification
evidence_level: medium
claim_type: mixed
source_locator:
- Building a benchmark for novelty judges
- Small changes can produce very different verdicts
- Toward more reliable evaluation of novel research
---

# Can we trust LLMs to judge whether a research idea is novel?

> **原文保留边界**：来源为公开网页，按 canonical URL 与章节定位结算为可恢复索引（raw_state: index）。Registry 哈希对应临时来源登记摘录（非全文），不是原网页正文或全文哈希；原文需按来源链接回查。读取与结算日期：2026-11-26。

## 编译摘要

### 1. 浓缩

- **研究新颖性必须与论文接收结果区别。** 以 ICLR 2026 审稿人明确评价原创性的记录构造 Human-Only：154 个较高新颖性、145 个较低新颖性的人类构想。Human+Generated 则配对 154 个正向人类构想与 154 个简单生成器产出的构想；后者是弱标签，非逐项真值。一名计算机科学教授盲评30对（28对为Opus 4.6参考配置判错、2对为判对的控制），全部偏好人类构想；这是对弱标签的定向sanity check，非30名专家或随机全量验证。定位：Building a benchmark。
- **评测设置敏感。** 六个 judge 进行 pointwise/pairwise 测试；GPT-5.4 在相同 Human+Generated 对比中，告知恰好一项获得审稿原创性认可与仅询问哪项新颖，两种提示分别得到 93.5% 和 40.9% 准确率。同一模型比较的 52.6 个百分点差异包含任务提示信息改变，不能称作单纯无意义的措辞变化。比较不同 AI 生成器时，跨提示约四分之一至三分之一判决翻转（不同生成器及配置的报告结果）。定位：Small changes。
- **更多计算不必然改进判别。** 报告的一次调用配置中，迭代搜索 judge macro-F1 0.78，简单检索配置 Opus 4.6 为 0.89，前者成本约十倍。另一组实验中，Opus 4.6 三次低推理投票为 0.854，Idea Novelty Checker 0.642、AI Scientist 0.772。两组设置不同，不宜混作同一排行榜。定位：Small changes / more search。

### 2. 质疑

审稿意见是领域内代理证据而非绝对真值，选取极端论文可能夸大区分能力；Human+Generated 的简单生成器没有文献检索或迭代，不能代表最强科研 Agent。30 对复核非随机抽样。准确率受弱标签和提示先验影响，但同一输入判决翻转不依赖标签也能证明不稳定。宏 F1、费用和调用预算均是特定实验，不可外推。研究博客及其数据/代码入口已读取，未独立运行 benchmark。

### 3. 对标

- [[Evaluator-Miscalibration]]：用多模型、多提示、顺序交换、匿名样式和重复调用评估 judge 一致性。不要向生产 judge 暗示答案分布；模型/提示变更必须重新校准。
- [[Evaluation-Integrity]]：新颖性、可行性、正确性与价值分开评估。检索需保留原文定位、检索覆盖与未检到的限制；不因没有找到先例而断言首次提出。
- [[Agent-Knowledge-Management]]、[[Meta-Harness-Optimization]]：知识候选先与既有概念和来源比较；高分不自动晋升为新 Claim。以可独立核实的反例、跨任务回归和人工审查为准入条件。优先保留简单基线，并对额外搜索/推理进行消融。

## 前提与局限性

官方研究博客链接论文、数据和代码；初次编译依据博客报告，第147轮补核论文相关段（见下），不声称已复现。尤其对于生信研究，新颖性应结合专业文献、方法细节、可证伪假设及可复现实验，不能用单个 LLM 分数代替同行评议。

## 论文方法补证（2026-11-29）

重取[Ai2博客](https://allenai.org/blog/novelty-bench) L70–111及[Old Ideas, Novel Problems arXiv v1](https://arxiv.org/html/2610.02022v1) §3–5、Appendix A（L155–170、184–217、239–250、265–269、356–376）。Human-Only并非只用审稿新颖性标记：同时按接收/拒绝、领域评分前/后10%、最低/最高评分阈值、贡献评分、至少多数评审的正/负新颖性信号及无反向信号筛选。低新颖性池145项可被重复配对；Human+Generated为154项人类构想与Sonnet 4.5单次无检索生成、逐领域配对，默认弱标签不代表实际科研构想总体。Opus 4.6移除人类摘要实验结果等信息，可能改变表达；统一Purpose/Mechanism格式后不稳定性仍在。不得直接外推至其他领域或强科研Agent。

P3询问审稿人认可哪项，P4直接询问哪项新颖，二者不是语义完全等价的提示；论文报告同一对比上52.6个百分点差距，而Human-Only约7个百分点。按论文报告至少52.6%判决差异，不依赖弱标签才能观察到不稳定性；不是任意同义改写必致相同跌幅。检索设置为5条摘要，截止2025-03-01（早于会议摘要截止，降低看到目标预印本的机会），不能排除模型预训练记忆或漏检；更强agentic RAG以GPT-5.6 Sol xhigh、arXiv迭代检索及相同时间截止，一次判断0.78 vs简单检索Opus 4.6 0.89，约10倍成本。不同backbone/配置，不单独识别检索迭代的因果贡献；专用judge比较使用配对bootstrap 10,000重采样，论文称最廉价提示配置在两设置均超过两专用judge且成本低30倍以上。成本仅特定实验，不代表当下价格。

工程迁移：对新颖性judge按实际候选分布、语义明确的任务合同、同源/跨源留出集和真实 prior art 复核；不把一致性当正确性，或单次检索未发现先例当首创证明。未复跑、审全部附录/数据代码、独立验证标签或成本，保留medium/mixed/index/hash，论文待正式晋升。

## 关联概念

- [[Evaluator-Miscalibration]]
- [[Evaluation-Integrity]]
- [[Agent-Knowledge-Management]]
- [[Meta-Harness-Optimization]]
