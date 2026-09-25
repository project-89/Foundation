"""VAL-only exploration of the oscillator-family nulls on T1 (task seed 0, learner seed 0,
default cfg, 3000 samples). Not a gate, not a selection. Test split never touched."""
import sys, time, json
import numpy as np
sys.path.insert(0, sys.argv[1])
from negloop.world import make_task
from negloop.metrics import info_summary, paired_info_diff
from negloop.learners import ARMS
from negloop.interventions import spectrum_null_params, timeconstant_null_params

n = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
t = make_task('T1', {}, 0)
cue, mask, tg = t['val']
prior = t['prior']
ceil = info_summary(t['world'].bayes_predict(cue, mask, 16), tg, prior)
print(json.dumps({'val_bayes_ceiling': round(ceil['bits'], 4), 'se': round(ceil['se'], 4)}), flush=True)
res = {}
for name in ('A1_replica', 'C_gaussian_twin', 'H_native_clr', 'G_heat_matched', 'I_frozen', 'I_shuffled'):
    L = ARMS[name](6, {}, seed=0)
    t0 = time.time()
    for x in t['train_stream'][:n]:
        L.observe(x)
    tl = time.time() - t0
    p = L.predict(cue, mask, 16, np.random.default_rng(99))
    s = info_summary(p, tg, prior)
    th = L.thermo()
    res[name] = (L, p)
    row = {'arm': name, 'val_bits': round(s['bits'], 4), 'se': round(s['se'], 4),
           'per_coord': [round(v, 3) for v in s['per_coord']],
           'Q_bath': round(th['Q_bath'], 1), 'W_param': round(th['W_param'], 1), 'W_clamp': round(th['W_clamp'], 1),
           'chains': th['n_chains'], 'closure_rel': float('%.2e' % th['closure_rel']),
           'learn_s': round(tl, 1), 'predict_s': round(time.time() - t0 - tl, 1)}
    for k in ('Q_ratio_to_ref', 'n_pd_projections', 'lambda_min_P_seen', 'lambda_max_P_seen', 'n_samples_learned'):
        if k in th:
            row[k] = th[k]
    if name != 'C_gaussian_twin':
        P = L.body.params
        row['K_fro'] = round(float(np.linalg.norm(P['K'])), 3)
        row['h_norm'] = round(float(np.linalg.norm(P['h'])), 3)
    print(json.dumps(row), flush=True)
A1, pA = res['A1_replica']
for k in range(3):
    pn, info = spectrum_null_params(A1.body.params, np.random.default_rng(100 + k))
    ps = A1.predict_with_params(pn, cue, mask, 16, np.random.default_rng(99))
    s = info_summary(ps, tg, prior); d = paired_info_diff(pA, ps, tg, prior)
    print(json.dumps({'null': 'spectrum', 'draw': k, 'val_bits': round(s['bits'], 4), 'se': round(s['se'], 4),
                      'A1_minus_null': round(d['diff'], 4), 'se_diff': round(d['se'], 4),
                      'spec_err': info['spectrum_max_abs_err_params']}), flush=True)
    pt, tinfo = timeconstant_null_params(A1.body.params, np.random.default_rng(200 + k))
    pq = A1.predict_with_params(pt, cue, mask, 16, np.random.default_rng(99))
    s = info_summary(pq, tg, prior); d = paired_info_diff(pA, pq, tg, prior)
    print(json.dumps({'null': 'timeconstant', 'draw': k, 'val_bits': round(s['bits'], 4), 'se': round(s['se'], 4),
                      'A1_minus_null': round(d['diff'], 4), 'se_diff': round(d['se'], 4),
                      'target_rate': round(tinfo['target_rate'], 4), 'rel_mismatch': float('%.1e' % tinfo['rel_mismatch']),
                      'scale': round(tinfo['scale'], 4), 'min_eig_null': round(tinfo['min_eig_null'], 4)}), flush=True)
