---
type: source-summary
title: "AI Might Be Flooding State Court Houses, but Proving It Is Another Matter"
canonical_url: "https://hai.stanford.edu/news/ai-might-be-flooding-state-court-houses-but-proving-it-is-another-matter"
raw_state: full
raw_storage: r2
author: "Javokhir Arifov; Alexander Spangher; Jonathan Hennessy; Diya Karan; Emaan Hariri; Daniel E. Ho"
published: 2026-11-19
created: 2026-12-03
updated: 2026-12-03
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: medium
claim_type: mixed
source_locator:
  - "Why Detecting AI Is Hard"
  - "Building Ground Truth"
  - "Key Findings: A Third of Cases"
  - "What the Data Can – and Can’t – Tell Us"
---

# AI Might Be Flooding State Court Houses, but Proving It Is Another Matter

## 问题与核心认识

法律文书的专业表达、模板和有限词汇使通用 AI 检测器面临领域迁移。研究者以有记录的幻觉文书构造 PhantomDocket，以 ChatGPT 发布前的文书及其他对照校准检测分数，使用 ScoreMix 估计群体中的混合分布权重。其贡献是改善特定语料的采用率估计，而非证明每份文件的作者身份。

## 证据与校准

- 同一组 Santa Clara 2026 文书随检测设置变化可得到截然不同的判断（报道为 10%–98%）；这首先暴露测量过程的敏感性。
- 非债务催收案件的 AI 辅助比例估计：Santa Clara 38%、San Francisco 36%、Tulsa 17%、Oklahoma 16%。Santa Clara 自我代理与律师代理文书的估计分别为 72% 和 34%。案件类型、代理身份和章节之间存在异质性。
- 补研：[Detection Objection 原论文](https://dho.stanford.edu/wp-content/uploads/GenAI_Courts.pdf)，摘要、Fig. 1、§4.1–4.3、Table 2。论文覆盖 127,518 份 complaints；PhantomDocket 含 980 份记录有幻觉的文件。共同评测子集 Pangram AUROC 约 0.946、EditLens 约 0.896。AUROC 衡量排序能力，不等于精确率或单文书后验概率。文章与论文来自同一研究团队，不计为独立重复验证。

## 质疑与边界

阳性参考来自可观察的严重错误，可能高估典型 AI 特征；负类参考跨越时间，且专业模板、任务结构、人工编辑程度都可能改变分数分布。目标 complaints 与阳性参考文书类型并不完全一致。ScoreMix 估计的是与参考分布相似的混合份额，其解释取决于分布可迁移性。作者称结果保守，不构成严格数学下界。观察性研究未测量法院审理时长、错误率、司法可及性或净福利的因果变化，不能由 AI 采用率推导法院过载，也不能以检测器得分惩罚个体。

## 关联与综合

- [[Evaluation-Integrity]]、[[Evaluator-Miscalibration]]：先定义实际测量目标，区分群体估计、个体分类、幻觉检测和结果质量；用专业领域参考数据校准，报告阈值敏感性、分布迁移和误判成本。
- [[AI-Labor-Bottleneck-Shift]]：低成本生成可能改变进入专业审查系统的需求，但要独立测量队列、复核耗时、错误率与服务结果，才能判断真实瓶颈迁移。
- [[Verifiable-Agent-Engineering]]：生成来源不是验收质量的代理；可执行的事实核验、权威引文和专业责任仍不可省略。

本轮为研究方法的跨域综合，不新建单篇方法或数据集 Entity。Raw 已私有存档；论文仅为外部补研，未独立收录或复跑。
