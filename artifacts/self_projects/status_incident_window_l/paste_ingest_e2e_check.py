# paste_ingest_e2e_check.py — 端到端自检（无 import，AST 沙箱可直接跑）：
# 回贴文本 -> parse_paste（同 paste_ingest.py 逐字副本）-> to_resolver_input -> evaluate（同 resolve_when_inputs_arrive.py 逐字副本）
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
    lines = text.splitlines()
    for ln in lines:
        r = _parse_leaf_line(ln)
        if r:
            leaves.setdefault(r[0], r[1])
    return {"leaves": leaves, "names": _json_names(text),
            "lines_seen": len(lines), "leaks": []}


def to_resolver_input(parsed, affected=None, t18_min=None, head=99.92, W=90, t20_min=162.55):
    return {"leaves": dict(parsed.get("leaves") or {}),
            "affected": list(affected) if affected else [],
            "t18_min": t18_min, "t20_min": t20_min, "W": W, "head": head}


def evaluate(inp):
    out = {}
    leaves, aff = inp["leaves"], inp["affected"]
    if not leaves:
        out["status"] = "WAITING_INPUTS"
        return out
    out["n_leaves"] = len(leaves)
    if len(leaves) == 14:
        s = sum(leaves.values()); m = s / 14
        out["sum"] = round(s, 4); out["mean"] = round(m, 5)
        out["check2_simple_mean_rounds_to_head"] = (round(m, 2) == round(inp["head"], 2))
        out["check2_gap_pp"] = round(m - inp["head"], 4)
        out["deficit_total_pp"] = round(1400 - s, 4)
    if aff:
        low = {k.lower() for k in leaves}
        bad = sorted({a for a in aff if a.lower() not in low})
        out["check1_subset"] = (len(bad) == 0)
        out["check1_not_a_leaf"] = bad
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
print("n_leaves", out.get("n_leaves"))
print("check2_simple_mean_rounds_to_head", out.get("check2_simple_mean_rounds_to_head"))
print("check2_gap_pp", out.get("check2_gap_pp"))
print("check1_subset", out.get("check1_subset"))
print("status", out.get("status"))

inp2 = to_resolver_input(parsed, affected=["New Leaf A", "Compliance API"], t18_min=49.738)
out2 = evaluate(inp2)
print("neg_check1", out2.get("check1_subset"), out2.get("check1_not_a_leaf"))

# JSON 片段（只有 name）也必须能读
pj = parse_paste('{"components":[{"id":"01J","name":"Chat Completions"},{"id":"02J","name":"Responses"}]}')
print("json_names", pj["names"])
print("json_leaves_empty", pj["leaves"] == {})

assert out["status"] == "JUDGED"
assert out2["check1_subset"] is False
assert pj["names"][:2] == ["Chat Completions", "Responses"]
print("E2E PASS")
