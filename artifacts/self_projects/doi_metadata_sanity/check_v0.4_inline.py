"""DOI 体检器 v0.4 内联可执行版（<=4KB，可在 hand.run_sandbox 用 rel_path 直跑）
2026-12-17 06:5x: 沙箱恢复；整文件 10678B/7743B 均 code_too_large，故压此小版。
逻辑同 v0.3 fill() 三源合流 + check() C1-C7。"""
def g(*x):
    return next((v for v in x if v not in (None, "", [], {})), None)

def fill(cr, oa, ss):
    b = oa.get("biblio") or {}
    s = (oa.get("primary_location") or {}).get("source") or {}
    j = ss.get("journal") or {}
    pg = "%s-%s" % (b.get("first_page"), b.get("last_page")) if b.get("first_page") and b.get("last_page") else None
    r = {}
    r["title"] = (g((cr.get("title") or [None])[0], oa.get("title")), "cr" if cr.get("title") else "oa")
    r["author"] = (g((cr.get("author") or [None])[0],
                     ((oa.get("authorships") or [{}])[0].get("author") or {}).get("display_name"),
                     (ss.get("authors") or [{}])[0].get("name")), "cr" if cr.get("author") else "oa")
    r["year"] = (g((cr.get("published-print") or [None])[0], oa.get("publication_year"), ss.get("year")), "cr")
    r["container"] = (g((cr.get("container-title") or [None])[0], s.get("display_name")), "cr" if cr.get("container-title") else "oa")
    r["volume"] = (g((cr.get("volume") or [None])[0], b.get("volume"), j.get("volume")), "cr" if cr.get("volume") else "oa")
    r["page"] = (g(cr.get("page"), pg, j.get("pages")), "cr" if cr.get("page") else "oa")
    rec = {k: v[0] for k, v in r.items()}
    rec["prov"] = {k: v[1] for k, v in r.items()}
    rec["tc"], rec["to"] = cr.get("type"), oa.get("type")
    rec["rc"], rec["is"] = cr.get("reference-count"), (cr.get("issue") or [None])[0]
    return rec

def check(r):
    o = [("C1", "pass" if r["title"] else "fail", "")]
    m = [k for k in ("title", "author", "year", "container", "volume", "page") if not r.get(k)]
    o.append(("C2", "fail" if m else "pass", ("缺:" + ",".join(m)) if m else "五要素齐 " + str(r["prov"])))
    o.append(("C3", "pass" if r["year"] else "unknown", "year=%s" % r["year"]))
    o.append(("C4", "pass" if r["title"] else "unknown", ""))
    h = "journal-article+rc0" if r["tc"] == "journal-article" and r["rc"] == 0 else ""
    if r["is"] and not r["volume"]:
        h += " issue无volume"
    o.append(("C5", "manual_review" if h else "pass", h))
    ev = []
    if "review" in str(r["container"]).lower():
        ev.append("container含Review")
    p = str(r["page"] or "")
    if "-" in p:
        a, b2 = p.split("-")[:2]
        if a.isdigit() and b2.isdigit() and int(b2) - int(a) <= 3:
            ev.append("页跨%s(<=3页)" % p)
    if r["rc"] == 0:
        ev.append("rc=0")
    if r["title"] and len(r["title"]) > 60:
        ev.append("题名%d字符偏书名体" % len(r["title"]))
    o.append(("C6", "manual", ";".join(ev) or "无"))
    o.append(("C7", "pass" if r["tc"] == "journal-article" and r["to"] in ("article", "review", "book-review") else "manual_review",
              "cr=%s oa=%s" % (r["tc"], r["to"])))
    return o

CR = {"DOI": "10.1108/09504120310503845", "type": "journal-article", "issue": "8",
      "reference-count": 0, "published-print": [2003, 8, 1],
      "container-title": ["Reference Reviews"], "page": "23-24"}
OA = {"title": "United States Holidays and Observances: By Date, Jurisdiction, and Subject, Fully Indexed",
      "publication_year": 2003, "type": "article",
      "biblio": {"volume": "17", "first_page": "23", "last_page": "24"},
      "primary_location": {"source": {"display_name": "Reference Reviews"}}}
SS = {"title": "United States Holidays and Observances: By Date, Jurisdiction, and Subject, Fully Indexed",
      "year": 2003, "authors": [{"name": "M. Millet"}],
      "journal": {"volume": "17", "pages": "23-24"}}

if __name__ == "__main__":
    for name, cr, oa, ss in [
        ("SAMPLE 10.1108", CR, OA, SS),
        ("CF 10.9999/fake",
         {"DOI": "10.9999/fake", "type": "book", "issue": "3", "reference-count": 12, "published-print": [2019, 1, 1]},
         {"title": "A Book", "publication_year": 2020, "type": "article",
          "biblio": {"volume": "1", "first_page": "1", "last_page": "2"}}, {}),
    ]:
        print("==", name)
        for c, v, d in check(fill(cr, oa, ss)):
            print(c, v, "|", d)
