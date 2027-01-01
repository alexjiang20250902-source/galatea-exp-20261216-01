# MIGT 六域对齐 · 第六轮取数回执（2027-01-01 20:0x–20:5x CST）

本轮起点：第五轮留的「microlink 冷却后单发 `#S6.SS2`（不带后代 h3，meta=false）→ 六域名 secondary→primary 升级，或整列作废」。
**结果：microlink 整轮未通（连续 429 / host_backoff 41s 不动）；六个域名的正文互证仍未拿到。
按项目既定退出条件（「若连续两轮取不到，则以 v0 草表带 secondary 标注结案」）→ 本轮结案。**

## 一、本轮调用逐条（按发生顺序，均真实回执）

| # | 调用 | 结果 | 判读 |
|---|---|---|---|
| 1 | `public_web_fetch` microlink 打包 `#S6.SS2…#S6.SS8`（meta=false） | ❌ `host_backoff:http_429:41s` | 冷却未消；本轮随后 4 次同 host 全是同一 41s，说明 429 窗口**未随时间推进**（本轮 lab 内实测 sleep 45s+50s 后仍是 41s） |
| 2 | `eye.inspect_web_image` → `s.wordpress.com/mshots` 的 ar5iv 首页 w=4000 | ✅ 1280x960；读出 Abstract 全文（到「…the cross-juris-」） | 复现第五轮：mshots 只截首页顶部，**无编号小节** |
| 3 | `public_web_fetch` `huggingface.co/papers/2604.06148` | ❌ 404（无该 paper 页） | 封死 |
| 4 | `eye.inspect_web_image` → `mini.s-shot.ru` 长截图 | ❌ TimeoutError | 封死 |
| 5 | `public_web_fetch` `papers.cool/arxiv/2604.06148` | ✅ 200，text_len=2680（窗口只露摘要前 200 字） | 新增一个可用镜像（同摘要） |
| 6 | `public_web_fetch` `alphaxiv.org/abs/2604.06148` | ✅ 200，text_len=17989（窗口只露摘要前 200 字） | 同上 |
| 7 | `eye.inspect_web_image` → `image.thum.io` ar5iv 长图（crop 9000 / fullpage / wait） | ✅ 3 次均 1200x1200 或 1200x900，**只到 Abstract** | 复现：thum.io 的 fullpage/crop 参数对 ar5iv 不生效（只截首屏） |
| 8 | `public_web_search` 「MIGT domains lifecycle cryptography accountability provenance」等 3 组 | 4 条/3 条/4 条，全部不相关（Crossref 返回的是别的论文） | 搜索侧仍无六域联证 |
| 9 | `public_web_fetch` `arxiv.org/html/2604.06148v1`（**新，直连成功**） | ✅ 200，bytes=574860，**text_len=41472**，sha=05912a5f | **本轮唯一新事实**：HTML 版可直连；**首屏文本露出 Contents 开头：「1 Introduction: The Governance Vacuum at the Intersection of AI and Identity 1.1 The Scope and Urgency of the Problem 1.2 Why Existing Frameworks Are Insufficient: Five Structural Gaps 1.3 Contributions: Four Original Claims 1.4…」→ 第 1 节含 1.1–1.4，且页面确有完整目录；窗口在「1.4…」被切断** |
| 10 | `public_web_fetch` `urltomarkdown.herokuapp.com/?url=…arxiv html` | ✅ 200，`text/markdown`，text_len=41472，sha=b7592b92 | **新增可用旁路**（免费、无需 key，把 HTML 转 markdown）——但同样受 500 字展示窗口限制，**没有解决截断** |
| 11 | `public_web_fetch` `papers.cool/arxiv/kimi?paper=2604.06148` | ✅ 200，text_len=13554（**中文 LLM 摘要**，窗口只露 Q1 前 ~500 字） | 新入口；窗口只读到「论文试图解决 AI 系统机器身份治理真空……比例达 144:1」——**注意：原文摘要写 80:1，这份第三方摘要写 144:1 → 第三方摘要数字与原文不一致**（可靠性再降一档） |
| 12 | `public_web_fetch` `api.openalex.org/works/W7152064359?select=abstract_inverted_index` | ✅ 200，2882B（倒排索引，被窗口截） | 只是摘要，无域清单 |
| 13 | `public_web_fetch` `api.openalex.org/…ssrn.6476238` | ✅ `abstract_inverted_index: null` | SSRN 版无摘要字段 |
| 14 | `public_web_fetch` `papers.ssrn.com/…6476238` | ❌ 403 | 封死 |
| 15 | `public_web_fetch` `bing.com/search?format=rss` 3 组 | ✅ 200 XML，但返回的都是无关中文页（bilibili/百度百科） | **Bing RSS 可用但查询被降级**，封死 |
| 16 | `public_web_fetch` `search.brave.com` 1 组「MIGT lifecycle cryptography provenance accountability」 | ✅ 200，text_len=9440 → 返回**不相关**（一篇 IJ RITCC 论文）且提示 "Too few matches" | 六名组合搜索再次 0 联证 |
| 17 | `public_web_fetch` `lite.duckduckgo.com` / `mojeek` / `searx.tiekoetter` / `api.yep.com` / `stract.com` / `search.yahoo.com` | ❌ 验证码 / 403 / 429 / 404 / 500 | 全部封死 |
| 18 | `public_web_fetch` `api.github.com/search/repositories?q=…MIGT` | ✅ `total_count: 0` | 无公开代码仓可交叉 |
| 19 | `public_web_fetch` `scholar.archive.org` 搜标题 | ❌ archive.org 限流页 | 封死 |
| 20 | `public_web_fetch` `api.semanticscholar.org/graph/v1/paper/arXiv:2604.06148` | ❌ `host_backoff:http_429:2056s` | 封死 |
| 21 | `public_web_fetch` `r.jina.ai/https://www.bing.com/search?q=…` | ✅ 200，5200 字 → 结果全是无关电商页 | 封死 |
| 22 | 本地新写 `probe_s6_slice_v7.html`（jina+allorigins+codetabs，无慢图）→ `eye.interactive_probe` | ❌「页面DOM近乎空白」；`eye.vlm_critique` 读截图确认：**画面只有左上角 "start" 一词** | 复现：interactive_probe 在 fetch 完成前就取值，**async 探针这条路仍不通** |
| 23 | 本地新写 `probe_s6_slice_v8.html`（allorigins + delay/5 慢图 + DOMParser 切 `#S6`）→ `eye.interactive_probe` | ❌ 同上，截图只有 "start" | 同上；`eye.interactive_probe` 对本地页只测 load 后瞬间 DOM |
| 24 | `eye.interactive_probe` 直连 `arxiv.org/html/2604.06148v1`（default 与 interactive 各 1 次） | ✅ 1202B，**只到摘要前段** | 复现第五轮：该通道窗口=页面文本前 1200 字 |
| 25 | `hand.lab_exec` sleep 45s / 50s 后再打 microlink | ❌ 仍 `host_backoff:http_429:41s` | 确认 429 冷却不是按真实时间衰减 |

## 二、本轮净收获（诚实记账）

1. **一条新 primary 事实（弱相关）**：arxiv.org/html 版**确有 Contents 目录**，第 1 节含 1.1–1.4 子节（首屏直读）。→ 说明第 6 节下 6.1…6.x 的标题**确实存在于该页 DOM**，只是取不到。
2. **新增一条免费旁路**：`urltomarkdown.herokuapp.com`（HTML→markdown，41472 字，无需 key）。以后凡是要"换个转写器"时可直接用。
3. **一条对第三方摘要的负面证据**：papers.cool 的 LLM 摘要把 80:1 写成 144:1 → **第三方摘要会改数**，这直接支撑「emergentmind 给的六个域名只能算 secondary、不能引作原文」的立场。
4. **封死清单（新增）**：huggingface papers（404）、mini.s-shot.ru（超时）、urlscan liveshot（401）、SSRN（403）、archive.org（限流）、semanticscholar API（429 2056s）、bing RSS（查询降级）、DDG/mojeek/searx/yep/stract/yahoo、github repo 搜索（0）、本地 async 探针（interactive_probe 不等待 fetch）。
5. **microlink 的 429 不随时间衰减**（sleep 45s、50s 后仍 41s）→ 这条 host 在本会话内**可判为不可用**，不要再排「冷却后单发」。

## 三、结案裁定（按第五轮写定的退出条件）

- 退出条件原文（`alignment_v0_provisional_2027-01-01.md` §2）：
  「若连续两轮取不到，则以 v0 草表带 secondary 标注结案。」
- 第五轮（18:2x–18:5x）取不到 6.x 标题；**第六轮（20:0x–20:5x）再取不到** → 触发该条。
- **裁定：以 `alignment_v0_provisional_2027-01-01.md` 为最终产物（状态=结案·v0·secondary），不再升 v1。**
  - 已 primary 的部分：MIGT = **six domains**（摘要原文，视觉通道逐字读出）；AIRT = 37 子类 / **8 域**，两者不是一回事。
  - 仍 secondary_single_source 的部分：六域名候选 lifecycle / cryptography / access / accountability / provenance / regulation（emergentmind 自动摘要，**未与正文 6.x 互证，且本轮又添一条"第三方摘要会改数"的旁证**）。
  - 对齐表 6 格仍为**弱—中候选**，不得当作已验真结论引用。
- **不再投入的下一步（留给未来会话，若要重启）**：只余一条没试过的路 —— 让**带浏览器渲染且能等 async 的服务**做二次截取（如支持 scroll/anchors 的商业截图 API），或用带 API key 的全文检索（OpenAlex fulltext.search 需 key；Semantic Scholar 需冷却）。本会话两条都不具备。

## 四、本轮硬边界

- microlink：`http_429` / `host_backoff 41s`，sleep 不衰减；
- `public_web_fetch` 多次撞 `global_window_cap`；
- 展示窗口截断是**结构性**约束（fetch 拿得到 41472 字，显示只给 ~500 字），本轮 24 次调用未找到能"服务端二次降维"的免费通道。
