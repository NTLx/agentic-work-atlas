---
type: source-summary
title: "OpenClaw + 6 个 Agent 运转半个月，从聊天到干活的完整工程实践"
created: 2026-05-24
updated: 2026-11-29
tags:
  - source-summary
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://mp.weixin.qq.com/s/c759Xx2BjjJmsG_KwqmpUA"
---

# OpenClaw + 6 个 Agent 运转半个月，从聊天到干活的完整工程实践

> 盛兰雅（岚遥），本地微信公众号Raw全文文字回读；正文标2026-03-11，frontmatter 03-12。个人运营实践，不是OpenClaw官方产品规范或独立生产评估；未重读截图、核外部发布或运行系统。

## 编译摘要

### 1. 浓缩

- 作者称半个月搭建1编排者Zoe、5专业Agent、6类ACP编码专家（最大6并发），52 cron、118 Skills（33共享/85专属）、29注册模型、2086行运维脚本、23次自动恢复。注册量不等于实际活跃量，恢复次数没有故障总数、恢复时间、可用性或产出质量分母。已删除能力重叠的coding/architect/PM角色；每新增Agent调试半天至一天为作者经验，不是人数与产出普遍规律。
- 原文报告三例：ainews session约235K tokens、启动compaction持续超时及守护进程反复重启、全团队离线8h；3500字报告经content compaction缩至800字而丢数据表；管家越界及交易Agent漏验证。原因及修复是作者复盘，未获日志或逐因素对照，不能推出热力学意义的必然崩溃或上下文长度是唯一原因。40K flush、6h pruning、30min idle、7d/100MB及prompt位置/强措辞是当时部署经验，非现版API合同或遵从率实测。
- 五层记忆为作者运营分类：人工确认身份/约束SOUL.md，长期MEMORY.md（<3000 tokens），自动提炼daily memory，.learnings错误/反馈/需求，Skills/Vault/ontology/vector store共享归档。daily反思把经重复观察的候选经验晋升，原文规定≥3次，但军工纠正示例只描述一次记录后当晚晋升、三周后引用；未给其余触发记录，不能视为严格执行的统一门槛或复发率降低实测。ReMe 223K→1.1K及工具输出占用预计降80%+为转述/候选PoC，未独立核其任务质量。额外安装的self-improving-agent Skill、反思、Task Watcher、三态协议及ontology不是文中所述框架内置机制。
- 通信案例：Macro/Trading互相确认十几轮，作者称Zoe提出request→confirmed→final后静默，落入AGENTS.md；3月8日V1每线程一个ack_id，5min催办、10min升级，超时不等于失败。原文同时规定同一ack_id不得重试和同内容最多重试一次/第二次超时文件投递，未定义严格幂等语义；不能直接当可靠消息协议。DRI单一终态责任，关键数据放shared-context，文件存在并不保证时效、原子性、权限或准确性。
- Task Watcher案例源于承诺审核完成后通知但session结束，以及cron无产出却报正常。作者设计3min轮询、tasks.jsonl、adapter、policy、notifier、6h默认超时及3次投递失败升级；自报130单元测试及开源Skill，未核代码/测试。其后通信Guardrail/请求生命周期约3000行，作者称实现5硬规则/11态，文中只列部分状态 accepted/routed/queued/started/completed/delivered，并引入ambiguous_success、独立completion bus与DLQ。不能从列举模块或测试数证明无死锁、不会重复副作用或完整恢复。明确业务完成、通知送达、调用不确定分别记录。
- 作者称Agent提出改进、人确认方向、ACP执行与审查；禁止自动改SOUL.md及openclaw.json、allowlist及env密钥为运营约束，是否真正强制、所有修改路径是否覆盖未审计。26个文件通信规则下沉、Skill发布、Tech Radar及自愈均为自报。金融案例/评分及止损规则不作投资有效性或安全证据。

### 2. 质疑

- 单一部署短期回顾，无完整运行记录、失败分母、匹配前后比较或独立重放。撤回确定性退化、三态确保收敛、长期记忆必然避免重犯及最弱模型强措辞保证遵守等泛化。角色、阈值、脚本及历史接口不直接移植；新增机制先验证实际问题再引入。
- 提炼经验需来源、范围、时效、冲突处理、权限与真实复用评测；一次严重错误可经核验立即修正，而重复错误也可能是错误oracle。持续写入不等于改进。应对空产出、重复、乱序、超时、部分执行、通知失败和恢复设计独立终态检查。
- 未查看图片、运行OpenClaw/ACP/Watcher、检查真实Git/配置及独立日志，low/mixed。

### 3. 对标

- [[Three-State-Protocol]]、[[Agent-Orchestration]]、[[Agent-Swarm]]：业务状态与消息协议分离，持久记录、幂等、超时后核实际状态及单一终态责任。
- [[Context-Engineering]]、[[Multi-Layer-Memory]]、[[Thin-Harness-Fat-Skills]]：信息结构及生命周期、经验晋升与实际加载验证。
- [[Recursive-Self-Improvement]]、[[Agent-Verification]]：提案/验收/采纳/跨任务复用分开；不允许候选自由修改准入或权限。对本Wiki/n8n为可比机制，非本轮生产改造。

### 关联概念

- [[Agent-Swarm]]
- [[Context-Engineering]]
- [[Multi-Layer-Memory]]
- [[Three-State-Protocol]]
- [[Agent-Orchestration]]
- [[Agent-Harness]]
- [[Thin-Harness-Fat-Skills]]
- [[OpenClaw-Agent-System]]
- [[Recursive-Self-Improvement]]
