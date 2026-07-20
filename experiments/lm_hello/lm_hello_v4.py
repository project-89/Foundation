#!/usr/bin/env python3
"""
LM-HELLO v4 -- N2 READS N1: a second EP-legal oscillator substrate performs the k-ary COMBINATION
in its own settle.  Prereg: docs/LM_HELLO_V4_PREREG_2026-07-19.md (committed BEFORE any statistics).

THE FOUR-FOLD CONVERGENCE (prereg SS1, all citations opened this session):
  (1) FiniteTempEP.lean (finiteTempEP) + Cancellation.lean (kuramotoGrad_eq_symPart + the per-site
      drive scope note): the only certifiable learner is a SYMMETRIC in-energy substrate; N1->N2 must
      be a per-site DRIVE, never a coupling.
  (2) OVERLAY_LEARNING_LAW_2026-07-10.md SS6 (Michael): the steering organ IS a second oscillator
      network with its own symmetric energy; the inter-network wire needs no certificate.
  (3) REFEREE_LM_HELLO_V3 + PRE-CHECK A: N1's flux is drift-robust -- FREEZE the instrument; readouts
      re-standardize per epoch; the mouth gets bounded (ridge) updates.
  (4) TASKGATE rounds 1-2 (9/9 GATE-FAIL-INFEASIBLE): the missing ingredient is the COMBINATION step
      -- a K_ARY>=3 modular sum is not linearly realizable over any fixed per-fact flux encoding; the
      named fix is a second symmetric substrate combining in its own settle (taskgate2 SS6.2).

ROUTING LATITUDE (CONTENT_K_ENERGY_THEORY_2026-07-17.md + router_test): N2's internal coupling gets
content-addressed fast-K slots -- PAIRLOCAL K_ij = S_ij + a_ij*exp(beta*(cos(d)-1)) is a PROVEN exact
gradient flow (fully EP-legal, per-edge gains trainable); the LAPLACIAN-normalized variant routes with
competitive normalization at a measured ~2% asymmetry (near-legal, disclosed bias).

PHASE 1 (this file, --phase1): the N2-FEASIBILITY DUAL GATE.  Before ANY EP learner: does
BPTT-through-N2 (illegal ceiling) clear majority+0.15 on BIND3, AND does the frozen-random-N2 /
wire-only oracle NOT already saturate (room >= 0.15)?  Design grid G1-G6, pre-registered order, stop
at first pass; if none passes, STOP -- decisive substrate-family finding.
PHASE 2 (--phase2, gated on a PASS): certified two-settle EP on N2's {S, a} with teacher-decision
+-lambda nudges on N2's readout, per-epoch re-standardized ridge-bounded mouth, vs frozen-N2 /
shuffled-nudge / BPTT / majority.

lm_hello.py / lm_hello_v2.py / lm_hello_v3.py / lm_hello_v3_precheckA.py / lm_hello_v4_taskgate.py /
lm_hello_v4_taskgate2.py are ALL READ-ONLY (imported, never edited).  N1's couplings are FROZEN in
every arm of every phase.  NO git writes from this rig.

Run:  ../../../.venv/bin/python lm_hello_v4.py --smoke     (machinery selftests; NOT the gate)
      ../../../.venv/bin/python lm_hello_v4.py --phase1    (the dual gate, grid G1-G6, checkpointed)
      ../../../.venv/bin/python lm_hello_v4.py --phase2    (EP arms; refuses without a phase-1 PASS)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import threading
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP = os.path.join(_HERE, "..", "ep_kuramoto")
sys.path.insert(0, _EP)

import ear_mouth_training as emt          # noqa: E402  READ-ONLY reuse (gibbs_p, token_cost)
import lm_hello_v3 as v3                  # noqa: E402  READ-ONLY reuse (substrate/ear/free_pass/mouth)
import lm_hello_v4_taskgate as v4g        # noqa: E402  READ-ONLY reuse (BindTask, dense N1, bars)

PREREG = "docs/LM_HELLO_V4_PREREG_2026-07-19.md"
CKPT_DIR = os.path.join(_HERE, "v4_ckpt")
P1_JSON = os.path.join(_HERE, "lm_hello_v4_results.json")
P2_JSON = os.path.join(_HERE, "lm_hello_v4_phase2_results.json")

wrap = v3.wrap

WIRE_GAIN = 2.0          # frozen (prereg SS3, not swept)
NUDGE_FMAX = 10.0        # v3 convention (safety clip, counted as inert insurance)
WD_MOUTH = 1e-3          # ridge on the mouth (EP-clean bounding, pre-check A SS4)
KCAP_FRAC = 0.02         # per-family per-epoch trust region (prereg SS5)
SD_FLOOR = 1e-3          # D-TG2-1 standardization floor

TASK_NAME = "BIND3"      # the round-1/2 candidate (prereg SS2)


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
# CONFIGS -- run modes + the pre-registered PHASE-1 design grid (prereg SS4 table)
# ================================================================================================
def make_config(mode):
    if mode == "smoke":
        return dict(mode="smoke", n_train=40, n_heldout=60, n1_settle=8, n2_settle=15,
                    seeds=[0], bptt_epochs=30, bptt_lr=5e-3, bptt_lr_head=5e-2,
                    ep_epochs=4, mouth_inner=10, lam=0.02, lr_mouth=0.01, lr_k=0.15)
    if mode == "dev1200":
        # the pre-registered overfit-rescue config (prereg SS4): n_train = bptt_n = 1200, everything
        # else identical to dev.  A config that passes only here carries n_train=1200 into Phase 2
        # for ALL arms symmetrically.
        return dict(mode="dev1200", n_train=1200, n_heldout=360, n1_settle=25, n2_settle=60,
                    seeds=[0, 1, 2], bptt_epochs=400, bptt_lr=5e-3, bptt_lr_head=5e-2,
                    ep_epochs=60, mouth_inner=60, lam=0.02, lr_mouth=0.01, lr_k=0.15)
    return dict(mode="dev", n_train=260, n_heldout=360, n1_settle=25, n2_settle=60,
                seeds=[0, 1, 2], bptt_epochs=400, bptt_lr=5e-3, bptt_lr_head=5e-2,
                ep_epochs=60, mouth_inner=60, lam=0.02, lr_mouth=0.01, lr_k=0.15)


# grid rows: (name, form, wire, n_bank, n_hid, beta, h2)   [prereg SS4, frozen order]
GRID = [
    ("G1", "pairlocal", "bank",  8,  8, 4.0, 1.5),
    ("G2", "pairlocal", "bank", 12, 12, 4.0, 1.5),
    ("G3", "pairlocal", "bank", 12, 12, 8.0, 2.5),
    ("G4", "laplacian", "bank",  8,  8, 4.0, 1.5),
    ("G5", "laplacian", "bank", 12, 12, 8.0, 2.5),
    ("G6", "pairlocal", "mixed", 12, 12, 4.0, 1.5),
]


def grid_cfg2(row, K_ARY):
    name, form, wire, n_bank, n_hid, beta, h2 = row
    return dict(name=name, form=form, wire=wire, n_bank=n_bank, n_hid=n_hid,
                beta=float(beta), h2=float(h2), N2=K_ARY * n_bank + n_hid, K_ARY=K_ARY)


# ================================================================================================
# N1 CACHE -- the frozen instrument, settled ONCE per seed; every arm reads identical states.
# x_k = [cos theta^(t_k), sin theta^(t_k)] at each fact window (prereg SS3: the wire's window set is
# task.fact_pos, a human-authored architectural choice with the status of taskgate2's locked_set).
# ================================================================================================
def n1_cache_path(cfg, seed):
    return os.path.join(CKPT_DIR, f"n1_{cfg['mode']}_seed{seed}.npz")


def build_n1_cache(cfg, seed, quiet=False):
    path = n1_cache_path(cfg, seed)
    if os.path.exists(path):
        z = np.load(path)
        return {k: z[k] for k in z.files}
    task = v4g.BindTask(seed=seed, **v4g.CANDIDATES[TASK_NAME])
    emb = v4g.make_frozen_embedding(task.V)
    ear = v3.EarEmb(emb, v4g.N_E, seed=seed)
    sub = v4g.build_dense_substrate(seed)          # dense SubstrateV3, latch=False; K_random FROZEN
    Xtr, ytr = task.make_batch(cfg["n_train"], seed=100 + 7 * seed)
    Xte, yte = task.make_batch(cfg["n_heldout"], seed=300 + 7 * seed)
    majority = v3.majority_class_rate(yte)
    pooled = v3.linear_probe_pooled(task, emb, Xtr, ytr, Xte, yte, seed=seed)
    rng = np.random.default_rng(seed + 777)
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    K = sub.K_random.copy()                         # FROZEN -- never updated anywhere in this rig
    t0 = time.time()
    _, eqs_tr = v3.free_pass(sub, K, ear, Xtr, theta_init, cfg["n1_settle"], None)
    _, eqs_te = v3.free_pass(sub, K, ear, Xte, theta_init, cfg["n1_settle"], None)
    fp = list(task.fact_pos)
    x_tr = np.stack([np.concatenate([np.cos(eqs_tr[t][0]), np.sin(eqs_tr[t][0])], axis=1)
                     for t in fp])                  # (K_ARY, B, 2*N1)
    x_te = np.stack([np.concatenate([np.cos(eqs_te[t][0]), np.sin(eqs_te[t][0])], axis=1)
                     for t in fp])
    out = dict(x_tr=x_tr, x_te=x_te, ytr=ytr, yte=yte,
               majority=np.array(majority), pooled=np.array(pooled),
               n1_seconds=np.array(time.time() - t0))
    os.makedirs(CKPT_DIR, exist_ok=True)
    np.savez_compressed(path, **out)
    if not quiet:
        print(f"    [n1 seed={seed}] cached ({out['n1_seconds']:.0f}s)  maj={majority:.3f} "
              f"pooled={pooled:.3f}", flush=True)
    return out


# ================================================================================================
# THE WIRE (fixed, never trained -- the Cancellation-legal per-site drive channel, prereg SS3)
# ================================================================================================
def build_wire(cfg2, seed):
    d_in = None  # set on first use
    rng_banks = [np.random.default_rng(seed + 55000 + k) for k in range(cfg2["K_ARY"])]
    rng_mixed = np.random.default_rng(seed + 56000)
    return {"cfg2": cfg2, "rng_banks": rng_banks, "rng_mixed": rng_mixed, "P": None,
            "d_in": d_in}


def wire_apply(wire, x):
    """x: (K_ARY, B, 2*N1) cached N1 fact-window states -> (psi (B, N2), hvec (N2,)).
    Deterministic given seed; P built lazily on first call and reused for train/test."""
    cfg2 = wire["cfg2"]
    K_ARY, B, d = x.shape
    N2, nb, nh = cfg2["N2"], cfg2["n_bank"], cfg2["n_hid"]
    if wire["P"] is None:
        if cfg2["wire"] == "bank":
            wire["P"] = [wire["rng_banks"][k].normal(0.0, 1.0, (nb, d)) / math.sqrt(d)
                         for k in range(K_ARY)]
        else:
            wire["P"] = wire["rng_mixed"].normal(0.0, 1.0, (N2, K_ARY * d)) / math.sqrt(K_ARY * d)
    psi = np.zeros((B, N2))
    hvec = np.zeros(N2)
    if cfg2["wire"] == "bank":
        for k in range(K_ARY):
            sl = slice(k * nb, (k + 1) * nb)
            psi[:, sl] = wrap(WIRE_GAIN * (x[k] @ wire["P"][k].T))
            hvec[sl] = cfg2["h2"]
    else:
        xc = np.concatenate([x[k] for k in range(K_ARY)], axis=1)   # (B, K_ARY*d)
        psi = wrap(WIRE_GAIN * (xc @ wire["P"].T))
        hvec[:] = cfg2["h2"]
    return psi, hvec


# ================================================================================================
# N2 -- the learner substrate.  PAIRLOCAL: K_ij(theta) = S_ij + a_ij*exp(beta*(cos d - 1)) --
# EXACT gradient flow (CONTENT_K SS1.2; bond potential G_beta(s)=exp(beta*(s-1))/beta, G'=g).
# LAPLACIAN: K = S + Ahat/sqrt(d_i d_j), Ahat = exp(a + beta*(cos d - 1)) -- near-legal, ~2%
# asymmetry bias DISCLOSED (CONTENT_K SS4.2).  Settle = Lipschitz-bounded Euler descent (v3 idiom).
# ================================================================================================
def n2_init(cfg2, seed):
    rng = np.random.default_rng(seed + 33000)
    N2 = cfg2["N2"]
    A = rng.normal(0.0, 0.2, (N2, N2))
    S0 = 0.5 * (A + A.T)
    np.fill_diagonal(S0, 0.0)
    A = rng.normal(0.0, 0.2, (N2, N2))
    a0 = 0.5 * (A + A.T)
    np.fill_diagonal(a0, 0.0)
    theta0 = wrap(np.random.default_rng(seed + 777).uniform(-np.pi, np.pi, N2))
    return S0, a0, theta0


def n2_step_size(cfg2, S, a, hvec):
    if cfg2["form"] == "pairlocal":
        rowb = np.abs(S).sum(1) + np.abs(a).sum(1)       # |a*g_beta| <= |a| (g_beta in (0,1])
    else:
        rowb = np.abs(S).sum(1) + 1.0                    # normalized Laplacian entries <= 1
    return 0.9 / (2.0 * float((rowb + hvec).max()) + 1.0 + 1e-9)


def n2_settle_np(cfg2, S, a, psi, hvec, theta0, n_iter, nudge=None, lam=0.0):
    """theta0: (N2,) broadcast or (B,N2) warm start.  Returns settled theta (B,N2)."""
    B = psi.shape[0]
    th = np.repeat(theta0[None, :], B, axis=0) if theta0.ndim == 1 else theta0.copy()
    step = n2_step_size(cfg2, S, a, hvec)
    beta = cfg2["beta"]
    eye = np.eye(S.shape[0], dtype=bool)
    for _ in range(n_iter):
        d = th[:, :, None] - th[:, None, :]
        gate = np.exp(beta * (np.cos(d) - 1.0))
        if cfg2["form"] == "pairlocal":
            Keff = S[None, :, :] + a[None, :, :] * gate
        else:
            Ahat = np.exp(a)[None, :, :] * gate
            Ahat[:, eye] = 0.0
            deg = Ahat.sum(-1) + 1e-9
            Keff = S[None, :, :] + Ahat / np.sqrt(deg[:, :, None] * deg[:, None, :])
        g = (Keff * np.sin(d)).sum(-1)
        g += hvec[None, :] * np.sin(th - psi)
        if nudge is not None and lam != 0.0:
            g = g + lam * nudge(th)
        th = th - step * g
    return th


def n2_feats(th):
    """All-smooth per-site features [cos, sin] -- no disp/sfrac/winding columns (T3 designed out)."""
    return np.concatenate([np.cos(th), np.sin(th)], axis=1)


# torch mirror (BPTT ceiling only -- EXCLUDED-AS-ILLEGAL for claims) --------------------------------
def n2_settle_torch(cfg2, S, a, psi, hvec, theta0, n_iter, torch):
    B, N2 = psi.shape
    th = theta0.expand(B, N2).clone() if theta0.dim() == 1 else theta0.clone()
    beta = cfg2["beta"]
    with torch.no_grad():
        if cfg2["form"] == "pairlocal":
            rowb = S.abs().sum(1) + a.abs().sum(1)
        else:
            rowb = S.abs().sum(1) + 1.0
        step = 0.9 / (2.0 * float((rowb + hvec).max()) + 1.0 + 1e-9)
    eye = torch.eye(N2, dtype=torch.bool)
    for _ in range(n_iter):
        d = th.unsqueeze(2) - th.unsqueeze(1)
        gate = torch.exp(beta * (torch.cos(d) - 1.0))
        if cfg2["form"] == "pairlocal":
            Keff = S.unsqueeze(0) + a.unsqueeze(0) * gate
        else:
            Ahat = torch.exp(a).unsqueeze(0) * gate
            Ahat = Ahat.masked_fill(eye.unsqueeze(0), 0.0)
            deg = Ahat.sum(-1) + 1e-9
            Keff = S.unsqueeze(0) + Ahat / torch.sqrt(deg.unsqueeze(2) * deg.unsqueeze(1))
        g = (Keff * torch.sin(d)).sum(-1)
        g = g + hvec.unsqueeze(0) * torch.sin(th - psi)
        th = th - step * g
    return th


def parity_selftest(seed=0):
    """torch settle vs numpy settle at identical params (float64): the two phases must measure the
    same physics.  Bar: max|dtheta| < 1e-8 (prereg SS6.3)."""
    import torch
    out = {}
    for form in ("pairlocal", "laplacian"):
        cfg2 = dict(name="parity", form=form, wire="bank", n_bank=4, n_hid=3, beta=4.0, h2=1.5,
                    N2=11, K_ARY=2)
        rng = np.random.default_rng(seed)
        S0, a0, th0 = n2_init(cfg2, seed)
        psi = wrap(rng.uniform(-np.pi, np.pi, (5, cfg2["N2"])))
        hvec = np.zeros(cfg2["N2"]); hvec[:8] = cfg2["h2"]
        th_np = n2_settle_np(cfg2, S0, a0, psi, hvec, th0, 25)
        tt = lambda x: torch.tensor(x, dtype=torch.float64)  # noqa: E731
        th_t = n2_settle_torch(cfg2, tt(S0), tt(a0), tt(psi), tt(hvec), tt(th0), 25, torch)
        diff = float(np.max(np.abs(th_np - th_t.numpy())))
        out[form] = diff
        assert diff < 1e-8, f"parity FAIL ({form}): {diff:.3e}"
    return out


# ================================================================================================
# PHASE-1 ARMS
# ================================================================================================
def _sym_offdiag_np(M):
    M = 0.5 * (M + M.T)
    np.fill_diagonal(M, 0.0)
    return M


def bptt_n2(cfg, cfg2, psi_tr, hvec, ytr, psi_te, yte, theta0, S0, a0, seed,
            train_a=True, quiet=True):
    """The illegal ceiling control (autograd through the N2 settle only; N1 cached+frozen).
    Trainable: {S_raw, a_raw (unless train_a=False -- the S-only ablation), Wm, bm}; beta FIXED."""
    import torch
    torch.manual_seed(seed)
    dt = torch.float64
    N2 = cfg2["N2"]
    tt = lambda x: torch.tensor(x, dtype=dt)  # noqa: E731
    S_raw = tt(S0).clone().requires_grad_(True)
    a_raw = tt(a0).clone().requires_grad_(True)
    Wm = torch.zeros(2 * N2, 5, dtype=dt, requires_grad=True)
    bm = torch.zeros(5, dtype=dt, requires_grad=True)
    psi_tr_t, psi_te_t = tt(psi_tr), tt(psi_te)
    hvec_t, th0_t = tt(hvec), tt(theta0)
    offdiag = 1.0 - torch.eye(N2, dtype=dt)

    def sym(M):
        return 0.5 * (M + M.T) * offdiag

    def feats(psi_t):
        th = n2_settle_torch(cfg2, sym(S_raw), sym(a_raw), psi_t, hvec_t, th0_t,
                             cfg["n2_settle"], torch)
        return torch.cat([torch.cos(th), torch.sin(th)], dim=1)

    with torch.no_grad():
        F0 = feats(psi_tr_t)
        mu, sd = F0.mean(0), F0.std(0) + 1e-6      # frozen epoch-0 chart (taskgate convention)
    params = [{"params": [S_raw] + ([a_raw] if train_a else []), "lr": cfg["bptt_lr"]},
              {"params": [Wm, bm], "lr": cfg["bptt_lr_head"]}]
    opt = torch.optim.Adam(params)
    y_t = torch.tensor(ytr)
    for ep in range(cfg["bptt_epochs"]):
        opt.zero_grad()
        u = ((feats(psi_tr_t) - mu) / sd) @ Wm + bm
        loss = torch.nn.functional.cross_entropy(u, y_t)
        loss.backward()
        opt.step()
        if not quiet and ep % max(1, cfg["bptt_epochs"] // 8) == 0:
            with torch.no_grad():
                tr_acc = float((u.argmax(1) == y_t).float().mean())
            print(f"      bptt ep={ep:4d} loss={float(loss):.4f} train_acc={tr_acc:.3f}", flush=True)
    with torch.no_grad():
        u_tr = ((feats(psi_tr_t) - mu) / sd) @ Wm + bm
        train_acc = float((u_tr.argmax(1) == y_t).float().mean())
        u = ((feats(psi_te_t) - mu) / sd) @ Wm + bm
        pred = u.argmax(1).numpy()
    acc = float((pred == yte).mean())
    hist = np.bincount(pred, minlength=5) / len(pred)
    return {"acc": acc, "train_acc": train_acc, "pred_max": float(hist.max()),
            "n_distinct_pred": int((hist > 0).sum())}


def oracle_logistic(Ftr, ytr, Fte, yte, M, seed):
    """The oracle readout convention (600 iters, lr 0.2, sd floor 1e-3 -- D-TG2-1)."""
    rng = np.random.default_rng(seed + 777)
    mu = Ftr.mean(0)
    sd = np.maximum(Ftr.std(0), SD_FLOOR)
    Ftr = (Ftr - mu) / sd
    Fte = (Fte - mu) / sd
    W = rng.normal(0, 0.01, (Ftr.shape[1], M))
    bb = np.zeros(M)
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
    pred = (Fte @ W + bb).argmax(1)
    acc = float((pred == yte).mean())
    hist = np.bincount(pred, minlength=M) / len(pred)
    return {"acc": acc, "pred_max": float(hist.max()), "n_distinct_pred": int((hist > 0).sum()),
            "feat_std": float(Fte.std())}


def run_phase1_seed(cfg, row, seed, quiet=False):
    cfg2 = grid_cfg2(row, K_ARY=len(v4g.CANDIDATES[TASK_NAME]["fact_pos"]))
    n1 = build_n1_cache(cfg, seed, quiet=quiet)
    wire = build_wire(cfg2, seed)
    psi_tr, hvec = wire_apply(wire, n1["x_tr"])
    psi_te, _ = wire_apply(wire, n1["x_te"])
    ytr, yte = n1["ytr"].astype(int), n1["yte"].astype(int)
    S0, a0, theta0 = n2_init(cfg2, seed)
    t0 = time.time()
    bp = bptt_n2(cfg, cfg2, psi_tr, hvec, ytr, psi_te, yte, theta0, S0, a0, seed, quiet=quiet)
    t_bptt = time.time() - t0
    # frozen-random-N2 oracle (the exact init tensors BPTT started from)
    th_tr = n2_settle_np(cfg2, S0, a0, psi_tr, hvec, theta0, cfg["n2_settle"])
    th_te = n2_settle_np(cfg2, S0, a0, psi_te, hvec, theta0, cfg["n2_settle"])
    orn2 = oracle_logistic(n2_feats(th_tr), ytr, n2_feats(th_te), yte, 5, seed)
    # wire-only oracle (does the wire alone linearize the task? -- the saturation guard)
    driven = hvec > 0
    Wtr = np.concatenate([np.cos(psi_tr[:, driven]), np.sin(psi_tr[:, driven])], axis=1)
    Wte = np.concatenate([np.cos(psi_te[:, driven]), np.sin(psi_te[:, driven])], axis=1)
    orw = oracle_logistic(Wtr, ytr, Wte, yte, 5, seed)
    rec = {"majority": float(n1["majority"]), "pooled": float(n1["pooled"]),
           "bptt": bp["acc"], "bptt_train_acc": bp["train_acc"], "bptt_diag": bp,
           "bptt_seconds": t_bptt,
           "oracle_randN2_acc": orn2["acc"], "oracle_randN2_diag": orn2,
           "oracle_wire_acc": orw["acc"], "oracle_wire_diag": orw,
           "oracle_frozen_max": max(orn2["acc"], orw["acc"])}
    if not quiet:
        print(f"    [{cfg2['name']} seed={seed}] maj={rec['majority']:.3f} "
              f"bptt={bp['acc']:.3f} (train {bp['train_acc']:.3f}, {t_bptt:.0f}s) "
              f"orN2={orn2['acc']:.3f} orWIRE={orw['acc']:.3f}", flush=True)
    return rec


def adjudicate_phase1(per_seed):
    """Dual gate (prereg SS4): PASS iff bptt >= majority+0.15 AND bptt - max(frozen oracles) >= 0.15.
    Reuses v4g.gate_token VERBATIM with oracle_random := the max frozen-probe accuracy."""
    def mean_of(k):
        return float(np.mean([r[k] for r in per_seed]))
    majority, bptt = mean_of("majority"), mean_of("bptt")
    ofro = mean_of("oracle_frozen_max")
    token, feasible, insufficient = v4g.gate_token(bptt, majority, ofro)
    token = token.replace("GATE-", "N2GATE-").replace("RESERVOIR-SUFFICIENT", "SATURATED")
    flips = []
    if len(per_seed) >= 3:
        for drop in range(len(per_seed)):
            sub = [per_seed[i] for i in range(len(per_seed)) if i != drop]
            t2, _, _ = v4g.gate_token(float(np.mean([r["bptt"] for r in sub])),
                                      float(np.mean([r["majority"] for r in sub])),
                                      float(np.mean([r["oracle_frozen_max"] for r in sub])))
            flips.append(t2.replace("GATE-", "N2GATE-").replace("RESERVOIR-SUFFICIENT", "SATURATED"))
        if any(f != token for f in flips):
            token += " (seed-removal flip: " + ",".join(flips) + ")"
    return {"TOKEN": token, "feasible": feasible, "room_ok": insufficient,
            "leave_one_out": flips, "majority": majority, "pooled": mean_of("pooled"),
            "bptt": bptt, "oracle_randN2": mean_of("oracle_randN2_acc"),
            "oracle_wire": mean_of("oracle_wire_acc"), "oracle_frozen_max": ofro,
            "room": bptt - ofro,
            "pooled_ok": bool(abs(mean_of("pooled") - majority) < 0.10)}


# ================================================================================================
# PHASE-2 -- the certified EP arms (prereg SS5).  Mouth: exact closed form (ep_grad_closed_flat) on
# the ridge objective, per-epoch re-standardized chart (pre-check A).  K-EP: single-equilibrium
# two-settle contrast on {S, a} (no window sum -- v3's T1 truncation designed out).
# ================================================================================================
def dPhi_dS(th):
    """dPhi/d(shared S_ij) = -cos(theta_i - theta_j)  (v3 dHdW_batch convention: FD perturbs BOTH
    matrix entries)."""
    d = th[:, :, None] - th[:, None, :]
    return -np.cos(d)


def dPhi_da(th, cfg2):
    """PAIRLOCAL only: dPhi/d(shared a_ij) = -G_beta(cos d), G_beta(s) = exp(beta*(s-1))/beta
    (CONTENT_K SS2a; the LAPLACIAN surrogate read lives in dPhi_da_lap)."""
    assert cfg2["form"] == "pairlocal"
    d = th[:, :, None] - th[:, None, :]
    beta = cfg2["beta"]
    return -np.exp(beta * (np.cos(d) - 1.0)) / beta


def dPhi_da_lap(th, a, cfg2):
    """Laplacian surrogate at the actual gains: -Khat_ij(theta)*cos(d), Khat = Ahat/sqrt(deg deg)."""
    d = th[:, :, None] - th[:, None, :]
    beta = cfg2["beta"]
    eye = np.eye(a.shape[0], dtype=bool)
    Ahat = np.exp(a)[None, :, :] * np.exp(beta * (np.cos(d) - 1.0))
    Ahat[:, eye] = 0.0
    deg = Ahat.sum(-1) + 1e-9
    Khat = Ahat / np.sqrt(deg[:, :, None] * deg[:, None, :])
    return -Khat * np.cos(d)


def make_nudge_n2(Wr, br, y_use, lam, N2):
    """Batched RAW cost-gradient force on N2's sites through the smooth [cos,sin] readout (v3
    make_nudge_flux terminal-block structure, single window).  coef = p*(L-Lbar), NO beta factor
    (v1 D7: the physical +-lam enters ONCE via the settle's lam argument)."""
    Wc, Ws = Wr[:N2, :], Wr[N2:, :]
    A = Wr.shape[1]
    L = emt.token_cost(y_use, A)

    def nudge(th):
        u = np.cos(th) @ Wc + np.sin(th) @ Ws + br[None, :]
        p = emt.gibbs_p(u, lam)
        Lbar = np.sum(p * L, axis=1, keepdims=True)
        coef = p * (L - Lbar)
        force = -np.sin(th) * (coef @ Wc.T) + np.cos(th) * (coef @ Ws.T)
        np.clip(force, -NUDGE_FMAX, NUDGE_FMAX, out=force)
        return force
    return nudge


def k_contrast_n2(cfg, cfg2, S, a, psi, hvec, th_star, Wr, br, y_use):
    """Single-equilibrium certified two-settle contrast, warm-started from th_star (ep_window idiom,
    ONE window).  Returns (est_S, est_a): estimates of +dL/dparam (descend param -= lr*est)."""
    lam = cfg["lam"]
    N2 = cfg2["N2"]
    nudge = make_nudge_n2(Wr, br, y_use, lam, N2)
    th_p = n2_settle_np(cfg2, S, a, psi, hvec, th_star, cfg["n2_settle"], nudge=nudge, lam=+lam)
    th_m = n2_settle_np(cfg2, S, a, psi, hvec, th_star, cfg["n2_settle"], nudge=nudge, lam=-lam)
    est_S = _sym_offdiag_np((dPhi_dS(th_p) - dPhi_dS(th_m)).mean(axis=0) / (2.0 * lam))
    if cfg2["form"] == "pairlocal":
        da_p, da_m = dPhi_da(th_p, cfg2), dPhi_da(th_m, cfg2)
    else:
        da_p, da_m = dPhi_da_lap(th_p, a, cfg2), dPhi_da_lap(th_m, a, cfg2)
    est_a = _sym_offdiag_np((da_p - da_m).mean(axis=0) / (2.0 * lam))
    return est_S, est_a


def _cap(step, ref_norm):
    cap = KCAP_FRAC * ref_norm
    nrm = np.linalg.norm(step)
    if nrm > cap and nrm > 0:
        step = step * (cap / nrm)
    return step


def train_ep_n2(cfg, cfg2, psi_tr, hvec, ytr, theta0, S0, a0, seed, arm="full",
                train_S=True, train_a=True, quiet=True):
    """Arms (prereg SS5): full / frozen / shuffle.  Mouth identical in every arm (per-epoch
    re-standardized ridge-bounded exact closed form, TRUE labels); only the K-nudge channel differs."""
    S, a = S0.copy(), a0.copy()
    N2 = cfg2["N2"]
    rng = np.random.default_rng(seed + 777)
    W, b = v3.init_mouth_flat(2 * N2, 5, seed)
    y_nudge = ytr.copy()
    if arm == "shuffle":
        y_nudge = ytr[rng.permutation(len(ytr))]
    lam, gs = cfg["lam"], cfg["lr_mouth"] / cfg["lam"]
    nS0, na0 = np.linalg.norm(S0), np.linalg.norm(a0)
    mu = sd = None
    for epoch in range(cfg["ep_epochs"]):
        th_star = n2_settle_np(cfg2, S, a, psi_tr, hvec, theta0, cfg["n2_settle"])
        F = n2_feats(th_star)
        mu = F.mean(0)
        sd = np.maximum(F.std(0), SD_FLOOR)          # per-epoch re-fit (pre-check A mandate)
        Fs = (F - mu) / sd
        for _ in range(cfg["mouth_inner"]):
            gW, gb = v3.ep_grad_closed_flat(Fs, W, b, ytr, lam)
            W -= gs * (gW + WD_MOUTH * W)
            b -= gs * (gb + WD_MOUTH * b)
        if arm in ("full", "shuffle"):
            Wr = W / sd[:, None]
            br = b - (mu / sd) @ W
            est_S, est_a = k_contrast_n2(cfg, cfg2, S, a, psi_tr, hvec, th_star, Wr, br, y_nudge)
            if train_S:
                S = _sym_offdiag_np(S - _cap(cfg["lr_k"] * est_S, nS0))
            if train_a:
                a = _sym_offdiag_np(a - _cap(cfg["lr_k"] * est_a, na0))
        if not quiet and epoch % max(1, cfg["ep_epochs"] // 6) == 0:
            print(f"      [{arm}] ep={epoch:3d} driftS={np.linalg.norm(S-S0)/max(nS0,1e-9):.3f} "
                  f"drifta={np.linalg.norm(a-a0)/max(na0,1e-9):.3f}", flush=True)
    return S, a, (W, b)


def score_ep_n2(cfg, cfg2, S, a, mouth, psi_tr, ytr, psi_te, yte, hvec, theta0):
    """TRACK-FINAL scoring (prereg SS5): after the last coupling update -- one free pass, re-fit
    chart, mouth_inner further exact-closed-form steps, score held-out."""
    W, b = mouth
    lam, gs = cfg["lam"], cfg["lr_mouth"] / cfg["lam"]
    th_tr = n2_settle_np(cfg2, S, a, psi_tr, hvec, theta0, cfg["n2_settle"])
    F = n2_feats(th_tr)
    mu = F.mean(0)
    sd = np.maximum(F.std(0), SD_FLOOR)
    Fs = (F - mu) / sd
    W, b = W.copy(), b.copy()
    for _ in range(cfg["mouth_inner"]):
        gW, gb = v3.ep_grad_closed_flat(Fs, W, b, ytr, lam)
        W -= gs * (gW + WD_MOUTH * W)
        b -= gs * (gb + WD_MOUTH * b)
    th_te = n2_settle_np(cfg2, S, a, psi_te, hvec, theta0, cfg["n2_settle"])
    Fte = (n2_feats(th_te) - mu) / sd
    pred = (Fte @ W + b[None, :]).argmax(1)
    acc = float((pred == yte).mean())
    hist = np.bincount(pred, minlength=5) / len(pred)
    return {"acc": acc, "pred_max": float(hist.max()), "n_distinct_pred": int((hist > 0).sum())}


def gradcheck_k_n2(cfg, cfg2, seed=0, n_ex=3, n_probe=16, quiet=False):
    """R6 at the verdict config: EP contrast vs central FD of the TOTAL expected loss (through the
    settle) on probed S-edges and a-edges.  Direction-only gate cos >= 0.5 per family (v3 idiom)."""
    n1 = build_n1_cache(cfg, seed, quiet=True)
    wire = build_wire(cfg2, seed)
    psi_all, hvec = wire_apply(wire, n1["x_tr"])
    ytr = n1["ytr"].astype(int)
    S0, a0, theta0 = n2_init(cfg2, seed)
    rng = np.random.default_rng(seed + 12)
    N2 = cfg2["N2"]
    W, b = v3.init_mouth_flat(2 * N2, 5, seed)
    W = W + rng.normal(0, 0.2, W.shape)              # non-degenerate readout (v3 convention)
    lam = cfg["lam"]
    cos_S, cos_a = [], []
    for ei in range(n_ex):
        psi = psi_all[ei:ei + 1]
        y = ytr[ei:ei + 1]
        th_star = n2_settle_np(cfg2, S0, a0, psi, hvec, theta0, cfg["n2_settle"])
        est_S, est_a = k_contrast_n2(cfg, cfg2, S0, a0, psi, hvec, th_star, W, b, y)

        def loss_at(Sx, ax):
            thx = n2_settle_np(cfg2, Sx, ax, psi, hvec, theta0, cfg["n2_settle"])
            return v3.expected_loss_flat(n2_feats(thx), W, b, y, lam)
        eps = 1e-4
        iu = np.triu_indices(N2, k=1)
        pick = rng.choice(len(iu[0]), size=min(n_probe, len(iu[0])), replace=False)
        for fam, est, cos_list in (("S", est_S, cos_S), ("a", est_a, cos_a)):
            fd = np.zeros(len(pick))
            ev = np.zeros(len(pick))
            for c, e in enumerate(pick):
                i, j = int(iu[0][e]), int(iu[1][e])
                if fam == "S":
                    Sp = S0.copy(); Sp[i, j] += eps; Sp[j, i] += eps
                    Sm = S0.copy(); Sm[i, j] -= eps; Sm[j, i] -= eps
                    fd[c] = (loss_at(Sp, a0) - loss_at(Sm, a0)) / (2 * eps)
                else:
                    ap = a0.copy(); ap[i, j] += eps; ap[j, i] += eps
                    am = a0.copy(); am[i, j] -= eps; am[j, i] -= eps
                    fd[c] = (loss_at(S0, ap) - loss_at(S0, am)) / (2 * eps)
                ev[c] = est[i, j]
            den = np.linalg.norm(fd) * np.linalg.norm(ev)
            cos_list.append(float(np.dot(fd, ev) / den) if den > 1e-15 else float("nan"))
    res = {"cos_S": cos_S, "cos_S_mean": float(np.nanmean(cos_S)),
           "cos_a": cos_a, "cos_a_mean": float(np.nanmean(cos_a)),
           "pass_S": bool(np.nanmean(cos_S) >= 0.5), "pass_a": bool(np.nanmean(cos_a) >= 0.5)}
    if not quiet:
        print(f"    gradcheck@config: cos_S={res['cos_S_mean']:.3f} ({res['pass_S']}) "
              f"cos_a={res['cos_a_mean']:.3f} ({res['pass_a']})", flush=True)
    return res


def run_phase2_seed(cfg, cfg2, seed, train_S, train_a, quiet=False):
    n1 = build_n1_cache(cfg, seed, quiet=True)
    wire = build_wire(cfg2, seed)
    psi_tr, hvec = wire_apply(wire, n1["x_tr"])
    psi_te, _ = wire_apply(wire, n1["x_te"])
    ytr, yte = n1["ytr"].astype(int), n1["yte"].astype(int)
    S0, a0, theta0 = n2_init(cfg2, seed)
    rec = {"majority": float(n1["majority"]), "pooled": float(n1["pooled"])}
    for arm in ("full", "frozen", "shuffle"):
        t0 = time.time()
        S, a, mouth = train_ep_n2(cfg, cfg2, psi_tr, hvec, ytr, theta0, S0, a0, seed, arm=arm,
                                  train_S=train_S, train_a=train_a, quiet=quiet)
        sc = score_ep_n2(cfg, cfg2, S, a, mouth, psi_tr, ytr, psi_te, yte, hvec, theta0)
        sc["seconds"] = time.time() - t0
        sc["drift_S"] = float(np.linalg.norm(S - S0) / max(np.linalg.norm(S0), 1e-9))
        sc["drift_a"] = float(np.linalg.norm(a - a0) / max(np.linalg.norm(a0), 1e-9))
        rec[arm] = sc
        if not quiet:
            print(f"    [{arm} seed={seed}] acc={sc['acc']:.3f} pred_max={sc['pred_max']:.2f} "
                  f"driftS={sc['drift_S']:.3f} drifta={sc['drift_a']:.3f} ({sc['seconds']:.0f}s)",
                  flush=True)
    return rec


def adjudicate_phase2(per_seed, bptt_cited):
    """Frozen bars (prereg SS5): V4-CONFIRMED / V4-RESERVOIR-SUFFICIENT / V4-PAIRING-INDEPENDENT /
    V4-LEARNER-FAIL, with R3 collapse guard and leave-one-seed-out no-flip."""
    def mean_of(path):
        vals = []
        for r in per_seed:
            v = r
            for k in path.split("."):
                v = v[k]
            vals.append(v)
        return float(np.mean(vals)), vals

    majority, _ = mean_of("majority")
    pooled, _ = mean_of("pooled")
    floor = max(majority, pooled)
    full, full_v = mean_of("full.acc")
    frozen, frozen_v = mean_of("frozen.acc")
    shuffle, shuffle_v = mean_of("shuffle.acc")

    def collapsed(armname):
        pm = [r[armname]["pred_max"] for r in per_seed]
        return bool(np.mean([p > 0.85 for p in pm]) >= 0.5)

    def token_of(fu, fr, sh, fl):
        if fu < fl + 0.15:
            return "V4-LEARNER-FAIL"
        if fu - fr < 0.05:
            return "V4-RESERVOIR-SUFFICIENT"
        if fu - sh < 0.05:
            return "V4-PAIRING-INDEPENDENT"
        return "V4-CONFIRMED"

    token = token_of(full, frozen, shuffle, floor)
    flips = []
    if len(per_seed) >= 3:
        for drop in range(len(per_seed)):
            keep = [i for i in range(len(per_seed)) if i != drop]
            fl2 = max(float(np.mean([per_seed[i]["majority"] for i in keep])),
                      float(np.mean([per_seed[i]["pooled"] for i in keep])))
            t2 = token_of(float(np.mean([full_v[i] for i in keep])),
                          float(np.mean([frozen_v[i] for i in keep])),
                          float(np.mean([shuffle_v[i] for i in keep])), fl2)
            flips.append(t2)
        if any(f != token for f in flips):
            token += " (seed-removal flip: " + ",".join(flips) + ")"
    return {"TOKEN": token, "leave_one_out": flips,
            "majority": majority, "pooled": pooled, "floor": floor,
            "full": full, "full_vals": full_v, "full_collapsed": collapsed("full"),
            "frozen": frozen, "frozen_vals": frozen_v, "frozen_collapsed": collapsed("frozen"),
            "shuffle": shuffle, "shuffle_vals": shuffle_v, "shuffle_collapsed": collapsed("shuffle"),
            "bptt_cited": bptt_cited}


# ================================================================================================
# PREREG GATE + CLI COMMANDS
# ================================================================================================
def prereg_committed():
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


def smoke_cmd():
    t0 = time.time()
    out = {}
    print("=== parity selftest (torch settle == numpy settle, both forms) ===")
    out["parity"] = parity_selftest()
    print(f"  parity max|dtheta|: {out['parity']}  PASS")
    print("=== mouth closed-form gradcheck (D=2*N2, PROVEN-exact bars) ===")
    gc = v3.gradcheck_mouth_flux(D=2 * 32, A=5, beta=0.02, seed=0)
    out["mouth_gradcheck"] = gc
    print(f"  cos={gc['cos_sim']:.6f} resid={gc['fd_residual']:.2e} null={gc['null_grad_max']:.1e} "
          f"pass={gc['pass']}")
    assert gc["pass"], "mouth gradcheck FAILED"
    cfg = make_config("smoke")
    print("=== phase-1 machinery (G1, smoke scale; NOT the gate) ===")
    rec = run_phase1_seed(cfg, GRID[0], seed=0, quiet=False)
    out["phase1_smoke"] = rec
    assert rec["oracle_randN2_diag"]["feat_std"] > 1e-6, "N2 features collapsed to a constant"
    assert abs(rec["pooled"] - rec["majority"]) < 0.25, "pooled precondition wildly off at smoke scale"
    print("=== phase-2 machinery (G1, smoke scale, full arm only; NOT a statistic) ===")
    cfg2 = grid_cfg2(GRID[0], K_ARY=3)
    n1 = build_n1_cache(cfg, 0, quiet=True)
    wire = build_wire(cfg2, 0)
    psi_tr, hvec = wire_apply(wire, n1["x_tr"])
    psi_te, _ = wire_apply(wire, n1["x_te"])
    S0, a0, theta0 = n2_init(cfg2, 0)
    S, a, mouth = train_ep_n2(cfg, cfg2, psi_tr, hvec, n1["ytr"].astype(int), theta0, S0, a0, 0,
                              arm="full", quiet=False)
    sc = score_ep_n2(cfg, cfg2, S, a, mouth, psi_tr, n1["ytr"].astype(int), psi_te,
                     n1["yte"].astype(int), hvec, theta0)
    out["phase2_smoke"] = sc
    print(f"  full-arm smoke score: {sc}")
    print("=== K-gradcheck (smoke scale, G1 form; the AT-CONFIG check reruns in --phase2) ===")
    out["k_gradcheck_smoke"] = gradcheck_k_n2(cfg, cfg2, seed=0, n_ex=2, n_probe=10)
    out["elapsed_s"] = time.time() - t0
    with open(os.path.join(_HERE, "lm_hello_v4_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print(f"wrote lm_hello_v4_smoke.json ({out['elapsed_s']:.0f}s)")
    return out


def phase1_cmd():
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"REFUSED: {why} (prereg-before-stats discipline)")
    t0 = time.time()
    cfg = make_config("dev")
    results = {}
    if os.path.exists(P1_JSON):
        with open(P1_JSON) as f:
            results = json.load(f)
    K_ARY = len(v4g.CANDIDATES[TASK_NAME]["fact_pos"])
    winner = results.get("winner")
    for row in GRID:
        name = row[0]
        if winner:
            break
        if name in results and len(results[name].get("per_seed", [])) == len(cfg["seeds"]):
            v = results[name]["VERDICT"]
            print(f"  [{name}] already complete: {v['TOKEN']}")
            if v["TOKEN"] == "N2GATE-PASS":
                winner = name
            continue
        print(f"  === config {name}: {dict(zip(['name','form','wire','n_bank','n_hid','beta','h2'], row))} ===",
              flush=True)
        per_seed = results.get(name, {}).get("per_seed", [])
        for seed in cfg["seeds"][len(per_seed):]:
            per_seed.append(run_phase1_seed(cfg, row, seed, quiet=False))
            results[name] = {"per_seed": per_seed}
            with open(P1_JSON, "w") as f:
                json.dump(results, f, indent=2, default=float)
        verdict = adjudicate_phase1(per_seed)
        results[name]["VERDICT"] = verdict
        results[name]["grid_row"] = list(row)
        with open(P1_JSON, "w") as f:
            json.dump(results, f, indent=2, default=float)
        print(f"  [{name}] TOKEN={verdict['TOKEN']}  bptt={verdict['bptt']:.3f} "
              f"(need >= {verdict['majority'] + v4g.MARGIN_FEAS:.3f})  "
              f"frozen_max={verdict['oracle_frozen_max']:.3f}  room={verdict['room']:+.3f}", flush=True)
        if verdict["TOKEN"] == "N2GATE-PASS":
            winner = name
    results["winner"] = winner
    results["elapsed_s"] = time.time() - t0
    with open(P1_JSON, "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\nwrote {P1_JSON} ({results['elapsed_s']:.0f}s)")
    print("\n=== PHASE-1 GATE TABLE ===")
    for row in GRID:
        name = row[0]
        if name not in results or "VERDICT" not in results.get(name, {}):
            print(f"  {name:4s} (not run -- earlier config passed)" if winner else
                  f"  {name:4s} (not run)")
            continue
        v = results[name]["VERDICT"]
        print(f"  {name:4s} maj={v['majority']:.3f} bptt={v['bptt']:.3f} orN2={v['oracle_randN2']:.3f} "
              f"orWIRE={v['oracle_wire']:.3f} room={v['room']:+.3f} -> {v['TOKEN']}")
    print(f"\nWINNER: {winner if winner else 'NONE -- decisive negative, phase 2 does not run'}")
    return results


def rescue_cmd():
    """The pre-registered overfit-rescue contingency (prereg SS4): among N2GATE-FAIL-INFEASIBLE
    configs with mean (train_acc - heldout_acc) >= 0.25, re-run AT MOST 2 (frozen selection rule:
    the two LARGEST gaps; ties to grid order) once each at n_train = bptt_n = 1200.  Stops at the
    first N2GATE-PASS.  Results stored as '<name>-R1200'; a pass sets winner accordingly."""
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"REFUSED: {why} (prereg-before-stats discipline)")
    if not os.path.exists(P1_JSON):
        sys.exit("REFUSED: no phase-1 results (run --phase1 first)")
    with open(P1_JSON) as f:
        results = json.load(f)
    if results.get("winner"):
        print(f"winner already set ({results['winner']}) -- no rescue needed")
        return results
    qual = []
    for row in GRID:
        name = row[0]
        rec = results.get(name)
        if not rec or "VERDICT" not in rec:
            continue
        if not rec["VERDICT"]["TOKEN"].startswith("N2GATE-FAIL-INFEASIBLE"):
            continue
        gap = float(np.mean([s["bptt_train_acc"] for s in rec["per_seed"]])
                    - np.mean([s["bptt"] for s in rec["per_seed"]]))
        if gap >= 0.25:
            qual.append((gap, name, row))
    qual.sort(key=lambda t: -t[0])
    chosen = qual[:2]
    print(f"qualifying configs (gap>=0.25): {[(n, round(g,3)) for g, n, _ in qual]}; "
          f"rescuing (cap 2): {[n for _, n, _ in chosen]}", flush=True)
    results.setdefault("rescue_selection", {
        "qualifying": [[n, g] for g, n, _ in qual],
        "chosen": [n for _, n, _ in chosen],
        "rule": "two largest mean train-heldout gaps among N2GATE-FAIL-INFEASIBLE, cap 2 (prereg SS4)"})
    cfg = make_config("dev1200")
    t0 = time.time()
    winner = None
    for gap, name, row in chosen:
        if winner:
            break
        key = f"{name}-R1200"
        per_seed = results.get(key, {}).get("per_seed", [])
        for seed in cfg["seeds"][len(per_seed):]:
            per_seed.append(run_phase1_seed(cfg, row, seed, quiet=False))
            results[key] = {"per_seed": per_seed}
            with open(P1_JSON, "w") as f:
                json.dump(results, f, indent=2, default=float)
        verdict = adjudicate_phase1(per_seed)
        results[key]["VERDICT"] = verdict
        results[key]["grid_row"] = list(row)
        results[key]["rescue_gap_at_260"] = gap
        with open(P1_JSON, "w") as f:
            json.dump(results, f, indent=2, default=float)
        print(f"  [{key}] TOKEN={verdict['TOKEN']}  bptt={verdict['bptt']:.3f} "
              f"(need >= {verdict['majority'] + v4g.MARGIN_FEAS:.3f})  "
              f"frozen_max={verdict['oracle_frozen_max']:.3f}  room={verdict['room']:+.3f}", flush=True)
        if verdict["TOKEN"] == "N2GATE-PASS":
            winner = key
    results["winner"] = winner
    results["rescue_elapsed_s"] = time.time() - t0
    with open(P1_JSON, "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\nRESCUE WINNER: {winner if winner else 'NONE -- decisive negative stands, phase 2 does not run'}")
    return results


def phase2_cmd():
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"REFUSED: {why} (prereg-before-stats discipline)")
    if not os.path.exists(P1_JSON):
        sys.exit("REFUSED: no phase-1 results (run --phase1 first)")
    with open(P1_JSON) as f:
        p1 = json.load(f)
    winner = p1.get("winner")
    if not winner:
        sys.exit("REFUSED: phase-1 gate did not pass on any config -- phase 2 does not run (prereg SS4)")
    t0 = time.time()
    cfg = make_config("dev1200" if winner.endswith("-R1200") else "dev")
    row = tuple(p1[winner]["grid_row"])
    cfg2 = grid_cfg2(row, K_ARY=len(v4g.CANDIDATES[TASK_NAME]["fact_pos"]))
    print(f"=== phase 2 on winner {winner}: {cfg2} ===", flush=True)
    results = {}
    if os.path.exists(P2_JSON):
        with open(P2_JSON) as f:
            results = json.load(f)
    # R6: K-gradcheck AT the verdict config, BEFORE arms (prereg SS6.2)
    if "gradcheck" not in results:
        results["gradcheck"] = gradcheck_k_n2(cfg, cfg2, seed=0, n_ex=3, n_probe=16)
        with open(P2_JSON, "w") as f:
            json.dump(results, f, indent=2, default=float)
    gc = results["gradcheck"]
    train_S, train_a = bool(gc["pass_S"]), bool(gc["pass_a"])
    if not (train_S or train_a):
        results["TOKEN"] = "V4-GRADCHECK-FAIL"
        with open(P2_JSON, "w") as f:
            json.dump(results, f, indent=2, default=float)
        print("V4-GRADCHECK-FAIL: both families fail cos>=0.5 at config -- arms do not run "
              "(decisive reportable finding, prereg SS6.2)")
        return results
    if not (train_S and train_a):
        print(f"  NOTE (pre-registered instrument decision): family "
              f"{'a' if not train_a else 'S'} fails gradcheck -- its updates are DISABLED for the "
              f"arms and disclosed in the readout.")
    results["families"] = {"train_S": train_S, "train_a": train_a}
    per_seed = results.get("per_seed", [])
    for seed in cfg["seeds"][len(per_seed):]:
        print(f"  === seed {seed} ===", flush=True)
        per_seed.append(run_phase2_seed(cfg, cfg2, seed, train_S, train_a, quiet=False))
        results["per_seed"] = per_seed
        with open(P2_JSON, "w") as f:
            json.dump(results, f, indent=2, default=float)
    bptt_cited = p1[winner]["VERDICT"]["bptt"]
    results["VERDICT"] = adjudicate_phase2(per_seed, bptt_cited)
    results["winner_config"] = cfg2
    results["elapsed_s"] = time.time() - t0
    with open(P2_JSON, "w") as f:
        json.dump(results, f, indent=2, default=float)
    v = results["VERDICT"]
    print(f"\n=== PHASE-2 ARM TABLE (TRACK-FINAL, 3 seeds) ===")
    print(f"  floor(maj,pooled)={v['floor']:.3f}  bptt(cited)={bptt_cited:.3f}")
    for armname in ("full", "frozen", "shuffle"):
        print(f"  {armname:8s} {v[armname]:.3f}  vals={[f'{x:.3f}' for x in v[armname + '_vals']]}  "
              f"collapsed={v[armname + '_collapsed']}")
    print(f"  TOKEN: {v['TOKEN']}")
    return results


def main():
    threading.Thread(target=_watchdog, daemon=True).start()
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--phase1", action="store_true")
    ap.add_argument("--rescue", action="store_true")
    ap.add_argument("--phase2", action="store_true")
    a = ap.parse_args()
    if a.smoke:
        smoke_cmd()
    elif a.phase1:
        phase1_cmd()
    elif a.rescue:
        rescue_cmd()
    elif a.phase2:
        phase2_cmd()
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
