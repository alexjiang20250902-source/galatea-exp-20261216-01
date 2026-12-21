# 事故史窗口与组件叶清单核对器（contract-driven, 纯标准库, 无网络）
# 数据契约（Statuspage v2 形状）：
#   components.json: {"components":[{"id","name","position","group","group_id","status"}]}
#   incidents.json : {"incidents":[{"id","name","created_at","started_at","resolved_at",
#                                   "components":[{"id","name","status"}],
#                                   "incident_updates":[{"created_at","status","body"}]}]}
# 说明：本文件只做「契约 + 算术」，不含任何采集；输入由调用方喂入已验真的 JSON。
# 已验真字段名以 status.openai.com 摘要页原文为锚：窗口标签 `Sep 2026 - Dec 2026`、
# 汇总 `APIs 14 components 99.92 % uptime`、叶值 `Chat Completions 99.995%` 等 8 条。


def leaf_components(components):
    """剔除 group 行（Statuspage 里 group=true 是容器，不是叶），返回叶清单。"""
    out = []
    for c in components:
        if c.get("group") is True:
            continue
        out.append(c)
    return out


def check_incident_leaf_coverage(incidents, components):
    """核对一：事故受影响组件 ⊆ 组件叶清单。"""
    leaf = leaf_components(components)
    leaf_ids = set(c.get("id") for c in leaf)
    leaf_names = set(c.get("name") for c in leaf)
    unknown = []
    referenced = set()
    per_incident = []
    for inc in incidents:
        hits = []
        for ref in (inc.get("components") or []):
            rid = ref.get("id")
            rname = ref.get("name")
            referenced.add(rid if rid else rname)
            if rid in leaf_ids or (rname and rname in leaf_names):
                hits.append(rname or rid)
            else:
                unknown.append({"incident": inc.get("name"), "ref": rid,
                                "ref_name": rname})
        per_incident.append({"incident": inc.get("name"),
                             "n_components": len(inc.get("components") or []),
                             "leaf_hits": hits})
    return {"n_incidents": len(incidents), "n_leaf_components": len(leaf),
            "n_referenced": len(referenced), "unknown_refs": unknown,
            "coverage_ok": len(unknown) == 0, "per_incident": per_incident}


def days_from_civil(y, m, d):
    """Hinnant 算法：公历 (y,m,d) → 距 1970-01-01 的天数（无第三方库）。"""
    y -= 1 if m <= 2 else 0
    era = (y if y >= 0 else y - 399) // 400
    yoe = y - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    doe = yoe * 365 + yoe // 4 - yoe // 100 + doy
    return era * 146097 + doe - 719468


def _to_min(ts):
    """'YYYY-MM-DDTHH:MM[:SS]' (UTC) → 绝对分钟数（秒级时间戳按小数分钟保留）。"""
    y = int(ts[0:4]); mo = int(ts[5:7]); d = int(ts[8:10])
    h = int(ts[11:13]); mi = int(ts[14:16])
    sec = 0
    if len(ts) >= 19 and ts[17:19].isdigit():
        sec = int(ts[17:19])
    return days_from_civil(y, mo, d) * 1440 + h * 60 + mi + sec / 60.0


def _onset(inc):
    """事故起点：2026-12-21 实测 incidents.json 只有 created_at，无 started_at 键。
    取 started_at 优先、created_at 回退；两者皆无则抛错（不静默当 0）。"""
    ts = inc.get("started_at") or inc.get("created_at")
    if not ts:
        raise KeyError("incident missing started_at/created_at: %r" % inc.get("id"))
    return ts


def downtime_minutes(incidents, component_id, window_start_min, window_end_min):
    """单组件在窗口内的停摆分钟数（事故起止与窗口求交集）。"""
    total = 0
    for inc in incidents:
        ids = set()
        for ref in (inc.get("components") or []):
            if ref.get("id") == component_id:
                ids.add(ref.get("id"))
                break
        if not ids:
            continue
        s = _to_min(_onset(inc)) - window_start_min
        e = (_to_min(inc["resolved_at"]) if inc.get("resolved_at") else window_end_min) - window_start_min
        lo = max(0, s); hi = min(window_end_min - window_start_min, e)
        if hi > lo:
            total += hi - lo
    return total


def recompute_uptime(incidents, components, win_start, win_end):
    """核对二：由事故明细重算各组件 uptime%，与页面叶值比对。"""
    span = win_end - win_start
    rows = []
    for c in leaf_components(components):
        d = downtime_minutes(incidents, c.get("id"), win_start, win_end)
        up = 100.0 * (1.0 - d / span) if span > 0 else 100.0
        rows.append({"id": c.get("id"), "name": c.get("name"),
                     "downtime_min": d, "recomputed_uptime": round(up, 5),
                     "page_uptime": c.get("page_uptime")})
    return rows


def round_band(value, decimals):
    """页面值按 decimals 位四舍五入后，真值所在区间（必要条件，非充分）。"""
    half = 0.5 * 10 ** (-decimals)
    return (value - half, value + half)


# ============================ 自检（无网络） ============================
def _selftest():
    comps = [
        {"id": "g1", "name": "APIs", "group": True},
        {"id": "c1", "name": "Chat Completions", "group": False, "page_uptime": 99.995},
        {"id": "c2", "name": "Agents", "group": False, "page_uptime": 99.97},
        {"id": "c3", "name": "Decisions", "group": False, "page_uptime": 100.0},
    ]
    # 90 天窗口 = 129600 分钟（绝对分钟轴：2026-09-23 00:00 → 2026-12-22 00:00）
    win = 90 * 24 * 60
    W0 = _to_min("2026-09-23T00:00")
    W1 = W0 + win
    incs = [
        {"name": "A", "started_at": "2026-10-01T00:00", "resolved_at": "2026-10-01T00:40",
         "components": [{"id": "c2", "name": "Agents"}]},
        {"name": "B", "started_at": "2026-11-02T10:00", "resolved_at": "2026-11-02T10:06",
         "components": [{"id": "c1", "name": "Chat Completions"}]},
        {"name": "C", "started_at": "2026-11-30T23:30", "resolved_at": "2026-12-01T00:10",
         "components": [{"id": "c2", "name": "Agents"}, {"id": "c9", "name": "GhosT"}]},
    ]
    cov = check_incident_leaf_coverage(incs, comps)
    assert cov["n_leaf_components"] == 3, cov
    assert cov["coverage_ok"] is False, cov          # c9 不在叶清单 → 必须报出来
    assert len(cov["unknown_refs"]) == 1
    rows = recompute_uptime(incs, comps, W0, W1)
    byid = dict((r["id"], r) for r in rows)
    # c1: 6 分钟 → 100*(1-6/129600)=99.99537
    assert byid["c1"]["downtime_min"] == 6, byid["c1"]
    assert abs(byid["c1"]["recomputed_uptime"] - 99.99537) < 1e-4, byid["c1"]
    # c2: 40 + 40（跨日事故在窗口内全计入）= 80 分钟 → 99.93827
    assert byid["c2"]["downtime_min"] == 80, byid["c2"]
    assert abs(byid["c2"]["recomputed_uptime"] - 99.93827) < 1e-4, byid["c2"]
    # c3 无事故 → 100
    assert byid["c3"]["recomputed_uptime"] == 100.0
    # 窗口裁剪：窗口只取后半段时，落在窗口外的事故不计
    rows2 = recompute_uptime(incs, comps, W0 + 60 * 1440, W1)
    b2 = dict((r["id"], r) for r in rows2)
    assert b2["c2"]["downtime_min"] == 40, b2["c2"]   # 仅 11-30 那起 40 分钟在窗口内
    lo, hi = round_band(99.995, 3)
    assert abs(lo - 99.9945) < 1e-9 and abs(hi - 99.9955) < 1e-9
    # 闭环反推：给定叶值 → 隐含停摆分钟
    imp = 0.005 / 100.0 * win
    assert abs(imp - 6.48) < 1e-6, imp
    # 2026-12-21 实测形状：只有 created_at、无 started_at、时间戳带秒（后缀 Z）
    real = [{"id": "01MA8FJ", "name": "Elevated errors and latency across several APIs",
             "status": "resolved", "created_at": "2026-12-20T01:03:17Z",
             "updated_at": "2026-12-20T03:45:50Z", "resolved_at": "2026-12-20T03:45:50Z",
             "impact": "major", "components": [{"id": "c1", "name": "Chat Completions"}]}]
    rd = downtime_minutes(real, "c1", W0, W1)
    assert abs(rd - 162.55) < 0.01, rd
    assert round(100.0 * (1.0 - rd / win), 5) == 99.87458
    try:
        _onset({"id": "no_ts"})
        raise AssertionError("missing timestamp must raise")
    except KeyError:
        pass
    return {"selftest": "PASS", "cases": 13}


# ============================ 已验真叶值的算术核对 ============================
def observed_arithmetic():
    """只用摘要页原文已验真的数字（9 条叶值 + 汇总 99.92 / 14 components）。
    第 9 条由 2026-12-21 09:0x 首页直取原文读到：尾部 "Batch 100 % uptime Batch Audio 10…"，
    值以 "10" 起头且 uptime≤100 ⇒ 只能为 100%。""" + chr(10) + "    known = {
        \"Chat Completions\": 99.995, \"Responses\": 99.995, \"Agents\": 99.97,
        \"Decisions\": 100.0, \"Fine-tuning\": 100.0, \"Embeddings\": 100.0,
        \"Images\": 100.0, \"Batch\": 100.0, \"Audio\": 100.0,
    }
    total_components = 14
    summary = 99.92
    s_known = sum(known.values())
    n_unknown = total_components - len(known)
    # 假设汇总=14 条叶值的简单算术平均
    need_sum_unknown = total_components * summary - s_known
    mean_unknown = need_sum_unknown / n_unknown
    deficit_unknown = 100.0 * n_unknown - need_sum_unknown   # 未知 6 条合计缺口(百分点)
    worst_upper = mean_unknown                                # 最差一条不可能高于均值
    worst_lower = 100.0 - deficit_unknown                     # 其余全 100 时的最差下界
    out = {
        "n_known": len(known), "n_unknown": n_unknown,
        "sum_known": round(s_known, 5),
        "implied_sum_unknown": round(need_sum_unknown, 5),
        "implied_mean_unknown": round(mean_unknown, 4),
        "unknown_total_deficit_pct_points": round(deficit_unknown, 4),
        "worst_unknown_uptime_band": (round(worst_lower, 4), round(worst_upper, 4)),
        "summary_rounding_band_sum": (round(14 * (summary - 0.005), 4),
                                       round(14 * (summary + 0.005), 4)),
    }
    # 把缺口换成「停摆分钟」：窗口长度未知（Sep 2026-Dec 2026 未给起止日）
    for days in (90, 92, 112):
        span = days * 24 * 60
        out["unknown_deficit_min_%dd" % days] = round(deficit_unknown / 100.0 * span, 1)
        out["known_deficit_min_%dd" % days] = round((100.0 * len(known) - s_known) / 100.0 * span, 1)
    # 另一检验：若 6 条未知叶值全为 100%，简单平均最高能到多少
    out["mean_if_unknown_all_100"] = round((s_known + 100.0 * n_unknown) / total_components, 4)
    out["verdict"] = ("一致（必要条件下可行）" if worst_upper <= 100.0 and worst_lower <= 100.0
                      else "矛盾")
    return out


if __name__ == "__main__":
    st = _selftest()
    print("SELFTEST:", st)
    obs = observed_arithmetic()
    for k in sorted(obs.keys()):
        print("OBS %-32s %s" % (k, obs[k]))
