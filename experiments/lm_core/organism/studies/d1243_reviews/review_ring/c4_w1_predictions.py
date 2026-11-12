"""W1 predictions for small rings: does the current-fed write let a ring hold a whole winding it sheds at m = 0?"""
import numpy as np
r = 2.0
def rate(n, psi, m, eta):
    mu = eta*m/r; s, cc = np.sin(psi), np.cos(psi); K = r*cc/(1 - m*s*s); a = K*cc
    best = -eta/r + mu*s*s
    for k in range(1, n):
        z = np.exp(-2j*np.pi*k/n) - 1
        best = max(best, np.max(np.linalg.eigvals(np.array([[z*a, z*s], [-eta*s + 2*mu*K*s*cc, -eta/r + mu*s*s]])).real))
    return best
for n in (5, 6, 7, 8, 9):
    psi = 2*np.pi/n
    row = " ".join(f"m={m}:{rate(n, psi, m, eta):+.4f}" for m in (0.0, 0.5, 0.9) for eta in (0.5, 0.05))
    print(f"n={n} q=1 psi={np.degrees(psi):5.1f}  [eta 0.5 then 0.05 for each m]  {row}")
