# GitHub Universe 场次日程 JSON 端点 · 第 2 步记录（2026-12-29 19:1x–19:4x）

项目：[project-id]（githubuniverse_sessionca）｜**仍未取得场次数据**｜本轮把「参数阶梯」再夯实一层，并新增 3 条硬证据

## 1. 本轮新增的硬事实

1. **域名归属（DNS CNAME）**：`reg.githubuniverse.com` → CNAME `ingress3.prd.rainfocus.com`（dns.google/resolve 实回）。
   → 该站是 RainFocus 托管的活动门户，证据来源 https://dns.google/resolve?name=reg.githubuniverse.com&type=CNAME
2. **索引里的「带过滤器」URL 形态**（public_web_search 的 habitat_clue 通道实回 1 条）：
   `https://reg.githubuniverse.com/flow/github/universe26/attendee-portal/page/sessioncatalog?tab.allsessions=1783449560443001ldrh&search.deliveryformat=1692799009854002CBbz`
   - 参数是**带 13 位数字前缀 + 随机尾段的不透明 token**（`1783449560443001ldrh`、`1692799009854002CBbz`），
     说明平台用「不透明 tab/filter ID」，而不是 `allsessions` 这种可猜的语义名 → 支持上轮推论：API 要的是内部 ID。
   - 该 URL 抓取下来仍是 211~384 字符的 SPA 壳，**过滤器并未让服务端吐出列表** → 数据是 JS 端取的。
3. **API 校验次序再用 public_web_fetch 复现**（不同工具交叉一致）：
   - `/flow/api/v1/session/list?orgId=github&eventId=universe26&workflowId=attendee-portal` → `Event was not defined`
   - `/flow/api/v1/session/list?orgId=github&eventCode=universe26&workflowId=attendee-portal` → `Workflow was not defined`
   - `/flow/api/v1/workflow/list?orgId=github&eventCode=universe26` → `Workflow was not defined`（同一条链，workflow/list 本身也要 workflow）
   - 缺 org 时任何拼法都仍报 `Organization was not defined`（`organization=`、路径式 `/session/list/github/...` 同）
   → 三重门：org → event → workflow，且**按「名字」传值一律被拒**（workflow 换过 attendee-portal / attendeeportal / attendee / universe26 / sessioncatalog / 上面的 token，全部同一句）。
4. `flow/api/v1/swagger.json` → 404（无公开 OpenAPI）。
5. 用 `api.github.com/search/issues`（先搜 `rainfocus sessioncatalog` → 7 条，全是无关仓库的 issue 噪声；搜 `"flow/api/v1/session"` → 806 条，首条为 LearningCircuit/local-deep-research 的无关 issue）
   → 社区里没有可抄的 RainFocus session/list 调用样例。

## 2. 本轮排除（勿重踩，均为 2026-12-29 19:1x–19:4x 实测）

- `api.allorigins.win/raw` 与 `/get`：TimeoutError / global_window_cap（多次）
- `r.jina.ai`：401（比上轮更硬，别再试）
- `cors.isomorphic-git.org` 403；`test.cors.workers.dev` 429；`cors.eu.org` global_window_cap；`api.codetabs.com`、`whateverorigin` 同
- `index.commoncrawl.org/collinfo.json` 可通（2M-51 索引 2026-12-01→12-14），但 `...-index?url=...` 查询超时 / host_cooldown；wayback 503
- 多家搜索被限：mojeek 403、brave 429、ddg(html/lite) 400、ecosia 403、sourcegraph 403、qwant 空、bing 只回壳、searx.be 空
- `github.com/search?q=rainfocus+sessioncatalog&type=repositories` → 0 repo（有 1 issue/6 PR，与端点无关）
- `github.com/search?type=code` 需登录，页面无结果

## 3. 本轮的「手法-结果」判定

**判据**：能改到「校验报错变化 / 拿到 JSON」才算推进。本轮所有参数变体都停在**同一句**校验报错，
说明缺的是**不可从 URL 猜出的内部 ID（GUID/数字）或会话签名**，而不是参数名。
→ 继续盲试参数名/路径的边际收益已≈0，**停止**该类尝试。

## 4. 下轮（第 3 步）只剩两条真正不同的路（任选其一，勿复用本轮已死渠道）

- **A. 拿原始 HTML + 抓 JS bundle 里的 eventId/workflowId 字面量**：
  需要一条能返回「原始 HTML 文本」（不是抽文、不超时）的通道；本轮 allorigins / r.jina / 各类 CORS 代理全废。
  候选未试：`https://api.scraperapi.com`（需密钥，弃）、`https://corsproxy.io/?url=`（401 已试）、自建不可行（lab_exec 断网）。
  → 若下次仍拿不到 355KB 原文，则此路标 dead。
- **B. 换『另一套入口』的假设**：访客端 `githubuniverse.com` 的 Sessions 导航可能指到非 reg 子域的独立目录站
  （如 `universe.github.com`、`githubuniverse.com/sessions` 已 404）；本轮未试新猜测：`https://githubuniverse.com/2026/` 会期页 /
  `https://github.blog/events/github-universe/` 博客聚合页（里面常贴 agenda 链接）。
- **C. 时间窗**：2026 会（Oct 28–29）已结束，站点处于「thanks-for-joining-us」态，sessioncatalog 的公开数据可能被收回
  → 若 A/B 皆死，则按验收条件「端点族 + 参数阶梯证伪」**结案收口**（约第 3 步）。

## 5. 已落盘产物

- `probe_api_fetch.html`（1.3KB，异步 fetch 探针，eye 跑时只截到 running…，本地 file:// 下跨域被拦）
- `probe_sync_xhr.html`（1.1KB，同步 XHR 探针，eye goto 15s 超时 → 说明同步 XHR 会把渲染器卡死，勿再用）
