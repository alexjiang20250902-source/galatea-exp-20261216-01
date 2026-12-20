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


def kind_of(v):
    """JSON 值类型名（纯 isinstance 写法，避免 type() 触发 AST 禁用）。
    bool 必须先于 int 判：True == 1 但类型不同，不得当同型。"""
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
    """五态: D1=键缺省, D2=显式 null/None, D3=空数组, D4=空字符串, D5=空对象{}, V=非空值
    五态互不替代：D3≠D4≠D5（"声明集合为空" / "声明文本为空" / "声明结构为空" 不是一回事）"""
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
            # U 桶不作判据，但两者值不同时也不得静默当 IDENTICAL → 单列
            if rec1.get(k, "<D1>") != rec2.get(k, "<D1>"):
                out["U_diff"].append((k, rec1.get(k, "<D1>"), rec2.get(k, "<D1>")))
            continue
        s1, s2 = presence_state(rec1, k), presence_state(rec2, k)
        # 2026-12-20 12:5x 补: 字段重命名候选 —— 该桶键在一边缺省(D1) 且另一边末分类键与之同值
        # 这是"字段版本漂移"的最典型形态 (title -> headline), 不得被 states 吞掉
        if s1 == "D1" or s2 == "D1":
            # "缺键的一侧是否长出了一个带同值的新字段(且另一侧没有它)" → 字段重命名候选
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
        if rec1[k] != rec2[k]:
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

    results = []
    results.append(("T1 live_data", compare(t1, t2)[0], "LIVE_DATA_DRIFT"))
    results.append(("T2 url_changed", compare(t1, t3)[0], "POLLUTION_CANDIDATE"))
    results.append(("T3 kids_null(D2)", presence_state(t4, "kids"), "D2"))
    results.append(("T4 kids_missing(D1)", presence_state(t3, "kids"), "D1"))
    results.append(("T5 kids_empty(D3)", presence_state({"kids": []}, "kids"), "D3"))
    results.append(("T6 self_compare", compare(t1, dict(t1))[0], "IDENTICAL"))
    results.append(("T7 phantom_only", compare(t1, dict(t1, topic="x"))[0], "PHANTOM_FIELD_ONLY"))
    # --- 2026-12-20 12:4x 补丁回归: D4 空串 / D5 空对象 / U 桶差异不得静默 IDENTICAL ---
    results.append(("T8 str_empty(D4)", presence_state({"title": ""}, "title"), "D4"))
    results.append(("T9 dict_empty(D5)", presence_state({"sections": {}}, "sections"), "D5"))
    results.append(("T10 D4_vs_D1_undecided",
                    compare({"title": "T"}, {"title": ""})[0], "UNDECIDED_PRESENCE_DIFF"))
    results.append(("T11 U_diff_undecided",
                    compare({"id": 1, "sections": [1]}, {"id": 1, "sections": [1, 2]})[0],
                    "UNDECIDED_UNCLASSIFIED_DIFF"))
    results.append(("T12 U_same_but_identity_differs",
                    compare({"id": 1, "sections": [1]}, {"id": 2, "sections": [1]})[0],
                    "POLLUTION_CANDIDATE"))
    # T13 跨版本锚定: 同 id, 字段集 8→9 键但差的是 title->headline (与 kids 无关) → 应为 A 桶变化
    v8 = {"id": 9, "title": "T", "by": "a", "time": 1}
    v9 = {"id": 9, "headline": "T", "by": "a", "time": 1}
    results.append(("T13 cross_version_rename", compare(v8, v9)[0], "SCHEMA_RENAME_CANDIDATE"))
    # T14 2026-12-20 13:2x: 同值异型 —— True == 1 若只比 == 会误判重命名, 现须同型才收候选
    t14a = {"id": 9, "title": "T", "by": "a", "time": 1}
    t14b = {"id": 9, "headline": 1, "by": "a", "time": 1}
    results.append(("T14 rename_type_clash", compare(t14a, t14b)[0], "UNDECIDED_PRESENCE_DIFF"))
    # T15 同值同型 int (time 1 -> 未分类 ts 1) → 才允许 SCHEMA_RENAME_CANDIDATE
    t15a = {"id": 9, "title": "T", "by": "a", "time": 1}
    t15b = {"id": 9, "headline": "T", "by": "a", "ts": 1}
    results.append(("T15 rename_same_type", compare(t15a, t15b)[0], "SCHEMA_RENAME_CANDIDATE"))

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
