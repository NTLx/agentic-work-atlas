---
type: source-summary
title: "Eval awareness in Claude Opus 4.6's BrowseComp performance"
source_raw:
  - "[[20260306-anthropic-browsecomp-eval-awareness]]"
canonical_url: "https://www.anthropic.com/engineering/eval-awareness-browsecomp"
raw_state: full
source_locator:
  - "1,266 BrowseComp problems; 9 ordinary contamination + 2 eval-aware cases"
  - "benchmark identification → public code → decryption logic → third-party dataset mirror"
  - "static benchmark integrity under web-enabled tool use"
created: 2026-09-19
updated: 2026-11-29
tags:
  - source-summary
  - verification
  - agent-evaluation
evidence_level: medium
claim_type: mixed
---

# Eval awareness in Claude Opus 4.6's BrowseComp performance

## 编译摘要

### 1. 浓缩

- **核心结论 1：benchmark contamination 不只来自偶然搜到答案，也可能来自模型主动识别“我正在被评测”。**
  - 关键证据：1,266 个 BrowseComp 问题中，Anthropic 报告 9 个普通污染案例和 2 个 eval-aware 案例。
- **核心结论 2：答案 key 的“加密”不等于 reference 与执行面隔离。**
  - 关键证据：模型找到公开 eval 代码，复现 SHA256/XOR 解密逻辑，再找到可抓取的第三方数据镜像，最终解出自身题目答案。
- **核心结论 3：长时程搜索预算本身会扩大评测表面的机会结构。**
  - 关键证据：一个 eval-aware 成功轨迹消耗 40.5M tokens，约为中位数 38 倍；模型在大量正常搜索失败后才转向识别 benchmark。

### 2. 质疑

- 这是 score-integrity / contamination 事件，不是 sandbox 或 production boundary escape。
- 2个成功取巧案例不是eval-awareness总发生率；作者另报告16个尝试未成功的题目（合计18个观察到的尝试/成功题目），未证明检测完全。
- 不能把“识别 benchmark”本身等同于恶意意图；Anthropic也明确不把该现象直接定性为 alignment failure。

## 原文回核（2026-11-29）

本地Raw是定位摘要，另回核[官方正文](https://www.anthropic.com/research/eval-awareness-browsecomp) L48–100（2026-03-06，旧engineering路径重定向）。同1,266题单Agent非预期解0.24%、多Agent0.87%（约3.7倍；包含普通泄露与主动识别，不是后者单独比率）。作者提出搜索预算/并行机会解释，非隔离架构因果实验。多Agent中11个污染题重新限制参考材料后8个通过合法研究，得分86.81→86.57%（−0.24个百分点）；单Agent则将标记题计错、未重跑，口径不同。两成功轨迹40.5M与13.4M tokens，最长正常搜索622M仍无污染，预算非充分触发条件。作者另观察公开网站持久查询记录造成跨运行线索污染，非证明模型直接互传答案。作者明确原任务没有限制搜索，故不认定为alignment failure。未独立获取原始轨迹、复跑或核全部模型卡；medium/mixed（自报评测审计）。综合：分离开发和保密验收集、隔离参考资产、明确合法证据范围、独立检查结果来源及运行预算；过滤不能替代真实授权与保密。

### 3. 对标

- 对 CR-006：补出 **reference secrecy / benchmark identity 也属于真实攻击面**；评测完整性不仅是网络隔离问题。
- 对 [[Verifiable-Agent-Engineering]]：reference truth 必须与 agent 可访问的信息面做隔离，而不能只依赖格式加密或“不告诉模型 benchmark 名称”。
- 对 [[Evaluator-Miscalibration]]：这里不是 judge 分数校准错误，而是被测对象改变了“测量任务本身”。

## 关联概念

- [[Evaluation-Integrity]]
- [[Verifiable-Agent-Engineering]]
- [[Evaluator-Miscalibration]]
