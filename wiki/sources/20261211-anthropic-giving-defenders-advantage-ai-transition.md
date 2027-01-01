---
type: source-summary
title: "Giving defenders the advantage in the AI transition"
canonical_url: "https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition"
author: "Michael Moore (Anthropic)"
published: 2026-12-11
created: 2026-12-31
updated: 2026-12-31
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - agent-security
  - ai-deployment
  - verification
source_locator:
  - "How we got here：Mythos Preview 漏洞利用评估、Glasswing 扫描与验证积压"
  - "Where this leads：defense advantage 长期预测与形式验证路径"
  - "What to do now / 1–2：暴露面、外网补丁与真实攻击窗口"
  - "What to do now / 3–4：抗钓鱼身份认证、账户恢复、特权与应用凭据"
  - "What to do now / 5–6：EDR、日志、Agent 检索和调查演练"
---

# Anthropic：AI 时代如何让防守方取得优势

## 来源定位与主张等级

Anthropic Cybersecurity Lead Michael Moore 于 **2026-12-11** 发表[官方文章](https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition)，核心不是“AI 必然让防御立即获胜”，而是**攻防双方的能力和节奏都提高，防守方若保有资产内在知识、身份/权限控制、及时补丁和可执行恢复机制，才可能将其转化为防御优势**。本文是一篇提出可执行控制优先级的厂商立场文章；其研究图示与若干数字来自厂商其他评测、外部报告，未由本篇独立复现实验。本次 R2 Raw 为可获取的完整文章正文和图片**文字图注**，不包含媒体二进制与链接后文献全文。

## 攻击能力提高、证据边界与形式证明（How we got here / Where this leads）

Anthropic 报告 Claude Mythos Preview 在**已知、已修复、仅 Firefox JavaScript shell 的漏洞利用测试**中成功率为 **72.4%**，而所对比 Opus 4.6 在同条件下不到 **1%**；这个基准**并不包括完整浏览器全部防护、未知漏洞普遍成功率或真实内网渗透成功率**。另外作者称 Mythos 在 18 个历史 Firefox JS patch 的测试中能对 **8 个**构造可工作 exploit，第一个样本不到一小时（外链为 [n-day 研究](https://red.anthropic.com/2026/n-days)），并称 Project Glasswing 在伙伴系统发现成千上万漏洞，但不能把**自动发现数量**看作已确认可利用漏洞数量或已修复漏洞数量。

作者指出**漏洞验证、优先级与修复资源的排队**可能落后于模型扫描速度。由此得出长期愿景：更多代码能够由 Agent 在生产前静态分析/红队检测，部分性质可经形式验证证明，而非只靠黑盒尝试。图示的程序安全证明可在**定义好的入口、形式模型、假设与受覆盖路径**上排除某类内存安全故障，**不构成对所有漏洞、全部外部依赖、业务逻辑或实际部署环境的全面证明**。形式验证结果也须审查可信基、系统假设、证明覆盖和实现版本。这与 [[Generation-Verification-Asymmetry]] 的“生成增多可能令验证积压”形成实质关联，但形式检查也可能提高验证容量。

文章关于“AI 最终有利于守方”属于**战略预测**，而非已通过真实世界因果对照验证的结论。攻方只需一条路径，守方需保护多入口；同时守方更了解拓扑、资产所有人、配置、部署窗口和可选择关闭/隔离路径，有利于防护调度。后者不是无条件优势，要看资产清单真实性、认证强度、变更响应 SLA、日志可用性、对关键业务中断的容忍度。

## 六项防御控制：优先级、真实完成条件与依赖

| 原文步骤 | 意图与优先级 | 可核验终态（本库综合） |
| --- | --- | --- |
| 1. Reduce what you expose to the internet | 从公开扫描视角检查所有域名/IP、第三方/供应商入口、移动后端、旧服务、云端控制台；发现未知资产、指定 owner、限制访问并退役不必要入口。 | 公网扫描/已知资产对照、无主资产处理队列，管理界面经可信网络/私有路径访问，回测对外 reachability；单纯登记工单不等于已收缩攻击面。 |
| 2. Patch internet-facing systems fastest | 历史 patch→exploit 自动化缩短窗口；优先已公开利用、外网暴露、可远程执行的关键缺陷。作者建议对**严重外网漏洞在发布补丁后 24h 内**修补，分阶段 rollout 并具备可回退能力。 | 记录 CVE/供应商补丁版本、已安装版本、真实公网暴露、回归检查与有效回退；24h 是 Anthropic 建议而非通用法规或所有系统可行 SLA。 |
| 3. Require phishing-resistant authentication | 先保证管理账号的 passkey / FIDO2 硬件密钥，再向普通用户扩展；阻断弱 SMS/电话兜底和 helpdesk 社工重置。 | 账号认证策略、passkey 实际启用比例、恢复通道等强度和未知设备/恢复事件审计；不能仅凭 “MFA 已开启” 认定抗钓鱼。 |
| 4. Cut standing access | 清理人、应用、API keys、SaaS 集成与备份程序中长期未用的权限，做短效授权和回收，审查第三方集成。 | 识别每个 principal / token / service account 及其实际用途、最后使用时间、有效作用域、撤销回执和所有间接访问路径。 |
| 5. Properly configure EDR | 在可运行的 host 安装并校验端点检测响应；提前指定有权执行隔离/终止的负责人。 | 端点覆盖清单、健康状态、策略、响应权限、断网/离线与回滚演练，必要时人工授权；部署 agent 不意味着已经具备可执行 containment。 |
| 6. Record enough to investigate | 统一必要的访问、身份、网络和系统审计日志，允许防御 Agent 读取、关联与制作 incident timeline。 | 日志覆盖、时钟同步、访问权限、保留期、日志中的数据/指令信任边界、调查证据引用和响应者复核；将攻击者写入的日志文本作为**不可信内容**。 |

作者引用 Verizon 2026 DBIR 报告漏洞利用占侵入途径 **31%**（上一年度约 **20%**），以及 Google Mandiant 2025 事件中 **11%** 与 voice phishing 相关等；这些数字是**异质外部资料各自的原始定义及样本**，不得加总、直接推算本组织被攻击概率或预测明年增幅。文章所引 Drupal 漏洞从 11-18 修复到约一天后被报告真实攻击，属于个案；支撑“需缩短修复窗口”，不构成所有外网缺陷中位数均约一天。

## 最关键的交叉风险：让 Agent 读日志，同时必须防止日志变成指令

原文第六步专门提醒攻击者可写入包含影响 Agent 的文本。安全日志可以成为证据链，也可能作为 **Prompt Injection 载体**。因此在 [[Agent-Attack-Surface]] 和 [[Agent-Security]] 的分层中，日志读取、检索、总结与响应**不是同一权限等级**：外部来源进入只读 evidence context，不可自动提升为运行指令；身份/时间/来源、数据完整性与结构化事件字段需要独立验证。涉及主机隔离、账户禁用、凭据旋转等高后果 action，应由明确 owner、最小权限、前置授权、可审计回执、目标系统终态和恢复/回退链控制。更强模型不天然取代 EDR、身份治理和受监管审批。

## 本库综合：从“买安全 AI”转为“能验证的防守运行体系”

已有 [[20261020-anthropic-attack-surface-reduction]] 的 25 项 OSS 项目共 493 个可达面问题，是**研究对象上的发现**，不等于 493 个已被黑客利用的生产系统；本篇将它从静态代码分析放进了资产曝光、修复与应急闭环。建议按三张独立账管理：① exposure（发现、关闭与仍公网可达）；② remediation（缺陷真实修补与版本证据）；③ response（监测、身份、特权、调查及恢复）。每项给定 owner、适用风险、完成判据、回滚机制并验证生产最终状态；不凭工单完成率或 Agent 编写修复 PR 数冒充风险降低。

**边界**：若组织拥有大量无源代码遗留设备、受监管终端、供应链闭源依赖、无法缩短补丁窗口的医疗生产设备，优先采取分区、访问限制、监控与替代控制，并由指定业务负责人审批风险。修补建议不能擅自扩大 Agent 执行权限；厂商对安全模型效果的自报尤其需要与真实外部验证区分。
