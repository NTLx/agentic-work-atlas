# 工具与仓库维护

本文件描述工程实现；知识规则见 README 和 schema/。遵循当前 Runtime 实际能力，不绑定单个产品。优先直接操作；本项目知识判断与写作由当前 ChatGPT 完成，宿主 Agent 未获用户授权不得调用。Skill 根据需要选择，实际加载并遵循其 instructions 才可声称使用；Skill output 属 Reasoning，不能越权写入。第三方 Skill 只读，skills-lock.json 用于溯源，保留 .agents/skills/ 与既有兼容软链接；更新后运行 skill-audit，不把它加入普通 compile 门禁。

## 原文及 Registry

现有 tools/compile_registry.py 是兼容 Registry 实现。新可公开 Raw 使用 Markdown，历史 PDF 仍可读。顶层 raw 文件用 ensure 登记 pending，完成同 stem Source Summary 后 mark-compiled；检查 registry status。hash 只表示实际捕获的 Markdown 正文（工具排除 frontmatter）或历史 PDF 字节，不能声称是网页 HTML 哈希。

原文统一保存于 raw/ 并随公开 Git 版本化，不设置私有语料目录。Quartz 仍排除 Raw。Registry 的 full 表示顶层原文实际存在，index 仅用于历史索引或无法合法取得/公开全文的例外；removed 保留历史退役记录。不得因编译完成或 canonical URL 可访问而主动降级为 index。恢复历史来源先检查 Git 历史、核对真实正文与历史哈希，再合法获取缺失材料；若恢复了不同版本或原登记只对应摘录，必须重新核实证据并更新实际正文哈希，不伪称历史原文完全一致。恢复时同步 Source Summary 的 raw_state、source_raw、Registry 与 index.md，并运行 lint。未恢复的索引保留，不用占位文件伪造全文。

PDF 提取使用 uv run python tools/pdf-extract.py，按 --help 获取实际参数；保留页定位、表格、公式及提取缺口。新来源不将 PDF 二进制作为默认 Raw；现有 PDF 保留到经验证转换迁移完成。

## 验收命令

- uv run python tools/wiki-lint.py：只读 Blocking 检查。
- uv run python tools/wiki-lint.py --fix-index：仅计数变化时同步。
- uv run python tools/wiki-lint.py --fix-index --write-report：显式本地 audit；报告不提交。
- uv run python tools/entity-audit.py：语义/图谱复核候选。
- uv run python tools/compile_registry.py status：检查 Registry、来源漂移及摘要覆盖。
- uv run python tools/skill-audit.py：独立 Skill 供应链审计。
- tools/recompile-guard.py：后台任务专用写入范围与日志限制，默认不开放稳定页。
- CI 使用 git commit 日期作为 wiki-lint --as-of 参数。实际脚本和 .github/workflows/deploy.yml 是命令行为事实源。

结构阻断包括 YAML、日期、隐藏字符、非公式美元符号、失效链接、relations 白名单、source_raw、Entity 必填字段/章节、Comparison updated、index 统计、Registry 一致性。概念正确性、真实研究深度及发布权限需单独审查，不能以 lint 通过替代。tag、low-evidence、stale-core 是诊断。只修本轮引入的问题；既有阻塞另行说明。

## Git

操作完成后检查工作树和 diff，显式暂存本轮路径，禁止 git add -A；不提交无公开权限的材料、临时产物、无关改动或空 commit。使用 compile/clip/explore/output/fix/refactor/docs 等既有 type 与明确 scope，标题表达变更，复杂变更正文说明来源/影响；单行 Repo Ops 接口允许有信息量的单行标题，必要详情放本轮合法记录。推送已授权、适合公开的内容，回读实际 commit 和结果。push 失败报告，不伪造成功。

## Obsidian / Quartz

Obsidian 知识语法见 schema/knowledge.md。当前 quartz.config.ts 使用 ObsidianFlavoredMarkdown、shortest 链接解析、搜索索引与 RemoveDrafts；quartz.layout.ts 保留 Explorer、Search、Graph、Backlinks、TOC、主题切换。不要为了维护改动改变 UI 配置。raw/、schema/、docs/、state/、工具、Research 日志等不属于网站发布面。对新增目录检查 ignorePatterns；在可运行 Quartz 的环境使用 npm run build 和实际页面复核链接/Backlinks/Graph，构建成功不能证明排除目录未被发布，另检查输出范围。

## 联网与排障

优先当前原生工具、权威原文；必要时使用已授权的网页提取、浏览器或 Vercel 临时沙箱。不得绕过访问控制、下载未经授权内容或把预览冒充全文。核对实际文本完整性、来源时间、URL 及正文定位。历史排障方法见 Git，不保留过时工具速率或绕过访问策略作为规则。文件编辑以实际内容与 revision 为准；遇冲突重新读取，不猜测编码。遵循现有 uv 项目环境。

## 项目级 Skill 维护

AIHOT 等 external-managed Skill 保持上游原样，优先官方安装/升级说明；项目级安装不修改用户全局环境。AIHOT 使用官方安装器的项目目录参数 `--dir "$PWD/.agents/skills/aihot"`，保留本地 actor 身份，不把 actor 文件提交。Claude compatibility 入口指向 canonical Skill 目录；更新 `skills-lock.json` 的来源、版本及按现有 skill-audit 算法计算的 hash 后运行 `uv run python tools/skill-audit.py`。不要用其他包管理器改写外部管理的 Skill。
