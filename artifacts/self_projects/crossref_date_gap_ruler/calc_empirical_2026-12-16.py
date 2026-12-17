from datetime import date

BIB = date(2003, 8, 1)     # issued == published-print (date-parts [[2003,8,1]])
CREATED = date(2003, 12, 13)
DEPOSITED = date(2026, 6, 3)
INDEXED = date(2026, 6, 3)

def band(days):
    if days is None:
        return "unknown"
    if days < 0:
        return "B- 倒挂"
    if days <= 30:
        return "B0 同步"
    if days <= 180:
        return "B1 常规"
    if days <= 365:
        return "B2 偏慢"
    if days <= 1825:
        return "B3 滞后"
    return "B4 严重滞后/回溯补录"

rows = [
    ("issued - published-print", (BIB - BIB).days),
    ("deposit_lag = created - 最早书目日", (CREATED - BIB).days),
    ("record_age = indexed - created", (INDEXED - CREATED).days),
    ("total_span = indexed - 最早书目日", (INDEXED - BIB).days),
    ("deposited_lag = deposited - 最早书目日", (DEPOSITED - BIB).days),
    ("deposited - created", (DEPOSITED - CREATED).days),
]
for name, d in rows:
    print(f"{name:42s} = {d:6d} d -> {band(d)}")
print("print_online_gap = unknown (published-online 未取到，截断)")
