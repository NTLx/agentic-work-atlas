---
type: source-summary
title: "How Anthropic's engineers turn ideas into AI agents"
canonical_url: "https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents"
author: "Abby Sticha (Anthropic FDE team)"
published: 2026-12-07
created: 2026-12-29
updated: 2026-12-29
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - agent-deployment
  - FDE
  - agent-evaluation
  - governance
  - process-redesign
source_locator:
  - "Introduction / The methodology has five phases and 13 steps：为什么原型到生产的瓶颈在环境、SME、审批"
  - "Phase 1 / 01 Prioritize：两道关卡、四种去向、agent-shaped 技术与商业核对清单"
  - "Phase 2 / 02 Discover：SME/DRI/SOP/ARD 与业务基线"
  - "Phase 2 / 03–05：目标工作流、MCP、runtime、平台复用、风险与验收签署"
  - "Phase 3 / 06–08：原型、生产快照 golden dataset、held-out、grader、hillclimb"
  - "Phase 3 / 09–10：部署生产访问面、smoke test、真实业务 shadow mode"
  - "Phase 4 / 11：版本化证据与业务/governance 最终批准"
  - "Phase 5 / 12–13：有条件降采样人工复核、cutover/rollback、owner、生产回归与 SOP 同步"
  - "A repeatable process is as valuable an output as the agent：可复用平台、评测、runbook、组织能力"
---

# Anthropic FDE：企业 Agent 从创意到生产——五阶段十三步的交付与证据闭环

> [!info] 来源、证据层级与完整性
> [Anthropic 官方实践文章](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents)，**Abby Sticha** 撰写，2026-12-07 发布。2026-12-29 抓取文章正文至 Acknowledgements（含图注与图片链接），移除不属于文章的 Keep exploring 推荐与站点外壳；英文原文保存在私有 R2，Registry 状态 full。该文属 Anthropic FDE 以客户项目经验提出的**交付方法与推荐流程**，不是有明确样本量、对照组或统计效果的随机比较研究。作者拥有模型/Agent 产品商业利益，且未提供完整客户名单、实现仓库、验收数据或平均交付时长，不能把建议当作经过实证认证的行业标准。

## 1. 作者真实要解决的难题

Anthropic 的判断是：“能跑的 prototype”已经可以很快搭建，但**进入生产的组织与治理工作往往更长**。依赖事项包括系统访问、测试环境、业务规则与 edge cases、领域专家审查时间、风险/合规签署、工作方式改变及上线后责任人。该文给出可复制的**单个 Agent 业务用例交付闭环**；正式开始前假设企业领导层已定好 AI 战略、目标与节奏。不能将这 13 步误认为必须覆盖整个企业转型或要求全公司统一 Agent 平台的完整蓝图。

### 五个阶段与十三个步骤（原文结构）

| 阶段 | 步骤 | 判定与产物 |
|---|---|---|
| **1 Prioritize** | **01 Prioritize the use case** | 两道关卡：应由 Agent 解决吗？技术/组织条件已具备吗？输出 Build / Delay / Redirect / Backlog |
| **2 Discover and design** | **02 Discover**, **03 Design architecture**, **04 Design platform**, **05 Design acceptance criteria** | 与 SME 重建真实流程、制定 ARD，设计目标流程/Agent/工具/运行环境；提前冻结业务/安全/验收准则 |
| **3 Build, evaluate, and prove it in production** | **06 Prototype**, **07 Evals**, **08 Hillclimb**, **09 Production environment**, **10 Production shadow mode** | 可执行原型、代表性 golden dataset、trace 驱动失败聚类与改进、生产环境验证、无实质决策副作用的真实业务并行评测 |
| **4 Go live** | **11 Finalize go-live sign-off** | 对照约定的证据和风险准则，由业务及治理责任人执行 go/no-go |
| **5 Sustain** | **12 Plan rollout**, **13 Maintain the agent** | 分阶段扩展覆盖、风险分层人审、切换与回滚、监控及长期 owner；第 5 阶段持续至 Agent 退役 |

**关键洞察**：五个阶段不是必须一次性推进的线性瀑布。作者明确说 discovery 和 design 同时进行，eval 迭代跨越生产 shadow mode，阶段之间不断回流；**审批条件、数据责任、业务风险、生产环境**应提前进入设计，而不是上线前一次性审批。

## 2. 优先级不等于“所有流程都加 Agent”

### 2.1 两道关卡 / 四种去向

**Checkpoint 1：Agent-shaped？**先询问有没有更简单、更合适的解法：
- 现有现成产品能否覆盖？
- 预测类任务是否应使用传统机器学习模型？
- 优化问题是否交给 OR 求解器？
- 完全确定性的多步骤是否使用代码/工作流？
- 一次性的分类/摘要是否只需简单 API call？

这不是反 AI，而是寻找**成本、风险和表现最合适的最小解**。实际流程可混用确定性代码与需要解释的步骤，不能简单把整条业务链判定“Agent 或非 Agent”。

随后逐项评估两组独立条件：

| 技术适配 | 商业适配 |
|---|---|
| 多步骤/多系统编排且步骤间需要推理？ | 可测量的成本、周期、产能、收入或风险价值？ |
| 个案需要语境判断还是固定规则？ | 频次/用量足以覆盖含每案成本的 ROI 门槛？ |
| 有 SOP/政策/模板能指导 Agent 吗？ | 错误类型和风险是否能容忍，或有合适的人审？ |
| 输出可结构化检查吗？ | 是否有 maker-checker、对账、证明等补偿性控制？ |
| 能一句话界定 trigger/input/done 吗？ | 一年后仍有价值，还是会很快被现成产品取代？ |

**Checkpoint 2：Ready to build？**即使价值和技术形态合适，也需确认系统/API/凭证/网络/测试环境、SOP 和隐性边缘案例、生产数据的授权读取与快照、业务 DRI、预留时间的 SME、连接器工程师、管理层 sponsor、风险安全审核路径以及组织采纳条件**已到位或有明确日期**。否则应 Delay 并列出待解决项，防止工程师先写出 Demo 却被权限/人员/安全卡住。

**本库裁决**：它是一种**资金与注意力配置门槛**，不是复杂的多层 Agent 架构推荐。小规模、低风险、可逆的试点可以压缩文档与批准层级，但不能省掉主责、可验结果与安全边界。

## 3. Discovery：把业务隐性知识变成可维护的 ARD

步骤 02 建议业务 SME 与工程师共同观察端到端真实业务，记录 SOP、实际例外、系统与工具，以及业务基线（volume、cycle time、error rate、quality）。业务 DRI（directly responsible individual）负责解决领域专家彼此矛盾的意见，SME 要有被正式分配的审查时间；作者还建议录音供 Claude 辅助分析（涉及数据治理与同意，不能视作必须采集录音）。

**Agent Requirement Document (ARD)** 包含七部分：Business problem/impact、current workflow、proposed scope、guardrails & human review、evaluation & success、security & governance、roles/risks/timeline。

相较传统 PRD，ARD 的特殊价值不是新缩写，而是把**当前隐性业务事实、运行时数据/权限、评测合同、风险和责任**放在同一可追溯变更边界里。既可指导原型，也可作为之后 SOP、测试集与批准的来源。在企业上下游业务中，ARD 应包含**原始事实谁权威、不可逆动作谁授权、发生冲突按哪版规则**，避免不同 Agent/人形成多个事实源；这是本库延伸，非原文明确要求的全部字段。

## 4. 架构与平台：先重设计工作流，再画 Agent/工具图

步骤 03 不要求机械复制当前流程，而是明确**新流程中哪些步骤消失、哪些增加、人在哪些位置复核、异常交给谁、如何与依赖流程接驳**。触发器、工具、决策点、升级路径和子 Agent 只由目标流程派生。与 [[Agent-First-Process-Redesign]] 一致，避免将旧人工队列原封不动地搬进 prompt。

步骤 04 先根据**首个真实用例**设计必要平台组件，后续案例共享，防止为尚不存在的需求搭建巨型通用平台。三层包括：

- **MCP servers**：按 source system 组织（作者说“通常一个 source system 对应一个 server”），工具面向 Agent 工作意图而非镜像每个底层 API；每步明确读写权限。与 [[Model-Context-Protocol-MCP]] 及受限工具面设计互补。每系统一个 Server 是经验性默认，不是硬性协议限制，若访问控制/治理边界不同应允许拆分。
- **Agent runtime**：提供隔离、凭据治理、网络访问限制和工具执行；单凭 LLM 行为约束不能替代执行面权限。
- **Supporting infrastructure**：容器生命周期、会话状态存储、observability。托管、第三方或自建根据数据位置、现存平台能力和运维容量取舍；文章列出的 Anthropic Managed Agents 和 Agent SDK 是产品选项，不是要在现有生产环境新增依赖的证明。

**架构原则（综合）**：把“企业可重复使用的基础能力”与“每个 Agent 的领域合约/数据/评测”分开管理；平台复用应减少下一项目启动成本，而不是让所有项目继承同一高权限凭据、巨型 MCP 或不相干的抽象。

## 5. Acceptance Criteria：上线是签过字的证据决策

步骤 05 要求业务 sponsor、SME、风险/合规等**在模型调优前**参与设定并文字确认：
- 质量/accuracy 目标、采样覆盖与回归评估；
- 关键失误（critical errors）、风险分层以及哪些错误不得发生或必须被捕获；
- 高风险/不可逆动作的人工检查点；
- 系统与数据读写权限，哪些保留给人；
- 触发入口、用户交互、升级与覆盖；
- 基线对齐的业务效果指标。

**时间语义需要保真**：作者允许早期以暂定质量阈值开始，经真实实验校准可达性；但**在生产验证前必须冻结批准门槛**，避免验收门槛随得分变动（moving acceptance bar）。所以不能把“在任何实验之前就固定不可修改阈值”和“先看结果再降低标准”都当成作者建议。

**本库可执行合同**：
```text
business intent + DRI + SOP/policy version
  → expected outcome + risk tiers + permissions
  → representative inputs + reference rationale + graders
  → held-out proof + production shadow evidence
  → named approvers + rollback/ops owner + receipt
```
其中只把可由代码判定的约束写成确定性门禁；开放语义判断由人/模型按 rubric 复核，保留抽样和异议。不能把综合准确率代替关键高风险失误的独立验证。

## 6. Evals 与 Hillclimb：真正的学习对象是业务错误，不是 Prompt

### 6.1 数据集如何构造

步骤 07 的偏好顺序：
1. 合规可行时，**生产系统的时间窗口快照**：原始输入尽可能按当时实际暴露给 Agent 的样子冻结，保留真实噪声、常见路径与边界病例的比例。
2. 无法访问生产时，用**历史案件 + SME 标注判定理由**，注明选择偏差与落后于线上分布的风险。
3. 合成案例可供第一版原型，但作者**不建议单独依赖合成数据**证明可上线；经过脱敏/掩码且保留真实结构的历史数据优于过度干净的合成数据。

作者建议提供 SME **简单审查 UI**，让其关注 agent output/trace 与修正意见，免于编辑代码；一条命令运行整套 Evals。Dataset 版本化并固定当前轮，变更错误 ground truth 时需记录前后对比口径；保留**held-out set**防止反复 hillclimb 拟合到公开测试；按误判损失设置 grader 的权重与关键阻断规则。Grader 可分确定性代码判断与按 SME rubric 的 LLM judge，再让 SME 抽查。

**限制与反例**：
- 时间窗口快照若缺少罕见高风险事件，严格“按生产比例抽样”会低估风险。需要将**代表性主集与风险强化/安全负例集分开报告**；后者不能冒充自然发生率。这是本库对原文的方法学补强。
- 保存“真实脏数据”不等于可无条件复制所有个人/商业敏感信息到测试环境。数据分类、访问授权、脱敏、审计、保留删除和隔离是先决条件；文章本身也提示先协定 sensitive data handling。
- SOP/参考答案可能已过期。原文给出保险/索赔案例：旧人工参考为 approve，更新后的政策要求 deny，Agent 可能正确而标签错误。**修复 reference 不等于为 Agent 改答案迁就分数**，必须保存政策版本和变更理由。

### 6.2 Hillclimb 四步

1. 同版运行整套 golden dataset（尽可能每个 case 多次 trial）。
2. SME 审输出与完整工具/中间轨迹，分辨真正错误步骤。
3. 对多条失败轨迹**聚类同源根因**，优先修复高频模式而非最新单个 case。
4. 改 prompt / skills / tools 等基本构件，并重新全量运行，检查质量提升及回归。

需要预算、停止条件、版本化发布；可另用小样本做快速 smoke，但决定性改动仍需完整回归。**可重复执行并非无代价**：每轮全量运行的 token、工具、grader 和人审成本都应计算。原文没有提供这种流程的定量 uplift，也没有证明按频次优先修复永远优于按风险严重度修复。本库建议采用**致命错误优先、其余按频次 × 损失 × 修复成本排序**，避免低频高伤害问题被“常见错误优先”稀释。

## 7. 生产 Shadow Mode 与 go/no-go：上线前的事实校准

步骤 09 把 MCP、容器和 runtime 从测试环境移到生产，用真实授权凭据连接 system of record、触发与 UI，核对 agent 身份和权限，并运行生产 smoke tests。**开发环境评测合格并不代表生产连接器/权限/数据分布有效。**

步骤 10 在真实生产业务中**与现行人工流程并行**，Agent 读 live cases、提出输出，但**不对真实业务执行其输出**；SME 以同一 rubric 评价人工和 Agent，新增真实失败到 golden dataset、继续 hillclimb，同时测延迟、每案成本和集成故障。

**Shadow mode 不是开放生产写权限的许可**。在生产环境有读权限和可执行工具时，应额外通过工具 allowlist、read-only policy、外部动作隔离和记录拟议副作用强制保证“只看、不执行”，不依赖模型主动不写。此工程约束与 [[Agent-Security]]、[[Verifiable-Agent-Engineering]] 的独立权限边界一致。

步骤 11 的 go/no-go 本应接近“机械判决”：风险/业务方在设计阶段约定了证据和阈值，生产阶段已经收集结果，由明确决策者最终签署。若决策权分散、没有运营/回滚 owner，即使通过 eval 也未达到可上线条件。

## 8. 上线后的持续运营比一次性自动化更重要

步骤 12 的 rollout 可全量、部分 case type 或限时 pilot；风险较高时以人工检查部分/全部结果开始，**只有在约定证据足够时才逐渐减少审查比例**。上线切换应考虑已在途案件、可由当班人员无须会议决定的 rollback trigger，并训练员工理解覆盖范围、升级、override；override 属正常治理渠道，不能当作员工抵触或异常本身。

步骤 13 在上线前就要指定技术 lead + SME lead（作者说通常如此）负责：
- runbook、评测集、prompt、回滚预案及 release process 的维护；
- 实际生产输出抽样 QA、每次 prompt/tool/model 变更的 regression eval、质量/漂移/单位案件成本告警；
- SOP 变化同步 Agent 指令；反过来，SME 在 build 中澄清的领域知识也**反馈进 SOP**，而不是只存于 prompt。

**关键组织效益**：经过一次交付，除了上线 Agent，还留下优先级判定、MCP、runtime、eval suite、acceptance framework、runbook，以及独立复用这些能力的团队。相比把每次部署作为定制项目，组织能力与平台复用是可持续收益，但原文没有给出跨项目复用节省时间的数值证据。

## 9. 与既有 LLM WiKi 的交叉与增量

| 已有知识 | 本文真正新增的细节 | 不应夸大的结论 |
|---|---|---|
| [[Forward-Deployed-AI-Enablement]] / [[AI-Deployment-Valley-of-Death]] | Agent-shaped × readiness 双关卡、商业/技术分离、SME/DRI 提前到岗与审批并行，ARD 作为交付合同 | FDE 不是所有 SaaS 必需模式；不能从 Anthropic 经验推行业通用 ROI |
| [[Agent-First-Process-Redesign]] | 第 03 步要求重画目标工作流，而非复制旧人工序列；明确人审、例外与依赖工作流 | 多 Agent/复杂编排不是默认起点 |
| [[Evaluation-Integrity]] / [[Evaluation-Set]] | 真实生产快照的代表性、政策版本 ground truth、held-out、grader/SME 审、误差成本和 Shadow Mode | 真实数据不是无偏无泄漏；golden score 不是安全部署保证 |
| [[Organization-as-Agent-Harness]] | 企业对任务筛选/流程知识/权限/评测/验收/运行责任的组织性基础设施；每新 case 复用平台 | 整体组织结构改革与单 Agent 交付 playbook 仍是两个尺度 |
| [[Verifiable-Agent-Engineering]] / [[Agent-Security]] | 提前冻结 critical errors/entitlements、生产只读影子运行、独立回执/回滚与变更回归 | 作者没有提供企业控制实际阻止违规操作的统计实验 |

**综合判断**：Anthropic 文中最有迁移价值的不是固定 13 步模板，而是**将生产可接受性提前编码成组织与工程共同拥有的证据合同**。它把“能演示”与“能被业务系统安全接纳、长期维护”之间的落差具体化；应按真实项目规模压缩文档与工具，保留**owner + permission + baseline + eval + evidence + rollback** 的最小完整闭环。

## 10. 适用范围与缺口

- 这是供应商交付方法，不是独立对照研究；未给出应用这 13 步之前/之后上线率、开发时间、平均成本、事故率的配对基线。作者“构建不是 long pole”是其 FDE 项目经验判断，应按企业自身实际流程证实。
- 上述优先级 checklist 不包含正式评分/权重，不能凭本文伪造“高于多少分必须上 Agent”的数值门槛。
- Golden dataset 需要真实任务分布、清晰政策版本、审查权、隐私保护和独立 held-out；不能仅运行脚本或贴上“SME reviewed”标签来证明质量或公平。
- 安全的 Shadow Mode 和分阶段放权需真实系统级边界、审查权限、退出/恢复状态；作者给出策略方向，但未公开完整隔离工程与红队复现。
- Anthropic 托管服务、自托管 Managed Agents、SDK 等均作为可选平台部署形式，不能因为出现在此文就替换现有已满足要求的 n8n / ServerFS / NewAPI 基础设施。
- 研究中所称“减少人审”必须根据风险分布与真实假阴性/高风险事件证据决定；对不可逆、高后果业务，不应自动用均值质量达标替代人工权限。
