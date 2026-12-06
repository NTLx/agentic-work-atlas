---
type: entity
title: World Model
aliases:
  - World Model
  - 世界模型
definition: "对环境或其部分状态、观测及行动条件下变化的可计算表示或预测模型；广义用法涵盖渲染、仿真和规划，须按输出合同和真实验证区分。"
created: 2026-05-18
updated: 2026-12-06
tags:
  - AI
  - AGI
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Continual-Learning]]"
  - "[[Tool-Use-Architecture]]"
  - "[[Scientific-Discovery-AI]]"
  - "[[Agent-Knowledge-Management]]"
  - "[[Jagged-Intelligence]]"
  - "[[Unified-Model-Strategy]]"
  - "[[Model-Distillation]]"
source_raw:
  - "[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]"
  - "[[20261201-latentspace-viren-jain-connectomics]]"
  - "[[Demis Hassabis: Agents, AGI & The Next Big Scientific Breakthrough]]"
  - "[[20260529-gemini-co-leads-origins]]"
  - "[[20260623-qwen-agentworld-language-world-models]]"
  - "[[20260606-fei-fei-world-model-taxonomy]]"
  - "[[20260717-schema-harness-arc-agi]]"
  - "[[20260925-latentspace-runway-world-models]]"
  - "[[20261010-latentspace-biohub-deepmind-protein-folding]]"
  - "[[20261014-latentspace-dyna-world-action-model]]"
---

# World Model（世界模型）

> [!definition] 定义
> 对环境或其部分状态、观测及行动条件下变化的可计算表示或预测模型。狭义环境动力学模型与广义渲染、仿真、策略系统用法不同；不因预测文本或画面就认定其已学到正确因果结构。

## 关键数据点

### 功能与验证合同

[[20260606-fei-fei-world-model-taxonomy]]：核本地摘录及Fei-Fei Li[2026-06-03全文](https://drfeifei.substack.com/p/a-functional-taxonomy-of-world-models)。以POMDP的action/state/observation回路划分输出职责：

| 功能 | 输出 | 应验证的性质 |
|---|---|---|
| Renderer | observation | 视觉/观测保真及交互一致性 |
| Simulator | state | 几何、状态转移、动力学、干预和边界条件 |
| Planner | action | 实际目标、约束、安全和闭环结果 |

这是作者功能分类，类别可重叠；simulator作为桥、统一世界模型为其研究/产品愿景，非必要架构或已证明定理。Marble生成Gaussian splats和collision meshes是作者产品描述，不等于完整多物理仿真已验证；几何自交、尺度、数据缺少与sim-to-real为风险。

### 数字环境的语言仿真

[[20260623-qwen-agentworld-language-world-models]]：[Qwen-AgentWorld v1](https://arxiv.org/html/2606.24597v1) §2–6。七域MCP/Search/Terminal/SWE/Android/Web/OS，GUI以文本树为观测。条件语言生成预测下一观测，不替代真实执行；训练逾10M环境轨迹、三阶段CPT/SFT/RL，五前沿模型/九基准是评测轨迹来源，不是全部训练数据。
- AgentWorldBench 2170轮次样本，真实历史及参考观测供judge评分，五维归一至0–100。Table5基础35B 47.73→56.39，397B 54.74→58.71；非完整任务成功率或自由rollout保真率，部分既有模型在GUI/MCP得分更高，未证统计显著。作者明确对确定内容要求匹配、运行元数据允许合理差异。
- §6.1受控Sim RL：Tool Decathlon普通仿真32.4→31.5，加入控制+3.7分、MCPMark+12.3；WideSearch受控虚构世界35B F1 Item 34.02→50.31、Row 13.72→24.21；Fig9前60步受控Sim与live Search训练Item 50.3 vs45.6。控制指令有意改变信息分布和行为反馈，不是通用仿真优势或无真实数据需求。
- §6.2同一35B学生经单轮LWM RL warm-up后直接评多轮任务：Terminal-Bench2.0 33.25→39.55、SWE Verified 64.47→67.86、BFCL v4 avg 62.29→71.25；作者报告7基准改善，评测scaffold、重复次数及SWE Pro修订口径不同，非在线学习、因果理解或一般AGI证明。未复跑/核完整数据。

### Connectomics：结构约束与反事实有效性分离（2026-12）

- **判断（综合）**：结构图谱、动态观测、预测模型、真实干预分别承担不同验证职责。结构图谱可限制候选动力学和帮助提出可检验反事实，即便不提升常规预测分数仍可能有研究用途；但不能从同一分布的预测质量推出机制正确。需按独立干预与下游真实结果检验。
- **证据**：[[20261201-latentspace-viren-jain-connectomics]]（2:58–5:32、25:10–29:50、53:59–1:00:35、1:05:09–1:06:13）；[ZAPBench](https://research.google/pubs/zapbench-a-benchmark-for-whole-brain-activity-prediction-in-zebrafish-2/) 官方摘要明确任务为活动预测，而非完整脑模拟。
- **边界**：连接组缺少部分分子、动力学和可塑性信息；果蝇连线导入游戏模型不构成已验证的生物仿真。模型结构的解释价值、跨个体迁移及真实干预有效性均需实测；不据此推断人格或意识可复制。数字 Agent 环境的类比不等同于神经生物学机制。

### 可执行环境模型及物理/科学验证（第85轮）

- [[20260529-gemini-co-leads-origins]] 第82轮核：Omni联合训练方向是研发人员观点，未说明与Genie关系或物理预测准确性。Hassabis访谈亦非世界模型必要性证明。
- [[20260717-schema-harness-arc-agi]]：七月25公开游戏的98.98%（Opus/Fable）与95.35%（Sol xhigh/max）均逐游戏择优；不能与Semi-private 7.78%构造14倍。9月30日[论文](https://arxiv.org/html/2609.39140v1) §4.1同模型coding baseline→Schema：Fable 58.7→99.2%、Sol max62.3→96.7%、Sol xhigh57.4→91.8%、Opus45.4→86.1%。RHAE混合完成与环境动作效率，不计内部推理/搜索；均为公开集。10难游戏Opus消融full72.9、prose58.8、无certification62.3、无planning59.2、无verified execution52.4。程序回测、规划、逐步对照真实观测、偏差即停止是候选反馈闭环；不是历史一致即未来正确。MazeBench单条36h轨迹在至少35次compaction后复用先前规则完成38步，外部程序更新非参数学习。详见Source。
- [[20260925-latentspace-runway-world-models]]：原访谈重点段及[2026-02-27研究](https://runway.com/research/accelerating-robot-policy-evaluation)。八种policy同Franka Panda桌面任务，1450模拟rollout、16000+人工评分，八policy聚合仿真/真实分Pearson r=.95、MMRV=.033。作者明确相对排序而非绝对成功率校准；不是95%单次准确率、安全或全场景替代真实硬件。WorldPrompt及神经UI是研究预览/愿景，未来预测及失败反事实需实测。
- [[20261014-latentspace-dyna-world-action-model]]：访谈及[2026-08技术报告](https://www.dyna.co/dyna-2) §3–4，WAM可联合预测视频和动作，传感与身体形态约束、低层控制与高层技能调度分工。四个预训练尺度（1K/10K/100K/1M小时人类视频）经任务机器人数据适配，14个内部任务归一平均20→28→45→53%，非整体成功率；百万小时9/14最好。早期WAM vs Dyna-1 VLA匹配数据/超参7任务×3 checkpoint，汇总成功率比1.55/grade1.12；不是最终百万小时模型、普遍优于VLA或安全证明。未核真实客户部署和训练日志。
- [[20261010-latentspace-biohub-deepmind-protein-folding]]：回核访谈及[AlphaFold DB FAQ](https://alphafold.ebi.ac.uk/faq)与EMBL-EBI指南。pLDDT为局部结构置信估计，低分可因无序或信息不足，高分不保证域相对位置/真实游离态；PAE估计残基间相对定位误差。置信、校准、预测质量、机制解释及实验不同；未核校准曲线。AlphaFold结构预测不等于完整动力学、功能或疾病治疗，cryo-EM原始测量路线为待验证方向。

## Robotics：Context Conditioning 与 Test-time Future Imagination（2026-12）

[[20261205-latentspace-top-100-papers-2026-neurips-preview-alphaxiv]]（73:33–82:10）提供两项互补证据：世界表征可以通过更丰富的条件信息提升动作泛化，而训练期的视频建模不一定要求部署时显式生成未来视频。

- **π₀.₇**：通过 diverse context conditioning，将语言指令与策略/执行方式相关的多模态上下文（如任务表现元数据、subgoal images）共同用于控制，使模型能在未见环境中执行多阶段任务，并报告 zero-shot cross-embodiment 泛化。[原论文](https://arxiv.org/abs/2604.15483)
- **Fast-WAM**：保留训练期的视频 co-training，但在测试时跳过显式未来视频生成。作者报告该变体在 LIBERO、RoboTwin 和真实任务上与 imagine-then-execute WAM 保持竞争力，约 190 ms 延迟、比既有 imagine-then-execute WAM 快 4× 以上；移除视频 co-training 的性能下降更明显。[原论文](https://arxiv.org/abs/2603.16666)

**综合判断**：必须区分“训练期学习到环境/动态表征”与“推理期显式生成未来观测”。前者可能有价值，而后者是否必要取决于任务和时延合同。Fast-WAM 不证明所有 world models 都不需要 imagination；π₀.₇ 的跨 embodiment 结果也不等于任意机器人、环境和安全约束下的通用能力。

## 前提与局限性

- 预测、模拟与真实工具调用分别标记；真实状态可能部分可见，代理观测非唯一完整状态，预测准确不等于干预/反事实有效。检验多步误差累积、罕见失败、分布外、延迟及代价。
- 先明确应用合同：训练环境可容许受控近似，但真实执行、科学实验及物理安全需独立验证和权限。模拟器生成的文件、工具响应、搜索结果不得当真实证据。确定性模拟也可能规格错。
- 观测和动作空间、数据、模型、环境及反馈共同决定能力；不要求所有Agent具备独立世界模型，也不由外部记忆规模推出因果理解。知识工作中的项目状态、假设及工具结果是应用类比，需核实际预测。
- 第84轮核Qwen及功能分类；第85轮补Schema原页/后续论文及三访谈相关原段、公司实验和官方指南。未恢复历史索引全文hash、重听、复现模型或核全轨迹、真实机器人及科学实验。维持medium，不将不同指标合并排名。

## 关联概念

- [[Continual-Learning]]、[[Tool-Use-Architecture]]、[[Agent-Knowledge-Management]] — 更新、观测和动作。
- [[Scientific-Discovery-AI]]、[[Verifiability]]、[[Agent-Verification]] — 预测与实际验收。
- [[Unified-Model-Strategy]]、[[Model-Distillation]]、[[Jagged-Intelligence]] — 训练与能力。
