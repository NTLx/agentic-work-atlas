---
type: source-summary
title: "Does Code Cleanliness Affect Coding Agents? A Controlled Minimal-Pair Study"
canonical_url: "https://arxiv.org/abs/2605.20049"
raw_state: full
source_raw:
  - "[[202605-code-cleanliness-coding-agents-minimal-pair]]"
created: 2026-07-08
updated: 2026-11-28
tags:
  - source-summary
  - agentic-engineering
  - code-quality
  - evaluation-methodology
  - token-efficiency
evidence_level: medium
claim_type: mixed
---

# Does Code Cleanliness Affect Coding Agents? A Controlled Minimal-Pair Study

> Raw生命周期：本地PDF已降级为索引。本轮回核[arXiv:2605.20049v1 HTML](https://arxiv.org/html/2605.20049v1)，2026-05-19，§2–4及§6；保留原PDF身份、哈希及索引元数据，未恢复原PDF或复算轨迹。

## 编译摘要

### 1. 浓缩

- Priyansh Trivedi、Olivier Schmitt（SonarSource）构造6仓库对（3私有Slopify、3公开Vibeclean，Java/Python），33作者策划任务（6校准、14跨模块、13热点），每任务两侧各10次，共660次Sonnet 4.6 + Claude Code试验。Haiku 4.5另测但通过率过低不纳入结果。
- §3、Table 2：pass rate为单任务隐藏测试通过比例，0.913 vs 0.921（作者报告−0.9pp，四舍五入）；不是完整任务成功率。过滤各任务/侧偏离中位数50%以上的运行，作者报告剔除9.7%，再按逐任务均值之和计算相对差异。未见等效性检验或区间，不能证明正确率无影响。
- 聚合input −7.1%、output −8.5%、reasoning chars −11.1%、conversation messages −7.0%、已读且编辑文件的再次读取次数−33.8%、不同文件读取数+3.2%。回访六对方向一致−7.4%至−68.5%，其他指标不全同向。回访反映不确定性是作者解释，非机制测量。
- Table 3：跨模块input −10.7%、回访−50.8%；热点input +1.8%、不同文件读取+11.2%；校准input +3.8%、回访−75%由单任务3次重读驱动。§4.3非校准27任务，16个较整洁侧input少、11个更多，中位−4.5%，范围−47%至+44%；同任务同侧10次最高/最低通常约2.5倍。
- Table 4：四对注释归一化、执行代码不变、每格5次。sonar-caas-poc +1.2%→−18.0%（控制实际读取文件LOC后+2.9%→−13.0%）；genie +5.2%→+3.0%未翻转。表4原始列与表2部分口径数值不同，不混用。作者明确不据此声称更大的总效应。

### 2. 质疑

- 匹配的是任务合同、依赖及测试约束下的行为，非完整行为等价；结构、命名、重复与注释是组合处理。作者同时策划仓库、任务与测试；三私有仓库限制独立复验。§5引用更早的minimal-pair研究，非该厂商首次发明配对方法。
- 固定模型与harness、短程任务、高隐藏测试比例；未检查全部既有回归或生成产物的整洁度，未验证长期累积。过滤可能改变尾部成本；未取得原始运行数据，不声称统计显著或等效。
- Input计入缓存/非缓存、重复历史及subagent用量，不能直接等同代码阅读量或美元账单。减少回访也不必然提升正确性或理解。作者本人将长期维护ROI列为待研究问题。

### 3. 对标

- [[Minimal-Pair-Evaluation]]：匹配任务与条件，保留重复分布、过滤规则及可执行oracle。
- [[Code-Cleanliness-Agent-Footprint]]：代码质量是可能影响操作足迹的因素，不以静态指标替代真实交付。按成功任务、实际价格、缓存及维护成本评估收益。
- [[Agentic-Workflow-Token-Efficiency]]、[[Agent-Harness]]：不横比不同实验的百分比形成固定杠杆排名，不与TDD或解释能力的效果混为一谈。
- [[Goodharts-Law]]：诊断性的回访计数若变成硬目标，可能误伤必要验证。

### 关联概念

- [[Code-Cleanliness-Agent-Footprint]]
- [[Minimal-Pair-Evaluation]]
- [[Agentic-Workflow-Token-Efficiency]]
- [[Agent-Harness]]
- [[Goodharts-Law]]

## 原文恢复（2026-12-01）

历史 PDF（`202605-code-cleanliness-coding-agents-minimal-pair.pdf`，Git `7a41580fd3bb7e835ec219d2062ef7e3442f80ec`）原字节 SHA-256 已核对一致：`ff5d78e7ccbf58ca32a4b06e3a8792e40d2872a373c334b84dadc288a6b0b24a`。从全部 14 个物理页的 PDF 文本层生成同 stem Markdown，保留原提取文本和页定位；当前 Raw 正文 SHA-256 为 `b0019ed6cbe30fbb7e04a93ee9900ff25042aaa3fe5f3474f98b28914931a679`。图像内文字、仅图形表达的数据、公式与表格的空间布局不保证由文本层完整复现，核对视觉证据时仍使用该历史 PDF。此前索引说明是当时状态；本次不改变既有编译判断。
