"""v19: 第 14 采（17:14:06，真回执）入账 —— v16/v17 两条分支的第三次前瞻检验。

第 14 采读数（hand.lab_exec 真 stdout，rc=0）：
  GATE_OPEN now=1798103646 target=1798092000 last_open=1798102733 interval=600s
  D1=0.7710 D2=0.3903 D3=0.9949 D4=0.8165
  compr_occ=6.09GiB free=0.082GiB inactive=2.85GiB
  swap_used=22605.1MiB swap_pct=0.9598 swap_total=23552.0MiB swapfiles=23 press=2

本采新事实：
  swap_used 由 22758.6 回落到 22605.1 MiB（-153.5 MiB），pct 0.9663 -> 0.9598。
  绝对用量仍 > 22528.0（扩容前旧总盘），但「连续两采在旧盘顶之上」的上行序列被一条回落打断。
  => 两条判据均未触发：files 仍 23；pct 0.9598 < 0.9784。
纯数学，不 import time。
"""

C = 600.0
opens = [1798093862, 1798095071, 1798095848, 1798096456, 1798097071,
         1798097681, 1798098301, 1798099052, 1798099965, 1798100623,
         1798101234, 1798102120, 1798102733, 1798103646]

# (epoch, swap_used MiB, swap_total MiB, swapfiles)
swap = [
    (1798093862, 21809.1, 22528.0, 22),
    (1798095071, 21755.6, 22528.0, 22),
    (1798095848, 21687.7, 22528.0, 22),
    (1798096456, 21727.9, 22528.0, 22),
    (1798097071, 21775.8, 22528.0, 22),
    (1798097681, 21834.5, 22528.0, 22),
    (1798098301, 22041.4, 22528.0, 22),
    (1798099052, 21974.7, 22528.0, 22),
    (1798099965, 21889.2, 22528.0, 22),
    (1798100623, 22369.4, 23552.0, 23),
    (1798101234, 22355.6, 23552.0, 23),
    (1798102120, 22716.8, 23552.0, 23),
    (1798102733, 22758.6, 23552.0, 23),
    (1798103646, 22605.1, 23552.0, 23),
]

intervals = [b - a for a, b in zip(opens, opens[1:])]
excess = [i - C for i in intervals]
n = len(intervals)
span = opens[-1] - opens[0]
rate = len(opens) / (span / 3600.0)

print("== 1. 门控等待：第 13->14 段（新增样本）==")
print("  interval=%.0fs excess=%.0fs ; floor=%d 实到 %d -> 迟到 %.0fs"
      % (intervals[-1], excess[-1], opens[-2] + 600, opens[-1], opens[-1] - (opens[-2] + 600)))
print("  n=%d mean_excess=%.2fs min=%.0fs max=%.0fs" % (n, sum(excess) / n, min(excess), max(excess)))
print("  excess 序列 = %s ; 全部 >=0 : %s" % ([int(x) for x in excess], all(x >= 0 for x in excess)))
print("  observed = %d opens / %.0fs = %.2f opens/hour ; ceiling 6.00 ; 占比 %.1f%%"
      % (len(opens), span, rate, 100.0 * rate / 6.0))
print("  判定: 到达时已过 floor %ds -> 一呼即放行(wait=0)，excess 全为到达迟到 -> 第 9 次独立加固「确定性节拍器」"
      % (opens[-1] - (opens[-2] + 600)))

print("\n== 2. swap：pct 主判读 / 旧分母反事实 ==")
for i, (ep, u, t, f) in enumerate(swap, 1):
    flag = "  <-- used>22528(旧盘顶)" if u > 22528.0 else ""
    print("  %2d  %8.1f  %7.1f  %3d   %.4f  old=%.4f%s"
          % (i, u, t, f, u / t, u / 22528.0, flag))

pcts = [u / t for _, u, t, _ in swap]
print("  pct min=%.4f(#%d) max=%.4f(#%d) 末值=%.4f"
      % (min(pcts), pcts.index(min(pcts)) + 1, max(pcts), pcts.index(max(pcts)) + 1, pcts[-1]))
print("  环比 used 变化: #13->#14 = %+.1f MiB" % (swap[-1][1] - swap[-2][1]))

print("\n== 3. v16/v17 分支判决（第 14 采）==")
print("  (a) swapfiles 再 +1 ? 末值 %d vs 前值 %d -> %s"
      % (swap[-1][3], swap[-2][3], "触发" if swap[-1][3] > swap[-2][3] else "不触发"))
print("  (b) pct > 0.9784 且 files 不变 ? 末值 %.4f -> %s"
      % (pcts[-1], "触发" if pcts[-1] > 0.9784 else "不触发"))
print("  (c) used 仍 > 22528.0 旧总盘 ? %.1f -> %s" % (swap[-1][1], swap[-1][1] > 22528.0))
print("  (d) 新观察: used 回落 %+.1f MiB，打破「连续在旧盘顶之上」的上行序列" % (swap[-1][1] - swap[-2][1]))

print("\n== 4. 下一次可证伪点 ==")
print("  next legal open floor = %d (= 17:24:06)" % (opens[-1] + 600))
