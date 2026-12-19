"""三日期标尺（P 发布 / A 存档 / V 访问）—— 区间实算脚本 v1（2026-12-19 20:5x）

目的：把 notes/three_date_ruler_publish_archive_visit_2026-12-19.md §3 里
"P 区间为手工推" 的那一格，换成能真跑出数的脚本。

规则（与 note 一致）：
  P = 页面自报 Last updated，日精度 → 区间 [当日 00:00:00, 当日 23:59:59]
  A = Wayback 快照时刻（秒精度）→ 点
  V = 本次 fetch 回执时间（分钟级，"11:4x"）→ 区间 [11:40:00, 11:50:00]
派生量都按区间减法：[lo, hi] = [a_lo - b_hi, a_hi - b_lo]
缺任一字段 → None → "unknown"（绝不写 0 天）
"""
from datetime import datetime, timedelta

DAY_SEC = 86400.0


def day_span(y, m, d):
    return (datetime(y, m, d, 0, 0, 0), datetime(y, m, d, 23, 59, 59))


def point(dt):
    return (dt, dt)


def sub(a, b):
    """区间减法: [a_lo - b_hi, a_hi - b_lo]"""
    return (a[0] - b[1], a[1] - b[0])


def F(td):
    s = td.total_seconds()
    return "%+.3f" % (s / DAY_SEC)


def show(iv):
    if iv is None:
        return "unknown"
    lo, hi = iv
    return "[" + F(lo) + ", " + F(hi) + "] 天  |  " + "%.1f" % (
        lo.total_seconds() / 3600.0) + " ~ " + "%.1f" % (
        hi.total_seconds() / 3600.0) + " h"


V_WIN = (datetime(2026, 12, 19, 11, 40), datetime(2026, 12, 19, 11, 50))

SAMPLES = [
    {"name": "Google mail/answer/17101213?hl=en",
     "P": day_span(2026, 12, 16),
     "A": point(datetime(2026, 12, 18, 12, 15, 35)),   # 20261218041535 UTC -> 沪 +8
     "V": V_WIN,
     "receipt": "noted 12-19 20:47 (three_date_ruler note §3)"},
    {"name": "同页 ?hl=zh-Hans",
     "P": None, "A": None, "V": V_WIN,
     "receipt": "同页首窗被截断，P 未读到"},
    {"name": "donate.wikimedia.org",
     "P": None, "A": None,
     "V": (datetime(2026, 12, 19, 20, 40), datetime(2026, 12, 19, 20, 50)),
     "receipt": "20:4x fetch 回执：全 CSS 无日期"},
]


def tier(s):
    n = sum(x is not None for x in (s["P"], s["A"], s["V"]))
    if n == 3:
        return "T2"
    if s["A"] is not None and s["V"] is not None:
        return "T1"
    if s["V"] is not None:
        return "T0"
    return "T-"


def derived(s):
    P, A, V = s["P"], s["A"], s["V"]
    lag = sub(A, P) if (A and P) else None          # witness_lag  = A - P
    stale = sub(V, A) if (V and A) else None        # staleness    = V - A
    age = sub(V, P) if (V and P) else None          # claim_age    = V - P
    return lag, stale, age


def main():
    print("== 三日期标尺 · 区间实算 v1 (2026-12-19 20:5x) ==")
    for s in SAMPLES:
        lag, stale, age = derived(s)
        print("\n[" + tier(s) + "] " + s["name"])
        print("   witness_lag  (A-P) :", show(lag))
        print("   staleness    (V-A) :", show(stale))
        print("   claim_age    (V-P) :", show(age))

    print("\n== 校验（可证伪断言） ==")
    t2 = SAMPLES[0]
    lag, stale, age = derived(t2)
    print("1) witness_lag 下限 > 0 ?", lag[0].total_seconds() > 0,
          "->", F(lag[0]))
    print("2) witness_lag 上界 <= 3 天 ?", lag[1].total_seconds() <= 3 * DAY_SEC,
          "->", F(lag[1]))
    print("3) claim_age 区间宽度 == 1 天 ?",
          abs(age[1].total_seconds() - age[0].total_seconds() - DAY_SEC) < 1.0,
          "-> 宽 %.4f 天" % ((age[1] - age[0]).total_seconds() / DAY_SEC))
    print("4) staleness 区间宽度 == 10 分钟 ?",
          abs((stale[1] - stale[0]).total_seconds() - 600) < 1.0)
    t0 = [s for s in SAMPLES if tier(s) == "T0"]
    unknown_ok = (len(t0) == len(SAMPLES) - 1) and all(
        d is None for s in t0 for d in derived(s))
    print("5) T0 样本三量全 unknown（未写 0 天）? [样本数=%d, tier 已绑]" % len(t0),
          unknown_ok)
    # 5c) 反向复核：t0 的 tier 标签须与原始字段一致（P/A 缺、V 在），防 tier() 写错
    fields_ok = all(s["P"] is None and s["A"] is None and s["V"] is not None
                    for s in t0) and all(
        tier(s) == "T0" for s in SAMPLES
        if s["P"] is None and s["A"] is None and s["V"] is not None)
    print("5c) T0 集合与原始字段双向一致 ?", fields_ok,
          "-> 名:", [s["name"][:24] for s in t0])
    # 5b) 反向对照：T- (连 V 都没有) 也必须全 None，但不得被计入 T0
    t_minus = {"P": None, "A": None, "V": None}
    print("5b) T- 样本 tier == 'T-' ?", tier(t_minus) == "T-",
          "| 三量全 None ?", all(d is None for d in derived(t_minus)))
    print("6) 旧 note 手写 claim_age [2.5,3.5] vs 实算:",
          F(age[0]), "~", F(age[1]))


main()
