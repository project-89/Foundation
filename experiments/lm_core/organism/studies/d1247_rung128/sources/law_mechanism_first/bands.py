# Passive: per-band decomposition of the between-context share s2 on SAVED evaluation readings,
# plus distinct filler cues and filler homes from the saved presentation trace. No organism is run.
import numpy as np, glob, os, json
from collections import defaultdict
R=128
base='/Users/parzival/workspace/foundation-runs/d1215/'
runs=sorted(glob.glob(base+'runs_ks/L*_t?.json'))+sorted(glob.glob(base+'runs64_ks/C64*_t?.json')+glob.glob(base+'runs64_ks/C64f_13??.json'))
def split(X, ctx):
    mu=X.mean(axis=0)
    tot=float(np.mean(np.sum(X**2,axis=1)))
    btw=np.zeros(X.shape[1])
    for c in np.unique(ctx):
        btw+=np.mean(ctx==c)*(X[ctx==c].mean(axis=0)-mu)**2
    return btw, tot
out=defaultdict(list)
info={}
for r in runs:
    name=os.path.basename(r)[:-5]
    law=json.load(open(r+'.law.json')); D=int(law['depth'])
    d=np.load(r+'.trace.npz')
    pres=d['pres']
    t0=pres[pres[:,0]==0]
    fill=t0[(t0[:,1]>0)&(t0[:,1]<D)]
    nd=len(np.unique(fill[:,2]))
    # filler homes: distinct winners of filler presentations over the whole run
    fp=pres[(pres[:,1]>0)&(pres[:,1]<D)]
    fh=len(np.unique(fp[:,3]))
    cell=name.split('_')[0] if name.startswith('C64') else 'L%d'%D
    info[name]=(cell,D,nd,fh)
    for P in (48,96):
        k=f'ck{P}_reading'
        if k not in d.files: continue
        X=d[k].astype(float); rows=d[f'ck{P}_rows']; ctx=rows[:,0]
        btw,tot=split(X,ctx)
        pw=np.array([np.mean(np.sum(X[:,b*R:(b+1)*R]**2,axis=1)) for b in range(6)])/tot
        sb=np.array([btw[b*R:(b+1)*R].sum() for b in range(6)])/tot
        out[(cell,P)].append((pw,sb,nd,fh))
print('distinct filler cues in the window (trial 0) and filler homes (distinct winners at filler positions), by run:')
for n,(c,D,nd,fh) in sorted(info.items()):
    print(f'  {n:14s} D{D:3d} distinct {nd:2d} filler-homes {fh:3d}')
print()
print('cell P | band power share w_b (b=0..5) | between-context share by band (sums to s2) | s2')
for key in sorted(out, key=lambda k:(k[0][0], int(k[0][1:]) if k[0][0]=="L" else 99, k[1])):
    v=out[key]
    pw=np.mean([x[0] for x in v],axis=0); sb=np.mean([x[1] for x in v],axis=0)
    print(key[0],key[1],'|',' '.join('%.3f'%x for x in pw),'|',' '.join('%.4f'%x for x in sb),'| %.4f'%sb.sum(),
          ' within-band share b4 %.3f b5 %.3f'%(sb[4]/pw[4], sb[5]/pw[5]))
