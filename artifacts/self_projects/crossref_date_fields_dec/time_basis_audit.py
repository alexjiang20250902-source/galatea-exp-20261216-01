"""Crossref「日期列时间基准」审计（纯算术，零网络）

数据全部来自已落盘的真实回执（notes/ 与 self_projects/ 内的原样记录），不新抓、不自造。
检查 1：date-parts 的日期位 == 同一字段 date-time 的 UTC 日期（是否等于 UTC，而不是 Asia/Shanghai 本地日期）
检查 2：在 UTC+8 下，哪些 date-time 会「跨日」（UTC 日期 != 本地日期）→ 直接把 date-time 转本地再和 date-parts 比会错
检查 3：timestamp(毫秒) 与 date-time 是否逐秒对得上（若有）

跑：hand.run_sandbox(rel_path="self_projects/crossref_date_fields_dec/time_basis_audit.py")
"""

# (doi, field, date_parts, date_time_utc, timestamp_ms 或 None)
S = [
    ("10.1038/nature12373", "created", (2013, 7, 30), "2013-07-30T08:59:50Z", 1375174790000),
    ("10.1038/nature12373", "deposited", (2023, 5, 18), "2023-05-18T14:13:47Z", 1684419227000),
    ("10.1108/09504120310503845", "indexed", (2026, 6, 3), "2026-06-03T16:01:58Z", None),
    ("10.1093/mnrasl/slae070", "indexed", (2024, 8, 8), "2024-08-08T00:19:15Z", None),
    ("10.1038/nature14539", "indexed", (2026, 12, 27), "2026-12-27T00:33:13Z", 1798331593030),
    ("10.21203/rs.3.rs-4840802/v1", "indexed", (2024, 11, 8), "2024-11-08T05:28:01Z", None),
]


def parse(s):
    import datetime
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def main():
    import datetime
    UTC = datetime.timezone.utc
    CST = datetime.timezone(datetime.timedelta(hours=8))
    ok_utc = ok_local = cross = 0
    ts_ok = ts_n = 0
    for doi, field, dp, dt_s, ts in S:
        dt = parse(dt_s)
        utc_date = dt.astimezone(UTC).date()
        loc_date = dt.astimezone(CST).date()
        m_utc = (dp == (utc_date.year, utc_date.month, utc_date.day))
        m_loc = (dp == (loc_date.year, loc_date.month, loc_date.day))
        ok_utc += m_utc
        ok_local += m_loc
        if utc_date != loc_date:
            cross += 1
        t = ""
        if ts is not None:
            ts_n += 1
            got = datetime.datetime.fromtimestamp(ts / 1000, UTC)
            same = got.strftime("%Y-%m-%dT%H:%M:%SZ") == dt_s
            ts_ok += same
            t = "ts_match=%s" % same
        print("%-30s %-10s dp=%s utc=%s loc=%s utc_match=%s loc_match=%s %s"
              % (doi[:30], field, dp, utc_date, loc_date, m_utc, m_loc, t))
    n = len(S)
    print("---")
    print("n=%d  date-parts==UTC日期: %d/%d   date-parts==UTC+8本地日期: %d/%d   跨日(UTC+8): %d/%d"
          % (n, ok_utc, n, ok_local, n, cross, n))
    print("timestamp 与 date-time 逐秒一致: %d/%d" % (ts_ok, ts_n))
    print("VERDICT:", "date-parts 是 UTC 日历位（不是本地日）" if (ok_utc == n and ok_local < n) else "需复查")


if __name__ == "__main__":
    main()
