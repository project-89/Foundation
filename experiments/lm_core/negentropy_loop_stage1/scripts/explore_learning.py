"""Scratch exploration of A1 learning on T1 VAL (never test). Prints val info vs samples."""
import sys, time, json
import numpy as np
sys.path.insert(0, '.')
from negloop.world import make_task
from negloop.metrics import info_summary
from negloop.learners import ARMS

def run(arm, cfg, n_obs, checkpoints, seed=0, task_seed=0):
    t = make_task('T1', {}, task_seed)
    cue, mask, tg = t['val']
    L = ARMS[arm](6, cfg, seed)
    res = []
    p0 = L.predict(cue, mask, 16, np.random.default_rng(99))
    res.append((0, info_summary(p0, tg, t['prior'])['bits']))
    t0 = time.time()
    for i in range(n_obs):
        L.observe(t['train_stream'][i])
        if i + 1 in checkpoints:
            pr = L.predict(cue, mask, 16, np.random.default_rng(99))
            s = info_summary(pr, tg, t['prior'])
            res.append((i + 1, round(s['bits'], 4), round(s['se'], 4)))
    th = L.thermo()
    return res, time.time() - t0, th

if __name__ == '__main__':
    arm = sys.argv[1]
    cfg = json.loads(sys.argv[2])
    n = int(sys.argv[3])
    cps = [int(v) for v in sys.argv[4].split(',')]
    res, wall, th = run(arm, cfg, n, cps)
    K = None
    print(arm, cfg, 'wall %.1fs' % wall)
    print('  val info trajectory:', res)
    print('  Q_bath %.1f W_param %.1f W_clamp %.1f closure %.3f' % (th['Q_bath'], th['W_param'], th['W_clamp'], th['closure_residual']))
