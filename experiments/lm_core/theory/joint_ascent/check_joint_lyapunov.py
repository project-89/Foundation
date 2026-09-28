#!/usr/bin/env python3
"""Numerical check of the joint phase/coupling Lyapunov functional (theory scratch; not a registered experiment).

Dynamics (spine A_phi with identical frequencies, and A_K bulk CLR, COHERENCE_FIRST_FOUNDATION.md section 3):
  dphi_i/dt = sum_j K_ij sin(phi_j - phi_i)
  dK_e/dt   = eta [ R0(K_e) cos(dphi_e) - 2 K_e / r ]          (each undirected edge e = {i,j})
Claim: G(phi, K) = -sum_e K_e cos(dphi_e) + sum_e U(K_e), with U'(K) = 2K / (r R0(K)), satisfies
  dG/dt = -|grad_phi H|^2 - eta sum_e R0(K_e) (U'(K_e) - cos dphi_e)^2 <= 0,
because the joint flow is the gradient flow of G in the metric dphi^2 + dK^2 / (eta R0(K)).
Also tracked along the same trajectories, for contrast: the canon's PAS-based capital C = I_phi * rho (vendored
canon_metrics.py, dials unchanged)."""
import importlib.util, json, os, sys
import numpy as np
from scipy.special import i0e, i1e
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
CM = os.path.join(HERE, "..", "..", "nursery_gate_v0", "v03", "canon_metrics.py")
spec = importlib.util.spec_from_file_location("cm_joint", CM); cm = importlib.util.module_from_spec(spec)
sys.modules["cm_joint"] = cm; spec.loader.exec_module(cm)

R0 = lambda k: i1e(k) / i0e(k)
def Uprime(k, r):
    k = np.maximum(k, 1e-12)
    return 2.0 * k / (r * R0(k))
_ucache = {}
def U(k, r):
    return np.array([quad(lambda s: 2.0 * s / (r * R0(max(s, 1e-12))), 0.0, float(x))[0] for x in np.atleast_1d(k)])

def run(seed, n=8, p_edge=0.6, r=6.92, eta=0.5, T=30.0, dt=0.002):
    rng = np.random.default_rng(seed)
    A = np.triu(rng.random((n, n)) < p_edge, 1)
    I, J = np.nonzero(A)
    K = rng.uniform(0.05, 3.0, I.size)
    phi = rng.uniform(-np.pi, np.pi, n)
    def rhs(phi, K):
        d = phi[J] - phi[I]                                   # phi_j - phi_i per edge
        f = np.zeros(n)
        np.add.at(f, I, K * np.sin(d)); np.add.at(f, J, -K * np.sin(d))
        dK = eta * (R0(K) * np.cos(d) - 2.0 * K / r)
        return f, dK
    def G(phi, K):
        return float(-np.sum(K * np.cos(phi[J] - phi[I])) + U(K, r).sum())
    def Gdot(phi, K):
        f, _ = rhs(phi, K)
        c = np.cos(phi[J] - phi[I])
        return float(-np.sum(f ** 2) - eta * np.sum(R0(K) * (Uprime(K, r) - c) ** 2))
    def canonC(phi, K):
        Kf = np.zeros((n, n)); Kf[I, J] = K; Kf[J, I] = K
        m = cm.compute_all_canon_metrics(phi, np.ones(n), Kf, Kf > 0)
        return float(m.C), float(m.I_phase), float(m.rho)
    out, t = [], 0.0
    steps = int(T / dt)
    rec_every = int(0.5 / dt)
    g_prev = G(phi, K)
    worst_increase, max_rel_err = 0.0, 0.0
    for s in range(steps + 1):
        if s % rec_every == 0:
            g = G(phi, K)
            C, Ip, rho = canonC(phi, K)
            out.append({"t": round(t, 3), "G": g, "Gdot_pred": Gdot(phi, K), "canon_C": C, "I_phase": Ip, "rho": rho,
                        "Kmean": float(K.mean()), "Kmin": float(K.min())})
        # RK4
        f1, k1 = rhs(phi, K)
        f2, k2 = rhs(phi + 0.5 * dt * f1, K + 0.5 * dt * k1)
        f3, k3 = rhs(phi + 0.5 * dt * f2, K + 0.5 * dt * k2)
        f4, k4 = rhs(phi + dt * f3, K + dt * k3)
        phi = phi + dt * (f1 + 2 * f2 + 2 * f3 + f4) / 6
        K = K + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        t += dt
    # monotonicity of G on the record grid, and derivative check by central differences
    Gs = np.array([o["G"] for o in out]); ts = np.array([o["t"] for o in out])
    inc = np.diff(Gs)
    pred = np.array([o["Gdot_pred"] for o in out])
    Cs = np.array([o["canon_C"] for o in out])
    return {"seed": seed, "edges": int(I.size), "G_max_increase_between_records": float(inc.max()),
            "G_start": float(Gs[0]), "G_end": float(Gs[-1]),
            "Gdot_pred_max": float(pred.max()),
            "canon_C_start": float(Cs[0]), "canon_C_end": float(Cs[-1]),
            "canon_C_decreasing_steps": int(np.sum(np.diff(Cs) < -1e-9)), "canon_C_steps": int(Cs.size - 1),
            "Kmin_end": out[-1]["Kmin"]}

if __name__ == "__main__":
    res = [run(s) for s in range(6)]
    for r_ in res:
        print(json.dumps({k: (round(v, 6) if isinstance(v, float) else v) for k, v in r_.items()}))
