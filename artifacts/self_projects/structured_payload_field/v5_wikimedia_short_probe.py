"""v5_wikimedia_short_probe.py — 紧凑版 v5 判据内核回归（≤5KB，绕 run_sandbox code_too_large）"""
A = ["identifier", "url", "name", "is_part_of", "in_language", "license"]
B = ["description", "sections", "abstract", "main_entity", "date_modified", "event"]
M = ["version"]
F13 = ["name", "identifier", "version", "event", "url", "date_modified", "is_part_of",
       "in_language", "license", "description", "sections", "abstract", "main_entity"]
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
    if isinstance(a, list):
        return len(a) == len(b) and all(sd(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        if len(a) != len(b):
            return False
        if frozenset((kd(k), k) for k in a) != frozenset((kd(k), k) for k in b):
            return False
        return all(sd(a[k], b[k]) for k in a)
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


def cmp2(r1, r2):
    ks = sorted(set(list(r1) + list(r2)))
    o = {"A": [], "B": [], "M": [], "U": [], "st": [], "rn": [], "cont": []}
    for k in ks:
        b = bk(k)
        if b == "U":
            if k in r1 and k in r2:
                if not sd(r1[k], r2[k]):
                    o["U"].append(k)
            else:
                o["U"].append(k)
            continue
        s1, s2 = ps(r1, k), ps(r2, k)
        if s1 == "D1" or s2 == "D1":
            miss, have = (r1, r2) if s1 == "D1" and s2 == "V" else ((r2, r1) if s2 == "D1" and s1 == "V" else (None, None))
            if miss and have.get(k) is not None:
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


def main():
    b = base()
    cov = {"A": 0, "B": 0, "M": 0, "U": 0}
    for k in F13:
        cov[bk(k)] += 1
    print("coverage", cov)
    r = []
    r.append(("T1 cochange", cmp2(b, dict(b, abstract="x", version="2026-12-15T00:00:00Z"))[0], "VERSION_CONTENT_COCHANGE"))
    r.append(("T2 version_only", cmp2(b, dict(b, version="v2"))[0], "VERSION_ONLY_DIFF"))
    r.append(("T3 id_changed", cmp2(b, dict(b, identifier=999))[0], "POLLUTION_CANDIDATE"))
    r.append(("T4 D4", cmp2(b, dict(b, abstract=""))[0], "UNDECIDED_PRESENCE_DIFF"))
    r.append(("T5 self", cmp2(b, dict(b))[0], "IDENTICAL"))
    old = dict(b)
    old.pop("abstract")
    old["summary"] = b["abstract"]
    r.append(("T6 rename", cmp2(old, b)[0], "SCHEMA_RENAME_CANDIDATE"))
    r.append(("T7 unknown_tail", cmp2(b, dict(b, image="u"))[0], "UNDECIDED_UNCLASSIFIED_DIFF"))
    r.append(("T8 date_only", cmp2(b, dict(b, date_modified="2026-12-16T00:00:00Z"))[0], "LIVE_DATA_DRIFT"))
    r.append(("T9 deep_int_bool", cmp2(dict(b, sections=[1]), dict(b, sections=[True]))[0], "LIVE_DATA_DRIFT"))
    v10, o10 = cmp2(b, dict(b, license="CC0-1.0"))
    r.append(("T10 license_contested", (v10, o10["cont"]), ("POLLUTION_CANDIDATE", ["license"])))
    r.append(("T11 D3", cmp2(b, dict(b, sections=[]))[0], "UNDECIDED_PRESENCE_DIFF"))
    r.append(("T12 D2", cmp2(b, dict(b, main_entity=None))[0], "UNDECIDED_PRESENCE_DIFF"))
    f = 0
    for n, g, w in r:
        ok = g == w
        f += 0 if ok else 1
        print(("PASS " if ok else "FAIL ") + n + " -> " + str(g) + " want " + str(w))
    print("summary: " + str(len(r) - f) + "/" + str(len(r)) + " passed; cov_U=" + str(cov["U"]))


main()
