"""Crossref「日期列时间基准」审计 v2（纯算术，零网络）

在 v1（6 条）基础上，把工作区里另有 4 份 12-20~12-22 的真实回执里带 date-time 的
pipeline 字段补进来 → n=11。所有值均逐字抄自已落盘回执（不新抓、不自造）：

v1 六条来源：
  - notes/crossref_nature12373_real_sample_issued_eq_online_created_earlier_2026-12-27.md
  - notes/grb221009a_slae070_correction_crossref_via_thumio_2026-12-29.md
  - notes/crossref_field_completeness_window_bias_2026-12-27.md
  - self_projects/crossref_date_gap_ruler/date_gap_ruler.py (SAMPLE / POSTED_SAMPLE)
v2 新增五条来源：
  - notes/crossref_sage_9781529600261_transform_dateparts_receipt_2026-12-22.md
  - notes/crossref_10_1117_3_1000639_ch6_title_receipt_2026-12-21.md
  - notes/crossref_transform_accept_variant_windowcap_2026-12-22.md
  - notes/doi_two_outlet_date_contrast_openalex_vs_crossref_2026-12-20.md

检查 1：date-parts 的日期位 == 同一字段 date-time 的 UTC 日期（vs Asia/Shanghai 本地日）
检查 2：UTC+8 下哪些 date-time 会跨日（UTC 日期 != 本地日期）
检查 3：timestamp(毫秒) 与 date-time 是否逐秒对得上

跑：hand.run_sandbox(rel_path="self_projects/crossref_date_fields_dec/time_basis_audit_v2.py")
"""

# (doi, field, date_parts, date_time_utc, timestamp_ms 或 None)
S = [
    # --- v1 六条 ---
    ("10.1038/nature12373", "created", (2013, 7, 30), "2013-07-30T08:59:50Z", 1375174790000),
    ("10.1038/nature12373", "deposited", (2023, 5, 18), "2023-05-18T14:13:47Z", 1684419227000),
    ("10.1108/09504120310503845", "indexed", (2026, 6, 3), "2026-06-03T16:01:58Z", None),
    ("10.1093/mnrasl/slae070", "indexed", (2024, 8, 8), "2024-08-08T00:19:15Z", None),
    ("10.1038/nature14539", "indexed", (2026, 12, 27), "2026-12-27T00:33:13Z", 1798331593030),
    ("10.21203/rs.3.rs-4840802/v1", "indexed", (2024, 11, 8), "2024-11-08T05:28:01Z", None),
    # --- v2 新增五条 ---
    ("10.4135/9781529600261", "indexed", (2022, 4, 2), "2022-04-02T20:56:58Z", 1648933018890),
    ("10.1117/3.1000639.ch6", "created", (2015, 1, 28), "2015-01-28T15:11:58Z", 1422457918000),
    ("10.1117/3.1000639.ch6", "indexed", (2026, 11, 12), "2026-11-12T14:12:09Z", 1794492729733),
    ("10.64000/33x35-1xy67", "indexed", (2026, 9, 22), "2026-09-22T14:15:01Z", 1790086501576),
    ("10.2139/ssrn.7694219", "indexed", (2026, 11, 13), "2026-11-13T16:24:30Z", None),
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
    cross_rows = []
    ts_bad = []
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
            cross_rows.append("%s %s %s -> local %s" % (doi, field, dt_s, loc_date))
        t = ""
        if ts is not None:
            ts_n += 1
            got = datetime.datetime.fromtimestamp(ts / 1000, UTC)
            same = got.strftime("%Y-%m-%dT%H:%M:%SZ") == dt_s
            ts_ok += same
            if not same:
                ts_bad.append((doi, field, dt_s, got.isoformat()))
            t = "ts_match=%s" % same
        print("%-28s %-10s dp=%s utc=%s loc=%s utc_match=%s loc_match=%s %s"
              % (doi[:28], field, dp, utc_date, loc_date, m_utc, m_loc, t))
    n = len(S)
    print("---")
    print("n=%d  date-parts==UTC日期: %d/%d   date-parts==UTC+8本地日期: %d/%d   跨日(UTC+8): %d/%d"
          % (n, ok_utc, n, ok_local, n, cross, n))
    print("timestamp 与 date-time 逐秒一致: %d/%d" % (ts_ok, ts_n))
    print("跨日明细:")
    for r in cross_rows:
        print("  " + r)
    if ts_bad:
        print("timestamp 不一致明细:", ts_bad)
    print("VERDICT:", "date-parts 是 UTC 日历位（不是本地日）" if (ok_utc == n and ok_local < n) else "需复查")


if __name__ == "__main__":
    main()
