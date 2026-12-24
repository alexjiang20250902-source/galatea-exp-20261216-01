"""v21: 端点重复计数校正 —— v15~v20 的 "opens/h & 天花板占比" 一律偏高 1 个 open。

发现 (2026-12-24 17:3x, hand.run_sandbox rc=0):
  v20 打印: n_opens=15, n_seg=14, span=10388 s, rate=5.198 opens/h,
            pct_ceiling=86.6 %   <-- 用 n_opens/span
  但 span = OPENS[-1]-OPENS[0] = 14 个间隔 -> 窗内实际放行次数 = 14
  n_opens/span 把左端点那次 open 也计入了『同窗事件』-> 因子 (n)/(n-1) = 1.071

正确式 (不改锚点, 只改分母-分子口径):
  rate = n_seg * 3600 / span = 3600 / mean_interval
  15 opens / 10388 s -> 14*3600/10388 = 4.852 opens/h = 80.9% of 6.00/h

影响: v15~v20 的占比 86.6% -> 80.9% (仍 <100% 天花板, 结论「未超顶」不变;
      「确定性节拍器 / 硬顶 3600/C=6.00」定性结论不变, 只是占比被高报 ~5.7 pp)
"""

OPENS = [1798093862, 1798095071, 1798095848, 1798096456, 1798097071,
         1798097681, 1798098301, 1798099052, 1798099965, 1798100623,
         1798101234, 1798102120, 1798102733, 1798103646, 1798104250]
C = 600.0
CEIL = 3600.0 / C  # 6.00 opens/h

n_opens = len(OPENS)
n_seg = n_opens - 1
span = OPENS[-1] - OPENS[0]
iv = [OPENS[i + 1] - OPENS[i] for i in range(n_seg)]
ex = [x - C for x in iv]

rate_old = n_opens * 3600.0 / span          # v20 口径 (偏高)
rate_new = n_seg * 3600.0 / span            # v21 校正
rate_alt = 3600.0 / (span / n_seg)          # 等价于 3600/mean_interval

print("n_opens", n_opens, "n_seg", n_seg, "span_s", span)
print("mean_interval_s", round(span / n_seg, 3))
print("v20_wrong  opens/h", round(rate_old, 3), "pct_ceiling", round(rate_old / CEIL * 100, 1))
print("v21_fixed  opens/h", round(rate_new, 3), "pct_ceiling", round(rate_new / CEIL * 100, 1))
print("crosscheck_3600/mean_iv", round(rate_alt, 3))
print("inflation_factor", round(rate_old / rate_new, 4), "  = n/(n-1) =", round(n_opens / n_seg, 4))
print("gap_pp", round((rate_old - rate_new) / CEIL * 100, 1))
print("still_below_ceiling", rate_new < CEIL, " excess_all_ge_0", all(e >= 0 for e in ex),
      " mean_excess", round(sum(ex) / len(ex), 2), " min", min(ex), " max", max(ex))

# 逐版重算 (k = open 条数, 窗 = OPENS[0]..OPENS[k-1], 段数 k-1)
print("k  span_s  v20_old  v21_fixed  old_pct  new_pct")
for k in range(2, n_opens + 1):
    s = OPENS[k - 1] - OPENS[0]
    o = k * 3600.0 / s
    n = (k - 1) * 3600.0 / s
    print(k, s, round(o, 3), round(n, 3), round(o / CEIL * 100, 1), round(n / CEIL * 100, 1))

print("verdict: 校正只动『占比』读数, 不动任何分支判据 (files/pct 阈值), 翻臂结论不变")
print("next_floor", OPENS[-1] + 600, "= 17:34:10")
