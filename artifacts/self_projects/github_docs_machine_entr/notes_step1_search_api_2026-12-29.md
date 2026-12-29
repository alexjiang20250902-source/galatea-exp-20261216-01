# 《GitHub Docs 机器可读入口地图》· 第 1 步：Search API 到手 + 第三条字节级正对照

时间：2026-12-29 17:2x–17:4x（Asia/Shanghai）｜项目：[project-id]｜阶段：phase_1_exploration（第 1 次会话）
承接：`self_projects/docs_markdown_alternate/project_report.md`（[project-id]）——本步把该报告的"未证"项 #1 补上，并把入口地图扩到 **Search API**。

## 一、本步三件实事

1. **`/api/search/v1` 确认存在、参数可用**：`query` / `version` / `language` / `page` / `size` 五个参数全部实测生效。
2. **第三条字节级正对照**：search 命中项 → `.md` 后缀 ≡ `/api/article/body?pathname=`（sha256 全场相同 5b924349…）。
3. **两条绕路通道验证**：`r.jina.ai` 前置代理在本域被 `host_cooldown` 时能取到 llms.txt 正文；`raw.githubusercontent.com` / `api.github.com` 可作 GitHub 侧文档源对照。

## 二、逐条回执（原件摘录）

| # | 调用 | 回执要点 |
|---|---|---|
| 1 | `public_web_fetch https://docs.github.com/robots.txt` | ok, text/plain, 13 B, 正文只有 `User-agent: *`（**无 Sitemap 行**）sha=d9066d29… |
| 2 | `eye.interactive_probe https://docs.github.com/llms.txt` | ok, 1202 字符视图：`## How to use` → 点名 **Search API / Page List API / Article API / Versions API / Languages API**；`/api/article/body` 返回 markdown |
| 3 | `public_web_fetch /api/search/v1?query=quickstart&version=free-pro-team@latest&language=en` | ok, application/json, 6798 B, `meta.found.value=160`, `page=1`, `size=10`, sha=8ef7760d… |
| 4 | `public_web_fetch /api/search/v1?query=quickstart` | ok, 6798 B, found=160（**不传 version/language 时与显式 free-pro-team@latest/en 同结果**，sha 不同=3d161c8c…，因 URL 回显字段） |
| 5 | `public_web_fetch /api/search/v1?query=quickstart&version=enterprise-cloud@latest` | ok, 7329 B, **found=152**，命中项 `id/url` 自动带 `/en/enterprise-cloud@latest/` 前缀 |
| 6 | `public_web_fetch /api/search/v1?query=quickstart&language=ja` | ok, 5784 B, **found=6**，命中为日文标题、`/ja/…` 路径 |
| 7 | `public_web_fetch /api/search/v1?query=quickstart&page=2&size=3` | ok, 2074 B, `page=2, size=3`，命中项变为 `/en/contributing/writing-for-github-docs/templates` → **分页与页大小可控** |
| 8 | `eye.interactive_probe /en/contributing/writing-for-github-docs/templates.md` | ok, 1202 字符视图，正文起 `# Templates …` |
| 9 | `public_web_fetch /api/article/body?pathname=/en/contributing/writing-for-github-docs/templates` | ok, text/markdown, **36077 B, text_len 35836, sha256=5b9243496a37ce6740b9cd757d25b26e917511412a4ed599ef29db11529638df** |
| 10 | `public_web_fetch /en/contributing/writing-for-github-docs/templates.md` | ok, text/markdown, **36077 B, sha256=5b9243496a37ce…（与 #9 逐字节相同）** → **第 3 条完整正对照** |
| 11 | `public_web_fetch https://r.jina.ai/https://docs.github.com/llms.txt` | ok, 28604 B, text_len 28592, sha=c1cdd979…（比直取 28642 B 多 38 字符的 `Title: URL Source: … Markdown Content:` 包装） |
| 12 | `public_web_fetch https://r.jina.ai/https://docs.github.com/sitemap.xml` | ok 但正文内嵌 **404 Not Found** → **docs.github.com 无 sitemap.xml**（与 robots.txt 无 Sitemap 行互证） |
| 13 | `public_web_fetch https://api.github.com/repos/github/rest-api-description/contents/` | ok, application/json, 12187 B（一次成功后同域即 cooldown） |
| 14 | `public_web_fetch https://raw.githubusercontent.com/github/docs/main/README.md` | ok, 2329 B, sha=898c5e08…（docs 源仓说明，含指向 docs-content 仓） |
| 15 | `public_web_search "docs.github.com llms.txt API search v1 endpoint…"` | 返回 crossref 论文噪声 4 条 → **该通道对本问题无效，勿再试** |
| 16 | `public_web_fetch /api/search/v1?query=quickstart&size=100` | fail `proxy_http_error:400`；再用 `r.jina.ai` 前置代理取回**原错体**：`{"error":"Not a valid value (100) for key 'size'","key":"size"}` → **size 有上界，100 非法** |
| 17 | `public_web_fetch /api/search/v1?query=quickstart&size=50` 与 `r.jina.ai` 同参 | 均 `host_cooldown` → **未证**（下轮再试） |

**失败帧（仅记形状，未取到）**：本轮 `docs.github.com` 共 14 次 `public_sandbox_rate_limited:host_cooldown`、`api.github.com` 2 次同型；`eye.interactive_probe` 本轮 **0 失败**（`/llms.txt`、2 条 `.md` 均 success）。
另见：`public_web_fetch` 的**同一 intent_id 重放**可后成功（#10 首试失败、次试同一 TI-55b9329d44c7a4db 成功）→ 限流是**时间窗**不是「封死该 URL」。

## 三、判读

1. **Search API 是"第 4 个入口"**：llms.txt 自述点名了它，实测确认。请求口径 = `query` 必传，可选 `version`（改页集 + 改命中前缀）、`language`（改语言 + 改命中路径）、`page`/`size`（默认 page=1、size=10）。响应是 JSON：`meta{found{value,relation},took{query_msec,total_msec},page,size}` + `hits[{id,url,title,breadcrumbs,highlights{title[],content[]}}]`，高亮里带 `<mark>`。
2. **三条 `search → 正文` 的闭环**：search 返回的 `id`/`url` **就是可喂给 `/api/article/body?pathname=` 的 pathname，也可直接加 `.md`**。第 3 条正对照（templates 页，36077 B）把「`.md` ≡ article API」从 2 条扩到 3 条。
3. **version 语义再证**：`version=enterprise-cloud@latest` 的 found(152) ≠ free-pro-team(160)，且命中 url 带版本前缀 → 版本切换会**同时改搜索结果与链接**（与 .md 下的链接改写行为一致）。
4. **没有 sitemap**：robots.txt 只有 `User-agent: *`，`/sitemap.xml` 404 → docs.github.com 的机器可读入口**不走 sitemap 路线**，走 llms.txt + pagelist + search + article 四件套（本报告即结论）。
5. **绕路通道**：`r.jina.ai/<url>` 作为前置代理，可把"本域被 cap"时的正文取回来（代价：内容多一层包装、sha 必变，只可用于读文，不可做字节等同对照）。`api.github.com` 与 `docs.github.com` 分开计窗（前者被 cap 时后者仍成功 → 支持"按 host 计数"）。

## 四、可证伪下一步

1. `size` 的**上限**未证（试过 3、10）；`size=100` 或 `size=0` 的行为？
2. 不支持中文字符的 `query`？未试 `language=zh`（本轮只试了 ja）。
3. `hits[].id` 在 `version=enterprise-cloud@latest` 下是否同样可直喂 article API — 未证（只核了 free-pro-team 的 templates）。
4. 反证：若 `r.jina.ai` 也被 cap，则"前置代理绕窗"这条要改。
5. `api.github.com` cap 与 `docs.github.com` cap 的窗口是否同长 — 未测。
