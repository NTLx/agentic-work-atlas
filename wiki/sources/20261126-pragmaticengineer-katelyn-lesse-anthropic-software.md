---
type: source-summary
title: "How Anthropic builds software in 2026 with Katelyn Lesse"
canonical_url: "https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in"
raw_state: full
raw_storage: r2
created: 2026-12-14
updated: 2026-12-15
tags:
  - source-summary
  - AI
  - agentic-engineering
  - organization
evidence_level: medium
claim_type: mixed
source_locator:
  - "附件 L1–31：节目开场、个人经历及 Stripe 工程文化"
  - "附件 L32–82：平台边界、Messages API、CPU 约束与 Python 单体"
  - "附件 L83–118：Go/Rust 选型、学习与编译期反馈"
  - "附件 L119–144：Great Leap 迁移、Shadow Traffic、隐私、回退与人工诊断"
  - "附件 L145–218：赞助、代码作为文档、AI onboarding、五至六个月迁移与双端约束"
  - "附件 L219–260：Managed Agents 的四项问题、架构重构与项目协调"
  - "附件 L261–313：小团队、Slack 协作、工作单元与持久 Agent"
  - "附件 L314–343：风险分级审核、CI、on-call 分诊及渐进自治"
  - "附件 L344–368：PM 交付、系统 owner 与生产责任"
  - "附件 L369–401：软件工厂、公共/平台/个人提效与持续 Agent 团队"
  - "附件 L402–449：招聘、绩效与工程师身份"
  - "附件 L450–522：复杂任务、基础设施、安全、MHS、结尾与主持人评论"
---

# How Anthropic builds software in 2026：可验证迁移、持久 Agent 与系统责任

> [!info] 来源与边界
> Gergely Orosz 访谈 Katelyn Lesse（Anthropic Claude Platform 工程负责人），The Pragmatic Engineer，2026-11-26，1:49:44。用户提供 522 行完整转录，原始正文 SHA-256 为 085cadabdf60a75ee4eb7096109df2d716a31a9fb2864f35360bfe626b700ef8。网页核对标题、作者、日期、时长；私有 R2 保留附件正文及 sponsor reads，未校订 ASR、添加发言人标签或对齐音频。下文术语采用节目元数据及上下文可识别的标准名称（Anthropic、Claude、Claude Code、Managed Agents），不改变 Raw。定位为原附件行号，不计归档 YAML。
>
> 证据等级 medium：负责人访谈提供生产实践的一手叙述，未取得内部代码、性能测量、事故记录或独立对照；主持人的引导、总结及广告主张与受访者实际表述区分。

## 1. 平台边界与 CPU 瓶颈：技术选型由系统约束决定

L32–82：Claude Platform 位于模型推理与产品/外部开发者之间；负责公开 API、基础产品服务及应用基础设施。受访者称 Claude 每个输出 token 都经过 Messages API；请求经认证、授权后进入多区域多云 CPU 服务，处理 tokenization、计费、安全检查，再与推理层交互并流式返回。部分请求可持续约一小时。无状态 API 的对话历史需要传回，长连接与反复传输产生不同于典型交易 API 的挑战。不能据此还原未披露的真实网络拓扑或认定所有内部调用都具有同一语义。

早期 Python 单体源于研究团队与少量产品工程师的共同语言，降低从研究到产品的协作成本；它并非天然错误的决策。随着请求量激增，原单区域 CPU 容量成为实际问题；团队先扩区域、路由并寻求基础设施与局部效率改善，跨区又产生网络带宽约束。最终考虑更大范围的 Rust 改造。Super Bowl 广告用于说明应用访问会传导到共同 API 层；不据此估计流量规模或 CPU 短缺因果。

L83–118：先前新服务采用 Go 作为运行效率与开发者体验的折中；随着模型更善于编写、解释 Rust，团队不再需要同等规模的语言专家和预先培训。受访者约 75%/25% 是对实现由模型承担和工程师主动理解的口头比例，不是时间测量。其在 Stripe 由 Java 回到 Ruby 的案例说明以往迁移成本可能压倒效率收益。代码生成和学习成本下降使运行效率、类型约束、可靠性更有权重，但不使语言、生态、依赖、安全、调试及维护成本消失。

**综合**：AI 改变技术选型成本函数而非消灭约束。选择语言需同时比较实际负载的 CPU、内存、尾延迟、吞吐、工程与维护成本，以及模型/团队是否能有效验证和诊断。不由 Anthropic 迁移推断 Rust 对一切系统优越或 Python 不适合生产。Rust 安全子集及编译器可约束特定内存安全/所有权问题，不能保证业务逻辑、协议、性能、资源耗尽、授权或 unsafe/FFI 边界正确；编译通过是局部 oracle。参见 [[Verifiability]]、[[Agent-Harness]]。

## 2. Great Leap Migration：重写范围与发布风险解耦

L119–144、205–218：最初尝试逐块切出重写；随后工程师提出并行构建整体 Rust 版本。用薄 Python front door 将请求交给原系统，同时走 Rust shadow path，逐日定位差异并降低差异率。因不读取客户 prompt/completion，比较重点是推理入口之前的行为及返回 token counts；受访者称达到接近完美后逐步 rollout，错误时可回退 Python，最后去掉 front door。访谈未给具体差异率、覆盖、回退比例或新旧性能数字。补充核验：同项目官方工程报告 [[20261125-anthropic-migrating-api-to-rust]]（Fig. 5–9、15）明确只调用模型一次并 replay 同一输出，逐阶段精确比较输入输出而非仅 token counts；Fig. 6 生产输入匹配由约 24% 至约 99.6%（比较对象变化、六日排除，回复另比），Fig. 15 单区域每请求 CPU 约下降 70%、全生产每请求 memory 降幅超过 80%、Claude Code 客户请求 median TTFT 约下降 20%。这些口径不同，均为同项目厂商自报，不是独立复现或总成本指标。详见官方报告的三重验证循环及局限。

此举不是一次性将未验证的新系统推到生产：实现可以大跨度并行，交付仍经影子验证与渐进切换。既有系统提供可观测参考，但参考也可能含历史缺陷；token count 相同不是语义相同，更不是形式化等价。随机模型输出不应被简单当作字节级等价 oracle。验证设计要按鉴权、计费、错误、流式协议、幂等性、限流、时序和安全不变量选择比较维度。

**隐私与副作用（本库工程推论）**：真实流量 shadow 需要数据处理授权、边界一致、禁止重复扣费/写入/外部调用、去标识诊断、保留期及访问控制；不能为了调试读取无权访问的客户内容。用合成边界样本、独立测试、契约比较、聚合差异、受控回放及生产指标互补。回退可能触发重复操作或长连接语义变化，需验证请求级回退条件、重试/幂等及状态兼容；不能凭访谈断言这些机制均已实现。

受访者估计约 80% agent PR 不逐行深读，约 20% 在问题定位时深入实现；不是自动合并率、缺陷率或免审比例。五至六个月是含前期探索的小核心团队与其他团队协作的项目量级；并非对照实验，更不是所有代码均由 Agent 独立完成。旧系统继续开发，曾因 beta 转 GA 导致 shadow diff 激增。随后加 lint/static analysis 要求新增功能同时实现 Python 和 Rust 版本，并缩短双端维护窗口。这体现可机器约束的一致性控制高于口头协调。仍需对照真实变更的语义和边界。

**可复用迁移契约**：固定目标/基准与必须保持的不变量；隔离新旧路径；独立比较及异常归因；管控新增功能漂移；按风险和真实观测扩大流量；保留受控回退，满足退役标准后移除临时双写/双维护。重写或增量迁移需按成本与可验证性比较，不以 Great Leap 名称替代工程判断。参见 [[Software-Factory]]、[[Verifiable-Agent-Engineering]]。

## 3. Managed Agents：持久控制、会话、临时计算与凭据分离

L219–260：团队从 Messages API 扩展至 agent/session 高阶 API，为外部客户与 Claude Code 云端体验共用底层架构。初始方案按请求启动 sandbox 并在其中运行 Claude Code/harness，早期 beta 暴露四个问题：sandbox 死亡导致 Agent 工作丢失；启动 sandbox 与 harness 增加首 token 延迟；工具凭据进入模型可访问环境；每次运行都需维持 CPU。团队选择重构而非逐项打补丁。

| 职责 | 新方案（受访者描述） | 设计意图 |
|---|---|---|
| Harness | durable server 运行控制循环 | 生命周期不随单个 sandbox 死亡而终止 |
| Session state | 独立会话存储 | 持久任务状态，支持恢复 |
| Execution | 需要执行时才创建 sandbox | 不为纯模型交互维持完整计算环境 |
| Credentials | 单独 vault + 出站代理注入 | 凭据无需进入 sandbox |
| Inference | durable server 直接走 Messages API | 不等待 sandbox 启动才开始模型交互 |

受访者称新系统平均约用原方案三分之一 CPU；首 token 额外延迟很小。未提供测量时间、工作负载、分母、CPU 绝对值、内存/其他服务成本或故障统计；不是固定 3x 性能、成本降幅或普遍可靠性保证。Managed Agents 项目量级也约五至六个月（含重构），与 Rust API 迁移是两个项目，选用 Go 的时间在 Rust 改造之前，不矛盾。

**综合**：逻辑上分离 agent lifetime、session state、execution lease、credential lifetime；执行环境可以替换而不丢失任务控制权。持久 server 本身需要故障恢复、检查点、事件顺序、租约、取消、重放及外部效果去重；不能把持久存储等同于 exactly-once。代理保管凭据降低 secret 暴露，但不自动防止 Agent 滥用合法授权、间接外传或 prompt injection。须约束工具身份、目标、scope、参数、副作用、有效期、配额、审计和撤销，未知结果先对账而非盲目重试。不是强制四个独立服务；根据故障域、权限边界、负载选择最小部署形态。参见 [[Agent-Harness]]、[[Agent-Containment]]、[[Long-Lived-Credential-Risk]]。

## 4. 从逐 PR 人工审核转向风险分流

L261–325：团队保持约 5–10 人小组，工作单元从孤立 PR 上移到端到端项目。人与 Claude 讨论目标与计划、发起工作；Agent 可分解后续任务，在 Slack 更新、提出依赖或请求协助。持久 Agent 处理机械化任务，如 SDK 版本更新、CI 红灯诊断。并非所有 Agent 都有独立人格，团队共享类似 Claude Tag 的交互方式，DM 与 channel 权限可不同。

每项变更先由 Agent classifier 评估是否属于低风险机械化变更、需多少人、哪些团队审核；部分有充分验证的改动可无人审核合并部署，风险较高或尚未足够信任的系统仍需人审。受访者明确当前无人审核类型有限、逐步扩展，不能把主持人“停止 code reviews”的引介理解为全公司全量取消。风险分类不等于质量验收，更不等于授权。模型判定可能受实现者的描述误导或与实现模型产生相关错误。

**本库综合**：建立可独立执行的风险门。允许清晰机械变更的窄白名单；对权限、密钥、计费、安全边界、治理规则及不可逆变更设确定性强制门；分类器仅在政策允许范围内提供风险评估，未知/冲突升级。审查当前 diff 与准确版本，验证目标和副作用；保存 CI、测试、安全检查、授权及 release receipt。用代表性回放估计误放行和误升级，逐步扩展范围；不得以通过率或无人审核率为唯一目标。CI Agent 修 flaky tests 不应借删除/放宽验收条件使 CI 变绿。与 Runway 七站流水线、Claude Code verification 和 [[Agent-PR-Review]] 互补，而非证明单一流程最优。

## 5. On-call：先分诊，再诊断，最后谨慎扩大修复权限

L326–343：监测、告警、轮值及升级仍存在。数月 shadow on-call 后，团队开始让 Claude 先判断告警是噪声还是真实事件；真实事件通知人，Agent 可并行调查、推荐修复，有时提前做获允许的动作。受访者说节省人力时间，但没有披露漏报、误报、MTTR、事故率；希望未来更多真实事件自动处理，当前主要做到噪声分诊，不能写为已全自治运维。

**本库综合**：按告警级别和处置风险分离读取、分诊、建议、执行和验收；高严重性、未知或模型失联时确定性通知/升级，保留告警原始记录、分流理由、人工抽检、真实事故及误抑制记录。自动修复需独立健康验收、范围和回退、权限及重复效果控制。不能把“通知少”当服务稳定或把修复 PR 当恢复。参见 [[Operational-Responsibility]]、[[On-Call-Agent]]。

## 6. 系统所有权：执行者变化不意味着生产责任消失

L344–368：技术型 PM 与 Claude 在 Slack 合作构建 prompt caching diagnostics（API 反馈与开发者 console 的诊断 dashboard）；受访者描述该功能已推出，有工程师参与复核与质量支持，但尚不意味着 PM 可无条件修改核心 API。若 dashboard 出现事故，开发者体验团队作为系统 owner 收到 page，必要时联系 PM。其他工程团队改动、持久 Agent 自动改动遵循相同系统责任逻辑。

小团队保持约 5–10 人是为了具备服务理解、轮值、故障响应、缺员覆盖与跨团队接口协调；较偏资深是该团队当前选择。不是所有组织最优规模，也不能推断初级工程师无价值。

**综合**：区分 change author、implementation agent、approval authority、system owner 和 incident responder。作者可跨团队、非工程角色或无人主动发起；owner 对生产质量、SLO、维护和应急负责，授权和独立审查仍应可追溯到具体人员/政策。跨队合作需要 owner 对目标/接口形成共同理解而非全部手工审批。与 [[AI-Native-Engineering-Org]]、[[Shared-Understanding]]、[[Operational-Responsibility]] 关联。

## 7. Software Factory 的 Meta Work：生产过程也是持续改进的产品

L369–401：受访者未听到公司内部使用 Software Factory 一词，但认同实践精神。Agent 实现、验证、初审、部署，持续 QA Agent 依据人写的预期行为检查系统并提出修复 PR，on-call Agent 做分诊；ambient QA 仍在实验。三层提效分工：
- 中央 Developer Acceleration：公共 infra、源码控制及跨组织工程工具。
- Platform Acceleration：基于中央能力开发平台领域工具，如 CI 修复、QA agents。
- 一线工程师：自主发现局部摩擦、试验适用工具；例子是 Slack 专用 channel 的多 Agent 团队试验，从一次性大任务演化成持续问题的处理方式。

生成成本下降后，一部分人力更愿意投入工具、工作流和反馈回路的改进（meta work）；没有统计实际人时占比、投资回报或最佳人员配置。将可复现的故障转为测试、类型、策略及基础设施控制；将特定业务的经验固化到适当层级，不为追求 Agent 数或工具数扩张。区分业务任务循环与生产系统改进循环，后者的权限/验收规则不得由前者自行改写。复用和晋升应以真实重复摩擦、修复后的回归、净价值及维护成本为依据。与 [[Software-Factory]]、[[AI-Labor-Bottleneck-Shift]] 关联。

## 8. Onboarding、技能、招聘与绩效

L155–204、402–449：历史文档并不完美，Agent 可直接阅读代码库，经 MCP 访问有权限的相关系统，生成交互式架构解释、文字、音视频学习材料。代码是已实现行为的重要来源，但不能自动表达真实意图、数据约束、历史取舍、安全授权、运行状态或未实现需求；文档/trace 也需要版本、来源、访问权限及与实际行为核验。参见 [[Shared-Understanding]] 的 Vacation Photo Effect。AI 教学降低入门成本，不证明无需培养独立诊断能力。

传统手写 coding interview 信号降低：部分候选人在设计和项目深度环节优秀、手写题表现差；团队逐步 phase out，尝试审查 Agent 代码/设计、使用 Agent 构建系统等，不是已找到唯一替代方法。其余技术设计、项目经历环节保留。主持人结尾更强地称完全取消算法面试，须区分受访者对 phased out、正在试验的具体表述；不能外推 Anthropic 所有岗位招聘政策。新评价应验证任务代表性、候选人实际判断、复现性、评分一致性、成本、公平及工具条件；不能以是否熟练背某模型提示词代替工程能力。

绩效依然保留 levels、promotions、performance reviews，随着实施时间压缩，历时两年不再是复杂度的稳定 proxy；更关注影响、CPU/延迟收益、避免事故、复杂协调和技术判断。没有披露 Rust 项目的具体 CPU/延迟改进数值。反馈提倡及时直接、评审时透明。评估需看真实基线、业务结果与贡献证据，不能用代码行数、PR 数、任务耗时或 token 量直接排序人员。

## 9. 工程师身份：将生成杠杆投向更有价值的难题

L450–522：受访者鼓励提高问题的目标范围，学习更深的安全、身份、授权、基础设施和专业知识；以法律尽调、药物申报、物理设备连接为未来可能用途，不能视为已经完成的自治业务、监管认可或疗效成果。提及 MCP 演进及探索 Model Hardware Standard（MHS），未核查标准版本或可用性，不作为已发布产品能力。多 Agent 协作需要真实任务依赖、权限、安全、状态、预算、验证和责任，不是 Agent 数越多越好。医疗/法律及现实世界高风险操作仍须专业、授权与独立验证；不把愿景当成时间预测。主持人关于赞助产品性能、bug 全覆盖、其他企业实践及招聘趋势不属于 Anthropic 工程实证。

## 10. 跨来源综合：工程能力获取成本下降，系统交付约束依旧独立

- [[20261123-anthropic-working-with-ai]] 的 58 家企业定性访谈表明局部生成加速后审核、专家参与、集成、决策等约束突出。Lesse 的关键系统案例补充如何以可验证迁移、风险审核、共享底座与真实 owner 处理这些约束；同属 Anthropic 相关材料，不能视为完全独立抽样或证明总体因果。
- [[20261120-runway-software-factory]] 补充七站交付与风险门；Lesse 强调机械化改动可逐步无人审核，但系统 owner 仍承担生产责任。
- [[20261210-latentspace-lovable-fabian-hedin-engineering-software-factory]] 提供从构建到经营反馈的视角；此处补充关键生产系统和工程提效的 Meta Work。速度、可靠交付、实际用户结果与商业价值分别验收。
- [[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]] 的 Shared Understanding 和需求发现说明：实施加速不会自动改善目标选择与跨团队理解。Lesse 明确 alignment 与跨系统接口协调仍耗费大量精力。

**最小落地方式（本库推论）**：优先选择真实高频、可独立验收的机械变更，记录基线、风险、目标版本、失败/恢复、总成本和实际生产效果。先建立受保护的 oracle 与系统 owner；再以 shadow/抽检校准自动分类与诊断；仅在安全、结果、成本均通过时扩大授权。独立验证持久状态、执行环境失败、权限与外部效果；按实际瓶颈决定改进工具还是流程。无需复制 Anthropic 的内部团队、Slack 或 Rust 技术栈。

## 前提与局限性

- 单次访谈、内部负责人的回顾和主持人评论，无独立实验、原始日志、性能数据或统计置信区间；不可将五至六个月、约 80/20、CPU 三分之一推广为普遍收益。
- 只验证有限可观测行为不等价于形式证明；隐私限制需和验证覆盖共同设计。
- 低风险自动审核、CI/on-call/QA 的范围有明确现状与目标差别；未证实全面自治或全公司取消人审。
- 角色扩大、招聘与绩效改变是该组织当前实践，无法预测普遍就业结果；专家能力和责任仍需培养。
- 未核实赞助商承诺、内部 source control/Scion 实现、MHS 版本、Max plan 套餐等独立时效性事实，不将其作为建议依赖。
- 本次只是 Wiki 知识沉淀，不更改现有生产系统、部署策略、招聘或员工考核制度。
