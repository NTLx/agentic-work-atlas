---
type: source-summary
title: "How Agents Ask for Permission: User Permissions for AI Agents, from Interfaces to Enforcement"
source_raw:
  - "[[20260715-agent-user-permissions-interface-enforcement]]"
canonical_url: "https://arxiv.org/abs/2607.13718"
raw_state: full
source_locator:
  - "21-system permissions survey plus five commercial-agent walkthroughs"
  - "taxonomy: specification → derivation → runtime enforcement"
  - "12/21 deterministic enforcement; six systems clearly support post-specification change/revocation"
created: 2026-09-20
updated: 2026-11-29
tags:
  - source-summary
  - agent-security
  - verification
evidence_level: medium
claim_type: mixed
---

# How Agents Ask for Permission: User Permissions for AI Agents, from Interfaces to Enforcement

> Michael & Roesner，2026-07-15，[arXiv v1](https://arxiv.org/html/2607.13718v1) §3–6及Table1回核。本地Raw为定位摘编。

## 编译摘要

### 1. 浓缩

- 21项2024–2026用户级权限系统/提案，通过引文snowball和范围筛选；不包含仅产品全局策略的方案。PCAS与FORGE是同一研究的不同版本，作者明确分别纳入；不是21个独立成熟产品。五个商业Agent在2026年5月下半至6月第一周进行walkthrough，涉及两公司、三类交互形态；闭源内部策略不可见。
- 分类区分user-facing/internal specification、derivation及runtime enforcement。低用户负担12项，形式化策略11项，确定性执行12项；最后一类按作者定义含3个预先请求用户判定的user-in-the-loop机制，并非12个全部自动确定性执行。由LLM逐次生成执行代码不计此类；FORGE允许明确启用外部LLM谓词、默认确定性，故作者将其纳入。
- 该样本未找到同时低负担、形式化规格、确定性执行的方案；未找到已形式化验证实现的执行器。FORGE等形式分析架构不等于实现已验证。并非证明三目标无法兼得。
- §5.1.3称21项仅6项明确允许首次设定后修改/撤销，其中两项仅会话间可改；紧接一句写“of those five”，与6有文字不一致，保留作者报告并不重算。另两项自动记忆用户决策却缺少阻止/撤销更新机制。一次许可不当然永久适用。
- 商业产品观察主要为频繁确认、透明性不足的模型自动审核与持续控制的权衡；不能透过UI直接确定后端或当前版本。原文产品例仅为历史观察，不传播可利用的绕过细节。

### 2. 质疑与对标

- 样本非代表性市场普查，分类主要由第一作者迭代完成，研究范围、纳入标准及时间影响结果；无统一任务上的安全、用户负担或效率因果对照。
- [[Agent-Security]]、[[Custom-Policy-Guardrails]]：策略所有者/版本、用户可理解规格、派生及绑定、独立执行、持续修改与撤销应单独测。确认按钮、确定性执行、可撤销配置不能证明已提交外部动作可恢复。
- EX-005/006：区分权限意图到实际效果；测试不同作用域、过期、在途修改、拒绝、恢复与真实状态。未重跑商业产品或审计原代码，medium/mixed。

## 关联概念

- [[Agent-Security]]
- [[Least-Agency]]
- [[Distinct-Principal-Identity]]
- [[Verifiable-Agent-Engineering]]
- [[Custom-Policy-Guardrails]]
