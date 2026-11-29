---
type: entity
title: Peter Naur
aliases:
  - Peter Naur
  - Naur
  - Peter Naur 1985
definition: "丹麦计算机科学家（1928–2016），2005年图灵奖得主；1985年Programming as Theory Building强调开发者建立对现实问题及程序解决方式的理论理解"
validated_source: "https://www.nsf.gov/cise/turing-awardees"
validated_at: "2026-11-29"
created: "2026-08-19"
updated: "2026-11-29"
tags:
  - author
  - software-philosophy
related_entities:
  - "[[Joshua-Barretto]]"
  - "[[Horn]]"
  - "[[Taste]]"
  - "[[Judgment]]"
source_raw:
  - "[[20260814-i-remain-a-skeptic]]"
---

# Peter Naur（1928–2016）

丹麦计算机科学家，2005年图灵奖独立获奖者；授奖表彰其程序语言设计、ALGOL 60定义、编译器设计和编程实践方面的贡献。旧页称与Ole-Johan Dahl共同获奖有误。

## 关键数据点

1928–2016；1985年论文（15卷253–261页）；2005年图灵奖独立获奖者。

## 前提与局限性

理论构建是历史哲学及案例论证，不是现代AI对照研究；不能从中推出人类或AI能力的绝对界限。

## Programming as Theory Building（1985）

论文发表于 *Microprocessing and Microprogramming* 15:253–261，源自1984年Euromicro演讲。Naur借用Gilbert Ryle的theory概念，强调编程不仅产生文本，还在开发者中形成解决真实问题的理解。§4（p.256）提出三类能力：解释现实活动如何映射到程序；解释为何作出某项设计；面向新需求构思符合既有结构的修改。理论相对于代码、用户文档及规格具有首要地位，而不是否定代码作为交付物。

论文用编译器交接和大型实时系统维护的案例讨论文档不足以承载全部设计认识，以及持续维护团队、指导下实践与软件生命周期的关系。§5–6讨论修改成本、预置灵活性的代价、程序生命与复苏；作者关于仅凭文档无法完整恢复原理论是其理论立场，不是对所有重建方式的普遍实证。

## AI时代的再解释与工程应用

“code is an input to the software development process and not an output”出自[[Joshua-Barretto]]的2026年文章（本地Raw），不是Naur原文。Naur未研究现代LLM，不能由此证明AI永远不能参与理论构建，也不能证明生成代码必然损害理解。

本库综合：将设计理由、需求映射、反例、约束、变更契约及实际运行证据作为可移交资产；用新需求的独立修改、解释、故障定位与验收衡量理解，而非代码行、文档量或模型自述。文本、可执行测试、导师实践与实际结果互补，不能假设任何一种载体完备。与[[Lehrwerkstatt]]和[[Context-Advantage]]相关，但不是同义概念；理论构建也不等于[[Theory-of-Mind]]。

## 来源与边界

- [1985期刊原版扫描](https://ingenieria-de-software-i.github.io/assets/bibliografia/programming-as-theory-building.pdf)，pp.253、256截图及相关段落；[重排版](https://pablorauzy.fr/dev/naur1985programming.pdf) pp.1–5相关章节，首页有后加导读，不当作Naur原文。
- [NSF图灵奖名录](https://www.nsf.gov/cise/turing-awardees)、[哥本哈根大学履历](https://di.ku.dk/english/news/previous-news/peter-naur/)、[ACM口述史](https://amturing.acm.org/pdf/HoareTuringTranscript.pdf)注释确认身份、生卒和2005独立获奖；旧ACM个人页直取失败。
- 2026-11-29定向核原始论文§1–6核心段、截图与Barretto本地Raw；未核所有参考文献或重做历史案例，第一方原章待正式来源晋升。

## 关联概念

- [[Joshua-Barretto]]、[[Horn]] — 后来的AI时代解读
- [[Taste]]、[[Judgment]] — 与情境判断相关，非等同理论构建
- [[Mythical-Man-Month]] — 软件工程的另一经典视角
- [[Software-Development-Autonomy-Levels]] — 不同自治范围下如何验收理解和维护能力
