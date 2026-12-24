"""v18: 第 13 采（16:58:53，真回执）入账 —— v16/v17 两条分支的第二次前瞻检验。

第 13 采读数（hand.lab_exec 真 stdout）：
  GATE_OPEN now=1798102733 last_open=1798102120 interval=600s
  D1=0.7180 D2=0.4041 D3=0.9929 D4=0.7623
  compr_occ=5.02GiB free=0.114GiB inactive=3.69GiB
  swap_used=22758.6MiB swap_pct=0.9663 swap_total=23552.0MiB swapfiles=23 press=2

新增的关键事实（本采独有）：
  swap_used 22758.6 MiB 已 > 旧分母 22528.0 MiB —— 绝对用量首次越过「扩容前的总盘」。
  但 pct=0.9663 仍 < 0.9784（#7 高位）→ 按 v16 判读仍不记「上行臂」。
  => 分叉点收窄为单一判据：files 保持 23 且 pct 回升 >0.9784 才算确认。
纯数学，不 import time。
"""

C = 600.0
opens = [1798093862, 1798095071, 1798095848, 1798096456, 1798097071,
         1798097681, 1798098301, 1798099052, 1798099965, 1798100623,
         1798101234, 1798102120, 1798102733]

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
]

intervals = [b - a for a, b in zip(opens, opens[1:])]
excess = [i - C for i in intervals]
n = len(intervals)
span = opens[-1] - opens[0]
rate = len(opens) / (span / 3600.0)

print("== 1. 门控等待：第 12→13 段（新增样本）==")
print("  interval=%.0fs excess=%.0fs ; floor=%d 实到 %d -> 迟到 %.0fs"
      % (intervals[-1], excess[-1], opens[-2] + 600, opens[-1], opens[-1] - (opens[-2] + 600)))
print("  n=%d mean_excess=%.2fs min=%.0fs max=%.0fs" % (n, sum(excess) / n, min(excess), max(excess)))
print("  observed = %d opens / %.0fs = %.2f opens/hour ; ceiling 6.00 ; 占比 %.1f%%"
      % (len(opens), span, rate, 100.0 * rate / 6.0))
print("  判定: 到点后第一呼即放行(wait=0) 第 7 次独立加固? -> 逐段复核见下：")
print("  excess 序列 = %s" % [int(x) for x in excess])
print("  是否每段 excess>=8 且全为到达迟到 -> %s" % all(x >= 0 for x in excess))

print("\n== 2. swap：pct 主判读 / 旧分母反事实 ==")
for i, (ep, u, t, f) in enumerate(swap, 1):
    flag = "  <-- used>22528(旧盘顶)" if u > 22528.0 else ""
    print("  %2d  %8.1f  %7.1f  %3d   %.4f  old=%.4f%s"
          % (i, u, t, f, u / t, u / 22528.0, flag))

pcts = [u / t for _, u, t, _ in swap]
print("  pct min=%.4f(#%d) max=%.4f(#%d) 末值=%.4f"
      % (min(pcts), pcts.index(min(pcts)) + 1, max(pcts), pcts.index(max(pcts)) + 1, pcts[-1]))

print("\n== 3. v16/v17 分支判决（第 13 采）==")
print("  (a) swapfiles 再 +1 ? 22->23 于 #10；#11..#13 均 23 -> 不触发")
print("  (b) pct > 0.9784 且 files 不变 ? 末值 %.4f -> 不触发" % pcts[-1])
print("  (c) 新事实: swap_used %.1f > 22528 旧总盘 -> %s" % (swap[-1][1], swap[-1][1] > 22528.0))
print("  => 判读：仍「扩容承压」，但绝对用量已越过扩容前总盘；")
print("     唯一确认判据不变：files 保持 23 且 pct 回升 >0.9784 -> 上行臂确认。")

print("\n== 4. 下一次可证伪点 ==")
print("  next legal open floor = %d (= %s)"
      % (opens[-1] + 600, "17:08:53"))
