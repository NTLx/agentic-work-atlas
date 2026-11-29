---
type: source-summary
title: "Turning Database Grading into RL Rewards: Post-Training Agents with ThinkingBox"
source_raw:
  - "[[20261022-hf-thinkingbox-db-grading-rl]]"
canonical_url: "https://huggingface.co/blog/microsoft/thinkingbox-training"
canonical_key: "thinkingbox-db-grading-rl"
promotion_id: "kp-20261026-thinkingbox"
work_id: "wiki_compile:thinkingbox-db-grading-rl:20261026:recovery-v1"
correlation_id: "knowledge-promotion:week-of-2026-10-26"
raw_state: full
created: 2026-10-28
updated: 2026-11-30
tags:
  - source-summary
  - agent-evaluation
  - verification
  - reinforcement-learning
evidence_level: medium
claim_type: mixed
source_locator:
  - "Opening and benchmark summary: final database state as executable grader and training reward"
  - "Table 1: Qwen3.8-27B before/after 50 GRPO steps"
  - "Training loop / reward sections: offline policy-relative difficulty and executable outcome rewards"
---

# Turning Database Grading into RL Rewards: Post-Training Agents with ThinkingBox

> Microsoft/Hugging Face 的一手技术文章。它把 ThinkingBox 的“数据库终态校验”从评测器推进到训练 reward；数值结论只适用于文中模型、任务池与 50-step GRPO 设置，不应外推为通用 RL 定律。

## 编译摘要

### 1. 浓缩

#### 核心结论 1：业务终态可以成为比语言输出更接近任务真值的 executable oracle

ThinkingBox-Bench 不接受 Agent 自己声明“完成”，而是把执行后的数据库状态与期望状态比较。对有明确业务不变量的任务，这把验证从自然语言裁判移到模型外的系统状态。

- **关键证据**：507 个 benchmark task 都以真实 backend/tool interaction 后的数据库变化作为最终检查对象；文章用“工单看似已解决但承运商异常仍未关闭”说明表面合理动作与业务终态可以分离。

#### 核心结论 2：同一 final-state checker 可以从 eval contract 复用为 post-training reward

作者把 ThinkingBox-format 任务的可执行终态检查转换成二值 reward，并对benchmark外训练任务进行GRPO；多数任务确定性终态判定，少数窄rubric仍调用模型judge。这说明“可验证业务状态”不仅服务离线评测，也可以成为训练信号接口。

- **关键证据**：Qwen3.8-27B 经 50 个 GRPO step 后，pass@1 从 51.70% 上升到 60.78%，20/20 全成功任务从 38 个增至 107 个。

#### 核心结论 3：可靠性提升不能只看单一成功率，coverage 与 repeatability 可能分化

同一实验里 pass@20 从 453 个任务降到 446 个。也就是说，平均单次成功与重复稳定性提高的同时，“至少成功一次”的覆盖面略有下降。

**判断**：Agent reliability eval 至少要区分 average success、repeatability 与 coverage；一个指标变好不能自动证明能力面整体扩大。

### 2. 质疑与边界

- 数据与训练结论来自项目方自己的一手报告，尚不能视作跨模型、跨业务、跨 RL 算法的独立因果证据。
- final database state 只有在目标业务不变量能被完整、无歧义地编码时才是强 oracle；错误或不完整的 checker 会把评测缺陷直接变成 reward defect。
- pass@20 下降说明优化 objective 可能改变策略分布，不能只用 pass@1 提升讲述“全面变强”。
- offline policy-relative difficulty 的任务选择针对当前 base policy；换模型后“合适训练难度”也会变化。

### 3. 对标与约束

- 与 [[Verifiable-Agent-Engineering]]：补充“Behavior / external state verification”在业务数据库上的具体实现，并把 verifier 进一步连接到训练 reward。
- 与 [[Evaluation-Integrity]]：checker 本身成为训练 objective 后，evaluator integrity 的风险更高——错误评测不只是误报分数，还可能塑造策略。
- 与 reward hacking：当 reward 是可执行状态断言时，攻击面从“骗语言裁判”转移到“满足 checker 但绕过真实业务意图”；因此仍需检查 oracle completeness。

## 重要判断

- **判断**：当任务存在可执行的外部业务终态时，最有价值的验证资产可能是“可复用的状态 oracle”，它可以同时服务 eval、回归与 post-training；但一旦进入训练闭环，oracle 的完整性本身就成为更高优先级的安全与评测问题。
  - **证据**：[[20261022-hf-thinkingbox-db-grading-rl]]。
  - **边界**：当前证据来自单一 benchmark/training stack；不能推出所有 Agent 任务都能获得高质量终态 oracle，也不能推出特定 RL 方法的普遍收益。

## 训练与评价合同回核（2026-11-30）

本地Raw为bounded clipping；重取[原文](https://huggingface.co/blog/microsoft/thinkingbox-training) L74–98、136–168、174–226。507任务各20次=10,140次；pass@1为实际成功尝试5242→6163（51.70→60.78%，+9.08个百分点），observed 20/20为38→107（7.50→21.10%），pass@20为453→446（89.35→87.97%）。20/20不是未来每次成功保证，也不是模型真实成功概率=1。作者报告五域pass@1及20/20均改善，但三域pass@20下降，auto insurance覆盖面减7个百分点；sharpening为解释假设，未因果识别。评测20次campaign成本估925.80→855.58美元，每成功尝试0.177→0.139美元，每20/20任务24.36→8美元，均为按token估算的serving index，排除训练及筛选probe成本，不是生产净ROI。

训练187个固定筛选任务、全参数GRPO、24 H100、50 steps，每更新18组×8 episodes；零方差组替换，系统超时另行补组，故不能直接把50×144视为全部尝试量。离线以Jeffreys Beta(k+0.5,n-k+0.5)后验最大质量区间分桶，边界0.08/0.4/0.6/0.9为本次超参，按base policy预先筛选并冻结，不代表动态课程学习。每次独立backend/MCP，GPT-5 Chat模拟用户且少数rubric调用judge。训练任务与benchmark不重合，但共享框架、模拟用户、终态判分形式及少量工具，不能推导所有真实业务OOD泛化；单配置、未核消融或置信区间。终态奖励不直接检查全过程，路径权限、临时违规、数据外泄和真实外部副作用可能需另外的硬约束及审计。未审完整训练代码、数据去重、独立重跑或费用账单；high→medium/mixed，Raw及registry不改。

### 关联概念
- [[Verifiable-Agent-Engineering]]
- [[Evaluation-Integrity]]
- [[Agent-Verification]]
