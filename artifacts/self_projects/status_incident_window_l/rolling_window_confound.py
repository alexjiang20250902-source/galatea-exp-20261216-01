"""rolling_window_confound.py — v14 (2026-12-21 22:4x)

v13 判别式 (t13_discriminant.py) 把「12-09 快照 -> 12-18 快照 的未知 5 叶和变化」
当作纯事故冲击：[u18 - u09] 落在 [-0.020, +0.260] pp => 12-13 事故最多吃 337 叶·分钟 (W=90).

隐含前提：uptime 窗口固定（同一 90 天段）。Statuspage 的 "90-day uptime" 通常是
滚动窗口 = 渲染时刻往前 90 天。若滚动，窗口在 12-09 -> 12-18 之间滑走 8.8 天，
旧缺口（已在 12-09 存在的 0.71~0.85pp）从尾端滚出，会抬高 uptime，
从而让「新事故可以多打掉一点」。本脚本量化该误差项。
"""

N = 14
W = 90
DAY = 1440.0
PER_LM = 100.0 / (W * DAY)          # 每叶·分钟 = 0.0007716 pp


def band(h):
    return N * (h - 0.005), N * (h + 0.005)


def main():
    K9_09 = 99.995 + 99.995 + 99.96 + 100 + 100 + 100 + 99.990 + 100 + 100
    K9_18 = 99.995 + 99.995 + 99.97 + 100 + 100 + 100 + 100 + 100 + 100
    lo09, hi09 = band(99.94)
    lo18, hi18 = band(99.95)
    u09 = (lo09 - K9_09, hi09 - K9_09)
    u18 = (lo18 - K9_18, hi18 - K9_18)
    d09 = (500.0 - u09[1], 500.0 - u09[0])       # deficit pp at 12-09
    d18 = (500.0 - u18[1], 500.0 - u18[0])
    change = (u18[0] - u09[1], u18[1] - u09[0])
    print("def09 pp [%.3f, %.3f]  def18 pp [%.3f, %.3f]" % (d09[0], d09[1], d18[0], d18[1]))
    print("v13 fixed-window allowed change of unknown5 sum: [%.3f, %.3f] pp" % change)
    cap_fixed = change[1] / PER_LM
    print("v13 cap (fixed window) = %.0f leaf-min" % cap_fixed)

    # rolling: window slides dt days between the two snapshots
    dt = 8.8   # 12-09 19:01Z -> 12-18 14:15Z
    frac = dt / W
    # max expiry: old deficit all concentrated at the trailing edge
    exp_max = d09[1] * frac
    exp_typ = (d09[0] + d09[1]) / 2 * frac
    print("\nrolling: dt=%.1f d = %.1f%% of W -> expiry term in [0, %.4f] pp (typ %.4f)" % (dt, frac * 100, exp_max, exp_typ))
    for label, extra in (("fixed", 0.0), ("rolling-typ", exp_typ), ("rolling-max", exp_max)):
        cap = (change[1] + extra) / PER_LM
        ks = {k: round(k * 137.2, 1) for k in (1, 2, 3, 4)}
        kmax_utc = max([k for k, v in ks.items() if v <= cap] or [0])
        print("  %-12s cap=%5.0f leaf-min | UTC T13>=137.2 -> feasible k %s | max k=%d | PT 617.2 -> max k=%d"
              % (label, cap, {k: ("yes" if v <= cap else "no") for k, v in ks.items()},
                 kmax_utc, int(cap // 617.2)))

    # sanity: does rolling also change the Dec18 constraint A (12-19 22:02 headline still 99.95)?
    dt2 = 1.32  # 12-18 14:15Z -> 12-19 22:02Z
    exp2 = ((d18[0] + d18[1]) / 2) * dt2 / W
    cap18_fixed = 0.14   # v12 constraint A
    cap18_roll = cap18_fixed + exp2
    d18_drop = 49.738 * PER_LM     # T18 = 49.738 min, leaf-min per hit
    print("\nDec18 constraint A: fixed cap 0.14 pp -> k18max %d ; rolling cap %.4f pp -> k18max %d"
          % (int(cap18_fixed // d18_drop), cap18_roll, int(cap18_roll // d18_drop)))
    print("  k18=5 drop=%.4f pp  (still > %.4f)  -> k18=5 still infeasible"
          % (5 * d18_drop, cap18_roll))


main()
