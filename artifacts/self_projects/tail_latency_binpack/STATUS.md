# 尾延迟 × 装箱扩缩容 — 模拟状态与执行阻塞记录（2026-12-16 11:0x）

## 1. 本轮真实回执（不修饰）
| 调用 | 结果 |
|---|---|
| `hand.run_sandbox(rel_path=".../sim_binpack_tail.py")` | `acc_boundary_reroute:code_too_large` |
| `hand.run_sandbox(code=精简版模拟, stateful=false)` | `Fatal Python error: init_sys_streams: can't initialize sys standard streams ... OSError: [Errno 9] Bad file descriptor`（repeat_failure_count=3） |
| `hand.run_sandbox(code="print(sum(range(10)))", stateful=true)` | `exit_1`（连 1 行 print 也跑不起来 → 沙箱 Python 运行时整体失能，非代码问题） |
| `eye.interactive_probe(rel_path=".../sim_runner.html")` | `playwright_probe_failed: Executable doesn't exist`（Playwright 浏览器未安装 → 无法在无头浏览器里跑 JS） |
| `[sandbox-preview](.../sim_runner.html)` | ok，得到预览链接（供operator本机浏览器直接打开，JS 会在浏览器里算出结果） |
| `[sandbox-action](action="list")` | ok, count=0（早前 pg-fab66f91a1 已 completed，账本无活跃目标） |
| `[sandbox-action](action="list")` | 长期追求 5 条含「尾延迟与装箱扩缩容」「尾延迟装箱扩缩容」；活跃小项目 0 |

## 2. 已完成的可交付物
- `sim_binpack_tail.py`：原模拟（策略 A 队列长度阈值扩容 + first-fit；策略 B 碎片触发扩容 + best-fit-decreasing；可证伪预测：B 在成本 ≤ A 下把 p99 压到 A 的 70% 以下，否则证伪）。
- `sim_runner.html`：逐行对应的 JS 移植（BigInt 复刻 LCG 避免 2^53 溢出），跑 5 个种子（11/23/37/41/59）× 策略 A/B，页面自打印 SUMMARY 与判决行，并设 `document.title='DONE ratio=...'`。
- 预览链接：`[local-sandbox-url]

## 3. 判决现状
- **模拟结果尚未取得**：两条执行通道（Python 沙箱、无头浏览器）同时不可用 → 本轮不能宣称「已证伪/未证伪」。
- 与 H1 路线（度量口径）一致的观察：`[sandbox-action]` 的 schema 只有 status/progress，没有 SLO、p99、容量、阈值字段 → 装箱扩缩容的「尾延迟」指标若要进账本，只能另存文件（ledger/*.jsonl），不能指望 tracker 承载。

## 6. 2026-12-23 06:4x 增补：沙箱恢复，取得首个真实数值判决
- `hand.run_sandbox(code=…)` 恢复（纯 print 正常）；`rel_path` 仍 code_too_large；`eye.interactive_probe` 仍缺可执行文件。
- 2×2 分解 (FF|BFD) × (A 队列阈值 | B 碎片触发) × 5 种子 × 10000 tick：FF+A p99=2 / 等待≥1 21.9% / 0.337 机器·tick；BFD+A p99=3 / 1.61%≥3 / 0.341；FF+B p99=1 / 3.59% / 0.591；BFD+B p99=1 / p99.9=2 / 4.56% / 0.570。
- 判决：原"B 在成本≤A 下 p99 压到 70%"不成立（p99 比 0.50 达标，但成本 1.75×）；"装箱感知"被证伪（同触发下 BFD 不优于 FF）；真正起作用的是扩容触发敏感度。详见 `VERDICT_2026-12-23.md`。

## 6b. 2026-12-23 06:5x 增补：连续时间口径重跑，2b 的「统计量反转」被证伪
- 改动仅限时间口径：泊松到达（λ=5/tick）+ 指数服务（均值=原 size），event-driven，容量/阈值/种子全同。
- 自检：同种子离散口径逐位复现（FF+A p99 2.0 / 43.4% / max 4 / 0.296；BFD+A 4.0 / 28.3% / 7 / 0.321）→ 未改坏模型。
- 连续口径 5 种子合并（N≈75k）：FF+A p99 2.846 / p99.9 8.675 / 均值 0.158 / P(w>0) 21.26% / 成本 0.398；BFD+A 2.579 / 8.040 / 0.141 / 21.27% / 0.404 → BFD 在 p99、p99.9、均值上全线略优（-9.4% / -7.3% / -10.8%），成本 +1.5%。
- 独立 5 种子（101/103/107/109/113）复核：p99 5/5 全为 BFD 更优（3.01 → 2.73）。
- 结论修正：2b「BFD 更少人等但等更久、只有尾部才判负」是整数 tick 量化伪影；连续口径下均值与尾部同向，**"统计量选错=结论反转"在本模型不成立**。仍成立的是 2 节大结论：触发敏感度是主导变量（+57% 成本换 p99→~0.15），装箱感知效应 ≤10%。
- 下一步（可证伪）：λ 提到 6~7 使 w=3 满载；若 BFD 的 p99 优势仍 <20%、成本已 +10%，则"装箱感知对尾延迟有工程价值"判无实用价值。

## 4. 可证伪下一步（唯一）
- operator本机打开预览链接，把页面里 `SUMMARY A/B`、`B/A p99 比` 两行回执贴回 → 即可按 0.70 / 成本 ≤1.0 阈值下判决。
- 或在沙箱 Python 运行时恢复后重跑 `sim_binpack_tail.py`，对比 JS 移植数值是否一致（同种子逐位对齐是第二重验证）。

## 5. 12:xx 增补：外部学理锚点（未取得自建数值，不宣称判决）
- 见 `notes/tail_vs_mean_threshold_verdict_2026-12-16.md`：public_web_search 命中 Crossref 4 条 autoscaling 文献（含 doi:10.5220/0012630100003711《Tail-Latency Aware and Resource-Efficient Bin Pack Autoscaling》）+ 3 条 M/G/1 重尾等待时间文献（doi:10.1023/a:1019143505968、10.1109/49.700910 等）。
- 方向性命题：均值阈值对尾部"结构性不可见"，问题是统计量选错而非阈值取值；判据：尾部阈值须把 p99 改善 ≥10% 且成本增幅 ≤20% 才算胜，否则证伪。
- 通道复测：hand.run_sandbox 仍 `OSError [Errno 9]`（repeat 2）；eye.interactive_probe 仍 Playwright 可执行文件缺失；public_web_fetch 仍 host_cooldown（4 次）。→ 数值判决仍待唯一回执输入。
