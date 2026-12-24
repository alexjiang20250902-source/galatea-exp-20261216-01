"""分层推理：同步轮数-带宽账本 (可重跑计算脚本)
用法: hand.run_sandbox(rel_path='self_projects/layer_split_sync_rounds/ledger_calc.py')
纯 Python 计算，无 IO。参数为公开常识级设定，非论文实测。
"""

D = 8192      # 隐藏维
B_BYTES = 2   # bf16
RTT = 30.0    # ms
BW = 100.0    # Mbps
COMP = 2.0    # ms per stage


def ledger(d=D, b=B_BYTES, k=8, rtt=RTT, bw=BW, comp=COMP, inflight=1):
    payload = d * b
    tx = payload * 8 / (bw * 1e6) * 1000.0 if bw > 0 else float('inf')
    t_hop = rtt + tx
    t_tok = k * (t_hop + comp)
    return {
        'k': k, 'payload_B': payload, 'tx_ms': round(tx, 3), 't_hop_ms': round(t_hop, 3),
        'T_token_ms': round(t_tok, 2), 'tps_single': round(1000.0 / t_tok, 2),
        'tps_inflight': round(inflight * 1000.0 / t_tok, 2),
        'bytes_per_token': k * payload,
        'bw_ceiling_tps': round(bw * 1e6 / 8.0 / (k * payload), 3),
    }


def crossover_bw_mbps(d=D, b=B_BYTES, rtt=RTT):
    """tx == RTT 时的带宽; 低于它带宽主导, 高于它轮数(RTT)主导"""
    return d * b * 8 / (rtt / 1000.0) / 1e6


if __name__ == '__main__':
    print('crossover B* (tx==RTT) =', round(crossover_bw_mbps(), 3), 'Mbps')
    print('--- k sweep (d=%d, b=%sB, RTT=%sms, B=%sMbps, comp=%sms)' % (D, B_BYTES, RTT, BW, COMP))
    for k in (1, 2, 4, 8, 16, 32):
        print(ledger(k=k))
    print('--- 4bit (b=0.5)')
    for k in (1, 4, 16):
        print(ledger(k=k, b=0.5))
    print('--- inflight sweep (k=8)')
    for m in (1, 2, 4, 8, 16):
        print(ledger(k=8, inflight=m))
