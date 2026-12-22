# e2e_check_v20.py — 端到端自检（无 import，AST 沙箱可直接跑）
# v20：修掉 v19 管道断点 —— to_resolver_input 不再丢弃 parsed['names']；evaluate 的已知叶 = leaves ∪ names。
# 合成样例（非真实观测），只验「管道通、不编数」。


def _parse_leaf_line(line):
    s = line.strip()
    if not s.endswith("%") or len(s) < 6:
        return None
    body = s[:-1].strip()
    j = len(body)
    while j > 0 and (body[j - 1].isdigit() or body[j - 1] == "."):
        j -= 1
    num, name = body[j:].strip(), body[:j].strip()
    if not num or not name or ("." in num and num.count(".") > 1):
        return None
    if not name[0].isalpha():
        return None
    for ch in name:
        if not (ch.isalpha() or ch.isdigit() or ch in " /&-._"):
            return None
    try:
        v = float(num)
    except ValueError:
        return None
    if not (0.0 < v <= 100.0):
        return None
    return name, v


def _json_names(text):
    out = []
    key = '"name"'
    i = 0
    while True:
        k = text.find(key, i)
        if k < 0:
            break
        j = text.find(":", k + len(key))
        if j < 0:
            break
        q = text.find('"', j + 1)
        if q < 0:
            break
        e = text.find('"', q + 1)
        if e < 0:
            break
        nm = text[q + 1:e].strip()
        if nm and nm not in out:
            out.append(nm)
        i = e + 1
    return out


def parse_paste(text):
    if not isinstance(text, str) or not text:
        return {"leaves": {}, "names": [], "lines_seen": 0, "leaks": []}
    leaves = {}
    for ln in text.splitlines():
        r = _parse_leaf_line(ln)
        if r:
            leaves.setdefault(r[0], r[1])
    return {"leaves": leaves, "names": _json_names(text),
            "lines_seen": len(text.splitlines()), "leaks": []}


def to_resolver_input(parsed, affected=None, t18_min=None, head=99.92, W=90, t20_min=162.55):
    return {"leaves": dict(parsed.get("leaves") or {}),
            "names": list(parsed.get("names") or []),
            "affected": list(affected) if affected else [],
            "t18_min": t18_min, "t20_min": t20_min, "W": W, "head": head}


def evaluate(inp):
    out = {}
    leaves = inp.get("leaves") or {}
    names = inp.get("names") or []
    aff = inp.get("affected") or []
    if not leaves and not names:
        out["status"] = "WAITING_INPUTS"
        return out
    if leaves:
        out["n_leaves"] = len(leaves)
    if len(leaves) == 14:
        s = sum(leaves.values()); m = s / 14
        out["sum"] = round(s, 4); out["mean"] = round(m, 5)
        out["check2_simple_mean_rounds_to_head"] = (round(m, 2) == round(inp["head"], 2))
        out["check2_gap_pp"] = round(m - inp["head"], 4)
        out["deficit_total_pp"] = round(1400 - s, 4)
    if aff:
        known = {k.lower() for k in leaves} | {n.lower() for n in names}
        bad = sorted({a for a in aff if a.lower() not in known})
        out["check1_subset"] = (len(bad) == 0)
        out["check1_not_a_leaf"] = bad
        out["check1_name_source"] = ("leaves+names" if (leaves and names) else
                                     ("leaves" if leaves else "names"))
    out["status"] = "JUDGED" if ("check1_subset" in out and "check2_gap_pp" in out) else "PARTIAL"
    return out


TEXT = """Chat Completions 99.995%
Responses 99.99%
Agents 99.97%
Decisions 100%
Fine-tuning 100%
Embeddings 99.99%
Images 100%
Batch 100%
Audio 100%
New Leaf A 99.784%
New Leaf B 99.784%
New Leaf C 99.784%
New Leaf D 99.784%
New Leaf E 99.784%
"""

parsed = parse_paste(TEXT)
inp = to_resolver_input(parsed, affected=["New Leaf A", "New Leaf B"], t18_min=49.738)
out = evaluate(inp)
print("A_n_leaves", out.get("n_leaves"))
print("A_check2", out.get("check2_simple_mean_rounds_to_head"), out.get("check2_gap_pp"))
print("A_check1", out.get("check1_subset"), "status", out.get("status"))

# B：names-only 回贴（components.json 形态）必须出 PARTIAL 而不是 WAITING_INPUTS
JSONJ = ('{"components":[{"id":"01J","name":"Chat Completions"},'
         '{"id":"02J","name":"Responses"},{"id":"03J","name":"Agents"}]}')
pb = parse_paste(JSONJ); ib = to_resolver_input(pb, affected=["Responses"])
ob = evaluate(ib)
print("B_check1", ob.get("check1_subset"), "src", ob.get("check1_name_source"), "status", ob.get("status"))

# C：负例 —— affected 含非叶名 → check1 False
ic = to_resolver_input(pb, affected=["Responses", "Compliance API"])
oc = evaluate(ic)
print("C_check1", oc.get("check1_subset"), oc.get("check1_not_a_leaf"))

# D：空回贴 → WAITING_INPUTS
od = evaluate(to_resolver_input(parse_paste("")))
print("D_status", od.get("status"))

assert out["status"] == "JUDGED" and out["check1_subset"] is True
assert out["check2_simple_mean_rounds_to_head"] is True
assert ob["status"] == "PARTIAL" and ob["check1_subset"] is True and ob["check1_name_source"] == "names"
assert oc["check1_subset"] is False and oc["check1_not_a_leaf"] == ["Compliance API"]
assert od["status"] == "WAITING_INPUTS"
print("E2E PASS")
