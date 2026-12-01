---
type: source-summary
title: "How the Claude Code team thinks about verification"
canonical_url: "https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/"
raw_state: index
original_raw_file: "20261116-claude-code-team-verification.md"
original_body_sha256: "fae8478766bf8b9f8375766f02863f6ae6708fa26a48ab8bd85f638a5dd49e5f"
indexed_at: "2026-12-01T13:06:27Z"
created: 2026-12-01
updated: 2026-12-01
tags:
  - source-summary
  - agent-verification
  - code-review
  - regression-testing
evidence_level: medium
claim_type: mixed
source_locator:
  - "Article header / Addy Osmani / Engineering / 16 Nov 2026"
  - "Not all tests are created equal: 3 tests worth investing in"
  - "E2E tests"
  - "Property tests: constraints that can't break"
  - "Differential tests: the old system is the oracle"
  - "Verification means running the change"
  - "Failing tests require human attention"
  - "Code owners write their own checks"
  - "Reliability checks trigger on the diff"
  - "One reviewer, multiple rounds"
  - "Changes can't modify their own checks"
  - "Start a new gate in observe mode"
  - "Test your checks on what actually matters"
  - "Turn misses into rules"
  - "Good tests, good results"
---

# How the Claude Code team thinks about verification

> **来源性质**：claude.dev Engineering 博客，作者 Addy Osmani，发布日期 2026-11-16，阅读时间约 10 分钟。文章总结 Claude Code 团队的验证实践；团队内部数据和流程为作者/厂商自述，不是独立审计或跨组织对照研究。本文保留章节定位与分析，不复制全文。

## 核心主张

Claude Code 团队称其约 90% 的代码由 Claude 编写并审查。作者将 verification loop 视为扩大委托规模的基础：如果每项产物都必须由人逐一核验，Agent 并行数量很快受限；如果 Agent 能依据证据运行检查、定位失败并修复，人的工作可以转向定义完成标准和审查证据。

文章引用 Anthropic 对结构化文件生成的内部测试：独立 grader 按 rubric 检查结果，相比标准 prompting loop，任务成功率最高提升约 10 points，困难任务增益最大。该数字来自 Anthropic 内部特定任务测试，不是 Claude Code 编码质量提升 10 个百分点的普遍结论；关联的 [Claude Managed Agents 文章](https://claude.com/resources/articles/claude-managed-agents)也只说明结构化文件生成场景。

测试、benchmark 和 spec 一旦被写成可执行软件，后续重复运行的边际 token 成本可以较低；验证结果还可以回流为更明确的指令、hook 或项目规则。但验证器本身也可能不稳定、缓慢或被修改者操纵。

## 三种值得投入的测试

### 1. End-to-End tests：验证真实用户旅程

作者优先推荐 E2E：以真实用户流程（如加入商品、结账、到达确认页）作为测试对象，定义明确的完成条件，并在失败时给出步骤、截图和 Trace。相较只报告 timeout 的单元测试，端到端证据更容易说明究竟哪个用户步骤没有完成。

- Agent 应有能力启动并操作真实运行中的应用，再检查 UI、行为与结果；可使用 CDP、模拟器或 API harness。
- Feature map 可以作为用户视角的测试地图，包含功能说明、路径、快捷键、selector 和预期结果。
- Unit tests 更快且通常更稳定，但单元通过仍可能出现完整功能失效；测试与 Agent 可能共同遗漏了任务整体语义。

**边界**：E2E 不是无缺陷的 Oracle。它只能验证已编码的旅程与可观察条件；环境、测试数据、selector、覆盖范围及预期结果本身仍可能错误或过时。作者的“最值得优先投入”是工程经验，不是所有项目的统一测试金字塔。

### 2. Property tests：让随机输入寻找不变量的反例

Property-based testing 从“哪些性质必须始终成立”出发，再由测试库生成大量输入寻找反例。文中举例：

- Round-trip：encode 后 decode 应还原原值。
- Invariant：账户余额不得变成负数。
- Idempotency：同一迁移、规范化或重试执行两次，效果应等同执行一次。
- Equivalence：优化实现与朴素但正确的实现产生相同结果。

作者强调，生成输入可以降低测试样例与实现者共享同一偏见的风险；在规格已漂移、不能再作为可靠 Oracle 的大型重写中尤其有用。示例工具包括 fast-check、Hypothesis、proptest。

**边界**：随机输入不等于随机正确性。Property 本身仍需正确、完整且与业务语义一致；错误 property 会稳定地验证错误目标。生成大量输入也不能替代真实环境、代表性数据和端到端用户旅程。

### 3. Differential tests：旧系统作为比较基线

对功能预期保持不变的大规模迁移，同时运行旧、新系统并提供相同输入，比较输出是否出现差异。建议用随机输入或生产流量样本，并规范化空白等无关差异；对预期改变的行为维护显式批准清单。

**边界**：旧系统只是在迁移场景中的行为基线，不是完整正确性的真理来源。旧系统已有 bug 时，差分测试会帮助保留它；新旧系统差异也可能是经批准的语义变更。必须区分预期变化、非语义噪声和真正回归。

## Claude Code 团队的验证工作流

### 真实运行优先，verify skill 固化启动与检查步骤

团队认为验证意味着运行变更，而不只是运行测试。Claude 应像人类 QA 一样启动并操作应用：Web 使用 Chrome 扩展，移动端使用 iOS/Android MCP，桌面使用 computer use，后端则运行本地服务。作者建议在仓库内、靠近相关代码的 `.claude/skills/` 下建立 `verify` skill，写明如何启动、驱动和检查应用；让 Agent 迭代并压力测试这个 smoke-test harness，使其快速、可靠，并在提交前执行。

这是一项项目级验证流程建议，不代表该文章公开了可直接安装的官方 verify skill。

### 修复轮数有界，持续失败升级人工

Agent 运行检查并尝试修复；若三轮之后仍失败，就停止并交给人类。验证循环的目标不是无限重试直到绿色，而是有明确的停止与升级条件。

### 代码所有者定义检查

由实际拥有代码的人编写和完善检查，使检查逐渐接近其真实审查标准。若某项检查需要拉入 reviewer，应同时说明原因，降低人工重新理解 diff 的成本。

### 39 项可靠性清单按 diff 触发

团队维护一份包含 39 项的 reliability checklist；每项包括可从 diff 识别的触发条件、检查及关联事故/PR。Claude 读取 diff 后只运行匹配项，通常约 3–10 项，而非每次执行整份清单。

例子：若 session storage 或 message type 改动，需检查 `--resume` 能否安全加载旧 transcript，以及新增字段对旧数据的兼容性。

**综合**：将历史事故转成与代码变化相关的定向检查，可避免每次依赖工程师记忆，也避免无差别执行庞大检查集。39 是团队当时的清单规模，不是推荐所有仓库照搬的固定数字。

### 一个主 Reviewer，多轮累积上下文

团队不主张简单叠加更多 Reviewer；优先调校主 Reviewer，并用 `REVIEW.md` 明确其应关注的风险。多轮审查继承前轮上下文和历史失败，不从零重复检查。

关键保护措施：

- 被审 PR 不能修改本次用于评审自己的规则；Code Review 从 base/default branch 读取 `REVIEW.md`，不从 PR 中的变更版本读取。
- Review 绑定具体 commit。评审过程中如果继续 push，旧 commit 的通过结果不能证明新 commit 已被审查。
- 先在本地执行低成本 tests、build、linter，再创建 PR，避免把本可本地发现的错误推给共享 Review/CI 资源。

这不仅是 Reviewer 选择问题，而是**验证基线的权限隔离和证据新鲜度问题**。

### 新门禁先 Observe，再逐步 Enforce

团队会给 commit 记录验证标记，连 `none` 也明确记录，以便查询未经验证的提交。其 commit gate 检查会话是否执行 `/code-review` 或 `/verify`，支持 off、observe、enforce：

- off：关闭门禁；
- observe：只记录哪些提交本来会被阻止，用于分析误报；
- enforce：实际阻止未满足要求的提交。

来源还描述了防止会话卡死的例外：同一 session 被阻止两次后，下一次提交会被允许通过。该例外有利于可恢复性，但也意味着它不是绝对不可绕过的安全边界；若采用类似机制，必须记录例外并由外部流程审计。

### 评测 Reviewer：同时测漏报与误报

团队追踪 merged changes 后续被 revert 的数量、maintainer 合并前拒绝的变更，以及规模匹配且保持稳定的已合并变更子集。

历史事故评测中，恢复当时的仓库状态，并为每个案例提供一句话 bug answer key；只有正确描述目标 bug 的 finding 才计分。稳定合并变更作为控制组，以发现过度报错。调参集与固定测试集分离，防止反复优化造成评测过拟合。

还要分别观察：
- 原始 findings 的 recall；
- 验证后的 findings recall；
- 最终 review 的 recall。

分阶段测量能发现某个 bug 虽被初始 Reviewer 找到，却在后续验证或汇总中丢失。Finding 的有效性与重要程度也应分开，团队使用 Important、Nit、Pre-existing 区分必须处理、细节建议和历史遗留问题。

### 将漏检转成规则，并定期清理

团队描述了两条规则提炼路径：

1. 从人工 review 评论和 PR revert 中寻找重复模式：至少出现在两个 PR，且能从 diff 识别，才成为候选规则；三个 Agent 尝试证伪，再由人通过 PR 审核批准。
2. 对关联已知事故的 PR，运行三个 bug finder；至少两个能找到 bug，才认为该问题可被检测。如果它们在小 diff 中漏检，说明存在值得补入 `REVIEW.md` 的规则缺口。

Flaky tests 不应通过跳过、加 sleep 或不断重试直到偶然通过来处理。团队称若无法找到根因，会删除该测试并记录原因。**这不应被理解为通用的自动删测授权**：有意义的覆盖可能因此丢失，实际采用时应保留原测试、失败证据、删除理由及责任人批准，或建立替代验证。

规则、测试套件和 Markdown 指令都需要定期整理，防止无限增长。

## 综合判断：Verification 是一套需要被治理的生产系统

1. **验证的对象是实际交付，而非静态产物**：测试、构建、lint 是证据的一部分；启动并操作真实应用，检查用户旅程和外部状态，才能覆盖单元测试看不到的集成与体验错误。
2. **多样化测试提供不同证据，不是互相替代**：E2E 观察真实流程，Property tests 探索不变量边界，Differential tests 比较迁移前后行为。每种方法都依赖自己的 Oracle，且都有盲区。
3. **验证器必须独立于被验证变更**：实现变更者不能静默修改本次审查所用规则；评审绑定 commit，基线来自受保护分支。换 Reviewer 模型家族不是唯一、也不是充分的独立性机制。
4. **验证循环必须可终止并可升级**：三轮修复仍失败就交给人类；Observe 先发现误报再 Enforce；门禁例外必须留痕，不能将“能恢复”误写成“绝对强制”。
5. **评测 Reviewer 本身**：用历史真实事故和稳定控制案例同时测正确发现与误报；区分原始发现、验证后发现和最终报告，避免只看单一总分。
6. **知识沉淀需要治理**：重复评论成为规则前要证明可从 diff 识别、能经反例挑战并获得 owner 审批；规则和测试也要定期修剪。

## 对本库及工程实践的启发（跨来源综合，非原文事实）

- 对 LLM Wiki：`wiki-lint`、Registry、source locator 与 Git diff 分别提供结构、来源、定位和版本证据；它们不能证明编译判断正确。概念性结论仍需回到原文、检查推理边界并交叉核对。
- 对 ServerFS / Coding Agent：提交应附带与具体 commit 对应的验证证据；先运行廉价检查，再运行受影响的端到端 smoke test；PR 不能自行降低其验证标准；历史事故和重复 review 反馈可以成为受保护的 diff-triggered regression checks。
- 对 n8n / 多 Worker：可迁移的是有界修复、失败升级和可核验终态；不能将一次运行内的三轮限制直接当成跨工单全局预算，累计状态仍需由权威调度系统维护。
- 对验证规则的治理：候选规则须有真实失败样例、触发条件、owner、反例及回归结果；固定评测集与调参集分离，防止只优化已知案例。

以上是设计启发，不代表已对当前 ServerFS、n8n 或 Wiki 部署这些门禁。

## 证据边界与未验证项

- 约 90% 的 Claude 编写/审查代码、39 项清单、通常只运行 3–10 项、三轮升级人工、三个 Agent 证伪等均为团队实践自述；没有给出相应的长期对照、误报/漏报率、成本或净收益数据。
- 结构化文件生成“最高提升 10 points”是 Anthropic 内部特定评测，不是通用 Coding Agent 成功率增益；评测集、模型、置信区间及 grader 独立性在本文中未完整披露。
- E2E、Property、Differential 是互补方法，不是独立正确性证明。需求、property、golden behavior 和测试数据仍可能错误或不完整。
- Observe → Enforce 的阶段策略是合理的风险治理建议，但来源没有提供门禁在长期运行中的误报率、绕过率或对吞吐的量化结果。
- 本轮未执行文章中的 Claude Code skill、Review gate 或测试，也未复现其内部数据。

## 关联概念

- [[Agent-Verification]]、[[Agent-PR-Review]]、[[Verifiable-Agent-Engineering]]
- [[Agent-Harness]]、[[Agent-Loops]]、[[Evaluation-Integrity]]
- [[20260930-openrouter-agent-regression-testing]]、[[20261015-google-agent-evaluation-beyond-vibe-check]]、[[20261020-tessl-verifying-intent-not-code]]
- [[20261112-openrouter-self-correcting-localization]]、[[20261112-openrouter-agent-infinite-loop]]
