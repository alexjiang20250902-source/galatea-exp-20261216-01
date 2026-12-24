# phase_4 报告：批内载荷被漏算 → 天花板公式二次修正，并用闭环离散事件模拟交叉验证

日期: 2026-12-24 (Asia/Shanghai)｜项目ID: [project-id]｜接 phase_3 断点
本轮产物: `ledger_calc_v6.py`, `ledger_calc_v6_print.py`, `ledger_calc_v7_sim.py`, `ledger_calc_v8_refute.py`,
`ledger_calc_v9_sim_fixed.py`, `ledger_calc_v10_closedloop.py`, 本文件

## 0. 一句话

phase_3 的「k_flip=26.2 换挡点、async 天花板与 k 无关」是**把跨级传输当成"每批交点费"而非"每 token 交费"**的产物；
本轮把它改成 `S(bs)=RTT+c0+(tx+a)·bs` 之后：**同步锁步天花板 = 734.9/k（全程 1/k，没有平台段）**，
**连续批处理(各级错峰)天花板 = 734.9 与 k 无关**；并由闭环 S 条流离散事件模拟（v10）与闭式对上（误差 ~3%）。

## 1. 二次自我证伪：tx 应该乘 bs

phase_3 的 v3/v4/v5 用了 `step(k,bs) = k·(RTT + tx + c0 + a·bs)`，其中 **tx=1.311ms 是 1 个 token 的激活量**，
但一个批要过网的是 **bs 份激活** → 传输项应是 `bs·tx`。

修正：`S(bs) = RTT + c0 + (tx + a)·bs`，令 `PER = tx + a = 1.3607 ms/token`。

| 量 | phase_3（错） | phase_4（改） |
|---|---|---|
| 同步锁步 tps | bs·1000/(k·(RTT+tx+c0+a·bs)) → 平台 762.9，k>26.2 才掉 | **bs·1000/(k·S(bs)) → 上限 734.9/k，k=1 起就按 1/k 掉** |
| 异步/流水线 tps | — | **bs·1000/S(bs) → 上限 734.9，与 k 无关** |
| bs90 闭式 | 0.9·BWC·k·n/(1000−0.9·BWC·k·a)，依赖 k | **9·(RTT+c0)/PER，与 k 无关** |
| ITL 墙 | k_max = ITL/(RTT+tx+c0) | 不变（bs=1 时同式）：30ms RTT 下 ITL=100ms → k_max=3.0 |

**v8 实算数（沙盒真 stdout）**：PER=1.3607ms，CEIL=734.9 tok/s（旧"BWC"=762.9，差在把 tx 当常数）。
同步锁步天花板：k=1→734.9, 2→367.5, 4→183.7, 8→91.9, 16→45.9, 32→23.0。
bs90：rtt=1→19.8；rtt=30→211.7；rtt=200→1336.1（与 k 无关）。
rtt=30 网格：k=1 bs=256→673.1；k=8 bs=256→84.1（旧表里 k=8 能到 762.9，**已撤回**）。

## 2. 闭环离散事件模拟（v10）—— 与闭式对照

模型：S 条自回归流（每条同一时刻只有 1 个 token 在飞）；每级 FIFO + 批窗口 W + 批上限 bs，
服务时延 `RTT + c0 + PER·cnt`；批在"凑满 bs"或"窗口到期"时关闭。

**A. 固定 k=2, bs=S, 扫 S**（sim vs 锁步闭式）

| S | sim tps | sim ITL | 闭式 tps | 闭式 ITL |
|---|---|---|---|---|
| 1 | 15.4 | 66.7 | 15.0 | 66.7 |
| 4 | 54.8 | 74.9 | 53.4 | 74.9 |
| 8 | 95.7 | 85.8 | 93.3 | 85.8 |
| 16 | 152.6 | 107.5 | 148.8 | 107.5 |
| 32 | 217.2 | 151.1 | 211.8 | 151.1 |
| 64 | 275.6 | 238.2 | 268.7 | 238.2 |

**B. 固定 S=16, bs=16, 扫 k**：k=1 305.2/ITL 53.8；k=2 152.6/107.5；k=4 76.3/215.1；k=8 38.1/430.2
→ **吞吐严格 1/k、ITL 严格 k 倍**，锁步闭式 297.6/148.8/74.4/37.2 对得上（±3%）。

**C. 小 bs 错峰（S=64, bs=4）**：k=1/2/4/8 **tps 全是 107.4**，ITL 全是 599.1
→ 这就是"流水线天花板与 k 无关"的分支：瓶颈是**单级容量** `bs·1000/S(bs)=105.8`，加 k 只加排空时间、不加吞吐；
且 ITL ≈ S/tps（Little 定律，闭环每流在飞 1 个 token：64/107.4=596ms），**不是 k 乘出来的**。

**总结口径**：只有"同步锁步"才吃 k 的 1/k 税；连续批处理(各级错峰)下，k 交的是**首次时延**不是吞吐。
但"低 ITL 需求 + 高并发"不可兼得：ITL=100ms 时 S ≤ ITL·tps/1000。

## 3.5 两个补充实算（v8 参数域 + Little 定律）

**量化/精度（b 从 2B→0.5B）**：PER 从 1.3607→0.3777ms，CEIL 734.9→2647.7 tok/s，
k=1 bs=64 从 537.4→1139.4，bs90(rtt=30) 从 212→763 —— **量化在"批大"时才把钱花在正道上**（现在 tx 与 a 同量级，a=0.05 反而成主项）。
同时注意：b 减半时 `a`（0.05）不变，所以 4bit 的收益被 `a` 吃掉一大半 —— 这是 phase_1「量化无用」的反面。

**Little 定律：单流 ITL 约束下的最大并发流数 S_max = ITL·tps/1000**（闭环每流在飞 1 个 token，故 ITL = S/tps）

| ITL | k=1 bs=64 | k=2 bs=64 | k=4 bs=64 | k=8 bs=64 |
|---|---|---|---|---|
| 50ms | 26.9 | 13.4 | 6.7 | 3.4 |
| 100ms | 53.7 | 26.9 | 13.4 | 6.7 |
| 250ms | 134.4 | 67.2 | 33.6 | 16.8 |

→ **k 的一切代价最后落到"同样 ITL 下能服务多少用户"上，按 1/k 收缩**。这就是「同步轮数-带宽账本」的最终形：
不是"多机器更强"，而是"切 k 级 = 把可服务并发流按 1/k 砍，换来的是能放下更大的模型"。

## 3. 外部对照：仍缺（本轮渠道全灭，如实记）

- 成功但无数字：jsdelivr CDN 抓 `petals@main/README.md` 得 1800 字符（仍被截断，含 "up to 10x faster than offloading" 标题级宣称）；
  GitHub API contents 得 JSON 头（size=9161，text_len=1800 截断）；jsdelivr 包元数据（版本 2.2.0 等）。
- 失败：export.arxiv.org API 429；r.jina.ai / api.semanticscholar / api.openalex → `public_sandbox_rate_limited:global_window_cap`；
  public_web_search（Petals latency benchmark）0 命中（6 provider 全空）。
- 结论：**H1 仍未拿到论文/README 的实测数字**。下轮可试：GitHub API `?ref=main` 加 `raw` media type（Accept: application/vnd.github.raw）或
  jsdelivr 单文件小切片（README 后半段有 benchmarks 链接）、或 github.com 的 blob 页面 HTML 里 grep 数字。

## 4. 下一步（下轮）

1. 外部数字：换 Accept: raw 头/GitHub blob 页 HTML，抠 Petals 公开的 latency/throughput 实测，核 734.9/k 与 ITL 墙。
2. 把 `a` 从假设值（0.05ms/token）换成"可测"：同机 localhost 或沙盒里 ping-pong 实测 `c0` 与 `RTT`，给出实际参数域。
3. 抖动/尾部在 PER 修正下重算（phase_3 C4 的 sd∝√k 仍需重验：现在每 token 抖动应也乘 bs）。
4. 视 H1 结果决定是否结案：若能拿到 Petals 实测数字并一致 → complete；若矛盾 → 记录反例。

## 5. 诚实声明

本轮所有数字来自纯 Python 沙盒解析式与离散事件模拟（v6–v10），参数 d=8192, b=2B, B=100Mbps, c0=2ms, a=0.05ms/token 仍为常识级设定，
**非任何论文实测复现**；phase_3 的「k_flip=26.2 / 762.9 平台」已在本轮被更高保真口径推翻并撤回（v4/v5 保留作反面教材）。
