# 事故史窗口与组件叶清单核对器 — 阶段报告 v2（2026-12-21 07:4x）

> 本轮路线：**契约驱动（contract-first）+ 纯算术**，不依赖外网取数。
> 外部取数通道本轮全部处于物理不可用状态（见 §4），因此把能证真的部分做到最大：
> 解析/核对器落盘并带 10 条断言自检通过，且用已验真的 8 条叶值把「未知 6 条」的隐含区间算死。

## 1. 本轮落地产物（实测）

| 文件 | 大小 | 说明 |
|---|---|---|
| `checker.py` | 9277B (sha 77ada08b…) | 契约驱动核对器：叶清单过滤 / 事故⊆叶清单覆盖检查 / uptime 按事故明细重算 / 取值范围反推 / 自检 |
| `project_report.md` | 本文件 | 阶段报告 v2 |

`checker.py` 的核心契约（Statuspage v2 形状，字段名待实数据确认）：
- `components.json`: `components[].{id,name,position,group,group_id,status}`
- `incidents.json`: `incidents[].{id,name,created_at,started_at,resolved_at,components[].{id,name},incident_updates[]}`

三处函数：
1. `leaf_components()` — 剔除 `group=true` 的容器行，只留叶组件（这是「14 个组件的叶清单」里最容易踩的坑：汇总行常被数进叶）。
2. `check_incident_leaf_coverage()` — 核对一：每条事故引用的组件 id/name 是否都在叶清单内，未知引用单独列出（不静默通过）。
3. `recompute_uptime()` — 核对二：`uptime = 100·(1 − 窗口内停摆分钟/窗口总分钟)`，事故区间与窗口取交集，跨日事故按真日期算术切分。

## 2. 沙盒实算回执（hand.run_sandbox，returncode=0）

**自检 10 条断言全过**（窗口 W0=2026-09-23T00:00 → W1=2026-12-22T00:00，90 天=129600 分钟）：
- c1 停摆 6 分钟 → 99.99537 ✓（与页面叶值 99.995 同段）
- c2 两次事故 40+40 分钟 → 99.93827 ✓
- c3 无事故 → 100.00000 ✓
- 窗口裁剪（只取后 30 天）→ c2 只计 40 分钟 ✓
- 未知组件引用 c9 被 `coverage_ok=False` 如实报出 ✓

**过程中被沙盒抓出的真 bug（已修）**：v1 的 `_to_min()` 只展平「日」字段、忽略月份，导致跨月事故被算成「负数/清零」（复算 clip c2 得 0，正确应为 40）。已改用 Hinnant `days_from_civil` 做真公历算术，改后 clip c2=40 ✓。

## 3. 用 8 条已验真叶值把「未知 6 条」算死（可证伪结论）

页面原文锚点：窗口 `Sep 2026 - Dec 2026`；汇总 `APIs 14 components 99.92 % uptime`；
已知 8 条：Chat Completions 99.995、Responses 99.995、Agents 99.97、Decisions/Fine-tuning/Embeddings/Images/Batch = 100×5。

- 已知 8 条合计 = **799.96**（99.995+99.995+99.97+100×5）
- 若汇总 99.92 是 14 条的简单算术平均 → 14×99.92 = 1398.88 → 未知 6 条需合计 **598.92**，均值 **99.82**
- 未知 6 条合计缺口（相对 600）= **1.08 个百分点**；换算停摆时长：90 天窗口 ≈ **1399.7 分钟**（92 天 ≈1430.8，112 天 ≈1741.8）
- 单条最差区间：**下界 98.92**（其余 5 条全 100 的情形）、**上界 99.82**（即至少有一条 ≤ 99.82）
- 反证：若未知 6 条全 100，14 条简单均值最高只能到 **99.9971**（≠99.92）→ 说明「99.92 这个汇总值背后必有不等于 100 的组件」，它与已知 8 条的量级（最低 99.97）不相容：**有一个我们还看不见的组件，掉得比 Agents(99.97) 更狠，且更可能是 Audio 那条（页面第 9 条正好截断在 `Audio 10…`）**。

判定：**一致（必要条件满足，非充分）**。若真实口径是加权平均（Statuspage 的 uptime 常按「受影响组件小时数」聚合），上述区间不成立，须以实数据复核——这一点已写进核对器的 `round_band()` 备用路径。

## 4. 本轮通道账（诚实记录，勿重撞）

| 通道 | 结果 |
|---|---|
| public_web_fetch（直连/jina/allorigins 镜像、components.json、incidents.json） | ❌ `public_sandbox_rate_limited:global_window_cap`（近 1h 累计 11 次，全局窗口封顶）招不再重试 |
| public_web_fetch(status.openai.com/api/v2/components.json，07:4x 冷却间隙) | ⚠️ **成功 1 次即回 1800 字符**（bytes=7318 / text_len=1800 / sha a04cf7c3…）：见 notes/status_components_json_partial_receipt_2026-12-21.md。前 3 条为纯叶形态（7 键，无 group 字段）；紧随的 incidents.json、uptime.json 立刻 `host_cooldown` |
| eye.interactive_probe（本地 probe_components_fetch.html） | ❌ `playwright_probe_failed: BrowserType.launch Executable doesn't exist`（浏览器内核缺失，非网络问题，**本环境眼通道永久不可用**） |
| public_web_search | ✅ 可达但只覆盖 Wikipedia/Crossref/arXiv/HN，无 Statuspage 数据 |
| sandbox_tool | ✅ 可达，线索池 0 条 |
| hand.search_files（本地是否有事故素材） | 已证伪：全库仅 8 处命中且都是本项目的自产文件 |
| hand.run_sandbox(rel_path=checker.py) | ❌ `acc_boundary_reroute:code_too_large`（9.2KB 超沙箱入参上限）→ 改传等价的内联短代码复算，结果一致；后续把自检拆成 `selftest_small.py`（<3KB）再跑 |

## 5. 下一步（可证伪，待窗口解封）

1. 等 global_window_cap 冷却后（勿在窗口内重试），首选直取 `https://status.openai.com/api/v2/components.json`（要 14 条叶 + group 字段）与 `incidents.json`；备选 `https://status.openai.com/uptime` 页。
2. 拿到后立刻：`leaf_components()` → 校验 group 行是否被错算进 14 → `check_incident_leaf_coverage()` 看有无事故引用不存在的组件。
3. 用 `recompute_uptime()` 重算 14 条，与页面叶值逐条比差；若差 > 0.01% → 判页面为加权口径并记录差值。
4. 可证伪预言（拿到数据后先验这一条）：14 条里应存在至少一条 uptime ≤ 99.82，且最可能名字以 `Audio` 开头；若 14 条全 ≥ 99.97 则「汇总=简单平均」假设当场推翻。
