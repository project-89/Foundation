import sys, numpy as np
sys.path[:0]=['.','w1']
from world1 import *
from baselines_w1 import KVReward, ReservoirReward
def ev(l, w, which, reps=24, seed=424242):
    rng=np.random.default_rng([seed,1]); ok=[]
    for c in w.cues(which):
        n,m=w.present(c,rng,reps); got=l.respond(None,c,n,m,w,rng=np.random.default_rng([seed,2,c])); ok+=list(got==w.rule[c])
    return np.mean(ok)
def train(l,w,which,per,rng):
    order=[c for c in w.cues(which) for _ in range(per)]; rng.shuffle(order)
    for c in order:
        n,m=w.present(c,rng,1); l.episode(None,c,n,m,w,lambda a,c=c: w.reward(c,a))
for seed in (101,102):
    for name,mk in (("kv",lambda s: KVReward(77,seed=s)),("res",lambda s: ReservoirReward(seed=s))):
        w=make_bandit_world(seed,n_a=6); l=mk(seed); rng=np.random.default_rng([seed,7])
        train(l,w,"A",96,rng); a=ev(l,w,"A"); train(l,w,"B",96,rng); print(seed,name,"bandit A",round(a,2),"B",round(ev(l,w,"B"),2),"A|B",round(ev(l,w,"A"),2))
        for size in (12,24):
            w=make_bandit_world(seed,n_a=size); l=mk(seed); train(l,w,"A",96,np.random.default_rng([seed,7])); print("   ladder",size,round(ev(l,w,"A"),2))
        for g in ("G1","G2"):
            w=make_factor_world(seed,g); l=mk(seed); train(l,w,"train",96,np.random.default_rng([seed,7]))
            print("   ",g,"train",round(ev(l,w,"train"),2),"heldout",round(ev(l,w,"test"),2))
