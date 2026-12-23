#!/usr/bin/env python3
"""第 6 轮复算（2026-12-24）：n=47 全台账，offset=8 现代子集复测 + 分层 + Fisher.

新增本轮 8 条（offset=8，10.1109 / 10.1016 各 4 条），用于检验：
  H1: 「现代（>=2000）子集里 day% 仍按前缀分层」是否在第二段偏移上复现；
  H2: 10.1109 的 year 精度是否只是 offset=4 的孤例。
"""

LEDGER = [
    # prefix, src, date_parts
    ("10.1108", "jina p1", [2006, 4, 1]), ("10.1108", "jina p1", [2019, 11, 21]),
    ("10.1108", "jina p1", [2024, 5, 24]), ("10.1108", "jina p1", [2001, 2, 1]),
    ("10.1108", "doi", [2003, 8, 1]),
    ("10.1109", "dhr p1", [2012, 10]), ("10.1109", "dhr p1", [2010, 5]),
    ("10.1109", "dhr p1", [2013, 7]), ("10.1109", "dhr p1", [2015, 8]),
    ("10.1109", "doi", [2019, 7]),
    ("10.1109", "dhr o4", [2010, 9]), ("10.1109", "dhr o4", [2010, 12]),
    ("10.1109", "dhr o4", [2006]), ("10.1109", "dhr o4", None),
    ("10.1016", "dhr p1", [2003, 6]), ("10.1016", "dhr p1", [2018, 3]),
    ("10.1016", "dhr p1", [1991, 2]), ("10.1016", "dhr p1", [2015, 2]),
    ("10.1016", "jina o4", [1925, 4]), ("10.1016", "jina o4", [2013, 12]),
    ("10.1016", "jina o4", [1955, 12]), ("10.1016", "jina o4", [1965, 1]),
    ("10.1007", "jina p1", [2005, 10]), ("10.1007", "jina p1", [2004, 10]),
    ("10.1007", "jina p1", [2024, 7]), ("10.1007", "jina p1", [1969, 3]),
    ("10.1080", "dhr p1", [1978]), ("10.1080", "dhr p1", [1944, 11]),
    ("10.1080", "dhr p1", [1984, 4]), ("10.1080", "dhr p1", [2005, 2, 15]),
    ("10.1038", "doi", [2015, 5, 28]),
    ("10.1007", "dhr o4", [1932, 12]), ("10.1007", "dhr o4", [2011, 6]),
    ("10.1007", "dhr o4", [2006, 12, 14]), ("10.1007", "dhr o4", [2022, 10]),
    ("10.1080", "jina o4", [2010, 8, 15]), ("10.1080", "jina o4", [2021, 3, 4]),
    ("10.1080", "jina o4", [1953, 4]), ("10.1080", "jina o4", [2023, 1, 1]),
    # --- 第 6 轮（2026-12-24）：offset=8 ---
    ("10.1109", "dhr o8", [2017, 9]), ("10.1109", "dhr o8", [2015, 7]),
    ("10.1109", "dhr o8", [2007]), ("10.1109", "dhr o8", [2011, 5]),
    ("10.1016", "jina o8", [1954, 11]), ("10.1016", "jina o8", [1981, 5]),
    ("10.1016", "jina o8", [1830, 11]), ("10.1016", "jina o8", [1959, 6]),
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
    if len(dp) == 3:
        return "day"
    return "unclassified"


def comb(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(1, k + 1):
        r = r * (n - k + i) // i
    return r


def fisher(a, b, c, d):
    n = a + b + c + d
    if n == 0:
        return 1.0
    lo = max(0, a + c - (c + d))
    hi = min(a + b, a + c)
    obs = comb(a + b, a) * comb(c + d, c) / comb(n, a + c)
    tot = 0.0
    for i in range(lo, hi + 1):
        j = a + c - i
        pp = comb(a + b, i) * comb(c + d, j) / comb(n, a + c)
        if pp <= obs + 1e-12:
            tot += pp
    return tot


rows = [(p, kind(dp), dp[0] if dp else None) for p, s, dp in LEDGER]

print("n =", len(rows))
print("\n--- 全样本与按 offset=8 新增子集 ---")
o8 = [r for r in rows if r[1] is not None][-8:]
for p in ("10.1109", "10.1016"):
    sub = [r for r in rows[-8:] if r[0] == p]
    d = sum(1 for r in sub if r[1] == "day")
    print("  offset8 %-7s n=%d day=%d years=%s" % (p, len(sub), d, sorted(r[2] for r in sub)))

print("\n--- 现代子集 (year>=2000) 前缀 day% ---")
byp = {}
for p, k, y in rows:
    if y is not None and y >= 2000:
        a = byp.setdefault(p, [0, 0])
        a[0] += 1
        a[1] += 1 if k == "day" else 0
for p in sorted(byp):
    n, d = byp[p]
    print("  %-7s n=%d day=%d (%.0f%%)" % (p, n, d, 100.0 * d / n))

print("\n--- 全样本 (含现代) 前缀分布 ---")
allp = {}
for p, k, y in rows:
    a = allp.setdefault(p, {})
    a[k] = a.get(k, 0) + 1
for p in sorted(allp):
    print("  %-7s %s" % (p, allp[p]))

print("\n--- 年份极值 ---")
yrs = sorted(r[2] for r in rows if r[2] is not None)
print("  min=%d max=%d | <1900: %s" % (yrs[0], yrs[-1], [y for y in yrs if y < 1900]))

print("\n--- Fisher: day vs non-day (全样本) ---")
print("  10.1108 5/5 vs 10.1109 0/13:", round(fisher(5, 0, 0, 13), 6))
print("  10.1080 4/8 vs 10.1016 0/12:", round(fisher(4, 4, 0, 12), 6))
print("  10.1080 4/8 vs 10.1109 0/13:", round(fisher(4, 4, 0, 13), 6))
print("  10.1007 1/8 vs 10.1016 0/12:", round(fisher(1, 7, 0, 12), 6))
print("  10.1016 0/12 vs 10.1109 0/13: 两者同为0，无可检差异")

print("\n--- Fisher: 现代子集 (year>=2000) 10.1080 vs 10.1016 ---")
a = byp.get("10.1080", [0, 0]); b = byp.get("10.1016", [0, 0])
if a[0] and b[0]:
    print("  p =", round(fisher(a[1], a[0] - a[1], b[1], b[0] - b[1]), 6))

print("\n--- 10.1109 year 是否孤例 ---")
iy = [(s, dp) for p, s, dp in LEDGER if p == "10.1109" and dp and len(dp) == 1]
print("  10.1109 year 条目:", iy)

print("\n--- 10.1016 现代(>=2000) 条目 ---")
for s, dp in [(s, dp) for p, s, dp in LEDGER if p == "10.1016" and dp and dp[0] >= 2000]:
    print("  ", s, dp)
