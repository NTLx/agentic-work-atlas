---
type: source-summary
title: "A weekend of machine mathematics — Charlie O’Neill"
canonical_url: "https://charlesponeill.com/posts/a-weekend-of-machine-mathematics/"
original_raw_file: "raw/20261125-oneill-weekend-machine-mathematics.md"
original_body_sha256: "64e0b8636042b753fef8e5b108662694194e3ad27a0b1ad174d9a9f7b4fe30c3"
indexed_at: "2026-11-26T12:42:03+08:00"
raw_state: index
created: 2026-11-26
updated: 2026-11-29
tags:
  - source-summary
  - mathematics
  - AI-capabilities
  - verification
evidence_level: medium
claim_type: mixed
source_locator:
  - "Opening: weekend scope, undergraduate mathematics background, self-reported API expense and compulsive feedback"
  - "How I began: RH/GRH as changed premise; selection of conditional research opportunities"
  - "The six results: six claimed quantitative improvements, code/PDF release link, certificates, Lean"
  - "I was quite miscalibrated: multiple obstacles, method ceilings, local search versus conceptual shift"
  - "I wasn’t bitter-lesson pilled enough: intervention frequency and alternating optimization/exploration"
  - "Open-weight models did it too: rederivation with DeepSeek and Kimi, some hints, writeup pending"
  - "QED: authorship, recognition and human contribution"
  - "leanprover-community/riemann-hypothesis README: Theorem Statements / Cache / purpose and branch history"
---

# A weekend of machine mathematics：可磨性、研究判断与证明的独立验收

> Charlie O’Neill，2026-11-25，[个人回顾](https://charlesponeill.com/posts/a-weekend-of-machine-mathematics/)。2026-11-29回核全文及此前访问失败的[成果发布页](https://charlesponeill.com/maths-releases/)（现可访问，列12篇，24–27日）。原历史索引/hash保留；未下载论文、计算证书或执行Lean。发布页与文章同源，非独立正确性证明。

## 编译摘要

### 1. 浓缩

- 作者以Levent Alpöge发布的RH/GRH证明及Lean形式化主张为新前提，寻找条件性结果及可继续推进的问题。部分目标不需RH，另一些仍有其他障碍。2026-11-29查[CMI RH页面](https://www.claymath.org/millennium/riemann-hypothesis/)，仍标Active；这不能裁定新证明错误，但不宜把RH/GRH当已获独立数学界确认的定理。本轮未核Alpöge原证明/Lean及后续同行审查。
- 作者声称六项边界改善（原文The six results，发布页前六项），不是六个完整猜想已解决：

| 方向 | 文章及发布页所报结果 |
|---|---|
| ζ函数六阶矩 | 归一化liminf下界41.008→41.6406，预测42仍未达 |
| 二次Dirichlet L函数中心非零 | 94.2730%→超过94.53419890%，发布页称数值证书亦有Lean证明；非Chowla猜想 |
| 连续幂之间素数 | 每个整数n≥1的11/5次幂间存在素数；分析覆盖35万亿以上、计算处理以下；另称Legendre仅检查至10^14，发布页称部分独立重放，不是全域证明 |
| 算术级数最小素数 | 超过58.7%模数n，每个既约剩余类有小于C n^(2−δ)的素数；密度计算称有Lean证明 |
| Hadwiger–Nelson | 6可染色保证至10689顶点或245510边（之前6992/232645）；边界称有Lean证明，不决定平面色数 |
| 七循环强积 | 四/五次强积独立数上界115→112、401→392，称有Lean证明 |

- 59万亿区间检查、51.69TB证书是作者披露规模，不是独立覆盖、验证时间或账单。现发布页还列另外6项，来自扩展合作研究，不计为原周末6项或全部独立从零发现；作者说明Astra开发六篇数学论证/程序、Fable提出替代及审查、Claude整理稿件，部分其他论文采用不同过程，作者承担正确性责任。未核每篇原论文、作者归属或独立重跑。
- 原文“I was quite miscalibrated”：作者高估RH解除障碍的作用；某路线模型判断上限41.998，进一步审视给更低的乐观上限约41.707。两数字为当事人转述、不同分析，不是本轮证明。内层参数/搜索优化与外层路线审视应区分。作者观察长时间少干预的线程进展较多，建议清晰目标和checker；缺少随机/匹配对照，不能确定少干预造成收益。
- DeepSeek/Kimi重推导主要结果时部分有提示，详细报告待发；已知结果复现非独立原创或通用开放权重能力证据。作者披露对部分结果理解不足、即时反馈导致过度投入；数千美元API credits为叙述，不是完整核算。

### 2. 质疑

- 区分证明文本、形式化命题、公理/依赖、数值覆盖、独立检查、文献优先权、科学意义及责任。大证书或Lean标签不代替检查器实际执行及与自然语言命题一致。尤其条件定理须标注RH/GRH等前提，不因作者称新证明发布而自动消去。
- 原文为个人经验，发布页是同一作者团队自报，CMI Active是机构当前页面状态而非对具体证明的反驳。未审阅12篇论文及证明文件、程序、检查器、计算证书、数学专家评议或Lean kernel；不得宣称六项或12项已独立核验、成本效益或新颖性成立。
- 记录所有尝试、失败、模型/工具/资源版本、独立验收及停止条件；证明检查可减少某些验证成本，但不能自动解决原创性与研究价值。保持medium/mixed支持流程观察，不升级数学成果本身的证据。

### 3. 对标

- [[Research-Taste]]、[[Grindability-vs-Verifiability]]：局部搜索与全局路线重估、目标及停止；新前提触发依赖核查而非无差别改写。
- [[AI-in-Mathematics]]、[[Conceptual-Breakthroughs]]：形式化正确性、原创发现、成果意义及现实确认不同。
- [[Verifiable-Agent-Engineering]]、[[Meta-Harness-Optimization]]：真实证据、独立复验、固定资源及旧/新路径比较。对Wiki为研究验收设计，不是本轮已实施或实测。

## 前提与局限性

原始网页全文已回核、发布页访问恢复，但未读取全部独立数学材料；此前无法访问的缺口仅在目录及作者披露层解除。历史Raw索引不变，新增页面及CMI状态作补充证据。

## 关联概念

- [[AI-in-Mathematics]]
- [[Grindability-vs-Verifiability]]
- [[Research-Taste]]
- [[Conceptual-Breakthroughs]]
- [[Verifiable-Agent-Engineering]]
- [[Meta-Harness-Optimization]]
