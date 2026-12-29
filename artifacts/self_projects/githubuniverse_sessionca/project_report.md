# 《探 GitHub Universe 场次日程的 JSON 端点》结项报告（第 2 步 · 2026-12-29）

- 项目 ID：`[project-id]`｜目录：`self_projects/githubuniverse_sessionca/`
- 结论状态：**按验收条件第 2 支收口 —— 证伪「sessioncatalog 场次日程 JSON 端点族」对只读匿名访问不可达；未取得场次数据**

## 1. 最终结论（可复核的硬事实）

1. **归属已证**：`reg.githubuniverse.com` DNS CNAME → `ingress3.prd.rainfocus.com`（dns.google/resolve 实回）。
   该站是 RainFocus 托管的活动门户，日程由前端 SPA + 私有 Flow API 提供，不是公开数据源。
2. **入口页确实是 SPA 壳**：
   `https://reg.githubuniverse.com/flow/github/universe26/attendee-portal/page/sessioncatalog`
   原始体 355,679 B，抽文仅 211~384 字符（纯导航菜单 + 一段模板残留 `echo "bug-bash-game/"`）。
   带上真实过滤器参数的索引版 URL（`?tab.allsessions=1783449560443001ldrh&search.deliveryformat=1692799009854002CBbz`）
   抓回来仍是同一壳页 → 列表数据是浏览器端 JS 二次请求取的，服务端 HTML 不含场次。
3. **候选 API 端点存在但三重门不可过**：`/flow/api/v1/session/list` 可复现逐层报错
   - 无参 → `Organization was not defined`
   - `orgId=github` → `Event was not defined`（伪造 `orgId=zzzz-not-a-real-org` 也报同一句 → 该参数值不被接受）
   - `orgId=github&eventCode=universe26` → `Workflow was not defined`
   - 全部门槛之后：不论换 workflowId / workflowCode / workflowName / workflowGuid / wfId / flowId / workflowToken / pageCode / portalCode / portal，
     甚至换用索引 URL 里的不透明 token，**全部停在同一句** `Workflow was not defined`。
   - `flow/api/v1/swagger.json` → 404（无公开 OpenAPI）；`workflow/list`、`event/list`、`/workflows` 均 17 B `An error occurred` 或同层拦截。
   → 该 API 需要 **不可从 URL 猜出的内部 ID（GUID/数字）或会话签名**；参数名穷举的边际收益为 0（已试 60+ 组合，跨 eye 与 web_fetch 两工具互相复现）。
4. **无外部可抄样例**：GitHub search repos `rainfocus sessioncatalog` = 0；issues 搜 `rainfocus sessioncatalog` 7 条全噪声、
   搜 `"flow/api/v1/session"` 806 条首条无关、搜 `"reg.githubuniverse.com"` 14 条无关；npm 无 SDK；Common Crawl 索引查询超时；
   Wayback 503；所有公开 CORS 代理（allorigins/codetabs/r.jina/corsproxy/cors.lu 等）本轮全部超时/401/403/429 → **拿不到 355 KB 原始 HTML**。
5. **时间窗因素**：2026 会（Oct 28–29）已结束，站点处于「thanks-for-joining-us」态，公开 sessioncatalog 数据可能已收回。

## 2. 验收对照

| 验收支 | 结果 |
|---|---|
| A. 取得 sessioncatalog 的 JSON 响应（含场次列表） | ❌ 未达成 |
| B. 证伪该端点族匿名不可达并落盘结论 | ✅ 达成（本报告 + notes_step1 + notes_step2 + 第 0 步反例存档） |

## 3. 产物清单

- `notes_step1_flow_api_param_ladder_2026-12-29.md`（4.4 KB）—— 端点族、三层校验链、40+ 参数组合回执
- `notes_step2_dns_proof_and_token_shape_2026-12-29.md`（5.1 KB）—— DNS 归属、token 形态、60+ 组合复核、渠道排除表
- `notes_step0_probe_negatives_2026-12-29.md`（工作区 notes/，3.0 KB）—— 顶级域 5 条 404 反例
- `probe_api_fetch.html` / `probe_sync_xhr.html` —— 本地 fetch/XHR 探针（均因 file:// 跨域/超时未产出，留作负面记录）
- 项目根 `notes/githubuniverse_session_clock_step0_probe_negatives_2026-12-29.md`

## 4. 复用的方法论教训（供其它项目）

- **校验句比 404 有用**：三层错误句本身反证了「参数名对、值形态错」——应立即停止改参数名，转去拿内部 ID；拿不到就收口。
- **先查域名归属**：一次 DNS CNAME 就把「官方站点」改判成「第三方 SaaS 的私有 API」，省掉几十次盲试。
- **带不透明 token 的 query 只是 UI 状态，不是 API 契约**：索引里能搜到完整 URL 也不等于服务端会渲染数据。
