"""field_drift_classifier.py — 字段版本漂移对照: 最小可复算判据内核 (v3, 2026-12-20 13:2x)

A 桶 不可变(身份骨架)  -> 任一差异 = POLLUTION_CANDIDATE
B 桶 活数据(单调累积)  -> 只有 B 差异 = LIVE_DATA_DRIFT
C 桶 幻影(样本里不存在的字段) -> 排除
D 键存在性五态 D1 缺省 / D2 null / D3 空数组 / D4 空串 / D5 空对象，互不替代
v3 收紧: (a) 重命名候选须「同值且同型」(True==1 不算同型)
         (b) 同桶 V/V 比对也查类型 (1 vs True 不再算 IDENTICAL)
"""

TRIAL_BUCKETS = {
    "A": ["id", "by", "time", "url", "title", "type"],
    "B": ["score", "descendants", "kids"],
    "C": ["topic"],
}


def bucket_of(key):
    for name, keys in TRIAL_BUCKETS.items():
        if key in keys:
            return name
    return "U"


def kind_of(v):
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


def presence_state(rec, key):
    if key not in rec:
        return "D1"
    v = rec[key]
    if v is None:
        return "D2"
    if isinstance(v, list) and len(v) == 0:
        return "D3"
    if isinstance(v, str) and v == "":
        return "D4"
    if isinstance(v, dict) and len(v) == 0:
        return "D5"
    return "V"


def compare(rec1, rec2):
    keys = []
    for k in list(rec1.keys()) + list(rec2.keys()):
        if k not in keys:
            keys.append(k)
    keys.sort()
    out = {"A_diff": [], "B_diff": [], "C_phantom": [], "unclassified": [], "U_diff": [],
           "rename_candidates": [], "rename_type_clash": [], "states": []}
    for k in keys:
        b = bucket_of(k)
        if b == "C":
            out["C_phantom"].append(k)
            continue
        if b == "U":
            out["unclassified"].append(k)
            if rec1.get(k, "<D1>") != rec2.get(k, "<D1>") or (
                    k in rec1 and k in rec2 and kind_of(rec1[k]) != kind_of(rec2[k])):
                out["U_diff"].append((k, rec1.get(k, "<D1>"), rec2.get(k, "<D1>")))
            continue
        s1, s2 = presence_state(rec1, k), presence_state(rec2, k)
        if s1 == "D1" or s2 == "D1":
            if s1 == "D1" and s2 == "V":
                miss, have = rec1, rec2
            elif s2 == "D1" and s1 == "V":
                miss, have = rec2, rec1
            else:
                miss = have = None
            if miss is not None and have.get(k) is not None:
                for uk in miss:
                    if bucket_of(uk) == "U" and uk not in have and miss[uk] == have[k]:
                        if kind_of(miss[uk]) == kind_of(have[k]):
                            out["rename_candidates"].append((k, uk))
                        else:
                            out["rename_type_clash"].append((k, uk, kind_of(have[k])))
        if s1 != "V" or s2 != "V":
            out["states"].append((k, s1, s2))
            continue
        if rec1[k] != rec2[k] or kind_of(rec1[k]) != kind_of(rec2[k]):
            out[b + "_diff"].append((k, rec1[k], rec2[k]))
    if out["A_diff"]:
        verdict = "POLLUTION_CANDIDATE"
    elif out["B_diff"]:
        verdict = "LIVE_DATA_DRIFT"
    elif out["rename_candidates"]:
        verdict = "SCHEMA_RENAME_CANDIDATE"
    elif out["states"]:
        verdict = "UNDECIDED_PRESENCE_DIFF"
    elif out["U_diff"]:
        verdict = "UNDECIDED_UNCLASSIFIED_DIFF"
    elif out["C_phantom"]:
        verdict = "PHANTOM_FIELD_ONLY"
    else:
        verdict = "IDENTICAL"
    return verdict, out


def run_tests():
    t1 = {"id": 50873515, "by": "alice", "time": 1766000000, "url": "https://example.org/x",
          "title": "T", "type": "story", "score": 13, "descendants": 3, "kids": [1, 2, 3]}
    t2 = dict(t1, score=39, descendants=9, kids=[1, 2, 3, 4])
    t3 = dict(t1, url="https://example.org/y", score=39, descendants=9)
    t3.pop("kids")
    t3["topic"] = "nlp"
    t4 = dict(t1)
    t4["kids"] = None
    r = []
    r.append(("T1 live_data", compare(t1, t2)[0], "LIVE_DATA_DRIFT"))
    r.append(("T2 url_changed", compare(t1, t3)[0], "POLLUTION_CANDIDATE"))
    r.append(("T3 D2", presence_state(t4, "kids"), "D2"))
    r.append(("T4 D1", presence_state(t3, "kids"), "D1"))
    r.append(("T5 D3", presence_state({"kids": []}, "kids"), "D3"))
    r.append(("T6 self", compare(t1, dict(t1))[0], "IDENTICAL"))
    r.append(("T7 phantom", compare(t1, dict(t1, topic="x"))[0], "PHANTOM_FIELD_ONLY"))
    r.append(("T8 D4", presence_state({"title": ""}, "title"), "D4"))
    r.append(("T9 D5", presence_state({"sections": {}}, "sections"), "D5"))
    r.append(("T10 D4_vs_V", compare({"title": "T"}, {"title": ""})[0], "UNDECIDED_PRESENCE_DIFF"))
    r.append(("T11 U_diff", compare({"id": 1, "sections": [1]}, {"id": 1, "sections": [1, 2]})[0],
              "UNDECIDED_UNCLASSIFIED_DIFF"))
    r.append(("T12 U_same_A_diff", compare({"id": 1, "sections": [1]}, {"id": 2, "sections": [1]})[0],
              "POLLUTION_CANDIDATE"))
    v8 = {"id": 9, "title": "T", "by": "a", "time": 1}
    v9 = {"id": 9, "headline": "T", "by": "a", "time": 1}
    r.append(("T13 rename", compare(v8, v9)[0], "SCHEMA_RENAME_CANDIDATE"))
    a14 = {"id": 9, "by": "a", "time": 1, "headline": 1}
    b14 = {"id": 9, "by": "a", "time": 1, "title": True}
    r.append(("T14 type_clash", compare(a14, b14)[0], "UNDECIDED_PRESENCE_DIFF"))
    a15 = {"id": 9, "title": "T", "by": "a", "time": 1}
    b15 = {"id": 9, "headline": "T", "by": "a", "ts": 1}
    r.append(("T15 same_type_rename", compare(a15, b15)[0], "SCHEMA_RENAME_CANDIDATE"))
    r.append(("T16 int_vs_bool_A", compare({"id": 1, "title": 1}, {"id": 1, "title": True})[0],
              "POLLUTION_CANDIDATE"))
    fails = 0
    for name, got, want in r:
        ok = got == want
        fails += 0 if ok else 1
        print(("PASS " if ok else "FAIL ") + name + " -> " + str(got) + " (want " + str(want) + ")")
    print("summary: " + str(len(r) - fails) + "/" + str(len(r)) + " passed")
    return fails


if __name__ == "__main__":
    run_tests()
