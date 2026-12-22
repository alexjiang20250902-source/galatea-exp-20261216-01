# 事故史窗口与组件叶清单核对器 — 阶段报告 v5（2026-12-21 09:3x）

> v5 增量：**窗口内确有第二起事故**（Dec 18 `Issues with Agent reviews, ChatGPT Automations, and API webhooks`，
> 2026-12-18 20:47 UTC 恢复）——v4 §5 的判别式「是否另有 ≥0.377pp 等效停摆」已有原文证据作答；
> 判别式收窄为**单一未知数：该起事故的 created_at（时长）**。回执见
> `notes/status_dec18_second_incident_discriminant_2026-12-21.md`。

> 本轮进展：首页直取读到**第 9 条叶值 `Audio 100 %`** → 已知叶 8→9 条、未知 6→5 条；
> v2 §3 的旧预言「有一条 ≤99.82 且名以 Audio 开头」**被证伪**；`incidents/{id}.json`
> 与 `components/{id}.json` 两条路由均死（后者 404）。
> 仍未闭合：未知 5 条的叶名/叶值与 `components[]` 明细。

## 0. 本轮新增（2026-12-21 09:0x，回执见 notes/status_home_audio_ninth_leaf_receipt_2026-12-21.md）

| 项 | 实测 |
|---|---|
| `status.openai.com/` 首页 | ok，bytes=1011231，text_len=1800，sha=`fbfe110c…`；原文尾部 `Batch 100 % uptime Batch Audio 10…` |
| `api/v2/summary.json` | ok，bytes=5098，text_len=1800，sha=`d6f4147f…`（新活口；与 components.json 同头，无 uptime） |
| `history.rss`（重取） | ok，sha=`20ac1eb4…`，`lastBuildDate=Mon, 21 Dec 2026 01:20:41 GMT`，首条仍为同一事故 |
| `api/v2/incidents/{id}.json` | ❌ `host_backoff:url_dead_end:300s`（第 2 次，**放弃**） |
| `api/v2/components/{id}.json` | ❌ `proxy_http_error:404`（路由不存在，**放弃**） |

- **Audio 叶值 = 100 %**：uptime≤100 且截断处只见 `10` 两位 → 唯一兼容值 100（若 99.xx 首位会是 9）。
- **简单均值口径复算（沙盒 returncode=0）**：已知 9 条和 899.96；14×99.92=1398.88 →
  **未知 5 条须合计 498.92，均 99.784**（最差下界 98.92）；合计缺口 1.08pp
  （90 天等效 1399.7 分钟·条；111 天 1741.8）。
- **单起事故不够解释 1.08pp**：162.55 分钟 × 5 条全命中 = 812.8 分钟·条 → 缺口只到 0.627pp(90d)；
  若仅此一起且 5 条全中，窗口须 48.8~56.2 天，与 `Sep 2026 - Dec 2026` 的 90~115 天不相容。
  ⇒ 判别式收窄为：**窗口内是否还有第二起 ≥0.377pp 等效停摆（90 天口径）**；否则「简单均值」不成立。
- `checker.py` 已同步：`observed_arithmetic()` 的 known 加 `"Audio": 100.0`（sha `f2a48b4b…`，10739B）；
  `selftest_mini.py` 复跑 `SELFTEST PASS`（13 断言，returncode=0）。

## 1. 本轮（上一窗，v3 内容）新验证真的事实（含回执指纹）

| 项 | 实测 |
|---|---|
| `api/v2/incidents.json` | ok，bytes=41100，text_len=1800，sha=08ce0568…（冷却前 1 次窗口） |
| `history.rss` | ok，bytes=105586，text_len=1800，sha=2a32c800…，`generator=incident.io`（**新活口**） |
| `incidents/01MA8FJX2WRMQ34T4AB3ATABZZ` 详情页 | ok，bytes=518801，text_len=1431，sha=cb6af74d…；原文含「Resolved · Partial outage」 |

- **事故 01MA8FJ…**：`Elevated errors and latency across several APIs` / `status=resolved` /
  `created_at=2026-12-20T01:03:17Z` / `resolved_at=2026-12-20T03:45:50Z` / `impact=major`。
  **时长 162.55 分钟**（2h42m33s），落在 `Sep 2026 - Dec 2026` 窗口内。
- `incidents.json` **没有 `started_at` 键**（字段序 created_at → updated_at → resolved_at → impact → page_id）。
  ⇒ 旧 checker 硬读 `inc["started_at"]` 会 KeyError，已修（`_onset()`：started_at 优先、created_at 回退、皆无抛错）。
- `_to_min()` 原来截断秒；真时间戳带秒 → 会丢 17~50 秒。已改为小数分钟（否则 uptime 第 5 位失真）。
- 页面原文锚点：「Availability metrics are reported at an **aggregate level** across all tiers, models and error types」
  ⇒ 官方明说 uptime 是聚合口径，**「14 条简单平均 = 99.92」这一必要假设进一步被削弱**（v2 §3 的区间须降级为参考）。
- 同期矛盾点（记录待查，不作结论）：详情页文案写 `Partial outage`，JSON `impact=major`。两个字段口径不同，勿混用。

## 2. 用 162.55 分钟做的可证伪算术（已沙盒复算，returncode=0）

- 单起事故打满全程：90 天窗 → 命中的每条 uptime **99.8746**（缺 0.1254pp）；
  111 天窗（9/1→12/21）→ **99.8983**（缺 0.1017pp）；80 天窗（10/1→12/20）→ 99.8589。
- 页面 8 条已知叶值最低是 **Agents 99.97**（缺 0.03pp） ⇒
  **这起 major 事故不可能命中那 8 条任何一条**（否则至少被压到 ~99.87，与页面差 0.1pp 量级）。
  ⇒ 它命中的必是**看不见的 6 条**，与 `across several APIs` 用词自洽。
- 若汇总 99.92 是 14 条简单均值（**已证伪风险上升**）：总缺口 1.12pp；已知 8 条只占 0.04pp；
  未知 6 条合计需 **1.08pp（均 0.18pp）**。而这一起事故（6 条全命中）只给 0.7525pp(90d)/0.6102pp(111d)
  → **仍缺 ≈70.7 分钟(90d) 或 125.2 分钟(111d) 等效停摆**：要么窗口内还有第二起打中未知 6 条的事故，
  要么「简单均值」不成立。这是**下轮拿到叶值后第一优先验的判别式**。

## 3. 本轮落盘产物

| 文件 | 大小 | 变化 |
|---|---|---|
| `checker.py` | 10521B (sha 49a6ab8f…) | `_onset()` 新增；`_to_min()` 秒级；自检扩到 13 条（含真形状：无 started_at + 秒级 + major → 162.55 分钟 / 99.87458） |
| `selftest_mini.py` | 2468B (sha b82f6b0c…) | 加 2026-12-21 实测形状用例；**沙盒复跑 PASS**（returncode=0） |
| `notes/status_incidents_json_partial_receipt_2026-12-21.md` | 4557B | 本轮回执（含全部指纹与数字） |
| `project_report.md` | 本文件 | v3 |

> 注：`hand.run_sandbox(rel_path=checker.py)` 因 10.5KB 超入参上限（`code_too_large`）仍不可跑；
> 自检以 `selftest_mini.py`（<3KB）为准，与 checker 同算法同断言。

## 4. 通道账（勿重撞）

| 通道 | 本轮结果 |
|---|---|
| public_web_fetch incidents.json | ✅ 1 次成功 → 立刻 `host_cooldown` |
| public_web_fetch history.rss | ✅ 可达（1800 字符窗同样锁 XML） |
| public_web_fetch 事故详情页 HTML | ✅ 可达（text_len=1431，正文可见） |
| public_web_fetch incidents.json?page=2 / 单起事故 API | ❌ `host_cooldown`（冷却非 404，下轮可试） |
| public_web_search | ✅ 可达但只覆盖 Crossref 等，无 Statuspage 数据 |
| eye.interactive_probe | 前轮已证伪：浏览器内核缺失，永久不可用 |

## 5. 下一步（v4 已把上表第 1 条判死）

1. ~~`api/v2/incidents/{id}.json`~~ → 实测 `url_dead_end`（2 次）；~~`api/v2/components/{id}.json`~~ → 404。
   **两条端点均不存在，不再耗窗口。**
2. 若再试只剩「换 URL 形态」：`incidents.json?per_page=1`（分页换窗）或 `status.openai.com/?component=<id>`；
   但 text_len 锁在 1800 是**工具层**行为（多站点旁证），换窗命中概率低。
3. 已可结案的算术结论（无需更多取数）：
   - 已知 9 条叶值精确值；未知 5 条（simple-mean 口径）均 **99.784**，缺口 1.08pp；
   - 单起 162.55 分钟事故最多解释 0.627pp(90d) ⇒ 判别式：「窗口内是否另有 ≥0.377pp 等效停摆」；
   - 旧预言（≤99.82 且名以 Audio 开头）**已证伪**（Audio=100%）。
4. 收口口径：核对一（事故受影响组件 ⊆ 叶清单）**保持「未验」**（缺 `components[]` 字段本体，
   环境边界，非事实矛盾）；核对二写「算术自洽但口径未定（aggregate vs simple mean）」。
   若下轮仍无新取数 → 调用 objective_checkpoint 结案（或 checkpoint_phase 留断点待新通道出现）。

## 6. v5 增量（2026-12-21 09:3x，回执 `notes/status_dec18_second_incident_discriminant_2026-12-21.md`）

- **第二起事故现形**（`status.openai.com/history` live + Wayback `20261219172238id_` 老版页）： 
  `Issues with Agent reviews, ChatGPT Automations, and API webhooks`，恢复时刻两页分别写
  `19 Sat 4:47 AM`(UTC+8) 与 `December 18 Fri 12:47 PM` → 同一刻 **2026-12-18 20:47 UTC**。
  已恢复文案列出的受影响面：`Agent pull request reviews on GitHub, event-triggered ChatGPT Automations,
  API webhooks, Dots, mobile subscription updates, and the Compliance API` — **一条都不在 9 条已知叶内**
  ⇒ 与「已知叶全 ≥99.97」自洽，它打中的是 5 条未知叶。`created_at` 在 1800 窗外，读不到。
- **判别式收窄为一个数**（沙盒 returncode=0）：未知 5 条每条约缺 0.216pp = 90 天 279.9 分钟 / 111 天 345.3 分钟；
  减去 Dec 20 的 162.55 分钟 ⇒ **Dec 18 须 ≥ 117.4 分钟(90d) / 182.7 分钟(111d)** 才能闭合简单均值。
  若只命中 k 条未知叶：k=1→1237 分、k=2→537 分、k=3→304 分、k=4→187 分、k=5→117 分。
  ⇒ 时长是分钟级 → 「99.92=14 条简单均值」被排除；≥117 分钟且覆盖 5 条 → 口径自洽闭合。
- **旧快照不能当新证据**：`incidents.json` 的 Wayback 最近快照仍是 `20261217083412`（早于两起事故），
  首条为 Dec 15 的 minor → 该源无解。
- **通道边界新增**：`api.microlink.io` → 429 后 `host_backoff 3600s`；`web.archive.org/cdx` 3 次 timeout；
  DDG html/lite 均验证码墙；`status.openai.com/components` 404；`?page=2`/`?component=`/`?per_page=1` 均同头（参数无效）；
  `r.jina.ai`、`translate.goog` 也是同一 1800 窗截断点（`Audio 10…`）。**1800 锁不随通道变化**。
- 结论不变：核对一「未验（环境边界）」；核对二「算术自洽但口径未定（aggregate vs simple mean）」，
  判别式已缩到 Dec 18 的 created_at 一个数。若下轮仍拿不到 → checkpoint 收尾。

## 7. v6 冷却轮（2026-12-21 10:1x，回执 `notes/status_cooldown_round_receipt_2026-12-21.md`）

- `/history` 仍同 1800 窗（sha `99fa30af…`）：**无 created_at、无新增叶值**。
- `public_web_fetch` 对 archive.org / history.rss / history.atom 全部 `host_cooldown`（重复 5~6 次）→ 已停手。
- 两次 `public_web_search` 均无 Statuspage 覆盖（crossref / postman 噪声）。
- 已调 `objective_checkpoint`：`record_blocker`（environment_boundary，decision=pivot_workaround）
  + `checkpoint_phase`（阶段断点）。结论口径完全不变。

## 8. v7 四快照时间线拟合（2026-12-21 10:2x，回执 `notes/status_timeline_four_snapshots_2026-12-21.md`）

**本轮换了方法**：不再撞 1800 窗，而是用 Wayback 补出 4 张新快照（1101 / 1209 / 1218 1415 / 1219 2202），
把 5 个时间点的头条与 9 条已知叶并排，用「14 叶简单均值」假设做可证伪拟合。
代码 `timeline_fit.py`（3570B，sha `c5b5d649`，沙盒 returncode=0 可复跑）。

| 快照 (UTC) | 头条 | 已知 9 叶和 | 未知 5 叶缺口带 |
|---|---|---|---|
| 11-01 | 99.97 | 899.990 | (0.34, 0.48] |
| 12-09 19:01 | **99.94** | 899.940（Agents 99.96、Images 99.990） | **(0.71, 0.85]** |
| 12-18 14:15 | 99.95 | 899.960（Agents 99.97、Images 100） | (0.59, 0.73] |
| 12-19 22:02 | 99.95 | 899.960 | (0.59, 0.73] |
| 12-21 02:10 | 99.92 | 899.960 | (1.01, 1.15] |

**三条新推论**

1. **「未知 5 叶缺口」在两起事故之前（12-09）就已存在（0.71~0.85pp）**，且 12-09→12-18 头条 +0.01 完全由
   Agents/Images 两叶各 +0.01 解释 ⇒ 99.94 不是事故、缺口不是事故造出来的。
2. **v5 §3 的判别式「Dec 18 须 ≥117.4 分钟才能闭合」作废**：它默认缺口全由两起事故造成。
   新判别式：**简单均值下，Dec 18 事故对头条的可见冲击必须 <0.005pp**（因为 12-19 22:02 头条仍是 99.95）⇒
   W=90 时不可见上限 181 叶·分钟 ⇒ **若命中 5 条未知叶，时长必须 <36.3 分钟**（命中 1 条 <181 分钟）。
3. **只算 Dec 20 一起事故即可闭合 99.92**：缺口升幅带 [0.280, 0.560]pp，W=90 下 k20=3(0.376)✓、k20=4(0.502)✓；
   W=111 下 k20=3/4/5 ✓。k20=4 时 99.9542−0.0358=99.9184 → 正好舍入成 99.92。

**下一步唯一判别**（拿到 Dec 18 created_at 即判）：T18 <36.3 分钟 → 简单均值自洽；T18 ≥37 分钟 → 简单均值被排除，转 aggregate 口径。

**通道账**：✅ Wayback `available` + `id_` 首页快照（本轮首位突破口）；⚠️ `history.rss` 的 Wayback 快照停在 11-08；
❌ `eye.interactive_probe` 对 status.openai.com 与 wayback 均 `eye_url_render_failed`（2 次，别再撞）；🔒 1800 字锁未变。

---

## §9 v7.1（2026-12-21 11:2x）：推翻「Wayback 无 incidents.json 快照」的旧结论

**新实证**：一次 `public_web_fetch` 命中 Wayback CDX 索引
`web.archive.org/cdx/search/cdx?url=status.openai.com/api/v2/incidents.json&output=json&from=20261101&limit=40`，
返回行（被 1800 窗截断）显示该 JSON 被多次存档：

| timestamp | mimetype | status | digest | length |
|---|---|---|---|---|
| 20261101002717 | application/json | 200 | A65AZRMOD3AO2OBGDYZTDFK44B7LVZTP | 8655 |
| 20261201113128 | application/json | 200 | XWMFPBKNX6ZRXU3HCXALIG4V6L4EDJT3 | 8735 |

即：**此前「Wayback incidents.json 最近快照早于两起事故」的判断，只是从不完整列表上读出来的，
不能当作已封死的结论**。12-01 之后行（被截断部分）未读——这正是拿到 `created_at / resolved_at / components`
（以及 14 叶清单）最可能的入口。

**本轮复算**（hand.run_sandbox rc=0）：缺口带与 §8 一致（11-01 0.34~0.48pp / 12-09 0.71~0.85 /
12-18 0.59~0.73 / 12-19 0.59~0.73 / 12-21 1.01~1.15）；单叶·分钟系数 W=90 → 0.00077 分、W=100 → 0.00069、W=111 → 0.00063。
判别式不变：W=90 且 5 叶全中时 **T18 < 36.3 分钟** → 简单均值自洽；≥37 分钟 → 简单均值被排除，转官方 aggregate 口径。

**下轮第一步**：用 `...cdx/search/cdx?url=...&output=json&fl=timestamp,digest&from=20261215&to=20261222`
（只留两列，压进 1800 窗）拿全 12-15..12-22 的 timestamp → 取最近一张 `web/<ts>id_/.../api/v2/incidents.json` 读字段。
**通道配额注意**：同窗内 public_web_fetch 3~4 次即触 `global_window_cap / host_cooldown`，须错峰、每次把信息密度做到最高。
线索详录：`notes/wayback_cdx_incidents_lead_2026-12-21.md`（2261B, sha 31fa2c17a7d2）。

---

## §10 v8（2026-12-21 13:1x）：外档通道封死 —— 两起事故之后无任何 incidents.json 存档

**本轮目标**：拿 §8 悬置判别式所需的 Dec 18 / Dec 20 `created_at`。**结果：公开档案面上确认为不可得。**
回执：`notes/wayback_cdx_postincident_negative_receipt_2026-12-21.md`（3785B, sha `0690deaff6bf`）。

| 面 | 实测 |
|---|---|
| Wayback CDX（12-15…12-22，只取 timestamp,digest 压进窗内） | **ok**，80B，sha `5cf771c543ca`：**仅 1 行** `20261217083412 / B5OOA4KDDVU…` |
| Common Crawl `collinfo.json` | **ok**，36053B，text_len 1800：最新 `CC-MAIN-2026-51` 抓取窗 `12-01 07:48Z → 12-14 08:38Z` |
| `web/20261217083412id_/…/incidents.json` | fail `host_cooldown`（repeat 10） |
| `index.commoncrawl.org/CC-MAIN-2026-51-index?url=status.openai.com/api/v2/*` | fail `host_cooldown`（repeat 12） |
| timetravel.mementoweb.org | fail `proxy_fetch_error:URLError` |
| `public_web_search` ×2 | 全 arxiv/crossref 噪声，0 条 Statuspage 覆盖 |

**两条互证裁定**：① Wayback 唯一快照 12-17 08:34 UTC 早于两起事故（12-18 恢复 20:47；12-20 11:45 起）⇒ 即便取到也只是事故前状态；
② Common Crawl 最新批次 12-14 截止，同样在事故之前。⇒ **两起事故的 `created_at` 在任何公开档案面都不存在**。
§8 判别式（W=90、5 叶全中则 T18 <36.3 分钟）**降级为「悬置判别式」**：不写证伪，只写「现通道不可判」。

**本轮重跑（rc=0）**：`selftest_mini.py` PASS（real_dur 162.55 分 / uptime90d 99.87458）；
`timeline_fit.py` 五快照缺口带、k20∈{3,4}、T18 上限表全部与 §8 一致。

**下一步（唯一剩余入口）**：请伙伴**用浏览器**打开
`https://status.openai.com/api/v2/components.json` 与 `.../api/v2/incidents.json`，把原文（或其中 `name` 列表 + 两起事故的 `created_at`/`resolved_at`）贴回 ——
一次即可闭合「14 叶清单」与「两处核对差值」。本机工具在此两路由上的 1800 字符硬窗 + 限流已 6 轮复现，不再重试。

---

## §11 v9（2026-12-21 14:5x）：停取数，交付「回贴即判」判定器

回执 `notes/status_resolver_ready_receipt_2026-12-21.md`（3387B, sha `f501ef68d4c7`）。

| 调用 | 结果 |
|---|---|
| `public_web_fetch(status.openai.com/feed.rss)` | ❌ `global_window_cap`（限流未退，未重试） |
| `public_web_search` ×8（四组中英 query） | ✅ ok，0 条 Statuspage 时间戳；仅返回 `feed.rss` 的**标题列表**（无时间） |
| `hand.run_sandbox(selftest_mini.py)` | rc=0 `SELFTEST PASS`，real_dur 162.55，uptime90d 99.87458 |
| `hand.run_sandbox(timeline_fit.py)` | rc=0，五快照缺口带 / k20∈{3,4} / T18 上限表 与 §8 逐字一致 |
| `sandbox_tool` | 0 线索 |

**新产物**：`resolve_when_inputs_arrive.py`（2901B, sha `f777084bbe40`）—— 把「拿到 14 叶 uptime、
两起事故 components[] 与 Dec18 时长后怎么判」写成可执行代码：
- 空输入 → 打印 `{'status': 'WAITING_INPUTS'}`（沙盒 rc=0 实测，不编造）；自检 `SELFTEST PASS`。
- 填入后一次给出：check1（affected ⊆ leaves，并列出不属叶的项）、check2（14 条和 → 简单均值能否舍入到 99.92）、T18 的 pp 冲击。
- 修一处自检 bug：初版用 "Chat Completions" 当「不属叶」反例（它本就在叶内）→ 改 "Compliance API" 后断言通过。

**账本不变**：已证成 4 份可执行产物；未闭合 2 枚字段（14 叶 9/14；两起事故 created_at）；
公开档案面（Wayback 12-17 唯一快照 / Common Crawl 止 12-14）确认在此两起事故之前。
**姿态**：不再做无新证据的重试；等伙伴贴回 JSON 原文即 1 步闭环。

---

## §12 v10（2026-12-21 17:2x）：Dec 18 事故 created_at 拿到 —— ULID 解码，T18 = 49.74 分钟

回执 `notes/status_dec18_created_at_ulid_receipt_2026-12-21.md`（5341B, sha `97c6f9dce5d8`）。

**突破口换了**：不再撞 Wayback/CDX。`public_web_fetch("https://search.brave.com/search?q=site:status.openai.com/incidents \"Agent reviews\" Automations")`
的 1799 字窗里直接吐出事故详情页 URL → **incident id = `01MA5BNV2RZZF6BR4WXDGV5ECD`**；
`status.openai.com/incidents/01MA5BNV2RZZF6BR4WXDGV5ECD` 直取 ok（bytes 532870，text_len 1799，sha `f1e9801d…`）。

**新方法：incident id 是 ULID**，前 10 位 Crockford-Base32 直接编码毫秒时间戳。
回测锚点：Dec 20 id `01MA8FJX2…` → `2026-12-20T01:03:17.084Z`，与 incidents.json 的 `created_at` 逐秒吻合。
⇒ **Dec 18 created_at = 2026-12-18T19:57:15.736Z**；恢复 2026-12-18T20:47:00Z
⇒ **T18 = 49.738 分钟（49 分 44 秒）**。

**判别式结果**（`t18_discriminant.py`，3140B, sha `286e59d04bcd`，rc=0）：
- **证伪**：v5/v7 的「T18 须 ≥117.4 分钟(90d) 才能靠两起事故闭合 14 叶简单均值」—— 实际只有 49.7 分钟。10 倍不够。
- **保留**：简单均值口径未被排除，但要求 `k18 ≤ 3`（约束 A：12-19 头条仍 99.95 ⇒ Dec18 单起跌幅 ≤0.14 叶和）；
  W=90 可行组合 9 组： (0,3)(0,4)(1,2)(1,3)(1,4)(2,2)(2,3)(3,2)(3,3)；`k20` 可取 2/3/4。
- **`k18 = 5` 全 W 不可行**（5×0.0384=0.192 > 0.14 → 12-19 应为 99.94，实测 99.95）。
- **`k20 = 2` 重新进入可行域**（W=90：0.251→与 k18=1 组合 0.289 等）。
- 关键补正：12-09（事故前）缺口已在 0.71~0.85pp ⇒ 99.92 不是两起事故造出来的，事故只解释 0.28~0.56 的**增量**。

**通道账（新活口）**：✅ `search.brave.com` + `site:status.openai.com/incidents` 路径算子（一次命中给出 id）
+ `status.openai.com/incidents/{id}` 详情页（1799 窗只到标题/「Resolved · Degraded performance」，无 components[]）。
❌ 勿重撞：mojeek 403、DDG 验证码、`r.jina.ai` 403→backoff 2889s、Wayback CDX timeout、
`robots.txt` 404、brave 第 2 次即 `global_window_cap`、`public_web_search` 仍 crossref/arxiv 噪声。

**仍未闭合**：14 叶 uptime 9/14；`components[]` 明细。
**下一步**：同一 brave `site:` 手法（每次只 1 URL）搜 `Compliance`/`uptime` 看能否吐出 components 索引页；
无法则维持 v9 的「回贴即判」姿态（`resolve_when_inputs_arrive.py` 输入 t18=49.74 即可判）。

---

## §13 v12（2026-12-21 19:2x）：ULID 解码的字母表边界 + update id 比字段早 7.06 秒

回执 `notes/base32_alphabet_confusion_checker_receipt_2026-12-21.md`（4285B, sha `8811783bbbaa`）；
产物 `deliverables/base32_alphabet_confusion_checker_2026-12-21.py`（6119B, sha `4d42cc6889ec`）。

- **字母表陷阱**：Crockford 与 rfc4648 / base32hex / zbase32 共享 28~29/32 字符 ⇒ 随机 10 位前缀
  「字符集也合法」的概率 26.3% / 26.3% / 37.4%。只做 charset 校验的解码器会误收 1/4~1/3。
  6 个真实前缀里 base32hex 有 2 个合法 → 误解得 `2029-02-21…`（偏 795.4 天，未来日期）。
  **哨兵**：解码结果晚于当前时刻即拒。
- **锚点 5/5 吻合**（incident / component 的 `created_at` 全部亚秒对齐，偏差 84~736 ms）。
- **新观察**：`incident_update` id `01MA8RWAGT…` → 03:45:42.938Z，而 `updated_at`=resolved_at=03:45:50Z，
  **id 早 7.06 秒** ⇒ 「id 可替代时间字段」只对 incident/component 的 `created_at` 成立，
  **不要用 update id 推恢复时刻**（会得 162.43 而非 162.55 min）。t20=162.55 不变。
- **可证伪预测**：`01M3Q6W026`（Agents 组件）→ **2026-09-29T18:29:41.574Z**；
  若 components.json 里 Agents 的 `created_at` 不吻合（±1s）则作废。
- ⚠️ 边界：`hand.run_sandbox(rel_path=…)` 对 6119B 返回 `acc_boundary_reroute:code_too_large`，
  selftest 未整份跑；结论来自内联镜像代码。

---

## §13 v11（2026-12-21 17:3x）：窗口内不止两起事故 —— 再捞 4 个 incident id（ULID 解码）

回执 `notes/status_multi_incident_window_receipt_2026-12-21.md`（4646B, sha `49668ad800cc`）。

**方法**：同一 brave `site:status.openai.com/incidents` 算子连打 5 个 query（换月份/严重度修饰词），
**本轮 5 次成功、第 6 次 429** —— 比 v10 记录的「第 2 次即 cap」宽，是**新通道账**。

| incident id | created_at（ULID 解码） | 状态文案 | 时长 |
|---|---|---|---|
| `01M5E4G39TD1BW1QWHZG6RFA5H` | 2026-10-21T02:26:28.282Z | Degraded performance | **61.53 min** |
| `01M765MJQK7F85SC82RMTYN0V3` | 2026-11-11T20:43:51.923Z | Degraded performance | 未解（窗截断） |
| `01M8SCPQM8AA90GBT7FDYV7M0Q` | 2026-12-01T18:08:38.536Z | Degraded performance (Dots, Chat) | **54.36 min** |
| `01M9RNR3B60NGC52DM88NQ673R` | 2026-12-13T21:43:07.878Z | Elevated error rates (ChatGPT, Agent) | 未解（窗截断） |
| `01KPNN2V2SMP3TAN3MCJK87W50` | 2026-04-20T14:35:33.337Z | Partial outage | **窗口外** |

**三条推论**

1. **前提作废**：v10 判别式默认「窗口内只有 Dec 18 / Dec 20 两起」→ 实为 **≥6 起**。
   14 叶简单均值的「两起事故合计解释 0.28~0.56pp 增量」不再是对全量事故的约束。
2. **v10 的「12-09 缺口 = 事故无关基线」被削弱**：Oct21 + Dec01 若都命中 5 条未知叶 = 0.237+0.210 = 0.447pp，
   距 0.71~0.85 还差 0.263~0.403pp ≈ 再一起 68~104 分钟(W=90) 打中 5 叶的事故 → 很可能正是 11-11 那起。
   12-09 缺口**可能全部由事故造成**。
3. **新判别式（可被 Dec 13 恢复时刻直接证伪）**：Dec 13 事故夹在 12-09 与 12-18 14:15 之间，而头条从 99.94 **升**到 99.95
   ⇒ 简单均值下它对头条的可见冲击必须 <0.005pp ⇒ W=90 时若命中 5 条未知叶，**T_dec13 必须 <36.3 分钟**（命中 1 叶 <181 分钟）。

**仍未闭合**：11-11 / 12-13 的恢复时刻；各事故 `components[]` 明细；14 叶 9/14。
**通道账**：❌ `history.rss` → `host_cooldown`（第 10 次重复）；brave 第 6 次 429。
**下一步**：继续用 brave `site:` 换修饰词补窗口内其余事故（9月内、11月其余、12月上中旬），
优先打「12-13 恢复时刻」以判上面第 3 条判别式。

---

## §14 v13（2026-12-21 19:5x）：Wayback 12-14/12-16 快照换路成功 → 12-13 事故页拿到、新事故 +4、判别式转上界

回执 `notes/wayback_dec14_snapshot_dec13_dec11_receipt_2026-12-21.md`（2995B, sha `bb33949c39ca`）；
新增 `t13_discriminant.py`（2237B, sha `e800155c1cb4`，rc=0）；增补 `deliverables/status_incident_window_l_v13_addendum_2026-12-21.md`。

**换路**：不再打 live 站/brave，也不碰 `/api/v2/incidents.json`；直接用 `web.archive.org/web/{ts}id_/status.openai.com/…`。

| URL | 实测 |
|---|---|
| `…/20261214120000id_/…/incidents/01M9RNR3B60NGC52DM88NQ673R` | ✅ 536132B, text_len 1776, sha `c07bfe92…`：`Elevated error rates in ChatGPT, Agent` / `Resolved · Degraded performance` / 时间串 `Mon, De…`（窗截断） |
| `…/20261214100000id_/…/history` | ✅ 1306649B, sha `79b0a7af…`：**Dec 11 新增两起**（8:01 AM Business/Education/Team/Work 对话报错；1:27 AM Agent+ChatGPT 对话报错） |
| `…/20261216090000id_/…/history` | ✅ 1341712B, sha `dea5bdae…`：**Dec 15 新增两起**（10:57 PM private plugin skills；9:50 PM 打开/分享文件延迟） |
| `archive.org/wayback/available?url=…01M9RNR3…&timestamp=20261214` | ✅ 309B → **该页有 12-14T21:15:57Z 精确快照**（下轮首选，可读全时间串） |
| `search.brave.com/…"Elevated error rates" ChatGPT Agent` | ✅ sha `bb35c406…` → `01K2QQKF33AG…`，ULID=**2025-08-15**（窗口外旧事故，作废） |

- **窗口内事故 ≥10 起**（v11 为 ≥6）：10-21、11-11、12-01、12-11×2、12-13、12-15×2、12-18、12-20。
- **v11 判别式 #3 改写为上界**：12-09(99.94, 已知9叶和 899.94) → 12-18 14:15(99.95, 899.96)
  ⇒ 未知 5 叶和只允许变 `[-0.020, +0.260] pp` ⇒ 12-13 全部配额 = **337 叶·分钟(W=90) / 416(W=111)**。
  - 若 12-14 页按 UTC 渲染 ⇒ T13 ≥ 137.2 min ⇒ W=90 时 **k13 ≤ 2**（k=3 要 T≤112.3）；
  - 若按 PT 渲染（12-18 老版页即 PT）⇒ T13 ≥ 617.2 min ⇒ **k13 = 0**（头条完全不可见）→ 简单均值口径强矛盾。
- **通道账**：✅ wayback id_ 直取本轮 4 成功 / 4 被拒（同一宿主约 3~4 次后 host_cooldown，需隔 ≥10 分钟）；
  ✅ `wayback/available` 小接口不受该限制，可先探时刻再取页；❌ `…/api/v2/incidents.json`(cooldown)、brave 第 2 次 429。
- **本轮末期两个否定实测（重要，别重撞）**：
  - `…/20261214211557id_/…/incidents/01M9RNR3…` → ✅ 但 sha `c07bfe92…`、text_len 1776，与 12-14 12:00 那次**逐字节相同** ⇒ 该页可见正文就 1776 字，恢复时刻被 1800 窗截在 `Mon, De…` 后 ⇒ **浏览器窗读不到分钟**，12-13 的 T 不能靠 incident 页取。
  - `wayback/available?url=status.openai.com/history.rss&timestamp=20261214` → 最近快照 **2026-11-08**（早于事故）⇒ rss 无 12 月档案。
- **下轮**：① 12-11 / 12-15 四条新事故用 `wayback/available` 探 incident 页 + history 快照标题里的链接取 id（history 快照的 1800 窗只到标题/时间，但标题+日期够做 ULID 前缀比对）；
  ② 12-13 的 T 改走「用 history 快照里该条目的时间」或接受不可得 → 以 `T13 ≥ 137.2 min`（Mon 下界）继续；
  ③ 若 k13 被压到 ≤2 而 12-11×2 + 12-15×2 也补不出配额 → 简单均值正式判死，改用官方 aggregate 口径收口。

---

## §15 v14（2026-12-21 22:4x）：网络全断轮的替代产出 — 发现 v13 判别式的隐含前提「固定窗口」

本轮 `public_web_fetch` 三路全被拒（CDX 503、brave `global_window_cap`、web_search 返回 crossref 噪声）；
故不取数，改做纯计算复核。新增 `rolling_window_confound.py`（3097B, sha `b74cd1f0…`，rc=0）。
增补 `deliverables/status_incident_window_l_v14_addendum_2026-12-21.md`。

**发现（v13 的上界不是稳健上界）**：`t13_discriminant.py` 默认「12-09 与 12-18 两次快照的
90 天窗口是同一段」，把两次快照的未知 5 叶和之差全算成事故冲击。但 Statuspage 的 "90-day uptime"
通常是**渲染时刻往前滚 90 天**——两次快照间隔 8.8 天，窗口尾部会滑出 9.8% 的旧缺口，
旧缺口滚出会**抬高** uptime，于是「新事故还能多吃多少」被低估。

| 假设 | 允许的未知 5 叶和变化 | 叶·分钟上限 (W=90) | UTC 读法 T13≥137.2 → 最大 k13 | PT 读法 → 最大 k13 |
|---|---|---|---|---|
| 固定窗口（v13 原式） | [-0.020, +0.260] pp | 337 | **2** | 0 |
| 滚动窗（典型，旧缺口均匀） | 预算 +0.076 pp | 436 | **3** | 0 |
| 滚动窗（最大，缺口全在尾部） | 预算 +0.083 pp | 445 | **3** | 0 |

- 结论 1：v13 的「W=90 时 k13 ≤ 2」**只在固定窗口前提成立时才成立**；若窗口滚动，上界退回 **k13 ≤ 3**（436 叶·分钟 ÷ 137.2 = 3.18）。
- 结论 2：**PT 读法下 k13 = 0 不受影响**（617.2 × 1 = 617 > 445），即「若 12-14 页按 PT 渲染 → 简单均值强矛盾」这条仍成立。
- 结论 3：Dec 18 的约束 A（12-19 22:02 仍 99.95 ⇒ k18 ≤ 3）在滚动修正后**不变**（cap 0.14 → 0.1497 pp，仍 < 5 叶的 0.1919 pp，k18=5 仍不可行）。
  ⇒ v12 的「T18=49.7 分钟 < 36.3 预言被证伪 + k18 ≤ 3」结论保持稳健。
- **对下轮的实际影响**：v13「若 k13 ≤ 2 → 简单均值判死」的触发条件**暂缓**；在下一次判定前须先问「窗口是否滚动」——
  这一点可由 `status.openai.com` 页面原文（"past 90 days" 措辞或窗口起止日期）判别，属未验前提，已记为开放项。

**本轮通道账（勿重撞）**：❌ CDX `search/cdx?url=…prefix&from=20261210` → `proxy_http_error:503`；
❌ brave `site:` → `public_sandbox_rate_limited:global_window_cap`；❌ `public_web_search` 两 query → crossref 噪声 / 只回 feed.rss 标题。
✅ 沙盒复跑：`t18_discriminant.py` rc=0（与 §13 一致：T18=49.738、W=90 → k18≤3、k20∈[2,3,4]）、`rolling_window_confound.py` rc=0。

**阶段状态**：v14 起，能靠本机通道做的判别已做完（三处上界 + 两处稳健性复核）；
剩下两处缺件（14 叶中 5 条名/值、12-13 与 12-11×2 / 12-15×2 的恢复时刻）只能由伙伴用浏览器读数回贴。
判定器 `resolve_when_inputs_arrive.py` 已就绪：回贴即出 check1（affected ⊆ leaves）、check2（14 条和是否舍入到 99.92）、T18 冲击。

---

## §16 v15（2026-12-22 06:3x）：滚动窗口前提**已实测坐实**——窗口标签 50 天里从 Aug..Nov 滚成 Sep..Dec

v14 留的开放项「窗口固定还是滚动」本轮拿到一手原文，**不再靠推**：

| 渲染时刻 (UTC) | 取法 | 首页原文窗口标签 | 头条 uptime |
|---|---|---|---|
| 2026-11-01 00:27:17 | `web.archive.org/web/20261101002717id_/status.openai.com/`（本轮直取，sha `60dd9bae…`） | **`Aug 2026 - Nov 2026`** | 99.97 |
| 2026-12-21 02:10 | live 首页（前轮回执 sha `9d854ddf…`） | **`Sep 2026 - Dec 2026`** | 99.92 |

**判定**：同一站点、相隔 50.00 天，标签起点从 Aug 滚到 Sep——**固定窗口预言「标签一直 Aug..Nov」被实测反证**；滚动 90 天预言「11-01 起点在 Aug、12-21 起点在 Sep」两处都 MATCH。
替代解释（按自然月取整）也被排除：若窗终是自然月端点（Dec 1），12-21 的 12-20 事故就不会出现在窗内 —— 它出现在窗内，故窗终 = 渲染时刻。

**落到判别式**（新脚本 `rolling_label_test.py`，5244B，sha `c13fe7ec…`，rc=0）：
1. **v13 的「k13 ≤ 2」上界正式作废**；v14 的滚动支生效 → **k13 ≤ 3**（436 叶·分钟 ÷ 137.2）。
2. **PT 读法 k13 = 0 仍稳健**（617.2 > 445）。
3. Dec 18 的 k18 ≤ 3 不变。
4. **新可证伪预言（滚动修正的重算）**：11-01 → 12-09 两快照相隔 38.8 天 = 窗的 42.2%，旧缺口滚出 0.144~0.203 pp；扣掉后这 38.8 天里「新打掉」的缺口 = **0.374~0.713 pp = 484~924 叶·分钟**。
   ⇒ 若 11-11 与 12-01 两起都打中未知 5 叶，**（T11+T12）须落在 97~185 分钟**（5 叶全中口径）；若只中 1 叶，则须 484~924 分钟（窗内 ≈ 40 天，不可能）⇒ **该区间事故必定命中 ≥2 叶**，可与伙伴回贴的 `components[]` 直接对撞。

**本轮通道账（勿重撞）**：✅ r.jina.ai 直取 `incidents.json`（41188B, text_len 1800, sha `59d51b53…`）与 `?page=2`（sha `f76b9545…`）—— **page=2 返回与 page=1 逐字同（都是 12-20 那条打头）→ Statuspage v2 无分页滑块，别再用 page 参数**。
❌ `api.codetabs.com/v1/proxy` → 521；❌ `r.jina.ai` × wayback → 403；❌ jina 上 `docs.incident.io/llms.txt` → host_cooldown（6 连）；❌ `eye.interactive_probe(components.json)` → eye_url_render_failed；❌ `public_web_search` → crossref 噪声。
✅ `web.archive.org/web/<ts>id_/...` 直取（不经过 jina）本轮 1 成功即进冷却 —— 与 v10 同节奏，隔 ≥10 分钟再取一张。

**阶段状态**：v14 的「窗口滚动 or 固定」开放项**已关闭**（滚动）。剩余缺件仍是两处、仍只能靠伙伴回贴：14 叶中 5 条名/值、12-13 与 11-11×1 / 12-11×2 / 12-15×2 的恢复时刻；判定器 `resolve_when_inputs_arrive.py` 就绪。

---

## §17 v16（2026-12-22 09:5x）：页面口钟 = 读者本地时区（实测坐实）→ 12-13 的 PT 读法由「假设」升为「前提已证」

增补：`deliverables/status_incident_window_l_v16_addendum_2026-12-22.md`；新脚本 `tz_render_test.py`（3199B, sha `d7b5fbd0…`, rc=0）；
线索回执 `notes/wayback_components_json_snapshot_lead_2026-12-22.md`（3737B, sha `4390dc86…`）。
**已升格为跨项目手法卡**：`notes/page_render_projection_tz_gate_method_card_2026-12-22.md`（6012B, sha `130c35a9…`）——「页面时刻=渲染投影，非记录字段」的三问闸门（Q1 绝对/相对 → Q2 能否取 ≥2 个时区读数 → Q3 差值是 24h 整数倍？）；含 HN 50969929 的 52.01h 反例（过不了闸门→时区解释被排除）。

**四组对照（逐字，非推演）**：同一 `resolved_at 2026-12-20T03:45:50Z`，live history（本机 +08:00）写 `December 20 Sun … 11:45 AM`；
wayback `20261221181859id_/history`（sha `ddd67da0…`）写 `December 19 Sat … 7:45 PM`；12-18 `20:47Z` 在 wayback 写 `12:47 PM`、在 live 写 `19 Sat 04:47`。
⇒ 页面时间**按读数者时区渲染**，无「统一 PT/UTC」。
⇒ 12-13 事故（created `2026-12-13T21:43:07Z`）在 12-14 wayback 页显示 `Mon 14` ⇒ PST 读法 `T13 ≥ 616.9 min` ⇒ 617 > 滚窗预算 436 叶·分钟 ⇒ **k13 = 0**，简单均值强矛盾（v14/v15 的 PT 支前提现已实证）。

**两条新证据**：① `components.json` **有 Wayback 存档**（CDX ok sha `ca35b3d6…`，`wayback/available` → `20261206100349`，sha `ebbd024e…`），取页遇 host_cooldown（本轮 4 连）——**下轮第一枪**，可给 14 条 name（无 uptime）。
② `web/20261201113128id_/incidents.json`（sha `fcd88d4e…`）首条 `01M8R1HB3Z8JBC95KCZCD4DBJA`「Errors viewing API usage」45.97 min, `impact=none` ⇒ 窗口内事故 **≥11**，none 者零配额。
③ 复证：CDX incidents.json 12-20..12-22 = `[]`；④ 待查异常：12-21 18:18Z history 快照缺 Dec 20 那条（未定论）。

**通道账**：❌ wayback 取页 3 成功后 host_cooldown；❌ arquivo.pt 空正文、commoncrawl TimeoutError、archive.ph global_window_cap、allorigins TimeoutError、eye 探 wayback 失败。
✅ CDX 小口、`wayback/available` 小口本轮均可用（限速较宽）。

**下一步**：冷却后取 `web/20261206100349id_/…components.json` → 填 `resolve_when_inputs_arrive.py` 跑 check1；仍等伙伴回贴 5 个 uptime 值 + 12-18 created_at。

---

## §18 v17（2026-12-22 10:0x）：Wayback 12-06 `components.json` 快照**取到了**，但 1800 字窗在存档上同样成立 → check1 仍「未验」

回执 `notes/wayback_components_json_20261206100349_receipt_2026-12-22.md`（4440B, sha `1404b0d0…`）。

| 调用 | 结果 |
|---|---|
| `web.archive.org/web/20261206100349id_/…/api/v2/components.json` | ✅ ok，bytes **7521**，text_len **1800**，sha `9efe2b08…` |
| `web.archive.org/cdx/…components.json&from=20260101…` | ❌ host_cooldown（repeat 6） |
| `status.openai.com/api/v2/summary.json`（live） | ✅ ok，bytes 7518，text_len 1800，sha `7764dbe9…` |
| `r.jina.ai` × wayback | ❌ 403；`r.jina.ai` × live summary → ❌ host_backoff 3600s |
| `status.openai.com/subscribe` | ❌ 404（路由不存在） |
| `eye.interactive_probe`（本地 HTML 内 fetch 取全文的探针） | ❌ playwright 内核缺失（本轮再证，放弃） |
| `public_web_search(components…uptime)` | ok 但 crossref 4 条全为无关学术文献 |

**窗内逐字（截在第 3 条中间）**：`Chat Completions`（pos 0, id 01JMXBRMFE…）、`Responses`（pos 1）、`Agents`（pos 2, id 01M3Q6W0264T1RJS1YEM47CAQJ, 截断）。7 键、无 `group` 字段 → 前三条为叶形态，与 12-21 live 同构。
**新观测（只记不猜）**：`updated_at` 12-06 快照 = `2026-10-16T20:01:40Z`，12-21 live = `2026-12-10T17:49:03Z`（live `page.updated_at` = `2026-12-10T17:49:04Z`）⇒ 12-10 有一次全表更新。

**判定**：❌ 证伪 §17「拿到 wayback 整份 = 拿到 14 条 name」的期待 —— **1800 字窗是工具层硬窗，存档页同样只回 1800 字符**（live 7318B / wayback 7521B → 都是 1800）。
⇒ check1（affected ⊆ leaves）**仍记「未验 / 无本机通道可及」**，不得写成通过；5 个未知叶 uptime、12-18 created_at 仍缺。

**通道账**：`web.archive.org/web/…id_/…components.json` 再取只会得同前 1800 字（勿重撞）；CDX 本轮 cooldown；r.jina.ai 403/host_backoff 3600s；`/subscribe` 404；eye 内核缺失；live `summary.json` 仍可达（只给前 2 条）。

---

## §19 v17（2026-12-22 12:5x）：组件花名册**会变** → 未知 5 叶的候选名首次出现

增补全文：`deliverables/status_incident_window_l_v17_addendum_2026-12-22.md`（3751B, sha `dd4e7e27…`）。

- **新事实**：CDX `components.json` 2026 全年有月频快照；取到的 2026-01-23 / 03-29 / 04-03 / 2025-04-07 存档头三条各不相同
  （`Video viewing` / `Fine-tuning` / `Files` …），**逐张只回 1800 字**（道具层硬窗仍锁在新版 ~7.1KB 文件上）；
  2023 两张老版仅 1537–1561B，**全量可读**（老版花名册 = `API` 单条）。
- ⇒ `Video viewing`、`Video generation` 等是 2026 年真实存在的组件名、且不在已知 9 叶内 → **5 条未知叶的候选名池首次非空（待证）**。
- **仍不变**：check1「未验」；14 叶 9/14；12-18 created_at 未取到；新试 10 条通道全死（unresolved.json / metrics.json 404、4 个 CORS 代理 401/429/521/超时、timetravel URLError、mojeek 403、grep.app 429）。
- **下一步**：冷却后取 2026-11/12 快照头；伙伴回贴 5 值 + created_at → `resolve_when_inputs_arrive.py` 闭合两处核对；否则正式 checkpoint 收口。

---

## §20 v18（2026-12-22 15:4x）：10-01..12-22 只有 12-06 一张 `components.json` 存档 → 关闭「取 11/12 月快照头」这一步

增补全文：`deliverables/status_incident_window_l_v18_addendum_2026-12-22.md`（2640B, sha `fc6ef37e…`）。

| 调用 | 结果 |
|---|---|
| `public_web_fetch` → `cdx?url=…/api/v2/components.json&from=20261001&to=20261222&fl=timestamp,length,statuscode&limit=40` | ✅ 原文仅一行 `20261206100349 3004 200`（bytes 24，sha `577e4d87…`） |
| `public_web_fetch` → `web/20261206100349id_/…components.json` | ❌ `host_cooldown`（同主机，取 1 次即触发；该页 v17 已证只回 1800 字） |
| `public_web_fetch` → `cdx?url=…/api/v2/&matchType=prefix&from=20261210&to=20261222` | ❌ `host_cooldown`（同主机，停手） |
| `eye.interactive_probe` × wayback（CDX / components.json） | ❌ `eye_url_render_failed`（复现 2–3 次，与 v17「eye 内核缺失」一致，放弃） |
| `public_web_search`（Video viewing / Video generation 组件名） | ok，3 条 arXiv 无关论文 → 无外部镜像 |
| `public_web_search`（12-18 事故标题 + affected components） | 见本轮回执 |

- **关单**：v17 下一步第 1 条「取 2026-11 / 12 快照头」→ 档案里不存在 10-01 之后除 12-06 以外的任何 `components.json` 快照；
  12-10 那次全表更新（`updated_at=2026-12-10T17:49:03Z`）**没有公开存档**。两起事故（12-18 / 12-20）之后再无快照。
- **仍不变**：check1「未验」；14 叶 9/14；12-18 `created_at` 未取到；两起事故 `components[]` 未取到。
- **通道账（勿重撞）**：wayback 主站 CDX 与 `/web/` 共用主机冷却，取 1 次即 `host_cooldown`；1800 字窗在 live / 存档 / jina / translate.goog 一致（工具层硬窗，换通道无效）；
  CORS 代理 4 家、timetravel、mojeek、grep.app、eye、r.jina.ai×wayback 全已证死。
- **收口**：本机通道穷举 → `record_blocker(ask_partner_for_help)` + `checkpoint_phase`，不宣告结案。

---

## §21 v19（2026-12-22 18:4x）：修掉「回贴通道」的隐含死结 —— `evaluate()` 原先吃不下只有 name 的 `components.json`

增补全文：`deliverables/status_incident_window_l_v19_addendum_2026-12-22.md`（3968B, sha `154ae4e2…`）。

**死结（本轮读代码发现，未靠外网）**：`resolve_when_inputs_arrive.evaluate()` 第一句 `if not leaves: WAITING_INPUTS`。
而伙伴回贴的 `components.json` **只有 14 条 `name`、无 uptime**（v5/v17 已证）⇒ 就算伙伴贴回，check1 也永远判不了。

**修法（3 处 patch，均 `exact_patch` 回执）**：
1. `INPUT["names"]` 新槽；`evaluate()` 的「已知叶集合」= `leaves` 名 ∪ `names`；新字段 `check1_name_source`。
2. 自检加 4 条断言：names-only 14 条 → `check1_subset=True` 且 `status=PARTIAL`（不假称 JUDGED）；含非叶名 → False；
   空 leaves + 空 names → `WAITING_INPUTS`（不编造）。`hand.run_sandbox(resolve_when_inputs_arrive.py)` → rc=0 `SELFTEST PASS`（4277B, sha `7d6b5c9a…`）。
3. 新增 `paste_ingest.py`（3927B, sha `828d451a…`, rc=0）：吃两种回贴形态（页头文本行 `Name 99.995%` / JSON `"name":"…"`）。
   首版用 `re` 被 `forbidden_attr:compile` 拒 → 改纯字符串扫描后过。

**本轮取数（全被冷却挡）**：
| 调用 | 结果 |
|---|---|
| `public_web_fetch(urlscan.io/api/v1/search?q=page.domain:status.openai.com)` | ✅ 200，`{"results":[],"total":0}`（该索引近 30 天无此域页面） |
| `public_web_fetch(urlscan ×2 其它 query)` | ❌ `host_cooldown` |
| `public_web_fetch(openai.statuspage.io/components.json)`、`history.rss` | ❌ `global_window_cap` |
| `public_web_fetch(statusgator.com/services/openai)` | ✅ 但为人机验证页（无数据，勿重撞） |
| `public_web_search` ×2 | crossref 噪声 |
| 内联 `hand.run_sandbox`（合成 14 叶文本 → 均值） | rc=0：`mean 99.91893 / round2 99.92 / deficit 1.135pp` —— **合成样例，非真实观测** |

**未验**：`paste_ingest_e2e_check.py`（4258B）未执行（`preflight_boundary_nogo:contract_boundary`）→ 不称端到端已验。
check1 仍「未验」；14 叶 9/14；两起事故 `components[]` 仍缺。

**下一步**：伙伴贴 14 条 name 或含 uptime 的原文 → `paste_ingest.parse_paste` → `to_resolver_input` → `evaluate` 即出 check1/check2。


---

## §22 v20（2026-12-22 22:0x）：发现并修掉 v19 的管道断点 —— `to_resolver_input` 把 `names` 丢了；端到端首次跑通

增补全文：`deliverables/status_incident_window_l_v20_addendum_2026-12-22.md`（4066B, sha `7dcbcd3c…`）。

**断点（读代码发现）**：v19 给 `evaluate()` 加了 `names` 槽，但 `paste_ingest.to_resolver_input()` 返回的 dict
只有 `leaves/affected/t18_min/...` **没有 `names`** ⇒ 伙伴贴回纯 `components.json`（14 条 name、无 uptime）
经管道 → `leaves={}, names=[]` → `evaluate` 仍返 `WAITING_INPUTS`。v19 的「names-only → PARTIAL」只在绑过了 to_resolver 的内联测试里成立。

**修法**：
1. `hand.patch_file(paste_ingest.py)`：`to_resolver_input` 增 `"names": list(parsed.get("names") or [])`（4169B `98ade0ae…`）；
   自检 +断言 E（names 透传）→ 4452B `62a2a100…`。`hand.run_sandbox(paste_ingest.py)` → rc=0 `PASTE_INGEST SELFTEST PASS`。
2. 新 `e2e_check_v20.py`（5066B `169dbb8d…`，无 import 单文件：parse→to_resolver_input→evaluate 逐字同源）
   → `hand.run_sandbox` **rc=0 `E2E PASS`**：
   A 合成 14 叶 → `n_leaves 14 / check2 True / gap -0.0011 / check1 True / status JUDGED`；
   B names-only 3 条 → `check1 True, src=names, status PARTIAL`；C 负例 `Compliance API` → `check1 False`；
   D 空回贴 → `WAITING_INPUTS`。
3. 未动 `resolve_when_inputs_arrive.py`（4277B `7d6b5c9a…` 原样）；v19 的 `paste_ingest_e2e_check.py` 原样留存不删。

**本轮取数**：`public_web_search`（叶名+uptime，5 条）→ ok 但 0 条；`public_web_fetch` 仍 `host_cooldown`（未再打）。
**未验 / 不算成果**：四段均为**合成样例**（Leaf A–E、99.784 皆虚构）；真实 14 叶 uptime 仍 9/14；两起事故 `components[]` 仍缺；
check1/check2 对真实数据仍「未验」。e2e 内 evaluate 是副本，未做自动一致性比对。

**下一步**：伙伴贴回 14 条 name（或含 `Name 99.995%` 的 14 行）→ parse → to_resolver_input → evaluate
→ 期望 `check1_name_source=="names"` 且 `status=="PARTIAL"`（有 uptime 时 `JUDGED`）。
可证伪：若 14 行文本只认出 <14 条 → 叶名含 `_is_name_char` 未覆盖字符，放宽后复跑自检。







