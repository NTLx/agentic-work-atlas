---
type: source-summary
title: "The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers"
canonical_url: "https://doi.org/10.1287/mnsc.2025.00535"
canonical_key: "cui-et-al-three-field-experiments-ai-coding-productivity"
promotion_id: "url:https://doi.org/10.1287/mnsc.2025.00535"
work_id: "wiki_compile:url:https://doi.org/10.1287/mnsc.2025.00535"
correlation_id: "knowledge-promotion:url:https://doi.org/10.1287/mnsc.2025.00535"
created: 2026-12-03
updated: 2027-01-02
tags:
  - source-summary
  - ai-agent
  - software-engineering
  - ai-adoption
  - methodology
evidence_level: medium
claim_type: mixed
source_locator:
  - "https://doi.org/10.1287/mnsc.2025.00535 — Management Science 72(11), 9408–9420；官方页面记录 Published Online 2026-02-27"
  - "https://www.mertdemirer.com/Papers/Demirer_AI_productivity.pdf — 2025 工作论文（§4.2 敏感性估计、§4.3 p.14 质量代理、p.19 经验异质性）"
---

# The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers（Cui 等，2026）

- **作者**：Kevin Zheyuan Cui、Mert Demirer、Sonia Jaffe、Leon Musolff、Sida Peng、Tobias Salz
- **版本区分**：DOI 指向 *Management Science* 版本记录（Published Online 2026-02-27；72(11), 9408–9420）；另行引用作者网站托管的 2025 工作论文 PDF。二者不是同一版本，工作论文中的页码和估计需按该版本理解。
- **工作论文对照**：[Demirer_AI_productivity.pdf](https://www.mertdemirer.com/Papers/Demirer_AI_productivity.pdf)（含敏感性分析、质量代理与异质性细节；正式出版全文与工作论文版本可能存在修订差异，本条目明确区分“正式出版摘要已核验”与“工作论文定位核验”）

## 一、实验设计与估计量（LATE vs. ITT）

三家企业（Microsoft、Accenture 及一家匿名 Fortune 100 公司）在日常业务中开展随机对照现场实验，向随机子集开发者提供 AI 编码助手（智能代码补全），合并样本共 **4,867 名开发者**。

- **处理变量与估计量**：由于并非所有获得权限的开发者都会实际使用工具，研究以**随机分配作为实际采用的工具变量（IV）**，估计的是**依从者局部平均处理效应（LATE）**，而非全员意向治疗效应（ITT）。
- **核心结果（任务数量口径）**：合并三项实验后，使用 AI 工具的开发者**每周完成任务/Pull Request（PR）数量**估计增加 **26.08%**（标准误 **SE = 10.3%**）。
- **敏感性估计（工作论文 §4.2）**：纳入存在数据缺失的第二项 Accenture 实验后，合并 PR 数量估计为 **+21.34%**（SE = 9.92%），commits 增加 15.39%（SE = 9.69%），builds 增加 37.03%（SE = 12.22%）。

## 二、质量代理与经验异质性的统计边界

1. **代码质量代理（工作论文 §4.3，p.14）**：
   - 在 Microsoft 样本中，加权 IV 估计显示 PR 审批率（approval rate）相对基线增加 **9.88%**（SE = 3.28%）——这是**相对基线变化百分比，而非百分点（percentage points）**。
   - 其他多数质量代理指标在统计上**不显著**；Accenture 样本中构建成功率（build success rate）出现下降。因此不能仅凭“PR 数量增加”推导出全面代码质量或端到端交付价值提升。
2. **经验异质性（正式摘要 & 工作论文 p.19）**：
   - 正式摘要指出较低经验开发者的工具采用率与收益点估计较高。
   - 但工作论文 p.19 显示，在首选的加权 IV 设定下，短任期/初级开发者与资深开发者之间的**组间差异通常不具备统计显著性**，尚不足以确立“经验水平是因果调节变量”。

## 三、口径校准与不可合并边界

- **与 [[Input-Output-Outcome]] 分层对照**：每周 PR、commit 与 build 数量属于中间产出/活动吞吐（Output/Activity），不直接等于端到端产品价值、生产缺陷率或全生命周期维护 ROI（Outcome）。
- **与 [[20250710-metr-early-2025-ai-experienced-os-dev-study|METR（2025/2026）]] 不可直接合并**：Cui 等（2026）测量 2022–2023 年企业日常开发中的**每周任务数量（LATE）**；METR 测量 2025–2026 年熟悉大型开源仓库中的**单任务完成耗时**。两者的年份、工具代际、任务分布、受试者熟悉度与统计口径均不同，不可直接求平均或互相否定。
- **不外推边界**：本研究不构成普遍 AI 提速定论，也不能推导长期就业或宏观用工因果效应（参见 [[Labor-AI-Empirical-Calibration]]）。

## 原文留存与核验说明

- **原文未归档。** DOI 版本的官方记录署名 Kevin Zheyuan Cui、Mert Demirer、Sonia Jaffe、Leon Musolff、Sida Peng、Tobias Salz，Published Online 日期为 2026-02-27，页面标注 `Copyright © 2026, INFORMS`；工作论文 PDF 是另一版本，由作者网站托管。[INFORMS 开放获取政策](https://www.informs.org/content/download/425687/4763331/file/Section-13-%20Publications.pdf#page=45)允许作者发布 Author Accepted Manuscript，并对 Version of Record 设有单独许可条件；该政策没有确认本项目可将上述版本私有存入 R2。版权声明本身不等于禁止私有留存，当前也没有找到本项目的明确留存许可或授权。
- 2027-01-02 核验未发现对应 Git Raw、Registry 记录或 Cloudflare R2 对象。Summary 保留 DOI、工作论文 URL 和版本定位，不表示出版全文、工作论文或摘录已归档。摘要中对正式版本只核验了 DOI 页面摘要；工作论文部分数值依据 PDF 检索片段与前置已核验记录整理，未对任一全文逐页重算。

## 关联页面

- [[20260814-i-remain-a-skeptic]]
- [[20250710-metr-early-2025-ai-experienced-os-dev-study]]
- [[Labor-AI-Empirical-Calibration]]
- [[AI-Labor-Bottleneck-Shift]]
- [[Input-Output-Outcome]]
