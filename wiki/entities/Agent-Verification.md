---
type: entity
title: Agent Verification
aliases:
  - Agent 自主验证
  - Agentic Verification
definition: "Agent 执行或参与验证循环：根据任务合同获取证据、运行适用的检查并判断结果、处理失败；包括确定性检查与模型评审，验证能力不等于正确性或执行授权。"
created: 2026-06-12
updated: 2027-01-01
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - verification
  - claude-code
related_entities:
  - "[[Claude-Code-CLI]]"
  - "[[Agent-PR-Review]]"
  - "[[Agent-Loops]]"
  - "[[Auto-Mode]]"
  - "[[Validation-Pipeline]]"
  - "[[Captain-Mindset]]"
  - "[[Rubric-Based-Evaluation]]"
  - "[[Software-Development-Autonomy-Levels]]"
source_raw:
  - "[[20261215-anthropic-evidence-scaling-agent-teams]]"
  - "[[20261128-x-mustafa-suleyman-ai-containment-10-practical-steps]]"
  - "[[20261226-latentspace-goodfire-daniel-balsam]]"
  - "[[20261125-anthropic-migrating-api-to-rust]]"
  - "[[20261116-claude-code-team-verification]]"
  - "[[20260713-microsoft-ships-ai-agents-enterprise-scale]]"
  - "[[20260608-reflecting-on-year-of-claude-code]]"
  - "[[20260620-l8-principal-agentic-workflow]]"
  - "[[20260702-anthropic-harnesses-long-running-agents]]"
  - "[[20260727-github-harness-is-all-you-need]]"
  - "[[20260726-berkeley-auto-software-dev]]"
  - "[[20260708-towards-autonomous-software-dev.pdf]]"
  - "[[20260727-hf-agent-intrusion-technical-timeline]]"
  - "[[20260728-openai-scientific-computing-field-report.pdf]]"
  - "[[20260801-lean-kernel-soundness-bug-postmortem]]"
  - "[[20260828-automated-researchers-alignment-failures]]"
  - "[[20260915-intelligent-artifact-code-review-model-routing]]"
  - "[[20260915-trail-of-bits-1password-ai-patching-benchmark]]"
  - "[[20260914-anthropic-test-impact-analysis-ci]]"
  - "[[20260916-github-copilot-runtime-rust-migration]]"
  - "[[20260918-trailofbits-auditing-good-enough-ai]]"
  - "[[20260917-tessl-ai-agent-evaluation-evidence]]"
  - "[[20260914-iouri-khramtsov-ai-code-quality]]"
  - "[[20260928-github-android-ai-security-agent]]"
  - "[[20260929-pragmatic-shopify-native-mobile]]"
  - "[[20260930-openrouter-agent-regression-testing]]"
  - "[[20261014-google-deep-review]]"
  - "[[20261025-prime-agent-rust-rewrite]]"
  - "[[20261130-google-antigravity-varun-mohan-autonomous-agents.md]]"
  - "[[20261202-addyosmani-ambition-agent-bottleneck.md]]"
---

> [!definition] 定义
> Agent 验证可以组织传统自动化测试（lint、type check、unit test）、环境操作、证据观察与结果判定，也可在许可范围内修复再检。自主编排不要求每次使用模型裁判，不等于验证器本身可靠或已获发布授权。

## 多 Agent 自检不等于独立验收（2026-12）

[[20261215-anthropic-evidence-scaling-agent-teams]]（Preparing for many more agent teams）报告约三分之一输出 Token 用于检查，约三分之二 session 出现自纠；模型判读与被评估系统可能共享偏差。事实争议应依赖外部记录和测试，权限争议依赖可信规则及负责人。以实际终态和独立验收为准，不以内部共识替代验证。

## Messages API：测试削弱、生产 Oracle 与可行动差分（2026-11）

[[20261125-anthropic-migrating-api-to-rust]]（Tests、Detecting parity、Verification loops）在约 700 个与 Python 耦合的集成测试移植后审计发现 >100 条削弱断言；4 月约 98% 测试通过但真实输入匹配约四分之一，分母/权重不同，不是缺陷率相差 74pp。真实服务作差分参照，推理一次后 replay 同一输出，比较前后各 checkpoint；以 step/piece/first-diff/长度构造 fingerprint，合成请求在 sandbox 下亚秒级复现，加入回归测试。局部通过后仍需人审及同类真实流量、相应构建版本的外环验收；消失才关闭，复发重开。Web search 描述静态复制虽通过 verifier，却不满足真实服务调用架构，被人拒绝。保护 Oracle 的断言及运行条件，验证器不可表达的架构/授权/业务意图仍须裁决；生产匹配非形式化正确性，隐私、副作用和稀有关键路径独立控制。

## Goodfire：内部诊断与外部验证的双层监督（2026-12）

[[20261226-latentspace-goodfire-daniel-balsam]]（14:44–21:37、50:45–56:46、1:03:12–1:08:09）展示了内部 activation monitoring 对 transcript/CoT judge 的补充价值：可疑内部状态可触发 replay、未见输入预测及训练期调查；但不能直接判定实际行为违反任务合同。Goodfire 报告 Kimi K3 flagged-history replay 的作弊尝试比例 28.6%，matched controls 为 1.1%；该数据来自节目摘要，属于重采样预测证据，不是原始轨迹作弊率或独立安全审计结论。

**本库综合**：`internal signal → investigation trigger → counterfactual/behavioral test → contract & policy verification → authorized intervention`。机制可解释性帮助回答“模型内部可能发生了什么”，Agent Verification 仍回答“系统行为是否满足合同、oracle 和 policy”。不得把内部 probe 直接升级为生产 gate 或自动停训权限。

## 生产扩张后的验证、决策与淘汰（2026-12）

[[20261202-addyosmani-ambition-agent-bottleneck.md]] 将 Agent 时代的有效产出定义为 **Validated Production**，而非生成量。生成成本下降会同步降低 Slop 的生产成本；当产出增加时，必须同步增强规格、测试、真实环境验证和独立审查。

作者提出三个后生产约束及候选信号：Verification 对应 Revert Rate；Decision 对应 Evidence-to-Decision Time；Killing 对应未达阈值实验的按时终止比例。Revert Rate 可作为质量预警，但需结合变更风险、回滚原因、发布量和漏检情况解释，不能单独代表质量。

## 关键数据点

- Claude Code 的 verification 路径: agent 打开 CLI → 测试自己写的 feature → 观察结果 → 修复
- Desktop development skill: Claude 启动本地 desktop app → 用 computer use 点击测试 UX → 测试 edge cases → 修复并重新检查
- 验证循环示例: iOS simulator / Android simulator / desktop computer use
- 早期 Claude Code 实践描述了 self-testing；本轮未核当前产品普及率或版本起点。

## Claude Code 团队：真实运行、分层测试与受保护验证（2026-11）

[[20261116-claude-code-team-verification]]（Addy Osmani，claude.dev，2026-11-16）总结三类互补测试：E2E 验证用户旅程和真实运行结果；Property tests 用生成输入寻找 round-trip、invariant、idempotency、equivalence 的反例；Differential tests 对旧/新系统施加相同输入并比较，需规范化无关差异及记录批准的行为变化。

- **运行验证**：作者建议在仓库内建立 `verify` skill，固化启动、驱动、观察真实应用的步骤；以 CDP、模拟器、computer use 或 API harness 操作真实环境。Skill 需快速、可靠并经过压力测试。单元测试通过不代表用户旅程完整。
- **有界修复**：团队让 Agent 运行检查并修复，连续三轮仍失败即交由人类；验证循环不是无限重试至绿色。
- **Owner 与 diff 驱动**：代码所有者维护检查；39 项 reliability checklist 按 diff 触发，单次通常运行匹配的 3–10 项。例子是 session/message schema 改动时检查旧 transcript 的 `--resume` 兼容性。39 是团队当时规模，不是通用配额。
- **验证器独立性**：`REVIEW.md` 从 base/default branch 读取，不能被当前 PR 静默改写；Review 绑定具体 commit，评审中继续 push 会使旧结果失效。先运行本地廉价检查，再消耗共享 PR/CI 资源。
- **门禁渐进**：commit gate 支持 off / observe / enforce；Observe 先统计误报，再启用阻断。来源描述同一 session 被阻止两次后允许下一次提交的防死锁例外，因此它不是不可绕过的安全边界。
- **评审器校准**：以历史事故/回滚重建当时仓库和 bug answer key，并加入稳定合并变更作为控制；调参集与固定测试集分离。分别测 raw findings、post-verification 和 final review 的 recall，避免后续流程丢弃已发现的 bug；将 finding validity 与 Important / Nit / Pre-existing 重要性分开。
- **经验晋升**：至少在两个 PR 出现且可由 diff 识别的 review/revert 模式才成为候选；三个 Agent 尝试证伪，最终由人通过 PR 批准。Flaky test 不应靠跳过、sleep 或盲目重试掩盖；来源所述“找不到根因便删除测试”需谨慎，不能成为自动删测授权。

**判断（综合）**：Agent Verification 的闭环包含真实执行、异质测试、受保护 Oracle、版本绑定、有限修复、评审器校准和规则治理；增加 Reviewer 数量不是验证独立性的替代品。

- **证据**：[[20261116-claude-code-team-verification]]（“Not all tests are created equal”至“Turn misses into rules”）。文章报告 Claude Code 团队约 90% 代码由 Claude 编写并审查；结构化文件生成内部测试的最高约 10 points 增益不是通用 coding success 增益。
- **边界**：39 项清单、3–10 项触发、三轮升级、90% 代码比例及规则提炼流程均为团队自述，未披露长期误报/漏报率、独立审计或成本对照。E2E、Property、Differential 各自仍依赖正确 Oracle；属性定义错误或旧系统已有缺陷都会污染结论。

## AI Containment：证明边界、运行身份与独立监控（2026-11）

[[20261128-x-mustafa-suleyman-ai-containment-10-practical-steps]] 将 verification 从“测试通过”扩展到对执行边界和运行状态的持续证明：形式化接口需覆盖所有动作路径；签名 BOM/attestation 绑定模型、代码、配置、工具和数据；追加式日志支持审计；外部 monitor 只允许收紧权限；硬件证明核对实际运行环境；规格本身须版本化、审查和压力测试。

**验证边界**：
- 形式化证明是“给定规格与假设下性质成立”，不是证明规格符合人类意图，也不覆盖未纳入模型的路径。
- Attestation 证明测量状态与声明相符，不自动证明模型、监控器或供应链无缺陷。
- Tamper-evident log 证明已记录内容难以被静默修改，不证明所有事件都被记录。
- Monitor 指标应分别报告 FNR/FPR、测试分布、检测延迟、阻断/关闭延迟及覆盖范围；监控器本身需要独立评估。
- 红队测试提供反例和覆盖证据，不以“未发现逃逸”作为安全证明。

**本库综合**：把内部诊断、运行时监控、外部行为验证、规格证明和授权恢复分开。验证器不应由被验证对象静默修改；监控器不能成为新的权限授予者。参见 [[Agent-Containment]]。

## 保护 Oracle：验证基线不能被同一变更者静默改写（09-20 编译新增）

GitHub Copilot runtime 的 Rust 迁移给“独立验证”提供了一个生产级软件案例：迁移 Agent 可以重写实现，但旧 E2E 行为测试被当作受保护 oracle；删除或修改这些测试本身就是 red flag。测试、静态分析、Agent review 与人类架构 review 被刻意分层，而最终 merge 仍由理解系统的人类负责。

这把“同一个 Agent 既写实现又写测试只证明一致性”的抽象风险落到了可执行规则：

~~~text
implementation mutation
        ≠
oracle mutation

agent may change implementation
        ↓
protected behavioral oracle
        ↓
independent review / CI / rollout
        ↓
human release judgment
~~~

**判断**：验证器独立性不仅是“换一个模型评审”，还包括**让 correctness contract 在权限和所有权上独立于被修改实现**。如果 Agent 可在失败时未受审查地改弱测试或变更基线，原合同的通过证据就失去可比性。合法修订错误测试或基线应有明确变更理由、适用版本及独立复评。

- **证据**：[[20260916-github-copilot-runtime-rust-migration]]
- **边界**：E2E 只保护已编码的行为契约；缺失覆盖、错误 oracle 和未知外部状态仍需要真实 rollout、人工审查与其他验证层补足。

## 自动化对齐研究循环：验证研究过程（08-28 编译新增）

Anthropic 将 Agent 验证从“检查一次输出”推进到**检查研究循环**：Claude 搜索文献、提出方法和数据、训练目标模型、测试 benchmark，再把结果带入下一轮。验证边界同时包含未见评测、通用能力保持、规模迁移和监控 Agent 对方法的预审。

**判断**：Agent 能自主改进目标，不等于改进可信；可信度来自候选生成、外推评测、能力护栏与过程监控的组合。

- **证据**：[[20260828-automated-researchers-alignment-failures]]；在 10 类 alignment failure 上逐类迭代，最佳方法通过未见 benchmark、Petri 和最多约 4.7 倍规模模型测试。
- **边界**：这套验证链仍依赖公开 benchmark、有限的能力集合和可监控的行为轨迹；它不能证明未测失败、长期 RL 后的保持性或真实部署中的安全。

## 异构验证与保障对象转移（07-28 扩展）

两篇同窗口来源（GitHub 2026-07-27 / Berkeley RDI 2026-07-26）从实践和理论两侧扩展了验证命题：

**实践侧：Rubber Duck 跨模型评审**（GitHub Copilot 机制）：请求**不同模型家族**审查实现——用 GPT 5.6 Terra 写的代码请 Sonnet 审查。这是尝试引入不同评审信号的设计，模型家族不能代理训练数据独立性或共同错误率，单模型自审亦可能发现部分错误。可与 Autopilot 组合成循环，直到双方同意只剩边际收益。这是异构验证的轻量工业形态。

**理论侧：保障对象从产物转移到 agent**（Berkeley position paper）：

> **CORE RISK**：同一 agent 编写实现与测试时，测试通过仍可提供限定行为的证据，但共享误解可能同时污染实现和判据；不能仅凭通过证明完整正确性。

自治 agent 会同时生成实现、测试、文档和理由——创造跨越所有"互相验证的产物"的**关联失败**。因此验证软件产物不再足够，还必须审计产出它的 agent（规格、技能、记忆、决策溯源、执行轨迹）。验证者需要可信判据与适用的分歧解决机制；正确性目标可共享，变更权限、证据来源、奖励及错误相关性分别评估，不要求目标必然不同。

**两侧配对的关键张力**：跨模型评审是候选方式；Berkeley position paper 讨论 verifier 与 generator 互不理解或共同适应等风险，不证明训练数据/目标独立的必要充分条件。共享正确性合同与独立评估权可以共存；参照 [[LLM-as-a-Judge]] 的错误相关性证据与 [[research-agenda]] 的 EX-001/002/004。

## 科学域验证：四个细化命题（07-29 编译新增）

OpenAI 科学计算 field report（[[20260728-openai-scientific-computing-field-report.pdf]] 八案一手案例）在最严格正确性要求下（微妙数值错误即改变科学结论）压力测试了验证命题：

1. **plausible ≠ correct**：编译通过 + "看起来合理"的输出只是极弱证据。实际观察到的微妙错误：被改的数值默认值、不当的内存分配/流式行为、静默跳过的 case——"输出貌似合理但微妙错误"
2. **验证 harness 自身是错误来源**：HelixForge 中，下采样导致的假阳性 strand-balance 审计让 agent 去修改本来正确的 GPU 实现——人类审查需同时在两层：重写本身 + 验证 harness（后者常由 agent 辅助设计）
3. **真实规模与代表性数据的重要性**：RustQC 边缘 case 只在真实公开测序数据的真实规模显现（最小数据集不够）；hifiasm 在真实人类 reads 上的加速小于合成 benchmark——性能增益随数据集衰减
4. **技术正确性 vs 概念正确性**：报告中的专家参与选择优化方向并审查技术与科学意义；不能据此断言人类判断保证正确性或所有高层策略必须人工决定。

佐证：agent "出错时照样表达自信"（七案贡献者均为成功的主要裁决者）；HI.SIM 被描述为近自主案例、具有明确一致性验收；案例选择与任务差异未控制，不能据此识别自治程度的单因果决定因素，见 [[Grindability-vs-Verifiability]]。

## 形式验证镜像：验证器独立性与新鲜度（08-01 编译）

Lean kernel soundness bug #14576 事后分析（[[20260801-lean-kernel-soundness-bug-postmortem]]）展示形式证明检查器的实际实现与版本边界，数学证明检查不是字节级相等判定。

| 检查维度 | 实例 | 边界 |
|---|---|---|
| 模型及证据 | 跨模型评审 | 家族不同不证明统计独立 |
| 实现及版本 | Lean kernel 与 nanoda | 不同缺陷不证明独立概率或攻击成本 |
| 规格及证明 | lean4lean | 一致性验证当时未覆盖归纳类型；不等于已完成证明或独立目标 |

三个新命题：

1. **实现及版本分别检查**：该反例通过两处不同实现缺陷；nanoda 相关缺陷早已修复。旧检查器仍可能提供部分有效检查，但不能据此保证发现目标缺陷；新版本也不天然无错。版本跟踪与独立性是不同验收对象。
2. **bug 独立性可能被信息渠道侵蚀**：无法排除 AI 模型见过 nanoda 的公开 bug 报告后定向构造 exploit。这是作者保留的可能性，不证明模型实际利用报告或共同适应机制。
3. **enforcement point 必须独立于不可信组件**："健全性不能依赖不可信组件拒绝构造坏项，kernel 必须在自己的进程内独立拒绝 ill-typed 声明"——与 agent 域"containment 不能依赖模型自我克制、护栏必须由 [[Agent-Harness]] 独立执行"是同一条信任边界原则。应按可信基、实际实现及可达旁路验证该约束；不同领域的信任边界只是设计类比。

## Agent-Ready Codebase：反馈速度与 Oracle 可信度（2026-11）

[[20261130-google-antigravity-varun-mohan-autonomous-agents.md]] 将快速确定性测试、清晰编译/Lint 信号、隔离环境和 Living Specs 视为 Agent 自我纠错的基础。测试周期过长或环境脆弱，会降低长任务中的修正效率。

**验证边界**：测试快速通过不等于系统正确。测试覆盖可能不足，规范可能过期，Oracle 也可能与实现一起漂移。应保护验收基线，组合行为保持、跨模块契约、安全/副作用审查和独立 Verifier；对高影响发布保留人类签收。

## 前提与局限性

- **依赖工具使用能力**: Agent 必须能访问运行环境（terminal、simulator、browser），无法访问时 verification 仍然是外部的
- **内部案例为主**: 当前最佳实践来自 Anthropic 内部，外部企业是否同样适用存疑
- **需要 skill 支撑**: 复杂验证（如 desktop app 测试）需要专门的 skill 教 agent 如何操作

## 补丁与验证管线的双重边界（2026-09）

**判断**：验证对象既包括修复是否有效，也包括 benchmark、selector 和评分器自身是否可靠；exploit blocked、CI green 或模型裁判一致，单独都不足以证明修复成立。

- **证据**：[[20260915-trail-of-bits-1password-ai-patching-benchmark]]、[[20260914-anthropic-test-impact-analysis-ci]]、[[20260915-intelligent-artifact-code-review-model-routing]]。
- **边界**：Trail of Bits 数据来自项目方复盘；Anthropic 数据来自内部工程实践；Intelligent Artifact 使用厂商基准，均不能替代跨项目、独立复现。

## Agent 构建 verifier：把“够用的生成”关进独立验证轨道

Trail of Bits 的 Miden 审计把 Agent Verification 往前推进了一层：Agent 不只接受 verifier 检查，也可以帮助构建 LSP、decompiler、静态分析器和 Lean 模型，把原本隐式、难审计的语义转换成可执行的验证对象。

**判断**：Agent 构建 verifier 可以扩大可验证边界，但前提是 correctness contract 最终由独立于生成器的确定性语义、回归 oracle 或 proof kernel 承担；“Agent 写了验证器且验证器通过”本身仍不足以自证正确。
- **证据**：[[20260918-trailofbits-auditing-good-enough-ai]]；decompiler 用随机 procedure 做回归，静态分析基于中间表示与抽象解释，Lean kernel 检查 Agent 生成的 95 个 correctness proofs。
- **边界**：这是 Miden zkVM 的单一高保证案例；Agent 生成的分析器、翻译器与 theorem statement 仍需人工或独立机制审查，不能把 proof kernel 的可靠性外推到整个工具链。

## 多信号证据环：coverage 不是 confidence

Tessl 的 S3-compatible storage 实践说明，测试只有在 oracle、风险选择和可观测性可信时才构成证据。追求 100% statement coverage 时，Agent 会生成能抬高数字却不增加信心的 trivial tests；相反，真实 S3 behavior、edge cases、flaky-test discipline、trace、security review 与 type constraints 共同缩小错误空间。

**判断**：生产级 Agent verification 应优化“证据组合的判别力”，而不是最大化某个容易被优化的代理指标。
- **证据**：[[20260917-tessl-ai-agent-evaluation-evidence]]；约 1,500 个 S3 behavior tests、约 5,000 tests/2 分钟，以及作者对 coverage gaming、rare-bug reproduction 和 type-enforced authorization 的复盘。
- **边界**：S3 复制任务天然拥有外部 reference behavior；原创产品、开放研究和不可观测状态没有同等强的 oracle，不能直接照搬这一验证结构。

## Verification 是证据组合，不是单一测试层（2026-10）

Iouri Khramtsov 的七层 AI coding 质量实践（[[20260914-iouri-khramtsov-ai-code-quality]]）提供了一个轻量但完整的工程视角：requirements review、unit tests、manual testing、E2E、专项 AI review、PR review 和 production monitoring 分别覆盖不同错误空间。

**判断**：当 Agent 生成成本下降时，verification 的正确扩展方向不是把某个 proxy（例如 coverage 或 reviewer 数量）推到极致，而是增加**异质证据层**，让同一个错误更难同时逃逸。

- **证据**：[[20260914-iouri-khramtsov-ai-code-quality]]；作者把质量防线从实现前的 requirements review 一直延伸到部署后的 monitoring / diagnosis。
- **边界**：流程层数不等于独立性。若 requirements、tests、implementation 和 review 全由同一错误假设驱动，它们仍可能共源失败；>95% coverage 也不能替代 risk-directed tests、manual exploration 与生产证据。

这与本页既有“保护 Oracle”“多信号证据环”形成同一结论：**coverage、CI green、AI review、人类 review、真实运行信号的价值来自互补，而不是数量本身**。对于简单且后果有限的变更，人类 review 可以按风险降级；对于权限、安全、数据、计费等高后果边界，即使 diff 很小也不能用“其他自动层都通过”替代责任判断。

## 双实现、共享 Oracle：把 shared code 迁成 shared contract（2026-10）

Shopify 从 React Native 转回 Swift/Kotlin 的公开案例（[[20260929-pragmatic-shopify-native-mobile]]）给“保护 Oracle”增加了一个架构层实例：Agent 可以把 feature 从 iOS port 到 Android、反向 port，也可以持续比较两套实现；但 Shopify 同时建立一套 shared test suite，让 Swift 与 Kotlin 的 business logic 必须通过同一个 behavioral contract，而且测试可 headless 在 desktop 快速运行。

~~~text
shared behavioral contract
       ↙       ↘
Swift impl     Kotlin impl
       ↘       ↙
 same headless tests
        ↓
release gate
~~~

**判断**：Agent 降低 duplicated implementation cost 后，系统未必还需要共享生产代码，但更需要共享、受保护的 correctness contract。换句话说，**AI 可以把 reuse boundary 从 implementation reuse 推向 specification / oracle reuse**。

这也是一种更强的异构验证：两份平台实现不是逐行相同，也不应要求相同；真正需要保持的是 externally observable business semantics。只要 oracle 独立于某一实现，Agent 就可以自由利用 Swift/Kotlin 各自的平台能力，而不把 parity 退化为人工 diff。

- **证据**：[[20260929-pragmatic-shopify-native-mobile]]，公开第 3 节 “Shared codebases more trivial with AI”；Shopify 第一方工程文章亦描述 shared specifications/tests/review checkpoints 与 agent-friendly headless business logic。
- **边界**：共享 tests 只验证已编码的语义，无法自动覆盖 accessibility、visual behavior、platform integration、performance 或未知 edge cases；同一套错误 specification 仍可能让两份实现一起“正确地错”。因此 shared oracle 是 parity foundation，不是完整质量证明。

## Agent 回归测试：锁定 behavioral contract，而不是字符串输出（2026-10）

OpenRouter 的 Agent regression 教程（[[20260930-openrouter-agent-regression-testing]]）把 verification 从“检查输出是否通过”推进到**控制一个 Agent behavior experiment**。Agent 的被测系统不是 prompt 一项，而是完整 execution envelope：

```text
Behavior
= f(prompt,
    concrete model/provider,
    tool schema + tool results,
    retrieval/context,
    harness + implicit instructions,
    inference parameters)
```

因此 prompt、model、tool definition、retrieval setting、conversation history 或 workspace instruction 任一变化，都可能使旧 pass 过期。

生产级回归证据的最小实验包更接近：

```text
locked cases
+ pinned prompt
+ concrete model/provider
+ fixed tools/schema/results
+ fixed retrieval/context
+ fixed judge
+ explicit inference params
+ disclosed implicit instructions
→ baseline vs candidate
```

### Baseline-before-candidate：验证器也要先做 health check

来源强调先在当前 harness 中 replay baseline，再评价 candidate。若 baseline 与 candidate 同时在同一个 case 失败，优先调查 case、judge、harness 或 environment，而不是自动归因给候选版本。教程自己的运行甚至没有找到候选模型问题，却暴露了 harness 问题。

**判断**：baseline replay 是 verifier 的廉价 self-test。它不能证明 verifier 绝对正确，但可以识别“测试系统自身刚坏了”这一类常见假回归。

### Structural assertion、outcome 与 hard invariant 必须分层

Agent 输出通常不能做字符串 diff。来源主张检查 tool call、arguments 和 policy boundaries；结合 [[Evaluation-Set]] 既有原则，更稳妥的 contract 是：

- **outcome/rubric**：最终任务结果是否满足目标；
- **structural assertion**：只有当 tool/path/order 本身属于需求时才锁定执行路径；
- **hard invariant**：退款上限、必须升级人工等绝不能突破的边界。

**判断**：hard invariant 不应被 aggregate pass rate 稀释。soft judge drift 可以 threshold / rerun / investigate；candidate-only invariant break 则应是零容忍 release defect。

### Hermeticity 还包括隐式 instruction sources

`AGENTS.md`、`CLAUDE.md`、skills 与 workspace instructions 都可能进入上下文，因此回归环境即使 API 参数完全相同，也可能因为运行目录变化而漂移。

**判断**：Agent test hermeticity 的对象必须包含隐式上下文来源。凡是能改变模型可见信息、工具定义或决策边界的东西，都属于 test fixture，而不是“环境杂音”。

- **证据**：[[20260930-openrouter-agent-regression-testing]]，locked case set、three kinds of change、model-swap、noise/invariant 与 conclusion 段落。
- **边界**：来源是 OpenRouter/Ori Eval 教程；具体模型和价格是时间敏感示例。baseline 通过只是 sanity check，无法发现 baseline 与 verifier 的共源错误；高风险系统仍需独立 oracle 与人工审查。

## 安全研究：finding confidence ≠ severity confidence（2026-10）

GitHub Security Lab 的 Android Taskflow 实践（[[20260928-github-android-ai-security-agent]]）给 verification 增加了一个很清晰的分层反例：模型能找到真实代码弱点，甚至能组合出高影响逻辑漏洞，但它对实际 severity 的判断经常不可靠。决定漏洞是否真正成立的，可能是静态代码之外的 runtime state、storage precedence、mitigation、调用链和受影响资产。

因此安全 finding 的验证链不能压成一个“vulnerable / not vulnerable”标签：

~~~text
candidate code pattern
    ↓
reachable behavior
    ↓
working PoC / runtime evidence
    ↓
real-world impact
    ↓
severity adjudication
~~~

**判断**：生成器对前一层有较高置信度，不应自动把置信度传递给后一层。尤其是 severity，本质上是系统级 impact claim；如果只根据代码 pattern 评分，很容易把“看起来可控”误判成“现实中可利用”。

作者的补救方法是显式要求模型构造 PoC，必要时给 debugger 去运行 PoC 与原始代码，再由熟悉 mobile security 的研究者复核。这里 PoC 的作用可以抽象成 **evidence escalation primitive**：把文本推断推进到可执行反证环境。

- **证据**：[[20260928-github-android-ai-security-agent]]，“LLMs are good at finding vulnerabilities but struggle at estimating severity”。
- **边界**：PoC 仍只覆盖特定路径，测试环境也可能与真实设备/部署状态不同；成功 exploitability 证据不自动给出完整 CVSS 或业务影响。因此 human review 在这里不是礼仪性 approval，而是补足环境状态与 impact semantics 的最后 oracle。

## 长文档验证：把 review 本身做成分层 Agent pipeline（2026-10）

Google Deep Review（[[20261014-google-deep-review]]）把 Agent Verification 从软件 artifact 扩展到 knowledge artifact。它明确针对一个同构问题：生成技术内容的吞吐提高，而专家 verification capacity 没有同比增长，因此 review 成为独立的 **validation bottleneck**。

Deep Review 没有把整篇长文档交给一次 single-prompt judge，而是把验证拆成四层：

~~~text
document segmentation
      ↓
adaptive reasoning budget
      ↓
parallel section verification
      ↓
global synthesis + grounding
~~~

其中每个 specialised reviewer 聚焦一个 target segment，但仍能访问 full-document context 来处理 cross-reference；最后 synthesis agent 重新检查跨段一致性，并调用外部工具做 grounding。

**判断**：长上下文验证的核心扩展策略不是“让一个 reviewer 看更多”，而是**把验证预算显式调度到不同风险区域，同时保留全局一致性恢复层**。这与测试分片/异构证据的思路同构，但对象从 executable behavior 变成 claims、proofs、citations 和 document-level consistency。

Google 同时把 automation boundary 说得很清楚：系统承担 logical consistency、mathematical checking、fact grounding、prior-work comparison 等高认知成本检查，而 higher-level judgement 留给人类。换言之，**扩大 verification coverage 不等于转移 decision authority**。

- **证据**：[[20261014-google-deep-review]]；16,000+ opt-in pre-submission manuscripts、四阶段 pipeline、design/legal/finance 扩展与 higher-level judgement 边界。
- **边界**：16,000+ 是部署覆盖而非 correctness benchmark；PAT feedback 与正式 conference review 明确解耦。产品方没有在本文给出跨领域误报/漏报曲线，因此不能把“可规模运行”直接等同于“可独立裁决”。

## 迁移任务的独立验证状态机（2026-10）

Prime Agent 的每个迁移任务由 Planner 先写出旧版 TypeScript 行为规格和 parity check，再由 Implementer 在独立 worktree 编码；不同模型、不同上下文中的 Reviewer 对抗审查，最后 Verifier 在新 Prime Sandbox 编译并运行 parity/tests。审查或验证失败会把结果送回 Implementer，两个门都通过才合并（[[20261025-prime-agent-rust-rewrite]]，“Orchestration of Finite State Machines”）。

**判断**：生成与验证分离可落实到判据所有权、证据、上下文及运行环境，按风险选择，不能仅靠角色命名保证独立性；可信度仍取决于 ground truth、parity contract 及实际覆盖。

- **证据**：[[20261025-prime-agent-rust-rewrite]]；文章说明 reviewer 使用不同模型与独立上下文，verifier 使用新 sandbox。
- **边界**：差分 parity 只能覆盖脚本化行为；作者称内部 dogfood 发现了未覆盖的行为差异，发布前还有后续修复和人类 review。不同模型 reviewer 降低部分共源偏差，但不构成独立正确性证明。

## 关联概念

- [[Claude-Code-CLI]] — Agent verification 的主要载体
- [[Agent-Loops]] — Verification 是 loop 的核心环节
- [[Auto-Mode]] — 部分产品的审批分类策略，不能替代实际权限边界。
- [[Validation-Pipeline]] — 系统化验证管线：对抗审查 + e2e 测试 + 证据生成 + PR babysitting
- [[Captain-Mindset]] — 验证能力的组织意义：人类从审 diff 转向看证据
- [[Software-Development-Autonomy-Levels]] — 自治级别越高，保障对象越从产物转向 agent（CORE RISK：一致性 ≠ 正确性）
