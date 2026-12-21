# 事故史窗口与组件叶清单核对器 — 阶段报告 v3（2026-12-21 08:3x）

> 本轮进展：**首次拿到真事故记录**（incidents.json 1800 字符窗 + 单起事故详情页原文）。
> 凭此修掉 checker 的一个真实契约 bug，并把「未知 6 条」的缺口第一次化成「分钟数」。
> 仍未闭合的：`components[]` 明细（两条核对都卡在这一字段）与全量 14 条叶值。

## 1. 本轮新验证真的事实（含回执指纹）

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

## 5. 下一步（下轮冷却后，按序做，勿连撞）

1. `https://status.openai.com/api/v2/incidents/01MA8FJX2WRMQ34T4AB3ATABZZ.json` —— 单起端点体积小，
   1800 字符窗**最可能一次覆盖 `components[]`**（拿到即能跑 `check_incident_leaf_coverage()` 的一半）。
2. 备选：`history.rss`（XML 条目短，一窗能读 2~4 条 title/pubDate/description）。
3. 拿到全量 14 条叶 uptime 后：`recompute_uptime()` 逐条比差 → 差 >0.01% 则判加权口径并记录；
   同时验 v2 的预言（是否存在 ≤99.82 且名以 `Audio` 开头）与 §2 的判别式（缺 70.7/125.2 分钟）。
4. 若多轮仍取不到 `components[]`：按「环境边界」在 §4 结案，核对一的覆盖率结论改标为「未验」而非「通过」。
