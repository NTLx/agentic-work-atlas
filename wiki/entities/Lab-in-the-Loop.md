---
type: entity
title: Lab-in-the-Loop
aliases:
  - Lab in the Loop
  - 实验室闭环
  - 实验闭环
  - Replayable Physical Experience
definition: "把真实实验或实验派生的可验证证据组织成 Agent 可连续提出假设、选择实验、接收反馈并修正策略的科学环境；既包括实时自动实验，也包括由预先测量数据构成的可重放物理经验。"
created: 2026-10-18
updated: 2026-12-30
evidence_level: medium
claim_type: mixed
tags:
  - ai-for-science
  - scientific-discovery
  - agent-learning
related_entities:
  - "[[Scientific-Discovery-AI]]"
  - "[[Evaluation-Set]]"
  - "[[Agent-Verification]]"
  - "[[Continual-Learning]]"
source_raw:
  - "[[20261210-openai-cryoanalysisbench-molecular-structures]]"
  - "[[20261209-openai-mazda-astra-automotive-design]]"
  - "[[20261216-latentspace-dyno-gpu-for-biology]]"
  - "[[20261207-latentspace-fred-parietti-multiply-labs-robotic-cell-therapy]]"
  - "[[20261202-latentspace-sri-kosuri-scientific-method-biology]]"
  - "[[20261109-latentspace-handshake-frontier-labs-data]]"
  - "[[20261106-latentspace-fabian-theis-controlling-biology]]"
  - "[[20261014-latentspace-leash-bio-lab-in-the-loop]]"
  - "[[20261026-latent-space-minos-ai-scientist-eval]]"
  - "[[20261009-latentspace-periodic-synthesis-superintelligence]]"
---

# Lab-in-the-Loop（实验室闭环）

## CryoAnalysisBench：已采集实验数据的可重放科学流程，不是自主开展物理实验（2026-12）

[[20261210-openai-cryoanalysisbench-molecular-structures]]（“利用 GPT‑6.2 Astra 智能体开展冷冻电镜分析”“结果”）让 Astra 处理 cryo-EM 已采集的原始 movie frames、构建密度图及原子模型，在有或无 RELION/Coot 的离线沙箱中迭代 QC。基准共 **100 项不同层级任务**，可对照存档专家结构做计算验收；部分重构结果接近专家分辨率，但初始颗粒/对称性决策错误会带入最终结构。这与此前 Mazda 的物理仿真、Dyno 的真实实验节省和 Leash 的 replay answer key 形成**反馈可信度分层**：测量数据可以是真实的，**其重处理/重建只是算法层新证据，并不会自动生成独立物理实验**。严谨闭环需记录原始 movie ID/版本、运动校正与挑选参数、half-map FSC、原子模型交叉验证、独立 QA 和数据使用边界。作者的无专用软件速度比较缺充足公开硬件/统计数据，且完整 PDF 本次超限未复核，不能因此默认生产实践应废弃成熟软件。


## Mazda Astra：物理仿真闭环与 Surrogate 优化的适用域（2026-12）

[[20261209-openai-mazda-astra-automotive-design]]（“Inside Mazda’s design process”“Accelerating optimization with surrogates”）展示 Codex Skills + Siemens NX CAD + HyperMesh meshing + 碰撞仿真 / OpenFOAM CFD 的 `shape → simulation → physical signal → hypothesis revision` 闭环。Crash can 在仿真中近乎翻倍吸能且更轻、峰值力相同；但没有车规实测证明。车头局部损失 **−12.8%** 的版本在 Mazda 整车 STAR-CCM+ 仿真中反而提高 drag，暴露系统耦合依赖**更完整的物理 Oracle**。

代理模型加速是另一层不确定性：在 500 车的 DrivAerML 高保真数据中，Astra 报告 zero-shot、67 车训练 surrogate、400 车训练 surrogate 的平均阻力误差分别 **5.7%、1.14%、0.95%**；随后四小时跑 1,200+ 个几何候选所得 **预测 −8% drag** 尚不等于高保真或实物复测。模仿生物学实验闭环时，更要区分 **廉价模型预测、可复现工具执行、独立仿真、真实物理实验和生产结果**；将 surrogate 作为候选排序器而非最终真值，并为被优化的 top candidates 留物理验证预算。厂家自报结果没有充分披露 train/test 划分与独立多工况重复，应保留模型误差、偏移和推理成本记录。


## Dyno：实验信息密度、负结果与测量可信度（2026-12）

[[20261216-latentspace-dyno-gpu-for-biology]]（02:09–07:49、17:23–22:47、1:30:25–1:36:10）提出“生物学 GPU”的比喻：重设计测量范式与单项机械自动化是不同的扩展路径。公司自报 LEAP 在特定目标中利用既有数据省去部分高成本探索轮次，但仍进行独立物理验证。多重化观测与身份追溯有助于保留失败、识别异常及回流证据；不把读数数量当作独立样本数。**综合**：以有效测量、实验独立单位、QC、周转、全成本、决策价值及真实结果评价反馈系统；未测、技术失败、测量阴性和不确定性分别记录。Data Foundry 可组合采购与自建可信数据，新的证据必须改变后续判断并接受独立复验。与 Octant 的 program record / execution / decision 分层互补；非通用吞吐基准，未独立复现或验证人体转化。

## Octant：项目状态、真实执行和决策策略分层（2026-12）

[[20261202-latentspace-sri-kosuri-scientific-method-biology]]（1:05:45–1:10:43）提出将长期药物研究分为 program record（目标、候选系列、测量历史、预算与成本）、execution layer（真实实验/计算能力及反馈）和 decision layer（选择下一次行动、修订与停止）。受访者称已建设高吞吐平台、内部软件和人类辅助决策，Agentic 决策及与最佳研究者的比较仍是下一步计划。

**综合判断**：实验闭环的有效经验单位不是 assay 数，而是有明确决策、真实反馈和状态更新的轨迹。把物理测量吞吐、独立决策轮次、时延、成本、对照/QC 和预算消耗分开记录。项目记录应区分未测、阴性、测量失败、矛盾读数及终止原因；保留实验所有者审批和可用动作边界。与 Leash 的 replay answer key 互补：固定预测量空间可诊断策略，live 环境扩展证据空间，但无全局 answer key。以同信息、同动作及预算比较领域专家、简单策略、主动学习或 Agent，再判断 RL 是否带来增益；访谈不证明策略已可迁移或自治闭环已完成。

## VIALS：实验图像理解是科学 Agent 自治前的独立门禁（2026-11）

[[20261109-latentspace-handshake-frontier-labs-data]]（**31:30–1:12:33**）讨论 Handshake AI 的 `ATLAS - Visual Life Sciences (VIALS)`：凝胶电泳、组织切片、分子结构等日常 assay visual artifacts。示例中，专家在凝胶图判定 **1 μg** lane 先满足条件，所演示模型选 **5 μg**；组织病理示例专家选择 **H、I**，模型多选 **G**。嘉宾称加入 SciPy/OpenCV 等图像工具虽提升表现，测试配置准确率仍不足 60%；这些只是特定数据和环境下的观察。

- **判断（综合）**：`assay image → calibrated visual interpretation → hypothesis/action → actual wet-lab measurement → QC → update` 的第一个阶段不能由通用文本推理分数代替。对测序 QC 图、显微图、gel、染色图等应提供专家标注、模糊/边界判据、强基线与工具增强评测，之后才判断能否进入真实实验闭环。
- **证据**：[[20261109-latentspace-handshake-frontier-labs-data]]（47:17–56:33）；Handshake [官方 VIALS Benchmark 目录](https://joinhandshake.com/research/benchmarks/)。
- **边界**：VIALS 的 assay interpretation 是必要但不充分的能力，并不评价临床真实世界的诊断效果；模型自报置信度不校准亦不等于所有外部校准器必失败。供应商对“纯合成困难科学数据往往不物理真实”的结论属于其数据实验经验，值得复核物理知识与原始 assay 来源。



## 从 Forward World Model 到 Inverse Intervention：Fabian Theis 的 Lab Compass（2026-11）

[[20261106-latentspace-fabian-theis-controlling-biology]]（46:56–50:02）把科学实验建模从 **mapping → prediction → steering** 扩展到选择下一次实验：研究者先利用已有实验估计细胞在给定干预后的状态变化，再尝试解逆问题——为了获得目标细胞状态应采取什么可执行干预；现实实验反馈之后才修订模型。Theis 口述 Lab Compass 为逆向生成模型，并称与 Cambridge 造血研究团队已完成三到四轮迭代。

- **判断（综合）**：这里的 Agent 智能瓶颈不仅是设计下一个 action，还包括**候选动作可行性、实验承担者批准、真实 assay QC、延迟/成本、阴性反馈和状态更新**。真正闭环的最低标准是新实验结果改变下一轮选择，而非仅在模型预测上优化。
- **证据**：[[20261106-latentspace-fabian-theis-controlling-biology]]（Transcript 46:08–50:36），与 [[20261014-latentspace-leash-bio-lab-in-the-loop]] 的预测量 replay 环境形成 live/replay 两级对照。
- **边界**：Lab Compass 的公开发布及量化效果尚未在本轮单独查证；口述“3–4 轮”不构成一般化实验自动化证据。受访者明确指出当前更像 active learning，端到端 RL/机器人湿实验仍是愿景且受 assay 周期与人类协作约束。



> [!definition] 定义
> **Lab-in-the-Loop** 是把科学 Agent 的决策与现实实验反馈闭成循环：模型提出 hypothesis 或下一步实验，环境返回可验证 observation，模型据此更新判断并继续行动。这个概念不要求每一次 rollout 都即时驱动机器人；只要反馈来自可追溯的真实实验，并能保持 action → evidence 的对应关系，预先采集的数据也可以被包装成可重放的物理经验环境。

## 关键数据点

- Periodic Labs 的路线是 **live physical loop**：`hypothesis / simulation → synthesis → characterization → evidence update → next experiment`。每次新知识都要重新经过真实实验，反馈昂贵、延迟高、有噪声，但可以探索此前未测量的现实空间。
- Leash Bio 的路线是 **replayable physical loop**：先通过 DEL 等高吞吐 assay 预先测量数百万 protein × molecule interaction，再让 Agent 从数据库中选择“下一次实验”；结果近实时返回，但仍来自之前真实发生过的物理测量。
- Leash 描述的一个 Agent task 是从约 650 万候选中，在 100 molecule budget 内通过多轮选择寻找最强 binder；每轮结果都用于更新下一轮 SAR hypothesis。
- 两条路线共同要求 provenance、negative / counterfactual evidence、measurement QC 和明确的 observation boundary；否则实验反馈本身也可能被 shortcut、batch effect 或 measurement artifact 污染。

## 两种时间结构

| 形态 | Reality cost 何时支付 | Rollout 速度 | 能否探索未测空间 | 主要瓶颈 |
|---|---|---|---|---|
| **Live Lab-in-the-Loop** | 每轮决策后 | 慢，受物理实验限制 | 可以 | synthesis、仪器、自动化、噪声、sample efficiency |
| **Replayable Lab-in-the-Loop** | 预先批量支付 | 接近软件/数据库速度 | 不可以，除非重新回到实验室 | measurement coverage、dataset bias、counterfactual density |

Periodic Labs 更接近第一种：现实实验本身就是训练环境。Leash Bio 则展示第二种：如果一个实验技术能一次性生成极高密度的组合 measurement landscape，就可以把物理经验“缓存”为 Agent 可大量重放的 sequential environment。

**判断（待验证设计）**：两者可能互补，也可能在同一预算下竞争资源。以下为候选两级结构，非 Leash 与 Periodic 已实现的联合系统：

~~~text
large replayable physical corpus
        ↓
cheap/high-volume agent rollouts
        ↓
identify uncertain or high-value regions
        ↓
live physical experiments
        ↓
expand the corpus
        ↺
~~~

- **证据**：[[20261014-latentspace-leash-bio-lab-in-the-loop]]；[[20261009-latentspace-periodic-synthesis-superintelligence]]。
- **边界**：当前两篇都主要是一手团队访谈。Leash 的 Agent rollout 发生在其已测量 chemical/protein landscape 内；Periodic 的 end-to-end scientific discovery 也尚未提供统一独立 benchmark。不能把“闭环架构存在”外推成“自主科学家已成立”。

## 关键设计条件

### 1. 环境必须返回 Reality Evidence，而不只是 Model Reward

纯 learned simulator 可以高吞吐，但它会继承自身 model error。Lab-in-the-Loop 的核心价值是让 reward / observation 能追溯到现实测量：实验数据、仪器读数、物理 assay 或经过校准的 characterization。

这不意味着实验天然正确。真实实验仍可能受到 batch effect、仪器漂移、蛋白错误折叠、样本污染和观测不完备影响。现实反馈须经过QC、重复及独立参照才可作为条件性评价依据；QC/provenance也不保证无偏或机制真值。

### 2. 受控对照的覆盖与信息价值

只保存成功实验可能产生选择偏差。Leash 描述的 activity cliffs、binding-pocket mutations、competitive assay 可提供针对相邻假设的受控对照；Periodic 的 negative/null results 还包括工艺失败、噪声与意外结构，并非每条负结果都构成配对反事实。须区分已测未选读数、受控干预与一般失败轨迹。

**判断**：对 scientific RL，最有价值的数据未必是更多 IID samples，而是更多能区分相邻 hypothesis 的 controlled contrasts。

### 3. Agent Interface 必须保留序贯决策结构

如果把实验 corpus 压成一个静态 supervised dataset，模型只学习 `x → y`；Lab-in-the-Loop 则保留：

~~~text
state
→ choose experiment
→ observe result
→ update belief
→ choose next experiment
~~~

这些轨迹可用于研究实验选择、信息增益、假设修订和预算约束下的探索策略；在上下文中利用反馈不等于权重更新，是否经训练形成可迁移策略需独立评测。

### 4. 完整 measured landscape 同时可以成为 trajectory-aware eval

Minos 的后续访谈补出 replayable loop 的第二个用途：如果实验 world 被预先高密度测量，环境不仅能快速返回 Agent 主动选择的结果，也知道 Agent **没有选择**的候选结果。这样评测器就拥有一个局部 answer key，可以在固定实验预算下诊断 Agent 的决策 policy，而不只看最终命中的 molecule。

可观察行为包括：是否过早停止、是否重复测试、hypothesis 与 observation 冲突后是否改变策略、explore / exploit 的预算分配，以及何时离开低质量 neighborhood。Leash 报告不同模型在这些行为上存在分离，但目前没有机制解释，也没有系统的人类同预算基线。

**判断**：Replayable Lab-in-the-Loop 可以同时承担两种角色：一是 scientific-agent 的训练/探索 environment，二是对 `state → action → evidence → next action` 轨迹的评测器。后者的价值来自未选择动作在已测空间中的历史读数，不是learned judge；这些不是任意现实干预的因果反事实，且可能有批次、噪声与覆盖偏差。

- **证据**：[[20261026-latent-space-minos-ai-scientist-eval]]（00:01:16–00:05:31；00:11:55–00:13:33）。
- **边界**：answer key 只覆盖已测 action space；它不能证明未测区域没有更优实验，也不能自动证明 policy 能迁移到新 biology。

### 5. Replay 不能替代 Frontier Expansion

预计算环境再大，也只覆盖已经测过的区域。Leash 的 DEL 数据受 chemical library geometry、building-block availability、DNA conjugation 与 protein panel 限制；Periodic 的 live lab 则受材料、设备和物理时间限制。

若目标是扩展未测物理空间，系统可在replay与live experiment间切换；仅验证已测空间策略时未必需要新实验：先在已知现实数据上便宜探索，再把最有价值、最不确定的候选送回真实实验，扩张 measurement frontier。

## 与 Scientific Discovery AI 的关系

[[Scientific-Discovery-AI]] 描述的是更广义的系统目标；Lab-in-the-Loop 是其中一种 **environment architecture**。它解决的不是“模型是否会科学知识”，而是“模型如何获得足够多、足够真实、可迭代的科学反馈”。

与纯计算 Agent 相比，最大的区别是 oracle 来自现实；与单次 wet-lab validation 相比，最大的区别是实验不只在最后验收，而是进入训练与决策循环。

## 与 Evaluation Set 的关系

[[Evaluation-Set]] 冻结 case 来比较系统版本；Lab-in-the-Loop 则允许 Agent 主动选择下一条 evidence。两者都依赖独立、可信的 oracle，但用途不同：

- Evaluation Set：**测系统**，追求可比性；
- Lab-in-the-Loop：提供序贯探索环境，可用于执行、训练或评测；能否学会探索取决于实际学习机制及新任务验证。

同一现实 measurement corpus 可以同时支持两者，但必须划清 held-out eval 与 agent 可探索训练环境，避免 measurement contamination。

## 2026-11-28 发布方证据校准

[Leash 官方原文](https://leashbio.substack.com/p/making-reality-replayable)（2026-10-14）Fig1–4：约630万成员库；旗舰任务33靶点×约600万分子，100分子预算/20轮、每轮最多5、无起点，图3每靶点10次试验均值的95% CI。作者报告约10万SAR轨迹/六周，后续10-26访谈约9万rollouts，不知统计口径是否相同，勿相加或称增长。两者同发布方，非独立复现；作者明确只测结合富集、不含ADMET。实验室闭环中的“best binder”仅为该历史assay/candidate set的优值；不证明亲和力、功能或临床价值，需独立正交实测。发布方称释放少量Harbor环境与数千轨迹，本轮未下载、运行预印本或访问受限数据。2环境/日为自报、20为目标。训练与独立评测需隔离靶点、化学库、条件及数据时间；随机/朴素/非语言策略与同预算专家是候选对照。独立评估跨未见任务和新物理实验，记录失败、成本、实验所有者批准及QC。详见 [[20261026-latent-space-minos-ai-scientist-eval]]。

## GMP biomanufacturing：生产执行闭环不等于科学实验闭环（2026-12）

[[20261207-latentspace-fred-parietti-multiply-labs-robotic-cell-therapy]]（00:13:14–00:20:10、00:23:40–00:38:18、00:42:30–00:48:17）展示了另一类 Physical AI：它不负责选择新的科学假设或下一次实验，而是在既定 GMP 工艺内复现专家操作、控制单元设备、监测异常并隔离失败批次。Multiply Labs 将学习型策略主要用于少量难以预先编程的手工长尾任务；常见、确定性的单元操作仍由固定程序和专用设备执行。

**概念边界**：这属于 manufacturing execution / process automation，不应仅因存在机器人、视觉反馈或模仿学习就等同于本页定义的 Lab-in-the-Loop。科学实验闭环的目标是通过真实测量更新 hypothesis / action；GMP 制造闭环的目标是忠实执行经验证的工艺、保持批次身份、隔离和可追溯性。两者可以共享视觉示教、状态监测、回放和验证基础设施，但 reward、验收对象和允许的动作空间不同。

访谈估计约 5–10% 的工艺任务属于特殊长尾，并称少量视频示教可能足以学习部分任务；这些是创始人对技术进展和自身场景的判断，不是本期提供的独立 benchmark。自动化也不等于完全无人化：访谈仍提到人工检测、维护和异常清理等环节。

## 前提与局限性

- **现实来源不等于无噪声**：measurement protocol、batch、instrument 和 sample quality 仍可能制造系统偏差。
- **可重放环境有 coverage ceiling**：数据库查询只能返回已测量事实，不能自动产生真正新 observation。
- **高吞吐可能放大错误 oracle**：如果实验 pipeline 本身存在系统 artifact，Agent 会更快地优化错误信号。
- **自然语言 reasoning 不是必要条件**：Leash 当前用 language model 构造可审查 SAR reasoning，但 Lab-in-the-Loop 也可以由非语言 policy / planner 驱动。
- **闭环速度不是唯一指标**：科学价值取决于 experiment informativeness、measurement fidelity、成本和能否扩展到真正未知区域，而不是 rollout 数量本身。

## 关联概念

- [[Scientific-Discovery-AI]] — 更上位的科学 Agent 系统范式
- [[Evaluation-Set]] — 与闭环环境共享 oracle / provenance，但目标是版本比较而非主动探索
- [[Agent-Verification]] — 外部 evidence 仍是科学 Agent 结论的主要可信门槛
- [[Continual-Learning]] — 多轮实验经验只有在保留 state/action/evidence lineage 后，才可能安全回流到模型能力
