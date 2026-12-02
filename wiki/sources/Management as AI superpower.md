---
type: source-summary
title: "Management as AI superpower"
created: 2026-05-24
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - source-summary
  - management
  - delegation
raw_state: full
raw_storage: r2
canonical_url: "https://www.oneusefulthing.org/p/management-as-ai-superpower"
---

# Management as AI superpower

## 编译摘要

Ethan Mollick于2026-01-27发表（本地Raw元数据01-28），以创业课堂经验和委托时间模型解释管理技能如何辅助Agent工作。四天课堂多为EMBA学生，使用Claude Code、Google Antigravity等建立原型并研究市场。与过去整学期相比进展约一个数量级为教师主观估计；多数尚非可运营产品，不是上一年匹配组、真实创业成功率、成本或质量实测。个人游戏案例允许自由发挥，另用两次提示测试部署，不能证明一次提示完整交付。

### 委托的可检验条件

原文三变量为H（人工基准）、p（单次达到质量门槛概率）、A（请求、等待及评估时间）。管理技能可能改善任务说明、反馈及检查效率；领域知识仍重要。PRD、shot list、design intent、Five Paragraph Orders及咨询scope提供不同规格范例，作者归纳目的、授权、完成标准、交付物、中间产物及自检。并非文档越多越好，也不意味着所有编程任务可二元验收。

交叉核[GDPval v1](https://arxiv.org/html/2510.04374v1) A.2.1 L319–366，220 gold任务的专家完成时间均值404分钟（复核自报），专家评分时间109分钟（监测首次比较）；不是统一1h复核。初版用模型胜率作为质量代理，计算一次尝试及人工兜底、重复采样及人工兜底的期望时间/成本，Table 2 GPT-5胜率39%，仅采样速度90x、成本474x；一次+兜底1.12x/1.18x，理论无限重试1.39x/1.63x。未计人类交付物审查、不合格或灾难性错误损失，不是观测到的真实工作流加速。

[OpenAI 2025-12-11发布表](https://openai.com/index/introducing-gpt-5-2/) L125–128、263–269、335：Thinking/Pro胜或平70.9%/74.1%（简单平均72.5%，原文约72%），明确胜出49.8%/60.0%，强制分胜负61.0%/67.6%。评审偏好不是绝对达标率，不能与初版Table 2胜率直接混算。Mollick用7h、72%、约1h审查及提示时间估计一次尝试节省约3h，图注GPT-5.2为投影，不是实测。若假设p准确且失败均被识别、失败后重做H，节省为pH-A；迭代模型及适用条件见[[Model-Manager]]。不能将上述比例直接用于企业任务定价、人员替代或委托权限。

## 回核与对标

2026-11-29完整回读本地Raw及[原文](https://www.oneusefulthing.org/p/management-as-ai-superpower) L16–59，核GDPval v1原附录与GPT-5.2发布表。保留历史日期差异。未复算逐题数据、检查课堂项目或核游戏实际运行及产品成效。medium/mixed限明确研究口径与条件推导；课堂案例及普遍管理收益低证据。用真实质量门、失败损失、人工投入及端到端时延比较委托/直接执行；限制重试与授权，检查真实终态。与[[Allocation-Economy]]互为概念参考而非独立因果证明；原始补充待正式晋升。

### 关联概念

- [[Model-Manager]]、[[Decision-Quality]]、[[Allocation-Economy]]
- [[Agentic-Engineering]]、[[Judgment]]、[[Ownership]]
