---
type: source-summary
title: "Jeff Dean: The 1% Rule for Building in AI"
source_raw:
  - "[[20260730-jeff-dean-1-rule-building-ai]]"
canonical_url: "https://www.ycrootaccess.com/p/jeff-dean-the-1-rule-for-building"
raw_state: full
created: 2026-08-31
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - context-engineering
  - inference-engineering
  - taste
evidence_level: medium
claim_type: mixed
---

# Jeff Dean: The 1% Rule for Building in AI

> Root Access / Startup School 2026，Diana Hu访谈Jeff Dean，2026-07-30。本地完整文字稿回读，未重听音频；结合Google原研究摘要核历史TPU口径。访谈是工程回顾与建议，非产品收益独立评估。

## 编译摘要

### 1. 浓缩

- 02:40–16:11：搜索索引可放RAM、2013语音每日3min/用户预计服务器翻倍，是主持人与Dean回顾/估算；后者称早期TPU能效30–80×、低延迟20–30×。核Jouppi等[ISCA 2017论文官方摘要](https://research.google/pubs/in-datacenter-performance-analysis-of-a-tensor-processing-unit/)：第一代TPU自2015部署，比较同期Haswell CPU/K80 GPU，MLP/CNN/LSTM覆盖当时Google约95% NN推理需求；平均速度15–30×、TOPS/Watt 30–80×。这是历史工作负载测量，不是访谈所说20–30×延迟的直接证据或当代LLM性能。未核全部正文/分任务P99。HBM数据搬运约千倍计算能耗为对谈数量级示意，依精度、硬件与操作，不能用固定系数估算全部I/O。batching可摊销搬运但影响等待/延迟；硬件专用化也有适用性与灵活性取舍。
- 16:11–25:21：检索、上下文、工具、分解与评估属于系统设计。Dean与Ghemawat以内部微基准、修改、重测、广域基准及cache footprint写成skill，称某些问题有效，无匹配前后数值。数天/数周软件重实现、分布外衰退、多Agent候选探索为案例和建议；并行可能用更多计算，不能仅看搜索次数或持续时间。
- 25:21–36:36：0–1% vs20%是创业筛选启发，6–12月追赶是预测。失败率低/高不能单独决定产品机会；需要明确目标、代表性评测、专有数据权限、客户价值、实现可行性及持续成本。语言迁移可由旧实现及测试约束，但已有测试不保证完整行为等价，未核具体重写结果。高层选题、定期记录和回顾预测为培养判断的建议，非人类永恒优势。
- 36:36后：不可靠晶体管为思想实验；MapReduce将业务计算与并行/容错分离是参与者回忆，未回核原论文。42:08后自动实验包括提出假设、实现、评估、整合子问题；量子化学DFT神经近似约300000×及接近准确为未命名历史案例，没有可识别模型、误差、分布外、硬件或费用，不能作为已独立核验的加速值。近似筛选需用可信精确计算/实验复验；发现/单位compute是候选目标，不等同真实科研产出。
- 后段回忆蒸馏论文被拒、用于Flash/Pro及持续学习方向；第82轮已核2015蒸馏论文，不由回忆确定拒稿记录或现版配方。人类与模型数据量千倍为类比，非同口径学习效率实验。

### 2. 质疑与对标

- [[Inference-Engineering]]、[[Token-Supply-Chain]]：应以同模型、硬件、输入输出长度、并发、质量约束、端到端延迟及全部成本比较，不将TOPS/Watt等同任务能效。
- [[Context-Engineering]]、[[Agent-Verification]]：微基准skill是可复用候选，须保留原始基线、结果、版本及独立回归。旧实现/测试只是规格的一部分。
- [[Recursive-Self-Improvement]]、[[Scientific-Discovery-AI]]、[[Research-Taste]]：实验吞吐、代理验证、研究选择及外部验收不同；第86轮Anthropic 129择选样本64%、另127强人工节点约20%，不与Dean的开放研究观点构造直接冲突。
- 访谈未提供原始实验日志、可复现长程任务、DFT模型或创业样本；TPU仅补核原论文摘要，不重跑或测当前硬件。保留medium/mixed，预测不提升为实证。

### 关联概念

- [[Context-Engineering]]
- [[Inference-Engineering]]
- [[Recursive-Self-Improvement]]
- [[Agent-Verification]]
- [[Taste]]
- [[Research-Taste]]
- [[Specialized-Small-Models]]
- [[Specificity]]
- [[Model-Distillation]]
- [[Scientific-Discovery-AI]]
