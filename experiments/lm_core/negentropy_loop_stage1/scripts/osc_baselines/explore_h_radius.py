"""VAL-only: H_native_clr at the CLR radii of its hp grid (T1 seed 0, learner seed 0, 3000 samples).
Also reports how much coherence H stores: mean clamped-window visible-bond |<cos>| vs |K|. Not a gate."""
import sys, time, json
import numpy as np
sys.path.insert(0, sys.argv[1])
from negloop.world import make_task
from negloop.metrics import info_summary
from negloop.learners.osc_nulls import HNativeCLR

t = make_task('T1', {}, 0)
cue, mask, tg = t['val']
for r in (4.6, 6.92, 13.84):
    L = HNativeCLR(6, {'lam': 1.0 / r}, seed=0)
    t0 = time.time()
    for x in t['train_stream']:
        L.observe(x)
    tl = time.time() - t0
    p = L.predict(cue, mask, 16, np.random.default_rng(99))
    s = info_summary(p, tg, t['prior'])
    th = L.thermo()
    P = L.body.params
    iu = np.triu_indices(L.N, 1)
    C = L.last_grad
    print(json.dumps({'r': r, 'lam': round(1 / r, 4), 'val_bits': round(s['bits'], 4), 'se': round(s['se'], 4),
                      'Q_bath': round(th['Q_bath'], 1), 'chains': th['n_chains'], 'closure_rel': float('%.2e' % th['closure_rel']),
                      'K_fro': round(float(np.linalg.norm(P['K'])), 3), 'L_fro': round(float(np.linalg.norm(P['L'])), 3),
                      'max_abs_KL': round(float(max(np.abs(P['K']).max(), np.abs(P['L']).max())), 3),
                      'frac_bonds_abs_gt_0.05': round(float(np.mean(np.abs(np.concatenate([P['K'][iu], P['L'][iu]])) > 0.05)), 3),
                      'last_clamped_coh_abs_mean': round(float(np.mean(np.abs(C[iu]))), 3),
                      'learn_s': round(tl, 1)}), flush=True)
