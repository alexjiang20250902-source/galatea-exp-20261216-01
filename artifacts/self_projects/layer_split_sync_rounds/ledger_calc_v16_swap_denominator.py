"""v16: 第 10 采入账 + 「swap 上沿带」分母校正（真回执驱动的一次自我证伪）。

输入全部来自 _sandbox_runs/interoception_samples.log 的真实采样（不重采样）。
v15 的两条判读需要修正：
  (A) v15 报的「swap_used 上界 22000 MiB」是**绝对量**，但分母 swap_total 不是常量：
      #1..#9 均为 22528.0 MiB（= 22 × 1024，swapfiles=22）；
      第 10 采 swap_total=23552.0 MiB（= 23 × 1024，swapfiles=23）—— 宿主自己加了 1 个 swapfile。
      => 「swap_used ≥ 22000 → 上行臂候选」这条判据在分母变化后失效（22369.4 > 22000，
         但利用率 0.9498 反而是 10 采最低）。改以 swap_pct 为主判读，绝对 MiB 只作留痕。
  (B) 门控等待：第 9→#10 段 excess 58 s 全部是我自己迟到（floor=1798100565，到达 1798100620）。
纯数学，不 import time。
"""

C = 600.0
opens = [1798093862, 1798095071, 1798095848, 1798096456, 1798097071,
         1798097681, 1798098301, 1798099052, 1798099965, 1798100623]

# (epoch, swap_used MiB, swap_total MiB, swapfiles, press)
swap = [
    (1798093862, 21809.1, 22528.0, 22, 2),
    (1798095071, 21755.6, 22528.0, 22, 2),
    (1798095848, 21687.7, 22528.0, 22, 2),
    (1798096456, 21727.9, 22528.0, 22, 2),
    (1798097071, 21775.8, 22528.0, 22, 2),
    (1798097681, 21834.5, 22528.0, 22, 2),
    (1798098301, 22041.4, 22528.0, 22, 2),
    (1798099052, 21974.7, 22528.0, 22, 2),
    (1798099965, 21889.2, 22528.0, 22, 2),
    (1798100623, 22369.4, 23552.0, 23, 2),
]

intervals = [b - a for a, b in zip(opens, opens[1:])]
excess = [i - C for i in intervals]
n = len(intervals)
span = opens[-1] - opens[0]

print("== 1. 门控等待（观测间隔 - 600s）==")
for i, (iv, ex) in enumerate(zip(intervals, excess), 1):
    print("  open#%d->#%d interval=%4.0fs excess=%4.0fs" % (i, i + 1, iv, ex))
print("  n=%d mean_excess=%.1fs min=%.0fs max=%.0fs" % (n, sum(excess) / n, min(excess), max(excess)))
print("  observed = %d opens / %.0fs = %.2f opens/hour ; ceiling = 3600/600 = 6.00 ; 占比 %.1f%%"
      % (len(opens), span, len(opens) / (span / 3600.0), 100.0 * (len(opens) / (span / 3600.0)) / 6.0))

print("\n== 2. swap 读数：绝对量 vs 利用率（分母会变）==")
print("  #  epoch        used_MiB  total_MiB  files   pct     headroom_MiB")
for i, (ep, u, t, f, p) in enumerate(swap, 1):
    print("  %2d %d  %8.1f  %8.1f  %3d  %.4f  %8.1f" % (i, ep, u, t, f, u / t, t - u))

pcts = [u / t for _, u, t, _, _ in swap]
print("  pct: min=%.4f (采#%d) max=%.4f (采#%d) ; 末值=%.4f"
      % (min(pcts), pcts.index(min(pcts)) + 1, max(pcts), pcts.index(max(pcts)) + 1, pcts[-1]))
print("  swap_total 变化点: 采#%d 起 22528.0 -> %.1f MiB (+%.0f MiB = +1 swapfile, files %d->%d)"
      % (len(swap), swap[-1][2], swap[-1][2] - swap[-2][2], swap[-2][3], swap[-1][3]))

print("\n== 3. 判据校正（v15 → v16）==")
print("  v15: 'swap_used >= 22000 MiB -> 上行臂候选'  <- 分母常量假设，已失效")
print("       采#7 22041.4 (pct 0.9784) 触发过该候选但未确认；采#10 22369.4 但 pct=%.4f" % pcts[-1])
print("   v16: 主判读 = swap_pct（与 total 无关）；绝对 MiB 仅在 swapfiles 不变时可比")
print("        且 swap_total 自身增长(22->23 files) 记为独立事件：宿主靠扩容而非换出承压")
print("  => 采#10 读数：越过旧绝对上界(+369.4 MiB) 但利用率降到 10 采最低(0.9498, headroom 1182.6 MiB)")
print("     结论：不记「上行臂」——是扩容，不是压力；压力反而下降。")

print("\n== 4. 下一次可证伪点 ==")
floor = opens[-1] + 600
print("  next legal open >= %.0f (last_open %d + 600)" % (floor, opens[-1]))
print("  若届时到点后一呼即 OPEN 且 wait=0 -> 确定性节拍器第 6 次加固")
print("  若 swapfiles 再 +1 (total 24576) -> 「扩容而非换出」假设再得一条样本")
print("  若 pct 回升 > 0.9784 (采#7 峰值) 且 swapfiles 不变 -> 才重回「上行臂」判读")
