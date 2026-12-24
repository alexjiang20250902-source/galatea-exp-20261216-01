# -*- coding: utf-8 -*-
"""
ledger_calc_v23_loopback_h3.py — phase_8：H3 的最先「可测分支」在本机 loopback 的实测证真/证伪
日期: 2026-12-24 (Asia/Shanghai) | 项目 [project-id]

为什么做这个：H1 的外部数值对照（Petals 延迟/吞吐）连续 6+ 轮全负（S1 级）。
project_report §4-3 早就写明：「同机多进程（localhost RTT≈0.2ms）跑一次能直接测 tx 主导分支，
最容易证伪/证真 H3」。本轮用 AF_UNIX socketpair（seatbelt 下 127.0.0.1 bind 被拒，socketpair 可用）
把 (a) RTT_loop、(b) 每字节斜率、(c) 量化降载收益、(d) k-hop 线性度 四件事实测出来。

实测（hand.lab_exec, python3, rc=0，见 phase8_loopback_h3_report.md 全部 stdout）：
  RT(1B) 中位 = 6.0–6.6 us；slope = 0.00093–0.00104 us/B（=> 单向 ~1.9–2.2 Gbps）
  N=16384: 18.8/23.4 us（3 rep）  → tx_share = 0.70
  N= 8192: 10.7–11.5 us  → 降载 38.8–54.4%（线性模型预测 36%）
  k-hop: T(k)=30.0k−9.5 (R2=0.9965, N=16384) ; T(k)=6.9k+4.2 (R2=0.9988, N=1024)

用法: python3 ledger_calc_v23_loopback_h3.py   （需可创建 AF_UNIX socketpair 的环境）
"""
import socket, threading, time, sys


def med(xs):
    s = sorted(xs); n = len(s)
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])


def recv_exact(c, n):
    buf = bytearray(); need = n
    while need > 0:
        d = c.recv(min(65536, need))
        if not d: break
        buf.extend(d); need -= len(d)
    return bytes(buf)


def relay(down, up=None):
    """读到 8B 长度头 + payload；up=None 时原样回显（**必须回长度头**，漏头会让对端 recv 到 0）。"""
    try:
        while True:
            hdr = recv_exact(down, 8)
            if len(hdr) < 8: break
            n = int.from_bytes(hdr, 'big')
            if n == 0: break
            payload = recv_exact(down, n)
            if up is None:
                down.sendall(n.to_bytes(8, 'big') + bytes(payload))
            else:
                up.sendall(n.to_bytes(8, 'big') + payload)
                h2 = recv_exact(up, 8)
                if len(h2) < 8: break
                n2 = int.from_bytes(h2, 'big')
                down.sendall(n2.to_bytes(8, 'big') + recv_exact(up, n2))
    except Exception:
        pass
    finally:
        try: down.close()
        except Exception: pass


def measure_echo(N, M):
    a, b = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    threading.Thread(target=relay, args=(b, None), daemon=True).start()
    buf = bytes(N); out = []
    for i in range(M + 5):
        t0 = time.perf_counter()
        a.sendall(N.to_bytes(8, 'big') + buf)
        hdr = recv_exact(a, 8); recv_exact(a, int.from_bytes(hdr, 'big'))
        out.append((time.perf_counter() - t0) * 1e6)
    a.close()
    return out[5:]


def build_chain(k):
    socks = [socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM) for _ in range(k)]
    for i in range(k):
        threading.Thread(target=relay, args=(socks[i][1], socks[i + 1][0] if i < k - 1 else None),
                         daemon=True).start()
    return socks[0][0]


def measure_chain(k, N, M):
    c = build_chain(k); buf = bytes(N); out = []
    for i in range(M + 5):
        t0 = time.perf_counter()
        c.sendall(N.to_bytes(8, 'big') + buf)
        hdr = recv_exact(c, 8); recv_exact(c, int.from_bytes(hdr, 'big'))
        out.append((time.perf_counter() - t0) * 1e6)
    c.close()
    return out[5:]


def fit(pts):
    n = len(pts); sx = sum(p[0] for p in pts); sy = sum(p[1] for p in pts)
    sxx = sum(p[0] ** 2 for p in pts); sxy = sum(p[0] * p[1] for p in pts)
    sl = (n * sxy - sx * sy) / (n * sxx - sx * sx); b = (sy - sl * sx) / n
    ybar = sy / n
    return sl, b, 1 - sum((p[1] - (b + sl * p[0])) ** 2 for p in pts) / sum((p[1] - ybar) ** 2 for p in pts)


if __name__ == '__main__':
    print("== A. echo: RT(1B) 与每字节斜率 ==")
    rows = []
    for N, M in [(1, 300), (1024, 300), (4096, 200), (8192, 200), (16384, 200),
                 (32768, 150), (65536, 100), (131072, 60), (262144, 40)]:
        rows.append((N, med(measure_echo(N, M))))
        print(f"  N={N:7d}  median={rows[-1][1]:8.2f} us")
    RT = rows[0][1]
    sl, _, r2 = fit(rows[4:])
    print(f"  RT(1B)={RT:.2f} us  slope={sl:.6f} us/B  R2={r2:.4f}  => 单向 ~{2/sl*1e-3:.2f} Gbps")
    print(f"  交叉载荷 N* = RT/slope = {RT/sl:.0f} B；B* = 16384*8/RT = {16384*8/(RT*1e-6)/1e9:.1f} Gbps")

    print("== B. 量化降载：16384(BF16) -> 8192(INT8/4bit 等价) 的实测收益 ==")
    for rep in range(2):
        a = med(measure_echo(16384, 200)); b = med(measure_echo(8192, 200)); c = med(measure_echo(4096, 200))
        print(f"  rep{rep}: 16384={a:.2f}  8192={b:.2f}  4096={c:.2f}  drop8={(1-b/a)*100:.1f}%  drop4={(1-c/a)*100:.1f}%")

    print("== C. k-hop 链的线性度 T(k)=a*k+b ==")
    for N in (16384, 1024):
        pts = []
        for k in (1, 2, 4, 8, 16):
            v = med(measure_chain(k, N, 60 if k <= 4 else 30))
            pts.append((k, v)); print(f"  N={N:5d} k={k:2d}  T={v:8.1f} us  T/k={v/k:6.2f}")
        a, b, r2 = fit(pts)
        print(f"  -> N={N}: T(k) = {a:.2f}*k {b:+.2f}  R2={r2:.4f}")
