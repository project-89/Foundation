#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (bug hunt). Check (1) at FULL scale: A1's learning curve vs NEAR-EXACT
gradient descent on the SAME energy family, same init, same stream, same eta, lam.

A1_replica (the run): per sample, 32 persistent clamped replicas + 32 persistent free chains,
25 + 25 steps (1 time unit), update eta (C_c - C_f) - eta lam theta.

NEAR-EXACT learner (this script; not a stage-1 arm): the same energy (negloop EnergyModel), the
same update law (a1_update == ContrastLearner._update), same init params (A1 learner params0 for
the same learner seed), same stream order, same per-sample step size. Only the ESTIMATOR differs:
  * mini-batches of MB = 10 consecutive stream samples, update with eta * MB (same per-sample rate;
    the decay term likewise eta * MB * lam);
  * clamped statistics: for each sample, 8 replicas with FRESH uniform hidden phases, 150 burn +
    100 measured steps (hidden fully relaxed given the clamped visible);
  * free statistics: 128 persistent chains advanced 500 steps (10 time units, >> the measured mode
    switching time ~0.5 t.u. at trained couplings) before 250 measured steps, so the negative phase
    is an equilibrium sample of the CURRENT parameters (no PCD lag).
Evaluation: the shared predict protocol (sampling.predict_oscillator), VAL sets only (T3: val and
the diagnostics-only val_heldout; T2: each world's val). At the end: rms of the true gradient
(precise clamped vs fresh-chain equilibrium) as a convergence diagnostic, for both learners'
final params where available.
usage: d8_nearexact.py TASK [--seed 0] [--hp JSON] [--tag x]
"""
import argparse
import json
import time

import numpy as np

import common as C
from negloop.body import EnergyModel, copy_params
from tiny_exact import a1_update

ap = argparse.ArgumentParser()
ap.add_argument("task")
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--hp", default=None)
ap.add_argument("--tag", default="sel")
ap.add_argument("--mb", type=int, default=10)
args = ap.parse_args()
t0 = time.perf_counter()
tk = C.task(args.task)
hp = json.loads(args.hp) if args.hp else dict(C.SEL[args.task])
nv = tk["n_vis"]
ref = C.ARMS["A1_replica"](nv, dict(hp), args.seed)
p = copy_params(ref.params0)
N = ref.N
eta, lam, MB = float(hp["eta"]), float(hp["lam"]), args.mb
rng = np.random.default_rng(np.random.SeedSequence([args.seed, 808]))
stream = tk["train_stream"]
iu = np.triu_indices(N, 1)
ns = np.sqrt(2 * 0.02)


def em(model, th, n, free=None, meas_from=None, every=5):
    z = np.exp(1j * th)
    Cm = np.zeros((N, N), dtype=complex); m = np.zeros(N, dtype=complex); cnt = 0
    for s in range(n):
        d = -model.grad_z(z) * 0.02 + ns * rng.standard_normal(th.shape)
        th = th + (d if free is None else d * free)
        z = np.exp(1j * th)
        if meas_from is not None and s >= meas_from and (s - meas_from) % every == 0:
            Cm += z.T @ np.conj(z); m += z.sum(0); cnt += len(z)
    return th, (Cm / max(cnt, 1), m / max(cnt, 1))


def clamped(model, X, R=8, nb=150, nm=100):
    th = rng.uniform(-np.pi, np.pi, (len(X) * R, N))
    th[:, :nv] = np.repeat(X, R, axis=0)
    free = np.ones_like(th); free[:, :nv] = 0
    _, st = em(model, th, nb + nm, free=free, meas_from=nb)
    return st


free_th = rng.uniform(-np.pi, np.pi, (128, N))


def evaluate(pp):
    row = {}
    if args.task == "T2":
        for w in ("A", "B", "Aprime"):
            s, _ = C.bits_params(pp, nv, tk["val_sets"][w], tk["priors"][w], 16, C.rng_val(0))
            row["val_" + w] = s["bits"]
    else:
        s, _ = C.bits_params(pp, nv, tk["val"], tk["prior"], 16, C.rng_val(0))
        row["val"] = s["bits"]
        if args.task == "T3":
            s, _ = C.bits_params(pp, nv, tk["val_heldout"], tk["prior"], 16, C.rng_val(0))
            row["val_heldout"] = s["bits"]
    return row


def true_grad_rms(pp, nsamp=1500):
    model = EnergyModel(pp)
    w = tk["worlds"]["train"] if args.task == "T3" else tk["world"]
    X = w.sample(nsamp, np.random.default_rng(55))
    Cc, mc = clamped(model, X, R=4, nb=300, nm=300)
    _, (Cf, mf) = em(model, rng.uniform(-np.pi, np.pi, (256, N)), 1000 + 3000, meas_from=1000, every=10)
    g = np.concatenate([(Cc - Cf).real[iu], (Cc - Cf).imag[iu], (mc - mf).real, (mc - mf).imag])
    return float(np.sqrt(np.mean(g ** 2)))


CPS = {"T2": [500, 1000, 1500, 2000, 2500, 3000]}.get(args.task, [500, 1000, 1500, 2000, 3000])
out = {"task": args.task, "hp": hp, "seed": args.seed, "mb": MB, "curve": []}
i = 0
for cp in CPS:
    while i < cp:
        X = stream[i:i + MB]
        model = EnergyModel(p)
        Cc, mc = clamped(model, X)
        free_th, (Cf, mf) = em(model, free_th, 500 + 250, meas_from=500)
        p = a1_update(p, Cc - Cf, mc - mf, eta * len(X), lam)
        i += len(X)
    row = {"n": cp, "t": time.perf_counter() - t0, **evaluate(p),
           "max_abs": {k: float(np.max(np.abs(v))) for k, v in p.items() if v is not None}}
    out["curve"].append(row)
    print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()}), flush=True)
out["true_grad_rms_final_nearexact"] = true_grad_rms(p)
try:
    a1p = C.load(f"params_{args.task}_{args.tag}.pkl")
    if args.seed == 0 and 3000 in a1p:
        out["true_grad_rms_final_A1"] = true_grad_rms(a1p[3000])
except FileNotFoundError:
    pass
print("true-gradient rms at n=3000: near-exact", out["true_grad_rms_final_nearexact"],
      "A1", out.get("true_grad_rms_final_A1"), flush=True)
C.save(f"params_nearexact_{args.task}_{args.tag}_s{args.seed}.pkl", p)
out["wall_s"] = time.perf_counter() - t0
C.dump_json(f"d8_nearexact_{args.task}_{args.tag}_s{args.seed}.json", out)
print("done", out["wall_s"], flush=True)
