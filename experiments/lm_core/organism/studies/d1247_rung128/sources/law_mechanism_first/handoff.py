# Closed-form band hand-off model of the reading's between-context share, fitted on the 16-32 ladder's per-band
# shares (bands.out, P96 and P48) and used to PREDICT the 64-back per-band shares (out of sample), then 128 and 256.
# Model, per band b (rate r_b = 1/(2*3^b), own slow average at r_b/3, AdaptationHorizon):
#   fresh deviation of the context strike read D back: g(z) = 1.5 e^{-z} - 0.5 e^{-z/3},  z = r_b (D - 1)
#   (closed form of AdaptationHorizon's recursion at alpha = r/3, rho = e^{-r}, small r)
#   below the floor the reading is 0: G = g^2 if g > phi else 0
#   crowding by the other context homes' re-strikes (Poisson train, 1/(K(D+1)) per presentation, decay r_b):
#   variance ~ 1/(2 r_b K (D+1))  ->  V = v / (r_b (D+1))
#   within-band share beta_b = G / (G + V + f);  between-context share of the whole reading = beta_b / 6 (equal band power)
import numpy as np
from scipy.optimize import least_squares
K=8
r=np.array([1/(2*3**b) for b in range(6)])
def g(z): return 1.5*np.exp(-z)-0.5*np.exp(-z/3)
def model(p, D, b):
    v,f,phi=p
    z=r[b]*(D-1)
    gg=g(z); G=np.where(gg>phi, gg**2, 0.0)
    V=v/(r[b]*(D+1))
    return G/(G+V+f)/6
# measured between-context share by band (bands.out), bands 2..5
meas={96:{16:[0.0202,0.0423,0.0179,0.0063],24:[0.0007,0.0384,0.0262,0.0093],32:[0.0005,0.0303,0.0336,0.0127],
          '64d':[0.0002,0.0005,0.0426,0.0239],'64f':[0.0003,0.0004,0.0364,0.0260]},
      48:{16:[0.0226,0.0507,0.0224,0.0074],24:[0.0008,0.0426,0.0322,0.0113],32:[0.0005,0.0319,0.0401,0.0155],
          '64d':[0.0002,0.0004,0.0489,0.0307],'64f':[0.0003,0.0005,0.0413,0.0337]}}
bands=[2,3,4,5]
for P in (48,96):
    m=meas[P]
    def res(p):
        out=[]
        for D in (16,24,32):
            for i,b in enumerate(bands):
                out.append(model(p,D,b)-m[D][i])
        return np.array(out)
    best=None
    for v0 in (0.001,0.01,0.05):
        for f0 in (0.5,2,5):
            for ph in (0.2,0.35,0.5):
                s=least_squares(res,[v0,f0,ph],bounds=([0,0,0],[10,100,1]))
                if best is None or s.cost<best.cost: best=s
    p=best.x
    print(f'P{P}: fitted on 16-32 back: v={p[0]:.4g} f={p[1]:.4g} floor phi={p[2]:.3f}  rms {np.sqrt(np.mean(best.fun**2)):.4f}')
    for D in (16,24,32,64,128,256,512):
        pr=[model(p,D,b) for b in bands]
        line=f'  D{D:3d} predicted b2..b5 '+' '.join('%.4f'%x for x in pr)+'  s2 %.4f'%sum(pr)
        if D in (16,24,32): line+='   measured '+' '.join('%.4f'%x for x in m[D])+'  s2 %.4f'%sum(m[D])
        if D==64: line+='   measured dev '+' '.join('%.4f'%x for x in m['64d'])+'  s2 %.4f'%sum(m['64d'])+' | fresh s2 %.4f'%sum(m['64f'])
        print(line)
