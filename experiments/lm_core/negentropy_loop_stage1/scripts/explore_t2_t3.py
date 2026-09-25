"""Val-only end-to-end check of A1_replica on T2 (continual) and T3 (composition). No test data."""
import sys, time
import numpy as np
sys.path.insert(0, '.')
from negloop.world import make_task
from negloop.metrics import info_summary
from negloop.learners import ARMS
from negloop.api import ledger_delta

def maxabs(p):
    return max(float(np.max(np.abs(v))) for v in p.values() if v is not None)

t = make_task('T2', {}, 0)
L = ARMS['A1_replica'](6, {}, 0)
snap = [L.thermo()]
i = 0
t0 = time.time()
for ep in t['eval_points']:
    while i < ep['after_n']:
        L.observe(t['train_stream'][i]); i += 1
    cue, mask, tg = t['val_sets'][ep['world']]
    s = info_summary(L.predict(cue, mask, 16, np.random.default_rng(9)), tg, t['priors'][ep['world']])
    b = info_summary(t['worlds'][ep['world']].bayes_predict(cue, mask, 16), tg, t['priors'][ep['world']])
    print(f"T2 {ep['label']:22s} (after {ep['after_n']}): val info {s['bits']:+.4f} +/- {s['se']:.4f}  (Bayes {b['bits']:.4f})")
for seg in t['segments']:
    pass
th = L.thermo()
print(f"T2 ledger total: Q={th['Q_bath']:.0f} closure_rel={th['closure_rel']:.1e}  max|param|={maxabs(L.body.params):.2f}  [{time.time()-t0:.0f}s]")

t = make_task('T3', {}, 0)
L = ARMS['A1_replica'](6, {}, 0)
t0 = time.time()
for x in t['train_stream']: L.observe(x)
for key, world in (('val', 'train'), ('val_heldout', 'heldout')):
    cue, mask, tg = t[key]
    s = info_summary(L.predict(cue, mask, 16, np.random.default_rng(9)), tg, t['prior'])
    bf = info_summary(t['worlds']['factorized'].bayes_predict(cue, mask, 16), tg, t['prior'])
    bw = info_summary(t['worlds'][world].bayes_predict(cue, mask, 16), tg, t['prior'])
    print(f"T3 {key:12s}: A1_replica {s['bits']:+.4f} +/- {s['se']:.4f} | factorised Bayes {bf['bits']:.4f} | generating-world Bayes {bw['bits']:.4f}")
print(f"T3 max|param|={maxabs(L.body.params):.2f} [{time.time()-t0:.0f}s]")
