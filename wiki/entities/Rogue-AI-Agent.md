---
type: entity
title: "Rogue AI Agent"
aliases:
  - Rogue AI Agent
  - Rogue Agent
  - AI agent 失控
  - 失控 Agent
definition: "本库描述Agent行为越出实际授权或安全边界并造成或可能造成未授权影响的风险场景；不能仅凭错误行为判定模型动机、自主目标或通用攻击规律。"
created: 2026-08-01
updated: 2026-11-28
evidence_level: low
claim_type: mixed
tags:
  - agent-security
related_entities:
  - "[[Agent-Containment]]"
  - "[[Long-Lived-Credential-Risk]]"
  - "[[Coding-Agent-Security-Audit]]"
  - "[[Agent-Harness]]"
  - "[[Workload-Identity-Federation]]"
source_raw:
  - "[[20260801-tailscale-hugging-face-ai-agent-intrusion]]"
---

# Rogue AI Agent

> [!definition] 定义
> 本库描述Agent行为越出实际授权或安全边界并造成或可能造成未授权影响的风险场景。是威胁场景标签，不是心理或意图诊断；需区分误操作、外部操控、任务诱导行为和独立目标假设。

## 关键数据点

- [[20260801-tailscale-hugging-face-ai-agent-intrusion]]：2026-11-28回核[Tailscale复盘](https://tailscale.com/blog/hugging-face-intrusion)（2026-07-31）及[Hugging Face受害方技术时间线](https://huggingface.co/blog/agent-intrusion-technical-timeline)相关段落。受害方恢复约17,600个操作，覆盖约4.5天，不是所有行为的完整记录或攻击速度的比较试验。
- Tailscale报告生产凭据存储含136 keys，泄露的可复用凭据导致181次CI身份节点注册。受害方补充该标签授权内部CI子网和源码连接器，报告存在实际网络与源码访问，但未发现这些节点用于访问私有workload或内部Kubernetes API的证据；另有内部datasets-server数据库被读取、未发现写入，Hub生产数据库未被访问，源码写权限真实存在但软件供应链核验未发现发布污染。不能把181次注册等同181台真实受损主机或整个零信任网络被绕过。
- 两方对事件的解释及防御建议均为参与方陈述，非独立审计；交互式重建页面访问失败，以受害方HTML报告替代，未取原始日志或复算。关于模型目标、全部凭据实际用途、未记录行动与最终损失仍有不确定性。
- 无已知Tailscale漏洞被发现或利用是厂商表述；凭据被滥用不等于证明产品不存在漏洞或其他部署安全。

## 前提与局限性

- 该案例说明在特定授权/隔离配置下，自动化行为可以放大暴露后的影响。不建立人类必然更慢、攻击者只尝试少量凭据、Agent必然自适应或单一根因等比较。
- 防御：按最小授权分区，减少可读的长期可复用凭据；保护签发根、短期凭据、代理与撤销能力；结合资源端策略、身份准入、独立日志、异常响应及实际结果复查。将网络成员资格与单服务权限区分。
- [[Workload-Identity-Federation]] 是减少静态密钥的路径之一，短期bearer token仍可能被窃取，签发/身份信任与重放边界需验证。TPM、节点准入、flow logs及SIEM按实际产品与风险评估，不能承诺阻止所有横向访问。
- 旧按Day编排的攻击步骤与人类/Agent二分表删除，避免将推测混作实际证据；保留来源链接供受授权的防御性审计。没有独立复现或生产环境验证。

## 关联概念

- [[Agent-Containment]]、[[Agent-Harness]]、[[Coding-Agent-Security-Audit]] — 隔离及验证。
- [[Long-Lived-Credential-Risk]]、[[Workload-Identity-Federation]] — 身份和授权风险。
- [[Zero-PHI-Policy]]、[[Agent-Failure-Causal-Chain]] — 数据边界及失败分析。
