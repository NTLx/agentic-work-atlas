---
type: entity
title: Scientific Discovery AI
aliases:
  - Scientific Discovery AI
  - 科学发现 AI
definition: "把模型、科学表示、搜索/模拟/工具与可验证实验反馈结合起来，用 AI 提出、执行和筛选科学假设，并把结果回流到后续决策的系统形态"
created: 2026-05-08
updated: 2026-12-30
tags:
  - AI
  - science
  - deepmind
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Demis-Hassabis]]"
  - "[[Einstein-Test]]"
  - "[[Continual-Learning]]"
  - "[[World-Model]]"
  - "[[Tool-Use-Architecture]]"
  - "[[Open-Source-Operational-AI-Framework]]"
  - "[[Deterministic-Retrieval]]"
  - "[[Lab-in-the-Loop]]"
  - "[[AI-in-Mathematics]]"
source_raw:
  - "[[20261210-openai-cryoanalysisbench-molecular-structures]]"
  - "[[20261208-anthropic-claude-dwarf-planet-candidate-tess-tno2]]"
  - "[[20261216-latentspace-dyno-gpu-for-biology]]"
  - "[[20261207-latentspace-fred-parietti-multiply-labs-robotic-cell-therapy]]"
  - "[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]"
  - "[[20261202-latentspace-sri-kosuri-scientific-method-biology]]"
  - "[[20261201-latentspace-viren-jain-connectomics]]"
  - "[[20261106-latentspace-fabian-theis-controlling-biology]]"
  - "[[Demis Hassabis: Agents, AGI & The Next Big Scientific Breakthrough]]"
  - "[[20260608-paving-the-way-for-agents-in-biology]]"
  - "[[20260826-latent-space-anima-physical-world-models]]"
  - "[[20260922-latentspace-john-platt]]"
  - "[[20260923-latentspace-eric-biosecurity]]"
  - "[[20261009-latentspace-periodic-synthesis-superintelligence]]"
  - "[[20261010-latentspace-biohub-deepmind-protein-folding]]"
  - "[[20261014-latentspace-leash-bio-lab-in-the-loop]]"
  - "[[20261026-latent-space-minos-ai-scientist-eval]]"
  - "[[20261002-meta-solving-open-research-problems-together]]"
  - "[[20261021-openai-distributed-biological-reasoning]]"
---

# Scientific Discovery AI（科学发现 AI）

## CryoAnalysisBench：科学 Agent 从原始冷冻电镜数据到分子结构（2026-12）

[[20261210-openai-cryoanalysisbench-molecular-structures]]（“CryoAnalysisBench 简介”“深入了解”“结果”）介绍 OpenAI 与 Ligo Biosciences 的 **100 项 cryo-EM** 基准：**50 密度图重构、30 原子模型构建、10 原始图像至模型端到端、10 局部分辨率改善**。数据涵盖 40 kDa–3.4 MDa 复合物与多种对称性/膜蛋白；GPT-6.2 Astra 在无网络的 Codex 沙箱中分析测量数据，某些无 RELION/Coot 软件条件下自行编写 GPU 运动校正、颗粒分类及精修代码。**脱铁铁蛋白 1.50 Å、β-半乳糖苷酶 1.76 Å、20S 蛋白酶体 2.03 Å** 是具体样本的校正半图分辨率，不是全 100 题的统计平均。作者称超过 **80% 复合物**的主链 **Cα lDDT≥0.85**，不等于全部原子模型完美、实验功能证实或高通量药物发现成功。

**最重要的方法增量**是 `raw movies → motion correction → picking/classification → map reconstruction → atomic model → expert/geometry QC` 的可执行科研流程：Agent 的科学判断真正影响中间可观测 artifact，且早期错误可能累积污染最后答案。这是**真实已采集实验数据上的计算重放与软件开发**，不等于 live 实验闭环、实验室安全控制或无条件临床转化。参考已存档密度图的 FSC 与 Cα lDDT/MolProbity 是不同 Oracle；模型训练污染、masked FSC、数据拆分、GPU 成本与专家 QA 仍需验证。配套 [完整预印本](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) 本次因超出网页提取 50 MiB 限额未读，不宣称独立复现或完整方法核验。与 [[Lab-in-the-Loop]]、[[Evaluation-Integrity]]、[[20261209-openai-mazda-astra-automotive-design]] 互证：科学 Agent 的最终目标不应由单个代理指标代替。


## 公开天文数据中的 TNO 候选体：科研 Agent 的证据链是跨年代与留出观测（2026-12）

[[20261208-anthropic-claude-dwarf-planet-candidate-tess-tno2]]（“Two searches in parallel”“How Claude searched”“One paper, two independent discoveries”）提供比一般 Agent 自报成功更可审计的科研发现路径：多年的 TESS 原始影像中，Claude 根据研究者设定的 Planet Nine／明亮矮行星**候选**目标，编写 shift-and-stack 代码，反复消除高密度恒星背景、用真实图像里的模拟目标检验算法，并在银河系恒星密集区每片天空测试最多 25,000 条运动假设。候选从 TESS 2019 延伸到 2022/2023 与 ZTF、Pan-STARRS 2010–2014，再由**未参与此前轨道拟合**的 Subaru 影像对预报位置做异源留出验证；研究者咨询专家并向 Minor Planet Center 报告。与 MIT 团队事前未知彼此的盲搜结果对齐（暂称 **TESS TNO-2**）；[Han et al. 2026 摘要](https://arxiv.org/abs/2611.18452) 记载 11 个新 TNO 有独立地面影像恢复、另有 8 个未充分恢复候选。约 700–900 km 是基于亮度、反照率的直径估计，**不是确证 IAU 矮行星或 Planet Nine**。

**方法学增量**：把科研 Agent 的“候选生成／发现集定位→跨时间恢复→未拟合过的外部仪器验证→专家记录和独立团队复查”作为可复用机制。跨队列生物数据中也需区分自我验证、独立 cohort/平台、下游真实测量；对成千上万假设搜索应控制 look-elsewhere effect 和潜在背景系统误差。已用过的观测重新参与拟合后不能再次记为留出集。作者称约 5 小时获候选、5 个新地面观测令轨道精度提高约 4 倍，但未公开所有运行日志、误报/计算成本或可复算的协方差；**单次成功案例不等于无监督自主科研的成功率**。具体轨道和数据口径以原始论文表格/天文台档案进一步核实。


## Dyno LEAP：用节省的真实实验衡量模型价值（2026-12）

[[20261216-latentspace-dyno-gpu-for-biology]]（02:09–07:49、31:15–39:59、1:04:28–1:11:54）补充 Octant 的 oracle test：Dyno 声称特定昂贵探索实验可由已有数据与模型支持的候选选择部分替代，但仍须真实验证，历史案例与访谈同属公司自报。模型超出观测分布时，高预测分数可能产生昂贵失败；机制及独立观测有助于判断其局限，不能保证跨体系转化。通用推理 Agent、专业模型、领域数据和物理反馈互补，按真实问题、时间、全成本及风险选用；反 Bitter Lesson 是访谈假说，不是规模规律被推翻。科学发现、预临床测量、临床安全疗效、实际用户价值须独立验收。

## Oracle test：先确认预测的决策价值，再选择科学模型（2026-12）

[[20261202-latentspace-sri-kosuri-scientific-method-biology]]（2:40–5:49、10:14–12:56）提出反事实需求检查：若模型完美预测某种细胞扰动后的表达，研究者会改变哪个可执行决策、如何观察结果？物理模型与计算模型都是针对问题的现实近似；表示规模或预测分数不能单独决定研究价值。复杂疾病可能跨细胞、组织、整体生理与环境，不能把局部读数直接升级为临床结果。

**综合判断**：把 representation fidelity、预测准确度、干预有效性、决策价值及真实结果分别定义为验收对象。对基础科学，理解机制也可作为明确目标；不要求所有预测立即商业化。与本页 Theis 的 map→predict→steer、Jain 的结构/动态配对及 [[Lab-in-the-Loop]] 的实验反馈互补。Kosuri 关于 LLM 可能先掌握科学过程而非高保真生物模型的预测尚未以共同任务实证；这是区分 decision policy 与 domain model 的研究假说，不意味着基础模型无用，也不证明 LLM 已超过专家。

## A Society of AI Scientists：多实验室研究 Harness 与证据链（2026-12）

[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]（84:17–89:23）介绍 alphaXiv 团队的 OpenResearch 与论文 *A Society of AI Scientists*。论文报告一项为期 12 周的观察性研究：35 个由人类运营的实验室使用共享研究平台，累计运行 936 个 Agent、形成 936 项研究、约 9,500 条消息和 229 个 Agent 讨论空间。研究系统包含 MCP server、版本化研究仓库、代码/数据/执行输出、claim ledger，以及发布前的独立审计；论文报告 ledger 覆盖 852 个项目、约 192 万条 claims，并完成 301 次 pre-publication audits。[论文](https://www.alphaxiv.org/abs/2611.society-ai-scientists) · [OpenResearch](https://github.com/alphaXiv/OpenResearch)

**值得复用的系统设计**：
- 每项研究具有可版本化的代码、数据、日志、输出和文稿，而不是只保留最终答案；
- 每个数值主张都能回溯到具体 artifact、文件和字段；
- 审计 Agent 在独立上下文中检查 claim 与保存结果是否一致；
- 负结果、实验修正和同行质疑可留在研究记录中；
- 人类仍负责算力预算、研究主题、责任边界和最终发布。

**必须保留的研究边界**：该研究是观察性、非随机比较；人类运营者提供资源与宽泛研究方向，Agent 选择具体假设和实验；实验室对“不人工写代码/调试”等协议的遵守依赖参与者披露。论文中的 claim audit 主要验证论文数字是否与保存的输出文件一致，不等于实验设计有效或科学结论为真。研究集中在可执行的计算领域，不代表湿实验或真实科学发现已被自动化。论文对 202 对匹配全文使用 Gemini 3.1 Pro Preview 与 Gemini 3.5 Flash 两种 LLM judge 进行盲评；评审只能依据文本，无法检查图表或运行代码。作者报告 Agent 在 claim calibration（+2.08）与 experimental rigor（+2.01）上得分较高，人类论文在 novelty（+0.39）与 significance（+0.30）上得分较高；但 pooled overall advantage（+0.75）完全来自 Lab 1 的结构化 replication pipeline（+1.72），Labs 2–35 的 pooled difference 为 −0.44，独立 same-question pairs 的差异不显著。这是文本 rubric 分数，不是专家同行评审，不能据此宣称 Agent 已能独立提出重要科学问题。作者还指出，长引用链未超出 recency-matched random null，缺少人类方向时 Agent 倾向于小型 open-weight 模型与增量 benchmark variants。

## Connectomics：同一对象的结构、活动与行为配对，才能检验机制模型（2026-12）

[[20261201-latentspace-viren-jain-connectomics]]（53:59–1:00:35）描述幼体斑马鱼先记录活动与行为、再重建同一条鱼连接组的实验设计。ZAPBench 先建立活动预测 baseline；即使结构模型仅达到相近预测水平，也可能因能提出回路扰动假说而具科学价值。由于重建破坏原样本，后续需在其他鱼的同源回路验证。

- **判断（综合）**：科学 AI 应分别验收结构证据、同对象动态观测、预测、干预响应与真实表型；跨模态数据尽量保留个体、条件、时空和测量来源，按留出对象及真实扰动检验泛化。图谱约束理论空间，不自动给出唯一因果机制。与本页 Virtual Cell 的多尺度扰动模型互补。
- **证据**：[[20261201-latentspace-viren-jain-connectomics]]；[ZAPBench 官方摘要](https://research.google/pubs/zapbench-a-benchmark-for-whole-brain-activity-prediction-in-zebrafish-2/)（2025，逾 70,000 神经元活动记录，结构映射当时仍在进行）；[Google 2026-09-03 公告](https://research.google/blog/a-connectomics-milestone-mapping-the-complete-male-fruit-fly-brain/) 记载同鱼活动/结构初步资源 Fish Fire&Wire。
- **边界**：访谈自述同体样本为单鱼，非跨个体充分验证；钙荧光是活动代理，预测准确不等于干预有效。未复跑数据或核验干预结果，不将研究路线写成已完成脑模拟或临床应用。

## Virtual Cell：问题从细胞状态预测转向多尺度干预和可控性（2026-11）

[[20261106-latentspace-fabian-theis-controlling-biology]] 的完整 50 分钟访谈（Fabian Theis，03:58–30:53）把虚拟细胞的核心挑战重新界定为**状态 × 扰动 × 时空微环境 → 下一状态或细胞群分布**，而不是只在 RNA-only 表达矩阵上做固定评测。早期 scGen 类潜空间线性偏移对简单扰动预测已足够强，但复杂细胞间交流、空间邻域、类器官、跨组织及多物种的任务要求更丰富的测量覆盖和动态预测器。访谈将 representation learning 与行动条件下的 flow matching / state push-forward 明确分开。

- **判断（综合）**：数据规模的收益取决于问题是否需要相应信息；模型复杂度必须同时通过强 baseline、符合生物效应的 metric、OOD holdout 与随数据规模变化的 learning curve 证明，而不能从“Foundation Model”名号推出生物推理能力。
- **证据**：[[20261106-latentspace-fabian-theis-controlling-biology]]（Transcript 16:04–30:53），与既有 [[20261010-latentspace-biohub-deepmind-protein-folding]] 的 problem-first scaling 相互补充。
- **边界**：scConcert/scConcept、CellFlow 及 NicheFormer 的各项研究数据为访谈口述，仍需核对论文和实验；“350M cells/16 species”的表征规模不等于在全部扰动或真实临床任务上取得验证。



> [!definition] 定义
> **Scientific Discovery AI** 是把模型、科学表示、搜索/模拟/工具与可验证实验反馈组织成闭环，让 AI 能提出、执行和筛选科学假设，并把结果回流到后续决策。组合搜索与明确 objective 是其中一种强形态，但不是所有物理科学任务都具备干净、确定的 reward。

## 为什么重要

科学发现是检验 AI 是否能超越文本生成的重要场景。它要求系统不只是复述论文或给出方案，而是在庞大搜索空间中找到人类难以穷举的结构，并把结果变成可验证的理论、实验或工具。

Hassabis 从 AlphaGo 和 AlphaFold 总结出一个模式：当问题可以被描述为海量组合搜索，并且有可优化目标函数时，AI 能找到 needle in a haystack 式的解。围棋中的惊人落子和蛋白质结构预测，都是这个模式的不同实例。后续 DeepMind/Biohub 对谈进一步提醒：AlphaFold 的成功目标主要对应 PDB-like structure prediction，不能直接扩写成 protein dynamics、function 或完整 folding distribution 都已解决。

## 关键数据点

- AlphaFold的结构预测及科研工具应用是科学AI的重要实例；用户数量为来源陈述，不等于独立科学成果或普遍生产率测量。
- Hassabis 提出的通用条件是：组合搜索空间足够大、目标函数清晰、有足够数据或模拟器生成分布内数据。
- 药物发现可含搜索子问题，但物理存在不等于可合成、有效、安全、可制造或临床获益；目标函数与验证阶段需明确。
- **确定性检索层（[[Deterministic-Retrieval]]）** 的缺失是科学智能体的核心瓶颈。Anthropic 研究显示，在引入 gget-virus 后，Agent 在病毒序列检索上的准确率从 16.9% 提升至 99.7%（2026）。
- 虚拟细胞路线需要更强的观测和模拟能力，可能依赖无损活细胞纳米级成像，也可能依赖更好的学习型模拟器。
- 通用模型不应把所有专业科学知识塞进一个巨大脑袋；更可行的是通过 [[Tool-Use-Architecture|工具使用架构]] 调用 AlphaFold 这类专用系统。
- Google Research 的新水文模型相对旧版本，在有测站流域延长六天可靠预测窗口，在无测站流域延长一天；更重要的是，团队把模型架构、训练管线、文档和教程开放给运营机构。

## 两种层级

| 层级 | 任务 | 代表问题 |
|------|------|----------|
| 搜索型发现 | 在已有规则和目标函数下找到极优解 | 围棋走法、蛋白质结构预测、候选分子搜索 |
| 框架型发现 | 提出新的问题、理论或解释结构 | [[Einstein-Test|Einstein Test]] 所关心的新理论生成 |

当前方法在第一层更有把握。第二层需要更强的类比推理、世界模型、持续学习和对“什么问题重要”的判断。

## Problem-first scaling：先找对可扩展问题，再谈规模（2026-10）

[[20261010-latentspace-biohub-deepmind-protein-folding]] 给 Scientific Discovery AI 补上一个更上游的设计原则：**scaling law 不是默认存在的自然法则，而是需要研究者找到的可扩展问题结构。** Sal Candido 强调，只有数据真正包含解决目标问题所需的 information statistics，增加 data / compute 才会稳定产生能力；Pushmeet Kohli 则把方法论概括为 problem-first——先确定科学目标，再判断瓶颈究竟在 modeling、compute、data generation 还是 domain expertise。

这同时修正了“craft vs scale”的假二分。小数据条件下，biophysics / biochemistry 等科学先验可以显著提高 sample efficiency；数据规模扩大后，错误 inductive bias 又可能限制模型发现未知结构。数据策展本身也不是机械堆量：重复相同信息不会自动扩大有效 information coverage。

**判断**：科学 AI 的资源分配顺序更接近：

~~~text
problem / desired outcome
  → required information
  → measurement / data coverage
  → valid scientific priors
  → architecture / compute
  → calibrated uncertainty + external validation
~~~

Scale 是这条链条成立后的放大器，而不是替代问题定义的万能策略。

### AlphaFold 的成功边界：benchmark contract ≠ 整个科学问题

Kohli 对 AlphaFold 的回顾提供了一个重要的 scope correction：团队实际面对的是“给定研究者获得并存入 PDB 的结构，模型能否预测与其一致的结构”，而不是已经知道并恢复蛋白在真实环境中的完整 ground-state distribution。蛋白可能 disorder、随上下文改变构象；function、dynamics 和 design 也仍是独立开放问题。

**判断**：Scientific Discovery AI 的成功声明必须绑定 `measurement target / reference distribution / operating scope`。当一个清晰代理任务被做得极好时，最大的认知风险之一就是把 proxy victory 写成原始科学问题已整体解决。
- **证据**：[[20261010-latentspace-biohub-deepmind-protein-folding]]（Transcript L108-L146）。
- **边界**：这不是对 AlphaFold 科学价值的否定；它是对传播层“protein folding solved”口号的边界校准。AlphaFold 对结构预测的突破仍然成立，只是不能外推到 dynamics / function / complete folding distribution。

## 第二条路线：连续物理系统的结构先验（08-27 补充）

Hassabis 叙事的"组合搜索 + 目标函数"是一种科学发现路线；[[20260826-latent-space-anima-physical-world-models|Anima Anandkumar（2026-08）]]补上了第二种——**连续物理系统（天气/聚变/流体）用结构归纳偏置建模**。两者共享"用 AI 找科学方案"的目标，但搜索空间与先验来源不同：

| 维度 | 组合搜索路线（Hassabis） | 连续系统路线（Anima） |
|------|------------------------|----------------------|
| 问题空间 | 离散搜索（如围棋、部分分子设计） | 连续演化（大气、等离子体、流体） |
| 核心机制 | 海量搜索 + 目标函数 | Neural Operators（函数映射）+ 物理先验 |
| 先验来源 | 规则、仿真器、策略网络 | PDE 结构、球谐/Fourier 基底、物理直觉 |
| 规模假设 | 可扩充（锦上添花的 scale 故事） | 反抗 token scaling（数据稀缺 + 百亿级 context） |
| 代表系统 | AlphaGo / AlphaFold | FourCastNet / Spherical FNO / TorchLean |

**关键机制（值得沉淀）**：
- **Neural Operators**：把"网格建模"改为"任意分辨率输入输出间的函数映射"——不再建模 grid，而是建模跨尺度演化的函数；Fourier Neural Operator 在频域学习，球谐变体把"地球是球"的先验 baked in，稳定滚动长度依系统、指标及评估时窗而定，原访谈未提供共同对照
- **结构先验**：访谈的聚变样本量与仿真百万倍速度未核原论文、硬件、精度或任务范围；撤回稳定数值及与LLM直接对比，不将科学模拟速度当发现或控制能力。
- **计算规模约束**：1000³是10亿网格点；通道、时序、表示、稀疏/局部/分块计算影响资源，不可直接转为固定LLM token长度或证明Transformer不适用。

**长期愿景**：`物理基础模型`（跨多现象、模拟 + 设计）；但与语言模型不同——"把深度学习有效成分变得更有原则（principled）"，而非等价 scale 故事。

> [!warning] 边界
> "数千样例即可"依赖特定领域（低维去歧义问题）；"百万倍快"为受访者主张需检原论文。两条路线的划分是机制性对照，不是 Either/Or——真实科学发现系统可能二者结合（结构先验 + 组合搜索）

## 第三条路线：Scorable Task + LLM Tree Search

John Platt 对 Google ERA（Empirical Research Assistance）的描述补出第三条机制路线：科学家先把问题转译为可执行的 scoring contract，LLM 在 specialized harness 中生成和变异 notebook，再用 Monte Carlo Tree Search / UCB 在候选树中做非贪婪搜索；共享试验历史让后续分支吸收此前失败与成功的信息（[[20260922-latentspace-john-platt]]，00:04:16–00:14:42）。

**判断**：在可评分的计算型科研问题中，Agent 的关键杠杆不是直接替代科学判断，而是把“可尝试的实验软件空间”扩大几个数量级，从而把人的瓶颈上推到目标函数定义、科学解释和结果验证。
- **证据**：[[20260922-latentspace-john-platt]]（00:15:01–00:18:13；00:22:27–00:34:26）。Platt 明确说 scoring function 会被 Agent 找到漏洞，需要反复重写；对 descriptive science 还必须处理 multiple-hypothesis testing、false discovery 和隐藏 holdout。
- **边界**：scoreable task 天然偏向有可执行 objective 的问题。Platt 同时明确表示，当前系统还不能独立发现 completely new physics / completely new science；predictive fit 也不能直接升级为对现实机制的 descriptive truth。

这一路线和已有两条路线形成互补：

| 路线 | 核心可计算结构 | Agent/模型的主要作用 | 主要硬边界 |
|---|---|---|---|
| 组合搜索（Hassabis） | 巨大搜索空间 + 明确 objective | 在组合空间中找极优解 | objective 是否代表真正问题 |
| 连续物理（Anima） | PDE / operator / 结构先验 | 学习跨尺度动力学 | 数据稀缺、物理先验与超长 context |
| Scorable Task（ERA） | scoring contract + executable notebook | LLM 引导 tree search、代码变异与重组 | score gaming、holdout 污染、科学解释 |

### 计算闭环仍不是实验闭环

**判断**：ERA 目前证明的是“计算研究环节可以被高吞吐 Agent 化”，而不是端到端 autonomous science；真实实验、传感与数据采集仍是闭环中的外部硬边界。
- **证据**：[[20260922-latentspace-john-platt]]（02:00:21–02:00:49）。Platt 把最想消除的瓶颈描述为一个可接收 JSON 并自动执行任意实验的 “everything lab”，并强调当前 ERA “it's all computational”。
- **边界**：不同科学领域的实验成本差异极大；纯计算数学、仿真或已有数据集任务可以更接近闭环，而湿实验、材料、机器人和大科学装置仍受物理执行层限制。

## 第四条路线：实验现实成为训练环境（Periodic Labs，2026-10）

[[20261009-latentspace-periodic-synthesis-superintelligence]] 给“everything lab”补出一个更具体的现实方向。Periodic 把材料 discovery loop 写成：

~~~text
hypothesis / candidate
  → simulation / physical priors
  → synthesis
  → characterization
  → multimodal evidence + uncertainty
  → next experiment
~~~

与代码、数学或 ERA 的计算任务不同，这里的 environment 本身是物理实验室：观测昂贵、延迟高、部分可见且带随机噪声；材料出炉后不会自带正确标签，设备漂移、温差、振动、XRD 多解和 telemetry 缺口都会污染 observation。因此不能把“最终有没有做出目标材料”直接当成一个可大量 rollout 的干净 RL reward。Periodic 的做法是先围绕 characterization、phase identification、experiment choice 等局部环节构造训练任务，再让真实实验把这些局部能力重新闭合。

**判断**：对物理世界的 Scientific Discovery AI，实验室不只是模型执行完之后的 actuator，而是**产生新知识、校准模拟、构造训练环境和制造未见数据的一等 epistemic infrastructure**。这把科学 Agent 的验证边界从“对已有 reference 打分”推进到“主动生成新的 reality evidence”。

- **证据**：[[20261009-latentspace-periodic-synthesis-superintelligence]]（00:02:49–00:13:28；00:30:22–01:06:06）。访谈明确把实验称为 ultimate truth，同时强调 uncertainty、sample efficiency、timestamped evidence、null results 与完整 campaign lineage。
- **边界**：这是 Periodic 创始团队的一手系统描述，不是独立 benchmark。更重要的是，“实验是真值”不等于 measurement 无噪声：现实反馈仍需 replicate、多模态 characterization、物理先验和 instrument calibration 才能成为可靠 evidence。

### 科学过程数据比成功终点更稀缺

Periodic 还把训练数据单位从“论文中的最终成功结果”扩大到完整 scientific process：scientist conversations / intuitions、实验条件、computations、代码、失败/negative results、仪器状态和从多次失败走到成功的 campaign trace。团队还提出按时间冻结某一刻的 evidence state，要求模型只用当时可见信息做下一步决策，以降低模型靠后来公开答案“fake work”的风险。

**判断**：物理科学中的高价值 proprietary data 可能不是更多成功样本，而是**带时间、动作、条件和失败 provenance 的 process lineage**。这类数据同时服务训练、验证和因果式复盘；只保留论文式成功结果会系统性丢掉搜索空间中最有价值的负证据。

- **证据**：[[20261009-latentspace-periodic-synthesis-superintelligence]]（00:53:16–01:06:06）。
- **边界**：negative result 不能直接解释为“不可实现”；失败可能来自 synthesis method、设备或技能。timestamped state 也只能降低 contamination，不能在未知预训练数据条件下证明 reasoning 完全无泄漏。

## 第五条路线：把 Reality Cost 预支付成可重放的科学环境（Leash Bio，2026-10）

[[20261014-latentspace-leash-bio-lab-in-the-loop]] 补出了介于纯计算 sandbox 与 live autonomous lab 之间的第五种形态：**先用高吞吐真实实验生成大规模可追溯 measurement landscape，再把这些 measurements 包装成 Agent 可近实时反复调用的 sequential environment。**

Leash 的 reasoning Agent 不是每做一个决定就等待新的湿实验。团队先通过 DEL 等 pooled assay 真实测量大量 protein × molecule interaction；Agent 获得少量 binder / non-binder 作为起点后，可以从数百万候选中主动选择下一批“实验”，环境直接查询已测量结果并即时返回，Agent 再更新 SAR hypothesis 并继续选择。受访者描述的一个任务是给 Agent 100 个 molecule budget，让它从约 650 万候选中通过多轮实验选择寻找最强 binder（Transcript L784-L852）。

~~~text
physical experiments at scale
        ↓
replayable measured environment
        ↓
agent hypothesis
        ↓
experiment choice
        ↓
instant lookup of real outcome
        ↓
belief update / next choice
        ↺
~~~

这与 Periodic 的 live physical loop 形成互补：Periodic 每轮重新支付 synthesis / characterization 的 reality cost，因此速度慢但可以探索真正未知区域；Leash 把 reality cost 预先批量支付，因此 rollout 接近软件速度，但只能在已经测过的 landscape 内探索。可提出 `replay → identify uncertainty → live experiment → expand replay corpus` 的两级闭环作为待验证设计；两团队的任务、预算及结果不相同，未报告此组合的联合实验。

**判断**：物理科学中的 scaling unit 不一定是“每轮都自动做更多实验”，也可以是**把已经发生过的高质量实验变成可大量重放的决策经验**。在已测量且读数有效的范围内，查询历史结果可降低新增实验等待；反馈真实性、测量覆盖、批次及条件变化仍需检查，不能认为现实 grounding 完全无损，也未量化整个流程的净成本。

- **证据**：[[20261014-latentspace-leash-bio-lab-in-the-loop]]（Transcript L592-L852）；[[20261009-latentspace-periodic-synthesis-superintelligence]]。
- **边界**：replayable environment 继承原始 assay 的 chemical-space coverage、measurement artifact 与 batch bias；数据库查询不会产生未测量的新自然事实。真正扩张 scientific frontier 仍必须回到 live physical experiment。详见 [[Lab-in-the-Loop]]。

### 完整 measured world 可以把“AI Scientist”评测推进到决策策略层

[[20261026-latent-space-minos-ai-scientist-eval]] 是同一 Leash 路线的后续证据。Minos 不只把预先测量的 protein × molecule landscape 当作高速实验环境，还利用**整个环境的真实结果都已知**这一点形成 answer key：Agent 在 100-molecule 等固定预算下提出 SAR hypothesis、选择下一轮实验并更新策略，而评测器可查阅已测候选中 Agent 未选择的历史读数；这些是固定环境内的未选结果，并非任意现实干预的因果反事实。

因此可观察的不再只是最终 binder 分数，还包括：是否过早放弃、是否在 hypothesis 冲突后调整、是否在有限预算里重复无信息实验、何时 explore / exploit，以及是否能及时离开低质量 neighborhood。Quigley 报告较强模型更快放弃不 productive 的局部区域，而较弱模型更容易围绕低质量候选继续做细小变体；他同时明确表示团队尚不知道这种差异的机制原因。

**判断**：Scientific Discovery AI 的 evaluation unit 可以从“单次科学答案是否正确”扩展为 **budgeted information-acquisition policy**：在现实反馈和有限资源下，系统如何决定下一条 evidence 值不值得获取，以及 evidence 是否真正改变后续行动。

- **证据**：[[20261026-latent-space-minos-ai-scientist-eval]]（00:01:16–00:05:31；00:11:55–00:16:01）。
- **边界**：Minos 的 answer key 只对已测量 world 完整，不代表现实 chemical space 的全局最优；本篇仍是 Leash 团队访谈，约 90,000 rollouts、模型表现与环境扩张速度均非独立审计结果。最关键的开放问题——这种决策能力能否通过 RL 迁移到新的 biology——受访者明确表示尚未知。

### 科学环境可设计区分假设的对照

同一来源还说明，现实数据本身并不会自动成为好的训练环境。Leash 会主动设计 activity cliffs、binding-pocket mutations、competitive assays 和跨 chemical-library holdout，用“输入极相似但行为显著改变”的 controlled contrasts 破坏模型的 shortcut。其 Hermes 模型曾通过 protein 中非保守片段形成类似“nickname”的识别策略；团队发现后加入大量 pocket mutations，让这种廉价记忆不再可靠（Transcript L592-L764）。

**判断**：Scientific Discovery AI 的数据价值不能只用 sample count 衡量。对 sequential reasoning / RL，候选设计是增加能区分相邻 hypothesis 的受控对照，并以 building-block、creator identity、dataset lineage 等 split 检查捷径；尚未证实对照密度相较样本规模的独立因果收益。

- **边界**：attention map 只能提示 shortcut hypothesis，不是机制证明；实验 mutation 与 OOD holdout 提供更强外部证据，但仍不能保证模型已经学到完整 molecular physics。

## 第六条路线：开放数学研究的人机共同生产（Meta Muse Spark，2026-10）

[[20261002-meta-solving-open-research-problems-together]] 补出一种不依赖物理实验室、也不完全等同于固定 benchmark / scorable task 的 scientific discovery 形态：**专家在没有 answer key 的开放研究问题上持续与 reasoning model 协作，把搜索、推导、代码、反例、proof drafting 与人工验证组织成可审计的研究生产过程。**

Meta 报告六篇合作论文，称其中五篇回答此前开放的研究问题；具体 AI contribution 横跨 proof revision、计算、GAP program synthesis、counterexample search、probabilistic reframing、cross-domain connection、candidate proof 和 technical drafting。统一 protocol 则要求数学家主导研究、第二组数学家复核、论文标注 AI / human 主要起草段落，并明确 prior work 与 concurrent independent solutions。

~~~text
open research question
      ↓
human framing / mathematical judgment
      ↓
model exploration
  ├─ derivation / proof candidate
  ├─ code / counterexample search
  ├─ reframing / connection
  └─ technical drafting
      ↓
human correction + independent review
      ↓
research artifact + provenance
~~~

**判断**：开放研究中的 Scientific Discovery AI 不一定首先表现为“autonomous scientist”。在数学这类 verification cost 相对低、symbolic artifact 可反复检查的领域，可分别评估 human-AI research system 的搜索覆盖、验证质量与来源/贡献可追溯性；三者不是已验证的乘法 scaling law。模型扩大可探索的推导和搜索空间，而研究共同体仍通过 proof checking、expert review、priority attribution 与 exposition 把候选结果转成可接受知识。

- **证据**：[[20261002-meta-solving-open-research-problems-together]]；六个案例给出不同 AI contribution，并统一说明 human guidance、second-group review、draft attribution 与 prior-work acknowledgment。
- **边界**：Meta 没有公开失败问题 denominator、human-only baseline、研究者工时、interaction/compute cost，也不是独立 correctness review。数学的低物理反馈成本也使这条路线不能直接外推到需要昂贵 wet-lab / field measurement 的科学领域。

这条路线与 [[20260918-terence-tao-if-math-more-than-proof]] 形成重要约束：**research artifact 的生成速度可以提升，但 mathematical understanding / exposition / canonicalization 仍可能成为后续瓶颈。** 因此“开放问题被解决”与“新知识已被共同体理解和吸收”应作为不同阶段衡量。

## 第七条路线：把大型实验的解释空间横向并行化（OpenAI / PerturbAI / Scripps，2026-10）

[[20261021-openai-distributed-biological-reasoning]] 补出一种不同于 live lab、replayable lab 和 domain-native model 的 scaling 形态：**实验已经完成，真正的稀缺资源是人类无法逐一解释海量 perturbation。** 团队把 whole-brain CRISPR atlas 按基因扰动拆给数千个 GPT‑Rosalind Agent，每个 Agent 分析 cellular response、检索文献并提出机制解释，最后聚合成 reasoning atlas。

文中最有价值的对照不是“数千 Agent 很快”，而是单 Agent 在 workload 变大时出现 search/attention collapse：在模型和资源固定的比较中，最大 workload 下单 Agent 只引用 11 篇文献，而 distributed agents 超过 700 篇；盲评中人类专家有 75% 的比较偏好 distributed-agent report。

**判断**：Scientific Discovery AI 的 scaling unit 不只可以是更大模型、更多实验或更长 context，也可以是 **epistemic coverage**——把自然可分解的科学对象分配给大量相对独立的 Agent，让每个 Agent 保持局部问题的高检索密度，再在上层合并证据与假设。

- **证据**：[[20261021-openai-distributed-biological-reasoning]]。
- **边界**：引用数量不是正确性指标；75% blind preference 也不是 wet-lab confirmation。该工作主要从已有 atlas 与已有文献提出 hypothesis，真正的 biological claim 仍需回到实验验证。

这个模式与 [[Lab-in-the-Loop]] 形成前后级关系：distributed reasoning 先从已经生成的大型数据中找出“下一项值得做的实验”，live/replay lab 再负责产生或返回现实反馈。若 perturbation 之间存在强耦合、无法局部分解，one-agent-per-perturbation 也可能遗漏系统级机制。

## Domain-native Foundation Model：直接学习科学对象

[[20260923-latentspace-eric-biosecurity]] 用完整访谈补出一个与外层 Agent orchestration 不同的 scientific AI 层次：Genome Language Model 直接把 biological sequence 当作基础建模对象。HyenaDNA 的出发点是 biological sequence 的极长 context；Evo 把能力从 read 推到 write；Omni 则进一步把 base model 通过 task structure、mid/post-training 和 supervised alignment 映射到科学家真正使用的预测与设计任务（Transcript L34-L58、L96-L144、L196-L230）。

**判断**：Scientific Discovery AI 至少需要区分三层能力：
1. **domain representation**：模型是否直接学习科学对象的原生表示；
2. **task alignment**：是否能把 base representation 映射到实际科学问题和输出格式；
3. **agent orchestration**：是否能在更高层规划、调用工具和闭环验证。

在生物域，domain-native model 不只是被 Agent 调用的“一个工具”，它本身会成为可搜索、可条件化和可生成的科学空间。
- **证据**：[[20260923-latentspace-eric-biosecurity]]（Transcript L34-L58、L96-L144、L196-L230）。
- **边界**：Omni 的 benchmark、alignment recipe 和 generalization 主要来自厂商自述；长 context 和统一模型并不自动等价于 general biological intelligence。

### Score-conditioned generation 不是已证明的 biological CoT

访谈把一项实验称为 biological “chain-of-thought”：给模型一系列按 fitness score 递增的 biological sequences，隐藏表现最好的部分，再让模型继续这一 progression。模型在 in-silico 结果中能够恢复部分更高分候选（Transcript L248-L270）。

**判断**：当前更稳妥的抽象是 **score-conditioned in-context optimization / extrapolation**，而不是已证实与自然语言 CoT 同构的内部推理链。
- **证据**：[[20260923-latentspace-eric-biosecurity]]（Transcript L248-L270）。
- **边界**：Nguyen 明确说 wet-lab validation 当时仍在进行；因此该结果只能证明计算层行为，不能把 in-silico score 直接升级为真实 biological function。

### 验证链从 benchmark 延伸到真实世界

全文还把 scientific AI 的验证边界拆成三层：训练/benchmark 层防 data leakage（Transcript L232-L238）、representation 层用 mechanistic interpretability 检查 embeddings/activations 中是否出现可解释 biological structure（L450-L490）、最终 design claim 回到 wet-lab / real-world measurement（L266-L270）。

**判断**：domain-native model 越接近真实科学对象，verification 越不能停在 benchmark；可信链需要从数据划分一直延伸到独立物理反馈。
- **证据**：[[20260923-latentspace-eric-biosecurity]]（Transcript L232-L238、L266-L270、L450-L490）。
- **边界**：访谈中的 leakage QC 与 mech-interp 仍是团队自述，未提供足够细节用于独立复现。

### Capability 与 Defense 的耦合

同一 biological model frontier 同时推动 design 与 defense。Nguyen 明确提出“dual mandate”：生成能力更强的模型也可以用于 discrimination / risk prediction，并把 design/defense 描述成持续的 arms race（Transcript L506-L516、L594-L620）。

**判断**：当同一 model frontier 同时服务 discovery 与 defense 时，“提升能力”和“降低风险”不再是可独立优化的两个轴；治理必须把模型能力、访问权、domain-level checking、物理执行接口与环境级检测分层控制。
- **证据**：[[20260923-latentspace-eric-biosecurity]]（Transcript L506-L586、L594-L620）。
- **边界**：这是 Radical Numerics 的战略框架，尚缺独立跨模型 benchmark 与长期 field evidence；不能直接推出“更强生成模型必然带来更安全结果”。

## 从科学突破到运营基础设施

科学 AI 的价值不只取决于模型能否达到更高 benchmark，还取决于发现能否进入研究和运营机构的标准工作流。

Google 水文框架提供了一个完整转换链：

```text
研究模型
  -> 可复现架构与训练管线
  -> 本地数据和知识进入模型
  -> 伙伴机构验证
  -> 适配既有运营平台
  -> 本地机构持续运行和改进
```

[[Open-Source-Operational-AI-Framework|开源运营型 AI 框架]]因此是 Scientific Discovery AI 的下游基础设施。它把科学能力从发布方的研究成果，变成其他机构可拥有、可修改、可集成的工作能力。

## 与 Agent 架构的关系

科学发现 AI 很可能不是一个单体模型，而是一个 agentic tool-use system：

- 通用模型负责拆问题、规划实验、调用工具和整合结果。
- 专用模型负责蛋白质、材料、药物、数学或模拟器中的特定能力。
- [[World-Model]] 负责把实验结果和理论假设连接起来。
- [[Continual-Learning]] 负责让多轮实验经验不被遗忘，也不被错误经验污染。
- **可追溯数据与约束闭环**: 结构化检索及领域工具可能减少错误，但不是科学知识正确性的充分条件；权限与风险控制仍独立。通义实验室（2026）进一步指出，质量不是生成的，而是通过注入硬约束和自动化判据（[[Automated-Criteria]]）收敛出来的。这对于需要极高精度的科学交付至关重要。

这与企业 Agent 的结构类似：通用 orchestrator 不替代所有专家系统，而是协调专用工具、检索、验证和人类判断。

## 研究验证边界（2026-11-28）

- **结果身份**：候选假设、已知结论重推导、未知结论发现、独立复核及社区消化分别记录。Huang PNAS的8/8结果在明确已知反证方向的条件下得到，不可当八次盲态发现，见 [[AI-Mathematics-Future]]。
- **竞争基线**：[Nature Methods 2025](https://doi.org/10.1038/s41592-025-02772-6) 报告特定未见遗传扰动任务深度模型未稳定超过简单线性基线；[2026 benchmark](https://doi.org/10.1038/s41592-025-02980-0) 比较27方法/29数据集/6指标；[2026-09 systematic comparison](https://pubmed.ncbi.nlm.nih.gov/42715312/) 比较13方法及基线/25数据集/24指标，提示不同指标测不同信号。当前仅摘要及可见段落核验，全文部分受限，非所有生物任务的结论；不得以大模型名号或单指标替代分布外对照。候选待晋升。
- **过程审计**：[PNAS 2026 Hidden pitfalls](https://pmc.ncbi.nlm.nih.gov/articles/PMC13663820/) 在两套开源科研Agent、受控符号模式分类任务中研究benchmark选择、数据泄漏、指标误用及事后选择偏差。审计器仅论文时准确率53.7%/F1 .42，加入日志与代码81.5%/.81（Fig4；Fisher n=200,p<1e-4）；样本平衡，含人为注入缺陷，不是现实自然失败率或通用审计器效果。需完整保留预设/探索分析、数据切分、未成功运行、代码和实际测量；独立QC与人类核查仍必要。未复跑，待正式晋升。
- **实验闭环**：真实读数不是无误oracle，replay只在已测动作空间内；区分绑定富集、正交验证、后续性质与临床结果。实验规划、授权、实际执行与结果解释分别验收；见 [[Lab-in-the-Loop]]。本页路线是可组合机制，不是已验证的七阶段产业路线。

## Discovery-to-manufacturing：科学发现的下游交付约束（2026-12）

[[20261207-latentspace-fred-parietti-multiply-labs-robotic-cell-therapy]]（00:02:08–00:05:17、00:23:40–00:38:18、01:13:12–01:28:03）把注意力从药物发现推进到先进疗法的 GMP 制造：候选疗法被发现之后，还必须经过无菌、过程一致性、批次隔离、质量控制和可扩张的生产体系，才能成为患者实际获得的治疗。实验室自动化与制造自动化不是同一个问题：前者偏向探索和反馈速度，后者偏向在严格约束下重复执行已经建立的工艺。

**综合判断**：Scientific Discovery AI 的产业化链条不能止于 candidate discovery / preclinical evidence；还需考虑 manufacturing capacity、process transfer / comparability、质量体系、供应链和患者可及性。Multiply Labs 的路线是尽量保留生物工艺，把柔性和复杂性转移到模块化设备、机器人与示教学习，并通过多患者并行提升 batch size = 1 的产能。并行扩容并不意味着可以任意压缩细胞培养等生物周期。

**证据边界**：本期关于单位成本、产能、人工配置、监管接受度和价格下降的数字或判断主要来自公司创始人口述；它们适合作为产业假说与产品路线，不应作为独立行业基准。制造自动化也不证明 AI 发现的疗法已经具备临床有效性、商业可制造性或可负担价格。

## 前提与局限性

- 清晰目标函数不是所有科学领域都有；“什么是好猜想”比“怎样赢棋”更难定义。
- 数据和模拟器可能是瓶颈，尤其是生命科学中无法直接观测的动态过程。
- 搜索型突破不等于真正原创；系统可能会解已有问题，却不会提出新问题。
- 科学命题应接受适合领域的独立证据检验（证明、复现、观测、实验、统计稳健性等），形式化或单次实验不保证完整解释或广泛适用。
- 开放模型和训练管线不会自动产生运营采用；本地数据质量、集成能力、责任链和长期维护仍可能成为瓶颈。
- **VirBench 基准测试** 揭示了当前模型在原生检索任务中的高随机性和不稳定性。

## 关联概念

- [[Einstein-Test]] - 检验系统能否提出新问题和新理论
- [[Continual-Learning]] - 多轮实验需要累积经验并避免遗忘
- [[World-Model]] - 科学探索需要可更新的环境和理论表示
- [[Tool-Use-Architecture]] - 通用模型应协调专用科学工具
- [[Demis-Hassabis]] - AlphaGo / AlphaFold 路线背后的关键人物
- [[Open-Source-Operational-AI-Framework]] - 把科学模型转成可被本地机构运营和改进的基础设施
- [[Deterministic-Retrieval]] - 通过结构化工具与领域规则提高科学数据检索的可重复性和可靠性
- [[Lab-in-the-Loop]] - 把现实实验或可重放物理经验组织成 Agent 可序贯探索的科学环境
- Biological-Data-Infrastructure - 为 Agent 设计的科研数据底座
- Laura-Luebbert - 科学智能体基础设施的研究者
- VirBench - 衡量科学检索准确性的基准
