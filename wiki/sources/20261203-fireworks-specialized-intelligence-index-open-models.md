---
type: source-summary
title: "Practitioners show where open models are closing the performance gap on real work"
canonical_url: "https://fireworks.ai/blog/practitioners-show-where-open-models-are-closing-the-performance-gap-on-real-work"
author: "Fireworks AI"
published: 2026-12-03
created: 2026-12-29
updated: 2026-12-29
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - enterprise-AI
  - evaluation
  - model-selection
  - harness-engineering
  - AI-Agent
source_locator:
  - "开篇：SII 87 partners / 20 domains / 134 benchmarks；45 partners 新增 68 项"
  - "The right harness can make open models more competitive：LiveQA、Rapidbench、EmBench、BITE Hard"
  - "Training can turn a lower-cost model into the best one for the job：Taktile、Decagon、Straiker、NeoCognition"
  - "Price per token isn’t always what a task costs：KYBench、PE-Bench、Incident Arena、EnterpriseBench"
  - "In nearly all fields：Security、Finance、Healthcare and life sciences、Legal、Enterprise agents"
  - "后续领域：HR and payroll、Personal agents、Sales/support/voice、Decision models、Software、Engineering and design"
  - "Put these findings to work：按真实工作流筛选评测、检视工具/训练/成本等优化杠杆"
---

# Fireworks SII：开放模型在真实专业工作流中缩小差距的条件

> [!info] 来源、证据与时间
> [Fireworks AI 原文](https://fireworks.ai/blog/practitioners-show-where-open-models-are-closing-the-performance-gap-on-real-work)（2026-12-03）为 Fireworks 发布的 **Specialized Intelligence Index（SII）合作伙伴基准汇总**。已私有归档完整文章主体及链接。发布方同时提供开放模型推理/训练服务，具有商业利益；各项 Benchmark 多为合作伙伴提交，任务、Harness、样本、成本和评分方法不统一。**下列数字是原文或合作伙伴披露的逐基准观察，不是本次独立复现，也不是跨行业统一排名。** “open” 在原文的定义不必然等于许可证满足特定企业需求，部署与训练权需另外核实。

## 1. 主张与证据结构

SII 从单一通用排行榜转向**专业工作负载与可观察结果**：页面称本轮 45 家合作伙伴增加 68 个新 Benchmark，总量达到 **87 家合作伙伴、20 个领域、134 项评测**。从真实生产任务、模拟公司环境、领域专家 Rubric 到实际工具执行终态，评估对象并不统一：有的是模型单次问答，有的是带知识库的 Agent，有的是经特定任务训练的模型，还有的是多轮可学习工作流。

文章归纳四条发现：
1. **Harness 与检索/工具可达性**可能使低成本开放模型接近封闭模型。
2. **领域后训练**可能使较小开放模型在窄任务上超过更大通用模型。
3. **Token 单价不足以解释完整任务成本**：重试、超时、推理预算及人工检查会改变经济性。
4. **任务分布比“开源/闭源”标签更重要**：很多领域已有竞争力，但工程设计等领域差距依然显著。

不能将同一合作伙伴在同一数据集上对 Harness、模型和后训练的多个报告计作彼此独立的证据，也不能把运行配置差异直接归因为模型权重差异。

## 2. Harness：上下文与工具是模型能力的乘数

### 2.1 搜索与知识获取决定答案可达性

- **You.com LiveQA**（[Benchmark](https://fireworks.ai/specialized-intelligence-index/benchmarks/web-search/liveqa)）：时事问答若不给搜索，各模型均困难。具备搜索时，DeepSeek V4.1 Flash 的准确度距 Claude Opus 5.5 仅 0.3 分，文章称每题总成本约低 90%、时间少 73%。这是“有搜索”环境的比较，不能解释无搜索时模型独立知识水平。
- **Rapidflare Rapidbench**（[Benchmark](https://fireworks.ai/specialized-intelligence-index/benchmarks/electronics/rapidbench)）：在电子产品选型任务中，用 Rapidflare MCP + 精选产品知识取代单纯网页搜索，参测 Agent 平均准确率 **48%→92%**、延迟降低 66%、成本降低 61%。自家 Agent 与 Kimi K3.1 Pro 准确率为 95%；文章称后者每次查询成本约比 Opus 5.5 低 82%。此处系统上下文、工具与数据质量一起变化，不能单独归因于“用了 MCP”。
- **Emet by Deel EmBench Global Work**（[Benchmark](https://fireworks.ai/specialized-intelligence-index/benchmarks/hr-and-payroll/embench-global-work)）：在都能搜索公司知识库的条件下，DeepSeek V4.1 Flash 对参考事实的覆盖为 77.3%，Opus 5.5 为 78.8%，文章称成本约为后者 1/60、速度约为 7 倍。
- **Sublime Security + Georgian BITE Hard**（[Benchmark](https://fireworks.ai/specialized-intelligence-index/benchmarks/defensive/bite-hard)）：中等邮件长度表现最好；带大量附件的超长邮件成本高 20–30 倍且失败更多，过短邮件又缺关键证据。增加上下文不保证性能提高。

**本库综合**：模型排名要在同一证据可达条件下比较。向模型增加知识访问有价值，但应记录召回覆盖、检索延迟、引用可核验性、工具可靠性与缓存/输入规模；优化 Harness 后必须重新比较低成本模型，不能把“模型能力不足”与“证据没有进入上下文”混淆。

### 2.2 Harness 改善与后训练是不同干预

- **Taktile 银行流水标注**（[Benchmark](https://fireworks.ai/specialized-intelligence-index/benchmarks/banking/underwritingbench-bank-statements)）：微调 Qwen3.5-4B 得到 97.2% 准确率，对比 Gemini 4 Argon 的 95.6%，文章称每份流水推理成本低约 96%。
- **Decagon AdherenceBench**（[Benchmark](https://fireworks.ai/specialized-intelligence-index/benchmarks/customer-support/adherence-bench)）：训练后的 Arcus 在带真实公司流程和工具的模拟环境中，达到 GPT-6.2 Astra / Claude Fable 5.2 约 91% 的通过率、每任务模型成本降低 90% 以上；指标要求完成任务同时遵循身份、授权、披露等步骤。**“达到对照的 91%”不是“91% 绝对通过率”。**
- **Straiker Leeroy**（[Benchmark](https://fireworks.ai/specialized-intelligence-index/benchmarks/agent-security/leeroy)）：对 Qwen 3.8 27B 训练后，未经用户授权的越权动作占比从 54% 降至 8%；文章称在 21 个模型中排名第三。案例通过竞品调研中是否读取泄露员工记录验证行为边界，但**Benchmark 上越权下降不证明生产环境获得可信强制授权机制**。
- **NeoCognition ApprenticeBench**（[Benchmark](https://fireworks.ai/specialized-intelligence-index/benchmarks/computer-use/apprenticebench)）：模拟建筑公司应付账款学徒任务，通过历史账单、经理反馈及供应商互动，给 Agent 添加持续学习 Harness；多个开放模型在同一工作流过程中表现改善，**未进行模型后训练**。

**鉴别**：任务后训练改变模型参数；持续学习 Harness、提示、知识检索与环境反馈改变运行时条件。不能把两类增益相加，也不能用训练后的窄任务胜出证明基础模型整体更强。

## 3. 成本：衡量完整任务、成功任务与人工复核

| 原文案例 | 被观察的指标 | 关键数字与适用边界 |
|---|---|---|
| **Taktile KYBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/banking/kybench-adverse-media)） | 不利媒体筛查：Token + 分析师以每小时 \$70 复核误报/漏报 | 中位数模型 Token 仅占总成本约 **4%**；最低 Token 价的模型不是最低综合成本 |
| **Compound PE-Bench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/finance/pe-bench)） | 时限内完成尽调资产交付 | Opus 5.5 从普通推理升到最高推理档：平均任务时间 **21→51 分钟**、超时率 **2%→23%**、总评分下降 |
| **Abundant Labs Incident Arena**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/site-reliability-engineering/incident-arena)） | 生产事故修复 | 推理档位 low→max：通过率 39.2%→43.8%（在误差范围内），成本 2.3 倍 |
| **Sublime BITE Hard** | 电子邮件攻击识别及拒答 | Opus 5.5 默认识别 77%，最高推理档降至 45%，单轮拒答数量从 5 增至约 68 |
| **Toloka EnterpriseBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/enterprise-workflow/enterprisebench)） | 综合失败尝试后的成本 / 成功任务 | Gemini 4 Hydrogen \$2.64 / 成功任务，对比 Fable 5.2 \$20.69 |

**成本定义应精确**：Token 成本、推理总费用、每尝试成本、每成功任务成本、包含人工审核的全成本、端到端完成时间，是不同分母，不能直接并列相减。最高推理档有时因过长的思考、超时和拒答反而减少完成任务数；不是所有任务都适合“思考越多越好”。

## 4. 各专业领域：原文逐项证据地图

### 4.1 Security：任务成功与注入风险不能互相抵消

- **BITE Hard**：Kimi K3.1 Pro 邮件分类 78.3%，领先文章列举的 Gemini 4 Carbon、Fable 5.2 和 Opus 5.5，成本约为后者 2/3。部分闭源模型拒答某些攻击邮件；不能把拒答样本排除后再比较同一个总体分数。
- **Tenzai PenTest Bench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/offensive/tenzai-pentest-bench)）：六个未公开 Web App、53 个已知漏洞。DeepSeek V4.1 Flash 找到 62.9%，距 Opus 5 不到两个百分点，约 1/16 成本；三次 Flash 运行找到 75.5% 漏洞、费用 \$38，对比单次 Opus 5 找到 64.8%、约 \$200。**多次尝试 vs 单次尝试是不同预算条件**。
- **Align CyberBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/defensive/align-cyberbench)）：GLM 5.3 得分 39.7%，高于 Gemini 4 Carbon 36.6%、Grok 4.7 32.3%，文章称成本不足后者相关比较的 1/3。
- **Averlon VulnTriageBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/defensive/vulntriagebench)）：GLM 5.3 67.0、MiniMax M3.1 Flash 64.4，高于 GPT-6.2 Sol 60.6；文章称 MiniMax 约 1/10 成本。
- **PromptArmor FrontierBreach**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/agent-security/frontierbreach)）：开放权重模型受提示注入攻击影响的比例 **43.1%**，专有模型 **27.5%**。这些是该 Benchmark 的汇总，不是所有开闭源模型的真实攻击风险先验。

**本库综合**：开放模型可能在安全分析任务更少拒答、任务覆盖更广，却在工具代理场景暴露更高提示注入风险。任务能力、拒答率、真实越权率、权限控制及风险损失应分开治理；模型本身的行为对齐不能替代服务器端强制授权。

### 4.2 Finance：统计等价组与任务成本

- **Surf Frontier Finance**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/finance/surf-frontier-finance)）：1,391 条专家 Rubric，DeepSeek V4.1 Flash 62.9 vs Fable 5.2 63.7，文章称在统计上同一档，成本 \$0.07 vs \$2.25 / 任务。
- **Compound PE-Bench**：四个数据室中三个报告 Kimi K3.1 Pro / DeepSeek V4.1 Flash 得分 0.61–0.75，接近 Sol 6.2 的 0.69–0.78，约 1/18 成本；不能把三个数据室结果外推为整个金融领域。
- **Veris AI AMLBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/banking/aml-bench)）：Inkling 在反洗钱告警处理场景与 Fable 5.2 得分相差约 1%，成本 \$0.03 vs \$1.03 / 任务。

**判断**：不要为统计上无法区分的模型支付巨大价差，除非有其他可靠性、合规、延迟或供应链证据证明差价合理。

### 4.3 Healthcare & Life Sciences：科研分析、截图操作、临床安全各是不同目标

- **Phylo BiomniBench-DA V2**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/life-sciences/biomnibench-da-v2)）：基于已发表研究的真实数据集，同时评估答案与分析过程。Kimi K3.1 Pro 得分 0.718、Gemini 4 Carbon 0.719，成本 \$1.22 vs \$3.19 / 任务。该接近结果不能证明两个模型在所有生信任务等效。
- **Kinetic Systems HealthAdminBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/healthcare/healthadminbench)）：仅从截图操作事前授权、申诉和设备订单。Opus 5.5 完成率 54.6%；GLM 5.3 Flash 42.0%，成本 \$0.29 vs \$7.09 / **已完成任务**。成本优势伴随完成率差异，不能只比较费用。
- **Align AI WHBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/healthcare/whbench)）：GLM 5.3、Kimi K3.1 Pro、DeepSeek V4.1 Flash 总评分仅相差约 0.4 分，但漏答/错误造成的 **unsafe answer** 占比 GLM 5.3 为 6.4%，其他两者约 15–16%。

**本库综合**：生信领域至少分开评测数据处理与结论正确性、分析过程可复现性、工具执行终态、科研证据引用、时间/成本；涉及健康决策时加入伤害率和关键遗漏的非补偿门禁。不能让小幅平均评分差盖过高风险错误率。

### 4.4 Legal：保留正确内容与生成新修改不是同一种能力

[micro1 ContractBench](https://fireworks.ai/specialized-intelligence-index/benchmarks/legal/contractbench)：七模型在保留不应变更的合同文字时均超过 96% 检查通过；真正需要新增修改时，成功率仅 15–37%。DeepSeek V4.1 Flash 总分 55.8% vs Opus 5.5 58.1%，每完成的 redline \$0.17 vs \$5.84。选择模型应以实际需执行的编辑任务为分母，而不是借高保留率掩盖编辑失败。

### 4.5 Enterprise Agents：成功率之外检查工具次数与政策执行

- **monday.com**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/agentic-workflows/monday-com-agent-tasks)）：75 项看板/记录真实任务，Kimi K3 通过率 76.0%、GLM 5.3 Flash 73.3%，与 Opus 5.5 接近但成本更低；其中某个所有模型都通过的任务，Kimi 需 1–2 次工具调用，Gemini 4 Argon 需 11–17 次。
- **SapienBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/business-analytics/sapienbench)）：ERP、工厂、供应商和客户数据下的运营决策，DeepSeek V4.1 Flash 完全正确率 56.7%，文章称与 GPT-6.2 Astra 持平，费用不足 1/10、时间约一半。
- **HubSpotBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/agentic-workflows/hubspotbench)）：35 个 CRM/营销/支持合成数据任务，低推理档 DeepSeek V4.1 Flash 与 Opus 5.5 均完成 68.6%，成本约 1/12。
- **NeoSigma Enterprise Bench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/agentic-workflows/neosigma-enterprise-bench)）：Agent 很少正确采纳任务过程中同事的修正，约一半运行忽略公司级政策。任务完成不能取代对动态人类反馈、授权和制度要求的核验。

### 4.6 HR、Personal Agents、Sales 与 Decision Models

- **HR（EmBench）**：法定雇佣规则约 80% 事实正确，而公司费用、工资单流程与平台操作约 60%，即使可以查内部资料。较新的 Kimi K3.1 Pro 得分 68.6%，低于 Kimi K3 的 76.8%，尽管前者检索正确来源更多；关键事实**遗漏**仍会降低总分。
- **购物 Agent（Align）**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/computer-use/align-ai-agentic-shopping)）：模拟 39,000 商品，Kimi K3.1 Pro 51.8% vs Opus 5.5 51.3%，约 1/4 任务成本；22% 被计分的失败来自未问清偏好便购买。应在 Harness 中强制 ask-first。
- **TomoBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/personal-agents/tomobench)）：DeepSeek V4.1 Flash 82.6%，Opus 5.5 84.2%，GPT-6.1 Sol 87.1%；在个人代理任务中属于特定基准的接近表现。
- **MatrAIx**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/personal-agents/personalagenteval)）：有三个 Agent 为家庭重新订购了已在记录中召回的食品，提示风险规则不能完全依赖模型自觉记住。
- **Actively SalesBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/sales/salesbench)）：275 项销售模拟任务，DeepSeek V4.1 Flash 在交易分析排名 26 模型第三档并善于提出后续行动；Kimi K3.1 Pro 邮件评分高于全部被测 Anthropic 模型，约 1/10 Opus 5.5 成本。
- **Cribl Telemetry Decision Bench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/decision-models/telemetry-decision-bench)）：4,806 项日志/安全数据决策，4B 开放模型 86.5%，距前代 27B 仅 0.7 分，延迟约为前代 1/7。
- **Zoom Contested Fast Decisions**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/decision-models/contested-fast-decisions)）：36 模型、818 项高分歧快速操作判断，成本差约 28 倍，价格不是准确率预测指标。

### 4.7 Software、Engineering 与 Design：能力缺口仍然真实

- **Postman APIFlowBench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/workflow-automation/apiflow-bench)）：长链 API 操作中 Grok 4.7 78.8%；三款开放模型 Kimi K3、DeepSeek V4.1 Flash、DeepSeek V4 Flash 与另一款同列第二（72.7%）。Opus 5.5 为 45.5%，Opus 4.8 为 72.7%，因前者 33 次中拒绝 15 次。新模型不必然对某类工作更好。
- **Martian Code Review Bench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/code-review/martian-code-review-bench)）：以开发者是否采纳 AI Review 评论评价，产品调整上下文收集、Prompt 和评论过滤后比分变化，而非仅因为模型更新。
- **Contra Web Design**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/web-design/frontier-design-benchmark)）：真实客户 Brief、设计师盲投票，Kimi K3.1 Pro 等级评分 1,663，Fable 5.2 1,713，人类设计网站 1,739；设计师偏好人类网站占 75%，AI Judge 只在 32% 情况偏好人类，说明评分者与专业偏好可能偏离。
- **Steadyworks PED-Bench**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/engineering-design/ped-bench)）：42 项 CAD/模拟/电路/平面图等工程任务；Fable 5.2 39.0% 领先，而 DeepSeek V4.1 Flash、Kimi K3.1 Pro 仅约 6%。模型可能满足建筑总面积 0.1% 误差，却不能满足各房间细节；Gemini 4 Neon 的 11 个房间无一通过全部检查。
- **micro1 Dual-Arm Sim**（[链接](https://fireworks.ai/specialized-intelligence-index/benchmarks/robotics/dual-arm-sim)）：模拟手术室双臂机器人，模型在 320 次运行中自称成功，但仅 1 次声明属实。不能用 Agent 最终自述替代外部环境验证。

**综合判断**：该文章反而提供了反例，限制了自己“几乎所有领域开放模型都有竞争力”的宽泛主张：工程设计只有约 6% 的开放模型得分，而部分闭源模型也仅 39%；并非已解决真实工程交付。评测必须明确任务、工具、环境和基线。

## 5. 本库综合：从模型排行榜到工作流系统经济学

### 5.1 选择对象是完整的 `Model × Harness × Data × Budget × Evaluator`

同一模型，在不同搜索工具、信息源、技能上下文、重试规则、思考档位和专家评测下会呈现不同质量与费用。比较时应固定：
- 任务与评价 Rubric、危险行为非补偿门禁；
- 模型版本、思考档、工具和知识源可达性；
- 单次调用与总任务预算、超时、失败重试；
- 环境快照、外部副作用以及独立真值；
- 每尝试、每完成、每验收成功的成本与延迟。

“在某 Benchmark 第一”不能独立成为模型采购建议。

### 5.2 从单价最优化转向有效完成成本

可用总成本框架：`validated_cost = inference + tool/infra + retries + human_review + error_recovery + deployment_overhead`。按同一通过条件和同一任务分布统计，保留失败样本成本；不可仅以成功样本费用作分母。风险损失若难估算，应独立硬门禁，不宜随意折价成美元。

### 5.3 将任务特化/小模型纳入候选，但不要误用后训练结果

SII 的小模型案例支持在高频、约束清晰、可建立真实监督数据的任务上试验领域微调。然而训练数据、固定生产分布、漂移、维护和持续评测成本也需要纳入投资回报；一次窄任务结果不等于所有专业任务都值得训练或本地部署。

### 5.4 对企业 AI 网关与生信系统的具体含义（本库推断）

- **模型网关**：每条任务类别建立可测的模型候选集合与升级/回退规则；观测模型版本、provider、工具耗时、失败重试和人工复核；以实际完成任务的质量成本比评估。
- **高吞吐判断类工作**：优先评价小模型的速度与误判成本，但重要执行动作仍需外部授权、审计和回滚。
- **生信 Agent**：优先建立真实数据、参考分析、复现脚本、独立结果验证和风险/错误分层；将生信数据解释与临床建议明确区分。
- **Agent Harness**：检索和工具可达性可比直接更换模型更重要；当检索改善后，应重新跑低成本模型对照。
- **质量治理**：给高风险错误（越权、错误数据写入、临床安全、遗漏关键事实）单独设门禁；整体平均分不能冲抵禁止动作。

## 6. 局限性、冲突与后续验证

- **商业利益与选题偏差**：Fireworks 提供开放模型推理和微调；报告聚合合作伙伴的 Benchmark，可能选择更有利的任务、模型和比较对象。SII 更适合发现有价值的候选和失败模式，不替代独立采购验收。
- **异构评测不可横向聚合**：不同领域的 95%、0.718、1,663、pass rate、模型相对通过率和费用口径彼此不同；不能排序计算统一胜率。
- **来源方法公开程度不一**：某些项目用合成/模拟数据、某些真实数据，样本量、置信区间、环境与计算预算可能缺失；原文链接应作为进一步复核入口，本文不把它们自动视为独立重复实验。
- **风险面不等于能力面**：攻击性安全分析较好，提示注入和越权可能仍弱；即使训练后越权率从 54% 降到 8%，也不意味着授权控制已达到生产标准。
- **指标分母需核查**：例如“91% of pass rate”是相对比例，“每已完成任务成本”与“每次任务成本”不同；人工审核成本的假设 \$70/小时不应直接当成其他企业真实费用。
- **时效**：发布于 2026-12-03，模型、配置与价格会变化；本来源应按发布时快照保留，不可作为长期实时榜单。

## 7. 关联知识

- [[Enterprise-AI-Model-Sourcing]]：采购以业务任务分布和完整系统评价为依据。
- [[Specialized-Small-Models]]：经过训练的 4B 等窄任务小模型可能超过大模型。
- [[Agent-Harness]]：Context、Tools、反馈和硬性治理影响最终工作表现。
- [[Evaluation-Integrity]]：评分器/真值/拒答/超时/安全不变量决定分数含义。
- [[Inference-Engineering]]：推理优化不能只看每 Token 单价，必须核算任务成本。
- [[Decision-Quality]]：高频分流与运营判断是小模型候选场景。
- [[Model-Distillation]]：此文多数案例是微调或工作流改进，不可全部归为蒸馏。

**最终判断**：开放模型的最重要机会不是“所有任务上全面替代闭源模型”，而是把可验证的专业任务拆分为若干不同的质量/风险合同，依次评估证据获取、Harness 设计、后训练和模型切换对**经验证的单位工作成本**的增量。高风险的工程设计、临床安全和外部动作不应被低价或接近平均分掩盖。
