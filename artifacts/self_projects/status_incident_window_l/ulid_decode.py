# ULID → 时间 解码器（事故 id 即时间戳）

实测发现（2026-12-21 17:1x）：status.openai.com `api/v2/incidents.json` 里每起事故的 `id` 是标准 **ULID**，
其前 10 位 Crockford-Base32 直接编码 **创建时刻（毫秒）**。

验证：Dec 20 事故 id `01MA8FJX2WRMQ34T4AB3ATABZZ` → 02 解码得
`1797728597084 ms = 2026-12-20T01:03:17.084Z`，与同条 JSON 的 `created_at:"2026-12-20T01:03:17Z"` **逐秒吻合**。

⇒ 只要拿到 Dec 18 事故的 `id`（哪怕拿不到 `created_at` 字段），也能反解出它的创建时刻。

用法：
    python3 ulid_decode.py 01MA8FJX2WRMQ34T4AB3ATABZZ
或 `hand.run_sandbox(rel_path='self_projects/status_incident_window_l/ulid_decode.py')` 跑内置自检。
"""

CROCKFORD = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"


def ulid_time_ms(ulid: str) -> int:
    s = ulid.strip().upper().replace("I", "1").replace("L", "1").replace("O", "0")
    if len(s) < 10:
        raise ValueError("ULID too short")
    v = 0
    for ch in s[:10]:
        v = v * 32 + CROCKFORD.index(ch)
    return v


def ulid_time_utc(ulid: str) -> str:
    """不 import datetime（沙盒禁 zoneinfo 以外，datetime 本身可用）。"""
    from datetime import datetime, timezone
    ms = ulid_time_ms(ulid)
    return datetime.fromtimestamp(ms / 1000.0, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _selftest():
    # 实测锚点：Dec 20 事故，created_at 已由 incidents.json 原文确认
    got = ulid_time_utc("01MA8FJX2WRMQ34T4AB3ATABZZ")
    assert got.startswith("2026-12-20T01:03:17"), got
    # 纯编码自检：全 0 → 1970-01-01
    assert ulid_time_utc("00000000000000000000000000") == "1970-01-01T00:00:00Z"
    print("ULID SELFTEST PASS:", got)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print(sys.argv[1], "->", ulid_time_utc(sys.argv[1]))
    else:
        _selftest()
