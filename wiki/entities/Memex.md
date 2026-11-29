---
type: entity
title: Memex
aliases:
  - Memex
definition: "Bush于1945年提出的个人机械化资料库愿景，结合传统与关联索引、注释和可分享的研究路径；LLM Wiki的思想类比"
created: 2026-04-13
updated: 2026-11-29
tags:
  - knowledge-management
evidence_level: medium
claim_type: mixed
validated_source: "https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/"
validated_at: "2026-11-29"
related_entities:
  - '[[Andrej-Karpathy]]'
  - '[[Knowledge-Work]]'
  - '[[RAG-vs-LLM-Wiki]]'
source_raw:
  - '[[20260413-llm-wiki]]'
---

# Memex

> [!definition] 定义
> Vannevar Bush在1945年《As We May Think》中设想的个人机械化资料库，以传统索引、关联索引、注释和可复用的关联路径扩展人的记忆与研究能力。它是历史设计愿景，不是已部署的数字知识管理产品。

## 原始机制

Bush在§6–8设想微缩胶片存储、桌面阅读与记录设备。除常规索引外，用户可以将资料项连接成命名路径，顺序阅读并分支；同一资料可以参与多条路径，可加入自己的笔记和分析。路径可以复制给其他人，进一步纳入其资料库。§8甚至设想预制路径网络及专门整理有用路径的人。因而个人使用不等于不可分享，关联索引也不排斥传统索引。

## 关键数据点

- 1945年7月《The Atlantic》原文[§6](https://www.w3.org/History/1945/vbush/vbush6.shtml)、[§7](https://www.w3.org/History/1945/vbush/vbush7.shtml)、[§8](https://www.w3.org/History/1945/vbush/vbush8.shtml)，[出版方档案](https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/)。
- Bush当时任Carnegie Institution负责人及OSRD主任，此前1932–1938任MIT副校长；[MIT履历](https://lemelson.mit.edu/resources/vannevar-bush)及[AIP档案目录](https://history.aip.org/catalog/icos/258.html)。纠正旧页把MIT副校长当1945现职的错误。
- “连接比文档本身更有价值”“谁维护是Bush未解问题”是Karpathy 2026 Gist的再解释或本库转述，非Bush逐字引语。旧页两段未能对应原文的Bush直接引语撤回。

## 与 LLM Wiki 的关系（本库综合）

[[20260413-llm-wiki]]原文明确以Memex为思想类比，提出由LLM辅助维护持久编译层。Wikilink能承载关联边，但一组无序链接不自动等于有问题导向、注释和分支的研究路径；来源、选择理由、冲突、适用条件与复用结果才使路径可检查。传统检索、索引与路径可并存。[[Knowledge-Compilation]]与可执行先例（[[20260410-hoard-things-you-know]]）互补：文本关系组织已知事实，示例支持在限定条件下检验能否实现。

## 前提与局限性

2026-11-29回核Bush原文§6–8全文、出版方日期及履历，完整回读本地Karpathy Raw和已校准Source。历史愿景与现代实现类比不是性能对照；不认定Obsidian是唯一或最接近的实现，不将Web描述为仅公共、被动、无策展，也不虚构线性发明传承。LLM减少部分维护劳动的同时可能积累错误，关系正确性、复用与审查成本仍需评估。medium/mixed（历史定义有原文，现代效果为综合）；新增Bush原章待正式来源晋升。

## 关联概念

- [[Andrej-Karpathy]] — 现代再解释
- [[Knowledge-Work]]、[[Knowledge-Compilation]] — 知识组织与维护
- [[RAG-vs-LLM-Wiki]] — 查询与持久整合可互补
