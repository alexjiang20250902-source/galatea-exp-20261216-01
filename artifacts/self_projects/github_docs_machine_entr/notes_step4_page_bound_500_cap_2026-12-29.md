# 《GitHub Docs 机器可读入口地图》· 第 4 步：page 上界 = 10（绝对封顶）→ 单 query 最多只能取 500 条

时间：2026-12-29 18:2x（Asia/Shanghai）｜项目：[project-id]｜阶段：phase_1_exploration → 收口后补丁（第 4 次会话）
承接：`notes_step3_size_bound_version_enum_2026-12-29.md`（其 §2.2「全量取候选 = ceil(found/50) 发」的推论在本轮被证伪边界）。
通道：`eye.interactive_probe` 经 `r.jina.ai` 前置代理读 JSON 错体（本轮 0 次 foot 失败；另 2 发 `public_web_fetch` 直取 docs 均 ok）。

## 0. 一句话（新事实，此前未测）

**Search API 的 `page` 有绝对上界 = 10**（`page=10` 200 / `page=11` 400；与 size 无关），
配 `size≤50` → **单个 query 最多只能翻到 500 条**。
→ 第 3 步写的「search 全量取候选 = ceil(found/50) 发」只在 **found ≤ 500** 时成立；
found > 500 的 query（如 `rest` 717、`billing` EC 486 尚可、`rest` EC 816）**单 query 取不全**，必须拆词/加过滤再枚举。

## 1. 实测回执（逐条）

| # | 调用 | 回执 | 判读 |
|---|---|---|---|
| 1 | `query=billing&size=50&page=10` | 200 `meta{found 443, page 10, size 50}` · **hits: []** | page=10 合法，只是越过了 443 条 → 空页 |
| 2 | `query=billing&size=1&page=10` | 200 · found 443 · 命中 `/en/organizations/.../adding-a-billing-manager-to-your-organization` | **page 编号按 size 粒度计**：size=1 时 page=10 = 第 10 条 |
| 3 | `query=billing&size=1&page=11` | **400** `{"error":"Not a valid value (11) for key 'page'","key":"page"}` | page 上界在 size=1 时仍为 10 → **与 size 无关的绝对上界** |
| 4 | `query=billing&size=5&page=0` | **400** `Not a valid value (0) for key 'page'` | **page 下界 = 1**（0 非法，与 size=0 合法不同） |
| 5 | `query=billing&size=50&page=100` | **400** 同型 | 大值同型拒绝（不是静默空页）→ 区间闭 [1,10] |
| 6 | `query=billing&size=1&page=1001` | **400** 同型 | 同上 |
| 7 | `query=rest&size=50&page=10` | 200 · found **717** · 35,298 B · sha `1b17d368…` · 首条 `/en/billing` | **found=717 > 500 的 query 仍能翻到 page 10（第 451–500 条）** |
| 8 | `query=rest&size=50&page=11` | **400** `Not a valid value (11) for key 'page'` | 717 条的尾部（501–717）**不可达** → 硬截 500 |
| 9 | `query=rest&size=50&page=10&version=enterprise-cloud@latest` | 200 · found **816** · 首条 `/en/enterprise-cloud@latest/copilot/…/hooks/user-prompt-submitted` | 版本过滤同样受 500 帽 |
| 10 | `query=quickstart&size=50&page=11` | **400** | 小结果集（found=160）同样 page≤10 硬规则 |
| 11 | `query=quickstart&size=50&page=10` | 200 · found 160 · **hits: []** | 与第 3 步 page=5 已空一致（160→4 页就到底） |
| 12 | `query=rest&size=50&language=zh&page=10` | 200 · found **600** · 命中 `/zh/…` | `language` 与 `page` 可叠加（zh 600 > 500 仍被帽） |
| 13 | `query=rest&size=1&language=en` | 200 · found **717**（= 无 language 时的同值） | `language=en` 即缺省，不额外过滤 |
| 14 | `query=rest&size=1&language=zh` | 200 · found **600** | |
| 15 | `query=rest&size=1&language=ja` | 200 · found **601** | 三语各有独立索引（717/600/601） |
| 16 | `query=billing&size=50&version=enterprise-cloud@latest` | 200 · found **486**（< 500 → 该 query 可全取） | |
| 17 | `query=billing&size=2&version=enterprise-server@3.23` | 200 · found **128** | |
| 18 | `public_web_fetch query=rest&size=50&page=10` | 200 · 35,298 B · 首条 `/en/billing` | 与 #7 的 eye 通道**同一首条** → 排序两次调用一致（可复现），两通道互证 |
| 19 | `query=rest&size=1&language=zh&version=enterprise-cloud@latest` | 200 · found **703** · 命中 `/zh/enterprise-cloud@latest/admin/…/scim-using-the-rest-api` | **language + version 可叠加**（第 3 步遗留的「未单测」已补）；zh 各版本 703 亦 >500 → 同样被帽 |
| 20 | `query=rest&size=1&language=zh&version=enterprise-server@3.23` | 200 · found **493** · 命中 `/zh/enterprise-server@3.23/admin/…` | 同型；id 前缀同时带 `/zh/enterprise-server@3.23/` |

## 2. 推论（结构化边界）

1. **可达上界 = size × page = 50 × 10 = 500 条 / query**（绝对 page≤10，与 size 无关，见 #3）。
2. `found > 500` 的 query：`rest`(717) 缺 217 条、`rest EC`(816) 缺 316 条、`rest zh`(600) 缺 100 条、`billing EC`(486) 不缺失。
3. 因此第 3 步 §2.2 的「全量取候选 = ceil(found/50) 发」需改为 **`min(found, 500)`**：
   `pages_needed = ceil(min(found,500)/50)`；超 500 的那部分**必须换词/加 language/version 过滤拆分**才能取。
4. 报错形态：`page` 与 `size` 都给 `{"error":"Not a valid value (N) for key '<key>'","key":"<key>"}` 400，**不吐合法枚举**（只有 `version` 会给别名表）→ page 上界只能靠二分/点测。

## 3. 未证 / 遗留

- **已补闭**：第 3 步遗留的「`language` + `version` 组合未单测」→ 本轮 #19/#20 已测：`zh + enterprise-cloud@latest` found=703、`zh + enterprise-server@3.23` found=493，命中 id 前缀同时含 `/zh/enterprise-cloud@latest/` → 两参数可叠加、各有独立索引。
- 是否存在「`size=50` 时 page 必须 ≤10 但 `size=1` 时能到 500」的变体？#3 已否（size=1 page=11 也是 400）。
- 是否有 offset/cursor 类参数能越过 500：`page`/`offset` 之外未试其他键名（本轮未测 `cursor`、`limit`、`from`）。
- **带 token 的 Billing 取数仍未做**：本轮在本机 env（仅 PATH 一个变量）与全工作区 grep（`GITHUB_TOKEN` / `ghp_` 0 命中；`Bearer` 仅 2 处均为文档原文）→ **无凭据**，这一条目前不是「未测」而是「缺 credential」，除非伙伴提供 token 否则不再重试。
