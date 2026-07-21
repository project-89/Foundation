#!/usr/bin/env python3
"""
LM-HELLO v4 RING-PHASE GATE -- put the group structure in the WIRE.  Prereg:
docs/LM_HELLO_V4_RINGGATE_PREREG_2026-07-20.md (committed BEFORE any statistics).

THE HYPOTHESIS (prereg SS1-2): BindTask's label y=(sum_k w_k v_k) mod C is a CIRCLE-GROUP operation, and
a phase oscillator's state theta in R/2piZ is an element of that same group.  Ring-code fact k's wire bank
to psi_k = 2pi w_k v_k / C; then the label is the phase SUM phi_y = sum_k psi_k (mod 2pi) and -- IF the
substrate's own phase arithmetic performs the sum -- nothing needs to LEARN the combination.

THE SUMMING-MECHANISM DERIVATION (prereg SS2, the heart): a per-site DRIVE delivers ONE phase (Claim 1,
the delivery leg already won by v4).  But a Kuramoto mean-field settle ADDS PHASORS -> its equilibrium is
the circular MEAN arg(sum c_k e^{i psi_k}), NOT the phase sum (Claim 2); content-K gating modulates
coupling STRENGTH, still a phasor DIFFERENCE, and cannot synthesize the phasor PRODUCT e^{i sum psi}
(Claim 3, predicts BPTT infeasible); a LINEAR readout on per-fact [cos,sin] has no product terms so cannot
add phases (Claim 5, predicts oracle_wire ~ chance).  The ONE mechanism that adds is bond FRUSTRATION -- a
twisted-bond ladder / sequential accumulator (Claim 4) -- which encodes each psi_k as a fixed input-
dependent twist, a FIXED wire with NOTHING learned.  Pairwise untwisted Kuramoto (random OR learned)
cannot.  The circle group's operation (phasor MULTIPLICATION) is not Kuramoto's (phasor ADDITION).

PHASE 1 (--phase1): the THREE-WAY ring gate.  Arms per config x seed: bptt_ring (leg a, illegal ceiling),
oracle_randN2 (leg b, saturation), oracle_wire (leg c, linear read on ring features).  Plus four frozen
MECHANISM PROBES computed once per seed (localize the broken leg): oracle_wire_n1decode (leg c through a
fixed N1-decoder), oracle_barycenter (Claim 2), oracle_ladder (accumulator, Claim 4), oracle_twistsettle
(symmetric twist relaxation, Claim 4).  Gate: SATURATED if a frozen probe clears majority+0.15; else PASS
if bptt clears AND has room >=0.15; else INFEASIBLE (broken leg named by the probes).
PHASE 2 (--phase2, gated on PASS): the certified EP arms, v4 machinery VERBATIM on the ring psi.

lm_hello*.py (v1/v2/v3/precheckA) + lm_hello_v4_taskgate*.py + lm_hello_v4.py are ALL READ-ONLY (imported,
never edited).  N1's couplings are FROZEN in every arm.  NO git writes from this rig.

Run:  ../../../.venv/bin/python lm_hello_v4_ringgate.py --smoke     (machinery selftests; NOT the gate)
      ../../../.venv/bin/python lm_hello_v4_ringgate.py --phase1    (the three-way gate, R1-R3, checkpointed)
      ../../../.venv/bin/python lm_hello_v4_ringgate.py --phase2    (EP arms; refuses without a phase-1 PASS)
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

import lm_hello_v3 as v3                    # noqa: E402  READ-ONLY (substrate/ear/flux/mouth/gradcheck)
import lm_hello_v4_taskgate as v4g          # noqa: E402  READ-ONLY (BindTask, dense N1, gate bars)
import lm_hello_v4 as v4                     # noqa: E402  READ-ONLY (N1 cache, N2 settle, bptt, EP arms)

PREREG = "docs/LM_HELLO_V4_RINGGATE_PREREG_2026-07-20.md"
P1_JSON = os.path.join(_HERE, "lm_hello_v4_ringgate_results.json")
P2_JSON = os.path.join(_HERE, "lm_hello_v4_ringgate_phase2_results.json")

wrap = v3.wrap
TASK_NAME = "BIND3"
MARGIN = v4g.MARGIN_FEAS       # 0.15 (imported, frozen)
ROOM = v4g.ROOM_MARGIN         # 0.15 (imported, frozen)

# grid rows: (name, form, wire, n_bank, n_hid, beta, h2)   [prereg SS5, frozen order]
GRID = [
    ("R1", "pairlocal", "bank",  8,  8, 4.0, 4.0),
    ("R2", "pairlocal", "bank", 12, 12, 4.0, 4.0),
    ("R3", "laplacian", "bank", 12, 12, 8.0, 4.0),
]


def _watchdog():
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
# OPERANDS -- recover v_k from the input tokens (deterministic, same seeds as v4.build_n1_cache).
# v_k = X[:, fact_pos[k]] - n_filler   (BindTask.make_batch item-token convention).
# ================================================================================================
def operands(cfg, seed):
    task = v4g.BindTask(seed=seed, **v4g.CANDIDATES[TASK_NAME])
    Xtr, ytr = task.make_batch(cfg["n_train"], seed=100 + 7 * seed)
    Xte, yte = task.make_batch(cfg["n_heldout"], seed=300 + 7 * seed)
    fp = np.array(task.fact_pos)
    v_tr = Xtr[:, fp] - task.n_filler          # (B, K_ARY)
    v_te = Xte[:, fp] - task.n_filler
    return dict(v_tr=v_tr.astype(int), v_te=v_te.astype(int), ytr=ytr.astype(int),
                yte=yte.astype(int), w=np.array(task.weights, dtype=float), C=task.C, task=task)


# ================================================================================================
# THE RING WIRE (fixed, never trained -- prereg SS4).  Bank k of N2 driven to psi_k = 2pi w_k v_k/C.
# ================================================================================================
def ring_psi(cfg2, v, w, C):
    """v: (B, K_ARY) operands.  -> (psi (B, N2), hvec (N2,)).  Banks driven to psi_k; hidden sites 0."""
    K_ARY, nb, nh, N2 = cfg2["K_ARY"], cfg2["n_bank"], cfg2["n_hid"], cfg2["N2"]
    B = v.shape[0]
    psi = np.zeros((B, N2))
    hvec = np.zeros(N2)
    for k in range(K_ARY):
        sl = slice(k * nb, (k + 1) * nb)
        psi_k = wrap(2.0 * np.pi * w[k] * v[:, k] / C)     # (B,)  per-bank offset = 0 (gauge, prereg SS4)
        psi[:, sl] = psi_k[:, None]                        # coherent coded bank: all sites share psi_k
        hvec[sl] = cfg2["h2"]
    return psi, hvec


def ring_features(v, w, C):
    """Per-fact ring features [cos psi_k, sin psi_k]_k -> (B, 2*K_ARY).  Leg-c oracle input."""
    cols = []
    for k in range(len(w)):
        p = 2.0 * np.pi * w[k] * v[:, k] / C
        cols.append(np.cos(p)); cols.append(np.sin(p))
    return np.stack(cols, axis=1)


# ================================================================================================
# MECHANISM PROBES (prereg SS4) -- frozen, localize the broken leg.
# ================================================================================================
def barycenter_probe(v_tr, v_te, ytr, yte, w, C, K_ARY, seed):
    """Claim 2: K banks hard-driven to psi_k + 1 summing site coupled unit-weight to all banks; settle;
    read the summing site.  Predict circular mean (~chance)."""
    Nb = K_ARY + 1                                          # K bank sites + 1 summing site (index K)
    cfg2b = dict(form="pairlocal", beta=4.0, N2=Nb)
    S = np.zeros((Nb, Nb)); a = np.zeros((Nb, Nb))
    for k in range(K_ARY):
        S[K_ARY, k] = S[k, K_ARY] = 1.0                     # summing site <-> each bank, unit weight
    hvec = np.zeros(Nb); hvec[:K_ARY] = 8.0                 # hard drive pins banks at psi_k
    theta0 = np.zeros(Nb)

    def feats(v):
        psi = np.zeros((v.shape[0], Nb))
        for k in range(K_ARY):
            psi[:, k] = wrap(2.0 * np.pi * w[k] * v[:, k] / C)
        th = v4.n2_settle_np(cfg2b, S, a, psi, hvec, theta0, 80)
        return np.concatenate([np.cos(th[:, K_ARY:K_ARY + 1]), np.sin(th[:, K_ARY:K_ARY + 1])], axis=1)
    return v4.oracle_logistic(feats(v_tr), ytr, feats(v_te), yte, C, seed)


def accumulator_feats(v, w, C):
    """Claim 4: sequential accumulator theta_acc <- wrap(theta_acc + psi_k).  Terminal = phi_y exactly."""
    B = v.shape[0]
    acc = np.zeros(B)
    for k in range(len(w)):
        acc = wrap(acc + 2.0 * np.pi * w[k] * v[:, k] / C)
    return np.stack([np.cos(acc), np.sin(acc)], axis=1)


def twist_ladder_settle(v, w, C, h=12.0, J=2.0, n_iter=1500):
    """Claim 4: SYMMETRIC twisted-bond ladder RELAXATION.  a_0 pinned to psi_1; bond (a_{i-1},a_i) has
    twist psi_{i+1}; feed-forward equilibrium a_{K-1}=sum psi_k.  Energy -J cos(a_i-a_{i-1}-t)-h cos(a_0-psi_1)
    (a genuine symmetric twisted-XY energy).  Returns terminal-site [cos,sin] features (B,2)."""
    K = len(w)
    B = v.shape[0]
    psi = np.stack([wrap(2.0 * np.pi * w[k] * v[:, k] / C) for k in range(K)], axis=1)   # (B,K)
    a = np.zeros((B, K))
    step = 0.9 / (2.0 * (2 * J + h) + 1.0)
    for _ in range(n_iter):
        grad = np.zeros((B, K))
        grad[:, 0] += h * np.sin(a[:, 0] - psi[:, 0])                       # drive a_0 -> psi_1
        for i in range(1, K):
            s = np.sin(a[:, i] - a[:, i - 1] - psi[:, i])                    # bond twist = psi_{i+1}
            grad[:, i] += J * s
            grad[:, i - 1] += -J * s
        a = wrap(a - step * grad)
    term = a[:, K - 1]
    return np.stack([np.cos(term), np.sin(term)], axis=1), psi


def fit_logistic_predict(Xtr, ytr, Xte, M, seed, iters=600, lr=0.2):
    """Fixed one-time multiclass logistic decoder; returns argmax predictions (train, test)."""
    rng = np.random.default_rng(seed + 4242)
    mu = Xtr.mean(0); sd = np.maximum(Xtr.std(0), 1e-3)
    Xtr = (Xtr - mu) / sd; Xte = (Xte - mu) / sd
    W = rng.normal(0, 0.01, (Xtr.shape[1], M)); bb = np.zeros(M)
    for _ in range(iters):
        z = Xtr @ W + bb; z -= z.max(1, keepdims=True)
        p = np.exp(z); p /= p.sum(1, keepdims=True)
        g = p.copy(); g[np.arange(len(ytr)), ytr] -= 1.0
        W -= lr * (Xtr.T @ g) / len(ytr); bb -= lr * g.mean(0)
    return (Xtr @ W + bb).argmax(1), (Xte @ W + bb).argmax(1)


def wire_n1decode_probe(n1, op, seed):
    """Leg c through the REAL instrument: fit fixed per-seed decoders x_k -> v_k (a one-time calibration,
    NOT per-epoch learning), ring-code from vhat, oracle logistic on those features.  Predict ~chance."""
    x_tr, x_te = n1["x_tr"], n1["x_te"]          # (K_ARY, B, 2*N1)
    K_ARY = x_tr.shape[0]; C = op["C"]; w = op["w"]
    vhat_tr = np.zeros((x_tr.shape[1], K_ARY), dtype=int)
    vhat_te = np.zeros((x_te.shape[1], K_ARY), dtype=int)
    decode_acc = []
    for k in range(K_ARY):
        ptr, pte = fit_logistic_predict(x_tr[k], op["v_tr"][:, k], x_te[k], C, seed + k)
        vhat_tr[:, k] = ptr; vhat_te[:, k] = pte
        decode_acc.append(float((pte == op["v_te"][:, k]).mean()))
    Ftr = ring_features(vhat_tr, w, C); Fte = ring_features(vhat_te, w, C)
    r = v4.oracle_logistic(Ftr, op["ytr"], Fte, op["yte"], C, seed)
    r["decode_acc"] = decode_acc
    return r


def drive_fidelity(cfg2, th_tr, th_te, op, seed):
    """Decode v_k from settled bank phases (reported precondition, prereg SS8.3): is the ring code
    delivered onto the banks?  Not a gate."""
    nb, K_ARY, C = cfg2["n_bank"], cfg2["K_ARY"], op["C"]
    accs = []
    for k in range(K_ARY):
        sl = slice(k * nb, (k + 1) * nb)
        Ftr = np.concatenate([np.cos(th_tr[:, sl]), np.sin(th_tr[:, sl])], axis=1)
        Fte = np.concatenate([np.cos(th_te[:, sl]), np.sin(th_te[:, sl])], axis=1)
        _, pte = fit_logistic_predict(Ftr, op["v_tr"][:, k], Fte, C, seed + 900 + k)
        accs.append(float((pte == op["v_te"][:, k]).mean()))
    return accs


# ================================================================================================
# PER-SEED DIAGNOSTICS (config-independent; computed once per seed)
# ================================================================================================
def seed_diagnostics(cfg, op, seed, quiet=False):
    n1 = v4.build_n1_cache(cfg, seed, quiet=True)
    assert np.array_equal(n1["ytr"].astype(int), op["ytr"]), "operand/cache label mismatch (seed check)"
    K_ARY, C, w = op["v_tr"].shape[1], op["C"], op["w"]
    # leg c (idealized ground-truth ring features)
    orwire = v4.oracle_logistic(ring_features(op["v_tr"], w, C), op["ytr"],
                                ring_features(op["v_te"], w, C), op["yte"], C, seed)
    # leg c through the real N1 decoder
    orwire_n1 = wire_n1decode_probe(n1, op, seed)
    # Claim-2 barycenter
    orbary = barycenter_probe(op["v_tr"], op["v_te"], op["ytr"], op["yte"], w, C, K_ARY, seed)
    # Claim-4 accumulator (exact) + symmetric twist relaxation
    orladder = v4.oracle_logistic(accumulator_feats(op["v_tr"], w, C), op["ytr"],
                                  accumulator_feats(op["v_te"], w, C), op["yte"], C, seed)
    Ftr_tw, _ = twist_ladder_settle(op["v_tr"], w, C)
    Fte_tw, _ = twist_ladder_settle(op["v_te"], w, C)
    ortwist = v4.oracle_logistic(Ftr_tw, op["ytr"], Fte_tw, op["yte"], C, seed)
    rec = {"oracle_wire": orwire["acc"], "oracle_wire_diag": orwire,
           "oracle_wire_n1decode": orwire_n1["acc"], "oracle_wire_n1decode_diag": orwire_n1,
           "oracle_barycenter": orbary["acc"], "oracle_barycenter_diag": orbary,
           "oracle_ladder": orladder["acc"], "oracle_ladder_diag": orladder,
           "oracle_twistsettle": ortwist["acc"], "oracle_twistsettle_diag": ortwist}
    if not quiet:
        print(f"    [diag seed={seed}] wire={orwire['acc']:.3f} wire_n1={orwire_n1['acc']:.3f} "
              f"(decode {['%.2f' % d for d in orwire_n1['decode_acc']]}) bary={orbary['acc']:.3f} "
              f"ladder={orladder['acc']:.3f} twist={ortwist['acc']:.3f}", flush=True)
    return rec


# ================================================================================================
# PHASE-1 GATE ARMS (per config x seed)
# ================================================================================================
def run_phase1_seed(cfg, row, seed, diag, quiet=False):
    cfg2 = v4.grid_cfg2(row, K_ARY=len(v4g.CANDIDATES[TASK_NAME]["fact_pos"]))
    op = operands(cfg, seed)
    n1 = v4.build_n1_cache(cfg, seed, quiet=True)
    majority, pooled = float(n1["majority"]), float(n1["pooled"])
    w, C = op["w"], op["C"]
    psi_tr, hvec = ring_psi(cfg2, op["v_tr"], w, C)
    psi_te, _ = ring_psi(cfg2, op["v_te"], w, C)
    ytr, yte = op["ytr"], op["yte"]
    S0, a0, theta0 = v4.n2_init(cfg2, seed)
    # leg a: BPTT ceiling on the ring wire (v4.bptt_n2 VERBATIM)
    t0 = time.time()
    bp = v4.bptt_n2(cfg, cfg2, psi_tr, hvec, ytr, psi_te, yte, theta0, S0, a0, seed, quiet=quiet)
    t_bptt = time.time() - t0
    # leg b: frozen-random-N2 oracle on the ring wire
    th_tr = v4.n2_settle_np(cfg2, S0, a0, psi_tr, hvec, theta0, cfg["n2_settle"])
    th_te = v4.n2_settle_np(cfg2, S0, a0, psi_te, hvec, theta0, cfg["n2_settle"])
    orn2 = v4.oracle_logistic(v4.n2_feats(th_tr), ytr, v4.n2_feats(th_te), yte, C, seed)
    fidelity = drive_fidelity(cfg2, th_tr, th_te, op, seed)
    rec = {"majority": majority, "pooled": pooled,
           "bptt": bp["acc"], "bptt_train_acc": bp["train_acc"], "bptt_diag": bp, "bptt_seconds": t_bptt,
           "oracle_randN2": orn2["acc"], "oracle_randN2_diag": orn2,
           "oracle_wire": diag["oracle_wire"], "drive_fidelity": fidelity,
           # carry the diagnostics for the record
           "oracle_wire_n1decode": diag["oracle_wire_n1decode"],
           "oracle_barycenter": diag["oracle_barycenter"], "oracle_ladder": diag["oracle_ladder"],
           "oracle_twistsettle": diag["oracle_twistsettle"]}
    if not quiet:
        print(f"    [{cfg2['name']} seed={seed}] maj={majority:.3f} bptt={bp['acc']:.3f} "
              f"(train {bp['train_acc']:.3f}, {t_bptt:.0f}s) orN2={orn2['acc']:.3f} "
              f"orWIRE={diag['oracle_wire']:.3f} fid={['%.2f' % f for f in fidelity]}", flush=True)
    return rec


def ring_gate_token(bptt, majority, orn2, orwire):
    frozen_max = max(orn2, orwire)
    if frozen_max >= majority + MARGIN:
        return "RING-GATE-FAIL-SATURATED"
    if bptt >= majority + MARGIN and (bptt - frozen_max) >= ROOM:
        return "RING-GATE-PASS"
    return "RING-GATE-FAIL-INFEASIBLE"


def adjudicate_phase1(per_seed):
    def mean_of(k):
        return float(np.mean([r[k] for r in per_seed]))
    majority, bptt = mean_of("majority"), mean_of("bptt")
    orn2, orwire = mean_of("oracle_randN2"), mean_of("oracle_wire")
    token = ring_gate_token(bptt, majority, orn2, orwire)
    flips = []
    if len(per_seed) >= 3:
        for drop in range(len(per_seed)):
            sub = [per_seed[i] for i in range(len(per_seed)) if i != drop]
            t2 = ring_gate_token(float(np.mean([r["bptt"] for r in sub])),
                                 float(np.mean([r["majority"] for r in sub])),
                                 float(np.mean([r["oracle_randN2"] for r in sub])),
                                 float(np.mean([r["oracle_wire"] for r in sub])))
            flips.append(t2)
        if any(f != token for f in flips):
            token += " (seed-removal flip: " + ",".join(flips) + ")"
    return {"TOKEN": token, "leave_one_out": flips,
            "majority": majority, "pooled": mean_of("pooled"), "bptt": bptt,
            "bptt_train_acc": mean_of("bptt_train_acc"),
            "oracle_randN2": orn2, "oracle_wire": orwire,
            "oracle_wire_n1decode": mean_of("oracle_wire_n1decode"),
            "oracle_barycenter": mean_of("oracle_barycenter"),
            "oracle_ladder": mean_of("oracle_ladder"),
            "oracle_twistsettle": mean_of("oracle_twistsettle"),
            "frozen_max": max(orn2, orwire), "room": bptt - max(orn2, orwire),
            "need_bptt": majority + MARGIN,
            "pooled_ok": bool(abs(mean_of("pooled") - majority) < 0.10),
            "drive_fidelity_mean": float(np.mean([np.mean(r["drive_fidelity"]) for r in per_seed]))}


# ================================================================================================
# PREREG GATE + SMOKE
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
    print("=== parity selftest (torch settle == numpy settle) ===")
    out["parity"] = v4.parity_selftest()
    print(f"  parity max|dtheta|: {out['parity']}  PASS")
    print("=== mouth closed-form gradcheck (PROVEN-exact bars) ===")
    gc = v3.gradcheck_mouth_flux(D=2 * 32, A=5, beta=0.02, seed=0)
    out["mouth_gradcheck"] = gc
    print(f"  cos={gc['cos_sim']:.6f} resid={gc['fd_residual']:.2e} pass={gc['pass']}")
    assert gc["pass"], "mouth gradcheck FAILED"
    # ring-code selftests: accumulator + twist ladder must recover the label phase
    print("=== ring-code mechanism selftests (accumulator + twist ladder recover the label phase) ===")
    cfg = dict(n_train=200, n_heldout=200, n1_settle=8, n2_settle=15, mode="smoke",
               bptt_epochs=1, bptt_lr=5e-3, bptt_lr_head=5e-2)
    op = operands(cfg, 0)
    w, C = op["w"], op["C"]
    # accumulator phase must equal phi_y = 2pi y / C exactly
    acc = np.zeros(op["v_tr"].shape[0])
    for k in range(len(w)):
        acc = wrap(acc + 2.0 * np.pi * w[k] * op["v_tr"][:, k] / C)
    phi_y = wrap(2.0 * np.pi * op["ytr"] / C)
    acc_err = float(np.max(np.abs(wrap(acc - phi_y))))
    lad = v4.oracle_logistic(accumulator_feats(op["v_tr"], w, C), op["ytr"],
                             accumulator_feats(op["v_te"], w, C), op["yte"], C, 0)
    Ftr_tw, psi = twist_ladder_settle(op["v_tr"], w, C)
    tw = v4.oracle_logistic(Ftr_tw, op["ytr"], twist_ladder_settle(op["v_te"], w, C)[0],
                            op["yte"], C, 0)
    # twist-ladder terminal must match sum psi
    term = np.arctan2(Ftr_tw[:, 1], Ftr_tw[:, 0])
    sumpsi = wrap(psi.sum(1))
    tw_err = float(np.max(np.abs(wrap(term - sumpsi))))
    wire = v4.oracle_logistic(ring_features(op["v_tr"], w, C), op["ytr"],
                              ring_features(op["v_te"], w, C), op["yte"], C, 0)
    print(f"  accumulator phase err vs 2pi y/C: {acc_err:.2e}  -> oracle acc={lad['acc']:.3f} (expect ~1)")
    print(f"  twist-ladder terminal err vs sum psi: {tw_err:.2e} -> oracle acc={tw['acc']:.3f} (expect ~1)")
    print(f"  leg-c linear ring-feature read: {wire['acc']:.3f} (expect ~chance {1.0/C:.3f})")
    out["selftest"] = {"acc_err": acc_err, "ladder_acc": lad["acc"], "tw_err": tw_err,
                       "twist_acc": tw["acc"], "wire_acc": wire["acc"], "chance": 1.0 / C}
    assert acc_err < 1e-9, f"accumulator phase != 2pi y/C ({acc_err})"
    assert lad["acc"] > 0.99, f"accumulator oracle should saturate ({lad['acc']})"
    # fidelity per prereg SS4/SS8.4 = oracle accuracy (>=0.90); the small tw_err residual is finite-strength
    # symmetric-chain convergence, not an error (the true equilibrium a_0=psi_1,a_i=a_{i-1}+psi_{i+1} is exact).
    assert tw["acc"] > 0.99, f"twist-ladder oracle should saturate ({tw['acc']})"
    assert tw_err < 0.35, f"twist ladder terminal too far from sum psi ({tw_err})"
    print("=== phase-1 machinery (R1, smoke scale; NOT the gate) ===")
    cfg_s = v4.make_config("smoke")
    diag = seed_diagnostics(cfg_s, operands(cfg_s, 0), 0, quiet=False)
    rec = run_phase1_seed(cfg_s, GRID[0], 0, diag, quiet=False)
    out["phase1_smoke"] = rec
    assert rec["oracle_randN2_diag"]["feat_std"] > 1e-6, "N2 features collapsed to a constant"
    out["elapsed_s"] = time.time() - t0
    with open(os.path.join(_HERE, "lm_hello_v4_ringgate_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print(f"wrote lm_hello_v4_ringgate_smoke.json ({out['elapsed_s']:.0f}s)")
    return out


def phase1_cmd():
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"REFUSED: {why} (prereg-before-stats discipline)")
    t0 = time.time()
    cfg = v4.make_config("dev")
    results = {}
    if os.path.exists(P1_JSON):
        with open(P1_JSON) as f:
            results = json.load(f)
    # per-seed diagnostics (config-independent), cached
    diags = results.get("diagnostics", {})
    for seed in cfg["seeds"]:
        if str(seed) not in diags:
            print(f"  === diagnostics seed {seed} ===", flush=True)
            diags[str(seed)] = seed_diagnostics(cfg, operands(cfg, seed), seed, quiet=False)
            results["diagnostics"] = diags
            with open(P1_JSON, "w") as f:
                json.dump(results, f, indent=2, default=float)
    winner = results.get("winner")
    for row in GRID:
        name = row[0]
        if winner:
            break
        if name in results and len(results[name].get("per_seed", [])) == len(cfg["seeds"]):
            v = results[name]["VERDICT"]
            print(f"  [{name}] already complete: {v['TOKEN']}")
            if v["TOKEN"] == "RING-GATE-PASS":
                winner = name
            continue
        print(f"  === config {name}: {dict(zip(['name','form','wire','n_bank','n_hid','beta','h2'], row))} ===",
              flush=True)
        per_seed = results.get(name, {}).get("per_seed", [])
        for seed in cfg["seeds"][len(per_seed):]:
            per_seed.append(run_phase1_seed(cfg, row, seed, diags[str(seed)], quiet=False))
            results[name] = {"per_seed": per_seed}
            with open(P1_JSON, "w") as f:
                json.dump(results, f, indent=2, default=float)
        verdict = adjudicate_phase1(per_seed)
        results[name] = {"per_seed": per_seed, "VERDICT": verdict, "grid_row": list(row)}
        with open(P1_JSON, "w") as f:
            json.dump(results, f, indent=2, default=float)
        print(f"  [{name}] TOKEN={verdict['TOKEN']}  bptt={verdict['bptt']:.3f} "
              f"(need>={verdict['need_bptt']:.3f}) frozen_max={verdict['frozen_max']:.3f} "
              f"room={verdict['room']:+.3f} fid={verdict['drive_fidelity_mean']:.2f}", flush=True)
        if verdict["TOKEN"] == "RING-GATE-PASS":
            winner = name
    results["winner"] = winner
    results["elapsed_s"] = time.time() - t0
    with open(P1_JSON, "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\nwrote {P1_JSON} ({results['elapsed_s']:.0f}s)")
    print("\n=== PHASE-1 RING-GATE TABLE ===")
    d0 = diags[str(cfg["seeds"][0])]
    for row in GRID:
        name = row[0]
        if name not in results or "VERDICT" not in results.get(name, {}):
            print(f"  {name} (not run -- earlier config passed)")
            continue
        v = results[name]["VERDICT"]
        print(f"  {name} maj={v['majority']:.3f} bptt={v['bptt']:.3f} (train {v['bptt_train_acc']:.3f}) "
              f"orN2={v['oracle_randN2']:.3f} orWIRE={v['oracle_wire']:.3f} room={v['room']:+.3f} "
              f"-> {v['TOKEN']}")
    v0 = results[GRID[0][0]]["VERDICT"]
    print(f"  DIAGNOSTICS (mechanism localization, 3-seed mean): wire_n1decode={v0['oracle_wire_n1decode']:.3f} "
          f"barycenter={v0['oracle_barycenter']:.3f} ladder={v0['oracle_ladder']:.3f} "
          f"twistsettle={v0['oracle_twistsettle']:.3f}")
    print(f"\nWINNER: {winner if winner else 'NONE -- see token; phase 2 does not run'}")
    return results


# ================================================================================================
# PHASE-2 -- certified EP arms on the ring wire (v4 machinery VERBATIM; gated on a PASS)
# ================================================================================================
def ring_gradcheck_k(cfg, cfg2, op, seed=0, n_ex=3, n_probe=16):
    """R6 at the verdict config on the ring psi (mirrors v4.gradcheck_k_n2; ring wire instead of random)."""
    w, C = op["w"], op["C"]
    psi_all, hvec = ring_psi(cfg2, op["v_tr"], w, C)
    ytr = op["ytr"]
    S0, a0, theta0 = v4.n2_init(cfg2, seed)
    rng = np.random.default_rng(seed + 12)
    N2 = cfg2["N2"]
    W, b = v3.init_mouth_flat(2 * N2, C, seed)
    W = W + rng.normal(0, 0.2, W.shape)
    lam = cfg["lam"]
    cos_S, cos_a = [], []
    for ei in range(n_ex):
        psi = psi_all[ei:ei + 1]; y = ytr[ei:ei + 1]
        th_star = v4.n2_settle_np(cfg2, S0, a0, psi, hvec, theta0, cfg["n2_settle"])
        est_S, est_a = v4.k_contrast_n2(cfg, cfg2, S0, a0, psi, hvec, th_star, W, b, y)

        def loss_at(Sx, ax):
            thx = v4.n2_settle_np(cfg2, Sx, ax, psi, hvec, theta0, cfg["n2_settle"])
            return v3.expected_loss_flat(v4.n2_feats(thx), W, b, y, lam)
        eps = 1e-4
        iu = np.triu_indices(N2, k=1)
        pick = rng.choice(len(iu[0]), size=min(n_probe, len(iu[0])), replace=False)
        for fam, est, cos_list in (("S", est_S, cos_S), ("a", est_a, cos_a)):
            fd = np.zeros(len(pick)); ev = np.zeros(len(pick))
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
    return {"cos_S_mean": float(np.nanmean(cos_S)), "cos_a_mean": float(np.nanmean(cos_a)),
            "pass_S": bool(np.nanmean(cos_S) >= 0.5), "pass_a": bool(np.nanmean(cos_a) >= 0.5)}


def run_phase2_seed(cfg, cfg2, seed, train_S, train_a, quiet=False):
    op = operands(cfg, seed)
    n1 = v4.build_n1_cache(cfg, seed, quiet=True)
    w, C = op["w"], op["C"]
    psi_tr, hvec = ring_psi(cfg2, op["v_tr"], w, C)
    psi_te, _ = ring_psi(cfg2, op["v_te"], w, C)
    ytr, yte = op["ytr"], op["yte"]
    S0, a0, theta0 = v4.n2_init(cfg2, seed)
    rec = {"majority": float(n1["majority"]), "pooled": float(n1["pooled"])}
    for arm in ("full", "frozen", "shuffle"):
        t0 = time.time()
        S, a, mouth = v4.train_ep_n2(cfg, cfg2, psi_tr, hvec, ytr, theta0, S0, a0, seed, arm=arm,
                                     train_S=train_S, train_a=train_a, quiet=quiet)
        sc = v4.score_ep_n2(cfg, cfg2, S, a, mouth, psi_tr, ytr, psi_te, yte, hvec, theta0)
        sc["seconds"] = time.time() - t0
        rec[arm] = sc
        if not quiet:
            print(f"    [{arm} seed={seed}] acc={sc['acc']:.3f} pred_max={sc['pred_max']:.2f} "
                  f"({sc['seconds']:.0f}s)", flush=True)
    return rec


def phase2_cmd(n2settle=None):
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"REFUSED: {why} (prereg-before-stats discipline)")
    if not os.path.exists(P1_JSON):
        sys.exit("REFUSED: no phase-1 results (run --phase1 first)")
    with open(P1_JSON) as f:
        p1 = json.load(f)
    winner = p1.get("winner")
    if not winner:
        sys.exit("REFUSED: ring gate did not pass on any config -- phase 2 does not run (prereg SS5)")
    t0 = time.time()
    cfg = v4.make_config("dev")
    if n2settle is not None:                                # D-RING-2 (prereg SS12): settle-depth re-gate
        cfg = dict(cfg); cfg["n2_settle"] = int(n2settle)
        print(f"  [D-RING-2] settle-depth override n2_settle={cfg['n2_settle']} (disclosed deviation, "
              f"development-tier exploratory; prereg SS12)", flush=True)
    row = tuple(p1[winner]["grid_row"])
    cfg2 = v4.grid_cfg2(row, K_ARY=len(v4g.CANDIDATES[TASK_NAME]["fact_pos"]))
    p2_path = P2_JSON if n2settle is None else P2_JSON.replace(".json", f"_deep{cfg['n2_settle']}.json")
    print(f"=== phase 2 on winner {winner}: {cfg2}  (n2_settle={cfg['n2_settle']}) ===", flush=True)
    results = {}
    if os.path.exists(p2_path):
        with open(p2_path) as f:
            results = json.load(f)
    if "gradcheck" not in results:
        results["gradcheck"] = ring_gradcheck_k(cfg, cfg2, operands(cfg, 0), seed=0)
        results["n2_settle"] = cfg["n2_settle"]
        with open(p2_path, "w") as f:
            json.dump(results, f, indent=2, default=float)
    gc = results["gradcheck"]
    print(f"  R6 K-gradcheck @ n2_settle={cfg['n2_settle']}: cos_S={gc['cos_S_mean']:.3f} "
          f"cos_a={gc['cos_a_mean']:.3f} (pass_S={gc['pass_S']} pass_a={gc['pass_a']})", flush=True)
    train_S, train_a = bool(gc["pass_S"]), bool(gc["pass_a"])
    if not (train_S or train_a):
        results["TOKEN"] = "V4-GRADCHECK-FAIL" if n2settle is None else "V4-RING-GRADCHECK-FAIL(deep)"
        with open(p2_path, "w") as f:
            json.dump(results, f, indent=2, default=float)
        print(f"{results['TOKEN']}: both families fail cos>=0.5 -- arms do not run (prereg SS8/SS12)")
        return results
    results["families"] = {"train_S": train_S, "train_a": train_a}
    per_seed = results.get("per_seed", [])
    for seed in cfg["seeds"][len(per_seed):]:
        print(f"  === seed {seed} ===", flush=True)
        per_seed.append(run_phase2_seed(cfg, cfg2, seed, train_S, train_a, quiet=False))
        results["per_seed"] = per_seed
        with open(p2_path, "w") as f:
            json.dump(results, f, indent=2, default=float)
    v = v4.adjudicate_phase2(per_seed, p1[winner]["VERDICT"]["bptt"])
    # rename token to the ring family (same bar logic, prereg SS7)
    v["TOKEN"] = v["TOKEN"].replace("V4-", "V4-RING-")
    results["VERDICT"] = v
    results["winner_config"] = cfg2
    results["elapsed_s"] = time.time() - t0
    with open(p2_path, "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\n=== PHASE-2 ARM TABLE (TRACK-FINAL, 3 seeds) ===")
    print(f"  floor={v['floor']:.3f}  bptt(cited)={v['bptt_cited']:.3f}")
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
    ap.add_argument("--phase2", action="store_true")
    ap.add_argument("--n2settle", type=int, default=None,
                    help="D-RING-2 settle-depth override for --phase2 (disclosed deviation, prereg SS12)")
    a = ap.parse_args()
    if a.smoke:
        smoke_cmd()
    elif a.phase1:
        phase1_cmd()
    elif a.phase2:
        phase2_cmd(n2settle=a.n2settle)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
