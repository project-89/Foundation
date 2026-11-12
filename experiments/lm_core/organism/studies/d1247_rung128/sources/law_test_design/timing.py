import json, glob, os, re, sys
from collections import defaultdict
agg=defaultdict(list)
for d in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(d,'*.json.law.json'))):
        L=json.load(open(f))
        name=os.path.basename(f).replace('.json.law.json','')
        cps=L['checkpoints']
        log=f.replace('.json.law.json','.log')
        cert=None
        if os.path.exists(log):
            txt=open(log).read()
            m=re.search(r'cert: .*\((\d+)s\)',txt); cert=int(m.group(1)) if m else None
        prevE=0; prevP=0; tr_rates=[]; cp_s=[]
        for c in cps:
            s=c.get('seconds') or 0
            E=c['elapsed_run']
            if c.get('seconds') is not None:
                tr=E-prevE-s
                tr_rates.append((c['P']-prevP, tr))
                cp_s.append(s)
            else:
                last=(c['P']-prevP, E-prevE)  # training + final eval
            prevE=E; prevP=c['P']
        dP=sum(a for a,b in tr_rates); dT=sum(b for a,b in tr_rates)
        rate=dT/dP if dP else float('nan')
        cpm=sum(cp_s)/len(cp_s) if cp_s else float('nan')
        # final segment: training (last[0]*rate) + final eval
        fin_eval=last[1]-last[0]*rate
        total=cps[-1]['elapsed_run']+(cert or 0)
        acc=[round(c['eval']['target'],3) for c in cps]
        print(f"{name:14s} D{L['depth']:3d} P{L['per_combo']:4d} train_s/P {rate:6.1f} cp_eval_s {cpm:6.0f} final_eval_s~{fin_eval:6.0f} cert_s {cert} total_h {total/3600:5.2f} acc {acc}")
        agg[(os.path.basename(d),L['depth'],L['per_combo'])].append((rate,cpm,total/3600))
print()
for k,v in agg.items():
    n=len(v)
    print(k, 'n',n,'train_s/P mean',round(sum(x[0] for x in v)/n,1),'cp_eval_s mean',round(sum(x[1] for x in v)/n),'total_h mean',round(sum(x[2] for x in v)/n,2))
