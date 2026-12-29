# Quartz v5 migration — audit and implementation plan

Status: implementation validated in PR CI; production unchanged.
Base commit: `a11fa4a56d3326a4936a0c490f5c1e08884fbb3c`.
Target: Quartz v5.6.0 pinned, native plugins and configuration, existing self-hosted fonts retained.

## Goals and invariants

- Markdown/Git remains the source of truth; no change to knowledge schema, R2 storage, registry, or agent/n8n contracts.
- Deploy via GitHub Pages at `ntlx.github.io/agentic-work-atlas`.
- Keep current published knowledge accessible; test v4-v5 slug and heading redirects.
- Exclude `raw/`, `schema/`, `state/`, `docs/`, `tools/`, `tests/`, `evals/`, agent directories, research logs and all other non-public inputs. Treat content-index, assets, and sitemap as public artifacts and inspect them.
- Retain LXGW WenKai Screen and Fira Code self-hosted fonts, avoid other custom themes and TypeScript layout overrides.
- Maintain lint/tests, reproducible plugin versions, and explicit rollback to original workflow.

## Audit inventory

- Current CI checks out Quartz v4 SHA `d25a6eabf96751ffca56f8a8139272def7a65041`, Node 22, copies TS config/layout and three SCSS files, then builds from repository root.
- Local script clones floating `v4`, does not ensure matching commit.
- v4 explorer custom callbacks implement folder-first sort, lint-report and tag hiding; v5 Explorer already defaults to folder-first natural sort and hides tags.
- v4 has Graph/Search/Backlinks/TOC, Darkmode, ReaderMode, breadcrumbs; v5 default config ships native equivalents.
- v5 uses YAML, Node >=22.22 and plugin dependency pinning; the stock plugins ship in the engine's npm lockfile.
- v5 slug normalization lowercases file paths; AliasRedirects provides case redirects. Heading IDs differ.
- v5 default analytics is Plausible; explicitly disable. v5 defaults to emitting all assets; prefer `publishAssets: referenced`.
- Static `static/fonts` and custom font-face SCSS are carried in repo. v5 action supports `quartz/static` and `quartz/styles/custom.scss`.
- Repo is public: Quartz filters are not Git access control. Sensitive full texts remain private R2.

## Design

1. Use `extends: default`, override page title, locale, base URL, publish exclusions, analytics null, referenced assets, font origin local and font family names; use native plugin defaults for structure.
2. Keep only necessary plugins; disable unused optional processing if it creates unwanted content/attack surface (encryption, Bases, Canvas), after checking actual source use.
3. Remove bespoke TS `quartz.layout.ts`; stage the existing local fonts under the native engine static/style paths during a build without duplicating font binaries in Git. Avoid custom CSS except declarations necessary for font loading.
4. Prefer official `quartz-community/action` pinned to a release, provided a pre-artifact output inspection gate can be implemented. Otherwise retain explicit checkout/build steps with pinned Quartz version and plugin lock, so security verification precedes publication.
5. Add PR CI for build, lint/tests, security and output validation without deploying; production deployment stays on `main`.
6. Avoid altering wiki content, filenames, and existing links solely to suit the renderer.
7. Use the upstream Quartz v5.6.0 commit SHA and its npm lockfile to pin all stock plugins; a separate `quartz.lock.json` is not needed without additional external plugins.

## Validation gate

- Lint and tests green, including staging allowlist regression coverage.
- All stock plugins installed from the pinned engine, Quartz full build green and GitHub Pages upload artifact accepted on PR.
- Content page set compared against v4 baseline; no missing public knowledge except documented intentional changes.
- Sitemap, RSS, search index, output paths, image/font assets, and generated HTML inspected for leaks; no raw, schema, state, credentials, or excluded paths.
- Real browser smoke of desktop/mobile/dark mode, Chinese text, fonts, Search, Graph, backlinks, headings, old links, redirects, 404 (production after merge or a live preview, not inferable from CI).
- Compare build time, artifact size and peak memory when feasible (not hard performance gates).
- Merge PR only after required checks and visible production-preview evidence; verify deployment and rollback route.

## Open design choice

Only preserve legacy appearance where it supports durable functionality. Default to modern v5 native layout and colors and do not replicate v4 callback/code automatically.
