---
type: source-summary
title: "You're (not) Hired: Artificial Intelligence and Early Career Hiring in the Quarterly Workforce Indicators"
source_raw:
  - "[[20260428-census-youre-not-hired-ai-early-career]]"
canonical_url: "https://lehd.ces.census.gov/applications/creat/paper-profile/1415"
raw_state: full
source_locator:
  - "CES-26-27 matched employer-employee administrative data"
  - "ages 22–24 / industry-state AI exposure"
  - "about -12% regression-adjusted employment over 10 quarters; hires primary margin"
created: 2026-09-19
updated: 2026-11-29
tags:
  - source-summary
  - labor-economics
  - ai-adoption
evidence_level: medium
claim_type: mixed
---

# Census CES-26-27: You're (not) Hired

## 编译摘要

### 测量身份

- **单位**：公开QWI的行业×州×年龄组汇总，源自匹配雇主—雇员行政记录；作者未使用保密微数据。
- **青年定义**：22–24 岁。
- **处理变量**：AI exposure。
- **结果**：hires / employment。

### 核心证据

- 高暴露 cells 在 ChatGPT 后出现 immediate、persistent early-career hiring decline。
- hires 是后续 employment decline 的主要调整边际。
- most-exposed quintile 的 regression-adjusted early-career employment 在 10 个季度后约低 12%。
- hiring rate 到 2025 初大体恢复，但部分原因是 employment base 已缩小。

### 不可越过的边界

- exposure 不是 observed firm AI adoption。
- 12% 是特定 exposure design 下的 regression-adjusted relative result。
- administrative employment 没有 training、promotion 或 independent skill outcome。
- 22–24 岁仍不能与所有 entry-level jobs 互换。

### 对标

- 对 [[Labor-AI-Empirical-Calibration]]：行政统计支持青年招聘流量下降的观察，暴露设计的因果归因仍受混杂限制。
- 与 Ramp 的 +12% entry-level headcount 不构成直接矛盾：一个是平台企业 stock，一个是 exposure-based industry-state hires/employment。

## 原文回核（2026-11-29）

回读本地定位Raw、[官方论文页](https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-27.html)及[CES-26-27原PDF](https://www2.census.gov/library/working-papers/2026/adrm/ces/CES-WP-26-27.pdf)，Lee C. Tucker，2026-04；核§2、§4–8相关段及Figure 6/7/11/13截图（PDF零基页13/14/19/22）。工作论文不是Census官方政策结论。以Eloundou GPT-4 beta理论任务暴露为基础，通过2015–19 ACS职业构成映射行业州；五分位按2022全龄就业加权，不是Anthropic观察使用指标。行业聚合丢失职业内部差异。

最高暴露五分位22–24岁就业原始下降约15%，回归调整四季窗口比较约12.4%（截至2025Q2，论文用对数系数近似）；招聘最初约下降9%，最近四季较对应基期约低12.7%，招聘率则因就业基数缩小而接近恢复（Figure 7的招聘数据截至2025Q1）。Figure 11实际减少约15.9万岗位，三个流量通道共同反事实减少约6.7万；仅维持反事实招聘水平则就业约回到104万，较少离职部分抵消下降。该分解依赖流量与构成假设，不等于15.9万AI裁员或全部由AI导致。

三重差分显示相对25–54岁就业及总招聘关系的弱化早于ChatGPT，约从疫情开始；总招聘的即时断点在该规格并不清晰，而扩张企业新增岗位与补缺关系仍有断点证据。远程办公和延后就业为可能混杂；货币政策模型估计至2025Q2相对就业差约3.1%（对数系数-0.031，约为事件研究12.4%估计幅度的四分之一），不能解释主要招聘断点，也不能把其余差额直接归因于AI。作者提出技术不确定性导致延迟招聘与预期未来采用两种解释，尚未区分。未复算QWI、穷尽附录或识别企业实际使用；medium/mixed。保留历史Raw及链接。

## 关联概念

- [[Labor-Market-Impact]]
- [[Labor-AI-Empirical-Calibration]]
- [[Skill-Atrophy-and-Knowledge-Debt]]
