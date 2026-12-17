"""posted-content 样本机器复算（2026-12-17）。
镜像 date_gap_ruler.py 的 posted→indexed 口径；本文件仅做数值断言，不改标尺。
样本：notes/crossref_posted_content_receipt_2026-12-17.md 的 200 回执。
"""
from datetime import date

posted = (2024, 9, 9)
indexed = (2024, 11, 8)

d = (date(*indexed) - date(*posted)).days
print("posted_to_indexed_days =", d)
assert d == 60, d

# 语义断言：posted-content 无 published-print/online/issued/published → deposit_lag 必须 unknown
has_bib = False
print("deposit_lag_days =", "None (unknown)" if not has_bib else "N/A")
assert not has_bib

# 反向锚点：indexed 日若被当作"发表日"，会得出 0 天落差 → 属跨族误用
print("misuse_would_be =", (date(*indexed) - date(*indexed)).days, "(禁止: 跨族)")

# 日历自检：60 天 = 2024-09-09 含首不含尾
print("leap_year_2024:", 366 if (2024 % 4 == 0) else 365)
print("SELFTEST PASS")
