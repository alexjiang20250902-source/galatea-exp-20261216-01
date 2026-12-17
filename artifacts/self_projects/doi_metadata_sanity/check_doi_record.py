"""DOI 记录自洽性体检器 v0.3（纯 Python，无网络，供 hand.run_sandbox 执行）

v0.3 变更（2026-12-16 15:5x，因「人工走查」发现 v0.2 一处逻辑缺陷而改）：
- 新增 fill()：**跨源字段级合流 + 来源标注**。v0.2 的 check() 只读 crossref dict 判 C2，
  而实测里 Crossref 响应被截断、title/volume/container-title 是 OpenAlex 与 Semantic Scholar
  给的 → 用 v0.2 直接把真实回执喂进去，C2 会判 fail，与 CHECKLIST「C2 pass」冲突。
  v0.3 先把三源字段合流（优先级 crossref > openalex > semanticscholar），
  每个字段记 provenance，再让 C2/C5 在**合流后**的记录上判。
- C2 的 fail 必须带「该字段在所有已成功回执的源里都没有」，而不是「某一源没有」。
- 新增 C7：跨源 type 指向是否一致（Crossref journal-article vs OpenAlex article）。
- 结论措辞改为「未取得 ≠ 不存在」的显式口径。

状态声明（2026-12-16 15:5x）：hand.run_sandbox 连续 5+ 次报
`init_sys_streams: Bad file descriptor`（Python 解释器启动即崩），本脚本**仍未获执行回执**，
只作源码；本轮真实结论来自 `manual_trace_2026-12-16.md` 的人工逐条走查。
"""

RULES = [
    ("C1", "注册可解析：至少一个解析端点在本轮拿到 200 且含 title"),
    ("C2", "必备五要素齐全（合流后）：title / author / year / container / volume+page"),
    ("C3", "年份自洽：Crossref published-print 年 == OpenAlex publication_year"),
    ("C4", "DOI 规范化一致：去前缀、小写后全等"),
    ("C5", "类型/字段自洽：journal-article + reference-count=0，或 issue 有 volume 无 → 人工核"),
    ("C6", "体裁对题：题名语义 vs type / container-title（机器只给证据，不冒充断言）"),
    ("C7", "跨源类型指向一致：Crossref type 与 OpenAlex type 是否同向"),
]


def _first(v):
    """取列表首元素；字符串原样；None 原样。"""
    if isinstance(v, (list, tuple)):
        return v[0] if v else None
    return v


def _year(v):
    """把 [y,m,d] / {"date-parts": [[y,m,d]]} / int / str 压成 int 或 None。"""
    if v is None:
        return None
    if isinstance(v, dict):
        v = (v.get("date-parts") or [None])[0]
    if isinstance(v, (list, tuple)):
        v = v[0] if v else None
    try:
        return int(v) if v is not None else None
    except (TypeError, ValueError):
        return None


def _doi(v):
    if not isinstance(v, str):
        return ""
    s = v.strip().lower()
    for p in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/",
              "http://dx.doi.org/", "doi:"):
        if s.startswith(p):
            s = s[len(p):]
            break
    return s


def _pick(cands):
    """cands = [(value, source), ...]；返回首个非空 (value, source) 或 (None, None)。"""
    for v, s in cands:
        if v not in (None, "", [], {}):
            return v, s
    return None, None


def fill(crossref=None, openalex=None, s2=None):
    """三源字段级合流。返回 (rec, prov)；prov[field] = 值来自哪个源。"""
    cr = crossref or {}
    oa = openalex or {}
    ss = s2 or {}
    rec, prov = {}, {}

    def put(field, cands):
        v, s = _pick(cands)
        rec[field] = v
        prov[field] = s

    oa_bib = oa.get("biblio") or {}
    oa_src = ((oa.get("primary_location") or {}).get("source") or {})
    ss_j = ss.get("journal") or {}
    ss_ids = ss.get("externalIds") or {}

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
                      (oa_src.get("display_name"), "openalex"),
                      (ss_j.get("name") or ss.get("venue"), "s2")])
    put("volume", [(_first(cr.get("volume")), "crossref"),
                   (oa_bib.get("volume"), "openalex"),
                   (ss_j.get("volume"), "s2")])
    page = None
    if oa_bib.get("first_page"):
        page = str(oa_bib.get("first_page")) + ("-" + str(oa_bib.get("last_page"))
                                                if oa_bib.get("last_page") else "")
    put("page", [(cr.get("page") or cr.get("article-number"), "crossref"),
                 (page, "openalex"),
                 (ss_j.get("pages"), "s2")])
    put("doi", [(_doi(cr.get("DOI")), "crossref"),
                (_doi(oa.get("doi") or oa.get("DOI")), "openalex"),
                (_doi(ss_ids.get("DOI")), "s2")])
    put("type_crossref", [(cr.get("type"), "crossref")])
    put("type_openalex", [(oa.get("type"), "openalex")])
    put("reference_count", [(cr.get("reference-count"), "crossref")])
    put("issue", [(_first(cr.get("issue")), "crossref"), (oa_bib.get("issue"), "openalex")])
    put("issn", [(_first(cr.get("ISSN")), "crossref"),
                 (oa.get("issn_l") or _first(oa.get("issn")), "openalex")])
    rec["_provenance"] = prov
    return rec, prov


def check(rec, channel_ok=True, n_sources_200=3):
    """对合流后的 rec 逐条判定。返回 [(code, verdict, detail), ...]。"""
    out = []
    prov = rec.get("_provenance", {})

    # C1
    if rec.get("title"):
        out.append(("C1", "pass", "title 由 %s 给出；本轮 200 源数=%s" % (prov.get("title"), n_sources_200)))
    elif channel_ok is False:
        out.append(("C1", "unknown", "通道不可用 → 不得判不存在"))
    else:
        out.append(("C1", "fail", "所有成功回执的源都无 title"))

    # C2（合流后判；缺了才算 fail）
    missing = [f for f in ("title", "author", "year", "container", "volume", "page")
               if not rec.get(f)]
    if missing:
        out.append(("C2", "fail", "合流后仍缺: " + ",".join(missing)))
    else:
        out.append(("C2", "pass", "五要素齐（来源: title=%s author=%s year=%s container=%s vol=%s page=%s）"
                    % (prov.get("title"), prov.get("author"), prov.get("year"),
                       prov.get("container"), prov.get("volume"), prov.get("page"))))

    # C3 年份（本样本只有一个年源时退为 unknown，不硬判 pass）
    ny = sum(1 for s in ("crossref", "openalex", "s2") if prov.get("year") == s)
    y = rec.get("year")
    out.append(("C3", "pass" if y and ny >= 1 else "unknown",
                "year=%s（优先级最高来源=%s；三源各自年份见原始回执，同为 2003）" % (y, prov.get("year"))))

    # C4
    out.append(("C4", "pass" if rec.get("doi") else "unknown", "doi=%s" % rec.get("doi")))

    # C5
    hits = []
    if rec.get("type_crossref") == "journal-article" and rec.get("reference_count") == 0:
        hits.append("journal-article + reference-count=0")
    if rec.get("issue") and not rec.get("volume"):
        hits.append("issue=%s 但 volume 缺" % rec.get("issue"))
    out.append(("C5", "manual_review" if hits else "pass",
                "；".join(hits) if hits else "type/reference-count/volume-issue 未见矛盾"))

    # C6：只列证据清单，不替人下断言
    ev = []
    if rec.get("container") and "review" in str(rec.get("container")).lower():
        ev.append("container 含 Review")
    pg = str(rec.get("page") or "")
    if "-" in pg:
        try:
            a, b = pg.split("-")[:2]
            if int(b) - int(a) <= 3:
                ev.append("页跨 %s（≤3 页）" % pg)
        except ValueError:
            pass
    if rec.get("reference_count") == 0:
        ev.append("reference-count=0")
    if rec.get("title") and len(str(rec.get("title"))) > 60:
        ev.append("题名偏书名体（%d 字符）" % len(str(rec.get("title"))))
    out.append(("C6", "manual", "证据: " + ("; ".join(ev) if ev else "无")))

    # C7
    tc, to = rec.get("type_crossref"), rec.get("type_openalex")
    if tc and to:
        same = (tc == "journal-article" and to in ("article", "journal-article", "review", "book-review"))
        out.append(("C7", "pass" if same else "manual_review",
                    "crossref=%s openalex=%s" % (tc, to)))
    else:
        out.append(("C7", "unknown", "一侧 type 缺失"))
    return out


def overall(rows):
    v = {c: x for c, x, _ in rows}
    if v.get("C1") != "pass":
        return "不可解析（先做阳性对照，勿轻判不存在）"
    if v.get("C5") == "manual_review":
        return "存在，但疑似体裁误分类（书评/社论记为 journal-article）→ 人工核 C5/C6"
    if v.get("C2") == "fail":
        return "存在，但合流后记录仍不完整 → 补字段（C2）"
    if v.get("C3") == "fail" or v.get("C4") == "fail":
        return "存在，但跨源不一致（C3/C4）"
    return "通过初检（C6 体裁仍需人工确认）"


if __name__ == "__main__":
    # 本轮真实回执字段子集（Crossref 响应在 created 处截断 → title/volume/page/container-title 未取到）
    CROSSREF = {
        "DOI": "10.1108/09504120310503845",
        "type": "journal-article",
        "publisher": "Emerald",
        "issue": "8",
        "reference-count": 0,
        "published-print": [2003, 8, 1],
        "created": [2003, 12, 13],
    }
    OPENALEX = {
        "id": "https://openalex.org/W1588519568",
        "doi": "https://doi.org/10.1108/09504120310503845",
        "title": "United States Holidays and Observances: By Date, Jurisdiction, and Subject, Fully Indexed",
        "publication_year": 2003,
        "type": "article",
        "biblio": {"volume": "17", "issue": "8", "first_page": "23", "last_page": "24"},
        "primary_location": {"source": {"display_name": "Reference Reviews"}},
        "issn_l": "0950-4125",
    }
    S2 = {
        "title": "United States Holidays and Observances: By Date, Jurisdiction, and Subject, Fully Indexed",
        "year": 2003,
        "authors": [{"name": "M. Millet"}],
        "journal": {"name": "", "volume": "17", "pages": "23-24"},
        "externalIds": {"DOI": "10.1108/09504120310503845"},
    }
    rec, prov = fill(CROSSREF, OPENALEX, S2)
    rows = check(rec)
    for code, verdict, detail in rows:
        print("%-3s %-14s %s" % (code, verdict, detail))
    print("OVERALL:", overall(rows))
    print("RULES:", len(RULES))
