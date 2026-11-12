import json, math, sys
from collections import defaultdict
import statistics as st
base='/Users/parzival/workspace/foundation-runs/d1215/links/'
rows=json.load(open(base+'ladder_rev.json'))+json.load(open(base+'c64_rev.json'))
keys=['acc','s2','x_read','ratio','u','C_inf','C_org','J_min','sigma_m','in_use','u_star','m_R_star','m_W_star','n_W','win_right','q']
g=defaultdict(list)
for r in rows:
    cell=r.get('cell') or ('L%d'%r['D'])
    g[(cell,r['P'])].append(r)
print('available keys:', sorted(rows[0].keys()))
print()
hdr='cell P n '+' '.join(keys)
print(hdr)
def m(v):
    v=[x for x in v if x is not None and isinstance(x,(int,float)) and math.isfinite(x)]
    return st.mean(v) if v else float('nan')
for (cell,P) in sorted(g, key=lambda k:(k[0],k[1])):
    v=g[(cell,P)]
    print(cell,P,len(v),' '.join('%.4g'%m([r.get(k) for r in v]) for k in keys))
