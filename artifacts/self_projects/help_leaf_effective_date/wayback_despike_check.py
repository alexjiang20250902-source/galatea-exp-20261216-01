"""
wayback_length_anchor 的「尖峰回弹」校验（v0.1，零网络纯计算）
===============================================================
动机：phase_3 的 48 格阈值网格把 ① 20261007->20261008 (+5.0%) 判成 48/48 稳健。
但看原始 28 条序列，20261007 的 204941 是一个孤立点：
  前 216460 → 后 215192，前后都在 ±1.5% 带内，只有它掉到带外 5.8%。
按「孤立尖峰（despike）先剔除、再做台阶检测」重跑，① 是否还在？

规则（写死，可复跑）：
  1) despike: 若 rows[i] 同时偏离 rows[i-1] 与 rows[i+1] 超过 band，
     且 rows[i-1] 与 rows[i+1] 互相在 band 内 → 判为孤立尖峰，剔除。
  2) 在清洗后的序列上重跑原 detect(rows, band, tol)，做 6x8=48 格网格统计。

运行：hand.run_sandbox(rel_path=..., stateful=False) 纯计算，无网络。
"""

ROWS = [
    ("20261001121201", 217284), ("20261002104801", 217630), ("20261003092401", 218486),
    ("20261003151701", 217802), ("20261005122726", 215682), ("20261005131110", 216460),
    ("20261007121700", 204941), ("20261008124237", 215192), ("20261010034343", 214731),
    ("20261012181423", 215307), ("20261013092544", 216157), ("20261013170824", 216650),
    ("20261016052635", 197845), ("20261018161440", 198224), ("20261018222521", 197281),
    ("20261021185813", 197507), ("20261021210457", 198903), ("20261028110945", 199099),
    ("20261102050113", 189871), ("20261104104954", 201414), ("20261114191210", 196359),
    ("20261115081039", 196256), ("20261116100119", 197234), ("20261204040637", 200364),
    ("20261204051525", 200049), ("20261208131924", 200332), ("20261209005648", 202315),
    ("20261218031021", 207339),
]
BAND = 0.015
BANDS = (0.005, 0.01, 0.015, 0.02, 0.03, 0.05)
TOLS = (0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05)


def despike(rows, band=BAND):
    """剔除「孤立尖峰」：前后都回到带内、只有自己跳出带外的单点。"""
    out, spikes = [], []
    i = 0
    while i < len(rows):
        if 0 < i < len(rows) - 1:
            a, b = rows[i - 1][1], rows[i + 1][1]
            v = rows[i][1]
            if (abs(v - a) / a > band and abs(v - b) / b > band
                    and abs(a - b) / a <= band):
                spikes.append(rows[i])
                i += 1
                continue
        out.append(rows[i])
        i += 1
    return out, spikes


def detect(rows, band, tol):
    n = len(rows)
    hits = []
    i = 1
    while i < n:
        prev, cur = rows[i - 1][1], rows[i][1]
        pct = (cur - prev) / prev
        if abs(pct) >= tol:
            j, stable = i + 1, 1
            while j < n and abs(rows[j][1] - rows[j - 1][1]) / rows[j - 1][1] <= band \
                    and abs(rows[j][1] - cur) / cur <= band:
                stable += 1
                j += 1
            if stable >= 2:
                hits.append((rows[i - 1][0][:8], rows[i][0][:8], round(pct * 100, 1), stable))
                i = j
                continue
        i += 1
    return hits


if __name__ == "__main__":
    clean, spikes = despike(ROWS, BAND)
    print("原始 %d 条 → 清洗后 %d 条；剔除孤立尖峰: %s"
          % (len(ROWS), len(clean), [(t[:8], v) for t, v in spikes]))
    from collections import Counter
    c_raw, c_clean = Counter(), Counter()
    for b in BANDS:
        for t in TOLS:
            for h in detect(ROWS, b, t):
                c_raw[h[:2]] += 1
            for h in detect(clean, b, t):
                c_clean[h[:2]] += 1
    print("网格 48 格 · 未清洗:", dict(c_raw.most_common()))
    print("网格 48 格 · 清洗后:", dict(c_clean.most_common()))
    print("→ ① 20261007->20261008 在清洗后是否仍出现:",
          ("20261007", "20261008") in c_clean)
