---
type: source-summary
title: "\"OncoAgent: A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support\""
created: 2026-05-24
updated: 2026-11-28
tags:
  - source-summary
evidence_level: low
raw_state: full
raw_storage: r2
canonical_url: "https://huggingface.co/blog/lablab-ai-amd-developer-hackathon/oncoagent-official-paper"
---

# OncoAgent: A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support

> HF社区技术预印本/AMD开发者黑客松，2026-05。现网页标May 9，本地Raw标May 10；保留日期差异。证据low：原型作者自报，未完成大规模临床验证，不是经过验证的诊疗工具。

## 编译摘要

作者描述8节点LangGraph，9B/27B两级路由、输入去标识、CRAG、Specialist/Critic、HITL及fallback，目标是辅助专业人员。结构化检索、固定规则、LLM entailment、拒答与人工审查是不同检查，不保证独立、无绕过或临床准确。原文同时说Critic所有检查为确定性代码和包含LLM entailment，必须区分固定控制流与概率性判定。thread_id作为会话关联标识，不等同患者身份认证、访问隔离或无数据混淆。原文末尾要求所有临床输出由执业专业人员审查，不以Tier1为独立诊疗。

知识库§4.1称从138个NCCN详情页识别77份医生指南PDF、覆盖70+指南；§8却写138 PDFs parsed。两种口径不一致，不擅自修正。摘要称NCCN/ESMO，而局限说明ESMO和非英文材料仍为未来工作，以已描述的主要NCCN英文范围为限。CRAG先召回、相关性筛选、重排及裁剪，可能拒答或重试；原文相关性grading成功0→100%是更换模型后的特定测试，RAG confidence 2.3+也非概率校准、临床正确率或零幻觉证据。

## 性能数字与核验边界

| 作者报告 | 解释 |
|---|---|
| 266,854条训练语料，96,941合成（约36%） | 其余为病例/医学QA，非266k独立真实患者；90/10划分及去重自报，非独立临床评测 |
| 6800 vs 120 cases/hr | 合成数据生成吞吐约56.7x，非训练加速或临床价值 |
| 约50min vs 5h估计 | 作者称Tier1训练时间约6x压缩；对照为估计而非匹配实测 |
| 1339 steps、11.3–16s/step | 若属同次运行，则约4.2–6h，与50min不一致；未提供日志区分口径 |
| MI300X 192GB，约64GB显存、峰值约70% GPU | 原型配置及自报资源测量，非全栈并发或最低硬件要求 |
| 8/8节点、6/6测试套件 | 非全部测试用例或临床正确率 |

原文§5.4保留Featherless.ai fallback；本地BF16与远程路径并存，非air-gapped。预印本称全部开源，同时结尾代码/权重/语料will be released；未确认发布及许可。Tier1仅checkpoint-1000的报告，Tier2完整训练、临床benchmark和专家验证未充分展示。不能把训练loss、语料数、组件测试或拒答机制当临床安全或ROI。

## 隐私与真实验收

[HHS去标识指导](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html)区分Expert Determination和Safe Harbor；仅删除姓名等示例字段不足以证明达到要求。[HHS云计算指导](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html)允许满足适用BAA、风险分析及安全义务的云服务；本地部署非HIPAA普遍硬要求，也不是合规保证。其他法域与合同需独立审查。原型去标识、checkpoint、日志/UI及实际外送路径未经过本轮验证；在禁止外传的环境中应阻断不获授权fallback，不能以可用性覆盖隐私约束。真实临床应用须经过适用监管、专业验证及责任流程，不凭本文进行临床决策。

## 回核与局限（2026-11-28）

本地Raw L1–383及[canonical技术文章](https://huggingface.co/blog/lablab-ai-amd-developer-hackathon/oncoagent-official-paper) §3–9、结尾与HHS公开指导回核。未训练、运行原型、获取实际日志/代码/权重/完整评估集、检查网络及权限、复算临床效用或验证合规。保留矛盾和原数字，不用它证明主权或安全普遍效果。多层控制应按任务选择最小充分机制、独立测试及真实结果验收。

## 关联概念

- [[Agent-Orchestration]]、[[Dual-Tier-LLM-Architecture]]、[[Corrective-RAG]]
- [[Reflexion]]、[[Zero-PHI-Policy]]、[[Sequence-Packing]]
- [[Hardware-Sovereignty]]、[[Evaluation-Set]]、[[Verifiable-Agent-Engineering]]
