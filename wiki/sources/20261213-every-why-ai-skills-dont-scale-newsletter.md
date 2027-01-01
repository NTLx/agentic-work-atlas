---
type: source-summary
title: "Why Your AI Skills Don't Scale"
canonical_url: "https://every.to/context-window/why-your-ai-skills-don-t-scale-63b77ffd-fc87-4eaf-bff1-c4e2da94f490"
author: "Grant Harvey (Every / Context Window)"
published: 2026-12-13
created: 2026-12-31
updated: 2026-12-31
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - agent-skills
  - enterprise-ai
  - ai-deployment
source_locator:
  - "开篇 / Knowledge base：专题是 Every 多栏目通讯中的一项"
  - "Protocols / Teach your agent to learn from its mistakes：复盘→报告→获批一条规则"
  - "Vibe Check：模型主观评价，不构成独立实测基准"
  - "Knowledge base / The Secrets to Getting Your Company to Adopt AI：转介 Natalia Quintero 的独立长文"
  - "The Every Podcast / New in Monologue / Log on / Alignment：并列资讯与产品动态"
---

# Every《Why Your AI Skills Don't Scale》：传播型通讯与组织技能扩展的证据边界

## 首先澄清来源身份

用户给定的是 Grant Harvey 在 Every **Context Window** 发表的 [Why Your AI Skills Don't Scale](https://every.to/context-window/why-your-ai-skills-don-t-scale-63b77ffd-fc87-4eaf-bff1-c4e2da94f490)，页面显示 **2026-12-13 发表、2026-12-31 更新**。这篇正文不是标题所暗示的一篇仅论证 Skill 扩展的长篇实验论文，而是一份同时包含 **Protocols、Vibe Check、Knowledge base、Every Podcast、Monologue、Log on、Alignment** 的多栏目通讯。其封面讨论 Skills 无法规模化，但具体方法与数字**归属于被它推荐和链接的另篇文章及不同作者**。本次 R2 私有保存的是**这一份通讯的全部可访问正文章节**，并非任何被引用文章的复制；未获得登录后的互动/隐藏材料。

通讯推荐的独立源为 Natalia Quintero 的 [The Secrets to Getting Your Company to Adopt AI](https://every.to/p/the-secrets-to-getting-your-company-to-adopt-ai)（页面 **2026-12-07**；广告赞助提及 Jira），本轮为核对叙述实际阅读了该网页可访问文字，**不将它当成用户授权另外归档的独立 Raw**。作者、文章类型、数字出处和厂商/服务商利益关系须分别标识，不能将 Natalia 的三步主张冒充 Grant 的原始研究。

## 原通讯中真正具有独立价值的内容（Protocols）

Grant 将 [Arielle Shipper 研讨课](https://every.to/events/workshop-2026-12-11-64412136)介绍为一个**人与 Agent 的渐进改进循环**：①让 Agent 按过去会话评估个人 AI 使用行为并举例；②按周生成对照报告，识别行为变化与下一个尝试；③把某次**已观察到的错误**归纳成**一条短规则候选**，通过审批才保存成 Skill/指令。文中“付款业务从逐步人工指挥，到 Agent 核验费率和草拟邮件、人类签字”是讲师经验，不是无人工审核的自动转账系统；不可把“付款草稿”误写为“系统已付款”。

这与 [[Skill-Internalization]]、[[Skills-as-Products]] 的成熟路径吻合：错误观察、复盘提炼、候选规则、验证可复用、**人工授权/回归**才进入共享环境。每周检查是讲师选择的反馈节奏，并非强制所有 Agent 必须建持续自我修改任务。若相同错误可用 schema、类型、测试、策略消除，应优先修在可信确定性控制层；单句规则也可能误适配不同业务流程，不能仅凭“改正过一次”自动写成全局 Skill。

## 为什么个人 Skills 不自动转化为组织共享能力（Knowledge base，转介文验证）

通讯摘录 Natalia 对企业 AI adoption 的观点：早期重度用户会在个人账户积累大量 prompt、脚本、工具链与工作流，但未形成**同事能发现、理解、授权使用、实际验收的组织资产**。问题不是 “Skills 数量太少”，而是其他人不知道如何获取，缺少适用任务、可迁移权限、真实业务效果和组织协作。

Natalia 原文提供三个互补动作（是**另篇文章的作者观点**，不是 Grant 自己完成的受控实验）：

1. **优先自动化被多人讨厌、实际重复且产生摩擦的任务**：不用先推广 AI 理念，而让团队看见明确业务收益，减少后续培训阻力。原文引述一名客户跨多国家、**15 人每月约 160 小时的流程**被自动化为“几分钟”；未披露计时方法、实施全成本、回归率、长期维护及事前/事后的人力对照，因此它是**咨询方代表性案例自报**，不是跨企业平均节省效果。
2. **AI evangelist 与 skeptic/制度责任人配对**：用真实工作流体验使原本谨慎的合规/业务负责人了解收益和风险，并共同明确规则/审批/边界；其 hedge fund CCO 工作坊是具名角色、匿名客户的定性叙述。**让合规者参与**不是用赞助或学习工作坊代替合规审批。
3. **共同建设可检索、可移交、可评测的 Skills library**：从个人脚本升级为可被团队理解、使用、维护、继续修正的可授权资源，并提前定义“**good enough**”和例外升级路径。技能库不是“把整个个人终端配置备份”或每个任务复制新 Skill；可以是标准模板、可复用脚本、参考材料、接口连接器和实例案例的组合。

**本库解释**：组织可复用并非靠把私有 prompt 放在 Git 就自动完成，而要让 `discoverability + intended audience + task trigger + data access + owner + version + eval + rollback` 按风险适度到位。对于个人/小团队不要过度工程化；执行系统中可机械检查的规则可用确定性工具/校验器承载，无法编码的经验用最短足够清楚的 Skill 文本提示。

## 其他栏目：实际内容但不当成同一结论证据

- **Vibe Check** 转介 Every 团队对 GPT-6.3 Astra 的主观一周使用评价，称写作、3D/代码检查改善、仍有订阅/价格与创意权衡。这是该团队体验与成本感受，不是模型全行业独立基准，且动态价格不可当作永久事实。
- **Every Podcast** 摘录投资人/基金经理关于 AI 估值的对谈；“AI buildout 约美国 GDP 的 3.5%”为嘉宾估算，不能当作已复算宏观统计，亦不宜据此推断个人投资选择。
- **New in Monologue** 描述 Every 自有产品的问笔记、原文引用、确认修改、会话续接等功能，是产品介绍，非独立用户测试。
- **Log on / Alignment** 是编辑精选链接及短评论，附带 newsletter 产品活动/促销，不能错把外部文章结论作本页独立研究结果。

## 与本库已有知识冲突或互补之处

- [[Skills-as-Products]] 已强调 Owner/版本/依赖/评测与用户角色；新增重点是**从私人库到团队采纳的行为路径**与“good enough”/支持者–怀疑者配对。治理深度应该和真正使用人群、数据权限、影响面匹配，不能为了写“企业 Skill 平台”先造复杂管理系统。
- [[Skill-Internalization]] 的个人技能内化只完成**个体可用**；组织复用还需要被别人发现、在对方权限与系统运行，并取得正向真实效果。
- [[Thin-Harness-Fat-Skills]] 保留职责分层：Skill 表达领域知识/操作方法，Harness 提供全局运行时与权限约束；从个人转组织时身份/机密/审批不允许被“共享 SKILL.md”绕过。
- [[AI-Deployment-Valley-of-Death]]：成功不是内部少数高手创造惊艳 Demo，而是其他团队实际使用、业务流程改善、重复维护工时下降。采用率、成功率、净收益、风险事故率需分别测量。
- [[20261211-amd-moat-cuda-to-rocm-agent-ports]]（另一独立 AMD 原文）展示另一类规模化：工程 Agent 从不同移植项目中抽出可跨项目复发的 GPU 故障模式，**先经过人工审查再进入公共 Skill**；与 Every 的组织共建强调方向相近，但没有跨来源的同一统计实验。

**前提与缺口**：Every 通讯是编辑整理，链接原文是咨询与产品推广背景；未见合规盲测、真实对照组、长期使用采纳率和 Skill 有/无效果对比。已核对 Natalia 源内容，但它不是本轮正式入库的第四篇 Source Summary。标题不应掩盖文章真正是多栏目资讯简报的事实。
