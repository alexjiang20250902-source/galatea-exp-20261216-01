"""v22: 第 16 采判决 (2026-12-24 17:34) —— 沿用 v21 端点校正口径.

真回执: hand.lab_exec cwd=_sandbox_runs -> GATE_OPEN epoch=1798104855
  (last_open 1798104250, interval 605 s, excess 5 s 全为我迟到)
  D1=0.7687 D2=0.3746 D3=0.9945 D4=0.8135
  compr_occ=6.31GiB free=0.087GiB inactive=2.90GiB
  swap_used=22707.4MiB swap_pct=0.9641 swap_total=23552.0 swapfiles=23 press=2

判据(沿用 v18/v19/v20, 不改):
  (a) swapfiles 再 +1              -> 扩容假设再得一条
  (b) files==23 且 pct>0.9784      -> 上行臂确认
  (c) used 回落且 pct<0.9492       -> 「扩后回落」下调

口径(v21 校正): rate = n_seg*3600/span = 3600/mean_interval
  (v15~v20 的 n_opens*3600/span 端点重复计数, 偏高 n/(n-1) ~ 1.07)
"""

OPENS = [1798093862, 1798095071, 1798095848, 1798096456, 1798097071,
         1798097681, 1798098301, 1798099052, 1798099965, 1798100623,
         1798101234, 1798102120, 1798102733, 1798103646, 1798104250,
         1798104855]
C = 600.0
CEIL = 3600.0 / C
PCT_MAX = 0.9784   # 采#7 高点
PCT_LOW = 0.9492   # 采#11 低点
OLD_TOTAL = 22528.0

SWAP = [
    (21809.1, 0.9681, 22528.0, 22), (21755.6, 0.9657, 22528.0, 22),
    (21687.7, 0.9627, 22528.0, 22), (21727.9, 0.9645, 22528.0, 22),
    (21775.8, 0.9666, 22528.0, 22), (21834.5, 0.9692, 22528.0, 22),
    (22041.4, 0.9784, 22528.0, 22), (21974.7, 0.9754, 22528.0, 22),
    (21889.2, 0.9716, 22528.0, 22), (22369.4, 0.9498, 23552.0, 23),
    (22355.6, 0.9492, 23552.0, 23), (22716.8, 0.9645, 23552.0, 23),
    (22758.6, 0.9663, 23552.0, 23), (22605.1, 0.9598, 23552.0, 23),
    (22741.9, 0.9656, 23552.0, 23), (22707.4, 0.9641, 23552.0, 23),
]

n_opens = len(OPENS)
n_seg = n_opens - 1
iv = [OPENS[i + 1] - OPENS[i] for i in range(n_seg)]
ex = [x - C for x in iv]
span = OPENS[-1] - OPENS[0]
rate = n_seg * 3600.0 / span
assert abs(rate - 3600.0 / (span / n_seg)) < 1e-9

print("n_opens", n_opens, "n_seg", n_seg, "span_s", span)
print("excess", ex)
print("neg_excess", sum(1 for e in ex if e < 0))
print("mean_excess", round(sum(ex) / len(ex), 2), "min", min(ex), "max", max(ex))
print("last_excess(late)", ex[-1], "floor_prev", OPENS[-2] + C, "now", OPENS[-1])
print("rate_fixed_opens_per_h", round(rate, 3), "pct_ceiling", round(rate / CEIL * 100, 1))
print("old_wrong_formula_would_be", round(n_opens * 3600.0 / span, 3))

used, pct, total, files = SWAP[-1]
pu, pp, pt, pf = SWAP[-2]
print("swap used", used, "delta_vs_prev", round(used - pu, 1))
print("pct", pct, "delta_pct", round(pct - pp, 4))
print("files", files, "(prev", pf, ")")
print("headroom_MiB", round(total - used, 1))
print("old_denominator_counterfactual", round(used / OLD_TOTAL, 4))
print("branch_a files+1:", files > pf)
print("branch_b pct>%.4f and files==23:" % PCT_MAX, pct > PCT_MAX and files == 23)
print("branch_c used_down and pct<%.4f:" % PCT_LOW, (used < pu) and (pct < PCT_LOW))
print("pct_vs_max", round(pct - PCT_MAX, 4), "pct_vs_low", round(pct - PCT_LOW, 4))
print("verdict: no branch triggered -> still 扩容承压, 不翻臂")
print("next_floor", OPENS[-1] + 600)
