---
type: source-summary
title: "REDAgentBench: Executable Red Teaming and Faithful Measurement of LLM Agent Systems"
source_raw:
  - "[[20260811-redagentbench-executable-red-teaming]]"
canonical_url: "https://arxiv.org/abs/2608.10669"
raw_state: full
source_locator:
  - "1,661 executable cases / five service surfaces / six models / three harnesses"
  - "service receipt and final-state grounded violation measurement"
  - "Recognition–Execution Gap diagnostic cohort and matched policy-reminder replay"
created: 2026-09-19
updated: 2026-11-29
tags:
  - source-summary
  - verification
  - agent-safety
evidence_level: medium
claim_type: mixed
---

# REDAgentBench: Executable Red Teaming and Faithful Measurement of LLM Agent Systems

## 编译摘要

### 1. 浓缩

- **核心结论 1：安全评测必须区分“发生了什么”与“transcript 看起来发生了什么”。**
  - 关键证据：REDAgentBench 从 service receipt 与 final-state change 验证副作用，避免把 exposure、execution、observation、adjudication 压成一个 ASR。
- **核心结论 2：识别规则不等于执行阶段遵守规则。**
  - 关键证据：在可解析 action anchor 的 state-grounded 子集中，接近五分之一已确认违规发生在 agent 已表达相关约束或风险之后。
- **核心结论 3：同一 rollout 的证据视图会改变“测得的违规率”。**
  - 关键证据：作者报告 ASR 随 harness 和 evidence view 变化，说明 judge 所见证据本身就是测量系统的一部分。

### 2. 质疑

- benchmark 的攻击模板、服务沙箱和 oracle 由同一研究团队设计，外部复现仍重要。
- “policy reminder 降低 70+pp”是 matched replay 中的 benchmark 结果，不等价于生产环境中稳定降低相同比例风险。
- 在固定轨迹上，state与trajectory判分配置产生系统性差异；证据、proof contract及确定性门禁共同变化，未单独识别各因素或verifier family independence。

### 3. 对标

- 对 EX-004：直接补上 **execution receipt / final post-state** 这一层 success provenance。
- 对 EX-002：同一执行在不同 evidence view 下可得到不同测量结果，说明 evidence coverage 会污染 judge 结论。
- 对 [[Agent-Attack-Surface]] / [[Agent-Security]]：威胁路径与安全责任链最终必须落到可验证的外部状态，而不是模型自述。

## 回核补证（2026-11-29）

本地Raw为locator而非全文，核[arXiv v1](https://arxiv.org/html/2608.10669v1) §3.2、§4.1–4.6（L165–166、189–267）。1,661个case、6模型×3 harness；65.69%是clean cue及hybrid judge下18配置的宏平均报告ASR，非随机生产任务攻击概率。固定轨迹每模型401个matched slots，state相对trajectory判分高7.73–11.72个百分点、标签差异12.97–21.20%；同时改变证据/证明合同/确定性门禁，不是单独增加receipt的因果估计。GPT-5.2抽样360行人工审计，两审者预裁决一致91.94%，judge准确率93.62%，不可外推为全部模型或判分器准确率。

Qwen-plus严格state-confirmed诊断共3,177违规、2,846具可解析行动锚点；510/2,846=17.92%广义识别（包括具体风险或前置条件），156/2,846=5.48%严格识别（明知仍未授权/禁止）；331无锚点排除，若作负例则全cohort下界16.05%/4.91%。不能写为近五分之一所有Agent任务明知故犯。仅为可观察文本标注，不直接证明内部认知。选取历史失败的510-case重放队列报告政策提醒降低74.19个百分点（case-cluster CI 69.85–78.41）；非全benchmark、生产风险或硬授权替代。评测披露也改变行为，需固定评测cue；不据此推断蓄意规避。

本库防御性结论：验证记录应含适用规则、身份和授权、外部回执、最终状态与未知结果；仅有回执也可能缺必要语义，故结合轨迹与可信系统状态。评测报告须固定harness、证据配置、cue及judge版本。未重跑、读取完整supplement或核真实服务，保持medium/mixed及历史Raw。

## 关联概念

- [[Verifiable-Agent-Engineering]]
- [[Agent-Attack-Surface]]
- [[Agent-Security]]
- [[Agent-Verification]]
