---
type: entity
title: AI in Mathematics
aliases:
  - AI数学
  - 数学AI
definition: "AI在数学领域的应用与进展，包括自动定理证明、问题求解、概念发现等，被认为是AI能力的前沿指标"
created: 2026-07-01
updated: 2026-12-11
evidence_level: medium
claim_type: mixed
tags:
  - AI-capabilities
  - mathematics
related_entities:
  - '[[Conceptual-Breakthroughs]]'
  - '[[Grindability-vs-Verifiability]]'
  - '[[Autoregressive-Generation]]'
  - '[[Scientific-Discovery-AI]]'
  - '[[Human-Curation]]'
source_raw:
  - "[[20261125-oneill-weekend-machine-mathematics]]"
  - "[[20261120-mit-mathocalypse-mathematicians-future]]"
  - '[[20260701-grant-sanderson-ai-math-future]]'
  - '[[20260801-lean-kernel-soundness-bug-postmortem]]'
  - '[[20261002-meta-solving-open-research-problems-together]]'
  - '[[20261021-microsoft-kls-human-ai-math]]'
---

# AI in Mathematics

## O’Neill 周末机器数学实践：边界改善与独立发现必须分开（2026-11）

[[20261125-oneill-weekend-machine-mathematics]] 报告六项数学进展，包括 ζ 函数六阶矩下界、二次 L 函数非零比例、素数间隔及七循环强积。作者并未宣称解决所有原始猜想，并承认自身理解有限。部分结果声称使用 Lean，另有大规模计算证书；开放权重模型的重推导包含部分提示。

- **综合判断**：评价 AI 数学研究应分别记录原问题、实际改善命题、适用范围、先验提示、计算资源、形式验证及独立专家复核。不能由有证书的局部改进推导原猜想已解决，也不能由提示下重推导推导独立原创。
- **证据边界**：个人实践自述；本轮未取得六项成果的 PDF、代码及证书，未复跑 checker。

> [!definition] 定义
> **AI in Mathematics** 指AI在数学领域的应用与进展，包括自动定理证明、问题求解、概念发现、证明验证等。数学被认为是AI能力的前沿指标，因为其高度可验证性和结构化特性。

## 核心要点

### AI在数学中的进展速度

访谈提出数学是观察部分推理进展的场景；不同领域任务、反馈、风险与成本不同，不以数学成绩预测整体经济自动化。

### AI擅长的数学领域

- **几何**：AlphaGeometry 2在2024 IMO接收已形式化P4后19秒求解，非端到端；见[官方报告](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)。
- **数论**：AI可以找到Erdős问题的反例
- **代数**：AI可以处理多项式求解问题

### AI在数学中的局限

- **组合数学**：2024两题未解仅为该次观察；不能据此划定领域长期能力或创造力。
- **概念突破**：须检验新概念、已有思想重组及开放问题原创性，不能假设自回归不能跨领域连接。
- **搜索与验证**：并行、重置、路线可达性、独立验证及计算预算影响不同任务的表现。

### 数学作为AI能力的试金石

Grant Sanderson认为，数学是观察超级智能的第一个领域。AI在数学中的进展模式将揭示：
1. AI如何处理需要创造性思维的任务
2. AI如何连接不同领域的知识
3. AI如何产生新的概念和理论

## 关键数据点

- 2024 AlphaProof+AlphaGeometry 2共28/42、银牌水平；2025高级Gemini Deep Think自然语言4.5小时内35/42、金牌水平，见[[AI-Mathematics-Future]]。协议不同。
- OpenAI内部模型2026-05反证Erdős单位距离渐近上界猜想，外部数学家检查；代数数论跨域连接真实案例，不是确定精确渐近阶。后续Huang公开模型8次已知反证目标重推导，不算8次盲态原创。
- Montgomery-Dyson在IAS的午餐对话揭示了随机矩阵理论与Riemann假设的联系
- **AI 双重角色：exploit 生产者 × 验证器审计者**（2026-08 Lean kernel 事后分析）：AI 辅助产出的 Collatz "反证"精准利用了 Lean kernel 与 nanoda 检查器各自的实现缺陷（两个不相关 bug 对齐），同时骗过两端——AI 生成的验证级产物开始压力测试*验证基础设施本身*；同一事件中 OpenAI 的 cybersecurity 专用 AI 又反向找出 Lean kernel 的更多编程错误。数学前沿的攻防两端同时加速（[[20260801-lean-kernel-soundness-bug-postmortem]]，验证独立性分析见 [[Agent-Verification]] 形式验证镜像节）。

## 从竞赛 benchmark 到开放研究协作（Meta Muse Spark，2026-10）

[[20261002-meta-solving-open-research-problems-together]] 把 AI 数学能力从“已有标准答案的高难竞赛题”推进到一个不同的评价对象：**没有 answer key、允许失败回退、需要处理 prior art 与研究信用的开放问题**。Meta 报告数学家使用 Muse Spark 1.1/1.2 Thinking Mode，通过普通 meta.ai chat、无 custom research scaffold 合作形成六篇论文，并称其中五篇回答此前开放的研究问题。

这组案例的重要增量不是“模型独立做数学”，而是 AI 在 research workflow 中承担了多种不同功能：

- proof calculation / argument revision；
- 生成 GAP 搜索程序并寻找 counterexample；
- probabilistic reframing 与 proof strategy exploration；
- 跨 number theory / p-adic string theory 的 connection proposal；
- candidate proof 与 technical-section drafting。

与此同时，人类仍承担 problem selection、关键 proof idea、错误修订、结果验证、prior-art / concurrent-work 处理和最终论文责任。Meta 还要求第二组数学家复核，并在论文中标注哪些段落主要由研究者或 AI 起草。

**判断**：当 AI 进入开放数学研究后，合理的能力单位从 `model → answer` 转向 **`human-AI research system → auditable research artifact`**。最终 theorem/counterexample 仍然重要，但 provenance trace——谁选问题、谁提出关键 idea、谁写搜索程序、谁验证、谁修正、是否独立 concurrent discovery——开始成为评价不可缺失的一部分。

- **证据**：[[20261002-meta-solving-open-research-problems-together]]；来源逐项描述六个合作案例及统一 collaboration principles。
- **边界**：这是 Meta 对自身合作项目的官方总结，没有公开失败项目 denominator、human-only baseline、interaction/compute cost，也不是六篇论文的独立 correctness audit。它支持“AI 已在专家主导的开放数学研究中产生论文级贡献”，不足以证明自主数学研究已解决。

这也与 [[20260918-terence-tao-if-math-more-than-proof]] 的边界一致：**生成 proof artifact 与产生可被共同体理解、检查和继续构建的数学知识不是同一件事。** Meta 明确把目标写成帮助研究者发展他人可以理解和 build on 的 insight，并保留复核、起草 attribution 和 prior-work provenance；这些治理动作本身就是从 demo 进入 science 的组成部分。

## Human-directed search 的反事实证据：KLS 猜想（Microsoft，2026-10）

[[20261021-microsoft-kls-human-ai-math]] 给“专家主导的人机开放研究”增加了一个比案例叙述更强的对照。Xinzhi Zhang 等人在 KLS 猜想证明过程中，让多个 Agent 并行探索 100+ candidate approaches；研究者持续查看中间结果、剪枝、重定向，并把最有希望的局部结果带入下一轮。AI 主要承担高阶 tensor 计算、详细推导、候选搜索、manuscript preparation 和 internal proof checks；最终 recursive refinement、反复应用以及 error accumulation 的关键证明由研究者完成。

同一项目还做了一个重要 counterfactual：使用多个领先模型反复进行 unguided solve attempts，并投入与主流程大致相同的总 token budget，但未完成目标。

**判断**：在前沿数学研究中，更多 token 并不自动等于更强 discovery。当前高价值的人类输入更像 **search-policy control**：决定哪条 branch 值得继续、什么时候把局部 criterion 连接到既有方法、什么时候回退。AI 放大探索宽度，人类 judgment 决定搜索树的有效形状。

- **证据**：[[20261021-microsoft-kls-human-ai-math]]，“Technical details”与“Human-AI guidance”。
- **边界**：这是 Microsoft 对自家研究的官方总结；“roughly same token budget”不是严格随机对照，也不能单独量化 AI 对最终关键思想的贡献比例。

### 验证链：独立证明 + Lean formalization

完整证明发布同日出现另一组专家的独立完整证明，第三个证明也使用 closely related idea；随后又出现基于关键 criterion 的 Lean 4 formalization。这里的价值不只是“多一个 verifier”，而是引入不同 failure mode 的 oracle：独立数学推导降低单一 reasoning chain 的脆弱性，形式化则检查可机器表达的逻辑链。

这与 Meta Muse Spark 案例共同说明：AI 数学的可信单位正在从“模型给出答案”扩展为 **provenance + independent replication + formal verification + community digestion**。

## MIT 圆桌：“Mathocalypse”之后的数学研究规范（2026-11）

[[20261120-mit-mathocalypse-mathematicians-future]] 是 MIT 对 “AI and Society: The Future of Math” 圆桌的报道，参与者包括 Jacopo Borga、Michael Hopkins、Bryna Kra、Tristan Buckmaster，由 Kevin Hartnett 主持。它补充的是数学共同体如何应对 AI，而不是新的数学证明或独立技术评测。

报道提到 AI 数学能力跃迁、OpenAI 对 Navier–Stokes 相关证明的声明，以及 722 篇 AI 相关数学稿件引发的 “mathocalypse” 讨论。**这些是报道中的事件背景与公开主张；该文没有提供证明文本、形式化证书或独立审查，不能据此断言 Navier–Stokes 问题已被确认解决。** 报道中将 Millennium Prize Problem 称为 “unsolvable” 的措辞也不应作为数学结论；应表述为长期未解决的开放问题。

圆桌讨论的关键分歧集中在：
- **证明产出与理解的区别**：AI 能生成候选证明或长推导，不代表数学家已理解关键构造、假设和推理路径；参与者对当时部分 AI 数学论文的质量持怀疑态度。
- **研究信用从优先权向解释能力扩展**：Bryna Kra 主张不要把“第一个证明”或速度作为唯一目标，招聘与晋升还应考察研究者是否真正理解并能解释自己的工作。
- **exposition 与知识策展价值上升**：Michael Hopkins 强调清晰解释、重述旧定理和组织知识的专业价值；讨论提及 exposition 期刊及 Mathematical Discourse 视频期刊。
- **教育路径分化**：学生既有 “AI vegans”，也有善于用 AI 探索的学生。AI 可以帮助数学直觉强、执行能力弱的人探索，但不能把借助 AI 得到答案等同于能力内化。
- **人类贡献迁移**：问题选择、数学直觉、路线判断、结果解释、prior art、证明核验与传播，可能比单纯生成文本更稀缺。

**综合判断**：AI 可能扩大数学搜索与候选证明产能；数学共同体需要把“生成的 proof artifact”转化为“可理解、可复核、可复用的数学知识”。形式化验证能检查可表达的逻辑链，但不能自动解决概念价值、原创性、研究信用或 exposition 质量。

**证据边界**：本文是一场圆桌的媒体报道，不代表四位数学家形成统一结论，也没有独立验证其提到的 AI 数学成果、稿件数量或研究质量。应将其作为研究规范与职业结构的讨论材料，而不是 AI 已取代数学研究的证据。

## 前提与局限性

- **前提**：数学的可验证性使其成为AI进展的理想测试场
- **条件**：可磨性影响搜索成本，验证与方法可达性另行评价。
- **局限**：证明有效性与概念传播、解释力及长期影响不同；历史个案非统一验证期。
- **局限**：生成方式不能直接推出跨领域能力上限；需任务对照。

## 关联概念

- [[Conceptual-Breakthroughs]] — AI在数学中的核心挑战是产生概念突破
- [[Grindability-vs-Verifiability]] — 搜索成本与可靠验收互补
- [[Autoregressive-Generation]] — 自回归方式的局限性影响AI的数学能力
- [[Scientific-Discovery-AI]] — 数学是科学AI的一类验证场景，非整体代理指标

## 来源

- [[20260701-grant-sanderson-ai-math-future]] — Grant Sanderson与Dwarkesh Patel的播客访谈