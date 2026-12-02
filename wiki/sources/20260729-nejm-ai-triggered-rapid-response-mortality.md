---
type: source-summary
title: "Implementation of an AI-Triggered Rapid Response — Association with Mortality"
created: 2026-07-30
updated: 2026-11-29
tags:
  - source-summary
  - ai-deployment
  - healthcare-ai
  - organizational-change
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://ai.nejm.org/doi/10.1056/AIoa2500973"
---

# Implementation of an AI-Triggered Rapid Response — Association with Mortality

> Nahass等，NEJM AI，2026-07-29在线发表，3(9)，DOI 10.1056/AIoa2500973。原Raw主体为研究团队新闻稿及剪藏笔记，非论文全文。2026-11-29补核[PubMed论文摘要](https://pubmed.ncbi.nlm.nih.gov/42932707/)；出版社正文仍403，未核完整方法、表格及补充材料。

## 编译摘要

### 1. 浓缩

- 准实验分批实施前后队列：同一卫生系统11家急性医院，2022-10-01至2024-08-30内成人内外科住院且EDI≥60。共23132（前10803、后12329），平均71.9岁。阈值是研究入组条件，不是本轮临床建议或自动通知阈值。
- 后组5746次就诊（46.6%）产生RRT push通知，并非全部激活RRT。分母为后组就诊，不能将37.5%/46.6%直接解释为通知后激活概率，因为可能存在其他激活途径。
- RRT激活前25.3%、后37.5%，绝对差+12.2个百分点（95%CI 11.0至13.4），调整OR 1.74（1.61–1.88）。
- 未调整院内死亡率23.1%→18.6%，差−4.5个百分点（95%CI −5.6至−3.5）；按年龄、合并症、医院类型、EDI及医院聚类调整OR 0.82（95%CI 0.74–0.91）。18%是调整后死亡优势下降，非调整死亡风险下降18%，不据此前后差计算因果NNT或挽救人数。
- 升级照护（摘要用语escalations of care）1.0%→1.1%，差+0.1个百分点（95%CI −0.18至0.37），调整OR 1.34（0.97–1.85）。新闻稿描述ICU转入无显著增加；摘要未给完整终点定义。非等效性或下游容量、工作量及安全无损的证明。
- 新闻稿记载多年试点、EHR集成、培训、自动通知和持续监测，随后扩至其余10院；EDI每15分钟重算为该部署描述。作者将效果归因于组织协作与算法结合，未分别测组件因果作用。

### 2. 质疑

- 观察性分批前后设计比单纯案例更有证据价值，仍可能有时间趋势、病例构成、并行质量改进和残余混杂。摘要不能确认全部模型假设、缺失处理、敏感性分析、完整随访、重复住院及站点效应；未访问正文、患者级数据或复算。
- 不显著不等于没有增加，更不能推断ICU资源未承压；告警数量、实际接收、人工负担、干预延迟、资源及不良后果应另行核验。未分解模型质量、培训、通知及响应的边际贡献，也没有其他卫生系统复现或实施成本。
- 该案例是特定临床预测与响应流程，不是LLM自主临床决策的验证。保留medium/mixed，原Raw和用户剪藏判断不变。

### 3. 对标

- [[Alert-Closed-Loop]]：从风险信号至实际接收、评估、处置与结局的责任链，分开每环节分母与延迟。
- [[Escalation-Based-Human-Oversight]]、[[Organization-as-Agent-Harness]]：明确有权且有能力响应的责任人，保留专业判断与行动资源。
- [[Integration-Wall]]、[[AI-Deployment-Valley-of-Death]]、[[Input-Output-Outcome]]：模型表现、部署、使用量及最终结局不同；跨域仅作设计类比，不把临床效应量迁移到软件运维。

### 关联概念

- [[Alert-Closed-Loop]]
- [[Escalation-Based-Human-Oversight]]
- [[Organization-as-Agent-Harness]]
- [[AI-Deployment-Valley-of-Death]]
- [[Integration-Wall]]
- [[Input-Output-Outcome]]
- [[Successful-AI-Deployment-vs-GenAI-Divide]]
