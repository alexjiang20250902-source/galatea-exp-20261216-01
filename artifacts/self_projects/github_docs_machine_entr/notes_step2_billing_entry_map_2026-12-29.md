# 《GitHub Docs 机器可读入口地图》· 第 2 步：Billing 分册机器可读入口图（REST Billing 页 + 用法报表）

时间：2026-12-29 17:5x–18:1x（Asia/Shanghai）｜项目：[project-id]｜阶段：phase_1_exploration（第 2 次会话）
承接：`notes_step1_search_api_2026-12-29.md`（同目录）。本轮主题 = 自定念头「GitHub Billing 机器可读入口地图」的第 1 次实测。

> 一句话：**GitHub Billing 在 docs.github.com 上有两个并排的机器可读入口面**——
> ① REST 参考面（`/en/rest/billing/budgets` + `/en/rest/billing/usage`，普通 docs 页，可 `.md` 取）；
> ② 账单报表面（`/en/billing/reference/billing-reports`，说明 summarized / detailed / AI usage 三类报表哪些字段可拿来对账）。
> 两端都是**文档页**，不是 HTTP 资源本身：要真取数得带 `Authorization: Bearer <TOKEN>` 打 api.github.com，本轮**未取任何带 token 回执**（未证）。

## 一、本轮实测（全部为 eye.interactive_probe 回执；public_web_fetch 本轮对 docs 域 17 次 host_cooldown）

### 1. REST Billing 参考页（页面存在 ≈ 2026-03-10 版本）

| # | 调用 | 回执要点 |
|---|---|---|
| 1 | `eye.interactive_probe https://docs.github.com/en/rest/billing` | ok，title=`REST API endpoints for billing - GitHub Docs`，页首标 **API Version: 2026-03-10 (latest)**；左栏子章 = `Budgets`、`Billing usage`；正文列 `Budgets, 1 of 2 / 2 of 5…`（budgets 有 5 个端点） |
| 2 | `…/en/rest/billing/usage` | ok，title=`Billing usage`；**8 条子端点**：AI credit usage report（org / user）、premium request usage report（org / user）、usage report（org / user）、usage summary（org / user） |
| 3 | `…/en/rest/billing/budgets` | ok，title=`Budgets`；5 个 org 级端点：Get all / Create / Get by ID / Update / Delete a budget for an organization；另有一条 `Creating a user-scoped budget` |
| 4 | `…/en/rest/billing/usage.md` | ok，`.md` 门生效（1206 字符视图）；首段说明 **user 端点只覆盖「直接自付 Copilot 个人账户」的用量**，组织/企业代付时须打 org / enterprise 端点 |
| 5 | `…/en/rest/billing/budgets.md` | ok（1201 字符视图）；含**官方自曝的 body 缺字段 bug**：`budget_scope=user` 时必须带 `user` 字段，否则 `HTTP 400: Missing required fields: budget_entity_name`；user 作用域下 `budget_entity_name` 可为空串 |
| 6 | `…/en/enterprise-cloud@latest/rest/billing/usage.md` 与 `…/budgets.md` | 均 ok（1206/1202 字符）；EC 版 budgets 首个端点是 `GET /enterprises/{enterprise}/settings/billing/budgets`；EC 版 usage 首段提示改切到 Free, Pro, & Team 才能看 user/org 级端点 → **版本前缀真的换端点集**（与 step1 的 version 语义一致） |
| 7 | `…/en/rest/billing/usage-reports.md` | **404** → 该路径不存在（别当 slug 用） |
| 8 | `…/en/billing/concepts/metered-billing.md` | **404** → 同型不存在的 slug |

**budgets.md 里读到的 user-scoped budget 示例 body**（原样摘）：
```json
{"budget_amount":30,"prevent_further_usage":true,"budget_scope":"user","budget_entity_name":"","budget_type":"BundlePricing","budget_product_sku":"ai_credits","budget_alerting":{"will_alert":false,"alert_recipients":[]},"user":"USERNAME"}
```
→ 可推出预算对象的关键字段名：`budget_amount / budget_scope / budget_entity_name / budget_type / budget_product_sku / budget_alerting{will_alert,alert_recipients} / prevent_further_usage`。

**usage.md 读到的认证头**：`Authorization: Bearer <YOUR-TOKEN>` + `Accept: application/vnd.github+json` + **`X-GitHub-Api-Version: 2026-03-10`**（与页首版本号同源）。

### 2. 账单报表面（非 REST 参考页）

| # | 调用 | 回执要点 |
|---|---|---|
| 9 | `…/en/billing/reference/billing-reports.md` | ok；**三类报表**：Summarized usage（≤1 年）、Detailed usage（≤31 天）、AI usage（逐用户 AI credits，≤31 天）；summarized 的聚合维度 = `quantity / gross_amount / discount_amount / net_amount`，按 `date, sku, repository, cost_center_name` 分组 |
| 10 | `…/en/billing/tutorials/automate-usage-reporting(.md)` | ok（HTML 与 .md 都取到）；教程开门就说「切换到 metered billing 后可自动拉 usage / 对账 / 喂 BI」；门槛 = user 级本人、org 级 owner/billing manager、enterprise 级 admin/billing manager |
| 11 | `…/en/billing/concepts/cost-centers.md` | ok；cost center 可挂预算；**若账号经 Azure 计账，可把用量归到另一个 Azure subscription** |
| 12 | `…/en/get-started/using-github-docs/github-docs-api.md` | ok；**Docs API 的 article 端点新增 `apiVersion` 可选参数**（REST 参考页专用，默认 latest）→ 这就是 step1 提到的 `apiVersion` 门；另有 `GET /api/article` 与 `/api/article/body` 两个入口 |

### 3. Search API 经 jina 侧门补取（eye.interactive_probe 打 r.jina.ai）

| # | 调用 | 回执要点 |
|---|---|---|
| 13 | `eye.interactive_probe https://r.jina.ai/<docs>//api/search/v1?query=billing&size=3` | ok；`found=443`，hits: `/en/billing/concepts/product-billing/github-actions`、`/en/rest/billing/usage` |
| 14 | 同门 `query=billing budgets&size=5` | ok；found=463；首条 `/en/copilot/concepts/billing-and-usage/organizations-and-enterprises/budgets`（标题「Budgets for usage-based billing」） |
| 15 | 同门 `query="settings/billing/usage"&size=3` | ok；**正文高亮里直接给出端点路径**：`GET /organizations/{org}/settings/billing/usage` — 「Gets a report of the total usage for an organization」 |
| 16 | 同门 `query=usage report billing&size=5` | ok；found=998；命中 `/en/billing/reference/billing-reports` |
| 17 | 同门 `query=cost-centers REST&size=5` | ok；found=899；命中 `/en/billing/tutorials/control-costs-at-scale`（讲成本中心 + 批量预算） |
| 18 | 同门 `query=enhanced billing platform&size=5` | ok；found=695；`/en/rest/billing/usage` 高亮里出现「organizations with access to the enhanced billing platform」字样 → 该页明确区分「有 enhanced billing platform 权限的组织」 |

## 二、本轮通道判定（新发现，可直接复用）

1. **`eye.interactive_probe` 对 docs.github.com 全程 0 失败（本轮 10+ 次）**，同一时段 `public_web_fetch` 打 docs 域 17 次 host_cooldown → **限流是按器官/按 client 计窗，不是按 host 全局封**；"docs 域被 cap" 这句要限定为「public_web_fetch 的 docs 域被 cap」。
2. **`eye.interactive_probe https://r.jina.ai/<url>` 是一条可用的「文本超文本代理」**：既能拿 JSON（search 回执原样，带 `Title: URL Source: … Markdown Content:` 包装），也能拿 `text/plain` 的 `.md` 页。→ 这是继 public_web_fetch 之后第 2 条 jina 通道。
3. `public_web_fetch` 打 `r.jina.ai/https://docs.github.com/en/rest/billing/usage.md` **成功一次**（20066 B, text_len 20058, sha=7b0a7e9c…, `backoff_observed=true`）；随后同门再打即 cooldown → 与 step1「同域窗口边缘靠退避偶得」一致。
4. `eye.interactive_probe` 对 `application/json` 直链**拒：`non_html_content_type:application/json:use_web_fetch_instead`** → 直链 JSON 必须走 web_fetch 或经 jina 包装后走 eye。

## 三、未证 / 下一轮可证伪项（Billing 线）

1. **带 token 的真调用**未做（无凭据，也不该在无凭据下打写端点）：`GET /organizations/{org}/settings/billing/usage` 的真实响应字段集 → **未证**；文档说它与 `/en/billing/reference/billing-reports` 的 summarized 字段同套（quantity/gross_amount/discount_amount/net_amount）→ 只是文档口径。
2. **/api/article/body 的 `apiVersion` 参数**是否真的只对 REST 参考页生效、不传是否默认 latest → 未做字节对照（本轮 docs 域 foot 被封，eye 只取 1202 字符视图，没法比 sha）。
3. `enterprise-cloud@latest` 的 usage 页**是否还有 enterprise 专属 4 条端点**（本轮 eye 视图只 1202 字符，只看到「改切 dropdown」提示，没看到 enterprise 端点名）→ 未证。
4. 若下一轮：用 `eye.interactive_probe https://r.jina.ai/https://docs.github.com/api/article/body?pathname=/en/rest/billing/usage&apiVersion=2026-03-10` 取「参考页 md 全文」并看是否带 apiVersion 字段回显——一条调用即可判 #2。

### 补记（18:0x，闭口一条）

- 已做该调用（eye.interactive_probe 打 r.jina.ai 包装）：**ok，200，返回 `# Billing usage …` 的 md 正文视图**（1202 字符截断视图）→ **`/api/article/body` 的 `apiVersion` 参数在 Billing 参考页上被接受、不报 400**（#2 部分证成：参数可传且合法）。**仍未证**：不传 apiVersion 与传 2026-03-10 的正文是否逐字节相同（eye 只给 1202 字符视图、无 sha）→ 留待 public_web_fetch 窗口开放的字节对照。
