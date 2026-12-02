---
type: source-summary
title: "How we're rethinking work at Cloudflare with Cloudflare OS"
created: 2026-08-06
updated: 2026-11-28
tags:
  - source-summary
  - organization
  - governance
  - enterprise-ai
  - context-engineering
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://blog.cloudflare.com/how-we-use-ai-with-cloudflare-os/"
---

# How we're rethinking work at Cloudflare with Cloudflare OS

> Sam Rhea，2026-08-05，Cloudflare CIO内部实践自述。medium支持公开设计及政策，不是效果或安全独立审计。

## 编译摘要

五原则：实际JTBD优先、非工程人员可用、人负责输出、组织上下文重要、不扩大现有权限。人定义质量/测试/工作流，部署者及团队负责输出，离职管理者继承责任；共享时接收者以自己的权限认证。后者是权限原则，并未明确共享后所有输出责任、邮箱委托责任或后台身份撤销。责任不等于自动继承权限。

Engineering Codex按仓库/domain owner建立规范，Agent辅助计划、MR/设计/事故报告review。非工程人员先向magic email提交不想做的工作，由真人与AI处理并观察数百至数千会话，提炼skill及context，再形成可运行工作流。是作者描述的需求发现方式，非对照证明比培训或自助更优；候选经验仍须获授权并验证。

V1云容器、Zero Trust、MCP Portal、受用户权限约束的连接、自建MCP扩展角色/地区限制、AI Gateway过滤/日志/DLP与模型控制。临时环境不等于全部副作用、持久资产及连接器隔离；自建有维护成本。V2让AI生成代码而非重复推理每一步，支持按需、事件及调度运行；gatekeeper负责应用的数据查询。CIO的IT报告初始加载零推理Token，草拟回复仍用AI并由人review/send；非整个应用零成本。共享接收者重新认证是设计声明，不证明不存在缓存、衍生资产、后台身份及撤销问题。

## 关键数据及边界

四个月近25万potential problems、16,000 blocked merges、近600 designs发现架构问题，非唯一真实缺陷、永久未合并PR或实际事故避免量。过去30天销售估计节省10,000+小时、创建4000+ apps/tools；周使用数千、每日活跃增长为历史自报，不是独立测得净ROI或全员使用率。1,111实习生是当年目标非实际到岗数。

## 回核与局限（2026-11-28）

本地Raw L1–155及[官方博客](https://blog.cloudflare.com/how-we-use-ai-with-cloudflare-os/)五原则、邮箱、平台两版、共享和结果段回核。未取得实际权限配置、部署、审查日志、离职撤销、效果成本及对照；未逐项验证开源产品功能。厂商dogfood不意味着其他组织无条件复制。**本库综合**：以现有可靠接口与最小授权优先；按实际owner、质量、运行身份、共享/交接与撤销验收；不得以产品名称、输出责任或网关存在证明完整控制。原文未声称所有场景必须自建MCP或使用特定模型。

## 关联概念

- [[Human-Owns-Output]]、[[Human-Governor-Agent-Operator]]、[[Ownership]]
- [[Permission-Ratchet-Mechanism]]、[[Context-Engineering]]、[[Model-Context-Protocol-MCP]]
- [[Policy-as-Code-for-Agent-Governance]]、[[Deployment-Product-Flywheel]]、[[Validation-Pipeline]]
