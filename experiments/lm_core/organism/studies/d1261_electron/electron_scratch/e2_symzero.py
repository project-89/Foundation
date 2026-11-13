import numpy as np
from math import pi
D_int = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], float)
for name, sc in [("Cartan |d|^2=3/4", 0.5), ("cubic a=1", 0.25)]:
    D = D_int*sc
    k = np.linalg.solve(D[:3], np.array([pi/4, 3*pi/4, 5*pi/4]))
    ph = np.exp(1j*D@k); f = ph.sum(); g = 1j*(D*ph[:,None]).sum(0)
    vR, vI = g.real, g.imag
    print(f"{name}: |f|={abs(f):.1e} phases/pi={np.round(np.angle(ph)/pi,3)} |vR|^2={vR@vR:.6f} |vI|^2={vI@vI:.6f} vR.vI={vR@vI:.1e}")
