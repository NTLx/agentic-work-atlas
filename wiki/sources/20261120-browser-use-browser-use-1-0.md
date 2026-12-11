---
type: source-summary
title: "browser-use 1.0: Why We Replaced 24 Agent Tools With One"
created: 2026-12-11
updated: 2026-12-11
canonical_url: "https://browser-use.com/posts/browser-use-1-0"
raw_state: full
raw_storage: r2
tags:
  - source-summary
  - AI-Agent
  - Software-Engineering
  - tool-use
  - verification
evidence_level: medium
claim_type: mixed
source_locator:
  - "TL;DR：browser-use 1.0 将 24 个浏览器动作收敛为一个持久 Python REPL 与 raw CDP"
  - "What changed in browser-use 1.0：REPL、工具注册与默认配置"
  - "How browser-use grew to 29 tools：动作菜单膨胀与 harnessless 实验"
  - "Half our helpers were dead within 50 minutes：七项任务中的 helper 使用观察"
  - "What the agent does with raw CDP：199 traces、12,976 次代码调用及 CDP 命令长尾"
  - "When a dedicated tool still wins：hCaptcha 专用工具对照"
  - "How to try browser-use 1.0：安装与按真实使用裁剪 helper"
---

# browser-use 1.0：从浏览器动作菜单转向代码执行接口

来源：[browser-use 1.0: Why We Replaced 24 Agent Tools With One](https://browser-use.com/posts/browser-use-1-0)，作者 Magnus Müller，2026-11-20。产品版本于 2026-11-10 发布。

## 核心判断

browser-use 1.0 的架构变化不是简单地“减少 23 个工具”，而是把浏览器控制接口从**预定义动作菜单**改为**一个持久 Python REPL + 原生 Chrome DevTools Protocol（CDP）**。Agent 通过代码组合浏览器原语，按任务临时构造动作；只有模型无法从已有原语完成、或需要额外能力/权限的功能，才值得保留为专用工具。

这是一种工具面收敛、执行表达力上移的设计：减少每轮暴露的工具 schema 与动作菜单约束，同时把更多操作策略交给模型在代码中表达。它不等于“工具越少越好”，也不意味着 raw CDP 应在缺少隔离和权限边界的环境中开放。

## 1. 工具面为何膨胀，又为何回退

- browser-use 早期采用“Agent 卡住就新增动作”的方式，工具数从初始约 10 个增长到 2025 年 6 月的 29 个；2026 年 10 月的库仍有 24 个浏览器动作。
- 每个动作有双重成本：工具 schema 会进入提示上下文；页面需要菜单没有的操作时，Agent 又被菜单本身限制。
- 2026-04-16 的 harnessless 侧项目用约 404 行 Python、单一 CDP WebSocket 和 Python 代码访问 Chrome。首版仍附带 32 个 helper；作者在 7 项真实任务中观察到模型没有调用这些 helper。
- 约 50 分钟后的提交删除 16 个 helper、增加 4 个，32 个变成 20 个。团队之后采用的规则是：模型读过一次仍不能自行重写的 helper 才保留。
- 1.0 版本删除 136,905 行、增加 29,601 行，涉及 554 个文件；Python 文件从 178 个降至 43 个。核心仍有 2,176 行，helper 文件仍有 26 个 helper，因此不是完全取消抽象。

## 2. 评测结果及其归因边界

| 观察 | 来源披露 | 正确解读 |
|---|---:|---|
| BU Bench v2.1 | 200 项任务运行，冻结集 180 项计分 | 一次版本级评测 |
| 模型成绩 | 同三种模型比 0.x 高 14–33 分 | 不足以单独归因工具接口 |
| 成本 | 低 2.7–5.2 倍 | 作者报告；版本默认值也发生变化 |
| 重复次数 | 每个模型仅一次运行 | 没有运行间方差或置信区间 |

作者明确承认 1.0 同时改变了默认配置，且每个模型只有一次运行，所以分数提升不能全部归功于“24 工具变 1 工具”。评测图表与任务口径见其 [1.0.0 release notes](https://github.com/browser-use/browser-use/releases/tag/1.0.0)。

## 3. 原生 CDP 带来的非预设能力

作者分析了 2026-11-13 的 199 条 BU Bench v2.1 trace：12,976 次代码调用触达约 47 种 CDP 命令。最常见命令包括 Accessibility.getFullAXTree、DOM.getBoxModel 和 Input.dispatchMouseEvent；同时出现 Network.enable、Page.stopLoading、Network.getResponseBody 等长尾能力。

一个案例中，页面加载卡住，Agent 使用 Page.stopLoading、屏蔽卡住的脚本并重新加载；随后从站点 JavaScript 找到 JSONP endpoint，按日期批量请求 730 天数据。该单次 trace 最终返回 4,720 行，耗时约 3.5 分钟，judge 分数 0.92。它说明原语组合能覆盖事先没有专门封装的路径，不证明所有站点都可用相同方式访问。

其他 trace 中，Agent 还自行禁用 JavaScript、屏蔽 tracker host、记录重定向，或临时调整动画播放速度以加速对话框操作，再主动恢复原设置。这些是作者展示的单次轨迹，不是一般化成功率。

## 4. 专用工具仍然有价值

作者在一个 staging 环境的 hCaptcha 小样本中对照：仅用提示解释 captcha 的 Ultrafast Agent 为 0/3，专用 solve_captcha 工具为 6/6。样本仅覆盖一个供应商，不能据此建立普遍结论；但它说明某些能力并不是“模型有代码执行权限”就能自然获得。

原文给出的设计规则是：模型已有原语时，优先写清楚操作意图，让模型自行组合；模型缺少必要原语或特权能力时，再构建专用工具。

## 5. 综合判断与工程边界

1. **从菜单转向原语**：当模型能可靠编写短代码，通用执行原语可能比持续增加动作 schema 更有扩展性；工具数量不是能力的充分指标。
2. **helper 的准入应基于真实使用**：统计模型实际调用、重写和失败的 helper，删除低价值封装；但不能仅凭 7 项任务、50 分钟的实验就推广为所有 Agent 的默认方案。
3. **权限与安全边界随表达力上移**：raw CDP 能做的不只是点击和读取，还包括网络拦截、脚本控制和调用页面私有 API。由此推导出的工程要求是隔离浏览器会话、限定站点与凭据范围、记录高权限操作，并将不可逆副作用保留在明确授权边界内。
4. **评测必须隔离变量**：对比动作菜单与代码执行时，固定模型、浏览器、默认配置、任务集和预算，进行多次运行；否则版本整体变化会混淆工具接口的因果贡献。
5. **不是反工具主义**：验证码案例表明，专用工具仍可在 Agent 缺少原语或需要特殊权限时提供明显价值。

## 关联知识

- [[Agent-Harness]]：持久 REPL、工具集与执行运行时的关系。
- [[Agent-Ergonomics]]：工具发现、schema 负担、输出与 Agent 实际操作效率。
- [[Code-Execution]]：从调用工具转向在受控环境中编写并执行代码。
- [[Tool-Use-Architecture]]：通用原语与专用工具的职责边界。
- [[Agent-Verification]]：浏览器动作、任务结果与权限边界的独立验证。
