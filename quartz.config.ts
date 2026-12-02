import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

/**
 * Quartz 4 Configuration for Agentic Work Atlas
 *
 * 方案 C：直接使用仓库根目录作为 content
 * - 通过 ignorePatterns 排除所有无关文件
 * - wiki/ 映射为网站知识内容；raw/ 与操作日志明确排除
 */

const config: QuartzConfig = {
  configuration: {
    pageTitle: "Agentic Work Atlas",
    pageTitleSuffix: "",
    enableSPA: true,
    enablePopovers: true,
    analytics: null,
    locale: "zh-CN",
    baseUrl: "ntlx.github.io/agentic-work-atlas",
    ignorePatterns: [
      // Obsidian 配置和回收站
      ".obsidian",
      ".trash",

      // 系统文件
      ".DS_Store",
      "._*",
      ".gitignore",
      ".env*",
      ".raw-private",

      // 开发配置文件
      "package.json",
      "package-lock.json",
      "skills-lock.json",
      "tsconfig.json",
      "quartz.config.ts",
      "quartz.layout.ts",
      "node_modules",

      // Git/GitHub 相关
      ".git",
      ".github",

      // AI 工具配置目录（skills 等不应发布）
      ".agents",
      ".claude",
      ".codebuddy",
      ".iflow",
      ".neovate",
      ".qoder",
      ".qwen",
      ".trae",
      ".ruff_cache",
      ".playwright-mcp",
      "evals",
      "skills",
      "tools",
      "quartz-overrides",

      // Schema 子文档（按需加载的规范，不由 Quartz 发布）
      "schema",

      // Schema 和日志文件（index.md 是首页，不应排除）
      "README.md",
      "CLAUDE.md",
      "AGENTS.md", // 兼容其他 AI Coding 工具的软链接
      "GEMINI.md",
      "**/lint-report.md",

      // 非发布内容
      "docs",
      // 原始证据与操作日志只供 Agent 按需读取，不进入公开知识面
      "raw",
      "wiki/research/research-logs",

      // 工程/运行状态（git 追踪但不进入知识展示面）
      "state",
      "tests",
      "pyproject.toml",
      "uv.lock",
      ".venv",
      "TIMESTAMP",
    ],
    defaultDateType: "modified",
    theme: {
      fontOrigin: "local",
      cdnCaching: true,
      typography: {
        header: "LXGW WenKai Screen",
        body: "LXGW WenKai Screen",
        code: "Fira Code",
      },
      colors: {
        lightMode: {
          light: "#faf8f8",
          lightgray: "#e5e5e5",
          gray: "#b8b8b8",
          darkgray: "#4e4e4e",
          dark: "#2b2b2b",
          secondary: "#284b63",
          tertiary: "#84a59d",
          highlight: "rgba(143, 159, 169, 0.15)",
          textHighlight: "#fff23688",
        },
        darkMode: {
          light: "#161618",
          lightgray: "#393639",
          gray: "#646464",
          darkgray: "#d4d4d4",
          dark: "#ebebec",
          secondary: "#7b97aa",
          tertiary: "#84a59d",
          highlight: "rgba(143, 159, 169, 0.15)",
          textHighlight: "#b3aa0288",
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({
        priority: ["frontmatter", "git", "filesystem"],
      }),
      Plugin.SyntaxHighlighting({
        theme: {
          light: "github-light",
          dark: "github-dark",
        },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({
        enableInHtmlEmbed: false,
        comments: true,
      }),
      Plugin.GitHubFlavoredMarkdown({
        enableSmartyPants: false,
        linkHeadings: true,
      }),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({
        markdownLinkResolution: "shortest",
        linkProcessing: true,
      }),
      Plugin.Description(),
      Plugin.Latex({ renderEngine: "katex" }),
    ],
    filters: [
      Plugin.RemoveDrafts(),
    ],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({
        enableSiteMap: true,
        enableRSS: true,
      }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.Favicon(),
      Plugin.NotFoundPage(),
    ],
  },
}

export default config
