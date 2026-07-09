#!/usr/bin/env python3
"""
END-TO-END TRANSDUCTION RIG — DOES THE FULL ARCHITECTURE WORK?  (OWN NEW FILE; BUILD + SMOKE + GATE)

Instantiates docs/END_TO_END_PREREG_2026-07-08.md.  THE QUESTION (the bar W2-STANDS did NOT measure):
does the FULL architecture work end-to-end —

    EAR (M-1 similarity-preserving ear) -> SETTLE (clamped restricted-XY relaxation)
        -> EP-TRAINED LATTICE MOUTH (finiteTempEP output-oscillator layer) -> HELD-OUT concept decode ?

W2-STANDS (4412682, w2_intervention.py:33-40) scored the UNSUPERVISED clusterability of the settled state
(held-out spectral-recovery: adj-recov 0.053 vs anchor 0.026, margin unmet).  But the architecture does NOT
end in an unsupervised clustering — it ends in a TRAINED mouth (READOUT-LEARNED-LINEAR-CEILING, 78863ea;
MOUTH-AS-LATTICE: the learned-linear readout IS an EP-trained output-oscillator layer).  This rig scores
the pipeline on the bar it actually presents: a mouth trained by the substrate's OWN learning law
(finiteTempEP, mouth_lattice.py:235-371), reading the settled state, decoding a HELD-OUT synonym's concept.

ARMS (all on the IDENTICAL substrate, ordered/stiff g_op; mouth DOF matched across arms, asserted):
    m1_settled       END-TO-END (PRIMARY)   — M-1 ear -> settle -> EP-mouth, held-out synonym decode.
    m1_no_settle     DECISIVE CONTROL       — the SAME EP-mouth (identical DOF) reading the RAW M-1 DRIVE,
                                              no settle.  If raw-drive >= settled, THE SETTLE CONTRIBUTED
                                              NOTHING (the substrate is a passive kernel).  Must be able to
                                              KILL the reframe.  (= w2_intervention m1_drive ceiling, 0.986,
                                              scored with the EP-mouth instead of ridge.)
    golden_settled   DG-FAILS ANCHOR        — golden-hash ear -> settle -> EP-mouth (must reproduce ~chance;
                                              the meaning-blind map, encoding.rs "maximally separates").
    scramble_settled SCRAMBLE CONTROL       — SAME projection DOF as M-1, cross-synonym similarity destroyed
                                              (per-token private meaning) -> settle -> EP-mouth (~chance).
    golden_no_settle DIAGNOSTIC             — golden raw drive (confirms the raw-drive lift is a SIMILARITY
                                              effect, not capacity: golden synonyms get uncorrelated codes).
    [unsupervised]   W2-STANDS QUANTITY     — eigvec_recovery on m1_settled, REPORTED ALONGSIDE so both bars
                                              (trained decode + unsupervised recovery) are visible in one run.

RULERS (scale-robust only — the five bites: PPL-blindness, eigengap-closure, cos-overlap dilution, the n=8
below-chance artifact, the raw-Hungarian +0.167 up-bias):
    PRIMARY      = EP-trained-mouth HELD-OUT concept decode accuracy (finiteTempEP closed form,
                   mouth_lattice.py:263-277,356-371; decode argmax_a Re z_a).  Chance = 1/C.
    ALONGSIDE    = eigvec_recovery_acc — CHANCE-CORRECTED held-out spectral recovery (adj chance = 0 at
                   every scale; NO raw-recovery), reproduced verbatim from w2_intervention.py:312-355.

FROZEN both-way tokens (pinned in the prereg §4 BEFORE any scoring):
    PIPELINE-WORKS                     settled beats golden+scramble AND beats no-settle by SETTLE_MARGIN
                                       -> the substrate CONTRIBUTES, the architecture functions.
    PIPELINE-WORKS-BUT-SETTLE-IS-INERT settled beats golden+scramble but TIES/LOSES to no-settle
                                       -> the substrate is a passive kernel, the mouth does all the work
                                       (a DEVASTATING honest finding — made EASY to fire by construction).
    PIPELINE-FAILS                     no held-out lift over the golden/scramble floor
                                       -> W2 is a real wall for the trained bar too.
    VOID                               pre-cert fail, or the raw drive itself can't decode (bench broken).

ANTI-PPL METRIC PRE-CERT: two-sided, HARD-GATED FIRST, ALWAYS at VERDICT scale (C=8), independent of
--smoke.  Certifies BOTH rulers (planted-generalizes DETECTED + private-null REJECTED) AND the mouth's EP
gradient (closed form == FD; constant loss -> zero grad).  Fail -> VOID before any arm is scored.

Deterministic: numpy default_rng + scipy kmeans2/Hungarian with fixed integer seeds ONLY; NO raw hash().
NO engine, NO lake, NO git write.  foundation/ is a NESTED repo — the orchestrator commits.  Machinery is
REPRODUCED self-contained (w2_intervention.py / mouth_lattice.py are READ-ONLY; a live agent may hold them),
each block citing its frozen source file:line, exactly as w2_intervention.py reproduced rolling_ep.py.

GATE, do NOT fire.  Run:
    python3 end_to_end.py --smoke                    (machinery + verdict-scale pre-cert + both-way self-test)
    python3 end_to_end.py --run --confirm-verdict    (GATED verdict; REFUSES unless the prereg is committed clean)
A bare `python3 end_to_end.py` runs the SMOKE (safe default) — it can NOT fire the verdict.
"""

import argparse
import json
import os
import subprocess
import sys
import time

import numpy as np
from scipy.cluster.vq import kmeans2
from scipy.optimize import linear_sum_assignment

_HERE = os.path.dirname(os.path.abspath(__file__))
PREREG = "docs/END_TO_END_PREREG_2026-07-08.md"

# ---- physical constants (verified on disk this session) ----
PHI_GOLD = (1.0 + np.sqrt(5.0)) / 2.0     # golden ratio (w2_intervention.py:82 / rolling_ep.py:63)

# ---- CARRIED frozen references (never re-run here) ----
W2_M1_SETTLED_DECODE = 0.575              # M-1 settled ridge decode (out_w2_intervention.log:46)
W2_M1_DRIVE_DECODE = 0.986                # M-1 drive ceiling ridge decode (out_w2_intervention.log:39)

BETA = 1.0                                # Gibbs temperature for the finiteTempEP token ensemble (mouth_lattice.py:113)

# =====================================================================================================
# PINNED VERDICT MARGINS (frozen a priori — declared in the prereg §4 BEFORE any scoring)
# =====================================================================================================
LIFT_MARGIN = 0.15        # settled decode must exceed BOTH the golden anchor AND chance by >= this (DG-FAILS bar)
CTRL_MARGIN = 0.10        # settled decode must exceed the scramble control by >= this (mechanism, not capacity)
SETTLE_MARGIN = 0.05      # settled must exceed the no-settle raw-drive by >= this => the settle CONTRIBUTES
CEILING_MARGIN = 0.30     # the raw drive (no-settle M-1) must exceed chance by >= this, else bench broken -> VOID

# ---- pre-cert gates (certify BOTH rulers two-sidedly; adjusted-recovery chance = 0) ----
PRECERT_DECODE_MARGIN = 0.45     # planted: EP-mouth held-out decode >= chance + this
PRECERT_RECOV_ADJ = 0.25         # planted: adj-recovery >= this (>> chance_adj=0)
PRECERT_NULL_RECOV_ADJ = 0.10    # null: adj-recovery < this (near chance_adj=0 by construction)
MARGIN_CHANCE = 0.10             # null: |EP-mouth decode - chance| < this (the tight null gate)
GRAD_TOL = 2e-7                  # EP closed-form grad vs FD-of-loss (mouth_lattice.py:107,GRAD_TOL)

# ---- eigvec-recovery ruler determinism (w2_intervention.py:110) ----
KMEANS_SEEDS = (0, 1, 2, 3, 4)


def wrap(x):
    return np.angle(np.exp(1j * x))


# =====================================================================================================
# SUBSTRATE — clamped T=0 relaxation (faithful to w2_intervention.py:120-161 / rolling_ep.py:169-236)
# =====================================================================================================
class Substrate:
    """N oscillators: content-input C, distractor D, readout R, hidden Hn.  Clamped set S=C+D (Dirichlet
    drive); free set F=R+Hn descends the RESTRICTED XY energy H=-sum K_ij cos(theta_i-theta_j) by gradient
    flow (BindingRelaxation.lean:90 restrictedEnergy_hasGradientAt; :148 the binding atom).  Ferromagnetic
    base -> the ORDERED phase (the separation regime, W2_DIAGNOSIS S3)."""

    def __init__(self, N_C, N_D, N_R, N_H, seed, k_cov=0.6):
        self.N_C, self.N_D, self.N_R, self.N_H = N_C, N_D, N_R, N_H
        self.N = N_C + N_D + N_R + N_H
        self.C = np.arange(0, N_C)
        self.D = np.arange(N_C, N_C + N_D)
        self.R = np.arange(N_C + N_D, N_C + N_D + N_R)
        self.H = np.arange(N_C + N_D + N_R, self.N)
        self.S = np.arange(0, N_C + N_D)                       # clamped (drive)
        self.FREE = np.arange(N_C + N_D, self.N)               # settle (R + H)
        rng = np.random.default_rng(seed)
        A = rng.normal(0.0, k_cov, size=(self.N, self.N))
        B = (A + A.T) / np.sqrt(2.0)
        np.fill_diagonal(B, 0.0)
        B[np.ix_(self.S, self.S)] = 0.0                        # input-input bonds carry no gradient
        self.B = np.abs(B)                                     # ferromagnetic -> free reservoir ORDERS

    def K(self, g):
        return g * self.B

    def step_size(self, K):
        L = 2.0 * float(np.max(np.sum(np.abs(K), axis=1))) + 1.0 + 1e-9
        return 0.9 / L                                          # Gershgorin (rolling_ep.py:197)

    def grad(self, K, theta):
        d = theta[:, None] - theta[None, :]
        return np.sum(K * np.sin(d), axis=1)

    def settle(self, K, theta0, clamp_S, n_iter):
        theta = theta0.copy()
        theta[self.S] = clamp_S
        step = self.step_size(K)
        for _ in range(n_iter):
            gr = self.grad(K, theta)
            gr[self.S] = 0.0
            theta = theta - step * gr
        return theta


# =====================================================================================================
# SEMANTICS + INPUT MAPS (faithful to w2_intervention.py:167-215)
# =====================================================================================================
def make_semantics(C, d_mean, n_syn, jitter, seed):
    """Concepts = well-separated unit centroids; synonyms = centroid + jitter (paraphrases co-locate)."""
    rng = np.random.default_rng(seed)
    cents = rng.normal(0.0, 1.0, (C, d_mean))
    cents /= (np.linalg.norm(cents, axis=1, keepdims=True) + 1e-9)
    toks = {}
    tid = 0
    for c in range(C):
        lst = []
        for _ in range(n_syn):
            m = cents[c] + rng.normal(0.0, jitter, d_mean)
            lst.append((tid, m))
            tid += 1
        toks[c] = lst
    return toks, cents


def golden_clamp(token_id, N_C):
    """Meaning-DESTROYING golden-ratio hash (w2_intervention.py:186-190 / rolling_ep.py:156-163): depends
    ONLY on token id, so two synonyms of a concept get uncorrelated codewords -> DG-FAILS."""
    s = np.arange(N_C) + 1.0
    return wrap(2.0 * np.pi * (((token_id + 1) * s * PHI_GOLD) % 1.0))


def make_projection(d_mean, N_C, seed):
    """The M-1 dense projection P (R^d -> R^{N_C}); shared by M-1 and its capacity-matched scramble control
    so their DOF are IDENTICAL (w2_intervention.py:193-197)."""
    rng = np.random.default_rng(seed)
    return rng.normal(0.0, 1.0, (N_C, d_mean)) / np.sqrt(d_mean)


def privatize(token_id, d_mean, salt):
    """Per-token PRIVATE meaning (unit-norm iid): same marginal stats as a real centroid, NO cross-synonym
    similarity -> destroys the M-1 mechanism, preserves capacity (w2_intervention.py:200-205)."""
    rng = np.random.default_rng((token_id + 1) * 100003 + salt)
    v = rng.normal(0.0, 1.0, d_mean)
    return v / (np.linalg.norm(v) + 1e-9)


def make_maps(P, d_mean, gain, seed):
    """The content-clamp closures keyed by arm name (w2_intervention.py:208-215).  m1 and scramble route
    through the SAME P (matched capacity); scramble swaps meaning for a token-private vector."""
    return {
        "golden":   (lambda tid, m: golden_clamp(tid, P.shape[0])),
        "m1":       (lambda tid, m: wrap(gain * (P @ m))),
        "scramble": (lambda tid, m: wrap(gain * (P @ privatize(tid, d_mean, salt=seed)))),
    }


def feat_phase(theta):
    """First-harmonic embedding [cos, sin] (w2_intervention.py:221-222 / mouth_lattice.py:119-120 feat_cs)."""
    return np.concatenate([np.cos(theta), np.sin(theta)])


def build_dataset(sub, toks, clamp_fn, K, n_ctx, n_iter, seed, drive=False):
    """For every (token, context): golden nuisance on distractor sites, random free init (context), content
    clamp from clamp_fn, settle.  drive=True returns the pre-settle content-clamp feature (the RAW-DRIVE /
    no-settle ceiling, w2_intervention.py:238-239) instead of the settled readout (:241-242).
    Returns X=[cos,sin] features, y=concept, grp=token id."""
    rng = np.random.default_rng(seed + 77)
    feats, labels, groups = [], [], []
    for c, lst in toks.items():
        for (tid, m) in lst:
            cl_content = clamp_fn(tid, m)
            for _ in range(n_ctx):
                theta0 = wrap(rng.uniform(-np.pi, np.pi, sub.N))
                cl_dist = golden_clamp(int(rng.integers(1_000_000)), sub.N_D)   # per-input nuisance
                clamp_S = np.concatenate([cl_content, cl_dist])
                if drive:
                    feats.append(feat_phase(cl_content))                        # read the RAW DRIVE (no settle)
                else:
                    th = sub.settle(K, theta0, clamp_S, n_iter)
                    feats.append(feat_phase(th[sub.R]))                          # read the settled READOUT
                labels.append(c)
                groups.append(tid)
    return np.array(feats), np.array(labels, dtype=int), np.array(groups, dtype=int)


def split_syn(toks, frac_train, seed):
    """Disjoint TRAIN / TEST token-id split within each concept (held-out synonyms, w2_intervention.py:358-367)."""
    rng = np.random.default_rng(seed + 5)
    tr, te = set(), set()
    for c, lst in toks.items():
        ids = [t for (t, _) in lst]
        rng.shuffle(ids)
        k = int(round(frac_train * len(ids)))
        tr.update(ids[:k]); te.update(ids[k:])
    return tr, te


# =====================================================================================================
# EP-TRAINED MOUTH — finiteTempEP output-oscillator layer (reproduced from mouth_lattice.py:235-371)
# u_a(theta) = Sum_r [ wc_{a,r} cos th_r + ws_{a,r} sin th_r ] + b_a = Re z_a  (the local field output a feels).
# Gibbs over the finite token set iota={0..A-1}: p_a = softmax(beta u).  finiteTempEP:  d<L>/dc = beta Cov(L, d_c u)
# (FiniteTempEP.lean:206, general iota/u).  Decode = argmax_a Re z_a (mouth_lattice.py:210-212).
# =====================================================================================================
def _standardize(X, mu=None, sd=None):
    if mu is None:
        mu = X.mean(0); sd = X.std(0) + 1e-8
    return (X - mu) / sd, mu, sd


def mouth_u(F, wc, ws, b):
    """u (n, A) = F @ [wc; ws] + b, with F = [cos, sin] (n, 2 N_R)  (mouth_lattice.py:235-239)."""
    return F @ np.vstack([wc, ws]) + b[None, :]


def gibbs_p(u, beta):
    z = beta * u
    z = z - z.max(1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(1, keepdims=True)


def token_cost(y, A):
    """L_a = 1{a != y}  (0/1 error per token); <L> = 1 - p_y  (mouth_lattice.py:249-251)."""
    return 1.0 - np.eye(A)[y]


def expected_loss(F, wc, ws, b, y, beta, L=None):
    A = wc.shape[1]
    if L is None:
        L = token_cost(y, A)
    p = gibbs_p(mouth_u(F, wc, ws, b), beta)
    return float(np.mean(np.sum(p * L, axis=1)))


def ep_grad_closed(F, wc, ws, b, y, beta, L=None):
    """finiteTempEP closed form  d<L> = beta Cov(L, d_c u)  averaged over examples (mouth_lattice.py:263-277)."""
    n, A = F.shape[0], wc.shape[1]
    N_R = wc.shape[0]
    if L is None:
        L = token_cost(y, A)
    p = gibbs_p(mouth_u(F, wc, ws, b), beta)
    Lbar = np.sum(p * L, axis=1, keepdims=True)
    coef = beta * p * (L - Lbar)                 # beta p_{a} (L_{a} - <L>)
    cosT = F[:, :N_R]; sinT = F[:, N_R:]
    gwc = (cosT.T @ coef) / n
    gws = (sinT.T @ coef) / n
    gb = coef.mean(0)
    return gwc, gws, gb


def fd_grad_loss(F, wc, ws, b, y, beta, eps=1e-5, L=None):
    """Central finite-difference of <L> w.r.t. every coupling — the ground truth EP must match
    (mouth_lattice.py:308-325)."""
    gwc = np.zeros_like(wc); gws = np.zeros_like(ws); gb = np.zeros_like(b)
    for r in range(wc.shape[0]):
        for a in range(wc.shape[1]):
            w2 = wc.copy(); w2[r, a] += eps; lp = expected_loss(F, w2, ws, b, y, beta, L)
            w2 = wc.copy(); w2[r, a] -= eps; lm = expected_loss(F, w2, ws, b, y, beta, L)
            gwc[r, a] = (lp - lm) / (2 * eps)
            s2 = ws.copy(); s2[r, a] += eps; lp = expected_loss(F, wc, s2, b, y, beta, L)
            s2 = ws.copy(); s2[r, a] -= eps; lm = expected_loss(F, wc, s2, b, y, beta, L)
            gws[r, a] = (lp - lm) / (2 * eps)
    for a in range(b.shape[0]):
        b2 = b.copy(); b2[a] += eps; lp = expected_loss(F, wc, ws, b2, y, beta, L)
        b2 = b.copy(); b2[a] -= eps; lm = expected_loss(F, wc, ws, b2, y, beta, L)
        gb[a] = (lp - lm) / (2 * eps)
    return gwc, gws, gb


def train_mouth_ep(F, y, A, beta, epochs, lr, l2=1e-3, seed=0):
    """Train the Mouth couplings by EP gradient descent on the finiteTempEP token-Gibbs loss
    (mouth_lattice.py:356-371) — the SAME two-phase contrast that trains the substrate."""
    rng = np.random.default_rng(seed + 4242)
    N_R = F.shape[1] // 2
    wc = rng.normal(0, 0.1, (N_R, A))
    ws = rng.normal(0, 0.1, (N_R, A))
    b = np.zeros(A)
    for _ in range(epochs):
        gwc, gws, gb = ep_grad_closed(F, wc, ws, b, y, beta)
        wc -= lr * (gwc + l2 * wc)
        ws -= lr * (gws + l2 * ws)
        b -= lr * gb
    return wc, ws, b


def mouth_dof(N_R, A):
    """Fitted DOF of the output-oscillator layer: N_R complex couplings (=2 N_R reals) + 1 bias, per class
    (mouth_lattice.py:220-222)."""
    return (2 * N_R + 1) * A


def ep_mouth_heldout_acc(Xtr, ytr, Xte, yte, C, beta, epochs, lr, l2=1e-3, seed=0):
    """PRIMARY RULER: EP-train the mouth on standardized TRAIN-synonym [cos,sin] features; decode
    argmax_a Re z_a on the disjoint HELD-OUT synonyms.  Standardization is an affine reparam folded into the
    couplings+bias (mouth_lattice.py:188-201) — the same object."""
    Xs, mu, sd = _standardize(Xtr)
    wc, ws, b = train_mouth_ep(Xs, ytr, C, beta, epochs, lr, l2, seed)
    Xte_s, _, _ = _standardize(Xte, mu, sd)
    pred = np.argmax(mouth_u(Xte_s, wc, ws, b), axis=1)
    return float(np.mean(pred == yte))


def gradcheck_mouth(F, y, C, beta, seed=0):
    """EP-vs-FD gradcheck both-way (mouth_lattice.py:328-353): PLANTED task loss -> closed-form EP == FD
    (<= GRAD_TOL); NULL constant per-token cost -> EP grad == 0 exactly (no phantom gradient)."""
    rng = np.random.default_rng(seed)
    N_R = F.shape[1] // 2
    wc = rng.normal(0, 0.3, (N_R, C)); ws = rng.normal(0, 0.3, (N_R, C)); b = rng.normal(0, 0.1, C)
    g_cl = ep_grad_closed(F, wc, ws, b, y, beta)
    g_fd = fd_grad_loss(F, wc, ws, b, y, beta)
    res_fd = max(np.max(np.abs(g_cl[0] - g_fd[0])), np.max(np.abs(g_cl[1] - g_fd[1])),
                 np.max(np.abs(g_cl[2] - g_fd[2])))
    Lconst = np.ones((F.shape[0], C))
    gnull = ep_grad_closed(F, wc, ws, b, y, beta, L=Lconst)
    null_norm = max(np.max(np.abs(gnull[0])), np.max(np.abs(gnull[1])), np.max(np.abs(gnull[2])))
    return {"fd_residual": float(res_fd), "null_grad_max": float(null_norm),
            "detect_ok": bool(res_fd <= GRAD_TOL), "null_ok": bool(null_norm <= 1e-12),
            "pass": bool(res_fd <= GRAD_TOL and null_norm <= 1e-12)}


# =====================================================================================================
# UNSUPERVISED RULER — the W2-STANDS quantity (reproduced verbatim from w2_intervention.py:302-355)
# =====================================================================================================
def _hungarian_recovery(pred, y, C):
    M = np.zeros((C, C), dtype=int)
    for t, p in zip(y, pred):
        M[int(t), int(p)] += 1
    ri, ci = linear_sum_assignment(-M)
    return M[ri, ci].sum() / len(y)


def eigvec_recovery_acc(X, y, C, n_shuffle=20):
    """SCALE-ROBUST held-out spectral-recovery of the concept partition, CHANCE-CORRECTED so the null sits
    at 0 at EVERY scale (the raw-Hungarian +0.167 up-bias subtracted per-call).  Reproduced verbatim from
    w2_intervention.py:312-355.  Returns the adjusted scalar (chance_adj = 0)."""
    n = len(X)
    if n < C + 1:
        return float("nan")
    Xs, _, _ = _standardize(X)
    D2 = np.sum((Xs[:, None, :] - Xs[None, :, :]) ** 2, axis=2)
    iu = np.triu_indices(n, k=1)
    med = np.median(D2[iu])
    sig2 = med if med > 1e-12 else 1.0
    W = np.exp(-D2 / (2.0 * sig2))
    np.fill_diagonal(W, 0.0)
    deg = W.sum(1)
    dinv = 1.0 / np.sqrt(np.maximum(deg, 1e-12))
    Lsym = np.eye(n) - (dinv[:, None] * W * dinv[None, :])
    Lsym = 0.5 * (Lsym + Lsym.T)
    evals, evecs = np.linalg.eigh(Lsym)
    emb = evecs[:, :C]
    rn = np.linalg.norm(emb, axis=1, keepdims=True)
    emb = emb / np.maximum(rn, 1e-12)
    adj = []
    for ks in KMEANS_SEEDS:
        try:
            _, pred = kmeans2(emb, C, seed=ks, minit="++", missing="warn")
        except Exception:
            continue
        raw = _hungarian_recovery(pred, y, C)
        shuf_rng = np.random.default_rng(1000 + ks)
        floor = float(np.mean([_hungarian_recovery(pred, shuf_rng.permutation(y), C)
                               for _ in range(n_shuffle)]))
        adj.append(max(0.0, (raw - floor) / max(1.0 - floor, 1e-9)))
    return float(np.mean(adj)) if adj else float("nan")


# =====================================================================================================
# METRIC PRE-CERT (two-sided, hard-gated FIRST; certifies BOTH rulers + the EP gradient, at VERDICT scale)
# =====================================================================================================
def precert(C, n_syn, N_R, beta, ep_epochs, ep_lr, seed=0):
    """BOTH rulers must DETECT a planted concept signal that GENERALIZES across held-out synonyms (shared
    per-concept ring mean + synonym jitter + context noise) AND REJECT a null of per-token-private ring
    means (held-out generalization impossible).  Plus the EP gradcheck (closed form == FD; constant -> 0)."""
    rng = np.random.default_rng(seed)
    n_syn = max(n_syn, 12)
    n_ctx = 4
    # planted per-concept ring means (well spread) and per-token private means (the null)
    cmean = rng.uniform(-np.pi, np.pi, (C, N_R))
    Xp, yp, gp, Xn, yn, gn = [], [], [], [], [], []
    tid = 0
    for c in range(C):
        for _ in range(n_syn):
            syn_jit = rng.normal(0, 0.15, N_R)                    # within-concept paraphrase jitter
            priv = rng.uniform(-np.pi, np.pi, N_R)                # token-private (null) ring mean
            for _ in range(n_ctx):
                noise = rng.normal(0, 0.5, N_R)
                Xp.append(feat_phase(wrap(cmean[c] + syn_jit + noise))); yp.append(c); gp.append(tid)
                Xn.append(feat_phase(wrap(priv + noise)));             yn.append(c); gn.append(tid)
            tid += 1
    Xp, yp, gp = np.array(Xp), np.array(yp), np.array(gp)
    Xn, yn, gn = np.array(Xn), np.array(yn), np.array(gn)
    toks_stub = {c: [(t, None) for t in range(c * n_syn, (c + 1) * n_syn)] for c in range(C)}
    tr, te = split_syn(toks_stub, 0.5, seed)
    trp = np.isin(gp, list(tr)); tep = np.isin(gp, list(te))
    trn = np.isin(gn, list(tr)); ten = np.isin(gn, list(te))
    chance = 1.0 / C

    pos_decode = ep_mouth_heldout_acc(Xp[trp], yp[trp], Xp[tep], yp[tep], C, beta, ep_epochs, ep_lr, seed=seed)
    nul_decode = ep_mouth_heldout_acc(Xn[trn], yn[trn], Xn[ten], yn[ten], C, beta, ep_epochs, ep_lr, seed=seed)
    pos_recov = eigvec_recovery_acc(Xp[tep], yp[tep], C)
    nul_recov = eigvec_recovery_acc(Xn[ten], yn[ten], C)

    # EP gradcheck on a small planted feature slice
    gc = gradcheck_mouth(Xp[tep][: min(len(Xp[tep]), 40)], yp[tep][: min(len(yp[tep]), 40)], C, beta, seed=seed)

    detect_ok = (pos_decode >= chance + PRECERT_DECODE_MARGIN) and (pos_recov >= PRECERT_RECOV_ADJ)
    null_ok = (abs(nul_decode - chance) < MARGIN_CHANCE) and (nul_recov < PRECERT_NULL_RECOV_ADJ)
    return {"chance": chance,
            "planted_decode": pos_decode, "planted_recovery": pos_recov,
            "null_decode": nul_decode, "null_recovery": nul_recov,
            "gradcheck": gc, "detect_ok": bool(detect_ok), "null_ok": bool(null_ok),
            "pass": bool(detect_ok and null_ok and gc["pass"])}


# =====================================================================================================
# ARM BATTERY (one seed) — build datasets, EP-train the mouth, score held-out decode + unsupervised recovery
# =====================================================================================================
def _score_arm(sub, toks, clamp_fn, K, tr, te, C, cfg, seed, drive):
    X, y, grp = build_dataset(sub, toks, clamp_fn, K, cfg["n_ctx"], cfg["n_iter"], seed, drive=drive)
    trm = np.isin(grp, list(tr)); tem = np.isin(grp, list(te))
    decode = ep_mouth_heldout_acc(X[trm], y[trm], X[tem], y[tem], C, cfg["beta"],
                                  cfg["ep_epochs"], cfg["ep_lr"], seed=seed)
    recov = eigvec_recovery_acc(X[tem], y[tem], C)               # W2-STANDS quantity, held-out
    return {"decode": decode, "recovery": recov, "feat_dim": int(X.shape[1]),
            "mouth_dof": mouth_dof(X.shape[1] // 2, C), "n_tr": int(trm.sum()), "n_te": int(tem.sum())}


def run_seed(cfg, seed):
    C = cfg["C"]
    toks, _ = make_semantics(C, cfg["d_mean"], cfg["n_syn"], cfg["jitter"], seed)
    tr, te = split_syn(toks, cfg["frac_train"], seed)
    P = make_projection(cfg["d_mean"], cfg["N_C"], seed)
    maps = make_maps(P, cfg["d_mean"], cfg["gain"], seed)
    sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], seed)
    K = sub.K(cfg["g_op"])
    out = {}
    out["m1_settled"]      = _score_arm(sub, toks, maps["m1"], K, tr, te, C, cfg, seed, drive=False)  # PRIMARY
    out["m1_no_settle"]    = _score_arm(sub, toks, maps["m1"], K, tr, te, C, cfg, seed, drive=True)   # DECISIVE
    out["golden_settled"]  = _score_arm(sub, toks, maps["golden"], K, tr, te, C, cfg, seed, drive=False)  # ANCHOR
    out["scramble_settled"] = _score_arm(sub, toks, maps["scramble"], K, tr, te, C, cfg, seed, drive=False)  # CTRL
    out["golden_no_settle"] = _score_arm(sub, toks, maps["golden"], K, tr, te, C, cfg, seed, drive=True)  # diag
    return out


# =====================================================================================================
# MATCHED-CAPACITY ASSERT — every arm's mouth carries IDENTICAL DOF (asserted numerically)
# =====================================================================================================
def assert_matched_capacity(cfg, per_seed):
    assert cfg["N_C"] == cfg["N_R"], (
        f"MATCHED-CAPACITY VIOLATION: N_C({cfg['N_C']}) != N_R({cfg['N_R']}); the raw-drive feature "
        f"(2*N_C) and settled feature (2*N_R) must have identical dim for a fair mouth.")
    dofs = {arm: r[arm]["mouth_dof"] for r in per_seed for arm in r}
    dims = {arm: r[arm]["feat_dim"] for r in per_seed for arm in r}
    ref = mouth_dof(cfg["N_R"], cfg["C"])
    bad = {a: d for a, d in dofs.items() if d != ref}
    assert not bad, f"MATCHED-CAPACITY VIOLATION: mouth DOF {bad} != ref {ref} (arms must match)."
    assert all(v == 2 * cfg["N_R"] for v in dims.values()), f"feat-dim mismatch across arms: {dims}"
    return {"mouth_dof_ref": ref, "feat_dim": 2 * cfg["N_R"], "per_arm_dof": dofs,
            "N_C_eq_N_R": True, "matched_capacity_ok": True}


# =====================================================================================================
# VERDICT (seed-mean; FROZEN both-way tokens)
# =====================================================================================================
def adjudicate(means, chance):
    s = means["m1_settled"]["decode"]
    ns = means["m1_no_settle"]["decode"]
    g = means["golden_settled"]["decode"]
    scr = means["scramble_settled"]["decode"]
    g_ns = means["golden_no_settle"]["decode"]
    recov = means["m1_settled"]["recovery"]            # the W2-STANDS quantity, reported alongside

    beats_golden = (s >= g + LIFT_MARGIN) and (s >= chance + LIFT_MARGIN)
    beats_scramble = (s >= scr + CTRL_MARGIN)
    pipeline_beats_floor = beats_golden and beats_scramble
    settle_contributes = (s >= ns + SETTLE_MARGIN)
    ceiling_ok = (ns >= chance + CEILING_MARGIN)       # raw drive carries info -> bench valid

    checks = {
        "m1_settled_decode": s, "m1_no_settle_decode": ns,
        "golden_settled_decode": g, "scramble_settled_decode": scr, "golden_no_settle_decode": g_ns,
        "m1_settled_recovery_W2STANDS": recov, "chance": chance,
        "beats_golden": bool(beats_golden), "beats_scramble": bool(beats_scramble),
        "pipeline_beats_floor": bool(pipeline_beats_floor),
        "settle_contributes": bool(settle_contributes), "ceiling_ok": bool(ceiling_ok),
        "settle_minus_no_settle": s - ns, "settle_minus_golden": s - g,
    }

    if not ceiling_ok:
        token = "VOID"
        why = (f"bench/ceiling FAIL: the RAW DRIVE (no-settle M-1) decode {ns:.3f} < chance {chance:.3f}+"
               f"{CEILING_MARGIN} — the info does not even decode at the drive, so no arm can be trusted "
               f"(control invalid).")
    elif not pipeline_beats_floor:
        token = "PIPELINE-FAILS"
        why = (f"no held-out lift over the meaning-blind floor: settled decode {s:.3f} vs golden {g:.3f} "
               f"(beats_golden={beats_golden}, needs +{LIFT_MARGIN}) / scramble {scr:.3f} "
               f"(beats_scramble={beats_scramble}, needs +{CTRL_MARGIN}); chance {chance:.3f}. The settle+"
               f"mouth cannot recover concept identity above the golden/scramble floor even though the drive "
               f"carries it (ceiling {ns:.3f}) -> W2 is a real wall for the TRAINED bar too.")
    elif settle_contributes:
        token = "PIPELINE-WORKS"
        why = (f"end-to-end held-out decode {s:.3f} beats golden {g:.3f} (+{LIFT_MARGIN}) AND scramble "
               f"{scr:.3f} (+{CTRL_MARGIN}) AND beats the no-settle raw-drive control {ns:.3f} by "
               f">={SETTLE_MARGIN} (margin {s-ns:+.3f}). The SETTLE makes concept identity MORE decodable "
               f"than the raw input -> the substrate CONTRIBUTES and the architecture functions. W2-STANDS "
               f"(unsupervised adj-recovery {recov:.3f}) was measured on a bar the architecture need not clear.")
    else:
        token = "PIPELINE-WORKS-BUT-SETTLE-IS-INERT"
        why = (f"end-to-end held-out decode {s:.3f} beats the golden/scramble floor (golden {g:.3f}, "
               f"scramble {scr:.3f}) but TIES/LOSES to the no-settle raw-drive control {ns:.3f} "
               f"(settle margin {s-ns:+.3f} < {SETTLE_MARGIN}). The same trained mouth reads the concept "
               f"AT LEAST AS WELL off the RAW DRIVE as off the settled state -> the substrate is a PASSIVE "
               f"KERNEL, the mouth does all the work. DEVASTATING: the settle contributed nothing the mouth "
               f"could not read off the input. (Unsupervised adj-recovery {recov:.3f} — the W2-STANDS bar.)")
    return token, why, checks


# =====================================================================================================
# ADJUDICATOR BOTH-WAY SELF-TEST — every token demonstrated reachable on planted surfaces BEFORE real numbers
# =====================================================================================================
def _planted_means(s, ns, g, scr, g_ns=None, recov=0.05):
    def arm(dec, rec=0.0):
        return {"decode": dec, "recovery": rec}
    return {"m1_settled": arm(s, recov), "m1_no_settle": arm(ns), "golden_settled": arm(g),
            "scramble_settled": arm(scr), "golden_no_settle": arm(g_ns if g_ns is not None else g)}


def adjudicator_selftest(chance=0.125):
    cases = {}
    # PIPELINE-WORKS: settled beats floor AND beats no-settle
    cases["PIPELINE-WORKS"] = adjudicate(_planted_means(0.80, 0.60, 0.13, 0.14), chance)[0]
    # INERT: settled beats floor but loses to no-settle (the predicted honest outcome)
    cases["PIPELINE-WORKS-BUT-SETTLE-IS-INERT"] = adjudicate(_planted_means(0.57, 0.98, 0.13, 0.14), chance)[0]
    # INERT via TIE (settled ~= no-settle within SETTLE_MARGIN)
    cases["INERT_via_tie"] = adjudicate(_planted_means(0.60, 0.62, 0.13, 0.14), chance)[0]
    # FAILS: no lift over the floor (drive still carries info -> not VOID)
    cases["PIPELINE-FAILS"] = adjudicate(_planted_means(0.16, 0.98, 0.14, 0.15), chance)[0]
    # VOID: raw drive itself can't decode (bench broken)
    cases["VOID"] = adjudicate(_planted_means(0.20, 0.18, 0.13, 0.14), chance)[0]
    ok = (cases["PIPELINE-WORKS"] == "PIPELINE-WORKS"
          and cases["PIPELINE-WORKS-BUT-SETTLE-IS-INERT"] == "PIPELINE-WORKS-BUT-SETTLE-IS-INERT"
          and cases["INERT_via_tie"] == "PIPELINE-WORKS-BUT-SETTLE-IS-INERT"
          and cases["PIPELINE-FAILS"] == "PIPELINE-FAILS"
          and cases["VOID"] == "VOID")
    return bool(ok), cases


# =====================================================================================================
# GATE — refuse the verdict until the prereg is git-committed clean (mouth_lattice.py:865-881 idiom)
# =====================================================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (commit it BEFORE launch)"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:   # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# =====================================================================================================
# CONFIG
# =====================================================================================================
def make_cfg(smoke, seeds):
    if smoke:
        return {"C": 4, "d_mean": 6, "n_syn": 6, "jitter": 0.15, "frac_train": 0.5,
                "N_C": 6, "N_D": 3, "N_R": 6, "N_H": 8, "n_ctx": 2, "n_iter": 20,
                "g_op": 3.0, "gain": 1.0, "beta": BETA, "ep_epochs": 150, "ep_lr": 0.5,
                "seeds": seeds[:1]}
    # verdict scale mirrors w2_intervention.py:565-567 (directly comparable to W2-STANDS)
    return {"C": 8, "d_mean": 8, "n_syn": 12, "jitter": 0.15, "frac_train": 0.5,
            "N_C": 8, "N_D": 4, "N_R": 8, "N_H": 14, "n_ctx": 4, "n_iter": 40,
            "g_op": 3.0, "gain": 1.0, "beta": BETA, "ep_epochs": 400, "ep_lr": 0.5,
            "seeds": seeds}


def _meanarm(S, arm, field):
    return float(np.mean([s[arm][field] for s in S]))


ARMS = ["m1_settled", "m1_no_settle", "golden_settled", "scramble_settled", "golden_no_settle"]
_NOTE = {"m1_settled": "END-TO-END (PRIMARY): M-1 ear -> settle -> EP-mouth",
         "m1_no_settle": "DECISIVE CONTROL: SAME mouth, RAW M-1 DRIVE (no settle)",
         "golden_settled": "DG-FAILS ANCHOR: golden ear -> settle (~chance)",
         "scramble_settled": "SCRAMBLE CTRL: same proj DOF, similarity destroyed",
         "golden_no_settle": "diagnostic: golden RAW DRIVE (~chance -> lift is SIMILARITY)"}


def run_flow(smoke, seeds):
    t0 = time.time()
    cfg = make_cfg(smoke, seeds)
    chance = 1.0 / cfg["C"]

    print("=" * 100)
    print(f"END-TO-END TRANSDUCTION RIG  (smoke={smoke}, seeds={cfg['seeds']}, C={cfg['C']}, "
          f"chance={chance:.3f}, g_op={cfg['g_op']} [ordered/stiff])")
    print("=" * 100)

    # -------- METRIC PRE-CERT (HARD GATE, FIRST; ALWAYS at VERDICT scale) --------
    print("\n[PRE-CERT] two-sided guard on BOTH rulers + EP gradcheck @ VERDICT scale (C=8):")
    pc = precert(C=8, n_syn=12, N_R=8, beta=cfg["beta"], ep_epochs=400, ep_lr=0.5, seed=0)
    print(f"  planted:  EP-mouth decode={pc['planted_decode']:.3f}  adj-recovery={pc['planted_recovery']:.3f}"
          f"   (detect_ok={pc['detect_ok']})")
    print(f"  null:     EP-mouth decode={pc['null_decode']:.3f}  adj-recovery={pc['null_recovery']:.3f}  "
          f"chance={pc['chance']:.3f}   (null_ok={pc['null_ok']})")
    gc = pc["gradcheck"]
    print(f"  gradcheck: EP-vs-FD residual={gc['fd_residual']:.2e}  null-grad={gc['null_grad_max']:.2e}  "
          f"(pass={gc['pass']})")
    print(f"  => PRE-CERT PASS = {pc['pass']}")

    # -------- adjudicator both-way self-test (every token reachable BEFORE real numbers) --------
    st_ok, st_cases = adjudicator_selftest(chance=0.125)
    print(f"\n[SELF-TEST] adjudicator both-way (planted surfaces): pass={st_ok}")
    for k, v in st_cases.items():
        print(f"    {k:36s} -> {v}")

    if not pc["pass"]:
        out = {"config": cfg, "precert": pc, "selftest": {"pass": st_ok, "cases": st_cases},
               "verdict": {"token": "VOID", "why": "pre-cert failed its two-sided guard -> rulers uncertified."},
               "aborted": True, "runtime_seconds": round(time.time() - t0, 1)}
        path = os.path.join(_HERE, "end_to_end_results%s.json" % ("_smoke" if smoke else ""))
        json.dump(out, open(path, "w"), indent=2, default=float)
        print("\nVERDICT: VOID (pre-cert failed -> rulers uncertified; results not scored).")
        print(f"\n({round(time.time()-t0,1)}s)  wrote {os.path.basename(path)}")
        return

    # -------- ARM BATTERY --------
    S = []
    for sd in cfg["seeds"]:
        print(f"\n[seed {sd}]  (g_op={cfg['g_op']}, ep_epochs={cfg['ep_epochs']})")
        r = run_seed(cfg, sd); S.append(r)
        for arm in ARMS:
            a = r[arm]
            print(f"  {arm:16s} decode={a['decode']:.3f}  adj-recovery={a['recovery']:.3f}  "
                  f"(dof={a['mouth_dof']}, dim={a['feat_dim']}, n_te={a['n_te']})   {_NOTE[arm]}")

    # -------- matched-capacity assert (numerical) --------
    cap = assert_matched_capacity(cfg, S)
    print(f"\n[CAPACITY] N_C==N_R={cap['N_C_eq_N_R']}  mouth_dof(all arms)={cap['mouth_dof_ref']}  "
          f"feat_dim={cap['feat_dim']}  matched_capacity_ok={cap['matched_capacity_ok']}")

    # -------- seed-mean surface + verdict --------
    means = {arm: {f: _meanarm(S, arm, f) for f in ("decode", "recovery")} for arm in ARMS}
    token, why, checks = adjudicate(means, chance)

    print("\n" + "=" * 100)
    print("SEED-MEAN SURFACE   (decode = EP-TRAINED-MOUTH held-out concept decode, PRIMARY;  "
          "adj-recovery = W2-STANDS unsupervised)")
    print("=" * 100)
    print(f"  {'arm':18s} {'decode':>8s} {'adj-recov':>10s}   note")
    for arm in ARMS:
        m = means[arm]
        print(f"  {arm:18s} {m['decode']:8.3f} {m['recovery']:10.3f}   {_NOTE[arm]}")
    print(f"  chance = {chance:.3f}   (carried refs: W2 M-1 settled ridge {W2_M1_SETTLED_DECODE}, "
          f"M-1 drive ridge {W2_M1_DRIVE_DECODE})")

    print("\nVERDICT CHECKS:")
    for k, v in checks.items():
        print(f"  {k:32s} = {v}")
    print(f"\n  >>> FROZEN TOKEN: {token}")
    print(f"      {why}")

    out = {"config": cfg, "precert": pc, "selftest": {"pass": st_ok, "cases": st_cases},
           "seeds": cfg["seeds"], "per_seed": S, "means": means, "capacity": cap,
           "verdict": {"token": token, "why": why, "checks": checks},
           "pinned_margins": {"LIFT_MARGIN": LIFT_MARGIN, "CTRL_MARGIN": CTRL_MARGIN,
                              "SETTLE_MARGIN": SETTLE_MARGIN, "CEILING_MARGIN": CEILING_MARGIN,
                              "PRECERT_DECODE_MARGIN": PRECERT_DECODE_MARGIN, "GRAD_TOL": GRAD_TOL},
           "runtime_seconds": round(time.time() - t0, 1)}
    path = os.path.join(_HERE, "end_to_end_results%s.json" % ("_smoke" if smoke else ""))
    json.dump(out, open(path, "w"), indent=2, default=float)
    print(f"\n({round(time.time()-t0,1)}s)  wrote {os.path.basename(path)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true",
                    help="machinery + verdict-scale pre-cert + both-way self-test at smoke scale; NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen seed verdict battery (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    args = ap.parse_args()
    # SAFE DEFAULT: --smoke, or ANY invocation without --run, runs the smoke — a bare
    # `python3 end_to_end.py` can NOT fire the verdict.
    if args.smoke or not args.run:
        run_flow(smoke=True, seeds=args.seeds)
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND {PREREG} git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_flow(smoke=False, seeds=args.seeds)


if __name__ == "__main__":
    main()
