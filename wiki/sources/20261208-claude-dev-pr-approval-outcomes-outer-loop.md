---
type: source-summary
title: "Our PRs doubled every 45 days. Here's how code review kept up."
canonical_url: "https://claude.dev/blog/our-prs-doubled-every-45-days/"
author: "Mohamed Hegazy (Anthropic Member of Technical Staff)"
published: 2026-12-08
created: 2026-12-30
updated: 2026-12-30
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - code-review
  - engineering-management
  - agent-evaluation
  - governance
  - software-delivery
source_locator:
  - "Earlier this year, we had a problem / Fig A：PR throughput 2026-06-01 至 11-15，7/27 周缺失"
  - "Making PR approval tunable：Claude Approvals、分类器/确定性策略、是否需要重新审批"
  - "Identifying safe changes by looking at outcomes：12 个月 incidents/public issues/reverts/fix-forwards/failed canary"
  - "Getting Code Review to where green means something / Fig B：接近 80% 的事故召回；轮次、落地时长变化"
  - "Deciding what needs human review / Fig C：风险分类；human involvement 的 0/1/2 分层及分母定义"
  - "From one to zero：关键风险、设计重构与人工信任"
  - "The outer loop: checking that quality holds / Fig D–E：日常反馈、2026-06 至 10 revert/1,000 merged 及数量"
  - "Letting teams write their own policies：默认策略与局部/嵌套 override，risk/invariant/decision/break-glass"
  - "From approval to merge：PR Steward 修冲突/失败测试，不批准、不合并"
  - "Focusing on developer experience as an empirical problem：Web 端三个时间窗口中位值；协同改进而非单一归因"
---

# Anthropic：PR 数量指数增长后，怎样让代码审查保持质量与吞吐

> [!info] 来源身份与研究范围
> Anthropic 工程师 **Mohamed Hegazy**，2026-12-08 [claude.dev 官方文章](https://claude.dev/blog/our-prs-doubled-every-45-days/)；保存的是该页提供的 [官方 Markdown](https://claude.dev/blog/our-prs-doubled-every-45-days.md) 完整主体，含全部主要章节、原文表格、图形的文字说明与图注，私有 R2 raw_state=full；没有归档独立图片字节。文章是厂商内部 **before/after 观察与自报**，不是具有随机对照、预注册、完整原始 PR/事故数据或独立审计的因果研究。涉及 “Claude Approvals / Code Review / PR Steward” 的商业产品推广语境；分别核对其技术描述、测量分母和外推边界。

## 1. 业务问题不是“缺一个 AI Reviewer”，而是生成速率超过可承受审批能力

作者覆盖 **Claude Code CLI 与 Claude Web/Desktop/Mobile app** 的内部仓库。标题称 PR 约每 45 天翻倍；Fig A 报告周 merged changes 从 2026-06 第一周 **3,099** 到 11 月 9 日当周 **38,876**，约 **12.54 倍**，但 7 月 27 日周不完整、图中遗漏。不能混用“每 45 天翻倍”“6–10 月 7 倍”“23 周合并 12 倍”这三个不同窗口和分母。

旧的两种响应都是瓶颈转移：Slack stamp channels 互相敲批准导致人审被形式化；另一类团队坚持逐条审查，产生数周积压。作者指出，仅部署 AI Reviewer，如果每个 PR 仍需人工签署，**可用吞吐上界仍受人审容量限制**。

文章引用 [Harvard 对 655 家企业的研究（PDF）](https://fion.ac/jellyfish.pdf)，称 Coding Agent 使 PR 增多而提交到批准延迟上升，79% 公司已部署 AI Code Review。**这是文章对外部研究的转述，未在本次单篇剪藏范围内复核原研究方法**，不能把 79% 视为全球公司代表性比率，也不作为 Anthropic 自身部署前后的独立对照。

## 2. 三种产品在交付路径上担任不同角色

| 原文模块 | 核心责任 | 不能擅自等同的权限 |
|---|---|---|
| **Code Review** | 从代码和上下文识别真实重要缺陷；调试 grader/降低误报和冗余反馈 | 发现潜在 Bug ≠ 允许部署/批准 |
| **Claude Approvals** | 确定性策略系统使用多种检查和分类器信号，决定需何种审批（人、代码审查或其他信号）；支持政策按范围覆写 | “确定性”是策略聚合，不表示模型分类器的风险判断本质确定、零误判 |
| **PR Steward** | 已批准之后持续修合并冲突与测试失败，协调 main 恢复和分支更新 | **作者明确说不能由 Steward 自己批准或合并**；当前 HEAD 的检查与实际资源端分支规则仍要有效 |

这与 [[20261125-addy-osmani-claude-ship-guide]]、[[Agent-PR-Review]] 的既有三个角色一致；本文增量是**自报的审批削减效果、质量反馈数据、可撤回的风险分层，以及组织/产品设计迭代顺序**，不是再次为工具名称单独建立 Entity。

### Approvals：只在意图/风险范围变化时重审

“Making PR approval tunable” 说明团队原先多个 GitHub bots/workflows 互相叠加，令开发者和 DevEx 难以理解最终门槛，因此将信号聚合到策略。分类器不仅判断“碰到敏感文件”，还判断**对文件做了哪一种变更**。初期每次修正推送都可能触发重复人工批准，后来只有发现 PR **intent/shape 改变到需要重新审批**才要求再次审查，前提是后续变更确实符合已批准的修改建议且**没有扩大风险或作用域**。

**本库工程补充**：批准可以按业务风险范围复用，但**测试、检查、审查与最终合并所绑定的精确 SHA 仍需保持有效**。不能把“复用审批”误读为“之后任何 push 都免复核”，尤其 CI/权限/文件树/依赖变化应独立校验。分类器输出不能替代资源端保护规则；判定代码与策略由受保护分支/组织 owner 控制，不能让被审 PR 自行修改放行规则。

## 3. 从“Review 评论”转向真正出过事故的 Outcome Dataset

作者称原先用 review comments 当标签，发现主观、稀疏且不完全，因而收集过去 **12 个月**的：
- 影响用户的 incidents，追溯导致的变更；
- 用户 GitHub 报告的高关注公开问题；
- 所有 revert；
- fix-forward（对先前回归修补）；
- CLI Canary release 无法晋升 stable 的失败及阻断变更。

再用这套事故/outcome 数据建评测集，优化 AI Reviewer，使绿色检测尽可能意味着真实低风险。作者称到 **2026-09 底**，Code Review 命中其自建 Evals 中**接近 80% 的真实事故**，但没提供测试实例数、confidence interval、严重度分布、独立 held-out 具体表现、每单误报和漏洞风险，不能称为“任意 PR 80% 无 Bug”或把绿色直译为无缺陷概率；80% 更接近**特定已知事故集上的召回**。

**数据集偏差与交叉边界**：incident/revert/fix-forward 同一代码错误可能在多表重复出现；没有记录或静默修复的严重问题可能缺失，影响曝光需时且生产/用户使用量变化会改变观测概率。已合并/已发现的错误是有选择的监督信号，不能覆盖潜在安全漏洞。历史事故需要恢复当时仓库/授权、避免未来版本泄漏；未发生事故的“安全”样本也有未暴露风险。原文称用历史案例和 held-out 分类器做过调参，不能推断所有组件都经严格相互独立的盲评。

## 4. 优化 Reviewer 是减小返工负担，不是让每次检查写更多内容

“Getting Code Review to where green means something” 和 Fig B 说明团队将 coding standards 写清楚，让 Claude 一开始就理解质量期望，同时调整 reviewer：
- 默认跳过 Draft PR；
- 报告**问题模式**而非每个重复实例；
- 优先重要、当前变更新引入的问题，不为细枝末节和已存在问题刷评论；
- 后续轮次主要关注新增变化，不随意重启已关闭问题。

Fig B 按周统计 merged PR 的**Review rounds P95** 与从 opened 到 merged 的**中位小时数**，2026-07-06 至 11-08；7 月 27 日周插值。官方 Markdown 的图形文字描述显示 rounds P95 峰值约 16，9 月底后在 6–8；中位落地时长随后接近 5–7 小时。这是**图形的文字描述而不是本次重算逐个 PR 数据**；不能把 P95 轮次与 median 时长混同为同一分位。少评审轮次未必意味着更少有效发现，需与质量/事故闭环同时评测。

## 5. 风险治理从 2 人、1 人逐步走向允许 0 人审查

最初复杂的 **multi-vector risk decision tree** 综合文件风险、通用风险、改动大小等，作者称 recall 尚可但 **precision 不足**（过多安全改动被判需要重审）。后来采取更简单的分类器：提供产品形态、危险区域和失败成本，由模型判断是否还需要人工；用历史案例/留出数据预先评测，再逐步上线。

实际分层：

| 类别 | 作者描述的人工参与 | 业务条件 |
|---|---|---|
| 高风险 | **2 humans** | 受影响产品与恢复难度、安全/合规或敏感路径 |
| 较低风险 | **1 human** | AI Reviewer、安全扫描、风险信号均绿；通常由发起人亲自看代码并点击 merge |
| 更低风险且政策允许 | **0 human approvals** | 先经 policy/classifiers 和质量监测支持；**不代表没有人创建、指定需求或监控** |

作者明确保留 Billing、user data、security、login、credentials 及合规强制的人工批准路径。Fig C 的精确定义是 **“one human or fewer = PR 作者 + 对最终 commit 批准的人”** 的统计范围，作者/批准人会影响口径。到 11 月初，三个产品域中 **96%** 的变化以一名或更少人类参与，约 **三分之一**无人工 review；**不意味着 96% 完全无人操作或 100% 全自动合并**。Fig C 的 7/27 周插值、11/04 CLI 迁仓、其后迁往 Approvals 尚未覆盖的另一个 code host，均使跨仓平台覆盖率/时间趋势比较存在结构断点。

**架构才是审批成本的长期杠杆**：CLI 启动路径在自动更新生效前崩溃成本高；若大量非关键组件在启动期间加载，其任何异常都能把普通改动升级为高风险。作者的解法是让启动路径只包含必须的最小组件，剩余组件在正常异常隔离下加载，从而**缩小真正高风险代码域**。这是比“更激进模型判断其他组件也安全”更可靠的系统性风险削减，值得迁移至 [[AI-Native-Engineering-Org]]、[[Policy-as-Code-for-Agent-Governance]]。

## 6. 日常 Outer Loop：免人审必须能够被真实故障推翻

作者的 **每 PR 内环** 是：

```text
PR/Change
  → Code Review + security scan + risk classifiers
  → protected approval policy
  → 2 humans / 1 human / 0 human approvals
  → merge / release (separate verifiable states)
```

**每日外环**：

```text
Production signals: incidents, reported bugs, reverts,
  blocked canary, availability, reliability
  → compare evaluation baselines
  → inspect regressions / false releases
  → refine risk classifiers and policy
  → evaluate against historical + held-out cases
  → govern the next PR's review requirement
```

外环不是对每一条过去变更自动判定因果，更不是认为自动改变 classifier 即可取消人类风险监督。**明确判定权限变更的 owner、版本和 rollback/kill switch** 是本库对制度落地的必要补强；文章公开的是内部循环的逻辑，并未证明异常回滚/误放行的时效与覆盖率。

### Fig E：质量指标与分母逐月检查

| 2026 月份 | Merged changes | Merged reverts / 1,000 merged changes |
|---|---:|---:|
| Jun | 13,362 | 4.9 |
| Jul | 13,098 | 3.6 |
| Aug | 30,527 | 2.5 |
| Sep | 58,235 | 1.6 |
| Oct | 100,788 | 1.6 |

**算术核对**：Jun→Oct 合并量 = 100,788/13,362 ≈ **7.54×**；revert per 1k = 1.6/4.9 ≈ **0.327×**，减少约 **67.3%**。这是观测相关性，**不是**“自动免人工审查使故障减少 67%”的因果结论。此比率仅统计 merged reverts；**fix-forwards 明确不计入 reverts**，轻重事故、沉默回滚、延迟发现、代码风险与团队组成也未统一控制。若按观察比率估算每月相关 revert 个数，须说明比率已四舍五入，不能反推精确回滚数量，亦不能用月总 PR 代替线上变更风险暴露。

作者另称过去三个月 **Claude Chat API availability 99.76%→99.988%，Claude Code API 99.82%→99.985%**，并明确很多团队共同改进，不能归于 Claude Approvals 单项。Available% 的监控窗口、区域/服务权重、SLO 定义未公开，不能与 PR 单项数据拼成一个控制实验。

## 7. Federated Policy：统一底线与局部专业判断分离

单一跨产品风险分类被证明对 CLI、桌面、API/Backend 太粗，过松/过严。后来架构是**组织级默认 policy + 产品/目录级 nested policy override**；团队能按本地 blast radius 自定义 Risk、Architecture Invariants、Decision Requires Human、Incident Break Glass 等分类器，但修改 policy/classifier 仍需受统一过程治理。

**本库综合**：
- 业务/安全不可越过的强制门槛放在更高层受保护范围；子策略在授权范围内收紧或精确调节**允许的风险**，不能借继承关系绕过强制批准。
- 把“是否需要人工判断”与“哪些可机器确定性检验”拆开，避免把分类模型概率判决伪装成强制权限规则。
- Incident break-glass（允许更快修复）需要身份、时间、具体授权操作、告警/留痕、事后复核和自动撤销；文章提到放宽常规规定，并非让事故期绕过所有安全保护。
- 应在产品本地建立**实际误放率/误拒率、关键事故、审查时长**指标；不同产品的风险成本不能仅靠文件路径或大模型主观打分通用化。

与 [[Policy-as-Code-for-Agent-Governance]] 的能力/治理分层相符；本文新增的是**权限风险圈可由良好的软件架构缩小**，而不是无限增设审批工作流。

## 8. PR Steward：Approval ≠ Ready to Merge ≠ Actual Merge

“From approval to merge” 介绍 PR Steward（当时 beta）：在完成 Approvals 后承担修 merge conflict、测试失败、更新过期分支等重复工作；若 main 本身出错，**等待主干恢复**，避免每条分支各自独立修复相同主干问题。原文明确 **Steward 设计为不自主 approve/merge**。它可以加速 “merge readiness”，但实际合并还应由 Git provider 的 branch protection/ruleset、最新提交检查和授权路径决定。

**区别**：
- Approval：风险/政策签署；
- Merge readiness：当前 SHA 的测试、冲突解决与受保护检查；
- Merge：真实受权限约束的 Git 变更；
- Deploy/release：构建和分发；
- Business outcome：用户能否使用、是否出故障。

这五种证据不能通过一个“任务完成”消息替代。原文没有给出 Steward 单体降低多少人时或降低多少事故的独立实验。

## 9. Developer Experience：测等待与交付，而非 PR 总量

作者给出 **claude.ai Web** 单产品的中位耗时变化：

| Median 指标 | 约三个月前 | 11 月初 | 减少 |
|---|---:|---:|---:|
| Waiting for approval | 5h | 2h | 60.0% |
| Landing to production | 11h | 4h | 63.6% |
| First push to production | 21h | 8h | 61.9% |

三个量是**不同起止时间定义的指标**，不能无条件相加或相减为工程师花费的人时。作者明确 continuous deployment、Code Review 和 Approvals 等多项同时改进；不能把“三段时间下降均由 Approvals 引起”当作实验结果。需要和生产后可靠性、人类认知负担及总验收成本一起观察，否则更快合并可能仅转移返工到 release/on-call。

## 10. 与 LLM WiKi 既有知识的关系

| 既有节点 | 本文独特增量 | 避免重复或过度推论 |
|---|---|---|
| [[Agent-PR-Review]] | 随风险将人工介入从 2→1→0 的证据门、历史真实事故数据、review rounds 优化及对审批复用的条件 | [[20261116-claude-code-team-verification]] 已讨论 commit-bound review 与真实历史事故 Evals，本篇不是首次提出评测 |
| [[Policy-as-Code-for-Agent-Governance]] | “确定性 policy + 有误差的模型分类器”分层，组织默认/目录级 override，关键风险由架构隔离降低范围 | 和 [[20261125-addy-osmani-claude-ship-guide]] 叙述相互依赖，同生态不视为独立复现 |
| [[AI-Native-Engineering-Org]] | 2026-06 至 10 合并量、每千变更 revert 率、生产可用性、Web 端具体开发者等待指标 | before/after 的共变不能证实因果，也不代表外部组织可复现 |
| [[Verifiable-Agent-Engineering]] | 逐 PR 内环 + 每日真实生产外环，**校正分类器所需的 incident/revert/fix-forward/canary** 证据链 | 业务事故归因、覆盖范围、误放行、撤销及时性仍需真实验证 |
| [[20261020-tessl-verifying-intent-not-code]] | 通过明晰的风险分类将“审查哪些 diff”升级为“哪些变更需要人工决策” | 低风险免 review 不代表判断意图与架构的责任自动消失 |

## 11. 风险、争议与待验证问题

1. **识别与暴露偏差**：已观察到的 incident/revert 与全部缺陷不相等；历史表现良好不证明未暴露新风险。新代码区/新模型/新 CI 需保守升级。
2. **门槛移动与分类器过拟合**：历史/held-out 的真实分离、各风险等级召回/误放/误拒与冷启动表现未完整公开；“接近 80%”属于有限可复核的厂商自报。
3. **统计口径发生变化**：2026-07-27 周缺失/插值、2026-11-04 CLI 迁仓、之后移往另一个尚未覆盖 Approvals 的代码平台；比较必须限定当前仓库覆盖和时间窗口。
4. **指标不能互代**：merged reverts / 1,000 与 incidents / case、服务 availability、CI pass、Review precision、P95 lead time、实际用户收益不是同一指标。
5. **治理不是分类器本身**：涉及账单、用户数据、认证、凭据、安全以及合规时的人工 gate 不应因一个“低风险”文本分类结果自动豁免，需由 Git provider/受保护组织策略独立强制。
6. **系统架构先于激进放权**：缩小 CLI 启动链之类的高风险代码边界，往往比在高危架构之上提高分类器放行概率更有实际价值。
7. **适合最小完整采纳**：先在历史变更上统计事故/返工/审批耗时，试点 advisory 分类器，再仅在客观低风险区域逐步简化审查；若团队尚无大量 PR backlog，直接部署整套审批引擎可能复杂度高于收益。

**综合结论**：高吞吐 Agent 开发的瓶颈不是 Reviewer 生成评论的能力，而是**生产风险判别、决策权分配、质量证据的持续更新以及开发者等待成本**。有用的框架是“每次变更做最少必要的人审 + 每天用真实生产结果挑战风险模型”，而不是简单把人审比例降到 0%。
