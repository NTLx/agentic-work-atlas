---
type: entity
title: Signal Problem in Hiring
aliases:
  - Signal Problem in Hiring
  - 招聘信号问题
  - Interview Signal Problem
definition: "在有限、可能有偏的观测下预测未来岗位表现的招聘测量问题"
created: 2026-05-31
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - hiring
  - software-engineering
  - decision-making
related_entities:
  - "[[Campfire-Hiring]]"
  - "[[Steve-Yegge]]"
  - "[[Decision-Quality]]"
source_raw:
  - "[[20260529-last-technical-interview]]"
  - "[[20260810-the-playbook-for-building-high-talent]]"
---

# Signal Problem in Hiring（招聘信号问题）

> [!definition] 定义
> **Signal Problem in Hiring** 指候选人可观察信号与未来岗位表现之间的测量差距。Yegge 以短时技术面试为例提出误录与误拒风险，但没有报告两类错误的总体发生率。应分别检查评分者一致性、预测效度、候选池覆盖和评估成本。

## 信号链条断裂

Yegge 识别了招聘信号链条中的四个断裂点：

| 信号来源 | 问题 | 现状 |
|---------|------|------|
| 简历 | 信噪比差 | AI 写作进一步恶化 |
| 电话筛选 | 作者认为比简历信息丰富 | 纯音频技术筛选被视频形式替代，不等于筛选无效 |
| 现场面试 | "和真实工作出了名的不像" | 仍是主流 |
| 离线评估 | 无法直接观察产出过程 | 未披露的 AI 帮助可能改变所测能力；若岗位允许 AI，则应明确条件 |

## 既有治理机制与案例

Yegge 将以下机制解释为对面试质量的补充控制，并未比较其实际净效果：

- **Amazon Bar Raiser**：专门角色来保证招聘质量——存在本身就说明"你不能信任面试团队"
- **Microsoft As-Appropriate**：类似机制
- **Google Hiring Committee**：匿名审查面试包——据作者回忆，约15人的当地委员会对匿名历史材料作重新判断，拒绝约2/3，后来得知是成员自己的旧材料

Yegge 认为短时面试模式长期未根本改变；这是作者判断，不是系统性历史普查。

## 关键数据点

- Google 重评个案约2/3否决；选中的是已入职人员的历史材料，非代表性候选样本，不能估计总体误拒率或预测效度。
- Amazon 和 Microsoft 分别设立 Bar Raiser 和 As-Appropriate 角色来弥补面试团队的判断缺陷
- AI 生成内容及代做风险是作者观察，未报告误差变化量；公开允许的辅助与隐瞒代做是不同测试条件。

## 另一视角：Funnel of Doom 与 Work Sample（Adam Ward，2026-08）

Ward 的候选池策略把岗位需求定义、人才映射与持续触达前置。100人/20人和50人是说明性例子，非实测分布；非回复不等于高绩效，预先映射也可能遗漏非典型人才。须比较覆盖、转化、岗位表现和总成本。

Ward 描述部分岗位采用较长现场项目，同时让候选人观察团队；主持人转述 Michael Truell 的试用取消案例，Ward 确认决策信心下降后恢复（45:24、49:35–50:41）。没有实际录用后表现、误拒率或对照数据，不能证明预测效度最高或必须取代结构化面试。

## 前提与局限性

- Yegge 的分析基于美国大型科技公司（Google、Amazon、Microsoft）的经验，可能不适用于初创公司或非科技行业
- "信号问题"的严重程度取决于岗位类型——对于高度标准化的角色（如前端开发），面试信号可能比 Yegge 描述的更强
- 结构化面试与非结构化面谈、白板题及真实工作样本并非同类；旧版0.51没有明确口径与出处，撤回精确值。比较应依据岗位相关性、评分标准、独立评分、入职后表现、候选人负担及选择偏差。

## 关联概念

- [[Campfire-Hiring]] — 候选解决方案，需比较净效用
- [[Steve-Yegge]] — 问题识别者
- [[Decision-Quality]] — 更广泛的决策质量问题：如何在有限信息下做出高质量决策
