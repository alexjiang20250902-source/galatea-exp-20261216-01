"""tz_render_test.py — v16 (2026-12-22 09:5x)

新实证：status.openai.com 页面上的「月份 + 星期 + 时刻」是**按读者本地时区渲染**的，
不是固定 PT 也不是固定 UTC。三条互证（原文回执）：

 A. live history（本机 +08:00，2026-12-21 02:10Z 抓）：
    "December 20 Sun  Elevated errors and latency across several APIs  11:45 AM"
 B. wayback 20261221181859id_/history（存档渲染，-08:00）：
    "December 19 Sat  Elevated errors and latency across several APIs  7:45 PM"
 C. wayback 20261219172238id_/history：
    "December 18 Fri  Issues with Agent reviews...  12:47 PM"
    （该事故 resolved_at = 2026-12-18T20:47:00Z 已知）

把 JSON 的 UTC 时刻换算：+8h → 12-20 11:45:50；-8h → 12-19 19:45:50。
两条都逐字对上。=> 页面时间 = 读数者时区（UTC+8 / PST），不是统一 PT。

推论：12-14 wayback 事故页那行被截断的 `Mon, De…`，按存档时区(-08:00)读 => PT 读法。
"""

DAY = 1440.0


def hm(ts_min_from_utc_midnight, tz_hours):
    x = ts_min_from_utc_midnight + tz_hours * 60
    d = int(x // DAY)
    r = x - d * DAY
    return d, int(r // 60), int(r % 60)


def main():
    # --- A/B：12-20 事故 resolved_at 03:45:50Z ---
    res = 3 * 60 + 45.8333
    d8, h8, m8 = hm(res, 8)
    dm8, hm8, mm8 = hm(res, -8)
    print("A. resolved 03:45:50Z  +8h -> day+%d %02d:%02d  | live 回执 'December 20 Sun 11:45 AM'" % (d8, h8, m8))
    print("B. resolved 03:45:50Z  -8h -> day-%d %02d:%02d  | wayback 回执 'December 19 Sat 7:45 PM'"
          % (-dm8, hm8, mm8))
    print("   => 同一时刻，两种时区文案都能逐字对上 => 页面时间 = 读者本地时区")

    # --- C：12-18 事故 resolved 20:47Z ---
    r18 = 20 * 60 + 47
    _, h, m = hm(r18, -8)
    print("\nC. resolved 20:47Z  -8h -> %02d:%02d  | wayback 回执 'December 18 Fri 12:47 PM'  -> 对上" % (h, m))
    d, h, m = hm(r18, 8)
    print("   同一时刻 +8h -> day+%d %02d:%02d  | live 回执 '19 Sat Issues with A…' -> 日期跨到 19 Sat, 对上" % (d, h, m))

    # --- D：因此 12-13 的 `Mon, De…` 应走 PT 读法 ---
    W = 90
    PER_LM = 100.0 / (W * DAY)
    print("\nD. 12-13 事故 created 2026-12-13T21:43:07Z，wayback 页显示 Mon 14 =>")
    print("   UTC 读法:  T13 >= %6.1f min (14 日 00:00Z)" % (2 * 60 + 16.9))
    print("   PT  读法:  T13 >= %6.1f min (14 日 00:00 PST = 08:00Z)" % (10 * 60 + 16.9))
    cap_roll = 436.0
    print("   滚动窗口预算 436 叶·分钟 -> PT 读法单叶下界 617 已越顶 => k13 = 0（简单均值强矛盾）；")
    print("   UTC 读法 k13 <= %d（436 // 137.2）" % int(cap_roll // 137.2))

    # --- E：新见到的 impact=none 事故（12-01 05:34:13Z -> 06:20:11Z） ---
    t = (6 * 60 + 20 + 11 / 60.0) - (5 * 60 + 34 + 13 / 60.0)
    print("\nE. 新事故 01M8R1HB3Z8JBC95KCZCD4DBJA 'Errors viewing API usage' 时长 = %.2f min, impact=none" % t)
    print("   若它命中 k 叶：pp = %.4f (k=1) / %.4f (k=5)  <- 见 impact=none 应为 0" % (
        t * PER_LM, 5 * t * PER_LM))
    print("   => 窗口内事故数 >=11，但 impact=none 者可零配额 -> '事故多' 与 '缺口配额' 不矛盾")


main()
