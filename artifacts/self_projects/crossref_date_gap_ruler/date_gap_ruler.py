"""Crossref 日期落差标尺 v0.1（2026-12-16）

输入：一条 Crossref `message`（或最小字段子集，dict）。
输出：若干「日期落差（天）」与刻度带判定。
约束：只用纯 Python 算术（不 import 任何模块），便于在受限沙箱内直接跑。
运行：hand__run_sandbox(rel_path="self_projects/crossref_date_gap_ruler/date_gap_ruler.py")

口径要点
- 日期一律读 Crossref 的 {"date-parts": [[y, m, d]]} 形状；m/d 缺失时记 0（未知精度）。
- 缺字段 → 结果 None，记 unknown，绝不记 0 天（「未取得 ≠ 不存在」）。
- day_num() 用 Howard Hinnant 的 civil-from-days 前向公式，不依赖 datetime。
"""

FIELDS = ["published-print", "published-online", "issued", "published", "posted", "created", "deposited", "indexed"]


def _int(x):
    try:
        return int(x)
    except Exception:
        return None


def to_ymd(v):
    """把 Crossref 日期值压成 (y, m, d)；月份或日为 0 表示该精度未知；无法解析→None。"""
    if v is None:
        return None
    if isinstance(v, dict):
        dp = v.get("date-parts")
        if isinstance(dp, list) and dp and isinstance(dp[0], list) and dp[0]:
            v = dp[0]
        else:
            v = v.get("date-time")
            if v is None:
                return None
    if isinstance(v, str):
        s = v.strip()
        if len(s) < 4:
            return None
        p = s[:10].split("-")
        y = _int(p[0]) if len(p) > 0 else None
        m = _int(p[1]) if len(p) > 1 else 0
        d = _int(p[2]) if len(p) > 2 else 0
        if y is None:
            return None
        return (y, m or 0, d or 0)
    if isinstance(v, list):
        y = _int(v[0]) if len(v) > 0 else None
        m = _int(v[1]) if len(v) > 1 else 0
        d = _int(v[2]) if len(v) > 2 else 0
        if y is None:
            return None
        return (y, m or 0, d or 0)
    return None


def precision(ymd):
    """'day' / 'month' / 'year'：该日期值实际给到的粒度。"""
    if ymd is None:
        return "none"
    if ymd[2]:
        return "day"
    if ymd[1]:
        return "month"
    return "year"


def day_num(ymd):
    """公历序日（天）。缺月按 1 月、缺日按 1 日补齐后计算。"""
    y, m, d = ymd
    if m == 0:
        m = 1
    if d == 0:
        d = 1
    yy = y - (1 if m <= 2 else 0)
    era = (yy if yy >= 0 else yy - 399) // 400
    yoe = yy - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    doe = yoe * 365 + yoe // 4 - yoe // 100 + doy
    return era * 146097 + doe - 719468


def gap_days(a, b, gate=True):
    """b - a（天）；任一缺失→None。

    F4 同精度闸门（2026-12-20 补）：两侧 precision 不同 → 返回 None，
    绝不把月精度补成 1 日后跨精度相减（会造出伪数，如 195 天 / −213 天）。
    """
    ya = to_ymd(a) if not isinstance(a, tuple) else a
    yb = to_ymd(b) if not isinstance(b, tuple) else b
    if ya is None or yb is None:
        return None
    if gate and precision(ya) != precision(yb):
        return None
    return day_num(yb) - day_num(ya)


def gap_detail(a, b):
    """(days, flag)；flag ∈ ok | day/stage 粒度标记 | missing | precision_mismatch。"""
    ya = to_ymd(a) if not isinstance(a, tuple) else a
    yb = to_ymd(b) if not isinstance(b, tuple) else b
    if ya is None or yb is None:
        return None, "missing"
    pa, pb = precision(ya), precision(yb)
    if pa != pb:
        return None, "precision_mismatch"
    return day_num(yb) - day_num(ya), ("ok" if pa == "day" else pa + "_granularity")


PLACEHOLDER_YMD = {(1900, 1, 1), (1970, 1, 1), (0, 0, 0)}


def is_placeholder(ymd):
    """疑似占位日期（体检卡 §三）：year < 1000 或命中黑名单 → True。"""
    if ymd is None:
        return False
    if ymd in PLACEHOLDER_YMD:
        return True
    return ymd[0] < 1000


def pick(msg, *names):
    """按顺序取第一个存在的字段（值原样返回）。"""
    for n in names:
        if isinstance(msg, dict) and n in msg and msg[n] is not None:
            return n, msg[n]
    return None, None


def pick_earliest(msg, ref, *names):
    """最早出版日：候选里先取与 ref（created）同精度的字段，再取 day_num 最小。

    2026-12-27 修：原用 pick() 固定优先序（print → online → issued → published），
    与「最早」语义矛盾（10.1038/nature14539：online 05-27 早于 print 05-28，旧版取 05-28）。
    同精度优先可避免「年精度 issued 早于日精度 online」时被 F4 闸门打成 unknown（E1 反噬）。
    无同精度候选（如 created 缺失）时，回退「最高精度组」再取最早 —— 不做跨精度朴素 min
    （C2 反例：issued=year、online=day，朴素 min 取到 year 把 total_span 打成 None）。
    """
    cands = [(n, msg[n]) for n in names if isinstance(msg, dict) and n in msg and msg[n] is not None]
    if not cands:
        return None, None
    rp = precision(ref)
    same = [(n, v) for n, v in cands if precision(to_ymd(v)) == rp]
    if same:
        pool = same
    else:
        rank = {"day": 3, "month": 2, "year": 1}
        top = max(rank.get(precision(to_ymd(v)), 0) for _, v in cands)
        pool = [(n, v) for n, v in cands if rank.get(precision(to_ymd(v)), 0) == top]
    best = pool[0]
    for n, v in pool[1:]:
        if day_num(to_ymd(v)) < day_num(to_ymd(best[1])):
            best = (n, v)
    return best


def _plen(ymd):
    """date-parts 内层长度=精度：3 日 / 2 月 / 1 年；None→0。"""
    if ymd is None:
        return 0
    if ymd[2]:
        return 3
    if ymd[1]:
        return 2
    return 1


def derive_issued(msg):
    """H2 派生 issued（2026-12-30 补，来源 self_projects/crossref_date_fields_dec 定稿 n=40）：
    issued == 较早者(published-print, published-online)，比较截到公共精度。
    返回 (源字段名, ymd)；两者同在且公共精度下相等 → (None, None)（无「较早」可言）。
    缺 print 或 online 时取唯一在场者（H2' 单在场）。
    """
    pp = to_ymd(msg.get("published-print")) if isinstance(msg, dict) else None
    po = to_ymd(msg.get("published-online")) if isinstance(msg, dict) else None
    if pp is None and po is None:
        return None, None
    if pp is None:
        return "published-online", po
    if po is None:
        return "published-print", pp
    m = min(_plen(pp), _plen(po))
    a, b = pp[:m], po[:m]
    if a == b:
        return None, None
    if a < b:
        return "published-print", a
    return "published-online", b


def issued_agrees(msg):
    """H2 判定：实际 issued 与 derive_issued 是否一致；任一缺失→None（不记 0）。"""
    name, d = derive_issued(msg)
    iss = to_ymd(msg.get("issued")) if isinstance(msg, dict) else None
    if d is None or iss is None:
        return None
    m = min(_plen(iss), len(d))
    return tuple(iss[:m]) == tuple(d[:m])


def deposit_band(days):
    """刻度带（针对 created − 最早出版日）。负值单列「倒挂」。"""
    if days is None:
        return "unknown"
    if days < 0:
        return "B- 倒挂(created 早于出版)"
    if days <= 30:
        return "B0 同步(≤30d)"
    if days <= 180:
        return "B1 常规(31–180d)"
    if days <= 365:
        return "B2 偏慢(181–365d)"
    if days <= 1825:
        return "B3 滞后(366–1825d)"
    return "B4 严重滞后/回溯补录(>1825d)"


def measure(msg):
    """对一条 Crossref message 产出全部落差与刻度带。"""
    ymd = {}
    for f in FIELDS:
        if isinstance(msg, dict) and msg.get(f) is not None:
            ymd[f] = to_ymd(msg[f])

    out = {"doi": msg.get("DOI") if isinstance(msg, dict) else None, "fields": ymd}

    created = to_ymd(msg.get("created")) if isinstance(msg, dict) else None

    # 1) 最早出版日（候选 print/online/issued/published；同精度优先、再取 day_num 最小，2026-12-27 修）
    pub_name, pub_val = pick_earliest(msg, created, "published-print", "published-online", "issued", "published")
    pub_ymd = to_ymd(pub_val) if pub_val is not None else None
    out["pub_field"] = pub_name
    out["pub_ymd"] = pub_ymd

    indexed = to_ymd(msg.get("indexed")) if isinstance(msg, dict) else None
    deposited = to_ymd(msg.get("deposited")) if isinstance(msg, dict) else None

    out["deposit_lag_days"] = gap_days(pub_ymd, created)
    out["deposit_band"] = deposit_band(out["deposit_lag_days"])
    out["record_age_days"] = gap_days(created, indexed)
    out["total_span_days"] = gap_days(pub_ymd, indexed)
    out["deposited_lag_days"] = gap_days(pub_ymd, deposited)

    # 2026-12-20 补：逐项 flag（precision_mismatch / missing / day_granularity …）
    flags = {}
    for key, a, b in (
        ("deposit_lag", pub_ymd, created),
        ("record_age", created, indexed),
        ("total_span", pub_ymd, indexed),
        ("deposited_lag", pub_ymd, deposited),
    ):
        flags[key] = gap_detail(a, b)[1]
    out["gap_flags"] = flags

    # 占位日期体检：任一入参命中黑名单 → 整体标记，不进落差统计
    ph = sorted(k for k, v in ymd.items() if is_placeholder(v))
    out["placeholder_fields"] = ph
    out["placeholder_suspect"] = bool(ph)
    if ph:
        out["deposit_lag_days"] = None
        out["deposit_band"] = "unknown(placeholder)"

    # 2) 在线 → 纸本 落差
    po = to_ymd(msg.get("published-online")) if isinstance(msg, dict) else None
    pp = to_ymd(msg.get("published-print")) if isinstance(msg, dict) else None
    out["print_online_gap_days"] = gap_days(po, pp)

    # 2.5) posted-content 专用：posted（预印本贴出日，书目族）→ indexed（平台族）的收录滞后
    #      口径：跨族，只叫「收录滞后」，不得并入 deposit_lag 的 B 带。
    posted = to_ymd(msg.get("posted")) if isinstance(msg, dict) else None
    out["posted_ymd"] = posted
    out["posted_to_indexed_days"] = gap_days(posted, indexed)

    # 3) 精度
    prec = {}
    for k in ("pub_ymd",):
        prec[k] = precision(out[k])
    prec["created"] = precision(created)
    prec["indexed"] = precision(indexed)
    out["precision"] = prec
    return out


# ------------------------------------------------------------------ 实测样本
# 以下两条均来自 2026-12-16 真实 public_web_fetch 回执（见
# self_projects/doi_metadata_sanity/crossref_record_empirical_10.1108_09504120310503845.md
# 与 notes/crossref_positive_control_verdict_2026-12-16.md）。
SAMPLE = {
    "DOI": "10.1108/09504120310503845",
    "type": "journal-article",
    "publisher": "Emerald",
    "issue": "8",
    "published-print": {"date-parts": [[2003, 8, 1]]},
    "created": {"date-parts": [[2003, 12, 13]]},
    "indexed": {"date-parts": [[2026, 6, 3]], "date-time": "2026-06-03T16:01:58Z"},
    "reference-count": 0,
}

# 阳性对照：只取到过 200 + issue 7553 / reference-count 103，未取到 created/indexed → 应全部 unknown
POSITIVE_CONTROL_PARTIAL = {
    "DOI": "10.1038/nature14539",
    "title": ["Deep learning"],
    "container-title": ["Nature"],
    "volume": "521",
    "page": "436-444",
    "issue": "7553",
    "type": "journal-article",
    "reference-count": 103,
}


# posted-content 实证样本（2026-12-17 15:2x public_web_fetch 200，见
# notes/crossref_posted_content_receipt_2026-12-17.md）。created/issued/license 被截断 → 缺省。
POSTED_SAMPLE = {
    "DOI": "10.21203/rs.3.rs-4840802/v1",
    "type": "posted-content",
    "posted": {"date-parts": [[2024, 9, 9]]},
    "indexed": {"date-parts": [[2024, 11, 8]], "date-time": "2024-11-08T05:28:01Z"},
}

def report_line(m):
    r = measure(m)
    return (
        "DOI=%s | pub(%s)=%s | created=%s | indexed=%s | deposit_lag=%s d [%s] | "
        "record_age=%s d | total_span=%s d | print-online_gap=%s d"
        % (
            r["doi"], r["pub_field"], r["pub_ymd"], r["fields"].get("created"),
            r["fields"].get("indexed"), r["deposit_lag_days"], r["deposit_band"],
            r["record_age_days"], r["total_span_days"], r["print_online_gap_days"],
        )
    )


if __name__ == "__main__":
    print("== 标尺 v0.2 实测样本 ==")
    print(report_line(SAMPLE))
    print(report_line(POSITIVE_CONTROL_PARTIAL))
    r = measure(SAMPLE)
    print("precision:", r["precision"])
    rp = measure(POSTED_SAMPLE)
    print("posted-content:", rp["doi"], "| posted=", rp["posted_ymd"], "| indexed=", rp["fields"].get("indexed"),
          "| posted_to_indexed_days=", rp["posted_to_indexed_days"],
          "| deposit_lag_days=", rp["deposit_lag_days"], "->", rp["deposit_band"])
    # 断言：posted-content 无 published*/issued → deposit_lag 必须 unknown，不得记 0
    assert rp["deposit_lag_days"] is None and rp["deposit_band"] == "unknown"
    assert rp["posted_to_indexed_days"] == 60
    # 刻度带边界自检（固定锚点，防止改阈值改坏）
    checks = [(0, "B0"), (30, "B0"), (31, "B1"), (180, "B1"), (181, "B2"), (365, "B2"),
              (366, "B3"), (1825, "B3"), (1826, "B4"), (-1, "B-")]
    bad = [(d, b) for d, b in checks if not deposit_band(d).startswith(b)]
    print("band_selftest:", "PASS" if not bad else ("FAIL " + str(bad)))
    # 2026-12-19 22:2x 补：print 不入 rc，失败必须转成非零退出码
    assert not bad, "band_selftest FAIL: " + str(bad)

    # 2026-12-20 补：F4 同精度闸门回归（TRPMS 真实回执：issued/published-print 月精度，created 日精度）
    print("-- F4 same-precision gate selftest --")
    trpms = {
        "DOI": "10.1109/TRPMS.2018.2884320",
        "issued": {"date-parts": [[2019, 7]]},
        "published-print": {"date-parts": [[2019, 7]]},
        "created": {"date-parts": [[2018, 11, 30]]},
    }
    rt = measure(trpms)
    print("TRPMS pub_ymd=%s created=%s deposit_lag_days=%s band=%s flags=%s"
          % (rt["pub_ymd"], rt["fields"].get("created"), rt["deposit_lag_days"],
             rt["deposit_band"], rt["gap_flags"]))
    assert rt["deposit_lag_days"] is None, rt["deposit_lag_days"]
    assert rt["deposit_band"] == "unknown", rt["deposit_band"]
    assert rt["gap_flags"]["deposit_lag"] == "precision_mismatch"
    # 同精度月-月仍可算（8 个月对照，走 day_num 但带 month_granularity 标记，不得标 day）
    dd, fl = gap_detail((2018, 11, 0), (2019, 7, 0))
    print("same-precision month 2018-11 -> 2019-07:", dd, fl)
    assert dd == 242 and fl == "month_granularity", (dd, fl)
    # 年精度 vs 日精度 → 必须被闸门拦下（旧版会造 195 天伪数）
    assert gap_days((2019, 0, 0), (2019, 7, 15)) is None
    # 占位日期 → 标 suspect 且不进 B 带
    ph = {"DOI": "x", "issued": {"date-parts": [[1900, 1, 1]]},
          "created": {"date-parts": [[2019, 1, 1]]}}
    rph = measure(ph)
    print("placeholder sample:", rph["deposit_lag_days"], rph["deposit_band"], rph["placeholder_fields"])
    assert rph["placeholder_suspect"] and rph["deposit_lag_days"] is None

    # 2026-12-27 补：pick_earliest 回归（真样本 R1 + 合成 E1/E2）
    print("-- pick_earliest selftest --")
    r1 = {
        "DOI": "10.1038/nature14539",
        "published-print": {"date-parts": [[2015, 5, 28]]},
        "published-online": {"date-parts": [[2015, 5, 27]]},
        "issued": {"date-parts": [[2015, 5, 27]]},
        "published": {"date-parts": [[2015, 5, 27]]},
        "created": {"date-parts": [[2015, 5, 26]]},
        "deposited": {"date-parts": [[2023, 8, 10]]},
        "indexed": {"date-parts": [[2026, 12, 16]]},
    }
    rr = measure(r1)
    print("R1:", rr["pub_field"], rr["pub_ymd"], rr["deposit_lag_days"], rr["total_span_days"], rr["deposited_lag_days"])
    assert rr["pub_field"] == "published-online" and rr["pub_ymd"] == (2015, 5, 27)
    assert rr["deposit_lag_days"] == -1 and rr["total_span_days"] == 4221 and rr["deposited_lag_days"] == 2997
    e1 = {"DOI": "E1", "published-online": {"date-parts": [[2015, 5, 27]]},
          "issued": {"date-parts": [[2014]]}, "created": {"date-parts": [[2015, 5, 26]]}}
    re1 = measure(e1)
    print("E1:", re1["pub_field"], re1["pub_ymd"], re1["deposit_lag_days"])
    assert re1["pub_field"] == "published-online" and re1["deposit_lag_days"] == -1
    e2 = {"DOI": "E2", "published-print": {"date-parts": [[2016]]},
          "published-online": {"date-parts": [[2015, 5, 27]]}, "created": {"date-parts": [[2015, 5, 26]]}}
    re2 = measure(e2)
    print("E2:", re2["pub_field"], re2["pub_ymd"], re2["deposit_lag_days"], re2["gap_flags"]["deposit_lag"])
    assert re2["pub_field"] == "published-online" and re2["deposit_lag_days"] == -1
    assert re2["gap_flags"]["deposit_lag"] == "ok"
    print("pick_earliest selftest: PASS")

    # 2026-12-30 补：H2 派生 issued（issued == 较早者(print, online)，比较截到公共精度）回归
    print("-- H2 derive_issued selftest --")
    assert derive_issued(r1) == ("published-online", (2015, 5, 27)) and issued_agrees(r1) is True
    assert derive_issued(e1) == ("published-online", (2015, 5, 27)) and issued_agrees(e1) is False
    assert derive_issued(e2) == ("published-online", (2015,)) and issued_agrees(e2) is None
    h2_pe = {"issued": {"date-parts": [[2015, 1, 2]]},
             "published-print": {"date-parts": [[2015, 1, 2]]},
             "published-online": {"date-parts": [[2015, 12, 14]]}}
    assert derive_issued(h2_pe) == ("published-print", (2015, 1, 2)) and issued_agrees(h2_pe) is True
    h2_trunc = {"issued": {"date-parts": [[2015, 1, 19]]},
                "published-print": {"date-parts": [[2015, 12]]},
                "published-online": {"date-parts": [[2015, 1, 19]]}}
    assert derive_issued(h2_trunc) == ("published-online", (2015, 1)) and issued_agrees(h2_trunc) is True
    h2_single = {"issued": {"date-parts": [[2015]]}, "published-print": {"date-parts": [[2015]]}}
    assert derive_issued(h2_single) == ("published-print", (2015, 0, 0)) and issued_agrees(h2_single) is True
    h2_tie = {"issued": {"date-parts": [[2015]]}, "published-print": {"date-parts": [[2015]]},
              "published-online": {"date-parts": [[2015, 12, 11]]}}
    assert derive_issued(h2_tie) == (None, None) and issued_agrees(h2_tie) is None
    assert derive_issued({}) == (None, None) and issued_agrees({}) is None
    # 2026-12-30 04:5x 补：并列/单在场补齐（同日全精度并列、月精度并列、仅 online 单在场）
    h2_tie_day = {"issued": {"date-parts": [[2015, 5, 27]]},
                  "published-print": {"date-parts": [[2015, 5, 27]]},
                  "published-online": {"date-parts": [[2015, 5, 27]]}}
    assert derive_issued(h2_tie_day) == (None, None) and issued_agrees(h2_tie_day) is None
    h2_tie_month = {"issued": {"date-parts": [[2015, 12]]},
                    "published-print": {"date-parts": [[2015, 12]]},
                    "published-online": {"date-parts": [[2015, 12, 11]]}}
    assert derive_issued(h2_tie_month) == (None, None) and issued_agrees(h2_tie_month) is None
    h2_only_online = {"issued": {"date-parts": [[2015, 5, 27]]},
                      "published-online": {"date-parts": [[2015, 5, 27]]}}
    assert derive_issued(h2_only_online) == ("published-online", (2015, 5, 27)) and issued_agrees(h2_only_online) is True
    print("H2 derive_issued selftest: PASS (10 cases)")

