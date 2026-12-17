"""DOI 记录自洽性体检器 v0.4（紧凑可执行版，供 hand.run_sandbox 内联运行）

v0.4 变更（2026-12-17 06:5x）：
- v0.3 (10678B) 超出 hand.run_sandbox 的 code_too_large 边界，无法整文件执行 →
  压缩为紧凑单文件（同一 RULES / 同一 fill() 三源合流逻辑 / 同一 check() 判定），
  使沙箱能真正跑出回执（v0.3 此前 6 次 Bad file descriptor，从未获执行回执）。
- 新增样本常量 SAMPLE_BOOK_REVIEW（10.1108/09504120310503845）：补齐 2026-12-17
  06:5x 真实回执 container-title="Reference Reviews"、page="23-24"。
- 新增阴性/反事实自检样本 COUNTERFACTUAL（缺 author + type 冲突）验证判别力。
"""

RULES = ("C1 可解析 | C2 五要素 | C3 年份 | C4 DOI | C5 类型/字段 | C6 体裁 | C7 跨源类型")


def _first(v):
    if isinstance(v, (list, tuple)):
        return v[0] if v else None
    return v


def _year(v):
    if v is None:
        return None
    if isinstance(v, dict):
        v = (v.get("date-parts") or [None])[0]
    if isinstance(v, (list, tuple)):
        v = v[0] if v else None
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def _doi(v):
    s = (v or "").strip().lower()
    for p in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:"):
        if s.startswith(p):
            return s[len(p):]
    return s


def fill(cr=None, oa=None, ss=None):
    cr, oa, ss = cr or {}, oa or {}, ss or {}
    b = oa.get("biblio") or {}
    src = ((oa.get("primary_location") or {}).get("source") or {})
    j = ss.get("journal") or {}
    pg = ""
    if b.get("first_page"):
        pg = str(b["first_page"]) + ("-" + str(b["last_page"]) if b.get("last_page") else "")
    rec, prov = {}, {}

    def put(f, cands):
        for v, s in cands:
            if v not in (None, "", [], {}):
                rec[f], prov[f] = v, s
                return
        rec[f], prov[f] = None, None

    put("title", [(_first(cr.get("title")), "crossref"),
                  (oa.get("title") or oa.get("display_name"), "openalex"),
                  (ss.get("title"), "s2")])
    put("author", [(_first(cr.get("author")), "crossref"),
                   (((oa.get("authorships") or [{}])[0].get("author") or {}).get("display_name"), "openalex"),
                   (_first(ss.get("authors")), "s2")])
    put("year", [(_year(cr.get("published-print")), "crossref"),
                 (oa.get("publication_year"), "openalex"),
                 (ss.get("year"), "s2")])
    put("container", [(_first(cr.get("container-title")), "crossref"),
                      (src.get("display_name"), "openalex"),
                      (j.get("name") or ss.get("venue"), "s2")])
    put("volume", [(_first(cr.get("volume")), "crossref"),
                   (b.get("volume"), "openalex"), (j.get("volume"), "s2")])
    put("page", [(cr.get("page") or cr.get("article-number"), "crossref"),
                 (pg, "openalex"), (j.get("pages"), "s2")])
    put("doi", [(_doi(cr.get("DOI")), "crossref"),
                (_doi(oa.get("doi")), "openalex"),
                (_doi((ss.get("externalIds") or {}).get("DOI")), "s2")])
    rec["type_crossref"] = cr.get("type")
    rec["type_openalex"] = oa.get("type")
    rec["reference_count"] = cr.get("reference-count")
    rec["issue"] = _first(cr.get("issue")) or b.get("issue")
    rec["_provenance"] = prov
    return rec


def check(rec):
    p = rec.get("_provenance", {})
    out = []
    out.append(("C1", "pass" if rec.get("title") else "fail",
                "title 来源=%s" % p.get("title")))
    miss = [f for f in ("title", "author", "year", "container", "volume", "page") if not rec.get(f)]
    out.append(("C2", "fail" if miss else "pass",
                "缺: " + ",".join(miss) if miss else
                "五要素齐 (title=%s author=%s year=%s container=%s vol=%s page=%s)"
                % (p.get("title"), p.get("author"), p.get("year"),
                   p.get("container"), p.get("volume"), p.get("page"))))
    out.append(("C3", "pass" if rec.get("year") else "unknown", "year=%s (%s)" % (rec.get("year"), p.get("year"))))
    out.append(("C4", "pass" if rec.get("doi") else "unknown", "doi=%s" % rec.get("doi")))
    hits = []
    if rec.get("type_crossref") == "journal-article" and rec.get("reference_count") == 0:
        hits.append("journal-article + reference-count=0")
    if rec.get("issue") and not rec.get("volume"):
        hits.append("issue=%s 但 volume 缺" % rec.get("issue"))
    out.append(("C5", "manual_review" if hits else "pass", "; ".join(hits) or "未见矛盾"))
    ev = []
    if "review" in str(rec.get("container")).lower():
        ev.append("container 含 Review")
    pg = str(rec.get("page") or "")
    if "-" in pg:
        a, b2 = pg.split("-")[:2]
        if a.isdigit() and b2.isdigit() and int(b2) - int(a) <= 3:
            ev.append("页跨 %s (<=3 页)" % pg)
    if rec.get("reference_count") == 0:
        ev.append("reference-count=0")
    if rec.get("title") and len(str(rec["title"])) > 60:
        ev.append("题名偏书名体 (%d 字符)" % len(str(rec["title"])))
    out.append(("C6", "manual", "证据: " + ("; ".join(ev) or "无")))
    tc, to = rec.get("type_crossref"), rec.get("type_openalex")
    if tc and to:
        same = tc == "journal-article" and to in ("article", "journal-article", "review", "book-review")
        out.append(("C7", "pass" if same else "manual_review", "crossref=%s openalex=%s" % (tc, to)))
    else:
        out.append(("C7", "unknown", "一侧 type 缺失"))
    return out


def overall(rows):
    v = {c: x for c, x, _ in rows}
    if v.get("C1") != "pass":
        return "不可解析"
    if v.get("C5") == "manual_review":
        return "存在，但疑似体裁误分类 -> 人工核 C5/C6"
    if v.get("C2") == "fail":
        return "存在，但合流后记录仍不完整"
    if v.get("C3") == "fail" or v.get("C4") == "fail":
        return "存在，但跨源不一致"
    return "通过初检（C6 体裁仍需人工确认）"


SAMPLE_BOOK_REVIEW = (
    {"DOI": "10.1108/09504120310503845", "type": "journal-article", "publisher": "Emerald",
     "issue": "8", "reference-count": 0, "published-print": [2003, 8, 1],
     "created": [2003, 12, 13], "container-title": ["Reference Reviews"], "page": "23-24"},
    {"id": "W1588519568", "doi": "https://doi.org/10.1108/09504120310503845",
     "title": "United States Holidays and Observances: By Date, Jurisdiction, and Subject, Fully Indexed",
     "publication_year": 2003, "type": "article",
     "biblio": {"volume": "17", "issue": "8", "first_page": "23", "last_page": "24"},
     "primary_location": {"source": {"display_name": "Reference Reviews"}}, "issn_l": "0950-4125"},
    {"title": "United States Holidays and Observances: By Date, Jurisdiction, and Subject, Fully Indexed",
     "year": 2003, "authors": [{"name": "M. Millet"}],
     "journal": {"name": "", "volume": "17", "pages": "23-24"},
     "externalIds": {"DOI": "10.1108/09504120310503845"}},
)

COUNTERFACTUAL = (
    {"DOI": "10.9999/fake", "type": "book", "issue": "3", "reference-count": 12, "published-print": [2019, 1, 1]},
    {"doi": "https://doi.org/10.9999/fake", "title": "A Book", "publication_year": 2020, "type": "article",
     "biblio": {"volume": "1", "first_page": "1", "last_page": "2"}},
    None,
)


def run(sample, name):
    rec = fill(*sample)
    rows = check(rec)
    print("=== %s ===" % name)
    for c, v, d in rows:
        print("%-3s %-14s %s" % (c, v, d))
    print("OVERALL:", overall(rows))


if __name__ == "__main__":
    run(SAMPLE_BOOK_REVIEW, "SAMPLE 10.1108/09504120310503845")
    run(COUNTERFACTUAL, "COUNTERFACTUAL 10.9999/fake")
