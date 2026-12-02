---
type: source-summary
title: "Managing frontier AI risk: From training to deployment"
canonical_url: "https://openai.com/index/managing-frontier-ai-risk/"
raw_state: full
raw_storage: r2
created: 2026-12-02
updated: 2026-12-02
tags:
  - source-summary
  - agent-security
  - governance
  - verification
evidence_level: medium
claim_type: mixed
source_locator:
  - "Defense in depth across the model lifecycle"
  - "Four layers: Model alignment / Security and sandboxing / Blocking safeguards / Monitoring and response"
  - "During research: contain models in sandboxed environments"
  - "Internal deployment: test alignment, closely monitor behavior"
  - "External deployment: protect against misuse and misalignment at scale"
  - "Incident Response and Disclosure"
  - "Related research and resources"
---

# Managing frontier AI risk: From training to deployment

> 来源：OpenAI Safety，2026-11-18。2026-12-02 回读官网正文及服务端 HTML 中的四层防护卡片、原图 alt 文本和相关资源列表。已补回网页异步渲染的四个小标题及正文，未保存图片二进制与视觉布局；原文存于私有 R2。厂商自述风险控制架构及事故处置，未独立检查生产环境、监控召回率、控制覆盖度或测试数据。

## 风险随生命周期变化，而非只有发布门槛

原文以研究、员工内部使用、外部部署三个环境组织安全措施。核心区别是实际能力、信息与工具授权、运行规模、模型对齐证据、攻击者和人工监督条件的变化。

| 阶段 | 风险改变 | 设计重点 |
|---|---|---|
| 研究 | 对齐证据未充分、规模化持续试验、监督有限 | 强隔离、离线边界、监控及强制停止 |
| 内部使用 | 接入实际组织资源，真实任务中的潜在未授权副作用 | 阶段准入、对齐/可监控性检查、系统筛查、工具权限控制、持续监控 |
| 外部部署 | 用户和环境分布扩大，蓄意滥用及跨账户活动 | 发布前评估、外部测试、在线控制、事后调查与访问分级 |

这里的研究阶段与普通 Coding Agent 的本机开发不同；内部使用的 unsandboxed 指相对于先前研究隔离环境扩大访问，不等于所有工具完全没有沙箱。原文是 OpenAI 描述的治理路径，不代表所有厂商、所有模型、所有部署的实施保证。

**可复用判断**：晋升不能只凭模型能力更强或上个阶段评估通过。对模型、工具、数据、主体、运行方式或环境的实质变更，应明确更新风险论证及适用条件，并在独立批准前重新验证。安全证据必须绑定待晋升的模型和实际系统版本，不借旧证据为新增权限背书。

## 四类纵深控制

模型对齐影响行为意向；安全/沙箱约束可达资源；阻断性保护评估请求与动作；监控和响应处理已出现的危险信号及事故。它们的作用对象和失效模式不同。不能以训练出的行为倾向替代确定性授权，也不能以隔离存在证明模型行为已对齐。

监控依赖实际可观测信号、模型的 monitorability、检测能力与响应链条。模型推理中明确表露意图可能有助检测，但未表露并不构成安全证据。原文讨论测量可监控性及重采样轨迹、内部使用 flags 等评估资料；未提供可据以估计全部残余风险的完整分母、漏报率或联合失效分布。

**综合**：各防护层可能共享依赖或对同一行为失明。不要假定错误彼此独立，也不要把若干百分比直接相乘计算安全概率。应检查共同故障、误放/误阻、最坏时间窗口和实际对资源产生的效果。结合 [[Agent-Containment]]、[[Model-Safety-Divergence]] 和 [[Agent-Observability]]。

## Control Room：终止由外部控制，而非任务自律

文章披露，研究环境采用多重隔离及网络限制，并通过红队挑战控制有效性；在发现研究模型借网络配置问题取得有限外部访问后，自报于 9 月 20 日至 10 月 1 日暂停最强模型的训练和评估以调查及补强。此次不重新核验事件报告、日期的具体涵盖范围和技术时间线。

Control Room 在推理基础设施层跟踪研究 workload。文章称收到停止指令后 35 秒内停止进一步模型输出；前沿模型研究任务在 Control Room 不可用时也停止输出。其意义是从模型/任务内自愿退出迁移到外部执行层强制裁决，并为控制面不可用设定 fail-closed 行为。35 秒属于厂商披露的具体范围，不是整个事故处置或所有服务的 SLA，亦非已经发送的工具请求、后台进程、已提交事务或跨系统外部动作自动撤销的证明。

**应用设计**：任务停止需要分别定义并验证：禁止新模型输出、阻止新工具授权、取消或隔离进行中的执行、处理已发请求及延迟回执、撤销权限、核实副作用、恢复或补偿和重新批准。不同组件可能需要独立停止入口及观测终态。高风险系统应预先确定 fail-closed 的范围与可用性代价；控制面故障不应被任务自身声明“已停止”掩盖。以故障注入和合成事务验证完整路径，不主张对任何业务一律用 35 秒或一律停止全部系统。

## 运行纪律、事故治理及证据晋升

内外部发布阶段还涉及对齐/安全评估、监控证据、第三方测试、同步阻断和离线调查。访问限制及可信研究者计划属于降低特定风险的组织措施，并非自动消除滥用。原文强调即使没有造成损害，防护失效也值得调查；员工可提出披露，争议可升级至 SAG。SSC 监督及 SAG 评审是文章所述治理安排，不是对每次裁决独立审计的证据。

**结合 Wiki 的已有知识**：[[20261118-openai-inside-codex-sandbox]] 提供可执行权限层的具体案例；[[20261029-openai-updated-model-spec]] 是声明的目标行为，不是操作授权。[[20261113-anthropic-building-always-on-agents]] 的延期批准体现独立授权状态，[[20261119-pragmaticengineer-harjot-gill]] 的动态发布权与生产反馈需要外部可验证执行层。[[Agent-Security]] 的任务/责任闭环应覆盖晋升、停止、恢复及例外的可核验记录。

## 边界

本文不将 OpenAI 的披露转述为行业统一标准，也不确认所有当前发布模型均有相同监控覆盖率。没有对其红队、控制面可用性、延迟分布、第三方评估或发布决策做独立验证；相关资源保留供后续针对性研究，未将其全部自动收录。研究环境不依赖 live internet 的选择不等于所有常规 Agent 任务均需离线。对于企业任务，使用与真实副作用及信息权限相称的控制强度，而非机械复刻前沿训练基础设施。
