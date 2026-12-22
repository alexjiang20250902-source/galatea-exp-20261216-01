# resolve_when_inputs_arrive.py — 「伙伴回贴即判」判定器（[project-id]）
# 用法：把伙伴贴回的 14 叶 uptime / 事故 affected 组件名 / Dec18 时长填进 INPUT，再跑本脚本。
# 未填即返回 {status: WAITING_INPUTS}（不编造数据）。

INPUT = {
    "leaves": {},        # {"Chat Completions": 99.86, ...} 共 14 条 name->uptime（页头百分比原文）
    "names": [],         # 仅 name 无 uptime 时（components.json 回贴）放这里；有它也能判 check1
    "affected": [],      # incidents.json components[] 的组件 name 列表（两起事故合并去重）
    "t18_min": None,     # Dec 18 事故时长（分钟）= resolved_at - created_at
    "t20_min": 162.55,   # 已实测（Dec 20，2026-12-20T01:03:17Z→03:45:50Z）
    "W": 90,             # uptime 窗口天数（90=Sep 21→Dec 20 口径，仅参考）
    "head": 99.92,       # 页头总 uptime 原文
}
N = 14


def evaluate(inp):
    out = {}
    leaves = inp.get("leaves") or {}
    names = inp.get("names") or []
    aff = inp.get("affected") or []
    if not leaves and not names:
        out["status"] = "WAITING_INPUTS"; return out
    if leaves:
        out["n_leaves"] = len(leaves)
    if len(leaves) == N:
        s = sum(leaves.values()); m = s / N
        out["sum"] = round(s, 4); out["mean"] = round(m, 5)
        out["check2_simple_mean_rounds_to_head"] = (round(m, 2) == round(inp["head"], 2))
        out["check2_gap_pp"] = round(m - inp["head"], 4)
        out["deficit_total_pp"] = round(100 * N - s, 4)
        out["per_leaf_per_162min_W%d" % inp["W"]] = round(inp["t20_min"] * 100 / (inp["W"] * 1440), 4)
    if aff:
        # check1 的「叶清单」= leaves 的 name ∪ names（回贴 components.json 时只有 name）
        known = {k.lower() for k in leaves} | {n.lower() for n in names}
        bad = sorted({a for a in aff if a.lower() not in known})
        out["check1_subset"] = (len(bad) == 0)
        out["check1_not_a_leaf"] = bad
        out["check1_name_source"] = ("leaves+names" if (leaves and names) else
                                     ("leaves" if leaves else "names"))
    if inp.get("t18_min") is not None:
        out["t18_min"] = inp["t18_min"]
        out["t18_pp_W%d_if_5_hit" % inp["W"]] = round(5 * inp["t18_min"] * 100 / (inp["W"] * 1440), 4)
    out["status"] = "JUDGED" if ("check1_subset" in out and "check2_gap_pp" in out) else "PARTIAL"
    return out


# —— 自检（合成数据，非真实观测）——
def _selftest():
    fake = {"A": 99.784}  # 占位
    leaves = {"Chat Completions": 99.9, "Responses": 99.9, "Agents": 99.97, "Decisions": 100.0,
              "Fine-tuning": 100.0, "Embeddings": 99.99, "Images": 100.0, "Batch": 100.0,
              "Audio": 100.0, "U1": 99.784, "U2": 99.784, "U3": 99.784, "U4": 99.784, "U5": 99.784}
    r = evaluate({"leaves": leaves, "affected": ["U1", "U2"], "t18_min": 30, "t20_min": 162.55, "W": 90, "head": 99.92})
    assert r["status"] == "JUDGED", r
    assert r["check1_subset"] is True
    r2 = evaluate({"leaves": leaves, "affected": ["U1", "Compliance API"], "t18_min": 30, "t20_min": 162.55, "W": 90, "head": 99.92})
    assert r2["check1_subset"] is False and r2["check1_not_a_leaf"] == ["Compliance API"]
    # 新增：只有 14 条 name（components.json 回贴，无 uptime）也必须能判 check1
    names14 = ["Chat Completions", "Responses", "Agents", "Decisions", "Fine-tuning",
               "Embeddings", "Images", "Batch", "Audio", "U1", "U2", "U3", "U4", "U5"]
    r3 = evaluate({"leaves": {}, "names": names14, "affected": ["U1", "U2"],
                   "t18_min": None, "t20_min": 162.55, "W": 90, "head": 99.92})
    assert r3["check1_subset"] is True and r3["status"] == "PARTIAL", r3
    assert r3.get("check1_name_source") == "names"
    r4 = evaluate({"leaves": {}, "names": names14, "affected": ["U1", "Compliance API"]})
    assert r4["check1_subset"] is False and r4["check1_not_a_leaf"] == ["Compliance API"]
    # 空输入仍须 WAITING_INPUTS（不编造）
    assert evaluate(INPUT)["status"] == "WAITING_INPUTS"
    assert evaluate({"leaves": {}, "names": [], "affected": ["x"]})["status"] == "WAITING_INPUTS"
    return "SELFTEST PASS", r


print(evaluate(INPUT))
print(_selftest()[0])
