"""G_heat_matched vs A1_replica heat (train stream only; no val/test used)."""
import sys, time, json
import numpy as np
sys.path.insert(0, sys.argv[1])
from negloop.world import make_task
from negloop.learners.contrast import A1Replica
from negloop.learners.osc_nulls import GHeatMatched, IFrozen, HNativeCLR

n = int(sys.argv[2]); seeds = [int(s) for s in sys.argv[3].split(',')]
extra = json.loads(sys.argv[4]) if len(sys.argv) > 4 else {}
for task_seed in seeds:
    t = make_task('T1', {}, task_seed)
    row = {'task_seed': task_seed, 'n': n}
    for cls, cfg in ((A1Replica, {}), (GHeatMatched, extra), (IFrozen, {}), (HNativeCLR, {})):
        L = cls(6, dict(cfg), seed=0)
        t0 = time.time()
        for x in t['train_stream'][:n]:
            L.observe(x)
        th = L.thermo()
        p = L.body.params
        row[cls.name] = {'Q': round(th['Q_bath'], 1), 'W_param': round(th['W_param'], 1),
                         'W_clamp': round(th['W_clamp'], 1), 'dU': round(th['dU_total'], 1),
                         'closure_rel': float('%.2e' % th['closure_rel']), 'chains': th['n_chains'],
                         'K_fro': round(float(np.linalg.norm(p['K'])), 3),
                         'L_fro': round(float(np.linalg.norm(p['L'])), 3) if p.get('L') is not None else None,
                         'h_norm': round(float(np.linalg.norm(p['h'])), 3),
                         'wall': round(time.time() - t0, 1)}
    row['Q_ratio_G_over_A1'] = row['G_heat_matched']['Q'] / row['A1_replica']['Q']
    print(json.dumps(row), flush=True)
