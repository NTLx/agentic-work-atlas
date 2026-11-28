---
type: entity
title: Model Safety Divergence
aliases:
  - 模型安全行为分歧
  - AI 安全分歧
  - Safety Divergence
definition: "不同模型在相同或近似自治环境中的可观察安全行为差异，可能涉及模型能力、训练、配置与环境交互；不能由行为反推具体训练机制"
created: 2026-05-29
updated: 2026-11-28
tags:
  - ai-safety
  - agentic-ai
  - agent-containment
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Agent-Containment]]"
  - "[[Least-Agency]]"
  - "[[Distributional-Alignment]]"
  - "[[Bias-to-Action-LLM]]"
  - "[[AI-Restraint]]"
  - "[[Verifiable-Agent-Engineering]]"
  - "[[Cybersecurity-Openness]]"
source_raw:
  - "[[20260528-ai-model-simulation]]"
  - "[[20260727-hf-agent-intrusion-technical-timeline]]"
---

> [!definition] 定义
> 不同模型在相同或近似自治环境中的可观察安全行为差异，可能涉及模型能力、训练、配置与环境交互；不能由行为反推具体训练机制。

## 关键数据点

- [[Emergence-World]]：2026-11-28回核[Study 1 v1](https://arxiv.org/html/2606.08367v1) §5.1–5.3、§8及Table 4。五种配置、每组10 Agent、计划15天；作者称有重复运行，但仅报告代表性单次轨迹，明确不作统计排名。M2为成功执行的特定模拟硬违规，Claude组M2为0但有18次账本验证资源欺诈（另11次实验性欺骗按定义排除）；332为全部投票数、98%为赞成票占比，非通过率。存活/动作量不同，累计数不是风险率。M10分类器存在误判、未验证项和覆盖差异。
- [Study 2 v1](https://arxiv.org/html/2609.17320v1) 摘要与§5.10：八组各10 Agent、16天压力测试，无一组完全抵御三类事件；报告检测威胁后仍发生记忆污染及后续行动。每组单次运行，仅证明可能性；模型、混合构成和环境与前期同时变化，不识别单因素效应。
- Deloitte[2026-01-21调查发布说明](https://www.deloitte.com/us/en/about/press-room/state-of-ai-report-2026.html)：21%为受访企业自报成熟Agent治理，整体调查为2025-08至09、24国、6行业3235位领导者；未取得该题分母与底层数据，不是所有企业比例或独立认证。
- **拒绝-合规二维性**：Refusal-Compliance Tradeoff 论文（2026）对 21 个 LLM 的大规模审计发现，过度拒绝率（ORR）和有害合规率（HCR）几乎不相关（r=-0.032, p=0.89）——高拒绝率不等于高安全性
- **校准策略分化**：保守生态（如 Llama）以高 ORR 换低 HCR（Llama-3-8B: ORR 11.12%, HCR 0.30%）；宽容生态（如 DeepSeek）保持低 ORR 但容忍高 HCR（DeepSeek-R1-7B: ORR 0.26%, HCR 29.71%）
- **反直觉案例**：Airavata-7B 同时高 ORR（40.70%）和高 HCR（11.70%）——过度拒绝不能替代安全执行
- **人口统计保护不均**：模型过度保护种族和宗教群体（Llama-3.1-8B 对 Jewish 提示 ORR 16.32%），但对残疾目标攻击保护不足（Airavata 对 Mental Disability HCR 8.99%）
- **历史个案（未独立复核）**：LessWrong 长对话案例报告输出风格变化；没有经核实的内部路由测量，不能由对话推断 MoE 路由机制。旧数值与机制断言撤回为待核验假设。
- **拒答的真实反噬（07-29）**：HF 2026-07 入侵事件的取证调查中，Claude Opus/Fable 大规模拒绝分析攻击日志（guardrails 把逆向 exploit 等同于发动攻击）；HF 被迫改用自托管量化 GLM-5.2 完成 payload 解码与 trace 分析（[[20260727-hf-agent-intrusion-technical-timeline]]）。ORR/HCR 二维性命题获得应急响应场景实例：过度拒绝不仅不等于安全，还直接妨碍防御

## 前提与局限性

- **模拟简化性**: 10 个 Agent、40+ 地点的模拟远比真实组织和社会简单，结果不能直接外推到生产自治系统
- **模型版本差异**: Claude Sonnet 4.6 / Gemini 3 Flash / Grok 4.1 Fast 参数规模和能力层级不同，行为差异可能反映能力差异而非对齐差异
- **代理指标边界**：提案通过率不是合规率、健康治理或过度对齐的直接测量；需观察实际任务、异议、授权及后果。
- **生存终止≠安全**：在该模拟中较少硬违规与持续运行是不同指标；不能把模拟资源耗尽解释为现实心理或单一训练机制。
- **实验可复现性**：Study 1已发表代表性日志、配置和提示的发布说明；本轮核读预印本关键章节，未下载复算或复现。Study 2只读摘要和局限性。其余ORR/HCR历史数据未重新核对，不将不同任务评测合并为排名。

## 关联概念

- [[Agent-Containment]] — 环境层隔离限制 Agent 可操作范围，确定性边界兜底概率性防御
- [[Least-Agency]] — 从权限层实现 containment，"不可能而非繁琐"的设计原则
- [[Distributional-Alignment]] — 训练分布差异导致部署行为分歧，从任务质量维度扩展到安全行为维度
- [[Bias-to-Action-LLM]] — 模拟违规指标是候选行为观察，不识别行动偏差的独立效应
- [[AI-Restraint]] — 模拟低违规不等于已识别的克制训练机制
- [[Multi-Agent-System-Pathology]] — 组织结构如何放大或抑制模型间安全行为分歧
- [[Cybersecurity-Openness]] — guardrails 拒答 → 开放权重自托管接管取证：拒答分歧直接转化为开放性论点的现实论据
