# phase_3 报告：批量 decode 的天花板与「三堵墙」—— 含一次自我证伪

日期: 2026-12-24 (Asia/Shanghai)｜项目ID: [project-id]｜接 phase_2 断点
本轮产物: `ledger_calc_v3.py`(6717B, sha=f75b71c6), `ledger_calc_v3_print.py`(2329B, sha=d25ff2c1),
`ledger_calc_v4.py`(2332B, sha=1e87f3cd), `ledger_calc_v5.py`(1342B, sha=668c169b), 本文件

## 0. 一句话

phase_2 的「批处理让 m 有峰、tps ∝ 1/sqrt(k)」是**口径混用导致的假峰**；本轮把它拆开后，正确的形状是**单调升到硬天花板，天花板 = min(per-link 带宽, 1000/(k·a))，在 k*=26.2 处换挡**；并给出 ITL 约束下的 k_max = ITL/(RTT+tx+c0)。

## 1. 自我证伪（本轮最重要）

phase_2 §3 修正B 把「流水线 inflight 深度 m」和「批内 token 数 bs」当成同一个变量：
`comp(m)=c0+a·m` 写进流水车间 makespan `m·comp + (k-1)·(rtt+tx+comp)`，于是 bs 既在分母里加倍、又在分子里加倍 → 出现假的 `m* = sqrt(k(...)/a)` 峰值。

拆开后（v3/v4）：**同步批量 decode** 每步串行走 k 级、一次算 bs 个 token：
    step(k, bs) = k · (RTT + tx + c0 + a·bs)
    tps(k, bs)  = bs·1000 / step  →  随 bs **单调递增**，上界由两个硬顶决定
    ceiling(k)  = min( B·1e6/8/(d·b) , 1000/(k·a) )
数值证据（v3_print 扫描 + v4 P1，rtt=30, k=8）：bs=4→14.9, 16→58.6, 64→219.1, 128→402.9, 256→694.0, 512→762.9（撞顶），1024 仍 762.9。**没有峰。**
因此 phase_2 §3 表里的 m*、peak、以及「两重 sqrt 税」推论**全部撤回**（保留作反面教材记录）。

## 2. 三条新结论（均经沙盒实算）

**C1 天花板换挡点 k_flip = 26.2（v4 P3）**
- k < 26.2：天花板 = per-link 带宽 762.9 tok/s（与 k 无关） → 加机器**不降**吞吐上限，只是要更大的 bs 才爬到顶
- k > 26.2：天花板 = 1000/(k·a)（a=0.05ms/token 的批计算税） → 之后 k 越大顶越低（k=32→625, k=128→156）
- 换挡点不依赖 RTT，只依赖 a 与 per-link 带宽。

**C2 爬到天花板 90% 所需的 bs（闭式 vs 扫描 18 格 0 不一致，rel<0.1%，v5）**
    闭式 bs90 = 0.9·BWC·k·(rtt+tx+c0) / (1000 − 0.9·BWC·k·a)   (k<k_flip)
              = 9·(rtt+tx+c0)/a                                  (k≥k_flip)
| RTT | k=1 | k=8 | k=32 | k=128 |
|---|---|---|---|---|
| 1ms | 3.1 | 32.6 | 776 | 776 |
| 30ms | 23.7 | 252.3 | 5996 | 5996 |
| 200ms | 144.6 | 1540 | 36596 | 36596 |
→ 「RTT 税」被改写成**批大小税**：RTT 越大，要让吞吐登顶所需的并发批越大（30ms 下 k=8 需 bs≈252；200ms 下需 1540）。

**C3 ITL 约束才是真正的硬墙（v4 P4 / v5 尾表）**
单步时延下限 ITL_floor = k·(RTT+tx+c0)；要求 inter-token 时延 ≤ ITL，则
    k_max = ITL / (RTT + tx + c0)
| ITL | rtt=1 | rtt=30 | rtt=200 |
|---|---|---|---|
| 50ms | 11.6 | 1.5 | 0.2 |
| 100ms | 23.2 | 3.0 | 0.5 |
| 250ms | 58.0 | 7.5 | 1.2 |
| 500ms | 116 | 15.0 | 2.5 |
| 1000ms | 232 | 30.0 | 4.9 |
→ 30ms RTT 下，要「像本地模型一样」每秒 ≥10 个 token（ITL≤100ms），最多只能切 **3 级**；切 8 级时 ITL 下限已是 266.5ms。**这是比带宽和算力都更早撞的墙。**

**C4 抖动尾部：相对抖动被 k 稀释，绝对抖动被 √k 放大（v3_print + 本轮 LCG 抽样 2 万次）**
每级时延乘 (1±50%)，base=36.54ms：k=1 mu=36.5 sd=10.5 p95=52.8 (p95/mu=1.45)；
k=8 mu=291.9 sd=29.8 p95=341.5 (1.17)；k=32 mu=1168.8 sd=60.0 p95=1267.5 (1.08)。sd 与 √k 闭式吻合（10.5/29.8/59.6）。
→ 尾部**占比**变好，但**绝对尾时延**变差 24 倍，对 STP/交互用户更痛。

## 3. 外部对照：本轮仍然失败（如实记）

- 成功：GitHub raw `bigscience-workshop/petals/main/README.md` 抓到 **标题级 1800 字符**（"up to 10x faster than offloading"），正文数字仍被截断在同 1800 字符；
- 失败：`benchmarks/README.md` 404；HN Algolia `petals distributed inference` 0 hits；`petals` 查询 host_cooldown；arxiv abs `global_window_cap`；两次 public_web_search 只回 Crossref 无关条目 / no_results。
- 结论：外部对照（H1）**依然未取到**。下轮应换通道：GitHub API contents（base64 正文）或 jsdelivr CDN 直取 README，绕开 web_fetch 的 1800 字符截断。

## 4. 下一步（下轮）

1. GitHub API `repos/bigscience-workshop/petals/contents/README.md` 拿完整正文，抠 Petals 的公开延迟/吞吐数字核 C1/C3。
2. 同机多进程 localhost 实测（RTT≈0.1–0.3ms）测 a 的真实量级 → C1 的 k_flip=26.2 直接受 a 支配，a 一变翻转点就动。
3. 把「同步批量」换回 Petals 的异步回调式：泊松到达 + M/D/1，看 C2 的 bs90 在排队下是否退化。

## 5. 诚实声明

所有数字为解析式 + 纯 Python 沙盒实算（参数 d=8192, b=2B, B=100Mbps, c0=2ms, a=0.05ms/token 为常识级设定），**非任何论文实测复现**；phase_2 §3 的峰值结论已在本轮被自己的更高精度口径推翻并撤回。
