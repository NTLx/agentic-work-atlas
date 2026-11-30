---
type: source-summary
title: "An Oscar, Two Asteroids, and the Algorithm in Your sklearn: John Platt on AI for Science"
canonical_url: "https://www.latent.space/p/john-platt"
raw_state: index
original_raw_file: "20260922-latentspace-john-platt.md"
original_body_sha256: "8f21491a314e38c132df378260014169513076e7ecc4d13185fa1e7516501f46"
indexed_at: "2026-09-23T11:43:35+08:00"
created: 2026-09-23
updated: 2026-11-30
tags:
  - source-summary
  - ai-for-science
  - scientific-discovery
  - goodhart
evidence_level: medium
claim_type: mixed
source_locator:
  - "00:03:25–00:20:20：ERA、scorable tasks、specialized harness、MCTS/UCB、shared exploration history"
  - "00:22:27–00:40:34：predictive vs descriptive、multiple-hypothesis testing、hidden holdouts、Goodhart、human outer loop"
  - "01:33:39–01:38:17：training vs exploit、20% time、不要 overfit productivity、rigor/domain knowledge"
  - "01:59:28–02:00:49：AI-for-science human role 与 everything lab physical bottleneck"
---

# An Oscar, Two Asteroids, and the Algorithm in Your sklearn: John Platt on AI for Science

> Latent Space Science 访谈，John Platt 为 Google Fellow、Google Research Head of Applied Science。编译时 Raw 保存了约 2 小时 1 分钟公开 transcript；结算为 index 后，Source Summary 与 Registry 保留正文哈希、时间定位和 speaker provenance。

## 编译摘要

### 1. 浓缩

- **核心结论 1：ERA 展示了一条“先把科研问题变成可评分任务，再让 LLM 引导搜索可执行方案”的 AI-for-Science 路线。**
  - 关键证据：Platt 介绍 ERA 时说，许多科研问题可以重写为“写一段使某个 score 最大化的代码”；系统先帮助科学家定义 scorable task，再在 specialized harness 中维护数百到数千个 notebook 候选，用受树搜索启发的UCB策略选择、变异候选，论文明确更接近Flat-UCB而非传统MCTS；受访者还描述了尝试组合不同候选的想法，并行度在访谈时默认为约10条扩展分支，以便控制批内信息不可见与批间学习的取舍；不能把组合试验或并行参数当作论文所有实验的统一设置（00:04:16–00:14:42）。
- **核心结论 2：代码搜索越强，人的稀缺工作越向上游迁移到 score 定义、科学解释与独立验证。**
  - 关键证据：Platt 明确说 score 往往不是第一天就能定义正确，Agent 会找到“cheat or hole”，科学家需要不断重写 scoring function；对 descriptive science，还必须处理 multiple-hypothesis testing、false discovery、隐藏 holdout 与 extrapolation，不能把 predictive fit 直接等同于“世界就是这样”（00:15:01–00:18:13；00:22:27–00:34:26）。
- **核心结论 3：当前 ERA 仍是计算闭环，不是端到端实验科学闭环。**
  - 关键证据：访谈末尾 Platt 把自己最想消除的瓶颈描述为一个可接收 JSON、自动执行任意实验的 “everything lab”；他强调当前 ERA “it's all computational”，现实世界数据仍需要人或实验设施采集（02:00:21–02:00:49）。

### 2. 质疑

- **关于泛化性的质疑**：这是项目负责人对自身系统的长访谈，不是跨学科对照实验。ERA 在哪些科学领域、何种任务分布上稳定优于专家工作流，访谈没有给出系统性测量。
- **关于 scoreability 的质疑**：能被压成 executable score 的任务天然更适合 ERA；“什么是好理论”“哪个问题值得问”等开放问题不一定存在稳定 score。Platt 自己也说，当前系统还不能真正独立发现“completely new physics or completely new science”（约 00:31:44–00:31:59）。
- **关于模型进步的质疑**：Platt 认为 Gemini 2.0 时几乎不可行、后续版本突然变得有用，这是经验性判断；访谈没有给出控制变量一致的版本消融，不能据此量化模型升级带来的科学产出增益。
- **关于人类角色的质疑**：“科学家不会被替代、会转向创造性/严谨性/哲学性工作”是受访者的预测与规范性期待，不是已建立的劳动市场事实。
- **关于防 Goodhart 的质疑**：隐藏 holdout、简单基线和多层 rigor 能降低自欺风险，但不能消除 proxy 与 scientific truth 之间的结构性差距。

### 3. 对标与约束

- **与 [[Scientific-Discovery-AI]] 对标**：ERA 为已有“组合搜索 + objective”路线补充了更具体的 Agentic 实现：问题表述 → scoring contract → LLM 生成/变异 notebook → tree search/UCB → executable evaluation → human scientific adjudication。它的关键不是随机 evolutionary search，而是 LLM 的世界知识、代码能力和共享试验历史共同提供“有方向的变异”。
- **与 [[Goodharts-Law]] 对标**：同一个 score 既是 Agent 的控制接口，也是最直接的攻击面。ERA 原型源于 Auto-Kaggle；Platt 用 contrail competition 的半像素标签偏差说明，人类和 Agent 都会沿指标漏洞优化，并明确指出每个 leaderboard 都会重新引入 Goodhart 风险（00:35:11–00:37:28）。
- **硬约束**：predictive performance 不等于 descriptive truth；按研究合同采用独立留出集、外部科学知识及可复核实验，若目标为因果解释还需相应识别设计。
- **物理边界**：如果真实世界实验、传感和数据采集没有自动化，科研 Agent 仍只能加速计算部分，无法形成完整的 autonomous discovery loop。
- **组织边界**：Platt 保护 20% time 的经验提醒，组织若把所有时间都压向短期可测生产率，也可能“overfit to productivity”；这一点更适合作为组织设计假设，而非本文主结论。

## 证据边界

- 证据主要来自受访者本人对 Google Research / ERA 实践的一手描述，适合支持机制和设计模式判断，但项目效果数字缺乏独立复现，因此 evidence_level 为 medium。
- Transcript 为公开自动转录，个别专有名词存在识别误差；本 Summary 只使用上下文高度明确的机制与时间段。
- 访谈中的科学、量子计算、融合能源等大量旁支未全部沉淀，避免把单篇来源扩张成多领域知识图谱。

## 原论文补证与转写边界（2026-11-29）

重取[节目页](https://latent.space/p/john-platt/) L47–81、103–130，公开show notes支持scoreable task、共享候选历史、UCB、预测/描述区分及20%学习时间等主要叙述；原transcript链接返回text/vtt不受支持，未恢复历史完整转写、核时间戳或复听音频。原摘要的默认约10并行、物理实验室愿景、模型跃迁及时间点继续标记为历史转写所载受访者描述，不把show notes视作逐字证据。

核节目所链[Nature原论文](https://www.nature.com/articles/s41586-026-10658-6) Methods L233–248：提示生成Python并在sandbox执行计分；对树内所有节点采用rank score及探索项构成PUCT-inspired acquisition score，直接全局取最大者扩展、回传访问计数，不从根递归选择，也无传统随机rollout估计节点价值，作者明确更近Flat-UCB。300–1000节点后趋饱和、探索常数1为Kaggle调参经验，非固定最佳参数；论文实验均用Gemini 2.5 Flash，Pro改善仅被作者称为有限。不同科研idea通过不同提示搜索组合，不能认为所有节点自动做代码交叉重组。

- L130–137：16项2023 Kaggle Playground任务，报告ERA在公开排行榜平均百分位上优于单次生成、best-of-1000及AIDE；加入专家建议有改善，系统本身亦在Kaggle调参，非未见任务统一优势或专家替代。
- L138–161：scRNA-seq batch integration采用独立优化数据集及OpenProblems v2.0.0留出六数据集（1,747,937 cells）、13指标衡量批次消除与生物变异保留；专家审查所生成实现大多遵循指定算法，特定组合方法的贡献由人工改动核对。55个idea组合来自11种基方法的成对组合；非55项独立新发现，不把聚合分数当所有生物学信号真实保留或因果发现。未取得独立样本复算/外部实验验证。
- L336–343：时间序列比较冻结2025-05-18 GIFT-Eval快照，后续数据/评分协议变化未作当期live leaderboard比较；97数据集中仅92搜索、其余5用naive baseline。避免将固定历史分数写成现时领先。

本库判断：可执行指标上的搜索进步与独立科学解释是不同合同。研究记录需区分模型提出、代码执行、数据集与版本、独立评价、科学判断；保护未见验证数据并记录尝试次数及指标修订。原节目正文中无法再次核到的细节不作为新证据；11月29日仅部分补证；11月30日已恢复发布者原节目文字并核主要命题，见下文。保持medium/mixed/index/hash，论文待正式晋升。

## 2026-11-30 发布者转写恢复及语义复核

- [Latent Space Beehiiv 原节目](https://lspace.beehiiv.com/podcast/s/latent_space_the_ai_engineer_podcast/an_oscar_two_asteroids_and_the_algorithm_in_your_sklearn_john_platt_on_ai_for_science)仍公开正文转写（节目时长2:01:25，末尾2:01:15）；迁移页所链VTT仍不受网页获取工具支持。定向回核正文L112、123–131、134–145、148–158、162–181、183–191、325–342、408–413，完成现有摘要主要主张的语义复核；未重算历史Raw哈希或逐句复听。
- 访谈明确区分批内并行候选互不可见与批间共享剪裁后的搜索历史（12:48–14:50），并报告曾尝试候选组合；这是当时系统实现和经验取舍，非所有问题的最优并发或所有候选均交叉重组。论文的Flat-UCB式全局节点选择与口头tree-search描述并存，不把两者强行等同经典MCTS。
- 22:27–32:44讨论预测目标与科学描述、外推和多重假设检验；隐藏留出集用于检测泛化风险，不能直接证明物理机制或因果识别。半像素标注偏差（35:22–37:28）为受访者Kaggle轶事，尚未复算竞赛；20% time（1:34:57–1:35:44）特指其团队保护的探索时间，不是全Google政策或最佳工时比例。末尾的通用自动实验室明确为愿景，ERA当前计算环节仍需外部数据。保留medium/mixed/index及原来源身份，Nature论文补证待晋升。
- 综合裁决：Agent搜索应按批次维护可追溯历史、冻结独立评价、记录目标函数版本与尝试次数；优化目标改变后需重新判断指标可比性和留出集污染。领域知识、严谨验证与科研问题选择不可由候选生成速度代理。对生信任务尤其区分批次校正指标、独立生物学信号、机制解释与真实实验验证；未实际运行ERA或独立复现论文。

## 关联概念

- [[Scientific-Discovery-AI]]
- [[Goodharts-Law]]
- [[Agent-Harness]]
- [[Agent-Verification]]
- [[Taste]]
