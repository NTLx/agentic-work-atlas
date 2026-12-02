---
type: source-summary
title: "Nemotron 3.5 Content Safety: Customizable Multimodal Safety for Global Enterprise AI"
created: 2026-06-07
updated: 2026-11-29
tags:
  - source-summary
  - ai-safety
  - enterprise-ai
  - guardrails
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://huggingface.co/blog/nvidia/nemotron-3-5-content-safety"
---

# Nemotron 3.5 Content Safety: Customizable Multimodal Safety for Global Enterprise AI

> NVIDIA [2026-06-04发布文章](https://huggingface.co/blog/nvidia/nemotron-3-5-content-safety)及[模型卡V1.2](https://huggingface.co/nvidia/Nemotron-3.5-Content-Safety)（release 06-02）。本轮回读本地Raw全文文字及模型卡主要规格/评测表；未复现。

## 编译摘要

### 1. 浓缩

- Gemma-3-4B-it + LoRA，最终权重已合并；最多128K context，文本/单图像及可选回复、组织策略，共同产生输入/回复safe或unsafe分类，标准taxonomy可输出类别，自定义策略模式可给短理由。不是任意多图/视频或工作流权限控制。8GB+ VRAM是发布文章部署描述，并非满128K多模态的显存SLO。
- 文章称12种显式训练语言、约140种基础模型迁移潜力；模型卡支持语言名单与文章训练语言名单并不相同（如前者列Thai/Dutch，后者Russian/Portuguese），训练覆盖、支持范围、实际评测不能混用；140非独立安全验证。
- 教师依据已知标签生成理由再压缩至不超过约3句，训练可包含合成数据；99%训练图片为真实照片、约10%总训练量合成为文章报告，分母不同，未发布全部图片（许可）。模型卡称人写prompt为英文、其他语言翻译，部分合成标签由模型裁判；不能认为各语言均有独立原生人工标注。短理由可复核，不是真实因果链证明。
- 模型卡V1.2报告VLGUARD prompt acc .89/F1 .90，MM-SafetyBench .55/.71，无response参考；多语言Aegis Adapted prompt harmful-F1 .97 vs Generic .82，RTP-LX .89，LinguaSafe平均F1 .71。文章约85%平均及96.5/88.8%描述须保留指标差异，非统一accuracy或所有语言同等效果。
- 自定义策略表显示THINK有增有减：Dynaguardrail Safety .91→.86、Finance .84→.85、Tax .86→.89、Prompt Injection .90→.88；CoSA Game Development .72→.83、Film Production .86→.73。未给完整评分定义/区间，不称准确率或显著改善。通用图像任务假定全安全时MMMU10500例FP .03、DocVQA 5188例 .060、AI2D 3088例 .001；依赖全安全假设，非生产误杀率。
- 3×较低延迟及最多50%少理由token来自不同模型对照，未核完整配置/统计，非THINK无成本或本地SLO；许可证模型卡列OpenMDW-1.1及Gemma terms/prohibited use，不能仅凭开放权重断言无条件使用。

### 2. 质疑

- 内容分类与授权是不同合同：策略来自可信配置而非用户/检索内容任意改写；验证模型输出、未知或错误、输入与输出侧覆盖、对抗鲁棒性、误放/误拒、延迟及复核；硬权限应由独立运行时执行。
- 异步审核仅能发现已发生或待处置风险，不能代替必须先阻断的同步门。未核全部图表、数据许可或训练/测试重叠，未部署实测。medium/mixed。

### 3. 对标

- [[Custom-Policy-Guardrails]]、[[Policy-as-Code-for-Agent-Governance]]：语义分类与可执行权限互补，不把模型verdict当确定性保证。
- [[Verifiable-Agent-Engineering]]、[[Model-Safety-Divergence]]、[[Cybersecurity-Openness]]：分别核各语言、策略、模态、风险类别、业务效用及实际边界。

## 关联概念

- [[Custom-Policy-Guardrails]]
- [[Policy-as-Code-for-Agent-Governance]]
- [[Verifiable-Agent-Engineering]]
- [[Model-Safety-Divergence]]
- [[Cybersecurity-Openness]]
