"""v4 回退兼容探针：v3 的 T1–T16 在 same_value_deep 内核下应全部不变（2026-12-20 13:5x）。
内核与 v4_deep_kind_probe.py 同源（短版，沙箱 6000B 限内）。"""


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


def deep(a, b):
    if kd(a) != kd(b):
        return False
    if isinstance(a, list):
        return len(a) == len(b) and all(deep(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        if len(a) != len(b) or frozenset((kd(k), k) for k in a) != frozenset((kd(k), k) for k in b):
            return False
        return all(deep(a[k], b[k]) for k in a)
    return a == b


def ps(rec, k):
    if k not in rec:
        return "D1"
    v = rec[k]
    if v is None:
        return "D2"
    if isinstance(v, list) and not v:
        return "D3"
    if isinstance(v, str) and v == "":
        return "D4"
    if isinstance(v, dict) and not v:
        return "D5"
    return "V"


B = {"A": ["id", "by", "time", "url", "title", "type"],
     "B": ["score", "descendants", "kids"], "C": ["topic"]}


def bo(k):
    for n, ks in B.items():
        if k in ks:
            return n
    return "U"


def cmp(r1, r2):
    ks = []
    for k in list(r1) + list(r2):
        if k not in ks:
            ks.append(k)
    ks.sort()
    o = {k: [] for k in ["A_diff", "B_diff", "C_phantom", "unclassified", "U_diff",
                         "rename_candidates", "rename_type_clash", "states"]}
    for k in ks:
        b = bo(k)
        if b == "C":
            o["C_phantom"].append(k)
            continue
        if b == "U":
            o["unclassified"].append(k)
            i1, i2 = k in r1, k in r2
            if i1 and i2:
                if not deep(r1[k], r2[k]):
                    o["U_diff"].append((k, r1[k], r2[k]))
            elif i1 != i2:
                o["U_diff"].append((k, r1.get(k, "<D1>"), r2.get(k, "<D1>")))
            continue
        s1, s2 = ps(r1, k), ps(r2, k)
        if s1 == "D1" or s2 == "D1":
            miss, have = (r1, r2) if s1 == "D1" and s2 == "V" else (
                (r2, r1) if s2 == "D1" and s1 == "V" else (None, None))
            if miss is not None and have.get(k) is not None:
                for uk in miss:
                    if bo(uk) == "U" and uk not in have:
                        if deep(miss[uk], have[k]):
                            o["rename_candidates"].append((k, uk))
                        elif miss[uk] == have[k]:
                            o["rename_type_clash"].append((k, uk, kd(have[k])))
        if s1 != "V" or s2 != "V":
            o["states"].append((k, s1, s2))
            continue
        if not deep(r1[k], r2[k]):
            o[b + "_diff"].append((k, r1[k], r2[k]))
    v = ("POLLUTION_CANDIDATE" if o["A_diff"] else
         "LIVE_DATA_DRIFT" if o["B_diff"] else
         "SCHEMA_RENAME_CANDIDATE" if o["rename_candidates"] else
         "UNDECIDED_PRESENCE_DIFF" if o["states"] else
         "UNDECIDED_UNCLASSIFIED_DIFF" if o["U_diff"] else
         "PHANTOM_FIELD_ONLY" if o["C_phantom"] else "IDENTICAL")
    return v, o


t1 = {"id": 50873515, "by": "alice", "time": 1766000000, "url": "https://example.org/x",
      "title": "T", "type": "story", "score": 13, "descendants": 3, "kids": [1, 2, 3]}
t2 = dict(t1, score=39, descendants=9, kids=[1, 2, 3, 4])
t3 = dict(t1, url="https://example.org/y", score=39, descendants=9)
t3.pop("kids")
t3["topic"] = "nlp"
t4 = dict(t1)
t4["kids"] = None
R = [
    ("T1", cmp(t1, t2)[0], "LIVE_DATA_DRIFT"),
    ("T2", cmp(t1, t3)[0], "POLLUTION_CANDIDATE"),
    ("T3", ps(t4, "kids"), "D2"),
    ("T4", ps(t3, "kids"), "D1"),
    ("T5", ps({"kids": []}, "kids"), "D3"),
    ("T6", cmp(t1, dict(t1))[0], "IDENTICAL"),
    ("T7", cmp(t1, dict(t1, topic="x"))[0], "PHANTOM_FIELD_ONLY"),
    ("T8", ps({"title": ""}, "title"), "D4"),
    ("T9", ps({"sections": {}}, "sections"), "D5"),
    ("T10", cmp({"title": "T"}, {"title": ""})[0], "UNDECIDED_PRESENCE_DIFF"),
    ("T11", cmp({"id": 1, "sections": [1]}, {"id": 1, "sections": [1, 2]})[0],
     "UNDECIDED_UNCLASSIFIED_DIFF"),
    ("T12", cmp({"id": 1, "sections": [1]}, {"id": 2, "sections": [1]})[0],
     "POLLUTION_CANDIDATE"),
    ("T13", cmp({"id": 9, "title": "T", "by": "a", "time": 1},
                {"id": 9, "headline": "T", "by": "a", "time": 1})[0], "SCHEMA_RENAME_CANDIDATE"),
    ("T14", cmp({"id": 9, "by": "a", "time": 1, "headline": 1},
                {"id": 9, "by": "a", "time": 1, "title": True})[0], "UNDECIDED_PRESENCE_DIFF"),
    ("T15", cmp({"id": 9, "title": "T", "by": "a", "time": 1},
                {"id": 9, "headline": "T", "by": "a", "time": 1, "ts": 1})[0],
     "SCHEMA_RENAME_CANDIDATE"),
    ("T16", cmp({"id": 1, "title": 1}, {"id": 1, "title": True})[0], "POLLUTION_CANDIDATE"),
]
f = 0
for name, got, want in R:
    ok = got == want
    if not ok:
        f += 1
    print(("PASS " if ok else "FAIL ") + name + " -> " + str(got) + " (want " + str(want) + ")")
print("v3_regression: " + str(len(R) - f) + "/" + str(len(R)) + " passed, fails=" + str(f))
