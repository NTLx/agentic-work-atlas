---
type: source-summary
title: "Inside the Codex sandbox"
canonical_url: "https://openai.com/index/inside-the-codex-sandbox/"
raw_state: full
raw_storage: r2
created: 2026-12-02
updated: 2026-12-02
tags:
  - source-summary
  - agent-security
  - architecture
  - engineering
evidence_level: medium
claim_type: mixed
source_locator:
  - "Choosing the sandbox boundaries"
  - "Designing the sandbox"
  - "How the harness leverages the sandbox"
  - "Configuring the sandbox / Network permissions / Layering configuration and enforcing limits"
  - "Using the codex sandbox command / Example: sandboxing an MCP server"
  - "Codex sandbox implementation / Network proxy / macOS / Linux / Windows"
  - "Building on the Codex sandbox"
---

# Inside the Codex sandbox

> 来源：OpenAI Engineering，Michael Bolin，2026-11-18。2026-12-02 重新读取官方文章，并从 Vercel 临时沙箱提取正文、原有标题、链接、21 个代码块、4 张图的原有 alt 文本和致谢。原图像素、网页交互和视觉布局未保存；Markdown 不等同原始 HTML 的字节镜像。原文私有 R2；以下为研究笔记。厂商工程披露不等同独立安全评测；本文未对实际安装版本做隔离渗透测试。

## 控制面与执行面的区别

原文的主要设计问题是如何让 Codex 在用户已有开发环境工作，同时约束命令的实际资源访问能力。统一 permission profile 表达文件系统、网络和命令执行约束；harness 负责解析工具请求、判断是否给予额外权限，然后调用平台实现。模型能够提出扩大权限的请求，并不意味着它能够自行授予权限。被限制的子进程仍继承相应约束。

:workspace 以工作区可写、若干敏感配置受保护、广泛可读及默认无网络取得开发可用性。读取能力不是保密能力；即使工作区以外不能写，秘密仍可能通过广泛读取暴露。被忽略的依赖、插件、构建产物等可能被宿主程序再次执行，形成隔离外影响。因此不能用 Git diff 干净代替运行环境完整性证明。

**综合**：把模型请求、受信任的权限策略、实际 OS 强制机制、外部服务副作用与结果验收分开。每条跨边界路径必须有自身的控制点。默认拒绝与必要业务访问的平衡需要实际工作流正反例测试，而非扩大到无约束执行。

## 声明式配置及企业治理

原文说明命名 profile 继承、工作区根路径、读写拒绝规则和网络域名规则；配置 tables 按层合并，arrays 整体替换；管理端 requirements 可以限定可用 profiles。更高优先级策略可以限制用户的选择。示例配置属于 2026-11-18 文章所述设计，不能直接当成所有 Codex 版本当前参数或配置优先级的证明。

值得复用的是**默认配置与约束策略分离**：允许项目在受保护的边界内自定义，组织级约束由不同信任主体控制。配置解析须验证最终有效策略，而非只检查某个 TOML 文件。应覆盖配置覆盖、缺省值、目录规则匹配、规则新增/撤销、审批拒绝及不同主体身份。与 [[Policy-as-Code-for-Agent-Governance]] 和 [[Least-Agency]] 相连。

## 网络策略不等于端到端授权

域名过滤依赖实际启用的 network proxy 及 OS 阻断直接连接；只设置代理环境变量并不足够。代理在授权后解析目标；本地服务、允许的域名和协议仍可能承载超出任务目的的数据或操作。文章明确讨论了宽泛域名与 DNS 访问的潜在风险。

**推论**：企业 Agent 需要分别验证主体、服务、资源、操作、数据用途、网络出口与凭据的组合；合法目的地址不必然使任意请求合法。不能将域名允许列表提升为通用的业务授权系统。凭据宜独立保管并在受信任的执行侧按任务作用域使用。

## MCP 与命令沙箱不是同一边界

原文指出 Codex 不默认以命令沙箱约束 stdio MCP server 的启动，因为无法自动推断各 Server 的依赖和资源需求。文章给出了独立沙箱启动 memory MCP 的思路，并区分依赖准备与受限运行。原文示例不是普遍适配所有 Server 的部署处方，也不证明远程 MCP Server 的服务端资源受到本地限制。

因此审查 MCP 时应单独验证启动命令、Server 进程、凭据来源、传输、远端执行、资源和工具的可见及可写范围，不能把宿主 Agent 的 profile 等同全部工具调用的权限。与 [[Agent-Harness]]、[[Agent-Containment]]、[[Long-Lived-Credential-Risk]] 和 Anthropic brain/hands 分离案例互补。工具接口中的参数限制还需要由实际执行者重新执行授权检查。

## 跨平台共同 API 与非等价执行

| 平台 | 原文机制概述 | 验收重点 |
|---|---|---|
| macOS | Seatbelt 内核策略，sandbox-exec，受限连接与网络代理 | 真实可读写目录、宿主服务、OS 版本支持和策略语义 |
| Linux | bubblewrap 文件/命名空间隔离与 seccomp-bpf 等进程约束，隔离环境接入受控代理 | 运行时依赖与可用性、真实命名空间与拒绝效果、新文件、外部接口 |
| Windows | 文章描述向兼容设备上的 Microsoft eXecution Container (MXC) 迁移，原生进程隔离 | 确认安装版本及兼容性、路径别名、不同盘符、网络和宿主资源 |

Linux 与 Windows 的 deny glob 在文中描述为启动时展开成具体路径，对运行中新增匹配路径并非动态覆盖。Windows 的 MXC 对更具体路径和同一资源别名有明确权限冲突规则；Windows 与 macOS 可达的本地服务边界也不同。统一 profile 是表达和调用接口，并非所有平台具有完全相同的实际保证。macOS Seatbelt 所依赖的接口有弃用提示，Windows 迁移尚是文章所述阶段，不能推断全面部署。

## 工程应用：从配置验收转向能力验收

建议对每个具体产品/OS/安装版本维护最小的行为测试矩阵：正常操作可完成；未授权读写与直接出口被阻断；变更后的路径、符号链接、子进程及独立工具入口仍符合约束；审批拒绝不产生外部效果；撤销和中断后检查剩余执行与副作用。测试使用合成资源，不接触真实敏感材料。不能用一项系统调用的拒绝结果证明系统安全。

与 [[20261118-openai-managing-frontier-ai-risk]] 对照：执行层隔离降低可达能力，模型对齐、动作筛查、监控和外部停机处理不同风险。一个机制不应被赋予它无法提供的保证。与 [[20261119-pragmaticengineer-harjot-gill]] 的软件工厂结合，扩展任务并行度前应先证明控制和验收能力能够覆盖相应执行面。未复现产品实现及性能，不宣称这些机制已覆盖所有威胁。
