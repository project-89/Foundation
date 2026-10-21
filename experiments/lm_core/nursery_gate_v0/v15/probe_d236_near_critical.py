#!/usr/bin/env python3
"""d236: near-criticality on the living substrate. Does moving the hidden medium toward criticality give the organism a
readable trace of an earlier input (the overtone), and which kind of criticality does it?

Two kinds, both in the canon's vocabulary (living_mind_paper/05_memory_criticality.md, TMEM_CAPACITY):
  single-unit (rho -> 1): quiet hidden units moved toward their Hopf point; the linear gap |mu_h| closes, which the
    T-MEM theorem calls the exponential branch (a longer but bounded horizon);
  collective (the QLRO edge): a medium of self-sustained phase oscillators coupled on a 2D torus at the BKT edge, the
    phase EDGE_MEMORY_V2 measured to carry power-law memory (the third kind of memory).
Arms (each on seeds 101-108; the organism runs continuously, no learning, as d231):
  W1          the canonical body (gapped; d231: no hidden trace).
  HOPF_sub    W1 with mu_h -0.05: the subcritical approach (engaged-state barrier 0.060 = 1.2 T, vs W1's 0.15 T).
  HOPF<mu>    quiet supercritical hidden units (g_h -1, s 0, no inhibition) at mu_h -0.5, -0.2, -0.05, 0; W1's dense random
              P-H projection at init_ph 0.03 (the linear regime: F^2 < |mu_eff|^3 at the thermal floor).
  EDGE<beta>  hidden layer = a 16 x 16 torus of self-sustained oscillators (mu_h 2, g_h -4: a^2 ~ 0.5, stiff amplitude,
              so the phases are XY spins with D = T/a^2), nearest-neighbour coupling K calibrated so that the
              organism's measured beta_eff = K <a_i a_j> / T equals beta (derivation part d), no inhibition; sparse
              input: P site k drives lattice site (4 (k // 4), 4 (k % 4)) with h_in = 0.1225 (the write/retain
              balance). beta in {0 (uncoupled), 0.5 (bulk), 0.9 (the certified edge), 1.6 (deep QLRO)}. The medium
              is defined once, in derive_d236_near_critical.py. The lattice starts aligned (the canon anneals for the
              same reason: no over-vortexed hot start).
Derivation (derive_d236_near_critical.py, committed with this file, run first): quiet-unit trace 1/e times 1.25, 1.76,
2.10, 2.23 tu at mu_h -0.5, -0.2, -0.05, 0 (thermal floor <|h|^2> = 0.2525 vs 2 sqrt(T/pi) = 0.2523); canon XY
instrument at L = 16: tau_e 0.84 (beta 0.5), 2.2 (0.8), 5.4 (0.9), >= 1898 (1.0, 1.12, 1.6) canon time units, so
beta_edge = 0.9 by the declared rule; one canon time unit = 1/D ~ 11-12.5 tu in this medium.
Protocol: warm 20000 steps; tasks T1 (last input X, then free), T2 (X, gap, Y on all sites, then free; PRIMARY), T3
(order of two cues, then Y), inputs 200 steps clamp 6.0, gaps 100, as d231. Delays after the last input: T2 0, 100,
300, 1000, 3000, 10000 steps; T1, T3 0 ... 3000. Controls: swap (each trial's state replaced by another trial's just
before Y, or before the free run in T1: no own history, same state distribution), p_reset (P re-drawn after the last
input: a trace held by the hidden medium must survive), shuffled labels. Readouts: ridge, 5-fold CV (d231's
cv_accuracy) on H (ref P), H_own, H_phase_own, P, and for EDGE H_far_own (sites at lattice distance >= 2 from every
input site). Organism certificate: after the warm, 30000 free steps (64 copies): the co-rotating hidden phase
autocorrelation A(t) (canon form, own mean field) and its 1/e time, in tu and canon units (x D_eff).
Declared predictions (from the derivation, before this probe ran):
  P1 thermal floor. No HOPF arm shows the overtone (<= 2/8 organisms each), and the hidden-held T2 trace at 300 steps
     (p_reset H_own - max(chance, swap H_own)) is < 0.10 in every HOPF arm: the single-unit trace lives ~2 tu at most.
  P2 kernel. The organism's free hidden A(t) 1/e time ranks EDGE1.6 > EDGE0.9 > EDGE0.5, with EDGE0.9 >= 3 x EDGE0.5
     (pure XY at L = 16: 0.84 vs 5.4 canon units); EDGE0 <= 1/D = 10 tu (independent phase diffusion; the co-rotating
     reference only adds decorrelation).
  P3 trace follows the kernel. T2 retention R = (H_own(3000) - 0.25) / (H_own(300) - 0.25), native, is >= 0.5 at
     EDGE0.9 and EDGE1.6 and < 0.5 at EDGE0 (where only the input sites carry X and P keeps pulling them to Y).
  P4 structural control. EDGE0 H_far_own is at chance (far sites are uncoupled from everything).
  Exploratory (no derived prediction): the d231b overtone reading per arm (some delay >= 300: native H - max(0.25,
  swap H) >= 0.10 and p_reset H_own >= 0.35; YES on >= 6/8); T3 order memory; HOPF_sub.
usage: probe_d236_near_critical.py [--arms ...] [--seeds 101..108] [--per-class 128] [--workers 6] [--out DIR]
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
import time  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]

from derive_d236_near_critical import OUT_DEFAULT, T, beta_eff, lattice_organism, lattice_sites, warm_state  # noqa: E402
from living_substrate import LivingSubstrate, features  # noqa: E402
from minimal_scaffold import W1_BODY  # noqa: E402
from probe_d231_overtones import GAP, INP, cv_accuracy, present  # noqa: E402
from test_minimal_scaffold import code_version  # noqa: E402
from w1.organism_w1 import Body, Organism, init_state  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

DELAYS = {"T1": (0, 100, 300, 1000, 3000), "T2": (0, 100, 300, 1000, 3000, 10000), "T3": (0, 100, 300, 1000, 3000)}
CERT_STEPS, CERT_EVERY, CERT_B = 30000, 50, 64
with open(os.path.join(OUT_DEFAULT, "derivation.json")) as _f:
    K_CAL = {float(b): k for b, k in json.load(_f)["K_calibrated"].items()}       # derivation part (d)
QUIET = dict(g_h=-1.0, s6_h=0.0, lam=0.0, init_ph=0.03)
ARMS = {"W1": ("w1", {}), "HOPF_sub": ("w1", dict(mu_h=-0.05)),
        "HOPF-0.5": ("w1", dict(QUIET, mu_h=-0.5)), "HOPF-0.2": ("w1", dict(QUIET, mu_h=-0.2)),
        "HOPF-0.05": ("w1", dict(QUIET, mu_h=-0.05)), "HOPF0": ("w1", dict(QUIET, mu_h=0.0)),
        "EDGE0": ("lattice", 0.0), "EDGE0.5": ("lattice", 0.5), "EDGE0.9": ("lattice", 0.9), "EDGE1.6": ("lattice", 1.6)}


def coupling(arm):
    kind, spec = ARMS[arm]
    return (K_CAL[spec] if spec else 0.0) if kind == "lattice" else 0.0


def build(arm, seed):
    kind, spec = ARMS[arm]
    if kind == "lattice":
        return lattice_organism(coupling(arm), seed)
    return Organism.grow(Body(**{**W1_BODY, **spec}), [seed, 101], [seed, 202])


def certificate(org, w, seed, D_eff):
    """Free hidden autocorrelation A(t) = Re <z_i(t0 + t) conj(z_i(t0))>, z = unit phasor relative to the hidden mean
    field (canon form, co-rotating), averaged over sites, copies and t0; and the same with the sensory reference."""
    sub = LivingSubstrate(org, w[:CERT_B].copy())
    rec = sub.run(CERT_STEPS, rng=np.random.default_rng([seed, 31]), record_every=CERT_EVERY)   # (n, B, N)
    H = rec[:, :, 32:]
    out = {}
    n = H.shape[0]
    nfft = 1 << (n + n // 2).bit_length()          # linear (unwrapped) correlation for every lag < n // 2
    for name, ref in (("own", H.sum(-1, keepdims=True)), ("P", rec[:, :, 0:16].sum(-1, keepdims=True))):
        z = H * np.conj(ref / np.maximum(np.abs(ref), 1e-12))
        z = z / np.maximum(np.abs(z), 1e-12)
        acc = np.zeros(n // 2)
        for b in range(z.shape[1]):                 # per copy: sum over sites of sum_t z[t + k] conj(z[t])
            f = np.fft.fft(z[:, b, :], nfft, axis=0)
            acc += np.real(np.fft.ifft(f * np.conj(f), axis=0)[:n // 2].sum(axis=1))
        A = acc / (z.shape[1] * z.shape[2] * (n - np.arange(n // 2)))   # unbiased: each lag by its own term count
        below = np.nonzero(A <= 1.0 / math.e)[0]
        tau = None if len(below) == 0 else float(below[0] * CERT_EVERY * org.phys.dt)
        out[name] = {"tau_e_tu": tau, "tau_e_canon": None if tau is None else tau * D_eff,
                     "A_at": {int(t): float(A[int(t / (CERT_EVERY * org.phys.dt))]) for t in (1, 3, 10, 30, 100)
                              if int(t / (CERT_EVERY * org.phys.dt)) < len(A)}}
    a2 = np.abs(H) ** 2
    out["mean_a2"] = float(a2.mean())
    out["engaged_any_module"] = float(np.mean(np.abs(H).max(-1) > 0.526))
    return out


def run_task(org, w_warm, world, task, control, seed, per_class):
    X4, A, B_, Y = world.cues("A")[:4], world.cues("A")[4], world.cues("A")[5], world.cues("B")[0]
    n_cls = 2 if task == "T3" else 4
    labels = np.repeat(np.arange(n_cls), per_class)
    sub = LivingSubstrate(org, w_warm[:len(labels)].copy())
    prng, dyn = np.random.default_rng([seed, 11, ord(task[1])]), np.random.default_rng([seed, 13, ord(task[1])])
    if task == "T3":
        for ids in (np.where(labels == 0, A, B_), np.where(labels == 0, B_, A)):
            sub.run(INP, *present(world, ids, prng, False), rng=dyn)
            sub.run(GAP, rng=dyn)
    else:
        sub.run(INP, *present(world, np.array(X4)[labels], prng, False), rng=dyn)
        sub.run(GAP, rng=dyn)
    if control == "swap":
        sub.w = sub.w[np.random.default_rng([seed, 14]).permutation(len(labels))]
    if task in ("T2", "T3"):
        sub.run(INP, *present(world, np.full(len(labels), Y), prng, True), rng=dyn)
    if control == "p_reset":
        sub.w[:, 0:16] = init_state(np.random.default_rng([seed, 15]), len(labels), 16)
    states, t = {}, 0
    for d in DELAYS[task]:
        sub.run(d - t, rng=dyn)
        t = d
        states[d] = sub.w.copy()
    return states, labels, n_cls


def run_job(job):
    arm, seed, per_class, code = job
    t0 = time.time()
    org, world = build(arm, seed), make_bandit_world(seed)
    lattice = ARMS[arm][0] == "lattice"
    H = slice(32, org.N)
    _, far = lattice_sites()
    feats = {"H": (H, "both", "P"), "H_own": (H, "both", "own"), "H_phase_own": (H, "phase", "own"),
             "P": (slice(0, 16), "both", "P")}
    if lattice:
        feats["H_far_own"] = (far, "phase", "own")
    control_feats = {"swap": ("H", "H_own", "H_far_own"), "p_reset": ("H_own", "H_phase_own", "H_far_own")}
    w_warm = warm_state(org, lattice, seed, 4 * per_class)
    a2 = float(np.mean(np.abs(w_warm[:, 32:]) ** 2))
    res = {"arm": arm, "seed": seed, "code": code, "K": coupling(arm), "mean_a2_H": a2,
           "beta_eff": beta_eff(org, coupling(arm), w_warm) if lattice else 0.0, "D_eff": T / a2,
           "certificate": certificate(org, w_warm, seed, T / a2)}
    for task in ("T1", "T2", "T3"):
        for control in ("native", "swap", "p_reset"):
            states, y, n_cls = run_task(org, w_warm, world, task, control, seed, per_class)
            for d, w in states.items():
                folds = lambda: np.random.default_rng([seed, 99, ord(task[1]), d])  # noqa: E731
                for fname, (units, kind, ref) in feats.items():
                    if control != "native" and fname not in control_feats[control]:
                        continue
                    res[f"{task}|{control}|{fname}|{d}"] = cv_accuracy(features(w, units, kind, ref), y, n_cls, folds())
                if control == "native":
                    perm = np.random.default_rng([seed, 98, ord(task[1]), d]).permutation(y)
                    res[f"{task}|shuffled|H_own|{d}"] = cv_accuracy(features(w, H, "both", "own"), perm, n_cls, folds())
    res["seconds"] = round(time.time() - t0, 1)
    return res


def overtone(r, chance=0.25):
    for d in DELAYS["T2"]:
        if d >= 300 and r[f"T2|native|H|{d}"] - max(chance, r[f"T2|swap|H|{d}"]) >= 0.10 \
                and r[f"T2|p_reset|H_own|{d}"] >= chance + 0.10:
            return True
    return False


def summarize(rows, arms):
    for arm in arms:
        rr = [r for r in rows if r["arm"] == arm]
        if not rr:
            continue
        m = lambda key: np.mean([r[key] for r in rr if key in r])  # noqa: E731
        cert = [r["certificate"] for r in rr]
        taus = [c["own"]["tau_e_tu"] for c in cert]
        tau_txt = "censored" if any(t is None for t in taus) else f"{np.mean(taus):.1f} tu"
        print(f"\n## {arm} ({len(rr)} organisms): <a^2>_H {np.mean([r['mean_a2_H'] for r in rr]):.3f}"
              f" beta_eff {np.mean([r['beta_eff'] for r in rr]):.3f} | free A(t) 1/e (own ref) {tau_txt}"
              f" (censored {sum(t is None for t in taus)}/{len(rr)}), A(10 tu) {np.mean([c['own']['A_at'][10] for c in cert]):.3f}"
              f" A(100 tu) {np.mean([c['own']['A_at'][100] for c in cert]):.3f} | engaged {np.mean([c['engaged_any_module'] for c in cert]):.2f}")
        for task in ("T1", "T2", "T3"):
            for cond, f in (("native", "H"), ("native", "H_own"), ("native", "H_phase_own"), ("native", "P"),
                            ("native", "H_far_own"), ("swap", "H"), ("swap", "H_own"), ("p_reset", "H_own"),
                            ("p_reset", "H_far_own"), ("shuffled", "H_own")):
                if f"{task}|{cond}|{f}|0" not in rr[0]:
                    continue
                print(f"  {task} {cond:8s} {f:12s} " + " ".join(f"{m(f'{task}|{cond}|{f}|{d}'):.3f}" for d in DELAYS[task]))
        ret = [(r["T2|native|H_own|3000"] - 0.25) / max(r["T2|native|H_own|300"] - 0.25, 1e-9) for r in rr]
        hits = sum(overtone(r) for r in rr)
        print(f"  T2 retention R(3000:300) H_own: mean {np.mean(ret):.2f} | overtone {hits}/{len(rr)} "
              f"{'YES' if hits >= int(np.ceil(0.75 * len(rr))) else 'no'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--seeds", default=",".join(str(s) for s in range(101, 109)))
    ap.add_argument("--per-class", type=int, default=128)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--out", default=OUT_DEFAULT)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    code = code_version()
    print("code:", code, flush=True)
    arms = a.arms.split(",")
    lat_first = sorted(arms, key=lambda x: ARMS[x][0] != "lattice")          # the slow arms first
    jobs = [(arm, int(s), a.per_class, code) for arm in lat_first for s in a.seeds.split(",")]
    rows = []
    with mp.get_context("spawn").Pool(min(a.workers, 8, len(jobs))) as pool:
        for r in pool.imap_unordered(run_job, jobs):
            rows.append(r)
            with open(os.path.join(a.out, f"{r['arm']}_{r['seed']}.json"), "w") as f:
                json.dump(r, f, indent=1)
            print(f"done {r['arm']:10s} {r['seed']} ({r['seconds']}s)", flush=True)
    summarize(rows, arms)


if __name__ == "__main__":
    main()
