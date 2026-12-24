# -*- coding: utf-8 -*-
"""
ledger_calc_v24_buffer_step.py — phase_9: 「16KB→8KB 量化降载超线性」根因定位 = SO_SNDBUF 台阶
日期: 2026-12-24 (Asia/Shanghai) | 项目 [project-id]

phase_8 遗留 open：16384→8192 降幅实测 38.8–54.4%，线性模型预测 36% → 疑「写缓冲阈值」。
本轮用 AF_UNIX socketpair 做三件事：
  (1) 13 尺寸粗扫（4096..16384 每 1KB）→ 台阶是否在 8192 总字节处；
  (2) 边界精扫（±2 字节）→ 台阶的精确位置；
  (3) 改 SO_SNDBUF/SO_RCVBUF (4096/8192 default/16384/65536) → 台阶是否随缓冲移动。
结论（hand.lab_exec 真实 stdout，见 phase9_buffer_step_report.md）：
  - 默认 SO_SNDBUF=SO_RCVBUF=8192。台阶在「总字节 = 8192」（payload 8184 + 8B 头）→ 8186 起跳
    （10.17us→18.10us，+78%）；第二台阶在 16384（16376→16378: 21.71→27.75us）。
  - 设 buf=16384 → 台阶移到 16384（16376=9.98 → 16378=17.83）；设 buf=65536 → 40960 以内无台阶。
  - 结论：phase_8 的「超线性」= 单 socket 缓冲跨界台阶，非平滑物理律；phase_8 的 slope
    (0.00093–0.00104 us/B = 1.9–2.2 Gbps) 是跨台阶拟合的产物，被高估 ~3.5x。
  - 台阶内（buf=65536, 5120..40960，量程仍含 24576→32768 的一处次台阶，R2=0.94）：
    slope ≈ 0.000279 us/B（按 phase_8 同口径 2/slope → ≈7.2 Gbps），RT(1B)=5.58 us，
    N* = RT/slope ≈ 2.0e4 B → tx_share@16384 = 0.45（不是 phase_8 的 0.70）。
    buf=65536 下 16384→8192 降幅仅 14.0%（回归平滑斜率而非 38–54%）。

用法: python3 ledger_calc_v24_buffer_step.py   （需可创建 AF_UNIX socketpair 的环境）
"""
import socket, threading, time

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

def relay(down):
    try:
        while True:
            hdr = recv_exact(down, 8)
            if len(hdr) < 8: break
            n = int.from_bytes(hdr, 'big')
            if n == 0: break
            down.sendall(n.to_bytes(8, 'big') + recv_exact(down, n))
    except Exception:
        pass
    finally:
        try: down.close()
        except Exception: pass

def measure_echo(N, M=80, buf=None):
    a, b = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    if buf is not None:
        for s in (a, b):
            s.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, buf)
            s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, buf)
    threading.Thread(target=relay, args=(b,), daemon=True).start()
    buf_ = bytes(N); out = []
    for i in range(M + 5):
        t0 = time.perf_counter()
        a.sendall(N.to_bytes(8, 'big') + buf_)
        hdr = recv_exact(a, 8); recv_exact(a, int.from_bytes(hdr, 'big'))
        out.append((time.perf_counter() - t0) * 1e6)
    a.close()
    return out[5:]

def fit(pts):
    n = len(pts); sx = sum(p[0] for p in pts); sy = sum(p[1] for p in pts)
    sxx = sum(p[0] ** 2 for p in pts); sxy = sum(p[0] * p[1] for p in pts)
    sl = (n * sxy - sx * sy) / (n * sxx - sx * sx); b = (sy - sl * sx) / n
    ybar = sy / n
    r2 = 1 - sum((p[1] - (b + sl * p[0])) ** 2 for p in pts) / sum((p[1] - ybar) ** 2 for p in pts)
    return sl, b, r2

BOUNDARY = [8184, 8186]   # payload N → 总字节 8192 / 8194
B2 = [16376, 16378]       # 总字节 16384 / 16386

if __name__ == '__main__':
    a, b = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    print("default SO_SNDBUF =", a.getsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF),
          " SO_RCVBUF =", a.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF))
    a.close()

    print("== (1) 台阶边界精扫（默认 buf=8192，med of 5 reps × med-of-80）==")
    for N in [8180, 8182, 8184, 8186, 8188, 16374, 16376, 16378, 16380]:
        v = med([med(measure_echo(N, 80)) for _ in range(5)])
        print(f"  payload={N:6d} 总字节={N + 8:6d}  med={v:6.2f} us")

    print("== (2) 台阶随 SO_SNDBUF 移动 ==")
    for buf in [None, 4096, 16384, 65536]:
        line = []
        for N in [8184, 8186, 16376, 16378, 24576, 32768, 40960]:
            line.append(f"{N}:{med(measure_echo(N, 80, buf)):.1f}")
        print(f"  buf={str(buf):6s}  " + "  ".join(line))

    print("== (3) 台内（buf=65536）斜率重拟合：phase_8 slope 被台阶污染 ==")
    pts = [(N, med(measure_echo(N, 80, 65536))) for N in (5120, 8192, 10240, 12288, 16384, 20480, 24576, 32768, 40960)]
    for N, v in pts:
        print(f"  N={N:6d}  T={v:6.2f} us")
    sl, b0, r2 = fit(pts)
    rt = med(measure_echo(1, 300, 65536))
    print(f"  fit: T = {sl:.6f} us/B * N {b0:+.2f}  R2={r2:.4f}  → 单向 ≈ {2 / sl * 1e-3:.2f} Gbps")
    print(f"  RT(1B)={rt:.2f} us  N*={rt / sl:.0f} B  → tx_share@16384 = {(sl * 16384) / (rt + sl * 16384):.2f}")
    d = med(measure_echo(16384, 80, 65536)); h = med(measure_echo(8192, 80, 65536))
    print(f"  buf=65536 下 16384→8192 降幅 = {(1 - h / d) * 100:.1f}%   (phase_8 默认 buf 下测得 38.8–54.4%)")
