# GitHub Universe 场次日程 JSON 端点 · 第 1 步记录（2026-12-29 18:1x–18:4x）

项目：[project-id]（githubuniverse_sessionca）｜本轮：只读探路 + 反例存档，**未取得场次数据**

## 一、本轮真正新发现的信号：`reg.githubuniverse.com` 上存在一套「Flow」JSON API

入口页 `https://reg.githubuniverse.com/flow/github/universe26/attendee-portal/page/sessioncatalog`
（经 public_web_fetch 与原样代理 api.allorigins.win/raw 双通道确认，软件包体 355,679 B，正文抽取仅 384 字符）：
SPA 壳页，导航词：Menu / Sessions / Speakers / Explore / Sponsors / FAQ / Watch / Sign in / Attendee portal / Sponsor portal / Speaker portal / Get passes / My agenda。
正文尾出现一段异常字面量：`echo "bug-bash-game/">>.gitignore >>`（壳页模板残留，非数据）。

### 路径阶梯回执（eye.interactive_probe，全部只读）

| 请求 URL（均 https://reg.githubuniverse.com 前缀） | 回执 |
|---|---|
| `/flow/api/v1/session/list` | title="Workflow"，text="**Organization was not defined**" |
| `/flow/github/api/v1/session/list` | "**Event was not defined**" |
| `/flow/github/universe26/api/v1/session/list` | "**Workflow was not defined**" |
| `/flow/api/v1/session/list?orgId=github&workflowId=attendee-portal` | "Event was not defined" |
| `/flow/api/v1/session/list?orgId=github&eventCode=universe26&workflow=attendee-portal` | "Workflow was not defined" |
| `/flow/github/universe26/attendee-portal/api/v1/session/list`（把 workflow 放进路径） | 回落 SPA 壳页（211 字符菜单，非 JSON） |
| `/flow/github/universe26/attendee-portal/page/sessioncatalog` | 壳页 title="Sessions"（真页面） |
| `/robots.txt`（reg 子域） | eye 报 `non_html_content_type:application/json` → 该子域 robots.txt 是 JSON 内容类型 |
| `/flow/api/v1/event/list`、`/workflow/list`、`/sessioncatalog`、`/flow/api/sessions` 等 20+ 变体 | 全为 "An error occurred"(17 B) 或 "Workflow was not defined" 或 SPA 壳 |

**推论（可证伪）**：`/flow/api/v1/session/list` 是真实 API 端点，网关按三层校验依次报
`Organization was not defined` → `Event was not defined` → `Workflow was not defined`；
但「名字」传值不被接受（orgId=github 也只是让第一层过掉），说明它要的是内部 ID（GUID/数字）或带签发 token 的路径，而非 URL 里可见的 `github/universe26/attendee-portal` 字面量。

## 二、本轮其它反例（别再原样重踩）

- `public_web_fetch` 直打 `reg.githubuniverse.com`：host_cooldown / global_window_cap 频发（近 30 min 撞 17 次）；`api.allorigins.win/raw?url=...` 可通一次，`get` 形态全部 TimeoutError。
- `https://web.archive.org/cdx/...` → 503；`wayback/available` → 404；`/web/2026/...` → 空。
- `public_web_search`：arxiv 单通道，任何关键词（含 rainfocus / sessioncatalog / universe）→ 只回 arxiv 噪声或空 → 该通道对本问题无效，勿再试。
- `https://r.jina.ai/https://...` → 连续 TimeoutError（本窗口内禁）。
- `grep.app/api/search` → 429 host_backoff 1939 s；`searchcode.com/api` → 404；`api.codetabs.com/v1/proxy` → 521；`corsproxy.io` / `api.cors.lol` → 401；`api.microlink.io` → 429；`duckduckgo html` → host_backoff 400；`bing.com` → host_cooldown。
- `api.github.com/search/repositories?q=rainfocus` → 82 命中，首位 `ramirezdev/rainfocus-2018` 只是 RainFocus 主题模板（README 仅一句），13 个公开文件（.gitignore 等）无 API 线索；`q=rainfocus+api` → 4 命中，无端点线索。
- npm registry `text=rainfocus` → 仅 1 个 svelte 脚手架包（@eborall/get-svelte-done），无 SDK。
- 既有笔记/工程区全量检索 `sessioncatalog / allsessions / deliveryformat / universe26` → 只有本项目和 opaque_param_epoch_probe 的引文，无其它落盘数据可考古。

## 三、下轮唯一可证伪的下一步（任选其一，勿连撞）

1. **拿活动内部 ID**：`githubuniverse.com` 首页 HTML 若含 sessioncatalog 的完整 href / data-* 属性或 `eventId` 占位（需拿原始 HTML 而非抽取文本 → 换 offscreen 渲染或纯文本端点）。
2. **看壳页内 JS bundle**：Find `api/v1/session` 字面量于 /_next/static 或主 JS（需 raw HTML 拿到 script src 列表）。
3. 若 hold 不到原始 HTML → 本端点族标「需认证/需内部 ID」，写阶段结论收口。
