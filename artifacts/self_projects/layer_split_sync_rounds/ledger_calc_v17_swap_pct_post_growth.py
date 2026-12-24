"""v17: 第 11 采（16:33:54，真回执）入账 —— v16「分母变化」判据的第一次前瞻检验。

背景：v16 把主判读从 swap_used(MiB) 改成 swap_pct，并给出两条可证伪分支：
  (a) swapfiles 再 +1           → 「扩容而非换出」再得一条
  (b) pct > 0.9784 且 files 不变 → 才重回「上行臂」
第 11 采结果：swapfiles=23（未再增），swap_pct=0.9492（比 #10 的 0.9498 还低），
=> 既不触发 (a) 也不触发 (b)。但 note：若按 v15 旧分母 22528 算，22355.6/22528=0.9923
   是 11 采最高 —— 这说明「分母未变时」的绝对量已在逼近旧顶，仅靠换分母才让 pct 低。
   故新增一条真正可证伪的观察点：files 不变且 pct 回到 >0.9784 即上行臂确认。
纯数学，不 import time。
"""

C = 600.0
opens = [1798093862, 1798095071, 1798095848, 1798096456, 1798097071,
         1798097681, 1798098301, 1798099052, 1798099965, 1798100623,
         1798101234]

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
]

intervals = [b - a for a, b in zip(opens, opens[1:])]
excess = [i - C for i in intervals]
n = len(intervals)
span = opens[-1] - opens[0]

print("== 1. 门控等待（第 10→11 段，v16 后的第一条新样本）==")
print("  last interval=%.0fs excess=%.0fs ; floor=%d, 实到 %d (±%.0fs)"
      % (intervals[-1], excess[-1], opens[-2] + 600, opens[-1], opens[-1] - (opens[-2] + 600)))
print("  n=%d mean_excess=%.1fs min=%.0fs max=%.0fs" % (n, sum(excess) / n, min(excess), max(excess)))
print("  observed = %d opens / %.0fs = %.2f opens/hour ; ceiling 6.00 ; 占比 %.1f%%"
      % (len(opens), span, len(opens) / (span / 3600.0),
         100.0 * (len(opens) / (span / 3600.0)) / 6.0))
print("  -> 到点后第一呼即放行（wait=0）第 6 次加固；excess %.0fs 全为迟到" % excess[-1])

print("\n== 2. swap：pct 主判读 vs 旧分母反事实 ==")
pcts = [u / t for _, u, t, _ in swap]
oldp = [u / 22528.0 for _, u, _, _ in swap]
print("  #   used_MiB  total    files  pct     若分母仍=22528")
for i, (ep, u, t, f) in enumerate(swap, 1):
    print("  %2d  %8.1f  %7.1f  %3d   %.4f  %.4f" % (i, u, t, f, u / t, u / 22528.0))
print("  pct: min=%.4f(#%d) max=%.4f(#%d) ; 末值 %.4f"
      % (min(pcts), pcts.index(min(pcts)) + 1, max(pcts), pcts.index(max(pcts)) + 1, pcts[-1]))
print("  旧分母反事实: #10 %.4f  #11 %.4f  (若 files 未增，这已是 11 采最高)"
      % (oldp[9], oldp[10]))

print("\n== 3. v16 两条分支的判决 ==")
print("  (a) swapfiles 再 +1 ?  22->23 只发生在 #10；#11 仍 23 -> 不触发")
print("  (b) pct>0.9784 且 files 不变 ? pct=%.4f -> 不触发" % pcts[-1])
print("  => 第 11 采仍判「扩容而非换出」，未转上行臂。")
print("  ⚠ 冷却提示：files 未变但旧分母反事实已达 %.4f（最高），" % oldp[10])
print("     故若 files 保持 23 且 pct 回到 >0.9784 → 上行臂确认（下一次可证伪点）。")

print("\n== 4. 下一次可证伪点 ==")
print("  next legal open floor = %d (+600s = 16:43:54)" % (opens[-1] + 600))
