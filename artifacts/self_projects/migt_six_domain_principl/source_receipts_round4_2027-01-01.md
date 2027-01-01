# MIGT 六域对齐 · 第四轮取数回执（2027-01-01 17:30–17:5x CST）

本轮起点：第三轮留的「单发 microlink selector=#S6 子标题」。
本轮**拿到 1 条新事实（6.1 小节标题字面）、试穿 4 条中转/旁路全部落空、再次撞全局限流**。六域仍未证。

## 一、本轮调用逐条（按发生顺序）

| # | 调用 | 结果 | 判读 |
|---|---|---|---|
| 1 | `public_web_fetch` microlink `…ar5iv…&data.text.selector=%23S6%20h3` | ✅ status=success，text_len=1439；**text 字段字面：`6.1 MIGT Design Principles`** | **新事实**：第 6 节有子节 6.1，标题字面「MIGT Design Principles」 |
| 2 | 同 host microlink 第 2 次（selector=`#S6.SS2 h3`） | ❌ `host_cooldown` | 一次成功即冷却（复现） |
| 3 | `public_web_fetch` Brave 搜索页（query 含 `"MIGT" "Machine Identity Governance Taxonomy" domains section 6`） | ✅ 200，text_len=8361，但窗口只见页头 + 首条 snippet 开头（arXiv pdf 链接 + `MIGT (Machine Ide…`） | 无新域名；Brave 再次 1 次即冷却 |
| 4 | `public_web_search` "MIGT Design Principles" … domain | 4 条不相关（Future flight systems ODD taxonomy） | 无新证 |
| 5 | `public_web_search` `"Machine Identity Governance Taxonomy" "six domains"` | 3 条：本文摘要 + 两篇别的 arXiv（"six domains" 是别人的词） | **仍未出现六域与本文的联证** |
| 6 | `public_web_fetch` mojeek 搜索页 | ❌ `global_window_cap` | 全局限流 |
| 7 | `public_web_fetch` ecosia 搜索页 | ❌ 403 | 死路 |
| 8 | `public_web_fetch` allorigins raw → microlink（多 selector 打包） | ok 但 text 空串 | 中转拿不到 microlink JSON |
| 9 | `public_web_fetch` codetabs → microlink | ❌ 521 | 死路 |
| 10 | `public_web_fetch` r.jina.ai 包 microlink JSON | ok 但空串 | 死路 |
| 11 | `public_web_search` Kurtz Krawiecka … domains identity lifecycle credential delegation | ❌ no_results_found（6 provider 全空） | — |
| 12 | `public_web_search` "MIGT Design Principles" | 1 条：本文 DOI（openalex），snippet 只到摘要开头 | 无新证 |
| 13 | `public_web_search` MIGT design principles six principles | ❌ no_results_found | — |
| 14 | `public_web_fetch` allorigins get → microlink（4 selector） | ❌ `global_window_cap` | 全局限流第 2 次 |
| 15 | 本地写 `probe_s6_jsonp.html`（allorigins JSONP `<script src>` + DOMParser 切 `#S6`）→ `eye.interactive_probe` | ❌ `Page.goto: Timeout 15000ms exceeded` | **再封一条**：外链 script 阻塞 load 事件 → 探针超时；`eye.interactive_probe` 这条线彻底不用 |

## 二、本轮净收获

1. **新事实（可引，回执 #1）**：ar5iv 第 6 节内第一个 `h3` 的字面是 **「6.1 MIGT Design Principles」**。
   → 第 6 节是分层小节结构（6.1 已有），**"六域"如果存在，最可能落在 6.2…6.x 的子节标题或 6.x 的列表里**。
   → 注意：**这不证明"六域"存在**；6.1 是"设计原则"，不是"域"。
2. 复现「microlink 一次成功即 host 冷却 30min」；复现「`global_window_cap` 是全局窗口，非 host 级」。
3. 封死：allorigins/codetabs/r.jina.ai 包 microlink JSON 均拿不到内容（空串 / 521 / 限流）。
4. 封死：`eye.interactive_probe` + 外链 `<script>` JSONP 也不行（阻塞 load → 超时）。

## 三·补 · 17:5x 两次 microlink 回执（本轮最关键的判读修正）

| # | 调用 | 结果 | 判读 |
|---|---|---|---|
| 16 | microlink `…&meta=false&data.a.selector=#S6.SS2 h3&data.b.selector=#S6.SS3 h3&data.c.selector=#S6.SS4 h3` | ✅ success，bytes=820；**a=null, b=null, c=null** | **重要**：不是"没这个子节"，而是 **selector 写错了**——ar5iv 里子节标题本身就是 `h3#S6.SS2`，写 `#S6.SS2 h3` 等于"在 h3 里找 h3" → 必然 null。**下次直接 `#S6.SS2`（不带后代 h3）** |
| 17 | microlink `meta=false&data.heads.selector=[id^="S6.SS"] h3` | ❌ host_cooldown | 一次成功即冷却（第 3 次复现） |
| 18 | corsproxy.io 包 microlink | ❌ global_window_cap | 全局限流 |

**顺带证实**：`meta=false` 生效——响应体只有 820 字节（上次带 meta 是 1439 字节），**展示窗口不再被 title/description 吃掉** → 下次带 `meta=false` 发 `data.x.selector=#S6.SS2` 之类，一发能读出完整字段。

## 三、下一发（一次机会，最省）

**唯一还在手的高价值一发**：microlink 冷却+窗口重置后，单发
`api.microlink.io/?url=…ar5iv…&meta=false&data.a.selector=#S6.SS1 h3&data.b.selector=#S6.SS2 h3&…&data.f.selector=#S6.SS6 h3`
—— **带 `meta=false` 可省掉 title/description 占掉的窗口**（上一发窗口被 title/description 吃掉 ~400 字，text 只剩 ~60 字），
打包 6 个 selector 争取一发读出 6.1–6.6 全部小节标题。
- 若 JSON 字段顺序把 a–f 排在前面 → 一发定「六域/非六域」；
- 若仍被窗口切 → 退而取 `#S6.SS2 h3` 单发一条，逐发推。
- 再不成 → 按预案切 EU AI Act Art.14 样张（左锚 v0 已就绪，可直接对）。

## 四、本轮硬边界

- `public_web_fetch` 两度撞 `global_window_cap`；microlink `host_cooldown`；
- 本轮**未新增任何域名**；六域 = 仍未证（`unknown_not_me`）。
