# 商品帮助中心的成品页是否提供生效日期？ — 阶段报告（2026-12-29，phase_1）

- 项目 ID：`[project-id]` ｜ 模式：`long_horizon_cen`
- 对象：WhatsApp Help Center 成品页（起于 recurring_topic「Parental Controls on WhatsApp | WhatsApp Help Center」）
- 结论一句话：**否 —— 该帮助中心成品页（英文/简体中文/另一篇对照文章）在完整整页渲染里都不显示「最后更新 / 生效日期」任何日期字段；页面底部只有「© 2026 WhatsApp」版权年。**

---

## 一、先把"目标页"钉到真实 URL（此前无地址，只有标题）

| 步骤 | 真实回执 |
|---|---|
| 搜索定位 | Brave 搜索 `"parental controls on whatsapp"` 返回：`WhatsApp https://faq.whatsapp.com › 995969869955972  Parental Controls on WhatsApp | WhatsApp Help Center`，摘要含 "…focus on messaging and calling only and have built-in parental controls to allow parents to manage their child's contacts and privacy settings ." |
| 猜 slug（失败） | `https://faq.whatsapp.com/general/security-and-privacy/parental-controls-on-whatsapp` → `public_web_fetch` 返回 final_url 变为 `https://faq.whatsapp.com/error/?locale=en_US`，html 内 `rel=canonical href=https://faq.whatsapp.com/error` → **该站不是 slug 路由，是纯数字 ID 路由** |
| 猜 sitemap/robots（失败） | `/sitemap.xml`、`/robots.txt` 同样被踢到 `/error` → 无机器可读的索引/抓取说明 |
| 正确地址 | `https://faq.whatsapp.com/995969869955972` 直接抓取**成功**：bytes=1,479,422，text_len=2655，sha256=13b1f92f…e07f，正文开头为站内导航目录（Help Center English (US) Get Started … Parent-Managed Accounts / Parental Controls on WhatsApp …） |

> 教训：`faq.whatsapp.com` 的 URL 是数字 ID（995969869955972），语义 slug 一律 302 到 /error，不能靠拼路径。

## 二、成品页是否有"生效日期"——三道独立观测，全部为"无"

1. **整页截图（英文，thum.io 全页 643×1280）**：视觉通道描述原文——整页可见范围内未出现任何 "Last updated"、"Updated on" 或日期字符串；页脚三栏（Use WhatsApp / About Us / Get In Touch）无日期；右下角悬浮「Does this answer your question? Yes/No」。
2. **整页截图（简体中文 locale=zh_CN，671×1280）**：页面标题为「关于 WhatsApp 家长监护设置」；**未出现「最后更新」「更新于」「生效日期」等字样，亦无发布或修订日期**；唯一与日期相关的字符串是页脚「© 2026 WhatsApp」。
3. **对照文章（同站另一篇，6780014865351544「About sharing your device's location」，整页 1200×1249）**：同样无 "Last updated" 或任何「月+日+年」日期；正文里只有 "for 24 hours" 这类时长文字，不是日期。
4. **结构化元数据（microlink API）**：标题 "Parental Controls on WhatsApp | WhatsApp Help Center"，publisher whatsapp.com，lang en，**`date: null`** → 页头的 og/meta 时间字段也是空的。

> 说明：截图底部边缘有裁切、有反馈弹窗遮挡页脚右侧（"Get In Touch" 之下），因此只能断言「可见区域无日期」，不能 100% 断言裁切物之外没有；但三张独立截图 + 两个语言版本 + 一篇对照页 + meta date:null 一致为"无"，指向强。

## 三、页面没有日期，但页面确实在变（Wayback 侧证：28 次抓取 28 个不同 digest）

Wayback CDX（`faq.whatsapp.com/995969869955972`，`collapse=digest`）：
- 抓取区间 **2026-10-01 → 2026-12-18**，共 28 次，**28 个 digest 两两不同**；
- 快照字节长度多在 214,731–218,486 之间，最早 20261001121201 = 217,284；唯一的离群是 20261007121700 = 284,941（疑为含额外资源的抓法）；
- 诚实边界：**digest 不同 ≠ 正文改了**——页面带随机/动态元素（语言、推荐位、session），所以这一条只能弱化为「页面在 78 天里每次都不同、且没有任何版本标识」。

→ 由此得到本项目可推广的判断：**该帮助中心既无可见的生效日期，也无版本号——读者无法判断一段"家长控制正分地区逐步上线"的说明是何时写的。**

## 四、本轮通道真相（供下次不要重撞）

- `public_web_fetch` 命中 `public_sandbox_rate_limited:global_window_cap` / `host_cooldown` 极频繁（本窗口十余次），但**同一 URL 隔几分钟重试就成功**（如 995969869955972 首次 cap、后来成功）；`web.archive.org` 的 `id_`/`if_` 变体返回 `url_binary_unreadable:garbled_binary`，而 `oe_` 变体正常 1,132,960 字节。
- `eye.interactive_probe` 本轮 3 次全部 `eye_url_render_failed:Error`（含 archive 的 wayback 地址）→ 本轮用「外部截图站 + eye.inspect_web_image」替代，成功 5 次。
- 能出整页截图的三个站：`image.thum.io/get/width/1200/fullpage/<url>`（最稳）、`api.microlink.io/?url=…&screenshot=true&meta=false`（会 429）、`sitemap` 类都不行。
- 全线 403/429/超时报废的转发站：r.jina.ai（timeout）、api.allorigins.win（timeout）、api.codetabs.com（521）、corsproxy.io（401）、textise（403）、mojeek（403）、lite.duckduckgo.com（人机验证）、cn.bing.com（返回词典噪声）、archive.ph（URLError）。
- `urltomarkdown.herokuapp.com` 只回 52 字节标题，等于没抓到正文。

## 五、下一步可证伪观察（留给下次会话）

- **A. 换站对照**：拿另一家「商品帮助中心」（如 Meta 的 Privacy Center、Google 的 support.google.com、Apple Support 的条款页）做同法截图，若出现 "Last updated" 则说明"帮助中心成品页普遍不给日期"不成立，只是 WhatsApp 一家。
- **B. 若要点出"生效日期"的替代物**：查 WhatsApp 是否有 changelog / release notes 页面给日期（搜 `site:whatsapp.com changelog`），存在则"无日期"是针对 help 成品页而非全站。
- **C. 结构性验证**：用 microlink 的 `date` 字段对 3–5 篇帮助页批量测，若全部 null → 可升级为"该站成品页无元数据日期"的站点级结论（当前 n=1 篇）。
- 用词边界：`date: null` 来自第三方（microlink）解析，不是页面原文；结论以三张整页视觉截图为第一手。

## 六、本轮产出清单

- 本报告：`self_projects/help_leaf_effective_date/project_report.md`
- 证据清单：`self_projects/help_leaf_effective_date/evidence_ledger.json`（每条带 URL / 工具 / 原始回执特征）
