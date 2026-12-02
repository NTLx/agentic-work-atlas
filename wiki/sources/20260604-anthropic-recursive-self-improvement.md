---
type: source-summary
title: "Anthropic：当 AI 改写 AI 自身（递归自我改进的一手数据）"
created: 2026-06-06
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - anthropic
  - coding-agents
  - ai-deployment
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://www.anthropic.com/institute/recursive-self-improvement"
---

# Anthropic：When AI builds itself（AI 参与 AI 研发的证据）

> Marina Favaro、Jack Clark，2026-06-04。本地Raw为摘编；2026-11-29回核[官方正文及脚注](https://www.anthropic.com/institute/recursive-self-improvement)。文章明确称完整RSI尚未达到、也非必然。

## 编译摘要

### 1. 研发自动化指标及其分母

- 2026-05，归因Claude的生产代码库合并行数超过80%（脚注3，归因管线有缺口；其余也含自动生成代码），不是commit占比、独立部署或全部研发工作占比。2026-Q2典型工程师每日合并行数约为2024年的8倍，作者明确认为它很可能高估真实生产率；130人是另一项3月员工调查的样本，不能作为代码统计样本。调查中位自估在既有项目上Mythos Preview使产出约4倍，作者亦认为真实增益可能较低。
- 2026-05最开放式Claude Code会话成功率76%，半年增50个百分点；Claude judge判定任务是否明确完成且不需纠正，非独立回归、无完整分母和固定任务分布。代码可维护性约达人工水平是部分员工意见，非匿名盲审或共识。回顾性代码审查称可能捕获约1/3历史事故背后的缺陷，不等于实际线上事故下降。
- 小模型训练代码优化实验固定目标及正确性检查，Opus 4约3×、Mythos Preview约52×均相对原始代码；作者称熟练人类4–8小时约4×。脚注明确绝对倍率受起始代码影响，不是生产训练提速或AI比人快52倍。
- 2026-01至03会话回顾选择129个已知人类下一步可改善的节点；另一Claude裁判可看后续结果。Opus 4.5与Mythos Preview分别51%/64%被判提出更好下一步。脚注8另选127个人类原下一步较强的节点，模型仅约20%胜出。两组不是随机代表性样本，不测完整研究成果、原创选题或一般人机胜率。
- 作者转述2026-04弱监督强模型研究：两位人类约一周缩小23%上下界差距，Agent约800累计小时、约1.8万美元算力缩小97%；人定义问题及rubric，迁移生产规模模型不顺。不同资源与目标约束，不作同预算生产率实验；本轮未复核该研究原报告。
- 外部METR 50%可靠性任务视野历史趋势约四个月翻倍，4min/90min/12h为不同模型的人类参考时长，不是模型实际运行时间。CORE-Bench原文从约20%至饱和（纠正旧摘要低个位数），SWE-bench另一个评测。未复算METR序列或饱和定义，非恒定外推规律。

### 2. 质疑与对标

- 工程产出、实验执行、局部判断及自主构建继任者为不同合同，不能相互代替。所有内部指标均由同一机构披露，并未提供独立生产率审计。三种未来（停滞、复合效率、完整RSI）是情景；可验证减速/暂停为条件性政策倡议，非已落地机制。删除对作者隐秘动机、必然成本结构变化及监管效果的无证据推断。
- [[Recursive-Self-Improvement]]、[[Research-Taste]]：记录候选、真实执行、独立验证、采纳与后续改进能力；[[Task-Horizon]]、[[Input-Output-Outcome]]：分开任务时长、活动量及实际结果。
- [[20260922-anthropic-pace-ai-development]] 的后续测量采用冻结工作篮子、自动化等级，而非代码占比；[[20261009-epoch-ai-automate-ai-rd]] 是不同研究任务的独立评测，不能直接对比倍率。本轮核官方正文及脚注，未取内部会话、日志、账单或复现。

### 关联概念

- [[Recursive-Self-Improvement]]
- [[Research-Taste]]
- [[Anthropic]]
- [[Anthropic-Institute]]
- [[Task-Horizon]]
- [[AI-Capability-Gap]]
- [[Coding-Agents]]
- [[Agentic-Engineering]]
- [[AI-Labor-Bottleneck-Shift]]
- [[Allocation-Economy]]
- [[Verifiability]]
- [[Agent-PR-Review]]
