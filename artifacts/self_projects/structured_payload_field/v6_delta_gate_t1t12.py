A = ["identifier", "url", "name", "is_part_of", "in_language", "license"]
B = ["description", "sections", "abstract", "main_entity", "date_modified", "event"]
M = ["version"]
CONT = ["license", "is_part_of", "in_language"]


def bk(k):
    return "A" if k in A else ("B" if k in B else ("M" if k in M else "U"))


def kd(v):
    if isinstance(v, bool):
        return "bool"
    if isinstance(v, int):
        return "int"
    if isinstance(v, float):
        return "float"
    if isinstance(v, str):
        return "str"
    if isinstance(v, list):
        return "list"
    if isinstance(v, dict):
        return "dict"
    if v is None:
        return "null"
    return "other"


def sd(a, b, g):
    if kd(a) != kd(b):
        return False
    if g and isinstance(a, float) and a != a and b != b:
        return True
    if isinstance(a, list):
        return len(a) == len(b) and all(sd(x, y, g) for x, y in zip(a, b))
    if isinstance(a, dict):
        if len(a) != len(b):
            return False
        if frozenset((kd(k), k) for k in a) != frozenset((kd(k), k) for k in b):
            return False
        return all(sd(a[k], b[k], g) for k in a)
    return a == b


def ps(r, k):
    if k not in r:
        return "D1"
    v = r[k]
    if v is None:
        return "D2"
    if isinstance(v, list) and not v:
        return "D3"
    if isinstance(v, str) and v == "":
        return "D4"
    if isinstance(v, dict) and not v:
        return "D5"
    return "V"


def cmp2(r1, r2, g):
    ks = sorted(set(list(r1) + list(r2)))
    o = {"A": [], "B": [], "M": [], "U": [], "st": [], "rn": [], "cont": []}
    for k in ks:
        b = bk(k)
        if b == "U":
            if (k in r1) != (k in r2) or not sd(r1.get(k), r2.get(k), g):
                o["U"].append(k)
            continue
        s1, s2 = ps(r1, k), ps(r2, k)
        if s1 == "D1" or s2 == "D1":
            miss, have = (r1, r2) if s1 == "D1" and s2 == "V" else ((r2, r1) if s2 == "D1" and s1 == "V" else (None, None))
            if miss and have.get(k) is not None:
                for uk in miss:
                    if bk(uk) == "U" and uk not in have and sd(miss[uk], have[k], g):
                        o["rn"].append((k, uk))
        if s1 != "V" or s2 != "V":
            o["st"].append((k, s1, s2))
            continue
        if not sd(r1[k], r2[k], g):
            o[b].append(k)
            if b == "A" and k in CONT:
                o["cont"].append(k)
    if o["A"]:
        v = "POLLUTION_CANDIDATE"
    elif o["M"] and o["B"]:
        v = "VERSION_CONTENT_COCHANGE"
    elif o["M"]:
        v = "VERSION_ONLY_DIFF"
    elif o["B"]:
        v = "LIVE_DATA_DRIFT"
    elif o["rn"]:
        v = "SCHEMA_RENAME_CANDIDATE"
    elif o["st"]:
        v = "UNDECIDED_PRESENCE_DIFF"
    elif o["U"]:
        v = "UNDECIDED_UNCLASSIFIED_DIFF"
    else:
        v = "IDENTICAL"
    return v, o


b = {"name": "Albert_Einstein", "identifier": 12345, "version": "2026-12-14T00:00:00Z",
     "event": "page_change", "url": "https://en.wikipedia.org/wiki/Albert_Einstein",
     "date_modified": "2026-12-14T00:00:00Z", "is_part_of": "enwiki", "in_language": "en",
     "license": "CC-BY-SA-4.0", "description": "physicist", "sections": "[{\"name\":\"Life\"}]",
     "abstract": "Albert Einstein was ...", "main_entity": "Q937"}
old = dict(b)
old.pop("abstract")
old["summary"] = b["abstract"]
N = float("nan")
pairs = [("T1", b, dict(b, abstract="x", version="2026-12-15T00:00:00Z")),
         ("T2", b, dict(b, version="v2")), ("T3", b, dict(b, identifier=999)),
         ("T4", b, dict(b, abstract="")), ("T5", b, dict(b)), ("T6", old, b),
         ("T7", b, dict(b, image="u")), ("T8", b, dict(b, date_modified="2026-12-16T00:00:00Z")),
         ("T9", dict(b, sections=[1]), dict(b, sections=[True])),
         ("T10", b, dict(b, license="CC0-1.0")), ("T11", b, dict(b, sections=[])),
         ("T12", b, dict(b, main_entity=None))]
ch = 0
for n, r1, r2 in pairs:
    v5, o5 = cmp2(r1, r2, False)
    v6, o6 = cmp2(r1, r2, True)
    same = (v5 == v6) and (o5["cont"] == o6["cont"])
    ch += 0 if same else 1
    print(("SAME " if same else "CHANGED ") + n + " v5=" + v5 + " v6=" + v6 + " cont=" + str(o6["cont"]))
print("delta_summary changed=" + str(ch) + "/12")
print("N2 " + cmp2(dict(b, abstract=N), dict(b, abstract="x"), True)[0])
print("N3 " + cmp2(dict(b, abstract=N), dict(b, abstract=1.0), True)[0])
