---
type: entity
title: Skills-as-Products
aliases:
  - Skills as Products
  - 技能即产品
  - Agent Skills Governance
definition: "将持续复用的Agent Skill作为有适用范围、依赖、维护责任和验收证据的可演进资产；治理强度依风险和规模，非固定目录或技术栈。"
created: 2026-08-13
updated: 2026-12-31
evidence_level: medium
claim_type: mixed
tags:
  - agent-skills
  - governance
  - eval
related_entities:
  - "[[Skill-Chains]]"
  - "[[Skill-Internalization]]"
  - "[[Thin-Harness-Fat-Skills]]"
  - "[[Validation-Pipeline]]"
  - "[[Agent-Verification]]"
  - "[[Progressive-Disclosure]]"
  - "[[Model-Context-Protocol-MCP]]"
source_raw:
  - "[[20261211-amd-moat-cuda-to-rocm-agent-ports]]"
  - "[[20261213-every-why-ai-skills-dont-scale-newsletter]]"
  - "[[20261203-latentspace-grok-bot-1-0]]"
  - "[[20260803-google-agent-skills-build-test-scale]]"
  - "[[20260812-github-ai-first-contributors]]"
  - "[[20260819-google-ai-evals-inspect-skill]]"
---

# Skills-as-Products（技能即产品）

## 两种 Skill 规模化路径：跨项目故障知识回流与跨团队实际采纳（2026-12）

[[20261211-amd-moat-cuda-to-rocm-agent-ports]]（What the Agents Learned）展示**工作产物反哺技能**：MOAT 在每个 GPU 移植发现可跨项目复发的错误模式时，连同该移植进行人工审查，批准后更新 AMD 公开 `moat-cuda-to-rocm` Skill；目前 AMD 自报 330+ 条经验、其中 93 条运行时故障模式，如 warp64 数组边界、32-bit ballot mask、未初始化显存、浮点契约等。**条目数不是效果证明**，尚需按固定 GPU/编译器版本与同类项目做 Skill 有/无评测才能验证其增益。移植后的产物以代码 commit、原生测试、人工审批为外部 Oracle；Skill 本身没有批准第三方 PR、豁免 gate 或修改安全规则的权限。

[[20261213-every-why-ai-skills-dont-scale-newsletter]]（Protocols / Knowledge base）强调**技能即使对一名高手有效，也不自动可被组织其他人使用**。该通讯是 Grant Harvey 的多栏目资讯；“选择大家讨厌的重复工作、让倡导者与谨慎者结对、定义 good enough 并建设共享库”来自其链接的 Natalia Quintero [独立文章](https://every.to/p/the-secrets-to-getting-your-company-to-adopt-ai)，不是 Grant 的实验数据。咨询方自报 15 人每月共 160 小时的工作流降至几分钟，未披露客户日志、总成本或长期稳定度，不应当作 Skill 的独立 ROI 基准。

**两条共享的最低机制**：`real repeated failure/use case → documented evidence and context → candidate reusable rule/workflow → separate owner & permission check → matched-task regression → discoverable publication → actual adoption/maintenance feedback`。规模化不是让 Agent 自动无限增写 SKILL.md，而是把适用范围、版本与授权保持清晰；能机器强制校验的规则优先成为类型/测试/策略。个人小团队依真实风险保留轻量治理，不复制 Google/MOAT/Every 各自的全部组织结构。


> [!definition] 定义
> 将需要持续复用的Agent Skill视为有明确适用范围、依赖、维护责任与验收证据的可演进资产。Google Agent Skills的内部治理是实例，不是通用格式或所有小团队必需流程。

## 规范、组织约定与运行时权限

| 层次 | 证据 |
|---|---|
| [Agent Skills规范](https://agentskills.io/specification) | 最小目录含SKILL.md，YAML的name/description必需；scripts/、references/、assets/为可选约定，允许其他文件；allowed-tools实验性且支持依客户端 |
| Google内部布局（2026-08） | SKILL.md、OWNERS、EVAL.yaml内部必需，reference/等可选；对外导出剥离内部维护及评测文件 |
| 实际执行授权 | 工具、资源、身份及动作按运行时和服务端控制；Skill文档、allowed-tools或远程MCP不自动授予权限，也不保证安全 |

Google作者建议优先remote MCP，属其产品场景选择。根据已有可靠工具、权限、延迟、维护、可移植性与副作用决定原生工具、CLI/API/MCP；不为满足目录或技术偏好增加包装。规范推荐渐进披露，不强制固定长度或每个客户端相同行为。

## 生命周期与可核验价值

1. 明确真实复用任务、适用条件、成功判据及禁止行为；有现成兼容能力时优先直接复用。
2. 明确维护责任和版本、依赖、来源/许可；静态格式、链接、依赖与可执行脚本检查互补。链接可访问不证明内容正确，格式校验不证明实际效果。
3. 对比有/无Skill的匹配任务，控制模型、harness、权限、环境、数据快照及重复次数；评估真实成功、关键错误/越权、token、时延及总成本。激活失败计入提供Skill条件总体表现，条件性激活诊断另报。
4. 候选改动通过适用回归及审批后发布，核验实际版本生效；监控依赖漂移及正常效用，按风险/变更/实际频次复评，修正、撤回或退役。评估规则与被验Skill隔离，防止靠削弱oracle提升成绩。

## 关键数据点

- [[20260803-google-agent-skills-build-test-scale]]（2026-08-03）作者自报初期15K+ stars；非质量或使用收益证据。描述提交评估、每周全库回归、准确性/效率二维矩阵和多框架重复评测，但没有样本量、统计检验、置信区间、失败率或成本对照，不证明显著uplift。
- [[20260819-google-ai-evals-inspect-skill]]已有2026-11-28编译校准：两个solver、两个skill与baseline，2 epochs、逐事实二元评分及量化聚合；小样本教学设计，未证明普遍统计显著。五种诊断非完备互斥分类，质量和成本不能合并替代关键安全判据。本轮完整回读该编译页但未重新核对原文/代码，不新增核销。
- Google公开[仓库](https://github.com/google/skills)README和目录可查看；内部OWNERS、EVAL及评测流水线并非都公开。原博客示例的skills-ref安装未固定包版本，遍历目录没有匹配项时nullglob使循环不执行，不能仅凭通过证明存在且校验了目标Skill；为本库代码阅读意见，未执行示例CI。

## 前提与局限性

2026-11-28回读原Raw L1–203、作者canonical、公开仓库README及当前Agent Skills规范。未逐项验证内部导出、所有Skill/CI或复跑评测。作者兼写eval与Skill可能引入选择偏差，跨框架重复不自动证明显著；适用任务、误报/漏报及独立判据需核验。Google的治理频率和文件布局为局部设计，个人或小团队按风险与真实维护成本选取最低充分形式。与[[Lessons-MD-Self-Improvement]]一致，经验记录、规则变更、实际发布和效果分别验收。本库不增加目录、规则或实际Skill。

## 模型代际变化下的 Skill 预算、调用与效用评测（2026-12）

[[20261203-latentspace-grok-bot-1-0]]（16:43–30:03）提供一组产品团队实践：Skill 应把具体失败提炼为可迁移原则，而不是堆积事故清单；正文尽量短，按需引用脚本、参考资料和资产；模型能力提升后，逐步移除已经不再需要的程序性指令。

- **控制上下文污染**：受访者称 Skill 名称/描述可能进入默认上下文，过多 Skill 会争夺有限预算。PStack 中名为 disable model invocation 的前置字段用于阻止默认注入、改为显式调用；访谈未给出实际序列化键名。这是 PStack 所述字段，不是 Agent Skills 标准，也不保证所有 Harness 支持。约 100 个 Skill 是受访者的个人经验值，不是通用阈值。
- **以行为而非可读性评估**：高频或高影响 Skill 应先定义任务结果、关键错误和效率指标，再做有/无 Skill 的对照或 ablation；简单偏好提示不一定值得完整评测。人类读起来清晰，不等于 Agent 表现更好。
- **谨慎使用 LLM Judge**：PStack 尝试跨模型家族评审以缓解同家族偏好；这只能降低某些偏差风险，不能替代独立标注、校准和必要的人工复核。
- **Skill 与 Memory 不等同**：调用日志、可运行代码和历史记录可能成为更丰富的 Skill 运行时，但访谈只是提出设想。不要把未筛选的错误记录直接变成长期记忆或通用规则。

**综合判断**：Skill 的价值来自跨任务复用、可验证的行为增益和维护净收益；模型升级后应复核适用性、上下文成本和回归，而不是追求 Skill 数量或正文长度。与 [[Progressive-Disclosure]]、[[Agent-Knowledge-Management]] 和 [[Skill-Internalization]] 关联。

## 关联概念

- [[Skill-Chains]]、[[Skill-Internalization]]、[[Thin-Harness-Fat-Skills]] — 技能复用与组合。
- [[Validation-Pipeline]]、[[Agent-Verification]]、[[Minimal-Pair-Evaluation]] — 对照与验收。
- [[Progressive-Disclosure]]、[[Model-Context-Protocol-MCP]] — 信息加载与接口。
- [[Lessons-MD-Self-Improvement]]、[[Shared-Memory-Contamination]] — 晋升及纠错。
