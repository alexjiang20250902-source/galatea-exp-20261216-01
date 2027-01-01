# MIGT 六域对齐 · 第五轮取数回执（2027-01-01 18:2x–18:5x CST）

本轮起点：第四轮留的「microlink 单发 `#S6.SS2`（不带后代 h3）」。
**本轮首次拿到「六域」的存在与数量（论文摘要原文），并拿到一份第三方摘要给出的六个域名候选；但六个域名仍是单源（第三方自动摘要），未与论文正文逐字互证。**

## 一、本轮突破点：把「展示窗口」换成「截图通道」

前四轮的死结是：`public_web_fetch` 拿到 4 万字全文，但**展示窗口只露开头 ~500 字**。
本轮换招——用**公开网页截图服务**（`image.thum.io` / `s.wordpress.com/mshots`）渲染 ar5iv 首页，再交给 `eye.inspect_web_image` 读图。
→ **成功**：截图里能读到论文首页 Abstract 的第二段，正是前四轮一直够不到的那一段。

## 二、本轮调用逐条（按发生顺序）

| # | 调用 | 结果 | 判读 |
|---|---|---|---|
| 1 | `public_web_fetch` microlink 打包 5 个 selector（`#S6.SS2`…`#S6.SS6`，meta=false） | ❌ `proxy_http_error:429` | 上轮 host 冷却未消（本轮 429 带 backoff） |
| 2 | `public_web_search` "2604.06148 … review domains"（openalex） | 3 条不相关 | 无新证 |
| 3 | `public_web_fetch` emergentmind.com/papers/2604.06148 | ✅ 200，text_len=19487 | 只露页头 + 标题（窗口截断） |
| 4 | `public_web_fetch` papers.cool/arxiv/2604.06148 | ✅ 200，text_len=2680 | 只露标题 + 摘要开头 |
| 5 | `public_web_fetch` api.semanticscholar graph | ❌ `global_window_cap` | 全局限流 |
| 6 | `public_web_fetch` papers.cool?kimi / arxiv.org/html/…v1 | ❌ `host_cooldown` / `global_window_cap` | — |
| 7 | `public_web_fetch` themoonlight.io 评述页 / arxiv.org/abs | ❌ `global_window_cap` ×2 | — |
| 8 | `public_web_search` ×4（"six domains" / Kurtz Krawiecka domains table 等） | 不相关或 `no_results_found` | 搜索侧仍无「六域」联证 |
| 9 | `eye.inspect_web_image` thum.io crop1600 | 加载占位图（灰圈 thum.io） | 截图服务要等渲染，`wait/` 参数必带 |
| 10 | `eye.inspect_web_image` thum.io crop2400/**wait/12**/…ar5iv…**#S6** | 画面是 ar5iv 错误页：**"No document for 2604.06148#S6"** | **新边界**：ar5iv 的 URL 带 `#S6` 片段会被判成不存在的文档（片段不进 HTTP 请求） |
| 11 | `eye.inspect_web_image` s.wordpress.com/mshots/v1/…ar5iv… | "Generating Preview…" 占位图 | 首次要等生成 |
| 12 | `eye.inspect_web_image` microlink screenshot 元素图 | ❌ `host_backoff:http_429:465s` | microlink 全线冷却 |
| 13 | `eye.inspect_web_image` thum.io → emergentmind / themoonlight | 占位图 | — |
| 14 | `eye.interactive_probe` ar5iv（#S6） | ✅ 但仍是固定 1202B 截断（摘要首段） | 与第一轮同，**不再用作取数代理** |
| 15 | `public_web_fetch` arxivlens / `sandbox_tool` | `global_window_cap` / 0 条线索 | — |
| 16 | `eye.inspect_web_image` **s.wordpress.com mshots w=1400** | ✅ **论文首页截图可读**（标题、作者、日期、Abstract 首段） | **通道打通** |
| 17 | 同 host mshots 带 `#S6` / 带 `h=4000` | 占位图 / 仍是首页 1280×960 | mshots 只截首页顶部、忽略片段、忽略 h 参数 |
| 18 | **mshots w=2400 复读** | ✅ **逐字引文（见第三节）** | **本轮最硬的一条** |
| 19 | thum.io crop/3000 wait20 / fullpage / alphaxiv / papers.cool | TimeoutError ×2、read_deadline_exceeded ×2 | 长页面/整页截图会超时 |
| 20 | urlscan.io liveshot | ❌ 401 | 死路 |
| 21 | docs.google.com viewer 取 PDF 页图 | ❌ `unsupported_media_mime:text/html` | 返回的是 HTML 壳，不是图 |
| 22 | **`public_web_fetch` `r.jina.ai/https://www.emergentmind.com/papers/2604.06148`** | ✅ **text_len=17105，窗口首段即要点列表** | **本轮第二条硬回执（见第三节）** |
| 23 | r.jina.ai 再发 themoonlight / arxivlens | ❌ `host_cooldown`（一次成功即冷却，第 4 次复现） | — |
| 24 | md.dhr.wtf / urltomarkdown 转 md | ❌ `global_window_cap` | — |
| 25 | thum.io → emergentmind（wait15） | 截图只有 Abstract 框，Summary 在折叠线下 | — |
| 26 | `eye.interactive_probe` emergentmind | 1202B 截断，只到 Abstract 首段 | — |

## 三、本轮两条可引的新事实（逐条挂回执）

### 事实 A（论文摘要原文，视觉通道逐字读出，两个独立截图服务互证）
> "First, it proposes the AI-Identity Risk Taxonomy (AIRT), a comprehensive enumeration of risks arising specifically at the intersection of AI systems and enterprise identity governance, comprising **37 risk sub-categories across eight domains** …"
> "Second, it introduces the Machine Identity Governance Taxonomy (MIGT), an integrated governance framework **organized across six domains** that simultaneously addresses the technical governance gap, the regulatory compliance gap, and the cross-jurisdictional coordination gap …"

回执：`eye.inspect_web_image` ← `s.wordpress.com/mshots`（w=2400 与 w=1400 两次读出同一句）；`image.thum.io` crop4000 亦读出同一段。
→ **「六域」这个前提，第一次在论文自己的文字里站住了：MIGT 是 six domains；AIRT 是 eight domains（37 子类）。两者不是一回事。**
→ 前四轮「六域未证」的判读，本轮**更新**为：六域存在、数目=6，**出处在摘要**（不是正文 6.x 小节）。

### 事实 B（第三方自动摘要给出的六个域名候选，**单源**）
`r.jina.ai` → emergentmind 页面，窗口首段要点列表逐字：
> "The paper introduces AIRT, a 37-subcategory taxonomy covering eight AI-identity risk domains, and **MIGT, a six-domain framework spanning lifecycle, cryptography, access, accountability, provenance, and regulation**. The framework recommends decentralized, cryptographically verifiable agent identities, zero standing privilege, ephemeral task-scoped c…"

→ 六个域名候选：**lifecycle / cryptography / access / accountability / provenance / regulation**。
→ **证据等级：secondary_single_source**（emergentmind 是 AI 生成摘要站，不是论文原文）。旁证：同一段后面提到 "cryptographically verifiable agent identities / zero standing privilege / ephemeral task-scoped credentials"，与 cryptography、access 两域语义吻合（弱旁证）。
→ **仍未与论文正文 6.x 小节标题逐字互证**；`public_web_search` 用六个名字的各种组合检索 **0 命中**（无第三方复述）。

## 四、本轮硬边界（新增，勿重撞）

- `image.thum.io`：必须带 `/wait/<秒>`，长页（crop≥3000 / fullpage）会 read_deadline_exceeded；**URL 带 `#S6` 片段会拿到 ar5iv 错误页**（"No document for …#S6"）；只截首页顶部，不能翻页。
- `s.wordpress.com/mshots`：只截 1280×960 的首页顶部；**w 参数有效**（w=2400 让摘要第二段可读）；带 `#` 片段或 `h=` 参数会落回占位图。
- `r.jina.ai`：**一次成功即 host 冷却**（本轮第 4 次复现）；成功那一次返回的是**整页 markdown 的前 ~300 字**（展示窗口）。
- `docs.google.com/viewer?a=bi` 返回 HTML 壳 → `unsupported_media_mime`；`urlscan.io/liveshot` 401；md.dhr.wtf / urltomarkdown 撞全局窗口。
- `eye.interactive_probe` 对 ar5iv / emergentmind 都只回 1202B —— 固定截断，不能当取数代理。
- 本轮 `public_web_fetch` 再次多次 `global_window_cap`；`public_web_search` 六名字组合 0 命中。

## 五、下一发（单发、最省）

1. 冷却后 **microlink 单发** `…ar5iv…&meta=false&data.a.selector=#S6.SS2&data.b.selector=#S6.SS3`（**不带后代 h3**）→ 若能读出 6.2/6.3 标题字面，即可与事实 B 的六域名互证；若标题是 "6.2 Lifecycle" 之类，则 **secondary → primary 升级完成**。
2. 备选互证：`r.jina.ai` 冷却后抓 `ar5iv` 全文（第一轮 text_len=41471）→ 但窗口仍只露开头，**不宜再赌**。
3. 备选：`public_web_search` 用英文域名逐个配对（如 `"provenance" "MIGT" domain`）——本轮已 0 命中，若再 0 命中即记「无第三方复述」。
4. 若 1 失败：**先落 v0 对齐表（带 secondary 标注）**，把「待互证」写进表头，不再空等。

## 六、本轮产出

- 本文件；
- `alignment_v0_provisional_2027-01-01.md`（**v0 对齐表，六域名标 secondary_single_source**）；
- `project_report.md` 追注（第五轮）。
