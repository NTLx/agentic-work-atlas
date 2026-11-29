---
type: entity
title: Claude Text Watermark
aliases:
  - Claude Text Watermark
  - Claude Watermark
  - Text Watermark
definition: "Anthropic 宣布用于 Claude 输出的 SynthID-Text 变体，通过密钥相关选词随机性嵌入可统计检测的信号；2026-08 宣布因 EU AI Act 在上线时采用全球部署策略。"
created: 2026-08-16
updated: 2026-11-29
tags:
  - content-provenance
  - ai-policy
  - watermark
  - ai-safety
evidence_level: high
claim_type: mixed
related_entities:
  - "[[Text-Watermarking]]"
  - "[[SynthID-Text]]"
  - "[[C2PA-Content-Credentials]]"
  - "[[Anthropic]]"
  - "[[AI-Policy-Framework]]"
source_raw:
  - "[[20260816-anthropic-claude-text-watermark]]"
---

# Claude Text Watermark

> [!definition] 定义
> **Claude Text Watermark** 是 Anthropic 为 Claude 模型输出嵌入的 SynthID-Text 变体文本水印——通过在 token 选择阶段把随机性源从通用 PRNG 替换为"key + 前文"实现，使对应检测器可事后判断文本是否包含相关统计信号。2026-08 官方文章宣布未来模型采用该机制，并在上线时全球部署；不是当时全部模型已经覆盖的证据。

## 关键数据点

### 机制原理（Anthropic 描述）

- **基础观察**：LLM 在生成每个 token 时本就有随机性（如 "cold and..." 之后选 overcast 还是 grey 都不影响语义）
- **水印修改**：仅替换这个随机性的来源——从通用 PRNG 换成"key + 前文"
- **可检测性**：匹配检测器可估计序列与水印统计模式的相容程度；检测者未必直接持有 key（可通过服务检测），无对应信息的风格分类并非水印验证。
- **pi digits 类比**：用 pi 的小数位序列代替骰子随机数——结果对玩家随机，但看到完整序列后可推断是否用了 pi

### 边界条件（水印稀疏场景）

| 场景 | 水印密度 | 原因 |
|------|---------|------|
| 一般自然语言 | 依上下文而异 | 低风险且有多种合理选词时可嵌入更多统计信号 |
| Factual passages（如 "Isaac Newton's ... Principia"）| 极低 | 唯一正确答案，无随机性 |
| Code（"2 + 2 ="）| 极低 | 唯一正确 token；仅在注释等可有选择处有水印 |
| Proofreading / 轻编辑 | 极低 | Claude 仅改少量词，watermark 几乎无落脚点 |
| Claude 生成译文 | 可嵌入 | 由模型选词，但密度和检出率仍受篇幅、熵与语言影响 |

### 政策驱动

- **EU AI Act + EU Code of Practice on Transparency of AI-Generated Content（2026-07 签署）**
- 签署方：~190 个（包含 Anthropic + 多个主要 AI provider）
- **宣布上线时全球 rollout**（Anthropic 称尚无持久的地域隔离方法）；不等于核验当前各模型部署状态
- 旧模型（2026-08-02 之前发布）有过渡期

### 不可追溯用户

watermark key 不含用户/组织信息；只支持有限的 Claude 参与概率判断，不能证明哪个用户生成——这与 [[Distinct-Principal-Identity]] 区分：watermark 追溯 provider，identity 追溯 user/agent

### 三类信号对比

| 信号 | 适用对象 | 机制 | 检测 |
|------|---------|------|------|
| Claude Text Watermark | 文本 | SynthID-Text 变体，统计模式 | 需 key，事后验证 |
| C2PA Content Credentials | 支持的数字资产（该产品当时列举 PNG/JPG/SVG）| 与资产绑定的签名 provenance 声明 | 兼容验证器；核对绑定、签名及信任策略 |
| Pangram 类 AI 检测 | 文本 | Heuristic 语言模式（"this isn't [X], it's [Y]"，"quietly" 等）| 无 key，启发式概率 |

## 关键命题

### 命题 1：水印是 AI 责任的基础设施

当 AI 改变工作系统时，谁来标记 AI 输出？这是组织与部署主线"AI 责任"侧的具体落地——区别于 [[Distinct-Principal-Identity]]（追溯 agent 身份），水印追溯 provider 的存在参与

### 命题 2：质量保留是设计目标与有限实测结果

作者声明在 SynthID-Text Gemini 流量对照中 thumbs up/down 无统计显著差异——此为特定配置的群体评价结果，不证明所有任务或每条输出无变化。这与 [[Agent-Environment-Misalignment]] 思路同构：让模型输出与人类消费解耦，把"AI 标记"作为额外层

### 命题 3：水印的弱点 = 不在"内容归属"决策点

watermark 只能提供 Claude 可能参与的统计证据；不能区分"Claude 写了"与"Claude 重度编辑了"；factual / code / proofreading 处水印稀疏；轻编辑可能移除部分水印。这削弱了"用 watermark 验证学生论文 / 新闻原创性"等强主张——watermark 是**概率信号**而非**认证机制**

### 命题 4：统计水印与签名是不同证据机制

物理钞票水印 / 数字文档签名 / 音频指纹 / 图像感知哈希都是"事后可验证"信号；LLM 文本水印是同一家族的 LLM 实例。类比仅在提供可检查信号方面成立；传统水印也可以不可见，密码学签名与统计检测的证明能力不同。

## 前提与局限性

- **factual / code / proofreading 处水印稀疏**——高价值 AI 内容（事实性写作、代码）反而最难检测
- **编辑会削弱信号**——作者认为完全替换原词会消除原水印，不是实测100%保证；重新生成还可能引入新水印。
- **无法区分 "Claude 写了" 与 "Claude 重度编辑了"**——watermark 是参与概率信号，不是证明或 ownership
- **检测 API**——2026-08 原文称计划提供，当前上线状态未在本轮核验
- **Anthropic "无影响输出质量"声明缺乏独立第三方评估**——Claude 内部测试未披露充分细节；DeepMind 论文评估自己的实现而非 Claude
- **地域范围**——官方选择全球上线策略，未证明全部非 EU 用户、旧模型已覆盖。
- **合规边界**——Article 50(2) 的 provider 机器可读标记与 (4) 特定公开内容的 deployer 披露不同，均有适用条件及例外；水印不决定权利、法律责任或合规性。见来源摘要的法规勘误。

## 关联概念

- [[SynthID-Text]] — Claude 水印的算法祖先（DeepMind 2024 Nature）
- [[C2PA-Content-Credentials]] — 文件型内容凭证（与文本水印机制独立但协同）
- [[Anthropic]] — Claude 水印的实施方
- EU AI Act — 合规驱动
- Content Provenance — 内容归属通用问题
- [[AI-Policy-Framework]] — 政策框架
- [[Distinct-Principal-Identity]] — 追溯 provider（watermark）vs 追溯 user/agent（identity）
- [[Reverse-Information-Paradox]] — "AI 与人协作的产物归谁"的延伸问题
