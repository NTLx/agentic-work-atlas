---
type: source-summary
title: "New in Claude Managed Agents: run agents on a schedule and store environment variables in vaults"
created: 2026-06-13
updated: 2026-11-29
tags:
  - source-summary
  - deployment
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://claude.com/blog/whats-new-in-claude-managed-agents"
---

# New in Claude Managed Agents: run agents on a schedule and store environment variables in vaults

> [2026-06-09官方发布](https://claude.com/resources/articles/whats-new-in-claude-managed-agents)，两项功能均为public beta。第149轮完整回读本地Raw摘录及官网L38–62。medium/mixed：官方功能合同与本库工程判断，非生产安全或调度可靠性实测。

## 编译摘要

- Scheduled deployment绑定Agent、环境和cron，每次触发创建新session，支持暂停、恢复、归档及手动触发。无需自建该调度器不意味着所有任务编排、重试、状态、对账、终态验收均由平台保证。Rakuten、Actively AI、Ando为发布方列出的使用案例，非独立效益研究。
- Vault的环境变量凭据在沙盒内呈现占位符，出站HTTP请求在网络边界按配置注入真实凭据；支持合适的CLI/API，MCP亦可使用相应凭据。发布时称轮换后运行session的后续调用使用新值。不是任意本地密钥操作均可用，不保证所有响应或外部日志无秘密。
- Notion CLI补充MCP文件上传等能力，Browserbase利用定时任务核技能目录；这些是互补接口示例而非CLI普遍优于MCP。撤回旧Summary无来源的80%采用率疑问。

## 当前文档回核（2026-11-29）

[Scheduled deployments](https://platform.claude.com/docs/en/managed-agents/scheduled-deployments) L209–211、249–284、344–360与[Create Deployment](https://platform.claude.com/docs/en/api/http/beta/deployments/create)：五字段cron及IANA时区；deployment run成功仅表示创建session，后续生命周期通过session事件追踪。pause不停止已运行session，仍可手动触发；恢复不补发遗漏触发。创建session限流记录失败不立即重试；部分不可恢复错误自动暂停，具体平台有差异。deployment绑定Agent版本，更新Agent不会自动升级既有部署。当前托管功能不具ZDR资格（文档列self-hosted Managed Agents例外），不具HIPAA资格，不能将Vault等同合规或零留存。

[Vaults](https://platform.claude.com/docs/en/managed-agents/vaults?fcdaa149_sort_date=desc) Add a credential及[Secure deployment](https://platform.claude.com/docs/en/managed-agents/secure-deployment) Keep credentials in vaults：MCP凭据按server URL关联，环境变量按出站位置、host和网络配置替换。仅在出站处替换，要求客户端实际传递占位值；本地格式校验或依赖真实秘密计算请求签名的客户端可能失败。服务响应返回的敏感值不自动得到同一保护。应限制网络目标、权限范围、凭据注入位置及动作授权，单独验证响应/日志保护、轮换及撤销。占位符隔离是降低直接暴露风险的机制，非安全证明。

## 对标与边界

[[Agent-Loops]]、[[Deployment-Product-Flywheel]]、[[Agent-Harness]]、[[Security-Hardening-Phase]]：调度、会话、业务工单、凭据及实际外部效果应分别记账；明确幂等、租约/并发、漏触发补偿、恢复及终止条件，不能由cron替代。当前文档与6月发布分开记录，未部署、调用API、故障注入、测轮换时延或修改现有n8n；原Raw不动，新增文档待正式晋升。
