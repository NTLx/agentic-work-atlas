---
type: source-summary
title: "Is the 3x AI Productivity Gain just a Computer that Never Sleeps?"
canonical_url: "https://tomtunguz.com/openai-research-acceleration-agentic-productivity"
raw_state: index
original_raw_file: "20260908-openai-research-acceleration-agentic-productivity.md"
original_body_sha256: "b15895fc10c8d520aad17737005559bec9f9f6e66deb8eaf8f587e42ba9cd7ff"
indexed_at: "2026-09-09T18:25:08+08:00"
created: "2026-09-09"
updated: 2026-11-28
tags:
  - source-summary
  - agentic-engineering
  - developer-productivity
evidence_level: medium
claim_type: mixed
---

# Is the 3x AI Productivity Gain just a Computer that Never Sleeps?

> Tomasz Tunguz，2026-09-08。二手经济解释，非独立实验。保留原索引及哈希。

## 编译摘要

### 原始观测与作者推算

[OpenAI 2026-09-06报告](https://openai.com/index/research-acceleration-view-inside-openai/) §1–3：

- 2026年8月中旬研究组织每8小时人类工作日对应3.1 agent-workdays，为总运行时长与人类工时的比值，非实际研发产出。Tunguz脚注明确将3.1修辞性写成3.14；并发图包含每日峰值及子Agent，不证明典型研究者全天稳定四并发。
- 中位研究者日均推理消耗按API价格折算超过600美元、P90超过7000美元；不是内部真实支出、全部员工席位成本或边际利润。Tunguz将7000美元日值按全年约365天年化约255.5万美元（概括250万），未控制工作日、峰值、价格变化及使用量；属于情景推算。
- 过去6个月成功的4–8小时任务中超过一半含至少一次干预。成功率分类以预计人类耗时代理难度，并仅使用可找到ground truth的任务；图排除不确定结果和少于50会话或50独立用户的点。干预可能是补充需求、权限确认或纠错，频次不直接测量人工工时、返工、损失或失败。
- 官方同时观察实验数增长、计算资源增加与Codex采用相关；不能隔离因果或证明研发速度同步增长。

[Tunguz原文及脚注4](https://tomtunguz.com/openai-research-acceleration-agentic-productivity)假设8小时人类班次之外还有两个机器班次，额外运行的产出率约50%，由此估算2倍有效交付。**方法缺陷**：成功任务中的干预比例不是所有任务失败比例，也不是50% yield或scrap rate；人类产出与机器工作时间未按同一任务价值单位匹配。即使运行时间三倍，无法由这些条件识别净交付倍数。数字工厂与OPEX是经济类比，非财务核算；作者关于同事动机、夜间清理和竞争压力的叙事未得到这些统计证明。

## 回核与本库综合（2026-11-28）

完整回读Tunguz正文及脚注、OpenAI正文§1–3及通用方法附录。OpenAI的researcher包括研究基础设施、项目管理与支持人员，覆盖大部分而非所有Agent使用，测量仍初步。具体图表弹窗的详细方法、逐任务日志、内部成本及固定队列未取得，未独立复算。API价格等效数值不与实际开支混用。作者引述Stack Overflow的信任/调试数据本轮未重核，不用于解释全行业因果。

分开记录投入（Agent运行、人类工时及成本）、实际完成、质量/安全、返工、交付与研究业务结果。并行及后台执行的净收益依任务可并行性、权限、可恢复性、实际验证与维护成本；不能以高使用量或无人干预作为最终绩效。既不宣称3倍生产力，也不以干预比例否定Agent收益。未改变实际计费、工作流或安全控制。

## 关联概念

- [[Developer-Acceleration]]、[[AI-Labor-Bottleneck-Shift]]
- [[Agentic-Engineering]]、[[Agent-Verification]]
- [[Input-Output-Outcome]]、[[Always-On-Economy]]
