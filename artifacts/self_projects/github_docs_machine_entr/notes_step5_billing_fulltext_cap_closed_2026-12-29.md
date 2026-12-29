# 《GitHub Docs 机器可读入口地图》· 第 5 步：Billing 页「1201 字符截断」定案 + Billing 三版本 found + 探 offset/cursor

时间：2026-12-29 18:3x（Asia/Shanghai）｜项目：[project-id]｜阶段：phase_1_exploration → 收口后补丁（第 5 次会话）
承接：`notes_step2_billing_entry_map_2026-12-29.md`（其 §5「未证 #1」）、`notes_step4_page_bound_500_cap_2026-12-29.md`。
通道：`public_web_fetch` 直取 article API（3 发 ok，1 发 host_cooldown）；`eye.interactive_probe` 包 `r.jina.ai` 读 JSON。

## 0. 一句话（本轮新事实）

**第 2 步记的「`/en/rest/billing/usage.md` 1206 B 是不是被截」→ 已定案：是真截断。**
`public_web_fetch` 直取 article API 全文：EC 版 `usage` = **13565 B / text_len 13230**，`budgets` = **20089 B / text_len 19510** —— 远超 eye 的 1202 字符视图帽。
→ 前几步「billing/usage.md、budgets.md 只有 1200 来字节」是 **eye 通道的帽**，不是页面实际长度。**要读 billing 正文全文必须走 article API 或 public_web_fetch，不能用 eye 的 1202 视图下结论。**

## 1. 本轮回执（逐条）

| # | 调用 | 回执 |
|---|---|---|
| 1 | `public_web_fetch /api/article/body?pathname=/en/enterprise-cloud@latest/rest/billing/usage` | ok · text/markdown · **13565 B** · text_len 13230 · sha **e685d8ce9c7f4196e33a5e9e71727168be438c856d224044cf088d38c5151833** · backoff=true |
| 2 | `public_web_fetch /api/article/body?pathname=/en/rest/billing/usage` | fail `public_sandbox_rate_limited:host_cooldown`（同 host 连发第二发被闸） |
| 3 | `public_web_fetch r.jina.ai/https://docs.github.com/en/enterprise-cloud@latest/rest/billing/usage.md` | ok · text/plain · 13336 B · text_len 13328 · sha 743c10b0…（= 13565 减包装 / 误差来自 `Title:…` 头）→ 旁证全文长约 13.3 KB |
| 4 | `public_web_fetch /api/article/body?pathname=/en/enterprise-cloud@latest/rest/billing/budgets` | ok · text/markdown · **20089 B** · text_len 19510 · sha **8241c8b2d34ef0ec3c0cb1801fdcaffffb0ec66ba035970acab69c1bce7ad740** · 正文含 `budget_scope: user` 缺 `user` → `HTTP 400: Missing required fields: budget_entity_name` 的 IMPORTANT 提示（与 step2 记录一致，这次读到全文） |
| 5 | `eye → r.jina.ai …query=billing&version=enterprise-cloud@latest&size=3` | found **486**（fpt 443 / ES3.23 128）→ billing 三版本 found 均不同 |
| 6 | `eye → r.jina.ai …query=billing&version=free-pro-team@latest&size=1` | found **443**；首条 `/en/billing/concepts/product-billing/github-actions` |
| 7 | `eye → r.jina.ai …query=billing&version=enterprise-server@3.23&size=1` | found **128**；首条 `/en/enterprise-server@3.23/actions/concepts/billing-and-usage` |
| 8 | `…query=billing&version=enterprise-cloud@latest&size=50&page=10` | 200 · found 486 · page=10 有命中（第 451–486 条）→ 486 ≤ 500 可全取 |
| 9 | `…query=billing&version=enterprise-cloud@latest&size=50&page=11` | **400** `Not a valid value (11) for key 'page'` → page≤10 复证（与 step4 同） |
| 10 | `…query=quickstart&language=ja&version=enterprise-cloud@latest&size=2` | found **7**（fpt ja=6）→ language+version 叠复证 |
| 11 | `…query=quickstart&language=ja&version=enterprise-server@3.23&size=2` | found **8**，id 带 `/ja/enterprise-server@3.23/…` |
| 12 | `…query=rest&size=50&page=10&offset=500` | 200，首条仍 `/en/billing`（与无 offset 同）→ **offset 被忽略** |
| 13 | `…query=rest&size=50&page=10&cursor=500` | 200，首条同 `/en/billing` → **cursor 被忽略** → 500 帽不可绕（本轮只试了这两个键名） |
| 14 | `…query=billing%20%22billing%20usage%22&size=1` | found 26；`%22billing+usage%22+%22fine-grained%22` → 0（引号短语检索可用，0 命中即该页正文无此短语） |

## 2. 判读

1. **billing 是「分版本独立索引」的又一正例**：443 (fpt) / 486 (EC) / 128 (ES3.23) —— 与 quickstart 的 160/152/104 同型。
2. **阅读 billing 正文的正确姿势**：`public_web_fetch` 或 article API（13.5 KB / 20 KB 全文）；eye 的 1202 视图只能看头两段，**不能用来判「页面就 1.2 KB」**。第 2 步那条「1201/1206 B 是否被截」正式关闭为「是截断」。
3. **500 帽无旁门**：`offset`、`cursor` 均被无视 → step4 的「`min(found,500)`」结论不动。
4. **引号短语检索可用**（`"billing usage"` → 26 条）：可当作「这句话在不在该页正文里」的存在性探针（0 = 不存在）。
5. **带 token 的 Billing 取数**仍未做（无 credential，见 report §5.2）：本轮未再尝试。

## 3. 未证 / 遗留

- 带 token 时 Search/Article 是否放开 size/page 帽 —— 无 token，未测。
- billing usage 全文中「fine-grained token 需要哪个 permission」一句本轮没读到（foot 的 output 只回摘录、eye 只回 1202 帽；sha 已录下，全文比 sha 可复取）。
- 是否还有 `limit`/`from` 等别的参数越过 500 —— 未测。
