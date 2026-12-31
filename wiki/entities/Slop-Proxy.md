---
type: entity
title: Slop Proxy
aliases:
  - Slop Proxy
  - Slop Proxies
  - proxy work
definition: "未经理解、审查或增值处理便转交AI生成内容的行为；可扩展为交付表面成果而缺少实际任务证据的风险，但不是所有AI产出或高活动量。"
created: 2026-08-20
updated: 2027-01-01
tags:
  - content-quality
  - software-engineering
evidence_level: low
claim_type: mixed
related_entities:
  - "[[Slopocalypse]]"
  - "[[Goodharts-Law]]"
  - "[[Simon-Willison]]"
  - "[[Explain-Test-Gold-Standard]]"
source_raw:
  - "[[20261214-openai-preserving-human-understanding]]"
  - "[[20260820-talking-postgres-simon-willison-ai]]"
---

# Slop Proxy（Slop 代理转发）

> [!definition] 定义
> 未经理解、审查或增值处理便转交AI生成内容的行为；原访谈主要讨论直接复制粘贴。将它用于活动指标失真是本库扩展，不能用AI参与、篇幅或数量直接判定产物无价值。

## 关键数据点

- [[20260820-talking-postgres-simon-willison-ai]] [官方转写](https://talkingpostgres.com/episodes/how-ai-is-changing-software-development-with-simon-willison/transcript) 00:27:58–00:30:17：Willison回忆这一术语，强调直接转交模型文本不增值及贡献者信誉；未称自己发明该词。作者自述在PR中保留自己总结的重要信息，把AI生成详情折叠供按需阅读。
- 01:08:21附近将不主动学习的行为与slop proxy关联，属于个人判断，不是技能退化或职业后果的实证。01:11:30–01:12:33作者反而承认许多报告单独看很有价值，但数量可能增加维护压力；须区别单件质量及总审查容量。
- 刷PR、堆commit、无用摘要是可能的指标或产物质量问题；未证明特定AI使用人群更常如此，撤回中间层重灾区、心理症候等无依据关联。

- [[20261214-openai-preserving-human-understanding]] 将理解、独立验证与实际控制区分开，并指出冗长粗糙输出可能增加评估难度。这是治理论证，不是 Slop Proxy 发生率研究；应以关键证据可核验、接收者实际任务收益及审查成本判断转交质量，而非要求所有机器生成文本必须由人重写。

## 前提与局限性

- 核对产物是否满足实际任务、证据是否可靠、关键信息是否易用、作者或组织是否负责后续处理；区分重复、错误、未经验证、无实际增量和审查拥堵。
- 简报、纪要、标准文档、自动提交可以有实际价值，不需要人为改写以证明原创；探索产物也可能暂未有可观察商业收益。
- 活动指标可用于诊断吞吐，不单独作为价值或个人表现判据；即使merged/shipped也不必然创造价值。按真实结果、验收和成本补充。
- 原访谈为个人实践与观点，未测发生率、因果或干预成效，低证据。

## 关联概念

- [[Slopocalypse]]、[[Goodharts-Law]] — 邻近内容与代理指标风险。
- [[Explain-Test-Gold-Standard]]、[[TDD-for-Agents]]、[[Simon-Willison]] — 可选验证实践。
