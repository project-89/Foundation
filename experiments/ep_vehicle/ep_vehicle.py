#!/usr/bin/env python3
"""
THE EP VEHICLE — recurrent Kuramoto stream learner.
Implements foundation/docs/EP_VEHICLE_PREREG_2026-07-04.md (frozen §1-9) exactly.

Architecture (prereg §3): N_in=8 CLAMPED input oscillators (token phase-code
drive, streamed causally), N_int=16 internal + N_out=8 output FREE oscillators,
symmetric trainable pairwise K (P=468) + fixed onsite anchor a=0.25. Energy,
cost, settle rule, and estimator conventions are ep_toy.py's (matvec-form
gradient, identical math).

Arms (prereg §6): (1) EP symmetric ±β nudge (one-sided FORBIDDEN — Gap-4 hard
constraint); (2) BPTT-through-settling, manual numpy reverse-mode through the
same N*-step unroll (the fair oracle); (3) zeroth-order accept rule (Dec-18
class, faithful accept-only). Matched per-update norm eta, matched update
count (EP_BOUNDS_2026-07-03.md §2.3 protocol).

N* self-certification (prereg §5): mu = min lambda_min over free/+beta/-beta
clamped Hessians at settled sample windows (exact eigendecomposition);
N* = ceil(ln(C0/eps)/(-ln(1 - tau*mu))); binding empirical certificate
(truncation rel-err at N* <= eps, doubling escalation <=3). Settling depth is
an ACCURACY knob with a certificate, never a speed knob.

Leak audit (prereg §7): INVARIANT L — prediction at window t is a function of
(W as of last block boundary <= t, tokens_0..t, fixed init) only. CHECK-1
(eval path) and CHECK-2 (training path, all three arms) are mechanical
prefix-divergence certificates, asserted here.

Run:
  smoke   : python3 ep_vehicle.py --mode smoke
  verdict : python3 ep_vehicle.py --mode verdict --confirm-verdict \
                --seeds 42,43,44 --epochs 25 --train-len 2048 --ho-len 2048 \
                --out-tag verdict
            (GATED: the prereg must be git-committed BEFORE launch.)
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

# ----------------------------------------------------------------------------
# Frozen constants (prereg §3-6)
# ----------------------------------------------------------------------------
N_IN, N_INT, N_OUT = 8, 16, 8
N = N_IN + N_INT + N_OUT                      # 32 oscillators
IN_IDX = np.arange(0, N_IN)
FREE_IDX = np.arange(N_IN, N)
OUT_IDX = np.arange(N_IN + N_INT, N)
FREE_MASK = np.zeros(N)
FREE_MASK[FREE_IDX] = 1.0

VOCAB = 12
W_SCALE = 0.3
ANCHOR = 0.25                                 # fixed onsite anchor (never trained)
# BETA: AMENDED 0.1 -> 0.003 after the smoke's branch-continuation measurement
# (prereg §10 amendment A1): at beta >= 0.03 the nudged settles hop basins
# (|theta± - theta*| ~ 3-4 rad, estimator destroyed, cos 0.05-0.77); at 0.003
# continuation holds (displacement ~0.04 rad) and the settled symmetric bias is
# 4.2e-3 relative (clean O(beta^2)). Measured, disclosed, frozen before verdict.
BETA = 0.003                                  # symmetric nudge
BRANCH_GUARD_RAD = 0.5                        # E3 numeric guard (prereg §10 A2)
ETA = 0.05                                    # matched per-update norm
BLOCK_DEFAULT = 32
EPS_TRUNC = 0.05                              # stated bias budget (prereg §5)
C0_PREFACTOR = 10.0
M_CERT = 8
SETTLE_TOL_REF = 1e-12
SETTLE_MAX_ITER = 400_000

CODE_SEED = 89
TRAIN_STREAM_SEED = 891
HELDOUT_STREAM_SEED = 892
EVAL_INIT_SEED = 4242
LEAK_N_SETTLE = 150                           # leak checks: causality is depth-independent

PAIRS = [(i, j) for i in range(N) for j in range(i + 1, N)
         if (i >= N_IN or j >= N_IN)]         # >=1 free endpoint; no input-input bonds
PI_ = np.array([p[0] for p in PAIRS])
PJ_ = np.array([p[1] for p in PAIRS])
P_DIM = len(PAIRS)                            # 468

# ----------------------------------------------------------------------------
# Grammar (prereg §4): 12-token cyclic SVO-like Markov chain
# ----------------------------------------------------------------------------
def successors(k):
    nc = ((k // 4) + 1) % 3
    i = k % 4
    return (4 * nc + i, 4 * nc + (i + 1) % 4)   # probs 0.75 / 0.25


def transition_matrix():
    T = np.zeros((VOCAB, VOCAB))
    for k in range(VOCAB):
        a, b = successors(k)
        T[k, a] = 0.75
        T[k, b] = 0.25
    return T


def sample_stream(length, rng, start=None):
    toks = np.empty(length, dtype=int)
    toks[0] = rng.integers(0, VOCAB) if start is None else start
    for t in range(1, length):
        a, b = successors(int(toks[t - 1]))
        toks[t] = a if rng.random() < 0.75 else b
    return toks


def grammar_checks():
    T = transition_matrix()
    pi_v = np.ones(VOCAB) / VOCAB
    for _ in range(10000):
        pi_v = pi_v @ T
    stat_dev = float(np.max(np.abs(pi_v - 1.0 / VOCAB)))
    M = T + T @ T + T @ T @ T
    irreducible = bool(np.all(np.linalg.matrix_power(M, 4) > 0))
    assert stat_dev < 1e-12, "stationary distribution not uniform"
    assert irreducible, "grammar not irreducible"
    return {"stationary_max_dev_from_uniform": stat_dev,
            "irreducible": irreducible,
            "chance_uniform": 1.0 / VOCAB,
            "chance_category": 0.25,
            "optimal_accuracy": 0.75}


# ----------------------------------------------------------------------------
# Phase codes (prereg §3): frozen seed 89, shared across all arms/seeds
# ----------------------------------------------------------------------------
_code_rng = np.random.default_rng(CODE_SEED)
PHI_IN = _code_rng.uniform(-np.pi, np.pi, (VOCAB, N_IN))
PSI_OUT = _code_rng.uniform(-np.pi, np.pi, (VOCAB, N_OUT))


def code_margin():
    dmin = 1e18
    for a in range(VOCAB):
        for b in range(a + 1, VOCAB):
            dmin = min(dmin, float(np.sum(1 - np.cos(PSI_OUT[a] - PSI_OUT[b]))))
    return dmin


# ----------------------------------------------------------------------------
# Vehicle physics (ep_toy.py conventions; matvec form — identical math)
# ----------------------------------------------------------------------------
def make_weights(rng):
    A = rng.normal(0.0, W_SCALE, size=(N, N))
    W = (A + A.T) / np.sqrt(2.0)
    np.fill_diagonal(W, 0.0)
    W[np.ix_(IN_IDX, IN_IDX)] = 0.0
    return W


def step_of(W, beta):
    L = 2.0 * float(np.max(np.sum(np.abs(W), axis=1))) + abs(beta) + ANCHOR + 1e-9
    return 0.9 / L


def grad_theta(W, theta, beta, psi):
    """d(H + beta*C)/dtheta, all coords; caller masks clamped ones.
    sum_j W_ij sin(th_i - th_j) = sin th_i (W cos th)_i - cos th_i (W sin th)_i."""
    c, s = np.cos(theta), np.sin(theta)
    g = s * (W @ c) - c * (W @ s)
    g = g + ANCHOR * s * FREE_MASK
    if beta != 0.0:
        g[OUT_IDX] += beta * np.sin(theta[OUT_IDX] - psi)
    return g


def settle_n(W, theta0, beta, psi, n):
    theta = theta0.copy()
    step = step_of(W, beta)
    for _ in range(n):
        g = grad_theta(W, theta, beta, psi)
        g[IN_IDX] = 0.0
        theta = theta - step * g
    return theta


def settle_tol(W, theta0, beta, psi, tol=SETTLE_TOL_REF, max_iter=SETTLE_MAX_ITER):
    theta = theta0.copy()
    step = step_of(W, beta)
    for it in range(max_iter):
        g = grad_theta(W, theta, beta, psi)
        g[IN_IDX] = 0.0
        if np.max(np.abs(g)) < tol:
            return theta, it, True
        theta = theta - step * g
    return theta, max_iter, False


def hessian_free(W, theta, beta, psi):
    """Exact clamped Hessian of H + beta*C (free block), dense — for
    certification eigendecomposition and the implicit-adjoint ground truth."""
    d = theta[:, None] - theta[None, :]
    Hoff = -W * np.cos(d)
    Hdiag = np.sum(W * np.cos(d), axis=1) + ANCHOR * np.cos(theta) * FREE_MASK
    H = Hoff.copy()
    np.fill_diagonal(H, Hdiag)
    if beta != 0.0:
        idx = OUT_IDX
        H[idx, idx] += beta * np.cos(theta[idx] - psi)
    return H[np.ix_(FREE_IDX, FREE_IDX)]


def hess_vec(W, theta, v):
    """Free-phase (beta=0) Hessian-vector product, matvec form.
    v must be zero on IN; result is masked to free rows by the caller."""
    c, s = np.cos(theta), np.sin(theta)
    hdiag = c * (W @ c) + s * (W @ s) + ANCHOR * c * FREE_MASK
    off = c * (W @ (c * v)) + s * (W @ (s * v))
    return hdiag * v - off


def cost(theta, psi):
    return float(np.sum(1.0 - np.cos(theta[OUT_IDX] - psi)))


def decode(theta):
    costs = np.sum(1.0 - np.cos(theta[OUT_IDX][None, :] - PSI_OUT), axis=1)
    return int(np.argmin(costs))


def dHdW_pairs(theta):
    return -np.cos(theta[PI_] - theta[PJ_])


def upd_matrix(vec_pairs):
    dW = np.zeros((N, N))
    dW[PI_, PJ_] = vec_pairs
    dW[PJ_, PI_] = vec_pairs
    return dW


def true_grad_implicit(W, theta_star, psi):
    """Implicit-adjoint ground truth at a settled free state (toy's method;
    the anchor carries no W-dependence so the pair formula is unchanged)."""
    Hess = hessian_free(W, theta_star, 0.0, None)
    gc = np.zeros(N)
    gc[OUT_IDX] = np.sin(theta_star[OUT_IDX] - psi)
    lam_free = np.linalg.solve(Hess, gc[FREE_IDX])
    lam = np.zeros(N)
    lam[FREE_IDX] = lam_free
    s = np.sin(theta_star[PI_] - theta_star[PJ_])
    return -(lam[PI_] - lam[PJ_]) * s


def cos_sim(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na < 1e-300 or nb < 1e-300:
        return float("nan")
    return float(np.dot(a, b) / (na * nb))


def rel_err(est, truth):
    nt = np.linalg.norm(truth)
    return float(np.linalg.norm(est - truth) / nt) if nt > 1e-300 else float("nan")


def init_state(rng):
    th = np.zeros(N)
    th[FREE_IDX] = rng.uniform(-np.pi, np.pi, size=len(FREE_IDX))
    return th


# ----------------------------------------------------------------------------
# Per-window primitives (prereg §3 step, §6 arms)
# ----------------------------------------------------------------------------
def ep_window(W, state, tok, tok_next, n):
    """Free settle from carried state; symmetric ±beta nudges warm-started
    from the free endpoint; ONLY the free state is returned for carry."""
    th = state.copy()
    th[IN_IDX] = PHI_IN[tok]
    th_f = settle_n(W, th, 0.0, None, n)
    psi = PSI_OUT[tok_next]
    th_p = settle_n(W, th_f, +BETA, psi, n)
    th_m = settle_n(W, th_f, -BETA, psi, n)
    est = (dHdW_pairs(th_p) - dHdW_pairs(th_m)) / (2.0 * BETA)
    return est, th_f, cost(th_f, psi), decode(th_f)


def bptt_window(W, state, tok, tok_next, n):
    """Exact reverse-mode gradient of C(theta_n) through the N-step unroll.
    Carried initial state and step size treated as constants (prereg §6.2)."""
    th = state.copy()
    th[IN_IDX] = PHI_IN[tok]
    psi = PSI_OUT[tok_next]
    step = step_of(W, 0.0)
    traj = np.empty((n + 1, N))
    traj[0] = th
    for k in range(n):
        g = grad_theta(W, th, 0.0, None)
        g[IN_IDX] = 0.0
        th = th - step * g
        traj[k + 1] = th
    loss = cost(th, psi)
    pred = decode(th)
    lam = np.zeros(N)
    lam[OUT_IDX] = np.sin(th[OUT_IDX] - psi)      # dC/dtheta at the endpoint
    gW = np.zeros(P_DIM)
    for k in range(n - 1, -1, -1):
        thk = traj[k]
        s = np.sin(thk[PI_] - thk[PJ_])
        gW += (-step) * s * (lam[PI_] - lam[PJ_])
        Hl = hess_vec(W, thk, lam)
        Hl[IN_IDX] = 0.0
        lam = lam - step * Hl
        lam[IN_IDX] = 0.0
    return gW, th, loss, pred


def run_block_free(W, state0, toks, t0, t1, n):
    """Free-phase pass over windows [t0, t1) from a given start state
    (the zo arm's deployed pass and candidate pass)."""
    th = state0.copy()
    losses, preds = [], []
    for t in range(t0, t1):
        th[IN_IDX] = PHI_IN[toks[t]]
        th = settle_n(W, th, 0.0, None, n)
        preds.append(decode(th))
        losses.append(cost(th, PSI_OUT[toks[t + 1]]))
    return th, losses, preds


def evaluate(W, toks, n, reset_each=False, return_details=False):
    fixed = init_state(np.random.default_rng(EVAL_INIT_SEED))
    th = fixed.copy()
    correct, losses, preds = 0, [], []
    for t in range(len(toks) - 1):
        if reset_each:
            th = fixed.copy()
        th[IN_IDX] = PHI_IN[toks[t]]
        th = settle_n(W, th, 0.0, None, n)
        p = decode(th)
        preds.append(p)
        losses.append(cost(th, PSI_OUT[toks[t + 1]]))
        correct += int(p == toks[t + 1])
    acc = correct / (len(toks) - 1)
    if return_details:
        return acc, float(np.mean(losses)), preds, losses
    return acc, float(np.mean(losses))


# ----------------------------------------------------------------------------
# N* self-certification (prereg §5)
# ----------------------------------------------------------------------------
def certify(W, toks, cert_seed, label=""):
    L = len(toks)
    positions = [int(round((m + 0.5) * (L - 2) / M_CERT)) for m in range(M_CERT)]
    for attempt in range(2):                       # one redraw allowed (E1 step 2)
        rng = np.random.default_rng(cert_seed + attempt)
        eigs, settle_ok = [], True
        window_data = []
        branch_disp_max = 0.0
        for t in positions:
            tok, tokn = int(toks[t]), int(toks[t + 1])
            th0 = init_state(rng)
            th0[IN_IDX] = PHI_IN[tok]
            th_star, _, ok = settle_tol(W, th0, 0.0, None)
            if not ok:
                settle_ok = False
                break
            psi = PSI_OUT[tokn]
            eq_eigs = {}
            for name, bc in [("free", 0.0), ("plus", +BETA), ("minus", -BETA)]:
                if bc == 0.0:
                    th_eq = th_star
                else:
                    th_eq, _, ok2 = settle_tol(W, th_star, bc, psi)
                    if not ok2:
                        settle_ok = False
                        break
                    branch_disp_max = max(branch_disp_max, float(
                        np.max(np.abs(th_eq - th_star))))
                ev = np.linalg.eigvalsh(hessian_free(W, th_eq, bc, psi if bc else None))
                eq_eigs[name] = (float(ev[0]), float(ev[-1]))
                eigs.append(float(ev[0]))
            if not settle_ok:
                break
            window_data.append({"t": t, "tok": tok, "tok_next": tokn,
                                "theta_star": th_star, "psi": psi,
                                "eigs": eq_eigs})
        mu_min = min(eigs) if eigs else -1.0
        if settle_ok and mu_min > 1e-6:
            break
    else:
        pass
    if not settle_ok or mu_min <= 1e-6:
        raise RuntimeError(
            f"UNCERTIFIABLE ({label}): E1 violated or settle failure "
            f"(mu_min={mu_min:.3e}) after redraw — prereg §5 abort")
    if branch_disp_max >= BRANCH_GUARD_RAD:
        raise RuntimeError(
            f"UNCERTIFIABLE ({label}): branch-continuation guard tripped — "
            f"max |theta_nudged - theta*| = {branch_disp_max:.3f} rad >= "
            f"{BRANCH_GUARD_RAD} (E3 violated at beta={BETA}; prereg §10 A2)")

    tau = step_of(W, BETA)                         # nudged step (smaller: conservative)
    rho = 1.0 - tau * mu_min
    n_star = int(math.ceil(math.log(C0_PREFACTOR / EPS_TRUNC) / (-math.log(rho))))

    # Binding empirical certificate (prereg §5.4)
    escalations = 0
    while True:
        errs = []
        for wd in window_data:
            th_star, psi = wd["theta_star"], wd["psi"]
            th_p, _, okp = settle_tol(W, th_star, +BETA, psi)
            th_m, _, okm = settle_tol(W, th_star, -BETA, psi)
            assert okp and okm
            ep_ref = (dHdW_pairs(th_p) - dHdW_pairs(th_m)) / (2.0 * BETA)
            th_f = settle_n(W, th_star, 0.0, None, n_star)
            th_pn = settle_n(W, th_f, +BETA, psi, n_star)
            th_mn = settle_n(W, th_f, -BETA, psi, n_star)
            ep_n = (dHdW_pairs(th_pn) - dHdW_pairs(th_mn)) / (2.0 * BETA)
            errs.append(rel_err(ep_n, ep_ref))
        if np.mean(errs) <= EPS_TRUNC and np.max(errs) <= 2 * EPS_TRUNC:
            break
        escalations += 1
        if escalations > 3:
            raise RuntimeError(f"UNCERTIFIABLE ({label}): certificate failed "
                               f"after 3 doublings (errs mean {np.mean(errs):.3f})")
        n_star *= 2

    return {"label": label, "positions": positions,
            "branch_disp_max_rad": branch_disp_max,
            "branch_guard_rad": BRANCH_GUARD_RAD,
            "mu_min": mu_min, "mu_all_min_eigs": eigs,
            "eigs_per_window": [{k: v for k, v in wd["eigs"].items()}
                                for wd in window_data],
            "tau": tau, "rho": rho, "n_star": n_star,
            "escalations": escalations,
            "cert_trunc_rel_errs": [float(e) for e in errs],
            "cert_trunc_mean": float(np.mean(errs)),
            "cert_trunc_max": float(np.max(errs)),
            "eps_budget": EPS_TRUNC, "C0": C0_PREFACTOR,
            "_window_data": window_data}          # stripped before JSON


# ----------------------------------------------------------------------------
# Training (prereg §6)
# ----------------------------------------------------------------------------
def train_arm(arm, seed, W0, n_init, toks_tr, toks_ho, epochs, block,
              record_details=False, diag_epochs=(), do_eval=True,
              recert_stream=None, eval_every=1):
    assert arm in ("ep", "bptt", "zo")
    W = W0.copy()
    n_cur = n_init
    state = init_state(np.random.default_rng(seed + 500))
    zo_rng = np.random.default_rng(seed + 1000)
    L = len(toks_tr)
    hist = {"arm": arm, "seed": seed, "n_star_init": n_init,
            "train_loss": [], "train_acc": [], "ho_evals": [],
            "zo_accepts": [], "align_diag": [], "recert": None,
            "n_star_final": n_init}
    all_preds, all_losses = [], []
    t_start = time.time()
    n_windows = 0

    for ep_i in range(epochs):
        ep_losses, ep_correct, accepts = [], 0, 0
        t = 0
        first_block = True
        while t < L - 1:
            t1 = min(t + block, L - 1)
            # diagnostic: EP<->BPTT alignment on the first block (EP arm only)
            if arm == "ep" and ep_i in diag_epochs and first_block:
                st_c = state.copy()
                g_ep_d = np.zeros(P_DIM)
                g_bp_d = np.zeros(P_DIM)
                st1, st2 = st_c.copy(), st_c.copy()
                for tt in range(t, t1):
                    ge, st1, _, _ = ep_window(W, st1, int(toks_tr[tt]),
                                              int(toks_tr[tt + 1]), n_cur)
                    gb, st2, _, _ = bptt_window(W, st2, int(toks_tr[tt]),
                                                int(toks_tr[tt + 1]), n_cur)
                    g_ep_d += ge
                    g_bp_d += gb
                hist["align_diag"].append(
                    {"epoch": ep_i, "cos_ep_bptt": cos_sim(g_ep_d, g_bp_d)})
            first_block = False

            if arm == "zo":
                start_state = state.copy()
                st_cur, losses_cur, preds_cur = run_block_free(
                    W, start_state, toks_tr, t, t1, n_cur)
                u = zo_rng.normal(size=P_DIM)
                u /= np.linalg.norm(u)
                W_cand = W + upd_matrix(ETA * u)
                st_cand, losses_cand, _ = run_block_free(
                    W_cand, start_state, toks_tr, t, t1, n_cur)
                ep_losses.extend(losses_cur)
                for k, tt in enumerate(range(t, t1)):
                    ep_correct += int(preds_cur[k] == toks_tr[tt + 1])
                if record_details:
                    all_preds.extend(preds_cur)
                    all_losses.extend(losses_cur)
                if float(np.mean(losses_cand)) < float(np.mean(losses_cur)):
                    W, state = W_cand, st_cand
                    accepts += 1
                else:
                    state = st_cur
            else:
                gacc = np.zeros(P_DIM)
                for tt in range(t, t1):
                    tok, tokn = int(toks_tr[tt]), int(toks_tr[tt + 1])
                    if arm == "ep":
                        g, state, loss, pred = ep_window(W, state, tok, tokn, n_cur)
                    else:
                        g, state, loss, pred = bptt_window(W, state, tok, tokn, n_cur)
                    gacc += g
                    ep_losses.append(loss)
                    ep_correct += int(pred == tokn)
                    if record_details:
                        all_preds.append(pred)
                        all_losses.append(loss)
                gb = gacc / (t1 - t)
                gn = np.linalg.norm(gb)
                if gn > 1e-300:
                    W = W + upd_matrix(-ETA * gb / gn)
            n_windows += t1 - t
            t = t1

        hist["train_loss"].append(float(np.mean(ep_losses)))
        hist["train_acc"].append(ep_correct / len(ep_losses))
        hist["zo_accepts"].append(accepts if arm == "zo" else None)
        if do_eval and ((ep_i + 1) % eval_every == 0 or ep_i == epochs - 1):
            acc, hloss = evaluate(W, toks_ho, n_cur)
            hist["ho_evals"].append({"epoch": ep_i, "acc": acc, "loss": hloss})

        # mid-training re-certification (prereg §5.5): after half the epochs
        if recert_stream is not None and epochs >= 2 and ep_i == (epochs // 2) - 1:
            cert2 = certify(W, recert_stream, seed + 77,
                            label=f"recert-{arm}-seed{seed}")
            cert2.pop("_window_data")
            raised = cert2["n_star"] > n_cur
            hist["recert"] = {"epoch": ep_i, "mu_min": cert2["mu_min"],
                              "n_star_recert": cert2["n_star"],
                              "raised_depth_to": cert2["n_star"] if raised else None,
                              "cert_trunc_mean": cert2["cert_trunc_mean"]}
            if raised:
                n_cur = cert2["n_star"]

    hist["n_star_final"] = n_cur
    hist["wall_seconds"] = round(time.time() - t_start, 2)
    hist["sec_per_window"] = hist["wall_seconds"] / max(n_windows, 1)
    if do_eval:
        acc_ab, loss_ab = evaluate(W, toks_ho, n_cur, reset_each=True)
        hist["carry_ablation"] = {"ho_acc_reset_each": acc_ab,
                                  "ho_loss_reset_each": loss_ab}
    if record_details:
        return hist, W, all_preds, all_losses
    return hist, W


# ----------------------------------------------------------------------------
# Leak checks (prereg §7)
# ----------------------------------------------------------------------------
def make_prefix_divergent_streams(length, t_c):
    rngA = np.random.default_rng(777)
    A = sample_stream(length, rngA)
    B = A.copy()
    rngB = np.random.default_rng(778)
    B[t_c] = (A[t_c] + 6) % VOCAB                  # forced different (diff category)
    for t in range(t_c + 1, length):
        B[t] = rngB.integers(0, VOCAB)
    assert B[t_c] != A[t_c]
    return A, B


def leak_check_1(W, length=160, t_c=80, n=LEAK_N_SETTLE):
    A, B = make_prefix_divergent_streams(length, t_c)
    _, _, predsA, lossesA = evaluate(W, A, n, return_details=True)
    _, _, predsB, lossesB = evaluate(W, B, n, return_details=True)
    prefix_preds_ok = predsA[:t_c] == predsB[:t_c]
    prefix_losses_ok = all(lossesA[t] == lossesB[t] for t in range(t_c - 1))
    teeth = lossesA[t_c - 1] != lossesB[t_c - 1]   # target changed at t_c
    passed = prefix_preds_ok and prefix_losses_ok and teeth
    return {"passed": bool(passed), "t_c": t_c,
            "prefix_preds_identical": bool(prefix_preds_ok),
            "prefix_losses_identical": bool(prefix_losses_ok),
            "suffix_differs": bool(teeth)}


def leak_check_2(W0, length=160, t_c=80, block=32, n=LEAK_N_SETTLE):
    A, B = make_prefix_divergent_streams(length, t_c)
    out = {}
    for arm in ("ep", "bptt", "zo"):
        _, _, predsA, lossesA = train_arm(arm, 42, W0, n, A, A, 1, block,
                                          record_details=True, do_eval=False)
        _, _, predsB, lossesB = train_arm(arm, 42, W0, n, B, B, 1, block,
                                          record_details=True, do_eval=False)
        prefix_preds_ok = predsA[:t_c] == predsB[:t_c]
        prefix_losses_ok = all(lossesA[t] == lossesB[t] for t in range(t_c - 1))
        teeth = lossesA[t_c - 1] != lossesB[t_c - 1]
        out[arm] = {"passed": bool(prefix_preds_ok and prefix_losses_ok and teeth),
                    "prefix_preds_identical": bool(prefix_preds_ok),
                    "prefix_losses_identical": bool(prefix_losses_ok),
                    "suffix_differs": bool(teeth)}
    out["passed"] = all(out[a]["passed"] for a in ("ep", "bptt", "zo"))
    out["t_c"] = t_c
    return out


# ----------------------------------------------------------------------------
# Estimator equivalence + machinery checks (prereg §6.2; smoke also §6.5d)
# ----------------------------------------------------------------------------
def equivalence_checks(W, cert, fd_pairs=20):
    wd = cert["_window_data"][0]
    th_star, psi = wd["theta_star"], wd["psi"]
    g_imp = true_grad_implicit(W, th_star, psi)

    # dense-Hessian vs matvec hess_vec cross-check
    v = np.zeros(N)
    v[FREE_IDX] = np.random.default_rng(3).normal(size=len(FREE_IDX))
    Hd = hessian_free(W, th_star, 0.0, None)
    hv_dense = Hd @ v[FREE_IDX]
    hv_fast = hess_vec(W, th_star, v)[FREE_IDX]
    hv_err = float(np.linalg.norm(hv_dense - hv_fast) / np.linalg.norm(hv_dense))

    # EP (settled, tol) vs implicit
    th_p, _, _ = settle_tol(W, th_star, +BETA, psi)
    th_m, _, _ = settle_tol(W, th_star, -BETA, psi)
    ep_ref = (dHdW_pairs(th_p) - dHdW_pairs(th_m)) / (2.0 * BETA)
    cos_ep = cos_sim(ep_ref, g_imp)

    # BPTT from the settled state at certified depth vs implicit
    # (bptt_window re-clamps IN to the window's own token code, which is
    # exactly what th_star's inputs already hold)
    tok = wd["tok"]
    tokn = wd["tok_next"]
    g_bptt, _, _, _ = bptt_window(W, th_star, tok, tokn, cert["n_star"])
    cos_bptt = cos_sim(g_bptt, g_imp)

    # finite-difference spot check on a random pair subset (two ground truths)
    rngf = np.random.default_rng(5)
    ks = rngf.choice(P_DIM, size=fd_pairs, replace=False)
    delta = 1e-5
    fd_vals = []
    for k in ks:
        i, j = PAIRS[k]
        Wp = W.copy(); Wp[i, j] += delta; Wp[j, i] += delta
        tp, _, _ = settle_tol(Wp, th_star, 0.0, None, tol=1e-11)
        Wm = W.copy(); Wm[i, j] -= delta; Wm[j, i] -= delta
        tm, _, _ = settle_tol(Wm, th_star, 0.0, None, tol=1e-11)
        fd_vals.append((cost(tp, psi) - cost(tm, psi)) / (2.0 * delta))
    fd_vals = np.array(fd_vals)
    imp_sub = g_imp[ks]
    cos_fd = cos_sim(fd_vals, imp_sub)
    rel_fd = rel_err(fd_vals, imp_sub)

    checks = {"hess_vec_vs_dense_rel_err": hv_err,
              "cos_ep_settled_vs_implicit": cos_ep,
              "cos_bptt_Nstar_vs_implicit": cos_bptt,
              "fd_spotcheck_pairs": int(fd_pairs),
              "cos_fd_vs_implicit_subvector": cos_fd,
              "rel_err_fd_vs_implicit_subvector": rel_fd}
    assert hv_err < 1e-10, f"hess_vec mismatch {hv_err}"
    assert cos_ep >= 0.995, f"EP-vs-implicit equivalence FAILED: {cos_ep}"
    assert cos_bptt >= 0.99, f"BPTT-vs-implicit equivalence FAILED: {cos_bptt}"
    assert cos_fd >= 0.999 and rel_fd < 5e-3, \
        f"FD spot-check FAILED: cos {cos_fd}, rel {rel_fd}"
    checks["passed"] = True
    return checks


def isotropy_spotcheck(W, toks, n, n_draws=500):
    state = init_state(np.random.default_rng(EVAL_INIT_SEED))
    gacc = np.zeros(P_DIM)
    for tt in range(0, min(BLOCK_DEFAULT, len(toks) - 1)):
        g, state, _, _ = bptt_window(W, state, int(toks[tt]),
                                     int(toks[tt + 1]), n)
        gacc += g
    ghat = gacc / np.linalg.norm(gacc)
    rng = np.random.default_rng(11)
    U = rng.normal(size=(n_draws, P_DIM))
    U /= np.linalg.norm(U, axis=1, keepdims=True)
    mean_abs = float(np.mean(np.abs(U @ ghat)))
    pred = math.exp(math.lgamma(P_DIM / 2.0)
                    - math.lgamma((P_DIM + 1) / 2.0)) / math.sqrt(math.pi)
    return {"mean_abs_cos": mean_abs, "pred_gamma_ratio": pred,
            "ratio": mean_abs / pred, "n_draws": n_draws,
            "sqrt_piP_over_2": math.sqrt(math.pi * P_DIM / 2.0)}


# ----------------------------------------------------------------------------
# Verdict rule (prereg §8) — computed only in verdict mode
# ----------------------------------------------------------------------------
def verdict_rule(per_arm):
    accs = {a: float(np.mean([h["ho_evals"][-1]["acc"] for h in per_arm[a]]))
            for a in per_arm}
    Ds = {a: float(np.mean([1.0 - h["train_loss"][-1] / h["train_loss"][0]
                            for h in per_arm[a]])) for a in per_arm}
    gate_v = accs["bptt"] >= 0.35
    branch = None
    if not gate_v:
        branch = "1_VEHICLE_UNINFORMATIVE"
    elif accs["zo"] >= accs["ep"] - 0.05:
        branch = "3_ISOTROPY_FAILURE_FINDING"
    elif (accs["ep"] >= accs["bptt"] - 0.05
          and accs["ep"] - accs["zo"] >= 0.10 and Ds["zo"] <= 0.5 * Ds["ep"]):
        branch = "2_ORDERING_CONFIRMED"
    elif accs["ep"] < accs["bptt"] - 0.05:
        branch = "4_EP_UNDERPERFORMS"
    else:
        branch = "5_AMBIGUOUS"
    # single-seed-removal robustness (prereg §8 branch 5 trigger)
    flips = []
    seeds_n = len(per_arm["ep"])
    if seeds_n >= 3:
        for drop in range(seeds_n):
            sub = {a: [h for i, h in enumerate(per_arm[a]) if i != drop]
                   for a in per_arm}
            a2 = {a: float(np.mean([h["ho_evals"][-1]["acc"] for h in sub[a]]))
                  for a in sub}
            d2 = {a: float(np.mean([1.0 - h["train_loss"][-1] / h["train_loss"][0]
                                    for h in sub[a]])) for a in sub}
            gv = a2["bptt"] >= 0.35
            if not gv:
                b2 = "1_VEHICLE_UNINFORMATIVE"
            elif a2["zo"] >= a2["ep"] - 0.05:
                b2 = "3_ISOTROPY_FAILURE_FINDING"
            elif (a2["ep"] >= a2["bptt"] - 0.05
                  and a2["ep"] - a2["zo"] >= 0.10 and d2["zo"] <= 0.5 * d2["ep"]):
                b2 = "2_ORDERING_CONFIRMED"
            elif a2["ep"] < a2["bptt"] - 0.05:
                b2 = "4_EP_UNDERPERFORMS"
            else:
                b2 = "5_AMBIGUOUS"
            flips.append(b2)
        if any(b != branch for b in flips):
            branch = "5_AMBIGUOUS(seed-removal flip: " + ",".join(flips) + ")"
    return {"final_ho_acc": accs, "descent_fraction": Ds,
            "gate_v_pass": bool(gate_v), "branch": branch,
            "leave_one_out_branches": flips}


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=["smoke", "verdict"])
    ap.add_argument("--confirm-verdict", action="store_true")
    ap.add_argument("--seeds", default=None)
    ap.add_argument("--epochs", type=int, default=None)
    ap.add_argument("--train-len", type=int, default=None)
    ap.add_argument("--ho-len", type=int, default=None)
    ap.add_argument("--block", type=int, default=BLOCK_DEFAULT)
    ap.add_argument("--out-tag", default=None)
    args = ap.parse_args()

    smoke = args.mode == "smoke"
    if not smoke and not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 "(EP_VEHICLE_PREREG_2026-07-04.md) git-committed BEFORE launch.")

    seeds = [int(s) for s in (args.seeds or ("42" if smoke else "42,43,44")).split(",")]
    epochs = args.epochs or (2 if smoke else 25)
    train_len = args.train_len or (256 if smoke else 2048)
    ho_len = args.ho_len or (256 if smoke else 2048)
    block = args.block
    tag = args.out_tag or ("smoke" if smoke else "verdict")

    t0_all = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(
        here, "ep_vehicle_smoke.json" if smoke else f"ep_vehicle_results_{tag}.json")

    print("=" * 78)
    print(f"EP VEHICLE [{args.mode}] — seeds {seeds}, epochs {epochs}, "
          f"train {train_len}, held-out {ho_len}, block {block}, "
          f"P={P_DIM}, beta={BETA}, eta={ETA}, anchor={ANCHOR}")
    print("=" * 78)
    results = {"mode": args.mode,
               "config": {"n_in": N_IN, "n_int": N_INT, "n_out": N_OUT,
                          "vocab": VOCAB, "P": P_DIM, "w_scale": W_SCALE,
                          "anchor": ANCHOR, "beta": BETA, "eta": ETA,
                          "block": block, "epochs": epochs,
                          "train_len": train_len, "ho_len": ho_len,
                          "eps_trunc": EPS_TRUNC, "C0": C0_PREFACTOR,
                          "m_cert": M_CERT, "seeds": seeds,
                          "code_seed": CODE_SEED,
                          "train_stream_seed": TRAIN_STREAM_SEED,
                          "heldout_stream_seed": HELDOUT_STREAM_SEED,
                          "separation_factor_sqrt_piP_2":
                              math.sqrt(math.pi * P_DIM / 2.0),
                          "expected_abs_cos_gamma_ratio":
                              math.exp(math.lgamma(P_DIM / 2.0)
                                       - math.lgamma((P_DIM + 1) / 2.0))
                              / math.sqrt(math.pi)}}

    # PART A — grammar + codes
    results["grammar"] = grammar_checks()
    results["code_min_pairwise_cost"] = code_margin()
    print(f"grammar OK (stationary uniform, irreducible); chance ladder "
          f"{results['grammar']['chance_uniform']:.4f} / 0.25 / 0.75; "
          f"code margin {results['code_min_pairwise_cost']:.3f}")
    print(f"pre-registered separation factor sqrt(piP/2) = "
          f"{results['config']['separation_factor_sqrt_piP_2']:.2f}, "
          f"E|cos| = {results['config']['expected_abs_cos_gamma_ratio']:.5f}")

    toks_tr = sample_stream(train_len, np.random.default_rng(TRAIN_STREAM_SEED))
    toks_ho = sample_stream(ho_len, np.random.default_rng(HELDOUT_STREAM_SEED))

    # PART B — leak checks (mandatory smoke AND verdict launch)
    W_leak = make_weights(np.random.default_rng(42))
    lc1 = leak_check_1(W_leak)
    print(f"LEAK CHECK-1 (eval path): {'PASS' if lc1['passed'] else 'FAIL'} {lc1}")
    assert lc1["passed"], "CHECK-1 failed — rig dirty, abort"
    lc2 = leak_check_2(W_leak)
    print(f"LEAK CHECK-2 (training path, 3 arms): "
          f"{'PASS' if lc2['passed'] else 'FAIL'}")
    for a in ("ep", "bptt", "zo"):
        print(f"    {a:5s}: {lc2[a]}")
    assert lc2["passed"], "CHECK-2 failed — rig dirty, abort"
    results["leak_check_1"] = lc1
    results["leak_check_2"] = {k: v for k, v in lc2.items()}

    # PART C — per-seed: certification, equivalence, arms
    per_seed = {}
    per_arm_hist = {"ep": [], "bptt": [], "zo": []}
    for seed in seeds:
        print("-" * 78)
        W0 = make_weights(np.random.default_rng(seed))
        cert = certify(W0, toks_tr, seed + 77, label=f"init-seed{seed}")
        print(f"seed {seed}: CERT mu_min={cert['mu_min']:.4f} tau={cert['tau']:.5f} "
              f"N*={cert['n_star']} (escalations {cert['escalations']}), "
              f"trunc mean {cert['cert_trunc_mean']:.4f} "
              f"max {cert['cert_trunc_max']:.4f} (budget {EPS_TRUNC})")
        eq = equivalence_checks(W0, cert)
        print(f"seed {seed}: EQUIV cos(EP,imp)={eq['cos_ep_settled_vs_implicit']:.6f} "
              f"cos(BPTT_N*,imp)={eq['cos_bptt_Nstar_vs_implicit']:.6f} "
              f"FD-spot cos={eq['cos_fd_vs_implicit_subvector']:.6f} — PASS")
        seed_res = {"cert_init": {k: v for k, v in cert.items()
                                  if k != "_window_data"},
                    "equivalence": eq}
        if smoke and seed == seeds[0]:
            iso = isotropy_spotcheck(W0, toks_tr, cert["n_star"])
            seed_res["isotropy_spotcheck"] = iso
            print(f"seed {seed}: isotropy mean|cos|={iso['mean_abs_cos']:.5f} "
                  f"vs pred {iso['pred_gamma_ratio']:.5f} "
                  f"(ratio {iso['ratio']:.3f})")

        diag_eps = {0, epochs // 2, epochs - 1}
        for arm in ("ep", "bptt", "zo"):
            hist, _W = train_arm(arm, seed, W0, cert["n_star"], toks_tr,
                                 toks_ho, epochs, block,
                                 diag_epochs=diag_eps,
                                 recert_stream=toks_tr,
                                 eval_every=(1 if smoke else 5))
            per_arm_hist[arm].append(hist)
            seed_res[arm] = hist
            print(f"seed {seed} {arm:5s}: train loss "
                  f"{hist['train_loss'][0]:.4f} -> {hist['train_loss'][-1]:.4f} | "
                  f"ho acc {hist['ho_evals'][0]['acc']:.4f} -> "
                  f"{hist['ho_evals'][-1]['acc']:.4f} | "
                  f"{hist['wall_seconds']:.1f}s "
                  f"({hist['sec_per_window'] * 1000:.1f} ms/window)"
                  + (f" | accepts {hist['zo_accepts']}" if arm == "zo" else "")
                  + (f" | align {['%.3f' % d['cos_ep_bptt'] for d in hist['align_diag']]}"
                     if arm == "ep" else ""))
        per_seed[str(seed)] = seed_res

    results["per_seed"] = per_seed

    # PART D — verdict (verdict mode only) / projection (smoke)
    if smoke:
        # projection to the frozen verdict shape (3 seeds, 25 epochs, 2048/2048)
        v_windows = (2048 - 1) * 25
        s_windows = (train_len - 1) * epochs
        scale = v_windows / s_windows * 3.0 / len(seeds)
        train_secs = sum(h["wall_seconds"] for a in per_arm_hist
                         for h in per_arm_hist[a])
        proj_h = train_secs * scale / 3600.0
        results["verdict_projection"] = {
            "smoke_train_seconds_all_arms": train_secs,
            "scale_factor": scale,
            "projected_verdict_hours": proj_h,
            "stage_threshold_hours": 12.0,
            "within_budget": bool(proj_h <= 12.0)}
        print("-" * 78)
        print(f"SMOKE projection to verdict shape: {proj_h:.2f} h "
              f"(threshold 12 h — {'WITHIN' if proj_h <= 12 else 'EXCEEDS'})")
        print("SMOKE = harness-proof only. NOT interpreted. Verdict run is "
              "GATED on the prereg being git-committed.")
    else:
        results["verdict"] = verdict_rule(per_arm_hist)
        print("=" * 78)
        print("FROZEN RULE (prereg §8):", json.dumps(results["verdict"], indent=2))

    results["runtime_seconds"] = round(time.time() - t0_all, 1)
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\nresults written to {out_path} ({results['runtime_seconds']} s)")


if __name__ == "__main__":
    main()
