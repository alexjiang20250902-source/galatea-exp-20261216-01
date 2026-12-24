"""v20: 第 15 采判决 (2026-12-24 17:24).

真回执来源: hand.lab_exec cwd=_sandbox_runs -> GATE_OPEN now=1798104250
  last_open=1798103646 interval=600s ; swap_used=22741.9MiB swap_pct=0.9656
  swap_total=23552.0MiB swapfiles=23 press=2 ; compr_occ=6.48GiB free=0.078GiB
  inactive=2.75GiB ; D1=0.7787 D2=0.3739 D3=0.9952 D4=0.8235

判据(沿用 v18/v19, 不改):
  (a) swapfiles 再 +1            -> 扩容假设再得一条
  (b) files 保持 23 且 pct>0.9784 -> 上行臂确认
  (c) v19 新增反向: used 继续回落且 pct<0.95 -> 下调为「扩后回落」
"""

OPENS = [1798093862, 1798095071, 1798095848, 1798096456, 1798097071,
         1798097681, 1798098301, 1798099052, 1798099965, 1798100623,
         1798101234, 1798102120, 1798102733, 1798103646, 1798104250]
C = 600
PCT_MAX = 0.9784   # 采#7 的高点
PCT_LOW = 0.9492   # 采#11 的低点
OLD_TOTAL = 22528.0

# 逐采 swap 读数 (used MiB, pct, total MiB, files)
SWAP = [
    (21809.1, 0.9681, 22528.0, 22), (21755.6, 0.9657, 22528.0, 22),
    (21687.7, 0.9627, 22528.0, 22), (21727.9, 0.9645, 22528.0, 22),
    (21775.8, 0.9666, 22528.0, 22), (21834.5, 0.9692, 22528.0, 22),
    (22041.4, 0.9784, 22528.0, 22), (21974.7, 0.9754, 22528.0, 22),
    (21889.2, 0.9716, 22528.0, 22), (22369.4, 0.9498, 23552.0, 23),
    (22355.6, 0.9492, 23552.0, 23), (22716.8, 0.9645, 23552.0, 23),
    (22758.6, 0.9663, 23552.0, 23), (22605.1, 0.9598, 23552.0, 23),
    (22741.9, 0.9656, 23552.0, 23),
]

iv = [OPENS[i + 1] - OPENS[i] for i in range(len(OPENS) - 1)]
ex = [x - C for x in iv]
span = OPENS[-1] - OPENS[0]
rate = len(OPENS) * 3600.0 / span

print("n_opens", len(OPENS), "n_seg", len(iv))
print("excess", ex)
print("neg_excess", sum(1 for e in ex if e < 0))
print("mean_excess", round(sum(ex) / len(ex), 2), "min", min(ex), "max", max(ex))
print("span_s", span, "opens_per_h", round(rate, 3),
      "pct_ceiling", round(rate / 6.0 * 100, 1))
print("last_excess(late)", ex[-1], "floor_prev", OPENS[-2] + C)

used, pct, total, files = SWAP[-1]
pu, pp, pt, pf = SWAP[-2]
print("swap used", used, "delta_vs_prev", round(used - pu, 1))
print("pct", pct, "delta_pct", round(pct - pp, 4))
print("files", files, "(prev", pf, ")")
print("headroom_MiB", round(total - used, 1))
print("old_denominator_counterfactual", round(used / OLD_TOTAL, 4))

print("branch_a files+1:", files > pf)
print("branch_b pct>%.4f and files==23:" % PCT_MAX, pct > PCT_MAX and files == 23)
print("branch_c used_down and pct<%.4f:" % PCT_LOW,
      (used < pu) and (pct < PCT_LOW))
print("pct_vs_max", round(pct - PCT_MAX, 4), "pct_vs_low", round(pct - PCT_LOW, 4))
print("verdict: no branch triggered -> still 扩容承压, 不翻臂")
