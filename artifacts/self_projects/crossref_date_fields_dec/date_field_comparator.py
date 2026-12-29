"""Crossref 日期字段对照器 v1（纯算术，零网络）
date-parts 内层长度=精度(3日/2月/1年)；None=缺席。比较截到公共精度逐位比。
H2 : issued == 较早者(print,online)   H2': 仅一个在场时 issued == 在场者
H3 : published == issued
跑：hand.run_sandbox(rel_path="self_projects/crossref_date_fields_dec/date_field_comparator.py")
"""

# (doi, issued, published, print, online, src短码)
F = [
    ("10.1080/02681307.2015.1113091", [2015,1,2], [2015,1,2], [2015,1,2], [2015,12,14], "R4"),
    ("10.1080/00305316.2015.1101720", [2015,1,2], [2015,1,2], [2015,1,2], [2015,11,16], "R4"),
    ("10.31617/m.knute.2015-291", [2015], None, [2015], [2025], "R1"),
    ("10.5612/slavicreview.74.4.920", [2015], None, [2015], [2017,1,20], "R1"),
    ("10.1051/matecconf/20153406002", [2015], None, [2015], [2015,12,11], "R2"),
    ("10.1159/000441934", [2015], None, [2015], [2015,11,23], "R2"),
    ("10.1186/1748-7161-10-s1-p30", [2015,1,19], None, [2015,12], [2015,1,19], "F1"),
    ("10.1186/1748-7161-10-s1-o44", [2015,1,19], None, [2015,12], [2015,1,19], "F1"),
    ("10.1186/2047-2994-4-s1-p169", [2015,6,16], None, [2015,12], [2015,6,16], "1227f1"),
    ("10.1177/1098612x15590869", [2015,6,12], None, [2016,8], [2015,6,12], "1227f1"),
    ("10.1080/09639489.2014.891577", [2014,3,20], None, [2014,10,2], [2014,3,20], "1227s3"),
    ("10.1080/01419870.2014.887751", [2014,3,7], None, [2014,8,24], [2014,3,7], "1227s3"),
    ("10.1038/nature14539", [2015,5,27], [2015,5,27], [2015,5,28], [2015,5,27], "1227nat"),
    ("10.1145/3065386", [2017,5,24], None, [2017,5,24], [2017,5,24], "1227s2"),
    ("10.1038/nature12373", [2013,7,31], [2013,7,31], [2013,8], [2013,7,31], "1227nat"),
    ("10.1103/physrevlett.116.061102", [2016,2,11], None, None, [2016,2,11], "1227prl"),
    ("10.1108/09504120310503845", [2003,8,1], None, [2003,8,1], None, "1216ip"),
    ("10.1109/TRPMS.2018.2884320", [2019,7], None, [2019,7], None, "1216dp"),
    ("10.1182/blood-2012-04-422907", [2012,7,24], None, None, [2012,7,24], "1217m4"),
    ("10.1080/10255842.2026.2751469", [2026,10,29], None, None, [2026,10,29], "1217m5"),
    ("10.15760/etd.6294", [2000,1,1], [2000,1,1], None, [2000,1,1], "1229s3"),
    ("10.1080/14452294.2015.1083515", [2015,1,2], None, [2015,1,2], [2015,11,16], "o2"),
    ("10.1093/oxfordhb/9780199662128.013.0043", [2015,1,22], None, [2015,1,22], [2015,11,12], "o2"),
    ("10.5555/pubdate9", [2000], [2000], [2000], [2010], "测试前缀"),
    ("10.1080/13264826.2015.1064142", [2015,1,2], [2015,1,2], [2015,1,2], [2015,12,16], "o4"),
    ("10.3402/rlt.v23.27986", [2015,1,14], [2015,1,14], [2015,1,14], [2015,12,18], "o6"),
    ("10.1080/13200968.2015.1105771", [2015,1,2], None, [2015,1,2], [2015,11,15], "o8"),
    ("10.1080/13200968.2015.1045114", [2015,1,2], None, [2015,1,2], [2015,11,15], "o8"),
    ("10.1080/13264826.2015.1063524", [2015,1,2], None, [2015,1,2], [2015,12,16], "o10"),
    ("10.1080/02681307.2015.1113089", [2015,1,2], None, [2015,1,2], [2015,12,14], "o10"),
    ("10.1093/oxfordhb/9780199662128.013.0040", [2015,1,22], None, [2015,1,22], [2015,11,12], "o12"),
    ("10.1093/oxfordhb/9780199662128.013.0041", [2015,1,22], None, [2015,1,22], [2015,11,12], "o14"),
    ("10.1080/19445571.2015.1114758", [2015,1,2], None, [2015,1,2], [2015,11,13], "o14"),
    ("10.1080/11956860.2015.1120511", [2015,1,2], None, [2015,1,2], [2015,12], "o16"),
    ("10.1093/nar/gku1241", [2015,1,28], None, [2015,1,28], [2015,12,12], "o16"),
    ("10.1080/02681307.2015.1113085", [2015,1,2], None, [2015,1,2], [2015,12,14], "o20"),
    ("10.1093/oxfordhb/9780199662128.013.0020", [2015,1,22], None, [2015,1,22], [2015,11,12], "o20"),
    ("10.1080/00305316.2015.1101721", [2015,1,2], None, [2015,1,2], [2015,11,10], "o22"),
    ("10.1080/13200968.2015.1045111", [2015,1,2], None, [2015,1,2], [2015,11,15], "o22"),
    ("10.3402/ijch.v74.29482", [2015,1,31], None, [2015,1,31], [2015,12,9], "o27"),
    ("10.1080/17494060.2015.1125939", [2015,1,2], None, [2015,1,2], [2015,12,29], "o27"),
]
TEST_PREFIX = "10.5555/"

# 时间基准标注（规范：notes/crossref_date_column_time_basis_spec_2026-12-29.md）
# 格式: 语义|基准|备注 ；pipeline 类 date-parts = 同字段 date-time 的 UTC 日历位
BASIS = {
    "issued": "derived|无时区·声明日|min(print,online)",
    "published": "derived|无时区·声明日|合并口径",
    "print": "event|无时区·声明日|无 date-time",
    "online": "event|无时区·声明日|无 date-time",
    "pipeline": "created/deposited/indexed: pipeline|UTC|禁止转本地后比",
}


def print_basis():
    print("COLUMN BASIS: issued=%s | published=%s | print=%s | online=%s | %s"
          % (BASIS["issued"], BASIS["published"], BASIS["print"], BASIS["online"], BASIS["pipeline"]))
    print("  src列=source_only(回执 intent/sha256/通道)；未标注列=%s"
          % [c for c in ("issued", "published", "print", "online") if c not in BASIS])


def cmp_dp(a, b):
    m = min(len(a), len(b))
    x, y = tuple(a[:m]), tuple(b[:m])
    return (x > y) - (x < y)


def judge(issued, pub, pr, on):
    out = {"h2": "NA", "h2r": "NA", "h3": "NA", "gap": "", "why": ""}
    if issued is not None and pub is not None:
        m = min(len(issued), len(pub))
        out["h3"] = ("PASS" if tuple(issued[:m]) == tuple(pub[:m]) else "FAIL") + (f"(p{m})" if m < max(len(issued), len(pub)) else "")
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
    real = [r for r in F if not r[0].startswith(TEST_PREFIX)]
    test = [r for r in F if r[0].startswith(TEST_PREFIX)]
    c2, c3, kind, c2r = summarize(real)
    print_basis()
    print("=== VERDICT (REAL n=%d) ===" % len(real))
    print("H2  PASS=%d FAIL=%d NA=%d -> alive=%s" % (c2.get("PASS",0), c2.get("FAIL",0), c2.get("NA",0), c2.get("FAIL",0)==0))
    print("H2' PASS=%d FAIL=%d NA=%d -> alive=%s" % (c2r.get("PASS",0), c2r.get("FAIL",0), c2r.get("NA",0), c2r.get("FAIL",0)==0))
    print("H3  PASS=%d FAIL=%d NA=%d" % (c3.get("PASS",0), c3.get("FAIL",0), c3.get("NA",0)))
    print("gap:", dict(kind))
    strict = sum(1 for r in real if judge(r[1], r[2], r[3], r[4])["h2"] == "PASS")
    trunc = sum(1 for r in real if judge(r[1], r[2], r[3], r[4])["h2"].startswith("PASS("))
    print("H2 breakdown: exact(no-truncation) PASS=%d  truncated PASS=%d" % (strict, trunc))
    from collections import Counter as _C
    print("h2 values:", dict(_C(judge(r[1], r[2], r[3], r[4])["h2"] for r in real)))
    day = [r for r in real if all(v is not None and len(v) == 3 for v in (r[1], r[3], r[4]))]
    outs = [judge(r[1], r[2], r[3], r[4])["h2"] for r in day]
    print("day-precision comparable n=%d PASS=%d FAIL=%d" % (len(day), sum(o.startswith("PASS") for o in outs), sum(o.startswith("FAIL") for o in outs)))
    pe = [r for r in real if r[3] and r[4] and cmp_dp(r[3], r[4]) < 0 and judge(r[1], r[2], r[3], r[4])["h2"].startswith("PASS")]
    print("print-earlier PASS n=%d; of which issued==print exactly: %d" % (len(pe), sum(tuple(r[1]) == tuple(r[3]) for r in pe)))
    t2, t3, tk, t2r = summarize(test)
    print("TEST_PREFIX n=%d H2=%s H2'=%s H3=%s" % (len(test), dict(t2), dict(t2r), dict(t3)))
    for label, rows in (("REAL", real), ("TEST", test)):
        print("==", label)
        for doi, iss, pub, pr, on, src in rows:
            r = judge(iss, pub, pr, on)
            print(f"{doi:36s} H2={r['h2']:9s} H2'={r['h2r']:9s} H3={r['h3']:9s} {r['gap'] or r['why']}")


if __name__ == "__main__":
    main()
