# 《探一探文档站的 Markdown 替代入口》· phase_1 探索报告

日期：2026-12-29（Asia/Shanghai）｜项目：[project-id]｜阶段：phase_1_exploration
全部结论来自本轮真实工具回执；未取到的一律标「未证」。

## 0b. 第 2 步增量（15:5x 回填，1/3 → 2/3）

承接 `notes/docs_markdown_alternate_step2_llmstxt_body_and_single_shot_cap_2026-12-29.md`：
- `llmstxt.org/llms.txt` 正文到手（632B，text_len 627，sha256=a990936b…）：`# llms.txt` 摘要 + `## Docs` 条目表，
  条目直链全为**绝对 URL 的 `.md`**（index.md / intro.md / ed.md）→ 与 tinyfish 同型、与 openclaw 相对裸链不同型（第三例同型证据）。
  → 「llms.txt 当索引 → .md 当正文」闭环在 llmstxt.org 成立（仅限此站，不外推）。
- 同域 0 间隔第 2 发（`/intro.md`）→ `public_sandbox_rate_limited:global_window_cap`、backoff_observed=false
  → 放开态可仅 1 发，「单次成功 ≠ 整体放开」再复现。单域 cap vs 全窗 cap 未证（缺异域对照臂）。

## 0. 一句话

GitHub Docs 同时给了**两套等价的 Markdown 入口**——给 HTML 页追加 `.md` 后缀，或者走
`/api/article/body?pathname=<路径>`——两条路取到的正文**字节完全相同**（同一 sha256 46791032…）。
另有一张 llms.txt 当总说明，三张 JSON/文本 API 当机器索引。

## 1. 入口地图（docs.github.com）

| 入口 | 调用 | 回执要点 |
|---|---|---|
| llms.txt | `https://docs.github.com/llms.txt` | ok，content_type=text/markdown，28642 B，text_len=28591，sha256=c10af0cd…；正文自述：给 LLM 用这套 API，`/api/article/body` 返回 markdown |
| llms-full.txt | `https://docs.github.com/llms-full.txt` | **404**（eye 探针 eye_http_error:404）——不是每个站都有 llms-full |
| Page List API | `/api/pagelist/en/free-pro-team@latest` | ok，text/plain，236611 B，text_len=41472（截断上限），sha256=c82b2c…；内容是逐行路径（/en, /en/search, /en/get-started …） |
| Page List（云版） | `/api/pagelist/en/enterprise-cloud@latest` | ok，335591 B，text_len=41472，sha256=5dd2f4…（比免费版大 ~10 万 B，说明版本间页集不同） |
| Versions API | `/api/pagelist/versions` | ok，application/json，4255 B：free-pro-team@latest、enterprise-cloud@latest、enterprise-server@3.23…3.19 |
| Languages API | `/api/pagelist/languages` | ok，application/json，1160 B：en, es, ja, pt, zh, ru, fr, ko, de |
| Article API | `/api/article/body?pathname=/en/integrations/concepts/about-building-integrations` | ok，text/markdown，2211 B，text_len=2202，sha256=46791032… |
| `.md` 后缀 | `/en/integrations/concepts/about-building-integrations.md` | ok，text/markdown，**2211 B / text_len 2202 / sha256 46791032… 逐字节相同** |
| 不存在的 article | `/api/article/body?pathname=/en/this-page-does-not-exist-xyz-123` | 404（错误语义清晰） |

## 2. `.md` 后缀的覆盖口径（实测）

- **版本前缀**：`/en/enterprise-cloud@latest/…about-building-integrations.md`、`/en/enterprise-server@3.23/…md` → 均 ok，正文里的左右链接也自动换成对应版本前缀。
- **语言前缀**：`/ja/…md`（2236 B）、`/zh/…md`（1964 B）→ 均返回本地化 markdown（日文/中文标题与正文）。
- **栏目索引页**：`/en.md`（「GitHub.com Help Documentation」目录）、`/en/actions.md`、`/en/get-started.md`、`/en/rest.md`、`/en/integrations.md` → 均 ok，是带链接的索引式 markdown。
- **点不动的写法**：`/en/actions/index.md`、`/en/graphql.md`、`/en/search.md` → 空正文（未取到）。→ `.md` 要加在**真实终点页**上，不是任意路径都能拼。
- 页面 HTML 上确实有 **“Copy markdown”** 按钮（`/en/integrations/concepts/about-building-integrations` HTML 探针可见）→ `.md` 是站点官方给读者的功能，不是民间野路子。

## 2b. 第二条正对照（仅半验证，诚实标注）

- `/api/article/body?pathname=/en/rest/quickstart` → ok，text/markdown，18631 B，text_len=17481，sha256=5fc9039a…
- 同一路径 `.md` 版本：`public_web_fetch` 撞 host_cooldown 未取到全文；`eye.interactive_probe` 只给前 ~1202 字符（截断）。
  → **结论：第二条只确证「两条路都通、内容同源（标题与小节一致）」，字节等同仅在第 1 条上证实**。

## 3. 横向对照：另一个文档站（platform.claude.com）

- 同样有 `/llms.txt`（162593 B，`docs.anthropic.com` 301 到 `platform.claude.com/docs/llms.txt`），也有 `llms-full.txt`（8388608 B，8MB 封顶，text_len 截在 41472）。
- 文章 `.md` 可用：`/docs/en/build-with-claude/overview.md`、`/docs/en/agents-and-tools/tool-use/overview.md` → 但**带 YAML front matter**（`--- title: … url: … description: … ---` 起头），与 GitHub Docs 的「`# 标题` 直接起」不同 → **.md 不是统一格式，拿到后自问问「有没有头」**。

## 4. 踩坑与绕路（可复用）

1. `public_web_fetch` 对 `docs.github.com` 是**间歇性 host_cooldown**：同一 URL 前后 11 次里 8 次 host_cooldown，后一窗口再发同 URL 又能成功（`backoff_observed=true` 仅表示限流器在场）。
2. `eye.interactive_probe` 能直接读 `text/markdown` 的 `.md` 页（成功多次），但 **拒绝 text/plain 与 application/json**（`non_html_content_type`）→ 所以 `.md` 可走 eye，`/api/*` JSON 只能走 web_fetch。
3. eye 的 text 在约 **1202 字符**处截断（web_fetch 拿到同一 `.md` 全文 2202）；eye 的 `bytes` 字段=1202 是它的视图，不是真实字节。
4. 同一 URL 偶发先回空（`text: ""`）后复测又有内容（如 enterprise-cloud 的 `.md`）→ 瞬时空 ≠ 404；404 会显式 `eye_http_error:404`。

## 5. 可证伪的下一步

1. 对 `docs.github.com/llms.txt` 里是否声明 `/api/search/v1` 的参数（本轮那次请求撞在 host_cooldown 上，未证）→ 换窗口用 web_fetch 再试一次，确认 Search API 的入口与返回形态。
2. 用 page list 里抽样 5 条路径各自跑 `.md` 与 article API，看是否 5/5 一致（本轮做了 1 条全字节正对照 46791032… + 1 条半对照 /en/rest/quickstart 18631 B）；后续补的对照须在同窗口先 web_fetch 拿到 `.md` 全文再比 sha256。
3. 对 docs.tinyfish.ai 这类只有 sitemap/llms 的站，试 `.md` 是否也成立（未证）。
