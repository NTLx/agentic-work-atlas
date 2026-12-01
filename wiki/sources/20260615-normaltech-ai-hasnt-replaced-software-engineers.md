---
type: source-summary
title: "Why AI hasn't replaced software engineers, and won't"
canonical_url: "https://www.normaltech.ai/p/why-ai-hasnt-replaced-software-engineers"
raw_state: full
source_raw:
  - "[[20260615-normaltech-ai-hasnt-replaced-software-engineers]]"
created: 2026-06-15
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - software-engineering
  - labor
evidence_level: medium
claim_type: mixed
---

# Why AI hasn't replaced software engineers, and won't

## 编译摘要

### 1. 浓缩

Arvind Narayanan、Sayash Kapoor于2026-06-11发表的评论提出decide-execute-deliver sandwich：需求决策、设计实现、验证集成交付是可反复切换的概念层，而非严格时间阶段；理解贯穿三层。AI压缩部分执行成本，作者据此主张需求与问责仍会限制替代，并对未来总体软件工程需求谨慎乐观。这是解释框架及预测，不是不可替代定理，也不保证个人岗位安全。

### 2. 证据校准

- Block、Snap、Intuit媒体案例及59% hiring managers/HBR 21%预期大幅减员与2%实际部署相关大幅减员是作者转引，不是匹配对照或独立证明AI-washing。纽约WARN实际字段为technological innovation or automation，再选具体技术；作者称首年160余家公司未勾选，至5月末NY DOL回复仅Nespresso一例，46/约25,000人。未重新取得行政底表或直接联系DOL；地域、申报门槛、口径和自报限制均在，非美国总体AI裁员率。
- [Fed Crane/Soto 2026-03-23摘要](https://www.federalreserve.gov/econres/feds/ai-and-coder-employment-compiling-the-evidence.htm) DOI10.17016/FEDS.2026.018：按编程技能密集职业而非软件工程师职称定义coder，O*NET+CPS分析发现增长放缓但仍增长，行业冲击控制后存在职业特异性变化。约3pp/年是评论转述，未核原论文对应系数或自雇口径，不当因果精确估计；创业吸收是作者假设。
- [Demirer等作者VoxEU说明](https://cepr.org/voxeu/columns/writing-code-versus-shipping-code-productivity-effects-across-generations-ai-coding) L92–122：10万余GitHub开发者，匹配事件研究，三代工具累计commits约+180%、projects约+50%、releases约+30%；sync单独讨论的代码量超过7倍、PR+65%、release+20%，不能把八倍代码行与累计30% release当同一固定漏斗或价值损失。移动应用子研究未见可检测使用量增加，质量/注意力瓶颈未识别。NBER w35275正式页403，检索摘要另见后续版本+240%/+80%/+30%，不混版、不认定已核全文。未复算数据。
- [SWE-chat v1](https://arxiv.org/html/2604.20779v1) §4.2–4.3/Table3–4：4月样本coding efficiency44.3%（包含Agent自身重写），net code survival50.3%；vibe/纯人写/协作每千新增行Semgrep新发现0.76/0.08/0.14，约9倍/5倍为作者近似，不是实际可利用漏洞概率或提交缺陷率。[9月修订正文](https://arxiv.org/html/2604.20779) §4.2–4.3/Appendix B：仓库205→707、Claude Code会话占比85%→68.8%，效率59.4%、net survival65.4%；相应发现0.47/0.12/0.15（作者约3.8/3.2倍），不可把不同样本变化归因模型进步或套固定倍率。v1的理解19%/生成13%为评论转述，未复算分类。数据为自选公开仓库/工具用户，Semgrep发现未逐项确认可利用性，任务构成与人工审查差异均影响结果；未复现分析。

### 3. 对标与边界

[[AI-Labor-Bottleneck-Shift]]、[[Input-Output-Outcome]]及[[Essential-Complexity]]：代码、提交、发布、使用与业务价值不同，瓶颈可转移也可被后续技术改变。[[Agentic-Engineering-vs-Vibe-Coding]]是一条监督/验证连续谱，而非按工具或职业身份二分。[[Jevons-Paradox-for-Knowledge-Work]]：软件降本可能扩大需求，但岗位净效应还取决于需求与替代弹性、行业结构、技能和分配，未证明软件需求弹性足以抵消替代。制度保留人类责任是规范性选择，不是数据推出的必然定律。应保留决定—执行—交付的真实成本与独立验收，并衡量净就业、招聘入口及技能保持；不能以当前未见大规模替代断言未来不会发生。

## 回核

2026-11-29回读[NormalTech原文](https://www.normaltech.ai/p/why-ai-hasnt-replaced-software-engineers) L17–119（含脚注、不含评论），正文发布日期06-11而非剪藏路径06-15。另核Fed摘要、VoxEU作者报告、SWE-chat两个版本核心表及修订说明；未核全部外引、NBER全文、Fed完整PDF、企业内部数据或复现实验。保留原索引hash，medium/mixed用于具体研究转述，标题预测降权，补充原始研究待正式晋升。

### 关联概念

- [[Agentic-Engineering]]
- [[Vibe-Coding]]
- [[Coding-Agents]]
- [[AI-Labor-Bottleneck-Shift]]
- [[Input-Output-Outcome]]
- [[Agentic-Engineering-vs-Vibe-Coding]]
- [[Essential-Complexity]]
- [[Jevons-Paradox-for-Knowledge-Work]]
- [[Decision-Quality]]

## 原文恢复（2026-12-01）

由历史 Git 提交 `8205aacf439c78b2df21bd2e2926cf89ab9c6892` 恢复既有 Raw；正文 SHA-256 与原 Registry 一致（`6f5d0b2ee7b4d02c5f76e90d20a9c95e740541d217990d2455e7d88d5fdd2fc1`）。历史未恢复说明保留为当时状态；本次不改变编译判断。
