# 四快照时间线拟合：头条 uptime（2 位小数）→ 未知 5 叶缺口带 → 可见性上限 → 可行情景
# 数据全部来自 2026-12-21 实测的 Wayback id_ 快照原文（见 notes/status_timeline_four_snapshots_2026-12-21.md）
# 纯标准库、无网络；可用 hand.run_sandbox(rel_path=...) 直接复跑。
#
# 假设 H：「头条 = 14 条叶 uptime 的简单均值，窗口 W 天」。
# 已知 9 叶（顺序：Chat Completions, Responses, Agents, Decisions, Fine-tuning,
#            Embeddings, Images, Batch, Audio）；Audio 在所有快照里均被 1800 窗截断，
#            但在 12-09/12-18/12-19/12-21 的 9 叶和里都按 100 计（11-01 快照原文读出 Audio 100）。

SNAPSHOTS = [
    # name, utc, headline, known9
    ("Nov01", "2026-11-01T00:00Z", 99.97, [100, 100, 100, 100, 100, 100, 99.990, 100, 100]),
    ("Dec09", "2026-12-09T19:01Z", 99.94, [99.995, 99.995, 99.96, 100, 100, 100, 99.990, 100, 100]),
    ("Dec18", "2026-12-18T14:15Z", 99.95, [99.995, 99.995, 99.97, 100, 100, 100, 100, 100, 100]),
    ("Dec19", "2026-12-19T22:02Z", 99.95, [99.995, 99.995, 99.97, 100, 100, 100, 100, 100, 100]),
    ("Dec21", "2026-12-21T02:10Z", 99.92, [99.995, 99.995, 99.97, 100, 100, 100, 100, 100, 100]),
]

N_LEAVES = 14
DEC20_MIN = 162.55   # Dec 20 事故 11:45 -> 14:27 (14:47 窗口?) 采用 v5 已验真值 162.55 分钟


def headline_band(h, n=N_LEAVES):
    """2 位小数四舍五入 -> 真值所在区间的 14 叶和版本。"""
    return n * (h - 0.005), n * (h + 0.005)


def unknown5_band(h, known9):
    lo, hi = headline_band(h)
    ks = sum(known9)
    return lo - ks, hi - ks


def deficit_band(h, known9):
    lo, hi = unknown5_band(h, known9)
    return 500.0 - hi, 500.0 - lo


def invisible_cap_leafmin(W):
    """头条保持同一 2 位小数值时，14 叶和最多可掉的量（叶·分钟）。"""
    return 0.01 * N_LEAVES * W * 1440 / 100.0


def feasible_k_for_dec20(W, gap_lo, gap_hi, t_min=DEC20_MIN):
    per_leaf = t_min * 100.0 / (W * 1440.0)
    return [(k, round(k * per_leaf, 4)) for k in range(1, 6)
            if gap_lo <= k * per_leaf <= gap_hi]


def main():
    print("%-6s %-16s %-6s %-9s %-20s %s" % ("snap", "utc", "head", "known9", "unk5 band", "deficit (pp)"))
    for name, utc, h, k9 in SNAPSHOTS:
        lo, hi = unknown5_band(h, k9)
        dlo, dhi = deficit_band(h, k9)
        print("%-6s %-16s %-6.2f %-9.3f [%7.2f,%7.2f]  (%.2f, %.2f]"
              % (name, utc, h, sum(k9), lo, hi, dlo, dhi))

    a = SNAPSHOTS[2]; b = SNAPSHOTS[4]   # Dec18 (pre-incident) -> Dec21 (post Dec20)
    a_lo, a_hi = unknown5_band(a[2], a[3])
    b_lo, b_hi = unknown5_band(b[2], b[3])
    gap_lo, gap_hi = a_lo - b_hi, a_hi - b_lo
    print("\nDec18 -> Dec21 : 未知 5 叶缺口升幅带 = [%.3f, %.3f] pp" % (gap_lo, gap_hi))

    for W in (90, 111):
        print("\nW=%d 天：Dec20 %.2f 分钟、每命中 1 叶 = %.4f pp ；可行 k20 = %s"
              % (W, DEC20_MIN, DEC20_MIN * 100.0 / (W * 1440.0),
                 feasible_k_for_dec20(W, gap_lo, gap_hi)))
        cap = invisible_cap_leafmin(W)
        print("  不可见上限 %.0f 叶·分钟 -> Dec18 若命中 k18 叶，T18 必须 < %s 分钟"
              % (cap, {k: round(cap / k, 1) for k in (1, 2, 3, 4, 5)}))

    print("\n可证伪预言（W=90，简单均值）：")
    print("  T18 < 36.3 分钟 且命中 5 叶  -> 简单均值自洽")
    print("  T18 >= 37 分钟  -> 12-19 22:02 头条应已掉到 99.94（实测仍 99.95）=> 简单均值被排除")


if __name__ == "__main__":
    main()
