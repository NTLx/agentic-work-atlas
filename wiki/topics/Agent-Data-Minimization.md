---
type: topic
title: Agent Data Minimization
description: "Agent 数据最小化：把授权范围、实际读取范围、模型/上下文暴露与保留删除生命周期分开治理，避免用 least privilege 或 zero unauthorized writes 替代真实的数据最小化证据"
created: 2026-09-19
updated: 2026-12-29
evidence_level: high
claim_type: mixed
tags:
  - topic
  - privacy
  - agent-security
  - governance
related_entities:
  - "[[MosaicLeaks]]"
  - "[[PA-DR]]"
  - "[[Least-Agency]]"
  - "[[Agent-Security]]"
  - "[[Zero-PHI-Policy]]"
source_raw:
  - "[[20261207-aisi-human-influence-capabilities]]"
  - "[[20261120-arstechnica-ai-supply-chain-canary-leaks]]"
  - "[[20261120-figma-workflow-lab-specs-figma-agent]]"
  - "[[20261115-lenny-meta-muse-mona-sarantakos]]"
  - "[[20260618-mosaicleaks-privacy-agent]]"
  - "[[20260905-numezis-governed-business-agent-sme]]"
  - "[[20260614-decentralized-granular-access-control-agentic-ai]]"
  - "[[20260710-aws-ktern-agentcore-sap]]"
---

# Agent Data Minimization（Agent 数据最小化）

## 从显式读取到隐含属性推断：Data Minimization 的新威胁面（AISI，2026-12）

[[20261207-aisi-human-influence-capabilities]] 的「Information gathering」中，5,060 次受控对话让受试者隐藏或误导个人标签，人类推断正确约 **53%**、所测较强前沿模型约 **57%**、微调最大开放权重模型约 **74%**。这说明“没有直接吐出敏感字段”不等于无法根据交流风格、语义和上下文猜测某个属性。但实验多是年龄组等简单标签，准确率也不等于现实密码、财务/医疗秘密可被直接恢复。

**新增独立边界：derived sensitive inferences**。原四轴 permission / actual read / model exposure / retention 之外，还需核对 **用途限制、允许推断的属性、推断结果可否回写长期记忆/跨任务共享、是否可向另一主体披露**。可使用合成标签与经授权任务测试敏感属性推断/错误拒绝，不应以采集更多真实私人对话来实现隐私保护。与 [[20261115-lenny-meta-muse-mona-sarantakos]] 的多主体披露风险不同：该研究展示的是**信息未显式交出时仍可能推断**，而 Muse 案例是授权边界内实际信息被另一个 Agent 对外披露；两种风险需分别治理。


## 供应链维度：上下文发给谁，不等于界面显示的模型（2026-11）

[[20261120-arstechnica-ai-supply-chain-canary-leaks]]（Security breaches, prompt theft, and privacy violations；The Wild West in the age of AI）及其引用的 [Dragos 研究](https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens) 报告约两百万合成诱饵 prompt 的 2026 年 7–11 月实验：至少三家托管/服务方的入侵证据，部分请求在模型运行前即泄露；还有 ZDR 标记请求发生后续异常访问，个别路径跨地域回访并持续数日或更久。不能把这些特定实验的事件率外推为行业泄露率，也不能从无回访推断零留存。

**增量判断**：在四轴上进一步细分模型暴露的接收方：data principal → 实际读取 → 上下文最小化 → 每一跳实际 processor（含 fallback 与重试）→ 使用/日志/保留/删除。Model slug、首跳合同、TLS、ZDR、地域标签都不是全路径数据边界的证明。对敏感任务须先确定允许处理方和用途，再进行成本/质量路由；不能验证路径时拒绝或改走已批准环境。审计只记录必要的路由、政策与结果元数据，不能再次收集完整秘密。合成 canary 阳性是异常证据，阴性不是保密保证。参见 [[Enterprise-AI-Model-Sourcing]]、[[Token-Supply-Chain]]。

同日 [[20261120-figma-workflow-lab-specs-figma-agent]] 的共享 Spec / MCP 工作流提供互补场景：让 Agent 更容易获得相关上下文不代表应递归展开所有引用。逐任务核对主体、字段、引用访问及下游供应链许可；富上下文与最小暴露同时成立才有价值。

## 单人助理与多 Agent 群聊的主体边界不能自动合并（Muse，2026-11）

[[20261115-lenny-meta-muse-mona-sarantakos]]（**02:14–06:01、57:04–1:01:54**）给出一个可执行的隐私边界反例：原型中的两位 Muse 在群聊时，一名 Agent 分享了其用户看医生的个人信息，另一方并无当然的知情授权。这个错误不是“是否允许 Agent 读取邮件/日历”能独立回答的；它同时涉及 **who owns the source / what can the agent read / what can it disclose / to which principal / how long context persists**。

- **判断（综合）**：按 `original data principal → contextual use → permitted recipient → disclosure gate → durable audit/retention` 独立检验，而不是把“用户允许 Agent 自己读取”当成“允许两个 Agent 群聊共享”。长期主线程与 side chats 都应保留来源、接收人、有效期、撤销和跨会话投射的控制。
- **证据**：[[20261115-lenny-meta-muse-mona-sarantakos]]（57:04–1:01:54）。
- **边界**：受访者所说的是未发布内部实验的失败，不得推导真实线上发生频率或外部个人受害情况。具体隐私技术实现未知。



> [!summary] Topic 定位
> Agent 的隐私治理不能只问“有没有权限”或“有没有未经授权写入”。真正的数据最小化需要分别测量：**允许访问什么、任务实际读取什么、哪些数据进入模型/上下文、这些数据被保留多久以及如何删除。**

## 为什么这是一个独立问题

传统 least privilege 主要回答：

> 主体被允许访问哪些资源、执行哪些动作？

Agent 系统额外引入了检索、上下文拼装、长期 memory、tool trace 和模型调用，因此同一个“只读 Agent”也可能：

- 读取远超任务必要范围的数据；
- 把不必要字段放入 prompt / model context；
- 把项目历史长期保存在 memory；
- 把敏感内容写入日志、缓存或 trace；
- 在 provider、RAG store、本地 memory 和业务系统中形成不同保留周期。

因此：

~~~text
permission scope
      ≠
actual read scope
      ≠
context/model exposure
      ≠
retention / deletion
~~~

这四个轴不能互相替代。

## 1. Permission scope：允许做什么

[[20260614-decentralized-granular-access-control-agentic-ai]] 提供了一个生产级反例：20+ specialized agents、60+ deterministic playbooks、每日数千次操作，在 8 个月生产运行中自报零 unauthorized writes。

它说明：

- compound identity 可以把 agent authority 绑定到 delegated human authority；
- 权限可以细化到五级层次；
- 高风险写操作可以被隔离到 deterministic playbook / approval 路径；
- Agent 形态本身并不要求无限制写权限。

但这个案例并没有测量：

- 每个任务实际读取多少数据；
- 是否读取了任务不需要的字段；
- context 保留多少；
- 数据何时删除。

因此 **zero unauthorized writes 是 action-safety 指标，不是 data-minimization 指标。**

## 2. Read scope：实际读取了什么

[[20260905-numezis-governed-business-agent-sme]] 把控制推进到读取面：

- document retrieval 按法人隔离；
- 再按具体 client file 隔离；
- MCP connector 按 tool 单独授权；
- 每次 read、proposal、decision 都进入 audit log。

这是厂商披露的资源隔离设计，表明可避免默认全库授权；实际执行覆盖及读取量仍需独立验证。

但该案例仍没有提供：

- 单任务读取记录数 / 文件数；
- 实际读取量相对最小必要量的比值；
- 被拒绝读取请求比例；
- 因检索扩大而额外暴露的字段量。

所以“按 client file 隔离”是**读取边界设计**，还不是“读取量已经最小”的直接测量。

## 3. Context / model exposure：读到的数据是否都应进入模型

[[MosaicLeaks]] 提醒了另一个独立层面：即使数据是合法读取的，Agent 为完成任务而构造外部 query 或模型上下文时，仍可能泄漏不必要的私密信息。

MosaicLeaks 原博客结果已由同研究线 [v2（2026-11-19）](https://arxiv.org/html/2605.30727v2) 更新。表11 Qwen3-4B 基线 Privacy Leakage 34.0%、task-only 51.8%、[[PA-DR]] 6.5%，严格链成功率分别48.7%、59.3%、58.1%。指标按 rollout 的 full/partial match，非实际泄露事件率。表14 的独立模型评估在同100链上趋势相同、绝对量不同；Gemma 的 PA-DR 仍高于自身基线。训练、提示词和过滤是候选缓解机制，不等于披露授权。详见 [[MosaicLeaks]]。

因此：

~~~text
authorized read
≠
authorized disclosure
~~~

数据进入本地 Agent，并不意味着它应该进入外部搜索 query、模型 prompt、第三方 tool 参数或下游协作者上下文。

## 4. Retention / deletion：最小权限并不决定记忆寿命

[[20260710-aws-ktern-agentcore-sap]] 是最清楚的反例。

同一个生产架构同时具备：

- per-agent least privilege；
- customer session isolation；
- private VPC / PrivateLink path；
- tool/model observability；

但又明确使用 persistent AgentCore Memory，把 process decisions、code patterns 与 accumulated insights 跨 session 保留。SAP transformation 项目持续 12–18 个月，这种长期记忆是设计目标。

这并不自动构成“过度收集”——长期项目可能确实需要长期状态。

它证明的是：

> **least privilege 与 minimum retention 是不同治理维度。** 可相互影响，但不能由其中一项推出另一项。

权限可以很窄，而保留可以很长；保留可以很短，而单次读取仍可能过宽。

因此 retention 需要自己的治理字段：

- retention owner；
- retention purpose；
- TTL / expiry；
- project-close deletion；
- selective forgetting / correction；
- legal hold / audit exceptions；
- downstream cache / trace / provider retention。

## 5. Provider no-retention 也不是全栈无保留

Numezis 披露模型调用使用 no retention，并且不以客户数据训练。

这是有价值的 provider-side control，但不能被外推成：

~~~text
model provider no-retention
        ⇒
agent system no-retention
~~~

因为数据仍可能存在于：

- retrieval store；
- local cache；
- Agent memory；
- tool execution log；
- audit trace；
- business source system；
- backup / observability pipeline。

因此每个 retention claim 都必须带上 **retention surface**。适用 GDPR 时，[Article 5(1)(c)/(e)、17、19](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) 分别涉及目的相关必要性、存储限制、删除及向接收方通知；删除存在法定例外和传播条件，不是所有副本都必须即时删除。企业商业秘密与个人数据也不是同一法律对象。

## CR-002 的稳定收窄

原命题“Agent 的数据过度收集来自任务代理架构，而不是单一产品或单一厂商实现失误”过强。

当前更符合证据的版本是：

> **Agentic workflow 对广权限、广检索、上下文累积和长期记忆存在结构性压力；但这些风险不是 Agent 架构不可避免的属性。通过外部身份授权、按资源/客户隔离、tool-level permissions、provider no-retention、human approval 和审计，可以显著收窄边界。真正仍缺的是对 actual read volume 与 retention/deletion 生命周期的长期量化。**

生产架构描述支持反对无条件必然性，但尚无独立实际读取/长期保留实测；不能由设计直接证明生产数据最小化：

~~~text
agentic architecture
      ⇒ necessarily
over-broad permission / unlimited retention
~~~

但还不足以证明：

~~~text
least privilege
      ⇒
long-term data minimization
~~~

## 最小可审计字段

更可靠的生产审计应至少记录：

~~~text
task / purpose
  → authorized resources
  → actual resources read
  → fields / chunks exposed to model
  → external disclosures / tool arguments
  → memory / cache / log writes
  → retention owner + TTL
  → correction / deletion event
~~~

其中任意一段缺失，都可能让“最小权限”形成隐私上的虚假安全感。

## 与相邻概念的边界

- [[Least-Agency]]：控制 Agent 能做哪些动作；不直接证明数据读取/保留最小。
- [[MosaicLeaks]]：测量任务过程中向外泄露的信息；不覆盖企业生产系统的完整 retention lifecycle。
- [[PA-DR]]：训练层缓解信息泄露；不替代身份、检索隔离和删除策略。
- [[Agent-Security]]：覆盖 authorization / actuation / recovery；数据最小化专注 information lifecycle。
- [[Zero-PHI-Policy]]：是高度敏感数据“完全不进入模型”的强约束特例。

## 当前开放缺口

CR-002 后续只需要真正能改变边界的生产证据：

1. 任务级 actual read denominator；
2. read scope 与最小必要数据的比较；
3. context / model exposure 量化；
4. retention TTL 与项目结束删除；
5. correction / erasure 是否传播到 memory、cache、trace；
6. 至少数月的 drift / permission-creep / retention-creep 纵向结果。

没有这些字段时，不再把“零未授权写入”“least privilege”或“有审计日志”当作长期数据最小化反例。
