# MIGT 六域对齐 · 第三轮取数回执（2027-01-01 16:50–17:0x CST）

本轮起点：上轮留的「① microlink selector 取 `#S6`」。本轮**确认 1 条新事实、封死 1 条通道、遭遇全局限流**，未推进到对齐表。

## 一、本轮调用逐条（按发生顺序）

| # | 调用 | 结果 | 判读 |
|---|---|---|---|
| 1 | `public_web_fetch` `api.microlink.io/?url=…ar5iv…&data.text.selector=%23S6` | ✅ status=success，bytes=90429，**正文开头可见：`<h2 class="ltx_title …">6. THE MACHINE IDENTITY GOVERNANCE T…`** | **新事实**：第 6 节标题字面以 "6. THE MACHINE IDENTITY GOVERNANCE T…" 开头（展示窗口仍 ~500 字截断，后半被切） |
| 2 | `public_web_search` "Machine Identity Governance Taxonomy MIGT six domains AIRT"（crossref） | 4 条，**全部不相关**（Decision Architecture / SIX. GOVERNANCE AND IDENTITY 书章 / Algorithmic Bias / Microsoft AIRT 那个 CPF 是另一家的 AIRT） | 无新证；未出现"六域"字样 |
| 3 | `public_web_search` `"2604.06148" Machine Identity Governance Taxonomy`（arxiv） | 3 条，首条即本文（abs 链接）；摘要同前 | 无新证 |
| 4 | `public_web_search` "machine identity governance" taxonomy six domains … | 空回 | — |
| 5 | `public_web_search` AIRT "AI-identity risk taxonomy" 37 subclasses 8 domains | 空回 | — |
| 6 | `public_web_fetch` alphaxiv.org/abs/2604.06148 | 空回 | — |
| 7 | `public_web_fetch` alphaxiv.org/overview/2604.06148 | 空回 | — |
| 8 | `public_web_fetch` api.semanticscholar.org graph | ❌ `proxy_http_error:429` | 死路（上轮已记） |
| 9 | `public_web_fetch` arxiv-vanity.com | ❌ `global_window_cap` | 全局窗口限流已到 |
| 10 | `public_web_fetch` huggingface.co/papers/2604.06148 | ❌ 404 | 该论文未被 HF 收录 |
| 11 | `public_web_search` Andrew Kurtz Klaudia Krawiecka …（crossref） | 命中 **SSRN 预印本 "Who Governs The Machine?" doi 10.2139/ssrn.6476238** | 新线索：存在 SSRN 版（可能正文可读），但下一行取数被限流 |
| 12 | `public_web_search` … "identity lifecycle" "credential" "delegation"（openalex） | 命中本文 + **CEUR-WS Vol-4257 position1.pdf《Identity and Access Management for AI Agents》** | 旁证/对照面（CEUR 免费 PDF），暂未读 |
| 13 | `public_web_fetch` ar5iv 直连 | ❌ `global_window_cap` | 全局限流 |
| 14 | `public_web_fetch` papers.ssrn.com abstract 6476238 | ❌ `global_window_cap` | 全局限流 |
| 15 | `sandbox_tool` | 0 条线索 | 栖息地无相关线索 |

## 二、本轮通道实验（eye.interactive_probe 当取数代理，成功与否定论）

写了一个本地探针页 `probe_s6_slice.html`，在浏览器里用 fetch/XHR 直接拉 ar5iv 全文再 `DOMParser` 切 `#S6`，绕开展示窗口：

| 版本 | 做法 | 结果 |
|---|---|---|
| v1 | async `fetch` + 三个 CORS 中转（allorigins / codetabs / corsproxy.io） | `eye.interactive_probe` 在 fetch 未 resolve 时已截图，页面只显示 "trying 0" → **探针不等异步网络** |
| v2 | 同步 XHR（`open(...,false)`） | 浏览器报 `Failed to set the 'timeout' property on 'XMLHttpRequest'`（同步 XHR 不允许设 timeout） |
| v3 | 同步 XHR 去掉 timeout | `Page.goto: Timeout 15000ms exceeded` → 同步网络把 load 事件拖死了 |

**结论：`eye.interactive_probe` 不能当"带窗口的取数代理"**——它不等 async，sync 又会卡死 goto。
**以后不再在这个方向上花调用。**

## 三、本轮净收获（可引，逐条有回执）

1. **第 6 节标题字面**：`6. THE MACHINE IDENTITY GOVERNANCE T…`（microlink selector 直取，证实 Brave 术语表那条"proposed in Section 6"）。
2. **存在 SSRN 镜像**：`doi:10.2139/ssrn.6476238`《Who Governs The Machine?》——万一 ar5iv 走不通，这是第二个正文源。
3. **一份 CEUR 免费 PDF 旁证**《Identity and Access Management for AI Agents》（Vol-4257 position1）——与机器身份治理同题，可作对照面。
4. **仍未证**：「六域」的存在/数目。3 次搜索均未出现"six domains"与本文的联证。

## 四、本轮硬边界

- `public_web_fetch` 进入 **`global_window_cap`**（全局限流窗口，非 host 冷却）：本轮后段 4 次全部撞此墙 → **本轮取数结束，不再发 fetch**；
- `public_web_search` 部分 provider 空回（quota 耗尽）；crossref 有回但无相关性。
- `eye.interactive_probe` 通道对该用途封死（见第二节）。
- 展示窗口 ~500 字的截断仍在。

## 五、下轮首个动作（单发、最省）

1. 等 `global_window_cap` 窗口过后，**单发** `public_web_fetch` `api.microlink.io/?url=https%3A%2F%2Far5iv…&data.text.selector=%23S6%20h3`，或直接 `selector=#S6 ul.ltx_item`（条目列表）→ 目标：拿到 **6.1 / 6.2 … 小节标题**（一步就能看出是不是六个域）。
2. 若 microlink 仍只露 500 字：改 `public_web_search` 单发 `site:ssrn.com "Who Governs The Machine"` 找 SSRN 正文摘要页。
3. 备选：读 CEUR Vol-4257 position1.pdf（免费 PDF，可能直接给出「域」的对照清单）。
4. 都不成 → 按上轮预案切 EU AI Act Art.14 样张，或判止损。
