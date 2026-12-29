"""Crossref 日期字段对照器 v1（纯算术，零网络）

数据：2026-12-16 ~ 12-29 已落盘真实回执里抄出的 date-parts 原值（src 注出处文件）。
约定：date-parts 内层长度 = 精度（3=日, 2=月, 1=年）；None = 字段缺席/未取到。
比较一律在「公共精度」上截到 min(len) 逐位比。
H2 : issued == 较早者(published-print, published-online)
H2': 放宽版——只有一个在场时 issued == 在场者（两个都不在场 -> NA）
H3 : published == issued

运行：hand.run_sandbox(rel_path="self_projects/crossref_date_fields_dec/date_field_comparator.py")
"""

# (doi, issued, published, print, online, src)
FIXTURES = [
    ("10.1080/02681307.2015.1113091", [2015,1,2], [2015,1,2], [2015,1,2], [2015,12,14], "report §1.1 R4"),
    ("10.1080/00305316.2015.1101720", [2015,1,2], [2015,1,2], [2015,1,2], [2015,11,16], "report §1.1 R4"),
    ("10.31617/m.knute.2015-291", [2015], None, [2015], [2025], "report §1.1 R1"),
    ("10.5612/slavicreview.74.4.920", [2015], None, [2015], [2017,1,20], "report §1.1 R1"),
    ("10.1051/matecconf/20153406002", [2015], None, [2015], [2015,12,11], "report §1.1 R2"),
    ("10.1159/000441934", [2015], None, [2015], [2015,11,23], "report §1.1 R2"),
    ("10.1186/1748-7161-10-s1-p30", [2015,1,19], None, [2015,12], [2015,1,19], "report §1.2 F1"),
    ("10.1186/1748-7161-10-s1-o44", [2015,1,19], None, [2015,12], [2015,1,19], "report §1.2 F1"),
    ("10.1186/2047-2994-4-s1-p169", [2015,6,16], None, [2015,12], [2015,6,16], "12-27 filter 卡 §一-1"),
    ("10.1177/1098612x15590869", [2015,6,12], None, [2016,8], [2015,6,12], "12-27 filter 卡 §一-1"),
    ("10.1080/09639489.2014.891577", [2014,3,20], None, [2014,10,2], [2014,3,20], "12-27 filter 卡 §三"),
    ("10.1080/01419870.2014.887751", [2014,3,7], None, [2014,8,24], [2014,3,7], "12-27 filter 卡 §三"),
    ("10.1038/nature14539", [2015,5,27], [2015,5,27], [2015,5,28], [2015,5,27], "12-27 nature14539 卡 §一"),
    ("10.1145/3065386", [2017,5,24], None, [2017,5,24], [2017,5,24], "12-27 second_doi 卡 §二"),
    ("10.1038/nature12373", [2013,7,31], [2013,7,31], [2013,8], [2013,7,31], "12-27 nature12373 卡 §一"),
    ("10.1103/physrevlett.116.061102", [2016,2,11], None, None, [2016,2,11], "12-27 PRL 卡 §一 (print 缺席)"),
    ("10.1108/09504120310503845", [2003,8,1], None, [2003,8,1], None, "12-16 issued_print 卡 (online 缺席)"),
    ("10.1109/TRPMS.2018.2884320", [2019,7], None, [2019,7], None, "12-16 dateparts 卡 (online 未取)"),
    ("10.1182/blood-2012-04-422907", [2012,7,24], None, None, [2012,7,24], "12-17 四字段矩阵 #4 (print 缺席)"),
    ("10.1080/10255842.2026.2751469", [2026,10,29], None, None, [2026,10,29], "12-17 四字段矩阵 #5 (print 未取)"),
    ("10.15760/etd.6294", [2000,1,1], [2000,1,1], None, [2000,1,1], "12-29 step3 卡 §一-1 (无 print)"),
    ("10.1080/14452294.2015.1083515", [2015,1,2], None, [2015,1,2], [2015,11,16], "12-29 11:3x offset=2 回执 TI-c5deed59d779a955"),
    ("10.1093/oxfordhb/9780199662128.013.0043", [2015,1,22], None, [2015,1,22], [2015,11,12], "12-29 11:3x offset=2 回执 TI-c5deed59d779a955"),
    ("10.5555/pubdate9", [2000], [2000], [2000], [2010], "12-27 pubdate9 卡 (测试前缀)"),
    ("10.1080/13264826.2015.1064142", [2015,1,2], [2015,1,2], [2015,1,2], [2015,12,16], "12-29 12:0x 直连 offset=4 回执 TI-40c5d620702fb1ca"),
    ("10.3402/rlt.v23.27986", [2015,1,14], [2015,1,14], [2015,1,14], [2015,12,18], "12-29 12:4x 直连 offset=6 回执 TI-b5131f04161974b5 (完整字段)"),
    ("10.1080/13200968.2015.1105771", [2015,1,2], None, [2015,1,2], [2015,11,15], "12-29 12:5x 直连 offset=8 回执 TI-6465ee16220b2126 (select 无 published)"),
    ("10.1080/13200968.2015.1045114", [2015,1,2], None, [2015,1,2], [2015,11,15], "12-29 12:5x 直连 offset=8 回执 TI-6465ee16220b2126 (select 无 published)"),
    ("10.1080/13264826.2015.1063524", [2015,1,2], None, [2015,1,2], [2015,12,16], "12-29 12:5x 直连 offset=10 回执 TI-9abf45e07c3ea0eb (select 无 published)"),
    ("10.1080/02681307.2015.1113089", [2015,1,2], None, [2015,1,2], [2015,12,14], "12-29 12:5x 直连 offset=10 回执 TI-9abf45e07c3ea0eb (select 无 published)"),
    ("10.1093/oxfordhb/9780199662128.013.0040", [2015,1,22], None, [2015,1,22], [2015,11,12], "12-29 13:0x 直连 offset=12 回执 TI-3f3af1860cf84613 (select 无 published)"),
    ("10.1093/oxfordhb/9780199662128.013.0041", [2015,1,22], None, [2015,1,22], [2015,11,12], "12-29 13:1x 直连 offset=14 回执 TI-5e0b29e6d4793551 (select 无 published)"),
    ("10.1080/19445571.2015.1114758", [2015,1,2], None, [2015,1,2], [2015,11,13], "12-29 13:1x 直连 offset=14 回执 TI-5e0b29e6d4793551 (select 无 published)"),
    ("10.1080/11956860.2015.1120511", [2015,1,2], None, [2015,1,2], [2015,12], "12-29 13:2x 直连 offset=16 回执 TI-a890aafa7ee137d7"),
    ("10.1093/nar/gku1241", [2015,1,28], None, [2015,1,28], [2015,12,12], "12-29 13:2x 直连 offset=16 回执 TI-a890aafa7ee137d7"),
    ("10.1080/02681307.2015.1113085", [2015,1,2], None, [2015,1,2], [2015,12,14], "12-29 13:3x 直连 offset=20 回执 TI-be921e3193725d22 (回执仅露前2条)"),
    ("10.1093/oxfordhb/9780199662128.013.0020", [2015,1,22], None, [2015,1,22], [2015,11,12], "12-29 13:3x 直连 offset=20 回执 TI-be921e3193725d22 (回执仅露前2条)"),
]
TEST_PREFIX = "10.5555/"


def cmp_dp(a, b):
    m = min(len(a), len(b))
    x, y = tuple(a[:m]), tuple(b[:m])
    return (x > y) - (x < y)


def judge(issued, pub, pr, on):
    out = {"h2": "NA", "h2r": "NA", "h3": "NA", "why": "", "gap": ""}
    if issued is not None and pub is not None:
        m = min(len(issued), len(pub))
        out["h3"] = ("PASS" if tuple(issued[:m]) == tuple(pub[:m]) else "FAIL") + (f"(p{m})" if len(issued) != len(pub) else "")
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
            out["h2"] = ("PASS" if tuple(issued[:m]) == tuple(earlier[:m]) else "FAIL") + (f"(p{m})" if m < max(len(issued), len(pr), len(on)) else "")
            out["gap"] = "print-earlier" if c < 0 else "online-earlier"
    if issued is not None and (pr is not None or on is not None):
        present = [v for v in (pr, on) if v is not None]
        if len(present) == 1:
            m = min(len(issued), len(present[0]))
            out["h2r"] = ("PASS" if tuple(issued[:m]) == tuple(present[0][:m]) else "FAIL") + (f"(p{m})" if m < max(len(issued), len(present[0])) else "")
        elif out["h2"][:4] in ("PASS", "FAIL"):
            out["h2r"] = out["h2"]
    return out


def summarize(rows):
    from collections import Counter
    c2, c3, kind, c2r = Counter(), Counter(), Counter(), Counter()
    for doi, iss, pub, pr, on, src in rows:
        r = judge(iss, pub, pr, on)
        c2[r["h2"].split("(")[0]] += 1
        c2r[r["h2r"].split("(")[0]] += 1
        c3[r["h3"].split("(")[0]] += 1
        kind[r["gap"] or r["why"].split(" ")[0]] += 1
    return c2, c3, kind, c2r


def main():
    real = [r for r in FIXTURES if not r[0].startswith(TEST_PREFIX)]
    test = [r for r in FIXTURES if r[0].startswith(TEST_PREFIX)]
    c2, c3, kind, c2r = summarize(real)
    print("=== VERDICT (REAL n=%d) ===" % len(real))
    print("H2  PASS=%d FAIL=%d NA=%d -> alive=%s" % (c2.get("PASS",0), c2.get("FAIL",0), c2.get("NA",0), c2.get("FAIL",0)==0))
    print("H2' PASS=%d FAIL=%d NA=%d -> alive=%s" % (c2r.get("PASS",0), c2r.get("FAIL",0), c2r.get("NA",0), c2r.get("FAIL",0)==0))
    print("H3  PASS=%d FAIL=%d NA=%d" % (c3.get("PASS",0), c3.get("FAIL",0), c3.get("NA",0)))
    print("gap:", dict(kind))
    t2, t3, tk, t2r = summarize(test)
    print("TEST_PREFIX n=%d H2=%s H2'=%s H3=%s" % (len(test), dict(t2), dict(t2r), dict(t3)))
    print()
    for label, rows in (("REAL", real), ("TEST", test)):
        print("==", label)
        for doi, iss, pub, pr, on, src in rows:
            r = judge(iss, pub, pr, on)
            print(f"{doi:36s} H2={r['h2']:9s} H2'={r['h2r']:9s} H3={r['h3']:9s} {r['gap'] or r['why']}")


if __name__ == "__main__":
    main()
