#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (bug hunt). Checks (1), (5), (6) on TINY worlds where everything is exact.

Tiny worlds (same PrototypeWorld class, kappa 4, kappa_cue 8, 16 bins):
  tT1: n_vis 4, one block, P 4 prototypes; targets (2, 3)
  tT3: n_vis 4, blocks {0,1},{2,3}, P 4 per block, a held-out Latin transversal (4 combos),
       12 train combos; targets (1, 3) (one per block)
Model: A1 family, n_hid 1 (exactly A1's family), plus RBM-structured n_hid 2/4 subfamilies.

 (0) engine validation vs brute-force 4-D grid (n_vis 3 + 1 hidden) using negloop's EnergyModel
 (1) A1_replica (the run's code, selected-style hp: eta .02, lam 1e-4, init .5, R 32, 25/25, dt .02)
     vs an EXACT-statistics online learner (same init, stream, eta, lam; exact clamped hidden
     posterior and exact model statistics each step): exact KL, NLL and exact-predictive bits
     along the stream.
 (1b) trained-regime gradient check: at A1's final params, A1's own estimator (contrast_estimate,
     training windows, persistent chains, one x per window as in observe) averaged over 3000
     windows vs the exact expected gradient E_world[clamped] - E_model[free]; batch-mean SEs.
 (3t) predict protocol at the trained tiny params: Langevin RB protocol vs exact predictive.
 (5) capacity: full-batch exact-gradient (Adam) fits of KL(world || model) on tT3's TRAIN world and
     on its FACTORIZED world (all 16 combos), n_hid 0/1/2/4; exact-predictive bits on in-dist
     and held-out val sets, against the Bayes ceilings.
"""
import sys
import time

import numpy as np
from scipy.special import logsumexp

import common as C
from negloop.body import EnergyModel, copy_params
from negloop.metrics import empirical_prior, info_summary, torus_grid
from negloop.sampling import predict_oscillator
from negloop.world import PrototypeWorld
from tiny_exact import TinyExact, a1_update

t0 = time.perf_counter()
MODE = sys.argv[1]                 # online_tT1 | online_tT3 | capacity_<n_hid>
GRID = 20
OUT = {"mode": MODE, "grid": GRID}
rs = np.random.default_rng(np.random.SeedSequence([2026, 922]))


def log(*a):
    print(f"[{time.perf_counter() - t0:7.1f}s]", *a, flush=True)


# ---------------------------------------------------------------------------- (0) validation
def validate():
    nv, nh = 3, 1
    N = nv + nh
    r = np.random.default_rng(3)
    K = np.triu(r.normal(0, 1.2, (N, N)), 1); K = K + K.T
    L = np.triu(r.normal(0, 1.2, (N, N)), 1); L = L - L.T
    h = r.normal(0, 0.8, N) + 1j * r.normal(0, 0.8, N)
    p = {"K": K, "L": L, "J": None, "h": h}
    G = 32
    X = torus_grid(N, G)
    E = EnergyModel(p).energy(X)
    lw = (-E).reshape(G ** nv, G)
    lpv_bf = logsumexp(lw, axis=1)
    te = TinyExact(nv, nh, G)
    # torus_grid uses endpoint grid starting at -pi; TinyExact uses midpoints -> rebuild on same V
    Vg = torus_grid(nv, G)
    lpv, Ezh = te.logp_and_Ezh(p, np.exp(1j * Vg))
    d = (lpv - logsumexp(lpv)) - (lpv_bf - logsumexp(lpv_bf))
    # brute-force E[z_h | v]
    th = -np.pi + 2 * np.pi * np.arange(G) / G
    wc = np.exp(lw - logsumexp(lw, axis=1, keepdims=True))
    Ezh_bf = wc @ np.exp(1j * th)
    # brute-force model stats vs engine model stats
    w = np.exp(-E - logsumexp(-E))
    Zf = np.exp(1j * X)
    Cbf = (Zf * w[:, None]).T @ np.conj(Zf)
    mbf = (Zf * w[:, None]).sum(0)
    te.V = Vg; te.Z = np.exp(1j * Vg)
    Cex, mex = te.model_stats(p)
    res = {"max_abs_dlogp": float(np.max(np.abs(d))),
           "max_abs_dEzh": float(np.max(np.abs(Ezh[:, 0] - Ezh_bf))),
           "max_abs_dC": float(np.max(np.abs(Cbf - Cex))), "max_abs_dm": float(np.max(np.abs(mbf - mex)))}
    log("(0) engine vs brute force:", res)
    return res


if MODE == "online_tT1":
    OUT["validation"] = validate()


# ---------------------------------------------------------------------------- tiny worlds
def tiny_T1(seed=11):
    r = np.random.default_rng(seed)
    protos = r.uniform(-np.pi, np.pi, size=(4, 4))
    w = PrototypeWorld(4, [np.arange(4)], [protos], np.arange(4)[:, None], kappa=4.0, kappa_cue=8.0,
                       name="tT1")
    return {"world": w, "train_world": w, "tgt": np.array([2, 3]), "worlds": {"train": w}}


def tiny_T3(seed=12):
    r = np.random.default_rng(seed)
    blocks = [np.array([0, 1]), np.array([2, 3])]
    protos = [r.uniform(-np.pi, np.pi, size=(4, 2)) for _ in blocks]
    allc = np.array([(a, b) for a in range(4) for b in range(4)])
    sigma = r.permutation(4)
    held = {(a, int(sigma[a])) for a in range(4)}
    held_arr = np.array(sorted(held))
    train_arr = np.array([tuple(c) for c in allc if tuple(c) not in held])
    mk = lambda cmb, nm: PrototypeWorld(4, blocks, protos, cmb, kappa=4.0, kappa_cue=8.0, name=nm)
    wt, wh, wf = mk(train_arr, "train"), mk(held_arr, "held"), mk(allc, "fact")
    return {"world": wt, "train_world": wt, "tgt": np.array([1, 3]),
            "worlds": {"train": wt, "held": wh, "fact": wf}}


def eval_set(world, n, mask, seed):
    r = np.random.default_rng(seed)
    x = world.sample(n, r)
    cue = world.make_cues(x, mask, r)
    return (cue, mask.copy(), x[:, ~mask].copy())


def setup(tw, name):
    mask = np.ones(4, dtype=bool); mask[tw["tgt"]] = False
    stream = tw["train_world"].sample(3000, np.random.default_rng(np.random.SeedSequence([7, len(name)])))
    prior = empirical_prior(stream, tw["tgt"], 16)
    sets = {"val": eval_set(tw["train_world"], 300, mask, 101)}
    if "held" in tw["worlds"]:
        sets["val_heldout"] = eval_set(tw["worlds"]["held"], 300, mask, 102)
    Xval = tw["train_world"].sample(2000, np.random.default_rng(103))
    bayes = {}
    for sn, es in sets.items():
        for wn, w in tw["worlds"].items():
            bayes[f"{sn}|{wn}"] = info_summary(w.bayes_predict(es[0], es[1], 16), es[2], prior)["bits"]
    return mask, stream, prior, sets, Xval, bayes


def exact_bits(te, p, sets, prior):
    return {sn: info_summary(te.predictive(p, es[0], es[1]), es[2], prior)["bits"] for sn, es in sets.items()}


HP = {"eta": 0.02, "lam": 1e-4, "n_hid": 1, "init_scale": 0.5}
CPS = [100, 250, 500, 1000, 1500, 2000, 3000]

ONLINE = [("tT1", tiny_T1)] if MODE == "online_tT1" else [("tT3", tiny_T3)] if MODE == "online_tT3" else []
for name, twf in ONLINE:
    tw = twf()
    mask, stream, prior, sets, Xval, bayes = setup(tw, name)
    log(name, "Bayes ceilings", {k: round(v, 3) for k, v in bayes.items()})
    te = TinyExact(4, 1, GRID)
    res = {"bayes": bayes, "a1": [], "exact_online": []}
    # (1) A1_replica, the run's code
    lrn = C.ARMS["A1_replica"](4, dict(HP), 0)
    p_ex = copy_params(lrn.params0)
    i = 0
    for cp in CPS:
        while i < cp:
            lrn.observe(stream[i])
            # exact-statistics online learner, same sample, same rule, same init
            Cc, mc = te.clamped_stats(p_ex, stream[i][None, :])
            Cf, mf = te.model_stats(p_ex)
            p_ex = a1_update(p_ex, Cc - Cf, mc - mf, HP["eta"], HP["lam"])
            i += 1
        pa = lrn.body.params
        for tag, pp in (("a1", pa), ("exact_online", p_ex)):
            row = {"n": cp, "kl_bits": te.kl_bits(pp, tw["train_world"]),
                   "nll_val_bits": te.neg_loglik_bits(pp, Xval),
                   "bits": exact_bits(te, pp, sets, prior),
                   "max_abs_K": float(np.max(np.abs(pp["K"]))), "max_abs_L": float(np.max(np.abs(pp["L"]))),
                   "max_abs_h": float(np.max(np.abs(pp["h"])))}
            res[tag].append(row)
        log(name, cp, "A1 KL %.4f bits %s | exact-online KL %.4f bits %s" % (
            res["a1"][-1]["kl_bits"], {k: round(v, 3) for k, v in res["a1"][-1]["bits"].items()},
            res["exact_online"][-1]["kl_bits"], {k: round(v, 3) for k, v in res["exact_online"][-1]["bits"].items()}))
    # grid-resolution check at the final params
    te36 = TinyExact(4, 1, 36)
    res["grid_check_kl_G20_G36"] = [te.kl_bits(lrn.body.params, tw["train_world"]),
                                    te36.kl_bits(lrn.body.params, tw["train_world"])]
    # (3t) predict protocol vs exact predictive at A1's final params
    pa = copy_params(lrn.body.params)
    res["predict_protocol_vs_exact"] = {}
    for sn, es in sets.items():
        pr = predict_oscillator(pa, 4, es[0], es[1], 16, C.rng_val(0), 1.0, 0.02)
        ex = te.predictive(pa, es[0], es[1])
        res["predict_protocol_vs_exact"][sn] = {
            "protocol_bits": info_summary(pr, es[2], prior)["bits"],
            "exact_bits": info_summary(ex, es[2], prior)["bits"],
            "mean_abs_prob_diff": float(np.mean(np.abs(pr - ex))),
            "mean_tv": float(np.mean(0.5 * np.abs(pr - ex).sum(-1)))}
    log(name, "(3t) predict protocol vs exact:", res["predict_protocol_vs_exact"])
    # (1b) trained-regime gradient check of A1's estimator (training windows) at A1's final params
    Cw, mw = te.world_stats(pa, tw["train_world"])
    Cf, mf = te.model_stats(pa)
    g_exact = np.concatenate([(Cw - Cf).real[np.triu_indices(5, 1)], (Cw - Cf).imag[np.triu_indices(5, 1)],
                              (mw - mf).real, (mw - mf).imag])
    rw = np.random.default_rng(55)
    nwin = 3000
    G_est = np.zeros((nwin, len(g_exact)))
    for k in range(nwin):
        x = tw["train_world"].sample(1, rw)[0]
        sc, sf = lrn.contrast_estimate(np.broadcast_to(x, (lrn.R, 4)), 25, 25)
        G_est[k] = lrn.grad_vector(sc, sf, "complex", True)
    nb = 30
    bm = G_est.reshape(nb, -1, G_est.shape[1]).mean(1)
    est = G_est.mean(0)
    se = bm.std(0, ddof=1) / np.sqrt(nb)
    z = (est - g_exact) / np.maximum(se, 1e-12)
    # separate the clamped and free halves
    res["grad_check_trained"] = {
        "n_windows": nwin, "n_params": len(g_exact), "max_abs_z": float(np.max(np.abs(z))),
        "n_abs_z_gt_3": int(np.sum(np.abs(z) > 3)), "rms_exact": float(np.sqrt(np.mean(g_exact ** 2))),
        "rms_est_minus_exact": float(np.sqrt(np.mean((est - g_exact) ** 2))),
        "rms_se": float(np.sqrt(np.mean(se ** 2))),
        "cos_est_exact": float(est @ g_exact / (np.linalg.norm(est) * np.linalg.norm(g_exact) + 1e-300)),
        "z": z.tolist()}
    log(name, "(1b) trained-regime grad check:", {k: v for k, v in res["grad_check_trained"].items() if k != "z"})
    OUT[name] = res

# ---------------------------------------------------------------------------- (5) capacity, exact GD
def adam_fit(te, world, n_hid, iters=1500, lr=0.05, init_scale=0.1, seed=0, lam=0.0):
    N = 4 + n_hid
    r = np.random.default_rng(seed)
    K = np.triu(init_scale * r.standard_normal((N, N)), 1); K = K + K.T
    L = np.triu(init_scale * r.standard_normal((N, N)), 1); L = L - L.T
    K[4:, 4:] = 0; L[4:, 4:] = 0
    p = {"K": K, "L": L, "J": None, "h": np.zeros(N, dtype=complex)}
    mK = np.zeros_like(K); vK = np.zeros_like(K); mL = np.zeros_like(L); vL = np.zeros_like(L)
    mh = np.zeros(2 * N); vh = np.zeros(2 * N)
    b1, b2, eps = 0.9, 0.999, 1e-8
    for t in range(1, iters + 1):
        Cw, mw = te.world_stats(p, world)
        Cf, mf = te.model_stats(p)
        dC = Cw - Cf
        gK = dC.real - lam * p["K"]; gL = dC.imag - lam * p["L"]
        gh = np.concatenate([(mw - mf).real, (mw - mf).imag]) - lam * np.concatenate([p["h"].real, p["h"].imag])
        for g, m_, v_, key in ((gK, mK, vK, "K"), (gL, mL, vL, "L")):
            m_ *= b1; m_ += (1 - b1) * g; v_ *= b2; v_ += (1 - b2) * g * g
            step = lr * (m_ / (1 - b1 ** t)) / (np.sqrt(v_ / (1 - b2 ** t)) + eps)
            p[key] = p[key] + step
        p["K"] = 0.5 * (p["K"] + p["K"].T); np.fill_diagonal(p["K"], 0); p["K"][4:, 4:] = 0
        p["L"] = 0.5 * (p["L"] - p["L"].T); np.fill_diagonal(p["L"], 0); p["L"][4:, 4:] = 0
        mh *= b1; mh += (1 - b1) * gh; vh *= b2; vh += (1 - b2) * gh * gh
        sh = lr * (mh / (1 - b1 ** t)) / (np.sqrt(vh / (1 - b2 ** t)) + eps)
        p["h"] = p["h"] + sh[:N] + 1j * sh[N:]
    return p


CAP = [int(MODE.split("_")[1])] if MODE.startswith("capacity") else []
if CAP:
    tw = tiny_T3()
    mask, stream, prior, sets, Xval, bayes = setup(tw, "tT3")
    cap = {"bayes": bayes, "fits": []}
for n_hid in CAP:
    te = TinyExact(4, n_hid, GRID)
    for wname in ("train", "fact"):
        best = None
        for seed in (0,):
            p = adam_fit(te, tw["worlds"][wname], n_hid, seed=seed, iters=800)
            kl = te.kl_bits(p, tw["worlds"][wname])
            if best is None or kl < best[0]:
                best = (kl, p, seed)
        kl, p, seed = best
        row = {"n_hid": n_hid, "fit_world": wname, "best_seed": seed, "kl_bits_fit_world": kl,
               "kl_bits_train_world": te.kl_bits(p, tw["worlds"]["train"]),
               "kl_bits_fact_world": te.kl_bits(p, tw["worlds"]["fact"]),
               "bits": exact_bits(te, p, sets, prior)}
        cap["fits"].append(row)
        log("(5) tT3 capacity", row)
if CAP:
    te36 = TinyExact(4, CAP[0], 36)
    cap["grid_check_note"] = "KL of the last fit at G=%d vs G=36: %.5f vs %.5f" % (
        GRID, te.kl_bits(p, tw["worlds"][wname]), te36.kl_bits(p, tw["worlds"][wname]))
    OUT["capacity_tT3"] = cap
OUT["wall_s"] = time.perf_counter() - t0
C.dump_json(f"d3_tiny_{MODE}.json", OUT)
log("done")
