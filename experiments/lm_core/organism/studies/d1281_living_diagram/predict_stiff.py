"""11.288 (development): the settled branch of a rule whose upkeep stiffens, from the same fixed-lattice table.
    dK/dt = eta R0(K) (c - S0 - A K^P),  A = (1 - S0) / KB^P;  cost slope s(K) = S0 + A K^P
Death line at alignment S0; the cost's elasticity is P (1 - S0 / s). A stable resting coupling needs the fixed
lattice's alignment elasticity below that (11.286; scratch Lean stable_iff_elasticity_lt).
usage: predict_stiff.py TABLE_DIR S0 P KB DT [T ...]    with no T: the branch on a grid, its KT edge and its end"""
import sys

import numpy as np
from scipy.optimize import brentq

import predict

TWO_PI = 2 / np.pi


def branch(tab, S0, P, KB, dt, T):
    A = (1.0 - S0) / KB ** P
    s = lambda K: S0 + A * K ** P  # noqa: E731
    lo, hi = tab.betas[0] * T * 1.0001, min(1.02 * KB, tab.betas[-1] * T * 0.9999)
    if hi <= lo:
        return None
    ks = np.linspace(lo, hi, 3000)
    F = np.array([tab.get("u", k / T, k * dt) - s(k) for k in ks])
    st = [brentq(lambda k: tab.get("u", k / T, k * dt) - s(k), ks[i], ks[i + 1], xtol=1e-10)
          for i in range(len(ks) - 1) if F[i] > 0 >= F[i + 1]]
    if not st:
        return None
    K = max(st)
    b, x = K / T, K * dt
    return dict(T=T, K=K, beta=b, x=x, u=tab.get("u", b, x), yT=tab.get("yT", b, x), v=tab.get("v", b, x),
                rule_elasticity=P * (1 - S0 / s(K)))


def main():
    cells, _ = predict.load(sys.argv[1])
    tab = predict.Table(cells)
    S0, P, KB, dt = map(float, sys.argv[2:6])
    if len(sys.argv) > 6:
        for T in map(float, sys.argv[6:]):
            print(branch(tab, S0, P, KB, dt, T))
        return
    print(f"S0 {S0:g} P {P:g} KB {KB:g} dt {dt:g}: death line at alignment {S0:g}")
    Ts = np.exp(np.linspace(np.log(KB / 9.0), np.log(KB / 0.2), 600))
    rows = [branch(tab, S0, P, KB, dt, T) for T in Ts]
    alive = [q for q in rows if q]
    last = alive[-1]
    edge = next((q for q in alive if q["yT"] < TWO_PI), None)
    print(f"  branch followed to T {last['T']:.3f} (K {last['K']:.3f}, K/T {last['beta']:.3f}, alignment {last['u']:.3f}, windings {last['v']:.4f}, rule elasticity {last['rule_elasticity']:.2f})")
    if edge:
        print(f"  KT edge on the branch at T {edge['T']:.4f} (K {edge['K']:.3f}); the branch goes on to {last['T'] / edge['T']:.2f} x that temperature")
    print("       T        K      K/T    align   stiff/T   windings  rule elasticity")
    for q in alive[::max(1, len(alive) // 16)]:
        print(f"  {q['T']:7.4f} {q['K']:8.4f} {q['beta']:8.4f} {q['u']:7.4f} {q['yT']:9.4f} {q['v']:10.5f} {q['rule_elasticity']:8.2f}")


if __name__ == "__main__":
    main()
