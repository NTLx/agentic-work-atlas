---
type: source-summary
title: "Coding Agents in the Social Sciences"
created: 2026-05-28
updated: 2026-11-30
tags:
  - source-summary
  - coding-agents
  - knowledge-work
  - ai-adoption
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://www.anthropic.com/research/coding-agents-social-sciences"
---

# Coding Agents in the Social Sciences

> Thomas Lyttelton、Maxim Massenkoff、Nathan Wilmers，[Anthropic 2026-05-27原文](https://www.anthropic.com/research/coding-agents-social-sciences)。第151轮完整回读本地Raw及官网L55–125、补核[研究附录](https://assets.claude.com/403415e54964751190003985896630e56829e797.pdf) 第2、4页截图及L44–79。medium/mixed：基线自报调查与本库判断，不是RCT结果。

## 编译摘要

- 2026-02-20至03-24，美国和加拿大活跃定量社会科学研究者；直接邮件44,700人，另经研究生负责人、学会渠道传播。筛选并完整答卷后1,260人；博士生须至少完成两年且有学术职业计划。招募告知Claude Max随机实验资格并提供10美元答卷礼卡。非概率样本，44,700不是全部可知邀请分母，不能直接计算总体应答率。
- 81%曾用生成式AI辅助研究，20%符合每周超过一次使用命令行集成coding assistant并经工具名称复核的定义；不含仅使用通用桌面Agent者。Claude Code 86%、Codex 31%为Agent用户多选比例，非市场份额。经济学39%、传播6%、公共卫生6%、教育4%为样本内报告。
- 姓名分类为性别代理变量（gender_guesser，未知/中性名排除），非自报性别身份；通常男性名使用率超过女性名两倍。Top25依据2025 Nature Index美国/加拿大机构排名，约40%相对差异非40个百分点；样本内职业阶段及学科差异非因果。附录明确28%来自该Top25。
- 过去六个月的自报数量经职业阶段、学科、答卷周固定效应OLS调整，异方差稳健标准误；系数除非Agent用户相应结果均值表示相对差异（作者另报Poisson近似结果）。项目启动约+10%、working papers约+75%，grant更多；新投稿/重投未见显著差异，并非证实零效应。原始未调整投稿较少与调整结果不同。使用发生时点与产出窗口可能重叠不足，未观察质量、净工时或既有能力，不能推断Agent因果提效或只擅长启动。
- 88%预期可发表论文生产率评分>5（10分量表），70%对论文产量比对学科整体影响更乐观；态度不是实测。研究是随机提供Claude Code实验的基线，本文没有随机化效果。

## 质疑与对标

[[Coding-Agents]]、[[Knowledge-Work]]、[[Jevons-Paradox-for-Knowledge-Work]]、[[Agentic-Engineering]]、[[Cognitive-Surrender]]：区分工具接触、持续采用、项目启动、交付质量、同行评审与实际科研价值。启动数和工作论文增加可能来自自选择、时滞或生成成本变化；不能凭此断言Jevons效应、人类最后一公里永久瓶颈或历史统计工具的相同扩散规律。后续复核应跟踪随机实验、任务实际质量、复现及专家审查成本。

未取得微观数据、复算回归、核全部附录或后续RCT发布；原Raw不动，附录待正式晋升。
