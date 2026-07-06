#!/usr/bin/env python3
"""
Spot-check arithmetic for Z4_ASCENT_PREREG. Verifies where each candidate move-legality wall binds as
a function of z. ANTI-SMUGGLING: no literal 4 is ever used as a WALL THRESHOLD -- the wall conditions
are K_cross>=K_BKT (4a), z>=d+1 with d=3 the substrate dimension (4b), cos_eff<=1 (4c); the only
literal 4s present are SCANNED z-VALUES in report loops (legitimate -- we scan z to find where walls
bind). All imports are in-tree constants (K_BKT=2/pi, R0, r budget). See docs/Z4_ASCENT_PREREG_2026-07-06.md.
"""
import numpy as np
from scipy.special import i0, i1

K_BKT = 2.0/np.pi          # Kosterlitz vortex-marginality (the one program import)
def R0(K): return i1(K)/i0(K)

print(f"K_BKT = 2/pi = {K_BKT:.7f}")
print(f"R0(K_BKT) = tau* = {R0(K_BKT):.8f}   (expect 0.30320246)\n")

D_SUBSTRATE = 3            # substrate spatial dimension (imported; 4b Dirac floor is z >= d+1, NOT a literal 4)
print(" z | base=pi/z | K_bulk=z*K_BKT^2 | K_cross=K_bulk/2 | R0(K_bulk) | c*=K_bulk/R0 | cos_eff(r=6) | cos_eff(r=5.905) | 4a floor z>=pi | 4b floor z>=d+1(d=3) | SCHA cos<=1 feasible")
for z in [2,3,4,5,6,7,8]:
    base   = np.pi/z
    K_bulk = z*K_BKT*K_BKT
    K_cross= K_bulk/2.0
    r0b    = R0(K_bulk)
    cstar  = K_bulk/r0b
    cos6   = 2*cstar/6.0
    cos5905= 2*cstar/5.905
    a_floor= "OK(z>pi)" if z>np.pi else "VIOLATED(z<pi:prolif+base>1)"
    b_floor= "OK(z>=d+1)" if z>=D_SUBSTRATE+1 else "VIOLATED(z<d+1)"
    feas6  = "feasible" if cos6<=1.0 else f"INFEASIBLE(cos={cos6:.3f}>1)"
    print(f" {z} | {base:8.4f} | {K_bulk:14.4f} | {K_cross:14.4f} | {r0b:8.4f} | {cstar:10.4f} | {cos6:10.4f} | {cos5905:14.4f} | {a_floor:26s} | {b_floor:10s} | {feas6}")

print("\n--- vortex-marginality floor (4a): K_cross >= K_BKT  <=>  2z/pi^2 >= 2/pi  <=>  z >= pi ---")
for z in [3,4]:
    lhs = z*K_BKT*K_BKT/2.0  # K_cross
    print(f"  z={z}: K_cross={lhs:.4f}  {'>=' if lhs>=K_BKT else '<'} K_BKT={K_BKT:.4f}  -> {'confining/marginal-OK' if lhs>=K_BKT else 'sub-marginal -> proliferation'}")
print(f"  wall integer: ceil(pi) = {int(np.ceil(np.pi))}   (pi={np.pi:.5f})")

print("\n--- fixed-budget SCHA COLD-edge CEILING (4c): cos_eff = 2*c*(z)/r <= 1 ---")
print("    max integer z with cos_eff<=1, as a function of budget r:")
def zmax_for_r(r):
    zs=[]
    for z in range(2,20):
        Kb=z*K_BKT*K_BKT; c=Kb/R0(Kb); cos=2*c/r
        if cos<=1.0: zs.append(z)
    return max(zs) if zs else None
for r in [5.0,5.19,5.5,5.77,5.905,6.0,7.0,7.785,10.0]:
    print(f"    r={r:6.3f} (r/2={r/2:.3f}): z_max_feasible = {zmax_for_r(r)}")

print("\n--- r-window that would land the SCHA cold-edge ceiling at a given integer ---")
for z in [4,5,6]:
    Kb_z  = z*K_BKT*K_BKT;   c_z  = Kb_z/R0(Kb_z)
    Kb_z1 = (z+1)*K_BKT*K_BKT; c_z1 = Kb_z1/R0(Kb_z1)
    # z is the max feasible (z+1 infeasible) iff  r/2 in [c_z, c_z1)  =>  r in [2c_z, 2c_z1)
    print(f"    ceiling at z_max={z}: need r in [{2*c_z:.4f}, {2*c_z1:.4f})   (r/2 in [{c_z:.4f}, {c_z1:.4f}))")

print("\n--- the 'dead over-ordered' runaway endpoint (EDGE_LAW_PINNING: cos->1, K*=2.72 at r=6) ---")
# K* solves K = (r/2)*R0(K) at cos=1
from scipy.optimize import brentq
for r in [5.905,6.0]:
    Kstar = brentq(lambda K: K-(r/2)*R0(K), 1e-6, 20)
    zstar = Kstar/(K_BKT*K_BKT)
    print(f"    r={r}: K*(cos=1) = {Kstar:.4f}  -> z_dead = K*/K_BKT^2 = {zstar:.3f}")

print("\n--- alpha-landing CONSISTENCY column (kept OFF the selector ledger) ---")
n_eff = 1/np.sqrt(np.e)
for z in [3,4,5,6]:
    val = R0(K_BKT)**(-z) * (np.pi/z)**(-n_eff)
    print(f"    z={z}: 1/alpha ~ R0(2/pi)^(-z)*base^(-1/sqrt e) = {val:.1f}")
