"""G_heat_matched (heat and norm modes) vs A1_replica cumulative heat along the T1 train stream.
Train stream only; no val/test used. Prints Q ratio at checkpoints."""
import sys, time, json
import numpy as np
sys.path.insert(0, sys.argv[1])
from negloop.world import make_task
from negloop.learners.contrast import A1Replica
from negloop.learners.osc_nulls import GHeatMatched

n = int(sys.argv[2]); seeds = [int(s) for s in sys.argv[3].split(',')]
gains = [float(g) for g in sys.argv[4].split(',')] if len(sys.argv) > 4 else [0.05]
cps = [c for c in (50, 100, 300, 1000, 2000, 3000) if c <= n]
for task_seed in seeds:
    t = make_task('T1', {}, task_seed)
    a1 = A1Replica(6, {}, seed=0)
    t0 = time.time()
    qa = []
    for x in t['train_stream'][:n]:
        a1.observe(x); qa.append(a1.ledger.Q_bath)
    qa = np.array(qa)
    print(json.dumps({'task_seed': task_seed, 'arm': 'A1_replica', 'Q_at': {c: round(qa[c-1], 1) for c in cps}, 'wall': round(time.time()-t0, 1)}), flush=True)
    runs = [('norm', {'match': 'norm'})] + [('heat_g%s' % g, {'match': 'heat', 'heat_gain': g, 'heat_ref': qa}) for g in gains]
    for lab, cfg in runs:
        G = GHeatMatched(6, cfg, seed=0)
        t0 = time.time(); qg = []
        for x in t['train_stream'][:n]:
            G.observe(x); qg.append(G.ledger.Q_bath)
        qg = np.array(qg); th = G.thermo(); p = G.body.params
        rat = qg / qa
        print(json.dumps({'task_seed': task_seed, 'arm': 'G_' + lab,
                          'ratio_at': {c: round(float(rat[c-1]), 3) for c in cps},
                          'max_abs_dev_after_100': round(float(np.max(np.abs(rat[99:] - 1))), 3) if n > 100 else None,
                          'W_param': round(th['W_param'], 1), 'W_clamp': round(th['W_clamp'], 1),
                          'closure_rel': float('%.2e' % th['closure_rel']),
                          'log_scale_total': round(th.get('log_scale_total', 0.0), 3),
                          'log_scale_range': [round(v, 3) for v in th.get('log_scale_range', [0, 0])],
                          'K_fro': round(float(np.linalg.norm(p['K'])), 3), 'h_norm': round(float(np.linalg.norm(p['h'])), 3),
                          'wall': round(time.time()-t0, 1)}), flush=True)
