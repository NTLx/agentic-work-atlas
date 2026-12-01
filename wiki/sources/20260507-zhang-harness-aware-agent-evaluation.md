---
type: source-summary
title: "Stop Comparing LLM Agents Without Disclosing the Harness"
canonical_url: "https://arxiv.org/html/2605.23950v1"
raw_state: full
source_raw:
  - "[[20260507-zhang-harness-aware-agent-evaluation]]"
created: 2026-12-01
updated: 2026-12-01
tags:
  - source-summary
  - AI-Agent
  - verification
  - architecture
evidence_level: medium
claim_type: mixed
---

# Stop Comparing LLM Agents Without Disclosing the Harness

Yunbei Zhang、Janet Wang、Yingqiang Ge、Weijie Xu、Jihun Hamm、Chandan K. Reddy，2026-05-07，arXiv:2605.23950v1（[论文版本与许可](https://arxiv.org/abs/2605.23950v1)，CC BY 4.0）。这是一篇有受控实验支持的 position paper，非经独立复现的通用定律。正式剪藏保留 HTML 正文、附录、参考文献、215 个数学表达及文本表格；图片未复制。此前 [[20261025-state-of-ai-report-2026]] 已引用同一实验，二者不能计作独立证据。

## 问题与理论：榜单测的是谁

作者提出 Binding Constraint Thesis（§1–3）：对于需要多步工具操作、恢复和上下文管理的长程任务，在相关能力接近的前沿模型之间，Harness 配置可能比模型选择更能决定结果。传统榜单把一个联合产出的分数归到模型名下，混淆了产品整体表现、固定环境下的模型能力与技术进步归因。

用闭环控制理解这一点（§2.2）：模型策略只观察 Harness 从状态构造的上下文，再产生动作；Harness 接收环境观察、更新状态、重新构造上下文并控制停止、纠错及升级。模型可以改变初始错误率；缺乏可信反馈路径时，它无法仅凭规模恢复未被提供的信息或可靠观察到外部终态。作者给出三个控制视角：

| 概念 | 定义及意义 | 不能据此推断 |
|---|---|---|
| Stability | 用任务相关状态距离度量进展，期望下一步距离不增大 | 任意合理探索都必须逐步单调；作者未证明一般任务存在可观测距离函数 |
| Context drift | 当前上下文嵌入分布相对初始任务状态的 KL 散度 | 低散度等于内容正确；合理的新证据也会改变分布，嵌入及分布估计需明确 |
| Control lag | 异常被检测至纠正信号送达模型之间的步数 | 已成功修复；检测遗漏、错误反馈与实际恢复耗时仍需单独测量 |

这三者是分析框架，不是实验中已经测出的因果中介。将模型称为 open-loop 是相对于该系统状态更新的抽象，不能据此否认模型的自我检查、计划或学习能力；闭环表现仍是策略、控制器、环境的联合产物。

## 原始实验：3 × 3 factorial grid

§4.2、Table 2、Appendix B（Tables A3–A7）。模型按 2026-04-23 编码榜单的接近分数选取，固定 SWE-bench Verified 分层抽样 100 题（seed 42）、任务顺序、Docker 环境和评测管线；每个格子两次独立运行，50 step、每步 120 秒，模型各自官方 API 默认配置、max output 4096、API timeout 180 秒。共 1,800 个任务运行机会；不是 1,800 个不同任务。抽样中 39 个题预计少于 15 分钟、52 个 15–60 分钟、8 个 1–4 小时、1 个超过 4 小时（原数据集 difficulty label，并非 Agent 实测时长）。

- H1 Minimal：历史顺序追加、200k token 估计 cap、宽工具面、基本解析、无显式工具恢复与输出验证。Appendix B 仍列一个 malformed-output retry，不能把它描述为完全没有重试。
- H2 Improved：32k cap、旧轨迹摘要、BM25 top-5、按相关性及时间组织，精简任务工具/模式、结构化错误、退避重试及更健壮的解析与 schema 校验。
- H3 Full：H2 上增加逐步自检、每五步 drift check、异常检测、完整输出校验、checkpoint（保留 10 个，最多回滚 3 个）和 allowlist-oriented 治理。

| 模型 | H1 pass@1 (%) | H2 | H3 | Harness 方差（pp²） |
|---|---:|---:|---:|---:|
| GLM-5.1 | 52.5 | 56.5 | 65.5 | 29.56 |
| GPT-5.4 | 55.0 | 58.5 | 63.5 | 12.17 |
| Kimi K2.6 | 52.0 | 59.0 | 60.5 | 13.72 |
| 模型方差（pp²） | 1.72 | 1.17 | 4.22 | |

本轮根据 9 个公开格子独立计算总体方差（不是重新运行 benchmark）：平均行方差 18.48148148 pp²，平均列方差 2.37037037 pp²，比值 7.796875；枚举 3 个模型对 × 3 个 Harness 对，6 个严格顺序反转。两次单独运行的比值作者报告 8.72 与 6.76（A5），方向一致但未给出任务层置信区间；9 个排序比较共享格子，并非独立试验。GLM 从 H1 到 H3 +13 个百分点，其他两者 +8.5 个百分点；比值不是成功率、性能提升或成本的 7.8 倍。

**重要反直觉（Appendix E）**：H2 模型间方差比 H1 小，H3 却更大。改善反馈可以吸收部分模型差异，也可能通过更充分的纠错和验证暴露模型差异。作者定性轨迹分析将 H1→H2 归于减少格式/搜索/历史噪声，H2→H3 归于识别无效测试、失败编辑、回归与虚假进展。机制成组变更，不能据此识别单个压缩、BM25、检查点或权限组件的独立因果贡献。

成本不是单调函数（Appendix B Table A7）：作者选定运行产物的费用总计 H1 71.02、H2 66.50、H3 78.27 美元（按模型费用相加），H2 总成本最低，H3 通过率最高；但不同模型的成本变化方向不同。总计 215.79 美元、261.1M tokens、84.4 小时为作者表中的报告口径，顺序时间不是并行实验 wall time。固定 step budget 不意味着固定 token、费用、延迟或成功任务的单位成本。若对单元格求和与四舍五入后的总计不一致，应保留原表精度，不伪造更精确口径。

## 可复用的实验设计与验收合同

§3.1、§5、Appendix A–C：区分目标，然后决定如何测量。固定 Harness 比较模型，结果仅适用于该配置；完整产品选型允许不同 Harness，但不得把产品差异归给模型；至少 2 × 2 交叉实验用于识别配置与模型交互，若想定位某个组件则继续做单层消融。论文以总体方差描述选定网格，建议另报告交互 partial eta-squared 及排序反转；fixed-effects 统计量只适用于选定网格，小样本需报告偏差修正或 bootstrap 区间，随机抽取 Harness 时考虑 mixed-effects。不要把行列均值方差之比误作已拟合 ANOVA 的独立因果方差分量。

ETCSOVG Harness Card 是披露清单，不是七个微服务的架构要求：

| 层 | 本库建议留存的可复查配置（源于 §5 / A1–A2） |
|---|---|
| Execution | runtime、sandbox、task/step budget |
| Tool | 可见工具、schema、错误合同 |
| Context | 上限、压缩、检索、持久记忆策略 |
| Scheduling | 循环、重试、升级、停止规则 |
| Observability | 轨迹与证据记录 |
| Verification | oracle、验证钩子、异常检测 |
| Governance | 权限模型、外部副作用边界、人工批准点 |

建议轨迹指标：Recovery Rate(k) 观测检测到异常后 k 步内重新推进任务的概率（k=1/3/5/10）；Context Retention 观测已定义的任务相关文件、测试及约束实际进入上下文的比例；Control Lag 观测异常检测到纠正信号送达的步数。作者明确**未在 3×3 实验中估计这三项指标**，也未执行 Appendix C 提议的上下文顺序/工具数字扰动 stress test；Schema Compliance Rate、Action Efficiency 也是建议指标，不得把它们写成已验证机制。相关性只是诊断线索，单层消融与对照实验才可能支持组件归因。

## 质疑与证据边界

- 样本只有 3 个相近模型、3 个成组配置和一个编码任务集；选择更弱模型、更简单任务、不同预算或更宽 Harness 集合可逆转方差排序。命题可证伪，不能循环定义“相近”以排除反例。
- 受控网格的重复实验及重算支持有限内部一致性，未获得逐任务原始记录或独立执行复现；按任务配对的重复采样、任务难度分层、失败分类和置信区间仍需补足。公开 leaderboard、APEX、厂商生产架构例子是观察性或二手材料（§4.1、Appendix D），不同框架分数不可无条件合并。
- 同一 oracle 也可能有错误；即便模型与 Harness 均披露，也不能消除测试污染、reference 缺陷、评估器偏差或接口特异适配。参见 [[Agent-Verification]] 与 [[Verifiable-Agent-Engineering]] 已有独立判据/基线 replay 原则。
- §2.3、§6 对扩大模型、统一 Harness、增加 benchmark 及将产品整体作为对象的反论证表明：标准化不是错误，产品整体优化也不是错误；错误是用错误实验对象支持归因。随着模型能力演化，部分策略可能被模型吸收，保留的系统控制仍需真实测量，而不是永久固化某个 Harness。

## 综合与知识增量

本库原先经年度报告得出“评测必须控制 Harness”，本轮直接接回一手实验（不是第二份证据）。新增可复用的核心判断是：**先明确评价对象（model、deployed agent、controller intervention），再决定固定因素与可变因素；分别审查 outcome、交互、成本、运行轨迹与安全不变量。** Harness 改造不以功能数量为目标，最小配置是候选实验组，而非必然最优。

与 [[Agent-Harness]] 的生产控制面、[[Harness-Engineering]] 的模块消融、[[Agent-Verification]] 的独立 oracle、[[Verifiable-Agent-Engineering]] 的业务契约联系起来，可直接应用于模型升级或 Broker 改造：固定任务、权限、执行环境、完成证据与验收 oracle，比较基线与候选；先确认基线有效，再分别观察任务完成率、阻塞原因、纠正信号是否真正送达、费用/延迟以及越权等 hard invariants。业务系统若需要缩小差异，可研究 H2 类确定性反馈；若需要最大成功率，则验证 H3 类回归/恢复收益是否覆盖其成本。这里是工程推论，不是原论文对本库或 n8n 的实测结论。

不创建独立 Entity：既有 Harness、Verification 和评测主题能够承载全部增量。未验证问题留在此证据边界；若将来做本库模型/Schema 对照，应先锁定真实知识问题、证据集、评分 oracle 与可见性，不把本次单样本成功当成因果对照。
