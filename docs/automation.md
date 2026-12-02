# 每周知识代谢与知识晋升

本文件是当前自动化集成协议，不是核心知识 Schema。核心知识操作以根 README 与 schema/compile.md、knowledge.md、research.md、audit.md 为准。

本协议定义外部 intelligence 如何进入现有 `clip → compile`、Research 与维护工作；它不是新知识生命周期、第五个日常环节或独立状态系统。

## 角色与执行边界

知识职责链（Daily / Weekly / Hourly / Monthly 表示逻辑职责及队列路由，而非四套专属 ChatGPT 定时任务）：`Daily Evidence Discovery → work_events(canonical candidate lineage) → ai_work_queue(worker=weekly, kind=knowledge_promotion_review) → ChatGPT Weekly Promotion / Research Decision → work_events(promotion manifest) + ai_work_queue(worker=hourly, kind=wiki_compile) → ChatGPT Hourly Integration → VPS ServerFS MCP（直接仓库操作） → 本仓库稳定知识 → ChatGPT Monthly Knowledge Governance`。

- **Daily** 执行 intelligence discovery、verification 与 canonicalization；完整报告以 Markdown 交付，机器可消费的候选语义与 lineage 通过 `work_events` 的 canonical candidate Event 持久化。Daily 不直接决定耐久知识保留，也不生成 sidecar / Daily GitHub artifact 作为知识代谢接口。
- **Weekly** 是自动发现候选的唯一 Promotion Gate 与 Promotion 前 evidence-gap resolution 层：审阅 canonicalized 候选、检查现有 Wiki coverage、由当前 ChatGPT 直接完成必要的有界补研，最终决定 `promote`、`research_needed` 或 `ignore`。只有 `promote` 才创建 `worker=hourly, kind=wiki_compile`；完整 promotion manifest 持久化为 `work_events` Event，并由 queue 的 `source_event_id` 引用。Weekly 不创建 `wiki_research` 或 `wiki_maintenance`。
- **Hourly** 是可恢复 Integration Gate，只执行已有有效 Promotion Manifest 且边界冻结的 `wiki_compile`。clip、compile、lint、registry 与必要 Git 操作由 ChatGPT 本身通过直接非 Agent 工具完成；跨运行恢复依赖 `work_id` / `correlation_id`、`source_event_id` 指向的 promotion manifest、队列状态、仓库当前状态与已有 commit，而不是服务器侧 Agent task。Hourly 不承担 Promotion、开放式研究或既有知识治理；对已批准文章必须深度研究，必要核证及关联分析不属于另开研究工单。
- **ServerFS MCP / 本仓库** 是 repository-local Integration / Governance 的直接工具通道：ChatGPT 使用 ServerFS MCP 当前直接暴露的文件、Repo Actions 与核心 repository/Git 能力读取、创建、修改仓库内容。ServerFS 不作为二次 AI Agent 编排层，也不替 ChatGPT 再调用服务器上的 AI Agent；如果某个必要步骤没有直接暴露的非 Agent 能力，应显式返回 `blocked` 或保留待完成步骤，而不是把任务静默委派给服务器 AI Agent。
- **Monthly** 是 Knowledge Governance Layer：直接评估并治理已经存在于本仓库的稳定知识，包括 utility、merge、supersede、stale/orphan、alias、relationship/structure、provenance continuity 与 knowledge debt。Monthly 不把 `wiki_maintenance` 派给 Hourly；若治理暴露出新的来源、事实或稳定知识命题，则创建窄范围 `worker=weekly` evidence / promotion work，重新进入 Weekly Gate。

`work_events`、queue 与 work recovery 是外部运行状态。本仓库不复制其状态，不新增运行表、注册表或周度运行账本。Daily 通过 `work_events` 提供已验证、已 canonicalize 的候选语义；Weekly 通过 `work_events` 提供 promotion decision 与完整 integration manifest；`ai_work_queue` 只承载 worker 路由和运行状态。ServerFS MCP 只提供 ChatGPT 当前可直接调用的仓库操作能力，不开展广泛新闻发现，也不自动启动服务器 AI Agent。

## 当前 Broker 执行入口

当前生产 Worker 经 `Acquire Next AI Task` → 实际业务执行 → `Report AI Task Result` 获取与结算单一工单，使用 n8n 发放的真实 `work_id`、`claimed_by`、`attempt_count`、`claim_id` 与有效租约。逻辑 worker 不等于物理执行器；以 Acquire 返回的当期专业规则、typed contract 和已核验 checkpoint 为准。Worker 不自行挑选队列行、直接修改队列、调用底层 Mutate 或领取第二件工作。Report 成功须回读同一执行的实际终态、相同 claim 身份、审计回执及租约释放，不以 workflow execution success 代替业务完成。

当前 Weekly Gate 同时处理周期批量候选和用户提交 URL 的单来源评审（均为 `worker=weekly, kind=knowledge_promotion_review`，后者 work_id 为 `wiki_promotion:<URL>`）。单来源不是七天批量评审。两条路径均只做真实来源与 Wiki 覆盖核验、裁决及证据回报；依 Acquire 提供的 `knowledge_promotion_weekly_contract_v1` 或 `knowledge_promotion_review_contract_v1` 通过 Report 统一持久化 Manifest、派发已批准的 `wiki_compile`、交付和结算，不直接 Record/Enqueue/Discord，不在晋升阶段写 Wiki。Daily A 的知识候选按当期 `daily_a_candidate_batch_v1` 契约由 Report 持久化，不直接写候选 Event。用户在对话中明确要求剪藏编译的直接策展仍按根 README，不受自动工单晋升流程替代。

Hourly 收到有效工单后先核对当前仓库与 Manifest，而不是机械重做已在手工策展或其他合法集成中完成的工作。已存在的提交不能冒充本轮 compiled；覆盖完整则走真实 duplicate/no_delta，仍缺少审批范围内的实质知识则只补缺口。unfinished checkpoint 必须记录真实新增进度、证据引用、remaining scope 与 next action；恢复优先复用已验证事实而非重复读取。无有效领取不得代替 Worker 结算。以下历史增量合同描述数据语义和门禁；当其调用方式与当前 Broker typed contract 不一致时，以真实发布的 Broker 契约为准。

## 来源身份与候选归并（第一阶段增量契约）

`canonical_key` 表示“待判断的知识候选/命题”的语义身份，不等于来源 URL 身份；`evidence_version` 表示该候选的证据版本。为了避免同一来源跨日产生不同 `canonical_key` 而被误认成独立证据，新的 Daily candidate Event 在现有字段之外可写 `source_identity`，Weekly 必须兼容无此字段的历史 Event：

- GitHub 官方仓库统一为 `github:<owner>/<repo>`（owner/repo 小写，以实际确认的官方仓库身份为准），例如 `github:nvidia/auto-ontology`。
- 普通网页优先用实际验证的一手 `canonical_url` 作为身份依据；移除 fragment、已证实无语义的追踪参数，保留可能改变资源/版本的查询参数。不得只凭标题相似、域名相同或推测重定向合并来源。
- 同一个 `source_identity` + 同一个核心事实/技术命题跨日再出现：先查已有 candidate Event，复用先前 `canonical_key`，以新的 `evidence_version` 记录真正增量；没有增量则不生成重复候选。若同一来源确实支持**不同的独立命题**，可以拥有不同 `canonical_key`，但必须在 Event 中说明 `claim_scope` 与差异。
- Weekly 归并时至少交叉核验 `source_identity`（有则用）、canonical/source URL、原始仓库或论文身份、命题范围、现有 Wiki 覆盖。历史 `canonical_key` 不一致不是两份独立 Evidence；合并时保留所有原 Event ID 与旧 key 的 lineage，不能删除或重写历史事件。

本阶段只增加向后兼容的元数据及归并规则，不批量改写历史 Event、Raw Registry 或 Stable Wiki 页面，也不将新的字段设为全库 lint 阻断项。现有 n8n `Record work event` 仍按 `event_id` 幂等，而非按 `canonical_key` 或 URL 全局唯一；因此 Weekly 的跨 Event 归并目前仍是必要的语义质量门。

### Evidence 时间戳与历史连续性

`occurred_at` 是本轮实际发生/核验事实的时间，`checked_at` 是该 RSS 或岗位核验真实完成时间，`source_read_at` 是本次实际读到原文/一手材料的时间；不得填计划运行时刻、推测时刻或未来整分钟。原始文献 `published_at`、发现 `first_seen` 和当前 `createdAt` 各有不同语义，禁止混用。现行共享 `Record work event` 对 `job_watch.checked`、`rss.article.evidence_checked`、`intelligence.candidate.canonicalized` 检查可解析且不超过服务端当前时间 30 秒的关键证据时间；不将此限制强制扩展到其他具有不同事件时间语义的历史类别。

新 Event 应先实际读到原文并形成可定位的证据，再写带真实时间的 Receipt/Candidate，回读时核对时间与持久化事实。旧 Event 如果含有超前时间或误读声明，不改写其历史证据；只能通过具有原 Event ID 的独立校正说明记录事实差异。Entry 的结构验证不能替代实际源阅读；`verified` 的原文机制必须可从一手材料独立复查。

## RSS 逐条证据记录与可恢复结算（第一阶段增量契约）

RSS `rss_intelligence_items` 中的 `status=processing` 和 `digest_id` 是 n8n 运行层的权威状态。Delivery Receipt 只证明报告送达；`rss.digest.completed` 只在处理完成后产生。**不能因为已发送 Discord、时间已过或有部分 verified 文章就封账整批。**

RSS Claim 必须服从真实消费能力：Daily 先核查全量 `new` 和 `processing`、按最早未完成 digest 优先复用既有 Receipt，再以本轮能完成实际原文/类别检查与逐条 Event 落库的剩余容量有界 Claim。不能先无差别领取整批、后仅依据少量正式报告就宣称 Item 已处理，也不能只统计 `processing` 而把积压推入 `new` 隐藏。当前 Daily 进行小批次容量试点；具体上限属于 Worker 运行策略，不在 Schema 固化永久数字。独立源采集与语义消费频率解耦不变，RSS 不进入 `ai_work_queue`，不新建处理 Worker 或交给 ServerFS Agent。

为避免历史 `processing` 每日重复从零核验而缺少逐条进度，Daily 在实际复核某条已认领 Item 后，通过现有 `Record work event` 写入或更新一条 `work_events`：

- `event_id = rss.article.evidence_checked:<digest_id>:<item_key>`，其中 `digest_id` 和 `item_key` 均原样取自实际 n8n 行；不要生成新的 Item ID。
- `category = rss.article.evidence_checked`；`project = tech-intelligence`；`correlation_id = <digest_id>`；`url = <该 Item 的原始 URL>`；`source = chatgpt:daily`（现行执行器标识）；`occurred_at` 为本次实际检查时间。
- `metadata` 至少包含 `digest_id`、`item_key`、`source_url`、`disposition`（`verified` / `excluded` / `source_gap`）、`source_read_status`（`verified` / `partial` / `blocked` / `not_applicable`）、`checked_at`、`evidence_summary`；对 `verified` 还需原文可定位片段/章节或等效 `source_locator`；对 `excluded` 必须有具体 `reason`（表示不进入正式知识候选，不冒充已读正文）；对 `source_gap` 记录缺失证据/受限原因。
- 重试先按 exact `event_id` 回读已持久化检查结果；只有真的复核才更新其 `checked_at` / disposition。禁止重复制造来源，也禁止把旧 `source_gap` 仅凭时间改成 `verified`。
- 即使已有 `verified` 条目，同一 digest 仍存在 `source_gap` 或没有可信终态记录时，仍保留整批 `processing`，按 `rss.digest.recovery_pending:YYYY-MM-DD` 记录缺口。已有 Discord A 消息不重发；新补证只追加带 lineage 的补充 Event/必要通知。

逐条 Receipt 是**处理进度可观测性**，不是仅凭字段值自动证明模型确实阅读了原文。n8n `Complete RSS intelligence digest` 已在生产版本 `469de385-cd88-473a-ae2c-f14474088027` 强制核对归属 Item 与逐条 Evidence Receipt：校验 event ID、Digest/Item 身份、来源 URL、终态、`source_locator`（verified）或具体排除理由（excluded），缺失、`source_gap`、跨 Digest 混用均不得封账；成功更新后检查原始与更新的 Item ID 集合。**此门禁只能确定性核验持久化证据合同，不能替代 ChatGPT 实际阅读原文或人工抽查。**

**仍未解决的事务边界**：n8n Data Table 的批量更新与后续完成 Event 并非经验证的单一原子事务。并发领取同一 Digest、更新一部分行后失败、更新已持久化但 Event 写入失败，仍可能留下部分 `processed` 且未封账的历史；计数与 ID 校验能发现，却不能自动回滚。恢复前必须按原 Digest 对齐全部真实行与证据；禁止将此类情况简单归类为“已完成”或重新领取旧行。

## 外部 work manifest

Hourly `wiki_compile` manifest 由 Weekly 作出真实晋升裁决，当前由 Broker Report 在 `work_events.metadata_object` 中持久化，并由 queue 的 `source_event_id` 引用。至少携带 `canonical_key`、`promotion_id`、parent `work_id` / `correlation_id`、canonical/source URLs、`decision=promote`、evidence summary/strength、accepted scope、expected knowledge delta、existing Wiki coverage、相关既有 Wiki paths（如有）、provenance / lineage、success criteria 与 `execution_policy=ai_direct_only`（生产新记录；兼容历史 `chatgpt_direct_only`）。两者均要求当前执行者直接研究与集成，不静默委派宿主 Agent。Hourly work 的恢复身份由 `work_id` / `correlation_id`、`source_event_id`、队列状态与仓库事实维护，不依赖 ServerFS Agent `task_id`。关键 manifest 缺失到无法可靠执行 Integration Gate 时返回 `blocked(manifest_incomplete)`，不自行重新 Promotion 或扩大研究输入。

## n8n Wiki Claim / Complete 证据门（第一阶段增量合同）

`Mutate AI work state` 的生产版本（2026-12-02 实际发布并回读核验 `f595b1d1-55d7-4cc6-923b-2411cc2c6df9`）将 `wiki_compile` 的真实性校验延伸至队列状态边界，不再仅依赖 Worker 提示词：

- **Claim 前准入**：`wiki_compile` 必须由 `source_event_id` 指向一条实际存在、`approved`、`decision=promote`、project/correlation 一致且包含 `canonical_key`、`promotion_id`、`accepted_scope`、`success_criteria` 与 `execution_policy` 为 `ai_direct_only` 或兼容值 `chatgpt_direct_only` 的 Promotion Manifest。缺失或不一致时拒绝 Claim，不能开始仓库写入，也不能在未取得 Claim 所有权时擅自 Block 队列。
- **Complete 前验收**：必须匹配本条 `wiki_compile` 的 queue、原 Promotion Manifest 和 Integration Result Event。Result Event 必须提供同一 `work_id`、`source_event_id`、`canonical_key`、`promotion_id` 与 correlation，且由 Result 内容决定合法状态：
  - `compiled`：接受现行 `knowledge.integration.result`（`status=compiled`）以及已有 `knowledge.integration.completed` recovery（`status=completed`）；Result 需含实际 Git commit、`push_verified=true`、`lint_blocking=0`（必须是 JSON 数字 0，历史兼容 `wiki_lint_blocking` 数字 0；拒绝空值、布尔、数字字符串等隐式转换）及非空 `wiki_paths`；queue Complete 的 `result_ref` 必须是匹配的 `git:<40hexSHA>`。
  - `no_delta` 或 `duplicate`：必须写独立 `knowledge.integration.result` Event，`status` 与 result 一致，metadata 中 `no_repository_write=true`，具体 `decision_basis` 与非空 `checked_wiki_paths`（指向真实核查的 `wiki/...md` 页面）；queue Complete 的 `result_ref=work_events:<实际Event ID>`。不得创造空 Git commit 或将旧提交伪装为新结果。
  - `source_gap`、`blocked` 不可冒充以上成功结果，应走真实 Block/Defer 及证据缺口处理。
- **终态与所有权**：以上为原状态机前置质量门，原有 `claimed_by`、`attempt_count`、`lease_until` 的 CAS 与 terminal 不可重开规则继续生效；招聘监控专有结果门以及其他 work kind 的原完成路径不变。
- **事实界限**：n8n 能校验 Integration Event 的结构与身份，不能仅凭其中 `push_verified=true` 的声明证明实际 Git 已推送或 Wiki 页面符合审批范围。ChatGPT 必须继续直接检查 Git、Wiki 文件、lint、已有覆盖与 accepted scope；这仍需要独立、可复现的真实执行验收。

## Integration Gate 与结果

Integration Gate 先校验 manifest 的 operation、目标和 lineage，再检查 `raw/`、`state/raw-registry.json`、`wiki/sources/`、entities、topics 与 comparisons 的现有覆盖。按 `canonical_key`、canonical/source URL、Registry 条目、source summary 和已有页面交叉去重；同一 URL 或转载不自动成为增量。重复来源若有实质证据增量，保留原始来源链并解释差异；不得覆盖不可变 Raw。

本地结果是每个 work item 的执行结果，不是新状态机或长期登记：

- `compiled`：按既有 compile 生命周期完成有证据支持的知识写入。
- `no_delta`：任务已检查，现有知识充分，无需改动。
- `duplicate`：manifest 对应已有相同来源/知识，无实质增量。
- `source_gap`：所需证据不可得或缺失；按 research manifest 规则只更新既有 Research agenda/log。
- `blocked`：manifest 不完整、冲突无法裁决、权限/材料不可用，或现有门禁阻止安全执行。

不得将 `promote_compile`、`source_need`、`ignore` 当作本地 Integration Gate 决策。它们不属于仓库执行结果。Hourly Integration Gate 只对已晋升的 wiki_compile 执行正常 compile；Research gap 与既有知识维护由 Weekly / Monthly 各自直接处理。主题宪法仍约束所有写入，不能以外部晋升绕过证据、Raw、provenance、实体准入、lint、index 或 git 规则。

## `wiki_compile`

Hourly 执行经有效 Promotion Manifest 批准的材料。将 canonical/source URL 作为既定输入，按 `schema/compile.md` 与 `schema/knowledge.md` 完成现有 `clip → compile`。继续检查 raw、Registry、source summaries、entities、topics、comparisons 覆盖；重复且无增量返回 `duplicate`，确有证据增量才编译。每次输入无法执行时返回 `blocked` 或 `source_gap`，不得改判 promotion 或转而发现其他候选。

### 可恢复执行的最短路径

当前生产 Acquire（2026-12-02 发布并回读核验 `125469d2-9f71-4c6c-b340-77725c91dc18`）对 `project=agentic-work-atlas, worker=hourly, kind=wiki_compile` 且源契约指纹与范围投影匹配的任务，下发 `thin-client-wiki-compile/v1` 专用执行指导；实际 `lease_until`、原 Claim 身份与 previous_checkpoint 保持不变。未匹配的源契约保留原文，仅追加当前执行补充；不更改旧 policy 表、其他 kind 的投影、选单或租约。以当前任务包和真实 Repo Ops 结果为准。

完成前依现有 `Record work event` 入口记录唯一真实 `knowledge.integration.result` 业务 Event（不是队列生命周期 Event），先核对同 correlation 的既有结果，复用匹配证据、不覆盖旧结果；不存在匹配结果才使用稳定 `event_id=knowledge.integration:<真实 work_id>`。按上文完成门合同记录实际 lineage、result/status、commit/数值 lint 或无写入依据，精确回读后再经 Report 结算；不直接调用底层状态机、不发额外 Discord 报告。若既有结果不明确，只对账，不重放或伪造成功。

- 以本次 Claim 实际 `lease_until` 为截止依据，不以历史 policy 文本的固定分钟数代替。当前生产 Claim 为 30 分钟。保留足够的提交、回读和 Report 时间；遇到可继续推进的步骤，直接推进，不以完成预检作为一次正常执行的结束条件。
- 先读 README（若 AGENTS.md 为指向 README 的 symlink 且接口拒绝读取，直接使用已确认的 README，不把 symlink 拒绝当作整个项目阻塞）、适用 Schema 和已确认的 Manifest。优先复用 previous_checkpoint 的真实证据；先按 canonical/source URL、Registry、同 stem Source Summary 与 Manifest 指定页面精确查重，再决定是否需要重新获取原文。已登记的原文按 Git/R2 定位读取；不重复全库扫描，不读取历史迁移临时材料。
- 若已有充分覆盖，实际复核批准范围和成功标准后直接走 `duplicate/no_delta`，不重复写 Raw、不生成空提交。若仍有实质缺口，先做该增量，再按实际变更路径执行完整编译验收。现有 Raw 可直接作为一手依据；历史 index 不能冒充全文。
- 若本轮确有未完成的研究或写入，保留可复用的事实、原文位置、已核验的页面/文件 revision、已发生的 commit/push（如有）及下一项未完成动作，通过 Report 保存 checkpoint。恢复时只重新验证可能改变的事实与当前仓库状态。无实质进展的预检循环、仅工具发现或反复阅读相同规则不能作为完成证明。不得为验收而生成虚假工单结果。

## Weekly evidence-gap resolution

`research_needed` 是 Weekly Promotion Gate 的结论状态，不是 Hourly operation。候选证据初步不足时，Weekly ChatGPT 在当前运行内按有界问题直接检索、核验与比较可靠来源，并重新判断 `promote` / `research_needed` / `ignore`。本轮合理补研后仍缺关键 Evidence 时，将 missing evidence、checked sources、uncertainty、future trigger 与 lineage 记录在外部 `work_events`；不得创建 `wiki_research` work，也不得借研究状态写入稳定 Entity、Topic、Comparison 或 Source Summary。若后续取得并验证 Evidence，需要稳定知识增量时重新进入 Weekly Promotion，再由 `wiki_compile` 集成。

## Monthly Knowledge Governance

Monthly 直接对既有稳定知识执行有界治理，可处理 utility review、合并/取代重复页、stale 或 orphan 页面、aliases、关系与 bounded structure、provenance continuity 与 knowledge debt。按 `schema/audit.md`、`schema/knowledge.md` 及工程验收协议审查；治理对象、问题、证据、成功标准和影响范围必须明确。不得借治理引入未经过 Weekly Promotion 的新来源或新稳定主张；若发现新的 evidence / source / knowledge claim，创建窄范围 `worker=weekly` work 或记录 research gap，由 Weekly 重新进入 Promotion Gate。Monthly 不创建或派发 `wiki_maintenance` 给 Hourly。

## Lineage 传播

使用现有 provenance、frontmatter、Registry、Research 记录、外部 `work_events` 与 Git history 连接：Daily canonical object → Weekly promotion → Hourly work → source/raw → stable pages → commit → later reuse。字段按其归属保存，不在本仓库重复建立 runtime 状态：

| 字段 | 外部运行层 | 本仓库持久化 |
|------|------------|---------------|
| `canonical_key` | Daily canonical object、Weekly manifest 与 work item | 编译来源的 source summary frontmatter；若没有 source summary，则写入现有 Research log 对应任务记录 |
| `promotion_id` | Weekly 决策及后续 work manifest | 有晋升来源的 source summary frontmatter；仅适用时记录 |
| `work_id`, `correlation_id` | queue / `work_events` / Hourly task | source summary frontmatter 或对应 Research log，便于从提交文件回查；不写入单独账本 |
| `result_ref` | queue / `work_events`，用于记录 commit、PR 或确有必要的外部执行标识 | 不要求复制为仓库状态；仓库以 Git commit 与实际路径为权威结果 |
| canonical/source URL | Daily canonical object 与 work manifest | Raw 的 `source`、source summary 的 `canonical_url`、Research 中的 source need；保留原始来源身份 |
| operation/kind | queue / `work_events` manifest | Hourly 稳定集成只使用 `wiki_compile`；Weekly research 状态与 Monthly governance action 保留在各自 Event / work lineage 中，不增加仓库运行状态字段 |
| resulting commit / wiki paths | Hourly 回报及外部 `work_events` | Git commit 与实际文件路径本身为权威记录；外部记录回填其 commit SHA / paths |

Source summary 可选记录以下可追溯 frontmatter 字段：`canonical_key`、`promotion_id`、`work_id`、`correlation_id`。它们是 provenance 元数据，不是新状态字段；缺少 lineage 值时不猜造。Research task 在既有 agenda/log 中以紧凑文本记录适用字段。稳定页继续通过 `source_raw` / wikilink 回到 source summary 或 Research 依据，不复制整套运行元数据。后续 Monthly Reuse 可从外部 promotion/work 记录和 Git commit 定位最近样本，并检查稳定页是否进入后续回答或持久化 Output。

## 完成契约

Hourly `wiki_compile` 逐项回报 `work_id`、canonical/promotion/correlation 标识、`source_event_id`、结果、去重/证据依据、实际 wiki paths、resulting commit（如已提交）与验证结果，并经当前 Report 合同完成原工单结算。`compiled` 必须通过现有 compile 门与 wiki lint。Monthly Governance 变更按其适用 lint/audit/utility/git 门验证，并在外部 Event 中记录治理 action 与 before/after evidence。只有实际仓库变更才按 README 和 `docs/tooling.md` 显式暂存、提交、推送。`no_delta` / `duplicate` 不制造空知识提交；`source_gap` / `blocked` 说明缺口与恢复条件。不要生成 digest、文章或额外运行报告，不新增仓库内运行账本。

## 原文留存与公开边界

Hourly 按 `schema/compile.md` 深度编译：可公开的全文保存至 Git raw/；允许私有留存但不宜公开的全文保存至私有 R2，认证回读核对双哈希后登记 Registry。使用现有直接授权的 R2 接口或项目 CLI，不新增 Worker；若运行时缺少权限、无法完成存储/核验，则按真实 `blocked` / `source_gap` 结算，不静默委托或将私有原文写入 Git。自动晋升不授予再分发权；已存全文不主动转为 index。登记、lint 或 push 未完成不得伪造完成回执。
