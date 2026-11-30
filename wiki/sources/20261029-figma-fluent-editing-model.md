---
type: source-summary
title: "How we’re training a Figma-fluent editing model"
canonical_url: "https://www.figma.com/blog/training-a-figma-fluent-editing-model/"
raw_state: index
original_raw_file: "20261029-figma-fluent-editing-model.md"
original_body_sha256: "953054915826d904d2b139f010470fc881c85cc1d24ebabfe622069b18a3fb83"
indexed_at: "2026-11-30T09:31:57Z"
created: 2026-11-30
updated: 2026-11-30
tags:
  - source-summary
  - model-selection
  - evaluation
  - design
evidence_level: medium
claim_type: mixed
source_locator:
  - "Teaching a model to edit in Figma"
  - "How we evaluate design edits"
  - "Where this model fits in the Figma agent"
  - "Where we go next"
---

# Figma：领域后训练与原生编辑环境协同

> Josh Clemm（Figma VP, Software Engineering），2026-10-29。[官方原文](https://www.figma.com/blog/training-a-figma-fluent-editing-model/)，2026-11-30 阅读正文及网页提供的评测图说明；未获得内部评测集、训练数据、实际产品运行日志，也未自行复跑。

**原文保留边界**：官方文章可回查；Registry 哈希对应临时来源登记正文，而非网页全文哈希。

## 编译摘要

### 1. 浓缩

- **以真实领域状态和操作语义构造后训练任务。** Figma 用原生文件格式表达初始设计、合成编辑要求与成功编辑；教师模型生成候选，确定性验证器与视觉模型评价后允许修正。早期 Llama 3.3 70B 使用超过 25 万样本，在当时的内部编辑任务上据称能与领先模型竞争。SFT 的模仿泛化与样本效率不足促使团队引入 RL、更多样环境和专家准则。
- **主观领域仍可以拆分质量维度。** 内部编辑评估分别检查结构、意图、视觉质量与设计系统约束，并由设计专家校准。原文图说明：尚未发布的 Qwen 3.8 27B 后训练编辑模型 v3 在内部任务上为 77.8%，Sol 6.1 为 76.9%；这是局部评测结果，不是全域能力排名。
- **模型路由与产品 Harness 共同决定效果。** 专用模型处理擅长的精细编辑，第三方模型承担图像、矢量或新设计探索；画布、组件系统和编辑工具不可省略。厂商报告 beta 至 GA 常见任务约快 20%，专家对比中新版胜出或持平占 62%，用户评分提高 33%，撤销减少 60%，自有模型处理工作份额超过翻倍且平均消息成本降低。以上为整个 Agent 的联合变化，不能归因为单独后训练。

### 2. 质疑

- 内部基准没有公开样本量、抽样分布、指标聚合规则、置信区间或完整成本；0.9 个百分点差距不证明统计显著。图示未发布模型与已上线模型不能混同；70B 早期结果也不能替代当前 27B 数据。
- 合成教师样本和视觉 judge 可能共享偏差，组件匹配、对齐和对比度可分别检查，但设计是否满足真实用户目标仍需独立专家或用户反馈。避免只优化可测外观或将撤销下降等同于正确率。
- 产品指标缺少分母和对照细节；路由比例变化不代表模型替代所有设计工作。训练、在线推理、路由错误、回退、专家评估及运营成本应分别估算；不从厂商报告推导全成本优势。
- 原文称尊重客户隐私及偏好，但未核训练数据授权及实际处理链，不能据此证明具体数据治理合规。

### 3. 对标

- **领域后训练 × 语义工具（综合）**：先确定高频局部编辑、原生状态表示和可应用变更的工具合同，再构造成功/失败样本、独立 holdout 与多维质量门。专业模型能降低重复任务复杂度，开放性探索仍可由通用模型承担；按实际成功率、延迟、成本和错误后果路由，而非按参数规模或品牌固定切分。关联 [[Enterprise-AI-Model-Sourcing]]、[[Specialized-Small-Models]]。
- **非完全可验证任务（综合）**：确定性结构检查可证明部分性质，语义或审美评价需用专家标注和真实反馈校准；两层评估都须检验对未见任务的泛化。将原生格式有效、编辑意图满足、不相关元素保留、可维护性、真实用户体验分别验收。关联 [[Evaluation-Integrity]]、[[Rubric-Based-Evaluation]]。
- **设计角色（综合）**：专业模型自动化重复细节操作不等于替代设计责任。设计师选择目标、质量投入和验收策略，模型也可能逐渐承担部分判断；不预设 taste 永远只能由人提供。关联 [[AI-Era-Designer-Role]]。

### 关联概念

- [[Enterprise-AI-Model-Sourcing]]
- [[Specialized-Small-Models]]
- [[Evaluation-Integrity]]
- [[Rubric-Based-Evaluation]]
- [[AI-Era-Designer-Role]]

编译方式：三步编译法；Skill: none；direct execution。medium 为厂商一手工程披露、内部评估及产品自报的证据强度。
