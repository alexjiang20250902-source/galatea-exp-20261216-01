"""v5_nan_deep_probe.py — 「细粒度复盘」实测：v5 same_value_deep 对 NaN 的判决

问题（来自 notes/v4_deep_kind_fix_landed_2026-12-20.md §四.3）：
  float('nan') != float('nan') → same_value_deep 判 False。
  v5（WM 语义桶）里这会不会把「同一份含 NaN 的载荷自比」误判为 LIVE_DATA_DRIFT？

本探针逐字复刻 v5 的 kind_of / same_value_deep / presence_state，并只对 B 桶两字段
(description, abstract) 做判决，检验 4 个输入（非 import：沙箱禁跨文件 import）。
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


def verdict(rec1, rec2):
    """简化判定：只看 B 桶两字段（description/abstract）与 version(M)。"""
    b_diff = []
    for k in ("description", "abstract"):
        if (k in rec1) and (k in rec2):
            if not sd(rec1[k], rec2[k]):
                b_diff.append(k)
    m_diff = ("version" in rec1 and "version" in rec2
              and not sd(rec1["version"], rec2["version"]))
    if m_diff and b_diff:
        return "VERSION_CONTENT_COCHANGE", b_diff
    if m_diff:
        return "VERSION_ONLY_DIFF", b_diff
    if b_diff:
        return "LIVE_DATA_DRIFT", b_diff
    return "IDENTICAL", b_diff


def rec(desc, abst, ver="v1"):
    return {"description": desc, "abstract": abst, "version": ver}


NAN = float("nan")
cases = []
cases.append(("N1 scalar nan vs nan", sd(NAN, NAN), False))
cases.append(("N2 list [nan] vs [nan]", sd([NAN], [NAN]), False))
cases.append(("N3 dict {'a':nan} vs same", sd({"a": NAN}, {"a": NAN}), False))
v3, bd3 = verdict(rec(NAN, "x"), rec(NAN, "x"))
cases.append(("N4 self-load with NaN description", (v3, bd3), ("IDENTICAL", [])))
v4, bd4 = verdict(rec("d", [NAN, 1]), rec("d", [NAN, 1]))
cases.append(("N5 self-load with NaN inside abstract list", (v4, bd4), ("IDENTICAL", [])))
# 反事实：nan vs 普通值 应判差（不误报「全同」）
v5, bd5 = verdict(rec(NAN, "x"), rec("y", "x"))
cases.append(("N6 nan vs str -> diff", (v5, bd5), ("LIVE_DATA_DRIFT", ["description"])))

fails = 0
for name, got, want in cases:
    ok = (got == want) or (isinstance(got, tuple) and got == want)
    fails += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + name + " -> got " + str(got) + " | want " + str(want))
print("summary: " + str(len(cases) - fails) + "/" + str(len(cases)) + " passed")

# 直接打印 sd(NAN,NAN) 的原始真值供复核
print("raw sd(nan,nan) =", sd(NAN, NAN))
print("raw nan == nan  =", NAN == NAN)
print("raw kind_of(nan)=", kd(NAN))
