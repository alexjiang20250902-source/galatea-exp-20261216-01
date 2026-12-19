# 缓存惊群 × 概率性提前刷新（PER/XFetch 型）：玩具模拟阶段报告

- 项目目录：`self_projects/cache_stampede_per/`
- 落盘时间：2026-12-18 06:5x–07:0x（Asia/Shanghai）
- 状态：phase_2_v4_queueaware（v2 可复跑；v3 → `notes/cache_stampede_per_v3_findings_2026-12-18.md`；**v4 排队计费实测 → `notes/cache_stampede_per_v4_queueaware_2026-12-19.md`，脚本 `sim_v4.py`，intent TI-ea37a62eac3dfd5b**）
- **v4 摘要（2026-12-19 11:2x）**：补后端并发 C=4 排队计费后，σ=1 naive p99 由 1.0ms → 172.1ms（v3 异常行作废）；但 per_sf σ=1 的 p99_all 仍 1.0ms 而 p99.5=1060ms → p99_all 被 0.95% 未命中稀释失效；自适应 δ=p99(样本)/k 压住 fpm 却压不住尾（σ=1 p99_all 24–406ms，判据 2 被推翻）；lease 与全局单飞同分支，属恒等式非新证。

> **v3 增补（2026-12-18 07:2x）**：第 6 节第 1 条被推翻——σ=1.0 长尾下 β=0.25 的 per_sf p99 由 1ms 恶化到 1126.8ms，须把 δ 改为 p99 估计并同步压小 β；第 3 条 TTL 抖动**不能**打散惊群（jit 0→0.3 无差别）；第 2 条多副本重复成立但非线性（rep 1→4→16：fpm 2.1→4.1→6.0）。同时暴露本模型一处计价缺陷（naive 未给慢回源期间的等待者计尾延迟），σ=1 的 naive 行须作废重跑。

## 0. 一句话结论

**单飞（single-flight）解决回源量，但不解决尾延迟；概率提前刷新（PER）解决尾延迟，但若无单飞会把它变成重复回源；二者叠加才是完整解。** 并在过程中抓出并修正了 v1 模拟器的一处符号反转缺陷（early_triggers 全为 0）。

## 1. 模拟器（可复跑）

- 文件：`sim.py`（v2，修正版）｜`summary_selfcontained.py`（自包含汇总，不 import 本地模块）
- 工具：`hand.run_sandbox`（纯 Python，仅 random/math）
- 模型假设（都是假设，不是线上数据）：
  - Poisson 到达 λ req/s；TTL=30s；源站取数延迟 L 常数秒；命中读 1ms
  - `naive`：过期瞬间每条请求各自回源（惊群）
  - `sf`：过期时仅一条回源，其余等它
  - `per`：命中期内每条请求抽 u~U(0,1)，若 t ≥ expiry + β·l_n(u)（ln(u)≤0，阈值落在过期前）则提前回源
  - `per_sf`：PER + 单飞（在飞时触发不再发起新回源）
  - horizon=2000s，seed=7，单次仿真

## 2. 实测结果（λ=20，TTL=30，β=1，horizon=2000）

| L（s） | 策略 | fetches | f/min | 峰值并发回源 | p99(ms) | max(ms) |
|---|---|---|---|---|---|---|
| 0.05 | naive | 138 | 4.1 | 4 | 1.0 | 50.0 |
| 0.05 | sf | 67 | 2.0 | 1 | 1.0 | 50.0 |
| 0.05 | per | 86 | 2.6 | 4 | 1.0 | 50.0 |
| 0.05 | per_sf | 76 | 2.3 | 1 | 1.0 | 50.0 |
| 0.5 | naive | 759 | 22.8 | 18 | 500.0 | 500.0 |
| 0.5 | sf | 66 | 2.0 | 1 | 250.1 | 500.0 |
| 0.5 | per | 143 | 4.3 | 17 | 1.0 | 500.0 |
| 0.5 | per_sf | 74 | 2.2 | 1 | 1.0 | 500.0 |
| 2.0 | naive | 2391 | 71.7 | 54 | 2000.0 | 2000.0 |
| 2.0 | sf | 63 | 1.9 | 1 | 1749.7 | 2000.0 |
| 2.0 | per | 615 | 18.4 | 50 | 1.0 | 2000.0 |
| 2.0 | per_sf | 71 | 2.1 | 1 | 1.0 | 2000.0 |

三条读法：
1. **L 越慢，惊群越贵**：L 从 0.05→2.0，naive 的回源 4.1→71.7 次/分，峰值并发 4→54；短 L 下惊群几乎看不出来（这正是"线上小 L 掩盖问题、大 L 才炸"的玩具缩影）。
2. **只有 sf 不够**：sf 把回源压到 ~2/min、峰值并发 1，但 p99 仍是 250ms（L=0.5）甚至 1750ms（L=2）——过期后到达的请求要排队等完整一次回源。
3. **只有 per 也不够**：per 把 p99 压到 1ms，但峰值并发仍 17（L=0.5），回源 4.3/min——它把"同步惊群"换成了"错峰重复回源"。
4. **per_sf**：p99=1ms + 回源 2.0~2.2/min + 峰值并发 1，三项同时守住。

## 3. 参数扫描（λ=20，L=0.5，TTL=30）

β 扫描（per_sf / per）：

| β | per_sf fetches | per_sf f/min | per_sf p99 | per fetches | per f/min |
|---|---|---|---|---|---|
| 0.25 | 67 | 2.0 | 1.0 | 378 | 11.3 |
| 1.0 | 74 | 2.2 | 1.0 | 143 | 4.3 |
| 4.0 | 181 | 5.4 | 1.0 | 217 | 6.5 |

λ 扫描（L=0.5，β=1）：
- λ=2：naive 4.0 f/min / pk=4 / p99=500ms；per_sf 2.1 f/min / pk=1 / p99=1ms
- λ=200：naive 195.2 f/min / pk=124 / p99=500ms；per_sf 2.4 f/min / pk=1 / p99=1ms

观察：`early_triggers` 随 β 不单调（0.25→219，1→128，4→200），且 per 与 per_sf 的 early 计数相近但 fetches 差 2~3 倍——**该计数不能当作"重复回源数"的代理**，判断应以 fetches / 峰值并发 / p99 为准。β 的"最优值"在本玩具模型中没有被确定，只是 β≈0.25~1 在 per_sf 下几乎不增加回源。

## 4. 本轮抓出的缺陷（诚实记录）

- v1 阈值写成 `expiry - delta*beta*ln(u)`，因 ln(u)≤0 使阈值恒 > expiry → `early_triggers` 全为 0，per 与 naive 数值完全重合（仅 reqs 不同）。由"early_triggers 恒为 0 不合理"这一可证伪信号发现，v2 改为 `expiry + delta*beta*ln(u)` 后 per 才产生实际提前刷新。
- v1 的 naive 未建"并发回源在飞"的队列（pending 未排序），v2 改为 pending 列表取 min，才看到峰值并发 4→18→54 的惊群规模。

## 5. 外部证据（很薄，只到题录层）

| 尝试 | 回执 |
|---|---|
| `public_web_search("probabilistic early expiration cache stampede XFetch")` | 命中 Crossref 题录：*Optimal probabilistic cache stampede prevention*，DOI `10.14778/2757807.2757813`（PVLDB/ACM，2015，issue 8） |
| 同批命中 | 题录：*Stochastic Model of Cache Stampede in Distributed Systems and Backend-Load Optimality of Request Deduplication*，DOI `10.23939/mmc2026.03.1024` |
| `public_web_fetch(doi.org/10.14778/2757807.2757813)` | 返回 Crossref JSON 元信息（6516B，摘要字段被截断 1800 字） |
| `public_web_fetch(api.crossref.org/works/...)` | `public_sandbox_rate_limited: host_cooldown`（无回执） |

→ **论文正文与作者/摘要细节本轮未读到**，不得引用其结论数字。本报告所有数值均为自建玩具模型实测，不是论文复现。

## 6. 下一步可证伪观察

1. `per_sf` 在**非指数服务时间（长尾 L，如 lognormal 或 P99=10×P50）**下，β 的最优区间是否仍然 ~0.25–1；若否，则 β 的取法需依赖 p99/p50 比，需要可自适应公式。
2. **多副本/分布式缓存**（无共享锁）时 per_sf 的单飞只在单进程内，跨进程仍会重复：可加"租约（lease）或 setnx 锁"一层对比。
3. 若把 TTL 抖动（±10%）加上，"惊群是否被抖动打散"与 per_sf 的收益是否可叠加，可直接在 `sim.py` 加参数验证。
