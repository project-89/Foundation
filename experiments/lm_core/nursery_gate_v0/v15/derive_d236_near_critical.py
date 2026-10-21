#!/usr/bin/env python3
"""d236 derivation, run and committed BEFORE the probe (probe_d236_near_critical.py). Three parts.

(a) The thermal floor of the single-unit Hopf approach. A quiet supercritical unit, dh = (mu - |h|^2) h dt + F dt +
    sqrt(2 T dt)(n1 + i n2) (the W1 noise convention; stationary law exp(-V/T), V = -(mu/2)|h|^2 + |h|^4/4). As
    mu -> 0 the linear gap |mu| closes, but at mu = 0 the stationary activity is set by temperature:
    <|h|^2> = 2 sqrt(T/pi) (= 0.252 at T = 0.05; TraceInformation.lean, hopf_mean_activity), and the cubic restoring
    force at that activity keeps a finite relaxation rate. Measured here for mu in {-0.5, -0.2, -0.05, 0}: the free
    autocorrelation time of h, and the TRACE time (the input-specific part of h after the drive switches from F_X to an
    independent F_Y, both of rms 0.24 = the W1 full clamp seen through init_ph 0.03).
(b) The edge certificate of the canon instrument (ep_kuramoto/edge_memory_v2.py, used verbatim: run_lattice,
    phase_two_time_acf_unbiased, lambda_mem) on the pure XY torus at L = 16 (the probe's medium size), beta in
    {0.5, 0.7, 0.8, 0.9, 1.0, 1.12, 1.6}, seeds 1, 2. Declared rule: beta_edge = the smallest beta whose tau_e >= 5 canon
    time units (TAU_MARG_TIME, the canon's marginal criterion; the critical-carry vehicle used the same rule for its
    L = 10 patch, beta 0.90) on both seeds.
(c) The EDGE medium's parameters. Hidden sites mu_h = 2, g_h = -4 (stiff amplitude, a0^2 = 0.5, so phases are XY spins
    with D = T/a^2); nearest-neighbour real coupling K from beta = K a^2 / T with a^2 = (mu_h + 4K)/|g_h| (aligned
    neighbours); sparse input, P site k -> lattice site (4 (k // 4), 4 (k % 4)), weight h_in from the single-site
    write/retain balance: the phase pinning rate h_in |p| / a0 = ln 2 / tau_inp maximizes (1 - e^{-g tau}) e^{-g tau},
    the share of a write that survives an equally long overwrite (tau_inp = 2 time units; |p| = 2, the exact clamped
    P amplitude: (1 - a^2) a + 6 = 0 at a = 2).
(d) Calibration (added after a smoke run showed beta_eff 0.84 at the beta 0.9 setting: the aligned-neighbour K of (c)
    assumes r = 1): K rescaled until the organism's own beta_eff = K <a_i a_j> / T, measured after the warm-up with no
    input, equals the target within 1%. A property of the medium alone; no trace or task is measured.
usage: derive_d236_near_critical.py [--out DIR] [--workers 6]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EXPERIMENTS = os.path.dirname(os.path.dirname(ROOT))
sys.path[:0] = [HERE, ROOT, os.path.join(EXPERIMENTS, "ep_kuramoto")]

T, DT = 0.05, 0.01
MUS = (-0.5, -0.2, -0.05, 0.0)
F_RMS = 0.24
BETAS = (0.5, 0.7, 0.8, 0.9, 1.0, 1.12, 1.6)
CERT_SEEDS = (1, 2)
L_EDGE = 16
MU_LAT, G_LAT = 2.0, -4.0
TAU_INP = 2.0
P_CLAMP = 2.0
H_IN = (math.log(2.0) / TAU_INP) * math.sqrt(MU_LAT / abs(G_LAT)) / P_CLAMP
WARM = 20000
OUT_DEFAULT = os.path.join(ROOT, "v09", "artifacts", "v014_dev", "d236_near_critical")


def one_over_e(c, dt):
    below = np.nonzero(c <= 1.0 / math.e)[0]
    if len(below) == 0:
        return None
    k = int(below[0])
    frac = (c[k - 1] - 1.0 / math.e) / (c[k - 1] - c[k]) if k > 0 and c[k - 1] != c[k] else 0.0
    return float((k - 1 + frac) * dt)


def quiet_unit(mu, rng, B=20000, burn=2000, steps=3000, every=10):
    """Free ACF and trace kernel of a quiet supercritical unit (g = -1, s = 0)."""
    scale = math.sqrt(2.0 * T * DT)
    noise = lambda: scale * (rng.standard_normal(B) + 1j * rng.standard_normal(B))  # noqa: E731
    h = np.zeros(B, dtype=complex)
    for _ in range(burn):
        h = h + DT * (mu - np.abs(h) ** 2) * h + noise()
    h0, a2, c = h.copy(), [], []
    for step in range(steps + 1):
        if step % every == 0:
            c.append(np.real(np.mean(h * np.conj(h0))))
            a2.append(np.mean(np.abs(h) ** 2))
        h = h + DT * (mu - np.abs(h) ** 2) * h + noise()
    c = np.array(c) / c[0]
    cplx = lambda: (F_RMS / math.sqrt(2.0)) * (rng.standard_normal(B) + 1j * rng.standard_normal(B))  # noqa: E731
    FX, FY = cplx(), cplx()
    h = np.zeros(B, dtype=complex)
    for _ in range(burn):
        h = h + DT * ((mu - np.abs(h) ** 2) * h + FX) + noise()
    tr = []
    for step in range(steps + 1):
        if step % every == 0:
            tr.append(np.real(np.mean(h * np.conj(FX))))
        h = h + DT * ((mu - np.abs(h) ** 2) * h + FY) + noise()
    tr = np.array(tr) / tr[0]
    return {"mu": mu, "mean_a2": float(np.mean(a2)), "tau_free": one_over_e(c, every * DT),
            "tau_trace": one_over_e(tr, every * DT), "trace_at": {t: float(tr[int(round(t / (every * DT)))]) for t in (1, 3, 5, 10)}}


def cert_job(job):
    beta, seed = job
    import edge_memory_v2 as em
    res = em.run_lattice(L_EDGE, beta, seed=seed)
    lm = em.lambda_mem(em.phase_two_time_acf_unbiased(res["Z"]), em.SAMPLE_EVERY * em.DT)
    return {"beta": beta, "seed": seed, "tau_e": lm["tau_e_time"], "censored": lm["censored"],
            "marginal": lm["marginal"], "bulk": lm["bulk"], "r_mean": res["r_mean"]}


def lattice_params(beta):
    K = 0.0 if beta == 0 else (-MU_LAT + math.sqrt(MU_LAT ** 2 + 16.0 * beta * T * abs(G_LAT))) / 8.0
    a2 = (MU_LAT + 4.0 * K) / abs(G_LAT)
    return {"beta": beta, "K": K, "a2_aligned": a2, "D": T / a2}


# ---------------------------------------------------------------- the EDGE medium (one definition; the probe imports it)
def lattice_sites():
    """Hidden indices of the input sites (sensory site k -> lattice site (4 (k // 4), 4 (k % 4))) and of the far sites
    (lattice distance >= 2 from every input site)."""
    idx = lambda x, y: 32 + L_EDGE * (x % L_EDGE) + (y % L_EDGE)  # noqa: E731
    inputs = np.array([idx(4 * (k // 4), 4 * (k % 4)) for k in range(16)])
    dist = lambda d: min(d % 4, 4 - d % 4)  # noqa: E731
    far = np.array([idx(x, y) for x in range(L_EDGE) for y in range(L_EDGE) if dist(x) + dist(y) >= 2])
    return inputs, far


def lattice_organism(K, seed):
    """P (16) + L (16) + an L_EDGE x L_EDGE torus of self-sustained hidden oscillators: nearest-neighbour real coupling
    K, sensory site k coupled to its input site with H_IN (Hermitian, real), no inhibition, no other bonds."""
    from w1.organism_w1 import Body, Organism, Physics
    body = Body(n_hidden=L_EDGE * L_EDGE, modules=1, mu_h=MU_LAT, g_h=G_LAT, s6_h=0.0, lam=0.0, init_ph=0.0)
    C = np.zeros((body.n, body.n), dtype=np.complex128)
    for x in range(L_EDGE):
        for y in range(L_EDGE):
            i = 32 + L_EDGE * x + y
            for dx, dy in ((1, 0), (0, 1)):
                j = 32 + L_EDGE * ((x + dx) % L_EDGE) + (y + dy) % L_EDGE
                C[i, j] = C[j, i] = K
    for k, s in enumerate(lattice_sites()[0]):
        C[s, k] = C[k, s] = H_IN
    return Organism(body=body, phys=Physics(), C=C, mask=C != 0, rng=np.random.default_rng([seed, 202]))


def warm_state(org, lattice, seed, B, steps=WARM):
    """The warm-up every arm gets: a random start (the lattice's hidden units aligned, the canon's reason for annealing:
    no over-vortexed hot start), then `steps` free steps."""
    from living_substrate import LivingSubstrate
    from w1.organism_w1 import init_state
    w0 = init_state(np.random.default_rng([seed, 12]), B, org.N)
    if lattice:
        w0[:, 32:] = math.sqrt(MU_LAT / abs(G_LAT))
    sub = LivingSubstrate(org, w0)
    sub.run(steps, rng=np.random.default_rng([seed, 13]))
    return sub.w.copy()


def beta_eff(org, K, w):
    """K <a_i a_j> / T over the lattice bonds: the XY coupling of the phases (J_ij = K a_i a_j, Gibbs exp(-H/T))."""
    bonds = np.argwhere(np.triu(np.real(org.C[32:, 32:])) > 0) + 32
    return K * float(np.mean(np.abs(w[:, bonds[:, 0]]) * np.abs(w[:, bonds[:, 1]]))) / T if len(bonds) else 0.0


def calibrate_job(beta):
    """(d) K such that the organism's measured beta_eff (after the warm-up, no input) equals beta within 1%."""
    K, steps = lattice_params(beta)["K"], []
    for _ in range(6):
        org = lattice_organism(K, 0)
        w = warm_state(org, True, 0, 64)
        b = beta_eff(org, K, w)
        steps.append({"K": K, "beta_eff": b, "mean_a2": float(np.mean(np.abs(w[:, 32:]) ** 2))})
        if abs(b / beta - 1.0) < 0.01:
            break
        K *= beta / b
    return {"beta": beta, "K": steps[-1]["K"], "beta_eff": steps[-1]["beta_eff"], "mean_a2": steps[-1]["mean_a2"],
            "iterations": steps}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT_DEFAULT)
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    print(f"(a) quiet unit at T = {T}: thermal floor 2 sqrt(T/pi) = {2 * math.sqrt(T / math.pi):.4f}", flush=True)
    quiet = [quiet_unit(mu, np.random.default_rng([236, i])) for i, mu in enumerate(MUS)]
    for q in quiet:
        print(f"  mu {q['mu']:+.2f}: <|h|^2> {q['mean_a2']:.4f} | free ACF 1/e time {q['tau_free']} tu | "
              f"trace 1/e time {q['tau_trace']} tu | trace at 1/3/5/10 tu "
              + " ".join(f"{v:.3f}" for v in q["trace_at"].values()), flush=True)
    print(f"(b) canon XY instrument at L = {L_EDGE}", flush=True)
    jobs = [(b, s) for b in BETAS for s in CERT_SEEDS]
    with mp.get_context("spawn").Pool(min(a.workers, 8, len(jobs))) as pool:
        cert = sorted(pool.map(cert_job, jobs), key=lambda r: (r["beta"], r["seed"]))
    for r in cert:
        print(f"  beta {r['beta']:.2f} seed {r['seed']}: tau_e {r['tau_e']:.2f}{' (censored)' if r['censored'] else ''} "
              f"r {r['r_mean']:.3f} marginal {r['marginal']} bulk {r['bulk']}", flush=True)
    edge = next((b for b in BETAS if all(r["marginal"] for r in cert if r["beta"] == b)), None)
    print(f"  beta_edge (smallest beta with tau_e >= 5 on both seeds) = {edge}", flush=True)
    h_in = H_IN
    params =[lattice_params(b) for b in (0.0, 0.5, edge, 1.6) if b is not None]
    print(f"(c) EDGE medium: mu_h {MU_LAT}, g_h {G_LAT}, h_in {h_in:.4f}", flush=True)
    for p in params:
        print(f"  beta {p['beta']}: K {p['K']:.4f}, a^2 {p['a2_aligned']:.4f}, D {p['D']:.4f} "
              f"(1 canon time unit = {1 / p['D']:.1f} tu)", flush=True)
    print("(d) calibration: K with the organism's measured beta_eff = beta (aligned-neighbour K assumes r = 1)", flush=True)
    with mp.get_context("spawn").Pool(min(a.workers, 3)) as pool:
        calib = pool.map(calibrate_job, [b for b in (0.5, edge, 1.6) if b is not None])
    for c in calib:
        print(f"  beta {c['beta']}: K {c['K']:.4f} -> beta_eff {c['beta_eff']:.4f}, <a^2> {c['mean_a2']:.4f}, "
              f"D_eff {T / c['mean_a2']:.4f} ({len(c['iterations'])} iterations)", flush=True)
    with open(os.path.join(a.out, "derivation.json"), "w") as f:
        json.dump({"T": T, "thermal_floor_a2": 2 * math.sqrt(T / math.pi), "quiet_unit": quiet, "cert_L": L_EDGE,
                   "cert": cert, "beta_edge": edge, "h_in": h_in, "mu_h_lattice": MU_LAT, "g_h_lattice": G_LAT,
                   "lattice": params, "calibration": calib,
                   "K_calibrated": {str(c["beta"]): c["K"] for c in calib}}, f, indent=1)


if __name__ == "__main__":
    main()
