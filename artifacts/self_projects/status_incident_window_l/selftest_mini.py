def dfc(y, m, d):
    y -= 1 if m <= 2 else 0
    era = (y if y >= 0 else y - 399) // 400
    yoe = y - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    return era * 146097 + (yoe * 365 + yoe // 4 - yoe // 100 + doy) - 719468


def tm(ts):
    sec = int(ts[17:19]) if len(ts) >= 19 and ts[17:19].isdigit() else 0
    return dfc(int(ts[:4]), int(ts[5:7]), int(ts[8:10])) * 1440 + int(ts[11:13]) * 60 + int(ts[14:16]) + sec / 60.0


def onset(i):
    t = i.get("started_at") or i.get("created_at")
    if not t:
        raise KeyError(i.get("id"))
    return t


def down(incs, cid, ws, we):
    t = 0
    for i in incs:
        if not any(r["id"] == cid for r in i.get("components", [])):
            continue
        s = tm(onset(i)) - ws
        e = (tm(i["resolved_at"]) if i.get("resolved_at") else we) - ws
        lo, hi = max(0, s), min(we - ws, e)
        if hi > lo:
            t += hi - lo
    return t


W0 = tm("2026-09-23T00:00:00")
W1 = W0 + 90 * 1440
# 合成基准（含 started_at）
incs = [
    {"started_at": "2026-10-01T00:00", "resolved_at": "2026-10-01T00:40", "components": [{"id": "c2"}]},
    {"started_at": "2026-11-02T10:00", "resolved_at": "2026-11-02T10:06", "components": [{"id": "c1"}]},
    {"started_at": "2026-11-30T23:30", "resolved_at": "2026-12-01T00:10", "components": [{"id": "c2"}]},
]
res = {c: (down(incs, c, W0, W1), round(100 * (1 - down(incs, c, W0, W1) / 129600), 5)) for c in ("c1", "c2", "c3")}
assert res["c1"] == (6, 99.99537), res
assert res["c2"] == (80, 99.93827), res
assert res["c3"] == (0, 100.0), res

# 2026-12-21 实测形状：无 started_at，只有 created_at，秒级时间戳
real = [{"id": "01MA8FJ", "name": "Elevated errors and latency across several APIs", "status": "resolved",
         "created_at": "2026-12-20T01:03:17Z", "updated_at": "2026-12-20T03:45:50Z",
         "resolved_at": "2026-12-20T03:45:50Z", "impact": "major",
         "components": [{"id": "X1"}, {"id": "X2"}]}]
dur = down(real, "X1", W0, W1)
assert abs(dur - 162.55) < 0.01, dur
assert round(100 * (1 - dur / 129600), 5) == 99.87458
assert down(real, "Y9", W0, W1) == 0
assert down(incs, "c2", W0 + 60 * 1440, W1) == 40.0
assert abs(100 * (1 - 6.48 / 129600) - 99.995) < 1e-9
try:
    onset({"id": "bad"})
    raise AssertionError("should have raised")
except KeyError:
    pass
print("SELFTEST PASS | synth:", res, "| real_dur:", round(dur, 2), "| uptime90d:", round(100 * (1 - dur / 129600), 5))
