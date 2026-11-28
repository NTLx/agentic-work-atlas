---
type: source-summary
title: "Building Reliable Data Analytics Agents: Lessons from the KDD Cup"
canonical_url: "https://developer.nvidia.com/blog/building-reliable-data-analytics-agents-lessons-from-the-kdd-cup/"
raw_state: index
original_raw_file: "20261008-nvidia-kdd-data-agent-harness.md"
original_body_sha256: "c2465c035059338bf29fe5dedcd87f79af0378d1534349b5321208db90190385"
indexed_at: "2026-11-06T00:57:55.293Z"
created: 2026-11-06
updated: 2026-11-28
tags:
  - source-summary
  - data-analytics
evidence_level: medium
claim_type: mixed
source_locator:
  - "Original article section: Two principles behind the system"
  - "Original article section: 1. Convert structured sources into one query surface"
  - "Original article section: 2. Seed the agent with schema context up front"
  - "Original article section: 3. Build a small, opinionated tool harness"
  - "Original article section: 4. Treat prose as a first-class input, but keep it separate from structured data"
  - "Original article section: 5. Preprocess video when it is part of the task"
  - "Original article section: 6. Log traces so another agent or a human can inspect failures"
  - "Original article section: 7. Evaluate multiple attempts, but watch the cost"
  - "Original article section: 8. Use improvement loops carefully"
  - "Original article section: 9. Keep humans in the right part of the loop"
---

# Building Reliable Data Analytics Agents: Lessons from the KDD Cup

> NVIDIA KGMON团队，2026-10-08。竞赛方法复盘。Raw为index，原记录哈希不等于网页全文校验值。

## 编译摘要

固定小LLM、异构任务包、无互联网、长运行预算及value-level评分是竞赛约束。作者将CSV/JSON归并到SQLite，为结构化来源统一SQL接口，schema scout只读预检表、列、join、同名字段、单位、null及grain，减少猜测与转发。自定义schema()/sql(query)、持久Python state、畸形工具调用修复及write_answer(df)原子文件输出缩小动作面。单查询面不自动验证真实关系、数据质量、授权、资源消耗或所有写入；原子输出不是端到端事务。

文档采用受限preview/search与独立temperature=0、关闭reasoning的prose_helper抽取事实或表；视频每任务至多一段，提取音轨、关键帧及时间对齐。提取后仍须回查来源、完整性及语义，温度为0不是确定正确或独立判断；按实际任务选择预处理或按需读取。

记录工具、提示、SQL及中间结果，Inspector识别轨迹首次偏离。重复尝试按答案值而非列名分组，争议题可增加运行；适配该评分，不等于一致答案为真，存在共同错误且增加费用与延迟。人定义任务和判据，审轨迹、拒绝脆弱修补；作者指出训练题硬编码、指令冲突、脆弱postprocessing和跨split退化。留出集及批准晋升是建议，不证明其完整实现或没有污染。

## 证据回核（2026-11-28）

[官方文章](https://developer.nvidia.com/blog/building-reliable-data-analytics-agents-lessons-from-the-kdd-cup/)正文§1–9及Top lessons；作者称KGMON第二。[竞赛最终榜](https://dataagent.top/leaderboard)第二队名为NV Data Explorer，ID1326，A score .5782、B .6167、final .6109；未找到KGMON与该队名明确映射，不把分数归给作者团队。排行榜综合分不等于实际生产准确率。作者未提供固定单因素消融、成本及误报/漏报的完整数字，不能确认每个组件对名次的因果贡献。未复跑竞赛，未获得后续design-space论文HTML（404），不据其内容补结论。

**本库综合**：先明确真实任务与数据契约，使用最小受控接口、可查证据与独立判据，按失败价值决定是否增加解析器、重复尝试或检查。日志需实际授权与保留控制，约束执行和安全需实测。SQLite是竞赛临时统一界面，非生产数据库选型依据；对held-out评测防泄漏，不允许待验变更自行修改oracle。

## 关联概念

- [[Agentic-Analytics]]、[[Agent-Harness]]、[[Agent-Verification]]
- [[Validation-Pipeline]]、[[Agent-Infra]]
