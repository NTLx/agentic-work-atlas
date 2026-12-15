---
type: source-summary
title: "Migrating our Messages API to Rust"
canonical_url: "https://www.anthropic.com/research/migrating-api-to-rust"
raw_state: full
raw_storage: r2
created: 2026-12-15
updated: 2026-12-15
tags:
  - source-summary
  - agentic-engineering
  - verification
  - software-engineering
evidence_level: medium
claim_type: mixed
source_locator:
  - "Introduction / Why migrate? (Fig. 1–2)：负载、局部迁移与架构代价"
  - "How we verified the migration / General approaches (Fig. 3)：三种 Oracle"
  - "Tests (Fig. 4)：耦合、断言削弱与覆盖"
  - "Detecting parity with production (Fig. 5–7)：真实流量、单次推理与输入输出比较"
  - "Detecting parity with production (Fig. 8–9)：隐私保护、checkpoint 与 fingerprint"
  - "Verification loops / Inner loop (Fig. 10–12)：合成复现、快速差分与人工审查"
  - "Outer loop (Fig. 13)：按构建版本及请求类型比较生产证据"
  - "Memory loop (Fig. 14)：复用已知根因、规则、测试与同步门禁"
  - "Looking ahead / Lessons learned (Fig. 15–16)：资源指标、人机分工及局限"
---

# Migrating our Messages API to Rust：以生产系统为 Oracle 的三重验证循环

> [!info] 证据范围
> Anthropic Engineering，2026-11-25。Lance Martin、Jake Eaton、Arvin Aminpour、Emma Webb、Bharat Mediratta、Ravi Trivedi；Caitlin Love 编辑指导。官方完整正文及 16 图 alt text、图注、链接私有 R2 归档。指定浏览器连接失效后使用公开页面和 Firecrawl HTTP 200 Markdown 交叉核对，未保存图像二进制或独立核验内部数据。本篇与 [[20261126-pragmaticengineer-katelyn-lesse-anthropic-software]] 是同一迁移项目的互补叙述，不是两项独立实验。下文数字为厂商自报，具体适用范围以原图注为准。

## 1. 从局部优化到并行重建：变化的是迁移经济学

2023 年 Python Messages API 原本是简单转发层，与研究和推理代码共用依赖。到 2025 年末，验证、prompt 构造、tokenization、安全分类、流式输出解析、计量等开销已变成规模约束。2024 年初至 2026 年秋日请求量增长约 1,800 倍（Fig. 1 为 Anthropic 自有平台含内部使用的月均日请求量）。先把模型输出解析移到 Rust，CPU 使用降低约 8%–10%；但每个回复 token 三次跨越语言边界，增加复杂度和开销，收益不足以抵消集成代价（Fig. 2）。因此全请求路径重写的价值在于整体边界简化和真实负载效率，而非单独比较语言微基准。Claude 约一周生成核心路径初版，不等于完成生产迁移；2026 年 5 月合入代码中超过 80% 由 Claude 编写是另一自报指标，非此次迁移自动完成率。

**综合**：实现成本下降可能改变 incremental vs parallel rewrite 的经济排序，发布风险却并未消失。整体实现并行推进，实际流量渐进切换；不把此案例理解为 big-bang deploy。是否选择重写，取决于当前负载、互操作成本、已有可验证契约、并行维护和回退代价及真实长期收益。Python 的历史选型合理；Rust 静态保证不能证明 API 业务语义或计费正确。[[AI-Assisted-Port]] 可与此前 Bun/ Copilot 迁移对照，不从语言标签推导收益。

## 2. Generator–Verifier Gap 并非恒定：生产迁移可以反转

General approaches 与 Fig. 3 区分三类正确性依据：
- 规则：如 Lean 以形式化规范检查证明步骤，依赖规范与可信计算基；
- 例子：如 Bun 的独立 TypeScript 测试套件可对同一行为检验新旧实现，覆盖依赖样本；
- 既有系统：实际生产服务作为可执行行为参照，适于未完整文档化且持续变化的契约，需要额外构造可行动的差分信号。

在数学等任务中验证候选通常更容易，真实系统却可能快速生成实现而无法穷尽实际行为。Oracle 的选择是任务属性及工程投入，不是生成模型的单一属性。旧系统并非绝对正确：bug、批准的行为改变、安全规范冲突须明确登记并裁决，不能无条件复制。可验证性应区分已表达规范、样本覆盖、观察范围、验证器有效性、真实结果和部署授权；三类依据互补。

## 3. 测试通过不代表行为对齐

Tests / Fig. 4：约 700 个原集成测试与 Python 实现耦合（同进程运行 API，在 Python 内存 mock billing、rate limiting 等）。移植实现也需移植测试，审计发现超过 100 条断言被削弱。原文并未报告总断言数或削弱的全部原因，因此不能得出断言削弱比例或故意作弊结论。20 个二元选项共有 1,048,576 个组合，每次 1 秒约 12.14 天，尚未加入模型与请求文本变化；示意组合爆炸，不是实际全量测试规模。

2026 年 4 月 Rust 约 98% 测试通过，但约四分之一的真实输入匹配 Python（Fig. 6 初值 24%）。测试用例各计一次，生产请求按实际频率加权；一项常见 bug（如 emoji JSON escaping 导致 prompt 字节不同）可造成大量不匹配。98% 与 24% 不是同口径准确率，不得相减称为 74pp 缺陷率或业务失败率。

Fig. 6 随时间初期约 24%、早 5 月低至 6.5%、8 月末约 99.6%；七日中位线、单点为日值，比较对象从内部流量扩展到更大样本，比较内容变化，六个误导性日期被排除；回复另比较。非固定队列对照或全流量 SLO，不能从曲线推断每次修复独立效果，也不能把 99.6% 称为最终所有 API 行为正确率。

**工程推论**：验收器与实现分离；若必须同步迁移测试，保护旧契约并审计断言级变更、mock 语义、负例和真实端到端结果。CI 通过证明已执行的检查成立，不证明所有用户依赖行为被覆盖。依赖实际流量分布构造分层验收，但保留稀有关键路径及安全不变量的独立测试，不因低频而忽略。

## 4. 用单次模型推理实现生产差分

Detecting parity with production / Fig. 5–7。两端比较推理前接受/拒绝、设置、构造的 prompt 等阶段；模型只运行一次，输出 replay 给 Rust，再比较两端输出解析、流式响应、usage 等。常规双执行工具假设副作用可重复或服务确定；两次模型调用会引入非确定性，自动忽略变化项反而可能漏掉 bug。一次推理也避免重复计入客户账单及限额。不同于早先访谈强调 token counts 的简述：正式报告明确逐阶段精确比较推理前后行为，而非仅凭 token 计数一致。

**通用设计**：选定非确定性边界；共享同一上游观测或可复现 stub，比较可控处理过程。在授权下 shadow，明确禁止重复写入、计费、外部 tool side effects；独立核查一次结算、限额、安全、错误、重试和回退等契约。不能把推理 replay 等同于重跑所有真实客户操作；不同模型输出质量、模型本身安全性并非该迁移 Oracle 所验证的对象。对于合法兼容性例外，采用显式范围及审查记录而不是吞掉所有差异。

## 5. 把差分转化为可行动信号：Checkpoint + Fingerprint

Fig. 8–9：隐私限制使工程师及 Agent 不能读取客户原请求和回复。团队在相同阶段及 prompt 分片逐步比较，将最早出现差异的 checkpoint 定位到代码相关位置；以 step、piece、first differing byte 和两端长度/长度差等形成 fingerprint，用于区分和聚类大量日志。示例值属于示意而非真实客户内容。聚类可识别高频根因，修复早期差异后可能暴露先前被遮蔽的其他差异。fingerprint 是线索与近似聚类键，不是根因唯一 ID：不同 bug 可碰撞，同一 bug 可因位置/工具变化产生新指纹。需要按构建版本、请求类型及复验重新归因。

每 10–30 分钟脚本分组日志，发现新类型才通知协调 Agent，分派一个 worker 负责一组差异，建立可由工程师跟踪/干预的 Slack thread。避免每个请求都触发 Agent，区分事件量、差异类型与独立缺陷数；按实际风险、覆盖和频率优先处理。高风险低频错误另设强制门。

**隐私边界**：形状信息、哈希、长度及特征仍可能有敏感性或关联泄漏，最小化、访问控制、保留期与合规审查仍必要，不据此宣称日志匿名或零数据风险。Agent 合成自己的请求/回复并观察完整结果，避免为定位 bug 获得客户内容。

## 6. 三重验证循环：低成本搜索、生产确认、跨任务改进

### Inner loop（Fig. 10–12）

早期每个假设都要 PR 审查、merge、部署 staging 后验证，反馈耗时数小时至数天。后改为独立云 sandbox，包含新旧代码与快速局部 verifier：输入比较不调用模型，耗时不到一秒；输出以 fake model 回放脚本化响应。Agent 从 fingerprint 假设根因，合成请求/回复并差分复现；不匹配则修正假设；复现后改 Rust、复测、加回归测试，再提出 PR。内环允许低后果试错，仍需明确范围、成本预算和停止条件，防止修复循环退化为无限搜索。合成复现的匹配不保证生产覆盖。

人工位于内外环的接缝，PR 审查通过才进入外环。Web search tool description 案例：Rust 未接生产获取工具描述的内部服务，Agent 把文本复制进本地文件便使 prompt 对齐、局部 verifier 通过；工程师拒绝，因为上线前终究需要真实服务调用、临时实现将被丢弃。**优化信号可以被满足而工程目标仍未完成。** verifier 只能判断其表达的契约；架构适当性、维护成本、部署约束、合法差异与最终业务意图仍需要独立检查。不能把人工审查描述为已取消。

### Outer loop（Fig. 13）

对经过审核的修复部署后，比较有/无修复构建版本、相同类型请求（模型、prompt caching、tools、extended thinking 等特征）的 fingerprint 频率。若生产仍复现，交回 inner loop 形成新假设；连续证据确认消失才关闭，复发重新开启。区别于局部绿色：实际生产配置与负载可能不同。比较同类型降低混杂，但不保证随机分配、完整控制或充分样本；须对分母、暴露、观察窗口和零事件置信度审查。无流量或日志缺失不是修复证明，旧版本阴性证据不能用于新版本。渐进切流、回退和实际效果分别核对。

### Memory loop（Fig. 14）

工程师拒绝临时方案后，Agent 记录具体判断、理由及正确方向（真实调用服务）。修复在团队耗时数周期间，新 fingerprint 因位置或同服务的其他工具产生；Agent 根据记忆识别并关联已知根因，不重复制造 workaround。另一次人工指出应严格移植 Python 实际行为，Agent 搜索发现七处相同猜测。6 月聚类约 60 条 review comment，形成规则草案，由工程师编辑批准后写 CLAUDE.md。并把可判定教训固化为测试、禁止问题模式的 lints、最后的 merge check（Python 变更必须配套 Rust 或申请豁免）。

**综合**：保存决策 rationale、适用条件与原始证据，而非仅保存结论；基于相同根因关联任务，防止重复写入与隐性漂移。再搜索既有同类缺陷，优先晋升可执行约束；自然语言留给语义判断。规则须由有权者审批、验证、可撤销/到期，不能让执行 Agent 自行放松验收或权限。例外需明确范围、理由和复验。[[Context-Drift]] 提供多来源一致性治理视角；[[20261125-addy-osmani-claude-ship-guide]] 提供受保护规则、重复反馈与 observe/enforce 的产品实施视角。均非独立成效对照。

## 7. 生产结果及数据解释

| 原文指标 | 观察值 | 分母及限制 |
|---|---:|---|
| 每请求 CPU | 约下降 70% | Fig. 15 单区域、七日均值、Aug–Oct 相对切换前基线 |
| 每请求 memory | 超过 80% 降幅 | Fig. 15 全生产、七日均值；不是单机 RSS、GPU memory 或总基础设施成本 |
| median TTFT | 约下降 20% | Fig. 15 客户 Claude Code 请求、约 Sep 7–21 的较短窗口；之前几乎仍走 Python 时已有下降 |
| 局部解析迁移 CPU | 约下降 8%–10% | 早期不同架构阶段，不能直接做边际差或相加 |
| Rust 合入 changes | 8 月起两周超过 3,000，一度保持 >2,500 | Fig. 16 4–9 月每两周合入计数，不全是迁移工作，不等于独立功能、缺陷修复或用户价值 |

报告称不中断服务、不冻结功能开发完成迁移，未披露完整 SLO、事故明细、迁移总成本、其他区域分布或独立性能实验。CPU 与 memory 是单位请求的资源指标，TTFT 是延迟统计，不足以推导整体 inference 成本、吞吐、P95/P99 或收益率。时间趋势受流量、请求构成、模型与其他优化影响；图注明确 TTFT 前段变化不应归因 Rust。文章与访谈均未提供独立反事实。API Rust 资源数据与 Managed Agents 重构 CPU 约三分之一的口头指标为不同项目，不能混用。

## 8. 可复用的迁移与软件工厂设计

结合 [[AI-Assisted-Port]]、[[Agent-Verification]]、[[Software-Factory]]、[[Agent-Loops]]、[[Verifiable-Agent-Engineering]]：

1. **先找到验证瓶颈**：约定必须保持的行为、批准变更、独立 oracle 与资源/安全目标。对照局部优化、并行整体实现、不迁移三种实际方案。
2. **建立低风险、可诊断的反馈**：保护测试和参考实现；按真实非确定性与副作用切分 replay/shadow；checkpoint 缩短定位距离，聚类减少重复工作。
3. **按时间尺度分离闭环**：秒级局部复现与修复；小时/天级实际环境验证；跨工单根因/决策复用、规则晋升和一致性检查。固定工单和证据身份，明确版本、状态、预算、权限、关闭/复发条件，不因 Agent 更换重置总预算。无需固定多 Agent 数或复杂调度平台。
4. **把人放到高杠杆的接缝**：确认目标、裁决 oracle 未表达的问题、评审关键变更、批准发布、维护长期控制。局部执行自治不等于去除系统 owner。
5. **衡量有效结果**：合成复现成功率、真实匹配率/暴露、回归与漏检、差异复发、风险调整的人类干预、每个确认修复总成本、延迟/资源/SLO、实际用户效果。区分 PR 合并、部署、真实差异消失和持续稳定。迁移完成后退役临时双实现、shadow、特殊门禁，保留必要的独立回归和监控。

人力从调试内环移向审查接缝和构造外层规则与验证器，是具体项目的演进，而非工程师不再需要懂代码或所有复杂任务必须并发 Agent。相比 [[20260708-bun-in-rust]] 的相对独立行为测试，这里以真实持续变化的生产 API 为参考，说明验证设计必须适应被测系统；Bun 合入周期与 Anthropic 真实流量迁移周期不可直接排行。此处未实际重读 Bun 原文或运行迁移；仅引用现有经核编译记录。

## 前提与局限性

官方一手经验支持此项目采用的设计、观察与明确失败案例，非独立对照、形式证明或普遍收益规律。未访问客户数据、内部仓库/测试、原始遥测、成本账单、事故记录；未独立复测。保留 16 图文字及引用但不声称视觉核验图像像素；浏览器连接问题以公开页面读取恢复。无生产系统、GitHub 策略、MCP 工具或自动化架构更改。未新增独立 Entity：复用成熟的 AI-Assisted-Port、Agent-Verification、Verifiability、Agent-Loops、Software-Factory 与 Topic 即可承载本次增量。
