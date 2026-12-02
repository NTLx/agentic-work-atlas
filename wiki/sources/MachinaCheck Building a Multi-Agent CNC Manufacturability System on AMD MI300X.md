---
type: source-summary
title: "MachinaCheck: Building a Multi-Agent CNC Manufacturability System on AMD MI300X"
created: 2026-05-24
updated: 2026-11-29
tags:
  - source-summary
  - manufacturing
  - multi-agent
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://huggingface.co/blog/lablab-ai-amd-developer-hackathon/machinacheck"
---

# MachinaCheck: Building a Multi-Agent CNC Manufacturability System on AMD MI300X

## 编译摘要

### 1. 浓缩

- Syed Muhammad Sarmad、Sabari Doss R，AMD Developer Hackathon，2026-05；[HF社区文章](https://huggingface.co/blog/lablab-ai-amd-developer-hackathon/machinacheck)标05-10，本地Raw标05-11。回读完整Raw及官方页面。目标为CNC可制造性初审，输入STEP、材料、公差与螺纹信息。
- 五组件顺序流水线：cadquery/OpenCASCADE几何解析、Qwen2.5-7B操作分类、Python库存查询、同模型可行性判断、同模型报告。不是双模型路由；确定性部分降低了将结构化事实交给LLM生成的必要性，不证明整个系统可靠。
- 作者报告GrabCAD测试，50特征内解析少于1秒、端到端25–40秒、模型调用平均少于3秒；所有测试零件评估正确但未公布样本数、分布、专家判据或错误记录。人工30–60分钟/图、每周10–20 RFQ为背景估计，非匹配实测。
- 作者示例按圆柱面半径取整及计数；不能由此确认所有圆柱面是孔、孔深或加工语义。示例有省略项，非可直接执行的完整实现，未证明几何提取100%正确。报告confidence HIGH非校准概率。
- 使用MI300X、ROCm、vLLM及Qwen2.5-7B；memory utilization 0.5是显存预算/分配配置，约96GB非GPU计算利用率或最低硬件要求。文章提及Developer Cloud quickstart及公开Space，不能直接视为客户物理隔离部署。作者称无几何外传，未提供网络审计；72B更强为未测预期。

### 2. 质疑

- 确定性不等于正确性；需验证单位、几何拓扑、刀具及工艺语义、设备能力、公差、库存时效和最终专家验收。未测复杂件、真实报价及生产事故率。
- 本地推理是数据治理候选路径，不保证无数据外传或合规；NDA是否允许外部处理取决于具体合同、权限和实际链路。不能把公开demo当私有部署的隐私证据。
- 原型作者自报，无可归因生产节省和TCO。未运行[仓库](https://github.com/SyedMuhammadSarmad/Manufacturing-Agent)或Space、审查完整实现、实测或核实际客户合同，证据low。

### 3. 对标

- [[MachinaCheck]]、[[Agent-Orchestration]]、[[Verifiable-Agent-Engineering]]：可计算部分与模型推理分离，各自核验，不以模型自述作终态。
- [[Hardware-Sovereignty]]：部署位置与真实数据权限独立核验。
- [[Dual-Tier-LLM-Architecture]]：相邻的任务分工思路，不是本文实现两种模型的证据。

### 关联概念

- [[MachinaCheck]]
- [[Hardware-Sovereignty]]
- [[Agent-Orchestration]]
- [[Dual-Tier-LLM-Architecture]]
- [[Verifiable-Agent-Engineering]]
- [[Specialized-Small-Models]]
