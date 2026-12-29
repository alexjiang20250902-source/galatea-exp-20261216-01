"""
wayback_length_anchor v0.2 —— CDX 原生值修正版（零网络纯计算）
============================================================
修正来源：2026-12-29 CDX JSON API 实测
  fl=timestamp,length,from=20261006,to=20261009 →
    [["timestamp","length"],["20261007121700","284941"],["20261008124237","215192"]]

▶ 关键修正：20261007121700 的真值是 **284941**，不是 OCR 转写的 204941
  （OCR 把 8 误读成 0；且 204941 < 相邻 216460，看上去像「掉下去」，
   实际是「涨上去」的孤立尖峰）。
  其余 13 条已用 CDX 复核（10-01..10-13 前 6 条 + 10-12..10-16 4 条 + 10-16 1 条 + ...）
  10/10 一致 → 原「视觉转写对数字可靠性留边界」的保留，至少这些条目已解除。

本脚本做 3 件事：
  1) 用修正值重跑 despike + 48 格 BAND×TOL 网格（对照：修正前/后）
  2) 在修正序列上重跑 detect(ROWS) 的候选窗
  3) 打印每个相邻变化的百分比，看 284941 这个值造成的形态
"""

ROWS_OCR = [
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

# 仅把 20261007121700 改成 CDX 实测值 284941，其余不动
ROWS_CDX = [(t, 284941 if t == "20261007121700" else v) for t, v in ROWS_OCR]

BAND = 0.015
BANDS = (0.005, 0.01, 0.015, 0.02, 0.03, 0.05)
TOLS = (0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05)


def despike(rows, band=BAND):
    out, spikes = [], []
    i = 0
    while i < len(rows):
        if 0 < i < len(rows) - 1:
            a, b, v = rows[i - 1][1], rows[i + 1][1], rows[i][1]
            if (abs(v - a) / a > band and abs(v - b) / b > band
                    and abs(a - b) / a <= band):
                spikes.append(rows[i]); i += 1; continue
        out.append(rows[i]); i += 1
    return out, spikes


def detect(rows, band, tol):
    n, hits = len(rows), []
    i = 1
    while i < n:
        prev, cur = rows[i - 1][1], rows[i][1]
        pct = (cur - prev) / prev
        if abs(pct) >= tol:
            j, stable = i + 1, 1
            while (j < n and abs(rows[j][1] - rows[j - 1][1]) / rows[j - 1][1] <= band
                   and abs(rows[j][1] - cur) / cur <= band):
                stable += 1; j += 1
            if stable >= 2:
                hits.append((rows[i - 1][0][:8], rows[i][0][:8], round(pct * 100, 1), stable))
                i = j; continue
        i += 1
    return hits


def grid(rows):
    from collections import Counter
    c = Counter()
    for b in BANDS:
        for t in TOLS:
            for h in detect(rows, b, t):
                c[h[:2]] += 1
    return c


if __name__ == "__main__":
    print("== 修正前(OCR) vs 修正后(CDX) ==")
    for tag, rows in (("OCR", ROWS_OCR), ("CDX", ROWS_CDX)):
        clean, spikes = despike(rows, BAND)
        c = grid(rows); cc = grid(clean)
        print("\n[%s] 原始 %d → 清洗后 %d；尖峰 %s"
              % (tag, len(rows), len(clean), [(t[:8], v) for t, v in spikes]))
        print("  未清洗 48 格:", dict(c.most_common()))
        print("  清洗后 48 格:", dict(cc.most_common()))

    print("\n== 修正后序列的相邻变化（|pct|>1.5% 的才打印）==")
    for i in range(1, len(ROWS_CDX)):
        p = (ROWS_CDX[i][1] - ROWS_CDX[i - 1][1]) / ROWS_CDX[i - 1][1] * 100
        if abs(p) > 1.5:
            print("  %s -> %s : %d -> %d  (%+.1f%%)"
                  % (ROWS_CDX[i - 1][0][:8], ROWS_CDX[i][0][:8],
                     ROWS_CDX[i - 1][1], ROWS_CDX[i][1], p))
    print("\n== 修正后 detect(ROWS_CDX, 0.015, 0.02) ==")
    for h in detect(ROWS_CDX, 0.015, 0.02):
        print("  ", h)
