---
type: entity
title: Proof Indigestion
aliases:
  - Proof Indigestion
  - Proof Abundance
  - Proof Scarcity to Abundance
  - 证明消化不良
definition: "Tao提出的条件性风险：AI生成数学成果的速率超过验证、解释、共同体接纳或理论整合能力，导致潜在积压"
created: 2026-08-20
updated: 2026-11-29
tags:
  - knowledge-management
  - ai-capability
  - proof-verification
  - mathematical-research
evidence_level: low
claim_type: mixed
related_entities:
  - "[[Terence-Tao]]"
  - "[[Mathematical-Canonicalization]]"
  - "[[Slopocalypse]]"
  - "[[Goodharts-Law]]"
  - "[[Validation-Pipeline]]"
  - "[[Knowledge-Compilation]]"
source_raw:
  - "[[20260820-arxiv-2608.16753-mathematics-ai.pdf]]"
  - "[[20260918-terence-tao-if-math-more-than-proof]]"
---

# Proof Indigestion（证明消化不良）

> [!definition] 定义
> Tao在2026年ICM演讲及其论文§7中提出的条件性风险：若AI研究能力充分提升，而社区制度和处理能力未相应变化，数学成果的生成、验证、沟通、接纳与规范化可能发生速率失配。这不是已经测得的全球数学研究相变。

## 五阶段问题求解流程

| 阶段 | 目标 | 可能积压 |
|---|---|---|
| Solve | 获得新解 | 待验证的证明 |
| Verify | 检查正确性 | 正确但未能清晰解释的证明 |
| Communicate | 使结果可被理解 | 待同行评价的稿件 |
| Digest & Accept | 共同体吸收与接纳 | 尚未纳入相关工作的结果 |
| Canonicalize | 纳入成熟理论与工具箱 | 已发表但尚未整合的成果 |

原文Figure 4及Goals 6.1–6.5逐步显化目标，§7列出四处相邻阶段的潜在失配。作者也认为AI将改善解释能力、可辅助审稿筛选，故不能断言后两阶段完全无法被AI加速，或预设各阶段的定量速率。流程可反复迭代，非严格单向生产线；理论构建、教学、指导和共同体服务还需分别分析。

## 关键数据点

- First Proof第二批（[原报告](https://arxiv.org/html/2606.18119v1) §1.2–1.3、Table 3–4）：四系统、10题、39份提交（一次技术失败未提交），至少两名专家评每份；合计7题至少一份达到通过标准，含基本无瑕疵或小修（可能仍有数学缺口或引文问题）。非单系统70%准确率，也非普遍科研成功率。
- Table 4各提交成本约8–951美元；A/B/C为计费金额，D按日志和标价估算，服务器及人工研究成本另计，非独立每成功题全成本。
- Tao称Erdős数据库已有数十份AI生成证明提交，且相当一部分未获专家验证/担保；非“多数错误”或精确积压统计。

## 从验证到理解

Sanderson在Tao博客的客座文章（[[20260918-terence-tao-if-math-more-than-proof]]）提出open exposition problem：已经有证明仍可能需要解释为何提出问题、如何发现关键构造及在何处迁移。Erdős #1196的后续论文（https://arxiv.org/abs/2605.00301）报告由GPT-5.4 Pro输出启发的von Mangoldt加权Markov链方法及其他应用；这是一例后续理论扩展，非解释效果的受控实验。解释与[[Mathematical-Canonicalization]]互补，不替代正确性。

## 应用建议（本库综合）

按队列分别记录待核结果、核验通过、说明充分度、实际复用、反例及维护责任；把资源向真正瓶颈分配。AI可辅助筛查、形式化、找反例和整理解释，但独立验证、正确归因与共同体评价不能被同一生成过程的自评替代。既可限制低价值生成，也可提高消化能力，避免以论文/证明数为唯一目标。

## 前提与局限性

2026-11-29回核[Tao arXiv v1](https://arxiv.org/html/2608.16753v1) §3–10、附录A及Sanderson正文；另核First Proof §1.2–1.3、§2.1–2.2选题及测试条件相关段与成本表、#1196后续论文摘要。Working Hypothesis是条件而非作者要求相信的事实；原文未量化各阶段吞吐或积压，未证明所有AI成果缺理解。low/mixed（规范性分析与有限案例）；没有重做数学证明或独立复评。历史PDF索引及hash不改，新增原始材料待正式晋升。

## 关联概念

- [[Terence-Tao]] — 条件分析与目标显化
- [[Mathematical-Canonicalization]] — 理论整合
- [[Slopocalypse]] — 低质量产物拥堵；证明积压也可包含正确结果
- [[Goodharts-Law]] — 代理指标与实际目标的潜在偏离
- [[Validation-Pipeline]]、[[Knowledge-Compilation]] — 相邻工程与知识治理方法
