# The hand-off model on an extended band ladder (b = 0..9): is S(D) log-periodic (flat on average) when there is
# always a slower band? F as fitted on 16-32 (handoff2.out, P96: 0.6676; P48: 0.4909); crowding constant derived.
import numpy as np
K=8; p=1/K
def dev(rb,n):
    a=rb/3; rho=np.exp(-rb); d=1.0; x=1.0
    for _ in range(n): d=(1-a)*d-(1-rho)*x; x=rho*x
    return d
def S(D,F,B,phi=1/6):
    tot=0.0
    for b in range(B):
        rb=1/(2*3**b); rho=np.exp(-rb); y=rho**(D+1); d=dev(rb,D-1)
        if d<=phi: continue
        G=d*d; V=(K-1)*p*(1-p)*rho**(2*(D-1))*y*y/(1-y*y)
        tot+=G/(G+V+F)
    return tot
for F in (0.4909,0.6676):
    print(f'F={F}')
    for D in (16,24,32,48,64,96,128,192,256,384,512,768,1024,1536,2048):
        s6=S(D,F,6); s10=S(D,F,10)
        print(f'  D{D:5d}  S, 6 bands {s6:.3f}   S, 10 bands {s10:.3f}   s2(6 bands) {(1-p)*s6/6:.4f}  s2(10 bands) {(1-p)*s10/10:.4f}')
