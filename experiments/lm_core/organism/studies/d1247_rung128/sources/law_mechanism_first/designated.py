# Passive: the judge's own links() (judge_1214.py, imported read-only, no bytecode written) on saved runs,
# to get the designated right home's u* = (m_R* - m_W*)/2 by cell and checkpoint, plus x_org from u (mixture).
import sys, glob, os, math, json
sys.dont_write_bytecode=True
sys.path.insert(0,'/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d1213_law')
import numpy as np
import judge_1214 as J
from collections import defaultdict
base='/Users/parzival/workspace/foundation-runs/d1215/'
runs=sorted(glob.glob(base+'runs_ks/L*_t?.json'))+sorted(glob.glob(base+'runs64_ks/C64d_*_t?.json'))+sorted(glob.glob(base+'runs64_ks/C64f_13??.json'))
agg=defaultdict(list)
for r in runs:
    name=os.path.basename(r)[:-5]
    cell=name.split('_')[0] if name.startswith('C64') else name.split('_')[0]
    rng=np.random.default_rng(12345)
    for x in J.links(r, rng):
        if x['P'] not in (48,96,120): continue
        agg[(cell,x['P'])].append(x)
keys=['acc','u','u_star','m_R_star','m_W_star','p_R_star','p_W_star','rc_win_star','q_star','C_inf','a_R','x_read','s2','in_use']
print('cell P n '+' '.join(keys))
def m(v):
    v=[a for a in v if isinstance(a,(int,float)) and math.isfinite(a)]
    return np.mean(v) if v else float('nan')
res={}
for k in sorted(agg, key=lambda k:(k[0][0], k[0], k[1])):
    v=agg[k]
    row={kk:m([x.get(kk, float('nan')) for x in v]) for kk in keys}
    res['%s_%d'%k]=row
    print(k[0],k[1],len(v),' '.join('%.4g'%row[kk] for kk in keys))
json.dump(res, open('/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_mechanism_first/designated.json','w'), indent=1)
