---
type: source-summary
title: "Concrete Engineering Techniques Instead of the Software Factory Label"
canonical_url: "https://x.com/poteto/status/2130046873268334977"
author: "lauren (@poteto)"
published: 2026-12-08
created: 2026-12-29
updated: 2026-12-29
raw_state: full
raw_storage: r2
evidence_level: low
claim_type: mixed
tags:
  - agentic-engineering
  - coding-agents
  - verification
  - harness-engineering
source_locator:
  - "开头三段：术语 Software Factory 的语义扩散、工程师自己拥有代码、将模型判断转为确定性检查的主张"
  - "清单 1–2：Codebase shape 与 Static analysis"
  - "清单 3–4：Testing 与 Formal methods"
  - "清单 5–6：Runtime 与 Feedback loop"
  - "清单 7：不可机器判定时保留 Agent judgment"
---

# Lauren：从“Software Factory”口号转向可执行的 Agent 工程技术

> [!info] 来源与捕获范围
> [2026-12-08 X 原帖](https://x.com/poteto/status/2130046873268334977)，作者 lauren（@poteto）。已捕获目标帖完整英文正文，私有归档至 R2；正文末尾所链接的演讲视频 *All Code Is Slop (Except Mine)*、同一对话中另一图片帖及读者回复**不在本次原文捕获范围**。本文是来源分析，不是演讲视频的全文编译。原帖是工程技术倡议与清单，没有给出逐项技术的受控对照数据，因此其性能及成本效果主张仅按作者观点处理。

## 问题与核心论点

作者认为“software factory”已被过度泛化，不足以帮助工程师选择具体做法；与其讨论标签，不如建设**自己拥有、可移植、由代码仓库执行的检查与反馈系统**。其中心提议是把原本需要 Agent 反复判断的可判定规则转为确定性程序，以改善结果一致性、减少不必要的 token 消耗；仍需模型判断的规则、Skills、Prompt 和代码审查，则通过 eval 检验其增量作用。

这不是“消灭 Agent 判断”：Agent 负责目标解释、方案选择、诊断及难以编码的例外；机器可判定的部分由可信类型/测试/运行时/CI 提供反馈。作者也**没有证明**所有这些机制组合起来比某个托管平台更便宜或更好，所谓 vendor independence 主要针对工程师拥有的规则代码，不自动覆盖模型、执行环境和依赖的可移植性。

## 原帖七类工程机制及知识边界

| 层次 | 原帖列举的技术 | 可交付的工程约束 | 不能替代的判断 |
|---|---|---|---|
| 1. Codebase shape | Type/refinement types、深模块与清晰边界、AST codemods、删除遗留 API | 让不合法状态难以表达，减少 Agent 模仿错误旧模式 | 需求是否正确、模块边界是否合适、变更范围是否必要 |
| 2. Static analysis | Typecheck、Lint、Formatter、Import/dependency boundary、dead code 检测 | 在执行前拒绝符合已定义规则的违规变更 | 业务语义、未建模架构风险、误报与漏报 |
| 3. Testing | Integration/E2E、Snapshot/Golden、Property/Fuzz、Model/Differential/Contract、Mutation testing | 用可重跑案例、性质和差分检查行为及测试有效性 | 预言机正确性、测试代表性、风险覆盖 |
| 4. Formal methods | TLA+ 模型检查、Lean/Coq 证明助手、Z3 SMT 与合约 | 对形式化模型/约束范围内的性质进行系统证明或搜索 | 形式化规格是否对应真实意图；不是无条件“所有输入均正确” |
| 5. Runtime | Assertions/invariants、确定性模拟、录制回放、Tracing、Feature Flags、Canary | 生产行为可观测、回放、逐步发布和回退 | 环境外部效应、隐蔽风险、缺失观测与责任归属 |
| 6. Feedback loop | CI gate、可复现构建、Sandbox、快速测试与 Evals | 将前述检查变成 Agent 可见的可靠反馈 | CI 是否具有保护权限、评测是否真实代表成功 |
| 7. Agent judgment | Rules、Skills、Prompts、Code review | 处理剩余不可机械判定的问题，并对其做独立评测 | 不应将必要授权与安全规则仅交给模型自我约束 |

原帖“less unit tests”是**偏向更多行为/集成级验证的取舍建议**，不是单元测试普遍无用的实证结论。形式化验证只能验证给定形式规格及假设，不能由工具名称推导出全系统正确。Mutation testing 衡量测试对特定变异的敏感度，不能独立证明需求正确。

## 与已有 WiKi 的增量关系

1. **与 [[20261204-x-poteto-agent-instructions-ablation]] 的直接延续**：12 月 4 日帖子提出审计 Agent-facing prose、把可强制规则搬进 CI/Lint/Test、用 A/B/C 消融检查 Skills 与 Instructions 的必要性；12 月 8 日帖子补充了可实际迁移的**七类工程手段**，尤其补上形式化方法、运行时模拟、录制回放、代码库结构治理及突变测试。两篇都是作者的方法建议，不是两次独立性能实验。
2. **与 [[Verifiable-Agent-Engineering]] 的联系**：验证层次从静态约束发展到测试、形式规格、真实运行与反馈闭环；每层有不同证据语义。机器检查的“通过”不等于业务目标、授权和已部署外部效果均满足。
3. **与 [[Agentic-Engineering-Patterns]] 的联系**：代码库结构也是 Agent 的工作环境；删除过时 API 和建立稳定模块边界，比在 Prompt 中反复提醒“不要采用旧模式”更可执行，但迁移前需验证兼容性。
4. **与 [[Enterprise-AI-Factory]] 的概念辨析**：作者批评的是**软件工程语境中被泛化的 software factory 标签**；既有企业 AI Factory 主题主要研究跨部门 AI 生产与治理能力。不能因两者英文都含 factory 就否定 P&G 等案例的具体组织机制。应评价机制、适用范围与可验证结果，而非依赖标签。
5. **与 [[Thin-Harness-Fat-Skills]] 的联系**：Agent 规则“放在哪一层”不是单纯 Harness 与 Skills 二选一，而是先识别可执行控制与尚需语义判断；保留 Skills 作为按需解释与方法层，权限及关键禁止行为仍须由可信执行面强制。
6. **与 [[Meta-Harness-Optimization]] 的联系**：外层 Harness 变更不仅要比较任务质量和 token，还应记录具体新增的类型、规则、测试、模拟器或回归检查；然而“更确定性”仍可能带来错误规格、误阻断和维护成本。

## 方法质疑：何时确实值得“确定性化”

- **先明确不变量与外部事实**：如果判断依赖持续变化的用户意图或业务语义，机械化可能只是把错误假设永久固化；设计 Schema、类型、测试时需用负例和独立验收挑战规格本身。
- **不把约束数量当成熟度**：额外规则会增加运行、维护及假阳性成本。比较至少包含目标任务成功率、关键禁止行为、误拒/漏拒、执行和 token 成本、测试/CI 延迟及回滚效果。
- **分级使用方法**：高价值风险可选形式化模型、性质测试及隔离模拟；普通业务功能以现有契约、集成/E2E 和现实终态验证为主。不能因为清单列出 TLA+、Lean、Coq、Z3 就要求每个仓库全部采用。
- **保护执行层**：如果 Agent 可以修改同一 PR 的 CI policy、批准自己的变更或修改并立即使用自己的测试 Oracle，则“确定性”可能只是在可篡改的边界内成立。需要受保护的门禁、固定基线和版本绑定证据。
- **严谨检验 token 收益**：原帖声称减少 token，但没有基准、模型/任务分布或对照。应配对相同任务、固定环境/预算，记录工具时间、Token、执行轮次、最终正确性和失败率；不能从规则更短直接推导系统更高效。

## 可复用工程决策框架（本库综合）

遇到重复 Agent 失误时，依次追问：

1. **根因是否可复现？** 有无真实失败、输入、期望结果和责任模块，而非只依据 Agent 总结？
2. **性质是否可判定？** 能否用类型、Schema、Lint、静态图检查、契约、性质或集成测试表达？若可以，优先做最小可执行强制约束。
3. **反馈是否可被信任？** 检查规则/测试的独立保护、测试 oracle 的正确性、真实环境执行与外部效果。
4. **剩余判断是否必须使用 Agent？** 保留人类目标裁决、业务取舍、异常分析、必要 Skill；用真实任务、独立检验及消融确认净收益。
5. **新增工程复杂度是否值得？** 用质量、风险、维护和成本的实际变化决定是否沉淀，避免把每次偶发错误都变成永久基础设施。

**综合判断**：可持续的“软件工厂”不是某套统一的魔法产品，而是可复用的工程约束、反馈与责任闭环。原帖的独特贡献是跨层技术清单和拒绝空泛术语，不是给出了一组已被量化证明的性能提升系数。

## 关联概念

[[20261204-x-poteto-agent-instructions-ablation]] · [[Agentic-Engineering-Patterns]] · [[Verifiable-Agent-Engineering]] · [[Enterprise-AI-Factory]] · [[Thin-Harness-Fat-Skills]] · [[Meta-Harness-Optimization]] · [[Evaluation-Integrity]]
