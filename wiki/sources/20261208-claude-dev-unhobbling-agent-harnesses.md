---
type: source-summary
title: "Unhobbling agent harnesses"
canonical_url: "https://claude.dev/blog/unhobbling-agent-harnesses/"
author: "Lance Martin (Anthropic, Member of Technical Staff)"
published: 2026-12-08
created: 2026-12-30
updated: 2026-12-30
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - agent-harness
  - harness-engineering
  - agent-evaluation
  - agent-efficiency
source_locator:
  - "Opening / Figure 1：结构与模型代际的 Goldilocks zone 概念图"
  - "Patching a gap that Claude no longer has / Figs 2–3：verification rituals、每次 tool call review、reasoning scaffolds"
  - "Telling Claude how to solve problems / Figs 4–6：fixed workflow、narrow tools、mis-calibrated sub-agents、FLT 协调"
  - "Hiding or distorting resource signals / Figs 7–9：budget、elapsed time、boosters"
  - "Adding and removing structure：Overall guidance、Applying this guidance / Fig 10"
---

# Unhobbling agent harnesses：为什么强模型需要更少的流程束缚，却仍需要确定性边界

> [!info] 证据范围
> Lance Martin 于 **2026-12-08**发表于 Anthropic [claude.dev](https://claude.dev/blog/unhobbling-agent-harnesses/) 的工程实践文章。已从官方提供的 [Markdown 全文](https://claude.dev/blog/unhobbling-agent-harnesses.md) 取得完整原文（包括文本、图注、图形链接和审计命令）；私有 R2 `full`，没有另存图片/视频二进制。量化实验来自厂商自建 **toy support-desk**；图 10 作者主动**植入** 8 个 anti-pattern，不是随机抽样的生产系统或独立评估。这篇不是可推广到所有模型和任务的“越少规则越好”定律。

## 核心判断：Harness 要同时容纳不变量与不断变化的模型能力

文章的 **Goldilocks zone（适度结构）**是一个概念性倒 U 曲线：旧模型为了避免失控需要较多提示、流程与角色约束；新模型自身规划、检查、上下文利用和工具运用改善后，相同的结构会产生**冗余开销、错误路径依赖和自主能力上限**。曲线仅是示意，不是实测“最优结构量”的数值模型。Engineering objective 不是“无 Prompt、无检查、无工具、安全放任”，而是**以受控任务完成率、风险、成本和耗时度量**保留有价值的外部结构。

### 四层控制要分别裁决

| 层 | 必须保护/独立测试的内容 | 可以按模型能力重新校准的内容 |
|---|---|---|
| **业务/安全契约** | 需求、验收条件、敏感数据访问、授权、人审、资源端强制规则、外部副作用 | 冗长的重复劝导与无条件步骤 |
| **执行工具** | 简单明确且受限的权限、可靠错误、真实工具结果、隔离执行环境 | 不具独立特权/效果的琐碎单用途工具 |
| **Agent 过程** | 真实失败时有限复试、需要人判断的门槛、长任务真实状态和期限 | 每个工具调用前强制 reviewer、固定子 Agent 角色或强制解释推理 |
| **验收与反馈** | 完工验收、单元/集成或外部验证、回归证据及环境问题报告 | 没有失败信号也要求反复再查一次的 ritual |

**本库综合**：降低 prompt ceremony 不等于移除测试/审计/批准。应按模型 × 任务 × 环境 × 约束版本重做评测，先在可逆低风险路径删除非必要过程规则。

## 1. 为已不存在的模型缺口继续打补丁

### 1.1 Verification ritual：无具体失败信号时再查一次会浪费成本

早期 Claude 在长任务里有“报告完成但没有检查”的缺陷，Harness 因此加入“任何 refund/escalation 后必须再次查询订单”等细则。原文称 Opus 5 以后，模型经常自己检查工作，**现阶段建议删除重复的 verification ritual 指令**。在自建客服台小样本上，Opus 5.5 的无条件再查使平均成本从 **1.59¢→1.95¢/ticket，约 +23%**，没有观察到性能增益（Fig 2，覆盖 **44 tickets**）。

**正确裁决**：这是 *repeat lookup ritual* 的成本测量，**不是“不要检查退款是否生效”**。退款是具有外部副作用的事务：必须保留业务状态确认与幂等性约束；若工具已返回可验证成功状态，不应固定要求一次浪费性的“查相同记录”。若写入未知、超时、并发竞争或账号不匹配，应依事务状态做有针对性的 read-after-write、对账或人工升级；这是独立的正确性需要。

### 1.2 每工具调用强制 Reviewer：过程密集检查可能比最终验收更贵

团队此前曾在游戏构建器以中间阶段 evaluator 处理 Opus 4.5 长任务不稳定；后转为 Opus 4.6 完成整款应用时进行**一次最终检查**。自建 support-desk bench 的 `reviewer-checks-every-tool-call` 增加成本 **1.81¢→3.42¢，约 +89%**，没有提升准确度（Fig 3）。这些数值来自**不同条件**而非同一基础成本，不能将 +23% 和 +89% 相加为去除所有 review 的预期收益。

**边界**：效果只证明该玩具任务在这一设置下“每一工具调用都审查”缺少边际收益。资金、权限、生产部署、涉密及不可逆行动仍可需要**动作前独立批准**，不能全部延后为末尾质量评估；异常/失败后自动升级是条件检查，非冗余 ritual。完成时检查与每步过度检查是不同设计决策。

### 1.3 Reasoning scaffolds：不用人为要求“思考过程”表演

在模型具备原生 interleaved thinking 前，应用常用 `<brainstorm>` 标签或额外 `think tool` 强迫“可见推理”。原文称从 Claude 4 的 interleaved thinking 起，大多数情况不必再用单独 think tool，Opus 5.5 甚至可能拒绝要求书写完整推理链的指令。这是**产品与特定模型适配经验**，不是所有模型都有隐藏推理或都不需要结构化计划。仍可要求**可核验的决策依据、测试结果、简短风险评估**，而不要求暴露隐私性或不可审计的“脑内推理文本”。

## 2. 直接规定解题步骤，会把旧一代最佳实践变成新一代能力上限

### 2.1 Fixed process guidance：用目标和局部代码上下文代替无条件步骤

原文说 Claude Code 对 Opus 5 / Fable 5 代际删除了 **80% 以上 system prompt**，包括大量旧约束，未观察到编码评测的可测量退化；它没有给出本文可重算的原始基准、任务规模与统计功效。其示例是：旧规则默认“不要写注释”，新规则让 Agent 匹配项目中的 **comment density、naming、idiom**，把“该如何做”的判断交给具体仓库环境。

**机制**：明确目标、缘由、成功标准和真实约束；不强制所有任务走同样预设步骤。约束如果依赖系统外真实性（数据隐私、授权、生产审批、可重复构建）则继续由代码或资源端强制。不要从“删除旧 prompt 80%”得出“用户/Agent 的任何长说明都至少该删 80%”的定量法则。

### 2.2 FLT 多 Agent formalization：一般工具与模型自主分工

原文将费马大定理（FLT）的两次形式化流程对照：早期尝试需要 Prove2Me 组织分工/进度，由与 Fable 5.1 水平近似的内部模型完成；后续在**沿用此前证明部分内容**的情况下，用 **git + 共享 SQL 数据库**等一般工具，交给早期 Fable 5.2 自行建立协调数据库表及任务分派。作者说后一种更快、**输出 token 仅约前一种三分之一**，并呈现约 **1,000 Agent / 30 小时**中的数据库事件（Fig 5：约 **36,612 writes、311,734 reads**，notes 20,625 writes、177,177 reads）。

**解读注意**：两个实验的**模型能力、起始任务进度、共享工具和组织方式**同时变化，尤其新实验复用了之前证明的一部分，不能把 token 减少直接归因于“SQL 取代 Prove2Me”。数据库读写计数是消息/表操作，不是成功、独立贡献或所需 token 的直接指标。极大规模 multi-agent 示例不代表常规团队应部署 1,000 Agent；真正可迁移的是**把自组织协调所需的最小通用原语提供出来**，再通过产出及协调损失测是否值得固定编排。

### 2.3 Narrow tools：简单通用原语可胜过重叠小工具

消息工具、单用途动作或固定 workflow 对早期模型可能更友好，但也会限制可表达的组合。文章举例：在后续 FLT 试验中，Agent 获得共享 SQL 数据库而不是专用 messaging tool，自行创建 announcements、assignments、notes、subtasks 等表来协调。

**边界（本库判断）**：广泛能力与授权边界不可混同。通用 shell/SQL 必须接受身份、权限、沙箱、参数约束和可审计记录；在多租户/高风险环境尤其不可把 database admin、任意网络和凭据交给 Agent。窄工具若能强化数据完整性、隔离危险动作、提供可靠确定性算法或实测提高完成率，仍有正当价值。衡量的是**表达能力／工具搜索成本／可观测终态／权限风险**，而不是工具 schema 数越少越好。

### 2.4 Mis-calibrated sub-agents：固定代理分工可造成重复取证

作者引述多家企业客户经验，单 Agent + Skills 做上下文管理有时胜过提前规定的 specialist team。Support-desk 实验将查订单等 fact-finding **强制委派**给 specialist 时，成本从 **1.63¢→2.52¢/ticket（约 +55%）**；专家子 Agent 查完主 Agent 仍可能重复查同一订单（Fig 6）。

与“默认可委派，但由主 Agent 判断何时值得委派”相比，**强制委派**才是本实验操纵因素，不能推出“多 Agent 天生比单 Agent 低效”或“高并行/异构权限不应有专用子 Agent”。较大任务按**上下文边界**拆分，避免按组织架构照搬固定角色；要求明确交接输入、结果、来源和失败处理，只有它降低总时间或提高真实质量时才保留。

## 3. 隐藏或扭曲资源信号，会导致模型提前收工

### 3.1 Token budget：仅“看见”低预算就会触发行为变化

原文设计了 **12 tickets / shift × 18 shifts** 的客服台模拟，Agent 会收到剩余 token 倒数提示，但**限额没有被工具实际强制执行**。给 **6,000 tokens** 时每班后五个 ticket 总计 **37/90（41%）**解决；显示 **40,000 tokens** 时为 **90/90（100%）**，差 **59 个百分点**（Fig 8）。部分未完成工作被写入 handoff notes，**没有任何实际接收者继续处理**。

**因果边界**：实验操纵的是 Agent 感知到的剩余预算/行为信号，而不只是实际硬截断；并非证明更长上下文普遍提高 59pt，也没有测量同样 40k budget 的总成本。过小预算可能在真正资源耗尽前诱发提前停止。长期 worker 若存在真实续办服务，正确持久化/交接可能合理；无人消费的“后续处理”占位不能视为完成。

### 3.2 时间：把真实 deadline 暴露给 Agent 才能做合理调度

文章建议在有 timeout 的 Harness 中显式提供**elapsed time / time remaining**，令 Agent 自主决定启动或中止耗时步骤、规划 sub-agent 并行，以及留时间验证。文章没有给对应 Fig 7 的随机对照量化结果。真实的运行时间信号不能被随意虚构或过于频繁转述；时间窗口是否硬约束和是否可恢复由 runtime 事实决定。与本 Wiki 的 hourly 工单执行等长任务可映射为可观测租约、截止和取消语义，但**本次只沉淀知识，不直接变更现有 n8n 或 Worker 策略**。

### 3.3 Boosters：强调词不等于可校准推理强度

使用 “IMPORTANT / MUST / CRITICAL” 或 `be extra careful` 试图提升认真程度，成为不经标定的额外 effort 信号。Support-desk 实验中追加该指令导致每个 refund ticket 又查询历史，平均成本 **1.59¢→1.77¢，约 +11%**（Fig 9）。作者推荐优先使用适当模型的**effort parameter** 或模型能力本身，而不是随处堆叠重要性强调。

**区分**：标识真正不可逾越的安全规则是规范说明，不应因文章就移除紧急风险/禁止授权的硬约束；应避免用夸张词代替实际可执行的业务拒绝/验收条件。

## 4. 官方建议与 Audit 工具：先诊断再跑 A/B，不要大规模自动删规则

“Adding and removing structure / Overall guidance”的建议按以下逻辑使用：

| 类别 | 优先保留 | 重新评估或删除 |
|---|---|---|
| Verification | 有清晰完成标准的最终检查，失败信息回传，有限重试 | 无差别重复确认、没有状态必要的中途独立 reviewer |
| Effort | 可控制的模型 effort/预算 | boosters、要求外显完整推理的模板 |
| Process | 目标、为什么、验收结果、与风险相关的约束 | 每个任务固定步骤、历史错误演化为永久提示 |
| Tools | 充分表达任务的一般工具、适用的狭窄确定性接口 | 大量重叠、只负责包装简单操作的专用工具 |
| Delegation | 按上下文/并行收益委派，按需采用独立角色 | 必须每次调用子 Agent、固定组织图分工 |
| Resource | 真实时限、剩余预算、合理的硬后备限额 | 隐藏截止、过紧可见 token 上限、不可兑现交接 |

官方文中指出 Claude Code 使用 `/doctor prompt-audit`，Claude Platform `/claude-api prompt-audit` 和 `/claude-api harness-audit`（需先 `claude update`，对应官方 [claude-api Skill](https://github.com/anthropics/skills/tree/main/skills/claude-api)）。这些命令**本文没有实际在本 Wiki 环境执行**，不宣称已安装、可直接在其他 Coding Agent 上运行或已经修改任何提示。

作者主动向 toy support-desk **分别注入 5 个 prompt + 3 个 harness anti-pattern**，再用 audits 提出修复，报告平均：
- **成本 2.23¢→1.72¢/ticket，约 −23%**；
- **accuracy 99.1%→99.9%，增加约 0.8 个百分点**。

重要：Fig 10 每根柱是不同反模式**单独植入并测量**后平均，不是一个真实运行系统同时含 8 个问题、一次改动就节约 23%。植入由作者自行构造，工具也基于其建议开发，存在**评测样本和审计规则之间的匹配优势**；很可能高估对复杂生产 Harness 的外推效果。比较前后自家任务的成功率、风险、时间、平均及尾延迟、成本，并分组消融再决定是否持续删除某个控制。

### Unattended 运行时要暴露真正的环境失败反馈

文章额外建议在无人值守 Agent 运行中提供**report problems** 通道，用于缺失文件、过期凭据、工具无错误静默失败等情况。若留存报告，审计工具可以把它作为 Harness 缺陷证据。该反馈能力不必扩张成庞大的自演化平台；可按现有工单失败日志、错误分类和真实终态实现最小报告，确保不泄露凭据，也不允许故障报告自动更改资源端策略。

## 5. 与既有 LLM WiKi 的知识关系

| 既有节点 | 本文增加的可复用判断 | 不重复之处 |
|---|---|---|
| [[Agent-Harness]] | Goldilocks 区间随模型能力移动，强模型可能需要**更少的流程性干预**，但不变业务/安全边界仍需持续强制 | 既有代码审查/工具/存储模型仍成立；不是删掉 Harness |
| [[Harness-Engineering]] | 实际前后 A/B/消融：分开评估模型缺口补丁、工具过度分拆、强制委派、错误资源信号 | 早期 Harness 核心是补缺口，本篇是“模型升级后必须评估删结构”的反向维度 |
| [[Agent-Ergonomics]] | 一般工具 + 可发现真实成本/时限，更适合强模型；用“能自主组合”作为可用性要求 | 小工具仍对高风险边界和领域确定性计算有意义 |
| [[Multi-Agent-System-Pathology]] | **强制 specialist 事实查找**导致重复检索 +55% 成本；FLT 自主 SQL 协调 vs 预设平台无可比性控制 | 不是证明多 Agent 无价值或 FLT 模型提升因 SQL 导致 |
| [[20261204-latentspace-artificial-analysis-v5]] | Benchmark 的模型/Runner/Harness 版本会改变效率；须对 toy ablations 区分测量条件 | 该来源原文是第三方评测描述，不将不同任务横比成一项性能指标 |
| [[20261229-latentspace-kwindla-daily-deepgram-pipecat]] | 并非所有“更少流程”适合 deadline-sensitive 语音 Agent；实时打断、时限和安全语义仍有实际必要 | 两者对 Harness 最小化的任务适用域不同 |

**可执行但暂不自动实施的本库候选**：在未来对 LLM WiKi 的 Worker Prompt、n8n 工作流和 Coding Agent Skill 做版本化审计时，可用“**硬约束保留、重复仪式删除、委派按实际上下文触发、真实资源信号可见、终态测试不放松**”作审查维度；先采样真实任务做 ablation，再移除实测无价值的旧规则。**本次任务仅为剪藏/编译**，不以未经授权的“最佳实践”直接修改自动化系统或用户其他仓库。

## 6. 争议与不确定性

1. **实验规模/领域**：44 ticket 的复查 ritual、18 shifts 的 token countdown 和其他成本对照仅来自 toy support-desk；重复运行数、置信区间、错误类别的完整分布不明。
2. **性能基线**：几种反模式使用不同 cost baselines，不得加和成本百分比或把 Fig 10 成果视为真实生产部署收益。
3. **跨代混杂**：FLT 的先前成果被复用、模型版本变化和工具不同，不能单独归因“通用工具有效”。
4. **授权不应被柔化**：本篇讨论多余规划与复查，不授权在高风险动作前取消硬质审批、事务对账或独立测试。
5. **模型专属性**：Opus/Fable 5 的 thinking、effort、内建工具和 system prompt 行为与其他模型不等价；不能把此文变成新模型必须更少步骤的无条件断言。
6. **Audit 建议本身待验证**：自动 audit 仅诊断可能的冗余，任何修改都应由对应 harness 的测试结果评判；未来模型更新须重新检查保留/删除结论。
7. **真实失败通道应具证据性**：无人值守 Agent 环境问题要包含任务身份、失败类型、最小可重放上下文、修复是否真正解决，并避免上传敏感凭据。

**结论**：一个好的 Harness 不应只会“加入更多控制”来补模型缺口，也必须具备**随着模型能力提升主动删除无收益流程的机制**。最少结构不是目标本身；最优问题是每一条外部约束能否证明它改善了真实任务质量、安全性或资源效率。
