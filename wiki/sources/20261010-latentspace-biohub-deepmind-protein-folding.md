---
type: source-summary
title: "Why AlphaFold Didn't Solve Protein Folding — Pushmeet Kohli, Google DeepMind & Sal Candido, Biohub"
canonical_url: "https://www.latent.space/p/biohub-deepmind"
raw_state: index
original_raw_file: "20261010-latentspace-biohub-deepmind-protein-folding.md"
original_body_sha256: "e670ed95a95f08ef79312510327f744ed52b182bdd7369cb3c570000abea3483"
indexed_at: "2026-10-10T09:04:36+08:00"
created: 2026-10-10
updated: 2026-11-29
tags:
  - source-summary
  - ai-for-science
  - protein-modeling
  - model-evaluation
evidence_level: medium
claim_type: mixed
source_locator:
  - "Transcript L14-L74：data scaling、找到 scaling law 而非假定 scaling law、problem-first 与多学科方法"
  - "Transcript L76-L106：科学归纳偏置、数据规模、data curation 与 architecture 的共同作用"
  - "Transcript L108-L146：AlphaFold 的实际问题边界、PDB structure、protein dynamics 与从局部模型走向系统上下文"
  - "Transcript L148-L190：design vs understanding、模型内部科学信息、pLDDT calibration 与 behavioral characterization"
  - "Transcript L192-L216：临床/药物发现中的 AI、10x acceleration 与基础研究边界"
---

# Why AlphaFold Didn't Solve Protein Folding

> Pushmeet Kohli（Google DeepMind）、Sal Candido（Biohub），Brandon Anderson主持。现[canonical公开Transcript](https://latent.space/p/biohub-deepmind/)标Oct 9，本地10-10；本轮核00:01:00–00:31:46主要段落。保留历史source_locator及hash，未恢复原始剪藏或重听音频。medium/mixed。

## 编译摘要

### 1. 问题、数据及模型

- 00:01:00–00:08:47：Candido主张寻找有效的scaling关系而非假定任何数据量均能提升能力；metagenomic序列可改善蛋白LM为未量化经验，部分序列可能不完整，不意味着低质量数据无需治理。Kohli以PDB既有资源及细胞×基因数据不足为例，按目标问题选择数据、模型、算力和领域专家，而非预设唯一方法。
- 00:10:48–00:16:00：Kohli以残基相互作用说明科学先验可能提高数据效率，并强调数据覆盖而非重复量；Candido认为少数据时先验有用、规模扩大后错误先验可能限制表现。两者为研发经验与条件性判断，未给跨任务受控收益、最优阈值或证明scale必然替代craft。

### 2. 科学任务与测量边界

- 约00:16:00–00:19:00：Kohli将AlphaFold2目标限定为预测与PDB中实验解析结构对应的构象；未知完整构象分布、动力学、环境依赖及功能。结构预测突破不等于解决全部折叠过程，也不否定其科学价值。Cryo-EM micrograph较接近原始测量，尝试直接学习分布/动力学尚需研究，并非已证明优于PDB训练。
- 00:19:09–00:23:48：Candido以辐条/车轮/自行车比喻局部模型与系统生物学差异，认为蛋白LM内部含结构/功能/运动信息；内部可解码信息与可靠预测、机制或实验结果不等同。设计成功也不意味着完整理解。
- 00:23:53–00:27:04：Kohli以AF2约90 GDT及假想95 GDT但置信失准说明行为边界的重要性；访谈未给具体评测集/校准曲线，95是反事实，不是版本实测。更大模型解释小模型为猜测。机制解释与行为表征、经验校准各自需要验证。
- 补核EMBL-EBI [pLDDT](https://www.ebi.ac.uk/training/online/courses/alphafold/inputs-and-outputs/evaluating-alphafolds-predicted-structures-using-confidence-scores/plddt-understanding-local-confidence/)及[PAE](https://www.ebi.ac.uk/training/online/courses/alphafold/inputs-and-outputs/evaluating-alphafolds-predicted-structures-using-confidence-scores/pae-a-measure-of-global-confidence-in-alphafold2-predictions/)指南：pLDDT估计残基局部结构置信度，0–100不是正确概率；低于50可因无序/柔性或信息不足，不能单独确诊无序。高局部置信不保证域相对定位，PAE是对齐某残基时另一残基的预期位置误差（Å）。EBI示例4E-BP2高置信条件性折叠构象，其结合态已在训练集；不能由此推出所有游离态/配体/环境下结构正确。指南不是本访谈的校准实验，也不覆盖所有AF版本和输出。
- 00:28:08–00:31:46：受访者讨论药物研发不同阶段及10x/100x加速目标，未给具体临床实现时间；10%与10x路径均有价值。不能把结构/分子设计指标转换成临床疗效或总研发加速。

### 3. 质疑与对标

- 按科学问题、测量来源、参考分布、预测输出、适用边界、独立实验及真实结果评价；不因原始信号更丰富而假定可辨识所有隐变量或一定比派生标签有效。
- [[Scientific-Discovery-AI]]、[[World-Model]]、[[Agent-Verification]]：任务正确性、局部/全局置信、经验校准及下游实验分层验收；pLDDT字段不保证校准，不替代独立验证。
- [[20260826-latent-space-anima-physical-world-models]]、[[20261009-latentspace-periodic-synthesis-superintelligence]]、[[20260923-latentspace-eric-biosecurity]]：科学先验、测量lineage和领域数据的相邻来源，不作为本访谈独立实证。未复现AlphaFold、核全部模型论文、数据或临床研究；新增官方指南仅作解释补证。

## 关联概念

- [[Scientific-Discovery-AI]]
- [[World-Model]]
- [[Tool-Use-Architecture]]
- [[Agent-Verification]]
- [[20260826-latent-space-anima-physical-world-models]]
- [[20260923-latentspace-eric-biosecurity]]
- [[20261009-latentspace-periodic-synthesis-superintelligence]]
