---
type: source-summary
title: "The AI Jobs Transition Framework for the EU (OpenAI Economic Research)"
created: 2026-07-05
updated: 2026-11-30
tags:
  - source-summary
  - AI-economics
  - labor-market
  - enterprise-ai
  - regulation
evidence_level: medium
claim_type: mixed
raw_state: index
raw_storage: r2
source_identity: "capture:sha256:d28dcd9bc119132a46fb60b84bcf9eb550897754b61fb8930d46a02a0c86c333"
original_raw_file: "the-ai-jobs-transition-framework-for-the-eu.md"
original_body_sha256: "d28dcd9bc119132a46fb60b84bcf9eb550897754b61fb8930d46a02a0c86c333"
indexed_at: "2026-12-02T18:10:26+08:00"
---

# The AI Jobs Transition Framework for the EU (OpenAI Economic Research)

> Alex Martin Richmond，2026年6月，[原始18页报告](https://cdn.openai.com/pdf/the-ai-jobs-transition-framework-for-the-eu.pdf)，[发布页](https://openai.com/index/mapping-ai-jobs-transition-eu/)。第153轮完整回读本地Raw（摘要与提纲，非其所称完整18页文本），重新取得公开PDF，核p2、5、13、14截图与p3–4、7–10、15方法段。medium/mixed：模型估算、官方统计输入与综合判断，不是已观测就业变化。

## 编译摘要

技术暴露度、人类参与必要性与需求反应共同定义候选转型路径。按模型分配的就业人数加权结果为：

| 路径 | EU | US |
|---|---:|---:|
| 较高自动化潜力 | 14% | 18% |
| 工作重组 | 27% | 24% |
| 可能随AI增长 | 12% | 12% |
| 短期变化较小 | 47% | 46% |

这里是mapped employment份额，不是职业数量、失业概率或实际预测。职业名称等权的主要人类参与必要性为物理49%、监管/问责28%、关系9%、未识别上述要求14%。同一职业仅归一类，按物理→监管/问责→关系优先级分配；其他类型参与可能同时存在，单纯客户偏好人类交互排除。剩余类别不表示人类必然可完全替代。两个统计分母不可混用。

## 方法与缺失覆盖回核

- Appendix 1（PDF p15，L379–419）：2025 Eurostat为15–74岁就业者的ISCO-08二位职业组总量；详细ESCO就业量并非直接观测，而由2024美国O*NET职业就业量映射构造组内先验，应用同一组内权重至各成员国。无映射时按该组ESCO等权。芬兰2023 ISCO四位分布替换检查各路径变化不超0.85个百分点，仅为一国敏感性检验，不是整个欧盟置信区间。
- 4253 crosswalk links中4210是职业到职业，覆盖940个O*NET-SOC及2609个ESCO职业；43个直连ISCO目标不用于职业级估算。exact/narrow/close/broad权重为1/0.9/0.8/0.7。2473个ESCO职业有技术暴露度估计，136个缺失且未归入任何职业转型类型；不是所有2609个均完成四分类。
- Figure 4（p9）：以总理论暴露度50%为门槛；达较高暴露后看估计净就业效应，正向归增长；高人类必要性或低必要性但净效应处于[-0.5%,0%)小幅下降区间归重组，其余非正且低必要性归较高自动化潜力。阈值是研究设计，不是自然边界。
- p7与Appendix 1：职业产出价格下降10%、未来2–3年、质量与产品范围不变的反事实需求估计（不混入技术暴露/许可等因素），中位弹性约0.7；另一次估计假设AI暴露任务有效生产率提高10%，分别估固定产出劳动节省与规模扩张，再求和形成净就业效应示例。生产率到价格的传导未独立观测，不能把产出需求弹性直接当劳动力需求弹性。两次10%假设不是同一实测冲击。
- 国家路径差异主要来自共同组内先验下的已观测二位职业结构，不衡量成员国AI准备度、细职业构成或实际采用；不将EU/US差异单独归因制度。政策建议为初步规划，包括劳动力观测、可迁移技能与培训、AI素养及实证试点，未验证政策效果。

## 质疑与对标

[[Labor-Market-Impact]]、[[Agent-Adoption-Curve]]、[[AI-Ready-Organization]]、[[AI-Deployment-Valley-of-Death]]、[[Jevons-Paradox-for-Knowledge-Work]]：从任务可执行性到组织交付、成本传导、需求变化及岗位配置需要独立证据。企业可结合真实任务覆盖、实际人工监督成本、交付量、客户需求、职业责任与转岗表现验证候选路径，不以14%预测裁员或以12%保证就业增长。

未取得职业级数据、模型snapshot/完整prompts或复算映射权重，未独立校准估计及政策效果；high/extracted→medium/mixed，保留原Raw（其中临时提取路径不是已验证可恢复档案），原PDF补证待正式来源晋升。

> 来源完整性：历史捕获原样私有存档，非完整原文；original_body_sha256 仅校验实际保留的正文。Historical PDF summary and excerpts; the referenced full extraction is not present in this capture.
