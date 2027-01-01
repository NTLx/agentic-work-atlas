---
type: source-summary
title: "MOAT: Porting 100+ CUDA Projects to ROCm with AI Agents"
canonical_url: "https://rocm.blogs.amd.com/software-tools-optimization/moat-agent-ports/README.html"
author: "Jeff Daily (AMD ROCm Blogs)"
published: 2026-12-11
created: 2026-12-31
updated: 2026-12-31
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - agentic-engineering
  - ai-deployment
  - agent-skills
source_locator:
  - "At a Glance / Fun Facts：截至 2026-11-30 的漏斗、测试与 token 数"
  - "How MOAT Works / What a Person Decides：五角色与上游交互审批"
  - "How the Ports Are Built：CMake 兼容层、PyTorch hipify、异构代码"
  - "What the Agents Learned：warp/wavefront、运行时故障与跨项目 Skill"
  - "Bugs Found Along the Way：项目本身、ROCm 与 LLVM 缺陷和复现"
  - "Port Your Own CUDA Project with AMD Skills / Try the Ports：公开 Skill 与 Fork 验收"
---

# MOAT：127 个 CUDA→ROCm 移植所展示的 Agent 工程工厂

## 来源、时点和测量对象

AMD ROCm Blogs 的 [Jeff Daily 原文](https://rocm.blogs.amd.com/software-tools-optimization/moat-agent-ports/README.html)发表于 **2026-12-11**，其累积数据截至 **2026-11-30**。MOAT 是 **Migration Orchestration via Automated Translation**；它调度现成 Claude Code / Codex，为多个独立开源 CUDA 项目编写 HIP/ROCm 可构建版本并验证。文章承认文稿曾由 MOAT 内 Agent 从自身记录起草，再由作者审校，故其统计是**项目团队自报遥测**，不是独立第三方大样本评估。Raw 存储全文主要章节、代码及图注；不包含外链仓库的全部历史、图像二进制或单独项目测试产物。

**关键区分**：一项“移植完成”指在 AMD 指定硬件测试门中通过该项目自己的测试，并不是**127 个上游项目均接受、127 个项目正式发版、与 CUDA 性能相同**或所有 CUDA 项目都可移植。源码和测试覆盖如果有盲区，三个平台测试通过也不代表科学正确性、竞态/未定义行为、长期性能和实际使用完备。

## 漏斗、人工决策和成本

| 指标 | AMD 截至 2026-11-30 自报值 | 不可误读为 |
| --- | ---: | --- |
| 发现/筛选候选项目 | **587** | 全开源 CUDA 软件目录 |
| Fork/采纳项目 | **179** | 全部完成移植 |
| 完成并通过自己测试的 Port | **127** | 上游全部合并 |
| Upstream PR 发起 | **119** | 119 个合并 |
| PR 已合并或 landed | **38** | 127 个项目均已部署 |
| PR 仍开放 / 关闭 | **77 / 4** | 合并率必然持续上升 |
| 符合 wave 两种宽度与 Windows 的完成 Port | **105** | 无需补测全部平台 |
| Agent token 总量 | **约 1.11 亿** | 官方同价账单或 GPU 使用量 |
| Build 命令（失败） | **6,257（1,992）** | 每个失败即一个独立缺陷 |
| Test 命令（报错） | **6,411（1,760）** | 1,760 个独立回归或失败案例 |
| 项目中发现潜伏缺陷 | **≥70，涉及 40 项目** | 全部是 ROCm 移植错误 |
| 向 ROCm/AMD 库报告问题 / LLVM 缺陷 | **45 / 8** | 均已上游合并修复 |
| 知识库 Skill 故障条目 | **330+，其中 93 个运行时模式** | 330 条经过不同模型独立复现 |

作者还按角色称 token 主要耗于 **Validator 约 4,800 万**，而 Porter 约 **3,200 万**、Reviewer 约 **1,200 万**、Planner 约 **700 万**；验证往往需要每个平台重复运行、变更后所有 gate 重新核验，因此**执行成本瓶颈并不必然在生成代码**。作者称中位完成 Port 约 **71 万 token**，最贵 opencv_contrib 约 **370 万**、最省 tsne-cuda 约 **6.7 万**，多个早期项目没有完整 token 记录，所有累积值是**下界估算**。Build wall time 约 **146 h**、Test 约 **299 h**为命令耗时汇总，不等于流水线关键路径、人类工时或 GPU/云账单。

**漏斗分母**：筛出的 587 包括不是目标的 174、已有 AMD 支持的 84、他人已移植 32、暂不推进 31 等；并非“587 失败 460”。PR 38/119 为截至统计时点的已合并比例，77 仍开放和 4 关闭；它不是上游整体永远的接受率。127 已完成与 119 PR 之间不应擅自按 1:1 推演。

## 五个 Agent 角色与可信边界（How MOAT Works / What a Person Decides）

1. **Intake**：查看许可证、原有 AMD 支持、可行性，提交建议，但**不能决定采纳或创建 fork**。
2. **Planner**：解析仓库构建系统与 CUDA API surface，写 `plan.md`，选择移植路径。
3. **Porter**：仅在 AMD fork 的 `moat-port` 分支移植、编译。
4. **Reviewer**：独立审查 diff，发现问题后可退回 Porter。
5. **Validator**：在真实 AMD GPU 和 Windows 环境运行项目原生测试，记录**测试对应的确切 commit**；代码改变即使此前通过也要重新核验三个 gate。

这些是**串联但会反馈迭代的角色**，不是五个独立大模型的必要条件。MOAT 将各项目状态持久化，使不同机器可继续未完成工作，使用外部控制层限制 Agent 无法独自越过的权限边界。

人类在 **采纳项目、许可证批准/豁免、终止项目、是否豁免某个测试 gate、任何对上游仓库可见的 PR 或维护者回复**处决策。每个项目最多一条上游 PR，PR 先经人类预览批准，明确披露 AI 作者；维护者可 opt out 并由系统在候选、采纳、PR 三处阻断。**Agent 不能发起自动化无穷催促或绕过 maintainer 拒绝**。这里最有价值的不是生成代码本身，而是**工具级硬约束 + 人类拥有不可逆对外权限 + 原生测试证据**。

## 最小完整移植：保持 CUDA 功能，新增 HIP 路径（How the Ports Are Built）

- **CMake 项目**：在 HIP 构建才加载的兼容 header 中把 `cudaMalloc` 等 API 名映射至 HIP API，同时 `enable_language(HIP)`；尽量保留同一源码树的 CUDA build。条件路径上的 shadow headers 避免为两个 GPU 生态维护永久分叉。代码编译也要用 `nvcc` 验证原 CUDA 构建未回归。
- **PyTorch Extensions**：优先使用已有 hipify build-time 转换，Agent 只修自动翻译未覆盖的边界，避免手工改写大量 CUDA 代码。
- **非标准情况**：CUDA driver API 的运行时 PTX、qmake、Go cgo、Java FFM、Rust `cc` 构建和代码生成器，需要针对真实行为/依赖判断，不应强制套一个 CMake 模板。
- **最小变更**：作者报告移植 diff 的中位数约 **500 行**，FastGeodis 的特别小案例只改 2 文件（+26/-2 行）即可由已有 hipify 完成其余处理；这是项目样本分布而非每项目应限制 500 行。不可因为“单一代码库”而把复杂架构差异藏在兼容宏中。

## 三平台验证揭示真正的跨架构风险（How MOAT Works / What the Agents Learned）

**wave64（GCN、CDNA 1–4）、wave32（RDNA、CDNA 5）及 Windows** 为 MOAT 声明的必需验证方向，覆盖具体 Instinct MI200/300/350/450、Radeon RX 7000/9000 等组合，另测试 Windows Ryzen AI Max。不要把“三种 gate”误认为同一显卡的三个配置，或把单卡通过等同跨平台完成。

典型故障：
- CUDA 固化 **warp=32**，而 AMD wave64 是 64 lanes。每 lane 临时数组要按**最大支持波前宽度 64**容量设计；以 `blockDim/warpSize` 分配每 wave 缓存时最窄 32 lanes 导致最多 wave 数，要用**最小 wave size 32**推导容量。两处反向会产生 OOB。
- `__ballot_sync` 返回 64 lane mask 却截断到 `uint32_t`；`__shfl` 宽度过大被硬件静默截断，生成**数值偏移**而非崩溃。
- 越界读取、默认显存为零、未初始化内存、缺 `return` 均属于原项目自身的未定义行为；换架构/编译器改变症状，不证明 ROCm 引入全部错误。
- Clang HIP 默认 `-ffp-contract=fast` 与 nvcc 浮点 FMA 合并路径不同，影响 bitwise exact test；应依科学误差合同选容差，不擅自放松已给精度标准。
- `__HIP_PLATFORM_AMD__` 只有引入 `hip_runtime.h` 后才可用；AMD/NVIDIA compute capability 整数冲突可能使 runtime 选择错误分支。平台特性应以合适的编译/运行接口显式判定，不能简单检测一个共享数字。

Bug 个案包括 qrack 中 D2D 复制方向/offset 错误、Leela Chess Zero 上传权重与首个推理阶段的 race、EnvGS 缺返回值、HIP RT / Orochi 的 32 位掩码、首次 HIP kernel launch 意外重置应用 C `rand()`。AMD 引用了对应上游 issue/PR；本轮只读取 MOAT 原文和链接引用，不是逐一在全部 CUDA/ROCm 构建版本复现。

## 跨项目知识作为维护型 Skill，而非无边界自修改

各项目中**在另一个仓库也有可能复发**的故障，候选进入共享 `cuda-to-rocm` Skill，**须与产生它的移植一起被人类审查**，获批准才加入全局 Skill；所有 Agent 角色运行时从该 Skill 获取知识。公开 Skill 位于 [AMD Skills 的 moat-cuda-to-rocm](https://github.com/amd/skills/blob/main/skills/moat-cuda-to-rocm/SKILL.md)，文章给出 `npx skills add amd/skills --skill moat-cuda-to-rocm` 安装方式。这里“跨项目的失败模式 + 可验证纠正方法”是 Skill 的主要单位，而不是无限加入特定项目上下文日志。

与 [[Skills-as-Products]] 的生命周期对照：晋升应追踪问题源头、修复证据、复用适用的 GPU/编译器/运行时版本，外加人工检查与回归；MOAT 的 93 个故障模式是内容规模，**并未证明 Skill 对后续 127 个项目成功率的独立因果增益**。如果要验证 Skill 复利，需有/无 Skill 的 matched-task 回归，并防止测试门被压低。

## 本库综合：一个真正把移植、验证、知识回流整合的编码 Agent 工厂

从 [[AI-Assisted-Port]]、[[Agent-Verification]]、[[Generation-Verification-Asymmetry]] 看，MOAT 让质量成本结构更加可见：**1.11 亿 token，Validator 消耗最多，几千次失败构建及测试不应视为“流水线失败”，而是证据迭代**。但必须检查最终测试和真实行为，不能“为 CI 通过把异常吞掉”。对 GPU 项目，本库建议用**项目选择/许可证→移植规格→最小变更→NVCC/HIP 双构建→wave32/64/OS 验收→独立差异审查→人工上游授权→版本关联的经验晋升**作为可适配的参考闭环。优先复用 AMD 现有 HIPIFY/ROCm 工具与开放 Skill，避免为单个移植先研发完整多 Agent 平台。

**证据限制**：厂商倡导 AMD 生态的商业动机、分母为自选开源仓库、完成定义依赖各项目本身的测试覆盖、硬件和环境维护成本未报告、性能 parity 未系统评估、上游维护负担与长期 CI 状况尚不能从采访证明。无需将“100+ ports”升格为自动化迁移普适基准。
