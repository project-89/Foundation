# Passive: wear_forecast.forecast (11.225 follow-up, imported read-only, unchanged) on the re-created V16 filler
# sequences at 64 back (check against K6b) and 128 back (prediction), as built and with the wear rate 0 (the lever's model).
import sys, json
sys.dont_write_bytecode=True
sys.path.insert(0,'/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d1225_replay')
import wear_forecast as wf
sys.path.insert(0,'/Users/parzival/workspace/foundation-runs/workers_2026-11-11/law_mechanism_first')
from fillerseq import seq_for
fit=tuple(json.load(open('/Users/parzival/workspace/foundation-runs/d1225/forecast_check.json'))['fit'])
rho=wf.RHO
print('fit', fit)
for D,marks in ((64,[48,96,120]),(128,[48,96,120,160])):
    for seed in (105,106,1301,1302,1303,1304,1305,1306,1307,1308):
        fillers=[10+i for i in seq_for(seed)[:D-1]]
        row=[]
        for lab,r in (('as built',rho),('lever',0.0)):
            wf.RHO=r
            fc,n_end,plays=wf.forecast(fillers,D,marks,fit)
            top=max(n_end.values())
            row.append(f"{lab}: "+' '.join(f"{a}-{b} {f:.4f}" for a,b,f in zip([0]+marks,marks,fc))+f" | busiest n {top:.0f} clean {wf.clean_of(top):.3f}")
        wf.RHO=rho
        print(f'D{D} seed {seed}:  '+'  ||  '.join(row))
