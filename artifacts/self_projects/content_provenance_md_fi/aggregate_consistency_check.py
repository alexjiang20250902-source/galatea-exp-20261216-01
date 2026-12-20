"""aggregate_consistency_check.py — 汇总率自洽检验器（2026-12-20 22:0x，纯算术，不读盘不联网）。

目的：核对《拉 .md 版看溯源字段能落到哪一层》报告里被反复引用的
「汇总率」数字彼此是否自洽：
  A. v3 汇总（n=11）：layer_dist 之和 == n，且与 per-sample 逐条吻合
  B. v4 汇总（n=12）：layer_dist 之和 == n，且与 per-sample 逐条吻合
  C. fm 比例分子（4/11、4/12）== 样本表中 fm 非空条数
  D. 交付记录(SHIP 卡)里抄录的「报告字节/sha」vs 当前磁盘现值 —— 一致性不成立即 stale
数据均抄自 2026-12-20 22:0x 的 hand.read_file 回执原文，非推测。
"""

# ---- 观测到的汇总数字（抄自 report §八 / §十 与两次 run_sandbox stdout）----
V3_N = 11
V3_DIST = {"L0": 7, "L1": 2, "L2": 1, "L3": 1}
V3_PER = ["L2", "L1", "L1", "L3", "L0", "L0", "L0", "L0", "L0", "L0", "L0"]
V3_FM_NUM = 4

V4_N = 12
V4_DIST = {"L0": 8, "L1": 2, "L2": 1, "L3": 1}
V4_PER = ["L2", "L1", "L1", "L3", "L0", "L0", "L0", "L0", "L0", "L0", "L0", "L0"]
V4_FM_NUM = 4

# ---- 观测到的交付记录 vs 现值（来自 hand.read_file / hand.list_files 回执）----
SHIP_REC = {"report_bytes": 14463, "report_sha12": "687a13c516a0", "n": 11}
CUR = {"report_bytes": 19123, "report_sha12": "302ac330eba0", "n": 12}


def check(tag, n, dist, per, fm_num):
    ok = True
    s = sum(dist.values())
    if s != n:
        ok = False
        print("[FAIL]", tag, "dist sum", s, "!= n", n)
    cnt = {}
    for ly in per:
        cnt[ly] = cnt.get(ly, 0) + 1
    if cnt != dist:
        ok = False
        print("[FAIL]", tag, "per-sample tally", cnt, "!= dist", dist)
    if len(per) != n:
        ok = False
        print("[FAIL]", tag, "per len", len(per), "!= n", n)
    if not (0 < fm_num <= n):
        ok = False
        print("[FAIL]", tag, "fm numerator", fm_num, "out of range")
    print("[%s] %s n=%d dist=%s | per==dist:%s | fm=%d/%d (=%.1f%%)"
          % ("PASS" if ok else "FAIL", tag, n, dist, cnt == dist, fm_num, n, 100.0 * fm_num / n))
    return ok


def main():
    a = check("v3", V3_N, V3_DIST, V3_PER, V3_FM_NUM)
    b = check("v4", V4_N, V4_DIST, V4_PER, V4_FM_NUM)

    # 跨轮差分：v3 -> v4 只应新增 1 条 L0（S12）
    d_ok = (V4_N - V3_N == 1) and (V4_DIST["L0"] - V3_DIST["L0"] == 1) and all(
        V4_DIST.get(k, 0) == V3_DIST.get(k, 0) for k in ("L1", "L2", "L3"))
    print("[%s] delta v3->v4: n +1, L0 +1, L1/L2/L3 unchanged" % ("PASS" if d_ok else "FAIL"))

    # 与 v4_check.py 独立复算的 stdout 对账：v4_check 给 {"L2":1,"L1":2,"L3":1,"L0":8}
    v4check = {"L2": 1, "L1": 2, "L3": 1, "L0": 8}
    x_ok = v4check == V4_DIST
    print("[%s] v4_check stdout dist == v4 dist" % ("PASS" if x_ok else "FAIL"))

    stale = SHIP_REC["report_bytes"] != CUR["report_bytes"] or \
            SHIP_REC["report_sha12"] != CUR["report_sha12"] or SHIP_REC["n"] != CUR["n"]
    print("[%s] SHIP卡记录(report %dB sha %s n=%d) vs 现值(%dB sha %s n=%d) -> stale=%s"
          % ("STALE" if stale else "CLEAN", SHIP_REC["report_bytes"], SHIP_REC["report_sha12"],
             SHIP_REC["n"], CUR["report_bytes"], CUR["report_sha12"], CUR["n"], stale))
    print("summary: arithmetic_self_consistent=%s | ship_record_stale=%s" % (a and b and d_ok, stale))


main()
