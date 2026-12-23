# Crossref `published-print` 粒度分布抽查 · 阶段性报告 v0.7

日期：2026-12-24（Asia/Shanghai）｜项目 [project-id]｜阶段：phase_2_sampling（第 6 轮，n=47）
（v0.7 新增 §八「offset=8 现代子集复测」：n 39 → 47，新增 8 条真实回执）
（v0.5：14:5x 补录 §六bis 通道日志，数据与 §五bis 不变）

## 一、要回答的问题（口径沿用 v0.1，未改）

Crossref 记录 `published-print` 的 `date-parts` 内层长度（精度）分布：年 `[[Y]]` / 月 `[[Y,M]]` / 日 `[[Y,M,D]]` / 空 `[[]]` / 字段缺失。
- 长度 1 → year；长度 2 → month；长度 3 → day；空内层 → none；字段不出现 → absent。
- 占位黑名单：`year<1000` 或 `(1900,1,1)/(1970,1,1)` → 剔除（本轮 0 命中）。
- 4 元素或非整数 → unclassified（分类器改版信号，本轮 0 命中）。

## 二、本轮新增硬回执（n: 7 → 23）

### 新打通的通道：`https://md.dhr.wtf/?url=<encoded Crossref API>`（文本抽取代理）

上一轮把代理类通道判死；本轮发现 **md.dhr.wtf 能原样返回 Crossref JSON**（`{"status":"ok","message-type":"work-list",...}`），
且**不像 r.jina.ai 那样在 ~500 字符处断行**（回执长度 376~377 字符，4 条 `date-parts` 完整可读）。
r.jina.ai 与 md.dhr.wtf **交替单发**可避开 `host_cooldown`（同一 host 连打即触发）。

| # | 调用 | 结果 | 读到的 4 条 date-parts |
|---|---|---|---|
| A | `r.jina.ai` ∶ prefix 10.1108 `select=published-print` `rows=4` | ✅ 505 字符 | [2006,4,1] [2019,11,21] [2024,5,24] [2001,2,1] → **与 v0.1 的 rows=30 前 4 条逐字一致**（默认序确定、可复现） |
| B | `md.dhr.wtf` ∶ prefix 10.1109 `rows=4` | ✅ 376 字符，total=6921072 | [2012,10] [2010,5] [2013,7] [2015,8] → **4/4 月精度** |
| C | `md.dhr.wtf` ∶ prefix 10.1016 `rows=4` | ✅ 376 字符，total=23780765 | [2003,6] [2018,3] [1991,2] [2015,2] → **4/4 月精度** |
| D | `r.jina.ai` ∶ prefix 10.1007 `rows=4` | ✅ 498 字符，total=15747801 | [2005,10] [2004,10] [2024,7] [1969,3] → **4/4 月精度** |
| E | `md.dhr.wtf` ∶ prefix 10.1080 `rows=4` | ✅ 377 字符，total=5181574 | [1978] [1944,11] [1984,4] [2005,2,15] → **混合：年1 + 月2 + 日1** |
| F | `api.microlink.io` 抓 Crossref | ✅ 但只回 page 元数据（title/description），**不含 JSON 正文** → 不适合读数，弃用 | — |
| G | `api.codetabs.com` / `everyorigin` / `allorigins` | ❌ 521 / 429 / `global_window_cap` | — |
| H | 直连 api.crossref.org 、 md.dhr.wtf 连打 | ❌ `host_cooldown`（累计 repeat 9） | — |

## 三、沙箱复算（`hand.run_sandbox granularity_histogram.py`，returncode=0）

> 注：本节为 v0.2 时点（n=23）读数，**已被 §五bis 的 n=31 读数取代**；保留供追溯。

n = 23 条已见原值（20 条代理首 4 条 + 3 条旧笔记 DOI）：

| 精度 | 条数 | 占比 |
|---|---|---|
| day | 7 | 30.4% |
| month | 15 | 65.2% |
| year | 1 | 4.3% |
| none / absent / blacklist / unclassified | 0 | 0% |

**按 DOI 前缀（出版社）分层**：

| prefix | 出版社 | n | day | month | year | day% |
|---|---|---|---|---|---|---|
| 10.1108 | Emerald | 5 | 5 | 0 | 0 | 100% |
| 10.1109 | IEEE | 5 | 0 | 5 | 0 | 0% |
| 10.1016 | Elsevier | 4 | 0 | 4 | 0 | 0% |
| 10.1007 | Springer | 4 | 0 | 4 | 0 | 0% |
| 10.1080 | Taylor & Francis | 4 | 1 | 2 | 1 | 25% |
| 10.1038 | Nature | 1 | 1 | 0 | 0 | 100% |
| **合计** | | **23** | **7** | **15** | **1** | — |

## 四、本轮结论（只写实证边界）

1. **核心发现：「粒度」不是全局常数，而是按出版社分层。** 同一 `select=published-print` 口径下，
   4 家出版社前缀（10.1109 / 10.1016 / 10.1007）首 4 条 **全部月精度**，2 家（10.1108 / 10.1038）**全部日精度**，
   day% 差可达 100 个百分点。→ v0.1 里「日精度是主流」的印象是**样本全来自 Emerald 一家**造成的选择偏倚；
   **跨前缀合并的直方图已被证伪为误导性**（合并值 day 30% / month 65% 无意义，因为它只是各出版社权重的加权）。
2. **首次观测到年精度**（10.1080：[1978]），**首次观测到同一前缀内混用三种精度**（10.1080：年/月/日各 1~2 条）
   → 「一个前缀只用一种粒度」的简单版本被证伪，需改为「出版社默认粒度 + 边缘例外」。
3. 1969 年 [1969,3] 落在黑名单外（year≥1000 且非 1970-01-01）→ 合法样本，保留。
4. `md.dhr.wtf` 文本代理是**本轮唯一无截断通道**（376 字符全 JSON）；r.jina.ai 有 500 字符窗但本轮也够用（rows=4）。
   两者必须**交替使用**，同 host 连打立刻 `host_cooldown`。**每次窗口约 2~4 发成功**，是当前硬瓶颈。
5. `api.microlink.io` 只回页面元数据不含 JSON 正文 → 不是读数通道（v0.1 里没试过，本轮试后弃）。
6. **样本仍非随机**：均为 `offset=0` 默认排序首 4 条（无 `sort=` 随机化）。默认序在 10.1108 上已验「rows=4 与 rows=30 前 4 条一致」→ 排序确定，故「每 prefix 取首 4 条」可复算、可复制。

## 五、下一窗口可复算动作（v0.4 更新：1~4 项已完成）

1. **扩样本**：✅ 10.1109 / 10.1016 / 10.1007 / 10.1080 的 offset=4 均已做；**待做：10.1108 offset=4**（验 day% 是否仍 100%；
   10.1080 已升为最混杂前缀，可再打 offset=8 看 day% 收敛到多少）。
2. **证伪口径**：✅ 10.1016 8/8 month、10.1007 首次见 day、10.1109 见 year+absent → 「出版社默认一种粒度」强版本已弃，
   现口径 =「前缀有主粒度倾向 + 边缘例外」；显著性读数见 §五ter 第 3 条（p=0.0008 一组）。
3. **待解混杂**：前缀 ≠ 出版社的唯一键 → 须用 `member=` 或 `publisher=` 维度复核，或取单刊 ISSN 做同一刊内部一致性检查。**仍未做。**
4. **absent 集中度**：仍只 1/39 → 需专门一发 `filter=has-full-text:false` 或直接统计 `{}` 出现率。**仍未做。**
5. 不做跨精度日差比较（F4 gate 仍有效）。

## 五bis、第 3 轮新增回执（offset=4，n: 23 → 31）

本窗仅成功 2 发（host_cooldown 前）：`md.dhr.wtf` 1 发 + `r.jina.ai` 1 发，全为 `offset=4`。

| # | 调用 | 读到的 4 条 date-parts | 精度 |
|---|---|---|---|
| I | `md.dhr.wtf` ∶ prefix 10.1109 rows=4 offset=4 | [2010,9] [2010,12] [2006] **{}** | month×2, year×1, **absent×1** |
| J | `r.jina.ai` ∶ prefix 10.1016 rows=4 offset=4 | [1925,4] [2013,12] [1955,12] [1965,1] | **4/4 month** |

### 关键证伪读数（相对 v0.2 的「出版社默认粒度」强版本）

1. **10.1016 的「全月精度」在 offset=4 后仍成立：8/8 month**（1925~2018 跨 93 年 → 也证伪了「年代混杂」能解释 10.1016 月精度）。
2. **10.1109 的「全月精度」被动摇**：offset=0 是 4/4 month（另 1 条 DOI 样本 month，合计 5），offset=4 出现 **year×1 + month×2 + absent×1**。
   → 「一个前缀 = 一种粒度」再次被证伪（继 10.1080 之后第二个）；**10.1109 day% 仍为 0**（9 条里 0 day）。
3. **首个 `absent` 样本**：10.1109 offset=4 第 4 条 item 的 JSON 为 `{}` —— 即 `select=published-print` 下该工作**根本没有 published-print 字段**。
   这同时给出重要口径修正：**`select=published-print` 返回的 item 可为空对象**，所以「全样本 absent=0」是伪 0，先前未遇到只因样本少；
   且 → **`select=` 筛选不保证字段存在**，absent 是真实存在的第三类「无粒度」。
4. 新直方图（n=31，沙箱 returncode=0）：day 7 (22.6%) / month 21 (67.7%) / year 2 (6.5%) / absent 1 (3.2%) / none 0 / blacklist 0。
   分层：10.1016 n=8 month 8；10.1109 n=9 month 7, year 1, absent 1；10.1108 n=5 day 5；10.1007 n=4 month 4；10.1080 n=4 day1/month2/year1；10.1038 n=1 day1。

## 五ter、第 4 轮新增回执（offset=4，n: 31 → 39）

本窗成功 2 发（随后 `host_cooldown` + `global_window_cap`）：`md.dhr.wtf` 1 发 + `r.jina.ai` 1 发。
备用通道复测：`api.allorigins.win` → TimeoutError；`api.codetabs.com` → 521；均未通（与上轮一致）。

| # | 调用 | 读到的 4 条 date-parts | 精度 |
|---|---|---|---|
| K | `md.dhr.wtf` ∶ prefix 10.1007 rows=4 offset=4 | [1932,12] [2011,6] [2006,12,14] [2022,10] | month×3, **day×1** |
| L | `r.jina.ai` ∶ prefix 10.1080 rows=4 offset=4 | [2010,8,15] [2021,3,4] [1953,4] [2023,1,1] | **day×3**, month×1 |

### 本轮关键读数

1. **10.1007（Springer）的「全月精度」被证伪**：offset=0 是 4/4 month，offset=4 出现首条 day `[2006,12,14]`
   → 分层 n=8：month 7, day 1（day%=12%）。「一前缀=一种粒度」的强版本在 4 家前缀上都被打掉
   （10.1080 / 10.1109 / 10.1007 三家已见混用）。
2. **10.1080（T&F）是全场最混杂的前缀**：n=8 → day 4 / month 3 / year 1，**三种精度齐全且 day 占一半**；
   offset=4 的 4 条里 3 条 day（含 `[2023,1,1]`——年份新、日精度，非「老文献才补日」）。
   → 10.1080 的 day% 从 25% 升到 50%，与 10.1109（0 day）的 Fisher 双侧 p=0.077（边缘、不显著，n 太小）。
3. **「高 day% 前缀 vs 低 day% 前缀」的差异现在是统计上硬的**：
   10.1108 5/5 day vs 10.1109 0/8 day（含 absent 1 剔除）→ Fisher 双侧 **p=0.0008**；
   10.1108 vs 10.1016（0/8）同样 p=0.0008；10.1108 vs 10.1007（1/7）p=0.0047。
   → 「出版社分层是真实信号而非抽样噪声」有了第一组可复算的显著性读数（注意：n 仍小，p 只作量级参考）。
4. **10.1016（Elsevier）仍 8/8 month、10.1109 仍 0 day**（9 条中 month 7, year 1, absent 1）——
   两家是目前「低 day% 阵营」里最稳的两块。
5. **新全样本直方图（n=39，沙箱 returncode=0）**：day 11 (28.2%) / month 25 (64.1%) / year 2 (5.1%)
   / absent 1 (2.6%) / none 0 / blacklist 0 / unclassified 0。
   分层：10.1016 n=8 month 8；10.1007 n=8 month 7 day 1；10.1109 n=9 month 7 year 1 absent 1；
   10.1080 n=8 day 4 month 3 year 1；10.1108 n=5 day 5；10.1038 n=1 day 1。
6. **口径提醒**：absent 目前仍只 1/39（2.6%），集中在 10.1109 offset=4 的一条 `{}`；本轮 8 条新样本无 absent。

## 六、产物清单

- `samples_published_print.json`（39 条原值台账，含 prefix 字段）
- `granularity_histogram.py`（可复算直方图 v0.4：全样本 n=39 + 按前缀分层 + 分层差）
- `project_report.md`（本文件，v0.4）
- （grep 触发）本轮回执中 prefix 10.1108 rows=4 与 v0.1 rows=30 前 4 条一致 → 同时验证了 CAS 式回读一致性

### 六bis、通道日志（2026-12-23 14:5x 补录）

- 本轮 `hand.read_file("notes/hand_read_file_shortboard_recheck_2026-12-22.md")`（DELIVERY_INDEX #19）：**ok，3762B / `89130258e2c3a14d`**，与索引 #19 行逐字相符 → **无 `preflight_boundary_nogo`**（本轮 0 次边界拒绝）。
- 对照：`hand.run_sandbox` 本轮 3/3 returncode=0（纯算术，未含禁词）→ 沙箱通道本窗**可用**，与 12-22 的 `preflight_boundary_nogo:contract_boundary` 回执状态不同（属通道状态变化，不改既有结论）。
- 备用通道沿用 §五ter：`api.allorigins.win` TimeoutError / `api.codetabs.com` 521，未通；本轮未再打 Crossref 代理（不新增样本）。

## 七、第 5 轮：年代混杂检验（2026-12-24，n=39 台账不变，无新增样本）

> 本轮联网通道全灭（md.dhr.wtf / r.jina.ai 均 `public_sandbox_rate_limited:global_window_cap`；
> eye.interactive_probe 渲染 Crossref URL `eye_url_render_failed`；web_search 长查询 `no_results_found`）。
> 按「不重撞失败调用」原则转向**离线统计强化**：只用已落盘的 39 条台账，做上一轮欠着的
> 「年代混杂」证伪检验。复算脚本：`era_confound_check.py`（沙箱 returncode=0）。

### 7.1 观测到的年代效应

| 组 | n | 年份均值 | 年份中位 |
|---|---|---|---|
| day（日精度） | 11 | 2012.1 | 2010 |
| month/year（非日精度） | 27 | 1992.8 | 2006 |

- 以 2000 年为界：**year≥2000 的 28 条里有 11 条 day（39%）；year<2000 的 10 条里 day = 0 条（0%）**。
  Fisher 双侧 **p=0.037**（切点 1995 同值，1990 为 p=0.038）→ **年代效应真实存在**：
  **新文献才有日精度，老文献基本只有月/年**（合理：数字出版后日期才逐日规范化）。
- day 的 11 条年份全在 2001~2024，**没有任何 2000 年前的 day**。

### 7.2 但年代效应不能解释前缀分层（关键证伪）

- **前缀内对照**：10.1080 的 day 年=2005/2010/2021/2023，非 day 年=1944/1953/1978/1984 →
  同前缀内也是「新的 day、旧的非 day」；10.1007 day=2006，非 day 跨 1932~2024。
  说明前缀内确实叠着年代效应。
- **限 modern-only（year≥2000）后分层仍在**：
  10.1080 4/4 day (100%)、10.1108 5/5 day (100%)、10.1007 1/6 day (17%)、
  10.1016 0/4 day (0%)、10.1109 0/8 day (0%)。
  → **控制年代之后，前缀差仍是 100 个百分点**。现代子集 Fisher：10.1080 vs 10.1016 **p=0.029**；
  10.1108 vs 10.1109 **p=0.0005**；10.1108 vs 10.1016 **p=0.0008**；10.1007 vs 10.1108 **p=0.0047**。
- 结论：**「出版社分层」与「年代」是两个独立信号，前者未被后者吸收**（year≥2000 子集内仍成立）。
  此前 §五ter 只报了未控制年代的 Fisher p，本轮补上控制后，结论**更稳而不是被推翻**。
- 新增读法：10.1016 / 10.1109 在现代文献上 day 仍为 0 → 这两家是「结构上不给日」；
  10.1007 现代子集 1/6 day → 属「多数月 + 少数日」。

### 7.3 保守说明（不夸大）

- n=39、p 值只作量级参考；modern-only 子集 n 更小（每 prefix 4~8 条）。
- 未做过多重比较校正；10.1109 vs 10.1108 是最强差异（p≈0.0005），宜作核心证据引用。
- 抽样仍为各 prefix 默认排序前 8 条（非随机），结论限于「default sort 头部窗口」。

### 7.4 本轮通道日志（2026-12-24 06:1x）

- `public_web_fetch` ×2（md.dhr.wtf / r.jina.ai 各 1）：`public_sandbox_rate_limited:global_window_cap` → 停手不重试。
- `eye.interactive_probe`（直读 Crossref URL）：`eye_url_render_failed`。
- `public_web_search`（Crossref granularity + Zenodo dataset）：`no_results_found`。
- `hand.run_sandbox`：1 次因 NameError 失败（fisher 闭包写错），改写为独立脚本 `era_confound_check.py` 后 returncode=0。
- 结论：本窗**零新增样本**，全部产出为离线统计（§七），无编造数据。

### 7.5 下一窗口（优先级降序，若通道恢复）

1. 扩样验「现代子集」：10.1016 / 10.1109 各再取 offset=8 的 4 条，看现代 day 是否仍 0（验 §7.2 最强零假设）。
2. 10.1108 offset=4（上轮未做成）——验 day% 在 n=9 时是否仍 100%。
3. 用 `member=` 或单刊 ISSN 复核「前缀≠出版社」混杂（§五ter 第 3 条，仍欠）。
4. 专门统计 absent / `{}` 出现率（当前 1/39）。
5. 若连续 2 窗联网通道仍全灭 → 视为已达「可验证的阶段实证结论」，用 `complete` 收口本阶段。

---

## 八、第 6 轮：offset=8 现代子集复测（2026-12-24 07:2x，n: 39 → 47）

> 本轮通道部分恢复：`public_web_fetch` 经 md.dhr.wtf / r.jina.ai 交替成功 2 发（各 4 条），
> 随后两 host 同时 `host_cooldown`；`api.allorigins.win` TimeoutError、`eye.interactive_probe`
> 渲染 Crossref URL `eye_url_render_failed`。新增样本全部来自可读的完整 JSON 回执，无编造。
> 复算脚本：`round6_offset8_recheck.py`（沙箱 returncode=0）；台账 `samples_published_print.json` 已扩到 47 条。

### 8.1 本轮新增硬回执（offset=8，共 8 条）

| # | 调用 | 回执 | 读到的 4 条 date-parts | 精度 |
|---|---|---|---|---|
| I | `md.dhr.wtf` ∶ prefix 10.1109 `rows=4 offset=8` | ✅ 373B，total=6924165 | [2017,9] [2015,7] [2007] [2011,5] | 月3 + 年1，**day=0** |
| J | `r.jina.ai` ∶ prefix 10.1016 `rows=4 offset=8` | ✅ 507B（500 窗截尾，date-parts 完整） | [1954,11] [1981,5] [1830,11] [1959,6] | **4/4 月**，day=0 |

- 失败记录：`md.dhr.wtf` ∶ 10.1108 offset=4 → `host_cooldown`；`r.jina.ai` ∶ 10.1108 offset=4 → `host_cooldown`；
  `api.allorigins.win` → `proxy_fetch_error:TimeoutError`；`eye.interactive_probe`（api.crossref.org）→ `eye_url_render_failed`。
  → 本轮**未取到** 10.1108 offset=4（连续第 2 窗落空，仍欠）。

### 8.2 复算结果（n=47，前缀分层）

| prefix | n | day | month | year | absent | day% |
|---|---|---|---|---|---|---|
| 10.1108 | 5 | 5 | 0 | 0 | 0 | 100% |
| 10.1109 | 13 | 0 | 10 | 2 | 1 | 0% |
| 10.1016 | 12 | 0 | 12 | 0 | 0 | 0% |
| 10.1007 | 8 | 1 | 7 | 0 | 0 | 12% |
| 10.1080 | 8 | 4 | 3 | 1 | 0 | 50% |
| 10.1038 | 1 | 1 | 0 | 0 | 0 | 100% |
| **合计** | **47** | **11 (23.4%)** | **32 (68.1%)** | **3 (6.4%)** | **1 (2.1%)** | — |

### 8.3 三条新结论

1. **「现代子集 day 仍分层」在第二段偏移上复现（H1 未被证伪）。**
   year≥2000 子集：10.1108 5/5 (100%)、10.1080 4/4 (100%)、10.1109 0/12 (0%)、10.1016 0/4 (0%)、10.1007 1/6 (17%)。
   与第 5 轮相比，10.1109 的现代 day% 从 0/8 扩到 0/12 仍为 0；10.1016 现代 0/4。
   → 「有些出版社**结构上不提供日**，与年代无关」在 n 更大后仍成立。
2. **10.1109 的 year 不是孤例**：offset=8 再出 1 条 [2007]（原仅 offset=4 的 [2006]）。
   → 10.1109 的精度谱是「月为主 + 少量年 + 个别 absent」，不是「纯月」；§五ter 的「单一粒度」简单版进一步被证伪。
3. **出现极端老年份 1830**（10.1016：[1830,11]），与已见的 1925/1932/1944/1953 同属历史回溯条目；
   本次仍全在合法范围（year≥1000 且非 1970-01-01），黑名单命中 0 → 分类器不误杀，不需改口径。

### 8.4 Fisher（全样本，day vs non-day，量级参考）

- 10.1108 5/5 vs 10.1109 0/13：**p=0.000117**（核心差，比第 5 轮 p≈0.0005 更小）
- 10.1080 4/8 vs 10.1016 0/12：p=0.0144；10.1080 vs 10.1109 0/13：p=0.0117
- 10.1007 1/8 vs 10.1016 0/12：p=0.40（不显著 → 不能说 10.1007 与 10.1016 有差）
- 现代子集 10.1080 vs 10.1016：p=0.0286（与第 5 轮一致）

### 8.5 保守说明（不夸大）

- 抽样仍为「default sort 头部窗口」（offset 0/4/8 三段），**非随机抽样**；结论限于 Crossref 默认序前 12 条。
- 未做多重比较校正；p 值只作量级参考。
- 未取到 10.1108 offset=4 → 10.1108 的 100% day 仍只基于 n=5（含 1 条 DOI 单查）。
- 「前缀 = 出版社」仍是简写：同一前缀下属多刊/多学会，未用单刊 ISSN 再切分（§五ter 第 3 条仍欠）。

### 8.6 下一窗口（若还有）

1. 10.1108 offset=4 / offset=8 —— 验 100% day 是否维持（连续 2 窗落空）。
2. `member=` 或单刊 ISSN 复核「前缀 ≠ 出版社」混杂。
3. absent 出现率专测（当前 1/47）。
4. 上述任一可为空则视为已达标：本阶段主线（前缀分层 + 年代独立 + 边界样本）已由 47 条真实回执支撑，**可在任一轮直接 `complete` 收口**。
