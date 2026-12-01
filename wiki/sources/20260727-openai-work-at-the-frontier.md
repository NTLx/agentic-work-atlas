---
type: source-summary
title: "Work at the Frontier: How AI is expanding what people do at work"
canonical_url: "https://openai.com/index/how-ai-is-expanding-what-people-do-at-work/"
raw_state: full
source_raw:
  - "[[20260727-openai-work-at-the-frontier]]"
created: 2026-07-28
updated: 2026-11-29
tags:
  - source-summary
  - ai-labor
  - economy
  - organization
evidence_level: medium
claim_type: mixed
---

# Work at the Frontier: How AI is expanding what people do at work

> Caroline Chin、Alex Martin Richmond，2026-07-27。[官方文章](https://openai.com/index/how-ai-is-expanding-what-people-do-at-work/)及[16页报告](https://cdn.openai.com/pdf/work-at-the-frontier-report.pdf)，第94轮核正文、方法及技术附录A1–A4，截图复核Fig.3–5。历史PDF索引及hash保留，未恢复原始字节。

## 编译摘要

### 1. 测量合同

- 逾80万条美国用户个人ChatGPT账号的工作相关消息；职业来自关联Business入驻自报信息，只保留映射单一职业组的用户，八职业组。不是Business对话、Enterprise或美国劳动力代表样本。
- 模型以目标消息和此前至多9条消息为上下文，先映射O*NET IWA，再选DWA（当前或语义最近5个IWA候选）。职业边界由就业权重SOC映射、O*NET任务链接/评分、DWA embedding构成；直接关联或与边界DWA cosine≥0.80为职业内。Generic覆盖多数职业，另有人工调整；共同分析集排除八组外的非通用任务。每消息取主要活动，不计全部子任务。
- Fig.2–3按可重叠职业边界判within/cross；Fig.4–5用单一最相近传统任务来源（多直接关联取最大边界权重）。因此Fig.4非对角、Fig.5引入比例与Fig.3 cross比例不可直接互换，也不表示实际从同事转交工作。

### 2. 主要结果

- Fig.1–3：Generic61.5%、Within21.8%、Cross16.8%（舍入），非通用中43.5%跨界。按各职业非通用消息分母：客户体验77%、设计75%、HR69%、法务56%、营销53%、销售和财务各40%、工程28%。
- Fig.5引入任务以各职业全部工作消息（含generic）为分母，按单一任务来源；外流为其余7组各自消息占比的等权均值，不是其它职业汇总消息比例。设计35.2/1.7%、工程18.5/7.4%、营销24.3/8.9%（引入/外流）。不能据此推算真实劳动转移净额或个人通才类型。
- Table2：财务计算与电脑故障排查分别在7/7其它职业的财务类/工程类DWA中排名前三，不是全部跨界任务前三；分别占非财务用户财务消息9.8%、非工程用户工程消息6.1%。非营销用户营销类消息中开发促销素材25%、创建营销素材9.3%，是不同DWA。
- Fig.6/A1：用户消息量中间50%中，2–5 seats工作区18.9%、101+ seats16.3%跨界，按消息加权、未调整；top quartile无单调趋势，bottom quartile最大工作区仅197消息。席位不是企业人数；专业分工、行业及用户构成可能混杂。

### 3. 质疑与对标

- [[Task-Crossover]]、[[Role-Merging]]：观察历史分类之外的请求，不是工作成功、采用、独立胜任、正式岗位职责或实际交接减少。已有岗位也可能早就含跨界任务；缺少无AI反事实。
- [[Cross-Disciplinary-Generalist]]：群组任务来源分布不是个人能力、薪酬或人才类型验证。[[Labor-Market-Impact]]：不能推就业/生产率；后续[[202609-openai-work-at-the-frontier-task-recurrence]]提供消息复用而非正式岗位变化。
- 分类阈值、人工调整、任务遗漏、抽样及消息量影响估计；未取原始数据、核全部标注或复算。维持medium/mixed，删除未经核验的首次测量、岗位变化必先发生及作者隐秘利益推论。

### 关联概念

- [[Task-Crossover]]
- [[Role-Merging]]
- [[Cross-Disciplinary-Generalist]]
- [[Labor-Market-Impact]]

## 原文恢复（2026-12-01）

历史 PDF（`20260727-openai-work-at-the-frontier.pdf`，Git `635cfec964cdbd97ba1908595dc2151ad2456bbf`）原字节 SHA-256 已核对一致：`3ffb4cc2bb97aaac8dc0f5bf715ee17f6f4b4629097b89558aa9d8ab199d4781`。从全部 16 个物理页的 PDF 文本层生成同 stem Markdown，保留原提取文本和页定位；当前 Raw 正文 SHA-256 为 `b68c6dd43d76c38ef240a5825b030553ff8c33bc49de9eed7c05e6ccd00d5252`。图像内文字、仅图形表达的数据、公式与表格的空间布局不保证由文本层完整复现，核对视觉证据时仍使用该历史 PDF。此前索引说明是当时状态；本次不改变既有编译判断。
