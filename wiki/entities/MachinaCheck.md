---
type: entity
title: MachinaCheck
aliases:
  - MachinaCheck
definition: "AMD开发者黑客松的CNC可制造性审查原型，以STEP解析、确定性库存查询与单一LLM串联生成报告，实际生产准确性及隐私仍待验证。"
created: 2026-05-11
updated: 2026-11-29
evidence_level: low
claim_type: mixed
tags:
  - Multi-Agent
  - manufacturing
  - Privacy
  - AMD
related_entities:
  - "[[Hardware-Sovereignty]]"
  - "[[Agent-Orchestration]]"
  - "[[Agentic-Engineering]]"
  - "[[Dual-Tier-LLM-Architecture]]"
source_raw:
  - "[[MachinaCheck Building a Multi-Agent CNC Manufacturability System on AMD MI300X]]"
---

# MachinaCheck

> [!definition] 定义
> AMD开发者黑客松的CNC可制造性审查原型，以STEP解析、确定性库存查询与单一LLM串联生成报告，不是已验证的生产报价或制造安全系统。

## 关键数据点

- [[MachinaCheck Building a Multi-Agent CNC Manufacturability System on AMD MI300X]]：本地全文及[HF社区原文](https://huggingface.co/blog/lablab-ai-amd-developer-hackathon/machinacheck)（网页2026-05-10，本地05-11）回核。五组件：cadquery/OpenCASCADE STEP解析 → Qwen2.5-7B操作分类 → Python库存匹配 → 同模型可行性判断 → 同模型报告。单一模型与代码组成流水线，不是双模型路由或自由协商多Agent。
- 作者以人工30–60分钟/图、10–20 RFQ/周为情境估算；GrabCAD测试报告50特征内解析少于1秒、端到端25–40秒、模型调用平均少于3秒、全部测试零件判断正确。未给样本数、盲测、日志、错误类型或实际人工对照，不能计算准确率置信区间或真实节省。
- 代码示例仅按圆柱面半径取整并计数；圆柱面不是完整孔特征，未展示深度、凹凸、拓扑、单位、螺纹、公差及全部几何提取。确定性计算不保证算法或输入正确，撤回100%准确。示例结构化报告中的HIGH confidence不是校准概率。
- 作者使用MI300X 192GB、vLLM memory utilization 0.5，约96GB预算/分配口径非实测GPU忙碌率或模型最低显存；AMD Developer Cloud quickstart与本地部署主张并存。零几何外传是作者自报，无网络审计；公开Space与企业私有部署不是同一环境。72B将更好为作者预测，未比较。

## 前提与局限性

- 应以实际图纸/STEP、工艺语义、材料、公差、设备能力、工具库存及专家判据建立代表性测试；区分几何提取、语义分类、库存一致性与最终制造可行性。报告不得替代专业验收。
- 结构化数据库可直接承担确定查询，LLM可用于解析意图或解释但不能凭空补事实。规则/几何库也需验证，必要时保留拒判和人工复核。
- 按合同及实际数据路径核权限、网络、日志、存储、第三方处理与版本；不能由本地GPU或NDA泛称所有API必然违规。实际ROI含硬件、人工、失败、返工及维护。
- 未运行Space或仓库、检查完整实现、实测硬件或取得客户合同；仅作者demo，降low，不宣称生产就绪。

## 关联概念

- [[Hardware-Sovereignty]] — 部署与数据边界。
- [[Agent-Orchestration]]、[[Agentic-Engineering]] — 选择性模型调用。
- [[Dual-Tier-LLM-Architecture]] — 相邻但不同模式。
- [[Verifiable-Agent-Engineering]] — 可执行证据及专业验收。

## 来源

- [[MachinaCheck Building a Multi-Agent CNC Manufacturability System on AMD MI300X]]
