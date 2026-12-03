---
type: source-summary
title: "Why I remain a skeptic"
created: "2026-08-19"
updated: "2026-12-03"
tags:
  - source-summary
  - ai-skepticism
  - labor-politics
  - software-philosophy
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://blog.jsbarretto.com/post/i-remain-a-skeptic"
---

# Why I remain a skeptic — Joshua Barretto (2026-08-14)

## 编译摘要

### 1. 浓缩

作者从个人开源维护实践质疑AI对非平凡软件的端到端效益。七项理由包括行业成果不足的观感、个人未感觉落后、对生产率研究的批评、AI PR和扫描的质量问题、代码数量与软件价值的区分，以及劳动力同质化的担忧。他将[[Peter-Naur]]的理论构建观点概括为代码是输入而非输出；该措辞为Barretto本人所写，并非Naur原句。作者自述专注少数技能后对工作保障有信心，不代表就业结果。

### 2. 质疑与证据对照

- 单一开源维护者的自报观察，缺样本量、PR来源判定准确性、匹配任务、缺陷分母及纵向成本数据。1.5万亿美元投资未给来源；行业无改善、厂商意图和工人议价能力变化均不可当作已证事实。
- [[20250710-metr-early-2025-ai-experienced-os-dev-study|METR 2025-07-10原研究与2026-02-24更新]]（[原研究](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)、[更新](https://metr.org/blog/2026-02-24-uplift-update/)）：原研究16名经验丰富的开源开发者、246项熟悉项目任务，2025年2–6月工具可用条件下平均完成时间增加19%（区间+2%至+39%）。2026-02-24更新（57人/143仓库/800+任务；原参与者子集-18% [-38%, +9%]，新参与者-4% [-15%, +9%]）承认新实验存在参与选择、任务选择及并发计时偏差，新数据不能可靠估计当前提速幅度；不可把早期结果直接外推到2026年。
- [[20260227-cui-three-field-experiments-ai-coding-productivity|Cui等2026三企业现场实验]]（[DOI摘要](https://doi.org/10.1287/mnsc.2025.00535)、[作者团队介绍](https://www.microsoft.com/en-us/research/publication/the-effects-of-generative-ai-on-high-skilled-work-evidence-from-three-field-experiments-with-software-developers/)）：三家企业随机分配AI编码助手的现场实验，共4,867开发者，以随机分配为工具变量估计依从者LATE，完成任务数（每周PR）增加26.08%（SE 10.3%）。这是任务数量口径，不是端到端产品价值、缺陷或全生命周期ROI；实验年代、任务与人群不同，不能与METR直接求平均。
- 原编译误将采用量、Token增长及另一从业者的乐观自报作为反例。采用与生产率不同，既不能证成总体提效，也不能证伪作者的特定维护体验。就业、议价与专业分工需要另行统计或因果研究。
- [Naur 1985原版](https://ingenieria-de-software-i.github.io/assets/bibliografia/programming-as-theory-building.pdf) p.253、256及修改/交接相关段落支持理解的重要性；不是50年受控实证或LLM能力证明。生成更便宜也不自动意味着审查、验证和维护成本趋零。

### 3. 对标与边界

[[Generation-Verification-Asymmetry]]、[[Jevons-Paradox-for-Knowledge-Work]]、[[Taste]]和[[Specificity]]提供相邻假设。综合建议：固定任务、人群、模型、预算、验收合同，记录完成时间、失败及返工、审核成本、实际使用结果和长期维护；分别检验效益与技能变化，不以单一指标或观点阵营判定。对照[[20260816-openai-head-of-design-best-time]]仅作观点对照，不计独立效果证据。原文是作者观点而非系统综述，low/mixed。

## 回核

2026-11-29完整回读本地Raw；[canonical](https://blog.jsbarretto.com/post/i-remain-a-skeptic)直接访问失败但公开搜索索引返回七项正文，标题为Why I remain a skeptic。另核Naur原版关键页截图和上述研究说明/摘要。未核投资总额、具体FAANG依赖、全部文章引链或独立复现实验；补充来源待正式晋升。原Raw不改。

## 关联概念

- [[Joshua-Barretto]]、[[Peter-Naur]]
- [[Generation-Verification-Asymmetry]]、[[Jevons-Paradox-for-Knowledge-Work]]
- [[Taste]]、[[Specificity]]
- [[20250710-metr-early-2025-ai-experienced-os-dev-study]]、[[20260227-cui-three-field-experiments-ai-coding-productivity]]
- [[20260816-openai-head-of-design-best-time]]、[[20260815-engineers-history-reinvention]]
