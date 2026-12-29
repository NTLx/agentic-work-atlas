---
type: entity
title: Agentic Workflow Token Efficiency
aliases:
  - Agentic Workflow Token Efficiency
  - Token Efficiency
definition: "在满足任务质量、权限和可靠性约束下，测量并减少Agent完成有效工作所需的推理、上下文、工具及其他运行成本；Token是成本信号而非价值指标。"
created: 2026-05-09
updated: 2026-12-29
tags:
  - Agentic-Engineering
  - cost-optimization
  - DevOps
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Agentic-Engineering]]"
  - "[[Agent-Workflow-Patterns]]"
  - "[[Agent-PR-Review]]"
  - "[[Token-Maxing]]"
  - "[[Enterprise-AI-Rationing]]"
  - "[[Specialized-Small-Models]]"
  - "[[Agent-Optimized-CLI]]"
  - "[[Software-Factory]]"
  - "[[Context-Engineering]]"
  - "[[Code-Cleanliness-Agent-Footprint]]"
  - "[[Minimal-Pair-Evaluation]]"
source_raw:
  - "[[20261207-openrouter-deepseek-vs-claude]]"
  - "[[Improving token efficiency in GitHub Agentic Workflows]]"
  - "[[20260902-github-ai-coding-cost-efficiency]]"
  - "[[20260530-cursor-developer-habits-report]]"
  - "[[20260528-corporate-america-ai-rationing]]"
  - "[[20260606-the-minimill-of-ai]]"
  - "[[Designing the hf CLI as an agent-optimized way to work with the Hub]]"
  - "[[202605-code-cleanliness-coding-agents-minimal-pair.pdf]]"
  - "[[20260813-pl-tokens-token-efficiency]]"
  - "[[20260828-uber-software-factory]]"
  - "[[20260924-claude-opus-5-5-context-cost]]"
  - "[[20261123-gemini-api-file-slicing]]"
  - "[[20261204-openrouter-ai-coding-agents-usage-cost]]"
---

# Agentic-Workflow-Token-Efficiency（Agentic Workflow Token 效率）

### OpenRouter：会话中位成本与固定任务真实运行价并非同一个 estimand（2026-12）

[[20261207-openrouter-deepseek-vs-claude]] 在 OpenRouter 的 Claude Code 10–49 turns 付费会话（截至 2026-11-01 的 30 天）报告中位模型费：DeepSeek Flash 1017 **0.027 美元**、Claude Haiku 5.5 **0.043**、Sonnet 5.5 **0.53**、Opus 5.5 **1.33**。但固定 ledger 任务、Claude Code 2.1.294、每模型两次 10/10 hidden tests 时，**Haiku 反而比 DeepSeek 官方峰值价便宜**（Haiku 0.012/0.016，Flash 0.019/0.020 美元）；Flash 在官方非峰值价格下可改变排序。这不是数据冲突：前者为**不同用户自选任务**的中位数，后者是**同一规格任务**的两次样本；缓存读价、prompt 长度、输出、峰谷价及工具协议决定实际计费。文章记录 Flash 官方 cache-read 0.006 美元/M，而 Haiku 为 0.01 美元/M；仅比较 input/output 标价会遗漏主要机制。

另需防止把这篇与 [[20261204-openrouter-ai-coding-agents-usage-cost]] 的 0.027/0.043/0.534/1.331 看成独立重复实验：**平台、窗口和 Claude Code 成本系列高度重合**。会话成本差约 20/49 倍并不代表单位合格任务节省对应倍数。以匹配任务的可验结果和全成本为主指标，包括失败/重跑、人工与实际供应商账单；只有两次通过的任务不足以推断尾部风险。历史价格不得当作今日的报价。


> [!definition] 定义
> 在满足任务质量、权限和可靠性约束下，测量并减少Agent完成有效工作所需的推理、上下文、工具及其他运行成本。原始token、价格加权成本、成功交付成本和业务价值是不同指标。

## 关键数据点

### GitHub：先观测、再改动、再验证

[[Improving token efficiency in GitHub Agentic Workflows]]：本地Raw全文及[官方2026-05-07文、05-13修订](https://github.blog/ai-and-ml/github-copilot/improving-token-efficiency-in-github-agentic-workflows/)回核。代理按调用记录input/output/cache-read/cache-write/model/provider/time到token-usage.jsonl；Auditor找异常与高频高成本工作流，Optimizer读源码和日志提issue，二者成本也计入报告。

- 12生产工作流，9接受建议，正式图表仅5个在前后各至少8次运行的工作流。修订后ET：Auto-Triage −62%（109次post），Daily Compiler Quality −19%（12次），Community Attribution −37%（8次），Security Guard −43%，Smoke Claude −59%。旧Raw takeaway中的−44%、−60%、−79%已由官网修正，不能混用。Auto-Triage平均6.8次/日、最多15，约7.8M ET节省是以历史率估算，不是账单对照。
- 40工具schema约10–15KB、烟测裁剪每call少8–12KB，为该配置的上下文字节估算，不是所有MCP必有开销；Community Attribution八个未用工具移除未降低ET。动态发现、缓存和工具调用协议会改变开销。
- 确定性预取可省模型轮次，运行时CLI代理仍可能由模型发起并读取结果；CLI不天然比MCP省token或更安全。作者方案保持凭证不暴露。一次工具误用342次、一次配置错误64轮回退为具体诊断案例，未量化后者改善。
- ET历史近似：ET=m×(I+0.1C+4O)，I新输入、C缓存读取、O输出；m取Haiku 0.25、Sonnet 1、Opus 5。公式未单列cache-write且价格权重有时效，不作当前计费。Contribution Check ET+5%伴随负载变化，作者解释而非独立因果。轮次、输出量和工具完成率是过程信号，作者明确缺ground truth。

### Anthropic：上下文及缓存经济

[[20260924-claude-opus-5-5-context-cost]]：[官方2026-09-24](https://claude.com/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context) March–September 2026产品聚合数据，prompts/session稳定，工作时长/prompt 3.3倍、model calls/prompt增逾40%、中断少68%、context/request 2.6倍、input:output 189:1→324:1。文中未披露样本、完整分母、分布；不能推为全部用户或市场变化。相对Opus 5输入/输出价降20%、cached read价降60%，典型按token工作负载约降40%为厂商估计；输入cache miss下降逾50%为多项Claude Code改动合并结果，非命中率增加50个百分点。Zeta Labs约半成本及两倍最难任务完成是客户案例。新模型effort切换可保持cache，fork继承、TTL按实际版本/渠道核，不泛化历史配置或价格。

### 其他来源的可迁移启发（非统一排名）

- [[20260902-github-ai-coding-cost-efficiency]]（已核编译回读）：RTK集成曾因丢信息增加重读；选择性压缩、移除不再有用的行号、task prompt行为回归、批量后台结果交付。离线/线上、每session/活跃小时、AI Credits是不同口径，四组实验不可默认相加。
- [[20260828-uber-software-factory]]（已核编译回读）：以真实工作benchmark比较质量/可靠性/成本，gateway按需工具、code-mode批处理、缓存TTL与组织图谱。固定模型每千请求峰值−34%、每session峰值−52%仍非每成功任务成本；SQL和graph grounding示例非总体效果，基础设施与安全成本未披露。server和tool计数不混用。
- [[Code-Cleanliness-Agent-Footprint]]（第78轮核原文）：特定660次试验中，过滤后input−7.1%、output−8.5%、回访−33.8%，隐藏测试比例非成功率、差异不证明等效。未测账单与长期ROI；非固定第四杠杆。
- [[Designing the hf CLI as an agent-optimized way to work with the Hub]]（第80轮核原文）：特定Hub任务中底层API/SDK聚合token为CLI的1.3–1.8倍，多步个案最高6倍，简单读取亦有更低消耗反例；skill减少约三成命令但token相近或略升。[[20260606-the-minimill-of-ai]]（第80轮核原文）：个人系统双队列正文报告吞吐+25%，官网导语称三倍，口径未解；无独立质量/成本对照。[[20260813-pl-tokens-token-efficiency]]（第83轮核原文及MirrorCode v1 §3.2/Table5）：Zstd/Pandoc未显示静动态语言普遍优势；MirrorCode已解决任务中Opus4.7/GPT-5.5语言token倍率最大最小比1.64/1.63，条件化成功且任务/模型特定。短源码不等于低总成本，也不证明语言无关；需核真实质量、安全、维护及全部尝试成本。[[20260530-cursor-developer-habits-report]]、[[20260528-corporate-america-ai-rationing]] 保留来源入口，不以旧9倍/7倍建立通用排序。Vercel历史67%降幅本轮未复访，原链接保留为待核入口：https://vercel.com/changelog/vercel-agent-sessions-now-cost-67-percent-less 。
- [[20261123-gemini-api-file-slicing]]（Provider-specific 多模态上下文预算策略，已核[Google 2026-11-23 官方原文](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/)）：以服务端按页码、工作表/单元格、时间区间、内容层与分辨率/fps 切片并复用 Files API URI，替代一次性全文件摄入或客户端沙箱渲染（详细接口与参数见 [[Context-Engineering]]）。应采取“先低成本文本/转录/低分辨率定位，再局部高精度读取”的两段式策略，并与全文件或 golden set 共同核验内容覆盖、关键信息召回、答案正确性及总 token/费用/延迟，避免只压低 token 而漏读关键信息；文中引述的早期合作方降幅（如文本抽取 skimming 比整页渲染少用 14× token）属首发公告引述且仅限 Gemini API 特定环境，不得外推至其他模型平台或任务。

### OpenRouter：真实流量会话成本横截面与标价失真（2026-12 补充）

[[20261204-openrouter-ai-coding-agents-usage-cost]]（OpenRouter 2026-12-04 博文，成本窗口至 2026-11-01，627 个已发布 agent×model×轮次档格子，每格 ≥200 会话且 ≥50 用户、每用户最多计 5 会话、排除 BYOK）：

- **换模型的典型杠杆大于换 Harness，但非线性**：10–49 轮会话在 Claude Code 中从 Claude Opus 5.5 换到 GPT-6 Luna 中位成本由 \$1.331 降至 \$0.024（55.5x）；同模型下 Hermes/Codex/Kilo 相对 Claude Code 的整体比为 0.90x/1.08x/1.26x，9/10 模型的四家最高最低比 <2x，但 Haiku 5.5 达 4.07x（\$0.118 vs \$0.029）。单模型组合上 Codex 在 50+ 轮 GLM 5.3 比另三家便宜 64%–74%（\$0.452 vs \$1.252–\$1.736），在 10–49 轮 Opus 5.5 反而最贵（\$2.364 vs \$1.331）——Harness 成本与模型/provider 缓存及协议链路存在交互。
- **会话成本 ≠ 标价 × 简单比例**：同为 \$2.00/\$10.00 标价的 Sol、Sonnet 5.5、Argon，Claude Code 会话中位成本分别为 \$0.426、\$0.534、\$1.246（最高/最低 2.92x）；同为 \$0.10/\$0.50 的 Luna 与 Haiku 5.5 成本可差 1.26x–3.47x；GLM 5.3 Flash 标价仅为 Luna 的 0.30x/0.16x，却在 4 家中的 3 家会话中位成本高于 Luna。原文未披露 cache-read/cache-write 价格与命中率、推理 token 量与 effort，故标价列解释力有限；同时各 app 自行定义 session，跨 app 比较默认了口径可通约，且跨用户中位数混合了任务自选择偏差。
- **成本对比不含质量与返工**：原文明确只统计模型推理费、不含 web search/文件工具费，未测同任务代码质量或成功率；会话中位成本低不等于单位成功任务成本低。两个数据集 API 于 2026-12-29 实测匿名访问均返回 401（需 cookie 登录或 Bearer token），且滚动窗口不可回溯复核历史月份快照。

## 前提与局限性

| 优化层 | 实施与核验 |
|---|---|
| 观测 | 按任务/尝试/调用记录模型版本、实际计费类别、工具、缓存、失败、延迟及终态；审计器自身也算成本 |
| 工作流 | 合并真正重复的读取，稳定数据可预取，按任务相关性裁剪；保留权限检查及必要信息恢复路径 |
| 上下文 | 测有效前缀复用、cache-read/write/miss、压缩前后任务质量及生命周期；不以最大命中率为唯一目标 |
| 模型与路由 | 在同代表性任务/合同下比较成功率、成本、延迟、尾部失败；失败转派与重复尝试计入 |
| 产物及组织 | 依代码导航、真实依赖、工作流重叠和审查容量诊断；避免人为减少回访、检查或高价值工作 |

- 实际经济性：按供应商账单中的互斥计费类别和适用价格求和，加入运行、审核、返工等成本；同时报告验收率、单位成功任务成本及失败分布（无成功时不定义该比率）。业务价值另测，参见[[Input-Output-Outcome]]。
- Token异常是候选诊断信号，不证明架构腐烂；模型、负载、工具、价格、缓存、失败与需求可能同时变化。比较匹配任务，必要时分层及配对重复。优化前后都保留独立验收及安全门禁，不通过削弱oracle制造降本。
- 本轮删除旧拟人圆桌、热力学/Transformer类比推导及无可追溯行业红线、DORA无反噬、代码缺陷统计等断言；未对其原始研究复核。保留历史Git及来源入口，非宣称反向结论。
- 主要依据为厂商实践和有限研究；未复跑工作流、对账、实测当前部署或证明跨场景最优。无需为小规模系统照搬全套审计设施。

## 关联概念

- [[Agentic-Engineering]]、[[Agent-Workflow-Patterns]]、[[Agent-PR-Review]]、[[Agent-Optimized-CLI]] — 工作流与工具。
- [[Context-Engineering]]、[[Code-Cleanliness-Agent-Footprint]]、[[Minimal-Pair-Evaluation]] — 可控成本与证据。
- [[Token-Maxing]]、[[Enterprise-AI-Rationing]]、[[Specialized-Small-Models]]、[[Software-Factory]] — 资源分配及边界。
- [[Goodharts-Law]]、[[Verifiability]] — 指标、质量和验收。
