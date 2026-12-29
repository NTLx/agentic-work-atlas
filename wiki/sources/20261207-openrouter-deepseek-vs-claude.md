---
type: source-summary
title: "DeepSeek vs Claude: Price, Quality and Real Usage Compared"
canonical_url: "https://openrouter.ai/blog/insights/deepseek-vs-claude/"
author: "OpenRouter"
published: 2026-12-07
created: 2026-12-29
updated: 2026-12-29
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - coding-agents
  - model-selection
  - token-economics
  - model-routing
  - evaluation
source_locator:
  - "Is DeepSeek better than Claude?：模型版本日期、比较问题与研究范围"
  - "How much does DeepSeek cost compared with Claude?：2026-11-04 厂商端点标价、缓存读与 DeepSeek 峰谷价格"
  - "Which scores higher on benchmarks?：Artificial Analysis Intelligence Index 五模型最高推理档成绩"
  - "Which do developers use for coding?：2026-10-05 至 11-03，781.6T tokens 排名与版本合并"
  - "What does a Claude Code session cost on each?：截至 11-01 的 30 天付费会话四轮次分桶与采样门槛"
  - "How did they do on the same coding task?：ledger 规格、Claude Code 2.1.294、每模型两次、10 hidden tests、时间与成本"
  - "Which should you use? / Can you use DeepSeek without sending data to China?：工作流路由与隐私/地域控制边界"
---

# OpenRouter：DeepSeek 与 Claude 的价格、质量、实际采用和代码任务对照

> [!info] 来源与证据身份
> [OpenRouter 官方文章](https://openrouter.ai/blog/insights/deepseek-vs-claude/)，显示发布与 JSON-LD 日期为 2026-12-07，2026-12-29 获取原文；完整可获得正文、价格与数据表、图像引用、代码块私有归档 R2（full）。**本文绝大部分数字使用 2026-11 的历史截面**，不能作为今天的即时报价/排名。作者兼有模型聚合/路由与编码工具业务利益；公开自报的会话与内部任务结果尚未由本库独立取得底层明细重算或复跑。

## 1. 对比到底在比什么

作者比较了五种模型：DeepSeek V4.1 Flash 1017、V4 Pro 0813、Claude Haiku/Sonnet/Opus 5.5。分别使用四种**不可直接折叠**的证据：
1. **Maker endpoint 标价**：每百万 input/output/cache-read token；DeepSeek 官方端点有峰谷价，第三方 host 另计。
2. **一般推理能力**：Artificial Analysis Intelligence Index，取每模型**最高列示 reasoning setting**，不是 coding-agent 的实际任务成绩。
3. **OpenRouter 真实采用/付费会话中位成本**：Token 流量与通过网关的 Claude Code 会话，均为自选择样本。
4. **同一明确 coding spec 的受控对照**：固定 Claude Code 版本、替换模型 slug，各跑两次；全部通过 10 个隐藏测试，比较 cost、turn、elapsed time。

**核心认识**：标价低不等于同工作流成功交付的总成本低；排行榜高不等于代码质量高；单任务过关不等于全面等价。与 [[20261204-openrouter-ai-coding-agents-usage-cost]] 的“不同 Harness × 同模型”横截面互补，当前文章固定一个 Harness、对比模型；两个文章的 OpenRouter 会话中位数有重叠来源，**不是互相独立的实验复现**。

## 2. 明确标价与推理质量基线

原文 2026-11-04 在 OpenRouter 查看各厂商**自身 endpoint**，美元 / 100 万 tokens：

| 模型 | Input | Output | Cache read | AA Intelligence Index（最高档） |
|---|---:|---:|---:|---:|
| DeepSeek V4.1 Flash 1017 | 0.30 | 1.20 | 0.006 | 28.6（High） |
| DeepSeek V4 Pro 0813 | 1.32 | 3.96 | 0.044 | 23.1（Max） |
| Claude Haiku 5.5 | 0.10 | 0.50 | 0.01 | 36.5（Max） |
| Claude Sonnet 5.5 | 2.00 | 10.00 | 0.10 | 54.5（Max） |
| Claude Opus 5.5 | 4.00 | 20.00 | 0.20 | 59.1（Max） |

- 11-16 复查 Flash 官方端点：上述价为工作日峰值，其余时段**减半**。11-24 平台共有 35 个 Flash 1017 endpoint，第三方输入价范围约每百万 **0.02–0.33 美元**。这些是不同时间、不同服务端点的价格；不可将第三方最低输入价与原生端点或不同模型直接拼成固定成本承诺。
- “DeepSeek 是最便宜的”**不成立为无条件命题**：文章同表里 Claude Haiku 5.5 的普通 input/output 单价低于 DeepSeek Flash 峰值；Flash 因其 cache-read 极低及峰谷价，在具体 Claude Code 会话可能更省。
- Claude Sonnet 5.5 指数 54.5 高于 Flash 28.6，但 54.5/28.6 是指数评分比、**不能等价解释为复杂任务正确率为其 1.91 倍**。原文明确承认“Claude 对模糊、多步骤工作的优势是据 benchmark 推测，未在本文编码任务中验证”。

## 3. 真实 Token 使用量不是全球开发者份额

原文 OpenRouter daily rankings：2026-10-05 至 11-03，共 **781.6T tokens**，同系列不同版本合并（例如 Flash 0910 + 1017）：

| 模型族 | 平台名次 | Tokens | 平台份额 |
|---|---:|---:|---:|
| DeepSeek V4.1 Flash | 1 | 215.48T | 27.6% |
| Claude Opus 5.5 | 9 | 28.28T | 3.6% |
| Claude Sonnet 5.5 | 18 | 10.66T | 1.4% |
| Claude Haiku 5.5 | 19 | 9.34T | 1.2% |
| DeepSeek V4 Pro | 23 | 6.95T | 0.9% |

**核验口径**：215.48/781.6=约 27.57%，与显示的 27.6% 四舍五入相符。这个排名是**通过 OpenRouter 的模型流量**，不仅是编码任务，也不包含 Anthropic 直连、订阅版 Claude Code 与其他平台代理；长 prompt/cache 重发、低价用户群和上游平台营销可能扭曲 token 份额。原文将“价格是采用量的重要因素”措辞为可能性，而 Haiku 价格低但份额小构成明显的反例，不能从横断面推断价格→采用的因果效应。

和 [[20261204-openrouter-ai-coding-agents-usage-cost]] 的“Claude Code 是平台专用编码 CLI Agent 之首（44.69T）”并不矛盾：**模型端排行**（DeepSeek 27.6%）与**工具入口排行**（Claude Code 22.3% 的 CLI Agent tokens）是不同分母、时间窗及实体。不能推出多数 Claude Code 用户默认用 DeepSeek，也不能把两个占比相乘估计联合分布。

## 4. 真实 Claude Code 会话成本及统计边界

原文以 OpenRouter **截至 2026-11-01 的 30 天**付费 Claude Code 会话为基础，分为 1 turn、2–9、10–49、50+ turns。作者只公布每个 cell 至少 **200 会话、50 用户**的中位数（细节参见原文及 [[20261204-openrouter-ai-coding-agents-usage-cost]]）；不是同一批开发者同一任务的配对实验，未披露方差、尾延迟、缓存命中率与成功率。

| 模型 | 1 turn | 2–9 turns | 10–49 turns | 50+ turns |
|---|---:|---:|---:|---:|
| Flash 1017 | 0.0016 | 0.0041 | 0.027 | 0.17 |
| Flash 0910 | 0.0023 | 0.0066 | 0.039 | 0.24 |
| V4 Pro 0813 | 0.0088 | 0.032 | 0.23 | 1.15 |
| Haiku 5.5 | 0.0019 | 0.0064 | 0.043 | 0.73 |
| Sonnet 5.5 | 0.058 | 0.13 | 0.53 | 3.99 |
| Opus 5.5 | 0.11 | 0.29 | 1.33 | 8.49 |

单位：**美元 / 一次该轮次档中的会话中位值**，并非每 turn 单价。以 10–49 轮为例，Sonnet/Flash=约 **19.63 倍**，Opus/Flash=约 **49.26 倍**。比较 50+ 轮：Haiku/Flash=约 **4.29 倍**；各模型的真实任务、上下文长度/输出和策略不同，跨用户会话中位成本比并不证明同任务节省相同倍数。

与旧来源交叉核查：[[20261204-openrouter-ai-coding-agents-usage-cost]] 在 Claude Code 列也给出 Flash 0.027、Haiku 0.043、Sonnet 约 0.534、Opus 约 1.331，与本文四舍五入后的 0.53/1.33 一致。**同一平台同一窗口的重复描述不可计为两份独立数据证据**。旧来源还指出非 BYOK、每用户上限、不同 app 会话定义、实际分布和成本中的工具费缺口，这里依旧成立。

## 5. 受控编程任务：成功率打平，但路径与成本不同

OpenRouter 团队用 **Claude Code v2.1.294**，仅改变 MODEL slug，在同一个有缺陷的 Python 多币种账本仓库上分别跑 **2 次**：需要 Decimal、banker's rounding、原子转账、幂等键、IANA 时区日期过滤；3 个可见测试、10 个隐藏边界测试。Prompt 要求实作 README 规格、不得改测试。

| 模型 | 两次隐藏测试 | Turns | 耗时（秒） | 作者按 11-04 maker 标价估算成本（美元） |
|---|---|---|---|---|
| DeepSeek Flash 1017 | 10/10；10/10 | 9；9 | 52；57 | 0.020；0.019 |
| DeepSeek V4 Pro | 10/10；10/10 | 11；19 | 98；132 | 0.095；0.88 |
| Claude Haiku 5.5 | 10/10；10/10 | 10；5 | 66；58 | 0.016；0.012 |
| Claude Sonnet 5.5 | 10/10；10/10 | 8；9 | 35；47 | 0.17；0.13 |
| Claude Opus 5.5 | 10/10；10/10 | 4；4 | 55；52 | 0.29；0.19 |

- **这个狭义受控实验峰值价格下反而是 Haiku 最便宜**（两次 0.016/0.012）；Flash 的 0.020/0.019 非高峰价下才有机会低于它。不能根据 10–49 轮真实会话中位数直接给这个任务做排序。
- Opus 以 4 turns 做完，但耗时 55/52 秒，不比 Sonnet 的 35/47 秒更快；turns 不是 latency 的充分代理。
- Pro 第二次耗费 0.88 美元，作者报告 **640,934 uncached input tokens**，显著高于其第一次 0.095；仅两次展示非稳定性候选信号，不能估计真实长尾概率。
- Haiku 每次读取 **210,630–233,016 cached tokens**，按缓存读 0.01 美元/百万计，对成本有重要影响。比较 Agent 成本必须按 cache reads/writes、uncached input、output、reasoning 及 provider 实账而非凭普通输入/输出单价推测。
- 所有模型全部通过测试意味着此实验在质量端出现**天花板效应**：没有足够能力区分模型在模糊需求、测试之外的未定义行为、性能、安全和维护上的差异。测试用例不可供本库独立复核，模型/服务器配置及随机性细节也不全面。原文对此同样谨慎；不能宣称两次 10/10 即“DeepSeek 与 Claude 同等擅长编程”。
- **兼容性提醒**：OpenRouter 明言 Claude Code 集成只**正式支持 Anthropic 模型**，其 DeepSeek 用法属于非官方兼容尝试：Base URL 指向 OpenRouter 并指定非 Anthropic 模型 ID；工具调用、协议转换、重试/缓存及实际账单应在自身任务验证。Claude Code 自己显示的账单字段可能不等于 OpenRouter 对非 Anthropic 模型的实际计费。

## 6. 数据驻留与供应商路由：不能把三种控制混同

原文称 2026-11-24 OpenRouter 有 **35** 个 Flash 1017 端点，**其中 30 个提供商总部位于中国境外**。这仅是**提供商所在地**的计数，不等于请求不会在中国运行或处理，也不证明其他子处理方的所在地或合同要求。

- **Provider selection**：哪些供应商允许服务请求，影响主路由与重试/fallback。
- **Zero Data Retention (ZDR)**：所选 endpoint 对 prompt 存储的约束，不能从零保留标签推断所有链路均没有日志、跨境或第三方暴露。
- **In-Region Routing**：区域路由功能，作者标注 Business / Enterprise 套餐、依目标模型及区域覆盖情况才有效；必须实际核验，不是默认每条路由满足。
- **实务综合**：在 [[Enterprise-AI-Model-Sourcing]] 与 [[Agent-Data-Minimization]] 规定下，先定主体/字段/用途/允许地区/保留期/真实子处理方，再在**已准入**的提供商中优化成本质量；不能用“某开发商国籍”或“开放权重”替代运行位置、日志与策略的证据。对于自托管 DeepSeek 的内部网络，也需核显存/吞吐、服务端计费、审计与实际数据出站行为，而不是把“离线运行”作为默认事实。

## 7. 跨来源综合：选择对象是 Model × Harness × Task × Provider

| 原文主张 | 当前证据支持到哪里 | 不能跃迁到哪里 |
|---|---|---|
| DeepSeek 在高频、明确规范任务里更经济 | 该账本两次过关，Flash 0.019–0.020 美元/次；平台相邻会话桶中位 0.027 | 任意真实生产任务相同节省幅度；所有 DeepSeek 部署更廉价 |
| Claude 在复杂模糊任务中更合适 | AA 指数跨五模型差距很大；作者合理推断 | 本文没有直接测试复杂模糊编码任务胜率，不是对因果效应的证明 |
| OpenRouter 用量中 DeepSeek 最突出 | 该平台 2026-10/11 全模型 781.6T tokens 中 Flash 27.6% | 开发者人头、订阅市场、GitHub 代码质量或全市场份额 |
| Claude Code 中接入非 Anthropic 模型能降本 | 可测量的特定任务成本；供应商自报集成路线 | 官方完整兼容性/稳定性保证、所有代理工具行为同等 |
| 可把私密请求留在中国境外 | 可控制供应商、ZDR 与受支持区域路由 | 基于供应商总部位置直接证明数据驻留、合同合规 |

**本库新认识**：路由应由**已验证结果的全成本**约束：在固定 task + harness + oracle + provider policy 下配对运行，报告首次成功率、复跑/回退率、总耗时（含等待）、cache 类别真实账单、人工审查/返工、长尾成本及安全违规。允许高性价比模型先尝试，但“便宜先试 + 贵模型兜底”是否真正节省，需要测 **便宜模型失败/误过关对后续回退与人工修复的边际费用**；本文没有提供该串联系统的结果数据。

与 [[20261203-fireworks-specialized-intelligence-index-open-models]] 的行业 Benchmark 结论一致：专门化任务中开放模型可能大幅改善成本/质量配比，但 benchmark、Harness 与评分预算不同，不作直接百分比推算。与 [[20261204-openrouter-ai-coding-agents-usage-cost]] 共享平台成本基础，后者进一步提示 Harness × 模型的缓存、协议及会话定义差异；参见 [[Agentic-Workflow-Token-Efficiency]]。

## 8. 证据缺口与保留问题

1. **版本与时间**：文章价格截至 2026-11-04，峰谷 11-16，35 endpoint 截至 11-24，benchmark 也是 11-04；2026-12-07 发布。版本/价/模型能力都可能快速变化；预算须查询即时正式 API。
2. **数据可复现性**：账本仓库、隐藏测试、请求日志、推理设置、实际提供商选择与原始交易账单未随文完整披露，本库未复跑或从 OpenRouter API 独立抽取。平台 rankings/token 是自报聚合统计。
3. **模型质量**：一项确定性账本任务的 10/10 两轮试验不构成足够区分力；缺模糊规格、工具失败恢复、长程 agent 和安全压力对照。
4. **价格机制**：峰谷与 cache-read 只解释一部分；provider 各通道的缓存写入、系统提示/工具 schemas、思考 token、失败重试与成本分布未成对控制。
5. **数据治理**：地点声称需实际路由、提供商合同、ZDR 执行证据及适用地区法规验证，不由本文替企业完成合规审计。

## 关联概念

- [[Enterprise-AI-Model-Sourcing]]：企业多供应商路由、任务匹配及安全准入。
- [[Agentic-Workflow-Token-Efficiency]]：缓存计费、实际账单、单位合格任务全成本。
- [[Coding-Agents]]：Claude Code 的跨模型实验边界；不与工具应用排行混淆。
- [[Agent-Data-Minimization]]：供应商处理方、区域及数据保留约束。
- [[20261204-openrouter-ai-coding-agents-usage-cost]]：平台同源、相近窗口的会话成本与 Agent 排名，非独立验证。
- [[20261203-fireworks-specialized-intelligence-index-open-models]]：专门化开放模型的条件化 ROI 与可核验缺口。
