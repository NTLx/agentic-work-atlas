---
type: entity
title: "Agent Containment"
aliases:
  - Agent Containment
  - Agent 遏制
  - Agent 隔离
  - Blast Radius Control
definition: "通过执行环境、资源授权、身份凭据与网络边界约束Agent实际可达能力并限制潜在损害；环境控制与模型行为防御互补，隔离保证依赖完整实现及验证。"
created: 2026-05-27
updated: 2026-12-28
tags:
  - agent-security
  - architecture
  - containment
  - infrastructure
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Agent-Harness]]"
  - "[[Verifiability]]"
  - "[[Security-Hardening-Phase]]"
  - "[[Harness-Engineering]]"
  - "[[Least-Agency]]"
  - "[[Model-Safety-Divergence]]"
  - "[[Emergence-World]]"
  - "[[Agent-Failure-Causal-Chain]]"
  - "[[Agent-Traps]]"
  - "[[Agent-Perception-Gap]]"
  - "[[Rogue-AI-Agent]]"
  - "[[Long-Lived-Credential-Risk]]"
source_raw:
  - "[[20261128-x-mustafa-suleyman-ai-containment-10-practical-steps]]"
  - "[[20261125-addy-osmani-claude-ship-guide]]"
  - "[[20261118-openai-inside-codex-sandbox]]"
  - "[[20261118-openai-managing-frontier-ai-risk]]"
  - "[[How we contain Claude across products]]"
  - "[[20260518-zero-trust-for-ai-agents]]"
  - "[[Using LLMs to secure source code]]"
  - "[[20260528-ai-model-simulation]]"
  - "[[20261027-latent-space-anthropic-brain-hands]]"
---

# Agent Containment（Agent 隔离与遏制）

## 本地 PR Watch 的传递执行权限（2026-11）

[[20261125-addy-osmani-claude-ship-guide]]（Only run the watch on repos you trust）指出本地 watch 以用户身份合入 base branch 并运行测试等仓库程序，仓库写入者可间接影响本机执行；顶层 git/gh 限制不覆盖子进程、凭据滥用与 auto-merge。官方 [/ship 文档](https://code.claude.com/docs/en/ship-command) 确认无人值守 git 操作可不运行仓库 hooks，部分内部操作在普通 sandbox/hook 检查之外。按实际执行身份及资源权限评估 blast radius，隔离不可信测试、工作区、凭据与网络；将关键检查置于受保护 CI 和分支规则。机器人评论属于待核实输入，非授权；本地与云端 Steward 不共用信任假设。未实际验证产品沙箱。

> [!definition] 定义
> 通过执行环境、资源授权、身份凭据与网络边界约束Agent实际可达能力并限制潜在损害。与模型行为引导、检测和响应互补；约束只覆盖其实际控制的路径，不保证零事故。

## 关键数据点

- [[How we contain Claude across products]]：2026-11-28回查[Anthropic原文](https://www.anthropic.com/research/how-we-contain-claude)（网页published 2026-05-25，本地Raw为05-27），区分用户误用、模型误行为、外部攻击，以及环境、模型、外部内容三类防御对象；非一一对应关系。93%权限提示被批准为产品遥测，84%提示减少为OS sandbox部署自报，不是事故率或因果识别；经验用户自动审批约2倍且更常中断是观察关联。
- [Auto mode技术说明](https://www.anthropic.com/research/claude-code-auto-mode)（2026-03-25，Results）三套不同样本：10000内部工具调用，52真实过度行动，1000合成数据外传。全pipeline分别报告0.4% FPR、17% FNR、5.7% FNR；83%是第二套的召回近似值，不是总体危险动作拦截率。详见[[Auto-Mode]]。未复算或复现。
- 原文转述Opus 4.7 Gray Swan基准单次约0.1%、100次适应性尝试约5–6%；本轮未核底层system card及评测条件，不用作生产风险概率。内部红队同一直接注入提示25次重试中24次外传成功；非25次独立员工钓鱼或不作为测验。
- 历史案例包括授权前加载配置执行、直接注入、允许域名上的未授权外传、VM与宿主EDR之间的可见性缺口。作者称成熟隔离组件在所述案例中可靠，定制代理及外围逻辑出现漏洞；不能保证成熟组件无漏洞或自建必然较弱。

## 隔离模式与实际信任边界

| 历史产品案例（2026-05） | 主要隔离 | 必须额外确认 |
|---|---|---|
| claude.ai代码执行 | 服务端临时gVisor容器 | 租户、内部服务、连接器与网络权限 |
| Claude Code | OS sandbox（macOS Seatbelt/Linux bubblewrap）及审批 | 原文描述允许读取、工作区内写入、默认禁止网络；实际例外、读取范围及宿主工具需验证 |
| Claude Cowork | 本地VM约束代码执行、指定目录挂载 | 已由full-VM改为host-mode：Agent loop及本地MCP server在VM外；挂载权限、连接器、宿主进程和代理另行评估 |

- 这些是历史架构描述而非当前产品配置说明。用户专业程度、数据/操作风险、可恢复性、合规及可用性共同决定隔离方式；开发者能理解命令不等于人工审批充分。
- Cowork原文描述read-only/read-write/read-write-no-delete挂载模式、会话范围token和可独立撤销；不推出全部数据/连接器都受VM控制。域名准入不等于授权特定API操作或目标账户；应验证服务、主体、方法、资源和数据用途。日志导出不是实时EDR等价物。

## Brain / Hands 分离

[[20261027-latent-space-anthropic-brain-hands]]（编译定位1:03:28–1:07:50）描述durable harness/state、临时执行sandbox、独立credential vault及受控egress代理。模型看到placeholder，凭据由代理按授权使用；训练环境与生产环境的实际授权和结果必须区分（06:26–07:31；1:08:50–1:10:55）。本轮仅回读编译相关段落，未恢复访谈全文。

按实际威胁选择逻辑隔离：推理/状态、执行、身份凭据、网络出口。不同职责不必对应四个独立服务；凭据代理本身也需最小权限、请求绑定、撤销、审计与故障隔离。短期token及代理不是无条件防泄漏保证。

## Codex：声明式权限与实际执行边界（2026-11）

[[20261118-openai-inside-codex-sandbox]] 描述统一 permission profile 与 OS-specific enforcement 的分离，harness 才能裁决命令权限。工作区默认的广泛读取与宿主再执行可能留下风险；域名策略依赖代理与真实出口约束同时有效。stdio MCP Server 启动并不自动继承命令沙箱，须独立验证该 Server 的进程、凭据、工具、远端资源和副作用。

macOS Seatbelt、Linux bubblewrap/seccomp 与 Windows 兼容设备上的 MXC 是文章所述实现，Windows 正处于迁移阶段。不同平台的本地资源访问、路径和动态匹配规则存在差异，Linux/MXC deny glob 启动时展开也不保证新文件动态覆盖。统一 API 不等价于统一隔离证明。按实际版本、正常任务、拒绝路径、独立工具入口和异常状态验收；不要用配置声明或 Git diff 代替效果证据。未运行实机安全测试。

[[20261118-openai-managing-frontier-ai-risk]] 的四层防护和生命周期分阶段准入表明，限制资源访问与对齐、动作阻断、监控响应是不同控制层。Control Room 的外部推理停止为任务内退出提供独立约束，但模型输出停止不自动撤销外部效果。详见 [[Agent-Security]]。

## Suleyman：十项 AI Containment 工程措施（2026-11）

[[20261128-x-mustafa-suleyman-ai-containment-10-practical-steps]] 将 containment 组织为三层：Seal the box（形式化执行边界、运行身份、追加式审计、统一信息出口）；Watch the box（外部监控只收紧权限、独立校准监控器）；Open and verify（公开规格与 BOM、硬件计算证明、规格治理、红队逃逸演练）。

**关键增量**：
- containment 应覆盖 OS、hypervisor、文件、网络、遥测、模型输出和管理面；不能只把网络代理当作完整边界。
- 运行身份绑定模型、代码、配置、工具和数据。任一关键组件改变，旧 attestation 与授权应失效并重新验证；启动时通过不代表持续可信。
- 监控器应具备单向权限：可告警、拒绝、撤销或停止，不得向模型授予权限；关键任务在监控信号失联时可 fail-closed，重启由授权人负责。
- 日志不可篡改不等于日志完整或真实；硬件 attestation 证明被测量的运行状态，不证明行为安全或规格正确。
- 形式化证明仅对明确规格、假设和可信计算基成立；治理目标仍需人类确定。红队未发现逃逸不等于不存在逃逸路径。

**本库综合**：将 containment 验收拆为四种独立结果：拒绝未来新调用、停止既有在途操作、核实/收敛已产生的外部副作用、经授权恢复运行。不要把撤销凭据或控制面返回成功当作完整 containment。与 [[Agent-Verification]]、[[Least-Agency]]、[[Verifiability]] 关联。

## 刹车、遗漏与恢复

- 静态最小授权限制可达范围；运行时检测、暂停、撤销、限速或隔离缩小进一步影响；恢复须核实状态、未决副作用、权限及恢复条件。二者可能互补但不可假定任何一方必然兜住另一方，尤其是已发生的不可逆影响。
- 不作为与过度行动分别用任务义务/终态检查和权限/副作用检查；结构化日志是候选证据，不证明履责或诚实。有效的外部验证可以是自动规则、测试、独立审查或实际状态回读；按风险保留责任owner及必要人工升级，而非每一步必须有人实时审批。
- 退出条件需有版本、权限约束、变更审计及异常恢复；自动化不能消除人为或软件操纵。以故障注入验证控制失效、误报、漏报及恢复。旧圆桌综合的三层必需、固定因果链、数学乘积归零、无感知即消除博弈、未经核实的Meta事件归因等不作为事实；历史讨论可回溯Git。

## 外部安全标准与指南

- 2026-11-28核[OWASP ACS官方资源](https://genai.owasp.org/resource/agent-control-standard-acs/)（2026-09-01）与[Agentic Applications Top 10](https://genai.owasp.org/top-10-for-agentic-applications-2026/) HTML：ACS已由OWASP项目列为开放控制规范，聚焦middleware hooks与运行时策略；不再沿用8月路线图当作当前事实。未审仓库实现、版本覆盖、adoption或认证；指南不是部署安全证明。
- [[20260518-zero-trust-for-ai-agents]] 的最小能力与完整中介可用于设计；[[Using LLMs to secure source code]] 涉及隔离验证；[[20260528-ai-model-simulation]] 的玩具社会模拟不验证真实隔离或模型安全排名。本轮仅读相关编译，未重新验证后两者原始研究。

## 前提与局限性

- 以威胁模型和资源清单明确可达权限、共享状态、外部API、累计副作用和不可逆损害，测试正常路径、拒绝路径及故障条件。读权限同样可能导致泄露；限制单次操作不等于限制累计影响。
- 风险和成本需同时评估；沙箱、代理、人工审批、分类器和日志各有盲区。验证实现而非名称，不宣称无风险。未实际测试任一产品、重跑论文或新增Raw。

## 关联概念

- [[Agent-Harness]]、[[Harness-Engineering]]、[[Security-Hardening-Phase]] — 运行时和安全工程。
- [[Least-Agency]]、[[Long-Lived-Credential-Risk]]、[[Rogue-AI-Agent]] — 授权和暴露范围。
- [[Verifiability]]、[[Agent-Failure-Causal-Chain]]、[[Agent-Traps]]、[[Agent-Perception-Gap]] — 验收与失败分析。
- [[Model-Safety-Divergence]]、[[Emergence-World]] — 实验场景及外推限制。
