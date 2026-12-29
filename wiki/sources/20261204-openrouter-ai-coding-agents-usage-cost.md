---
type: source-summary
title: "AI Coding Agents Ranked by Real Usage and Cost"
canonical_url: "https://openrouter.ai/blog/insights/ai-coding-agents/"
raw_state: full
raw_storage: r2
author: "OpenRouter"
published: 2026-12-04
created: 2026-12-29
updated: 2026-12-29
evidence_level: medium
claim_type: mixed
tags:
  - coding-agents
  - model-routing
  - token-economics
  - agent-harness
  - cost-optimization
source_locator:
  - "Tl;dr: Claude Code 44.69T（专用编码第一）、Hermes Agent 52.54T（全体 CLI 第一）、55 倍模型价差 vs 0.90–1.26 倍同模型跨 Agent 成本比"
  - "The most used AI coding agents on OpenRouter: 前 7 个专用编码 Agent 排名表（30 天 token、份额、环比、请求数、每请求 token、GPT-6 Luna 会话成本），未入表的 Hermes/OpenClaw/Strix 及 Cursor/pi 之后名次说明，token 量柱状图"
  - "How we ranked them: app-rankings 与 session-cost 两个数据集口径（2026-10-04 至 11-02 / 成本窗口至 11-01、627 个格子、抽样与 200 会话/50 用户门槛、排除 BYOK 与被禁用户）、三条局限声明"
  - "What does a session cost in each coding agent?: 10 模型 × 4 Agent 的 10–49 轮会话中位成本与每百万 token 标价对照表、同模型跨 Agent 成本比（0.90x/1.08x/1.26x）、例外项与 50+ 轮长会话成本"
  - "The top coding agents, one by one / General and security agents: Hermes Agent, OpenClaw and Strix: 各 Agent 定位、支持模型数、请求大小与增长差异"
  - "Which AI coding agent fits your work? / Run any of these agents on OpenRouter / Frequently asked questions: 选型建议表、Ori Harness 安装与用法代码块、8 条 FAQ"
---

# OpenRouter：CLI Coding Agent 真实用量与会话成本排名（2026-10-04 至 11-02）

> [!info] 来源与证据边界
> OpenRouter 官方博客 Insights 于 2026-12-04 发布，署名 OpenRouter（Organization），无个人作者；页面 JSON-LD `datePublished` 与 `dateModified` 均为 2026-12-04。这是平台方基于自身网关流量与付费会话抽样发布的描述性统计，衡量的是**采用度（token 量）与推理会话成本中位数**，不是代码质量或任务成功率排名。完整原文私有留存于 R2 `llm-wiki-raw`（`raw_state: full`），经 Registry 与 canonical URL 关联；编译时另下载并目视核对了两张正文数据图（30 天 token 量排名图、同模型 10–49 轮会话成本对数柱状图），图中数值与正文表格一致。

## 1. 核心判断

- **在 OpenRouter 网关上，Claude Code 是最大的专用编码 CLI Agent，但全体 CLI 流量第一是通用 Agent Hermes Agent。** 2026-10-04 至 11-02 的 30 天内，CLI Agent 总消耗约 200T tokens：Claude Code 为 44.69T（22.3%，环比 +74%），Hermes Agent 为 52.54T（26.3%，+4%），两者合计占 48.6%。前 7 个专用编码 Agent 合计 121.45T（本库按表加总，约占 200T 的 60.7%）。
- **模型对会话中位成本的杠杆远大于同模型下换 Agent 的杠杆，但成本差异不能简单归结为“模型标价”。** 10–49 轮会话中，Claude Code 从 Claude Opus 5.5 换到 GPT-6 Luna 中位成本从 \$1.331 降到 \$0.024（约 55 倍）；同模型下另外三个有成本数据的 Agent 中位成本为 Claude Code 的 0.90–1.26 倍。但本库交叉核算发现，**相同每百万 token 标价的模型，会话中位成本仍可相差 1.26–3.47 倍，低价模型甚至可能在部分 Agent 里跑出更高会话成本**——缓存计费、推理输出 token 量、tokenizer、任务自选择与 Harness-Provider 计费链路共同决定实际账单。
- **Coding Harness 正在与单一模型厂商解耦。** Claude Code 在 OpenRouter 上有 44 个有成本数据的模型可跑，OpenAI 的 Codex 有 23 个（含 Claude Opus 5.5、Gemini 4 Argon、GLM 5.3、DeepSeek V4.1 Flash）。同时 Codex 在 GLM 模型上最便宜、在 Opus 5.5 上最贵，说明 Harness 的成本表现与具体模型/推理链路存在交互，而非固定属性。
- **本库综合**：这篇数据为 [[Agentic-Workflow-Token-Efficiency]] 和 [[Coding-Agents]] 补上了“真实部署采用度 + 会话成本分布”的横截面证据，与 [[20260926-latentspace-openrouter]] 中创始人提出的 marketplace 与“humans as router”判断方向一致；但其“换模型比换 Agent 重要得多”的结论天然有利于 OpenRouter 自身的跨模型路由与 Ori Harness 业务叙事，且忽略了单位成功任务成本（cost per verified outcome）这一真正决策指标。

## 2. 采用度与流量结构（原文事实）

统计窗口为 2026-10-04 至 2026-11-02（拉取于 2026-11-03），对比窗口为 2026-09-04 至 10-03。Tokens 为 prompt + completion 之和，排除隐藏与私有 app；作者按“编码是否其主要职责”划分专用编码 Agent。

| Rank（专用编码内） | Agent | 30 天 tokens（占全部 CLI tokens 份额） | 环比前 30 天 | 请求数 | 每请求 tokens | GPT-6 Luna 10–49 轮会话中位成本 |
|---:|---|---|---:|---:|---:|---:|
| 1 | Claude Code | 44.69T (22.3%) | +74% | 397.0M | 113k | \$0.024 |
| 2 | Kilo Code | 23.59T (11.8%) | +24% | 233.9M | 101k | \$0.034 |
| 3 | pi | 16.58T (8.3%) | +58% | 150.0M | 111k | Not published |
| 4 | Codex | 13.20T (6.6%) | +50% | 190.2M | 69k | \$0.026 |
| 5 | Cline | 11.13T (5.6%) | -37% | 116.1M | 96k | Not published |
| 6 | omp | 9.35T (4.7%) | +4% | 62.4M | 150k | Not published |
| 7 | OpenHands | 2.91T (1.5%) | +21% | 32.5M | 90k | Not published |

来源标注：OpenRouter app rankings（截至 2026-11-03，CC BY 4.0）；会话成本截至 2026-11-02。

未入正表的 top-10 CLI Agent 及其他名次：

- **Hermes Agent**（Nous Research 开源通用 Agent）：52.54T（26.3%，+4%），全体第 1；具备跨会话记忆、可复用 skills 与 40+ 工具（web search、浏览器、subagents），有 121 个模型的会话成本数据（四者中最多）。作者提醒其大量流量未必是编码，应视为通用 Agent 体量。
- **OpenClaw**：10.82T（5.4%，+97%），全体第 7，通过消息软件交互的通用开源 Agent，无会话成本数据。
- **Strix**：4.79T（+262%），全体第 9，自主安全测试 Agent，无会话成本数据。
- 专用编码 Agent 中，Cline 是 top-10 CLI 里唯一环比收缩的（-37%）；omp 每请求 token 最大（150k），Codex 最小（69k）。再往后：Cursor 第 13（1.25T，用自家模型计费/通道）、Goose 第 18、Qwen Code 第 21、Crush 第 22、Aider 第 31；OpenCode 未出现在该窗口 83 个 Agent 中（尽管 Ori 支持命令列表里列了 `ori opencode`）。

## 3. 数据口径与方法论（原文事实）

- **用量数据**：公开 app rankings 数据集，原文称可直接查询 `GET https://openrouter.ai/api/v1/datasets/app-rankings?subcategory=cli-agent`。
- **会话成本数据**：来自 session-cost 数据集（对应 rankings 页的 session cost 图），30 天窗口截至 2026-11-01，共 **627 个已发布格子**。每格 =（1 个 Agent, 1 个模型, 1 个会话长度档：1 turn / 2–9 turns / 10–49 turns / 50+ turns）。
- **抽样与过滤规则**：每周抽取付费会话；排除 BYOK（自带 key）流量与被禁用户；每个用户最多计 5 个会话；单格须达到**至少 200 个会话、来自至少 50 个不同用户**才发布。
- **成本覆盖范围**：仅模型推理费用，不含 web search 或文件类工具收费。原文明确写道：“Each app defines what a session means, so we never pool sessions across apps.”
- **四家有成本数据的 Agent 及模型覆盖**：Claude Code（44 个模型）、Codex（23 个）、Hermes Agent（121 个）、Kilo Code（22 个模型有数据；正文按与 CC 共享模型比较时 Kilo 为 19 个共享模型，pi/Cline/omp/OpenHands/Cursor 等尚无会话成本数据）。
- **作者自列三条局限**：① 只覆盖经 OpenRouter 的流量——Anthropic 订阅版 Claude Code、用自家模型的 Cursor 均不计入；② token 由各 provider 自家 tokenizer 统计，跨 provider 不严格对齐；③ 未在同一任务上并排跑这些 Agent，因此排名不含代码质量。

## 4. 会话成本结果（原文事实）

10–49 轮会话中位成本（美元）与各模型每百万 input / output token 标价（2026-11-03 从 models API 拉取）：

| Model | 标价（每 1M tokens，输入 / 输出） | Claude Code | Codex | Hermes Agent | Kilo Code |
|---|---|---:|---:|---:|---:|
| GPT-6 Luna | \$0.10 / \$0.50 | \$0.024 | \$0.026 | \$0.023 | \$0.034 |
| Claude Haiku 5.5 | \$0.10 / \$0.50 | \$0.043 | \$0.066 | \$0.029 | \$0.118 |
| DeepSeek V4.1 Flash | \$0.30 / \$1.20 高峰；\$0.15 / \$0.60 非高峰 | \$0.027 | \$0.030 | \$0.028 | \$0.036 |
| GLM 5.3 Flash | \$0.03 / \$0.08 | \$0.038 | \$0.025 | \$0.035 | \$0.048 |
| GLM 5.3 | \$0.08 / \$3.60 | \$0.219 | \$0.152 | \$0.167 | \$0.248 |
| GPT-6.1 Sol | \$2.00 / \$10.00 | \$0.426 | \$0.474 | \$0.444 | \$0.495 |
| Gemini 4 Argon | \$2.00 / \$10.00 | \$1.246 | \$1.105 | \$0.806 | \$1.052 |
| Claude Sonnet 5.5 | \$2.00 / \$10.00 | \$0.534 | Not published | \$0.529 | \$0.756 |
| Claude Opus 5.5 | \$4.00 / \$20.00 | \$1.331 | \$2.364 | \$1.327 | \$1.603 |
| GPT-6 Astra | \$10.00 / \$50.00 | \$2.760 | \$2.992 | \$2.702 | Not published |

- **同模型跨 Agent 比值**：在共享模型上，Hermes Agent 会话中位成本是 Claude Code 的 **0.90x**（38 个共享模型），Codex 为 **1.08x**（11 个共享模型），Kilo Code 为 **1.26x**（19 个共享模型）。FAQ 称同模型换 Agent 通常使成本变化不到 2 倍。
- **原文点出的例外**：Kilo Code 上 Claude Haiku 5.5 为 \$0.118，约为 Hermes Agent（\$0.029）的 4 倍；Codex 在 Claude Opus 5.5 上为 \$2.364（Claude Code 为 \$1.331），在表内三个 OpenAI 模型上都不是最便宜，但在两个 GLM 模型上最便宜。
- **50+ 轮长会话**：Claude Opus 5.5 中位成本升至 Claude Code \$8.489、Hermes \$8.402、Kilo \$8.977（Codex 未在正文列出该格），GPT-6 Luna 在四家均为 \$0.200–\$0.262；GLM 5.3 长会话 Codex 为 **\$0.452**，而其余三家为 **\$1.252–\$1.736**（Codex 便宜约 64%–74%，按 1 − 0.452/1.252 等计算）。
- **个体特征与选型建议**：Claude Code 月增约 19T tokens（净增量超过任何其他 CLI Agent）；Kilo Code 是开源替代中采用量最高者；pi 为极简开源终端 Agent（111k tokens/request，无成本数据）；Hermes 适合希望一个长期通用 Agent 兼顾编码与其他工作的人。原文给出的选型表：全仓终端编码先试 Claude Code；通用兼顾编码选 Hermes；Claude Code 替代品选 Kilo Code 或 Codex；紧预算日常会话四家皆可但选 GPT-6 Luna 或 DeepSeek V4.1 Flash；GLM 5.3 长会话选 Codex。
- **Ori Harness 分发**：原文推荐用 `curl -fsSL https://openrouter.ai/labs/ori/install.sh | bash` 安装 Ori，登录后通过 `ori claude` / `ori hermes` / `ori kilo` / `ori pi` / `ori codex` / `ori cline` / `ori omp`（亦支持 `ori opencode`）启动，加 `--model openai/gpt-6-luna` 切换底层模型；`ori harness setup codex` 把 OpenRouter 设置写入 Agent 自身配置（支持 `claude`、`cursor`、`droid`、`pi`），`ori harness reset <agent>` 还原。产品自述，本轮未安装或实测 Ori。
- **更新频率承诺**：app rankings 随流量实时更新，session-cost 每周刷新，文章数字计划每月刷新一次。

## 5. 质疑与独立核算（本库分析）

### 5.1 “模型决定成本”方向成立，但标价列解释力被高估：同价不同成本与价格倒挂

原文叙述强调“In each row, the four agents usually cost about the same… the model decides most of what a session costs”，并给出输入/输出每百万 token 标价。但把表中**标价倍数**与 **Claude Code 会话成本相对 GPT-6 Luna 的倍数**并排核算，偏离非常显著（下表为本库算术推导）：

| Model | 输入 / 输出标价相对 GPT-6 Luna 倍数 | Claude Code 会话成本相对 Luna 倍数 | 四家 Agent 内最高/最低成本比 |
|---|---:|---:|---:|
| GPT-6 Luna | 1.00x / 1.00x | 1.00x | 1.48x |
| Claude Haiku 5.5 | 1.00x / 1.00x | **1.79x** | **4.07x** |
| DeepSeek V4.1 Flash（按高峰价） | 3.00x / 2.40x | 1.12x | 1.33x |
| GLM 5.3 Flash | **0.30x / 0.16x** | **1.58x（反而更贵）** | 1.92x |
| GLM 5.3 | 0.80x / 7.20x | 9.12x | 1.63x |
| GPT-6.1 Sol | 20.00x / 20.00x | 17.75x | 1.16x |
| Gemini 4 Argon | 20.00x / 20.00x | **51.92x** | 1.55x |
| Claude Sonnet 5.5 | 20.00x / 20.00x | 22.25x | 1.43x（3 家已发布中） |
| Claude Opus 5.5 | 40.00x / 40.00x | 55.46x | 1.78x |
| GPT-6 Astra | 100.00x / 100.00x | 115.00x | 1.11x |

三个直接可见的异常：

1. **同为 \$2.00/\$10.00 标价的三个模型，Claude Code 会话成本差近 3 倍**：GPT-6.1 Sol 为 \$0.426、Claude Sonnet 5.5 为 \$0.534、Gemini 4 Argon 为 \$1.246（Argon/Sol = 2.92x）。同理，同为 \$0.10/\$0.50 标价的 GPT-6 Luna 与 Claude Haiku 5.5，会话成本在 Codex 差 2.54x、在 Kilo Code 差 3.47x。说明决定会话成本的不是“模型档位/标价”本身，而是**每个计费类别的实际 token 量**（缓存命中读、缓存写入、未缓存输入、推理/输出 token）与任务分布。
2. **标价低 3.3–6.25 倍，会话成本反而更高**：GLM 5.3 Flash 标价为 \$0.03/\$0.08（Luna 的 0.30x 输入 / 0.16x 输出），但在 Claude Code（\$0.038 vs \$0.024）、Hermes（\$0.035 vs \$0.023）和 Kilo（\$0.048 vs \$0.034）的 10–49 轮会话中位成本都高于 Luna，仅 Codex（\$0.025 vs \$0.026）略低。GLM 5.3 输出标价高达 \$3.60（45 倍于其输入价 \$0.08），但会话成本只有 \$0.152–\$0.248——间接说明在这类会话账单中**海量输入上下文的缓存/重发计费比输出标价更主导**（与 [[20260924-claude-opus-5-5-context-cost]] 报告的 input:output 189:1–324:1 高输入占比方向一致）。
3. **Cross-agent 比值在 Haiku 5.5 上失效**：10 个模型里有 9 个四家最高/最低成本比在 2 倍以内（支持 FAQ 的“通常”说法），但 Haiku 5.5 达 **4.07x**（\$0.118 vs \$0.029）。且原文只报告了各模型行内对比与整体均值比（0.90x/1.08x/1.26x），未说明整体比值是“各模型比值的均值/中位数”还是“中位数之比”，也未给按会话量加权的口径和置信区间。

### 5.2 成本偏离标价的候选机制（本库推理与量级估算，非原文实测）

- **Prompt caching 的读/写价格与命中率未披露**：Coding Agent 每轮重发长前缀，账单高度依赖 cache-read 单价、cache-write 溢价（如部分 Anthropic 通道 5 分钟缓存写入加价）与命中率。原文只列未缓存 input 与 output 标价，缺 cache 价格列与命中率数据，无法解释同价模型成本差与 Kilo 上 Haiku 异常偏高（参见 [[Context-Engineering]] 与 [[20260924-claude-opus-5-5-context-cost]] 对 cache miss 成本的强调）。
- **Codex 的模型相关反差指向 Harness–Provider 链路交互**：Codex 每请求 token 最小（69k vs CC 113k），却在 Opus 5.5 上最贵（\$2.364 vs \$1.331）、在 GLM 5.3 长会话上便宜近 3 倍（\$0.452 vs \$1.252–\$1.736）。合理假设（未实测验证）包括：Codex 默认走 OpenAI Responses API 协议与原生模型对齐最好，跨厂商模型经协议转换或第三方 provider 承载时缓存前缀稳定性/计费方式不同；不同 Harness 的上下文压缩阈值、工具 schema 注入和默认 reasoning effort 改变了输出 token 与缓存失效频率。这说明“同模型换 Agent 只差 0.9–1.26 倍”只是**跨模型平均后的典型值**，具体模型组合下 Harness 可以放大到 2.8–3.8 倍差异。
- **量级粗算佐证缓存的关键作用**：以 Luna 为例，若一个 10–49 轮会话取中位附近约 25 轮、且每轮 prompt 接近其全窗口平均的 113k tokens，则累计输入约 2.8M tokens；即便全部按 Luna \$0.10/M 未缓存价计费也约 \$0.28，而实测中位会话总成本仅 \$0.024。即使考虑 10–49 轮桶内平均轮次与每请求 token 口径差异，这一数量级差距仍指向**大部分输入 token 以低价缓存读计费**（或请求级 token 统计与单会话中位数的分布差异）。原文未提供分解，无法定量归因。
- **55 倍是跨用户中位数之比，不是同任务受控对比**：Opus 5.5 的用户自选任务、推理 effort 默认值、平均轮次在 10–49 桶内的位置，与 Luna 用户并不相同。用户会倾向于把更难/更大上下文任务交给贵模型（self-selection），因此 55x（以及 Opus 50+ 轮的 \$8.4+ vs Luna 的 \$0.2+，约 33–42x）混合了单价差、任务难度选择偏差和 token 消耗差。同理，Hermes Agent 同时是“总 token 量最高（52.54T）”和“同模型会话成本中位最低（0.90x）”的 Agent，并不矛盾：前者由会话次数与多用途流量规模驱动，后者是单会话中位数——而 Hermes 的非编码通用任务占比（作者自己承认“much of its traffic is likely not coding”）很可能拉低了它的会话中位成本，使 0.90x 不能纯读作“Harness 更省 token”。

### 5.3 “Session”与“Turn”跨应用不可直接通约，成本也未对齐成功率

原文一边声明“Each app defines what a session means, so we never pool sessions across apps”，一边又把不同应用的 10–49 轮中位数放在同一列直接比较。如果 Claude Code 的 session 是终端进程生命周期，而 Hermes 的 session 是某条任务线程或跨天持续会话（Hermes 强调跨会话记忆与 long-running agent），“10–49 turns”背后累计的上下文重发量、工具输出长度和压缩次数可能完全不同。此外，原文排除了 BYOK 流量、每个用户最多计 5 个会话、每格最低门槛仅 50 个用户/200 个会话：既可能漏掉重度付费用户的高消耗模式（订阅/BYOK 重度用户），也没有发布方差或分位数区间（只有中位数）。最重要的缺口是**没有分子任务成功率**：一个便宜 40% 但需要用户多开两次会话返工的 Agent/模型，按“每成功交付任务总成本”衡量未必便宜（这一原则与 [[Agentic-Workflow-Token-Efficiency]] 的“按合格任务全成本衡量收益”一致）。

### 5.4 “公开可自行查询”的数据集端点实测需登录鉴权，且历史窗口不可回溯复现

本库于 2026-12-29（UTC 13:04）实测：

- 不带凭据请求原文给出的 `GET https://openrouter.ai/api/v1/datasets/app-rankings?subcategory=cli-agent`，返回 **HTTP 401**，响应体 `{"error":{"message":"No cookie auth credentials found","code":401}}`。
- 不带凭据请求对应的会话成本端点 `GET https://openrouter.ai/api/v1/datasets/session-cost`，同样返回 **HTTP 401**（`No cookie auth credentials found`）。官方 API 文档（[Cost per session by harness and model](https://openrouter.ai/docs/api/api-reference/datasets/cost-per-session-by-harness-and-model)）中的 curl/Python/JS 示例均要求 `Authorization: Bearer <token>` 头，OpenAPI 规范亦声明 security 要求。原文表格注明 CC BY 4.0 许可的是聚合后的榜单表格数据，并不意味着原始 API 匿名开放。
- 即便登录后查询，这类接口返回的也是**当前滚动的 30 天窗口**；随着窗口移动，外部研究者事后无法仅凭该端点复核 2026-10-04 至 11-02 的历史快照，原文也未提供可下载的冻结 CSV/JSON 附件。因此表中数字的可复核性依赖文章自身留存的聚合表格（10 个模型行 + 7 个排名行），完整 627 格数据与分布细节外部无法独立重算。
- **时效性**：截至编译日 2026-12-29，页面 `dateModified` 仍为 2026-12-04；数据窗口结束日（11-02）已过去近 8 周。文中份额和环比只能当作 11 月初的历史快照（例如 Cline -37%、Strix +262% 的动能可能已变），不应作为当前实时采用排名引用。原文“55 times less”在英文表达上也不如“to 1/55th”（降至约 1/55，即便宜约 98.2%）严谨。

### 5.5 内部一致性核验（本库算术复核，通过项）

- 表内 `tokens / requests` 与所列 `Tokens per request` 四舍五入一致（如 CC：44.69T / 397.0M = 112.6k ≈ 113k；Codex：13.20T / 190.2M = 69.4k ≈ 69k）。
- 份额与总量自洽：44.69T / 22.3% ≈ 200.4T，52.54T / 26.3% ≈ 199.8T，与文中“200 trillion”一致；两者之和 97.23T / 200T = 48.615% ≈ 48.6%。
- Claude Code 环比 +74% 对应前窗口约 25.68T，净增约 19.01T，与“added about 19 trillion tokens over the month”一致。
- 本库补充的集中度：top-10 CLI Agent 合计 189.60T（占约 200T 的 **94.8%**，本库加总，原文未写）；其中 7 个专用编码 Agent 合计 121.45T（60.7%），3 个通用/安全 Agent 合计 68.15T（34.1%）。专用编码领域内部呈“一超多强”：Claude Code（44.69T）约为第二名 Kilo Code（23.59T）的 1.90 倍、Codex（13.20T）的 3.38 倍，但其后 pi（+58%）、Codex（+50%）、Kilo（+24%）均高增长而 Cline -37%，头部内部在重排而非静态垄断。

## 6. 跨来源关联与增量认识

### 6.1 补充 Coding-Agents 与 Harness 研究：采用度口径与订阅流量盲区

[[Coding-Agents]] 已有的市场份额类证据来自 GitHub/OpenRank 配置痕迹（如某样本中 Claude Code 81% 配置痕迹）与企业自报部署占比，并明确指出“配置痕迹不是实际运行或市场份额”。本文提供了另一类观测面——**网关侧实际推理 token 消耗与请求数**，且覆盖跨模型 harness 使用（开发者把 Claude Code 跑在非 Anthropic 模型上、把 Codex 跑在 Claude/Gemini/GLM 上）。它的独特价值恰恰在于原来自述的三大局限之一：Anthropic 订阅渠道被排除，意味着这 44.69T 衡量的是 **Claude Code Harness 在开放 API/第三方模型市场上的吸引力**，而不是 Anthropic 整体商业盘子的份额。Harness 与模型供应商可分离组合，呼应 [[Agent-Harness]]、[[Harness-Engineering]] 中“Agent = Model + Harness 是构成简写”的观点——但本表的成本交互（Codex 在 GLM 上省、在 Opus 上贵）进一步说明 **Model 与 Harness 不是可随意正交替换的独立变量**，其计费与缓存协议适配会共同改变成本。

### 6.2 与 Token 供应链及路由理论的互证与张力

- [[20260926-latentspace-openrouter]] 中 Alex Atallah 把 OpenRouter 定位为模型 SKU 的 marketplace，并提出“humans as router”（开发者手工选模型是自动路由前身）以及 OpenClaw heartbeat 应按价值密度路由到不同成本模型。本文的 55x 模型成本差与“先用候选模型在自有仓库真实任务上跑两三个对比”的建议，正是这一 marketplace 逻辑的实证材料；Ori Harness 的 `--model` 一键切换则把“切换权”产品化为 harness 层的默认能力（参见 [[Token-Supply-Chain]] 与 [[Enterprise-AI-Model-Sourcing]] 中的 switching right）。
- 但与 [[20260926-latentspace-openrouter]] 强调的“按任务/动作路由不同模型”（heartbeat 用便宜模型、难任务用强模型）相比，本文的**会话级中位数对比是粗粒度的**：同一 session 内若做模型路由或子代理分流，按 app+model 聚合的 session-cost 格子反而看不清单任务混部效果。且本文显示低价模型（Luna、DeepSeek Flash）在 50+ 轮长会话仍只要 \$0.2 左右，意味着简单/低价值高频动作路由到小模型有巨大的成本压缩空间（参见 [[Specialized-Small-Models]]、[[Token-Maxing]] 的边界讨论），但也再次提醒：**按 token 或会话省钱必须以任务验收成功为前提**，否则容易落入 [[Goodharts-Law]]（把会话中位成本当成优化目标，忽略失败返工和审查成本）。

### 6.3 与 OpenRouter 自家 RAG/CAG 及 Memory 实验的方法论对照

本库刚编译的同一发布方材料——[[20261202-openrouter-rag-vs-cag]] 和 [[20261204-openrouter-agent-memory-designs]]——都是**合成受控实验**（固定任务集、植入事实、精确判分），优点是因果可比、缺点是生态效度受限；本文则相反，使用**真实生产流量的观测中位数**，生态效度高但混杂了任务选择、用户分布与协议差异。三者放在一起给出一个互补的研究方法组合：生产流量统计适合发现“成本结构量级差与异常点”（如同价模型 3 倍差、GLM 5.3 上 Codex 反常便宜），要解释这些异常背后的机制（缓存命中率、reasoning effort、上下文压缩策略），仍需回到受控实验与细粒度计费遥测（cache_read / cache_write / output tokens 分列）去拆解。
