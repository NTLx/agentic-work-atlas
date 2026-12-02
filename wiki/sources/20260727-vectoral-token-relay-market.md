---
type: source-summary
title: "An Inside Look at the Relay Market Powering Token Resellers and Fraud"
created: 2026-07-27
updated: 2026-11-29
tags:
  - source-summary
  - security
  - token-economics
  - ai-security
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://vectoral.com/blog/token-relay-market"
---

# An Inside Look at the Relay Market Powering Token Resellers and Fraud

## 编译摘要

### 1. 浓缩

- Matt Lenhard（Vectoral）[官网](https://vectoral.com/blog/token-relay-market)当前标明2026-06-28初发、10-01更新；本地Raw标07-27，保留历史版本。回读本地全文及更新版关键段落。作者经营反欺诈业务，其本人经验、论坛匿名证词及服务样本观察需区分。
- 更新版称团队调查49家转售服务，以账号来源、资源聚合、零售服务、终端需求四类描述分工，实际角色可能重合。6月28日样本中各服务宣称的中位折扣范围8.1%–97.8%，十家访问量合计360万/月为作者报告；不等于成交数、真实兑现率、全市场规模或全部来源违法。未独立验证访问统计、凭据及合同。
- 旧Raw将样例价格比写为美元/美元，更新版明确为人民币/美元名义额度；两种货币不能直接作为无量纲比率。名义余额、实际可用请求、价格倍率及实际账单不同，不作为采购推荐。
- 作者称所调查服务多采用one-api/new-api，并明确软件亦用于合法企业自托管。旧版四倍部署比为作者样本观察，更新版未重复该比例；GitHub stars不能替代部署量。来源授权、合同与数据处理须具体核验，不能由软件、价格或所在地区推断欺诈。
- 作者区分访问滥用与denial-of-wallet预算消耗风险，并建议身份/凭据保护、异常检测、在途预算预留、额度及并发控制；治理目标是降低未经授权支出及业务损害，未量化防御效果。合法授权Agent的意外失控另属[[Token-Supply-Chain]]运行风险。

### 2. 质疑

- 论坛中有关商业蒸馏规模及收入的匿名自报未经独立核实；未复核论坛所有帖子、访问量、定价兑现、真实账单及全部上游合同。作者市场调查不能作模型训练产业规模或违法率的代表性抽样。
- 不能把转售、被盗凭据、违反服务条款、地区可得性及合法企业网关混同。模型蒸馏也有合法授权的用途。法律/合同判断必须按具体权限与管辖范围核验。
- 支付、设备、IP和行为信号可能误伤正常客户，不作为独立定性证据；风险检测需符合数据处理与申诉要求。限制或静默处理的效果及合法性没有对照，不能当通用要求。作者预测滥用迁移不是已证实规律。

### 3. 对标

- [[Token-Supply-Chain]]：核验供应商授权、实际模型/端点、数据边界、计费及预算，区分正常网关与滥用。
- [[Cybersecurity-Proof-of-Work]]：防御成本与损害控制的候选思路，不保证攻击成本上升即无风险。
- [[Model-Distillation]]、[[Agent-Infra]]：训练用途、授权与基础设施属性分别评估。

### 关联概念

- [[Token-Supply-Chain]]
- [[Model-Distillation]]
- [[Cybersecurity-Proof-of-Work]]
- [[Agent-Infra]]
