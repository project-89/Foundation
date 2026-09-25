#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (bug hunt). Tiny T2 (world switch A -> B -> A') with exact statistics.

Does A1_replica's persistent-chain estimator track the EXACT-statistics online learner through a
world switch (where persistent free chains are most likely to lag behind the parameters)?
Tiny worlds: n_vis 4, P 4, kappa 4 (A, B fresh, A' = A with 2 prototypes redrawn); targets (2, 3);
model n_hid 1 (exactly A1's family). Stream 1000 A + 1000 B + 1000 A'. hp: eta from argv
(0.005 = T2-selected, 0.02 = T1/T3-selected), lam 1e-4, init 0.5, the run's replica schedule.
Also: at n = 2000 and 2500, the learner's persistent free-chain statistics vs the exact model
statistics (does the negative phase lag the parameters?).
usage: d4_tiny_T2.py ETA
"""
import sys
import time

import numpy as np

import common as C
from negloop.body import copy_params
from negloop.metrics import empirical_prior, info_summary
from negloop.world import PrototypeWorld
from tiny_exact import TinyExact, a1_update

eta = float(sys.argv[1])
t0 = time.perf_counter()


def log(*a):
    print(f"[{time.perf_counter() - t0:7.1f}s]", *a, flush=True)


r = np.random.default_rng(21)
mk = lambda pr, nm: PrototypeWorld(4, [np.arange(4)], [pr], np.arange(4)[:, None], kappa=4.0, kappa_cue=8.0, name=nm)
pA = r.uniform(-np.pi, np.pi, (4, 4)); pB = r.uniform(-np.pi, np.pi, (4, 4))
pAp = pA.copy(); rev = r.choice(4, 2, replace=False); pAp[rev] = r.uniform(-np.pi, np.pi, (2, 4))
W = {"A": mk(pA, "A"), "B": mk(pB, "B"), "Aprime": mk(pAp, "Aprime")}
mask = np.array([True, True, False, False])
rs = np.random.default_rng(np.random.SeedSequence([7, 2]))
segs = [W["A"].sample(1000, rs), W["B"].sample(1000, rs), W["Aprime"].sample(1000, rs)]
stream = np.concatenate(segs)
priors = {k: empirical_prior(s, [2, 3], 16) for k, s in zip(("A", "B", "Aprime"), segs)}
sets = {}
for k, w in W.items():
    rr = np.random.default_rng(300 + len(k))
    x = w.sample(300, rr)
    sets[k] = (w.make_cues(x, mask, rr), mask.copy(), x[:, 2:].copy())
bayes = {k: info_summary(W[k].bayes_predict(sets[k][0], mask, 16), sets[k][2], priors[k])["bits"] for k in W}
log("Bayes", bayes)
te = TinyExact(4, 1, 20)
HP = {"eta": eta, "lam": 1e-4, "n_hid": 1, "init_scale": 0.5}
lrn = C.ARMS["A1_replica"](4, dict(HP), 0)
p_ex = copy_params(lrn.params0)
OUT = {"eta": eta, "bayes": bayes, "rows": [], "neg_phase_lag": []}
CPS = [250, 500, 1000, 1250, 1500, 2000, 2250, 2500, 3000]
i = 0
for cp in CPS:
    while i < cp:
        lrn.observe(stream[i])
        Cc, mc = te.clamped_stats(p_ex, stream[i][None, :])
        Cf, mf = te.model_stats(p_ex)
        p_ex = a1_update(p_ex, Cc - Cf, mc - mf, eta, HP["lam"])
        i += 1
    row = {"n": cp}
    for tag, pp in (("a1", lrn.body.params), ("exact_online", p_ex)):
        row[tag] = {k: info_summary(te.predictive(pp, *sets[k][:2]), sets[k][2], priors[k])["bits"] for k in W}
        row[tag]["kl_to_current_world"] = te.kl_bits(pp, W[("A", "B", "Aprime")[min((cp - 1) // 1000, 2)]])
    OUT["rows"].append(row)
    log(cp, "A1", {k: round(v, 3) for k, v in row["a1"].items()}, "| exact", {k: round(v, 3) for k, v in row["exact_online"].items()})
    if cp in (1000, 1250, 2000, 2250, 2500, 3000):
        # persistent free chains' state vs the exact model at the CURRENT A1 params
        pa = lrn.body.params
        Cf_ex, mf_ex = te.model_stats(pa)
        z = np.exp(1j * lrn.body.theta[lrn.free_rows])
        Cp = (z.T @ np.conj(z)) / len(z)
        mp = z.mean(0)
        # expected sampling error of 32 independent exact draws is ~ 1/sqrt(32) per entry
        dv = np.abs(Cp[:4, :4] - Cf_ex[:4, :4])[np.triu_indices(4, 1)]
        OUT["neg_phase_lag"].append({"n": cp, "mean_abs_dC_vis_pairs": float(dv.mean()),
                                     "mean_abs_dm_vis": float(np.abs(mp[:4] - mf_ex[:4]).mean()),
                                     "iid32_expected_mean_abs": float(np.sqrt(np.pi / 4) / np.sqrt(32) * 1.0)})
        log("   neg-phase lag", OUT["neg_phase_lag"][-1])
OUT["wall_s"] = time.perf_counter() - t0
C.dump_json(f"d4_tiny_T2_eta{eta}.json", OUT)
log("done")
