#!/usr/bin/env python3
"""Numeric verification of the Shannon/information identities surveyed 2026-07-03.
Checks LT-64, LT-67, LT-68 core algebra against direct numerics, plus the two
suspect claims (LT-64 Cor 2.2 limit; coulomb_gas dC_channel/dK = R0)."""
import numpy as np
from scipy.special import ive, iv
from scipy.integrate import quad

def logI0(b):
    # log I0 via scaled ive to avoid overflow: iv(0,b) = ive(0,b)*e^b
    return np.log(ive(0, b)) + b

def R0(b):
    return ive(1, b) / ive(0, b)

def C_channel(b):
    return -logI0(b) + b * R0(b)

print("=== 1. LT-64 Thm 2.1: C_channel = -log I0 + b*R0 vs direct MI integral ===")
for b in [0.5, 1.0, 2.0, 5.0, 10.0]:
    # direct: C = log(2pi) - H(vM); H computed by quadrature
    Z = 2 * np.pi * iv(0, b)
    H = quad(lambda t: -(np.exp(b*np.cos(t))/Z) * (b*np.cos(t) - np.log(Z)),
             0, 2*np.pi)[0]
    direct = np.log(2*np.pi) - H
    alg = C_channel(b)
    print(f"  b={b:5.1f}  algebra={alg:.10f}  quadrature={direct:.10f}  diff={abs(alg-direct):.2e}")

print("\n=== 2. LT-64 Cor 2.2 claim: C_channel -> log(2pi)=1.8379 as b->inf ===")
for b in [10, 50, 100, 1000, 1e4, 1e6]:
    cc = C_channel(b)
    asym = 0.5*np.log(2*np.pi*b) - 0.5
    print(f"  b={b:9.0f}  C_channel={cc:9.4f}  0.5*log(2*pi*b)-0.5={asym:9.4f}  log(2pi)={np.log(2*np.pi):.4f}")

print("\n=== 3. Var(cos t) under vM  ==  chi = 1 - R0^2 - R0/b  (Gibbs-entropy bridge link) ===")
for b in [0.5, 1.0, 2.0, 5.0]:
    Z = 2*np.pi*iv(0, b)
    m1 = quad(lambda t: np.cos(t)*np.exp(b*np.cos(t))/Z, 0, 2*np.pi)[0]
    m2 = quad(lambda t: np.cos(t)**2*np.exp(b*np.cos(t))/Z, 0, 2*np.pi)[0]
    var = m2 - m1**2
    chi = 1 - R0(b)**2 - R0(b)/b
    print(f"  b={b:4.1f}  Var(cos)={var:.10f}  chi={chi:.10f}  diff={abs(var-chi):.2e}")

print("\n=== 4. dC_channel/db: numeric vs b*chi (correct) vs R0 (coulomb_gas claim) ===")
for b in [0.5, 1.0, 2.0, 5.0]:
    h = 1e-6
    num = (C_channel(b+h) - C_channel(b-h)) / (2*h)
    chi = 1 - R0(b)**2 - R0(b)/b
    print(f"  b={b:4.1f}  numeric={num:.8f}  b*chi={b*chi:.8f}  R0={R0(b):.8f}")

print("\n=== 5. LT-68 Thm 4.1: Parseval  sum I_n(K)^2 = I0(2K);  S2 = 2K - log I0(2K) ===")
for K in [0.5, 1.0, 2.0, 5.0]:
    s = ive(0, K)**2 + 2*sum(ive(n, K)**2 for n in range(1, 200))  # scaled by e^{-2K}
    rhs = ive(0, 2*K)  # I0(2K) e^{-2K}
    S2_direct = -np.log(s)  # since p_n^2 sum = e^{-2K} sum I_n^2 -> scaled form IS sum p_n^2
    S2_alg = 2*K - logI0(2*K)
    print(f"  K={K:4.1f}  sum(pn^2)={s:.12f}  e^-2K*I0(2K)={rhs:.12f}  S2_dir={S2_direct:.8f}  S2_alg={S2_alg:.8f}")

print("\n=== 6. LT-68 Cor 4.2b: S2(K) = C_channel(2K) + 2K*(1 - R0(2K)) ===")
for K in [0.5, 1.0, 2.0, 5.0]:
    lhs = 2*K - logI0(2*K)
    rhs = C_channel(2*K) + 2*K*(1 - R0(2*K))
    print(f"  K={K:4.1f}  S2={lhs:.10f}  C_ch(2K)+2K(1-C(2K))={rhs:.10f}  diff={abs(lhs-rhs):.2e}")

print("\n=== 7. LT-68 Thm 3.2/3.3: H_spec = K - e^-K sum I_n log I_n; limits ===")
def H_spec(K):
    # p_n = I_n(K) e^{-K}; use scaled ive: p_n = ive(n,K); log I_n = log(ive) + K
    tot = 0.0
    for n in range(-300, 301):
        p = ive(abs(n), K)
        if p > 1e-300:
            tot += -p * np.log(p)
    return tot
for K in [0.01, 1.0, 10.0, 100.0]:
    h = H_spec(K)
    asym = 0.5*np.log(2*np.pi*K) + 0.5
    print(f"  K={K:6.2f}  H_spec={h:.6f}  (1/2)log(2piK)+1/2={asym:.6f}")

print("\n=== 8. LT-67 Thm 3.2: V(K*)/eta = C_channel(K*) - K*^2/r at S1 equilibrium ===")
for r in [4.5, 5.0, 6.0, 8.0]:
    # solve R0(K) = 2K/r for K>0
    from scipy.optimize import brentq
    Ks = brentq(lambda K: R0(K) - 2*K/r, 0.1, 50)
    V_over_eta = -logI0(Ks) + Ks**2/r
    rhs = C_channel(Ks) - Ks**2/r
    print(f"  r={r:4.1f}  K*={Ks:.6f}  V/eta={V_over_eta:.10f}  C_ch-K^2/r={rhs:.10f}  diff={abs(V_over_eta-rhs):.2e}")

print("\n=== 9. coulomb_gas Cor 9.2: does argmax[eta*C_channel - lambda K^2] = CLR K*? ===")
eta, lam = 1.0, 1.0/6.0  # r = 6
r = eta/lam
from scipy.optimize import brentq
K_clr = brentq(lambda K: R0(K) - 2*K/r, 0.1, 50)
# J'(K) = eta*K*chi - 2 lam K = 0 -> chi = 2 lam/eta = 2/r
K_J = brentq(lambda K: (1 - R0(K)**2 - R0(K)/K) - 2/r, 0.05, 50)
print(f"  r={r}: CLR equilibrium K*={K_clr:.6f}; argmax of eta*C_ch - lam K^2 at K={K_J:.6f}  -> {'SAME' if abs(K_clr-K_J)<1e-6 else 'DIFFERENT'}")

print("\n=== 10. LT-58/67: a0' = a1 for SO(3), a_l = e^K [I_l(2K)-I_{l+1}(2K)] ===")
def a(l, K):
    return np.exp(K) * (iv(l, 2*K) - iv(l+1, 2*K))
for K in [0.5, 1.0, 2.0]:
    h = 1e-6
    d = (a(0, K+h) - a(0, K-h)) / (2*h)
    print(f"  K={K:4.1f}  a0'={d:.8f}  a1={a(1,K):.8f}  diff={abs(d-a(1,K)):.2e}")

print("\n=== 11. In' = (I_{n-1}+I_{n+1})/2 (needed for a0'=a1 in Lean) ===")
for n, K in [(1, 1.0), (2, 1.0), (3, 2.0)]:
    h = 1e-6
    d = (iv(n, K+h) - iv(n, K-h)) / (2*h)
    rhs = 0.5*(iv(n-1, K) + iv(n+1, K))
    print(f"  n={n} K={K}  In'={d:.8f}  (I_(n-1)+I_(n+1))/2={rhs:.8f}  diff={abs(d-rhs):.2e}")
