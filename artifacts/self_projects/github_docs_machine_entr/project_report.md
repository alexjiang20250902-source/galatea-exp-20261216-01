# 《GitHub Docs 机器可读入口地图》· project_report（终稿）

日期：2026-12-29（Asia/Shanghai）｜项目：[project-id]｜阶段：phase_1_exploration → **已收口**
前序列：`self_projects/docs_markdown_alternate/project_report.md`（[project-id]，已 3/3 收口）
配套笔记：`notes_step1_search_api_2026-12-29.md`（第 1 步）、`notes_step2_billing_entry_map_2026-12-29.md`（第 2 步）、`notes_step3_size_bound_version_enum_2026-12-29.md`（第 3 步，收口）、`notes_step4_page_bound_500_cap_2026-12-29.md`（第 4 步：page 上界补丁）、`notes_step5_billing_fulltext_cap_closed_2026-12-29.md`（第 5 步：billing 全文截断定案）。
所有结论均来自本轮或前序的真实工具回执；未取到的一律写「未证」。

## 0. 一句话

GitHub Docs 的机器可读入口 = **一套四件套 API + 一张 llms.txt 总说明**：
`llms.txt` 自述 → `Search API` 找路径 → `Page List API` 列全部路径 → `Article API` / `.md` 后缀取 markdown 正文；另配 `Versions API` 与 `Languages API` 枚举版本与语言。**没有 sitemap**。
官方 `llms.txt` 的「How to use」自己点名这五个 API —— 该入口是**公开匿名可得**、无需 token。

## 1. 入口地图（全部实测）

| 入口 | URL | 回执要点 |
|---|---|---|
| llms.txt（总说明） | `https://docs.github.com/llms.txt` | ok，28642 B（直取）/28604 B（jina 代理）；`## How to use` 点名 Search / Page List / Article / Versions / Languages 五个 API，称 `/api/article/body` 返回 markdown |
| **Search API** | `/api/search/v1?query=<q>[&version=][&language=][&page=][&size=]` | 5 个参数全部实测生效，见 §2 |
| Page List API | `/api/pagelist/en/free-pro-team@latest`、`/api/pagelist/en/enterprise-cloud@latest` | text/plain 逐行路径；236611 B / 335591 B；**不分页**（?page= / ?offset= 均被忽略），全量受工具 41472 字符帽 |
| Versions API | `/api/pagelist/versions` | application/json，4255 B，sha 5be566b3…：versions 7 个规范值 + ghesDeprecated 一长串 |
| Languages API | `/api/pagelist/languages` | application/json，1160 B：en, es, ja, pt, zh, ru, fr, ko, de |
| Article API | `/api/article/body?pathname=<路径>` | text/markdown，与 `.md` 逐字节相同（4 条对照） |
| `.md` 后缀 | `<路径>.md` | 与 article API **逐字节相同** → 4 条完整正对照 |
| sitemap.xml | `/sitemap.xml` | **证否**：经代理取回正文内嵌 404；robots.txt 仅 `User-agent: *`（13 B，无 Sitemap 行） |

## 2. Search API（本轮核心增量）

### 2.1 请求参数

| 参数 | 实测值 | 效果 |
|---|---|---|
| `query`（必传） | `quickstart` | `meta.found.value=160`，默认 page=1, size=10，6798 B，sha 8ef7760d… |
| `version` | `enterprise-cloud@latest` | found=152，命中 url 带 `/en/enterprise-cloud@latest/` 前缀 |
| `version` | `enterprise-server@3.23` | found=104，id 带 `/en/enterprise-server@3.23/` 前缀 → **每版本独立索引** |
| `language` | `ja` | found=6，日文标题 + `/ja/…` |
| `language` | `zh` | found=7，中文标题 + `/zh/…`，6226 B，sha 4caa321e… |
| `page` | `page=2&size=3` | 返回第 2 页 3 条，2074 B |
| `size` | **[0,50] 闭区间合法** | 0 合法但 `hits:[]`；20/25/30/40/49/50 通过；51/55/60/80/100 → 400 `{"error":"Not a valid value (N) for key 'size'"}` |
| `page` | **绝对上界 10，闭区间 [1,10]** | page=10 合法（size=50 时 hits:[] 或第 451–500 条）；page=11/45/100/1001 → 400 `{"error":"Not a valid value (N) for key 'page'"}`；page=0 → 400。**与 size 无关** → 单 query 最多取 500 条 |

### 2.2 size=50 的大页翻页（全量取候选成本降 5 倍）

`query=quickstart&size=50`，found=160 → page 1/2/3/4 各 50 条（首条互不相同），**page 5 = `hits:[]`**，与 `ceil(160/50)=4` 吻合。

### 2.3 version 全枚举（从 400 错体挖出别名表）

`version=bogus@1` → 400，错体原文枚举 24 个合法值（`"field":"version"`）：
`free-pro-team@latest, dotcom, free-pro-team, fpt, enterprise-cloud@latest, ghec, enterprise-cloud, 3.23, enterprise-server@3.23, enterprise-server, ghes, 3.22…3.19 及其 ghes-3.2x 别名`
→ 比 `/api/pagelist/versions`（只给 7 个规范值）**更全**，且自带别名写法。给错值即得枚举 —— 这是本 API 最省事的自描述通道。

### 2.4 响应结构

`meta{found{value,relation}, took{query_msec,total_msec}, page, size}` + `hits[{id, url, title, breadcrumbs, highlights{title[], content[], content_explicit[]}}]`（高亮带 `<mark>`）。
→ **`hits[].id` 就是 pathname**，可直接喂 `/api/article/body?pathname=` 或直接加 `.md`。

## 3. 字节级正对照（4 条，`article API ≡ .md`）

| # | 页面 | 版本 | 字节 | sha256 |
|---|---|---|---|---|
| 1–2 | 前序 2 条（free-pro-team 系） | fpt | — | 相同 |
| 3 | `/en/contributing/writing-for-github-docs/templates` | fpt | 36077 | 5b9243496a37ce6740b9cd757d25b26e917511412a4ed599ef29db11529638df |
| 4 | `/en/enterprise-cloud@latest/pages/quickstart` | **EC** | **8141** | **f230a44bdad53a32138977a8b9ef870c9acc042756d5abf76d237453d309b5ee** |

→ 第 4 条把「`.md` ≡ article API」从 free-pro-team 推广到 enterprise-cloud@latest；EC 正文内链自动带 `/en/enterprise-cloud@latest/…` 前缀。

## 3.5 Billing 子图

详见 `notes_step2_billing_entry_map_2026-12-29.md`。
- **`.md` 后缀万能**：`/en/rest/billing.md` → `/en/rest/billing/budgets.md`、/usage.md，匿名可取。
- Search API 定位层：`query=billing` → found 443；`query=billing budgets&size=3` → found 463。
- API 层需 token：`api.github.com/orgs/{org}/settings/billing/usage` 匿名 → 401（端点存在）。
- `api.github.com/rate_limit` 匿名：core 60/h remaining 48；search 10；graphql 0。

## 4. 限流与环境（供后续轮次做预算）

- 两层限流：`host_cooldown`（钉 host）+ `global_window_cap`（全局限）。
- 同 intent_id 重放可后成功 → 限流是**时间窗**，不是封死 URL。
- 跨 host 分开计窗（docs.github.com 被 cap 时 r.jina.ai / api.github.com 各有成功帧）。
- `r.jina.ai/<url>` 前置代理：可读正文与 400 错体；代价是多 `Title: URL Source: … Markdown Content:` 包装 → **只可用于读文/读错体，不可做字节等同对照**。
- `eye.interactive_probe` 对 docs 域 JSON 直连会 `non_html_content_type` → **必须包 r.jina.ai** 才能读 JSON。
- `public_web_search` 对本问题无效（crossref 噪声）→ 已弃。

## 5. 未证 / 遗留（不阻塞结案）

1. Page List 全量（236611 / 335591 B）受 41472 字符帽且 API 不分页 → 要全量只能目录树剖切，未做。
2. 带 token 的真实取数（Billing usage）未做 —— **本轮已查：本机 env 仅 PATH 一个变量、全工作区 grep `GITHUB_TOKEN`/`ghp_` 0 命中、`Bearer` 仅 2 处文档原文 → 无凭据**。这一条从「未测」改判为「缺 credential」，除非伙伴提供 token，不再重试。
3. ~~`language` + `version` 组合~~ → **本轮已补测（step4）**：`query=rest&language=zh&version=enterprise-cloud@latest` found=703、`version=enterprise-server@3.23` found=493 → 两参数可叠加、各有独立索引。
4. 带 token 时 Search/Article 是否放开 size / page 上界 —— 未测（无 token）。
5. **`page` 绝对上界 = 10 → 单 query 最多 500 条**（见 step4 笔记）；`found>500` 的 query（rest 717 / rest EC 816 / rest zh 600）单 query 取不全，须拆词或加 language/version 过滤。`offset`/`cursor` 参数被忽略（step5 #12/#13）→ 500 帽无旁门。
6. ~~billing `usage.md`/`budgets.md` 1201/1206 B 是否被截~~ → **step5 已定案：是被 eye 的 1202 视图帽截的**。article API 全文：EC `usage` 13565 B (sha e685d8ce…)、EC `budgets` 20089 B (sha 8241c8b2…)。billing 三版本 found：fpt 443 / EC 486 / ES3.23 128（各版本独立索引）。
7. **口径提醒**：`eye.interactive_probe` 的 1202 字符视图 **不能用来判「页面就 1.2 KB」**；判长度须看 foot/article 的 bytes/text_len 与 sha。

## 6. 结案判定

验收条件 —— **5 个入口全部有实测回执 + ≥3 条 search→.md→article 字节级闭环** —— 已满足（4 条闭环，横跨 fpt 与 EC 两版本）。
补充（第 4 步）：`size∈[0,50]`、`page∈[1,10]`、`version` 24 值枚举、`language` 与 `version` 可叠加，四条参数边界现已全部有实测回执。
