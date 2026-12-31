---
type: entity
title: Labor-Market-Impact
aliases:
  - 劳动力市场影响
definition: "一个跨来源劳动市场证据节点：整理 AI 对就业、招聘、工资、工作结构和技能形成的不同测量，但不把企业采用、职业暴露、个人使用、headcount/FTE、招聘流量、培训与独立能力压成单一因果效应。"
created: 2026-06-30
updated: 2027-01-01
evidence_level: high
claim_type: mixed
tags:
  - ai-labor
related_entities:
  - "[[AI-Perception-Survey]]"
  - "[[AI-Labor-Bottleneck-Shift]]"
  - "[[Task-Crossover]]"
  - "[[Labor-AI-Empirical-Calibration]]"
source_raw:
  - "[[20261215-anthropic-economic-index-undercurrents]]"
  - "[[20261123-raymond-dillon-ai-assisted-programming-labor-demand]]"
  - "[[20260626-anthropic-economic-index-june-2026-report]]"
  - "[[20260702-ai-layoffs-reversed]]"
  - "[[the-ai-jobs-transition-framework-for-the-eu]]"
  - "[[How to 10x Your Value in the AI Era — Kunal Shah]]"
  - "[[20260727-openai-work-at-the-frontier.pdf]]"
  - "[[20260901-nyfed-businesses-ai-transform-work-not-cut-jobs]]"
  - "[[20260324-atlanta-fed-firm-data-on-ai]]"
  - "[[20260624-prompting-change-denmark-ai-adoption]]"
  - "[[20260305-anthropic-labor-market-impacts-ai]]"
  - "[[20260812-stanford-canaries-coal-mine-ai-employment]]"
  - "[[20260414-nyfed-genai-training-access]]"
  - "[[20260201-how-ai-impacts-skill-formation]]"
  - "[[20260630-ramp-ai-jobs-firm-spending-workforce]]"
  - "[[20260901-dallasfed-ai-automation-job-postings]]"
  - "[[20260428-census-youre-not-hired-ai-early-career]]"
---

# Labor-Market-Impact

## Anthropic Undercurrents：行业生产率上行与整体失业、实际工资未出现对应分化（2026-12）

[[20261215-anthropic-economic-index-undercurrents]]（Labor productivity、Unemployment and pay、What might be ahead for jobs）综合 **63 个美国行业**截至 2026 Q2 劳动生产率、Claude 任务映射的职业/行业 *observed exposure*、CPS 失业工资、个人问卷和大学专业注册。作者报告自 2022-11 高/低暴露行业单位工时产出分别增长 **20% 以上与约 3%**，但高暴露行业历史上就更快，非 AI 因果效应。2025 年以来两组行业间的增速差高于历史基线，作者谨慎估计 AI 对美国劳动生产率年增长额外贡献约 **0.3–1 个百分点**；它是多指标权衡的估计，不是随机实验处理效应。行业高暴露职业相对于低暴露职业**整体失业率差与实际小时工资趋势**未出现相应明显变化，不能说无岗位替代、无招工下降或不存在青年冲击。

原文指出 22–24 岁大学毕业生约占总劳动力 **2%**，职业失业率方法无法直接覆盖首次求职者；计算机类四年制在校人数从 2024 高点降接近 **20%**是专业选择信号，并非经识别的 AI 影响。问卷 Claude **个人订阅用户**认为 AI 能自行完成任务平均从约 **36%→44%**，属于主观判断而非真实替代率。和 [[Labor-AI-Empirical-Calibration]] 所存初级岗位招聘/行政记录、企业裁员与总就业相互补充而非相互否定。经济推断必须写明 outcome、观测单位、时间窗、职业代理暴露及可疑混杂。

> [!warning] 证据身份与边界
> 本页是多机构、多时期、多人口和多 estimand 的综合页，不存在一个“AI 对就业”的统一估计。企业 headcount/FTE、职业 exposure、招聘/离职流量、岗位发布、个人 adoption、培训可得性与无 AI 独立能力分别来自不同来源；它们可以共同构成证据地图，但不能相减、合并成净效应或自动推出统一因果结论。

## 定义

AI 技术对就业、工资、工作结构和劳动力市场动态的影响。Anthropic Economic Index 通过使用数据和调查研究这一影响。

## 关键数据点

- **观察到的暴露度**：Anthropic Claude 使用数据中，某些职业的任务暴露较高；这不是企业采用或自动化比例。
- **报告的暴露度**：Anthropic 调查中的用户自报能力/预期高于部分观察到的使用暴露；自报与遥测不能互换。
- **预期暴露度**：约 9,700 名受访者中，超过 35% 预期 AI 将在 12 个月内完成其大部分工作；这是调查预期，不是实现的就业结果。
- **就业担忧**：页面保留调查中的失业担忧与归因，但不把它们当作实际失业率或 AI 因果效应。
- **性别差异**：Anthropic 使用数据报告女性在 Claude Code/自动化上的使用模式不同；这描述平台样本，不代表所有劳动者。

## 影响机制

- **任务自动化**：AI可自动化部分任务，有时改变整个岗位需求；从任务暴露不能直接推出岗位净变化。
- **任务跨界**：第94轮核OpenAI两份Work at the Frontier原PDF，7月职业专属消息43.5%跨界（全部16.8%）；9月匹配同人月际23.6 vs8.4%、同事3.1 vs2.5%，首次观察次月18.5%。为特定美国Business关联个人账号使用行为，未测实际岗位职责、真实劳动转移、质量、就业或生产率；不能证明时间先后或因果。与职业暴露、实际任务完成及行政就业指标分别记录，详见[[Task-Crossover]]。
- **技能价值变化**：57%的受访者认为 AI 提高了其技能的市场价值。
- **工作重新定义**：AI 可能增强而非取代人类工作。

## 2026 跨层实证校准

第一批 7 个一手来源已编译进 [[Labor-AI-Empirical-Calibration]]。它们显示，“AI 对劳动力市场的影响”至少包含不同的测量层，不能用一个方向性的 headline 统一：

~~~text
firm adoption / firm action
        ×
occupation exposure
        ×
employment stock / hire / separation / FTE
        ×
training availability
        ×
unaided capability
~~~

### 企业层与职业层可以同时出现不同方向

[[20260901-nyfed-businesses-ai-transform-work-not-cut-jobs]] 显示，AI 使用企业可以同时报告少招、多招、裁员与再培训；这些是企业行动占比，不是净人数。

[[20260324-atlanta-fed-firm-data-on-ai]] 的四国企业调查又把过去三年的回溯归因与未来三年的预期分开：过去就业影响 pooled 约 0.00%，未来预期约 -0.68%。这里的 0.00% 仍不是行政工资单意义上的“就业没有变化”。

与此同时，[[20260305-anthropic-labor-market-impacts-ai]] 与 [[20260812-stanford-canaries-coal-mine-ai-employment]] 在职业/早期职业层看到高暴露组的青年 new-work / employment path 相对走弱。

这三类结果不直接互相证伪，因为 estimand 不同：

- 企业总体 stock / action；
- 职业层 exposure；
- 22–25 岁流量或存量路径。

一个企业完全可能扩大总 headcount，同时减少某些高暴露职业或青年入口，并把新增需求转向其他职能或资历层。

### adoption、exposure、actual use 不能互换

- [[20260624-prompting-change-denmark-ai-adoption]] 接近 firm adoption + administrative employment outcomes；
- [[20260305-anthropic-labor-market-impacts-ai]] / [[20260812-stanford-canaries-coal-mine-ai-employment]] 主要是 occupation exposure；
- [[20260414-nyfed-genai-training-access]] 是 worker-reported use / training access。

因此：

~~~text
high occupational exposure
      ≠
firm adopted AI
      ≠
worker actually used AI
~~~

任何跨来源比较都必须保留处理变量的类型和 vintage。

### stock、flow、FTE 不能互换

丹麦 [[20260624-prompting-change-denmark-ai-adoption]] 的结果包括 FTE、hiring、separation；Stanford/ADP 又把 employment stock、hire、separation 分开。它们共同支持一个更严格的读法：

> **“就业减少”必须先问减少的是人数、FTE、招聘流入、岗位发布还是新工作转换率。**

没有同一风险集和同一单位时，不计算综合净效应。

### 当前最小结论

- 企业总体用工影响有限，不能证伪特定职业/年龄组入口压力；
- 青年入口压力，不能直接证明长期技能再生已经恶化；
- 培训供给，不能替代培训完成和无 AI 独立能力结果。

详细字段契约见 [[Labor-AI-Empirical-Calibration]]。

第二批进一步增加了 firm-level spending、posting demand 与 administrative early-career hires 三种连接。[[20260630-ramp-ai-jobs-firm-spending-workforce]] 中high-intensity adopters相对同最终强度较晚采用者的0–24月平均总/初级人数估计为正（非绝对增长或随机因果）；[[20260901-dallasfed-ai-automation-job-postings]] 与 [[20260428-census-youre-not-hired-ai-early-career]] 则在高 exposure 的 occupation / industry-state 层看到 posting 与 22–24 岁 hires/employment 走弱。这个组合强化的不是“AI 同时创造和消灭工作”的泛结论，而是一个更具体的测量边界：**firm stock expansion 与 exposed-entry contraction 可以并存，只有共同 firm × occupation × person key 才能判断它们是否发生在同一组织链上。**

## GitHub Copilot 企业采用：初级高编码岗位招聘收缩（2026-11）

[[20261123-raymond-dillon-ai-assisted-programming-labor-demand]] 提供了比职业 exposure 更接近企业实际采用的准实验：5,414 家既有 GitHub Enterprise 企业，利用 Copilot 上线前已安排的首个合同复审日期作为 adoption timing 的工具变量，连接 GitHub 许可证/CRM 与 Revelio 招聘、离职和 headcount。

- **处理变量**：企业首次持有 Copilot 企业许可证，不是员工逐人实际使用量；对复审诱导提前采用的 compliers 估计局部效应。
- **总体流量**：复审后 12 个月技术招聘 reduced form −0.079 log points（约 −7.6%，p<0.05）；技术离职 +0.029、不显著；技术 headcount −0.016、不显著。季度 Wald Q4 −0.340 log points（约 −29%），95% bootstrap CI [−0.948, 0.088]，较宽且跨 0。
- **异质性**：招聘下降集中在 junior × code-intensive 交集。角色编码强度单独、junior 身份单独都不能解释；交互项显著。Junior SWE 的 Wald 点估计约 −40%，但区间仍跨 0，不能当作精确岗位降幅。
- **构成**：Figure 9 的模型推算显示，junior technical hires 进入 code-intensive roles 的份额由 72% 降至 52%；这是用估计系数构造的反事实，不是直接观察到的 adoption 前后占比。
- **资深招聘**：experienced SWE 数量大体稳定，但新聘者平均潜在经验约 +1.28 年、graduate-degree share +4.69pp，外部招聘约 −14% log，内部填补未显著变化。
- **反事实边界**：Copilot 对 2022–2024 总技术招聘下降的估计贡献为 reduced form 约 10%、Wald compliers 约 19%；“所有 adopters 同等受影响”的 51% 是更强假设下的示意值，不是干净上界。

**证据解释**：这是大企业、早期 Copilot、2023–2025 样本中的 firm-level hiring-flow 结果。它支持“企业入口岗位需求重配”，不等于普遍裁员、总 headcount 同幅下降、青年失业率变化或独立技能退化。识别依赖平行趋势、排除限制、单调性及 no-carryover；Wald 结果仅适用于复审时点诱导采用的企业。

## 版本校准（2026-11-28）

Ramp Table3 的+10.2%/+12%是条件比较估计，前趋势高组有显著点位，初级使用log(1+y)且定义为seniority1–2。丹麦WP223替代历史会议结果的现行解释：约两年−6%、2025末−11%相对趋势FTE，集中<100 FTE，职业暴露比单独年龄交互更明显，非绝对裁员或全民失业率。Stanford 6月累计路径−19%与ADP10月同比（22–25岁高/低暴露−4.2%/−1.3%）不同；教育、预趋势与规格敏感仍需注意。详见 [[Labor-AI-Empirical-Calibration]]。未把共同样本中尚未测量的技能或因果归因补齐。

## 前提与局限性

- Claude遥测只代表平台样本；其余行政、职业档案、企业及个人调查各有选择和测量限制。
- 调查样本偏向知识工作者，可能不具代表性。
- AI 影响的长期趋势尚不明确。

## 关联概念

- [[AI-Perception-Survey]]：提供主观证据。
- [[AI-Labor-Bottleneck-Shift]]：劳动力瓶颈从生产迁移到判断和验证。
- [[AI-Autonomy]]：自主性可能影响劳动力市场结构。
- [[Task-Crossover]]：职业外AI请求及复用的观察指标，可能提示分工变化，未直接测实际劳动转移。
