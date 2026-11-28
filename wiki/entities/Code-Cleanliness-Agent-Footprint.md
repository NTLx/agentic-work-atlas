---
type: entity
title: Code Cleanliness Agent Footprint
aliases:
  - Code Cleanliness Agent Footprint
  - 代码整洁度对 Agent 足迹效应
  - Code Cleanliness Effect
definition: "在特定代码对与编码Agent实验中，较整洁版本与较小聚合操作足迹相关；隐藏测试比例差距小，尚不能证明能力等价或通用成本节省。"
created: 2026-07-08
updated: 2026-11-28
tags:
  - Agentic-Engineering
  - code-quality
  - token-efficiency
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Agentic-Workflow-Token-Efficiency]]"
  - "[[Agent-Harness]]"
  - "[[Minimal-Pair-Evaluation]]"
  - "[[Agentic-Engineering]]"
  - "[[Agent-Ergonomics]]"
  - "[[Context-Engineering]]"
source_raw:
  - "[[202605-code-cleanliness-coding-agents-minimal-pair.pdf]]"
---

# Code-Cleanliness-Agent-Footprint（代码整洁度的 Agent 足迹效应）

> [!definition] 定义
> 在特定匹配代码对实验中，较整洁版本与较小聚合操作足迹相关。隐藏测试平均通过比例差距较小；不等于代码质量对正确率无影响或每次调用都节省成本。

## 关键数据点

- Trivedi、Schmitt（SonarSource）[arXiv:2605.20049v1](https://arxiv.org/html/2605.20049v1)，2026-05-19，§2–4、§6。6个仓库对（3私有/3公开，Java/Python），33个作者策划任务，每任务两侧各10次，共660次Sonnet 4.6 + Claude Code试验。Haiku 4.5另测但通过率太低，未纳入报告结果。
- §3：pass rate是单任务最终状态通过的隐藏测试比例，不是整任务成功率。每个任务/版本组合按中位数±50%过滤异常运行，作者报告剔除9.7%；Table 2–3为过滤后的聚合，比例变化按两侧逐任务均值之和计算（micro-average）。未见正式等效性检验或置信区间，不能把差距小解释为已证明无影响。

| Table 2 聚合指标 | 较整洁相对较不整洁 |
|---|---:|
| 隐藏测试平均通过比例 | 0.913 vs 0.921，作者报告−0.9pp（四舍五入） |
| Input tokens | −7.1% |
| Output tokens | −8.5% |
| Reasoning characters | −11.1% |
| Conversation messages | −7.0% |
| 已读且编辑文件的再次读取次数 | −33.8% |
| 不同文件读取数 | +3.2% |

- 回访次数六仓库方向一致（−7.4%至−68.5%），input token并非六仓库都下降。回访可能反映对修改的不确定性，也可能是必要验证；统计未测心理或理解机制。
- Table 3：14个跨模块任务input −10.7%、回访−50.8%；13个热点任务input +1.8%、不同文件读取+11.2%；6个校准任务input +3.8%，回访−75%来自单任务3次重读，基数小。§4.3：27个非校准任务16个input更少、11个更多；中位−4.5%，范围−47%至+44%；同任务同侧10次最高/最低通常约2.5倍。
- §4.5 Table 4四对注释归一化，执行代码不变，归一化侧每格5次；sonar-caas-poc +1.2%→−18.0%，控制实际读取文件LOC后+2.9%→−13.0%。genie +5.2%→+3.0%仍为正，非翻转；作者不主张由此推导更强总效应。

## 前提与局限性

- 对照处理为结构、命名、重复、注释等一组变化，并非单一整洁度指标的因果分解。仓库与任务由厂商策划，未独立复现，未检查全部既有回归测试或生成代码整洁度。
- Input含缓存及非缓存、重传历史及可能的subagent用量；token不是美元。实际成本需按计费、缓存、成功率、延迟及重试计算，不直接按7–8%年化。没有长期累积、维护ROI或跨模型结论。
- 不以减少回访、静态告警或代码行数为优化目标而跳过真实验收；仅在明确任务合同及可比基线下衡量每次成功交付的总成本。
- 本轮核原论文HTML关键章节及表格，未恢复历史PDF/复算轨迹。证据medium，结论限定实验范围。

## 关联概念

- [[Minimal-Pair-Evaluation]] — 配对实验及混淆控制。
- [[Agentic-Workflow-Token-Efficiency]]、[[Context-Engineering]]、[[Agent-Harness]]、[[Agent-Ergonomics]] — 待实测的成本杠杆。
- [[Agentic-Engineering]]、[[Goodharts-Law]] — 质量门禁与指标风险。
