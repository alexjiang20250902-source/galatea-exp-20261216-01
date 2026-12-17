"""汇总表：把 sim.py 的关键指标压成单行 CSV 风格输出（避免 stdout 截断）。"""

import sim

rows = []
for L in (0.05, 0.5, 2.0):
    for pol in ('naive', 'sf', 'per', 'per_sf'):
        r = sim.simulate(pol, L=L)
        rows.append(r)
for b in (0.25, 0.5, 1.0, 2.0, 4.0):
    rows.append(sim.simulate('per_sf', beta=b, L=0.5))
for b in (0.25, 1.0, 4.0):
    rows.append(sim.simulate('per', beta=b, L=0.5))
for lam in (2.0, 20.0, 200.0):
    for pol in ('naive', 'sf', 'per_sf', 'per'):
        rows.append(sim.simulate(pol, lam=lam, L=0.5))

print('policy lam L beta | fetches f/min peak p99_ms max_ms early')
for r in rows:
    print('%s lam=%s L=%s b=%s | f=%d fpm=%s peak=%d p99=%s max=%s early=%d' % (
        r['policy'], r['lam'], r['L_s'], r['beta'], r['fetches'],
        r['fetches_per_min'], r['peak_inflight'], r['p99_ms'], r['max_ms'],
        r['early_triggers']))
