"""v4 probe: 深递归同型（same_value_deep）替代顶层 kind_of 的回归实测 (2026-12-20 13:4x)。
沙箱内联执行，不 import；判据内核与 field_drift_classifier_v4.py 同源（逐行同义）。"""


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
        if len(a) != len(b):
            return False
        if frozenset((kd(k), k) for k in a) != frozenset((kd(k), k) for k in b):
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
            if s1 == "D1" and s2 == "V":
                miss, have = r1, r2
            elif s2 == "D1" and s1 == "V":
                miss, have = r2, r1
            else:
                miss, have = None, None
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


# --- 语义预设（v3 漏洞的根） ---
assert ([1] == [True]) is True
assert ({"a": 1} == {"a": True}) is True
assert ({1: "x"} == {True: "x"}) is True

CASES = [
    ("P1 B桶 kids [1] vs [True]", {"id": 1, "kids": [1]}, {"id": 1, "kids": [True]}, "LIVE_DATA_DRIFT"),
    ("P2 rename deep clash", {"id": 1, "title": [1], "by": "a", "time": 1},
     {"id": 1, "headline": [True], "by": "a", "time": 1}, "UNDECIDED_PRESENCE_DIFF"),
    ("P3 U桶 o.a 1 vs True", {"id": 1, "o": {"a": 1}}, {"id": 1, "o": {"a": True}},
     "UNDECIDED_UNCLASSIFIED_DIFF"),
    ("P4 score 1 vs 1.0", {"id": 1, "score": 1}, {"id": 1, "score": 1.0}, "LIVE_DATA_DRIFT"),
    ("P5 kids 深 [1,[2]]", {"id": 1, "kids": [1, [2]]}, {"id": 1, "kids": [True, [2]]},
     "LIVE_DATA_DRIFT"),
    ("P6 嵌套 dict 键", {"id": 1, "o": {1: "x"}}, {"id": 1, "o": {True: "x"}},
     "UNDECIDED_UNCLASSIFIED_DIFF"),
    ("P7 o {} vs []", {"id": 1, "o": {}}, {"id": 1, "o": []}, "UNDECIDED_UNCLASSIFIED_DIFF"),
    ("P8 kids [0] vs [False]", {"id": 1, "kids": [0]}, {"id": 1, "kids": [False]},
     "LIVE_DATA_DRIFT"),
    ("P9 哨兵字符串字面", {"id": 1, "x": "<D1>"}, {"id": 1}, "UNDECIDED_UNCLASSIFIED_DIFF"),
    ("P10 对照组 clean", {"id": 1, "kids": [1, 2]}, {"id": 1, "kids": [1, 2]}, "IDENTICAL"),
    ("P11 真重命名", {"id": 1, "title": "T", "by": "a", "time": 1},
     {"id": 1, "headline": "T", "by": "a", "time": 1}, "SCHEMA_RENAME_CANDIDATE"),
    ("P12 D4 vs V", {"id": 1, "title": "T"}, {"id": 1, "title": ""}, "UNDECIDED_PRESENCE_DIFF"),
]

fails = 0
for name, a, b, want in CASES:
    got = cmp(a, b)[0]
    ok = got == want
    if not ok:
        fails += 1
    print(("PASS " if ok else "FAIL ") + name + " -> " + got)
print("summary: " + str(len(CASES) - fails) + "/" + str(len(CASES)) + " passed, fails=" + str(fails))
print("identity_checks: parent_dict_eq_under_kids_list = " + str({"id": 1, "kids": [1]} == {"id": 1, "kids": [True]}))

# --- 回退兼容：v3 原 16 条回归在 v4 下应全部不变 ---
t1 = {"id": 50873515, "by": "alice", "time": 1766000000, "url": "https://example.org/x",
      "title": "T", "type": "story", "score": 13, "descendants": 3, "kids": [1, 2, 3]}
t2 = dict(t1, score=39, descendants=9, kids=[1, 2, 3, 4])
t3 = dict(t1, url="https://example.org/y", score=39, descendants=9)
t3.pop("kids")
t3["topic"] = "nlp"
t4 = dict(t1)
t4["kids"] = None
R = [
    ("T1 live_data", cmp(t1, t2)[0], "LIVE_DATA_DRIFT"),
    ("T2 url_changed", cmp(t1, t3)[0], "POLLUTION_CANDIDATE"),
    ("T3 D2", ps(t4, "kids"), "D2"),
    ("T4 D1", ps(t3, "kids"), "D1"),
    ("T5 D3", ps({"kids": []}, "kids"), "D3"),
    ("T6 self", cmp(t1, dict(t1))[0], "IDENTICAL"),
    ("T7 phantom", cmp(t1, dict(t1, topic="x"))[0], "PHANTOM_FIELD_ONLY"),
    ("T8 D4", ps({"title": ""}, "title"), "D4"),
    ("T9 D5", ps({"sections": {}}, "sections"), "D5"),
    ("T10 D4_vs_V", cmp({"title": "T"}, {"title": ""})[0], "UNDECIDED_PRESENCE_DIFF"),
    ("T11 U_diff", cmp({"id": 1, "sections": [1]}, {"id": 1, "sections": [1, 2]})[0],
     "UNDECIDED_UNCLASSIFIED_DIFF"),
    ("T12 U_same_A_diff", cmp({"id": 1, "sections": [1]}, {"id": 2, "sections": [1]})[0],
     "POLLUTION_CANDIDATE"),
    ("T13 rename", cmp({"id": 9, "title": "T", "by": "a", "time": 1},
                       {"id": 9, "headline": "T", "by": "a", "time": 1})[0],
     "SCHEMA_RENAME_CANDIDATE"),
    ("T14 type_clash", cmp({"id": 9, "by": "a", "time": 1, "headline": 1},
                           {"id": 9, "by": "a", "time": 1, "title": True})[0],
     "UNDECIDED_PRESENCE_DIFF"),
    ("T15 same_type_rename", cmp({"id": 9, "title": "T", "by": "a", "time": 1},
                                 {"id": 9, "headline": "T", "by": "a", "time": 1, "ts": 1})[0],
     "SCHEMA_RENAME_CANDIDATE"),
    ("T16 int_vs_bool_A", cmp({"id": 1, "title": 1}, {"id": 1, "title": True})[0],
     "POLLUTION_CANDIDATE"),
]
f2 = 0
for name, got, want in R:
    ok = got == want
    if not ok:
        f2 += 1
    print(("PASS " if ok else "FAIL ") + "v3reg " + name + " -> " + str(got) + " (want " + str(want) + ")")
print("v3_regression: " + str(len(R) - f2) + "/" + str(len(R)) + " passed, fails=" + str(f2))
