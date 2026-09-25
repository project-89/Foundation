"""POST-HOC, READ-ONLY cross-check for STAGE1_RESULTS.md.

Reads only the frozen per-item npz files (stage1_main, stage1_kv_matched). Runs no learner, imports
nothing from negloop, writes only stage1_report_checks.json next to this script.

Paired statistic (same convention as rules.md):
  d_{s,i} = bits_X - bits_Y (seed s, item i); D = mean_i mean_s d
  SE_item = sd_i(mean_s d) / sqrt(600); SE_seed = sd_s(mean_i d) / sqrt(3)
  SE_comb = sqrt(SE_item^2 + SE_seed^2); z = D / SE_comb
"""
import sys, os, json, glob
sys.dont_write_bytecode = True
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(HERE)
MAIN = {t: glob.glob(os.path.join(RES, 'stage1_main', f'stage1_{t}_*_items.npz'))[0] for t in ('T1', 'T2', 'T3')}
KV = {t: glob.glob(os.path.join(RES, 'stage1_kv_matched', f'stage1_{t}_*_items.npz'))[0] for t in ('T1', 'T2', 'T3')}


def load(task, arm, point=None):
    src = KV[task] if arm == 'F_kv_m456' else MAIN[task]
    a = 'F_kv' if arm == 'F_kv_m456' else arm
    if point is None:
        point = 'Aprime_after_Aprime' if task == 'T2' else 'test'
    z = np.load(src)
    return np.stack([z[f'{a}/seed{s}/{point}'].astype(np.float64) for s in range(3)])  # (3, 600)


def paired(x, y):
    d = x - y
    di = d.mean(0)
    ds = d.mean(1)
    D = float(di.mean())
    se_i = float(di.std(ddof=1) / np.sqrt(di.size))
    se_s = float(ds.std(ddof=1) / np.sqrt(ds.size))
    se_c = float(np.hypot(se_i, se_s))
    return dict(D=round(D, 4), se_item=round(se_i, 4), se_seed=round(se_s, 4), se_comb=round(se_c, 4),
                z=round(D / se_c, 2), per_seed=[round(float(v), 3) for v in ds])


out = {'sources': {'main': MAIN, 'kv_matched': KV}}
A1 = 'A1_replica'

out['headline_means'] = {}
for t in ('T1', 'T2', 'T3'):
    arms = ['A1_replica', 'A1_onebody', 'B_precise', 'C_gaussian_twin', 'D_backprop', 'E_reservoir_pos',
            'E_reservoir_signed', 'F_kv', 'F_kv_m456', 'G_heat_matched', 'H_native_clr', 'I_frozen', 'I_shuffled']
    out['headline_means'][t] = {a: round(float(load(t, a).mean()), 4) for a in arms}

out['rule5_A1_minus_G'] = {t: paired(load(t, A1), load(t, 'G_heat_matched')) for t in ('T1', 'T2', 'T3')}
out['rule2_A1_minus_C'] = {t: paired(load(t, A1), load(t, 'C_gaussian_twin')) for t in ('T1', 'T2', 'T3')}
out['rule3_B_minus_A1'] = {t: paired(load(t, 'B_precise'), load(t, A1)) for t in ('T1', 'T2', 'T3')}
out['rule4_A1_minus_X'] = {
    t: {x: paired(load(t, A1), load(t, x)) for x in
        ('D_backprop', 'E_reservoir_signed', 'E_reservoir_pos', 'F_kv', 'F_kv_m456')}
    for t in ('T1', 'T2', 'T3')}
out['rule7_H'] = {t: dict(mean=round(float(load(t, 'H_native_clr').mean()), 4),
                          per_seed=[round(float(v), 3) for v in load(t, 'H_native_clr').mean(1)])
                  for t in ('T1', 'T2', 'T3')}


def forgetting(arm):
    return load('T2', arm, 'A_after_A') - load('T2', arm, 'A_after_B')


out['rule6_forgetting'] = {a: round(float(forgetting(a).mean()), 4)
                           for a in ('A1_replica', 'A1_onebody', 'B_precise', 'C_gaussian_twin', 'D_backprop',
                                     'E_reservoir_pos', 'E_reservoir_signed', 'F_kv', 'F_kv_m456')}
out['rule6_forgetting_minus_D'] = {a: paired(forgetting(a), forgetting('D_backprop'))
                                   for a in ('A1_replica', 'A1_onebody')}
out['T2_A_after_A'] = {a: round(float(load('T2', a, 'A_after_A').mean()), 4)
                       for a in ('A1_replica', 'A1_onebody', 'D_backprop')}
out['T2_A_after_B'] = {a: round(float(load('T2', a, 'A_after_B').mean()), 4)
                       for a in ('A1_replica', 'A1_onebody', 'D_backprop', 'F_kv', 'F_kv_m456')}
out['onebody_vs_replica'] = {t: paired(load(t, A1), load(t, 'A1_onebody')) for t in ('T1', 'T2', 'T3')}
# context only (not a preregistered rule): the precise estimator of the periodic model against the twin
out['context_B_minus_C'] = {t: paired(load(t, 'B_precise'), load(t, 'C_gaussian_twin')) for t in ('T1', 'T2', 'T3')}

with open(os.path.join(HERE, 'stage1_report_checks.json'), 'w') as fh:
    json.dump(out, fh, indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'sources'}, indent=1))
