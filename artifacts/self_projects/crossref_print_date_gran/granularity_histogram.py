#!/usr/bin/env python3
"""Crossref published-print 粒度分布 · 可复算直方图（纯算术，无外部依赖）.

用法：在 hand.run_sandbox(rel_path='.../granularity_histogram.py') 里跑。
数据源：samples_published_print.json 的原值台账（内联，避免沙箱文件访问）。
口径：len(date_parts)==1 -> year; ==2 -> month; ==3 -> day;
      [] -> none(空内层 [ [] ]); 字段缺席 -> absent;
      出现 4 元素或非整数 -> unclassified（触发分类器改版，见报告 §五证伪线）.
"""

LEDGER = [
    ("r.jina.ai 10.1108 p1 item1", [2006, 4, 1]),
    ("r.jina.ai 10.1108 p1 item2", [2019, 11, 21]),
    ("r.jina.ai 10.1108 p1 item3", [2024, 5, 24]),
    ("r.jina.ai 10.1108 p1 item4", [2001, 2, 1]),
    ("10.1108/09504120310503845", [2003, 8, 1]),
    ("10.1038/nature14539", [2015, 5, 28]),
    ("10.1109/TRPMS.2018.2884320", [2019, 7]),
]

# 占位黑名单（报告 §一）：year<1000 或 (1900,1,1)/(1970,1,1)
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
    details = []
    for src, dp in LEDGER:
        k = classify(dp)
        counts[k] = counts.get(k, 0) + 1
        details.append((src, dp, k))
    n = len(LEDGER)
    order = ["day", "month", "year", "none", "absent", "blacklist", "unclassified"]
    print("n =", n)
    for k in order:
        c = counts.get(k, 0)
        print("%-12s %3d  %5.1f%%" % (k, c, 100.0 * c / n if n else 0.0))
    print("--- per-row ---")
    for src, dp, k in details:
        print("%-32s %-18s %s" % (src, str(dp), k))
    # 分层小计：仅 r.jina.ai 未排序首页 4 条（同源、非随机）
    home = [k for src, dp, k in details if src.startswith("r.jina.ai")]
    print("r.jina.ai 首页4条 ->", {"day": home.count("day"), "month": home.count("month"), "year": home.count("year")})


main()
