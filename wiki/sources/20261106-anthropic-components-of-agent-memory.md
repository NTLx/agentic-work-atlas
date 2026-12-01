---
type: source-summary
title: "The components of agent memory"
canonical_url: "https://www.anthropic.com/research/components-of-agent-memory"
raw_state: index
original_raw_file: "20261106-anthropic-components-of-agent-memory.md"
original_body_sha256: "65b86454b47b47d98be10b253fe84b1e188f2daa2f4d3c9e411ec7f1f1d3f5fc"
indexed_at: "2026-12-01T04:53:25Z"
created: 2026-12-01
updated: 2026-12-01
tags:
  - source-summary
  - memory-system
  - knowledge-management
  - context-engineering
evidence_level: medium
claim_type: mixed
source_locator:
  - "Memory notes; Memory can be a prediction about what the future will need (Figs. 1–3)"
  - "Claude has learned to judge salience; Steering Claude to write memory (Figs. 4–5)"
  - "Dreaming can correct memory (Figs. 6–8)"
  - "Dreaming can build new memory representations (Figs. 9–12)"
  - "Dreaming can promote notes up the memory hierarchy (Fig. 13)"
  - "Dreaming can focus memory on a specific goal (Fig. 14)"
  - "Dreaming can fill in gaps a session leaves behind (Fig. 15)"
  - "Thinking backward, looking forward"
---

# The components of agent memory

Anthropic Engineering，Lance Martin，2026-11-06。2026-12-01 读取官方正文及图表文字说明。本文为厂商工程研究，所述模型和评测条件限定于报告的实验；未独立复跑。与本库既有 [[20261113-anthropic-building-always-on-agents]]、[[20260413-llm-wiki]] 互补，前者的记忆内容分类与本篇的表示/加载层次是不同维度。相关 cookbook 仅作延伸入口，本轮未审查实现。

Raw 生命周期：官方全文和图表说明可从 canonical URL 回查，保留来源索引；Registry 的 body_sha256 对应本次临时来源登记记录，不是原始网页正文的哈希。

## 编译摘要

### 1. 浓缩

#### 跨会话记忆的层次与学习闭环

Anthropic 将 agent memory 限定为从交互和任务经验获得、跨会话保存、日后可以读入的上下文，排除参数训练、单会话 in-context learning 和用于继续当前任务的 compaction。Figure 1 按访问和抽象层次区分可搜索 transcripts、memory notes、Wiki 等 representations、会话启动时 injected context。Dreaming 是跨层整理的过程，不是第五个同类存储层。即时笔记有时效优势但抢占任务注意力；离线处理可跨会话归纳但延迟可用，并耗计算。

CL-Bench 1.0 的一个数据库问答任务中，模型每次从新会话开始，持久记忆目录可以跨会话读写，答后提供正确答案。Figure 3 报告平均 reward（无记忆→有记忆）：

| 模型 | Stateless | Memory | 差值 |
|---|---:|---:|---:|
| Opus 5.5 | .655 | .838 | +.183 |
| Sonnet 5.5 | .644 | .833 | +.189 |
| Opus 5 | .564 | .828 | +.264 |
| Opus 4.7 | .383 | .700 | +.317 |
| Sonnet 5 | .306 | .610 | +.304 |
| Sonnet 4.6 | .330 | .364 | +.034 |

这些是特定任务的 reward 而非整个 CL-Bench 成绩。较旧模型容易记录未经检验的猜测，较强模型会记录规则、证据、先前答案和已发现陷阱。明确要求 Sonnet 4.6 读记忆及检验猜测后 reward 达 .641（Figure 5）；仅记录失败的规则反而令 Opus 5 和 4.7 的记忆增益分别减少 .234、.150。规则粒度应匹配模型能力，而非机械增加 prompt 条款。Sonnet 5 在未专门提示时约 9/10 次读记忆，Sonnet 4.6 不到半数（作者观察）。

#### 记忆价值在显著性、时效和可纠错性，不在体积

Pokémon Red 实验（Figure 4）在约一万步时比较各一次运行：Sonnet 3.7 有 413 个文件、225 个目录、977,930 字符、1 枚徽章；Fable 5 有 10 个文件（含 global.md）、43,406 字符、4 枚徽章。模型和行为均变化，不能将全部进度差归因于记忆体积。屏幕可直接查询的钱包余额及位置不宜重复保存；策略、目标、路线及经检验的经验才值得写入。七次捕获失败之后调整按键等待时间的笔记只是单次观察，不是已验证的游戏规律。

Figures 6–8：错误的 Mt. Moon 方位和完成笔记误导后续行动。Dreaming 回查 transcript、改写笔记后，示例运行在累计 1,935 次动作达到 Cerulean City；未经校正和无记忆的运行未到达（图示 3,000 actions 范围）。记录有助于校正，不意味着 transcript 中所有陈述都是真实状态；必须区分环境观测与模型的错误推断。

#### Wiki 的实测增益依赖任务与检索组合

Figures 9–10：Stainless 内部资料约 35 万文件、4.2 亿 tokens，25 个问题；Opus 5 分 128 个连续会话探索、编写/修正链接页、合并重复并核源，通过共享日志协同。图中 2M→128M dreaming tokens、2→128 sessions 的指标：

| 方法 | 初期 graded criteria | 后期 graded criteria |
|---|---:|---:|
| Wiki only | 13% | 48% |
| Search only | 53% | 53% |
| Wiki + Search | 54% | 61% |

最终组合相对纯搜索提高 8 个百分点，报告每问约省 20,000 tokens；Wiki only 仍低于纯搜索 5 个百分点。示例 Wiki 由 103 页/766 链接变为 222 页/12,893 链接，属于示例图结构，不是知识正确性指标。Figure 11 的并购题集 24 问中逾半需跨文档，部分需判断/计算，作者报告相关项目 73%（Search）→87%（Wiki）；另一 LAB task 多数标准可单文档查得，未见明显增益。Figure 12 反例：10 文件/115 KB 生成 68 页/255 链接/203 KB（约 1.77 倍原文本），未有效抽象，且存在孤立页面。

#### 晋升、并发写入和二次维护

Figure 13：仅把少量高价值内容提前加载，其他细节按需查；注入错误会跨会话传播，注入不保证遵循。文中 Claude Code auto memory 例为 MEMORY.md 首 200 行或 25 KB，属产品机制而非通用预算。

Figure 14：并行 Agent 汇总合同到同页，覆盖彼此写入且摘要丢细节，生成简报仅满足 41/57（72%）评分事实。基于失败反思修改生成指令，每份合同由单 Agent 负责、独立页面并保真保留条款，57/57（100%）。这是写入所有权和表示方式的联合修改，未拆开两者效应，不代表一般 Wiki 可达满分。Figure 15：另一次二轮整理将六页的九个失效链接指向已有正确页，并加三页（含索引）；38 页/225 links→41 页/278 links。修复结构不自动证明回答质量。

### 2. 质疑

- **小样本、归因与指标**：CL-Bench 数值仅一个数据库任务，受正确答案反馈和模型能力影响；Pokémon 对照非多种子受控消融；Stainless 25 问及并购 24 问不代表任意企业/研究语料。未见完整分数分布、置信区间、问题样本与所有实验配置，不推断统计显著性、跨模型因果或总体生产收益。
- **成本边界**：128M 后台 token 与每问约 20K 的节省分属建设/维护及查询阶段；原文没有完整初始成本、长期更新负担、平均问答频率、定价或人工复核成本。不能从查询节省推得总成本必降；只有在固定质量和相同 token/模型成本等简化条件下才可估算摊销。
- **图不是语义或证据保证**：222 页/12,893 链接仅是图示；密度高可能反映冗余，不能推出知识图谱数据库、GraphRAG 或某存储后端优于 Markdown。图的链接计数定义、有效边比例、检索召回与代价均须另测。
- **记忆注入是放大器**：不能把过去正确一次的事实永久升级为指令；时间、适用条件、来源、授权和独立反馈缺失时，反思可能巩固错误。检索 transcript 并不自动解决外部状态真实性、污染、撤销、隐私和跨主体权限。
- **治理不能只交给模型**：灵活的 salience 选择适用于内容判断，不意味着放松权限、并发控制、证据保真或质量门。合同实验同时改变了分工、文件粒度和复制方式；不能得出所有知识都需逐字保存，亦不能把法律条款摘要直接作为正式条款解释。
- **机制而非生物学同一性**：海马、睡眠 replay 仅启发外部记忆整理，不是模型权重学习或模拟大脑的证据。

### 3. 对标

- **判断（综合）：LLM Wiki 是受控的预计算语义层，而不是原始检索替代。** [[LLM-Wiki]] 与 [[RAG-vs-LLM-Wiki]] 的互补观点得到有限任务的对照证据；本库 Knowledge Utility Eval 可分 direct lookup、跨源综合、反证/冲突、时效问题，固定来源快照和模型，比较 search-only、wiki-only、wiki+search，测正确性、可回溯率、token、延迟及维护成本。不要把论文的 61%/53% 直接当作本库基线；本轮未运行本库 eval。
- **判断（综合）：晋升不是记录，而是可证伪预测的验证。** [[Memory-Architecture]]、[[Memory-Synthesis]] 中，区分当下事实、已证实且可迁移的规则、待检假说；失败归因经真实反馈再晋升，成功经验也可能有价值。可直接读权威业务状态则留指针，按需回查；注入层应保持精简、可撤回、经独立授权，不能把证据与执行指令混同。
- **判断（综合）：并发编译应围绕写入所有权而非自由改同一共享页。** 按 source/对象划分 bounded work unit，以 revision/CAS 防止 lost update，显式归并、dedup 与引用回查；在条款等关键精确内容保留证据定位及必要的原样数据。结构验收与知识效用独立。与 [[Agent-Knowledge-Management]]、[[Verifiable-Agent-Engineering]] 一致。
- **判断（综合）：后台消化由收益和风险驱动，不做无差别重写。** 当前 LLM Wiki 的 clip→compile、周期性治理、research 与 Utility Eval 可作为对应实现；将高访问、高时效风险、已知冲突、失效导航作为候选优先级。每次维护需说明增量收益、误删除/误合并边界及复核成本。Anthropic 报告不要求采用固定 cadence 或额外数据库，也未验证本库自动化运行状态。

### 关联概念

- [[LLM-Wiki]]、[[RAG-vs-LLM-Wiki]]、[[Knowledge-Compilation]]
- [[Memory-Architecture]]、[[Memory-Synthesis]]、[[Multi-Layer-Memory]]
- [[Agent-Knowledge-Management]]、[[Progressive-Disclosure]]、[[Evaluation-Integrity]]
- [[Staleness-Problem]]、[[Shared-Memory-Contamination]]

编译方式：direct execution，Skill none；优先更新 LLM-Wiki 与 Memory-Architecture，不新增实体、不触发 research 工单或修改 Schema/自动化。evidence_level medium（官方单来源、受限实验），claim_type mixed。图表数值来自原文公开图文；未独立取得原始轨迹、评分表、复跑 cookbook 或审计模型实现。
