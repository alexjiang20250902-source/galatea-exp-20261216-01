"""H2/H3 判定器：Crossref 的 issued / published 与 published-print / published-online 的取值关系。

H2: issued == 较早者(published-print, published-online)   （公共精度内比较）
H3: published == issued ?

数据来源：2026-12-28 与 2026-12-29 的 public_web_fetch 回执（见 project_report.md §1 与 §4）。
运行：hand.run_sandbox(rel_path="self_projects/crossref_date_fields_dec/h2_scan.py")
"""

# 每条: (doi, issued, published, print, online) —— 缺字段用 None
ROWS = [
    # ---- 2026-12-28 回执（反向窗口：print 早于 online）----
    ("10.1080/02681307.2015.1113091", (2015, 1, 2), (2015, 1, 2), (2015, 1, 2), (2015, 12, 14)),
    ("10.1080/00305316.2015.1101720", (2015, 1, 2), (2015, 1, 2), (2015, 1, 2), (2015, 11, 16)),
    ("10.31617/m.knute.2015-291", (2015,), None, (2015,), (2025,)),
    ("10.5612/slavicreview.74.4.920", (2015,), None, (2015,), (2017, 1, 20)),
    ("10.1051/matecconf/20153406002", (2015,), None, (2015,), (2015, 12, 11)),
    ("10.1159/000441934", (2015,), None, (2015,), (2015, 11, 23)),
    # ---- 2026-12-28 回执（正向窗口：online 早于 print）----
    ("10.1186/1748-7161-10-s1-p30", (2015, 1, 19), None, (2015, 12), (2015, 1, 19)),
    ("10.1186/1748-7161-10-s1-o44", (2015, 1, 19), None, (2015, 12), (2015, 1, 19)),
]


def common(a, b):
    """公共精度截断比较；任一方缺 -> None。"""
    if not a or not b:
        return None
    m = min(len(a), len(b))
    x, y = tuple(a[:m]), tuple(b[:m])
    return (x > y) - (x < y)


def judge(issued, pub, pr, on):
    """返回 dict: h2(PASS/FAIL/NA), h3(PASS/FAIL/NA), note"""
    out = {"h2": "NA", "h3": "NA", "note": ""}
    if issued is None:
        out["note"] = "no issued"
        return out
    if pub is not None:
        m = min(len(issued), len(pub))
        out["h3"] = "PASS" if tuple(issued[:m]) == tuple(pub[:m]) else "FAIL"
    c = common(pr, on)
    if c is None:
        out["note"] = "only one of print/online"
        return out
    earlier = on if c > 0 else pr if c < 0 else None
    if earlier is None:
        out["note"] = "print==online"
        return out
    m = min(len(issued), len(earlier))
    out["h2"] = "PASS" if tuple(issued[:m]) == tuple(earlier[:m]) else "FAIL"
    if len(issued) > m or len(earlier) > m:
        out["note"] = f"precision_truncated_to_{m}"
    return out


if __name__ == "__main__":
    from collections import Counter
    c2, c3 = Counter(), Counter()
    for doi, issued, pub, pr, on in ROWS:
        r = judge(issued, pub, pr, on)
        c2[r["h2"]] += 1
        c3[r["h3"]] += 1
        print(f"{doi:40s} H2={r['h2']:4s} H3={r['h3']:4s} {r['note']}")
    print("\nH2:", dict(c2), " H3:", dict(c3), " total:", len(ROWS))
    print("H2 存活:", c2["FAIL"] == 0 and c2["PASS"] >= 6)
