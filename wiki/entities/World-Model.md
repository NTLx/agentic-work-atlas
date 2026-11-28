---
type: entity
title: World Model
aliases:
  - World Model
  - 世界模型
definition: "对环境或其部分状态、观测及行动条件下变化的可计算表示或预测模型；广义用法涵盖渲染、仿真和规划，须按输出合同和真实验证区分。"
created: 2026-05-18
updated: 2026-11-29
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

### 其他既有来源及待核边界

- [[20260529-gemini-co-leads-origins]] 第82轮核：Omni联合训练方向是研发人员观点，未说明与Genie关系或物理预测准确性。Hassabis访谈亦非世界模型必要性证明。
- [[20260925-latentspace-runway-world-models]]、[[20261014-latentspace-dyna-world-action-model]]：原编译提出counterfactual failure fidelity、交互延迟、视觉/动作联合预测及传感器限制；本轮未复核原访谈，保留为待核研究线索，不引用公司规模/性能数字或推断纯视觉必然无法恢复任何隐变量。
- [[20261010-latentspace-biohub-deepmind-protein-folding]]：原编译所述pLDDT及行为边界为待核线索；置信分数、经验校准、机制解释和科学实验不是同一问题。未核访谈或校准曲线。
- [[20260717-schema-harness-arc-agi]]：尚待原文核验；Public与Semi-private不能直接计算同任务提升倍数，不把旧14倍当证据。

## 前提与局限性

- 预测、模拟与真实工具调用分别标记；真实状态可能部分可见，代理观测非唯一完整状态，预测准确不等于干预/反事实有效。检验多步误差累积、罕见失败、分布外、延迟及代价。
- 先明确应用合同：训练环境可容许受控近似，但真实执行、科学实验及物理安全需独立验证和权限。模拟器生成的文件、工具响应、搜索结果不得当真实证据。确定性模拟也可能规格错。
- 观测和动作空间、数据、模型、环境及反馈共同决定能力；不要求所有Agent具备独立世界模型，也不由外部记忆规模推出因果理解。知识工作中的项目状态、假设及工具结果是应用类比，需核实际预测。
- 本轮核原论文指定段落及功能分类全文，未复现模型或核余下长访谈；high降medium，不把各领域结果合并为通用世界模型排名。

## 关联概念

- [[Continual-Learning]]、[[Tool-Use-Architecture]]、[[Agent-Knowledge-Management]] — 更新、观测和动作。
- [[Scientific-Discovery-AI]]、[[Verifiability]]、[[Agent-Verification]] — 预测与实际验收。
- [[Unified-Model-Strategy]]、[[Model-Distillation]]、[[Jagged-Intelligence]] — 训练与能力。
