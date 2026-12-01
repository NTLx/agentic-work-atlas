---
type: source-summary
title: "Critical thinking when agents do the work"
canonical_url: "https://x.com/addyosmani/status/2117512471930167377"
raw_state: index
original_raw_file: "20261103-addy-osmani-critical-thinking.md"
original_body_sha256: "dea1cc8cb5d62786ccf5992cdc7f66fdff22f3589bd6516f12d463a8cfe983e2"
indexed_at: "2026-12-01T01:39:48Z"
created: 2026-12-01
updated: 2026-12-01
tags:
  - source-summary
  - cognitive-work
  - verification
  - engineering
evidence_level: medium
claim_type: mixed
source_locator:
  - "Offloading, deferral and surrender"
  - "The questions I ask myself"
  - "Verification as a habit"
  - "Actually paying attention to what's generated"
  - "Quality in, quality out"
  - "But the models will be better at this than me"
  - "Practices for the everyday"
  - "What to bring with you"
---

# Critical thinking when agents do the work

Addy Osmani，2026-11-03，X 长文（[Article](https://x.com/i/article/2116367635365695488)）。作者的工作实践与规范性建议，非受控研究。原站 Web 获取 403；Vercel 沙盒获取 X 原帖标题 HTTP 200，但长文页未暴露正文；通过 [FxTwitter 结构化响应](https://api.fxtwitter.com/addyosmani/status/2117512471930167377) 获取匹配 post/article ID 的 74 个内容块（72 个非空，8 个章节）。[AIHOT 英文镜像](https://aihot.news/items/uinaiwkzg4u2exkfgv4oha9p7/original) 可阅读各章，首尾及章节与 API 结果一致；未逐字比对全部正文，未解析配图或穷尽链接。辅助来源 [作者 2026-05-05 的 Cognitive Surrender](https://addyosmani.com/blog/cognitive-surrender/) 和 [2026-08-31 Agentic Skill Decay](https://addyosmani.com/blog/agentic-skill-decay/) 支持其持续关注同类问题，非独立实验。

**Raw 生命周期**：经恢复验证后保留索引，不保存整篇原文。Registry 哈希对应临时来源登记记录，并非原始长文哈希。实际取得的 74 个内容块按 `article.content.blocks.map(x => x.text).join("\\n\\n")`（两个 LF 分隔、保留空块）序列化为 18,143 UTF-8 字节，SHA-256 为 `af1b163fcd95ebfcd2e266007d625a62cb5566579a0171b62876ee58d100d302`；该摘要不覆盖富文本样式、链接实体或图片。

## 编译摘要

### 1. 浓缩

- **认知卸载、让渡、投降是三个不同状态**（Offloading, deferral and surrender）：委托仍保有结果所有权；让渡将未经检验的输出变成下一步前提；投降则不再觉得有必要检查。随着输出更流畅，人工审查可能从细读变成略读和签字。作者借用 Shaw 与 Nave 的 cognitive surrender，并联系团队共同理解与 comprehension debt。低风险任务可以有意识地完整委托；大型代码库不必被完整记忆，但需要能按需重建相关理解。
- **把判断嵌入委托两端**（The questions I ask myself；Quality in, quality out）：事前形成可修订假设、明确辅助思考还是外包、寻找反证和反方，写清受众、边界、完成定义；两次修正无效则重审需求。事后能否向维护者解释和承担决定，是作者的 answerability 标准。让 Agent 列出代做的决定及隐含假设，必要时回到一手材料。
- **证据不是绿色图标**（Verification as a habit；Actually paying attention）：先定义验收，使用可执行的端到端或属性测试及实际应用交互；先看命令和结果，再看完成摘要；问检查证明了什么、遗漏了什么。功能与测试共享错误前提时仍可通过。示例是 600 行 PR 中微妙的事务边界顺序或默认值变更，而非报告真实事故。独立上下文复核、抽样解释、测验和风险分流是辅助；产出超过可负责验收的能力时，应改善校验或减速，而不是增加并发。
- **保留判断和责任**（But the models…；Practices for the everyday）：检测和大量审计可以交给模型，但目标、受影响主体、取舍、责任与信任校准不能无意让渡。每周保留关键技能的无辅助练习、每月检查已停止练习的技能；把验证时间明确列入工作计划。上述频率是作者建议而非经过对照试验的最佳剂量。

### 2. 质疑

- **证据边界**：本文是工程师经验方法论，不含量化样本、对照实验或长期追踪。认知让渡在低风险自动化中可能合理，不能把全部委托、能力退化与无反思采纳等同。作者关于技能衰退及可按需恢复理解的判断仍待领域、个体与任务条件验证。Shaw/Nave、Storey、Twei 和 Claude Code 团队为文中转引，本轮未逐项回核。
- **假设也会造成锚定**：先写预测用于保留独立判断，而非必须坚持最初解法；当领域陌生或证据不足，先提出问题和竞争性解释，再选择实验；多个模型的反方论证并非独立证据。
- **验证不能由同一失败模式垄断**：新上下文不保证独立性，模型可以继承同一错误规范；测试通过、截图、日志各有覆盖边界。风险高时验证外部实际状态、使用独立参考和反例，必要时专业人员签字；测验能提示理解缺口，不证明全系统正确。自动复核数量不能代替验证质量。
- **责任与恢复成本**：按需重建理解依赖可信代码、历史决策记录、可定位证据及足够时限；紧急事件或隐性业务约束可能使其成本过高。责任是授权与治理问题，不意味着人必须亲自重复所有机械劳动。

### 3. 对标

- **判断（综合）：把认知所有权写成前置/后置验收合同。** 在任务开始记录目标、非目标、可修订假设与拒绝条件；结束时观察原始证据、列明覆盖与未覆盖项、审查重要决定和假设、记录实际验收者。与 [[Verifiable-Agent-Engineering]]、[[Evaluation-Integrity]] 连接。原文的实践建议提供机制线索；不是已测得生产率提升。真实状态与行为副作用应按领域定义，不能把流程形式化本身当成效果。
- **判断（综合）：Agent 吞吐与验收吞吐应分别管理。** 交付队列积压反映待承担责任而非已完成价值；采用风险分层、可靠确定性门禁、异常升级、限制在制品，而非一律逐行人工审核。与 [[AI-Labor-Bottleneck-Shift]]、[[20261129-lenny-simon-willison-coding-is-solved]] 的决策负荷互补。本文没有队列数据，具体并发上限须根据实际系统测量。
- **判断（综合）：可恢复理解是交付能力，独立练习是学习能力。** [[Cognitive-Surrender]] 与 [[Skill-Atrophy-and-Knowledge-Debt]] 应分别观察辅助产出、独立判断、恢复局部心智模型的时间与错误率。把代码/决策回溯和无辅助演练结合起来，不能用一次问答替代独立能力验证。已有技能形成实验提供异质性背景，不将其结果外推为本文方法已被证明有效。
- **知识系统应用（综合）**：多级 Agent 如果仅传递上游摘要，错误前提可能在下游沉淀。LLM Wiki 应保持 source locator、关键结论反证与源证据回查，区分 lint 通过与知识效用；不因摘要漂亮就视为新证据。关联 [[Agent-Knowledge-Management]]。

### 关联概念

- [[Cognitive-Surrender]]、[[Cognitive-Offloading]]、[[Cognitive-Debt]]
- [[Verifiable-Agent-Engineering]]、[[Evaluation-Integrity]]
- [[Skill-Atrophy-and-Knowledge-Debt]]、[[AI-Labor-Bottleneck-Shift]]、[[Agent-Knowledge-Management]]

编译：direct execution，Skill none。证据等级 medium 指可回溯的作者实践主张，非其普遍效果的实验证明。仅深化两个既有稳定页，不新建人物/术语 Entity。
