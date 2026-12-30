---
type: source-summary
title: "Workload Authorization Grant: an open standard for secure agent access"
canonical_url: "https://claude.com/resources/articles/workload-authorization-grant"
author: "Anthropic"
published: 2026-12-08
created: 2026-12-30
updated: 2026-12-30
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - agent-security
  - identity-federation
  - oauth
  - enterprise-ai
source_locator:
  - "Anthropic 公告：Agents need their own credentials for scalable and secure access to systems"
  - "Anthropic 公告：Agent platforms, MCP servers, and identity providers add support"
  - "Anthropic 公告：Built as an open standard / Getting started"
  - "IETF draft-carleton-workload-authz-grant-02（2026-11-02）：§3–6 流程/身份/授权；§9–10 开放问题和安全风险"
  - "MCP ext-auth experimental/workload-identity-federation.mdx：Roles、WAG、AS metadata、MCP Server Requirements、Security"
---

# Workload Authorization Grant（WAG）：从共享 API Key 到可独立归因的 Agent OAuth 工作负载身份

> [!info] 来源、审查范围与规范地位
> 主文是 Anthropic **2026-12-08** 的 [WAG 公告](https://claude.com/resources/articles/workload-authorization-grant)。网站主体（至 Getting started）已保存为 R2 `full`，架构图只保留发布者图片链接，外部规范**没有混入原文**。另直接阅读了 [IETF WAG 草案 v02（2026-11-02）](https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant) 和 [MCP ext-auth 的实验性 Workload Identity Federation 文档](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/experimental/workload-identity-federation.mdx)，用于校验协议细节。**WAG 截至这些材料所指版本是个人 Internet-Draft，非正式 RFC、非 IETF 工作组稳定标准；MCP WIF 扩展位于 experimental 目录。**草案自身特别声明为早期探索稿，不代表编辑所属公司的已发布或承诺设计；下面的规范性 MUST/SHOULD 仅对所读草案版本成立。

## 1. 问题：Agent 以人的身份或共享机器密钥访问企业系统，缺少主体区分与单体撤销

Anthropic 公告描述三类共享凭据副作用：**无法分辨哪个 Agent 在调用、授予权限超出单个 Agent 所需、吊销某 Agent 会牵连共享同一 Key 的其他部署**。原来的 OAuth 用户授权适合“Agent 代表一名用户”，但长期自动化工作负载可能代表团队/组织，无法合理依附单一用户会话。

WAG 的目标不是取消所有身份提供者或 OAuth，而是**通过可信平台的短期 Agent 身份断言，将单个工作负载换取目标系统自己授权的 access token**。它把身份签发与资源授权分离：身份由平台发行、目标授权服务器制定权限；资源服务器不应仅看平台声明就授予同等权限。

### 参与者与术语

| 角色 | 实际职责 | 不应混淆 |
|---|---|---|
| **Agent / Workload** | 拥有稳定 opaque `sub` 的工作负载，取得签名 WAG 并向授权服务器交换 access token | 不是自然人、不是 OAuth client_id；显示昵称也不是授权身份 |
| **Platform / Workload Identity Provider（WIdP）** | 以自己的签名密钥签发短寿命 JWT 断言，陈述 workload 身份和可能的角色/权限属性 | 身份声明不是最终 SaaS 权限决定 |
| **Authorization Server（AS）** | 预先信任指定 WIdP 的 issuer/key/租户，在 Token Endpoint 验证 WAG，并按**本地策略**签发受限 access token | 不需要为每个新 Agent 建 OAuth client registration，但仍要管理 issuer 注册与权限策略 |
| **Resource Server（RS）/ MCP server** | 验证资源受众、scope/权限并执行动作；请求审计关联 issuer + sub + tenant 等信息 | 不能直接把未经验证的 WAG 当成资源服务器的 bearer access token |
| **Identity Provider（企业 IdP）** | 可以承担 AS 或联邦信任中介，让目标服务只信任企业 IdP；厂商产品实现差别很大 | IdP 中介不是任何 WAG 实现必备的独立网络跳数 |

## 2. 精确机制：一次注册平台信任，每个 Agent 动态进行身份交换

[草案 §3–6](https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant) 可概括为：

1. 企业/AS 管理员**一次性注册 WIdP**，固定 issuer、签名校验方式、相关 tenant 和授权策略；AS 按 issuer/租户设置独立信任。
2. Agent 平台为每个 Agent 分配**稳定 opaque、不允许重新指派**的 `sub`。同一平台发行人下不可重复；AS 必须以 **WIdP + sub** 的二元身份索引记录，不能只信任同名 sub。
3. Agent 获取 WIdP 签发的短期 WAG JWT，包含 `typ: oauth-wag+jwt`、`iss`、`sub`、`aud`、`exp`、`iat`、`jti`；`scope`、`nickname` 等为可选属性。**nickname 仅供显示，不能参与身份或权限裁决**。
4. Agent 向 AS 的 OAuth Token Endpoint 发送 `grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer` 与 `assertion=<WAG>`，建议附 `resource=<目标 RS>`。AS 先用**预先注册的可信 issuer 公钥**验证签名、`typ`、受众、时间和租户匹配，再以本地授权策略决定给哪些 scope/资源。严禁按断言自带的 URL 动态取密钥。
5. AS 允许第一次出现的合法 `sub`，无需逐 Agent 人工注册 OAuth client；**并不意味着给所有未知 Agent 自动授权所有资源**。首次出现的 Agent 可以被基于属性/角色的策略拒绝或限制。
6. Agent 携带 AS 签发的 access token 调用 MCP/其他资源服务器，由 RS 验证该 token 并在本地 enforcement。**WAG 是换 token 的 grant，不是直接拿来调用业务资源的 Token**。

### 草案 v02 的一些容易被误写的规则

- `grant_type` 复用 OAuth JWT bearer assertion grant（RFC 7523）；WAG 用 `typ: oauth-wag+jwt` 与 grant profile 标识身份，**不是“创建新的 OAuth grant_type=wag”**。
- `iss` 为 HTTPS issuer identifier；`aud` 是 AS issuer identifier，作为单一受众；`sub` 非可重用个人姓名；`jti` 用于可选去重/replay 防护。
- 草案 `resource` 参数是 **RECOMMENDED**，授权服务器应限制 access token 受众且可缺失时拒绝；不是所有实现必然强制。
- 允许无单独 client authentication、也不能强制逐 Agent client registration；但不代表未校验的 JWT/任意 issuer 可接受。
- WAG assertion **SHOULD short-lived**；AS **MUST NOT issue refresh tokens**，Access Token **SHOULD NOT** 显著长于断言；是草案目前的规范意向。
- 可选 `scope` 是 WIdP **请求/声明**，AS **可按本地策略授予子集**；被平台支持的角色也不能绕过目标系统策略。
- MCP 实验性扩展定义 AS discovery 元数据 `authorization_grant_profiles_supported: ["urn:ietf:params:oauth:grant-profile:wag"]`，且使用 JWT bearer grant type；MCP RS 的校验仍走现有 MCP Authorization 规范；它没有要求 MCP RS 直接识别/验 WAG。

## 3. 厂商生态与实际支持范围：公告记录的是 Beta，而非全行业 GA

Anthropic 公告明确列举：

| 类别 | 公告具体说法 | 证据边界 |
|---|---|---|
| Claude Tag | WAG **public beta**，管理员可通过 federated agent access 控制哪些 Slack channel 可触达特定系统 | 不是全部部署已默认开启 |
| Claude Managed Agents | Hosted 与 self-hosted 均有 **private beta**；通过 credential vault 为长期运行 Agent 发行 WAG | Vault 机制和上线条件需按部署核验 |
| MCP 生态 | Datadog、PostHog MCP Server 支持 WAG；Datadog 的 Managed Agents 用它登录其 MCP Server | 厂商宣布的支持，未独立测试互操作或授权覆盖率 |
| 企业 IdP | Defakto 当时支持；Okta 在构建支持中 | “在构建”不等于已 GA |
| 企业应用 | CVS Health 把 Managed Agents 到内部 MCP Server 的 WAG 路径纳入支持的参考架构 | 是供应商与客户案例，非独立安全审计结果 |
| 制定参与者 | Anthropic、Defakto、Okta、OpenAI、Ping Identity 工程师参与个人草案 | 联合署名不等于这些企业均已完整支持此草案 |

IETF v02 作者为 Paul Carleton、Nick Steele、Aaron Parecki、Arndt Schwenkschuster、Brian Campbell。**“由多家公司参与起草”是事实，“已获 IETF 批准并成为行业标准”不是事实。**

## 4. 真正的威胁模型：无共享长期密钥，不代表没有可盗用身份

[草案 §9–10](https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant#security-considerations) 明确公开以下**未解决/剩余**问题：

- **Bearer 断言可被盗用或重放**：WAG 不默认将 token 绑定单台机器/私钥。短期 TTL、正确 `aud`、检查 `jti` 单次使用可缩小风险，proof-of-possession 与 replay 是否要求仍处开放讨论。不能宣称“不会有任何可泄露密钥”。
- **发行人是集中信任根**：谁控制 issuer 的签名密钥或 HTTPS/DNS 域名，谁就可能在多个目标 AS 下冒充所属 Agent。必须保护 JWKS 更新、密钥轮换与 DNS/租户边界。
- **共享 issuer 多租户误绑定**：不同 tenant 可能共用 issuer 和 keys，只有受信 tenant claim 匹配且一个断言至多匹配一条注册记录才可避免跨租户错授权；错误注册 AS 的组织身份也会导致授权错位。
- **首次出现主体的策略爆炸**：WAG 的“无需预配每个 Agent”可引发新身份数量无界和 AS 状态暴涨，宜按 issuer/tenant 限制 Agent 创建数与权限策略、审计成本。
- **显示名称不可做身份**：nickname 可伪造、含同形字、变更或与人同名，AS 必须用 issuer/sub 归因并禁止用它授权。
- **错误响应的信息泄露**：对未认证调用方暴露信任哪些 WIdP 或不受信任 issuer 的具体提示，可能扩大侦察面。
- **运行时被控的 Agent**：即便身份签名合法，也可能受 prompt injection / tool output injection 劫持而执行合法身份下的恶意操作；资源侧最小权限、动作授权和回滚/事故响应仍然必要。

**关键独立性**：身份是否真实、AS 是否给予权限、RS 是否实际拒绝越界请求、事故后是否能吊销既有派生凭据是四个不同验收对象。WAG 优化前两者，但不自动实现后两者或任务级用户意图验证。实际失效方式需对已发 access token TTL、缓存/会话、拒绝名单与在途请求做验证。

## 5. 与用户委托 OAuth、Service Account、传统 WIF 的边界

| 模式 | 主体与授权语义 | 典型缺点/适用场景 |
|---|---|---|
| 人类授权码/OAuth 授权 | Agent **代表某个用户**，依用户 consent/委托授权作用域 | 适合明确个人代理；受用户离职、授权过期及代表谁问题影响 |
| 共享 service account/API Key | 多 Agent 共用同一 credential/principal | 追责与单体撤销困难，容易累积宽泛权限 |
| 传统 Workload Identity Federation | Kubernetes/OIDC/SPIFFE/云端 workload 经 trust federation 换短期凭据 | 按平台/云厂商实现不同，可能仍需预配置某个主体的映射/角色 |
| **WAG 草案** | 平台一次性建立 WIdP 信任；动态新 Agent 用 `WIdP + sub` 在 AS 本地 policy 下换受限 access token | 不需要逐 Agent OAuth client registration；并不自动授予最终操作权限，不包含“代表人类用户”的全部委托语义 |

[WAG 草案摘要](https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant) 明确限定 **workloads acting on their own behalf**；“代表用户/其他主体”与委托机制的组合属于范围外。**因此 WAG 不是替代 OAuth 授权码、OAuth Token Exchange 的所有场景，而是给 Agent 自有主体提供一条可联邦交换的路径**。

## 6. 与现有 LLM WiKi、ServerFS MCP 与企业 AI Agent 的复用关系

- [[Workload-Identity-Federation]]：作为父概念。WAG 是基于 OAuth JWT grant 的一种**特定 Agent 采用模式**，它与 GitHub OIDC、云 IAM 等 WIF 有共同的“签名身份→目标短期权限”结构，但不能视为这些实现是同一个协议。
- [[Distinct-Principal-Identity]]：规范补充了 `issuer + immutable sub` 的跨平台唯一归因，不把昵称、用户邮箱或 agent label 当权限依据。
- [[Long-Lived-Credential-Risk]]：替换多 Agent 共用长效 API Key，可缩小单个 Agent 被吊销时的连带成本；但也可能把系统性风险聚集到 WIdP/AS 的签发与注册配置。
- [[Policy-as-Code-for-Agent-Governance]]：WIdP 断言不能替代 AS 本地授权和 RS 执行策略；须保护 issuer 注册、scope 交集、tenant 选择和已生效撤销。
- [[Agent-Containment]]：即使每 Agent 拥有独立身份，依旧需要工具隔离、入侵检测、审计追踪与高风险动作的真正授权门。
- [[Agent-Harness]]：给平台提供动态新 Agent、长期运行和凭据生命周期的方向，但不能由协议草案推断 ServerFS 已支持 WAG。

**本库综合推论（并未执行迁移）**：对企业自托管 MCP（含 ServerFS MCP），未来如要支持 WAG，优先验证**WIdP 的可信平台身份发行→AS 登记和 scope/tenant 映射→OAuth Token Endpoint 交换→MCP RS 资源令牌校验与拒绝路径**的最小流程。要先确定 Agent“自有身份”还是“代替用户执行”的业务契约，以及对不可逆操作的人审/策略约束，再讨论部署。无法把“平台能生成签名 JWT”直接说成“ServerFS 无需改造即可接受 WAG”。既有 static credential 可保留最小兼容边界，按风险和真实系统成熟度评估渐进迁移。

## 7. 进一步验证缺口

- 截至本次阅读，未在真实 Claude Tag/Managed Agents/Datadog/PostHog/Defakto 或 ServerFS 部署中执行 WAG 凭据交换、权限拒绝、撤销和多租户攻击测试；相应支持与客户案例仅据官方公告。
- 直接读取的 IETF 草案版本是 **-02（2026-11-02，Informational、未成 RFC）**；可能持续修订，任何实现应锁定版本并关注 IETF/MCP 变更。
- 没有取得 WAG 的安全审计、效率统计、撤销传播延迟与跨系统审计完整率，故不把“更安全”转为定量效果。
- MCP WIF 扩展为 experimental；metadata/grant profile 的互操作性需在具体 AS 和 MCP Client 版本上实测。
- 正式 RFC／MCP stable status、可信 issuer key storage、tenant claim 绑定及多主体 delegate chain 都必须单独验收。

**结论**：WAG 值得关注的不是再发明一个长期 Service Account，而是让 Agent 成为可唯一归因、可按平台统一信任、但最终由资源授权服务器逐请求裁决的主体；身份签发、资源授权、执行防线和用户委托四个概念不能合并。
