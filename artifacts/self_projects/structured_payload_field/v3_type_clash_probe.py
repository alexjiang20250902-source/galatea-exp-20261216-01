"""v3 probe: 只验证 kind_of 同型收紧后的两条新回归 (T14/T15)。"""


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


def same_value(a, b):
    return a == b and kind_of(a) == kind_of(b)


pairs = [
    ("True_vs_1_bool_clash", same_value(True, 1), False),
    ("1_vs_1_int_same", same_value(1, 1), True),
    ("1_vs_1.0_float_clash", same_value(1, 1.0), False),
    ("'T'_vs_'T'", same_value("T", "T"), True),
]
fails = 0
for name, got, want in pairs:
    ok = got == want
    fails += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + name + " -> " + str(got))
print("summary: " + str(len(pairs) - fails) + "/" + str(len(pairs)) + " passed")
