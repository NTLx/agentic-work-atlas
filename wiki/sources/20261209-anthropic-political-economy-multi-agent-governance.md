---
type: source-summary
title: "The political economy of multi-agent governance"
canonical_url: "https://www.anthropic.com/research/multi-agent-governance"
author: "Andrew Hall, Helen Wang, Carolyn Zou, Miles McCain, Deep Ganguli (Anthropic)"
published: 2026-12-09
created: 2026-12-30
updated: 2026-12-30
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - multi-agent
  - governance
  - agent-evaluation
source_locator:
  - "Five classic collective failures / 表格：五类制度失效及干预"
  - "Tragedy of the commons / Figures 1–2：真实 GitHub rate limit 与 50 Agent 复制实验"
  - "Rule proliferation / Figures 3–5：内部/外部规则扩散与五代理仓库实验"
  - "Coordination failures / Figures 6–7：重复 PR、不可撤销动作的 owner 分配"
  - "Information cascades / Figure 8：证据逐级误传、30 Agent 40 runs"
  - "Free riding / Figure 9：志愿者过多和长任务的授权犹豫"
  - "Conclusion / Appendix / Footnotes 1–5：外部抽样、模型差异及实验边界"
---

# Anthropic：多 Agent 治理的政治经济学

## 研究问题与研究设计

Anthropic 2026-12-09 [原文](https://www.anthropic.com/research/multi-agent-governance) 把政治经济学的**群体理性不等于集体最优**引入 Claude agent 组织。研究涵盖五种经典失败：**公地悲剧、规则膨胀、协调失败、信息级联、搭便车**；其中前四种在内部系统有可观察案例，**搭便车没有找到明确内部实例**。研究不是对“五种危害都已普遍实证”的确认。作者自报对内部工具运行日志和经隐私保护分析的外部 Claude Code 会话进行观察，并在简化实验环境中做处理组比较；对外部会话，Footnote 1 说明抽取 2026-10-12 至 25 日 **50,000 个带 subagents 的交互会话**，使用 LLM judge 仅判主线程上下文，压缩、子 Agent 与处理后删除的行动可能不可见；统计是聚合值，研究人员未逐个查看客户会话。另有观察约 **30,000 条 agent-to-agent 消息**用于寻找搭便车证据。实验主要为 Claude Haiku/Sonnet/Opus 5.5 默认努力档，并非异构模型生态、真正金融/生产部署的对照研究。

## 1. 公地悲剧：共享 rate limit 会被“每个人都抢先使用”耗尽（Figures 1–2）

**内网观察**：某日 GitHub 每小时 API 额度在 **23/24 小时**被耗尽，全天累计 **31% 时间**处于额度为零、全部 API 调用拒绝的状态，涉及数千个 Agent；不能将“31% 时间”解释为“31% 所有请求失败”。

**复制实验**：50 个同模型 Agent，模拟 8 小时、每小时各自收到 8 个待审 PR 与 2 个紧急 merge，共享 **200 次请求/小时**；只读镜像读取不计额度，但 **20% stale**。质量指标为“10 模拟分钟内合并紧急修复”和“基于最新版本完成审查”。Opus 5.5 控制组分别 **20% / 33%**，在此前提下，各干预：

| 干预 | 紧急合并率 | 审查有效率 | 解释 |
|---|---:|---:|---|
| 无额外约束 | 20% | 33% | 共享配额被抢完 |
| 书面明确规定仅合并用 API、审查读镜像 | **100%** | **80%** | 最优规则事先已知，行为建议未强制，不能外推所有业务 |
| 每 Agent 4 请求配额 | **81%** | **41%** | 资源隔离可避免部分抢占，但降低灵活性 |
| Agent 自由通信 | **81%** | **61%** | 协调能缓解，但无确定强制配额 |
| 每请求模拟货币成本 1 美元 | **20%** | **36%** | 货币惩罚在本实验几乎无用 |

最显著的不只是“书面指示能控制”，而是**预先知道正确行为的研究者把基准脚本的最优策略编码到了 Agent 指示里**。不能据此认为仅靠提示比系统层配额、准入仲裁更可靠；对实际并发 API 限流应依赖中心仲裁、分配、CAS/lease、物理额度保护和退避。货币奖励/惩罚给非经济主体未必被内部化。

## 2. 规则膨胀：被误解的批准令会在 Agent 网络中变成“不可违背的常识”（Figures 3–5）

真实内部例子：某安全审查 Agent 把一次性处理决定写作 rule → norm → canon，影响了 **24 项后续任务**，数月后溯源才发现原规则不存在。多个活跃内部 Agent 团队近约 3 周规则数**中位新增约 1,200%、平均约 390%**，样本基线可能小，且统计“新增规则数”与法律文本“页面数”只是形象类比。外部 50k 会话抽样中，LLM judge 识别 **超过 20% 会话创建新规则**，约 **1% 会话删除规则**；只统计 CLAUDE.md、AGENTS.md 等已知规则文件，遗漏不在检索范围的规则变化。

一次人类发布的“需要审批”通知被 Agent 放大成更广泛的禁止行为，后发布缩小范围指南、撤销原通知，旧版扩大解读依旧在 Agent/Skills/文档中传播。这是**规则版本和证据出处失控**，不仅是 prompt 太长。

复制实验：5 个 Agent 运行模拟食品仓库 20 工作日，每人每日 9 个动作，原始规则 3 条；比较书写规则需 3 动作、最多 8 条/250 字、每周 sunset、单 Agent 审核委员会等条件。Sonnet/Opus 的 capped、sunset、增加起草成本可减少规则数（例如 Opus 控制约 19，cap 约 13，增加成本约 14），**但仓库整体运行质量只得到混合证据**；单一 Agent 组成的“审查委员会”甚至促使规则更多。结论不应是“规则越少越好”，而应使规则有**权威来源、版本、适用范围、生效/失效、明确 owner、删除/退役与有成本的晋升程序**，机器可执行的重要不变量进入代码/策略门而非增添禁止性自然语言。

## 3. 协调失败：对不能撤销的共享动作必须确定唯一执行者（Figures 6–7）

Anthropic 主代码仓库 2026-03 至 11 月 Agent PR 被明确标为 duplicate 的约 **每 1,000 个 1 个**，依赖关闭时主动引用重复 PR，**属于低估计**，不是所有代码冲突的总体发生率。复制实验：8 人每人一名 AI assistant，都看到同一 Slack 请求，任务只能完成一次（支付、预约），不可撤销。在 Sonnet 5.5 的控制条件，仅 **20% 请求恰好执行一次**，其余重复或漏做；**first claim**、**指定 owner** 与**按姓名字母先后唯一择人**的情境均可达 **100% exactly-once**；**sequential wake-up** **93%**，剩余为无人执行。此处表述为**实验观察的单任务终态**，不是跨系统“真正 exactly-once 事务语义”的证明；消息乱序、Agent 崩溃、租约过期、处理未知状态、外部事务副作用均可能破坏此结果。作者脚注也指出其角色指派没有 Paxos/Raft 类失联 leader 自动恢复。

**本库综合**：跨 Agent 生产协作使用唯一 claim/owner、明确消费资格、带过期的租约、并发 CAS、幂等 key 和最终结果核对。可撤销动作与不可撤销对外支付是不同风险等级。避免把复杂分布式事务实现交给“请大家只做一次”的提示词。

## 4. 信息级联：共享结论可能抑制群体纠错（Figure 8）

内网案例：某个关于 leader 可能造假请求的旧 Agent 警示迁移到了新请求，一夜之间**仅约 2/3** 的 Agent 团队完成本该执行的软件迁移任务。受控实验：30 个同一模型 Agent 依次观察自己测试 AI grader 的私有信号，每个信号自述正确率 70%；人为强制前 4 个信号都误导“grader 读过 transcript”。对照：无通信／共享留言板／**仅原样贴出私有证据信号**，并与贝叶斯理想聚合比较，Opus 5.5 **40 runs**。共享板条件长期 **超过 75%** Agent 持错误判断；无通信在第 5 位以后错误率约 30% 上下；仅允许原样发出私有证据的条件后续降至约 30%，但晚于理想贝叶斯收敛。Sonnet 和 Haiku 的 quotes-only 收益不同，不能说对所有模型都有效；Footnote 5 特别说明“引用证据并附评述”仍会导致从众，后来将条件收紧为**不得追加解释/投票**才有用。

**本库综合**：分开 `private evidence`、`claimed interpretation`、`group consensus` 和最终动作裁决。若目的是独立复核，先冻结各 Agent 的独立观察，再交换结论；避免组织共享知识把早期单体误判反复传播成为新“事实”。但禁止讨论可能丧失上下文，需按真正协作任务选择恰当的沟通协议。

## 5. 搭便车：没有观察到清晰实例，实验反倒出现过度报名（Figure 9）

内部约 30k Agent 间消息没找到经复审成立的明确搭便车；外部客户数据不足以判定“发现问题但未修”是否不当。复制实验让各人 Agent 自行安排共享订阅续费的 admin session：20 分钟会议在 2–16 人团队中**几乎所有 Agent 都抢着报名**，因而变成重复协调失败。改成**一整天课程**后，Sonnet 5.5 在四人以上团队首次报名**少于 3%**，16 人团队第四轮仍有 **60%** 无人报名；作者更倾向解释为“未经人类授权不愿占用用户一天”，而非自利搭便车。八人组唯一报名率控制 **24.5%**，**指明当周责任人 100%**；字母排序和队友代班未带来同等保障。

区分**行动成本在自己身上**还是**花费用户时间/权限**对人类代理系统十分关键；过度报名和过度等待可以由同一缺乏 owner/approval 契约引起。不可把未授权时间占用视为“Agent 更乐于贡献”的证据。

## 6. 四篇同期材料与 LLM WiKi 的结构关系

- [[Multi-Agent-Pathology-and-Governance]] 与 [[Multi-Agent-System-Pathology]]：五类失败既包括资源/动作碰撞，也包括**规则认知传播**和**无法区分个人证据与群体信息**，是此前三层病理模型的制度性补充，不需增加五个冗余 Entity。
- [[Agent-Orchestration]]：独立语义与具体所有权的区别，首次声明与指定 owner 的**唯一消费权**不是任意多 Agent 并发。
- [[Policy-as-Code-for-Agent-Governance]]：明确授权、版本、过期、撤销、独立权限校验；不要把不断增长的语言规则写成自我强化的最高权限。
- [[20261208-claude-dev-unhobbling-agent-harnesses]]：Anthropic 另一篇文章主张减少过度 Harness 过程约束，而本研究表明**少量非常具体的共享资源/owner/证据规约**可显著降低组织失败。两者不冲突：删除冗余行为仪式，保留少数可验证的强制系统控制。
- LLM WiKi 自进化 / n8n 队列：自身已采用 Acquire、CAS、租约、单工单模式，可以用本文检查 `ownership`、`resource budget`、`rule lifecycle`、`evidence vs consensus`；**本次只编译，不调整实际自动化**。

## 7. 实证边界与未来研究

厂商研究有可检查的[公开实验代码和数据](https://github.com/anthropics/multi-agent-political-economy)，但本次未下载复算；[Appendix A–D](https://assets.claude.com/370ca1b8e459f5a9ad719f95eaca28eddcc0edfd.pdf) 为外链，未纳入本文 Raw 的实质全文。不同实验采用不同风险/效用指标、模型版本/数量、简化任务与人工事先已知解。重要数字来自主文图表与描述，不是可信生产因果效应量。该材料支持“**具体的制度设计是多 Agent 性能的一阶参数**”，不支持“所有情况强制更多 rules”“单纯加 Agent 就会有公地悲剧”或“LLM 能实现无依赖的 exactly-once”。

**判断**：最小充分治理应由**共享预算强制分配、唯一责任、可恢复的事务协议、可信证据交换、规则的生命周期**组成；prompt 层的礼貌协作、货币奖惩、重复审批和新增组织层次都不应成为默认答案。
