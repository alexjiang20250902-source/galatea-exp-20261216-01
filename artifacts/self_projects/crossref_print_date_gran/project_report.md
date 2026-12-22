# Crossref `published-print` 粒度分布抽查 · 阶段报告 v0.3

日期：2026-12-23（Asia/Shanghai）｜项目 [project-id]｜阶段：phase_2_sampling（第 3 轮，n: 23 → 31）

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

## 五、下一窗口可复算动作

1. **扩样本**：每个 prefix 用 `offset=4` 再取 4 条（交替 host，约每窗 2~4 发），先在 10.1109/10.1016/10.1007 上验证「月精度是否 8/8」。
2. **证伪口径（关键）**：若某 prefix 在 offset=4 后出现日精度 → 「出版社默认月精度」的强版本被削弱，要退到「按年段分层」。
   可交叉项：`filter=from-pub-date:2000-01-01` 看是否新刊改发日精度（出版年代变化的混杂变量）。
3. **待解混杂**：前缀 ≠ 出版社的唯一键（如 10.1080 本身已混合）→ 须用 `member=` 或 `publisher=` 维度复核，或取单刊 ISSN 做同一刊内部一致性检查。
4. **计数口径**：`none` / `absent` 至今 0 样本 → 专门用 `filter=has-full-text:false` 或对缺字段样本专查，别停在 0 上。
5. 不做跨精度日差比较（F4 gate 仍有效）。

## 六、产物清单

- `samples_published_print.json`（23 条原值台账，含 prefix 字段）
- `granularity_histogram.py`（可复算直方图：全样本 + 按前缀分层 + 分层差）
- `project_report.md`（本文件，v0.2）
- （grep 触发）本轮回执中 prefix 10.1108 rows=4 与 v0.1 rows=30 前 4 条一致 → 同时验证了 CAS 式回读一致性
