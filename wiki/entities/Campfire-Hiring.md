---
type: entity
title: Campfire Hiring
aliases:
  - Campfire Hiring
  - 篝火式招聘
  - Campfire Model
definition: "用付费短期真实工作替代传统技术面试的招聘模式，通过实际协作而非模拟评估来筛选工程师"
created: 2026-05-31
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - hiring
  - software-engineering
  - work-evolution
related_entities:
  - "[[Signal-Problem-in-Hiring]]"
  - "[[Steve-Yegge]]"
  - "[[Agentic-Engineering]]"
  - "[[AI-Era-Career-Skills]]"
source_raw:
  - "[[20260529-last-technical-interview]]"
  - "[[20260810-the-playbook-for-building-high-talent]]"
---

# Campfire Hiring（篝火式招聘）

> [!definition] 定义
> **Campfire Hiring** 是用付费短期真实工作（几天到几周）替代传统技术面试的招聘模式。核心理念是"停止模拟工作，直接用真实工作来评估"——像篝火旁聚在一起干活，看看彼此合不合适。Yegge 于2026年称旧金山出现此类尝试；未提供普及率。

## 核心机制

Campfire Hiring 试图提高工作相关观测的真实性与双向信息量；真实不等于高预测效度，需比较不同评估工具。

| 维度 | 传统面试 | Campfire Hiring |
|------|---------|----------------|
| 评估方式 | 白板/算法题/系统设计（模拟） | 真实代码库上的真实工作 |
| 信号时长 | 几小时 | 几天到几周 |
| 信号质量 | 依设计、岗位相关性与评分一致性而异 | 直接观测特定任务表现，仍受环境及指导影响 |
| 成本性质 | 评估时间与组织成本 | 可能有可复用产出，也有付费、监督、权限与返工成本 |
| 候选人体验 | 取决于反馈与流程设计 | 可提供候选人可携带的评估记录（设计提案） |

## 双重价值设计

Yegge 提出 Campfire Hiring 的核心设计原则：**让工作计数两次**。

- **对公司**：工作产出是真实的评估信号 + 真实的工程产出
- **对候选人**：无论是否拿到 offer，都获得一份"由你签署的、永久的、可移植的工作表现记录"

利润中心和人才吸引力是待验证的商业假设。应核可用产出价值扣除候选人报酬、导师时间、环境搭建、安全、审查与返工后的净收益；记录可携带性还依赖可信签发、候选人控制、保密及跨组织可解释性。

## 关键数据点

- Yegge 回忆 Geoworks 1992年一批6个月co-op录用3/8；1999年Amazon吸收近30名工程师。团队表现评价来自作者回顾，不是比较研究。
- Amazon 后来 acqui-hire 了这个团队，负责人评价为"他们招过的最强的一批人"
- Google 委员会约2/3否决是已聘员工历史材料重评个案，不能估算整体误拒率。
- Yegge 在 Amazon 参与定义 Bar Raiser 角色的核心小组
- 传统面试"50 年没有本质改变"

## AI 对面试的双重冲击

AI 从两个方向同时瓦解传统面试的信号基础：

1. **简历污染**：AI 写作工具让简历信噪比进一步恶化
2. **评估毒化**：离线编码评估被 AI 作弊摧毁

Yegge 的结论是："传统技术面试将像颅相学（phrenology）一样，变成一个可爱的历史注脚。"

## 相邻实践：Cursor 的 Long Onsite Work Sample（Adam Ward，2026-08）

Cursor 招聘负责人描述的是相邻的工作样本评估实践，而非对完整 Campfire 方案的验证：

- **work sample**：Ward 称其预测力强，但访谈未列研究或效度值。
- **长期 onsite 项目**：Cursor 部分角色用"长时现场真实工作"评估（side-by-side work、围绕餐食、精编见面人选），同时给候选人强烈信号（self-selection 需要真实输入）。
- **取消后恢复案例**：主持人转述 Michael Truell，Ward 确认移除后决策信心下降；未提供实际录用质量指标或对照，不能把信心等同准确率。
- **全员参与的工种分解**：并非人人做 trial——有人做午餐、有人做 greet、有人做项目，"we all have a role to play in recruiting"；把 Campfire 从"一次试用"拆成"组织内分工协作的评估事件"。

部分角色采用一至两日项目、可按岗位及候选人时间调整；访谈未确证其全部为付费生产工作，也未证明实行可移植记录或净利润。与 Geoworks 半年co-op应分别评价。

## 前提与局限性

- **规模化挑战**：Geoworks 案例来自 1990 年代特定历史环境；大规模科技公司每年招聘数千人时，几天的试用期在组织复杂度上可能不可承受
- **高级工程师抗拒**：Yegge 自己承认"高级工程师历史上拒绝临时性角色"，尽管他认为市场变化可能改变这个均衡
- **选择偏差**：试用可用时间、经济条件、在职限制与照护责任影响参与；偏差方向不能预设。应提供合理替代和同一岗位标准，记录拒绝/退出情况。
- **法律与合规**：明确报酬、工作范围、劳动关系、IP及保密义务，按适用法域审查；隔离测试环境、最小权限、避免非必要生产访问。评估应独立于是否产生可出售成果。

## 关联概念

- [[Signal-Problem-in-Hiring]] — Campfire Hiring 解决的核心问题：面试信号差
- [[Steve-Yegge]] — 概念提出者，35 年面试经验
- [[Agentic-Engineering]] — AI 时代工程师角色变化，评估方式需要相应变化
- [[AI-Era-Career-Skills]] — AI 时代工作评估标准的变化
