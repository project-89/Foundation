import sys, numpy as np
D='/Users/parzival/workspace/foundation-thesis/experiments/lm_core/nursery_gate_v0'
sys.path[:0]=[D+'/w1', D]
import organism_w1 as ow
from world1 import make_factor_world
noisy = sys.argv[1]=='noisy'; eta=float(sys.argv[2])
w = make_factor_world(101, 'G2')
body = ow.Body(n_hidden=2, modules=1, mu_h=-5.0, init_ph=0.0)
org = ow.Organism.grow(body, [101,101], [101,1], triad=True)
qi=np.repeat(np.arange(4),4); q=lambda k:(k%8)//2
match=np.array([[ (ow.IU[p]<8 and ow.JU[p]>=8 and q(ow.IU[p])==q(ow.JU[p])==qi[i]) for p in range(120)] for i in range(16)])
c0=w.cues('train')[0]; th0=w.cue_codes[c0]; code0=w.action_codes[w.rule[c0]]
ideal=np.exp(1j*(code0[:,None]-th0[ow.IU][None,:]-th0[ow.JU][None,:]))   # combo-independent on matched entries
rng=np.random.default_rng(5); nu=1.0
for ep in range(1,81):
    c=int(rng.choice(w.cues('train')))
    if noisy: n,m=w.present(c,rng,1)
    else: n,m=w.cue_codes[c][None,:],np.ones((1,16),bool)
    B=4; cb,mb=np.repeat(n,B,0),np.repeat(m,B,0); code=w.action_codes[w.rule[c]]; tgt=np.repeat(code[None,:],B,0)
    free,_=ow.langevin(ow.init_state(org.rng,B,org.N),org,org.rng,856,cb,mb)
    seed=int(org.rng.integers(2**63))
    _,s_to=ow.langevin(free,org,np.random.default_rng(seed),856,cb,mb,tgt,+nu,600,64,4)
    _,s_aw=ow.langevin(free,org,np.random.default_rng(seed),856,cb,mb,tgt,-nu,600,64,4)
    dT=(ow.triple_moments(s_to)-ow.triple_moments(s_aw))/(2*nu)
    org.T=ow.project_T(org.T+eta*dT, org.t_cap)
    if ep%10==0:
        Tm=org.T[match]; al=np.real(np.sum(Tm*np.conj(ideal[match])))/(np.abs(Tm).sum()+1e-12)
        d_al=np.real(np.sum(dT[match]*np.conj(ideal[match])))/(np.abs(dT[match]).sum()+1e-12)
        got=ow.decode(org.settle(w.cue_codes[c][None,:],np.ones((1,16),bool),reps=8,rng=np.random.default_rng(1))[:,ow.L],w.action_codes)
        print(sys.argv[1],'eta',eta,ep,'T align',round(al,3),'dT align',round(d_al,3),'|T|m',round(float(np.abs(Tm).mean()),3),'other',round(float(np.abs(org.T[~match]).mean()),3),'Lamp',round(float(np.abs(free[:,ow.L]).mean()),2),'pred',got,'truth',w.rule[c],flush=True)
