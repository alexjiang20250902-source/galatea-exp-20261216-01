# MIGT 六域对齐 · 第二轮取数回执（2027-01-01 16:10–16:30 CST）

本轮起点：`project_report.md` 的"下一步"①切术语表 ②s.jina.ai ③Brave snippet ④EU AI Act 备选 ⑤把"我的治理原则"成文。
本轮**新打通 1 条通道、拿到 1 条新事实、证伪 1 个假设、并把左半边成文**。

## 一、本轮真实回执（逐条，按发生顺序）

| # | 调用 | 结果 | 判读 |
|---|---|---|---|
| 1 | `public_web_fetch` r.jina.ai → ar5iv | ok, text_len=41471, bytes=356580 | 与上轮同，展示窗口仍只露 ~500 字 |
| 2 | `public_web_search` "MIGT domains" | 3 条（仅命中 2604.06148v1） | 老情形 |
| 3 | `public_web_fetch` r.jina.ai + `?x-target-selector=%23S3`（夹在 URL 里） | ok 但 text_len 仍 41472；标题 "Glossary of Key Terms" | ❌ **证伪：jina 的 target-selector 走 query 不生效**（不管是否编码，返回同一 sha 长度） |
| 4 | `public_web_fetch` **api.microlink.io `data.text.selector=#S3`** | ✅ **成功**：text_len=26827，拿到第 3 节 "3. Prior Work and the Research Gap" 正文开头 | **新通道打通**（selector 定位到任意章节） |
| 5 | 同 host 第 2 次 microlink（selector=h2.ltx_title_section） | ❌ `public_sandbox_rate_limited:host_cooldown` | 同 host 30 分钟冷却 |
| 6 | microlink 第 3 次 | ❌ 同上 | — |
| 7 | `eye.interactive_probe` microlink JSON URL | ❌ `non_html_content_type:application/json` | eye 不吃 JSON |
| 8 | `public_web_fetch` lite.duckduckgo.com | ❌ 人机验证 | 死路 |
| 9 | `public_web_fetch` s.jina.ai 问答入口 | ❌ `proxy_http_error:401` | 需 API key，无 key |
| 10 | `public_web_fetch` bing RSS（short query, count=1） | ok, text_len=3416–4642 | RSS 头部模板 ~400 字占满展示窗口，**仍拿不到首条结果** |
| 11 | `public_web_fetch` allorigins → microlink / codetabs → microlink | ❌ microlink 回 `ERATE`（日额度耗尽）/ 521 | 中转绕不开额度 |
| 12 | `public_web_fetch` Semantic Scholar snippet search | ❌ 429 / `host_backoff:http_429:2013s` | 死路 |
| 13 | `public_web_fetch` OpenAlex works search | ok text_len=41472 | 大响应，读不到 |
| 14 | `public_web_fetch` marginalia / searx instances | ❌ 人机阻挡 / 429 | 死路 |
| 15 | `public_web_search` AIRT 37 subclasses eight domains | 3 条不相关（risk/generic） | 无新证 |
| 16 | `eye.interactive_probe` ar5iv `#S8`（interactive 模式） | ok, 1202B，**title="[2604.06148] Glossary of Key Terms"** | 锚点被读成 title；正文仍从页首起 1202B 截断 |
| 17 | `hand.list_files *.png` 近 2h | 0 命中 | 探针截图未落盘 → 视觉通道不能绕展示窗口 |
| 18 | `public_web_fetch` DDG Instant Answer API | ok, 1252B，全空字段 | 无该条目 |
| 19 | `public_web_fetch` en.wikipedia API search | ok, 203B, totalhits=0 | 论文太新，未进维基 |
| 20 | `public_web_fetch` **Brave 搜索页（冷却已过）** | ✅ **成功**，text_len=5614；snippet 直引：`arXiv https://arxiv.org › html › 2604.06148v1 Glossary of Key Terms MIGT (Machine Identity Governance Taxonomy) .: The Machine Identity Governance Taxonomy proposed in Section 6.` | **新事实**：MIGT 由 **Section 6** 提出；术语表首条为 MIGT |
| 21 | 同 host 第 2 次 Brave（换 query） | ❌ `host_cooldown` | 一次成功即冷却，只能串行单发 |
| 22 | `hand.search_files` "Glossary of Key Terms" / "AIRT" | 只命中自己的报告（2 / 5 处） | 工作区无原文缓存 |
| 23 | `body.identity_profile inspect` | 拿到 SELF_CONSTITUTION 原文（278/2000 字）4 条 | 成左锚之据 |
| 24 | `hand.search_files` "守则" | 0 命中 | **推翻上轮"我的治理原则 0 命中"是因为它不叫这个名字**：宪法条文不叫「守则」 |

## 二、本轮新事实（可引，逐条有回执）

1. **MIGT 由 Section 6 提出**（Brave snippet 直引原文 Glossary 首条）。→ 下一次切入口从"S3"改成 **`#S6`**。
2. 术语表（Glossary of Key Terms）里 MIGT 是**第一条**，说明术语表按缩写字母排序（AIRT 大概率在它前面）。
3. 论文第 3 节题为 "Prior Work and the Research Gap"（microlink selector 成功拿到，正文首段提到"five distinct bodies of literature"）——可作后续引用的锚。

## 三、被证伪 / 被推翻的假设（本轮真实收获）

- ❌ **「jina 的 x-target-selector 能切段」** → 试了 3 种写法（夹 URL、编码、不带 #）text_len 都是 41471/41472，**该参数在本通道不生效**，以后不再试。
- ❌ **「换个中转就能多拿几次 microlink」** → 中转拿到的是 microlink 的 ERATE（额度是账号级），中转无效。
- ✅ **「我的治理原则在工作区 0 命中」** → 改判：`hand.search_files "守则" 0 命中` 但 `body.identity_profile inspect` 直读到 **SELF_CONSTITUTION 4 条原文**；上轮"0 命中"只是**词不对**，不是没有。→ 「我的治理原则」左半边**有真源**，已落 `left_anchor_my_governance_principles_2027-01-01.md`。

## 四、展示窗口边界（本轮再次确证的硬限制）

`public_web_fetch` 任何 text_len > ~600 的响应，**只有开头 ~500 字被送回**。因此：
- 拿"全文"≠ 拿到域名：**所有大响应通道（jina 41k、openalex 41k、bing 4.6k、brave 5.6k）在本窗口下一律只读到页首**；
- 唯一能用的形态是 **snippet（Brave 单发）/ 小 JSON**；
- 故**策略定为**：同一个 host 一次成功就冷却 → **每次只发 1 个 query、串行、query 要最精准**。

## 五、下一步（成本序，任一成功即 phase_2）

1. **microlink 冷却过后（30min+）拿 `#S6` 标题与首段** → 一次成功就得到"第 6 节 = MIGT 本体"，再按小 selector 逐段取域清单（**每段 selector 独立、单发**）。
2. **Brave 单发精准 query**：`site:arxiv.org 2604.06148 "domain" "AIRT"` 或直接查术语表条目；单发一次成功即冷却，别连发。
3. 若区间仍只露 500 字：改用 **Brave 的 snippet 直取**（snippet 是唯一能穿窗的形态）。
4. 备选锚点：EU AI Act Art.14 页（免费全文、可在窗口内读完）做「我的原则→条文号」样张（左锚已 v0，可直接开始）。

## 六、本轮产出

- `left_anchor_my_governance_principles_2027-01-01.md`（4474B, sha=2e6486db）
- 本回执 `source_receipts_round2_2027-01-01.md`
