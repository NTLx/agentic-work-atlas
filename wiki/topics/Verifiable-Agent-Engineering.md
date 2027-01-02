---
type: topic
title: Verifiable Agent Engineering
description: "可验证 Agent 工程：把 LLM 的非确定性推理关进可观察、可拒绝、可复现的工程系统"
created: 2026-05-18
updated: 2027-01-02
evidence_level: high
claim_type: mixed
tags:
  - ai-agent
  - verification
  - engineering
related_entities:
  - "[[Verifiability]]"
  - "[[Dominator-Analysis]]"
  - "[[Agentic-Engineering]]"
  - "[[Agent-Harness]]"
  - "[[Agent-PR-Review]]"
  - "[[Accessibility-Agent]]"
  - "[[Bias-to-Action-LLM]]"
  - "[[Corrective-RAG]]"
  - "[[Sufficient-Context]]"
  - "[[Reflexion]]"
  - "[[Zero-PHI-Policy]]"
  - "[[Dual-Tier-LLM-Architecture]]"
  - "[[Sequence-Packing]]"
  - "[[MachinaCheck]]"
  - "[[Hardware-Sovereignty]]"
  - "[[Agentic-Workflow-Token-Efficiency]]"
  - "[[Agent-Generated-PRs]]"
  - "[[人机对齐]]"
  - "[[渐进式重构]]"
  - "[[Security-Hardening-Phase]]"
  - "[[Cybersecurity-Proof-of-Work]]"
  - "[[AISI]]"
  - "[[Mythos]]"
  - "[[Agent-Containment]]"
  - "[[Least-Agency]]"
  - "[[ITBench]]"
  - "[[Model-Safety-Divergence]]"
  - "[[Emergence-World]]"
  - "[[Agent-Logic]]"
  - "[[Local-Bounded-Reasoning]]"
  - "[[Policy-as-Code-for-Agent-Governance]]"
  - "[[Graph-Guided-Agent-Investigation]]"
  - "[[Custom-Policy-Guardrails]]"
  - "[[LLM-as-a-Judge]]"
  - "[[Rubric-Based-Evaluation]]"
  - "[[Evaluator-Miscalibration]]"
source_raw:
  - "[[20261208-x-poteto-software-factory-concrete-techniques]]"
  - "[[20261125-anthropic-migrating-api-to-rust]]"
  - "[[20261125-addy-osmani-claude-ship-guide]]"
  - "[[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]]"
  - "[[20261116-claude-code-team-verification]]"
  - "[[20261120-runway-software-factory]]"
  - "[[20260507-zhang-harness-aware-agent-evaluation]]"
  - "[[20261112-openrouter-self-correcting-localization]]"
  - "[[20261110-openrouter-structured-output-llm]]"
  - "[[20261103-addy-osmani-critical-thinking]]"
  - "[[20261029-openrouter-pdf-table-extraction]]"
  - "[[20261125-oneill-weekend-machine-mathematics]]"
  - "[[20261108-latentspace-stanford-ai-native-engineering-mihail-eric]]"
  - "[[20261020-tessl-verifying-intent-not-code]]"
  - "[[20261019-stanford-medical-ai-actual-workflows]]"
  - "[[20261019-langchain-numan-eval-first-health-coach]]"
  - "[[20261019-meta-thin-orchestrator-data-agents]]"
  - "[[20261015-google-agent-evaluation-beyond-vibe-check]]"
  - "[[20261015-tessl-repo-verifiers]]"
  - "[[The PR you would have opened yourself]]"
  - "[[用Agent评测思路管理AI Coding —— 31万行代码AI重构的实践]]"
  - "[[20260414-cybersecurity-proof-of-work]]"
  - "[[AI and the Future of Cybersecurity Why Openness Matters]]"
  - "[[Andrej Karpathy: From Vibe Coding to Agentic Engineering]]"
  - "[[Validating agentic behavior when “correct” isn’t deterministic]]"
  - "[[Agent pull requests are everywhere. Here's how to review them.]]"
  - "[[Building a general-purpose accessibility agent—and what we learned in the process]]"
  - "[[MachinaCheck Building a Multi-Agent CNC Manufacturability System on AMD MI300X]]"
  - "[[OncoAgent A Dual-Tier Multi-Agent Framework for Privacy-Preserving Oncology Clinical Decision Support]]"
  - "[[20260617-langchain-legal-agent-verifiers]]"
  - "[[20260617-langchain-art-of-loop-engineering]]"
  - "[[Maintainability sensors for coding agents]]"
  - "[[Improving token efficiency in GitHub Agentic Workflows]]"
  - "[[How we contain Claude across products]]"
  - "[[20260518-zero-trust-for-ai-agents]]"
  - "[[Using LLMs to secure source code]]"
  - "[[ITBench-AA Frontier Models Score Below 50% on the First Benchmark for Agentic Enterprise IT Tasks — by Artificial Analysis and IBM]]"
  - "[[20260528-ai-model-simulation]]"
  - "[[20260602-ibm-agent-logic-scalable-ai-adoption]]"
  - "[[20260606-google-agentic-rag]]"
  - "[[Nemotron 3.5 Content Safety: Customizable Multimodal Safety for Global Enterprise AI]]"
  - "[[20260729-similarweb-langsmith-agent-report-evaluation]]"
  - "[[20260801-lean-kernel-soundness-bug-postmortem]]"
  - "[[20260408-arxiv-2604.07650-llm-judge-behavioral-entanglement]]"
  - "[[20260420-aj-bench-agent-as-judge]]"
  - "[[20260506-partial-evidence-bench]]"
  - "[[20260811-redagentbench-executable-red-teaming]]"
  - "[[20260507-envtrustbench-evidence-grounding]]"
  - "[[20260218-openai-evmbench]]"
  - "[[20260806-skilltv-bench]]"
  - "[[20260507-cited-but-not-verified]]"
  - "[[20260827-agentjudgebench]]"
  - "[[20260727-acquabench-success-provenance]]"
  - "[[20260528-apple-nine-judges-two-effective-votes]]"
  - "[[20260711-llms-as-a-jury-shared-error-floor]]"
  - "[[20260223-openai-swe-bench-verified-audit]]"
  - "[[20260708-openai-swe-bench-pro-audit]]"
  - "[[20250703-agentic-benchmark-checklist]]"
  - "[[20260423-openai-genebench-target-identifiability]]"
  - "[[202602-tau3-task-fixes]]"
  - "[[20250319-patchdiff-swe-bench-correctness]]"
  - "[[20260331-elt-bench-verified]]"
  - "[[20260918-trailofbits-auditing-good-enough-ai]]"
  - "[[20260921-linear-ci-bottleneck-reworked]]"
  - "[[20260923-anthropic-ai-code-modernization-preparation]]"
  - "[[20261202-addyosmani-ambition-agent-bottleneck.md]]"
---

# Verifiable Agent Engineering（可验证 Agent 工程）

## 从语言规则到可执行约束：验证也要验证规格（2026-12）

[[20261208-x-poteto-software-factory-concrete-techniques]] 列举七层技术，从类型/模块边界、AST codemod 和静态分析，到 E2E、Property、Differential、Mutation Testing、TLA+/Lean/Coq/Z3、运行时不变量、确定性模拟与回放、CI/沙箱及剩余 Agent judgment。它补充了 [[20261204-x-poteto-agent-instructions-ablation]] 的“把机械规则移入代码，消融验证剩余文字”的建议。

- **可执行检查 ≠ 验证完整**：类型与 Lint 检查约束表达，测试检查样例/性质，形式工具检查选定规格与假设，生产观测检查实际运行；任何一层都不自动证明用户意图、授权、外部副作用和被遗漏的需求。
- **反馈可信边界**：新建规则先用正反例证明生效；不可让变更主体在同一受测 PR 中静默改写验收 Oracle、权限和 CI required checks。高风险外部效果需独立状态回执与可回滚策略。
- **成本与收益尚待测量**：作者认为确定性化改善结果及 Token 效率，但原帖没有实验数据。应按真实任务对照质量、违规/误拒、Token、工具延迟、维护成本和回归风险；Formal Methods 不应成为每个仓库的默认技术清单。


## Addy Osmani：Validated Production 与可观测的后生产约束（2026-12）

[[20261202-addyosmani-ambition-agent-bottleneck.md]] 将验证从“测试是否通过”扩展为产品级的三重判断：工作是否正确、是否值得发布、未达标准时是否及时淘汰。作者建议跟踪 Revert Rate、Evidence-to-Decision Time 和失败实验按时终止比例。

**验证边界**：Revert Rate 是质量预警信号，不是独立正确性证明；低回滚可能意味着质量好，也可能意味着缺少回滚/发现机制。验证还必须覆盖用户价值、运行环境、安全和维护承诺。产出增长只能以验证能力能够承接为前提。

## Anthropic 官方迁移复盘：把真实系统转为诊断性 Oracle（2026-11）

[[20261125-anthropic-migrating-api-to-rust]]（Fig. 3–15）细化此前 Lesse 访谈：并非只比较返回 token counts，而是一次模型推理后 replay 输出，逐 checkpoint 精确比较推理前后处理，避免重复推理与计费；仅记录差异位置/分片/长度等形状，聚类 fingerprint 并用合成数据在 sandbox 复现。审计 >100 条削弱断言、约 98% 测试通过 vs 约四分之一生产输入匹配说明受保护 Oracle 和真实负载验证互补（不同分母）。Fig. 6 从约 24%、最低 6.5% 至约 99.6%，比较对象随时间变化、六日排除、回复另比，非全行为正确率。Fig. 15 CPU/请求 −70% 单区域、memory/请求 >80% 降幅全生产、median TTFT −20% Claude Code 客户子集，非总成本。指纹形状仍可能敏感，旧系统非绝对权威，零事件需足够暴露与健康观测；人工裁决可发布架构及批准差异。局部 verifier 亚秒级→人工审查→生产按版本与请求类型复验→记忆规则、同类检索和机器门禁。

## Claude Ship：Observe → Enforce 与受保护的验收（2026-11）

[[20261125-addy-osmani-claude-ship-guide]]（Monitoring and transitioning to enforcement、Repeat comments become review rules）提出先记录策略拟判决，再对照独立裁决，重点找出不应放行却判为允许的变更。观察模式不等于已经验证；测试高风险小 diff、未知/超时、最新版本、规则变更、冲突与间接 auto-merge。对于关键路径保留确定性人审底线，严格默认，不允许模型自行放宽；资源端 required check 和可信来源才能阻断。验证方法应实际运行并记录证据，修复 flaky 检查而非降低 oracle，保留独立测试/安全扫描。指南未披露实测误放行率；一至两周观察是建议而非通过门槛。

## Anthropic Rust 迁移：大范围实现与渐进式验收解耦（2026-11）

[[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]]（附件 L83–144、205–218）记录 Python front door 将生产请求送原系统并 shadow Rust 版本，逐步减少差异；因不读取客户 prompt/completion，比较推理入口前行为与返回 token counts，逐步切换并保留回退。旧系统持续开发曾造成差异骤增，随后用 lint/static analysis 要求双端新增功能实现。约五至六个月项目、80% PR 不逐行深读为负责人估计，不是自动合并率或独立生产率实验。

**本库综合**：重写范围与发布风险可解耦。既有系统是参考而非完美 oracle，token 数相同不等价于语义相同，Rust 编译检查也不证明业务和授权正确。结合独立契约、边界测试、合成数据、错误/计费/安全/流式协议不变量、受控 shadow、真实观测、回退与退役验收；禁止未经授权读取客户内容及 shadow 重复副作用。双版本一致性适合机器约束，但两端同时错误仍需独立 oracle。与风险分流同理：仅确定性允许的机械变更可自动化，分类器误放行、漏报和验收完整性需独立校准。

## 自纠错的增量工程：源版本、确定性检查和反馈回归（2026-11）

- **综合判断**：将衍生内容绑定源版本，按变更增量处理；可判定不变量交给代码，语义错误交给带证据的审核，已知缺陷进入回归集，个别例外以受控 override 保留。额外审核或 Agent 只有证明净收益才值得保留。
  - **证据**：[[20261112-openrouter-self-correcting-localization]]（The pipeline、What the pipeline adds over the bare model、The feedback loop）。同一模型 454 个本地化用例（裸模型一例格式错误），规则不合格 147/453 对 4/454，三个模型 judge 的 critical error 计数 203 对 109；回译 90.8% 对 89.3%。额外 judge 曾造成大量误返工，移除后最终结果不变。
  - **边界**：厂商内部对照，judge 计数非独立错误数，指标分母与语义不同；未做独立专家复核。被 verifier 拒绝的稿件仍可能进入待审 PR，高风险文案必须有明确发布阻断。Git 指纹和失败回归不是知识正确性证明，不能要求所有知识重编译。

## 结构化输出：类型契约不等于结果验收（2026-11）

- **综合判断**：模型输出须分层检验 endpoint 的实际能力、正常终止、语法、schema、值的业务语义、来源覆盖、动作授权及外部实际结果。严格 schema 与单工具参数容器是可选择的数据接口；后者不必执行工具。固定规则用代码，固定标签可选经校准的分类器；任何 fallback 维持同一业务验收门。
  - **证据**：[[20261110-openrouter-structured-output-llm]]（Steps 1–5、Which is more reliable）：九模型各 24 条客服消息的 schema 测试合格 209/216，7 个失败来自单一 endpoint；另一不支持 schema 的模型在修复后 24/24 可解析、仅 19/24 合乎 schema。原文的小样本决策模型对照为选型线索。
  - **边界**：可解析或 API 200 并不证明正确，Response Healing 不能恢复截断的信息；概率分类需基于真实分布和错误代价校准，工具调用不自动授予动作权限。与 [[20261029-openrouter-pdf-table-extraction]] 的内容覆盖问题互补，同厂商证据非独立复现。

## Agent 验收：绿色检查不是完整责任（2026-11）

- **判断（综合）**：将验收条件前置，并区分可执行检查、实际外部效果、重要决定及未覆盖风险。先审查关键命令及其结果，再读完成摘要；明确检查能证明什么、不能证明什么。Agent 可承担大量执行和审计，但最终责任不能因生成与自检成功而自动移交。
  - **证据**：[[20261103-addy-osmani-critical-thinking]]（Verification as a habit；Actually paying attention to what's generated；Quality in, quality out）。作者以事务边界/默认值的隐蔽变化、实现与测试共享错误前提说明机械放行的风险；建议前置定义完成、抽样解释、列出决策与假设，并按风险聚焦审查。
  - **边界**：600 行 PR 是示意例而非已报告事故。独立上下文、自我批评和测验不等于独立验证；关键结果仍须与真实状态、反例和必要的专业验收比较。不得以人工逐行审查取代适当的可执行门禁。

## Claude Code：真实运行、独立 Oracle 与 Reviewer 校准（2026-11）

[[20261116-claude-code-team-verification]] 将 Agent 验证具体化为三种互补测试和一套可治理流程：

| 测试 | 主要证据 | 典型边界 |
|---|---|---|
| E2E | 真实用户旅程、步骤、截图与 Trace | 只覆盖编码的路径；测试环境和完成条件仍可能错误 |
| Property-based | 生成输入寻找 round-trip、invariant、idempotency、equivalence 的反例 | property 本身可能写错；生成输入不自动代表真实分布 |
| Differential | 新旧实现同输入比较 | 旧系统不是绝对正确 Oracle；需规范化无关差异并登记批准变更 |

### 验证闭环的工程约束

- **运行真实变更**：项目级 `verify` skill 固化启动、操作和观察应用的路径；单元测试通过不能代替真实用户旅程。
- **有限修复和升级**：Claude Code 团队在三轮修复后仍失败即交人类，避免无限循环和虚假绿色。
- **差异触发可靠性检查**：39 项 checklist 按 diff trigger 选出相关的 3–10 项，代码 owner 维护并说明检查原因。
- **保护评审基线**：`REVIEW.md` 从 base/default branch 读取，PR 不可静默改写自己的评审规则；Review 绑定 commit，变更后旧证据失效。
- **校准 Reviewer 而非堆叠 Reviewer**：用历史事故/回滚及稳定合并控制样本评估，分开记录 raw、post-verification、final recall；tuning 与固定测试集分离。
- **把漏检沉淀为规则**：重复且 diff 可识别的模式先经过反例挑战，再由人审批；规则和测试定期清理。

**综合判断**：验证不是“CI 绿灯”或更多模型裁判，而是 `intent → protected oracle → actual execution → version-bound evidence → calibrated review → accountable release`。其中验证器的权限独立性、commit 新鲜度、误报/漏报和停止条件，必须与被测代码一样被治理。

- **证据**：[[20261116-claude-code-team-verification]]（E2E / Property / Differential、Reliability checks、Changes can't modify their own checks、Test your checks on what actually matters）。
- **边界**：文章为 Addy Osmani 对 Claude Code 团队实践的总结；90% 代码比例、39 项清单、3–10 项触发和三轮升级均未提供独立效果评估。测试类型互补但不互相证明；基线和 property 仍需独立检查。

## PDF 表格抽取：结构合法不等于业务数据完整（2026-10）

- **判断（综合）**：文件解析、传输成功、输出结构、内容覆盖、字段语义与落盘验收是独立验证层。对于预期有表格的文件，空输出应触发失败或复核；截断后的 JSON 修复不可恢复缺失数据。还须按源文档核验页/表覆盖、行数、单位、重复及小计，保留来源定位。
  - **证据**：[[20261029-openrouter-pdf-table-extraction]]（Step 3–4；五份合成 PDF、六页、644 单元格的单轮路由对照中，纯文本解析扫描件返回 HTTP 200 和空行集，Response Healing 可使截断的 58 行表格仅返回 5 行合法 JSON）。
  - **边界**：该小样本并不证明原生 PDF 模型零错误；非空、正常终止与 strict schema 也不是内容正确性的充分条件。合法空表需区别于失败，选型应基于目标文档 golden set、隐私边界、真实成本与重试率。

## 机器数学：证书的存在不能替代对验收语义的复核（2026-11）

[[20261125-oneill-weekend-machine-mathematics]] 区分作者报告的有限区间计算、解析论证和 Lean 形式化成果。文章另引用 [RH/GRH 社区形式化仓库](https://github.com/leanprover-community/riemann-hypothesis)，其 README 公开说明目标陈述、允许的公理、comparator 与 Lean/nanoda 检查设计。

- **综合判断**：对 Agent 生成的数学或科学结果分开审计目标语义、依赖与公理、checker 独立性、计算覆盖与证书重放、文献新颖性及专家理解。巨量计算证书不是完整性证明；形式检查也不替代研究价值判断。与已有 Lean kernel soundness 事件保持一致：验证基础设施自身也需验证。
- **证据边界**：本轮仅核对文章和背景仓库 README，未取得作者成果附件或实际运行检查器，不把六项成果升级为独立确认。

## 软件工厂要守住意图、权限、真实测试与外部回执（2026-11）

[[20261108-latentspace-stanford-ai-native-engineering-mihail-eric]]（**1:12:37–1:30:13、1:41:22–1:45:24**）指出代码生成提速后审查压力、供应链和依赖安全并未消失。访问数据库、身份权限、账单、敏感数据和不可逆操作时，不能把 Agent 自述、绿灯 CI 或自动化评论当作充分安全证明；主持人与嘉宾也未证明“自动生成软件天然更加安全”。软件工厂发展仍需要被明确定义的 **intent ownership** 与 **review/acceptance**。

- **判断（综合）**：将 `intent → protected oracle → isolated implementation → deterministic tests → security/authorization gate → durable state/deploy receipt` 分开证明。低风险小改动与高风险权限、迁移、付款和数据处置必须分级，不能以同一自动 approve 阈值处理。
- **证据**：[[20261108-latentspace-stanford-ai-native-engineering-mihail-eric]]（1:12:37–1:30:13、1:41:22–1:45:24）；与本 Topic 已有 [[20261020-tessl-verifying-intent-not-code]] 的意图契约、[[20261019-stanford-medical-ai-actual-workflows]] 的环境终态评估相互参照。
- **边界**：不同来源的共同观点不是独立因果证明；本文给出的是工程风险与设计方向，没有可直接部署的 universal review threshold 或已测出的自动工厂安全指标。



### Runway：把验证门禁贯穿 Agent 软件工厂（2026-11）

[[20261120-runway-software-factory]] 提供了生产流水线案例：Agent 从实现和 CI 修复延伸到 AI review、风险分层审批、浏览器 QA、主干故障修复及 coordinator 调度。它的关键不是“全自动审批”，而是每一站都配有可观察证据和失败边界：

- Coordinator 先以只读 shadow mode 观察拟议动作；正式执行时在**实际合并的精确 commit** 上重新检查门禁，防止检查通过后代码继续变化。
- Low / medium / high 风险决定审批路径；数据库迁移、密钥、身份认证等关键区域仍要求人类或 code owner 审批，不确定时向高风险取整。
- QA 在独立 preview 环境中操作真实产品并 rerun 验证修复；主干告警先重试和诊断，无法按既定规则解决时升级给人；生产 health check 失败可触发自动回滚。
- 外部动作必须可安全重复，人员介入由策略决定，而不是依赖 Agent 偶然停下来。

**综合判断**：软件工厂的验证对象不仅是代码 diff，还包括意图、审批权、执行版本、真实产品行为、外部副作用和恢复能力。只读 shadow mode、精确 commit 门禁、幂等性、人工升级与回滚分别解决不同失效模式，不能互相替代。

**证据边界**：Runway 自报 Agent PR 占比、审批等待、QA 和告警数据；不同指标分母不同，且没有公开完整原始 PR 数据或外部复现。15/977 的人工异议不是 AI 审批正确率，0.10% 的 AI-only revert rate 也受低风险样本结构影响，不能直接证明自动审批优于人工审批。

## Intent contract 不是 Diff review 的替代，而是受保护的验收 Oracle（2026-10）

[[20261020-tessl-verifying-intent-not-code]] 的 Argue / Capture / Codify / Debate / Own 流程把意图及验收条件提前，并让 PR 附可查的截图和运行 Trace；与 [[20261015-tessl-repo-verifiers]] 的仓库级语义不变量一起，将重复审查意见转换成可执行的检查。

- **判断（综合）**：强制门禁至少区分 **需求是否正确、验证规则是否受保护、执行结果是否真实、批准人是否拥有责任**。规约写错、同一 Agent 能降低测试或检查器含糊不可靠时，所有 verdict 为 pass 也不证明实现符合真实目标。
- **证据**：[[20261020-tessl-verifying-intent-not-code]]（Review the intent / Mine your PR comments / Code review didn't disappear）；本 Topic 原有 Oracle independence 与 [[Agent-Verification]] 相补。
- **边界**：该文由 Aviator 负责人投稿 Tessl，四倍 PR 量和审查瓶颈解决是团队自述；其“deterministic verdict”缺公开实现与独立复验，不能取代安全代码审计。

## 医疗执行基准：写下正确计划与完成 EHR 动作必须分别验收（2026-10）

[[20261019-stanford-medical-ai-actual-workflows]] 对 MedHELM、PhysicianBench、HealthAdminBench 三层基准进行梳理。PhysicianBench 的 **100 个长期任务**平均 **27 次工具调用**、含 **670 checkpoints**：Stanford HAI 文称最佳模型仅 **46% 单次整项完成**，三次运行均完成仅 **28%**。HealthAdminBench 在 **135 个行政任务**中以 **1,177 个确定性 + 521 个 LLM checks** 验证，最佳端到端成功 **36.3%**；另一模型尽管子任务通过 **82.8%**，整项仍仅 **26.7%**。

- **判断（综合）**：`textual_plan_correct`、`action_authorized`、`tool_called`、`state_persisted`、`workflow_completed`、`repeated_success` 是不同证据层。最终环境状态必须通过独立脚本或目标系统回读验证，不能把 Agent 声称已执行当作执行。
- **关键失败**：HAI 称在**动作执行失败子集**，两款模型分别有 62% / 73% 只是把正确动作写进病历而没有真正下医嘱；这不是全部任务失败率。
- **证据**：[[20261019-stanford-medical-ai-actual-workflows]]（PhysicianBench / HealthAdminBench / Reading the Benches Together）。
- **边界**：46% 与 36.3% 属不同系统、模型和判定机制，不可横向排名；基准在模拟/重建环境运行，不能据此证明真实临床自主部署安全。



## Numan：测试的必须是实际要交付的生产系统（2026-10）

[[20261019-langchain-numan-eval-first-health-coach]] 将 Nu 的单轮分类数据集和多轮模拟直接运行在同一 LangGraph 图上，而不复制 prompt 建立容易漂移的测试替身。针对既有的医学范围边界，出站安全 guard 检查每条回答，失败时要求重生成，仍失败时输出安全 fallback；相应安全分类回归作为发布阻断门。LangSmith 存生产/模拟 Trace、实验与人工批注，专家教练每天审阅真实案例。

- **判断（综合）**：变更验收既要保护**被测试对象与实际交付对象的同一性**，也要保护有适当资质的人员对业务/临床风险 rubric 的所有权。规则可执行不代表规则正确。
- **证据**：[[20261019-langchain-numan-eval-first-health-coach]]（The thing we ship is the thing we test / Behavioural tests / The stack / Simulating conversations）。
- **边界**：动态患者模拟评测虽可以用于探查越界，但原文明确表示其临床规则尚未批准，**当前不做安全 gate**。产品声明为 wellness 不证明监管分类；未来在线持续自动评分仍属于规划。

## Meta Thin Orchestrator：确定性控制和局部 LLM 推理的可验证接缝（2026-10）

[[20261019-meta-thin-orchestrator-data-agents]] 为多 Agent 验证新增一种分层约束：中央顺序执行七个检查/委派/验收步骤，领域上下文只交给对应专家，工作流模板定义各阶段次序；多种专业执行使用同一套受控任务输入、可观察输出与失败处理路径。

- **判断**：可验证性不仅来自更多 Agent 自测试，还来自控制平面能独立核实 schema 重复、必要输入、审阅门、阶段依赖及终态状态；局部 Agent 没有完整全局上下文时，必须以端到端契约补回跨域一致性。
- **证据**：[[20261019-meta-thin-orchestrator-data-agents]]（The Approach / What We Built / Results）。
- **边界**：它的模型/组件隔离并不保证自然语言意图归类一定无错，也不提供跨系统事务或权限隔离的完整证明；效果数字仅为公司自报。



## 先确定评测对象，再控制归因（2026-12）

[[20260507-zhang-harness-aware-agent-evaluation]]（§4.2、§5、Appendix A/B/E）为已有固定任务、真实终态与独立 oracle 原则增加了交叉实验的证据：3 模型×3 Harness、100 个 SWE-bench Verified 分层任务、每格两轮，平均 Harness 方差/模型方差约 7.8，9 个排序对比中 6 次反转。复算见来源页；这不是 7.8 倍成功率或对任何模型的普遍结论。

| 要回答的问题 | 最小有效对照 |
|---|---|
| 换模型是否更好 | 固定 Harness、任务、环境、验收器与预算规则；披露具体模型和配置 |
| 换 Harness 是否更好 | 固定模型比较基线与候选，单层归因需要消融 |
| 模型和 Harness 如何组合 | 至少 2×2 交叉设计，记录交互、排序反转、任务配对结果和不确定性 |
| 哪个生产 Agent 值得部署 | 按业务质量、成本、真实时延及权限/安全不变量比较完整系统，不冒充模型能力榜单 |

**工程应用（综合）**：在原有基线 replay、受保护 oracle、终态回读之外，给运行轨迹增加必要的诊断：异常是否被检测、纠正信号是否抵达策略、是否恢复有效进展，以及任务所需证据是否实际进入上下文。观察恢复率、上下文留存、control lag 可区分“模型知道但接口不供给”和“证据已给但行为失败”；漏检、错误反馈与最终恢复另测。原论文只提出这些轨迹指标，未在 3×3 网格上实测，也没有运行扰动实验。不要把指标当作新的知识层或常驻服务，按实际诊断需求使用既有日志与回执。

## 评测要从体验判断提升到可保护的契约（2026-10）

[[20261015-google-agent-evaluation-beyond-vibe-check]] 给出渐进式评测工作流：从 Critical User Journey（CUJ）抽出业务约束与可观测成功条件；Day 0 用人工红笔检查 5–20 条原始 Trace；Day 1 固定黄金样本并校准确定性断言和布尔式 Judge；Day 2 将核心指标零回归、通过率和成本/时延预算设置为 CI 门禁。标准化 OpenTelemetry/OpenInference Trace，可将评测与单一 Agent 编排框架解耦。

- **判断**：可验证性的最小单元不是最终回答的一项评分，而是由**业务成功 Oracle、状态转换与工具副作用、资源开销、测试集版本**组成的可复测契约。
- **证据**：[[20261015-google-agent-evaluation-beyond-vibe-check]]（CUJ / Four common traps / Day 0–2）；可与 [[20261008-google-aqua-production-agent-quality]] 的生产外环发现/回灌连接。
- **边界**：布尔式 LLM-as-a-Judge 不等于确定性；例如 95% 通过率在原文只是示意门槛，而非通用上线标准。人工基准也会受样本偏差与 oracle 误差影响。

## 仓库语义规则：Verifier 要求可检查，但 Oracle 不可由实现者自我放宽（2026-10）

[[20261015-tessl-repo-verifiers]] 描述 repo 内 JSON verifier 与 `tessl.json` 分离：前者定义明确 yes/no 规则，后者绑定文件作用域、`info/warn/error` 严重度；默认按变更文件执行、可全量运行，适合作为 PR 审查与普通 lint 之间的项目语义检查。

- **判断**：规则表达、适用范围、判定证据、结果可信度和执行门禁应当分离。能用程序性检查的先用程序；只有清晰且语义性的检查才交给可校准的 LLM Judge。受保护的规则/测试 Oracle 不能随被检验的 Agent 实现被顺手削弱。
- **证据**：[[20261015-tessl-repo-verifiers]]（How they work / When to use one / Where to run them）；与 [[Agent-Verification]] 的独立 Oracle 议题呼应。
- **边界**：同一 verifier 每次运行，并不证明 LLM 评分确定性，也不证明跨文件架构规则与运行时授权已经覆盖；厂商 GA 状态不构成可靠性实证。



> [!summary] 核心洞察
> Agent 的实际能力取决于模型、工具、任务与环境；可安全委托的范围还受可验证性、授权和失败后果约束。扩大自主性必须与可验收边界匹配。

## 为什么这是一个独立 Topic

现有 Agent 讨论容易把问题落在“模型更强”“工具更多”“循环更长”上。但 wiki 中多条线索指向同一个底层结构：

- [[Verifiability|可验证性]]解释了可执行反馈为何有助于部分代码、数学和测试驱动任务，但不能据此断言这些领域进步最快。
- [[Dominator-Analysis|支配者分析]]说明非确定性行为也能被提取出必经骨架。
- [[Accessibility-Agent|无障碍 Agent]]和Social-Model-of-Disability显示，真实生产系统需要知道何时不动手，因为错误自动化可能继续制造访问壁垒。
- [[MachinaCheck]]说明领域 Agent 不应把确定性工作交给 LLM。
- [[Corrective-RAG]]和[[Reflexion]]把“生成”变成可拒绝、可重试、可审计的管线。
- [[Zero-PHI-Policy]]、[[Dual-Tier-LLM-Architecture]]和[[Sequence-Packing]]则说明，高风险 Agent 的可验证性还包括数据边界、模型路由和训练管线。

这些机制可互补：显式约束、独立证据、实际状态验证和失败处理各自解决不同问题，确定性执行不等于规则正确或结果真实。

## 五个设计维度

| 生成器 | 它解决什么 | 典型实体 |
|--------|------------|----------|
| 可验证边界 | 哪些输出能自动判断对错 | [[Verifiability]], [[Agent-PR-Review]], WCAG |
| 确定性骨架 | 哪些步骤必须由代码、规则、图结构保证 | [[Dominator-Analysis]], [[MachinaCheck]], [[Corrective-RAG]] |
| 拒绝机制 | 什么时候停止生成、转人工、返回安全拒绝 | [[Bias-to-Action-LLM]], Accessibility-High-Risk-Patterns, [[Reflexion]] |
| 数据边界 | 什么信息绝不能进入模型上下文 | [[Zero-PHI-Policy]], [[Hardware-Sovereignty]] |
| 资源路由 | 哪些任务应交给哪一层模型和人工门控 | [[Dual-Tier-LLM-Architecture]], [[Sequence-Packing]] |

五个维度是工程审查提示，不是全部任务的必要组件；应按实际风险、工具能力和可验收结果决定最小充分实现。

## 从“让 Agent 做”到“让 Agent 被验证”

传统自动化的核心问题是：能不能把流程写成规则。

Agentic 自动化的核心问题变了：能不能把结果、路径或中间状态变成可验证对象。

```
任务目标
  ↓
可观察状态   ← 日志 / 截图 / 代码快照 / 结构化输出
  ↓
验证骨架     ← 测试 / dominator / schema / 距离门控 / 规则引擎
  ↓
动作边界     ← 自动修复 / 重试 / 拒绝 / 人工接管
```

这解释了为什么“可验证性”比“智能程度”更接近工程第一性原理。模型可以更聪明，但系统必须知道什么时候相信它。

## 生产级 Agent 的反直觉

越接近生产，越不应该让 LLM 覆盖整个流程。

[[MachinaCheck]] 的价值不在“用了多个 Agent”，而在它只在需要制造推理和报告组织的环节使用 LLM。STEP 文件解析和工具匹配由确定性代码完成，因为这些环节不需要想象力，只需要正确性。

[[Accessibility-Agent|无障碍 Agent]] 的价值也不在“自动改所有问题”，而在识别复杂度、高风险交互和人工介入点。它背后的 Social-Model-of-Disability 进一步提醒：无障碍问题不是用户的问题，而是环境和界面设计制造的访问壁垒。因此应比较适当拒绝、错误拒绝和安全完成；会拒绝不等于可靠，需按真实风险和任务损失校准。

## 从演示验收到生产价值：技术终态之外还有组织终态

可验证工程解决“系统是否真实、可靠地完成已定义任务”，并不能单独回答“这个任务值得自动化吗、组织是否实际使用、下一次部署是否减少重复工作”。从一次成功演示走向生产，应把以下已有知识连起来（本库综合）：

- [[Agent-First-Process-Redesign]]：先识别真实流程、瓶颈、状态、例外和责任人，以业务结果而非生成量定义验收。
- [[Forward-Deployed-AI-Enablement]] 与 [[Integration-Wall]]：核验真实数据、系统集成、身份权限、现场约束及采用阻力；标准化产品也可能穿越这些约束，不必默认配置 FDE。
- [[Evaluation-Integrity]] 与本页的独立判据、实际终态、故障恢复及安全不变量：证明交付对象满足明确业务合同，再以真实使用、结果和总成本检验持续价值。
- [[Enterprise-AI-Factory]]：将经过实际验证的可迁移接口、流程、评测、知识与责任机制回流为复用资产；用后续部署的质量、交付摩擦和维护成本验证收益，而非仅统计模板数量。

这是从现场问题 → 集成 → 可验证执行 → 生产采纳与业务结果 → 复用回流的评价链，不是要求每个项目建设平台或设置 FDE 岗位的统一流程。一次性应用也可能有正收益；上述页面包含不同场景的案例与机制，尚未证明整个链路的统一因果效果。不要以技术绿灯替代业务采纳，也不要以采纳率替代安全和正确性。

## 可验证性不是测试覆盖率

测试只是可验证性的一种形式。更完整的可验证工程至少包含四层：

| 层级 | 验证对象 | 示例 |
|------|----------|------|
| 输出验证 | 最终结果是否满足要求 | 单元测试、格式校验、WCAG 检查 |
| 路径验证 | 是否经过成功所需的必经状态 | [[Dominator-Analysis]] |
| 上下文验证 | 检索材料是否相关且足够回答问题 | [[Corrective-RAG]], [[Sufficient-Context]] |
| 行为验证 | 系统是否在该停止时停止 | 高风险模式转人工、安全拒绝 |

四层是验证对象的分类，不是强制所有任务采用四套独立验证器；应按需求、风险及实际外部效果确定覆盖。

### 业务终态 oracle：从验证器复用到训练 reward（ThinkingBox，2026-10）

[[20261022-hf-thinkingbox-db-grading-rl]] 把“行为验证”进一步落到可执行业务终态：Agent 完成工具调用后，不由模型自述是否成功，而是检查数据库最终状态是否满足预期业务不变量。ThinkingBox 随后把同类 executable final-state checker 用作 benchmark 外训练任务的二值 reward。

这条证据补充了一个可复用结构：

```text
业务意图 / invariant
  → 可执行 terminal-state oracle
  → eval / regression verdict
  → （条件允许时）post-training reward
```

**判断**：当任务存在高质量、模型外、可执行的业务终态 oracle 时，同一验证资产可以跨越 eval、回归和训练闭环，降低“模型自己判断自己是否做对”的比例；但 oracle 一旦成为 reward，checker completeness 也会从评测质量问题升级为训练目标问题。

- **证据**：ThinkingBox 对 Qwen3.8-27B 的 50-step GRPO 实验中，pass@1 从 51.70% 升至 60.78%，20/20 全成功任务从 38 增至 107；同时 pass@20 从 453 降至 446，说明 repeatability 与 coverage 可以分化。
- **边界**：这是单一 benchmark / model / training setup 的项目方一手结果，不能推出数据库 checker 或 GRPO 的普遍收益；若业务 invariant 编码不完整，Agent 仍可能“满足 checker 但违背真实意图”。该问题与 [[Evaluation-Integrity]] 直接相连。

## Certificate：先定义可验证正确性，再扩大 Agent 吞吐（2026-10）

Anthropic 的代码现代化 field guide（[[20260923-anthropic-ai-code-modernization-preparation]]）把“可验证边界”落成一个很具体的项目对象：**certificate**。它不是单一测试门，而是一组每个 modernization change 都必须满足、尽量能无人工判断自动检查的累积证据条件；Agent 可以围绕 certificate 自迭代，无法满足时再进入 human review。

不同 modernization type 的 reference/oracle 并不相同：

| 类型 | 主要 reference / oracle | 验证难点 |
|---|---|---|
| Uplift | 原代码库 + 原测试 | 版本变化但行为应保持 |
| Transform | 原系统行为 + production replay / differential / prod-parallel | 跨语言/栈后旧测试常不能直接运行 |
| Reimagine | 新 behavioral spec + 测试 + adversarial review + 可保留的 differential checks | 目标行为本身改变，reference 更主观 |

**判断**：Agentic engineering 的验证系统应在大规模生成之前明确 **target → reference → certificate → promotion policy**。当 reference 难以建立时，certificate 的可判别性需要额外论证；可选人类、模型、实验、业务状态等不同证据，不存在由 reference 难度直接推出的统一自治上限。

- **证据**：[[20260923-anthropic-ai-code-modernization-preparation]]；其 certificate 示例同时包含原/新测试、performance bound、fresh-context adversarial review、computer use、old/new differential outputs、state/wire-format round trip、staging telemetry、static/security analysis、build/type checks。
- **边界**：Claude-authored tests + Claude adversarial reviews 即使使用 fresh context，也不等于真正 verifier independence；共享模型家族、错误 spec 或同一旧系统 reference 仍可能形成 correlated failure，因此生产 replay、静态分析、领域 SME 与其他异质证据不能被“多次 Claude review”替代。

文章还有一个重要的系统性修复原则：当 pilot 中同类 flag 反复出现，应修改 **workflow / certificate**，而不是让 reviewer 持续逐 change 清偿。这意味着 scalable verification 不只是 post-hoc checking，也是一条把失败模式回写进 harness 的学习回路。

## 从相关性验证推进到充分性验证

Google 的 agentic RAG 给这个 Topic 补了一层很关键的验证观：上下文验证不该只问“相关不相关”，还要问“是否已经足够回答”。[[Corrective-RAG|Corrective RAG]] 解决的是“拿错证据”，[[Sufficient-Context|Sufficient Context]] 解决的是“拿对了第一段，但证据还没闭环”。

一旦把这层加进去，检索 agent 的行为就更像可验证流水线，而不是一次性生成：

- 发现缺口，而不是假装完整。
- 继续搜索，而不是拿第一段命中文档直接作答。
- 记录 `Reason` / `Feedback`，让下一轮检索有明确目标。
- 在证据长期不够时拒答，而不是硬答。

## 高风险 Agent 的验证链

OncoAgent 把可验证 Agent 工程从代码与无障碍场景推进到临床决策支持。它的关键不是“一个医疗大模型”，而是一条连续验证链：

- [[Zero-PHI-Policy]]先把 PHI 从模型上下文外移，降低隐私泄露空间。
- [[Corrective-RAG]]把检索材料变成可评分、可重试、可拒绝的证据层。
- [[Dual-Tier-LLM-Architecture]]按复杂度把问题路由到不同模型和人工门控。
- [[Reflexion]]用 schema、安全扫描和 entailment 检查约束生成结果。
- [[Sequence-Packing]]让本地微调和双层专门模型更可承受，但训练效率必须接受评测集约束。

这条链说明，高风险 Agent 的验证不是单点测试，而是从数据进入系统前就开始，一直到生成后、人工接管和安全拒绝为止。

## 人机对齐先于规则自动化

美团 31 万行代码重构案例把 Agent 评测方法迁移到 AI Coding 管理：先让团队对工程标准形成共识，再把共识固化为 AI 可执行的 Rule/Skill。顺序不能反过来；如果人类之间没有对齐，AI Rule 只是把分歧写得更快。

这个案例补充了可验证工程的组织前提：验证规则不是凭空产生的，它来自团队对“什么算好、什么必须拒绝、什么可以例外”的共同判断。

## Agent PR 需要更多证据，而不是更少

[[The PR you would have opened yourself]] 说明，Agent 辅助开源贡献不应该把 review 成本转嫁给维护者。好的 Agent PR 要显式披露 agent-assisted，并提供比普通 PR 更多信号：生成示例、数值比较、逐层对比、dtype 验证，以及独立的 non-agentic test harness。

这里的原则很清楚：Agent 可以降低贡献者的生成成本，但不能降低维护者的证据要求。

## 安全硬化是独立验证阶段

[[Cybersecurity-Proof-of-Work|Cybersecurity Proof of Work]] 把 security review 从偶发审计改写为预算驱动的持续硬化阶段。开发和代码审查主要受人类输入限制；安全硬化则更接近 token 预算竞争：防御者需要投入足够多的自动化搜索和验证，才能赶上攻击者的探索成本。

[[AISI]] 对 [[Mythos]] 的测试让这个判断有了更具体的工程形态：同一攻击任务、同一 token 预算、同一成功标准下比较模型行为。它说明安全验证不能只看模型厂商声明，而要看模型在受控环境中能否持续推进攻击链、是否出现边际收益递减、每次尝试的成本是否可接受。

这使 Agentic Coding 呈现三阶段：开发、代码审查、安全硬化。安全不是最后补一份 checklist，而是可验证工程的一条独立流水线。

Hugging Face 的 [[Cybersecurity-Openness|Cybersecurity Openness]] 进一步补充：在高风险安全场景中，半自主 Agent 比完全自主 Agent 更适合作为防御系统。关键不是“人类在环”这个口号，而是人类能否看见环内发生了什么。开放脚手架、开放规则引擎、可审计日志和 trace，都会让验证边界更清楚。

Nemotron 3.5 的 [[Custom-Policy-Guardrails|自定义策略护栏]] 则补上了另一层：有些安全判定无法只靠静态规则完成，因为它依赖多模态语境和组织自定义政策。这里需要模型在推理时读入 policy、联合判断 prompt / image / response，并输出可审计 verdict。

但这不意味着“把政策写进 prompt 就够了”。更准确的结构是双层：

- 模型层 guardrail 负责解释语义边界和灰度场景。
- 系统层 [[Policy-as-Code-for-Agent-Governance|治理策略即代码]] 负责执行不可妥协的权限、升级和合规规则。

这说明可验证 Agent 工程的安全控制并非只有一种形式，而是从模型内的可读 trace，一直延伸到模型外的确定性拒绝。

## 传感器层：把内部质量也纳入可验证边界

Birgitta Böckeler 对这个 Topic 的补充在于：Agent 的可验证性不应只盯着“功能有没有做对”，还要盯着“代码库是否仍然值得继续让 Agent 修改”。一旦小改动开始牵连越来越多文件，或者改一个地方更容易把旧功能带坏，系统虽然还在产出代码，但它的可维护性边界已经在塌。

这篇文章把传感器明确铺成三层：会话内即时反馈、CI 复验、周期性漂移审查。type checker、ESLint、Semgrep、dependency-cruiser、测试覆盖、增量 mutation testing 和 GitLeaks 负责在开发过程中不断收缩错误空间；安全审查、数据处理审查、依赖新鲜度和模块耦合审查则负责发现慢变量上的退化。这样被验证的不只是输出结果，还包括结构、依赖和安全约束。

更关键的是，传感器不是纯报警器。作者把 lint message 改写成带工程判断的自我纠正提示，让 agent 学会什么时候该补类型、什么时候只压制 warning、什么时候阈值调整只能作为例外。这说明生产级 verification loop 不只是“有检查”，还要把检查包装成 agent 可消费的修正语言；否则反馈很快会退化成噪声，甚至把系统推向过度重构。

## Verifier throughput：验证系统也需要性能预算（2026-10）

Linear 的 [[20260921-linear-ci-bottleneck-reworked]] 补上一条生产约束：即使 correctness checks 本身设计合理，如果它们的反馈速度和运行成本跟不上 Agent 生成吞吐，验证层也会成为系统的 binding constraint。Linear 把 CI 当作一张依赖图来优化，而不是只寻找“最慢测试”：先压缩 change-detection / checkout 等 critical-path gate，再消除每个 job/shard 重复的 setup，最后才扩大 sharding。

**判断**：可验证 Agent 工程除了回答“能不能判对”，还必须回答 **verifier 能否以足够低的 latency / cost / tail risk 持续判定**。一个过慢、过贵或经常 stall 的 verifier 会把高 Agent 并发重新串行化，迫使团队在“少验证”与“低吞吐”之间做错误选择。

- **证据**：[[20260921-linear-ci-bottleneck-reworked]]；Linear 报告 change-detection median 约 26→8 秒、7 个短 checks 合并成 2 个 job 后按当时使用量估算每月节省约 87,000 runner-minutes，以及 4→8 shards 只有在 setup cost 先降低后才变得划算。
- **边界**：这些数字是 Linear 内部一手数据，不是通用基准。更重要的是，性能优化不能改坏 oracle：其 `isolate:false` module sharing 被作者明确视为 correctness risk 最高的优化之一，因此采用逐文件 opt-in、teardown，并把不安全测试继续留在隔离项目。

这给 verifier engineering 增加一个双目标：

~~~text
verification power / independence
        ×
feedback latency / cost / availability
~~~

两侧不能相互替代。为了速度弱化隔离、跳过 gate 或减少判别力，会破坏 verification power；反过来，无限制增加验证层也会让 feedback loop 无法支撑 Agent 时代的提交频率。Linear 还把新的 test-performance 约束写回 coding-agent skills，使基础设施经验成为生成时默认规则，说明 verifier 优化最终需要回流到 Agent harness，而不是只留在 CI 平台团队脑中。

## 成本可观测性也是验证边界

[[Agentic-Workflow-Token-Efficiency]] 把“能运行”之外的另一类生产风险拉进验证边界：自动触发的 Agent 工作流可能在 CI 中静默累积 token 成本。GitHub 的做法不是靠主观节省，而是把每次 API 调用记录成 `token-usage.jsonl`，再由审计 Agent 和优化 Agent 反过来优化工作流本身。

这里的第一性原理和可验证 Agent 工程一致：不要让 LLM 承担不需要推理的工作。PR diff、文件内容、评论列表等确定性读取，应该前置为 CLI 或缓存步骤；MCP 工具 schema 也不应无差别塞进每个请求。这样减少的不只是成本，也减少了 Agent 误用工具、陷入回退循环和扩大上下文噪声的机会。

但 token 指标不能单独作为成功标准。模型切换、工作负载变大、输出质量下降，都可能让数字产生假象。因此成本验证必须和 turn 数、工具完成率、任务结果、质量传感器一起看；否则“优化”可能只是让 Agent 少做了该做的工作。

## Agent Logic：企业流程的确定性骨架

IBM Research 的 [[Agent-Logic|agent logic]] 把可验证 Agent 工程推进到企业流程层。它的核心不是再给 LLM 更长上下文，而是把企业工作流中稳定、可验证、低熵的部分放进 harness：程序分析、知识图谱、图遍历、policy-as-code、DAG 证据链和自适应规划。

这补强了本 Topic 的一个关键判断：可验证性不只是输出后的测试，也包括推理前的搜索空间约束。

| Agent logic 形态 | 可验证对象 | 风险降低方式 |
|------------------|------------|--------------|
| [[Local-Bounded-Reasoning|局部有界推理]] | 模型看到的候选空间 | 减少无关上下文和错误关联 |
| [[Graph-Guided-Agent-Investigation|图引导调查]] | 调查路径和证据链 | 让根因分析可回放 |
| [[Policy-as-Code-for-Agent-Governance|治理策略即代码]] | 权限、披露、升级和合规规则 | 把治理从 prompt 移到运行时 |
| 程序分析 | 代码结构、调用关系、测试边界 | 把确定性工作交给工具 |

它也给“薄 harness”原则划出边界：当任务进入企业 IT、医疗合规、遗留系统和工业维护这类强结构环境时，薄到只剩 prompt 和工具调用，反而会把本该确定的约束重新概率化。

## 评估校准也是验证边界

SimilarWeb Data Studio 案例（2026-07-29）把可验证工程延伸到本 Topic 此前未直接回答的问题：**开放式长文输出**（同一问题可有多份合格报告）怎么验证？答案是分层裁判：确定性检查（工具调用合规、结构化输出有效）与 [[LLM-as-a-Judge]] 并行；裁判标准按输出类型分流——有期望答案的常规 chat 用 golden answer 语义比对，Deep Research 长文报告用逐维度 [[Rubric-Based-Evaluation]] 锚点 + faithfulness 检查（每条论断是否由检索数据支持）+ A/B 基线比较（基线是参考点，不是 ground truth）。每个分数携带评语与 trace，使"哪些 case 动了、哪些标准动了、评判者为什么说这个分"可追查。

更有价值的是它的反例：两个 rubric 标准（来源广度 vs 归因质量）互相拉扯，聚合分数掩盖冲突，一次没问题的更新被误判为回归、回滚近一周。[[Evaluator-Miscalibration]] 由此给本 Topic 补上元验证原则：**评估器本身必须被验证**——失准的评估可能产生虚假信心或错误拒绝，特别是在分数直接驱动自动晋升时。这与"成本可观测性"一节的警告同构：任何单一聚合度量（token 成本、评估总分）都会掩盖维度间的拉扯，可验证边界必须包含对度量工具本身的校准审查。

## 验证器自身也是验证边界：形式验证镜像

Lean kernel soundness bug #14576 事后分析（[[20260801-lean-kernel-soundness-bug-postmortem]]）把"评估器必须被验证"推进到正确性保证最强的领域：AI 辅助构造的 Collatz "反证"同时骗过了 Lean 官方 kernel 和独立检查器 nanoda——因为两个不相关的实现 bug 恰好对齐。它给本 Topic 三个增量：

- **独立性有效，但以新鲜度为前提**：攻破独立检查需要两个独立实现各有一个不同 bug，机制本身成立；但 nanoda 的 bug 早一周已修复，独立检查器在该具体缺陷下失效；持有旧版本不等于在所有其他任务中没有独立检查。应跟踪版本及已知漏洞，验证关键用例。异构验证必须配套版本跟踪基础设施（comparator.live 每日同步）。
- **信任边界原则**："健全性不能依赖不可信组件拒绝构造坏项；kernel 必须在自己的进程内独立拒绝"——与"containment 不能依赖模型自我克制、护栏必须由 harness 独立执行"是同一条原则（详见 [[Agent-Verification]] 形式验证镜像节）。
- **攻防两端同时加速**：AI 既生产 exploit，又审计验证器（OpenAI 安全 AI 找出更多 kernel 错误）——可验证边界不是静态建设，而是 [[Cybersecurity-Proof-of-Work|proof-of-work 式]]的持续投入竞争。

## 验证可靠性的三维检查框架

2026-09-19 对 EX-001 / EX-002 / EX-004 的第一批一手证据编译后，可以把“可验证”进一步拆成三个相互耦合、但不能互相替代的门：

| 门 | 核心问题 | 当前主要证据 | 不能被什么替代 |
|---|---|---|---|
| **验证器独立性** | 多个 verdict 是否共享同一错误结构或行为偏差？ | [[20260408-arxiv-2604.07650-llm-judge-behavioral-entanglement]]、[[20260528-apple-nine-judges-two-effective-votes]]、[[20260711-llms-as-a-jury-shared-error-floor]] | verifier 数量、模型品牌/家族或简单多数投票 |
| **证据取得与完整性** | judge 是否能看到、主动检查、意识到缺口并正确解释必要证据？ | [[20260420-aj-bench-agent-as-judge]]、[[20260506-partial-evidence-bench]]、[[20260811-redagentbench-executable-red-teaming]] | 更独立的 judge；独立但看不到关键状态仍会漏判 |
| **真值与成功 provenance** | reference 是否正确、环境权威状态是什么、动作是否真的形成目标 post-state？ | [[20260507-envtrustbench-evidence-grounding]]、[[20260218-openai-evmbench]]、[[20260811-redagentbench-executable-red-teaming]] | 更完整的 trace；trace 完整也不能自动证明 reference 或最终状态正确 |

**判断（综合）**：生产级验证器不能只追求“再找一个模型来评”，也不能只追求“给 judge 更多上下文”。更可靠的验证链至少要同时回答三件事：**判断信号是否足够独立、必要证据是否真正可取得且被检查、最终判定是否锚定到可信 reference / environment truth / execution post-state**。任一门缺失，都可能得到高一致性但错误的结论。

- **证据**：[[20260408-arxiv-2604.07650-llm-judge-behavioral-entanglement]]；[[20260420-aj-bench-agent-as-judge]]；[[20260506-partial-evidence-bench]]；[[20260811-redagentbench-executable-red-teaming]]；[[20260507-envtrustbench-evidence-grounding]]；[[20260218-openai-evmbench]]
- **边界**：这是跨来源形成的工程模型，不是已证明的必要/充分定理。当前这组研究中仍没有一个 benchmark 在固定任务、reference、预算和执行环境后，同时交叉操纵 verifier independence、evidence condition 与 provenance condition，因此三门之间的因果效应大小仍需联合实验。

这个模型还给出三个反例式提醒：

1. **多模型投票不等于独立验证**：若模型存在行为纠缠或 item-level correlated errors，多数票可能只是重复同一失败模式。Apple 的 9-judge / 7-family 面板只有约 2.18 个有效独立投票；而 LLM-Jury 又显示 shared-error floor 在不同任务域从接近 0 到明显非零不等，因此独立性必须按 error covariance / effective sample size / task-conditioned floor 实测，而不是按模型数量或家族数推断。
2. **更多证据不等于更可靠的 verdict**：若关键状态没有被主动检查、授权视图本身不完整，或 judge 把非权威 observation 当成 truth，额外上下文只会扩大可误读材料。
3. **确定性 replay 不等于 reference 正确**：EVMbench 的执行 replay 可以非常强，但 OpenZeppelin 对部分漏洞 reference 的争议说明，execution truth 与 reference truth 必须分开审计。

## 第二批证据对三道门的细化

第二批来源没有迫使模型增加“第四道门”，而是把后两道门内部的机制拆得更清楚：

- **证据门不只是 access**：[[20260806-skilltv-bench]] 显示，judge 即使拥有 trajectory、artifact 和可检查环境，也仍需要 procedural verification knowledge 来决定检查对象、顺序和失败条件；[[20260507-cited-but-not-verified]] 则显示，检索深度增加后事实归因可能恶化，因此 evidence coverage 与 synthesis capacity 不能合并。
- **reference 不是静态常量**：[[20260827-agentjudgebench]] 的 paired with/without-ground-truth 条件说明，reference availability 会直接改变 judge 行为，而且更完整的 reference 不一定单调提高 alignment；对部分 judge 还会出现 over-anchoring。
- **success 也需要 provenance**：[[20260727-acquabench-success-provenance]] 用 CLEAN/GOLD/SHAM matched intervention 区分“按授权信息完成”与“因为获得目标值而成功”。这说明正确 post-state 仍不足以解释成功路径是否合法或是否具有可归因性。

因此三道门可进一步写成：

```
verifier independence
        ×
evidence access → inspection procedure → completeness awareness → synthesis
        ×
reference truth → environment truth → execution truth → success provenance
```

**判断（综合）**：验证系统的目标不应是最大化单一 judge score，而应降低“同源判断 + 不完整/误解释证据 + 错误 reference 或不可解释 success”同时发生的机会。

- **证据**：[[20260806-skilltv-bench]]；[[20260507-cited-but-not-verified]]；[[20260827-agentjudgebench]]；[[20260727-acquabench-success-provenance]]
- **边界**：第二批仍然没有给出把 verifier independence、inspection procedure、reference condition、environment state 与 success provenance 全部放进一个 factorial design 的联合实验。当前模型适合作为工程检查框架，不应用作已证明的因果分解。

## 第三批证据：reference 必须是版本化的可识别契约

EX-004 第二批没有增加“第四道门”，而是把第三道门最容易被忽略的一段——reference truth——拆成一条更严格的 reference contract chain。

~~~text
task / specification validity
  → target identifiability
  → semantic-equivalent solution space
  → versioned reference / evaluator contract
  → run-level environment / execution truth
  → success provenance
~~~

### 1. Gold patch、hidden tests 或 expected actions 都不能天然充当真值

[[20260223-openai-swe-bench-verified-audit]] 与 [[20260708-openai-swe-bench-pro-audit]] 直接显示，coding benchmark 中剩余失败可以来自：

- 题面欠规格；
- 测试过严，把某一实现细节当成唯一正确解；
- 测试覆盖不足，让不完整修复通过；
- prompt 与测试目标互相误导；
- gold patch / benchmark content 污染。

因此：

~~~text
model failed benchmark
        ≠
model lacked the target capability
~~~

前提是测量装置本身先通过 specification / test / contamination audit。

### 2. Reference truth 先要求“目标可由授权证据识别”

[[20260423-openai-genebench-target-identifiability]] 把这一点做得最明确：评分 target 应是能从 agent-visible staged data 恢复的 realized-data quantity，而不是隐藏数据生成过程里的不可恢复参数。

所以在 reference 之前还有一层：

~~~text
allowed evidence
  → identifiable target
  → reference value / tolerance
~~~

如果目标本身不可识别，grader 再精确也只是在精确比较一个不可由任务证据恢复的量。

### 3. Semantic equivalence 是 reference contract 的一部分

[[20250703-agentic-benchmark-checklist]] 把 task validity、outcome validity 与 benchmark reporting 分开，并明确要求检查：

- ground-truth correctness / isolation；
- semantic equivalence；
- Oracle solver；
- judge-human agreement；
- environment / contamination；
- flaw impact。

这意味着 reference 不能把某个 developer patch、某条 tool sequence 或某种字符串表达直接升级为唯一真值，除非任务契约确实要求它。

### 4. Reference 必须版本化，因为 benchmark 修复本身会改变能力读数

[[202602-tau3-task-fixes]] 对 airline 27 个、retail 26 个任务同时修复错误 expected action、歧义、不可行约束、fallback 与 loophole。修复后 airline pass^1 按模型提高 14–20 个百分点，部分 pass^4 变化更大。

这并不是固定 trace 下只替换 reference 的单变量实验，但它足以证明：

> benchmark task / policy / expected-action / evaluator 的版本变化可以在模型不变时显著改变测得能力。

因此一次可审计的 benchmark result 至少应绑定：

~~~text
benchmark / task version
  + specification / policy version
  + reference / expected-action version
  + evaluator version
  + environment identity
  + model / trial identity
~~~

### 5. Human audit 是 benchmark-construction control，不是逐 run external oracle

OpenAI 两次 coding audit 与 GeneBench 都使用了独立人审或构造期复核，但这些证据的稳定边界相同：

- 它们能验证 task/reference/evaluator 的质量；
- 不能据此声称每个 agent trajectory 都获得了独立外部真值裁决；
- 更不能替代 EX-001 的 verifier-independence 测量。

这也是为什么当前三道门仍保持分离：

~~~text
verifier independence
        ×
evidence acquisition / inspection
        ×
reference contract / environment / execution / success provenance
~~~

### 6. EX-004 的稳定工程字段

对 benchmark / verifier 结果进行生产级复核时，第三道门现在至少需要记录：

- task/spec owner；
- task/spec version or hash；
- target/estimand definition；
- identifiability basis；
- semantic-equivalence rule；
- reference owner/version；
- evaluator/test version；
- environment version/state；
- contamination/exposure status；
- external adjudication scope；
- result/provenance identity。

### 7. Test pass 与 developer patch 都不是最终语义真值

[[20250319-patchdiff-swe-bench-correctness]] 把 coding benchmark 的 reference chain 再往前推进一步。

SWE-bench 的有限测试集可能把一个 patch 判为通过，但 PatchDiff 仍能发现其行为和 developer patch 不一致：

~~~text
benchmark test pass
        ≠
behavioral equivalence
~~~

但另一边也不能直接写成：

~~~text
behavior differs from developer patch
        ⇒
generated patch is wrong
~~~

因为 developer patch 也只是一个实现，而不是所有合法语义的枚举。

因此 coding-task 的更稳妥验证链是：

~~~text
test pass
  → differential behavior check
  → discrepancy
  → semantic / manual adjudication
  → final verdict
~~~

PatchDiff v2 报告 29.6% 的 plausible patches 与 developer patch 有行为差异；对其中抽样的77个 suspicious patches，人工复核确认22个（28.6%）错误、4个正确、51个不确定（Table 8）。这个差距本身就是重要证据：**behavioral difference 是审计信号，不是天然 verdict。**

### 8. Reference/evaluator correction 可以在 agent 不变时改写 measured capability

[[20260331-elt-bench-verified]] 提供了另一种更强的 benchmark-side correction 证据。

在同一 SWE-Agent + Claude Sonnet 4.5 设置下：

~~~text
原 evaluator / GT
SRDT = 46/203 target data models = 22.66%

修正 evaluator semantics
+ 移除无法可靠确定的 GT columns
        ↓
SRDT = 66/203 target data models = 32.51%
~~~

论文报告同一 agent/model 配置下重新评估所得差异；测量装置改变，不是模型升级。不能仅由配置固定推断全部执行轨迹固定。

更关键的是，30 个疑似 ground-truth calculation error columns 经三位独立 data engineers 重算后，平均 pairwise exact-match agreement 只有 57.8%。因此维护者没有以多数票制造“新真值”，而是删除这些无法可靠修正的 columns。

这给 reference contract 增加两个明确规则：

1. **semantic-equivalence rule 必须进入 evaluator version**，例如 boolean、float tolerance、format、NULL、order 等；
2. **不可稳定识别的 reference 应移除或降级，而不是强行补一个 authoritative answer。**

因此：

~~~text
agent/model configuration fixed
  + evaluator/reference version changed
        →
measured capability changed
~~~

这不是模型能力变化，而是测量装置变化。

### 9. EX-004 第二阶段收敛边界

PatchDiff 与 ELT-Bench-Verified 补齐了此前仍缺的两个工程字段：

- **behavioral-equivalence audit**：test-pass 后仍需检查有限测试之外的行为；
- **corrected-measurement delta**：reference/evaluator 修正本身能改变测得能力。

它们没有改变三道门结构，也没有证明第三道门是普遍必要/充分条件。

**判断（综合）**：reference 不是“答案文件”，而是被版本化、可识别、允许语义等价、可追溯到 task/spec 与 environment 的评测契约。只有这个契约先可信，execution truth 与 success provenance 才有可解释的锚点。

- **证据**：[[20260223-openai-swe-bench-verified-audit]]；[[20260708-openai-swe-bench-pro-audit]]；[[20250703-agentic-benchmark-checklist]]；[[20260423-openai-genebench-target-identifiability]]；[[202602-tau3-task-fixes]]；[[20250319-patchdiff-swe-bench-correctness]]；[[20260331-elt-bench-verified]]；[[20260827-agentjudgebench]]；[[20260727-acquabench-success-provenance]]
- **边界**：这些材料仍没有在同一 task/trace 上同时随机化 reference quality、evidence visibility、verifier independence 与 success provenance；因此它们支持工程契约与机制分离，不构成三门必要/充分性的 factorial proof。

## 先自动化认知基础设施，再自动化任务

Trail of Bits 的 Miden zkVM 审计提供了一个明确的工程路径：当领域缺少 LSP、decompiler、静态分析和形式模型时，Agent 的高杠杆用途不是直接扩大审计自主性，而是先把隐式语义转换成 IR、数据流分析、回归测试与可检查 theorem。

**判断**：Agentic Engineering 的可验证边界可以通过“自动化认知基础设施”被主动扩张；模型能力不必先达到专家级，只要生成结果能够被确定性工具和形式化边界筛选，“good enough” 就可能产生高价值工程杠杆。
- **证据**：[[20260918-trailofbits-auditing-good-enough-ai]]；Miden 项目用 Agent 构建工具链，并由 regression、abstract interpretation 与 Lean kernel 承担关键验证。
- **边界**：这种收益依赖问题能被编码为稳定语义和检查器；对缺乏 oracle、形式规范或可观察状态的开放任务，增加工具并不会自动产生同等可验证性。

## 任务完成率为什么不是可靠性

任务完成率只观察终点，不能单独回答“为什么成功、是否可重复、是否越界、评测本身是否可信”。本 Topic 的四层验证对象——输出、路径、上下文、行为——解决的是 Agent 运行过程是否可检查；[[Evaluation-Integrity]]再向外补一层，检查 **reference、scope、实际可达面与 monitoring / stop semantics 是否仍与评测声称的对象一致**。

因此至少要区分三件事：

```text
Task success
  ≠ verified execution
  ≠ trustworthy evaluation
```

- `task success`：这一次最终结果看起来完成了任务。
- `verified execution`：结果、关键路径、上下文充分性和停止/升级行为有可检查证据。
- `trustworthy evaluation`：用于证明前两者的 reference、环境边界和评测流程本身没有泄漏、漂移或越界。

一个 Agent 可以“任务做成了”但路径越权；也可以通过一个已污染或边界失真的 benchmark。反过来，评测环境完整也不代表生产动作已经被正确授权和可恢复；这一层由 [[Agent-Security]] 继续约束。

**重编译边界（2026-10-15）**：这是对本页既有验证结构、[[Evaluation-Integrity]] 与 [[Agent-Security]] 的关系重组，没有增加新的外部 Evidence。它用于避免把“成功率高”直接偷换成“系统可靠”。

## 与现有 Topic 的关系

- [[Agentic-Engineering-Patterns]]回答“如何用 Agent 做软件工程”。
- [[Building-Effective-Agents]]回答“Agent 工作流有哪些架构模式，以及何时应优先使用确定性 workflow”。
- [[Evaluation-Integrity]]回答“用于证明 Agent 成功的 benchmark、reference、scope 与运行环境本身是否可信”。
- [[Agent-Security]]回答“当 Agent 能产生外部动作时，授权、执行、撤销与恢复是否闭环”。
- [[Agentic-Workflow-Token-Efficiency]]回答“生产级 Agent 工作流怎样控制可观测成本”。
- [[Agent-Logic]]回答“企业工作流中的确定性结构怎样进入 Agent harness”。
- 本 Topic 回答“这些模式怎样跨过 demo 与生产之间的断层”。

## 长时自治：过程性指令应变薄，硬性边界应下沉（2026-12）

[[20261216-claude-dev-rethinking-claude-code-best-practices]] 将模型、Harness 与 Environment 的责任重新分配：模型负责理解目标和选择步骤；Harness 负责权限分类、拒绝规则、Hooks、Session 编排；Environment 负责 Sandbox、凭据和网络隔离；测试与 CI 负责可重复的结果检查。

**关键区分**：模型升级后应移除已经失效的 Prompt 仪式、重复提醒和旧模型补丁，但不能同步删除保护不可逆操作的 deny rules、凭据隔离、测试 Oracle、发布审批和独立验收。分类器仍属于概率机制；对于不可撤销副作用，必须有模型之外的硬边界。

长时并行 Session 也不意味着验证可以后置：任务应有清晰完成标准、独立工作区、可见的中间状态和统一 CI；云端 Session 未必继承本地全部权限规则，需在实际运行环境核验。

## 结论

Agent 工程的下一步不是更像人，而是更像实验室：输入可控，状态可观测，失败可复现，边界可拒绝。

验收、授权、可恢复性及实际控制权需要分别验证；可验证性并不自动授予权限或所有权。
