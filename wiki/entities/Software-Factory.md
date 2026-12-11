---
type: entity
title: Software-Factory
aliases:
  - Software Factory
  - 软件工厂
definition: "Agent 驱动的软件生产系统：把可程序化、可验证的软件任务组织为可持续运行的 Agent 流水线，覆盖从问题输入到构建、测试、部署与维护的多个环节；人类角色从逐步操作转向目标定义、验证、风险决策与例外处理。"
created: 2026-08-13
updated: 2026-12-11
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - organization
  - automation
related_entities:
  - "[[Agent-Development-Lifecycle]]"
  - "[[Agent-Orchestration]]"
  - "[[Agent-Verification]]"
  - "[[Agent-Unit-of-Work]]"
  - "[[Machine-Readable-Processes]]"
  - "[[Agent-Legibility]]"
source_raw:
  - "[[20261120-runway-software-factory]]"
  - "[[20261210-latentspace-lovable-fabian-hedin-engineering-software-factory]]"
  - "[[20261119-pragmaticengineer-harjot-gill]]"
  - "[[20260804-agent-development-lifecycle-adlc]]"
  - "[[20260804-astro-software-factory-issue-triage]]"
  - "[[20260805-how-we-use-ai-cloudflare-os]]"
  - "[[20260828-uber-software-factory]]"
  - "[[20260914-anthropic-test-impact-analysis-ci]]"
  - "[[20260915-openai-software-factory]]"
---

# Software-Factory（软件工厂）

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
