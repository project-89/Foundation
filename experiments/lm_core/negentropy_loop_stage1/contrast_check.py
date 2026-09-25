import numpy as np
# 2 visible (v1,v2) + 1 hidden (h) phase oscillators on a grid; E = -sum K_ij cos(dphi); p ∝ exp(-beta E)
G=64; th=np.linspace(0,2*np.pi,G,endpoint=False); beta=1.3
V1,V2,H=np.meshgrid(th,th,th,indexing='ij')
pairs={'v1v2':(V1,V2),'v1h':(V1,H),'v2h':(V2,H)}
rng=np.random.default_rng(0); K={k:rng.normal(0,0.8) for k in pairs}
# world q(v): mixture of two von Mises phase patterns
def vm(x,m,k): return np.exp(k*np.cos(x-m))
q=vm(V1[:,:,0],0.3,2)*vm(V2[:,:,0],1.5,2)+vm(V1[:,:,0],2.8,3)*vm(V2[:,:,0],-1.0,3); q/=q.sum()
def model(K):
    E=-sum(K[k]*np.cos(a-b) for k,(a,b) in pairs.items()); w=np.exp(-beta*(E-E.min())); return w/w.sum()
def KL(K):
    p=model(K).sum(2); return float((q*np.log(q/p)).sum())
p=model(K); cond=p/p.sum(2,keepdims=True)          # p(h|v)
for k,(a,b) in pairs.items():
    c=np.cos(a-b)
    free=(p*c).sum(); clamped=(q[:,:,None]*cond*c).sum()
    Kp=dict(K);Kp[k]+=1e-5;Km=dict(K);Km[k]-=1e-5
    num=(KL(Kp)-KL(Km))/2e-5
    print(f"{k}: dKL/dK numeric={num:+.8f}  -beta*(clamped-free)={-beta*(clamped-free):+.8f}")
