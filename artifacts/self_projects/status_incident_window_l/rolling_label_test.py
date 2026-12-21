"""rolling_label_test.py — v15 (2026-12-22 06:3x)

v14 留下的开放项：uptime 窗口是「固定 90 天段」还是「随渲染时刻滚动 90 天」？
本轮拿到一手原文（public_web_fetch 直取 Wayback id_ 快照，非转述）：

  - 2026-11-01 00:27:17Z 快照（web.archive.org/.../20261101002717id_/status.openai.com/）
    首页原文： "System status Aug 2026 - Nov 2026 APIs 14 components 99.97 % uptime ..."
  - 2026-12-21 02:10Z live 首页（前轮回执）
    首页原文： "System status Sep 2026 - Dec 2026 APIs 14 components 99.92 % uptime ..."

同一站点，50 天前写 Aug..Nov，50 天后写 Sep..Dec => 窗口起点向后滑了一个月 => 滚动。
本脚本把「滚动」量化到 v13/v14 的判别式上，并给出 11-01 -> 12-09 缺口跃升的滚动修正。
"""

N = 14
W = 90
DAY = 1440.0
PER_LM = 100.0 / (W * DAY)      # 1 叶·分钟 = 0.0007716 pp


def start_of_trailing(t_days):
    """回推 90 天后的月份（用月序整数描述，避免 import zoneinfo/calendar）。"""
    # t_days: 以 2026-01-01 起算的天数（同一年内）
    return t_days - W


def month_of(day_of_year):
    """2026 非闰年，累月天数。"""
    cum = [31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
    names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
             "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    for i, c in enumerate(cum):
        if day_of_year <= c:
            return names[i]
    return "Dec"


def doy(m, d):
    cum = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    return cum[m - 1] + d


def main():
    # --- 1. 标签是不是能由「滚动 90 天」同时解释？ ---
    nov1 = doy(11, 1)          # 2026-11-01 00:27Z
    dec21 = doy(12, 21)        # 2026-12-21 02:10Z
    s_nov1 = start_of_trailing(nov1)
    s_dec21 = start_of_trailing(dec21)
    print("A. 滚动 90 天预言 vs 实测标签")
    print("   11-01 渲染 -> 窗口起点 day %3d (%s)  | 实测标签首月 Aug  -> %s"
          % (s_nov1, month_of(s_nov1), "MATCH" if month_of(s_nov1) == "Aug" else "MISS"))
    print("   12-21 渲染 -> 窗口起点 day %3d (%s)  | 实测标签首月 Sep  -> %s"
          % (s_dec21, month_of(s_dec21), "MATCH" if month_of(s_dec21) == "Sep" else "MISS"))
    print("   两次渲染相隔 %.2f 天；窗口起点后滑 %.2f 天 —— 同幅滑动 => 滚动窗（非固定段）"
          % (dec21 - nov1, s_dec21 - s_nov1))

    # 若固定窗口（同一 90 天段），标签不会变 -> 被实测反证
    print("   固定窗口预言：标签保持 'Aug 2026 - Nov 2026' 不变 -> 被实测反证 (实测 Sep..Dec)")

    # --- 2. 把滚动落实到 v13/v14 判别式 ---
    print("\nB. 12-09 -> 12-18 滚动修正（v14 的两种假设，现在只剩滚动这一支）")
    print("   fixed quota 337 leaf-min / 137.2 = %.2f  -> k13 <= 2" % (337 / 137.2))
    print("   rolling quota 436 leaf-min / 137.2 = %.2f -> k13 <= 3" % (436 / 137.2))
    print("   滚动窗确认 => v13 的 'k13<=2' 上界作废，v14 的滚动支（k13<=3）生效")
    print("   PT 读法 T13>=617.2 仍越界（617.2 > 445）-> k13 = 0 依旧稳健")

    # --- 3. 新增算术：11-01 -> 12-09 缺口跃升的滚动修正 ---
    d01 = (0.34, 0.48)      # 11-01 未知 5 叶缺口带 (pp)，v12 四快照拟合
    d09 = (0.71, 0.85)      # 12-09 未知 5 叶缺口带 (pp)
    slide = dec21 - nov1      # 50 天
    # 11-01 -> 12-09 滑动：按滚动窗，11-01 起点 Aug 3 -> 12-09 起点 Sep 10
    # 用天数差分近似：slide_nov_dec9 = 12-09 相对 11-01 的日差
    slide_1 = doy(12, 9) - nov1
    frac = slide_1 / W
    print("\nC. 11-01 -> 12-09 缺口跃升（滚动修正）")
    print("   两快照相隔 %d 天 = 窗口的 %.1f%%" % (slide_1, frac * 100))
    out_lo = d01[0] * frac
    out_hi = d01[1] * frac
    print("   旧缺口随尾端滚出：%.3f ~ %.3f pp（均匀假设）" % (out_lo, out_hi))
    new_lo = (d09[0] - d01[1]) + out_lo
    new_hi = (d09[1] - d01[0]) + out_hi
    print("   => 该 38.8 天内「新打掉」的缺口 = %.3f ~ %.3f pp" % (new_lo, new_hi))
    print("   => 折叶·分钟：%.0f ~ %.0f（= pp × 90 × 1440 / 100）" % (new_lo / PER_LM, new_hi / PER_LM))
    print("   该区间内已确知的事故：11-11（Degraded performance）、12-01（Degraded performance in ChatGPT/Agent/…）")
    print("   可证伪预测：若这两起都打中未知 5 叶，则 (T11*k11 + T12*k12) 必须落在 %.0f~%.0f 叶·分钟"
          % (new_lo / PER_LM, new_hi / PER_LM))
    print("   等价：(T11+T12) 若 5 叶全中，则总时长须 %.0f ~ %.0f 分钟"
          % (new_lo / PER_LM / 5, new_hi / PER_LM / 5))

    # --- 4. 与「月粒度」的替代解释对照：若窗口按自然月取整是否也吻合？ ---
    print("\nD. 替代解释检验：窗口是否按自然月（Aug1-Nov1 / Sep1-Dec1）固定取整？")
    print("   若 12-21 的快照为 'Sep 2026 - Dec 2026'，自然月取整 = Sep 1 ~ Dec 1 = %d 天" % (doy(12, 1) - doy(9, 1)))
    print("   但 12-21 02:10Z 的 12-20 事故仍未被排除在窗外 => 窗口终点应 >= 12-21，非自然月端点")
    print("   => 「月粒度标签」只是渲染措辞，窗口实质是 trailing-90d 滚动")


main()
