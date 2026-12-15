---
type: entity
title: Software-Factory
aliases:
  - Software Factory
  - 软件工厂
definition: "Agent 驱动的软件生产系统：把可程序化、可验证的软件任务组织为可持续运行的 Agent 流水线，覆盖从问题输入到构建、测试、部署与维护的多个环节；人类角色从逐步操作转向目标定义、验证、风险决策与例外处理。"
created: 2026-08-13
updated: 2026-12-15
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - organization
  - automation
related_entities:
  - "[[Shared-Understanding]]"
  - "[[User-Story-Mapping]]"
  - "[[Agent-Development-Lifecycle]]"
  - "[[Agent-Orchestration]]"
  - "[[Agent-Verification]]"
  - "[[Agent-Unit-of-Work]]"
  - "[[Machine-Readable-Processes]]"
  - "[[Agent-Legibility]]"
source_raw:
  - "[[20261125-anthropic-migrating-api-to-rust]]"
  - "[[20261125-addy-osmani-claude-ship-guide]]"
  - "[[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]]"
  - "[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]"
  - "[[20261120-figma-workflow-lab-specs-figma-agent]]"
  - "[[20261120-arstechnica-ai-supply-chain-canary-leaks]]"
  - "[[20261120-runway-software-factory]]"
  - "[[20261210-latentspace-lovable-fabian-hedin-engineering-software-factory]]"
  - "[[20261120-browser-use-browser-use-1-0]]"
  - "[[20261119-pragmaticengineer-harjot-gill]]"
  - "[[20260804-agent-development-lifecycle-adlc]]"
  - "[[20260804-astro-software-factory-issue-triage]]"
  - "[[20260805-how-we-use-ai-cloudflare-os]]"
  - "[[20260828-uber-software-factory]]"
  - "[[20260914-anthropic-test-impact-analysis-ci]]"
  - "[[20260915-openai-software-factory]]"
---

# Software-Factory（软件工厂）

## Messages API：三重验证闭环与可执行知识代谢（2026-11）

[[20261125-anthropic-migrating-api-to-rust]]（Fig. 8–16）为五层软件工厂提供生产实践实例：生产 diff 的最小必要形状→聚类/分派→sandbox 合成复现与快速差分→人工审查接缝→真实环境按版本、请求特征复核→修复关闭或复发；记忆环保存纠正的 rationale，关联已知根因，搜索相似错误，将反复问题写为受保护测试/lint/merge check。约 60 条评论聚类产生规则草案由工程师编辑批准，双端新增功能需同步或授权豁免。验证器通过但静态复制工具描述的临时方案被拒，工厂不能自行以短期 parity 换长期架构目标。以真实确认修复、回归、总成本和用户结果计效，不以任务关闭、合入 changes 或 Agent 数代替；源于同一迁移项目，与 Lesse 访谈为互补而非独立样本。

## Claude Ship：Post-PR 职责分离及知识代谢（2026-11）

[[20261125-addy-osmani-claude-ship-guide]]（The post-PR process、In your repo、Across your team's PRs）补充 [[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]] 的实现实例：审查发现、持续修复、政策批准、资源端合并分离。以有界 watch 处理 CI/冲突/反馈，遇架构争议、未解决安全问题及持续失败升级。重复摩擦按适用职责沉淀 review rules、verify skill、steward skill 或可执行策略；默认分支保护规则，变更需独立授权并回归。作者建议重复至少两次才考虑规则，非普遍阈值；单次高危缺陷可立即修复强制控制。以真实净收益和失败率衡量工厂改进，不用 Agent 数、自动批准率代替结果。厂商产品指南非独立效果评估。

## Anthropic：风险分流、系统所有权与 Meta Work（2026-11）

[[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]]（附件 L261–401）描述从项目目标出发的 Agent 交付、机械变更风险分类、持续 CI/QA 及 on-call 分诊；当前仅部分低风险变更无人审核，风险较高或未建立信任的系统仍需人工审查。系统 owner 承担生产责任，不随作者是工程师、PM、其他团队或 Agent 而消失。公司级 Developer Acceleration 提供公共工具，Platform Acceleration 面向领域瓶颈，一线工程师探索局部改进。持续 QA Agent 仍在试验，on-call 主要已推进噪声分诊而非全自动修复。

**本库综合**：分开业务任务闭环与工厂改进闭环；以真实摩擦、净价值、独立验收和回归证据晋升工具或确定性规则。风险分类器不能自行放宽权限或验收；未知风险及高后果变更触发独立审批，绑定实际版本，CI 不得通过削弱测试变绿。系统 owner 负责实际运行质量、异常升级及维护。人退出执行环节不等于退出责任。单公司负责人自报，非自治比例或通用组织模式实证。

> [!definition] 定义
> **Software Factory** 是 agent 驱动的软件生产系统：把可程序化、可验证的软件任务组织成持续运行的流水线，可覆盖从问题输入到构建、测试、部署与维护的多个环节。人类通常从逐步操作迁移到目标与边界定义、验证、风险决策和例外处理；实际自动化范围取决于任务可复现性、验证能力与组织基础设施。与 [[Agent-Development-Lifecycle|ADLC]] 互为表里——ADLC 是生命周期范式，Software Factory 是建立在该范式之上的生产架构。

## 关键机制

### 输入输出全链委托
- 输入：production error / customer bug report / feature idea
- 输出：已修复、已预览、已部署、已维护的软件
- 关键：围绕可验证的工作单元扩展委派范围，而非预设全流程无需人工；明确可达权限、停机、结果验收和例外责任。

### 平台七项设计目标（Cloudflare, 2026-08-04）
1. **Programmatic**——ClickOps 对 agent 是 non-starter，一切操作要有 API
2. **Horizontally scalable**——每个 agent 有与生产一致的独立 preview
3. **Reproducible**——4G 模拟 / 地理 IP 类 bug 需能复现
4. **Real-time, push-based**——事件触发 agent 而非等人盯 dashboard
5. **Atomic**——每个变更独立可测/可发布/可观察/可回滚
6. **Permissioned**——agent 能 escalte 获得更多权限以完成工作
7. **Self-improving**——agent 从经验中学习（像人从 on-call 中学习）

### 案例：Astro 的 issue triage 工厂（2026-08-04）
- 分阶段子代理串行（reproduce → diagnose → verify → fix），通过 `report.md` 传递发现；隔离是降低强行修复偏见的设计，不证明错误独立
- 状态外置在 issue labels 和 comments（`triage needed` → `fix verified`）；无本地持久状态不等于无状态系统
- 作者报告 open issues 200+ → ~30（约85%下降）；5+ 年首次达到零是当时的预测而非结果；存量下降不能单独识别解决率、漏诊或新问题流入
- 失败诊断：不透明抽象、缺文档和测试不足是维护者提出的候选原因；另需检验模型、权限、上下文和环境差异。补丁预览经 reporter 确认才开关联 PR，不等于已合并或生产部署

### 案例：Uber 的托管 Agent 车队与成本控制（2026-08-28）
- **规模化对象**：超过 70% 的 pull requests 归因于本地或云 Agent；已构建 3,600 多个 Agent skills，每日执行超过 30,000 次；2026 年 2 月至 8 月，周活跃用户增长 7 倍、周 Agent 请求增长 9.4 倍，而总 AI 支出自 4 月起相对稳定。
- **管理方式**：把 code review、自愈 CI、E2E PR 视觉验证、on-call 分诊、bug 调试和代码维护等工作迁入 managed agents；每个 Agent 用真实工作构建 benchmark，在统一 harness 中比较模型，并按完成任务成本、输出质量和可靠性选择 Pareto 最优模型。
- **成本控制面**：统一 MCP gateway、按需工具搜索、CLI tool resolution、code-mode、prompt cache TTL、实时花费计数和 session anti-pattern dashboard 共同减少 schema、轮询、上下文重传和错误循环。
- **重要判断**：当 Agent 从“工程师交互式助手”变成“托管车队”后，软件工厂的核心能力从生成代码转向管理任务分配、验证基准、上下文供给和单位完成成本。
  - **证据**：[[20260828-uber-software-factory]]（“Introduction”“Benchmark-Driven Model Selection”“Conclusion”）。
  - **边界**：规模、成本与质量数据均为 Uber 自报；这套收益依赖其代码库、MCP gateway、数据图谱和内部 harness，不能直接外推到一般团队。

## OpenAI/Anthropic：软件工厂的两个新瓶颈（2026-09）

**判断**：软件工厂的扩大不是“多生成代码”，而是把长程 Agent、风险分层、CI/测试新鲜度、部署观察和生产反馈连成可回退闭环。

- **证据**：[[20260915-openai-software-factory]]、[[20260914-anthropic-test-impact-analysis-ci]]。
- **边界**：OpenAI 材料是付费外部报告且只呈现部分内容；Anthropic 数据来自内部自报；两者都不能直接代表一般团队的收益。

## CodeRabbit：按任务可验证性分流，并用发布闭环管理工厂（2026-11）

[[20261119-pragmaticengineer-harjot-gill]]（访谈 15:02–24:08、33:29–34:54、40:04–45:00）将交互式 Potter's Wheel（开放目标与人类审美/权衡）与目标明确的 Software Factory（可检验任务持续迭代）区分。分流依据是目标确定性、反馈可得性、风险和验证代价，不是前端/后端或任务复杂程度。TLA+、确定性模拟、emulator、真实环境测试、渐进发布及生产观测是互补反馈环，而非任一层通过即正确。

受访者自报个人月 PR 超过 5,000、约 40 人工程团队、发布每 30–45 分钟、CI 约 4 分钟；大量 PR 是 CI、测试、缓存等工厂自身维护，非 5,000 项功能或发布。局部实现加速可能使 merge queue、CPU/RAM、人工风险裁决和生产观测成为限制，不能用 Agent 忙碌率代替有效产出。持续工厂应支持异步接班、持久状态、预算、停止与责任边界，而不是要求个人持续唤醒；大额 AI 支出及自建基础设施为其 DevTools 竞争情境，并非普遍经济性结论。

**证据边界**：CodeRabbit CEO 自述，未核账单、PR 和事故明细；其质量改善尚待测量。与 [[Agent-PR-Review]] 的动态发布授权及 [[Agent-Verification]] 的独立验证配合，生产反馈不能替代事前门禁，回滚不能撤销全部副作用。

## Runway：七站交付流水线与分阶段自治（2026-11）

[[20261120-runway-software-factory]] 展示了把交付流水线逐站交给 Agent 的生产案例：写代码、收敛 CI、AI review、按风险审批、浏览器 QA、主干故障修复，最后由 coordinator 读取 issue tracker、分派任务并排序合并。它不是一次性“全自动开关”，而是每站都有自己的验证、风险门和回退机制。

**关键控制**：
- 先以只读 shadow mode 观察 coordinator 的拟议动作，再逐步授权写入。
- 在真正合并的精确 commit 上重新检查门禁；外部动作要求可安全重复。
- Low / medium / high 风险分流；数据库迁移、密钥、身份认证等关键代码保留人类与 code owners 审批。
- QA 在独立 preview 中复验；主干告警先诊断和修复，无法按规则解决时再升级给人；发布系统支持自动回滚。
- Friction map 根据 Agent 的耗时、review 发现、返工和收敛时间定位代码库摩擦，转换为有证据、边界和测试的清理任务。

**公司自报指标**：Cloud Agent 合并 PR 占比从 6 月 0.1% 到 10 月 38%；六个共同仓库每周合并 PR 从 9 月约 929 到 10 月中旬后约 2,235；首次审批等待中位数从 2 小时以上降至约 5 分钟。AI Reviewer 评论线程处理率为 93%（9 月 84%）；9–10 月 977 个 AI 审批 PR 中有 15 个受到人类异议。首四天 QA loop 发现 86 个 bug、74 个修复、67 个 rerun-verified；前两周 coordinator 派发 14,000+ tasks、形成约 1,900 个 PR。

**综合判断**：这是 [[Software-Development-Autonomy-Levels]] 中 Pipeline Autonomy 的阶段性实例：实现、CI、部分 review/approval、QA 和修复可被系统承接，但需求定义、架构决策、高风险变更及策略例外仍由人类负责。Agent 数量或 PR 占比不能代替质量、风险调整后的缺陷率与长期维护结果。

**证据边界**：数据均为 Runway 自报，文章没有提供完整 PR 原始数据、独立复现或完整风险分层表。15/977 的人类异议率不是 AI 审批正确率；AI-only revert rate 约 0.10% 也不能脱离低风险样本结构与人工审批直接比较。

## Lovable：面向用户的全栈软件工厂（2026-12）

[[20261210-latentspace-lovable-fabian-hedin-engineering-software-factory]]（07:18–13:24、23:22–26:37）展示了与 Runway 内部研发流水线不同的工厂形态：Lovable 把 Agent 生成、开发/预览/生产环境、Postgres、推理、邮件、支付、Analytics 和 A/B Testing 整合为用户从想法到经营产品的连续路径。它的自动化对象不只是研发团队的 Issue/PR，而是用户正在构建的应用及其业务结果。

**关键机制**：
- Agent 与 Computer 可分叉，多候选并行探索后合并；Fleet RAG 将应用运行中发现的错误和最新文档带入后续任务。
- 用 Build / Type Error 等机器判据验证实现；更高层则用产品指标和付费信号判断是否真的创造价值。
- 通过小模型路由、Eval Set 和 A/B Testing 管理不同任务的质量、延迟与推理成本。
- 将部署、数据库、邮件、支付和分析纳入同一平台，减少用户在外部 SaaS 之间复制 API Key、配置账单和拼接工作流的摩擦。

**与 Runway 的差异**：Runway 侧重内部工程交付的 CI、Review、风险审批、Browser QA、Merge 与回滚；Lovable 侧重用户应用的生成、运行和经营。二者共同说明 Software Factory 的价值不是“多开 Agent”，而是把任务、环境、验证与反馈接成可持续闭环。Lovable 的业务 Outcome 比 CI 更难判定，不能用编译通过率替代商业价值。

**基础设施案例**：访谈提到 Lovable 将 Vite 以 Rust 重写为 Orange Juice，利用编译器输入输出等价和既有测试验证行为，并针对百万级日执行量优化资源。它支持“可验证的工具适合专用优化”的判断，不支持“所有性能问题都应 Rust 重写”；Fork 后的上游同步、许可证、安全更新和维护责任仍需承担。

**证据边界**：上述架构和运营经验来自 CTO 访谈，没有公开完整架构图、并行 Agent 成功率、业务指标实验设计或 Orange Juice 的可复现性能基准。业务注册、银行和支付卡等内容属于下一阶段方向，不应当作已普遍交付能力。

## Discovery 与实施契约：Story Map、Spec、Plan 的分工（2026-12）

[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L646–926）补充了软件工厂的需求入口：在把功能请求转成工单之前，先表达用户要完成的完整任务、参与角色、关键步骤和可发布切片。User Story Map 帮助建立问题与旅程的共同模型；它不是实现规格，也不证明需求已被验证。

结合 [[20261120-figma-workflow-lab-specs-figma-agent]]，可区分五类工件：

| 工件 | 主要职责 | 验收重点 |
|---|---|---|
| User Story Map | 用户目标、任务旅程、角色和发布切片 | 是否覆盖真实任务与关键失败路径 |
| Spec | 已确认的数据、行为、设计、约束和验收条件 | 来源、版本、边界和可验证性 |
| Plan | 执行步骤、依赖、顺序和检查点 | 是否可恢复、可调整、不过度预设 |
| State | 实际进度、产物、证据、失败与未决事项 | 是否与外部真实状态一致 |
| Policy | 权限、审批、风险和责任归属 | 是否由独立控制执行，而非文档自我授权 |

**综合判断**：Story Map 主要回答用户要完成什么，Spec 说明要实现什么，Plan 说明如何执行，State 记录做到了什么，Policy 决定哪些行动被允许。共享同一张地图或 Spec 仍不保证人类与 Agent 理解一致；高价值任务应通过独立复述、场景测试和实际结果验证共同理解。参见 [[User-Story-Mapping]]、[[Shared-Understanding]]。

**证据边界**：Story Map 的效果来自实践者方法建议；Figma 的 Spec 工作流是厂商示范。此处是跨来源架构综合，不是已经验证的通用软件工厂标准。

## 综合架构：从薄执行接口到结果闭环（2026-12）

> [!summary] 参考模型（跨案例综合，非任何厂商的原始架构）
> 软件工厂的设计目标是持续交付可验证、获授权且有实际价值的软件变更。执行接口可以越来越薄，任务状态、权限、证据、发布与反馈契约却不能随之消失。自治范围取决于任务可判定性、风险、验证容量和真实结果反馈，而非 Agent 数量或工具数量。

### 三个案例解决的是不同层次的问题

| 来源及定位 | 实际解决的问题 | 可以迁移的机制 | 不应外推 |
|---|---|---|---|
| [[20261120-browser-use-browser-use-1-0]]（What changed；Half our helpers；What the agent does with raw CDP；When a dedicated tool still wins） | 浏览器执行受预定义动作菜单限制 | 持久代码执行环境、可组合原语；用真实调用与失败轨迹决定是否保留专用工具 | 一次版本对比不识别工具数量的因果效应；不代表取消权限控制、专用能力或所有 helper |
| [[20261120-runway-software-factory]]（Let Agents Get to Green 至 Let Agents Run the Factory；The Engineer’s Role） | 代码生成加速后，人工交接、审批、QA 与协调成为瓶颈 | 逐站验收、风险门、精确版本重验、独立 preview、幂等、回滚及 friction map | PR 吞吐、自报 revert rate 和局部自治不证明全生命周期无人交付或业务收益 |
| [[20261210-latentspace-lovable-fabian-hedin-engineering-software-factory]]（07:18–09:14、09:43–13:24、21:44–23:21、26:37–33:09） | 应用生成之后仍有环境、集成和经营摩擦 | Agent/Computer Fork、Fleet RAG、模型适配与路由、全栈运行原语、产品反馈 | 并行示例不是 scaling law；真实付费不是单次改动的因果证明；未来经营能力不是已实现功能 |

三者并非三套互斥的框架：Browser Use 主要改变执行面（如何操作环境）；Runway 主要改变控制面（何时允许状态推进）；Lovable 将工厂的目标和反馈面扩展到产品结果（为什么值得构建）。这三个维度可以独立演化。

### 五个逻辑层与三个反馈环

```text
[1] Demand & Contract  ← 用户需求 / 责任人 / 授权边界
        ↓ 任务、验收、风险、预算
[2] Control Plane      ↔ 状态 / 证据 / 升级 / 暂停
        ↓ 调度已授权任务         ↑ 验证与发布回执
[3] Execution Plane  ──候选──→ [4] Verification & Release
        ↑                          │
        └──────── 失败证据 ────────┘
                                   ↓ 已发布版本
                         [5] Outcome & Learning
                           ├─ 用户与业务结果 → [1]
                           └─ 摩擦与故障证据 → 工厂改进（[2]–[4]）
```

| 逻辑层 | 最小职责与产物 | 不可省略的边界 |
|---|---|---|
| Demand & Contract（意图与契约） | 问题、责任人、基线、目标、范围、不变量、验收和授权等级 | 目标不明确时先探索，不能用 Agent 自拟的成功判据替代真实意图 |
| Control Plane（控制面） | 持久任务状态、依赖、租约、模型/资源选择、预算、重试/停止、合并顺序、策略判定 | 模型建议不直接改变授权；重复执行必须安全；陈旧结果不能推进新版本状态 |
| Execution Plane（执行面） | 可替换模型、最小充分工具、隔离工作区/浏览器、按需上下文、候选 artifact 和 trace | 工具少不等于权限小；通用代码执行仍需受控身份、网络、凭据与副作用；分叉按收益和验证容量决定 |
| Verification & Release（验证与发布） | 受保护的规格/测试、CI、审查、真实环境 QA、风险分流、精确版本验收、渐进发布及回执 | 验收与授权分开；不能仅凭作者自评放行；验证版本必须与发布版本一致；回滚不能撤销所有外部副作用 |
| Outcome & Learning（结果与学习） | 生产健康、实际用户行为、业务结果、失败归因、可复验的知识/评测/规则改进 | 观察相关性不等于因果；失败轨迹不能未经验证自动晋升为知识或扩大权限 |

这些是逻辑职责，不要求五套服务、五个 Agent 或固定顺序的五次模型调用。一个进程、已有 CI、工单系统和数据库即可承担多个职责；物理拆分应有可说明的收益，例如故障隔离、权限边界、独立交付或实测容量需求，而非为了对应逻辑层。

三个嵌套反馈环：

- **实现环（秒至小时量级，仅示例）**：执行 → 测试/诊断 → 修复 → 复验。收敛于受保护的技术契约；失败不进展或预算耗尽时终止/升级，不无限自纠错。
- **交付环（按风险及发布节奏）**：工单 → 候选 → review/QA → 授权发布 → 生产观测 → 修复/回退。围绕真实提交与部署标识闭合，而不是围绕 Agent 声称的完成闭合。
- **结果与工厂改进环（按反馈成熟时间）**：用户/业务结果 → 重新判断需求；重复工程摩擦 → 定位根因 → 小范围改进工具、知识、环境、评测或策略 → 对照/回归验证。两条反馈的对象不同，分别衡量产品价值和工厂能力，不能用工厂吞吐代替用户价值。

### 薄 Harness 与强治理：把复杂性放在正确的位置

Browser Use 的减法针对模型可自行组合的动作封装；Runway 的加法针对跨任务状态、权限、版本与外部副作用。Lovable 的 de-harnessing 则减少对特定模型家族的过拟合。综合原则是：

- **模型可推理的策略**：提示、按需文档、组合原语，默认不为每次偶然失败增加一种工具或 Agent。
- **机器可确定的规则**：版本、Schema、不变量、预算、授权、租约、幂等、状态转换等优先用程序/策略强制执行，而非重复自然语言要求。
- **缺失能力或高风险动作**：提供窄而可审计的专用接口；把不可逆动作放在单独授权边界。不以原生原语的表达力作为扩大权限的理由。
- **模型无法稳定判定的目标**：使用外部证据、独立评审、用户判断或受控实验；允许 unknown、blocked、no-go，而不是强迫每次运行产生修改。

一项反例：即使某 Agent 能通过 raw CDP 完成任意浏览器操作，也不意味着它可以自行修改生产数据。即使某 PR 通过全部测试，也不意味着用户需求正确或支付操作获授权。参见 [[Tool-Use-Architecture]]、[[Agent-Harness]]、[[Agent-Verification]]。

### 参考架构补充：需求上下文与推理数据边界（2026-12）

- **需求契约不是单一 Prompt**：[[20261120-figma-workflow-lab-specs-figma-agent]]（Gathering context on the canvas；Reviewing the plan and handing it off；The path to production）演示将 PRD、数据、技术流程、带注释设计、交互原型与组件规则汇成可共同审阅的 Spec，通过 MCP 交接给 Coding Agent。它为 Demand & Contract 提供多源可引用工件的产品实例，而非生产提效证据。保持已确认与未决决定、来源版本、验收及授权分离；参见 [[Plan-as-Agent-Checkpoint]]。
- **执行面还需明确数据处理链**：[[20261120-arstechnica-ai-supply-chain-canary-leaks]]（The Wild West in the age of AI）及其引用的 Dragos 实验揭示，网关、转售与托管路径可以改变数据接收方，即使模型、ZDR 标签相同。Control Plane 的模型路由应先过滤数据许可路径，再优化成本/质量；Execution Plane 的外部上下文读取和传输应最小化；Verification 应核实际路径及异常证据，不能以成功生成代码证明数据边界。详见 [[Agent-Data-Minimization]]、[[Enterprise-AI-Model-Sourcing]]。

**综合原则**：上下文丰富度与数据暴露范围是两个独立控制轴。完整的意图需要充分证据，但单个执行者只应取得当前任务所需且被授权的数据。两篇分别为虚构工作流和针对特定供应链的研究报道，并无共同架构实验；这里是对参考模型的边界补充，不是厂商实现事实。

### 工单合同与可观测状态

最低限度保留任务 ID、目标与可检验完成标准、基线版本、允许范围与风险、预算/截止条件、任务 owner、候选版本、验证结果与证据指针、审批/发布回执、失败原因及实际 Outcome。工单和 trace 是事实记录，模型会话是临时工作状态；不要求重复存储全部上下文。敏感信息不进入公开 trace。

建议的状态语义（综合示例，不是 Runway 或 Lovable 的实际 Schema）：

```text
主路径：ready → claimed → candidate → verified → authorized → released → observed → closed
分支：执行或验证失败 → retryable / failed / exhausted
      retryable → 重新认领或在原租约内修复（受累计预算约束）
      缺证据 / 权限 / 外部依赖 → blocked → 条件恢复后重新检查
      发布异常 → rollback / fix-forward → 重新验证与观测
      无法确定外部结果 → unknown → 对账或人工裁决
```

只读任务可以在 verified 后结案；不需要发布的交付不强制经过生产环节。授权必须绑定目标、对象、版本、权限范围及有效期，新的候选或前置状态变化按策略使旧证据/批准失效。发布回执与结果观察分开；未具备成熟反馈时记录待观测，而非伪造成功。重新认领不得静默重置累计预算或重复已完成副作用。

### 自治与并行应怎样决策

| 任务特征 | 建议工作模式 | 允许扩大自治的条件 |
|---|---|---|
| 目标清晰、可逆、可靠机器判据（例如编译器行为等价） | 有界自动实现/修复；必要时在隔离环境并行探索 | Oracle 已校验，候选独立可比较，容量、成本及合并冲突可控 |
| 目标清晰但生产影响大或验证不完备（例如数据库迁移、身份策略） | 自动生成候选与证据，受保护审批后分阶段上线 | 风险策略、真实环境验证、恢复演练和授权边界独立成立 |
| 目标开放、审美或商业结果不明确 | 人机协作探索；生成少量可比较方案、设计真实反馈实验 | 人类选择或预先定义的有效反馈能区分候选；不能只靠点击量等代理指标 |
| 没有可信验证、缺少权限或副作用不可控 | 只读调查、隔离试验或暂停升级 | 先补足证据、环境或授权，不通过增加并发绕过门槛 |

Fan-out 不是默认项。单路径足够时避免并行开销；并行只有在候选可隔离、有可靠比较机制、预期收益超过推理/执行/验证/整合成本时值得启用。不同模型或不同 Agent 的错误也可能相关。合并后重验组合结果，不能假定局部正确性可直接合成。与 [[Software-Development-Autonomy-Levels]] 对应，这是一种按实际职责逐站授权的方法，不是追求 Demand Autonomy 的强制升级路线。

### 工厂验收与最小建设顺序

采用任务级分母（固定任务集、风险、基线、观察窗口和验收口径），至少区分：已验收任务/进入任务、实际交付周期与各站等待、失败/超时/未知终态、返工和人工介入、风险分层缺陷及回退、每个验收任务的总成本（生成、验证、失败和维护）。产品价值另测激活/留存/付费或领域结果及负面指标；不把 PR 数、Token 数、Agent 工时或自动审批占比当作成功指标。

最小落地路径：先选低风险高重复且有可靠 Oracle 的工单，跑通实现、真实验证和证据留存；再解决重复交接与状态恢复，通过只读 shadow mode 及受控试运行验证自动调度、幂等和风险门；只有观察到真实瓶颈才增加并行、模型路由、环境优化与更复杂的协调；最后才考虑产品级实验与 Outcome Loop。任何一阶段都可以停在足够有效的形态。

**可检验的反事实与验证建议（尚未执行）**：固定模型/版本、任务、风险、预算、测试和环境，对照原工作流与最小执行原语、或人工交接与受控自动交接，分别重复测量上述指标。工具删减与默认配置变化需分离；自动审批需比较同风险任务并观察漏检，而非只看 revert；产品实验需分离流量构成、季节性和其他同期变更。若薄接口降低成功率或扩大越权、并行增加总交付成本、自动门禁漏检，或业务指标改善不能归因，应保留或恢复必要的专用工具/人工控制，收缩自治范围。

**证据边界**：本节为参考架构与可检验设计假设，不是三家公司共同采用的架构规范，也没有做跨案例对照实验。Browser Use 版本评测同三种模型在冻结180题上每模型一次运行，且默认值同时改变；Runway 自报生产案例包含样本选择及风险分层缺口；Lovable 是 CTO 访谈而非独立基准。三份原文的私有 R2 对象于 2026-12-11 认证回读且对象 SHA-256 匹配；这证明档案完整性，不证明厂商结论正确。与 [[Verifiable-Agent-Engineering]]、[[AI-Native-Product-Operating-System]]、[[AI-Labor-Bottleneck-Shift]] 互补：分别深化验证契约、产品系统及容量约束，不另建同义 Entity。

## 关键数据点

- Astro：200+ → ~30 open issues；Cloudflare OS：25 万问题 / 1.6 万 merges / 4000 apps（[[20260805-how-we-use-ai-cloudflare-os]]）
- Cloudflare：SDLC 七阶段全映射到自家栈（Vite/Rolldown → Browser Run/Vitest → Flagship/Gradual Deployments → Logs/Agent Traces/MCP/Analytics）
- Uber：固定模型后，每 1,000 次模型请求成本较峰值下降近34%，每 session 成本较2026年6月峰值下降52%；这两个分母不是成功完成任务。5次相同SQL查询的同session路径比较支持特定场景 token 开销下降超过50%，批量超过90%为作者报告；不等于总货币成本或正确率同比下降
- Uber AI Context Graph：2,400 万节点、8,000 万条边，覆盖 86 类节点与 117 类边；一个有 grounding 的案例 38 秒完成，未 grounding 的 Agent 用时 20 分钟后仍错误判断数据集不可查询

## 前提与局限性

- **可复现性前提**：自动修复应具备足够可信的复现或其他独立证据；依赖真实环境的 bug 可能需环境模拟、观测、人工补证或受控诊断，而非必然不可自动化
- **vendor 叙事**：Cloudflare 的七项需求与栈映射来自平台发布文，自家狗粮=自家卖点，复制需剥离
- **可靠性边界**：没有从某个通用成功率到全流程自治的已证实阈值；应区分成功概率、失败代价、可检测性与外部影响
- **社区副作用**：客服式 bot 回复可能制造"维护者与用户的新隔阂"，Astro 自评"更多但更有用的对话"未经独立验证
- **企业规模边界**：Uber 的收益同时依赖统一 gateway、内部数据图谱、托管 Agent 和真实工作 benchmark；缺少这些基础设施时，单独复制某一个 CLI、缓存或模型路由技巧不一定产生同等效果

## 关联概念

- [[Agent-Development-Lifecycle]] — 工厂的生命周期范式（SDLC 的 agent 版）
- [[Agent-Orchestration]] — 工厂的编排层（Workflow / Flue 状态机 / 隔离子代理）
- [[Agent-Verification]] — 工厂的验证环节（isolated subagents 反 LLM 偏见）
- [[Agent-Unit-of-Work]] — 工厂的任务粒度控制参数
- [[Machine-Readable-Processes]] — 标签驱动状态机是流程显式化的最小实现
- [[Agent-Legibility]] — Agent 失败可触发可读性诊断，而非证明代码库不可读
- [[Agentic-Workflow-Token-Efficiency]] — 工厂的单位任务成本与 token/工具/上下文优化
- [[Agent-Harness]] — 托管 Agent 车队依赖统一的执行、工具和状态运行时
