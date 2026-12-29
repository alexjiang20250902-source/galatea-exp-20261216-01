"""Crossref 日期字段对照器 v1（纯算术，零网络）

输入：从 2026-12-16 ~ 2026-12-29 已落盘真实回执里抄出的 date-parts 原值（见 FIXTURES 每条的 src）。
输出：逐条判定 issued 与 published-print / published-online 的关系，以及 H2 / H3 判决。

约定
- date-parts 内层长度 = 精度：3=日, 2=月, 1=年；None = 字段缺席（未观测也记 None 并标注 why）。
- 比较一律在「公共精度」上进行：截到两日期长度的较小者再逐位比。
- 三态：day / month / year / absent / unknown(未取到)。
- H2: issued == 较早者(published-print, published-online)（公共精度内）。
- H3: published == issued（公共精度内）。

运行：hand.run_sandbox(rel_path="self_projects/crossref_date_fields_dec/date_field_comparator.py")
"""

# (doi, issued, published, print, online, src)
FIXTURES = [
    # ---- 2026-12-27 ~ 12-28 反向窗口（print 早于 online）----
    ("10.1080/02681307.2015.1113091", [2015, 1, 2], [2015, 1, 2], [2015, 1, 2], [2015, 12, 14],
     "project_report.md §1.1 R4 / 12-28 回执"),
    ("10.1080/00305316.2015.1101720", [2015, 1, 2], [2015, 1, 2], [2015, 1, 2], [2015, 11, 16],
     "project_report.md §1.1 R4 / 12-28 回执"),
    ("10.31617/m.knute.2015-291", [2015], None, [2015], [2025],
     "project_report.md §1.1 R1"),
    ("10.5612/slavicreview.74.4.920", [2015], None, [2015], [2017, 1, 20],
     "project_report.md §1.1 R1"),
    ("10.1051/matecconf/20153406002", [2015], None, [2015], [2015, 12, 11],
     "project_report.md §1.1 R2"),
    ("10.1159/000441934", [2015], None, [2015], [2015, 11, 23],
     "project_report.md §1.1 R2"),
    # ---- 正向窗口（online 早于 print）----
    ("10.1186/1748-7161-10-s1-p30", [2015, 1, 19], None, [2015, 12], [2015, 1, 19],
     "project_report.md §1.2 F1"),
    ("10.1186/1748-7161-10-s1-o44", [2015, 1, 19], None, [2015, 12], [2015, 1, 19],
     "project_report.md §1.2 F1"),
    ("10.1186/2047-2994-4-s1-p169", [2015, 6, 16], None, [2015, 12], [2015, 6, 16],
     "notes/crossref_filter_online_neq_print_two_real_samples_break_bottleneck_2026-12-27.md §一-1"),
    ("10.1177/1098612x15590869", [2015, 6, 12], None, [2016, 8], [2015, 6, 12],
     "notes/crossref_filter_online_neq_print_two_real_samples_break_bottleneck_2026-12-27.md §一-1"),
    ("10.1080/09639489.2014.891577", [2014, 3, 20], None, [2014, 10, 2], [2014, 3, 20],
     "notes/crossref_filter_online_neq_print_two_real_samples_break_bottleneck_2026-12-27.md §三"),
    ("10.1080/01419870.2014.887751", [2014, 3, 7], None, [2014, 8, 24], [2014, 3, 7],
     "notes/crossref_filter_online_neq_print_two_real_samples_break_bottleneck_2026-12-27.md §三"),
    # ---- 单条 DOI 回执 ----
    ("10.1038/nature14539", [2015, 5, 27], [2015, 5, 27], [2015, 5, 28], [2015, 5, 27],
     "notes/crossref_nature14539_issued_eq_online_neq_print_first_dual_real_sample_2026-12-27.md §一"),
    ("10.1145/3065386", [2017, 5, 24], None, [2017, 5, 24], [2017, 5, 24],
     "notes/crossref_second_doi_issued_eq_online_2026-12-27.md §二"),
    ("10.1038/nature12373", [2013, 7, 31], [2013, 7, 31], [2013, 8], [2013, 7, 31],
     "notes/crossref_nature12373_real_sample_issued_eq_online_created_earlier_2026-12-27.md §一"),
    ("10.1103/physrevlett.116.061102", [2016, 2, 11], None, None, [2016, 2, 11],
     "notes/crossref_prl116061102_issued_eq_online_print_absent_314b_2026-12-27.md §一（print 缺席）"),
    ("10.1108/09504120310503845", [2003, 8, 1], None, [2003, 8, 1], None,
     "notes/crossref_issued_print_receipt_2026-12-16.md §二 + crossref_published_online_absent_verdict（online 缺席）"),
    ("10.1109/TRPMS.2018.2884320", [2019, 7], None, [2019, 7], None,
     "notes/crossref_dateparts_mechanism_1109trpms_2026-12-16.md §一（online 未取到）"),
    ("10.1182/blood-2012-04-422907", [2012, 7, 24], None, None, [2012, 7, 24],
     "notes/crossref_four_date_fields_matrix_2026-12-17.md §二 #4（print 缺席）"),
    ("10.1080/10255842.2026.2751469", [2026, 10, 29], None, None, [2026, 10, 29],
     "notes/crossref_four_date_fields_matrix_2026-12-17.md §二 #5（print 未取）"),
    ("10.15760/etd.6294", [2000, 1, 1], [2000, 1, 1], None, [2000, 1, 1],
     "notes/crossref_step3_host_cooldown_jina_1330_window_2026-12-29.md §一-1（无 print）"),
    # ---- 10.5555 测试前缀（单列，不外推）----
    ("10.5555/pubdate9", [2000], [2000], [2000], [2010],
     "notes/crossref_pubdate9_counterexample_issued_neq_online_2026-12-27.md §一（测试前缀）"),
]

TEST_PREFIX = "10.5555/"


def cmp_dp(a, b):
    """公共精度比较：截到 min(len) 再逐位比。返回 -1/0/1。"""
    m = min(len(a), len(b))
    x, y = tuple(a[:m]), tuple(b[:m])
    return (x > y) - (x < y)


def trunc(a, m):
    return tuple(a[:m])


def precision(a):
    if a is None:
        return "absent"
    return {3: "day", 2: "month", 1: "year"}.get(len(a), f"len{len(a)}")


def judge(issued, pub, pr, on):
    out = {"h2": "NA", "h2r": "NA", "h3": "NA", "why": "", "gap": ""}
    # H3
    if issued is not None and pub is not None:
        m = min(len(issued), len(pub))
        out["h3"] = "PASS" if tuple(issued[:m]) == tuple(pub[:m]) else "FAIL"
        if len(issued) != len(pub):
            out["h3"] += f"(p{min(len(issued), len(pub))})"
    # H2（严格：print 与 online 都在场）
    if issued is None or pr is None or on is None:
        miss = [n for n, v in (("issued", issued), ("print", pr), ("online", on)) if v is None]
        out["why"] = "缺 " + "/".join(miss)
    else:
        m = min(len(issued), len(pr), len(on))
        c = cmp_dp(pr, on)
        if c == 0:
            out["why"] = f"print==online @p{m}"
        else:
            earlier = pr if c < 0 else on
            out["h2"] = "PASS" if tuple(issued[:m]) == tuple(earlier[:m]) else "FAIL"
            if m < max(len(issued), len(pr), len(on)):
                out["h2"] += f"(p{m})"
                out["why"] = f"精度截到 {m} 位"
            out["gap"] = ("print-earlier" if c < 0 else "online-earlier")
    # H2'（放宽：两字段只在场一个时，issued 应等于在场的那一个；两个都不在场 -> NA）
    if issued is not None and (pr is not None or on is not None):
        present = [v for v in (pr, on) if v is not None]
        if len(present) == 1:
            m = min(len(issued), len(present[0]))
            ok = tuple(issued[:m]) == tuple(present[0][:m])
            out["h2r"] = ("PASS" if ok else "FAIL") + (f"(p{m})" if m < max(len(issued), len(present[0])) else "")
        elif out["h2"].startswith("PASS") or out["h2"].startswith("FAIL"):
            out["h2r"] = out["h2"]
    return out


def main():
    from collections import Counter
    real = [r for r in FIXTURES if not r[0].startswith(TEST_PREFIX)]
    test = [r for r in FIXTURES if r[0].startswith(TEST_PREFIX)]

    def summarize(rows):
        c2, c3, kind, c2r = Counter(), Counter(), Counter(), Counter()
        for doi, iss, pub, pr, on, src in rows:
            r = judge(iss, pub, pr, on)
            c2[r["h2"].split("(")[0]] += 1
            c2r[r["h2r"].split("(")[0]] += 1
            c3[r["h3"].split("(")[0]] += 1
            kind[r["gap"] or r["why"].split(" ")[0]] += 1
        return c2, c3, kind, c2r

    # 摘要先打（避免长行被截），明细随后
    c2, c3, kind, c2r = summarize(real)
    fails = c2.get("FAIL", 0)
    passes = c2.get("PASS", 0)
    print("=== VERDICT (REAL only, n=%d) ===" % len(real))
    print("H2  PASS=%d FAIL=%d NA=%d -> 存活: %s" % (passes, fails, c2.get("NA", 0), fails == 0))
    print("H2' PASS=%d FAIL=%d NA=%d -> 存活: %s" % (c2r.get("PASS", 0), c2r.get("FAIL", 0), c2r.get("NA", 0), c2r.get("FAIL", 0) == 0))
    print("H3 PASS=%d FAIL=%d NA=%d" % (c3.get("PASS", 0), c3.get("FAIL", 0), c3.get("NA", 0)))
    print("方向分布:", dict(kind))
    t2, t3, tk, t2r = summarize(test)
    print("TEST_PREFIX n=%d H2=%s H2'=%s H3=%s" % (len(test), dict(t2), dict(t2r), dict(t3)))
    print()

    for label, rows in (("REAL", real), ("TEST_PREFIX", test)):
        print("=" * 20, label, "n =", len(rows))
        for doi, iss, pub, pr, on, src in rows:
            r = judge(iss, pub, pr, on)
            print(f"{doi:38s} H2={r['h2']:9s} H2'={r['h2r']:9s} H3={r['h3']:9s} {r['gap'] or r['why']}")
        s = summarize(rows)
        print("H2:", dict(s[0]), " H2':", dict(s[3]), " H3:", dict(s[1]))
        print()


if __name__ == "__main__":
    main()
