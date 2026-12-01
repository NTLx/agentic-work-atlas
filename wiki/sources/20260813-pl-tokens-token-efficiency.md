---
type: source-summary
title: "How do programming languages impact token efficiency and correctness?"
canonical_url: "https://danluu.com/pl-tokens/"
raw_state: full
source_raw:
  - "[[20260813-pl-tokens-token-efficiency]]"
source_locator: "Dan Luu 的 programming-language token eval：Zstd、Pandoc、What does it all mean? 及 Appendix（medium / ultra、Guards of Atlantis、eval limitations）；核心结论是不能由两个任务推出语言类别的强优劣。"
created: 2026-08-13
updated: 2026-11-29
tags:
  - source-summary
  - token-efficiency
  - evals
  - coding-agents
evidence_level: medium
claim_type: mixed
---

# How does programming language affect token efficiency and correctness?（Dan Luu）

> 本地Raw为索引。2026-11-29回核[作者原文](https://danluu.com/pl-tokens/)主要章节、附录及后续UPDATE；保留原哈希和索引元数据，未恢复历史版本或复算轨迹。

## 编译摘要

### 1. 浓缩

- 两个主要任务以GPT-5.6 Sol/Codex medium及ultra运行：Zstd按RFC及勘误从头实现解码器，测试不提供给Agent，容器无互联网；Pandoc改编ProgramBench，提供材料与可见测试，另用holdout评分。图横轴为生成费用（可切换时间），纵轴为测试正确性，不是源码token密度或全生命周期成本。
- Zstd medium主流动态语言在该图较占优，ultra静动态混合；Pandoc亦无明显类别支配。流行度（GitHub使用量）与效果有弱至中等相关，未展示完整相关系数，不证明训练数据或RL投入造成差异。作者95%/98%为事先向朋友登记的主观置信，而非统计置信水平或正式检验；60%静态ultra优势猜测证据不足。
- 具体失败：Zstd Clojure因byte转换错误影响medium 36/40、ultra 5/40程序。说明语言、工具链、任务及配置交互；不是Clojure普遍失败率。作者报告修复逾100个按条件计的评测问题，仍可能残留，包括构建约定歧义、工具链与不对称限制、测试泄漏、Assembly条件未真正执行要求。未取得公开实验代码，未复验。
- 第三项Guards of Atlantis 2规则不完整且冲突，作者以既有两份实现校验为oracle但承认仍可能有错误；各语言分数接近0，不足以区分语言。不能将该探索遗漏后称只有两个实验，也不宜把这项与两个主要任务直接合并。
- 迭代附录：单一任务上ultra一次平均成本/正确性和时间表现优于medium反复运行；保留上下文优于每轮清空。medium在达到隐藏测试100%后停止，ultra无同等停止信号；未给跨任务对照，不能推广为Ralph loop普遍劣势。
- 附录与脚注2：告知存在隐藏测试后作者观察到可见测试成绩下降而隐藏测试改善；未提供完整效应量，holdout由Agent生成、经Agent审查而未逐例人工核验。明确告知测试存在不等于公开答案或保证泛化。作者对其他公开bench的执行路径错误和无效断言有调查，但本轮未独立重跑这些bench。
- 主要评分未全面测内存安全：作者补充让Agent做短时检查，Pandoc的C实现全数及C++除一个外发现内存问题；没有独立安全审计或完整样本/扫描日志，不推普遍漏洞率。正确性、可维护性、安全及成本需分别测。

### 2. 交叉验证与质疑

- 作者后续UPDATE引入[MirrorCode v1](https://arxiv.org/html/2606.30182v1)（2026-06-29），本轮核摘要、§2.1、§3.2、附录C.1 Table5及§4.3局限。25个CLI重实现目标、六种语言（Python/C/Go/Rust/OCaml/Ada），不允许网络下载依赖。作者报告各语言完整通过率差异不明显；不是等效性证明。
- Table5只统计已解决任务：每target/language取总token中位数，按target内几何均值归一，再跨target汇总。Opus4.7（19 targets）Python .77、Ada 1.26、最大最小比1.64、置换p=.005；GPT-5.5（15）Python .79、Ada1.29、比1.63、p=.007；Gemini3.1 Pro Preview（6）最大最小比2.05、p=.254。统计差异不等于成本差、全部尝试或生产效率；条件化成功会改变样本构成。StarCoder语言训练比例是参考语料而非这三种被测模型训练数据。未复算表格或获取全部轨迹。
- 两项研究在语言集合、任务、模型、评价方式和预算上不同。均不支持从短题源码长度推出通用Agent效率排名，也不支持语言完全不重要或工作流优化必然压倒语言选择。应保留语言约束、生态、运行性能、安全和维护指标。

### 3. 对标

- [[Agentic-Workflow-Token-Efficiency]]、[[Minimal-Pair-Evaluation]]：在代表性任务内固定模型、工具链、预算和合同，统计全部尝试成本、成功率、质量及失败分布；按任务分层报告。
- [[Goodharts-Law]]、[[Evaluator-Miscalibration]]、[[Automated-Criteria]]：独立验收、隔离评分器、查实际测试执行路径、反例与边界；不能因通过测试就推断有效行为。
- [[Programming-Languages-as-Thinking-Tools]]、Ralph loop：保留任务及上下文策略取舍，不以此建立跨语言或上下文清空的普遍定律。

### 关联概念

- [[Mechanical-Sympathy-for-LLMs]]
- [[Evaluator-Miscalibration]]
- [[Goodharts-Law]]
- [[Minimal-Pair-Evaluation]]
- [[Agentic-Workflow-Token-Efficiency]]
- [[Token-Supply-Chain]]

## 原文恢复（2026-12-01）

由历史 Git 提交 `55b5339c40c8274caf15467463792ba1348d2c78^` 恢复既有 Raw；正文 SHA-256 与原 Registry 一致（`235471ab11d87225717950b8100eec455028ad7c36673493f11c0c64781e1f4e`）。历史未恢复说明保留为当时状态；本次不改变编译判断。
