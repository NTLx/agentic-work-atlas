---
type: source-summary
title: "How to Stop an AI Agent Stuck in an Infinite Loop"
canonical_url: "https://openrouter.ai/blog/tutorials/ai-agent-infinite-loop/"
raw_state: index
original_raw_file: "20261112-openrouter-agent-infinite-loop.md"
original_body_sha256: "65f2ba114362c4a5d0cc99f57504ea186c6d0b4339ef392700792e12b4eadd02"
indexed_at: "2026-12-01T08:18:57Z"
created: 2026-12-01
updated: 2026-12-01
tags:
  - source-summary
  - engineering
  - agent-security
  - automation
evidence_level: medium
claim_type: mixed
source_locator:
  - "Why do AI agents get stuck in infinite loops?"
  - "Step 1: Turn on doom-loop detection"
  - "Step 2: Tell the detector what counts as the same call"
  - "Step 3: Cap steps and cost for every run"
  - "Step 4: Put a credit limit on the API key"
  - "Which guard stops which loop?"
---

# How to Stop an AI Agent Stuck in an Infinite Loop

OpenRouter 2026-11-12，Agent SDK @openrouter/agent 0.11.0 的教程和内部对照试验。已读取正文、示例与结果，未复跑 SDK/API 或部署。未确认全文公开转载许可，保留索引。

## 理解与提炼

故障服务持续返回相同错误，模型仍受完成任务的指令驱动，导致没有进展的重试。六模型每种三轮、每个条件18轮；作者报告未启用检测时314次实际工具调用、费用0.29美元，启用后64次、0.05美元；未启用时4/18轮触及40步上限，启用时16/18轮仅两次实际调用。检测以规范化参数及工具名形成跨轮重复标识；默认第2轮观察、第3轮阻止实际调用、第6轮结束（Step 1）。参数变体需要业务语义等价键；合理轮询须独立约束，不机械判重。其余控制覆盖每次运行的步数、实际用量、连续失败以及网关侧密钥/工作区预算（Steps 2–4）。

## 质疑与边界

- 相同输入的六种模型测试是人为故障、单只读工具和促重试提示，不代表真实复杂工作流的失控率、普遍节省比例或模型强弱排序。模型变换参数可能是合法恢复探索，也可能无进展；不可只统计参数重复。文章补充实验中语义键后5/6轮在两次调用停下，另一次更换业务对象使计数重置；没有完整多工具、并行或带副作用任务验证。
- 去除大小写、空格或前缀只有在业务系统明确等价时合法；任意删字符可能错误合并不同客户、租户、对象或动作。检测语义等价与幂等键用途不同：前者识别无效循环，后者防外部重复副作用。超时也不代表动作未执行，需先查实际回执。
- **停止边界并非硬预算**：文章 Step 3 中后轮 stopWhen 仍执行已请求的工具，示例40步产生41次实际调用、连续失败5次上限产生6次；默认还可有最后一次模型答复。allowFinalResponse:false 只应按相应版本合同理解，不能不经测试声称所有在途操作立即取消。记录真实触发原因，不能从通用 max_turns 推断完成。
- Key 额度依赖供应商、计费口径及配置；BYOK 默认不计入该限制，需单独启用。文章区分请求最大可能费用超过剩余额度、额度耗尽、在途预算暂时不足及速率限制；分别降预算、停止或等待实际可恢复条件。不要统一重试 402/403/429。工作区在途请求可有超额；不自动提高额度，不把换 key/换 provider 当作绕开授权的 fallback。价格及参数依版本回查。
- 网关限额约束 LLM 支出而非第三方付费 API、宿主机算力、数据变更、锁占用或消息发送。重复检测不覆盖全部新动作的失控；生产环境还需要独立的 wall-clock deadline、工具授权、并发/全局资源预算与可观测取消/对账。原文没有验证这些扩展措施。

## 关联与综合

**综合判断：允许 Agent 自主探索，不等于允许自主决定资源和终止边界。** 内层按状态变化与可验证进展决定是否继续，外层使用独立预算、明确失败状态和资源/权限门。对于可恢复短暂错误用有界退避；同一根因反复失败则重新诊断，错误反馈应说明证据、可行替代及停止条件。若任务有跨 run 调度，同一工单的总尝试、deadline、累计资源及失败终态由权威 broker 保持；不能让每次恢复都重置总预算。定时照看与单次推理循环属于不同时间尺度，任务已完成/阻塞不应持续消耗模型。

与 [[Agent-Loops]]、[[Agent-Harness]]、[[Agent-Workflow-Patterns]]、[[Verifiable-Agent-Engineering]] 连接。与 [[20261113-anthropic-building-always-on-agents]] 的持久事件/短 run 互补；与 [[20261112-openrouter-self-correcting-localization]] 对照，前者关注停止安全，后者关注纠错反馈的价值，两者都要求有界且可验收的循环。对于当前 n8n Worker / 网关，不改变配置，建议未来通过真实故障注入核验：重复/语义等价操作、轮询仍有进展、永久失败、在途超时、跨 run 重领和共享预算耗尽等情形；分别记录实际工具执行数、账单、外部副作用、可恢复性及任务终态。此为候选工程原则而非本轮实测。

编译：新版 Schema，direct execution；未调用宿主 Agent 或专用 Skill。Registry 哈希是临时来源登记正文，不是完整原文哈希；未保存或发布全文。
