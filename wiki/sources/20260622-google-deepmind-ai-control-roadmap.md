---
type: source-summary
title: "GDM AI Control Roadmap v0.1"
source_raw:
  - "[[20260622-google-deepmind-ai-control-roadmap]]"
canonical_url: "https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/securing-the-future-of-ai-agents/gdm-ai-control-roadmap.pdf"
raw_state: full
source_locator:
  - "async/sync coverage, recall and time-to-response definitions"
  - "R1–R3 risk-conditioned monitoring/response requirements"
  - "R2 >99% coverage targets are roadmap requirements, not deployment results"
created: 2026-09-19
updated: 2026-11-30
tags:
  - source-summary
  - observability
  - agent-security
evidence_level: high
claim_type: mixed
---

# GDM AI Control Roadmap v0.1

## 编译摘要

### 1. 浓缩

- **coverage、recall、latency 是独立的 assurance 维度**：异步监控覆盖、异步检测召回、从标记到调查的时间，以及同步响应覆盖和阻断召回须分别评估；不能用一个“有监控”概括。
- **高风险 observability 必须接到 synchronous response**：路线图把 block/resample/escalate 等 action prevention 计入 response coverage。
- **roadmap 给出具体目标但不是实绩**：R2 异步监控覆盖与同步响应覆盖均>99%（分母为达到R2能力阈值的内部Agent流量）、异步响应<24h等属于 mitigation requirements；非实际部署结果。
- **CoT visibility 有能力边界**：随着 oversight awareness / opaque reasoning 增强，路线图主动从 CoT 转向 behavior-based monitoring，并考虑更高级内部监控。

### 2. 质疑

- 数值阈值属于目标/设计要求，并没有本轮公开的逐案部署实测支撑。
- proxy-untrusted-model red teaming 是否代表真实 production distribution 是额外假设。
- coverage denominator 若只统计已 instrument 流量，仍可能遗漏旁路 action surface。

### 3. 对标

- 对 CR-004：正式把 behavior layer 写成 coverage × recall × time-to-response，并补 synchronous response coverage。
- 对 [[Agent-Observability]]：观测必须连接 response，才能对高风险动作形成安全意义。
- 对 [[Agent-Security]]：observability 仍不等于 authorization/effect/recovery。

## 部分补证（2026-11-29，待续核）

[DeepMind官方介绍](https://deepmind.google/blog/securing-the-future-of-ai-agents/)发布于2026-06-18，区分D1–D4检测规避能力与R1–R3危害执行能力；报告已分析约百万coding agent任务、并搭建监控原型，规模不是召回率或达到路线图目标的证明。原始PDF两次获取超时，搜索索引中§3.5.2明确>99%分母为达到R2能力阈值的内部agentic traffic，而非所有流量；同步阻断目标为最高严重度攻击的压力测试目标。其余定义/阈值沿用本地历史locator，非本轮原PDF逐页回核。未取得PDF截图或完整正文，报告版本日期待核（官方介绍与本地6月22日不同）；本轮仅补证，不计首次语义核销。后续须恢复原报告核表与定义。

## 同作者后续版本复核（2026-11-30）

原Google Storage PDF仍超时；[arXiv v1](https://arxiv.org/abs/2607.13087)（7月13日提交，[36页PDF](https://arxiv.org/pdf/2607.13087)文内日期7月16日）已取得并核印刷页20、21、28截图。p.20定义异步监控覆盖、轨迹检测召回、flag至调查的时间，以及同步防护覆盖、正确阻断攻击轨迹召回；Table 14的D3强调不依赖CoT访问的行为监控，D4进一步考虑监控器串谋及内部信号。p.21 Table 15区分R1渐进扩大覆盖和缩短响应、R2两种覆盖>99%及异步响应<24h、R3较具推测性的额外措施。p.28 §3.5.2明确R2覆盖分母；联合访问控制与同步响应阻断最高严重度攻击>99%是压力测试理想目标，不是已实现成绩。

保留high/mixed仅就正式路线图定义、要求和明确证据边界而言，不代表生产防护实绩高置信。当前本地Raw为定位摘录，原六月版字节及版本差异未核；后续版本不算独立研究或原版完整恢复。本轮补证不作首次核销。

## 2026-11-30 原版恢复与语义复核（第170轮）

通过 Vercel Sandbox 从 canonical URL 取得完整 36 页 PDF，封面明确 2026-6-22、v0.1；PDF SHA-256 `34de351c3fb7f0a404d1db6615587d38231588c2ddb9f91f906d9c6536a0d746`（本次下载字节；没有六月版历史PDF哈希可比较）。原本地Raw是定位摘录，不是该PDF。复核原版印刷页20–21、26–28的对应定义与要求：Table 14 D3 不依赖CoT访问、D4要求对串谋鲁棒；Table 15的R1采样与响应时间随风险变化、R2异步/同步覆盖均>99%、异步响应<24h，与先前七月版补证一致。p.28 §3.5.2 明确两种覆盖的分母均为达到R2能力阈值的内部agentic traffic；访问控制和响应系统联合阻断最高严重度攻击>99%是理想压力测试目标，非实测。p.26的随机采样计算依赖攻击尝试次数及采样假设，不是生产检测召回率。原版p.1亦明确安全与开发速度之间的权衡，路线图会演进。此前原版未恢复的局限已解决；七月版仍是同作者后续版本，不是独立验证。保持high/mixed（定义与设计要求），不把可恢复性或覆盖率阈值当作部署有效性。此次覆盖现有摘要的实质主张与边界，不声称穷尽PDF全部细节或逐字节复现旧Raw。

## 关联概念

- [[Agent-Observability]]
- [[Agent-Security]]
- [[Escalation-Based-Human-Oversight]]
