"""
无日期文档的时间锚定器 v0（原型）
=================================
问题：页面没有 Last updated / 生效日期 / 版本号（见 project_report.md phase_1/2），
      但 Wayback CDX 只给出「时间戳 + 快照长度」这一层很薄的元数据。
      能否只用「长度序列」找出「正文真正改过」的候选时间窗？

方法（v0，刻意保守）：
  1) 把 28 条 (timestamp, length) 按时间排序；
  2) 计算相邻长度变化率 pct = (L_i - L_{i-1}) / L_{i-1}；
  3) 只把「持续性台阶」当候选修订：新水平要在 >=2 个连续快照里稳定在 ±1.5% 带内，
     单条跳一下就回弹的算「抖动/抓取差异」，不报；
  4) 输出候选修订窗=[上一个稳定快照, 第一个新水平快照]。

注意（2026-12-29 更新）：20261007121700 的 length 已由 CDX API 实测裁定为 284941
（本文件中 204941 = 视觉 OCR 误读，见 wayback_length_anchor_v02_cdx_fixed.py 与 project_report §8.7）。
其余 13 条经 CDX 复核与 OCR 一致。本文件保留作历史版本，勿删，但勿以 204941 为真值引用。

数据来源：web.archive.org CDX（faq.whatsapp.com/995969869955972，fl=timestamp,length,limit=40）
          经 image.thum.io 截屏 + 视觉通道转写（vision OCR），故对数字可靠性留边界。
          已知争议：20261007121700 的 length，脚本文本抓取曾读到 284941，
          截屏转写读到 204941 —— 两种取值都跑一遍做敏感性检验。
运行：hand.run_sandbox(stateful=False) 纯计算，无网络、无文件读写。
"""

# 2026-10-01 .. 2026-12-18，28 条快照（vision 转写）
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

BAND = 0.015   # 稳定带 ±1.5%
TOL = 0.02     # 触发判定的最小变化幅度


def detect(rows, band=BAND, tol=TOL):
    n = len(rows)
    hits = []
    i = 1
    while i < n:
        prev = rows[i - 1][1]
        cur = rows[i][1]
        pct = (cur - prev) / prev
        if abs(pct) >= tol:
            # 新水平是否连续 >=2 个快照都在 ±band 内？
            j = i + 1
            stable = 1
            while j < n and abs(rows[j][1] - rows[j - 1][1]) / rows[j - 1][1] <= band \
                    and abs(rows[j][1] - cur) / cur <= band:
                stable += 1
                j += 1
            if stable >= 2:
                hits.append({
                    "window": (rows[i - 1][0], rows[i][0]),
                    "from_len": prev, "to_len": cur,
                    "pct": round(pct * 100, 1),
                    "stable_snaps": stable,
                    "new_level": rows[i][1],
                })
                i = j
                continue
        i += 1
    return hits


def level_summary(rows):
    out = []
    cur = [rows[0][0], rows[0][0], rows[0][1], rows[0][1], 1]
    for t, v in rows[1:]:
        if abs(v - cur[3]) / cur[3] <= BAND:
            cur[1], cur[3], cur[4] = t, v, cur[4] + 1
        else:
            out.append(cur)
            cur = [t, t, v, v, 1]
    out.append(cur)
    return out


if __name__ == "__main__":
    print("== 快照数:", len(ROWS), " 区间:", ROWS[0][0], "->", ROWS[-1][0], "==")
    for tag, rows in (("A: 20261007121700 = 204941 (截屏转写)", ROWS),
                      ("B: 20261007121700 = 284941 (脚本文本转写)", [
                          (t, 284941 if t == "20261007121700" else v) for t, v in ROWS])):
        hits = detect(rows)
        print("\n--", tag, "→ 候选持续台阶:", len(hits))
        for h in hits:
            print("   %s -> %s | %d -> %d (%+.1f%%) | 持续 %d 快照"
                  % (h["window"][0], h["window"][1], h["from_len"], h["to_len"],
                     h["pct"], h["stable_snaps"]))
    print("\n-- 水平段（±1.5% 带内的连续段）--")
    for a, b, v0, v1, k in level_summary(ROWS):
        print("   %s .. %s  n=%2d  len≈%d..%d" % (a, b, k, v0, v1))
