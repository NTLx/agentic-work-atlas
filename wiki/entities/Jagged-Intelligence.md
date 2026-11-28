---
type: entity
title: Jagged Intelligence
aliases:
  - Jagged Intelligence
  - 锯齿状智能
definition: "模型及人机系统的能力与任务收益在不同任务、环境和评测条件下不均匀；具体边界随版本、上下文、工具与使用方式变化。"
created: 2026-05-08
updated: 2026-11-28
tags:
  - AI
  - LLM
  - cognitive-science
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Verifiability]]"
  - "[[Ghost-Intelligence]]"
  - "[[AI-Capability-Gap]]"
  - "[[AI-Psychosis]]"
  - "[[Andrej-Karpathy]]"
  - "[[AI-Restraint]]"
source_raw:
  - "[[Andrej Karpathy: From Vibe Coding to Agentic Engineering]]"
---

# Jagged Intelligence（锯齿状智能）

> [!definition] 定义
> 模型能力及人机协作收益在任务、环境及评测条件间不均匀。须区分模型单独表现与使用AI后的人员/系统绩效；二者均可能具有不均匀边界。

## 关键数据点

- [[Andrej Karpathy: From Vibe Coding to Agentic Engineering]]：2026-04-29访谈本地自动转写。洗车50m、strawberry字母及象棋是轶事；作者对GPT-3.5→4棋谱训练数据明确用不确定措辞，未获训练记录。RL可验证奖励、数据和实验室投入为作者解释假设，不是识别的唯一根因；10x以上是个人观察而非受控生产率。未复播视频或重跑模型。
- Dell'Acqua等[Organization Science 2026-03-11](https://doi.org/10.1287/orsc.2025.21838)（初版working paper 2023-09-18）摘要、引言：预注册758位BCG知识工作者随机分配无AI、GPT-4、GPT-4+提示指导；选定边界内18项任务，AI组平均完成数+12.2%、速度+25.1%（论文表述为更快完成），质量更好；另一选定边界外任务正确率下降。终版摘要将后者表述为19% less likely，此处不擅换算百分点，未重查回归表及底层数据。该研究测的是人机工作绩效，不直接测模型单独能力或训练因果。
- 不把访谈中具体模型实例、实验任务边界或历史数字当作当前能力排名。任务可验证性、样本难度、上下文、工具、模型配置及人的使用方式均可能影响表现。

## 前提与局限性

- 对实际任务建立代表性评估集，覆盖关键正常、反例、失败与高后果边界；区分正确率、完成率、成本和独立验收。
- 以实测选择单次调用、工具、固定流程、Agent或人工处理；任务看似容易并不证明在高能力区，代码能力也不自动推出授权、临床或业务判断能力。
- 验证可改善评估，不证明训练必然成功；评分器可能偏误，任务可验证也不保证模型高表现。随版本及环境变化重新校准，不凭个别轶事或领域声誉替代。
- 外部研究仅补充核验，未新增Raw或复算。

## 关联概念

- [[Verifiability]]、[[AI-Capability-Gap]] — 任务级评价及认知差异。
- [[Ghost-Intelligence]]、[[Andrej-Karpathy]] — 历史观点与比喻，不是训练机制证明。
- [[AI-Psychosis]]、[[AI-Restraint]] — 不应由能力差异推断心理状态；按风险控制行为。
