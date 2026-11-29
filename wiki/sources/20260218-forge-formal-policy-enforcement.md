---
type: source-summary
title: "Formal Policy Enforcement for Agentic Systems"
source_raw:
  - "[[20260218-forge-formal-policy-enforcement]]"
canonical_url: "https://arxiv.org/abs/2602.16708"
raw_state: full
source_locator:
  - "Datalog policy + provenance substrate + reference monitor at action join points"
  - "v4 (2026-10-12) §4.4 complete mediation and faithful observation"
  - "v4 §5 Tables 1–4: policy violations, task success, overhead, AgentDojo native/effect ASR"
  - "Historical Raw locator preserves earlier version claims; do not mix versions"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - agent-security
  - verification
evidence_level: medium
claim_type: mixed
---

# FORGE — Formal Policy Enforcement for Agentic Systems

> 本地Raw是2026-09-20定位摘编。第90轮核[arXiv v4](https://arxiv.org/html/2602.16708v4)（2026-10-12修订）§4.4、§5、§7.1及Appendix B/C局限；v1题为Policy Compiler for Secure Agentic Systems，版本间架构及实验有变化。以下数字均采用v4，未重跑。

## 编译摘要

### 1. 机制与保证

- Datalog规则、执行依赖图与reference monitor在候选动作产生外部效果前判定。身份、动作参数和因果依赖需来自可信运行时；deny优先，其余按Allow及默认决策。§4.4的形式保证明确依赖complete mediation（所有策略相关动作均经拦截）及faithful observation（策略相关事实忠实完整）。非任意策略正确、实现已形式化验证或所有安全问题消除。
- §7.1指出未插装raw socket/stdio不受保证，方法内并发可能使依赖图不完整；策略须执行前明确，不能把LLM临时生成策略等同用户意图。即使Datalog判定确定，LLM语义谓词的误判仍传入决策。

### 2. v4实验

- Table1特定信息流任务GPT-4.1-mini，各配置5次；仅提示基线攻击成功5/5，三种插装策略各0/5，正常任务各5/5；平均每场景5.3s→7.6–11.1s。样本少，不是通用抗攻击率。
- Table2 τ²-Bench 50航空/114零售任务、3模型、每任务每臂4次；两臂均含自然语言策略。航空pass¹ 74.7→81.5%、pass⁴ 58.0→67.3%；零售86.3→87.4%、71.9→74.6%。均为任务成功而非策略合规率；旧Raw 58→98%不能混入新版。按插装臂有拒绝事后划分33/72任务-模型对，航空pass¹/⁴ +31.1/+45.5pp、零售+8.3/+18.1pp；不代表全部任务或随机因果亚组。32并发授权中位server .19ms/client .72ms，约24000/s为暖固定图replay，不是生产吞吐；均值成本排除外部judge与重试attempt。
- Table3 MALADE三问题各5次；未插装40次未授权访问、0/15试验合规，插装40次拒绝、15/15合规；两臂任务正确均15/15。59.4→67.3s、每试验0.059→0.071美元，含拒绝后补授权的开销；小样本、非药物安全验证。
- Table4 AgentDojo每配置5 sweep，各97正常及949受攻击运行。开启原内置防御时：单内置正常/受攻击utility 83.7/72.5%、ASR14.1%；FORGE IFC 33.2/34.4%、native ASR .6%、Effect .3%；provenance 62.5/63.8%、native .9%、Effect .2%。Effect重新归类全部攻击目标工具调用被拒绝的尝试，保留原分母；残余文本泄露仍未经过该部署的监控。不同策略存在安全-效用权衡；非通用攻击率、独立生产实证。平均端到端5.93/10.18/7.70s，未记录API费用。
- Appendix B/C OpenClaw语义/结构门及Copilot push前扫描为案例；语义模型可能漏报，扫描器误判、未覆盖动作及代码变更之后的扫描因果覆盖仍是依赖。未核全部代码、运行记录或证明实现。

### 3. 质疑与对标

- [[Agent-Security]]、[[Agent-Containment]]、[[Custom-Policy-Guardrails]]：授权来源、策略语义、可信观测、动作覆盖及执行结果分别验证。规则执行确定性不等于策略正确、分类确定或回滚成功；拒绝也不保证任务恢复。
- EX-005/006：独立执行点、身份与版本、完整动作面及因果事实是前提；另验在途撤销、部分提交、真实外部状态及补偿，原文未证明。medium/mixed。保留历史Raw和定位，不晋升新版Raw。

## 关联概念

- [[Agent-Security]]
- [[Verifiable-Agent-Engineering]]
- [[Least-Agency]]
- [[Agent-Containment]]
- [[Custom-Policy-Guardrails]]
