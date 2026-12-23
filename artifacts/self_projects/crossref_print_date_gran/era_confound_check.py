#!/usr/bin/env python3
"""第 5 轮复算：年代混杂检验 + 控制年代后前缀分层（n=39 台账，纯算术）."""

LEDGER = [
    ("10.1108", "jina", [2006, 4, 1]), ("10.1108", "jina", [2019, 11, 21]),
    ("10.1108", "jina", [2024, 5, 24]), ("10.1108", "jina", [2001, 2, 1]),
    ("10.1108", "doi", [2003, 8, 1]),
    ("10.1109", "dhr", [2012, 10]), ("10.1109", "dhr", [2010, 5]),
    ("10.1109", "dhr", [2013, 7]), ("10.1109", "dhr", [2015, 8]),
    ("10.1109", "doi", [2019, 7]),
    ("10.1109", "dhr", [2010, 9]), ("10.1109", "dhr", [2010, 12]),
    ("10.1109", "dhr", [2006]), ("10.1109", "dhr", None),
    ("10.1016", "dhr", [2003, 6]), ("10.1016", "dhr", [2018, 3]),
    ("10.1016", "dhr", [1991, 2]), ("10.1016", "dhr", [2015, 2]),
    ("10.1016", "jina", [1925, 4]), ("10.1016", "jina", [2013, 12]),
    ("10.1016", "jina", [1955, 12]), ("10.1016", "jina", [1965, 1]),
    ("10.1007", "jina", [2005, 10]), ("10.1007", "jina", [2004, 10]),
    ("10.1007", "jina", [2024, 7]), ("10.1007", "jina", [1969, 3]),
    ("10.1080", "dhr", [1978]), ("10.1080", "dhr", [1944, 11]),
    ("10.1080", "dhr", [1984, 4]), ("10.1080", "dhr", [2005, 2, 15]),
    ("10.1038", "doi", [2015, 5, 28]),
    ("10.1007", "dhr", [1932, 12]), ("10.1007", "dhr", [2011, 6]),
    ("10.1007", "dhr", [2006, 12, 14]), ("10.1007", "dhr", [2022, 10]),
    ("10.1080", "jina", [2010, 8, 15]), ("10.1080", "jina", [2021, 3, 4]),
    ("10.1080", "jina", [1953, 4]), ("10.1080", "jina", [2023, 1, 1]),
]


def kind(dp):
    if dp is None:
        return "absent"
    if len(dp) == 0:
        return "none"
    if len(dp) == 1:
        return "year"
    if len(dp) == 2:
        return "month"
    return "day"


def comb(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(1, k + 1):
        r = r * (n - k + i) // i
    return r


def fisher(a, b, c, d):
    n = a + b + c + d
    lo = max(0, a + c - (c + d))
    hi = min(a + b, a + c)
    tot = 0.0
    obs = comb(a + b, a) * comb(c + d, c) / comb(n, a + c)
    for i in range(lo, hi + 1):
        j = a + c - i
        pp = comb(a + b, i) * comb(c + d, j) / comb(n, a + c)
        if pp <= obs + 1e-12:
            tot += pp
    return tot


rows = [(p, kind(dp), dp[0] if dp else None) for p, c, dp in LEDGER]

day_y = sorted(r[2] for r in rows if r[1] == "day")
non_y = sorted(r[2] for r in rows if r[1] in ("month", "year"))
print("day years:", day_y)
print("day mean=%.1f median=%.0f" % (sum(day_y) / len(day_y), day_y[len(day_y) // 2]))
print("month/year mean=%.1f median=%.0f n=%d" % (
    sum(non_y) / len(non_y), non_y[len(non_y) // 2], len(non_y)))

for cut in (2000, 1995, 1990):
    hi = [r for r in rows if r[2] is not None and r[2] >= cut]
    lo = [r for r in rows if r[2] is not None and r[2] < cut]
    dh = sum(1 for r in hi if r[1] == "day")
    dl = sum(1 for r in lo if r[1] == "day")
    print("cut %d: >=: n=%d day=%d (%.0f%%) | <: n=%d day=%d (%.0f%%)  Fisher p=%.4f" % (
        cut, len(hi), dh, 100.0 * dh / max(1, len(hi)),
        len(lo), dl, 100.0 * dl / max(1, len(lo)),
        fisher(dh, len(hi) - dh, dl, len(lo) - dl)))

print("\n--- within-prefix: day vs month/year years ---")
for p in sorted(set(r[0] for r in rows)):
    d = sorted(r[2] for r in rows if r[0] == p and r[1] == "day")
    nd = sorted(r[2] for r in rows if r[0] == p and r[1] in ("month", "year"))
    if d and nd:
        print("  %-7s day=%s  nond=%s" % (p, d, nd))

print("\n--- modern only (year>=2000) prefix day rate ---")
byp = {}
for p, k, y in rows:
    if y is not None and y >= 2000:
        a = byp.setdefault(p, [0, 0])
        a[0] += 1
        a[1] += 1 if k == "day" else 0
for p in sorted(byp):
    n, d = byp[p]
    print("  %-7s n=%d day=%d (%.0f%%)" % (p, n, d, 100.0 * d / n))

print("\n--- Fisher tests (day vs non-day) ---")
print("10.1108 5/5 vs 10.1109 0/9:", round(fisher(5, 0, 0, 9), 5))
print("10.1108 5/5 vs 10.1016 0/8:", round(fisher(5, 0, 0, 8), 5))
print("10.1007 1/8 vs 10.1108 5/5:", round(fisher(1, 7, 5, 0), 5))
print("10.1080 4/8 vs 10.1016 0/8:", round(fisher(4, 4, 0, 8), 5))
print("10.1080 4/8 vs 10.1109 0/9:", round(fisher(4, 4, 0, 9), 5))

print("\n--- modern-only Fisher: 10.1080 vs 10.1016 ---")
m = {p: byp.get(p, [0, 0]) for p in ("10.1080", "10.1016", "10.1007", "10.1108", "10.1109")}
print(m)
if m["10.1080"][0] and m["10.1016"][0]:
    print("p =", round(fisher(m["10.1080"][1], m["10.1080"][0] - m["10.1080"][1],
                              m["10.1016"][1], m["10.1016"][0] - m["10.1016"][1]), 5))
