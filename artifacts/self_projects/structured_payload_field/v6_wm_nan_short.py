"""v6_wm_nan_short.py — v5 Wikimedia 内核 + sd6(NaN 守卫), 重跑 v5 12 题 + 6 题 NaN"""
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


def sd(a, b):
    if kd(a) != kd(b):
        return False
    if isinstance(a, float) and a != a and b != b:
        return True
    if isinstance(a, list):
        return len(a) == len(b) and all(sd(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return (len(a) == len(b)
                and frozenset((kd(k), k) for k in a) == frozenset((kd(k), k) for k in b)
                and all(sd(a[k], b[k]) for k in a))
    return a == b


def nanc(v):
    if isinstance(v, float) and v != v:
        return 1
    if isinstance(v, list):
        return sum(nanc(x) for x in v)
    if isinstance(v, dict):
        return sum(nanc(x) for x in v.values())
    return 0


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


def cmp2(r1, r2):
    o = {"A": [], "B": [], "M": [], "U": [], "st": [], "rn": [], "cont": []}
    for k in sorted(set(list(r1) + list(r2))):
        b = bk(k)
        if b == "U":
            if not (k in r1 and k in r2 and sd(r1[k], r2[k])):
                o["U"].append(k)
            continue
        s1, s2 = ps(r1, k), ps(r2, k)
        if (s1 == "D1") != (s2 == "D1"):
            miss, have = (r1, r2) if s1 == "D1" else (r2, r1)
            if have.get(k) is not None:
                for uk in miss:
                    if bk(uk) == "U" and uk not in have and sd(miss[uk], have[k]):
                        o["rn"].append((k, uk))
        if s1 != "V" or s2 != "V":
            o["st"].append((k, s1, s2))
            continue
        if not sd(r1[k], r2[k]):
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


def base():
    return {"name": "Albert_Einstein", "identifier": 12345, "version": "2026-12-14T00:00:00Z",
            "event": "page_change", "url": "https://en.wikipedia.org/wiki/Albert_Einstein",
            "date_modified": "2026-12-14T00:00:00Z", "is_part_of": "enwiki", "in_language": "en",
            "license": "CC-BY-SA-4.0", "description": "physicist", "sections": "[{\"name\":\"Life\"}]",
            "abstract": "Albert Einstein was ...", "main_entity": "Q937"}


N = float("nan")
b = base()
old = dict(b)
old.pop("abstract")
old["summary"] = b["abstract"]
r = [("T1", cmp2(b, dict(b, abstract="x", version="2026-12-15T00:00:00Z"))[0], "VERSION_CONTENT_COCHANGE"),
     ("T2", cmp2(b, dict(b, version="v2"))[0], "VERSION_ONLY_DIFF"),
     ("T3", cmp2(b, dict(b, identifier=999))[0], "POLLUTION_CANDIDATE"),
     ("T4", cmp2(b, dict(b, abstract=""))[0], "UNDECIDED_PRESENCE_DIFF"),
     ("T5", cmp2(b, dict(b))[0], "IDENTICAL"),
     ("T6", cmp2(old, b)[0], "SCHEMA_RENAME_CANDIDATE"),
     ("T7", cmp2(b, dict(b, image="u"))[0], "UNDECIDED_UNCLASSIFIED_DIFF"),
     ("T8", cmp2(b, dict(b, date_modified="2026-12-16T00:00:00Z"))[0], "LIVE_DATA_DRIFT"),
     ("T9", cmp2(dict(b, sections=[1]), dict(b, sections=[True]))[0], "LIVE_DATA_DRIFT"),
     ("T10", cmp2(b, dict(b, license="CC0-1.0"))[1]["cont"], ["license"]),
     ("T11", cmp2(b, dict(b, sections=[]))[0], "UNDECIDED_PRESENCE_DIFF"),
     ("T12", cmp2(b, dict(b, main_entity=None))[0], "UNDECIDED_PRESENCE_DIFF"),
     ("N1 self NaN", cmp2(dict(b, abstract=N), dict(b, abstract=N))[0], "IDENTICAL"),
     ("N2 NaN vs str", cmp2(dict(b, abstract=N), dict(b, abstract="x"))[0], "LIVE_DATA_DRIFT"),
     ("N3 NaN vs 1.0", cmp2(dict(b, abstract=N), dict(b, abstract=1.0))[0], "LIVE_DATA_DRIFT"),
     ("N4 NaN in list", cmp2(dict(b, sections=[N, 1]), dict(b, sections=[N, 1]))[0], "IDENTICAL"),
     ("N5 nanc", nanc([N, 1, N]), 2),
     ("N6 ver NaN self", cmp2(dict(b, version=N), dict(b, version=N))[0], "IDENTICAL"),
     ("N7 ver NaN vs str", cmp2(dict(b, version=N), dict(b, abstract="x"))[0], "VERSION_CONTENT_COCHANGE"),
     ("N8 int vs float", cmp2(dict(b, sections=[1]), dict(b, sections=[1.0]))[0], "LIVE_DATA_DRIFT")]
f = 0
for n, g, w in r:
    ok = g == w
    f += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + n + " " + str(g) + " want " + str(w))
print("summary " + str(len(r) - f) + "/" + str(len(r)) + " | sd(N,N)=" + str(sd(N, N)) + " | N==N is " + str(N == N))
print("nan_count self records:", nanc({"a": N}), nanc([N, [N]]))
