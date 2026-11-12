# The hand-off model with the crowding constant DERIVED from the world (no fit), then with one fitted constant.
# Band b: r_b = 1/(2*3^b) (organism's bands; AdaptationHorizon effective e-fold 2*3^b), own slow average at r_b/3.
# Fresh deviation of the context strike read D back (n = D-1 onsets): exact AdaptationHorizon recursion,
#   d_{n+1} = (1-a) d_n - (1-rho) x_n, x_n = rho^n, d_0 = 1, a = r/3, rho = e^{-r}  (iterated exactly here).
# Floor: the reading is 0 where d_n < phi (phi = 1/6: a strike of six floors, AdaptationHorizon's receipt).
# Crowding: each of the K-1 other context homes was struck in earlier trials k = 1, 2, ... with chance p = 1/K each,
#   (k (D+1) + D - 1) onsets before the read: excess variance p(1-p) rho^{2(D-1)} y^2/(1-y^2), y = rho^{D+1}.
#   (Bernoulli strike train; exact second moment.)  V = (K-1) p (1-p) rho^{2(D-1)} y^2/(1-y^2).
# Between-context power of the band (per unit band power): (1-p) G / (G + V + F); bands carry equal power (1/6 each,
# measured 0.14-0.18 in bands.out). F = other power above the floor in the band (fillers, targets), 0 or fitted.
import numpy as np
from scipy.optimize import least_squares
K=8; p=1.0/K
r=np.array([1/(2*3**b) for b in range(6)])
def dev(rb, n):
    a=rb/3; rho=np.exp(-rb); d=1.0; x=1.0
    for _ in range(n):
        d=(1-a)*d-(1-rho)*x; x=rho*x
    return d
def band(b, D, F, phi=1/6, cv=None):
    rb=r[b]; n=D-1; rho=np.exp(-rb); y=rho**(D+1)
    d=dev(rb,n)
    G=d*d if d>phi else 0.0
    V=(K-1)*p*(1-p)*rho**(2*(D-1))*y*y/(1-y*y) if cv is None else cv*rho**(2*(D-1))*y*y/(1-y*y)
    if G==0: return 0.0
    return (1-p)*G/(G+V+F)/6
meas={96:{16:[0.0202,0.0423,0.0179,0.0063],24:[0.0007,0.0384,0.0262,0.0093],32:[0.0005,0.0303,0.0336,0.0127],
          '64d':[0.0002,0.0005,0.0426,0.0239],'64f':[0.0003,0.0004,0.0364,0.0260]},
      48:{16:[0.0226,0.0507,0.0224,0.0074],24:[0.0008,0.0426,0.0322,0.0113],32:[0.0005,0.0319,0.0401,0.0155],
          '64d':[0.0002,0.0004,0.0489,0.0307],'64f':[0.0003,0.0005,0.0413,0.0337]}}
B=[2,3,4,5]
def table(P, F, cv=None, label=''):
    m=meas[P]
    print(f'P{P} {label}: F={F:.4g}' + ('' if cv is None else f' cv={cv:.4g}'))
    for D in (16,24,32,48,64,96,128,192,256,384):
        pr=[band(b,D,F,cv=cv) for b in B]
        s='  D%3d model b2..b5 '%D+' '.join('%.4f'%x for x in pr)+' s2 %.4f'%sum(pr)
        if D in m: s+=' | meas '+' '.join('%.4f'%x for x in m[D])+' s2 %.4f'%sum(m[D])
        if D==64: s+=' | meas dev s2 %.4f, fresh s2 %.4f'%(sum(m['64d']),sum(m['64f']))
        print(s)
for P in (48,96):
    table(P,0.0,label='ZERO fitted constants (crowding from K=8, floor 1/6)')
    m=meas[P]
    def res(q):
        return np.array([band(b,D,q[0])-m[D][i] for D in (16,24,32) for i,b in enumerate(B)])
    s=least_squares(res,[0.5],bounds=([0],[100]))
    table(P,s.x[0],label='F fitted on 16-32 only')
    def res2(q):
        return np.array([band(b,D,q[0],cv=q[1])-m[D][i] for D in (16,24,32) for i,b in enumerate(B)])
    s2=least_squares(res2,[0.5,0.38],bounds=([0,0],[100,100]))
    table(P,s2.x[0],cv=s2.x[1],label='F and crowding constant both fitted on 16-32 (derived cv = 7/64*7 = %.4f)'%((K-1)*p*(1-p)))
