---
type: entity
title: Agent-Generated PRs
aliases:
  - Agent-Generated PRs
  - Agent PR
  - AI 生成 PR
definition: "由编码Agent参与实现、生成或提交的PR；区分作者身份、自动提交、审查、合并及部署，质量由任务、契约、证据与维护责任判断。"
created: 2026-05-11
updated: 2026-11-28
evidence_level: medium
claim_type: mixed
tags:
  - Agentic-Engineering
  - open-source
  - code-review
related_entities:
  - "[[Agent-PR-Review]]"
  - "[[Agentic-Engineering]]"
  - "[[Compound-Engineering]]"
  - "[[Stacked-PRs]]"
  - "[[Policy-as-Code-for-Agent-Governance]]"
source_raw:
  - "[[The PR you would have opened yourself]]"
  - "[[20260530-cursor-developer-habits-report]]"
  - "[[20260812-github-ai-first-contributors]]"
  - "[[20260804-stacked-prs-giant-ai-generated]]"
---

# Agent-Generated-PRs（Agent 生成的 PR）

> [!definition] 定义
> 由编码Agent参与实现、生成或提交的Pull Request。区分协助编写、Agent作者身份、自动开PR、审查、合并与生产部署，不把这些状态等同。项目惯例、显式和隐式用户契约、任务范围及实际验证共同决定质量。

## 关键数据点

- [[20260530-cursor-developer-habits-report]]：春季报告的已接受AI代码行60分钟后仍存在的比例由2026-01-07的76.6%至05-16的80.6%，约+4个百分点。原文概括76%→81%；这是短时保留而非PR审核通过、缺陷率或长期质量。长时保留也可能保留错误、被闲置或尚无机会重构；删除可能是合理改进。未提供跨期固定用户/任务匹配。
- 同报告每PR新增行数P75同比约2.5倍，≥1000变更行的Mega PR增多，03-01至05-16平均每会话工具调用113.63→145.08（约+28%）；工作量与调用数均非净产出、复杂度或正确性的直接量度。排除用户选择退出的数据，不是全量开发者。
- [[The PR you would have opened yourself]]（2026-04-16）：transformers维护者自报PR量增加十倍，未给完整期间和基线。作者认为维护负担来自理解、隐式契约和审查；非整个开源生态的增长率。
- [[20260804-stacked-prs-giant-ai-generated]]（2026-08-04）的1721行购物助手diff是教程演示，四层拆解非实际团队合并耗时对照。详见[[Stacked-PRs]]。
- Jellyfish的Agent参与作者与仅AI审查PR指标定义不同，非子集关系；详见[[Agent-PR-Review]]第58轮核验，不以生成数量或审查活动推断部署自治。

## 交付与贡献责任

Hugging Face的transformers→mlx-lm案例将目标库惯例、技术规则、参照实现和测试组合；披露Agent辅助，贡献者接受结果才开PR，提供生成示例、数值/逐层比较和测试manifest。外部非Agent harness提供可回查证据而非CI gate或全部正确性证明；参照、依赖、环境及定性判断仍需核验。并非所有任务都有参考实现，也不要求所有任务复制该工具链。按实际任务建立需求验收、范围约束及回归。

AutoGPT访谈（[[20260812-github-ai-first-contributors]]，沿用已核历史来源）描述模板、test plan、Codecov、CLA及review-thread修复规则。模板、覆盖率、CLA签署及SHA链接分别约束不同事项，不证明真人身份、贡献授权、真实测试或修复正确。PR规则须与实际保护条件、必要审批及资源权限核对。原文180K stars/~150 open PR为历史访谈口径，不用于当前规模估算。无需因Agent贡献者而自动拒绝或放行。

## 前提与局限性

2026-11-28回读Cursor原Raw L1–105及[现行独立报告](https://cursor.com/insights/developer-habits)，复核GitHub教程与官方stack文档；Hugging Face及AutoGPT采用此前核验结果，不重复核销。原Cursor总入口现为Insights Lab，索引标July 2026，历史剪藏日期为05-30；保留日期差异，不推断首次发布日期。未取得用户级数据或重跑模型转换与实际PR。对生成贡献按真实风险、语义正确、依赖、版本、维护与责任验收，避免把时间、行数、存活率或机器人身份当最终质量指标。无需固定60天或60周存活标准。

## 关联概念

- [[Agent-PR-Review]]、[[Validation-Pipeline]] — 意图、审查、版本和真实结果。
- [[Agentic-Engineering]]、[[Compound-Engineering]] — 复用实际验证经验。
- [[Stacked-PRs]]、[[Technical-Debt-Avoidance]] — 范围及维护成本。
- [[Policy-as-Code-for-Agent-Governance]]、[[Human-Owns-Output]] — 授权及责任。
