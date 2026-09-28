"""Dev (seed 101): triad organ in isolation (hidden population silenced), supervised EP on T only; G2 held-out."""
import sys, numpy as np, time
D='/Users/parzival/workspace/foundation-thesis/experiments/lm_core/nursery_gate_v0'
sys.path[:0]=[D+'/w1', D]
import organism_w1 as ow
from world1 import make_factor_world
nu=float(sys.argv[1]); eta=float(sys.argv[2]); per=int(sys.argv[3]); rule=sys.argv[4]
w = make_factor_world(101, rule)
body = ow.Body(n_hidden=2, modules=1, mu_h=-5.0, init_ph=0.0)
scope=sys.argv[5] if len(sys.argv)>5 else "all"
lam=float(sys.argv[7]) if len(sys.argv)>7 else 0.0
hetero=len(sys.argv)>8 and sys.argv[8]=='hetero'
org = ow.Organism.grow(body, [101,101], [101,1], triad=True, t_cap=0.5, t_scope=scope)
phys=org.phys
def ev(which, key):
    rng=np.random.default_rng([424242,key]); dyn=np.random.default_rng([424242,2,key]); ok=[]
    for c in w.cues(which):
        n,m=w.present(c,rng,24); got=ow.decode(org.settle(n,m,rng=dyn)[:,ow.L], w.action_codes); ok+=list(got==w.rule[c])
    return np.mean(ok)
rng=np.random.default_rng(5); order=[c for c in w.cues('train') for _ in range(per)]; rng.shuffle(order)
t=time.time()
for i,c in enumerate(order):
    n,m=w.present(c,rng,1); B=4
    cb,mb=np.repeat(n,B,0),np.repeat(m,B,0); tgt=np.repeat(w.action_codes[w.rule[c]][None,:],B,0)
    free,_=ow.langevin(ow.init_state(org.rng,B,org.N),org,org.rng,856,cb,mb)
    seed=int(org.rng.integers(2**63))
    _,s_to=ow.langevin(free,org,np.random.default_rng(seed),856,cb,mb,tgt,+nu,600,64,4)
    _,s_aw=ow.langevin(free,org,np.random.default_rng(seed),856,cb,mb,tgt,-nu,600,64,4)
    dT=(ow.triple_moments(s_to)-ow.triple_moments(s_aw))/(2*nu)
    Tn=org.T+eta*dT
    mag=np.abs(Tn)
    thr = lam if not hetero else lam*np.abs(org.T).mean(axis=1, keepdims=True)   # hetero: shrink scales with the row's mean strength
    Tn=np.where(mag>thr, Tn*(1-thr/np.maximum(mag,1e-300)), 0)   # soft-threshold (L1 prox): pruning
    org.T=ow.project_T(Tn, org.t_cap, org.t_scope)
    if (i+1)%160==0:
        # structure: mean |T| on matched-quarter entries vs others
        q=lambda k: (k%8)//2
        qi=np.repeat(np.arange(4),4)
        match=np.array([[ (ow.IU[p]<8 and ow.JU[p]>=8 and q(ow.IU[p])==q(ow.JU[p])==qi[i]) for p in range(120)] for i in range(16)])
        print(rule,scope,'hetero' if hetero else 'abs','lam',lam,'eta',eta,i+1,'train',round(ev('train',0),3),'heldout',round(ev('test',1),3),
              '|T| match',round(float(np.abs(org.T[match]).mean()),4),'other',round(float(np.abs(org.T[~match]).mean()),4), round(time.time()-t),flush=True)
np.save(sys.argv[6] if len(sys.argv)>6 else '/dev/null', org.T)
