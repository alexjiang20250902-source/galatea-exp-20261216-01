"""v4 深递归同型探针（内联短版，<6KB 沙箱可跑） 2026-12-20 14:1x
与 v4_deep_kind_probe.py (7681B, 超沙箱 6000B 限跑不动) 逐条同义：
P1–P12 覆盖 bool/int、int/float、嵌套容器、dict 键型、哨兵字面、真重命名、D4 等。
"""
def kd(v):
    if isinstance(v, bool): return "bool"
    if isinstance(v, int): return "int"
    if isinstance(v, float): return "float"
    if isinstance(v, str): return "str"
    if isinstance(v, list): return "list"
    if isinstance(v, dict): return "dict"
    return "null" if v is None else "other"

def deep(a, b):
    if kd(a) != kd(b): return False
    if isinstance(a, list):
        return len(a) == len(b) and all(deep(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        if len(a) != len(b): return False
        if frozenset((kd(k), k) for k in a) != frozenset((kd(k), k) for k in b): return False
        return all(deep(a[k], b[k]) for k in a)
    return a == b

def ps(r, k):
    if k not in r: return "D1"
    v = r[k]
    if v is None: return "D2"
    if isinstance(v, list) and not v: return "D3"
    if isinstance(v, str) and v == "": return "D4"
    if isinstance(v, dict) and not v: return "D5"
    return "V"

B = {"A": ["id", "by", "time", "url", "title", "type"],
     "B": ["score", "descendants", "kids"], "C": ["topic"]}

def bo(k):
    for n, ks in B.items():
        if k in ks: return n
    return "U"

SS = ["A_diff", "B_diff", "C_phantom", "unclassified", "U_diff",
      "rename_candidates", "rename_type_clash", "states"]

def cmp(r1, r2):
    ks = sorted(set(r1) | set(r2))
    o = {k: [] for k in SS}
    for k in ks:
        b = bo(k)
        if b == "C":
            o["C_phantom"].append(k); continue
        if b == "U":
            o["unclassified"].append(k)
            i1, i2 = k in r1, k in r2
            if i1 and i2:
                if not deep(r1[k], r2[k]): o["U_diff"].append((k, r1[k], r2[k]))
            elif i1 != i2:
                o["U_diff"].append((k, r1.get(k, "<D1>"), r2.get(k, "<D1>")))
            continue
        s1, s2 = ps(r1, k), ps(r2, k)
        if s1 == "D1" or s2 == "D1":
            miss = have = None
            if s1 == "D1" and s2 == "V": miss, have = r1, r2
            elif s2 == "D1" and s1 == "V": miss, have = r2, r1
            if miss is not None and have.get(k) is not None:
                for uk in miss:
                    if bo(uk) == "U" and uk not in have:
                        if deep(miss[uk], have[k]):
                            o["rename_candidates"].append((k, uk))
                        elif miss[uk] == have[k]:
                            o["rename_type_clash"].append((k, uk, kd(have[k])))
        if s1 != "V" or s2 != "V":
            o["states"].append((k, s1, s2)); continue
        if not deep(r1[k], r2[k]): o[b + "_diff"].append((k, r1[k], r2[k]))
    v = ("POLLUTION_CANDIDATE" if o["A_diff"] else
         "LIVE_DATA_DRIFT" if o["B_diff"] else
         "SCHEMA_RENAME_CANDIDATE" if o["rename_candidates"] else
         "UNDECIDED_PRESENCE_DIFF" if o["states"] else
         "UNDECIDED_UNCLASSIFIED_DIFF" if o["U_diff"] else
         "PHANTOM_FIELD_ONLY" if o["C_phantom"] else "IDENTICAL")
    return v, o

# 语义前提（v3 漏洞的根）：Python == 认 1==True、1==1.0
assert ([1] == [True]) is True and ({"a": 1} == {"a": True}) is True
assert ({1: "x"} == {True: "x"}) is True

C = [
 ("P1 B桶 kids [1] vs [True]", {"id":1,"kids":[1]}, {"id":1,"kids":[True]}, "LIVE_DATA_DRIFT"),
 ("P2 rename deep clash", {"id":1,"title":[1],"by":"a","time":1}, {"id":1,"headline":[True],"by":"a","time":1}, "UNDECIDED_PRESENCE_DIFF"),
 ("P3 U桶 o.a 1 vs True", {"id":1,"o":{"a":1}}, {"id":1,"o":{"a":True}}, "UNDECIDED_UNCLASSIFIED_DIFF"),
 ("P4 score 1 vs 1.0", {"id":1,"score":1}, {"id":1,"score":1.0}, "LIVE_DATA_DRIFT"),
 ("P5 kids 深 [1,[2]]", {"id":1,"kids":[1,[2]]}, {"id":1,"kids":[True,[2]]}, "LIVE_DATA_DRIFT"),
 ("P6 嵌套 dict 键", {"id":1,"o":{1:"x"}}, {"id":1,"o":{True:"x"}}, "UNDECIDED_UNCLASSIFIED_DIFF"),
 ("P7 o {} vs []", {"id":1,"o":{}}, {"id":1,"o":[]}, "UNDECIDED_UNCLASSIFIED_DIFF"),
 ("P8 kids [0] vs [False]", {"id":1,"kids":[0]}, {"id":1,"kids":[False]}, "LIVE_DATA_DRIFT"),
 ("P9 哨兵字面 <D1>", {"id":1,"x":"<D1>"}, {"id":1}, "UNDECIDED_UNCLASSIFIED_DIFF"),
 ("P10 对照组 clean", {"id":1,"kids":[1,2]}, {"id":1,"kids":[1,2]}, "IDENTICAL"),
 ("P11 真重命名", {"id":1,"title":"T","by":"a","time":1}, {"id":1,"headline":"T","by":"a","time":1}, "SCHEMA_RENAME_CANDIDATE"),
 ("P12 D4 vs V", {"id":1,"title":"T"}, {"id":1,"title":""}, "UNDECIDED_PRESENCE_DIFF"),
]

f = 0
for n, a, b, w in C:
    g = cmp(a, b)[0]
    ok = (g == w)
    f += (0 if ok else 1)
    print(("PASS " if ok else "FAIL ") + n + " -> " + str(g) + " (want " + w + ")")
print("v4_deep_kind_probe_short: %d/%d passed, fails=%d" % (len(C) - f, len(C), f))
