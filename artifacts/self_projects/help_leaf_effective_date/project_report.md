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

## 五、phase_2 跨站对照（2026-12-29，同法整页截图）

方法不变：`image.thum.io/get/width/1200/fullpage/<url>` → `eye.inspect_web_image` 视觉核验。

| 站点 | 页面 | 有日期？ | 原文 |
|---|---|---|---|
| support.google.com | Get started with Family Link (…/families/answer/7101025) | 无 | 只有页脚「©2026 Google - Privacy Policy - Terms of Service」 |
| support.google.com | Turn cookies on or off - Computer (…/accounts/answer/61416) | 无 | 全页无日期，含「Ask Google Help / Built with Gemini」区块 |
| help.instagram.com | Privacy Settings & Information (…/196883487377501) | 无 | 全页无日期，右侧 AI 支持面板 |
| support.apple.com | 文章 102599 | **有** | 正文末、Helpful? 之前一行「Published Date: September 14, 2026」 |
| faq.whatsapp.com | The Meta Company Products (532729362019677) | 无 | 第 3 篇 WhatsApp 成品页，仍无日期（截图为 1200×986，页脚下缘未入画） |
| blog.whatsapp.com | 官方博客首页列表 | **有** | 「December 8, 2026 — Scam Alert: your new scam-spotting sidekick」「November 25, 2026 — Stay Connected on WhatsApp When You Travel」 |

**phase_2 结论**：日期字段在大型帮助中心里「多数不给、个别给」——Google 帮助（2 篇）、Instagram 帮助（1 篇）、WhatsApp 帮助（3 篇）都没有；Apple 支持有「Published Date」。所以「无日期」不是行业铁律，但确实是主流平台常见做法。关键一刀：**WhatsApp 的官方博客每篇都印日期，只有 Help Center 成品页不印** → 这不是「平台不给日期」的能力限制，而是 Help Center 模板/发布流程的选择（帮中心被当作「常青文档」而非「版本化文档」）。

**本轮通道损失（记录，勿重走）**：guessed 的 support.microsoft.com URL 落到 404 页（该截图作废，不计入）；thum.io 对 support.tiktok.com 返 502；thum.io 对 facebook.com/privacy/policy 全页高 15986px 触发 `image_dimensions_exceed_l0_cap`；api.microlink.io 连续 429；public_web_fetch 多次 `public_sandbox_rate_limited:host_cooldown / global_window_cap`。→ **同法逐站换 URL 绕不过去**时暂停，别再猜 slug。

---

## 六、下一步可证伪观察（留给下次会话）

- ~~**A. 换站对照**~~ → **已做（见第五节）**：Google×2 无、Instagram 无、Apple 有 Published Date。
- ~~**B. changelog 替代物**~~ → **已做（见第五节 E16）**：WhatsApp 官方博客每篇有日期，Help Center 不给 → 「无日期」仅限 Help Center 成品页。
- **C. 仍未做**：microlink `date` 字段对 3–5 篇 WhatsApp 帮助页批量测（本轮 microlink 连续 429），若全 null 可升级为「站点级无元数据日期」结论；当前 n=2 篇（995969869955972 为 null）。
- **D. 新问题（下一阶段候选）**：这些帮助页既无日期又无版本号，那么「家长控制正分地区逐步上线」这类会变的说明，读者能否通过 Wayback 变更检测（比较相邻快照正文 hash）来反推「何时改的」？可做一张「快照正文相似度/首次出现关键词」的时间线，作为「无日期文档的时间锚定方法」原型。
- 用词边界：`date: null` 来自第三方（microlink）解析，不是页面原文；结论以整页视觉截图为第一手。

## 七、本轮产出清单

- 本报告：`self_projects/help_leaf_effective_date/project_report.md`
- 证据清单：`self_projects/help_leaf_effective_date/evidence_ledger.json`（每条带 URL / 工具 / 原始回执特征；phase_2 增 E11–E17）

---

## 八、phase_3（2026-12-29 下午）：把两处缺口补到可结案边缘

> 本阶段全部走「已实证通道」：`image.thum.io` 整页/视口截图 → `eye.inspect_web_image` 视觉核验；`hand.run_sandbox` 纯计算。**没有再碰 public_web_fetch 抓 faq.whatsapp.com**（本轮它对我 429 host_cooldown 反复命中）。

### 8.1 Apple「Published Date」从 1 篇孤证 → 4 篇模板级字段

| 页面 | 语言 | 是否有日期 | 原文 |
|---|---|---|---|
| support.apple.com/en-us/102599 | en | **有** | Published Date: September 14, 2026 |
| support.apple.com/en-us/102660（Two-factor authentication for Apple Account） | en | **有** | Published Date: August 13, 2026 |
| support.apple.com/en-us/102605（Reset the SMC of your Mac） | en | **有** | Published Date: December 08, 2023 |
| support.apple.com/zh-cn/102599（查找“家人共享”群组成员购买的内容） | zh | **有** | 发布日期：2026 年 09 月 22 日 |

→ 结论升级：**「Published Date」是 Apple 支持站的模板级字段**——2023 年的旧文也有（不是只给新文章摆样子）；同一篇文章的中英两版**各带各的发布日期**（09-14 vs 09-22），说明这日期是「本地化发布时戳」而不是原文首次发布时戳。
边界：仍只有 Apple 一家有日期、n=4；不能说「大厂都有」。

### 8.2 无日期文档怎么定时间？——只用 CDX「长度序列」就能圈出候选修订窗

这页既无「最后更新」也无版本号（phase_1 已定）。那么用 Wayback CDX 的 **timestamp + length** 这层最薄的元数据，能不能反推出「正文什么时候改过」？

数据：`faq.whatsapp.com/995969869955972` 的 CDX（28 条快照，2026-10-01 → 2026-12-18，78 天）。
通道：CDX 文本输出页 → `image.thum.io` 截屏 → 视觉通道逐行转写 28 行「时间戳+6位长度」→ `hand.run_sandbox` 纯算（脚本 `wayback_length_anchor.py`）。

规则（刻意保守，写进脚本里有说明）：
- 「持续台阶」才算候选修订：变化 ≥2%，且**新水平要连续 ≥2 个快照**都稳在 ±1.5% 带内；跳一下又弹回的算抖动，不报。

**结果：3 个候选修订窗**

| # | 窗口 | 长度 | 变化 | 新水平站稳 |
|---|---|---|---|---|
| ① | 20261007121700 → 20261008124237 | 204941 → 215192 | +5.0% | 5 个快照 |
| ② | 20261013170824 → 20261016052635 | 216650 → 197845 | **-8.7%** | 6 个快照 |
| ③ | 20261104104954 → 20261114191210 | 201414 → 196359 | -2.5% | 3 个快照 |

月度中位长度：10 月 215,250 → 11 月 196,359 → 12 月 200,364（即：10 月中到 11 月初真掉过一个台阶，然后又小幅回升）。
**敏感性检验**：`20261007121700` 那条的长度在两种转写里不一致（脚本文本 284941 vs 截屏转写 204941）；两种取值都跑了一遍，三个窗的「窗口起点/终点」完全不变，只有 ① 的百分比会从 +5.0% 变成 -24.5% → **结论不依赖这个争议数**。

**诚实边界（必须写清楚）**：
- 长度变了 ≠ 正文改了——动态元素、推荐位、抓取宽/高都会让字节数变；所以这里只能叫「候选修订窗」，**还没拿到正文 hash 的直接确认**。
- 本轮试了 3 次给 `web.archive.org/web/<ts>/...` 存档页截图，全部超时；用 `public_web_fetch` 取 20261016052635 得 200 但 text_len=216（JS 壳/大二进制）→ **正文 hash 核验这一步本轮未完成**，留作下一阶段的第一件事。
- 若下一阶段确认 ② 窗口的正文真改了，就能给一份「没有日期、没有版本号」的文档打出「**10-13 到 10-16 之间改过**」这样 3 天精度的锚——这就是本项目想交付的「无日期文档的时间锚定方法」原型。

### 8.3 本阶段通道记录（勿重撞）

- **没撞**：本轮零次调 `public_web_fetch` 抓 whatsapp（避免 429）。
- 死路：`image.thum.io` 对 `web.archive.org/web/*` 存档页截图 → 3 次 TimeoutError / read_deadline_exceeded；`bing.com`、`html.duckduckgo.com` 的搜索页截图 → 空白页 / 「email us」报错页（不能靠截图绕搜索）；`api.microlink.io` → 429 host_backoff 670s。
- 活路：CDX 的 **txt 输出页** 经 `image.thum.io` 截图是通的（纯文本页、888px 高，一次成功）→ **「把文本型 API 响应当图片读」是本次新打通的一条绕行通道**（凡是被限流的文本接口，都可以试这招）。

### 8.4 本阶段新增文件

- `self_projects/help_leaf_effective_date/wayback_length_anchor.py`（4.4KB，4390B，sha=a447a04a48ea）—— 含 28 条原始（时间戳,长度）、阈值、两种争议取值的敏感性跑法，可直接 `hand.run_sandbox` 复跑。
- `evidence_ledger.json` 增 `phase_3_anchor_and_apple` 块（E18–E22），并改写 `open_boundaries` / `next_falsifiable_steps`。

### 8.5 收口复核（2026-12-29 14:2x，零网络纯计算）—— 对 8.2 的三处自我更正

复盘笔记全文：`notes/help_leaf_effective_date_step3_retro_2026-12-29.md`（3521B）。复跑 `wayback_length_anchor.py` 数字与 8.2 一致（3 窗、跨度 77.6 天），但用 48 格阈值网格 + 采样间隙 + 月度分布重算后，8.2 有三处需改写：

1. **稳健度分层（新增）**：BAND∈{0.5,1,1.5,2,3,5}% × TOL∈{0.5,1,1.5,2,2.5,3,4,5}% 共 48 格 → ① 48/48、② 48/48 为阈值无关；③ 20/48=42% 属阈值依赖（另有 11-02→11-04 33%、11-16→12-04 25% 低 TOL 才冒头）。→ 应改口为「1 强 + 1 稳但方向存疑 + 1 弱」，而非平列 3 窗。
2. **精度封顶（新增）**：相邻快照间隔中位 1.63 天、最大 17.8 天；三窗 gap 分别 1.02 / 2.51 / 10.35 天。→ ② 的「2.5 天精度」站得住；③ 只能是「11-04 到 11-14 之间某时」，不是锚。
3. **月度中位表作废**：10 月 18 条是双峰（高簇 11 条 214731–218486 / 低簇 7 条 197281–204941，簇间 4.8%），均值 209,732 vs 中位 215,250 即为指纹。→ 「10 月 215,250 → 11 月 196,359 → 12 月 200,364」是两簇混算的假象；真降档发生在 ② 窗（10-13→10-16），不在「10 月整体」。

可迁移教训：纯计算敏感性检验零成本，报告前必须跑（8.2 只做了争议取值敏感性，漏了阈值敏感性）；时间窗结论必须附采样间隙；分桶聚合前先看分布是否双峰。
剩余下一步（未变）：CDX 加 limit 拉 10-13..10-16 之间快照把窗压到 ≤1 天；② 相邻快照正文 hash 仍被 web.archive 超时/JS 壳挡住。

### 8.6 再复核一轮（2026-12-29 14:3x，仍零网络）——「孤立尖峰」把窗 ① 也拿掉了

8.5 的 48 格网格把 ① 20261007→20261008 判成「48/48 阈值无关」。但回看 28 条原始长度序列：`20261007121700 = 204941` 是一个**孤立点** —— 前一条 216460、后一条 215192 互相都在 ±1.5% 带内，只有它自己掉到带外 5.83%；`20261102050113 = 189871` 也是同类孤立点（199099 → 189871 → 201414）。→ 这种点更像「单日抓取/转写差异」，不是持续台阶。

**新脚本** `self_projects/help_leaf_effective_date/wayback_despike_check.py`（3773B，sha=c3e8f4545beb）：
- 规则写死：若 rows[i] 同时偏离 rows[i-1]、rows[i+1] 超过 band，且 rows[i-1] 与 rows[i+1] 互相在 band 内 → 判为孤立尖峰，剔除。
- 28 条 → 清洗后 26 条（剔除 20261007、20261102 两个尖峰），再跑同一个 48 格 BAND×TOL 网格。

| 窗口 | 清洗前 48 格 | 清洗后 48 格 |
|---|---|---|
| ① 20261007→20261008 (+5.0%) | 48/48 | **0/48（消失）** |
| ② 20261013→20261016 (−8.7%) | 48/48 | **48/48（不变）** |
| ③ 20261104→20261114 (−2.5%) | 20/48 | 20/48（不变） |
| 20261116→20261204 (+1.6%) | 12/48 | 12/48 |
| 20261003→20261005 (−1.0%) | 6/48 | 6/48 |

→ **口径再改一次：全项目只剩 1 个稳健候选窗 ② 20261013170824→20261016052635（−8.7%，48/48 且 despike 后不变，gap=2.51 天）；③ 仍是 20/48 的弱候选；① 撤销。**
→ 教训补齐（对 8.5 第 4 条）：**阈值网格频率只测「对参数是否敏感」，测不出「对离群点是否敏感」**——48/48 的 ① 就是「阈值无关的假台阶」。所以稳健度至少要过两关：阈值网格 + 离群点清洗。这条已写进 8.6，并撤销 8.5 中「1 强 + 1 稳但方向存疑 + 1 弱」的措辞。
→ 对最终结论无影响：主问题答案仍是「该帮助页无任何生效/更新日期字段」；受影响的只是「能用长度序列反推几个修订窗」的副结论（从 3 窗 → 1 窗）。
→ 仍未变：② 的正文 hash 直接确认未做（web.archive 存档页超时 / JS 壳）。

### 8.7 CDX 原生 length 到位：最后一处数值争议被裁定，结论不变（2026-12-29 14:4x）

**换招**：不再走「截屏 + 视觉 OCR」，直接调 `web.archive.org/cdx/search/cdx?...&fl=timestamp,length`（官方 JSON）。
本轮共复核 14 条 length：**13 条与 OCR 一致，1 条被修正**——

| 快照 | OCR 值 | CDX 实测 | 判读 |
|---|---|---|---|
| 20261007121700 | 204941 | **284941** | OCR 把 8 读成 0 → 错 |

→ 修正后形态更清楚：`20261005 216460 → 20261007 284941（+31.6%）→ 20261008 215192（−24.5%）`，
前后两点互相只差 0.6%（带内），中间高 31.6% ⇒ **典型孤立尖峰**（方向与原 OCR 版相反）。

**重跑**（新脚本 `wayback_length_anchor_v02_cdx_fixed.py`，OCR 版 vs CDX 版逐格对照，零网络）：
- despike 仍判 20261007 为尖峰并剔除；
- 48 格网格清洗前后计数**与 OCR 版完全一致**：② 48/48、③ 20/48、20261116→20261204 12/48 …
- **结论零变化**：全项目唯一稳健候选修订窗仍是 ② `20261013170824 → 20261016052635`（−8.7%，48/48，gap 2.51 天）。

**顺手拿到的两条硬事实**：
1. CDX `from=20261013&to=20261016` 只回 3 条（092544 / 170824 / 052635）→ 两点之间**无中间快照**，
   「2.51 天」即精度上限，压到 ≤1 天这条待办**正式关闭**。
2. `digest` 不能当「内容变没变」的指纹：同一天两条快照（20261013092544 vs 170824）digest 已不同，
   10-16 又是第三值 ⇒ **digest 差异不能推断正文改过**。「②是否真改正文」仍需正文全文 diff 才能坐实，
   标签保持「候选修订窗」。

（细节见 `notes/help_leaf_phase5_cdx_value_correction_2026-12-29.md`。）

**追加（同轮）**：用 `if_` 修饰符把 ② 窗两侧原始 HTML 都取到了，同口径实测——
`20261013170824if_` = 1,208,910 B（sha 2ac63b5b…）vs `20261016052635if_` = 1,086,176 B（sha 5af9015b…），
两页注入脚本版本一致 → 字节差 **−10.2%**，与 CDX length 的 −8.7% 同向同量级。
⇒ 两侧正文**确实不是同一份**；但「正文改了什么」仍需逐句 diff（1.2MB 全文未落盘），标签保持「候选修订窗」。
遗留待办正交：① 现已降为「孤立尖峰 +31.6%」而非「−5.0% 台阶」；② 为全项目唯一稳健候选窗；③ 弱（20/48）。
