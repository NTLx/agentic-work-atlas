---
type: entity
title: Automated Criteria
aliases:
  - 自动化判据
definition: "可由系统执行的任务判据；用于判定运行状态、产物、实际行为及必要约束是否满足合同。自动执行不自动保证判据正确或独立。"
created: 2026-06-10
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - verification
  - agentic-engineering
related_entities:
  - "[[Constraint-Driven-Engineering]]"
  - "[[Verifiability]]"
source_raw:
  - "[[20260610-qwen-constraint-driven-engineering-experiment]]"
  - "[[2026-ai-agent-evaluation-pipeline-methodology]]"
  - "[[20260626-llm-as-judge-healthcare]]"
---

# Automated Criteria（自动化判据）

> [!definition] 定义
> 可由系统执行的任务判据，用于检查运行状态、产物、实际行为及必要约束。自动执行不保证判据正确、完整、独立或难以被操纵。

## 关键数据点

- [[20260610-qwen-constraint-driven-engineering-experiment]] 本地完整Raw：通义实验室/Efflora以约15万字调研材料、12核心页面、8模块、7流程、隔离环境及预置种子数据，报告两端各约4小时以上可运行应用；非商业技术验证，未给完整对照、像素误差或所有验收记录。编排异常/轮数上限、文件存在、文本暗号是三个调度判据，另有静态检查、编译、路由、交互缺陷扫描及真机冷启动。文本匹配只能证明协议输出出现，不能独立证实分析通过；失败回传帮助重试但不保证收敛。
- [[2026-ai-agent-evaluation-pipeline-methodology]]：[Digital Applied](https://www.digitalapplied.com/blog/ai-agent-evaluation-pipeline-2026-testing-methodology) 2026-06-02二手实践指南，建议任务/试验/评分器定义、gold set、规则与模型评分、校准、CI、线上反馈；阈值是作者建议，非统一认证标准。
- [Yao等 τ-bench](https://arxiv.org/html/2406.12045v1) 2024-06-17 §3：pass^k为同一任务k次独立同分布试验全部成功的概率并跨任务平均。n次中c次成功时用C(c,k)/C(n,k)估计后跨任务平均；pass@k相应为至少一次成功。不同任务成功概率不同，不能把总平均成功率直接乘方；重试、共享状态及相关失败也不满足独立假设。
- [[20260626-llm-as-judge-healthcare]] 已核来源关联保留，未在本轮复访。模型评审需独立参考、误判/拒判及漂移检查，不与确定性断言等价。

## 前提与局限性

| 证据 | 能证明什么 | 不能单独证明什么 |
|---|---|---|
| 退出码/轮数 | 进程状态、预算终止 | 业务完成 |
| 文件/协议码 | 存在、格式或声明 | 产物正确、独立验收 |
| 测试/状态检查 | 指定断言或环境终态 | 未测行为、真实用户价值 |
| 模型或专家评审 | 按rubric作判断 | 无误、统计独立或授权 |
| 外部验收及审计 | 指定行为、权限、终态证据 | 无条件全局正确 |

- 按任务风险和可观测性选择最小必要的判据，先校验oracle，再把必要条件与发布/动作门禁连接。失败、证据不足、预算耗尽分别处理，不让Agent自行声明PASS替代外部证据。
- 约束冲突、环境错误或连续失败时诊断并设置停止条件；不能为通过而静默弱化测试。可重复的模型评分不等于客观事实，规则也可能错误。
- 未运行Qwen实验或复算评测研究；不存在本轮可支持的通用可靠性增幅。

## 关联概念

- [[Constraint-Driven-Engineering]]、[[Verifiability]]、[[Convergence-vs-Generation]]、[[Agent-Harness]] — 约束与执行。
- [[Agent-Verification]]、[[TDD-for-Agents]]、[[Goodharts-Law]] — 判据有效性。
