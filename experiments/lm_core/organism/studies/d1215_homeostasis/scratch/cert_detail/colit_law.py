"""colit_law.py [P1 ...]: n copies of one answer lit together, in the symmetric steady state (post hoc, development).
A register is 2 units; a unit at amplitude r in steady state carries drive h = phi_I(r) = r (I - 1/20) + r (r^2 - 1/2)^2
(FillerLoop's response law); the lit-only inhibition on a unit is 8 x the lit power (P - LIT) of every other lit register
(substrate.py lateral_inhibition; LIT = 2 x 0.526^2). One lit winner (I = 0) of power P1 fixes the drive h. With n copies
at the same drive, each unit has I = 8 (n - 1)(P - LIT) and P = 2 r^2. Printed per n: each copy's power, the total lit
power T = n (P - LIT) the fillers see, and the read certificate's budget r_th 8 T (MouthCapture, I = 8 T)."""
import sys

import numpy as np
from scipy.optimize import brentq

LIT = 2 * 0.526 ** 2
RT = float(np.sqrt((1 - np.sqrt(0.2)) / 2))


def phi(r, I):
    return r * (I - 0.05) + r * (r * r - 0.5) ** 2


for P1 in [float(v) for v in sys.argv[1:]] or [8.04, 7.50]:
    r1 = np.sqrt(P1 / 2)
    h = phi(r1, 0.0)
    print(f"one lit copy of power {P1}: drive h {h:.2f}; lit power {P1 - LIT:.2f}; budget {RT * 8 * (P1 - LIT):.1f}")
    for n in range(2, 9):
        r = brentq(lambda r: phi(r, 8 * (n - 1) * (2 * r * r - LIT)) - h, np.sqrt(LIT / 2) + 1e-12, r1)
        P = 2 * r * r
        T = n * (P - LIT)
        print(f"  {n} copies: each power {P:.2f}; total lit power {T:.2f}; budget {RT * 8 * T:.1f}")
