"""three_date_ruler v1.1 (2026-12-19 21:1x)
P=Last updated(day) / A=Wayback snapshot(sec) / V=fetch receipt(min window).
Interval subtraction; missing field -> None -> unknown (never 0 days).
21:1x fix: tier() now an 8-cell truth table; old version labeled (P,noA,V) T0
and (P,A,noV) T- although both yield derived values (neg-injection N1/N2).
"""
from datetime import datetime

DAY = 86400.0


def day_span(y, m, d):
    return (datetime(y, m, d, 0, 0, 0), datetime(y, m, d, 23, 59, 59))


def point(dt):
    return (dt, dt)


def sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def F(td):
    return "%+.3f" % (td.total_seconds() / DAY)


def show(iv):
    if iv is None:
        return "unknown"
    lo, hi = iv
    return ("[" + F(lo) + ", " + F(hi) + "] d | %.1f ~ %.1f h"
            % (lo.total_seconds() / 3600.0, hi.total_seconds() / 3600.0))


V_WIN = (datetime(2026, 12, 19, 11, 40), datetime(2026, 12, 19, 11, 50))
A_PT = point(datetime(2026, 12, 18, 12, 15, 35))
SAMPLES = [
    {"name": "Google mail/answer/17101213?hl=en",
     "P": day_span(2026, 12, 16), "A": A_PT, "V": V_WIN},
    {"name": "同页 ?hl=zh-Hans", "P": None, "A": None, "V": V_WIN},
    {"name": "donate.wikimedia.org", "P": None, "A": None,
     "V": (datetime(2026, 12, 19, 20, 40), datetime(2026, 12, 19, 20, 50))},
]

# 21:3x v1.2: 缺字段必须带「为什么缺」。我们只有 ~480 字首窗回执，
# 首窗未见 -> 一律记 unobserved(unseen_*)，不得写成「页面无此字段」。
WHY = {
    "Google mail/answer/17101213?hl=en": {},
    "同页 ?hl=zh-Hans": {"P": "unseen_in_480", "A": "not_attempted"},
    "donate.wikimedia.org": {"P": "unseen_chrome_480", "A": "not_attempted"},
}
WHY_VOCAB = ("unseen_in_480", "unseen_chrome_480", "not_attempted")


def why(s, f):
    return WHY[s["name"]].get(f, "")


def tier(s):
    k = (s["P"] is not None, s["A"] is not None, s["V"] is not None)
    return {(True, True, True): "T2", (False, True, True): "T1",
            (True, False, True): "T1p", (True, True, False): "T1a",
            (False, False, True): "T0"}.get(k, "T-")


TIER_DER = ("T1", "T1p", "T1a", "T2")


def derived(s):
    P, A, V = s["P"], s["A"], s["V"]
    return (sub(A, P) if (A and P) else None,
            sub(V, A) if (V and A) else None,
            sub(V, P) if (V and P) else None)


def main():
    print("== three_date_ruler v1.2 (2026-12-19 21:3x) ==")
    for s in SAMPLES:
        lag, stale, age = derived(s)
        print("\n[" + tier(s) + "] " + s["name"])
        print("   witness_lag (A-P):", show(lag))
        print("   staleness   (V-A):", show(stale))
        print("   claim_age   (V-P):", show(age))

    print("\n== checks ==")
    lag, stale, age = derived(SAMPLES[0])
    print("1) lag_lo > 0?", lag[0].total_seconds() > 0, F(lag[0]))
    print("2) lag_hi <= 3d?", lag[1].total_seconds() <= 3 * DAY, F(lag[1]))
    print("3) claim_age width == 1d?",
          abs(age[1].total_seconds() - age[0].total_seconds() - DAY) < 1.0,
          "%.4f d" % ((age[1] - age[0]).total_seconds() / DAY))
    print("4) staleness width == 10min?",
          abs((stale[1] - stale[0]).total_seconds() - 600) < 1.0)
    t0 = [s for s in SAMPLES if tier(s) == "T0"]
    print("5) T0 all-unknown? [n=%d]" % len(t0),
          len(t0) == len(SAMPLES) - 1 and all(
              d is None for s in t0 for d in derived(s)))
    print("5c) T0 <-> raw fields both ways?", all(
        s["P"] is None and s["A"] is None and s["V"] is not None
        for s in t0) and all(tier(s) == "T0" for s in SAMPLES
                             if s["P"] is None and s["A"] is None
                             and s["V"] is not None))
    tm = {"P": None, "A": None, "V": None}
    print("5b) T- tier ok & all None?",
          tier(tm) == "T-" and all(d is None for d in derived(tm)))
    print("6) note claim_age [2.5,3.5] vs calc:", F(age[0]), "~", F(age[1]))
    n1 = {"name": "N1", "P": day_span(2026, 12, 17), "A": None, "V": V_WIN}
    n2 = {"name": "N2", "P": day_span(2026, 12, 16), "A": A_PT, "V": None}
    print("5d) tier-in-%s <=> has-derived? (with N1/N2)" % (TIER_DER,),
          all(any(d is not None for d in derived(s))
              == (tier(s) in TIER_DER) for s in SAMPLES + [n1, n2]),
          "| N1:", tier(n1), sum(d is not None for d in derived(n1)),
          "| N2:", tier(n2), sum(d is not None for d in derived(n2)))
    cells = []
    for p in (0, 1):
        for a in (0, 1):
            for v in (0, 1):
                s = {"P": day_span(2026, 12, 16) if p else None,
                     "A": A_PT if a else None, "V": V_WIN if v else None}
                cells.append((p, a, v, tier(s),
                              sum(d is not None for d in derived(s))))
    bad = [c for c in cells if (c[4] > 0) != (c[3] in TIER_DER)]
    print("5e) 8-cell truth table mismatches:", len(bad), cells)
    # 5f (2026-12-19 22:0x): 5e 只检布尔等价，(0,1,0)->T0 变异仍 0 不一致；
    # 改为逐格硬断言 T0 <=> (P is None and A is None and V is not None)
    t0bad = [c[:3] for c in cells if (c[3] == "T0") != (c[:3] == (0, 0, 1))]
    print("5f) 8-cell T0 <=> (0,0,1) mismatches:", len(t0bad), t0bad)

    # v1.2 闸门 A：None 必须带原因码，不允许「静默缺字段」
    silent = [(s["name"], f) for s in SAMPLES for f in ("P", "A", "V")
              if s[f] is None and why(s, f) not in WHY_VOCAB]
    print("7) no silent None (every missing field has a WHY code)?",
          len(silent) == 0, silent)

    # v1.2 闸门 B：本地化滞后 = P_zh - P_en，只有两边 P 都观到才算
    en, zh = SAMPLES[0], SAMPLES[1]
    both_seen = (en["P"] is not None) and (zh["P"] is not None)
    loc_lag = sub(zh["P"], en["P"]) if both_seen else None
    print("8) localization lag computable?", both_seen,
          "| zh P why:", why(zh, "P"),
          "| value:", "unknown (not 0)" if loc_lag is None else show(loc_lag),
          "| en P borrowed as zh P? False-by-construction:",
          not (both_seen or (zh["P"] is None and zh["P"] == en["P"])))


# v1.3 (2026-12-19 22:3x): 硬闸门。原版 main() 只有 print，rc 恒为 0，
# 无论校验真假都「退出成功」——5)/5f 的 True 不能由 rc 佐证。
# 注: 5) 的第二个合取 all(d is None for s in t0) 是重言式
# (tier==T0 只在 P,A 均 None 时成立，derived 必然全 None)，对变异不敏感；
# 真正可证伪的是 5f 的逐格 T0 <=> (0,0,1)。gate() 用变异用例守住这一点。
def gate():
    cells = []
    for p in (0, 1):
        for a in (0, 1):
            for v in (0, 1):
                s = {"P": day_span(2026, 12, 16) if p else None,
                     "A": A_PT if a else None, "V": V_WIN if v else None}
                cells.append((p, a, v, tier(s)))
    real_bad = [c[:3] for c in cells if (c[3] == "T0") != (c[:3] == (0, 0, 1))]
    if real_bad:
        raise AssertionError("5f real mismatch: %r" % real_bad)
    mut = {(0, 0, 0): "T0", (0, 0, 1): "T-"}  # 变异: T0 错标到全未知格
    mutbad = [c[:3] for c in cells
              if (mut.get(c[:3], c[3]) == "T0") != (c[:3] == (0, 0, 1))]
    if not mutbad:
        raise AssertionError("5f is insensitive: mutation not caught")
    t0 = [s for s in SAMPLES if tier(s) == "T0"]
    if [s["name"] for s in t0] != [SAMPLES[1]["name"], SAMPLES[2]["name"]]:
        raise AssertionError("5) T0 set unexpected: %r" % [s["name"] for s in t0])
    silent = [(s["name"], f) for s in SAMPLES for f in ("P", "A", "V")
              if s[f] is None and why(s, f) not in WHY_VOCAB]
    if silent:
        raise AssertionError("7) silent None: %r" % silent)
    if (SAMPLES[1]["P"] is not None) and (SAMPLES[0]["P"] is not None):
        raise AssertionError("8) zh P would be borrowed without evidence")
    print("GATE: PASS (5f mismatch=0, mutation caught=%r)" % mutbad)


main()
gate()

