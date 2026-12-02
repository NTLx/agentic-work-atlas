---
type: source-summary
title: "The Last Technical Interview"
created: 2026-05-31
updated: 2026-11-29
evidence_level: low
claim_type: mixed
tags:
  - source-summary
  - hiring
  - software-engineering
  - work-evolution
raw_state: full
raw_storage: r2
canonical_url: "https://steve-yegge.medium.com/the-last-technical-interview-bc13ddcf4564"
---

# The Last Technical Interview

本地 Raw 是压缩摘录而非逐字全文；2026-11-29 对照作者站重刊 https://yegge.ai/essays/the-last-technical-interview/（原 Medium 链接相同；作者站日期5月28日、原记录5月29日，保留原记录）。以下为经验评论与设计提案，未取得内部数据。

## 编译摘要

### 1. 浓缩

- **核心结论1**: 作者批评短时技术面试的岗位预测能力，并预测其逐渐被替代
  - 关键证据: Google 当地约15人的委员会重评成员历史材料时据称拒绝约2/3；选中已录用者，非总体误拒率。Amazon/Microsoft 额外评估角色是作者对治理机制的解释，不能据此推断实际无效
- **核心结论2**: Campfire Hiring（篝火式招聘）——以付费短期工作改善评估，并提议让候选人带走可信工作记录
  - 关键证据: 作者转述旧金山尝试；Geoworks 1992年一批co-op录用3/8，Amazon 1999年吸收近30名工程师，表现评价来自回忆。半年共事不等于数日试用的效度证据
- **核心结论3**: AI 生成材料及未披露的辅助可能改变评估信号；应区分岗位允许的辅助与欺骗
  - 关键证据: 简历信噪比本已很差，AI 写作进一步恶化；"离线评估被 AI 作弊毒害"

### 2. 质疑

- **关于"Campfire Hiring 可扩展"的质疑**: Geoworks 的成功来自特定历史时期（1990 年代），当时 co-op 模式在少数公司中运行，竞争环境不同。在大规模科技公司每年招聘数千人的场景下，几天到几周的试用期成本和组织复杂度可能不可承受
- **关于"高级工程师愿意接受试用期"的质疑**: Yegge 承认"高级工程师历史上拒绝临时性角色"。虽然他说市场变化可能改变均衡，但对于顶级工程师，传统面试（快速、确定性高）可能仍然是更优选择
- **关于净价值与可携带记录**：作者明确称方案仍是草图。可用产出要扣除报酬、指导、返工、安全和接入成本；签发可信度、隐私、保密、劳动法及拒绝后的候选人权益需另验。作者的美国劳动法概括不作合规结论。
- **关于"AI 摧毁面试"的质疑**: AI 作弊确实增加了信号噪音，但这可能推动更好的面试设计（如实时代码审查、系统讨论）而非完全放弃面试

### 3. 对标

- **跨域关联1**: 类似医学的住院医师制度（Residency）——通过实际工作而非考试来评估医生能力。Campfire Hiring 可以视为软件工程的"residency 化"
- **跨域关联2**: 类似零工经济平台（Uber/Airbnb）的双向评分系统——Yegge 提出的"让工作者带着评估离开"类似平台评分的可移植性

### 关联概念

- [[Campfire-Hiring]]
- [[Steve-Yegge]]
- [[Signal-Problem-in-Hiring]]
- [[Agentic-Engineering]]
