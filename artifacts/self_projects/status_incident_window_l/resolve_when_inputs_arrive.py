# resolve_when_inputs_arrive.py — 「伙伴回贴即判」判定器（[project-id]）
# 用法：把伙伴贴回的 14 叶 uptime / 事故 affected 组件名 / Dec18 时长填进 INPUT，再跑本脚本。
# 未填即返回 {status: WAITING_INPUTS}（不编造数据）。

INPUT = {
    "leaves": {},        # {"Chat Completions": 99.86, ...} 共 14 条 name->uptime（页头百分比原文）
    "affected": [],      # incidents.json components[] 的组件 name 列表（两起事故合并去重）
    "t18_min": None,     # Dec 18 事故时长（分钟）= resolved_at - created_at
    "t20_min": 162.55,   # 已实测（Dec 20，2026-12-20T01:03:17Z→03:45:50Z）
    "W": 90,             # uptime 窗口天数（90=Sep 21→Dec 20 口径，仅参考）
    "head": 99.92,       # 页头总 uptime 原文
}
N = 14


def evaluate(inp):
    out = {}
    leaves, aff = inp["leaves"], inp["affected"]
    if not leaves:
        out["status"] = "WAITING_INPUTS"; return out
    out["n_leaves"] = len(leaves)
    if len(leaves) == N:
        s = sum(leaves.values()); m = s / N
        out["sum"] = round(s, 4); out["mean"] = round(m, 5)
        out["check2_simple_mean_rounds_to_head"] = (round(m, 2) == round(inp["head"], 2))
        out["check2_gap_pp"] = round(m - inp["head"], 4)
        out["deficit_total_pp"] = round(100 * N - s, 4)
        out["per_leaf_per_162min_W%d" % inp["W"]] = round(inp["t20_min"] * 100 / (inp["W"] * 1440), 4)
    if aff:
        low = {k.lower() for k in leaves}
        bad = sorted({a for a in aff if a.lower() not in low})
        out["check1_subset"] = (len(bad) == 0)
        out["check1_not_a_leaf"] = bad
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
    assert evaluate(INPUT)["status"] == "WAITING_INPUTS"
    return "SELFTEST PASS", r


print(evaluate(INPUT))
print(_selftest()[0])
