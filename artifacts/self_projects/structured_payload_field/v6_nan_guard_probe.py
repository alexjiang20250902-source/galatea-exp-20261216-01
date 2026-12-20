"""v6_nan_guard_probe.py — 实测「v6 NaN 反射守卫」是否把 v5 的 4/6 修成 6/6+
宪法声明: same_value_deep 对「同为 float 且双方皆 NaN」返回 True（NaN==NaN 视为相同）。
且 compare() 单列 nan_count 供上层的 NAN_PRESENT 态读数；不改变 nan vs 数值 的判定。
"""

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


def sd6(a, b):
    if kd(a) != kd(b):
        return False
    if isinstance(a, float) and isinstance(b, float) and a != a and b != b:
        return True
    if isinstance(a, list):
        return len(a) == len(b) and all(sd6(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        if len(a) != len(b):
            return False
        if frozenset((kd(k), k) for k in a) != frozenset((kd(k), k) for k in b):
            return False
        return all(sd6(a[k], b[k]) for k in a)
    return a == b


def count_nan(v):
    if isinstance(v, float) and v != v:
        return 1
    if isinstance(v, list):
        return sum(count_nan(x) for x in v)
    if isinstance(v, dict):
        return sum(count_nan(x) for x in v.values())
    return 0


def nan_in(rec):
    tot = 0
    for k in rec:
        tot += count_nan(rec[k])
    return tot


def verdict6(rec1, rec2):
    """简化判决：仅 B 桶两字段 + version(M)；与 v5_nan_deep_probe 同形以便对照。"""
    b_diff = []
    for k in ("description", "abstract"):
        if (k in rec1) and (k in rec2):
            if not sd6(rec1[k], rec2[k]):
                b_diff.append(k)
    m_diff = ("version" in rec1 and "version" in rec2
              and not sd6(rec1["version"], rec2["version"]))
    nan_total = nan_in(rec1) + nan_in(rec2)
    if m_diff and b_diff:
        return "VERSION_CONTENT_COCHANGE", b_diff, nan_total
    if m_diff:
        return "VERSION_ONLY_DIFF", b_diff, nan_total
    if b_diff:
        return "LIVE_DATA_DRIFT", b_diff, nan_total
    if nan_total:
        return "IDENTICAL", b_diff, nan_total
    return "IDENTICAL", b_diff, nan_total


def rec(desc, abst, ver="v1"):
    return {"description": desc, "abstract": abst, "version": ver}


NAN = float("nan")
cases = []
cases.append(("N1 sd(nan,nan)", sd6(NAN, NAN), True))
cases.append(("N2 sd([nan],[nan])", sd6([NAN], [NAN]), True))
cases.append(("N3 sd({'a':nan},{'a':nan})", sd6({"a": NAN}, {"a": NAN}), True))
v, bd, _ = verdict6(rec(NAN, "x"), rec(NAN, "x"))
cases.append(("N4 self-load NaN description", (v, bd), ("IDENTICAL", [])))
v, bd, _ = verdict6(rec("d", [NAN, 1]), rec("d", [NAN, 1]))
cases.append(("N5 self-load NaN in abstract list", (v, bd), ("IDENTICAL", [])))
v, bd, _ = verdict6(rec(NAN, "x"), rec("y", "x"))
cases.append(("N6 nan vs str -> drift", (v, bd), ("LIVE_DATA_DRIFT", ["description"])))
v, bd, _ = verdict6(rec(NAN, "x"), rec(1.0, "x"))
cases.append(("N7 nan vs 1.0 -> drift", (v, bd), ("LIVE_DATA_DRIFT", ["description"])))
cases.append(("N8 count_nan([nan,1,nan])", count_nan([NAN, 1, NAN]), 2))
# 回归：v5 原 12 题的 4 条关键位（与 NaN 无关）必须不动
cases.append(("R1 version_only", verdict6(rec("a", "b", "v1"), rec("a", "b", "v2"))[0], "VERSION_ONLY_DIFF"))
cases.append(("R2 cochange", verdict6(rec("a", "b", "v1"), rec("a2", "b", "v2"))[0], "VERSION_CONTENT_COCHANGE"))
cases.append(("R3 plain drift", verdict6(rec("a", "b"), rec("a2", "b"))[0], "LIVE_DATA_DRIFT"))
cases.append(("R4 identical", verdict6(rec("a", "b"), rec("a", "b"))[0], "IDENTICAL"))

fails = 0
for name, got, want in cases:
    ok = got == want
    fails += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + name + " -> " + str(got) + " | want " + str(want))
print("summary: " + str(len(cases) - fails) + "/" + str(len(cases)) + " passed")
print("raw sd6(nan,nan) =", sd6(NAN, NAN), "| raw nan == nan =", NAN == NAN)
