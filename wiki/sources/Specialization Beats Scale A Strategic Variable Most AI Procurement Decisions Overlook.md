---
type: source-summary
title: "Specialization Beats Scale: A Strategic Variable Most AI Procurement Decisions Overlook"
created: 2026-05-24
updated: 2026-11-29
tags:
  - source-summary
  - enterprise-AI
  - model-selection
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://huggingface.co/blog/Dharma-AI/specialization-beats-scale"
---

# Specialization Beats Scale: A Strategic Variable Most AI Procurement Decisions Overlook

## 编译摘要

### 1. 浓缩

- Dharma-AI 2026-05-22厂商文章（本地Raw正文回读），以[DharmaOCR论文](https://arxiv.org/html/2604.14314v1)为依据，主张采购应考虑已有专业训练与目标任务。论文HTML标arXiv v1 2026-04-15、正文另有August 24, 2026日期，版本日期存在差异，未核其他版本；本轮核§5–7、Table 1–2及§8.1。
- §5.1：496个巴西葡语OCR样本，363 ESTER-Pt、83法律行政、50 BRESSAY手写；法律子集模型标注后全人工审校。综合分为Levenshtein ratio和BLEU均值，并非字符准确率。作者称benchmark未用于训练，未独立核基座模型数据重叠。
- Table 1：量化DharmaOCR Lite 3B得0.911、Full 7B得0.925，未量化olmOCR-2-7B SFT得0.928；Lite超过测试商业API中最高的Opus 4.6（0.833），但不是全场最高分。博客“最高分/最低成本”表述过强；论文明确有更便宜的其他模型。Lite退化率0.20%为已测模型中的最低值，商业API退化率、时间及相对成本在Table 1均未列。
- §5.2–5.3、§6.2：当地运行模型统一L40S AWS/vLLM配置，8192输出上限；退化需触及输出限制且重复span。百万页成本由处理时间和基础设施小时价估算；商业端按2026-03公开费率，52倍为Lite相对Opus 4.6估算比率，非总拥有成本、生产账单或当前报价。
- §7.2：共同目标域SFT+DPO下，通用Qwen2.5-VL-7B为0.906/1.01%，olmOCR-2-7B为0.927/0.40%；通用3B为0.793/1.41%，Nanonets-OCR2-3B为0.921/0.20%。同架构、不同训练起点支持局部专业化路径比较，非独立操纵统计距离。
- Table 2的olmOCR DPO退化率列0.60%，与Table 1及§7.2的0.40%不一致；未取得轨迹判定，保留差异。通用3B SFT分数0.819高于SFT+DPO 0.793，vanilla退化率0.60%也低于后者1.41%；不是每阶段所有指标单调改善。§8.1仍指出JSON字段间重复问题及未来按文档类型路由的研究计划，不等于已验证该路由。

### 2. 质疑

- 厂商自建任务与模型，特定语言和文档构成、指标权重、版本、训练预算、硬件及推理配置限制外推。已有专业模型的训练经历与数据量不同，不能证明训练距离是唯一或普遍主导变量。
- 未独立复跑、核完整数据集、读图4原始数据或核全部成本分项；52倍为作者报告，未复算。退化并非全部结构错误或稳定性，商业端无该指标，不能宣布三维全面胜出。采购需独立样本及真实成本，并比较任务失败与审核。
- “复利”是适配路径假设；后续更多层级、不同语言领域及长期生产效果未验证。工作流/提示适配不等同训练。

### 3. 对标

- [[Distributional-Alignment]]、[[Specialization-Compounds]]、[[Specialized-Small-Models]]：区分训练起点、模型大小、任务适配及部署位置。
- [[Enterprise-AI-Model-Sourcing]]、[[Layered-AI-Sourcing]]、[[Hardware-Sovereignty]]：用目标工作负载比较自建、API、现成专家及混合方案；本地并非必要条件。
- [[Evaluation-Set]]、[[Verifiability]]、[[Deployment-Product-Flywheel]]：按代表性数据、独立holdout、实际质量及成本判断改进；不强制自训或评测产权。

### 关联概念

- [[Distributional-Alignment]]
- [[Specialized-Small-Models]]
- [[Specialization-Compounds]]
- [[Enterprise-AI-Model-Sourcing]]
- [[Layered-AI-Sourcing]]
- [[Evaluation-Set]]
- [[Hardware-Sovereignty]]
- [[Verifiability]]
- [[Deployment-Product-Flywheel]]
