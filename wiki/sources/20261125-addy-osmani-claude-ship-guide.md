---
type: source-summary
title: "A practical guide to shipping with Claude Code"
canonical_url: "https://x.com/addyosmani/status/2125492213903978917"
raw_state: full
raw_storage: r2
created: 2026-12-15
updated: 2026-12-15
tags:
  - source-summary
  - agentic-engineering
  - verification
  - AI
evidence_level: medium
claim_type: mixed
source_locator:
  - "The post-PR process：Code Review、PR Steward、Claude Approvals"
  - "On your own PRs / Getting started today with /code-review：本地审查、effort 与回退"
  - "Run /ship for your next PR：提交、推送、创建 PR、审查与 watch"
  - "Letting Claude watch the PR / Only run the watch on repos you trust：身份、生命周期、权限与供应链"
  - "/steward for existing PRs / Claude escalates bigger calls to you：持续维护、停止与升级"
  - "In your repo：重复审查、验证及维护经验的固化"
  - "Across your team's PRs / Standardizing the post-PR process：试点、角色授权与分支保护"
  - "Configure your first approval policy：策略、advisory、override、seats 与费用"
  - "Monitoring and transitioning to enforcement：观察、误放行、强制人审及 required check"
  - "Things to try this week：责任归属及渐进采用"
---

# A practical guide to shipping with Claude Code

> [!info] 来源与证据
> Addy Osmani，Claude Code 团队经验与产品实践指南，2026-11-25。通过用户指定 X 标签读取完整可见文章，私有 R2 保留正文、代码示例文字、链接及 14 个正文图片引用；浏览器抽取的代码缩进不可靠，图像二进制及封面未捕获，不将 Raw 中的 YAML 示例视为可直接部署的配置。2026-12-15 另核查官方 [Claude Ship](https://code.claude.com/docs/en/claude-ship)、[/ship 与 /steward](https://code.claude.com/docs/en/ship-command)、[Approvals policy](https://code.claude.com/docs/en/approvals-policy)、[classifiers](https://code.claude.com/docs/en/approvals-classifiers) 和 [GitHub rules](https://code.claude.com/docs/en/approvals-github-rules)。文中产品状态以发表时为准，现行文档可能变化。本轮未运行命令、安装 GitHub App 或改变真实仓库权限。证据等级 medium：一手产品说明支持机制与配置语义，尚无独立效果评估、成本对照或事故统计。

## 1. 问题不是生成代码，而是持续交付中的注意力碎片化

原文开场与 The post-PR process：PR 打开后失败的 CI、审查反馈、合并冲突形成大量小而反复的任务，将开发者从当前工作中拉回旧任务。作者认为让 Agent 持续处理这些事项有助于减少上下文切换；这是个人经验，不是经测量的生产率或流畅体验增益。Claude Ship 将 post-PR 工作分成三类职能：

| 职能 | 工作 | 不能替代 |
|---|---|---|
| Code Review | 多角度发现问题，复核与分类，发布审查发现 | 独立测试、真实行为验收、授权 |
| PR Steward | 修复合理反馈、失败检查和冲突，报告修改及撤销方法 | 批准、合并决定、产品与架构争议 |
| Claude Approvals | 按团队策略与相关信号判断需要谁批准 | GitHub 资源端强制门禁、系统 owner |

发表时 Code Review GA，另两项 beta；团队服务需要适用组织方案及管理员设置，本地命令有不同运行条件。不能将 /ship 当成默认自动部署或自动获得合并权限的命令。审查与执行的角色分离不保证统计独立性：相同模型、共享上下文与共同错误假设仍可能造成相关失误。应保护验收判据、限制修改范围，并保留独立证据。

与 [[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]] 的风险分流实践及 [[20261120-runway-software-factory]] 的分站交付相连。前两份 Anthropic 材料属于同组织经验及其产品实现，不视为独立效果验证。

## 2. 本地工作流：预防后续返工，再委托持续维护

On your own PRs：作者推荐在推送前运行本地 /code-review；可指定审查力度、PR、应用发现或发布评论，较高 effort 可增加发现范围，也可能增加不确定发现及费用。云端 ultra 另有登录、费用和数据处理边界。背景修复未必能用 rewind 恢复，因此先确认版本和工作区。局部审查依据 CLAUDE.md，而团队云审查使用 REVIEW.md 的特定规则；不要假设所有 instruction 文件由所有 Agent 自动读取。

/ship 在适用条件下可收集待提交改动、提交、推送、创建 PR、审查与修复，并持续 watch，原文上限七天。/steward 只对已有 PR 做维护，不先运行一次审查。原文提醒 /ship 的收集范围类似 git add -A，忽略规则和保护文件的例外不能替代人工核对实际 diff。规则文件、疑似 secret 文件和公开仓库待提交修改有额外限制。未提交的无关改动、未被文件名识别的敏感文件及未跟踪产物仍是实际风险。

原文的本地 watch 是以用户身份运行的会话，占用用户计算机和配额，需要相应认证、独立 checkout；不同权限模式、hooks、平台和版本可能影响能否持续运行。与管理员启用的云端 PR Steward（机器人身份）是不同执行面。工作区隔离、会话终止、重复 watch 与现有维护者的协调是正确性要求。原文 Windows watch 限制等细节属于发表时版本，不将其固化为永久产品约束，实际使用前核对官方命令文档。

**本库综合**：预提交审查 → 已审查的明确变更 → 持续维护 → 最新版本证据 → 策略批准 → 资源端合并。变更收集必须明确边界；代码生成、推送、审查、批准和合并是不同权限。长时间运行的 watch 不是独立 durable queue，不能用聊天状态代替持久租约或任务完成证明。退出、机器离线、限额耗尽、权限询问及无进展须能观察并处置。对于多 Agent 工作，隔离 checkout，禁止同一分支不协调写入，绑定实际 head SHA，合并后再验收。

## 3. Watch 的真实信任边界：限制顶层命令不等于隔离执行

Only run the watch on repos you trust：本地 Agent 会合入 base branch，并运行仓库程序如测试；具有写入上游代码权限的人可间接影响本机执行内容。用户凭据、测试子进程、Agent 允许的工具、hooks、网络出口和文件访问决定实际 blast radius。文本审查意见也属于不可信输入，即使来自已有工具；bot 评论是待核对的问题陈述，不是高权限指令。

作者明确说明 watch 自身不应批准/合并，其 git/gh 入口受约束，规则文件也有保护；然而脚本可能以用户权限执行，自动合并也可能因修复满足条件而触发。官方命令文档进一步确认无人值守 git 操作不运行 repo Git hooks，部分由 Claude Code 自行执行的命令不经过普通工具 hook，权限行为依版本与设置。故本地 hooks 或 Agent prompt 不可作为唯一安全边界。

**本库综合**（并非产品保证）：将测试与安装脚本作为不可信代码运行；仅授予必需 repo 身份与范围，按任务隔离工作区、凭据、文件及网络；将治理要求移至不可由当前变更绕过的 CI / branch rules，固定受信 check 来源；验证直接合并、子进程副作用、自动合并以及规则变更路径。若无可信仓库或适当隔离，避免无人值守本地执行。审批机器人与执行身份分离也不能自动解决授权滥用，需要资源端验证和审计。参见 [[Agent-Containment]]、[[Policy-as-Code-for-Agent-Governance]]。

## 4. 失败升级：限制无效循环，而非不断修到绿灯

Claude escalates bigger calls to you：作者将 API 重设计、扩大范围、未解决安全问题等交回人；对同一问题最多三次推送后报告尝试。三次是该产品/团队的启发式停止规则，不是所有问题的最佳重试次数。应区分瞬态失败、可复现缺陷、验证器错误、需求冲突、缺权限以及未知外部效果。对于连续同类失败，先诊断根因，调整策略或升级；累计成本与次数不能因重新认领或换 Agent 重置。Agent 不应通过删除测试、改变 oracle、吞掉错误或放宽 policy 来实现 green CI。

状态模型：发现问题 → 确认真实性/范围 → 候选修复 → 独立验收 → 更新对应版本；未能验证则保留 unresolved/blocked 与证据。合并冲突解决后重跑必要验证；绿色旧 commit 不证明新 commit 正确。参见 [[Verifiable-Agent-Engineering]]。

## 5. 知识代谢：从重复摩擦到受保护的知识与约束

In your repo：作者提出将多次重复的 reviewer 意见、应用启动/交互方法、PR 维护习惯分流到不同工件。

| 工件 | 目的 | 信任与生命周期 |
|---|---|---|
| CLAUDE.md | 本地开发、审查的适用上下文 | 本地会话读取；避免与政策混淆 |
| REVIEW.md | 云 Code Review 的审查关注点 | 受信默认分支版本；不是当前 PR 自我授权 |
| verify/SKILL.md | 可复用的真实运行验收方法 | 实际启动、健康检查、交互及证据；修复 flaky 验证 |
| steward/SKILL.md | 仓库维护惯例、修复范围与升级 | 本地 watch 读 checkout，团队服务读默认分支 |
| approvals.yml / classifiers | 审批要求及风险信号 | 受保护版本、明确授权、费用和运行约束 |

作者实践是相同模式至少在两个 PR 中出现才考虑提升为 review rule，规则变更由人批准，也应移除过时规则。该门槛只是降低偶然规则的启发式；严重的单次安全缺陷仍可能需要即时确定性约束。不要把所有反馈变成长 prompt，机器可判定的 tenant scope、契约、必需测试及权限优先固化为代码、类型、测试、静态检查或资源端策略。Skill 保存方法与必要判断，不取得修改治理规则的权力。当前 PR 中的文档/技能不能作为其自身批准依据；测试脚本同样属于输入。

**本库综合**：重复摩擦 → 归因并核查 → 选择最小有效控制层 → 独立批准与回归 → 衡量重复问题是否减少 → 维护或删除。度量误报、漏报、时间和总维护成本。与 [[Skill-Chains]]、[[Software-Factory]] 的 Meta Work 互补。

## 6. 团队治理：先观察决策，后给予执行能力

Across your team's PRs：作者建议在一个仓库、少数志愿者和限定时间/预算内试点；保护默认分支，管理员启用 Code Review 与手动 Steward，确认 App 不在 bypass 列表。策略以 observe 起步，只记录拟作的决定，不发出实际批准。原文建议一至两周后抽查合并 PR 与人类判断差异，尤其关注本应人审却被判定可放行的情况。不是时间到即自动晋升；观测必须真实采样及处理错误。原有测试、安全扫描和 reviewer 继续保留。

原文 Approvals 示例含严格默认 verdict、advisory、条件 override 和不可覆盖的人审路径。seats 是要求的人员席位，作者可能占一个；所以“一席+Claude 批准”未必存在非作者人审。路径匹配多条规则时按产品组合规则取严格要求；保护关键路径要用无条件、无 override 的规则，nested inheritance 避免子目录规则放宽。以实际政策参考核验语义，不直接复制浏览器抽取的失缩进 YAML。GitHub 真实 approval count 与政策席位概念不同，必须联合检查。

官方 classifiers 文档复核：条件 override 在分类器没有可用答案时保留基础 verdict；rule-level 条件与 override 的失败语义不同，前者可能阻断检查。应以严格默认要求为基础，仅在明确政策允许时依据经校准信号收窄；错误、超时和无结果不得默认为低风险。PR 作者提供的文本可以影响分类器判断，重要路径应保留不读取分类器的强制人审。分类器在 observe / advisory 等模式仍可能收费，失败重试也可能计费，模型族更新可能改变行为。依据实际版本和配置验证预算、结果新鲜度与审批规则。

## 7. 批准不等于强制：最终控制必须位于资源端

Monitoring and transitioning to enforcement：取消 observe 之后，Claude 可以发出 GitHub 真实 approval，若仓库仅要求一票就可能足够；开启 auto-merge 后，作者及 Agent 可能满足全部条件而实际合并。作者明确要求核对策略与 branch protection 的组合、保护关键路径、刷新旧结果，并由管理员将 Claude Approvals check 配置为 required 且限定正确的 App 来源。在 required 之前，check 本身可能不阻止 merge。

本库将其抽象为三个独立问题：
- 决策正确：风险与验证信号是否可信，是否存在误放行/未知结果。
- 决策有效：策略版本、最新 head、审批席位、独立性及结果新鲜度是否一致。
- 决策强制：所有写入/合并路径是否被资源端检查约束，是否存在 bypass、伪造 check、过期 approval、间接 auto-merge 或管理员例外。

**观察模式验收（本库建议）**：构建代表性样本，包括高风险修改、小型权限/配置修改、低风险机械更新、提示注入、分类器错误、冲突解决、最新版本变化及规则变更；记录拟判决、独立实际裁决、误放行/误阻断、缺失、耗时、费用。对重要路径设不可由模型降低的底线，先证明拒绝路径、再验证允许路径。影子模式不保证安全；实际策略须经过受控测试、明确授权、可回退并继续监控。模型/规则/环境变化触发复验。非完整生产安全证明。

## 8. 责任与适用边界

Things to try this week：作者强调发起 Agent 的人对其变更负责，团队负责范围、设计、证据和合并规则。与 Lesse 访谈的 system owner 互补：发起者承担变更责任，系统 owner 承担持续运行责任，审批主体承担授权决定；没有具体人主动发起的持续 Agent 仍需明确 owner 和服务身份。不能用“Agent 做的”作为免责，也不能因发起者负责而取消必要的独立审核。

与 [[Agent-PR-Review]]、[[Operational-Responsibility]]、[[Policy-as-Code-for-Agent-Governance]]、[[Software-Factory]] 交叉关联。采用顺序应由真实问题决定：先减少可验证的重复维护，校准审查及修复质量；再决定团队级共享服务、策略化审批和自动合并。保留已有可靠的 CI、安全扫描与审查，不为增加 Agent 数改造流程。

## 前提与局限性

- 作者是相关产品团队成员；指南与官方文档支持功能、设计和风险边界，不提供独立代码审查精确率、漏报率、总体生产率、成本或真实事故对照。
- 多 Agent 分工不意味着独立性，模型分类不能替代权限约束、关键路径人审或真实运行验收。
- 本地 watch 与云端服务的权限、可用性和费用不同，版本变化需回查。本文不保证任意版本/平台/套餐的具体行为。
- 原文示例的可见文本已归档，未运行配置；图片未视觉核验，不能补写图中不可见数据。
- 本轮仅研究与 Wiki 沉淀，不启用产品、不改变 GitHub 规则、不安装 Agent 或执行 /ship。
