#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (bug hunt). Checks (2) and (3) at the TRAINED full-scale couplings.

Loads the A1_replica learner retrained by d1 (selected hp, learner seed 0, n = 3000; its test
score reproduces the frozen JSON bit-for-bit) and measures, at its final parameters:
 (3) predict protocol convergence on VAL sets (T3: val and val_heldout): standard protocol (two
     rng seeds) vs a 40x longer one (64 chains, 2000 burn + 2000 samples) vs dt 0.005 (same time
     span) vs the histogram estimator; per-item total-variation distances.
 (2a) fresh free chains (256, 400 time units): occupancy of the world's combos (nearest combo by
     world posterior on all 6 coords), label switching rate, R-hat of visible statistics.
 (2b) the learner's OWN persistent free chains continued at frozen params with the training
     window (50 steps): label switches per window; their occupancy at the end of training.
 (2c) gradient bias at trained params: A1's estimator (the learner's contrast_estimate on the
     training windows, 3000 windows, fresh world samples) vs a PRECISE gradient (clamped: each
     sample's hidden relaxed from uniform for 300 + measured 300 steps, 4 replicas; free: 256
     fresh chains, 2000 burn + 8000 measured steps); also dt 0.005 free statistics (EM bias).
usage: d2_mixing.py TASK [TAG]
"""
import sys
import time

import numpy as np

import common as C
from negloop.body import EnergyModel, copy_params
from negloop.metrics import info_summary
from negloop.sampling import predict_oscillator

task_name = sys.argv[1]
tag = sys.argv[2] if len(sys.argv) > 2 else "sel"
t0 = time.perf_counter()


def log(*a):
    print(f"[{time.perf_counter() - t0:7.1f}s]", *a, flush=True)


tk = C.task(task_name)
lrn = C.load(f"learner_{task_name}_{tag}.pkl")
p = copy_params(lrn.body.params)
nv, N = tk["n_vis"], lrn.N
model = EnergyModel(p)
OUT = {"task": task_name, "tag": tag, "N": N,
       "max_abs": {k: float(np.max(np.abs(v))) for k, v in p.items() if v is not None}}
world_cls = tk["worlds"]["factorized"] if task_name == "T3" else tk["world"]
train_combos = set(map(tuple, tk["train_combos"])) if task_name == "T3" else None

# ---------------------------------------------------------------- (3) predict protocol
sets = {"val": (tk["val"], tk["prior"])}
if task_name == "T3":
    sets["val_heldout"] = (tk["val_heldout"], tk["prior"])
protos = {
    "standard_rng0": ({}, 0), "standard_rng1": ({}, 1),
    "long_64ch_2000_2000": ({"n_chains": 64, "n_burn": 2000, "n_samp": 2000, "thin": 10}, 0),
    "histogram_std": ({"estimator": "histogram"}, 0),
}
OUT["predict"] = {}
for sn, (es, prior) in sets.items():
    cue, mask, tg = es
    probs = {}
    for pn, (ov, seed) in protos.items():
        r = np.random.default_rng(np.random.SeedSequence([0, 5, 0])) if seed == 0 else np.random.default_rng(4242)
        probs[pn] = predict_oscillator(p, nv, cue, mask, 16, r, 1.0, 0.02, ov or None)
    probs["dt0.005_same_time"] = predict_oscillator(p, nv, cue, mask, 16, np.random.default_rng(99), 1.0, 0.005,
                                                    {"n_burn": 800, "n_samp": 800, "thin": 40})
    res = {pn: info_summary(pr, tg, prior) for pn, pr in probs.items()}
    tv = lambda a, b: float(np.mean(0.5 * np.abs(probs[a] - probs[b]).sum(-1)))
    OUT["predict"][sn] = {"bits": {k: v["bits"] for k, v in res.items()},
                          "per_coord": {k: v["per_coord"] for k, v in res.items()},
                          "tv_std0_vs_std1": tv("standard_rng0", "standard_rng1"),
                          "tv_std0_vs_long": tv("standard_rng0", "long_64ch_2000_2000"),
                          "tv_long_vs_dt005": tv("long_64ch_2000_2000", "dt0.005_same_time"),
                          "tv_std0_vs_hist": tv("standard_rng0", "histogram_std")}
    log("(3)", sn, OUT["predict"][sn])


# ---------------------------------------------------------------- helpers
def em_run(theta, n_steps, dt, rng, free=None, on=None, every=1):
    noise = np.sqrt(2.0 * dt)
    z = np.exp(1j * theta)
    for s in range(n_steps):
        g = model.grad_z(z)
        d = -g * dt + noise * rng.standard_normal(theta.shape)
        if free is not None:
            d = d * free
        theta = theta + d
        z = np.exp(1j * theta)
        if on is not None and (s + 1) % every == 0:
            on(s, theta, z)
    return theta


MU = world_cls.mu                              # (n_combos, nv)


def labels(theta_vis):
    """Nearest combo: argmax_c sum_i cos(theta_i - mu_ci) (= MAP under equal-weight VM(kappa))."""
    s = np.cos(np.asarray(theta_vis)[:, None, :] - MU[None]).sum(-1)
    return np.argmax(s, axis=1), s.max(1)


combos = world_cls.combos


def occupancy(lab):
    c = np.bincount(lab.ravel(), minlength=len(combos)) / lab.size
    out = {"per_combo": c.tolist()}
    if task_name == "T3":
        held = np.array([tuple(cb) not in train_combos for cb in combos])
        out["mass_on_heldout_combos"] = float(c[held].sum())
        out["mass_on_train_combos"] = float(c[~held].sum())
    return out


# ---------------------------------------------------------------- (2a) fresh free chains
rng = np.random.default_rng(7)
B = 256
th = rng.uniform(-np.pi, np.pi, (B, N))
rec_lab, rec_stat = [], []


def on_rec(s, theta, z):
    lab, _ = labels(np.angle(z[:, :nv]))
    rec_lab.append(lab)
    rec_stat.append(np.concatenate([z[:, :nv].real, z[:, :nv].imag], axis=1))


th = em_run(th, 20000, 0.02, rng, on=on_rec, every=10)
L = np.array(rec_lab)            # (2000, B)
S = np.array(rec_stat)           # (2000, B, 2nv)
burn = 200                       # 2000 steps = 40 time units
Lb, Sb = L[burn:], S[burn:]
switch = np.mean(Lb[1:] != Lb[:-1])
# R-hat (Gelman-Rubin) over chains for each visible statistic, second half
half = Sb[len(Sb) // 2:]
n_ = half.shape[0]
cm = half.mean(0)                # (B, 2nv)
cv = half.var(0, ddof=1)
Bv = n_ * cm.var(0, ddof=1)
W = cv.mean(0)
rhat = np.sqrt(((n_ - 1) / n_ * W + Bv / n_) / W)
# per-chain distinct labels visited
distinct = np.array([len(np.unique(Lb[:, b])) for b in range(B)])
OUT["fresh_free"] = {"n_chains": B, "time_units": 400, "record_every_steps": 10,
                     "label_switch_prob_per_record": float(switch),
                     "mean_records_between_switches": float(1 / max(switch, 1e-12)),
                     "rhat_visible_max": float(rhat.max()), "rhat_visible_median": float(np.median(rhat)),
                     "distinct_labels_per_chain_mean": float(distinct.mean()),
                     "distinct_labels_per_chain_min": int(distinct.min()),
                     "occupancy": occupancy(Lb)}
log("(2a) fresh free chains", {k: v for k, v in OUT["fresh_free"].items() if k != "occupancy"})
log("(2a) occupancy", OUT["fresh_free"]["occupancy"])

# data occupancy for reference
xs = tk["train_stream"]
dl, _ = labels(xs)
OUT["train_stream_occupancy"] = occupancy(dl)

# ---------------------------------------------------------------- (2b) the learner's persistent free chains
body = lrn.body
fr = lrn.free_rows
lab0, _ = labels(body.theta[fr][:, :nv])
OUT["persistent_free_end_of_training"] = occupancy(lab0[None, :])
switches = []
labs = [lab0]
for w in range(300):
    body.run(50, 0)
    lb, _ = labels(body.theta[fr][:, :nv])
    labs.append(lb)
labs = np.array(labs)
OUT["persistent_free_frozen"] = {"windows": 300, "switch_prob_per_window": float(np.mean(labs[1:] != labs[:-1])),
                                 "occupancy": occupancy(labs)}
log("(2b) persistent chains", OUT["persistent_free_frozen"]["switch_prob_per_window"],
    OUT["persistent_free_end_of_training"])

# ---------------------------------------------------------------- (2c) gradient bias at trained params
lrn2 = C.load(f"learner_{task_name}_{tag}.pkl")      # fresh copy: persistent state as at end of training
wtrain = tk["worlds"]["train"] if task_name == "T3" else tk["world"]
rw = np.random.default_rng(55)
nwin = 3000
Xw = wtrain.sample(nwin, rw)
G_est = np.zeros((nwin, lrn2.n_params()))
for k in range(nwin):
    sc, sf = lrn2.contrast_estimate(np.broadcast_to(Xw[k], (lrn2.R, nv)), 25, 25)
    G_est[k] = lrn2.grad_vector(sc, sf, "complex", True)
iu = np.triu_indices(N, 1)


def gvec(Cm, m):
    return np.concatenate([Cm.real[iu], Cm.imag[iu], m.real, m.imag])


# precise clamped: hidden relaxed from uniform, 300 burn + 300 measured, 4 replicas per sample
Rr = 4
th = rng.uniform(-np.pi, np.pi, (nwin * Rr, N))
th[:, :nv] = np.repeat(Xw, Rr, axis=0)
free = np.ones_like(th); free[:, :nv] = 0
Cc = np.zeros((N, N), dtype=complex); mc = np.zeros(N, dtype=complex); cnt = [0]


def acc_c(s, theta, z):
    if s >= 300:
        Cc[:] += z.T @ np.conj(z); mc[:] += z.sum(0); cnt[0] += len(z)


em_run(th, 600, 0.02, rng, free=free, on=acc_c, every=5)
Cc /= cnt[0]; mc /= cnt[0]
# precise free: 256 fresh chains, 2000 burn + 8000 measured, dt 0.02 and dt 0.005
res_free = {}
for dt, nb, nm in ((0.02, 2000, 8000), (0.005, 8000, 32000)):
    Cf = np.zeros((N, N), dtype=complex); mf = np.zeros(N, dtype=complex); cf = [0]

    def acc_f(s, theta, z, nb=nb):
        if s >= nb:
            Cf[:] += z.T @ np.conj(z); mf[:] += z.sum(0); cf[0] += len(z)

    em_run(rng.uniform(-np.pi, np.pi, (256, N)), nb + nm, dt, rng, on=acc_f, every=10)
    res_free[dt] = (Cf / cf[0], mf / cf[0])
g_prec = gvec(Cc - res_free[0.02][0], mc - res_free[0.02][1])
g_prec_dt = gvec(Cc - res_free[0.005][0], mc - res_free[0.005][1])
est = G_est.mean(0)
nb_ = 30
se = G_est.reshape(nb_, -1, G_est.shape[1]).mean(1).std(0, ddof=1) / np.sqrt(nb_)
z = (est - g_prec) / np.maximum(se, 1e-12)
cos = lambda a, b: float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-300))
OUT["grad_bias"] = {"n_windows": nwin, "n_params": int(len(est)),
                    "rms_precise": float(np.sqrt(np.mean(g_prec ** 2))),
                    "rms_est": float(np.sqrt(np.mean(est ** 2))),
                    "rms_est_minus_precise": float(np.sqrt(np.mean((est - g_prec) ** 2))),
                    "rms_se_est": float(np.sqrt(np.mean(se ** 2))),
                    "frac_abs_z_gt_3": float(np.mean(np.abs(z) > 3)),
                    "cos_est_precise": cos(est, g_prec),
                    "rms_EM_bias_dt002_vs_dt0005": float(np.sqrt(np.mean((g_prec - g_prec_dt) ** 2))),
                    "cos_precise_dt002_vs_dt0005": cos(g_prec, g_prec_dt),
                    "rms_per_window_est": float(np.sqrt(np.mean(G_est ** 2)))}
log("(2c) gradient bias", OUT["grad_bias"])
OUT["wall_s"] = time.perf_counter() - t0
C.dump_json(f"d2_{task_name}_{tag}.json", OUT)
log("done")
