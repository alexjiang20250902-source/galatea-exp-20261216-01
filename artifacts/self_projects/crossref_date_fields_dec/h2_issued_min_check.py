"""issued 取谁？ H2 = issued == 较早的 (published-print, published-online)

fixtures 全部来自 2026-12-28 的 public_web_fetch 回执（见 project_report.md §1）。
运行：hand.run_sandbox(rel_path="self_projects/crossref_date_fields_dec/h2_issued_min_check.py")
"""

FIXTURES = [
    # (doi, online, print, issued)
    ("10.1080/02681307.2015.1113091", (2015, 12, 14), (2015, 1, 2), (2015, 1, 2)),
    ("10.1080/00305316.2015.1101720", (2015, 11, 16), (2015, 1, 2), (2015, 1, 2)),
    ("10.31617/m.knute.2015-291", (2025,), (2015,), (2015,)),
    ("10.5612/slavicreview.74.4.920", (2017, 1, 20), (2015,), (2015,)),
    ("10.1051/matecconf/20153406002", (2015, 12, 11), (2015,), (2015,)),
    ("10.1159/000441934", (2015, 11, 23), (2015,), (2015,)),
    ("10.1186/1748-7161-10-s1-p30", (2015, 1, 19), (2015, 12), (2015, 1, 19)),
    ("10.1186/1748-7161-10-s1-o44", (2015, 1, 19), (2015, 12), (2015, 1, 19)),
]


def cmp_dp(a, b):
    """按 date-parts 精度逐位比较；缺位视为未知。返回 -1/0/1 或 None(不可比)。"""
    if not a or not b:
        return None
    n = max(len(a), len(b))
    a2 = list(a) + [0] * (n - len(a))
    b2 = list(b) + [0] * (n - len(b))
    # 只在公共精度上可比: 用较短精度截断
    m = min(len(a), len(b))
    a3, b3 = list(a[:m]), list(b[:m])
    r3 = (a3 > b3) - (a3 < b3)
    return r3


def verdict(online, print_, issued):
    """H2 判定: issued 应为「较早者」(公共精度内)。返回 PASS / FAIL / UNVERIFIABLE。"""
    if cmp_dp(print_, online) is None:
        return "UNVERIFIABLE(no one field)"
    if not issued:
        return "UNVERIFIABLE(no issued)"
    # 取公共精度下较早者
    m = min(len(online), len(print_), len(issued))
    o, p, i = tuple(online[:m]), tuple(print_[:m]), tuple(issued[:m])
    r = cmp_dp(online, print_)
    if r is None:
        return "UNVERIFIABLE"
    earlier = p if r > 0 else (o if r < 0 else o)  # print 列在前时 r>0 => print 更早
    return "PASS" if i == earlier else "FAIL"


if __name__ == "__main__":
    pass_n = fail_n = unv_n = 0
    for doi, online, print_, issued in FIXTURES:
        v = verdict(online, print_, issued)
        if v == "PASS":
            pass_n += 1
        elif v == "FAIL":
            fail_n += 1
        else:
            unv_n += 1
        print(f"{doi:42s} {v:12s} online={online} print={print_} issued={issued}")
    print(f"\nPASS={pass_n} FAIL={fail_n} UNVERIFIABLE={unv_n} total={len(FIXTURES)}")
    print("H2 立：FAIL==0 且 PASS>=8 ->", fail_n == 0 and pass_n >= 8)
