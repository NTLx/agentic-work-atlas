---
type: entity
title: Custom Policy Guardrails
aliases:
  - Custom Policy Guardrails
  - custom policy guardrails
  - 自定义策略护栏
definition: "在可信策略配置下，用模型或其他分类器解释上下文中的组织自定义风险语义并产生可复核判定；与独立授权和执行控制配合而非替代。"
created: 2026-06-07
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - ai-safety
  - enterprise-ai
  - guardrails
related_entities:
  - "[[Policy-as-Code-for-Agent-Governance]]"
  - "[[Verifiable-Agent-Engineering]]"
  - "[[Model-Safety-Divergence]]"
  - "[[Agent-Containment]]"
  - "[[Cybersecurity-Openness]]"
source_raw:
  - "[[Nemotron 3.5 Content Safety: Customizable Multimodal Safety for Global Enterprise AI]]"
---

# Custom-Policy-Guardrails（自定义策略护栏）

> [!definition] 定义
> 在可信策略配置下，用模型或其他分类器解释上下文中的组织自定义风险语义并产生可复核判定。语义风险判断和真实动作授权分别承担职责；模型判定不是独立的强制执行保证。

## 关键数据点

- [[Nemotron 3.5 Content Safety: Customizable Multimodal Safety for Global Enterprise AI]] 第90轮核发布文章及模型卡V1.2：Gemma-3-4B-it经LoRA训练并合并权重，最多128K，文本+可选单图像+可选回复/策略，输出安全标签、可选类别及短理由；8GB+部署描述非满128K显存保证。文章12训练语言、模型卡12支持语言名单不全一致；约140种基础模型迁移潜力不是安全实测覆盖。
- 训练理由由教师根据已知标签生成后压缩（约3句），不证明内部因果忠实；部分合成标签由judge生成、人写prompt为英语及翻译，99%训练图片真实/约10%总训练量合成系不同分母且未完全发布训练图像。
- 模型卡V1.2：MM-SafetyBench prompt accuracy .55/harmful-F1 .71，VLGUARD .89/.90；Aegis multilingual Adapted harmful-F1 .97、Generic .82，LinguaSafe平均F1 .71。不能将混合指标或约85%摘要当普遍准确率。THINK vs No Think在自定义策略有升有降：Dynaguardrail Safety .91→.86，Tax .86→.89；CoSA Game Development .72→.83、Film Production .86→.73；表未说明完整评分/区间，不作显著性结论。MMMU/DocVQA/AI2D假定全安全时FP .03/.060/.001，非生产误杀率。3×较低延迟与最多50%少理由token为不同模型比较，未复现。
- [[20260218-forge-formal-policy-enforcement]] v4 §4.4：可信身份/依赖事实、全部相关动作在效果前独立监控，保证仅相对已部署策略。未覆盖通道和不忠实事实破坏前提，LLM语义谓词及扫描器仍可误判。AgentDojo开启内置防御时，FORGE provenance正常utility62.5%、攻击Effect ASR .2%，内置防御83.7%/14.1%，IFC33.2%/.3%；局部安全-效用权衡，非通用效果，残余最终文本未覆盖。
- [[20260715-agent-user-permissions-interface-enforcement]] v1调查21项（含PCAS/FORGE版本分别统计）：12低用户负担、11形式化规格、12确定性执行（含3用户当场判定）；无同时满足三项的样本，6明确支持后续权限更改/撤销为作者报告；未证明三者不可兼得。规格、派生、执行与后续控制分别验收。

## 前提与局限性

| 职责 | 候选机制及验证 |
|---|---|
| 策略定义 | 可信所有者、范围、版本、优先级、默认行为、冲突与变更审批 |
| 语义解释 | 输入/输出及上下文风险分类、理由和不确定性；测各语言、模态、风险类别、误拒/误放 |
| 独立执行 | 权限、动作面、策略绑定、确定性规则或有权审批；不由被约束模型自由改变 |
| 事后审计 | 真实判定、动作、拒绝、目标状态、工作量与回归；分开同步门与异步发现 |

- 用户/检索内容不能任意改写组织策略；解析失败、超时、未覆盖类别及冲突的处理取决于风险。将模型判定当输入事实仍需校准其不确定性。异步审核不能代替必需的事前拦截；理由文本可能不忠实且含敏感数据，不应无条件存储。
- 不以统一语义模型替代所有权限机制，也不要求每种业务规则都形式化。明确错放、错拒、人工处置与延迟的代价，并核真实动作结果、撤销/恢复和策略变更生效。未运行模型、审全部训练数据或执行器；medium/mixed。

## 关联概念

- [[Policy-as-Code-for-Agent-Governance]]、[[Agent-Security]]、[[Agent-Containment]] — 独立执行与权限。
- [[Verifiable-Agent-Engineering]]、[[Model-Safety-Divergence]]、[[Agent-Verification]] — 判定及效果。
- [[Transparent-Tool-Handoff]]、[[Cybersecurity-Openness]] — 可检查组件与责任边界。
