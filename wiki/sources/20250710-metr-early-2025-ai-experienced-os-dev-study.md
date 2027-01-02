---
type: source-summary
title: "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (with 2026-02-24 Update)"
canonical_url: "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"
canonical_key: "metr-experienced-os-dev-productivity-rct-2025"
promotion_id: "url:https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"
work_id: "wiki_compile:url:https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"
correlation_id: "knowledge-promotion:url:https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"
created: 2026-12-02
updated: 2027-01-02
tags:
  - source-summary
  - ai-agent
  - software-engineering
  - verification
  - agent-evaluation
evidence_level: medium
claim_type: mixed
source_locator:
  - "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ — Methodology, Core Result, Factor Analysis, Discussion, FAQ"
  - "https://metr.org/blog/2026-02-24-uplift-update/ — Wider adoption selection effects, Grouped estimates, Details of the productivity study"
---

# METR 经验丰富开源开发者 AI 生产力随机对照试验（2025-07-10 原研究与 2026-02-24 更新）

本条目将 METR 同一研究线的两篇一手公开报告作为一组证据进行独立组织：
1. **2025-07-10 原研究**：Joel Becker、Nate Rush、Beth Barnes、David Rein，[*Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)（数据采集于 2025 年 2–6 月）。
2. **2026-02-24 研究设计更新**：Joel Becker、Nate Rush、Tom Cunningham、David Rein、Khalid Mahamud，[*We are Changing our Developer Productivity Experiment Design*](https://metr.org/blog/2026-02-24-uplift-update/)（2025 年 8 月起启动的第二轮实验与方法检讨）。

## 一、核心实验数据与口径对比

| 维度 | 2025-07-10 原研究 | 2026-02-24 更新研究 |
|---|---|---|
| **样本规模** | 16 名经验丰富的开源开发者，来自多年维护的大型开源仓库（平均 22k+ stars、1M+ 行代码），共 246 项真实任务 | 57 名经验丰富的开源开发者（中位经验 10 年），横跨 143 个仓库（10 名来自原研究，47 名新招募自更小型/绿地/成熟度较低仓库），800+ 项任务 |
| **随机化与条件** | 任务级随机分配为“允许使用 AI”（主要为 Cursor Pro 搭配 Claude 3.5/3.7 Sonnet）或“禁止使用 AI”；报酬 \$150/小时 | 任务级随机分配为 AI-allowed（含 Claude Code、Codex 等 Agentic 工具）或 AI-disallowed；报酬降至 \$50/小时 |
| **主要测量口径** | 开发者录屏并自报单个任务的**实际实现耗时**（单任务耗时变化百分比） | 同上，任务级实现耗时变化百分比 |
| **核心估计与置信区间** | 允许 AI 条件下耗时**增加 19%**（置信区间 **+2% 至 +39%**；更新文中概称为 ~20% 减速） | **原参与者子集**：-18%（区间 **-38% 至 +9%**）；**新招募参与者**：-4%（区间 **-15% 至 +9%**） |
| **主观预期与体感偏差** | 事前预期提速 24%，事后仍主观认为提速 20%，与实测减速 19% 存在显著落差 | 部分退出或拒绝提交任务的开发者主观认为 AI 带来显著提速，但作者强调自我报告仍高度不可靠 |
| **作者对有效性的判定** | 在该特定场景与早期工具下，减速结果对多种估计量和子集均稳健；但已标注“结果已过时” | **明确判定新实验数据不可靠**，只是真实提速的弱下界信号，决定重新设计实验 |

## 二、2026-02-24 更新为何认为新估计不可靠

2026-02-24 更新并不是“证明 AI 已普遍提速”的定论，而是对**实验内部效度崩塌**的方法论披露：

1. **参与者选择偏差（Recruitment & Retention Bias）**：随着 Claude Code、Codex 等工具普及，越来越多对 AI 抱有高预期的开发者不愿承受 50% 任务禁用 AI 的限制（即使有 \$50/小时报酬），导致样本系统性流失最积极的 AI 采用者。报酬从 \$150/小时降至 \$50/小时进一步放大了该偏差。
2. **任务选择偏差（Task Selection Bias）**：调查显示 **30%–50%** 的开发者主动不提交预期 AI 提速极大的任务，避免被随机分到 AI-disallowed 组后耗费过长人工时间，导致高收益任务被系统性剔除。
3. **不对称完成率与质量差异**：部分开发者在 AI-disallowed 条件下更易放弃任务（有一名开发者未完成任何 AI-disallowed 任务）；同时 AI-allowed 与 AI-disallowed 在主观代码质量、测试与文档投入上存在差异。
4. **并发 Agent 计时失真（Concurrent Timing Distortion）**：使用 Agentic 工具的开发者经常在等待 Agent 运行时切换处理无关任务，导致单任务“实际投入时间”难以准确核算。

因此，更新中的两项分组点估计（-18% 与 -4%）的置信区间均跨越 0（上限均为 +9%），且受上述多重偏差污染，**既不能视为可靠的当前提速幅度，也不能外推至当前所有 Agent 系统或全部软件工程人群**。

## 三、与 Cui 等（2026）任务数量指标的口径区分

在评估软件开发 AI 生产力时，必须严格区分 METR 系列研究与企业现场实验的测量口径（参见 [[20260814-i-remain-a-skeptic]]）：

- **METR（2025/2026）**：测量**单个预定义开源任务的完成耗时**（任务内时间成本）；早期工具在熟悉大型代码库的高质量审查标准下反而导致耗时 +19%，后期随工具演进出现严重选择偏差。
- **Cui 等（2026，DOI: `10.1287/mnsc.2025.00535`）**：三家企业 4,867 名开发者的现场实验，报告**完成任务数量**合并估计增加 26.08%（SE 10.3%）。这是任务吞吐数量口径，不直接等于端到端软件交付价值、代码缺陷率或全生命周期维护成本，且受试人群、年份与任务分布均与 METR 不同，**不可将两类研究效应直接合并或求平均**。

## 四、对既有主题与实体的启示

- **对 [[Evaluation-Integrity|评测完整性]]**：METR 的两期对照说明，“随机对照试验”在真实世界工具普及后同样会遭遇**合规性崩塌与选择偏差**；同时，主观测评（事后自报提速 20%）与客观计时（实测减速 19%）的巨大背离证明自报生产力不能替代受控测量；并发多 Agent 工作流也使传统单任务计时失效。
- **对 [[AI-Labor-Bottleneck-Shift|AI 劳动瓶颈迁移]]**：开发者在高标准熟悉仓库中出现减速，与提示词/上下文准备、审查与返工摩擦直接相关；单次任务生成加快并不自动消除审核与集成瓶颈。
- **对 [[Agentic-Engineering|Agentic Engineering]]**：高熟悉度、强代码库隐性规范与高审查标准的环境对 Agent 提出更高要求；同时，自报体感效率不能作为工程采纳的唯一依据。

## 原文留存与核验说明

- **原文未归档。** 两个独立来源版本分别为 METR 2025-07-10 的原始随机对照研究（研究期 2025-02 至 06；作者 Joel Becker、Nate Rush、Beth Barnes、David Rein）和 2026-02-24 的第二轮实验设计更新。两篇官方页面均显示 METR 版权声明；版权声明本身不决定私有留存权限，但当前没有找到允许本项目私有归档的明确许可或授权。2027-01-02 检查未发现对应 Git Raw、Registry 记录或 Cloudflare R2 对象。本 Summary 仅提供两个官方 URL 与章节定位，不表示原文或摘录已归档。
- 本轮已完整读取上述两篇一手网页正文，核对所有样本量、置信区间、分组估计与方法局限；未对原论文附录原始数据或第三方数据集做重新回归。

## 关联页面

- [[20260814-i-remain-a-skeptic]]（此前已引用 METR 2025/2026 与 Cui 2026 对照）
- [[Evaluation-Integrity]]
- [[AI-Labor-Bottleneck-Shift]]
- [[Agentic-Engineering]]
