"""Measure A1_replica trained parameter scales on T1 (train stream only; no val/test used).
Used to set I_frozen's default frozen scale. Seeds: task 0..2, learner 0."""
import sys, time, json
import numpy as np
sys.path.insert(0, sys.argv[1])
from negloop.world import make_task
from negloop.learners.contrast import A1Replica

out = []
for task_seed in (0, 1, 2):
    t = make_task('T1', {}, task_seed)
    L = A1Replica(6, {}, seed=0)
    t0 = time.time()
    for i, x in enumerate(t['train_stream']):
        L.observe(x)
    p = L.body.params
    N = p['K'].shape[0]
    iu = np.triu_indices(N, 1)
    rec = {
        'task_seed': task_seed, 'wall_s': round(time.time() - t0, 1),
        'K_rms_offdiag': float(np.sqrt(np.mean(p['K'][iu] ** 2))),
        'L_rms_offdiag': float(np.sqrt(np.mean(p['L'][iu] ** 2))),
        'KL_rms_offdiag': float(np.sqrt(np.mean(np.concatenate([p['K'][iu], p['L'][iu]]) ** 2))),
        'h_rms_abs': float(np.sqrt(np.mean(np.abs(p['h']) ** 2))),
        'K_fro': float(np.linalg.norm(p['K'])), 'L_fro': float(np.linalg.norm(p['L'])),
        'h_norm': float(np.linalg.norm(p['h'])),
        'M_eig_max': float(np.max(np.abs(np.linalg.eigvalsh(p['K'] - 1j * p['L'])))),
        'Q_bath': L.thermo()['Q_bath'],
        'vis_KL_rms': float(np.sqrt(np.mean(np.concatenate([p['K'][:6, :6][np.triu_indices(6, 1)], p['L'][:6, :6][np.triu_indices(6, 1)]]) ** 2))),
    }
    print(json.dumps(rec), flush=True)
    out.append(rec)
