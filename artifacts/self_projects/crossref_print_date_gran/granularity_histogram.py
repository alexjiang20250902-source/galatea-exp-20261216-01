#!/usr/bin/env python3
"""Crossref published-print 粒度分布 · 可复算直方图 v0.2（纯算术，无外部依赖）.

口径：len(date_parts)==1 -> year; ==2 -> month; ==3 -> day;
      [] -> none(空内层 [ [] ]); 字段缺席 -> absent;
      4 元素或非整数 -> unclassified（触发分类器改版，见报告 §五证伪线）.
分层：按 DOI 前缀（出版社）分别小计 —— 本轮首次出现「按前缀分层」的实证信号.
"""

LEDGER = [
    # prefix, doi_or_src, date_parts
    ("10.1108", "r.jina.ai p1 item1", [2006, 4, 1]),
    ("10.1108", "r.jina.ai p1 item2", [2019, 11, 21]),
    ("10.1108", "r.jina.ai p1 item3", [2024, 5, 24]),
    ("10.1108", "r.jina.ai p1 item4", [2001, 2, 1]),
    ("10.1108", "DOI 10.1108/09504120310503845", [2003, 8, 1]),
    ("10.1109", "md.dhr.wtf p1 item1", [2012, 10]),
    ("10.1109", "md.dhr.wtf p1 item2", [2010, 5]),
    ("10.1109", "md.dhr.wtf p1 item3", [2013, 7]),
    ("10.1109", "md.dhr.wtf p1 item4", [2015, 8]),
    ("10.1109", "DOI 10.1109/TRPMS.2018.2884320", [2019, 7]),
    ("10.1109", "md.dhr.wtf offset4 item1", [2010, 9]),
    ("10.1109", "md.dhr.wtf offset4 item2", [2010, 12]),
    ("10.1109", "md.dhr.wtf offset4 item3", [2006]),
    ("10.1109", "md.dhr.wtf offset4 item4 (item={} 无 published-print 字段)", None),
    ("10.1016", "md.dhr.wtf p1 item1", [2003, 6]),
    ("10.1016", "md.dhr.wtf p1 item2", [2018, 3]),
    ("10.1016", "md.dhr.wtf p1 item3", [1991, 2]),
    ("10.1016", "md.dhr.wtf p1 item4", [2015, 2]),
    ("10.1016", "r.jina.ai offset4 item1", [1925, 4]),
    ("10.1016", "r.jina.ai offset4 item2", [2013, 12]),
    ("10.1016", "r.jina.ai offset4 item3", [1955, 12]),
    ("10.1016", "r.jina.ai offset4 item4", [1965, 1]),
    ("10.1007", "r.jina.ai p1 item1", [2005, 10]),
    ("10.1007", "r.jina.ai p1 item2", [2004, 10]),
    ("10.1007", "r.jina.ai p1 item3", [2024, 7]),
    ("10.1007", "r.jina.ai p1 item4", [1969, 3]),
    ("10.1080", "md.dhr.wtf p1 item1", [1978]),
    ("10.1080", "md.dhr.wtf p1 item2", [1944, 11]),
    ("10.1080", "md.dhr.wtf p1 item3", [1984, 4]),
    ("10.1080", "md.dhr.wtf p1 item4", [2005, 2, 15]),
    ("10.1038", "DOI 10.1038/nature14539", [2015, 5, 28]),
    # --- 第 4 轮（2026-12-23）：offset=4，10.1007 + 10.1080 ---
    ("10.1007", "md.dhr.wtf offset4 item1", [1932, 12]),
    ("10.1007", "md.dhr.wtf offset4 item2", [2011, 6]),
    ("10.1007", "md.dhr.wtf offset4 item3", [2006, 12, 14]),
    ("10.1007", "md.dhr.wtf offset4 item4", [2022, 10]),
    ("10.1080", "r.jina.ai offset4 item1", [2010, 8, 15]),
    ("10.1080", "r.jina.ai offset4 item2", [2021, 3, 4]),
    ("10.1080", "r.jina.ai offset4 item3", [1953, 4]),
    ("10.1080", "r.jina.ai offset4 item4", [2023, 1, 1]),
    # --- 第 6 轮（2026-12-24 07:2x）：offset=8，10.1109 + 10.1016（现代子集复测）---
    ("10.1109", "md.dhr.wtf offset8 item1", [2017, 9]),
    ("10.1109", "md.dhr.wtf offset8 item2", [2015, 7]),
    ("10.1109", "md.dhr.wtf offset8 item3", [2007]),
    ("10.1109", "md.dhr.wtf offset8 item4", [2011, 5]),
    ("10.1016", "r.jina.ai offset8 item1", [1954, 11]),
    ("10.1016", "r.jina.ai offset8 item2", [1981, 5]),
    ("10.1016", "r.jina.ai offset8 item3", [1830, 11]),
    ("10.1016", "r.jina.ai offset8 item4", [1959, 6]),
]

BLACKLIST = {(1900, 1, 1), (1970, 1, 1)}


def classify(dp):
    if dp is None:
        return "absent"
    if len(dp) == 0:
        return "none"
    if any(not isinstance(x, int) for x in dp) or len(dp) > 3:
        return "unclassified"
    if dp[0] < 1000:
        return "blacklist"
    if len(dp) == 3 and tuple(dp) in BLACKLIST:
        return "blacklist"
    return {1: "year", 2: "month", 3: "day"}[len(dp)]


def main():
    counts = {}
    by_prefix = {}
    for prefix, src, dp in LEDGER:
        k = classify(dp)
        counts[k] = counts.get(k, 0) + 1
        d = by_prefix.setdefault(prefix, {})
        d[k] = d.get(k, 0) + 1

    n = len(LEDGER)
    print("=== 全样本 n =", n, "===")
    for k in ["day", "month", "year", "none", "absent", "blacklist", "unclassified"]:
        c = counts.get(k, 0)
        print("%-12s %3d  %5.1f%%" % (k, c, 100.0 * c / n if n else 0.0))

    print("=== 按前缀分层 ===")
    for prefix in sorted(by_prefix):
        d = by_prefix[prefix]
        tot = sum(d.values())
        parts = ", ".join("%s=%d" % (k, v) for k, v in sorted(d.items()))
        print("%-8s n=%d  %s  (day%%=%.0f%%)" % (
            prefix, tot, parts, 100.0 * d.get("day", 0) / tot))

    # 分层差异的直观量：day 占比差
    a = by_prefix["10.1108"]; b = by_prefix["10.1109"]
    da = 100.0 * a.get("day", 0) / max(1, sum(a.values()))
    db = 100.0 * b.get("day", 0) / max(1, sum(b.values()))
    print("=== 分层差 ===")
    print("10.1108 day%%=%.1f vs 10.1109 day%%=%.1f  -> 差 %.1f 个百分点" % (da, db, da - db))


main()
