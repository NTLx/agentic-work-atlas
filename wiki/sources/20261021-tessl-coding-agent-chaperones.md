---
type: source-summary
title: "There Aren’t Enough Chaperones for All Your Coding Agents"
canonical_url: "https://tessl.io/blog/there-arent-enough-chaperones-for-all-your-coding-agents"
raw_state: index
original_raw_file: "20261021-tessl-coding-agent-chaperones.md"
original_body_sha256: "11765ef9c642863850e6486416eca1afda5a62099bbcafb817e8bfcbad9aa554"
indexed_at: "2026-10-22T09:55:17+08:00"
created: 2026-10-22
updated: 2026-11-28
tags:
  - source-summary
  - coding-agents
  - engineering-management
  - verification
evidence_level: medium
claim_type: mixed
source_locator: "正文：The agent trust problem, in two charts；The review bottleneck is an ROI problem；How to build trust faster。"
---

# There Aren’t Enough Chaperones for All Your Coding Agents

## 编译摘要

### 1. 浓缩

- **核心结论 1**：Coding Agent 的 adoption 已明显快于 autonomous review / merge。文章引用 Jellyfish 的 2026-09 数据：覆盖约 30 万工程师、1,300 家公司和 1 亿+ PR；2026-09公司分位数：agent参与作者的merged PR中位22%、P90 53%；仅AI审查的merged PR中位0.6%、P90约9%。两者均为每公司merged PR分母，并非Agent PR的条件审查/合并率；仅AI review不证明Agent点击合并或自动部署。
- **核心结论 2**：作者以生成和业务产出增长差距、审查负担提出review bottleneck解释；未直接测量所有验证环节产能或识别因果。作者称 2026 年整体 PR 数约翻倍，而 features shipped 等产品输出只增加约 40–50%；agent-authored PR 的 abandon rate 约 40%，人类 PR 约 20%，而成功 merge 的 agent PR 所需 human reviews 在一年内增加到两倍以上。
- **核心结论 3**：问题不是“人类审查是否合理”，而是如果每个 Agent 产物都必须按同等强度人工检查，Agent throughput 会把稀缺的人类 attention 变成系统上限。
- **核心结论 4**：作者将部分高自治团队的经验归于平台化：按风险 routing 工作、sandbox/staging、自动化测试，再逐步放宽 human gate。也就是先提高可验证性与可控性，再提高 autonomy。

### 2. 质疑

- 数据来自 Jellyfish 平台覆盖的客户样本，不能当作全球软件行业的随机样本；“median company”只代表该观测集合。
- “autonomous agent activity”“agentically merged PRs”“product output”等指标依赖 Jellyfish 的内部识别和归因口径，文章没有给出完整 measurement methodology 或置信区间。
- PR 数量翻倍与产品输出增长较慢之间存在相关性，但文章没有做因果识别；需求结构、团队规模、产品周期或宏观变化都可能解释一部分差异。
- agent PR abandon rate 高不一定意味着 Agent 质量差两倍；Agent 可能被更多用于探索性、低成本、可放弃任务。

### 3. 对标与约束

- **与 [[AI-Native-Engineering-Org]] 的连接**：该来源为“生成不再是主要瓶颈，review/verification 成为新瓶颈”提供了罕见的大样本生产数据锚点。
- **与 [[Software-Development-Autonomy-Levels]] 的连接**：两种不同指标的差距可提示研究代码生成与审查方式的演化，但不直接映射自治等级或给出Agent PR无需人工审查的比例。
- **与 [[Agent-Verification]] 的连接**：可扩展监督的方向不是简单增加 reviewer，而是提高 low-risk routing、自动 oracle、sandbox 和 staged deployment 的覆盖率，把人工注意力留给不可自动判定的高风险变更。
- **硬边界**：任何“减少 human review”都必须按 risk class 分层；文章没有证明 9% agent-only merge 的团队在长期 defect/security/outage 指标上优于或等同于人工审查团队。

## 回核与时间口径（2026-11-28）

直接取得[Tessl原文](https://tessl.io/blog/there-arent-enough-chaperones-for-all-your-coding-agents)（2026-10-21），作者Nicholas Arcolano为Jellyfish研究负责人，30万工程师/1300公司/1亿PR是平台可见规模，不是每个统计的实际样本量。9月原文图注、正文22/53%与0.6/9%保留为历史口径；未独立读取图表数据或计算分位数。核[Jellyfish当前月报](https://jellyfish.co/ai-engineering-trends/)的10月数据和定义：Agent参与以开PR或commit的Agent身份识别，中位35%、领先公司67%；agentic-merged指任意来源merged PR的审查活动仅AI，中位0.7%、领先10%。不识别线下审查、人类点击合并或生产部署，两个比例不可相除，9月/10月样本是否匹配未披露。原文40/20%未合并率、PR约2x及产品输出+40–50%、每个已合并Agent PR人工review数倍增为观察性报告，无完整分母与成本/质量因果分析。另核[H1研究](https://jellyfish.co/state-of-ai-software-engineering/)称其Claude Code agentic workflow分类下H1后段merge率差距收敛，与10月文章采用的群体、期间及定义不完全同一；保留差异而非擅自调和或宣称矛盾已解决。月报Cost per PR分母为人类创建且合并的PR；bug rate为每100 merged PR对应跟踪器新增bug数，均非真实全部业务成本或部署后缺陷率。未取得原始样本、逐条验证分类或独立复算。原index及hash保持不动。

**本库综合**：按任务风险、实际验收结果、人员负担、返工和成本测量自动审查效用；不能从仅AI审查比例推导安全、部署自治或最佳目标比例。不同研究期间、群体与统计定义不混合。

## 关联概念

- [[AI-Native-Engineering-Org]]
- [[Software-Development-Autonomy-Levels]]
- [[Agent-Verification]]
- [[Agentic-Engineering]]
