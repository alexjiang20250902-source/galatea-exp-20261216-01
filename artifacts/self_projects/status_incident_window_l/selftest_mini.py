def dfc(y, m, d):
    y -= 1 if m <= 2 else 0
    era = (y if y >= 0 else y - 399) // 400
    yoe = y - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    return era * 146097 + (yoe * 365 + yoe // 4 - yoe // 100 + doy) - 719468


def tm(ts):
    return dfc(int(ts[:4]), int(ts[5:7]), int(ts[8:10])) * 1440 + int(ts[11:13]) * 60 + int(ts[14:16])


def down(incs, cid, ws, we):
    t = 0
    for i in incs:
        if not any(r["id"] == cid for r in i["components"]):
            continue
        s = tm(i["started_at"]) - ws
        e = tm(i["resolved_at"]) - ws
        lo, hi = max(0, s), min(we - ws, e)
        if hi > lo:
            t += hi - lo
    return t


W0 = tm("2026-09-23T00:00")
W1 = W0 + 90 * 1440
incs = [
    {"started_at": "2026-10-01T00:00", "resolved_at": "2026-10-01T00:40", "components": [{"id": "c2"}]},
    {"started_at": "2026-11-02T10:00", "resolved_at": "2026-11-02T10:06", "components": [{"id": "c1"}]},
    {"started_at": "2026-11-30T23:30", "resolved_at": "2026-12-01T00:10", "components": [{"id": "c2"}]},
]
res = {}
for cid in ("c1", "c2", "c3"):
    d = down(incs, cid, W0, W1)
    res[cid] = (d, round(100 * (1 - d / 129600), 5))
assert res["c1"] == (6, 99.99537), res
assert res["c2"] == (80, 99.93827), res
assert res["c3"] == (0, 100.0), res
assert down(incs, "c2", W0 + 60 * 1440, W1) == 40
print("SELFTEST PASS", res, "clip_c2=40")
print("dfc 1970-01-01 =", dfc(1970, 1, 1), "| span 90d =", dfc(2026, 12, 22) - dfc(2026, 9, 23))
