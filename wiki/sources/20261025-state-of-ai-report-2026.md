---
type: source-summary
title: "State of AI Report 2026 - FINAL"
canonical_url: "https://www.stateof.ai/State-of-AI-Report-2026.pdf"
raw_state: full
source_raw:
  - "[[20261025-state-of-ai-report-2026]]"
created: 2026-10-25
updated: 2026-12-01
tags:
  - source-summary
  - agentic-engineering
  - ai-industry
evidence_level: medium
claim_type: mixed
---

# State of AI Report 2026 - FINAL

## 编译摘要

### 1. 浓缩
- **Harness 会显著改变同一模型的任务表现，跨模型/Agent 比较必须披露执行 harness 并控制变量**：报告引述实验称，同一模型更换 harness 在 SWE-Bench Mobile 上有 6 倍提升；另一个 3 模型 × 3 harness、100 个 SWE-bench Verified 任务的实验中，GLM-5.1 从 minimal harness 的 52.5% 到 full harness 的 65.5%，该实验中 harness 引起的表现方差是模型方差的 7.8 倍（PDF 第 8 页，印刷页/slide 7，“Same model, better harness = stronger agent”）。这些是报告转述的研究结果，不是 Air Street 自行实验。
- **AI 正进入研究工作的执行环节，但“活动量”不能直接等同于完整研究能力**：报告摘要称 Claude 在 Anthropic 2026年8月原型研发自动化指数中主导（AL4）26%的加权工作，人类仍监督，并强调选择值得做的实验仍是下一前沿（PDF 第 4 页，印刷页/slide 3）；另处称 OpenAI 报告每个人类工作日对应 3.1 agent-workdays，并明确这是活动度量而非等价产出（PDF 第24页/slide 23；第170轮原版复核确认历史slide 41定位错误）。前者的原始口径依赖 Anthropic 的测量，后者是 OpenAI 自报指标。
- **报告用增长、供给约束与未兑现预测并列描绘产业状态，不能把趋势叙事当成确定预测**：例如它列出 OpenAI 与 Anthropic 合计约 1,050 亿美元年化收入运行率，同时在预测部分单列未来 12 个月的九项判断（PDF 第 83–84 页/印刷页 82–83；第 239 页/印刷页 238）。运行率是特定月份的年化截面，不是全年确认收入；报告将预测与已发生事项分开呈现。

### 2. 质疑
- **关于 harness 效应的质疑**：slide 7 借用了多个 benchmark/论文结果；任务集、模型版本、harness 实现和评测时间不同，单个 7.8 倍方差比不能普遍外推。报告本身提出比较时要披露并控制 harness，这也限制了对汇总数字的解释。
- **关于 AI 执行研究工作的质疑**：Anthropic 的“26%”和 OpenAI 的“3.1 agent-workdays”均来自公司披露，计数边界和质量校准未在报告摘要页完整展开；活动、辅助完成或执行环节不等于研究议程选择、可靠发现或可替代的人类工作量。
- **关于收入与产业规模的质疑**：slide 82 的 `40B 美元`（OpenAI，2026-08）与 `65B 美元`（Anthropic，2026-07）是公司 run rate/投资者信函口径；报告同时转述 OpenAI 对 Anthropic 收入口径的异议，以及 Financial Times 对 Anthropic 毛利率口径的说明。slide 83 还提醒广义 AI 收入估计因范围和日期不同而有 `150B` / `229B 美元`差异。不得把这些口径混成已审计收入、利润率或市场份额。
- **关于预测的质疑**：报告回顾 2025 年预测时给出 YES/NO/部分支持等结果（slide 237），并列出 2026 年九项前瞻（slide 238）；这是作者的判断框架与预测，不是事实。预测命中与否受定义、时间截面和可观察性影响。
- **关于来源可靠性与利益关系的质疑**：报告说明其内容由 Nathan Benaich/Air Street Capital 编制，并经 AI labs、创业公司、政策与学术界人士 peer review（PDF 第 3 页/印刷页 2）；作者另披露本人或基金投资/顾问关系覆盖被引用公司，投资组合列于 airstreet.com/portfolio（PDF 第 241 页/印刷页 240）。同行审阅提高可讨论性，但不消除投资激励、选择偏差或被投公司自报口径的限制。

### 3. 对标
- **跨域关联**：把 harness 当成实验中的控制变量，类似工程系统的干预变量与测量仪器；如果不报告工具链、流程和环境，产出差异就不能简单归因于模型本身。这一方法适用于 Agent benchmark、内部生产率评估和 agentic workflow rollout。
- **约束分析**：能力与商业结论分别受 benchmark 覆盖、任务定义、公司披露口径、运行率时间截面、外部算力/能源供给及作者投资关系约束。报告中的观点不等于独立审计结论。

### 证据定位与类型
- **报告作者归纳/判断**：slide 3 的年度摘要、slide 7 的“harness matters”叙事、slide 238 的 2026 预测；属综合叙事/预测，不作为独立观测事实。
- **公司披露**：Anthropic 的模型研发工作占比（slide 3）、OpenAI 的 agent-workdays（PDF 第24页/slide 23）、OpenAI / Anthropic 的运行率（slide 82）。这是被报告转述的当事方披露。
- **二手引用/外部研究**：slide 7 的 benchmark 结果；slide 82 对 Financial Times 的毛利率口径引用；slide 83 对 Exponential View 与 The Economist 行业规模估计的并列转述。需沿报告页脚引用回到原始研究或报道再做投资/决策用途。
- **时间边界**：封面日期 2026-10-08；正文主要分析此前 12 个月，收入数字明确截至 2026 年 7–8 月，2025 预测复盘与未来 12 个月预测各自有单独时间窗。
- **本报告核验结果**：未在此 PDF 中找到“AI 产品毛利率约 52%”或“推理成本占收入约 23%”这两个精确表述；同名旧年份/其他统计口径不能据此视为本版报告的佐证。

## 2026-11-30 定向复核（第164轮历史记录）

原canonical PDF直接获取因40,746,525 bytes超工具上限失败；[Air Street镜像PDF](https://stateofai-pdfs.airstreet.workers.dev/State-of-AI-Report-2026.pdf)可检索到slide 3、7、23、82–83的正文（L60–67、236–240、1063–1068、3352–3402），但页面截图均因大小/缓存失败，文本未覆盖尾部预测和披露页。结合[发布方2026年10月8日发布文](https://press.airstreet.com/p/state-of-ai-2026)核日期及身份，[官方数据页](https://www.stateof.ai/2026-explore/data/agents) L13–35核Harness主张，[官方预测数据页](https://www.stateof.ai/2026-explore/data/predictions)核上年10项预测为2命中/5部分/3未命中及本年9项预测；这是发布方自评，非独立预测审计。原PDF哈希、slide 41原定位、240披露及完整报告未再次核实；保留历史记录和索引身份，不把镜像文本等同于原始字节。

- 原研究待晋升：[Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/html/2605.23950v1) §4.2 Table 2（L144–169）：3个在编码榜单表现接近的模型，3套递增Harness、100个分层SWE-bench Verified任务；每格2次运行、50步预算、120秒单步超时。GLM-5.1 52.5→65.5为13个百分点，另两模型各8.5个百分点；7.80是平均Harness方差18.48与平均模型方差2.37（百分点平方）之比，而非成功率、提速或成本的7.8倍。9个模型对/Harness对比较有6个排名反转。论文预印本未独立复现，组件成组变化不能归因到任一单组件，近似模型与选定Harness的范围影响方差比；不作全行业普适结论。SWE-Bench Mobile六倍的原研究仍未独立回核。
- [Anthropic研发自动化指数](https://www.anthropic.com/institute/measuring-pace-of-ai-development) L38–52、105–118：2026年8月26%为冻结2026年7月任务篮子中AL4加权工作；未测得AL5，超过90%至少AL3。方法每周随机抽各相关部门20%员工，整理约15000任务、542树节点/378叶，按人周任务等分估算权重，不是实际耗时、研究贡献或替代人数。Claude评价依赖内部证据和同家模型；精确人机一致率59%、人人35%、相差不超过一级97%，均不等于真实准确率。固定篮子亦不能直接衡量新增任务或劳动替代。
- [OpenAI研究加速报告](https://openai.com/index/research-acceleration-view-inside-openai/) L59–79、98–109：3.1是2026年8月中旬8小时工作日口径的Agent运行时间与人类劳动之比，不是3.1倍研究产出。实验增加同时受算力增长影响，规划仍占Agent输出token较小比例，复杂任务仍常需人类干预。不可与Anthropic AL4指标直接比较或相加。收入105B系不同月年化运行率相加，且有会计口径争议，不代表同月、已确认或经审计收入。
- 综合裁决：模型与Harness需用配对任务、固定预算、真实验收和成本分布分别比较；研究Agent应分开测投入时长、任务自动化、独立正确性、成果与人类关键判断，避免代理指标混用。新增原研究待按Schema晋升；保持medium/mixed、历史索引/hash。本轮仅补证，未完整复核原报告，不增加核销数。

## 2026-11-30 原版恢复与语义复核（第170轮）

Vercel Sandbox 已从 canonical URL 下载 40,746,525 bytes、244 页 PDF，SHA-256 `93f9a0202726d90446ac4954339ba529e446a88de40e338aeb68db0a0298c739` 与历史 `body_sha256` 完全一致。回核 PDF 第3、4、8、24、42、83–84、238–239、241页的文本定位及关键主张：第24页/slide 23 才是 3.1 agent-workdays 的位置，原文明确只表示活动，不等于研究输出；第42页/slide 41 实际讨论 FrontierSWE 与 MirrorCode 的任务、评估预算和排名差异，不是该指标出处。第8页明确 7.8 倍方差比仅限该实验；第4页的26%为 Anthropic 受监督的被测研发工作，AL4、时间与权重来自前述原始材料。第83–84页确认收入时间截面与不同统计范围；第238–239页分别为上年预测结果表和未来12个月九项预测，第241页确认作者投资/顾问利益披露。原版已恢复并核实摘要范围内关键主张；未逐页审阅全部244页未入摘要的产业内容，也不宣称独立验证全部二手研究。保留medium/mixed及索引身份；前轮新增原研究仍走正式晋升，勿重复编译。

### 关联概念
- [[Agent-Harness]]
- [[Agent-Verification]]
- [[Agentic-Engineering]]

## 原文恢复（2026-12-01）

从[官方 PDF](https://www.stateof.ai/State-of-AI-Report-2026.pdf)重新获取 40,746,525 字节的 244 页报告，原始 PDF SHA-256 `93f9a0202726d90446ac4954339ba529e446a88de40e338aeb68db0a0298c739` 与历史 Registry 一致；发布方[官网](https://www.stateof.ai/)明确标注报告内容采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。保留作者 Nathan Benaich / Air Street Capital、2026-10-08 发布日期、全部可提取文本层、物理页定位及 56 条页面超链接目标，转换后的 Markdown 正文 SHA-256 `65a9e3e4370912051a4788b87317913fe9f707148ec11ce1f8ebc9210ee20262`。图形、图片内文字及图表空间布局不保证完整，视觉证据仍以原 PDF 为准；不复制第三方图片，不重新改写原文或改变历史研究判断。旧 PDF index 登记可从 Git `8e150af1cfcff69447b3ef562c7bc7395b4c39f0` 追溯。本次完成原版文本留存，不代表逐篇独立复核报告所引用研究。

本日另完成上述 Harness 原研究的正式剪藏与深度编译：[[20260507-zhang-harness-aware-agent-evaluation]]。原论文 Table 2 的方差比与排名反转已复算；两者属于同一证据链，不增加独立证据计数。此前「待晋升」为历史记录，当前该项来源已入库；外部队列状态仍以实际工单为准。
