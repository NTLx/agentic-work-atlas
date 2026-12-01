---
type: source-summary
title: "Send contracts for e-signature from n8n, with TurboDocx, Slack approval and SharePoint filing"
canonical_url: "https://blog.n8n.io/spotlight-turbodocx/"
raw_state: index
original_raw_file: "20261108-n8n-turbodocx-contract-workflow.md"
original_body_sha256: "1440f710280a4ab36b2f22484fd156b066db717f7fb38065f0486467ab6bdb00"
indexed_at: "2026-12-01T08:02:59Z"
created: 2026-12-01
updated: 2026-12-01
tags:
  - source-summary
  - automation
  - workflow
  - governance
evidence_level: medium
claim_type: mixed
source_locator:
  - "What you'll build"
  - "Steps 1–6"
  - "Step 7: Test it end to end"
  - "Troubleshooting"
  - "Why this works"
  - "Where to go from here"
---

# Send contracts for e-signature from n8n, with TurboDocx, Slack approval and SharePoint filing

n8n Verified Node Spotlight；网站署名 n8n team，正文说明为 TurboDocx CEO Nicolas Fry 的合作伙伴客稿（2026-11-08）。已阅读公开文章正文；未安装节点、导入模板或运行签署流程。n8n 页脚标示 All rights reserved；本库公开 Git，保留合法来源索引，不复制全文。

## 理解与提炼

教程以 Excel 中待发送合同为业务队列：周期任务按状态领取、用法务批准的 DOCX 模板生成 PDF，经 Slack 人工批准后发出签署邀请；独立的签署事件工作流将执行后的 PDF 归档到 SharePoint 并更新记录。n8n 编排，TurboDocx 提供模板和签署能力。模板变量与签名定位锚点分离固定条款和变化数据（Steps 1–5）。案例允许替换队列、通知与归档系统；自托管签署回调需要可达的 HTTPS。原教程仅覆盖单签署人，不含合同谈判、修订流；所谓 AI 起草可变描述是扩展建议，并非实际验收成果（Why this works、Where to go from here）。

## 质疑与边界

- 合作伙伴教程是可操作的架构示例，不是经过独立验证的企业部署或 ROI 研究。节点 verified 不能替代安全、权限、数据处理条款及版本兼容审查。电子签署的法律效力取决于适用法域、合同类型、身份认证与审计证据，不因使用节点自动成立。
- 行的状态过滤不等于原子认领。审批等待跨越调度周期，重叠执行可能同时读到同一待处理记录；发送成功但状态更新失败也可能重复提交。本文没有证明 exactly-once、回调签名验证、去重或失败补偿已实现。
- Slack 的点击不自动证明授权者身份及批准的具体合同版本；签署前的文档变更、审批超时或撤销必须另作处理。SharePoint 上传与表格状态更新跨服务，不能假定单一事务。
- 端到端成功演示覆盖 happy path；生产验证应包含拒绝、重复/迟到事件、接收方不符、外部超时后实际成功、审批后模板变更以及落盘失败等。原文没有给出这些用例的运行结果。

## 关联与综合

**综合判断：确定性业务骨架 + 受限 AI 生成 + 可验证的人类授权。** 对合同、报告、报价等高约束文档，将不可自由生成的条款和字段结构固化，LLM 仅处理有明确权限的内容，重要事实来自业务记录。批准绑定业务对象 ID、内容版本/摘要、签署人和审批人；副作用发起后保留外部回执。状态可表达 ready、claimed、approval pending、sent、signed/archived 等职责，但不要求为每个中间动作增加持久枚举：以实际并发、故障恢复和业务可见性决定粒度。

这一模式与 [[Agent-Workflow-Patterns]] 的固定路径/事件驱动组合、[[Agent-Security]] 的授权和恢复闭环、[[Verifiable-Agent-Engineering]] 的外部验收互补。对于本库已有 Always-on Agent 研究 [[20261113-anthropic-building-always-on-agents]]，等待签名由外部事件恢复任务，无须模型持续运行；队列/业务系统保有权威状态，而非在 Agent 上下文复制。本文是传统确定性自动化案例；不将其称为已部署的自主 Agent，也不据此修改现有 n8n 工作流。

复用时以实际问题衡量价值：已批准版本是否正确签发，是否重复发送，签署凭证及 PDF 是否完整归档，异常是否有明确责任人；而不是以工作流节点数或调用成功率衡量。

关联：[[Agent-Workflow-Patterns]]、[[Agent-Harness]]、[[Agent-Security]]、[[Verifiable-Agent-Engineering]]。

编译方式：新版 Schema 深度编译，direct execution；未调用宿主 Agent 或专用 Skill。原文保留例外：公开 Git 再发布权限未确认，Registry 哈希对应临时来源登记记录，不是网页正文哈希，未保存完整原文。
