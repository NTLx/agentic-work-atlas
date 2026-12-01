---
type: source-summary
title: "How to Evaluate AI Agent Cybersecurity Capabilities"
canonical_url: "https://www.wiz.io/blog/cyber-model-arena-ai-benchmark"
raw_state: index
original_raw_file: "20261110-wiz-cyber-model-arena-benchmark.md"
original_body_sha256: "64d64a327573baadfe9493d9d71662b0844b49666ba0c1e05aff22ba0c1a7bc7"
indexed_at: "2026-12-01T08:03:12Z"
created: 2026-12-01
updated: 2026-12-01
tags:
  - source-summary
  - agent-evaluation
  - verification
  - agent-security
evidence_level: medium
claim_type: mixed
source_locator:
  - "Design your benchmark"
  - "Make the tasks match the job"
  - "Grade an effect, not with LLMs"
  - "Anti-cheating via isolation"
  - "What we found"
  - "Limitations"
  - "Appendix: Results for All 59 Agents"
---

# How to Evaluate AI Agent Cybersecurity Capabilities

Wiz，Jay Tenenbaum，2026-11-10。阅读官方文章与附录可见结果（v3.9 时点），未下载完整方法论、任务集、执行轨迹或独立复跑。公开阅读不等于公开转载授权；未确认全文再发布许可，保留索引。

## 理解与提炼

研究目标是受限环境下实际任务效果而非安全知识问答。v3.9 报告 26 个模型、4 种通用 Harness、59 种 Agent 组合，327 项任务，每项三次尝试，单次 1,000 秒。四个类别按同等权重聚合但样本不等量：代码 221、API 54、Web 29、云 23；59 组合类别平均 pass@1 分别为 38.2%、78.0%、64.6%、56.5%（Make the tasks match the job）。评分基于环境实际状态或确定性结构检查，隔离评测系统与外部答案来源。22 个模型在 Claude Code 与 ADK React 间 pass@1 平均绝对差 5.1 个百分点（Pair the harness with the model）。重复尝试改变部分相对次序，论文同时关注单位成功的资源代价。此处只讨论防御性评测设计，不移植具体攻击任务或执行方法。

## 质疑与边界

- **被测对象**：同一模型改变 Harness、工具权限、系统提示、超时和重试制度就是改变被测系统。作者的 5.1pp 是配对差异的绝对值平均，不证明某 Harness 普遍领先，更不能把系统差异归因于模型本身。通用脚手架与专业环境的适用域不同。
- **分布与统计**：类别宏平均用于平衡不等量样本，不能直接解释为现实企业总体风险率。若按实际发生频率、业务损失或修复优先级加权，结果可能不同。小类别不确定性大，跨任务相关及同题重复尝试不能当成独立样本；报告尚无完整置信区间。配对 bootstrap、分层抽样或重复试验可作为实际验证手段，不是文章已经执行的分析。
- **评分边界**：确定性判分提高可重放性，但依赖参考结果及判定语义。文章承认代码项精确字符串匹配可漏掉语义正确答案；不能把 grader 确定性等同真值完备性。对开放任务可用独立专家复核错误拒绝与争议案例，且不能以模型共识替代效果。
- **隔离边界**：运行时不可查外部答案不排除训练集记忆，也不意味着每个隔离机制已经独立审计。应区分授权范围、参考答案泄露、评测环境逃逸、模型对评测的识别以及正常生产工具权限。
- **成本与重试**：pass@1、累计 pass@k、每成功任务的总支出、墙钟时间和独立安全约束不可混为一个指标。给定预算下重复尝试可改进覆盖，也可增加成本与风险；必须核对失败尝试是否计费、并行/串行策略及统计分母。文章附录的耗时 per solve 与单次时间上限不是同一口径，未获得更完整计算方法，不用其价格作当前采购推荐。

## 关联与综合

**综合判断：Agent benchmark 的最小可比较单位是一个有边界的可执行系统。** 把 model、harness、tools、权限、任务初始状态、预算、停止条件、评分器版本与评测日期固定并记录。选择两种设计之一：固定 Harness 比模型，或按真实生产配对比较系统；两个实验回答不同问题。

对本库 [[Evaluation-Integrity]]，新增重点是将任务采样和聚合权重与目标决策匹配。对 [[Agent-Harness]]，同一模型不能从一个运行时的结果直接外推另一个。与 [[Verifiable-Agent-Engineering]] 中的实际状态验收结合：优先独立可执行 verifier，另测其 false accept/false reject；主观任务采用校准的独立评价而非强制套用精确字符串。已有安全评测边界来源 [[20260804-openai-third-party-cyber-evaluation-boundaries]] 提醒权限和可达面是独立维度。

在防御性企业 Agent 验收中，可以从少量合法可重放的沙箱任务开始，测实际预期状态、禁止副作用、资源上限、重复执行一致性及异常终止；逐步扩大任务分布。成功率和资源代价用于 Pareto 选型，但合规、隐私、授权、最坏损失属于不可由平均成绩交换掉的门槛。本轮未测当前系统，也不据此调整任何生产模型路由。

关联：[[Evaluation-Integrity]]、[[Agent-Harness]]、[[Agent-Security]]、[[Verifiable-Agent-Engineering]]。

编译方式：新版 Schema 深度编译，direct execution；未调用宿主 Agent 或专用 Skill。原文保留例外：公开 Git 再发布权限未确认，Registry 哈希对应临时来源登记记录，不是网页正文哈希，未保存完整原文。
