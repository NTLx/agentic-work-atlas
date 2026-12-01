---
type: source-summary
title: "Anthropic Economic Index report: Cadences"
canonical_url: "https://www.anthropic.com/research/economic-index-june-2026-report"
raw_state: full
source_raw:
  - "[[20260626-anthropic-economic-index-june-2026-report]]"
source_locator: "Anthropic Economic Index 原文：§ Cadences（Figure 1.1–1.4）、§ Artifacts（Figure 2.1–2.6）、§ Perceptions（约 9,700 名受访者；Figure 3.1–3.9）。"
created: 2026-06-30
updated: 2026-11-29
tags:
  - source-summary
  - ai-labor
  - anthropic
evidence_level: high
claim_type: mixed
---

# Anthropic Economic Index report: Cadences

## 编译摘要

2026-11-28 原报告 §Cost tracks the value of work/Figure2.3复核：产物组合解释约44%的工资—Token梯度；不是44%工资，余56%不能归为默会判断。映射职业工资不等于用户工资、产出价值或利润；Token未按模型调整，存在药剂师与统计助理等反例。博客13轮Chat/Cowork与单prompt Claude Code是交互形式差异，不识别判断内化。见 [[Judgment]]。

### 1. 浓缩
- **核心结论1**: Claude 使用模式与外部世界节奏同步——工作日以工作相关查询为主，周末个人查询激增；夜晚与周末工作类对话的任务更偏向高工资职业映射；税务相关查询在报税截止日期前激增。
  - 关键证据: 基于隐私保护遥测数据的每日/每小时分析，显示Chat/Cowork个人对话份额从工作日约35%升至周末略低于50%，不是绝对次数；4月14日税务对话份额约为5月平均日8倍。
- **核心结论2**: Claude 对话的产出高度依赖产品类型（Chat/Cowork vs Claude Code），工作类Chat/Cowork映射职业工资与Token消耗呈正相关（非实际价值测量），Claude Code 比 Chat/Cowork 具有更高的 AI 自主性。
  - 关键证据: 93%的对话产生具体产物；高薪职业对话消耗更多token；Claude Code 在31种产物中的26种上显示更高自主性。
- **核心结论3**: 调查显示，用户预期 AI 能力将显著提升，高自动化用户对 AI 影响更乐观，早期职业者更担忧失业，女性使用模式不同，人们希望 AI 增强工作、自动化苦差事、共享经济收益。
  - 关键证据: 约9,700名受访者中，超过35%预期 AI 将在12个月内完成其大部分工作；自动化用户对薪酬和就业能力的预期更积极。

### 2. 质疑
- **关于"节奏"的质疑**: 数据仅基于 Claude 用户，可能不代表整个劳动力市场；时区推断基于 IP 地址，可能存在误差。
- **关于"产物"的质疑**: 产物分类器可能不完美，特别是对于复杂或模糊的输出；token 成本与价值的关系可能受任务复杂度、模型选择等因素影响。
- **关于"感知"的质疑**: 调查样本偏向计算机和管理职业（占受访者53%），可能不具代表性；自我报告存在偏差，且与观察到的暴露度存在系统性差异。

### 3. 对标
- **跨域关联1**: 使用节奏模式类似其他数字平台（如社交媒体、搜索引擎）的使用模式，反映人类活动的普遍昼夜和周度节律。
- **跨域关联2**: 产物分类方法类似内容分析和工作场所研究，可迁移到其他 AI 工具的使用分析。
- **跨域关联3**: 感知调查结果类似其他技术采纳研究（如云计算、移动设备），显示早期采纳者更乐观，但 AI 的独特之处在于其任务自动化能力引发更广泛的就业担忧。

### 补充回核（2026-11-28）

原报告 Cadences/Perceptions（Figure 1.1–1.4、3.1–3.9及脚注）：职业工资为任务映射而非用户真实工资/职业，加班或因果未识别。匹配调查样本约9700，5月中旬至6月初每人随机最多20会话、排除少于5次者；计算机与管理职业共53%，女性12%。自报、观察、理论暴露度分母及对象不同，分档中点影响斜率。68%自报学习更多、57%技能价值提高；自报学习随自动化占比大致平坦，不能排除独立能力退化。性别相关差异控制职业后仍在该样本存在，但非性别因果或代表性总体。原报告已核销，本轮同步纠偏不重复计数；未取得底层数据/复算。

### 自主性回核补充（2026-11-29）

回读原文L131–141、脚注8/11/12：2026-04-10至06-10 Chat/Cowork及Claude Code样本，26/31图示产物更高不等于全部类别，整体+0.37点（约2/3同类任务内委托、1/3产物组合）；脚本+0.53点，Sonnet同模型+0.26点；数据/表格Chat/Cowork 3.09对Code 2.74（约70%由任务组合解释）。Chat/Cowork按产物聚合平均自主性与Token中位数r=.68，不是逐任务成本因果。分类分数不等于运行权限、能力或可靠性，观察性比较不能证明产品比模型重要。既核来源不重计，见[[AI-Autonomy]]。

### 关联概念
- [[AI-Use-Rhythm]]
- [[AI-Artifact-Classification]]
- [[AI-Autonomy]]
- [[AI-Perception-Survey]]
- [[Labor-Market-Impact]]

## 原文恢复（2026-12-01）

由历史 Git 提交 `baf850ec05d0beca99132855f5b2928455cb0090^` 恢复既有 Raw；正文 SHA-256 与原 Registry 一致（`8058fa61279bdeb19279056a577cbb2ffd863c46f88be62bfb162582828c10cc`）。历史未恢复说明保留为当时状态；本次不改变编译判断。
