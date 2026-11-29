---
type: entity
title: Three-State Protocol
aliases:
  - Three State Protocol
definition: "OpenClaw运营案例中的request、confirmed、final通信约定，用于限制确认消息循环及明确终态责任；不等于完整可靠交付或业务状态机。"
created: 2026-04-09
updated: 2026-11-29
evidence_level: low
claim_type: mixed
tags:
  - AI-Agent
  - OpenClaw
  - communication
related_entities:
  - '[[Agent-Orchestration]]'
  - '[[Agent-Swarm]]'
source_raw:
  - '[[OpenClaw + 6 个 Agent 运转半个月，从聊天到干活的完整工程实践]]'
---

# Three-State Protocol（三态通信协议）

> [!definition] 定义
> OpenClaw运营案例中的request、confirmed、final通信约定，用于限制确认消息循环、关联线程及明确终态责任。它是消息层约定，不等于完整可靠交付、业务状态机或任务已经验收。

## 关键数据点

- [[OpenClaw + 6 个 Agent 运转半个月，从聊天到干活的完整工程实践]] 本轮回读本地Raw全文文字：作者称Macro/Trading互相@确认十几轮，Zoe设计三态协议并落入AGENTS.md，初版禁止客套无效，V1线程规则2026-03-08起。圆桌策略输出及终态静默为作者案例，无完整轨迹、token、失败率或匹配对照，不能证明普遍收敛。
- request含ack_id、动作、截止时间；confirmed关联同id、版本/生效时间/结论；final由单一DRI发送，之后无意义确认静默。同线程一个id、新轮新线程；5min催办、10min升级是历史运营参数，非一般超时标准。
- 文中同时规定同一ack_id不得重试、同内容最多重试1次/第二次超时文件投递，重试与去重语义不完整。sessions_send超时不证明失败；后续通信Guardrail及请求生命周期引入ambiguous_success，并分completed与delivered、独立completion bus及DLQ。作者自报约3000行及11态，仅列部分，不视为完整可靠协议实现。
- shared-context提供数据共享及审计入口，但文件需要版本、权限、原子更新、时效及冲突控制。Discord requireMention是历史触发配置，不是身份或安全隔离。Task Watcher监测实际完成及通知；130单测自报未复跑。

## 前提与局限性

| 职责 | 实施与验收建议（综合） |
|---|---|
| 业务 | 以真实产物及业务约束判断完成/失败/阻塞 |
| 消息 | 明确请求与结果关联、必要确认、终态静默 |
| 交付 | 独立记录送达结果，重试、去重、错误与恢复 |
| 不确定性 | 超时先查询持久状态；未确认结果不得盲重放有副作用操作 |
| 控制 | 单一终态责任、授权、有效期、持久记录及必要独立检查 |

- 消息协议可由确定性控制执行；不要仅通过Prompt保证幂等、权限或终止。测试重复、乱序、丢失、超时、重启及部分成功；幂等键必须与实际副作用边界对应。未确认状态不等同业务失败，通知失败不抹除成功产物。
- 以上为从案例提炼的候选机制，而非要求每个Agent都按该三态聊天。固定工作流可直接持久化任务状态；开放探索可允许动态消息，但保持预算、权限、审计和终态合同。未审实际代码、配置或原始日志，medium降low，撤回确保收敛及全部Agent必须使用该协议。

## 关联概念

- [[Agent-Orchestration]]、[[Agent-Swarm]] — 协作拓扑及协调。
- [[Agent-Workflow-Patterns]]、[[Machine-Readable-Processes]] — 可执行流程及状态。
- [[Agent-Verification]]、[[Agent-Observability]] — 真实结果及审计。
