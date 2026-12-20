"""field_drift_classifier.py — 结构化载荷字段版本漂移对照: 最小可复算判据内核

依据 notes/identity_drift_criterion_2026-12-16.md 的三桶判据改写为可执行版：
  A 桶 不可变(身份骨架)  -> 任一差异 = 立案(POLLUTION_CANDIDATE)
  B 桶 活数据(单调累积)  -> 只有 B 差异 = 活数据漂移(LIVE_DATA_DRIFT)
  C 桶 幻影(样本里不存在的字段) -> 排除，不参与漂移
  D 键存在性三态: 缺省(D1) / 显式 null(D2) / 空数组(D3) 不得互替

运行: hand.run_sandbox(rel_path="self_projects/structured_payload_field/field_drift_classifier.py")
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
    return "U"  # 未分类: 不拿它当判据


def presence_state(rec, key):
    """三态: D1=键缺省, D2=显式 null/None, D3=空数组, V=非空值"""
    if key not in rec:
        return "D1"
    v = rec[key]
    if v is None:
        return "D2"
    if isinstance(v, list) and len(v) == 0:
        return "D3"
    return "V"


def compare(rec1, rec2):
    keys = []
    for k in list(rec1.keys()) + list(rec2.keys()):
        if k not in keys:
            keys.append(k)
    keys.sort()
    out = {"A_diff": [], "B_diff": [], "C_phantom": [], "unclassified": [], "states": []}
    for k in keys:
        b = bucket_of(k)
        if b == "C":
            out["C_phantom"].append(k)
            continue
        if b == "U":
            out["unclassified"].append(k)
            continue
        s1, s2 = presence_state(rec1, k), presence_state(rec2, k)
        if s1 != "V" or s2 != "V":
            out["states"].append((k, s1, s2))
            continue
        if rec1[k] != rec2[k]:
            out[b + "_diff"].append((k, rec1[k], rec2[k]))
    if out["A_diff"]:
        verdict = "POLLUTION_CANDIDATE"
    elif out["B_diff"]:
        verdict = "LIVE_DATA_DRIFT"
    elif out["states"]:
        verdict = "UNDECIDED_PRESENCE_DIFF"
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

    results = []
    results.append(("T1 live_data", compare(t1, t2)[0], "LIVE_DATA_DRIFT"))
    results.append(("T2 url_changed", compare(t1, t3)[0], "POLLUTION_CANDIDATE"))
    results.append(("T3 kids_null(D2)", presence_state(t4, "kids"), "D2"))
    results.append(("T4 kids_missing(D1)", presence_state(t3, "kids"), "D1"))
    results.append(("T5 kids_empty(D3)", presence_state({"kids": []}, "kids"), "D3"))
    results.append(("T6 self_compare", compare(t1, dict(t1))[0], "IDENTICAL"))
    results.append(("T7 phantom_only", compare(t1, dict(t1, topic="x"))[0], "PHANTOM_FIELD_ONLY"))

    fails = 0
    for name, got, want in results:
        ok = got == want
        if not ok:
            fails += 1
        print(("PASS " if ok else "FAIL ") + name + " -> " + str(got) + " (want " + str(want) + ")")
    v, detail = compare(t1, t3)
    print("detail_T2:", str(detail))
    print("summary: " + str(len(results) - fails) + "/" + str(len(results)) + " passed")
    return fails


if __name__ == "__main__":
    run_tests()
