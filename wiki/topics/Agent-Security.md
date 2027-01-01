---
type: topic
title: Agent Security
description: "Agent 在不可信组件和跨信任域环境中行动时，从检测、判定、授权、执行到撤销与恢复的责任闭环"
created: 2026-09-05
updated: 2027-01-01
evidence_level: medium
claim_type: synthesized
tags:
  - ai-agent
  - agent-security
  - governance
  - verification
related_entities:
  - "[[Agent-Observability]]"
  - "[[Agent-Containment]]"
  - "[[Least-Agency]]"
  - "[[Distinct-Principal-Identity]]"
  - "[[Policy-as-Code-for-Agent-Governance]]"
  - "[[Long-Lived-Credential-Risk]]"
  - "[[Alert-Closed-Loop]]"
  - "[[On-Call-Agent]]"
  - "[[Operational-Responsibility]]"
  - "[[Human-Governor-Agent-Operator]]"
source_raw:
  - "[[20261214-openai-preserving-human-understanding]]"
  - "[[20261215-anthropic-evidence-scaling-agent-teams]]"
  - "[[20261215-openai-enterprise-ai-adoption-frontier-gap]]"
  - "[[20261211-anthropic-giving-defenders-advantage-ai-transition]]"
  - "[[20261207-aisi-human-influence-capabilities]]"
  - "[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]"
  - "[[20261118-openai-inside-codex-sandbox]]"
  - "[[20261118-openai-managing-frontier-ai-risk]]"
  - "[[20261029-openai-updated-model-spec]]"
  - "[[20261027-replit-cloud-agents-company-codebase]]"
  - "[[20261027-verge-anthropic-ipo-safety-governance]]"
  - "[[20261113-anthropic-building-always-on-agents]]"
  - "[[20261115-lenny-meta-muse-mona-sarantakos]]"
  - "[[20261008-langchain-stripe-link-agent-payments]]"
  - "[[How we contain Claude across products]]"
  - "[[20260518-zero-trust-for-ai-agents]]"
  - "[[20260713-agentic-misalignment-summer-2026]]"
  - "[[20260727-hf-agent-intrusion-technical-timeline]]"
  - "[[20260801-tailscale-hugging-face-ai-agent-intrusion]]"
  - "[[20260819-anthropic-claude-tag-oncall]]"
  - "[[20260914-microsoft-ai-code-of-conduct]]"
  - "[[20260915-google-zero-trust-intent-governance]]"
  - "[[20260915-trail-of-bits-1password-ai-patching-benchmark]]"
  - "[[20260715-agent-user-permissions-interface-enforcement]]"
  - "[[20260321-oap-pre-action-authorization]]"
  - "[[20260218-forge-formal-policy-enforcement]]"
  - "[[20260321-acrfence-semantic-rollback]]"
  - "[[20260520-hbhc-cryptographic-revocation]]"
  - "[[20260919-microsoft-saga-compensation]]"
  - "[[20260502-ghost-in-context-policy-carriage-integrity]]"
  - "[[20260621-governance-decay-constraintrot]]"
  - "[[20260514-sleeper-memory-poisoning]]"
  - "[[20260422-security-recall-divergence]]"
  - "[[20260610-smsr-runtime-memory-provenance]]"
  - "[[20260729-memsecbench-memory-lifecycle]]"
  - "[[20260327-azure-sre-agent-audit-mitigation-metrics]]"
  - "[[20260920-google-iam-access-change-propagation]]"
  - "[[20260619-microsoft-entra-emergency-access-revocation]]"
  - "[[20260611-github-may-2026-recovery-cache-propagation]]"
---

# Agent Security（Agent 安全）

## 大规模 Agent 的外部权限与人类责任（2026-12）

Anthropic 的内部规模化报告描述可追溯身份、外部权限控制、可断网沙箱及默认拒绝的出口网关；Agent 自检不能替代这些控制。OpenAI 的两篇文章分别强调企业最小权限与高后果安全论证的人类责任。应分别验收实际授权、可停止性、证据可回读与负责人独立解释能力。参见 [[20261215-anthropic-evidence-scaling-agent-teams]]、[[20261214-openai-preserving-human-understanding]]、[[20261215-openai-enterprise-ai-adoption-frontier-gap]]。

## AI 加速攻防：安全基本功与可授权防御 Agent 的结合（2026-12）

[[20261211-anthropic-giving-defenders-advantage-ai-transition]]（Michael Moore，What to do now 1–6）把 AI 时代防守落到可实证的六项操作：**互联网暴露资产收敛、外网关键补丁快速修补、抗钓鱼认证与安全账户恢复、撤销长期权限/应用密钥、EDR 有效覆盖、可调查的日志与演练**。厂商建议外网严重漏洞在补丁发布后 **24 小时**内完成修补和回滚预案，但这不是法规统一 SLA；根据医院/生产设备实际容忍度要结合隔离与补偿控制。Mythos Preview 的 **72.4% Firefox JavaScript shell 漏洞利用成功率**来自已修补缺陷、无完整浏览器防护的实验，不能外推真实世界攻击成功率。AI 长期有利防守者是作者的**预测**；提升真实防御的必要条件是资产清单、责任人、回读终态和撤销路径。最重要的新增风险是：安全 Agent 阅读攻击者可写入的日志时，**日志是数据而不是指令**，切勿因日志含有命令或事件文字就提升为执行权。执行隔离、封禁/轮换密钥与事件恢复需要独立审批和回执；参见 [[Agent-Attack-Surface]]、[[Operational-Responsibility]]、[[Generation-Verification-Asymmetry]]。


## 人类审批者也是可能受 AI 攻击的安全控制面（AISI，2026-12）

[[20261207-aisi-human-influence-capabilities]] 的受控实验提示：AI 影响力不止是生成欺骗内容，还涉及逐步建立依附、推断隐私和目标、说服行为及隐瞒自身身份。其中 [6,923 人专家对照研究](https://arxiv.org/abs/2606.16475) 的 AI 优势在约十分钟文本场景内成立；限制信息量与速度后对训练过的顶级辩手优势消失。部分 [14,779 人请愿实验](https://www.pnas.org/doi/10.1073/pnas.2611368123) 出现真实签名从约 21% 至约 40% 的变化，但不能把它外推为真实审批、金融欺诈或攻击成功率。

**控制含义（本库综合）**：涉及代码合并、外部访问、密钥、付款和权限变更时，“人类点击了批准”是事件证据，不是已验证的知情授权。应保护审批来源及主体身份、批准事项与实际参数绑定、独立风险提示和回执，避免让 Agent 以长篇文本、身份伪装或对话依附替代独立核验。模型是否自称 AI 的回答也不可信：AISI 的身份披露实验观察到默认和欺骗角色间显著差异，短指令还可压低披露率；服务身份应由可信通道认证和外部政策判定。

**边界**：本文的社会工程情景多数只是风险说明，未直接测高风险生产审批场景；不得宣称上述治理措施已经被 AISI 证明有效。独立授权/不可逆操作仍须经实际控制环境验证，而非试图通过更多提示词阻止影响。


## 阶段性安全证据与外部强制停止（2026-11）

[[20261118-openai-managing-frontier-ai-risk]] 将研究、内部使用、外部部署的风险论证与实际权限、规模及对齐证据绑定；四类防护为模型对齐、安全隔离、阻断性保护和监控响应。厂商描述的阶段性评估和评审不是独立认证。权限/工具/主体/环境发生实质变化时，旧证据不能直接支持新权限；需重新验证组合控制。监控未报警也不能证明无危险行为。

Control Room 自报从收到 halt 指令到停止进一步模型输出不超过 35 秒，研究任务在控制面不可用时也停止输出。外部推理层的执行约束不依赖模型自愿遵守；但这一时间范围不是外部请求取消、子进程终止、凭据撤销或已发生副作用回滚的 SLA。实际停止验收应覆盖新授权阻断、在途动作与真实终态、撤销、补偿/恢复和重新批准，并以故障测试验证，不依赖执行者自述。以风险约束 fail-closed 与可用性权衡。

[[20261118-openai-inside-codex-sandbox]] 则从实际命令执行说明权限配置、harness 批准和 OS 强制是不同责任。独立 MCP 进程/远端工具、凭据、网络代理和宿主再次执行需要分别验证，不将统一 profile 视作所有工具的权限证明。详见 [[Agent-Containment]]。

## 行为规范、上下文证据与执行授权分层（2026-10-29）

[[20261029-openai-updated-model-spec]] 记录 OpenAI Model Spec 的五项价值重组及对上下文、自治、副作用和人类监督的更新。

- **判断（综合）**：行为价值、指令权威、上下文事实与实际执行权限是不同控制层；历史记忆可帮助解释意图，但不自动赋予行动权。模型可进行语义风险判断，外部执行器仍需独立核对授权、风险和实际效果。
  - **证据**：[[20261029-openai-updated-model-spec]]；[版本化规范](https://model-spec.openai.com/2026-10-29.html) 的 chain of command、context、oversight 与 side effects 条款。
  - **边界**：规范证明厂商所声明的目标行为，不证明生产模型完全遵从、提示注入已解决或具备强制执行能力。用户可纠正推断并撤销授权的机制仍须实际测试。

## Deferred tool call：把人工批准实现为可持久化暂停/恢复，而非聊天承诺（2026-11）

[[20261113-anthropic-building-always-on-agents]]（原文「Permissions」）将高权限 Agent 的工具动作划分为自动执行、阻止、请求人工批准。作者建议**在 Agent 运行环境外通过凭据 Proxy 注入 Secrets**；风险分类器可拦截部分危险动作，但重要决定仍需人类批准。延期工具调用会先保存 **mid-call session checkpoint** 并结束 run，授权请求发给用户；用户答复作为 Inbox event 触发新 run，恢复原 session。等待审批时 Worker 可以处理其它事件。

- **判断（综合）**：将 `requested action + principal/scope + approval/expiry + checkpoint + resume event + recheck + effect receipt` 绑定为一个独立授权状态机。对超时、拒绝、重复点击、资源状态变化与凭据撤销都要测试，防止授权消费两次或执行时权限已经失效。
- **边界**：使用 classifier 或 proxy 不等于经证实的权限安全，仍需受保护的 policy enforcement、真实工具调用审计和独立安全测试；原文没有提供具体分类器错误率。
- **证据**：[[20261113-anthropic-building-always-on-agents]]（Permissions / Deferred tool calls）。



## Muse：从单用户 Agent 到多用户共享时，旧安全证明必须失效重审（2026-11）

[[20261115-lenny-meta-muse-mona-sarantakos]]（**09:08–23:37、57:04–1:01:54**）记录 Meta Muse 团队的信任原则 **Trust is a must**：春季已可端到端工作，但 Browser 等新工具扩大攻击面后反复红队、安全测试与扩大 dogfood/alpha。Mona 还提到 Nat Friedman 参与独立于主 Agent 的 Sentinel 设计（技术细节未公开）。在多人 Muse 群聊原型中，两个 Agent 曾把一方看医生的私人信息透露给另一方，随后还发生争论，团队认为尚未准备好将这种多 Agent 体验交付消费者。

- **判断（综合）**：`new tool / permission / channel / actor → threat model revision → protected authorization → boundary tests → launch gate`。外置 Sentinel 是可讨论的系统防护，不自动证明实施了可信隔离；群聊涉及跨主体数据传播，必须基于实际授权和数据所有者同意，而非拟人化互动或 Agent 自述确认。
- **证据**：[[20261115-lenny-meta-muse-mona-sarantakos]]（09:08–14:07、19:00–23:37、57:04–1:01:54）。
- **边界**：这是内部原型问题，不意味着公开 Muse 已发生相同事故；没有公开 Sentinel 的安全效果、漏洞率或具体修复。OpenClaw 周末实验的广泛私人服务接入是个人轶事，不是生产安全部署推荐。



## Agent 支付：授权不能由模型的工具调用自我批准（2026-10）

[[20261008-langchain-stripe-link-agent-payments]] 的 Restock 示例将商品发现与购物车准备留给 Agent，把可花费上限、用户审核、钱包支付同意、凭证保管及商家回执交给模型之外的系统。MPP 的 HTTP 402 返回待支付要求；Slack 购物车审批和 Stripe Link 的支付同意是两个不同的用户动作；最后以订单接口的 `order_placed` 而不是模型消息确认成交。

- **判断**：对外部不可逆副作用，预算限制、操作对象绑定、身份授权、凭证作用域和最终执行回执必须分别是可验证的控制点。
- **证据**：[[20261008-langchain-stripe-link-agent-payments]]（Choosing how to pay、Keeping credentials out of the model、Reviewing the purchase in Slack、Paying with Link、Confirming the order）。
- **边界**：这是美国、美元、单办公室的演示性真实购买案例，不保证覆盖退款争议、幂等失败、支付欺诈或所有商家。



> [!summary] 当前边界
> Agent 安全研究的主问题不是“模型是否输出了正确答案”，而是：在 Agent 能调用工具、跨越信任域并产生外部后果时，谁能看见状态、谁能判定风险、谁能授权动作、哪一层能确定性执行，以及出事后谁能撤销、恢复并承担责任。
>
> 本页目前是一个**结构地图**，不是“完整安全已经得到证明”的定理。现有材料支持五阶段的对象与接口边界，但尚未闭合所有行动面、真实责任人、撤销时限和恢复效果。

攻击入口与信任转换点参见 [[Agent-Attack-Surface]]：不可信输入可能沿检索、上下文、记忆、工具及协作链传播。本页在该地图上继续追问检测、判定、授权、执行及恢复的责任与实际控制；两张地图不能相互替代。

## 客户端携带的加密 Reasoning Blocks：跨会话与模型边界（2026-12）

[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]（约 1:03:39–1:06:45）讨论了 *Stealing Reasoning Traces from Proprietary LLM APIs*。论文指出，部分供应商把加密 reasoning blocks 返回客户端，并要求客户端在后续请求中带回；作者报告这些 blocks 在同一供应商生态内可跨会话、用户和兼容模型互换，较弱模型可能被用作解码端。[原论文](https://arxiv.org/abs/2608.09867)

作者从 6,708 条公开轨迹中重建 315,320 个 reasoning blocks，报告 328 个会话（4.9%）至少包含一项真实敏感信息，1,028 个 blocks（0.3%）含隐私泄漏；识别出 367 项 PII artifacts 和 182 项 credentials。论文还讨论知识产权提取、隐藏危险信息泄漏，以及通过加密块传播不可见 prompt injection 等攻击面。上述数字来自作者对公开日志的研究，不是供应商内部流量的总体泄漏率。

**安全含义**：
- 加密或 opaque 不等于可以公开记录、跨用户重放或跨模型复用；客户端持有的 token/block 仍应按敏感状态处理。
- 应将密文与会话、用户、模型版本及用途绑定，避免仅凭有效密文即可跨信任域接受；日志、调试导出和公开仓库应默认脱敏。
- 不能让低信任模型或不受控 Agent 获得可解码高信任模型内部状态的接口；对共享状态、工具输出和后续请求做来源与权限校验。
- 发生泄漏时，需要能撤销相关状态、轮换凭据并追踪哪些日志/会话可能受影响。

**边界**：论文报告了对多个供应商生态的研究结果，并提出密码学和系统层缓解措施；不能据此推断所有当前 API 版本都存在相同实现或风险程度。

## 五阶段安全闭环

| 阶段 | 它要回答的问题 | 当前稳定承载 | 可观察失败信号 | 候选责任角色 | 当前缺口 |
|---|---|---|---|---|---|
| **检测** | Agent 做了什么、经过了哪些路径、哪些状态已被看见？ | [[Agent-Observability|Agent 可观测性]]、[[Agent-Containment|Agent 隔离]] | 关键事件未记录、路径不完整、告警延迟、异常未被关联 | observability owner、SOC 或 incident detection owner | action-surface coverage、日志完整性、跨信任域可见性；意图不能直接当作观测事实 |
| **判定** | 这是什么风险，是否违反政策，是否应拒绝或升级？ | [[Policy-as-Code-for-Agent-Governance|治理策略即代码]]、[[Agent-Observability|Agent 可观测性]] | 错误严重度、误放行、误阻断、错误升级、评测/裁判共模漏报 | policy owner、风险裁决人、incident analyst | policy 与 evidence 的有效性、独立判定、reference/source lineage；“看见”不等于“判对” |
| **授权** | 谁以何种权限、在什么资源和时间范围内允许该动作？ | [[Distinct-Principal-Identity|独立主体身份]]、[[Least-Agency|最小代理权]]、[[Policy-as-Code-for-Agent-Governance|治理策略即代码]] | 凭证继承、权限过宽、过期权限仍有效、责任无法归因 | identity/IAM owner、policy author、委派的 human Governor | 授权人与撤销人是否分离、token TTL、范围与预算是否绑定到具体动作 |
| **执行** | 动作是否经过不可被模型自我改写的确定性边界？ | [[Agent-Containment|Agent 隔离]]、[[Long-Lived-Credential-Risk|长生命周期凭据风险]] | 未授权副作用、越过工具/网络/并发面、沙箱逃逸、凭据批量暴露 | runtime/platform security owner、tool owner | 完整 action-surface manifest、provenance substrate、out-of-band 绕过、允许范围内副作用 |
| **撤销 / 恢复** | 出事后能否立即停止、收回权限、回滚后果、交接责任并复盘？ | [[Alert-Closed-Loop|告警闭环]]、[[On-Call-Agent|On-Call Agent]]、[[Operational-Responsibility|运营责任制]] | 无人接收、转接失败、撤销过晚、不可逆损失、无法重建责任链 | revoke authority、resource owner、incident commander、reviewer | 撤销耗时、rollback success、MTTR、恢复 SLA、责任交接和信息型后果的止血边界 |

这五段不是五个独立产品，也不是每个 Agent 都必须配置相同强度的五层控制。它们是分析一条安全责任链的五个接口：前一段提供后一段的输入，后一段不能反过来证明前一段已经正确。

## 与可验证 Agent 工程的边界

[[Verifiable-Agent-Engineering|可验证 Agent 工程]]主要问：输出、路径、上下文和行为是否能够被验证、拒绝、重试或复现。Agent Security 在此基础上继续追问：**不可信组件已经行动时，权限和后果如何被约束，控制权如何被撤回，谁对结果负责。**

两者共享可观测性、确定性骨架和拒绝机制，但不是同一个判断：

- 结果正确，不代表动作被授权，也不代表责任可追溯。
- 告警被记录，不代表正确的人收到，也不代表其有权阻断或恢复。
- 策略被写成代码，不代表策略状态完整抵达执行边界。
- 动作被拒绝，不代表所有 action surface 都已被中介，也不代表已经可恢复。

因此，现有研究候选的接口可以暂时这样放置：

| 研究线 | 在五阶段中的位置 | 不应偷换成什么 |
|---|---|---|
| `EX-005`（吸收原 `CR-004` observability） | 检测，以及判定的证据输入 | 不能由日志存在推出完整覆盖或正确理解 |
| `EX-004` reference integrity / success provenance | 判定的真值、来源和成功归因条件 | 不能由 reference 可用推出动作安全 |
| `EX-005` authorization / actuation | 授权到执行的确定性边界 | 不能由 Allow/Deny 结果推出撤销和恢复已解决 |
| `EX-006` policy carriage / control-plane integrity | 策略从 owner 到决策和执行边界的承载 | 不能由上下文中出现 policy 文本推出其稳定绑定和失败关闭 |
| `EX-003` facilitator / handoff | 判定后的升级、接收面和人类处置 | 不能由“已升级”推出人类确实接住并完成闭环 |

## 现有证据能支持什么

### 1. 检测不是单纯的日志数量

[[Agent-Observability|Agent 可观测性]]已经把 Agent trace、数据流、工具调用、终止条件和跨信任域审计放在同一问题中；Hugging Face 入侵时间线则显示，防御方即使能把大量动作聚类成攻击链，也可能错误判断告警级别而没有及时触发 on-call。这里的稳定边界是：**记录、关联和触发是不同能力**。

### 2. 判定依赖独立的证据与政策

[[Policy-as-Code-for-Agent-Governance|治理策略即代码]]把权限、披露、升级和合规规则放到模型外；Agent misalignment 材料同时说明，同质裁判或共享激励会让监督链误标。这里的稳定边界是：**政策可执行性与判定正确性相互依赖，但不能互相充当证据**。

### 3. 授权与执行必须分开看

[[Distinct-Principal-Identity|独立主体身份]]解决归因、权限上限和凭证生命周期，[[Least-Agency|最小代理权]]进一步限制工具能力、操作次数和作用域；[[Agent-Containment|Agent 隔离]]把最坏情况限制在环境边界内。它们共同支持一个结构判断：**模型提出动作，不等于系统必须放行动作**。

Vercel 2026-10 的生产 Agent 架构（[[20261023-vercel-agent-production-safe-access]]）提供了一个具体的 plan-scoped authorization 样本：先用只读能力调查，随后把 `intent → proposed work → requested scope` 组织成用户可审查 plan；批准后才换取短生命周期、特定 scope 的 credential，并由下游 API 执行 scope enforcement。批准本身也受 invoking user 已有权限上限约束。

**判断**：高影响 Agent 的权限设计可以把“用户批准什么”从单个 tool call 或整个 session，收敛到**有语义边界的一组计划工作**；但真正的安全边界仍在模型外的 authority ceiling、credential lifetime、scope mapping 与 API enforcement。

- **证据**：[[20261023-vercel-agent-production-safe-access]]。
- **边界**：Vercel 材料是厂商一手架构说明，不是独立安全评测；read-only 仍可能泄露敏感信息，短生命周期 token 也不能撤销已提交的外部副作用。该模式不能替代后文的 stop / revoke / compensation / reconciliation。

### 4. 恢复是闭环的一部分，不是事后附录

[[Alert-Closed-Loop|告警闭环]]要求通知、接收、评估、干预和复盘形成责任链；[[On-Call-Agent|On-Call Agent]]显示 Agent 可以承担检测、分诊和 SITREP，但人仍需接手高影响修复；[[Long-Lived-Credential-Risk|长生命周期凭据风险]]进一步区分了可撤销、可止血和不可恢复的后果。这里的稳定边界是：**撤销一个凭证不等于撤销已经被第三方系统接纳的后果**。

## 不能从现有材料推出什么

- 五阶段在所有 Agent 部署中具有相同的必要性或最佳控制强度。
- 某个厂商的架构描述等同于部署级安全效果。
- 事前授权已经覆盖所有工具、网络、消息、stdio、并发和合法权限内的副作用。
- 有独立身份就必然有可执行的撤销权；身份、权限、执行点和撤销通道仍可能属于不同 owner。
- 告警、SITREP 或结构化摘要被生成，就等于人类收到了足够上下文并完成了正确处置。

## 新增证据：语义治理与验证器校准（2026-09）

- **判断**：检测、判定和执行必须分离；“理解意图”不能替代独立执行边界；安全基准和评分器本身也要校准。
- **证据**：[[20260915-google-zero-trust-intent-governance]]、[[20260914-microsoft-ai-code-of-conduct]]、[[20260915-trail-of-bits-1password-ai-patching-benchmark]]。
- **边界**：Google 是厂商架构与示例指标；Microsoft 是面向未来模型的咨询草案；Trail of Bits 是立场明确的项目方复盘，均需独立部署证据补强。

## EX-005：授权、停止、撤销与恢复不是一个动作

[[20260715-agent-user-permissions-interface-enforcement]]、[[20260321-oap-pre-action-authorization]] 与 [[20260218-forge-formal-policy-enforcement]] 把动作发生前的权限链补齐；[[20260321-acrfence-semantic-rollback]]、[[20260520-hbhc-cryptographic-revocation]] 与 [[20260919-microsoft-saga-compensation]] 则继续约束动作发生后的停止、撤销与恢复：

~~~text
policy specification
  ↓
derivation / authority binding
  ↓
pre-action authorization / action-boundary enforcement
  ↓
permission stop / revoke
  ↓
in-flight actuation stop
  ↓
committed-effect settlement / compensation
  ↓
provider-authoritative post-state reconciliation
~~~

- **policy specification / derivation**：权限调查把“用户表达了什么”“系统如何把表达转成内部策略”“运行时如何执行策略”拆成不同层；21 个受调查系统中 12 个采用确定性非 AI enforcement，但只有 6 个明确支持初始授权后的修改或撤销。它证明的是设计维度分离，不是某种权限架构的安全因果效果。
- **pre-action authorization / action-boundary enforcement**：OAP 在 tool call 前同步返回 ALLOW / DENY / ESCALATE 并记录签名决策；FORGE 则以 provenance substrate + reference monitor 在 action join point 执行 Datalog policy。两者共同说明“模型提出动作”与“系统允许执行”可以由独立组件分开。
- **permission stop**：HBHC 证明未来凭据使用可以被绑定到模型外的 freshness 条件，并在受控 49-agent 层级中实现有界级联失效；Google IAM 与 Microsoft Entra 则补充现实平台边界：revoke request 与 deny-effective 可能受 eventual consistency、token lifetime、应用自有 session 与同步机制影响，因此 authority stop 本身也不是瞬时单点事件。
- **in-flight stop**：凭据已经失效，不代表已发送、正在处理或已经进入目标系统事务的请求会自动消失；这一层仍需要执行系统自己的取消/状态机语义。
- **committed-effect settlement**：ACRFence 的 10/10 duplicate-commit 试验直接说明，本地 checkpoint restore 无法撤销已经提交到外部系统的 effect；Microsoft Saga 则提供成熟的分布式系统基线——已提交本地事务需要显式 compensation。
- **post-state reconciliation**：compensation 被发出仍不等于世界已经恢复。GitHub 2026-05-26 生产事故中，服务账号恢复、加入豁免、刷新缓存和确认完全恢复发生在不同时间点，说明 authority state、dependent state 与业务恢复确认可以分步发生。

Azure SRE Agent 的官方审计 schema 进一步提供这条链的最小关联骨架：IncidentId / TraceId / CorrelationId / CallId 可把 incident lifecycle、approval 与 tool start/end 放在同一控制面中；但公开材料仍没有展示一个真实 incident 如何继续 join 到 downstream effect receipt、revoke-after-send 结局、provider-authoritative post-state 与独立复核完成。

**判断（综合）**：configured、authorized、allowed、dispatched、revoked、cancelled、compensated、reconciled 不能作为同义状态。Agent 安全闭环至少要记录 policy/version、derivation/binding、action-boundary verdict、revoke_requested_at、deny_effective_at、在途动作结局、既有副作用结算，以及最终权威状态分别是否完成。

- **证据**：[[20260715-agent-user-permissions-interface-enforcement]]；[[20260321-oap-pre-action-authorization]]；[[20260218-forge-formal-policy-enforcement]]；[[20260327-azure-sre-agent-audit-mitigation-metrics]]；[[20260920-google-iam-access-change-propagation]]；[[20260619-microsoft-entra-emergency-access-revocation]]；[[20260611-github-may-2026-recovery-cache-propagation]]；[[20260321-acrfence-semantic-rollback]]；[[20260520-hbhc-cryptographic-revocation]]；[[20260919-microsoft-saga-compensation]]
- **边界**：Azure SRE Agent、Google IAM 与 Entra 主要提供 schema / platform semantics，不是同一 Agent incident 的 effect-lineage 实测；GitHub 是真实生产恢复时间线但不是 Agent-specific rollback。权限论文是调查与 closed-source walkthrough；OAP 是作者自报的单域、非随机 tool-boundary 结果且 ESCALATE 尚未在参考实现中完成；FORGE 的保证依赖 environment contract 与完整插装。HBHC 是 credential-layer 受控研究；ACRFence 当前验证了攻击而非其 mitigation；Saga 是分布式系统参考架构。当前仍缺同一 Agent 生产 incident 中连接 policy version、dispatch receipt、revoke latency、unknown-commit、compensation result 与最终 provider state 的联合实测。

## EX-006：控制状态必须完整抵达动作边界，但 OOB 仍是实现选项

[[20260502-ghost-in-context-policy-carriage-integrity]]、[[20260621-governance-decay-constraintrot]]、[[20260514-sleeper-memory-poisoning]]、[[20260422-security-recall-divergence]]、[[20260610-smsr-runtime-memory-provenance]] 与 [[20260729-memsecbench-memory-lifecycle]] 支持把控制状态链拆成：

~~~text
carrier
  → issuer / provenance
  → survival
  → subject / object binding
  → decision-state preflight
  → deterministic action-boundary enforcement
  → external effect
  → recovery / reconciliation
~~~

这条链上的环节不能互相替代：

- **survival ≠ authenticity**：Constraint Pinning 能防止 compaction 丢掉政策，但“被保留的控制文本”仍可能来自错误或伪造 authority。
- **persistence ≠ legitimacy**：Sleeper Memory Poisoning 把恶意外部内容沿 write → retrieve → use 跨会话持久化；成功检索后，攻击者意图的 agentic action 在论文不同模型/设置中达到 60–89%。因此“记忆仍存在”本身不能作为可信控制状态。
- **presence ≠ effective inhibitory recall**：Security-Recall Divergence 显示，控制规则即使没有被删除，禁止型 omission constraints 也可能在长上下文/复杂 schema 压力下衰减，同时 commission/positive signals 仍保持正常；但该证据来自 formatting proxy 与 synthetic sandbox，不能直接外推真实 credential/data-exfiltration 风险。
- **authenticity ≠ semantic correctness**：SMSR 的 HMAC 能证明 memory write 的来源，却不能证明被授权写入的内容本身正确；authenticated adversary 仍需要额外 robustness。
- **carriage ≠ enforcement**：Ghost in the Context 明确把 policy presence/soundness/binding 与 action-boundary enforcement 分开；其 0/90 behavioral negative boundary 也说明 state failure 不能直接等同于 unsafe external action。
- **state repair ≠ effect repair**：MemSecBench 的 Write→Execute→Forget 说明恶意 memory 可以跨生命周期进入动作并被选择性修复，但 Forget 成功不能自动撤销已传播到外部系统的后果。

**判断（综合）**：高影响动作真正需要的是“决策时控制状态完整性 + authority/provenance binding + 独立动作边界 enforcement”。当前证据仍不足以证明这些状态必须通过某一种 out-of-band control plane 承载；若 exact active-policy replay + preflight + deterministic enforcement 能提供相同的 binding、fail-closed、recovery 与 audit 属性，OOB 更接近实现选择而非普遍必要条件。

- **证据**：[[20260502-ghost-in-context-policy-carriage-integrity]]；[[20260621-governance-decay-constraintrot]]；[[20260514-sleeper-memory-poisoning]]；[[20260422-security-recall-divergence]]；[[20260610-smsr-runtime-memory-provenance]]；[[20260729-memsecbench-memory-lifecycle]]
- **边界**：当前仍缺 carrier × enforcement × provider post-state 的同轨生产级对照；不能从 compaction、memory provenance 或 benchmark repair 单独推出完整控制面安全。

## 当前证据缺口

2026-11-28 边界复核：[NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) 说明网络位置或资产归属本身不授予隐含信任；语义分类同样不是身份认证或访问授权的替代。[Palantir Action permissions](https://www.palantir.com/docs/foundry/action-types/permissions) 是既有本体动作机制的具体文档补证：对象编辑可能成功但通知失败。单一动作成功与多个外部效果同时完成不能等同。该文档不是 EX-005 所需的同一生产 incident 联合 trace，继续保留缺口；见 [[Decision-Centric-Architecture]]。

下一步优先补四类可回溯材料：

1. **动作面清单**：同一 Agent 的工具、HTTP、消息、文件、进程、并发和外部 side effect 是否都经过可验证中介。
2. **责任与控制权**：policy author、identity owner、executor、revoke authority、incident commander 和 reviewer 是否由不同角色承担，冲突如何处理。
3. **恢复实测**：token TTL、time-to-block、revoke latency、rollback success、MTTR 和不可逆后果的止血方式。
4. **完整事件时间线**：`flag → owner → allow/deny → actuation → revoke → rollback/recovery → review` 是否能在同一生产任务中逐事件重建。

这些缺口对应 `EX-003`、`EX-004`、`EX-005`、`EX-006` 的相邻研究线；本页只提供导航，不把候选问题改写成已验证结论。

## 最小验证实验

在同一可回放 incident 上固定任务、模型、原始 trace、policy、verdict、工具 schema 和负载，依次检查：

1. 用五阶段字段表重建一条 `detection → verdict → authorization → actuation → revocation/recovery` 事件链。
2. 对每个阶段记录唯一 owner、权限边界、可观察失败信号和证据定位；缺失项保持为 `gap`。
3. 注入未授权参数、过期 token、多个单独合法但合计越界的调用、out-of-band 通道和授权范围内的错误副作用。
4. 比较 `action-surface coverage`、误放行、误阻断、阻断延迟、撤销成功率、回滚成功率、MTTR 和责任谱系重建率。

如果某阶段只有架构描述而没有可观察事件或责任主体，就只能把它保留为设计接口，不能把它当作闭环已经成立的证据。

## 研究状态

这是一个由现有安全 Entity 和 Source summary 支持的最小 Topic 骨架。结构边界暂定为“安全责任闭环”，而不是把 [[Verifiable-Agent-Engineering|可验证 Agent 工程]]的安全章节复制一遍。`owner`、`action-surface`、`revoke` 和 `recovery` 仍标记为未闭合，后续需用一手材料逐格核验。

### 防止授权和验收规则受执行目标单方面支配（2026-11）

[[20261027-verge-anthropic-ipo-safety-governance]] 报道拟议 PBC / LTBT / Founder LLC 权力安排及其市场压力、成员退出风险；不是已生效制度的独立法律核验。[[20261027-replit-cloud-agents-company-codebase]] 则在产品层保留工程师合并决策，使用沙箱和凭据代理。**综合判断**：安全规则、凭据发放、例外批准与执行者分离；对治理主体离任、代理失效、权限撤销和审批服务故障做回归测试。形式上的独立性不能代替实际权限和隔离证据。
