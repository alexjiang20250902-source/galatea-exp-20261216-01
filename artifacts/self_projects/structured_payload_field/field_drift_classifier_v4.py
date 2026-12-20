"""field_drift_classifier_v4.py — 字段版本漂移对照判据内核 (v4, 2026-12-20 13:4x)

v4 变更（相对 v3 = field_drift_classifier.py, 6263B, sha ce69161f）:
  (1) kind 收紧改为「递归同型」: same_value_deep(a, b) 取代
      「顶层 kind_of 相等 + Python == 递归」——修 v3 的漏网
      ([1]==[True], {"a":1}=={"a":True}, {1:"x"}=={True:"x"} 均为 True)。
  (2) U 桶判定去掉 "<D1>" 哨兵字符串: 改为先判 k in rec 再取值，
      修 "值恰好等于哨兵字符串" 的碰撞(P9)。
  (3) 重命名候选: 先用 same_value_deep 判「同值且同型」；
      仅原始 == 成立但 deep 不成立 → rename_type_clash（含嵌套容器异型）。

v3 原文承诺保留:
  A 桶 不可变(身份骨架) -> 任一差异 = POLLUTION_CANDIDATE
  B 桶 活数据(单调累积) -> 只有 B 差异 = LIVE_DATA_DRIFT
  C 桶 幻影(样本里不存在的字段) -> 排除
  D 键存在性五态 D1 缺省 / D2 null / D3 空数组 / D4 空串 / D5 空对象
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


def same_value_deep(a, b):
    """递归同值且同型。bool 与 int/float 互不相等；容器逐位/逐键递归。"""
    if kind_of(a) != kind_of(b):
        return False
    if isinstance(a, list):
        if len(a) != len(b):
            return False
        for x, y in zip(a, b):
            if not same_value_deep(x, y):
                return False
        return True
    if isinstance(a, dict):
        if len(a) != len(b):
            return False
        ka = frozenset((kind_of(k), k) for k in a)
        kb = frozenset((kind_of(k), k) for k in b)
        if ka != kb:
            return False
        for k in a:
            if not same_value_deep(a[k], b[k]):
                return False
        return True
    return a == b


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
            in1, in2 = k in rec1, k in rec2
            if in1 and in2:
                if not same_value_deep(rec1[k], rec2[k]):
                    out["U_diff"].append((k, rec1[k], rec2[k]))
            elif in1 != in2:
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
                    if bucket_of(uk) == "U" and uk not in have and same_value_deep(miss[uk], have[k]):
                        out["rename_candidates"].append((k, uk))
                    elif bucket_of(uk) == "U" and uk not in have and miss[uk] == have[k]:
                        out["rename_type_clash"].append((k, uk, kind_of(have[k])))
        if s1 != "V" or s2 != "V":
            out["states"].append((k, s1, s2))
            continue
        if not same_value_deep(rec1[k], rec2[k]):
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
    b15 = {"id": 9, "headline": "T", "by": "a", "time": 1, "ts": 1}
    r.append(("T15 same_type_rename", compare(a15, b15)[0], "SCHEMA_RENAME_CANDIDATE"))
    r.append(("T16 int_vs_bool_A", compare({"id": 1, "title": 1}, {"id": 1, "title": True})[0],
              "POLLUTION_CANDIDATE"))
    # v4 新增回归
    r.append(("T17 kids_deep_int_bool", compare({"id": 1, "kids": [1]}, {"id": 1, "kids": [True]})[0],
              "LIVE_DATA_DRIFT"))
    r.append(("T18 deep_rename_clash",
              compare({"id": 1, "title": [1], "by": "a", "time": 1},
                      {"id": 1, "headline": [True], "by": "a", "time": 1})[0],
              "UNDECIDED_PRESENCE_DIFF"))
    r.append(("T19 U_nested_dict_int_bool",
              compare({"id": 1, "o": {"a": 1}}, {"id": 1, "o": {"a": True}})[0],
              "UNDECIDED_UNCLASSIFIED_DIFF"))
    r.append(("T20 U_nested_list_deep",
              compare({"id": 1, "kids": [1, [2]]}, {"id": 1, "kids": [True, [2]]})[0],
              "LIVE_DATA_DRIFT"))
    r.append(("T21 deep_equal_clean",
              compare({"id": 1, "kids": [1, 2]}, {"id": 1, "kids": [1, 2]})[0], "IDENTICAL"))
    r.append(("T22 sentinel_literal",
              compare({"id": 1, "x": "<D1>"}, {"id": 1})[0], "UNDECIDED_UNCLASSIFIED_DIFF"))
    r.append(("T23 dict_key_int_bool",
              compare({"id": 1, "o": {1: "x"}}, {"id": 1, "o": {True: "x"}})[0],
              "UNDECIDED_UNCLASSIFIED_DIFF"))
    fails = 0
    for name, got, want in r:
        ok = got == want
        fails += 0 if ok else 1
        print(("PASS " if ok else "FAIL ") + name + " -> " + str(got) + " (want " + str(want) + ")")
    print("summary: " + str(len(r) - fails) + "/" + str(len(r)) + " passed")
    return fails


if __name__ == "__main__":
    run_tests()
