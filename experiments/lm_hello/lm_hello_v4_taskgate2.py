#!/usr/bin/env python3
"""
LM-HELLO v4 TASK GATE ROUND 2 -- the EVENT-LOCKED feature variant.

Implements docs/LM_HELLO_V4_TASKGATE2_PREREG_2026-07-19.md.  Round 1
(experiments/lm_hello/lm_hello_v4_taskgate.py) found ALL THREE BindTask candidates
GATE-FAIL-INFEASIBLE under the summary-only flux feature family (per-site phase read only at
the TERMINAL window; scalar summaries elsewhere) -- and diagnosed, but did not test, that this
may starve the readout of each scattered fact's specific value.  A companion fact (v3's own
calibration round 1) found the OPPOSITE failure mode on an easier task: a full per-site-per-
window family let a frozen random reservoir's oracle SATURATE the task, leaving no room.

THE BRACKET this file tests: summary-only -> starvation; full-everywhere -> saturation.  The
named middle (round 1's own recommendation): EVENT-LOCKED reads -- full per-site cos/sin phase
at each FACT's own presentation window (and the terminal window), summary features elsewhere.

NO LEARNER IS BUILT HERE.  BPTT is the feasibility CONTROL only (rounds 1-3 convention).
lm_hello.py / lm_hello_v2.py / lm_hello_v3.py / lm_hello_v4_taskgate.py are ALL READ-ONLY:
imported and reused, never edited.  BindTask, the substrate builders, the bars, and the
adjudicator are reused VERBATIM from round 1 (lm_hello_v4_taskgate) -- only the flux feature
family (the "locked_set" dial) is new code, in this file only.

Run:  ../../../.venv/bin/python lm_hello_v4_taskgate2.py --smoke   (machinery sanity + harness
                                                                     precondition; NOT the gate)
      ../../../.venv/bin/python lm_hello_v4_taskgate2.py --dev     (the dual gate, 5 cells x 3
                                                                     seeds, checkpointed;
                                                                     development-tier, D-TG2-5)
"""

import argparse
import json
import os
import sys
import threading
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP = os.path.join(_HERE, "..", "ep_kuramoto")
sys.path.insert(0, _EP)

import lm_hello_v3 as v3                  # noqa: E402  READ-ONLY reuse
import lm_hello_v4_taskgate as v4g        # noqa: E402  READ-ONLY reuse (round 1: BindTask, substrates,
                                           #             oracle_probe template, bars, adjudicator)
import binding_by_relaxation as bbr       # noqa: E402  READ-ONLY reuse (cited for K_CRIT provenance only;
                                           #             the actual medium builders are called via v4g)

PREREG = "docs/LM_HELLO_V4_TASKGATE2_PREREG_2026-07-19.md"
RESULTS_JSON = os.path.join(_HERE, "lm_hello_v4_taskgate2_results.json")

wrap = v3.wrap


def _watchdog():
    """psutil watchdog (mandatory on this box): available < 6 GiB -> os._exit(1)."""
    try:
        import psutil
    except ImportError:
        return
    while True:
        if psutil.virtual_memory().available / 2**30 < 6.0:
            print("[watchdog] available memory < 6 GiB - os._exit(1)", flush=True)
            os._exit(1)
        time.sleep(5)


# ================================================================================================
# THE FEATURE-FAMILY DIAL (prereg SS4) -- the only new axis this round adds.  BindTask, the
# substrates, the bars, and the adjudicator are all imported unmodified from v4g (round 1).
# ================================================================================================
FAMILIES = ("summary_only", "event_locked")

# Cells run this round (prereg SS4 table): 2x2 (BIND3/BIND4 x both families) + BIND4-DEEP with
# event_locked only (BIND4-DEEP/summary_only is CITED from round 1's results, not re-run, D-TG2-4).
CELLS = [
    ("BIND3", "summary_only"), ("BIND3", "event_locked"),
    ("BIND4", "summary_only"), ("BIND4", "event_locked"),
    ("BIND4-DEEP", "event_locked"),
]

# Round-1 cited numbers for BIND4-DEEP/summary_only (D-TG2-4; NOT re-run -- byte-identical family
# to round 1's own measurement of that exact cell).  Transcribed VERBATIM, all 3 seeds, from
# experiments/lm_hello/lm_hello_v4_taskgate_results.json (round 1, committed 0492c12) -- read in
# full this session -- so the leave-one-seed-out adjudicator can run on it exactly like a fresh
# cell.  (Corrected 2026-07-19: an earlier draft of this dict mistakenly transcribed only 1 of the
# 3 seeds with placeholder diag values; fixed before any results doc was written, caught by
# recomputing the per-seed mean against the round-1 results doc's own table and finding a
# mismatch -- CLEAN_RIG "never cite what you haven't verified.")
BIND4_DEEP_SUMMARY_ONLY_CITED = {
    "source": "experiments/lm_hello/lm_hello_v4_taskgate_results.json (round 1, committed 0492c12)",
    "per_seed": [
        {"majority": 0.23333333333333334, "pooled": 0.23333333333333334, "bptt": 0.15333333333333332,
         "oracle_random_acc": 0.16111111111111112, "oracle_structured_acc": 0.19722222222222222,
         "oracle_random_diag": {"acc": 0.16111111111111112, "pred_max": 0.33611111111111114,
                                 "n_distinct_pred": 5, "feat_std": 1350307.1341249894},
         "oracle_structured_diag": {"acc": 0.19722222222222222, "pred_max": 0.225,
                                     "n_distinct_pred": 5, "feat_std": 0.9858456318776015}},
        {"majority": 0.2111111111111111, "pooled": 0.20277777777777778, "bptt": 0.18,
         "oracle_random_acc": 0.18888888888888888, "oracle_structured_acc": 0.18888888888888888,
         "oracle_random_diag": {"acc": 0.18888888888888888, "pred_max": 0.25555555555555554,
                                 "n_distinct_pred": 5, "feat_std": 3882133.010188137},
         "oracle_structured_diag": {"acc": 0.18888888888888888, "pred_max": 0.2222222222222222,
                                     "n_distinct_pred": 5, "feat_std": 0.9726784702764135}},
        {"majority": 0.20277777777777778, "pooled": 0.19444444444444445, "bptt": 0.15666666666666668,
         "oracle_random_acc": 0.17222222222222222, "oracle_structured_acc": 0.19166666666666668,
         "oracle_random_diag": {"acc": 0.17222222222222222, "pred_max": 0.275,
                                 "n_distinct_pred": 5, "feat_std": 0.987832164077218},
         "oracle_structured_diag": {"acc": 0.19166666666666668, "pred_max": 0.26666666666666666,
                                     "n_distinct_pred": 5, "feat_std": 1.0017729350901416}},
    ],
}


def locked_set_for(task, family):
    """The dial (prereg SS4): summary_only -> {T-1} (byte-identical to round 1 / v3's hardcoded
    terminal-only family).  event_locked -> fact_pos u {T-1} (the named middle setting)."""
    T = task.seq_len
    if family == "summary_only":
        return {T - 1}
    if family == "event_locked":
        return set(task.fact_pos) | {T - 1}
    raise ValueError(family)


def feat_offsets_ev(sub, T, locked_set):
    """Thin wrapper: per-window feature-block start offsets under an arbitrary locked_set, calling
    lm_hello_v3.win_dim UNMODIFIED per window (win_dim takes a bare boolean; it does not care
    whether that boolean means 'is the terminal window' or 'is a locked window')."""
    offs, cur = [], 0
    for t in range(T):
        offs.append(cur)
        cur += v3.win_dim(sub, t in locked_set)
    return offs, cur


def free_pass_ev(sub, K_learn, ear, X, theta0, n_iter, locked_set):
    """EVENT-LOCKED variant of lm_hello_v3.free_pass (prereg SS5): mirrors it exactly (same settle
    loop, same sub.settle_batch call, same lm_hello_v3.window_features call) except the per-site
    cos/sin block is included at window t iff t in locked_set, not only at t==T-1.  No want_trace /
    eligibility-trace branch (dead here -- no learner, no eligibility arm in this rig, exactly
    round 1's scope).  No pulse_cfg (D-TG2-7: both substrates have latch=False, rings=[], so pulse
    is always inert in round 1 too; dropped rather than threaded as an always-None argument)."""
    B, T = X.shape
    th = np.repeat(theta0[None, :], B, axis=0)
    feats = []
    for t in range(T):
        Phi = ear.Phi[X[:, t]]
        th, disp, sfrac = sub.settle_batch(K_learn, th, ear.h0, Phi, n_iter, pulse=None,
                                            collect_path=True)
        feats.append(v3.window_features(sub, th, Phi, disp, sfrac, terminal=(t in locked_set)))
    return np.concatenate(feats, axis=1)


def oracle_probe_ev(sub, ear, task, Xtr, ytr, Xte, yte, cfg, locked_set, seed=0):
    """Mirrors lm_hello_v4_taskgate.oracle_probe's logistic-regression training loop EXACTLY (same
    lr=0.2, 600 iters), swapping v3.free_pass for free_pass_ev.  D-TG2-1 (disclosed): the
    standardization floor is max(Ftr.std(0), 1e-3) -- lm_hello_v3.train_student's own floor
    constant (lm_hello_v3.py:640) -- instead of round 1's Ftr.std(0)+1e-9, fixing the numerical
    fragility round 1's own results doc named (SS4 there) and flagged as worth guarding on reuse."""
    rng = np.random.default_rng(seed + 777)
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    K = sub.K_random.copy()                # inert when mask is all-False (K_total == K_struct regardless)
    Ftr = free_pass_ev(sub, K, ear, Xtr, theta_init, cfg["settle_iter"], locked_set)
    Fte = free_pass_ev(sub, K, ear, Xte, theta_init, cfg["settle_iter"], locked_set)
    mu = Ftr.mean(0)
    sd = np.maximum(Ftr.std(0), 1e-3)      # D-TG2-1 floor (was +1e-9 in round 1)
    Ftr = (Ftr - mu) / sd
    Fte = (Fte - mu) / sd
    D = Ftr.shape[1]
    W = rng.normal(0, 0.01, (D, task.M))
    bb = np.zeros(task.M)
    lr = 0.2
    for _ in range(600):
        z = Ftr @ W + bb
        z -= z.max(1, keepdims=True)
        p = np.exp(z)
        p /= p.sum(1, keepdims=True)
        g = p.copy()
        g[np.arange(len(ytr)), ytr] -= 1.0
        W -= lr * (Ftr.T @ g) / len(ytr)
        bb -= lr * g.mean(0)
    z = Fte @ W + bb
    pred = z.argmax(1)
    acc = float((pred == yte).mean())
    hist = np.bincount(pred, minlength=task.M) / len(pred)
    return {"acc": acc, "pred_max": float(hist.max()), "n_distinct_pred": int((hist > 0).sum()),
            "feat_std": float(Fte.std())}


def bptt_ceiling_ev(sub, ear, task, X, y_target, Xte, yte, cfg, locked_set, seed):
    """EVENT-LOCKED variant of lm_hello_v3.bptt_ceiling (prereg SS5, D-TG2-3: a necessary, disclosed
    near-full reimplementation -- read lm_hello_v3.py:732-844 in full this session).  The ONLY
    semantic change from that function: the hardcoded `if t == T - 1: cols += [cos,sin]` becomes
    `if t in locked_set: cols += [cos,sin]`, and D comes from feat_offsets_ev, not
    lm_hello_v3.feat_offsets.  Every other line (settle recursion, Kt/Wm/bm params, Adam, frozen
    epoch-0 standardization, mask-restricted gradient, eval pass) is copied unchanged.  No rings /
    no pin / no pulse path is exercised (both substrates here have latch=False), but that dead code
    is kept structurally parallel to lm_hello_v3.bptt_ceiling for line-by-line auditability."""
    import torch
    torch.manual_seed(seed)
    dtype = torch.float64
    n_iter = cfg["settle_iter"]
    A, N, N_R, T = task.M, sub.N, sub.N_R, task.seq_len
    Phi_tab = torch.tensor(ear.Phi, dtype=dtype)
    mask_t = torch.tensor(sub.mask.astype(float), dtype=dtype)
    Ks_t = torch.tensor(sub.K_struct, dtype=dtype)
    Dd_t = torch.tensor(sub.Dd, dtype=dtype)
    Ei = torch.tensor(np.asarray(sub.E)); Ri = torch.tensor(np.asarray(sub.R))
    Hi = torch.tensor(np.asarray(sub.H))
    has_pin = len(sub.pin_idx) > 0
    if has_pin:
        pin_i = torch.tensor(sub.pin_idx); pin_p = torch.tensor(sub.pin_phi, dtype=dtype)
    rings_np = [np.asarray(r) for r in sub.rings]
    ring_all = torch.tensor(np.concatenate(rings_np)) if rings_np else None
    Pphi_tab, kap, npul = None, 0.0, 0     # pulse always inert here (D-TG2-7)
    Kt = torch.tensor(sub.K_random.copy(), dtype=dtype, requires_grad=True)
    D = feat_offsets_ev(sub, T, locked_set)[1]
    Wm = torch.zeros(D, A, dtype=dtype, requires_grad=True)
    bm = torch.zeros(A, dtype=dtype, requires_grad=True)
    rng = np.random.default_rng(seed + 5)
    theta0 = torch.tensor(wrap(rng.uniform(-np.pi, np.pi, N)), dtype=dtype)
    h0 = float(ear.h0)

    def wrap_t(x):
        return torch.atan2(torch.sin(x), torch.cos(x))

    def run_batch(Xb):
        Bn = Xb.shape[0]
        Ksym = 0.5 * (Kt + Kt.T) * mask_t + Ks_t
        row = Ksym.abs().sum(1).detach().clone()
        row[Ei] += h0
        if has_pin:
            row[pin_i] += v3.H_PIN  # dead branch here (latch=False -> has_pin always False); kept
                                     # structurally parallel to lm_hello_v3.bptt_ceiling for auditability
        if ring_all is not None and kap > 0:
            row[ring_all] += kap
        step = 0.9 / (2.0 * float(row.max()) + 1.0 + 1e-9)
        th = theta0.expand(Bn, N).clone()
        feats = []
        for t in range(T):
            toks = torch.tensor(Xb[:, t])
            Phi = Phi_tab[toks]
            disp_acc = torch.zeros(Bn, dtype=dtype)
            sfrac = torch.full((Bn,), float(n_iter), dtype=dtype)
            for it in range(n_iter):
                dmat = th.unsqueeze(2) - th.unsqueeze(1)
                g = torch.einsum("ij,bij->bi", Ksym, torch.sin(dmat - Dd_t.unsqueeze(0)))
                g = g.index_add(1, Ei, h0 * torch.sin(th[:, Ei] - Phi))
                if has_pin:
                    g = g.index_add(1, pin_i, v3.H_PIN * torch.sin(th[:, pin_i] - pin_p.unsqueeze(0)))
                if Pphi_tab is not None and it < npul:
                    g = g.index_add(1, ring_all, kap * torch.sin(th[:, ring_all] - Pphi_tab[toks]))
                dth = -step * g
                th = th + dth
                mag = wrap_t(dth).abs()
                disp_acc = disp_acc + mag.mean(dim=1)
                with torch.no_grad():
                    newly = (mag.max(dim=1).values < 1e-3) & (sfrac == n_iter)
                    sfrac[newly] = it + 1
            tr = th[:, Ri]

            def _ord(block):
                cx = torch.cos(block).mean(dim=1)
                sx = torch.sin(block).mean(dim=1)
                return torch.sqrt(cx * cx + sx * sx + 1e-12)
            alignE = torch.cos(th[:, Ei] - Phi).mean(dim=1)
            cols = []
            if t in locked_set:                                    # <-- the ONE semantic change
                cols += [torch.cos(tr), torch.sin(tr)]
            cols += [_ord(tr).unsqueeze(1), _ord(th[:, Hi]).unsqueeze(1),
                     _ord(th[:, Ei]).unsqueeze(1), alignE.unsqueeze(1)]
            for r_np in rings_np:
                ridx = torch.tensor(r_np); rnxt = torch.tensor(np.roll(r_np, -1))
                q = wrap_t(th[:, rnxt] - th[:, ridx]).sum(dim=1) / (2.0 * np.pi)
                cols.append((v3.QHAT_SCALE * q).unsqueeze(1))
            cols.append((v3.DISP_SCALE * disp_acc / n_iter).unsqueeze(1))
            cols.append((sfrac / n_iter).unsqueeze(1))
            feats.append(torch.cat(cols, dim=1))
        return torch.cat(feats, dim=1)

    nb = cfg.get("bptt_n", len(X))
    Xt, yt = X[:nb], y_target[:nb]
    with torch.no_grad():
        F0 = run_batch(Xt)
        mu = F0.mean(0); sd = F0.std(0) + 1e-6
    opt = torch.optim.Adam([{"params": [Kt], "lr": cfg.get("bptt_lr", 5e-3)},
                            {"params": [Wm, bm], "lr": cfg.get("bptt_lr_head", 5e-2)}])
    for ep in range(cfg.get("bptt_epochs", 60)):
        opt.zero_grad()
        feats = (run_batch(Xt) - mu) / sd
        u = feats @ Wm + bm
        loss = torch.nn.functional.cross_entropy(u, torch.tensor(yt))
        loss.backward()
        with torch.no_grad():
            Kt.grad *= mask_t
        opt.step()
    with torch.no_grad():
        ne = cfg.get("bptt_n_eval", 240)
        feats = (run_batch(Xte[:ne]) - mu) / sd
        u = feats @ Wm + bm
        acc = float((u.argmax(1).numpy() == yte[:ne]).mean())
    return acc


# ================================================================================================
# RUN (per cell, per seed) -- reuses v4g's task/substrate builders and adjudicator VERBATIM;
# only the feature-reading calls (oracle_probe_ev / bptt_ceiling_ev) are new.
# ================================================================================================
def run_one_seed_ev(cand_name, cand_spec, family, cfg, seed, quiet=False):
    task = v4g.BindTask(seed=seed, **cand_spec)
    emb = v4g.make_frozen_embedding(task.V)
    ear = v3.EarEmb(emb, v4g.N_E, seed=seed)
    Xtr, ytr = task.make_batch(cfg["n_train"], seed=100 + 7 * seed)
    Xte, yte = task.make_batch(cfg["n_heldout"], seed=300 + 7 * seed)
    majority = v3.majority_class_rate(yte)
    pooled = v3.linear_probe_pooled(task, emb, Xtr, ytr, Xte, yte, seed=seed)
    locked_set = locked_set_for(task, family)
    sub_dense = v4g.build_dense_substrate(seed)
    t0 = time.time()
    bptt = bptt_ceiling_ev(sub_dense, ear, task, Xtr, ytr, Xte, yte, cfg, locked_set, seed=seed)
    t_bptt = time.time() - t0
    sub_r = v4g.build_torus_substrate(seed, "reservoir")
    oracle_random = oracle_probe_ev(sub_r, ear, task, Xtr, ytr, Xte, yte, cfg, locked_set, seed=seed)
    sub_s = v4g.build_torus_substrate(seed, "structured")
    oracle_structured = oracle_probe_ev(sub_s, ear, task, Xtr, ytr, Xte, yte, cfg, locked_set, seed=seed)
    rec = {"majority": majority, "pooled": pooled, "bptt": bptt, "bptt_seconds": t_bptt,
           "oracle_random_acc": oracle_random["acc"], "oracle_random_diag": oracle_random,
           "oracle_structured_acc": oracle_structured["acc"], "oracle_structured_diag": oracle_structured,
           "D_feat": feat_offsets_ev(sub_dense, task.seq_len, locked_set)[1],
           "locked_set": sorted(locked_set)}
    if not quiet:
        print(f"    [{cand_name}/{family} seed={seed}] maj={majority:.3f} pooled={pooled:.3f} "
              f"bptt={bptt:.3f} ({t_bptt:.0f}s) oracle_R={oracle_random['acc']:.3f} "
              f"oracle_S={oracle_structured['acc']:.3f} D={rec['D_feat']}", flush=True)
    return rec


def run_cell(cand_name, family, cfg, quiet=False):
    cand_spec = v4g.CANDIDATES[cand_name]
    per_seed = []
    for seed in cfg["seeds"]:
        per_seed.append(run_one_seed_ev(cand_name, cand_spec, family, cfg, seed, quiet=quiet))
    verdict = v4g.adjudicate_candidate(per_seed)     # REUSED VERBATIM (round-1 adjudicator)
    return {"per_seed": per_seed, "VERDICT": verdict}


def _cited_cell_verdict():
    """BIND4-DEEP / summary_only (D-TG2-4): cited round-1 numbers, adjudicated by the SAME
    (unmodified) v4g.adjudicate_candidate so the gate table's cited row is directly comparable to a
    freshly-run row -- not a different adjudication path."""
    per_seed = BIND4_DEEP_SUMMARY_ONLY_CITED["per_seed"]
    verdict = v4g.adjudicate_candidate(per_seed)
    return {"per_seed": per_seed, "VERDICT": verdict, "CITED": True,
            "source": BIND4_DEEP_SUMMARY_ONLY_CITED["source"]}


# ================================================================================================
# SMOKE
# ================================================================================================
def smoke_cmd():
    t0 = time.time()
    out = {}
    cfg = v4g.make_config("smoke")
    print("=== EVENT-LOCKED feature family plumbing (BIND3, both families) ===")
    for family in FAMILIES:
        rec = run_one_seed_ev("BIND3", v4g.CANDIDATES["BIND3"], family, cfg, seed=0, quiet=False)
        out[f"BIND3__{family}"] = rec
        assert rec["oracle_random_diag"]["feat_std"] > 1e-6, "reservoir features collapsed to a constant"
        assert rec["oracle_structured_diag"]["feat_std"] > 1e-6, "structured features collapsed to a constant"
    # locked-set sanity: event_locked must be strictly larger than summary_only, and D must scale.
    d_summ = out["BIND3__summary_only"]["D_feat"]
    d_evl = out["BIND3__event_locked"]["D_feat"]
    print(f"  D(summary_only)={d_summ}  D(event_locked)={d_evl}  (must satisfy event_locked > summary_only)")
    assert d_evl > d_summ, "event_locked feature dim did not exceed summary_only -- locked_set dial broken"
    # harness-sanity precondition (prereg SS7): on BIND3/event_locked at smoke scale, at least one of
    # {bptt, oracle_structured} must clear majority + MARGIN_FEAS, or the harness is presumed broken.
    b3 = out["BIND3__event_locked"]
    sane = (b3["bptt"] >= b3["majority"] + v4g.MARGIN_FEAS) or \
           (b3["oracle_structured_acc"] >= b3["majority"] + v4g.MARGIN_FEAS)
    print(f"  harness-sanity precondition (BIND3/event_locked smoke scale): "
          f"{'PASS' if sane else 'FAIL (not fatal at smoke scale)'}")
    out["elapsed_s"] = time.time() - t0
    with open(os.path.join(_HERE, "lm_hello_v4_taskgate2_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print(f"wrote lm_hello_v4_taskgate2_smoke.json ({out['elapsed_s']:.0f}s)")
    return out


# ================================================================================================
# DEV -- the dual gate, checkpointed per (candidate, family) cell
# ================================================================================================
def prereg_committed():
    import subprocess
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=_HERE,
                          capture_output=True, text=True)
    if root.returncode != 0:
        return False, "not a git repo"
    top = root.stdout.strip()
    if not os.path.exists(os.path.join(top, PREREG)):
        return False, f"missing {PREREG}"
    d = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG], cwd=top,
                       capture_output=True, text=True)
    if d.stdout.strip():
        return False, f"{PREREG} has uncommitted changes"
    ls = subprocess.run(["git", "ls-files", "--", PREREG], cwd=top, capture_output=True, text=True)
    if not ls.stdout.strip():
        return False, f"{PREREG} not git-tracked"
    return True, "ok"


def dev_cmd():
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"REFUSED: {why} (prereg-before-stats discipline)")
    t0 = time.time()
    results = {}
    if os.path.exists(RESULTS_JSON):
        with open(RESULTS_JSON) as f:
            results = json.load(f)
    cfg = v4g.make_config("dev")
    for cand_name, family in CELLS:
        key = f"{cand_name}__{family}"
        if key in results and len(results[key].get("per_seed", [])) == len(cfg["seeds"]):
            print(f"  [{key}] already complete, skipping (checkpoint resume)")
            continue
        print(f"  === cell {key} ===", flush=True)
        res = run_cell(cand_name, family, cfg, quiet=False)
        results[key] = res
        with open(RESULTS_JSON, "w") as f:
            json.dump(results, f, indent=2, default=float)
        v = res["VERDICT"]
        print(f"  [{key}] VERDICT={v['TOKEN']}  bptt={v['bptt']:.3f} oracle_R={v['oracle_random']:.3f} "
              f"room={v['room_bptt_minus_random']:+.3f}  SR={v['SR_TOKEN']} "
              f"(gap {v['sr_gap_structured_minus_random']:+.3f})", flush=True)
    # cited cell (D-TG2-4), added last, never overwriting a freshly-run cell
    cited_key = "BIND4-DEEP__summary_only"
    if cited_key not in results:
        results[cited_key] = _cited_cell_verdict()
        with open(RESULTS_JSON, "w") as f:
            json.dump(results, f, indent=2, default=float)
        v = results[cited_key]["VERDICT"]
        print(f"  [{cited_key}] (CITED, round 1) VERDICT={v['TOKEN']}  SR={v['SR_TOKEN']}", flush=True)
    results["elapsed_s"] = time.time() - t0
    with open(RESULTS_JSON, "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\nwrote {RESULTS_JSON} ({results['elapsed_s']:.0f}s total)")
    print("\n=== GATE TABLE ===")
    all_keys = [f"{c}__{f}" for c, f in CELLS] + [cited_key]
    for key in all_keys:
        v = results[key]["VERDICT"]
        cited = " [CITED]" if results[key].get("CITED") else ""
        print(f"  {key:28s}{cited} maj={v['majority']:.3f} pooled={v['pooled']:.3f} bptt={v['bptt']:.3f} "
              f"oracle_R={v['oracle_random']:.3f} oracle_S={v['oracle_structured']:.3f} "
              f"-> {v['TOKEN']}  ({v['SR_TOKEN']})")
    return results


def main():
    threading.Thread(target=_watchdog, daemon=True).start()
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--dev", action="store_true")
    a = ap.parse_args()
    if a.smoke:
        smoke_cmd()
    elif a.dev:
        dev_cmd()
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
