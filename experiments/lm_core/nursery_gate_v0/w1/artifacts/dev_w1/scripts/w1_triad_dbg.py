import sys, numpy as np
D='/Users/parzival/workspace/foundation-thesis/experiments/lm_core/nursery_gate_v0'
sys.path[:0]=[D+'/w1', D]
import organism_w1 as ow
from world1 import make_factor_world
w = make_factor_world(101, 'G2')
body = ow.Body(n_hidden=2, modules=1, mu_h=-5.0, init_ph=0.0)
org = ow.Organism.grow(body, [101,101], [101,1], triad=True)
qi=np.repeat(np.arange(4),4); q=lambda k:(k%8)//2
match=np.array([[ (ow.IU[p]<8 and ow.JU[p]>=8 and q(ow.IU[p])==q(ow.JU[p])==qi[i]) for p in range(120)] for i in range(16)])
for nu in (1.0, 4.0):
  for c in w.cues('train')[:3]:
    n=w.cue_codes[c][None,:]; m=np.ones((1,16),bool); B=4
    cb,mb=np.repeat(n,B,0),np.repeat(m,B,0); code=w.action_codes[w.rule[c]]; tgt=np.repeat(code[None,:],B,0)
    free,_=ow.langevin(ow.init_state(org.rng,B,org.N),org,org.rng,856,cb,mb)
    seed=int(org.rng.integers(2**63))
    _,s_to=ow.langevin(free,org,np.random.default_rng(seed),856,cb,mb,tgt,+nu,600,64,4)
    _,s_aw=ow.langevin(free,org,np.random.default_rng(seed),856,cb,mb,tgt,-nu,600,64,4)
    dT=(ow.triple_moments(s_to)-ow.triple_moments(s_aw))/(2*nu)
    th=n[0]
    ideal=np.exp(1j*(code[:,None]-th[ow.IU][None,:]-th[ow.JU][None,:]))
    # alignment of dT with ideal on matched entries
    al = np.real(np.sum(dT[match]*np.conj(ideal[match])))/ (np.abs(dT[match]).sum()+1e-12)
    # L phase response to nudge
    mL_to=np.mean(s_to[:,:,ow.L].reshape(-1,16),axis=0); mL_aw=np.mean(s_aw[:,:,ow.L].reshape(-1,16),axis=0)
    r_to=np.abs(np.mean(np.exp(1j*(np.angle(mL_to)-code)))); 
    print('nu',nu,'cue',c,'align(matched)',round(al,3),'|dT|',round(float(np.abs(dT).mean()),4),'Lresp +',np.round(np.abs(mL_to).mean(),3),'-',np.round(np.abs(mL_aw).mean(),3),
          'P amp',round(float(np.abs(free[:,ow.P]).mean()),2),'P phase err',round(float(np.abs(np.angle(np.mean(free[:,ow.P]*np.exp(-1j*th),axis=0))).mean()),3))
