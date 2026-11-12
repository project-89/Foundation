# Passive: in each band, the context home's own coordinate power at the target onset (rows[:,2] = context home),
# against the band's total power, on saved evaluation readings. No organism is run.
import numpy as np, glob, os, json
from collections import defaultdict
R=128; base='/Users/parzival/workspace/foundation-runs/d1215/'
runs=sorted(glob.glob(base+'runs_ks/L*_t?.json'))+sorted(glob.glob(base+'runs64_ks/C64d_*_t?.json'))+sorted(glob.glob(base+'runs64_ks/C64f_13??.json'))
agg=defaultdict(list)
for r in runs:
    name=os.path.basename(r)[:-5]; D=json.load(open(r+'.law.json'))['depth']
    cell=name.split('_')[0]
    d=np.load(r+'.trace.npz')
    for P in (48,96):
        k=f'ck{P}_reading'
        if k not in d.files: continue
        X=d[k].astype(float); rows=d[f'ck{P}_rows']; ch=rows[:,2]
        ok=(ch>=0)&(ch<R)
        tot=np.mean(np.sum(X**2,axis=1))
        ctxp=[]; bandp=[]; nz=[]
        for b in range(6):
            blk=X[:,b*R:(b+1)*R]
            ctxp.append(np.mean(blk[ok, :][np.arange(ok.sum()), ch[ok]]**2)/tot)
            bandp.append(np.mean(np.sum(blk**2,axis=1))/tot)
            nz.append(np.mean(np.sum(blk!=0,axis=1)))
        agg[(cell,P)].append((np.array(ctxp),np.array(bandp),np.array(nz)))
print('cell P | context home coordinate power / total, by band 0..5 | nonzero coords per band (above floor) 0..5')
for key in sorted(agg, key=lambda k:(k[0][0], int(k[0][1:]) if k[0][0]=='L' else 99, k[1])):
    v=agg[key]; c=np.mean([x[0] for x in v],axis=0); nz=np.mean([x[2] for x in v],axis=0)
    print(key[0],key[1],'|',' '.join('%.4f'%x for x in c),'| sum %.4f'%c.sum(),'|',' '.join('%.1f'%x for x in nz))
