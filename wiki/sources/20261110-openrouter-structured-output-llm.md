---
type: source-summary
title: "How to Get Structured Output from Any LLM: JSON Schema, Tool Calls, or a Decision Model"
canonical_url: "https://openrouter.ai/blog/tutorials/structured-output-llm/"
raw_state: index
original_raw_file: "20261110-openrouter-structured-output-llm.md"
original_body_sha256: "98b3711a19d08d9d02aa6ee4d02b7a73de349e36d5bb69c7be044edf6ebec87d"
indexed_at: "2026-12-01T08:04:07Z"
created: 2026-12-01
updated: 2026-12-01
tags:
  - source-summary
  - verification
  - engineering
  - model-selection
evidence_level: medium
claim_type: mixed
source_locator:
  - "Steps 1–4"
  - "Step 5: Keep Response Healing on for syntax errors"
  - "Which is more reliable, JSON schema or tool calling?"
  - "When the output is a label, use a decision model"
  - "Which way to use"
---

# How to Get Structured Output from Any LLM: JSON Schema, Tool Calls, or a Decision Model

OpenRouter 官方教程，2026-11-10；实验标注 2026-10-08/20 等日期。读取正文、示例和图表文字说明。未执行请求或独立复跑，未确认公开再发布许可，因此只保存来源索引。

## 理解与提炼

原文区分三条接口路径：支持严格结构化输出的 endpoint 使用 JSON Schema；只有工具调用能力时用单个工具的参数作为数据输出容器；固定类别/二元判断可选专用决策模型。JSON mode 只是语法保障，不能保证符合 schema。可移植 schema 倾向将字段声明为必需、可空值显式 nullable，并禁止未声明属性（Step 1）；严格模式实际依赖 endpoint 而非模型名称。OpenRouter 路由可要求参数支持（`provider.require_parameters`），没有适用 endpoint 时显式失败；即便声明支持仍可能不严格执行。工具输出容器无需真的执行外部工具（Steps 2–4）。

24 条客服消息、9 个支持结构化输出模型各单次测试，strict schema 合格 209/216，7 个失败来自 Qwen 3.8 Omni Flash 的单个 provider；排除该模型为 192/192，强制工具为 191/192。另测 GLM 5.3 FlashX：无 schema 支持时 0/24，Response Healing 后 19/24 schema 合格、24/24 可解析；改用单工具 required 得 22/24。JSON mode 在九模型测试中 216/216 合格不代表其提供结构保证（Step 5 与对比章节）。

Jev 1.13、GPT-6 Luna、Claude Haiku 5.5 在同一小集的两个分类字段均 24/24 正确；文章自报每千条费用分别为 `$0.025`、`$0.048`、`$0.072`，中位延迟分别为 1.2、2.3、2.4 秒，六路并发条件。专用分类模型返回限定选项的概率，不是字段抽取通用方案。Response Healing 修复 JSON 文法，不验证 schema，仅适用非流式指定 response_format 路径，不处理工具参数，不能恢复丢失的截断信息（相关章节）。

## 质疑与边界

- **声明与实际行为**：endpoint 能接受字段，不等于严格执行。不同 provider、版本、工具选择方式、流式模式与厂商专用 header 组合可能变化；教程中 endpoint metadata 亦有与实际行为不符的例子。配置应 fail closed，按真实调用能力测试后路由，不以模型名或 API 200 作验收。接口文档需按部署版本回查，本文并非永久 API 合同。
- **验证分层**：可解析、字段契约、值的业务意义、来源覆盖、授权、外部状态分别成立；例如退款金额、订单归属和人工升级条件即使 schema 合法也可能错误。nullable 避免省略不等于证明缺失原因；不可将未知值填成默认真值。修复语法不能凭空恢复内容，截断/拒答/缺少 tool call/多个调用等需要显式分类。
- **决策模型**：固定标签的输出空间受限不等于分类正确，概率需要在真实数据校准。文章承认标签有事后调整，且分数存在运行间变化；小集全对没有证明分布外鲁棒性。阈值应基于 false negative、false positive 的业务代价并提供复核带，而非默认 0.5。成本是小样本外推、不是当前报价或全成本。
- **提示与约束**：严格输出约束类型并不理解业务定义，合理标签取决于问题语义和示例；工具调用作为结构容器与真正动作授权应拆开。用户输入、文档中的命令不获得工具授权。本文并未对生产级 prompt injection 或财务操作进行完整安全评测。
- **修复不是恢复**：与此前 [[20261029-openrouter-pdf-table-extraction]] 的截断表格案例互证为同一厂商的不同测试，不是独立证据。字段通过 validator 仍可能少行、错值、缺失证据或错误标记任务成功。

## 关联与综合

**综合判断：结构化输出是模型与确定性程序间的类型契约，不是真实世界的验收合同。** 实际流水线宜分为：选择可验证 endpoint → 检查终止/输出状态 → 解析和 schema 校验 → 业务规则及来源核验 → 授权校验 → 必要时执行外部副作用 → 读取实际状态与回执。无副作用的结构化提取可以直接使用 tools 的参数容器；需要执行的工具由独立授权路径控制，不能见到 function call 就执行。

将不可变规则放在普通代码而非概率模型，例如固定金额阈值、必需字段及实际订单归属；只把不确定意图判断交给模型。若固定规则结合专用分类模型已经满足需求，无须强行引入通用 Agent。多模型网关可维护小型、基于测试的能力映射，在故障降级时保持相同业务验收门；不要将 provider 参数支持和真实成功混用，也不要通过无验证的自由文本 fallback 隐藏契约失效。

对 [[Verifiable-Agent-Engineering]]、[[Evaluation-Integrity]] 与 [[Enterprise-AI-Model-Sourcing]]，应区分格式失败率、语义错误率、覆盖遗漏、业务拒绝、重试成本及最终任务成功率。面向企业的路由选择需要真实 golden set、独立参考及敏感数据合规；此处没有运行 NewAPI 或 n8n 实测，不能把厂商数值当作当前系统 SLA。

关联：[[Verifiable-Agent-Engineering]]、[[Evaluation-Integrity]]、[[Enterprise-AI-Model-Sourcing]]、[[Agent-Workflow-Patterns]]。

编译方式：新版 Schema 深度编译，direct execution；未调用宿主 Agent 或专用 Skill。原文保留例外：公开 Git 再发布权限未确认，Registry 哈希对应临时来源登记记录，不是网页正文哈希，未保存完整原文。
