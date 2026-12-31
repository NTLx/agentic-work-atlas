---
type: source-summary
title: "How AI Agents are Transforming Healthcare | Dhruv Parthasarathy, Commure"
canonical_url: "https://lspace.beehiiv.com/podcast/s/latent_space_the_ai_engineer_podcast/how_ai_agents_are_transforming_healthcare_dhruv_parthasarathy_commure"
author: "Latent Space: The AI Engineer Podcast; interviewee Dhruv Parthasarathy, Commure CTO"
published: 2026-12-31
created: 2026-12-31
updated: 2026-12-31
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - AI-deployment
  - enterprise-ai
  - FDE
  - agentic-ai
source_locator:
  - "用户提供完整 Transcript，598 个时间戳段落，0:00–1:26:34；正文 SHA-256 f6002897fc85d1e2448e408400bdbf0edb3f49642f7e585256c36872c423ae31"
  - "0:53–8:51：Athelas 家用血细胞计数、RCM 切入、2023-10 合并 Commure"
  - "9:24–37:27：payer/provider、医保机制、诊所合并、美国医疗成本与独立诊所"
  - "37:44–1:00:25：完整患者进院与 Revenue Cycle 工作流、Claim/ERA/EOB/对账"
  - "1:00:42–1:03:05：70% appeal、约90% portal check、保险方 bot 禁令、优先优化初始申报"
  - "1:04:33–1:09:48：企业合并、管理动作与系统整合"
  - "1:09:48–1:19:53：大型医疗系统购买周期、General Catalyst/Summa、平台/EHR 预测"
  - "1:19:57–1:26:34：AI 加速后的设计责任、原型、generalist 与 Forward Deployed Engineering"
---

# Commure：医疗 Agent 从单点自动化走向端到端业务系统

> [!note] 原文、身份与适用范围
> 这是 [Latent Space 访谈](https://lspace.beehiiv.com/podcast/s/latent_space_the_ai_engineer_podcast/how_ai_agents_are_transforming_healthcare_dhruv_parthasarathy_commure)，受访者是 Commure 联合创始人兼 CTO Dhruv Parthasarathy。**完整英文 Transcript 由用户附件提供**：从 0:00 到 1:26:34，598 个时间戳段落、110,086 字节；与网页逐字稿重建后的 SHA-256 **完全一致**，已私有 R2 归档。保留原英文、不增删断句、不凭推测标注说话人。原网页另有 Show notes，已阅读但**未冒充 Raw 的一部分**；原始音视频未归档。用户浏览器显示 **2026-12-31** 发布，另一个网页抓取呈现 **Dec 30**，可能是时区/展示差异，未将两次发布当成两篇作品。
>
> 下面的行业事实和商业成果大量出自**供应商管理层口述**，属于有直接利益关系的访谈资料，未得到客户财务、payer 合同、临床结果或行政成本审计的独立验证；不把演讲中的比例直接外推全美医疗系统。

## 1. 从血液检测硬件转向医疗经营底座：需求由支付闭环倒逼（0:53–8:51）

Dhruv 回顾创业路径：Athelas 最早借鉴卷积视觉系统，用少量血液制备涂片、图像识别和细胞分类提供 CBC（全血细胞计数），目标包括接受肿瘤化疗等需持续监测中性粒细胞水平的患者。团队称家用设备取得 FDA clearance；访谈没有提供具体获批型号、适应症、临床使用样本与 FDA 文件号，不能由采访替代监管事实核验。

**关键转向不是“图像模型升级成 LLM”**：当团队向医生销售家庭监测设备，需要让服务可开票并获支付；因此先建设自有计费功能，进而发现整个医疗机构的 reimbursement/Revenue Cycle Management（RCM，营收周期管理）存在反复、昂贵、跨机构的协调问题。随后扩展到就诊文书、EHR（电子健康记录）、患者入院接待及支付和增长流程。**用户真正购买的是业务可持续交付与资金回款，不是某个 AI 模型功能**。

Athelas 原服务中型独立医生团体（访谈举例最多约 200 名参与者），Commure 更关注大型企业级健康系统，两者于 **2023 年 10 月**合并（7:39–8:51）；访谈后主持人偶尔把合并时间口误为“2024 年左右”，应以明确的 2023-10 叙述为准。合并经历文化、产品线精简、管理结构和销售/合规能力差异。受访者建议尽快做影响方向的关键决定、建立跨团队信任、制造共同胜利、透明处理组织调整（1:04:42–1:09:48），但并未给出方法前后组织表现的可比数据。

**本库综合**：企业 AI 产品的可扩张性往往取决于是否控制某个价值链闭环及其账本、实际状态、权限和动作回执。先解决一个昂贵的生产瓶颈，再经业务证据扩展边界，比从“有某个新模型”反推需要构建应用更可靠。

## 2. 为什么美国医疗适合 Agent：受益者、付款者和执行者分离（9:24–37:27）

美国多方付款环境下，**patient（接受服务）、provider（交付服务）、payer（保险与付款组织）**可能是三方，医生完成医疗服务并不直接意味着取得合同规定的付款。

访谈讲述的摩擦链：患者是否在计划内（eligibility）、某项医疗服务是否受保障（coverage）、是否需事先授权（prior authorization）、患者自付金额/门槛（copay、coinsurance、deductible）、服务是否正确编码并能提供必要医学记录、由谁受理哪一份 Claim、保险公司何时及如何支付、是否漏付/少付、追回款项与最终银行对账。一个环节错误可能使临床服务虽已交付但收入悬而未决。

诊所独立性下降有两种相互作用的机制：一是独立诊所面临账务、招聘、监管和法律责任，医生产生经营疲劳；二是大型医院网络为降低 **referral leakage（外部转诊流失）** 收购外围门诊，以维持患者整个治疗流程在同一网络内（12:09–16:49）。主持人展示 2012–2024 独立诊所份额约 60%→42% 的图，但访谈未给原始统计方法，不能把它当作本次独立核验的国家普查。

受访者将 CMS/Medicare Fee Schedule 解释为商业定价参考锚，强调私人保险谈判能力、门诊手术中心（ASC）与医院设施费、医保支付和劳动力成本的复杂关系；他对加拿大、欧洲、新加坡“单一付款者体系”的概括比较粗糙，**不能当作所有国家制度的准确分类或跨国成本/效果评估**。声称“约一半个人破产由医疗导致”（35:45）亦缺少本次访谈所依据的年份、因果定义、样本和分母。医疗破产研究对直接医疗欠费、疾病相关误工及其他诱因采用不同定义，不应不加限定转述为 2026 年当下全国事实；受访者还有显著降低行政成本的商业立场。

**可迁移机制**：当付款、决策与执行位于不同主体，协调复杂度远超单一业务前端；Agent 的潜在价值是减少高频、规则复杂、需要证据与回执的交接工作，而不是自动替付款主体做医学必要性裁决。

## 3. 端到端 Workflows：医疗 Agent 最有价值的数据从哪里来（37:27–59:20）

| 工作阶段 | 原始痛点及真实系统动作 | Agent 候选任务与必须保留的控制 |
| --- | --- | --- |
| Intake、scheduling、referrals（37:44–40:59） | 电话咨询、复杂医生排班约束、传真转诊、医生/网络匹配、回访。大型医疗体系在高效接收转诊上具有规模优势。 | 电话/传真提取，患者身份及同意、规则化匹配、推荐可预约时段、创建预约并核验确切记录；急性医疗风险要升级真人，不能只追求线索转化率。 |
| Coverage、eligibility、prior auth（41:00–44:21） | 保险卡过期、member ID 错误、不同子计划对不同服务覆盖不同、授权状态变化。 | 使用**正式 payer/clearinghouse 接口**进行实时合法校验，记录检查时间和保单版本；区分“eligible”“covered”“approved/authorized”“allowed amount”。不把预测视为已获保险确认。 |
| Pre-visit、clinical note、EHR（44:21–48:16） | 医生需要综合病史、检验、影像、电话、历史访问；文书既用于医疗交接也影响结算。Ambient scribe 可以把访谈转为就诊笔记。 | 收集病史并提供可溯源的会诊摘要、生成经过临床核验的草稿；录音需符合隐私和知情同意要求。**模型生成 note ≠ 医师认可病史或正式签署临床文书**。 |
| Coding & charges（48:24–51:25） | 诊疗代码、复杂程度与合同定价会影响合规收入；不同 payer 的组合和要求不同。 | 基于实际服务、合法规则和文书证据辅助编码；医生确认签署。不得为了更高收入上编码、补造医疗必要性或事后篡改病历。 |
| Patient responsibility / collection（51:26–53:25） | 自付比例/余额可能在保险付款后才确定，欠费催收昂贵。 | 解释估算、费用分担和已收款金额；不能把账前估算冒充结算结果，更不能自动采取未经授权的催收动作。 |
| Claims submission（53:26–54:26） | 同名保险公司不同产品的路由规则、工伤赔偿、clearinghouse、必要医疗附件等。 | 验证字段/代码/附件/ payer route，去重并提交，**保存真实返回 ACK / claim ID / rejection**，避免“工具调用成功”冒充保险受理。 |
| Payer adjudication、denial & appeals（54:26–56:32、59:20–1:02:13） | 付款者可能延迟、拒付、部分拒付或需要补文书；需分清有效拒付和系统路由/数据错误。 | 读取 payer 决定、引用患者许可范围内证据、生成申诉并按合法渠道发送；重试要验证副作用和通知状态。 |
| Remittance、bank match、posting（56:42–58:20） | EOB / ERA 指示服务项付款、调整、责任分担；真实汇款还需对账、合约少付检测及 AR 分类。 | 将 Claim、ERA/EOB、实际银行交易进行**可审计核对**，标记付款、调整、未结款与争议；没有汇款就不能自动当成“已付”，不同账务差额需明确 owner。 |

**重要纠偏**：受访者描述健康机构的“first pass rate 在 80 多个百分点”并由此说约 15–20% 初次 Claim 可能被拒绝（43:16–43:33），这是访谈经验性说法，**first-pass acceptance / front-end rejection 与 payer 的真实临床拒付（denial）不是同一事件**，不应将所有首发未通过视为医保拒绝医学必要性。要按首发 clean claim、clearinghouse 接受率、payer adjudication、终局收款分别建立分母和状态。

**结算不变量**：Gross charges、合同调整、各付款主体已到账款、自付责任、核准 write-off、仍未收 AR 必须在同一账本中可对齐；不能把“已发送电子回执”直接算成银行现金，也不能忽略二次/三次保险付款责任。

## 4. Commure 自报的 Agent 覆盖率与“只自动化有用步骤”的战略（58:57–1:03:05）

Dhruv 自报：Commure Agent 已**撰写并发送约 70% 的 insurance appeals**，约 **90% 的进入 payer portal 查询理赔决定/状态的工作**由 Agent 完成，称大部分计费工作由 Agent 处理（1:00:42–1:00:59）。这些是**特定产品/客户内部流程的覆盖率口径**，访谈没有披露请求分母、模型/人工参与程度、错误/申诉成功率、成本或 ROI 的独立审计。**70% appeals 自动撰写与发送 ≠ 70% 上诉获胜**；**90% portal checks ≠ 90% 款项自动收回**。

一个重要反直觉点：付款者一侧也在部署 Agent，语音自动化出现 **Agent vs Agent**；部分保险合同明文**禁止自动语音机器人联系付款端**，若违反可影响合同履行。受访者反而认为“自动拨号追款”常常不值得投入：接线员对付款裁决无权，长期悬置的 Claim 回收预期逐渐变低；更重要的是**初次申报即干净、合法、证据齐全、准确路由**（1:01:00–1:02:13）。对自动化系统，这是从“最大化工具调用次数”转向“最大化 first-pass 可信完成”的优化问题。

**安全与法律边界**：绝不建议伪装人类来绕过保险方 bot 禁令。可用合规 API、清算平台、契约允许的人机协作和经批准的授权通信路径；契约因付款者和地区不同，不能将单个商业采访中的说法推广为所有保险公司统一规则。

**评价框架（本库综合）**：按相同 Claim 类型/医院/保险计划分层比较 `first-pass clean acceptance`、`adjudication denial`、`days in AR`、`net collection rate`、`contract underpayment found/recovered`、`appeal upheld`、`human time`、`privacy incidents`、`cost per collected dollar`；仅在确保医学必要性、患者权益与操作合规前提下追求收益。

## 5. 人工岗位变化：抑制增量招聘，而非立即全部裁员（1:02:20–1:04:32）

访谈称大型医疗系统计费部门能够在不同比例招聘专门 biller 的情况下扩张，就业变化更像**随着业务增长无需同比例扩编**，而非当场取消绝大多数账务员工；部分员工转岗前台、患者保留和获客等活动（1:02:24–1:03:05）。这属 Commure 客户经验，未提供匿名 cohort 或前后对照。应区分 `labor productivity`、`cost deflection`、`headcount avoided`、`workers redeployed`、`net employment`，不凭某个工具覆盖率推断全行业岗位替代人数或患者净效益。

## 6. 收敛到系统底座：Ambient note 是入口，EHR + RCM 才是控制面（46:35–48:16、1:09:48–1:19:53）

Dhruv 判断 **Ambient Scribe** 早期之所以适合独立创业，是其任务边界清晰、医生时间昂贵、用户价值易感知；但单点笔记产品更易被大 EHR 和集成平台吸收，独立新创公司的市场机会下降。此为竞争预测，不是独立数据支持的“所有 scribe startup 已死亡”。下一阶段试图覆盖 pre-visit 准备、医嘱/检验、后续沟通和完整 EHR 工作流，进而将保险资格、临床数据、代码、付款与增长联结为统一系统。

受访者提出购买波次从 **Ambient scribe → Voice/Call Center + referral intake → AI-native billing / RCM → EHR/一体化平台 → growth/retention optimization**（1:09:48–1:19:53）。这是**供给方对企业采购趋势的预测**，不是已公布采购项目或 EHR 市占率的事实。在谈及 Epic 时称大型中心外仍有大量非 Epic 遗留 EHR，并希望未来迁移到 Commure；其中“市场约一半不在 Epic”也没有公开统计口径，不宜作为现实市场份额定论。

平台一体化的价值机制不是多几个 UI 菜单，而是同一业务对象的 `identity, consent, insurance eligibility, encounter, clinical documentation, billing codes, claim status, adjudication, remittance, ledger, audit` 具备可追溯的跨环节身份和权限。**但统一供应商也带来锁定/迁移与安全集中风险**。EHR 接入和更改权取决于医疗机构、支付方、患者和各法域制度，不是“Agent 有了工具就能任意写入”。

## 7. Summa Health：FDE 与高风险现场集成的实际障碍（1:12:34–1:17:41）

访谈称 General Catalyst 相关机构投资并收购俄亥俄州 Summa Health；Commure 在 Summa 部署 Ambient scribing，并承担部分 coding。受访者认为医院管理层愿意更快尝试新技术，让产品/临床用户之间的反馈周期缩短，但仍面临 **Epic 集成复杂度、内部利益相关者批准和临床环境风险**。他特别反对把正在提供关键临床服务的医院称为“随意试错的实验室”（1:14:29–1:15:11）；这是对医疗安全的实质边界。

本库综合：Forward-deployed 进入真实医院必须拥有明确医疗责任、产品风险级别、人员复核、变更审批、数据用途授权、回滚与事故报告，并评估临床影响。**更短反馈周期不是免审批**；投资关系也不能自动转化为独立公平的实验设计或可外推成果。

## 8. AI 使开发更快，也使错误方向的经济损失变大（1:19:57–1:22:09）

Dhruv 用“管理的向量”类比：AI 让个体编码/实现速度和可实现的系统复杂度增加，但团队如果方向错误，也会**更快、更远地做错事**。因此他称 Commure 在**产品设计和技术设计前移更多时间**，利用一天级可交互原型增强对业务方向的信心，并鼓励前端/后端/设计系统的 generalist 式交叉能力。这不等于“先用更长文档取代用户测试”，而是**更便宜的原型减少决策不确定性，最贵的错误转向业务假设/接口/权限/流程选择**。

没有披露按任务可比的设计时长、编码速度、误工或发布质量；“一天构建 MVP”是口述近似，也不证明通过患者隐私、合规或临床验收。应独立记录决策依据、原型检验、生产 Evals 与错误回滚后再给出“AI 提升团队整体生产率”的结论。

## 9. Forward Deployed Engineering：从医院个性化实施回流医疗专用模块（1:22:09–1:26:34）

Commure 受访者称此前已有约三年的 FDE 实践。大型医院管理层知道应提高 AI 生产率，却未必知道落在哪个业务流程；驻场工程师与机构一起界定需求、集成路径、用户及管理问题。选人关注**客户沟通、创业式整体判断、跨职能协作，以及从短期交付抽象到中长期产品能力**。

主要战略不是为每个医院无边界定制并永久维护一堆代码，而是把不同医疗系统重复遇到的 `prior-authorization checks`、`fax referral parsing`、`payer adapters`、`scheduling constraints`、`EHR write/read integration`、`billing validation and audit` 整合为**可组合的医疗领域专用模块**。他引用 Palantir 的大数据时代部署模型，认为 FDE 是技术浪潮从卖基础设施走向实际业务应用的稳定需求，**不是所有企业软件都必须 FDE 驻场**，应同现有 [[Forward-Deployed-AI-Enablement]] 所包含 Linear 不依赖长期 FDE 的反例并看。

**可复用产品回流最低检验（本库综合）**：第一家医院的特殊流程必须先验证其“跨客户共性”，抽象成经多方临床/业务/安全批准的模块后，在第二家不同医院实测是否减少集成工时并保持安全、准确率与客户知识主权；不可把一个客户的 patient data / medical policies 擅自复制到另一客户。

## 10. 对旧 Wiki 知识的结构化增量

- [[Forward-Deployed-AI-Enablement]]、[[Deployment-Product-Flywheel]]：高合规、极多角色、复杂遗留接口的行业有较强现场部署价值；同时买方 EHR/Epic 权限、payer 契约、医学工作流不是所有站点天然可移植的通用模块。将 FDE 的收益定位在**发现真实阻塞→明确安全约束→抽象可验证共性**。
- [[Decision-Centric-Architecture]]：RCM 明确展示“业务决策数据”的价值：不是只有账单事实，必须知道按哪个保险计划/规则版本做授权、谁判断拒付、为什么上诉、资金是否到账，以及在哪个状态真正关闭账户。
- [[Operational-Responsibility]]：高后果患者通知、病历签署、代码变更、保险理赔申诉、财务入账都要区分 Agent action attempted、tool ACK、外部实际终态、授权责任人与异常回滚；不能把“已提交”当“已完成”。
- [[Evaluation-Integrity]]：医疗 Agent 比通用问答更强调**真实系统终态的可核对性**。初次 Claim 被清算系统拒收、保险拒付、付款少付与对账失败是不同错误类；每一类都应有不同分母和结果标签。与 [[20261019-stanford-medical-ai-actual-workflows]] 的“知识问答通过并不证明真实医嘱被执行”同构。
- [[AI-Deployment-Invisible-Costs]]：面对高度分散的 EHR、payer portals、监管和医生习惯，License/Token 成本仅占总交付的一部分；必要的集成、审计、人审与变革管理不应被排除在 ROI 之外。

## 11. 证据缺口、利益关系与跨域不可迁移之处

1. **厂商自报**：70% appeals、90% portal checks、Biller 成本下降、部分临床记事全面使用等均缺少独立审计、分母/样本、患者安全及随访临床质量数据；不等于全行业生产 Agent 成熟度。
2. **法律制度**：采访针对以美国医保、CMS、Payer 为中心的系统，不能照搬中国医保、商保、病案、收费或医生行为规范；欧洲/加拿大医保概括有简化。
3. **伦理与目标冲突**：优化“首发清洁 Claim”和诊所经济收益有价值，但不得诱导编造医学必要性、排斥低收益患者、以提高转化率代替临床分诊或将错误费用追缴给患者。付款者的拒付也可能是合法防滥用行为，不能默认所有 denial 都不合理。
4. **医疗破产和市场统计**：采访中的“约一半破产归因医疗”“独立诊所占比”“Epic 之外约半市场”缺少匹配的一手数据表和当前性，不写成经验证 2026 事实。
5. **原始数据**：本轮已完整核实文字 Transcript，与官网一致，但未接入 Commure 内部 EHR、payer portals、医疗合同、CMS 数据集、临床结果或财务账本进行重算。

**结论**：这篇访谈真正值得沉淀的是**从业务价值链决定 Agent 工作流范围、先优化可确认的首发成功率、让真实付款/病历/患者状态决定完成条件、再把高成本客户实施转成可复用领域模块**。技术进步扩大可实现动作集合，也扩大错误授权和错误业务方向的损失，必须把系统边界与验证放到模型生成能力之前。
