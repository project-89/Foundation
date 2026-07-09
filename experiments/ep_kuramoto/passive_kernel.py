#!/usr/bin/env python3
"""
THE PASSIVE-KERNEL TRIAL — IS THE COUPLED-OSCILLATOR LATTICE A DECORATIVE FIXED FEATURE MAP?  (OWN NEW FILE)

Instantiates docs/PASSIVE_KERNEL_PREREG_2026-07-09.md (frozen §0-§9; the prereg WINS on any conflict).

THE CHARGE (§0, stated so it can win).  Our settle may be a FIXED nonlinear feature map (a reservoir / LSM;
Jaeger ESN / Maass LSM, CARRIED) with the trained mouth doing ALL the learning — physics TRUE BUT IDLE.
The naive evidence "raw drive decodes 0.986 -> settled 0.575 (out_w2_intervention.log:39,36) => settle
DESTROYS info" is CONFOUNDED TWICE and is disposed of by the prereg §0.1:
  (a) TRADE-OFF THEOREM (BINDING_VS_SEPARATION_2026-07-08.md:108, DERIVED): |lambda_bind|*G ~= ||H_FS||;
      a contractive settle MUST lose classification accuracy (G->0) — the theorem OBEYED, not a scandal.
  (b) CEILING: the raw M-1 drive decodes concept identity at ~1.000 (out_w2_intervention.log:15), so a map
      on a SATURATED signal can only HOLD or LOSE — the classification task CANNOT credit a kernel.
THE CHARGE, dangerously (§0.2): the settle demonstrably COSTS separation (G_emp~=0.05, END_TO_END_PREREG:230
<- W2_DIAGNOSIS §4).  WHAT DOES IT BUY?  If a feedforward map / random-couplings lattice / generic reservoir
at matched capacity does as well, the lattice is DECORATIVE, and we say so.

TWO TASKS x FOUR ARMS (§1, §2).  The SAME four arms run on:
  COMMON  = held-out concept classification (the end_to_end / w2_intervention arena; raw drive AT CEILING).
            By §0 it CANNOT adjudicate — reported, not decisive; the DAMAGING tokens fire here by construction.
  HEADROOM= JOINT CONSTRAINT SATISFACTION on HELD-OUT constraint combinations (the settle's native op; a
            feedforward map provably cannot solve a novel CSP in one pass — Kuramoto.lean:36 kuramotoEnergy,
            BindingRelaxation.lean:164 kuramoto_binding_omegaLimit_subset_critical).  THE DECISIVE surface.
The MOUTH IS IDENTICAL across all four arms (same finiteTempEP output-oscillator layer, same training, same
DOF — asserted numerically); ONLY what PRECEDES it varies:
  N0 ARCHITECTURE       M-1 ear -> SETTLE on K_base(critical, heterogeneous) (+) K_task -> mouth.
  N1 NO-SETTLE          M-1 ear -> NO settle -> mouth reads the RAW drive (isolates the settle).
  N2 UNTRAINED-LATTICE  M-1 ear -> SETTLE on K_base DEGREE+WEIGHT-PRESERVING SHUFFLED (+) K_task (UNCHANGED)
                        -> mouth (isolates EP's LEARNING of the medium; K-shuffle prior 59%->23%,
                        LIVING_MIND_ARCHITECTURE_2026-07-06.md:3003-3009 via DEEP_SUBSTRATE_PREREG:176).
  N3 RANDOM-PROJECTION  M-1 ear -> GENERIC random reservoir (NO constraint energy), spectral radius SWEPT to
                        its best held-out rho -> mouth (isolates OUR physics vs generic random features;
                        routing_check.py:294 make_reservoir idiom, op-points :82-86).

RULERS (§3, scale-robust ONLY — the FIVE bites: PPL-blindness, eigengap-closure, cos-overlap dilution, the
n=8 below-chance artifact, the raw-Hungarian +0.167 up-bias):
  HEADROOM PRIMARY = J = P[AND_c satisfied(c)] over HELD-OUT trials (a RATE in [0,1], chance = M^-f); reads
                     ONLY (decoded free slots, fixed constraint defs) — NEVER a stored-key/argmax-over-keys
                     op (Gate A0).  Decode goes THROUGH the identical mouth for every arm.
  COMMON PRIMARY   = EP-mouth HELD-OUT decode accuracy (chance 1/C); ALONGSIDE = eigvec_recovery_acc
                     (chance-corrected, adj chance=0 at every scale; reproduced verbatim w2_intervention.py:312-355).
  NO PPL, NO cos-magnitude, NO eigengap, NO raw-recovery.

ANTI-PPL METRIC PRE-CERT (§4): TWO-SIDED, HARD-GATED FIRST, ALWAYS at VERDICT scale.  Certifies BOTH rulers
(planted DETECTED + null REJECTED), the EP gradient (closed form == FD; constant loss -> 0), AND the HEADROOM
GATES (§1.3): g >= GENUINELY_JOINT_FRAC_MIN (task genuinely joint) AND J_oracle - J(N1) >= HEADROOM_MIN
(RAW-HEADROOM: if the raw drive already solves it, the task is VOID — the guard the CLASSIFICATION task FAILED).
Fail -> VOID before any arm is scored.

FROZEN both-way tokens on TWO axes (§5; the DAMAGING tokens are checked FIRST so they fire by default):
  PHYSICS  (N0 vs N1,N3):  VOID -> SETTLE-IS-INERT -> PHYSICS-DECORATIVE -> LATTICE-DOES-WORK
  LEARNING (N0 vs N2):     PASSIVE-KERNEL / EP-LEARNING-MATTERS  (reported when physics != VOID/SETTLE-IS-INERT)

Deterministic: numpy default_rng + scipy kmeans2/Hungarian with fixed integer seeds ONLY; NO raw hash();
every set->list conversion is sorted() (PYTHONHASHSEED-invariant).  NO engine, NO lake, NO git write.
foundation/ is a NESTED repo — the ORCHESTRATOR commits.  end_to_end.py / THE_BAR / THE_CHANNEL /
CONTRACTION_BUDGET are a CONCURRENT workflow's — READ-ONLY; their machinery is REPRODUCED self-contained with
file:line citations (exactly as w2_intervention.py reproduced rolling_ep.py).  Every file:line was opened
THIS session before being cited (INTEGRITY SCAR — never cite unread).

GATE, do NOT fire.  Run (§8):
  python3 passive_kernel.py --smoke                  (machinery + verdict-scale pre-cert + both-way self-test)
  python3 passive_kernel.py --run --confirm-verdict  (GATED verdict; REFUSES unless the prereg is committed clean)
A bare `python3 passive_kernel.py` runs the SMOKE (safe default) — it can NOT fire the verdict.
"""

import argparse
import inspect
import itertools
import json
import os
import subprocess
import sys
import time

import numpy as np
from scipy.cluster.vq import kmeans2
from scipy.optimize import linear_sum_assignment

_HERE = os.path.dirname(os.path.abspath(__file__))
PREREG = "docs/PASSIVE_KERNEL_PREREG_2026-07-09.md"   # the frozen pre-registration this verdict answers to

# ---- physical constants (verified on disk this session) ----
PHI_GOLD = (1.0 + np.sqrt(5.0)) / 2.0     # golden ratio (w2_intervention.py:82 / rolling_ep.py:63)
TWO_OVER_PI = 2.0 / np.pi                  # BKT band K_R(Tc-) (R0Interval.lean:248) — anti-circularity: unused in any margin
R0_BKT = 0.30320246                        # R0(2/pi) canon — anti-circularity: appears in NO adjudication (§6.2)

BETA = 1.0                                 # Gibbs temperature for the finiteTempEP token ensemble (mouth_lattice.py:113)

# =====================================================================================================
# §5.1 PINNED VERDICT CONSTANTS (frozen a priori; mirrored from the prereg table — NEVER rounded up mid-run)
# =====================================================================================================
SETTLE_MARGIN = 0.05           # N0 must exceed N1 by >= this to say the SETTLE contributes
PHYS_MARGIN = 0.10             # N0 must exceed N3 by >= this to say OUR PHYSICS beats generic random features
EP_MARGIN = 0.10               # N0 must exceed N2 by >= this to say LEARNED couplings matter
FLOOR_MARGIN = 0.15            # N0 J must exceed the CSP chance floor by >= this (else nothing works)
GENUINELY_JOINT_FRAC_MIN = 0.30   # headroom gate: task is genuinely joint (else VOID)
HEADROOM_MIN = 0.20            # headroom gate: raw drive leaves >= this of oracle-J on the table (else VOID)
PRECERT_J_MARGIN = 0.25        # pre-cert planted J >= chance + this
PRECERT_DECODE_MARGIN = 0.45   # pre-cert planted common decode >= chance + this
PRECERT_RECOV_ADJ = 0.25       # pre-cert planted adj-recovery >= this
PRECERT_NULL_J_TOL = 0.10      # pre-cert null J within this of the shuffled floor
PRECERT_NULL_RECOV_ADJ = 0.10  # pre-cert null adj-recovery < this
MARGIN_CHANCE = 0.10           # pre-cert null common decode within this of chance
GRAD_TOL = 2e-7                # EP closed-form grad vs FD-of-loss (mouth_lattice.py:107 GRAD_TOL idiom)

# ---- eigvec-recovery ruler determinism (w2_intervention.py:110) ----
KMEANS_SEEDS = (0, 1, 2, 3, 4)


def wrap(x):
    """wrap to (-pi, pi] (w2_intervention.py:113-114)."""
    return np.angle(np.exp(1j * x))


# #####################################################################################################
# ############################  COMMON TASK MACHINERY (classification arena)  #########################
# ####  reproduced self-contained from end_to_end.py / w2_intervention.py (READ-ONLY; a live agent  ###
# ####  may hold those files) — each block cites its frozen source file:line.                       ###
# #####################################################################################################

# ---- SUBSTRATE: clamped T=0 relaxation (end_to_end.py:115-156 / w2_intervention.py:120-161) ----
class Substrate:
    """N oscillators: content C, distractor D, readout R, hidden Hn.  Clamped S=C+D (Dirichlet drive);
    free F=R+Hn descends the RESTRICTED XY energy H=-sum K_ij cos(theta_i-theta_j) by gradient flow
    (BindingRelaxation.lean:90 restrictedEnergy_hasGradientAt; :164 the binding omega-limit).  B is a
    HETEROGENEOUS ferromagnetic medium (|symmetric random|) so a degree+weight-preserving SHUFFLE (N2)
    genuinely changes the learned placement (a uniform medium would make N2 vacuous, §2 scope note)."""

    def __init__(self, N_C, N_D, N_R, N_H, seed, k_cov=0.6, shuffle=False):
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
        B = np.abs(B)                                          # ferromagnetic -> free reservoir ORDERS
        if shuffle:
            B = self._shuffle_medium(B, seed)                  # N2: degree+weight-preserving placement shuffle
        self.B = B

    @staticmethod
    def _shuffle_medium(B, seed):
        """DEGREE+WEIGHT-PRESERVING shuffle of the medium (N2): permute the weight MULTISET across the fixed
        upper-triangular edge set (degree exact per symmetric fill, weight multiset exact, learned PLACEMENT
        destroyed).  The K-shuffle idiom (LIVING_MIND_ARCHITECTURE_2026-07-06.md:3003-3009)."""
        n = B.shape[0]
        iu = np.triu_indices(n, k=1)
        w = B[iu].copy()
        perm = np.random.default_rng(seed + 9091).permutation(len(w))
        Bs = np.zeros_like(B)
        Bs[iu] = w[perm]
        Bs = Bs + Bs.T
        return Bs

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

    def reservoir(self, theta0, clamp_S, n_iter, rho, seed):
        """N3 (common): GENERIC random recurrent map (routing_check.py:294 make_reservoir idiom).  A random
        symmetric coupling W_rand scaled to spectral radius rho, SAME sin nonlinearity, SAME n_iter, clamp on
        S.  NO learned/critical structure — generic random features of the drive."""
        rng = np.random.default_rng(seed + 5150)
        A = rng.normal(0.0, 1.0, (self.N, self.N))
        W = (A + A.T) / np.sqrt(2.0)
        np.fill_diagonal(W, 0.0)
        W[np.ix_(self.S, self.S)] = 0.0
        ev = np.linalg.eigvalsh(W)
        sr = float(np.max(np.abs(ev))) + 1e-12
        W = W * (rho / sr)                                      # scale to spectral radius rho
        return self.settle(W, theta0, clamp_S, n_iter)


# ---- SEMANTICS + INPUT MAPS (end_to_end.py:162-213 / w2_intervention.py:167-215) ----
def make_semantics(C, d_mean, n_syn, jitter, seed):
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
    s = np.arange(N_C) + 1.0
    return wrap(2.0 * np.pi * (((token_id + 1) * s * PHI_GOLD) % 1.0))


def make_projection(d_mean, N_C, seed):
    rng = np.random.default_rng(seed)
    return rng.normal(0.0, 1.0, (N_C, d_mean)) / np.sqrt(d_mean)


def privatize(token_id, d_mean, salt):
    rng = np.random.default_rng((token_id + 1) * 100003 + salt)
    v = rng.normal(0.0, 1.0, d_mean)
    return v / (np.linalg.norm(v) + 1e-9)


def make_maps(P, d_mean, gain, seed):
    return {
        "golden":   (lambda tid, m: golden_clamp(tid, P.shape[0])),
        "m1":       (lambda tid, m: wrap(gain * (P @ m))),
        "scramble": (lambda tid, m: wrap(gain * (P @ privatize(tid, d_mean, salt=seed)))),
    }


def feat_phase(theta):
    """First-harmonic embedding [cos, sin] (end_to_end.py:211-213 / mouth_lattice.py feat_cs)."""
    return np.concatenate([np.cos(theta), np.sin(theta)])


def build_dataset_common(sub, toks, clamp_fn, K, n_ctx, n_iter, seed, mode="settle", rho=None):
    """For every (token, context): golden nuisance on distractors, random free init, content clamp, PROCESS.
    mode: 'settle' (N0), 'drive' (N1 raw drive, no propagation), 'shuffle' (N2 uses a shuffled Substrate K),
    'reservoir' (N3).  Returns X=[cos,sin] features (readout R, or the drive), y=concept, grp=token id."""
    rng = np.random.default_rng(seed + 77)
    feats, labels, groups = [], [], []
    for c, lst in toks.items():
        for (tid, m) in lst:
            cl_content = clamp_fn(tid, m)
            for _ in range(n_ctx):
                theta0 = wrap(rng.uniform(-np.pi, np.pi, sub.N))
                cl_dist = golden_clamp(int(rng.integers(1_000_000)), sub.N_D)
                clamp_S = np.concatenate([cl_content, cl_dist])
                if mode == "drive":
                    feats.append(feat_phase(cl_content))                     # RAW DRIVE (no settle)
                elif mode == "reservoir":
                    th = sub.reservoir(theta0, clamp_S, n_iter, rho, seed)
                    feats.append(feat_phase(th[sub.R]))
                else:                                                        # 'settle' or 'shuffle' (K already shuffled)
                    th = sub.settle(K, theta0, clamp_S, n_iter)
                    feats.append(feat_phase(th[sub.R]))
                labels.append(c)
                groups.append(tid)
    return np.array(feats), np.array(labels, dtype=int), np.array(groups, dtype=int)


def split_syn(toks, frac_train, seed):
    """Disjoint TRAIN/TEST token-id split within each concept (held-out synonyms, w2_intervention.py:358-367)."""
    rng = np.random.default_rng(seed + 5)
    tr, te = set(), set()
    for c, lst in toks.items():
        ids = [t for (t, _) in lst]
        rng.shuffle(ids)
        k = int(round(frac_train * len(ids)))
        tr.update(ids[:k]); te.update(ids[k:])
    return tr, te


# #####################################################################################################
# ###########  THE IDENTICAL EP MOUTH — finiteTempEP output-oscillator layer  #########################
# ####  reproduced from end_to_end.py:258-372 / mouth_lattice.py:235-371.  u_a = Re z_a =           ###
# ####  sum_r [wc cos th + ws sin th] + b;  Gibbs p=softmax(beta u);  d<L>/dc = beta Cov(L, d_c u)   ###
# ####  (FiniteTempEP.lean:206 finiteTempEP, general iota/u; zero-T = Scellier-Bengio :48).          ###
# ####  The SAME object trains + decodes for EVERY arm (N0..N3) and BOTH tasks — only the FEATURE    ###
# ####  in front of it differs.  Its DOF (2*N_R+1)*A is asserted IDENTICAL across arms.              ###
# #####################################################################################################
def _standardize(X, mu=None, sd=None):
    if mu is None:
        mu = X.mean(0); sd = X.std(0) + 1e-8
    return (X - mu) / sd, mu, sd


def mouth_u(F, wc, ws, b):
    return F @ np.vstack([wc, ws]) + b[None, :]


def gibbs_p(u, beta):
    z = beta * u
    z = z - z.max(1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(1, keepdims=True)


def token_cost(y, A):
    """L_a = 1{a != y} (0/1 error per token); <L> = 1 - p_y (mouth_lattice.py:249-251)."""
    return 1.0 - np.eye(A)[y]


def expected_loss(F, wc, ws, b, y, beta, L=None):
    A = wc.shape[1]
    if L is None:
        L = token_cost(y, A)
    p = gibbs_p(mouth_u(F, wc, ws, b), beta)
    return float(np.mean(np.sum(p * L, axis=1)))


def ep_grad_closed(F, wc, ws, b, y, beta, L=None):
    """finiteTempEP closed form  d<L> = beta Cov(L, d_c u)  (end_to_end.py:289-302 / mouth_lattice.py:263-277)."""
    n, A = F.shape[0], wc.shape[1]
    N_R = wc.shape[0]
    if L is None:
        L = token_cost(y, A)
    p = gibbs_p(mouth_u(F, wc, ws, b), beta)
    Lbar = np.sum(p * L, axis=1, keepdims=True)
    coef = beta * p * (L - Lbar)
    cosT = F[:, :N_R]; sinT = F[:, N_R:]
    gwc = (cosT.T @ coef) / n
    gws = (sinT.T @ coef) / n
    gb = coef.mean(0)
    return gwc, gws, gb


def fd_grad_loss(F, wc, ws, b, y, beta, eps=1e-5, L=None):
    """Central finite-difference of <L> (end_to_end.py:305-321) — the ground truth EP must match."""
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
    """Train the mouth by EP gradient descent on the finiteTempEP token-Gibbs loss (end_to_end.py:324-337)."""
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
    """Fitted DOF of the output-oscillator layer: (2 N_R + 1) A  (end_to_end.py:340-343)."""
    return (2 * N_R + 1) * A


def ep_mouth_heldout_acc(Xtr, ytr, Xte, yte, A, beta, epochs, lr, l2=1e-3, seed=0):
    """EP-train the mouth on standardized TRAIN [cos,sin] features; decode argmax_a u_a on HELD-OUT."""
    Xs, mu, sd = _standardize(Xtr)
    wc, ws, b = train_mouth_ep(Xs, ytr, A, beta, epochs, lr, l2, seed)
    Xte_s, _, _ = _standardize(Xte, mu, sd)
    pred = np.argmax(mouth_u(Xte_s, wc, ws, b), axis=1)
    return float(np.mean(pred == yte)), (wc, ws, b, mu, sd)


def mouth_predict(Xte, mouth, A):
    wc, ws, b, mu, sd = mouth
    Xte_s, _, _ = _standardize(Xte, mu, sd)
    return np.argmax(mouth_u(Xte_s, wc, ws, b), axis=1)


def gradcheck_mouth(F, y, A, beta, seed=0):
    """EP-vs-FD both-way (end_to_end.py:357-372): PLANTED task loss -> EP == FD (<= GRAD_TOL); NULL constant
    per-token cost -> EP grad == 0 exactly (no phantom gradient)."""
    rng = np.random.default_rng(seed)
    N_R = F.shape[1] // 2
    wc = rng.normal(0, 0.3, (N_R, A)); ws = rng.normal(0, 0.3, (N_R, A)); b = rng.normal(0, 0.1, A)
    g_cl = ep_grad_closed(F, wc, ws, b, y, beta)
    g_fd = fd_grad_loss(F, wc, ws, b, y, beta)
    res_fd = max(np.max(np.abs(g_cl[0] - g_fd[0])), np.max(np.abs(g_cl[1] - g_fd[1])),
                 np.max(np.abs(g_cl[2] - g_fd[2])))
    Lconst = np.ones((F.shape[0], A))
    gnull = ep_grad_closed(F, wc, ws, b, y, beta, L=Lconst)
    null_norm = max(np.max(np.abs(gnull[0])), np.max(np.abs(gnull[1])), np.max(np.abs(gnull[2])))
    return {"fd_residual": float(res_fd), "null_grad_max": float(null_norm),
            "detect_ok": bool(res_fd <= GRAD_TOL), "null_ok": bool(null_norm <= 1e-12),
            "pass": bool(res_fd <= GRAD_TOL and null_norm <= 1e-12)}


# ---- UNSUPERVISED RULER: eigvec_recovery_acc (reproduced verbatim, w2_intervention.py:302-355) ----
def _hungarian_recovery(pred, y, C):
    M = np.zeros((C, C), dtype=int)
    for t, p in zip(y, pred):
        M[int(t), int(p)] += 1
    ri, ci = linear_sum_assignment(-M)
    return M[ri, ci].sum() / len(y)


def eigvec_recovery_acc(X, y, C, n_shuffle=20):
    """SCALE-ROBUST held-out spectral-recovery, CHANCE-CORRECTED so the null sits at 0 at EVERY scale (the
    raw-Hungarian +0.167 up-bias subtracted per-call).  Reproduced verbatim from w2_intervention.py:312-355."""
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


# #####################################################################################################
# ##################  HEADROOM TASK MACHINERY (JOINT CONSTRAINT SATISFACTION)  ########################
# ####  reproduced/adapted from binding_by_relaxation.py.  EXTENSION vs that rig (prereg §1.3 WINS): ###
# ####  the prereg's HEADROOM GATE requires the ORACLE g = P[global-min solves but NO greedy order   ###
# ####  does] >= 0.30.  For LINEAR EQUAL/SHIFT-over-Z_M cores g==0 (proven, binding_by_relaxation §A ###
# ####  amendment: connected consistent linear CSP is always greedy-solvable).  To make the prereg's ###
# ####  g-gate REACHABLE we add ONE genuinely non-orderable primitive: DISJ (an AMBIGUOUS lexical    ###
# ####  rule — the offset is one of two values), which greedy pairwise propagation CANNOT resolve     ###
# ####  (no-guess) while brute force can.  A free slot pinned only by the INTERSECTION of two DISJ +  ###
# ####  one SHIFT is UNIQUE, genuinely joint (g->1), and greedy-unsolvable — the §1.2 G2 unit made    ###
# ####  real.  DISJ physics = a genuine double-well twisted-XY bond (softmax over the two offsets),   ###
# ####  a clean extension of settle_offset (binding_by_relaxation.py:431-450).                        ###
# #####################################################################################################
M_VALUES = 5                       # ring feature alphabet (M codewords)
B_BAND = 3                         # oscillators per variable band
CODE_SEED = 89                     # frozen ring-codebook base phases (binding_by_relaxation.py:101)
K_CONS = 2.0                       # constraint bond strength (binding_by_relaxation.py:112)
K_CRIT = 0.90                      # critical medium op-point (routing_check.py:83 K_CRIT)
K_ORD = 3.00                       # ordered op-point (routing_check.py:84)
K_DIS = 0.30                       # disordered op-point (routing_check.py:82)
MEDIUM_HETERO = 0.6                # per-edge weight heterogeneity of K_base (so N2 shuffle is non-vacuous)
DISJ_BETA = 4.0                    # DISJ double-well sharpness (softmax over the two offsets)
CHANCE_MARGINAL = 1.0 / M_VALUES   # per-constraint chance (binding_by_relaxation.py:143)

_code_rng = np.random.default_rng(CODE_SEED)
PSI_BASE = _code_rng.uniform(-np.pi, np.pi, B_BAND)
PHI = np.stack([PSI_BASE + 2.0 * np.pi * v / M_VALUES for v in range(M_VALUES)])   # (M, b) ring codewords


def codeword(v):
    return PHI[int(v) % M_VALUES]


def codebook_balance():
    dmin = 1e18
    for a in range(M_VALUES):
        for bb in range(a + 1, M_VALUES):
            dmin = min(dmin, float(np.sum(1.0 - np.cos(PHI[a] - PHI[bb]))))
    return dmin


def decode_band_nearest(theta_sites):
    """Fixed nearest-ring-codeword decode (binding_by_relaxation.py:182-187) — used ONLY to LABEL the oracle
    solution and to seed clamps; the ARMS decode through the trained MOUTH, never this."""
    costs = np.sum(1.0 - np.cos(theta_sites[None, :] - PHI), axis=1)
    return int(np.argmin(costs))


# ---- constraints: (i, j, kind, params).  kind in {EQ, SH, DJ}.  satisfied reads ONLY (values, con) ----
def satisfied(con, values):
    """Gate A0 structural half (binding_by_relaxation.py:199-203): reads ONLY the value map + fixed con def."""
    i, j, kind, params = con
    d = (values[i] - values[j]) % M_VALUES
    if kind == "EQ":
        return d == 0
    if kind == "SH":
        return d == (params[0] % M_VALUES)
    if kind == "DJ":
        return d in (params[0] % M_VALUES, params[1] % M_VALUES)
    raise ValueError(kind)


def joint_satisfaction(values, cons):
    return all(satisfied(c, values) for c in cons)


def n_satisfied(values, cons):
    return sum(1 for c in cons if satisfied(c, values))


def global_min_oracle(inst):
    """Brute force over M^{#free} (binding_by_relaxation.py:218-238).  Returns (satisfiable, best_values,
    best_nsat, n_solutions)."""
    free = inst["free"]
    cons = inst["cons"]
    base = dict(inst["clamp"])
    best_nsat = -1
    best_values = None
    n_sol = 0
    for combo in itertools.product(range(M_VALUES), repeat=len(free)):
        vals = dict(base)
        for name, v in zip(free, combo):
            vals[name] = v
        ns = n_satisfied(vals, cons)
        if ns == len(cons):
            n_sol += 1
        if ns > best_nsat:
            best_nsat = ns
            best_values = vals
    return (best_nsat == len(cons)), best_values, best_nsat, n_sol


def greedy_solves(inst):
    """No-guess, single-pass, NO-revision greedy over ALL orders (binding_by_relaxation.py:241-265).  A
    FUNCTIONAL constraint (EQ/SH) with one determined endpoint WRITES the other; a DISJ (ambiguous) or a
    both-undetermined constraint CANNOT write (no guess) -> skipped.  A core reachable only through DISJ /
    free cycles defeats EVERY order — that is where genuine jointness (g>0) lives."""
    cons = inst["cons"]
    free = set(inst["free"])
    for order in itertools.permutations(range(len(cons))):
        values = dict(inst["clamp"])
        determined = set(inst["clamp"].keys())
        progressed = True
        while progressed:                                       # waves until no functional edge resolves
            progressed = False
            for ci in order:
                i, j, kind, params = cons[ci]
                if kind == "DJ":
                    continue                                    # ambiguous -> no-guess skip
                delta = 0 if kind == "EQ" else params[0]
                if i in determined and j not in determined:
                    values[j] = (values[i] - delta) % M_VALUES; determined.add(j); progressed = True
                elif j in determined and i not in determined:
                    values[i] = (values[j] + delta) % M_VALUES; determined.add(i); progressed = True
        if free.issubset(determined) and joint_satisfaction(values, cons):
            return True
    return False


def genuinely_joint_fraction(instances):
    """g (binding_by_relaxation.py:296-308) = P[GLOBAL-MIN solves AND no GREEDY order does].  The §1.3 gate
    certificate that the task is genuinely joint (not secretly sequentially solvable)."""
    n = 0
    joint = 0
    for inst in instances:
        sat, _, _, _ = global_min_oracle(inst)
        if not sat:
            continue
        n += 1
        if not greedy_solves(inst):
            joint += 1
    return (joint / n) if n else 0.0, n


def uniqueness_report(instances):
    nsol = []
    for inst in instances:
        sat, _, _, ns = global_min_oracle(inst)
        if sat:
            nsol.append(ns)
    return {"frac_unique": float(np.mean([1.0 if s == 1 else 0.0 for s in nsol])) if nsol else 0.0,
            "max_n_sol": int(max(nsol)) if nsol else 0}


# ---- torus geometry + band site map (binding_by_relaxation.py:372-394) ----
def _torus_neighbors(L):
    """4-nearest-neighbour torus edge list (self-contained em.lattice_neighbors analog)."""
    PI, PJ = [], []
    for r in range(L):
        for c in range(L):
            s = r * L + c
            PI.append(s); PJ.append(((r + 1) % L) * L + c)
            PI.append(s); PJ.append(r * L + (c + 1) % L)
    return np.array(PI, dtype=int), np.array(PJ, dtype=int)


def site_map_for(var_names, L):
    assert len(var_names) <= L and B_BAND <= L
    smap = {}
    for k, name in enumerate(var_names):
        smap[name] = np.array([(k % L) * L + (cc % L) for cc in range(B_BAND)], dtype=int)
    return smap


def medium_bonds(L, K_int, seed):
    """K_base: HETEROGENEOUS ferromagnetic 2D-XY torus medium at op-point K_int (per-edge weight
    K_int*(1+hetero*|N(0,1)|)); deterministic per seed.  Returns (bi, bj, wmag, dphase)."""
    PI, PJ = _torus_neighbors(L)
    rng = np.random.default_rng(seed + 313)
    w = K_int * (1.0 + MEDIUM_HETERO * np.abs(rng.normal(0.0, 1.0, len(PI))))
    dph = np.zeros(len(PI))
    return PI, PJ, w, dph


def shuffle_medium_bonds(bonds, seed):
    """N2: degree+weight-preserving SHUFFLE of K_base — permute the weight MULTISET across the FIXED torus
    edge set (topology + degree + weight multiset exact; learned PLACEMENT destroyed)."""
    bi, bj, w, dph = bonds
    perm = np.random.default_rng(seed + 7171).permutation(len(w))
    return bi, bj, w[perm].copy(), dph


def random_reservoir_bonds(L, rho, seed):
    """N3: GENERIC random reservoir couplings on the torus edge set (matched connectivity/degree), random
    signed weights scaled to spectral radius rho, and NO constraint bonds (routing_check.py:294 idiom).
    A generic random feature map of the drive — no constraint energy landscape."""
    bi, bj = _torus_neighbors(L)
    rng = np.random.default_rng(seed + 2718)
    w = rng.normal(0.0, 1.0, len(bi))
    n_tot = L * L
    W = np.zeros((n_tot, n_tot))
    W[bi, bj] = w; W[bj, bi] = w
    ev = np.linalg.eigvalsh(W)
    sr = float(np.max(np.abs(ev))) + 1e-12
    w = w * (rho / sr)
    return bi, bj, w, np.zeros(len(bi))


def constraint_subbonds(inst, smap):
    """Expand constraints to twisted-XY sub-bonds ON TOP of the medium.  A functional EQ/SH bond -> ONE
    sub-bond at its offset.  A DISJ bond -> a DOUBLE-WELL (both offsets), flagged so settle applies the
    softmax force.  Returns (bi, bj, wmag, dphase, disj_group) with disj_group grouping the two wells of a
    DISJ so the settle can share a softmax over them; -1 = an ordinary single-well bond."""
    bi, bj, wmag, dph, grp = [], [], [], [], []
    g = 0
    for (i, j, kind, params) in inst["cons"]:
        si, sj = smap[i], smap[j]
        if kind == "DJ":
            for off in (params[0], params[1]):                 # BOTH wells share group id g (softmax over them)
                dp = 2.0 * np.pi * (off % M_VALUES) / M_VALUES
                for m in range(B_BAND):
                    bi.append(int(si[m])); bj.append(int(sj[m])); wmag.append(K_CONS); dph.append(dp); grp.append(g)
            g += 1                                              # increment AFTER emitting both wells of this DISJ
        else:
            off = 0 if kind == "EQ" else params[0]
            dp = 2.0 * np.pi * (off % M_VALUES) / M_VALUES
            for m in range(B_BAND):
                bi.append(int(si[m])); bj.append(int(sj[m])); wmag.append(K_CONS); dph.append(dp); grp.append(-1)
    return (np.array(bi, dtype=int), np.array(bj, dtype=int), np.array(wmag, dtype=float),
            np.array(dph, dtype=float), np.array(grp, dtype=int))


def settle_csp(theta0, med, sub_bonds, n_tot, clamp_idx, n_steps):
    """ONE joint relaxation on H = -sum w cos(theta_i-theta_j-dph) over the medium + functional constraint
    bonds, PLUS a softmax double-well for each DISJ group (two wells at its two offsets).  Clamp = zeroed
    gradient.  MIRRORS binding_by_relaxation.py:431-450 (settle_offset) generalized to DISJ.  Grad of the
    DISJ energy E=-w/beta*log(sum_k exp(beta cos(Delta-phi_k))): dE/dDelta = w*sum_k sigma_k sin(Delta-phi_k),
    sigma=softmax(beta cos)."""
    mbi, mbj, mw, mdph = med
    sbi, sbj, sw, sdph, sgrp = sub_bonds
    # Lipschitz over all single-well contributions (medium + functional + DISJ wells, conservative)
    row = np.zeros(n_tot)
    np.add.at(row, mbi, np.abs(mw)); np.add.at(row, mbj, np.abs(mw))
    if len(sbi):
        np.add.at(row, sbi, np.abs(sw)); np.add.at(row, sbj, np.abs(sw))
    step = 0.9 / (2.0 * float(row.max()) + 1e-9)
    # split functional (grp==-1) from DISJ (grp>=0)
    fmask = (sgrp < 0) if len(sgrp) else np.zeros(0, dtype=bool)
    fbi, fbj, fw, fdph = (sbi[fmask], sbj[fmask], sw[fmask], sdph[fmask]) if len(sbi) else (sbi, sbj, sw, sdph)
    dmask = ~fmask if len(sgrp) else np.zeros(0, dtype=bool)
    dbi, dbj, dw, ddph, dgrp = (sbi[dmask], sbj[dmask], sw[dmask], sdph[dmask], sgrp[dmask]) if len(sbi) else (sbi, sbj, sw, sdph, sgrp)
    theta = theta0.copy()
    for _ in range(n_steps):
        g = np.zeros(n_tot)
        # medium + functional single-well bonds (vectorized)
        d = theta[mbi] - theta[mbj] - mdph
        s = mw * np.sin(d); np.add.at(g, mbi, s); np.add.at(g, mbj, -s)
        if len(fbi):
            d = theta[fbi] - theta[fbj] - fdph
            s = fw * np.sin(d); np.add.at(g, fbi, s); np.add.at(g, fbj, -s)
        # DISJ softmax double-wells: per group, softmax over its two wells (they share the same (i,j))
        if len(dbi):
            for gid in np.unique(dgrp):
                sel = np.where(dgrp == gid)[0]                  # n_wells*B_BAND entries (wells share the (i,j) sites)
                offs = ddph[sel]
                dloc = theta[dbi[sel]] - theta[dbj[sel]] - offs
                c = np.cos(dloc)
                uoff = np.unique(offs)                          # the distinct wells (1 or 2 in practice)
                masks = [offs == uo for uo in uoff]            # each well's B_BAND entries, in site order
                Cw = np.stack([c[mk] for mk in masks])         # (n_wells, B_BAND)
                Z = np.exp(DISJ_BETA * (Cw - Cw.max(0, keepdims=True)))
                SIG = Z / Z.sum(0, keepdims=True)              # softmax over wells, per site
                for wi, mk in enumerate(masks):
                    s = dw[sel][mk] * SIG[wi] * np.sin(dloc[mk])
                    np.add.at(g, dbi[sel][mk], s); np.add.at(g, dbj[sel][mk], -s)
        g[clamp_idx] = 0.0
        theta = theta - step * g
    return theta


def _init_theta_csp(inst, L, smap, trial_seed):
    n_tot = L * L
    rng = np.random.default_rng(trial_seed)
    theta = rng.uniform(-np.pi, np.pi, size=n_tot)
    clamp_idx = []
    for name, v in inst["clamp"].items():
        sites = smap[name]
        theta[sites] = codeword(v)
        clamp_idx.extend(list(int(s) for s in sites))
    return theta, np.array(sorted(set(clamp_idx)), dtype=int)


# ---- graph family generators (deterministic; §1.2 G0 factorized, G2 disjunctive joint core) ----
def gen_G0(rng, L):
    """FACTORIZED control (§1.2 G0): two disjoint EQUAL edges — greedy solves, g=0, jointness VACUOUS."""
    e1, e2 = int(rng.integers(M_VALUES)), int(rng.integers(M_VALUES))
    return {"vars": ["E1", "X1", "E2", "X2"], "clamp": {"E1": e1, "E2": e2}, "free": ["X1", "X2"],
            "cons": [("X1", "E1", "EQ", ()), ("X2", "E2", "EQ", ())], "family": "G0"}


def _pick_G2(rng, satisfiable=True):
    """Sample the genuinely-joint disjunctive core over (E clamp; free P, R):
       DISJ(P,E,{a1,a2}) : P in {(e+a1)%M, (e+a2)%M}
       DISJ(R,E,{b1,b2}) : R in {(e+b1)%M, (e+b2)%M}
       SHIFT(P,R,c)      : (P-R)%M == c
    Constructed so EXACTLY ONE (P,R) combo satisfies all (UNIQUE, n_sol=1, genuinely joint, greedy-unsolvable).
    satisfiable=False -> pick c so NO combo works (individually satisfiable, JOINTLY unsatisfiable: the §4 null)."""
    for _ in range(2000):
        e = int(rng.integers(M_VALUES))
        a1 = int(rng.integers(M_VALUES)); a2 = int(rng.integers(M_VALUES))
        b1 = int(rng.integers(M_VALUES)); b2 = int(rng.integers(M_VALUES))
        if a1 == a2 or b1 == b2:
            continue
        combos = [(a1, b1), (a1, b2), (a2, b1), (a2, b2)]
        diffs = [(a - b) % M_VALUES for (a, b) in combos]      # candidate (P-R)%M values
        if satisfiable:
            # need a c hit by EXACTLY one combo
            for c in range(M_VALUES):
                if diffs.count(c) == 1:
                    return dict(e=e, a1=a1, a2=a2, b1=b1, b2=b2, c=c)
        else:
            for c in range(M_VALUES):
                if diffs.count(c) == 0:
                    return dict(e=e, a1=a1, a2=a2, b1=b1, b2=b2, c=c)
    return None


def gen_G2(rng, L, satisfiable=True):
    p = _pick_G2(rng, satisfiable)
    return {"vars": ["E", "P", "R"], "clamp": {"E": p["e"]}, "free": ["P", "R"],
            "cons": [("P", "E", "DJ", (p["a1"], p["a2"])),
                     ("R", "E", "DJ", (p["b1"], p["b2"])),
                     ("P", "R", "SH", (p["c"],))],
            "family": "G2" if satisfiable else "G2_unsat"}


FAMILY_GEN = {"G0": gen_G0, "G2": gen_G2}
FAMILY_SEED_OFFSET = {"G0": 0, "G2": 2000, "G2_unsat": 4000}   # DETERMINISTIC (never hash(); frozen)


def make_instances(family, n, seed, L, satisfiable=True):
    """Deterministic per-family instance stream (frozen; NEVER hash() on a str)."""
    key = family if satisfiable else "G2_unsat"
    rng = np.random.default_rng(int(seed) + FAMILY_SEED_OFFSET[key])
    if family == "G0":
        return [gen_G0(rng, L) for _ in range(n)]
    return [gen_G2(rng, L, satisfiable) for _ in range(n)]


def analytic_chance(inst):
    return float(M_VALUES) ** (-len(inst["free"]))


def oracle_labels(inst):
    """The UNIQUE global-min free-slot values (the mouth's training targets)."""
    sat, vals, _, nsol = global_min_oracle(inst)
    return sat, vals, nsol


N_RESTART = 3                      # physics basin restarts for settle arms (best-of by PHYSICAL energy; §3.4)


def _empty_subbonds():
    return (np.array([], dtype=int), np.array([], dtype=int), np.array([]), np.array([]), np.array([], dtype=int))


def csp_energy(theta, med, sub_bonds):
    """Physical energy H = -sum w cos(theta_i-theta_j-dph) (medium + functional) - sum_DISJ (w/beta) logsumexp
    over its wells.  Used ONLY to RANK basin restarts (physics-based selection; no oracle labels)."""
    mbi, mbj, mw, mdph = med
    e = -float(np.sum(mw * np.cos(theta[mbi] - theta[mbj] - mdph)))
    sbi, sbj, sw, sdph, sgrp = sub_bonds
    if len(sbi):
        fmask = sgrp < 0
        if fmask.any():
            e += -float(np.sum(sw[fmask] * np.cos(theta[sbi[fmask]] - theta[sbj[fmask]] - sdph[fmask])))
        for gid in np.unique(sgrp[sgrp >= 0]):
            sel = np.where(sgrp == gid)[0]
            offs = sdph[sel]
            c = np.cos(theta[sbi[sel]] - theta[sbj[sel]] - offs)
            Cw = np.stack([c[offs == uo] for uo in np.unique(offs)])       # (n_wells, B_BAND)
            mx = Cw.max(0)
            lse = mx + (1.0 / DISJ_BETA) * np.log(np.sum(np.exp(DISJ_BETA * (Cw - mx)), axis=0))
            e += -float(K_CONS * np.sum(lse))
    return e


# ---- ARMS (headroom): each produces the FREE-SLOT band phases the identical mouth reads ----
def arm_free_theta(inst, L, smap, n_settle, trial_seed, arm, K_int, medium_seed, rho=1.0, n_restart=N_RESTART):
    """Run the arm's PROCESS and return theta over all torus sites; the mouth reads theta[free bands].
      N0 'arch'      settle on heterogeneous K_base(K_int) (+) K_task; best-of-N_RESTART by PHYSICAL energy.
      N1 'nosettle'  NO settle: free bands stay at random init (raw drive; no propagation).
      N2 'shuffle'   settle on degree+weight-SHUFFLED K_base (+) K_task (UNCHANGED).
      N3 'reservoir' settle on a GENERIC random reservoir (spectral radius rho), NO constraint bonds."""
    n_tot = L * L
    if arm == "nosettle":
        theta0, _ = _init_theta_csp(inst, L, smap, trial_seed)
        return theta0                                           # raw drive: free bands = init (no propagation)
    if arm == "reservoir":
        med = random_reservoir_bonds(L, rho, medium_seed)
        sub = _empty_subbonds()                                 # NO constraint bonds
    else:
        med = medium_bonds(L, K_int, medium_seed)
        if arm == "shuffle":
            med = shuffle_medium_bonds(med, medium_seed)
        sub = constraint_subbonds(inst, smap)
    best, bestE = None, np.inf
    for r in range(n_restart):
        theta0, clamp_idx = _init_theta_csp(inst, L, smap, trial_seed * 13 + r)
        th = settle_csp(theta0, med, sub, n_tot, clamp_idx, n_settle)
        E = csp_energy(th, med, sub)
        if E < bestE:
            bestE, best = E, th
    return best


def csp_mouth_dof():
    return mouth_dof(B_BAND, M_VALUES)                          # (2*B_BAND+1)*M — the headroom mouth DOF


# ---- feature builders (each yields per-free-band [cos,sin] features + oracle labels + per-instance grouping) ----
def _pack(feats, labels, inst_id, slot_name, kept):
    return (np.array(feats) if feats else np.zeros((0, 2 * B_BAND)),
            np.array(labels, dtype=int), np.array(inst_id, dtype=int), slot_name, kept)


def feats_from_arm(instances, L, smap, n_settle, trial_seed0, arm, K_int, medium_seed, rho=1.0, keep_unsat=False):
    """REAL feature builder: run the arm, read the free-slot bands.  Labels = ORACLE solution.  Default skips
    unsat instances (no training label); keep_unsat=True keeps them with a dummy label 0 for TEST-only J
    SCORING (labels are unused at test — an unsat instance is joint-unsatisfiable by construction => J=0)."""
    feats, labels, inst_id, slot_name, kept = [], [], [], [], []
    for t, inst in enumerate(instances):
        sat, vals, _ = oracle_labels(inst)
        if not sat and not keep_unsat:
            continue
        theta = arm_free_theta(inst, L, smap, n_settle, trial_seed0 + t, arm, K_int, medium_seed, rho)
        for name in inst["free"]:
            feats.append(feat_phase(theta[smap[name]])); labels.append(vals[name] if sat else 0)
            inst_id.append(len(kept)); slot_name.append(name)
        kept.append(inst)
    return _pack(feats, labels, inst_id, slot_name, kept)


def feats_planted(instances, signal, noise, seed):
    """PLANTED feature builder (pre-cert RULER guard, decoupled from the substrate — end_to_end.py:432-444
    analog).  signal=True: band = codeword(oracle value) + jitter (carries the solution, generalizes across
    held-out constraint combinations via the fixed codebook).  signal=False: band = random phases (no
    solution info -> the null the ruler must REJECT)."""
    rng = np.random.default_rng(seed + 909)
    feats, labels, inst_id, slot_name, kept = [], [], [], [], []
    for inst in instances:
        sat, vals, _ = oracle_labels(inst)
        if not sat:
            continue
        for name in inst["free"]:
            band = wrap(codeword(vals[name]) + rng.normal(0, noise, B_BAND)) if signal \
                else rng.uniform(-np.pi, np.pi, B_BAND)
            feats.append(feat_phase(band)); labels.append(vals[name])
            inst_id.append(len(kept)); slot_name.append(name)
        kept.append(inst)
    return _pack(feats, labels, inst_id, slot_name, kept)


def _score_J(Ftr, ytr, Fte, iid_te, slot_te, kept_te, seed, beta, ep_epochs, ep_lr):
    """Train the IDENTICAL mouth on TRAIN band features (oracle labels), decode HELD-OUT free slots THROUGH
    the mouth, return J = P[joint-satisfied] over held-out instances (works for sat OR unsat test instances —
    an unsat instance can never be jointly satisfied, so it contributes 0 by construction)."""
    if len(Ftr) < M_VALUES + 1 or len(kept_te) == 0:
        return float("nan")
    Xs, mu, sd = _standardize(Ftr)
    wc, ws, b = train_mouth_ep(Xs, ytr, M_VALUES, beta, ep_epochs, ep_lr, seed=seed)
    pred = mouth_predict(Fte, (wc, ws, b, mu, sd), M_VALUES) if len(Fte) else np.array([], dtype=int)
    hits = 0
    for k, inst in enumerate(kept_te):
        vals = dict(inst["clamp"])
        for idx in np.where(iid_te == k)[0]:
            vals[slot_te[idx]] = int(pred[idx])
        if joint_satisfaction(vals, inst["cons"]):
            hits += 1
    return hits / len(kept_te)


def score_headroom_arm(instances_tr, instances_te, L, smap, n_settle, seed, arm, K_int, medium_seed,
                       beta, ep_epochs, ep_lr, rho=1.0):
    """J for one ARM: train the mouth on TRAIN-arm band features, score joint-satisfaction on HELD-OUT."""
    Ftr, ytr, _, _, _ = feats_from_arm(instances_tr, L, smap, n_settle, 730000 + seed * 100000,
                                       arm, K_int, medium_seed, rho)
    Fte, _, iid, slot, kept = feats_from_arm(instances_te, L, smap, n_settle, 830000 + seed * 100000,
                                             arm, K_int, medium_seed, rho)
    J = _score_J(Ftr, ytr, Fte, iid, slot, kept, seed, beta, ep_epochs, ep_lr)
    return {"J": J, "mouth_dof": csp_mouth_dof(), "feat_dim": 2 * B_BAND, "n_te": len(kept)}


def shuffled_scaffold_floor(instances, L, seed, beta, ep_epochs, ep_lr):
    """Empirical J floor (planted): SHUFFLE the constraint offsets (structure destroyed) and plant the
    SHUFFLED solution into the bands; J measures how often random structure is jointly hit (binding_by_
    relaxation.py:538-553 analog).  A planted-random surface bound for the REJECT gate."""
    rng = np.random.default_rng(seed * 7919 + 1)
    shuffled = []
    for inst in instances:
        cons = []
        for (i, j, kind, params) in inst["cons"]:
            if kind == "SH":
                cons.append((i, j, "SH", (int(rng.integers(M_VALUES)),)))
            elif kind == "DJ":
                cons.append((i, j, "DJ", (int(rng.integers(M_VALUES)), int(rng.integers(M_VALUES)))))
            else:
                cons.append((i, j, kind, params))
        shuffled.append({**inst, "cons": cons, "family": inst["family"] + "_shuf"})
    half = max(2, len(shuffled) // 2)
    Ftr, ytr, _, _, _ = feats_planted(shuffled[:half], signal=False, noise=0.0, seed=seed)
    Fte, _, iid, slot, kept = feats_planted(shuffled[half:], signal=False, noise=0.0, seed=seed + 1)
    return _score_J(Ftr, ytr, Fte, iid, slot, kept, seed, beta, ep_epochs, ep_lr)


# #####################################################################################################
# ##########################  MATCHED-CAPACITY ASSERT (numeric param counts)  #########################
# #####################################################################################################
def assert_matched_capacity_common(cfg, per_arm):
    """Every COMMON arm's mouth carries IDENTICAL DOF (2*N_R+1)*C and reads a 2*N_R feature (end_to_end.py:503-514)."""
    assert cfg["N_C"] == cfg["N_R"], f"MATCHED-CAPACITY: N_C({cfg['N_C']}) != N_R({cfg['N_R']})"
    ref = mouth_dof(cfg["N_R"], cfg["C"])
    bad = {a: d for a, d in {k: v["mouth_dof"] for k, v in per_arm.items()}.items() if d != ref}
    assert not bad, f"MATCHED-CAPACITY VIOLATION (common): mouth DOF {bad} != ref {ref}"
    dims = {k: v["feat_dim"] for k, v in per_arm.items()}
    assert all(v == 2 * cfg["N_R"] for v in dims.values()), f"feat-dim mismatch (common): {dims}"
    return {"mouth_dof_ref": ref, "feat_dim": 2 * cfg["N_R"], "per_arm_dof": {k: v["mouth_dof"] for k, v in per_arm.items()}}


def assert_matched_capacity_headroom(per_arm):
    """Every HEADROOM arm's mouth carries IDENTICAL DOF (2*B_BAND+1)*M and reads a 2*B_BAND feature."""
    ref = csp_mouth_dof()
    bad = {a: d for a, d in {k: v["mouth_dof"] for k, v in per_arm.items()}.items() if d != ref}
    assert not bad, f"MATCHED-CAPACITY VIOLATION (headroom): mouth DOF {bad} != ref {ref}"
    dims = {k: v["feat_dim"] for k, v in per_arm.items()}
    assert all(v == 2 * B_BAND for v in dims.values()), f"feat-dim mismatch (headroom): {dims}"
    return {"mouth_dof_ref": ref, "feat_dim": 2 * B_BAND, "per_arm_dof": {k: v["mouth_dof"] for k, v in per_arm.items()}}


# #####################################################################################################
# ################  §4 ANTI-PPL METRIC PRE-CERT — two-sided, HARD-GATED FIRST, VERDICT SCALE  #########
# #####################################################################################################
def precert_common(C, n_syn, N_R, beta, ep_epochs, ep_lr, seed=0):
    """COMMON rulers two-sided (reproduced from end_to_end.py:425-467): plant a per-concept ring signal that
    GENERALIZES across held-out synonyms + a per-token-private null; EP-mouth decode + eigvec_recovery; plus
    the EP gradcheck (closed==FD; constant->0)."""
    rng = np.random.default_rng(seed)
    n_syn = max(n_syn, 12); n_ctx = 4
    cmean = rng.uniform(-np.pi, np.pi, (C, N_R))
    Xp, yp, gp, Xn, yn, gn = [], [], [], [], [], []
    tid = 0
    for c in range(C):
        for _ in range(n_syn):
            syn_jit = rng.normal(0, 0.15, N_R)
            priv = rng.uniform(-np.pi, np.pi, N_R)
            for _ in range(n_ctx):
                noise = rng.normal(0, 0.5, N_R)
                Xp.append(feat_phase(wrap(cmean[c] + syn_jit + noise))); yp.append(c); gp.append(tid)
                Xn.append(feat_phase(wrap(priv + noise)));               yn.append(c); gn.append(tid)
            tid += 1
    Xp, yp, gp = np.array(Xp), np.array(yp), np.array(gp)
    Xn, yn, gn = np.array(Xn), np.array(yn), np.array(gn)
    toks_stub = {c: [(t, None) for t in range(c * n_syn, (c + 1) * n_syn)] for c in range(C)}
    tr, te = split_syn(toks_stub, 0.5, seed)
    trp = np.isin(gp, list(tr)); tep = np.isin(gp, list(te))
    trn = np.isin(gn, list(tr)); ten = np.isin(gn, list(te))
    chance = 1.0 / C
    pos_decode, _ = ep_mouth_heldout_acc(Xp[trp], yp[trp], Xp[tep], yp[tep], C, beta, ep_epochs, ep_lr, seed=seed)
    nul_decode, _ = ep_mouth_heldout_acc(Xn[trn], yn[trn], Xn[ten], yn[ten], C, beta, ep_epochs, ep_lr, seed=seed)
    pos_recov = eigvec_recovery_acc(Xp[tep], yp[tep], C)
    nul_recov = eigvec_recovery_acc(Xn[ten], yn[ten], C)
    gc = gradcheck_mouth(Xp[tep][: min(len(Xp[tep]), 40)], yp[tep][: min(len(yp[tep]), 40)], C, beta, seed=seed)
    detect = (pos_decode >= chance + PRECERT_DECODE_MARGIN) and (pos_recov >= PRECERT_RECOV_ADJ)
    reject = (abs(nul_decode - chance) < MARGIN_CHANCE) and (nul_recov < PRECERT_NULL_RECOV_ADJ)
    return {"chance": chance, "planted_decode": pos_decode, "planted_recovery": pos_recov,
            "null_decode": nul_decode, "null_recovery": nul_recov, "gradcheck": gc,
            "detect_ok": bool(detect), "reject_ok": bool(reject), "pass": bool(detect and reject and gc["pass"])}


def precert_headroom(L, n_inst, n_settle, beta, ep_epochs, ep_lr, seed=0):
    """HEADROOM ruler two-sided + the §1.3 HEADROOM GATES.
      DETECT (ruler): a genuinely-joint G2 CSP whose bands CARRY the solution (planted codewords, generalizing
             across held-out constraint combinations via the fixed codebook) -> mouth J >= chance + margin.
      REJECT (ruler): the SAME structure with RANDOM bands (no solution info) -> J at the shuffled floor; AND
             a structurally jointly-UNSATISFIABLE null scored through the mouth -> J ~ 0 (corroboration).
      GATE g:        g >= GENUINELY_JOINT_FRAC_MIN on real G2 instances (task genuinely joint; else VOID).
      GATE headroom: J_oracle - J(N1 no-settle) >= HEADROOM_MIN (raw drive leaves headroom; else VOID — the
                     RAW-HEADROOM guard the CLASSIFICATION task FAILED).  Rulers are certified on PLANTED
                     surfaces (decoupled from substrate quality); the substrate's real J is the verdict's job."""
    smap = site_map_for(["E", "P", "R"], L)
    half = max(2, n_inst // 2)
    # --- genuinely-joint certificate g (real oracle on real instances) ---
    g_inst = make_instances("G2", n_inst, seed=seed, L=L, satisfiable=True)
    g_frac, n_g = genuinely_joint_fraction(g_inst)
    uq = uniqueness_report(g_inst)
    g0_inst = make_instances("G0", n_inst, seed=seed, L=L)
    g0_frac, _ = genuinely_joint_fraction(g0_inst)              # must be ~0 (factorized control)
    chance = float(np.mean([analytic_chance(i) for i in g_inst]))
    # --- DETECT: the J RULER on a solution-carrying (planted) surface ---
    Ftr, ytr, _, _, _ = feats_planted(g_inst[:half], signal=True, noise=0.20, seed=seed)
    Fte, _, iid, slot, kept = feats_planted(g_inst[half:], signal=True, noise=0.20, seed=seed + 1)
    detect_J = _score_J(Ftr, ytr, Fte, iid, slot, kept, seed, beta, ep_epochs, ep_lr)
    # --- REJECT (ruler two-sidedness): random-band surface + shuffled floor ---
    Rtr, rytr, _, _, _ = feats_planted(g_inst[:half], signal=False, noise=0.0, seed=seed + 5)
    Rte, _, riid, rslot, rkept = feats_planted(g_inst[half:], signal=False, noise=0.0, seed=seed + 6)
    reject_J_rand = _score_J(Rtr, rytr, Rte, riid, rslot, rkept, seed, beta, ep_epochs, ep_lr)
    floor = shuffled_scaffold_floor(g_inst, L, seed, beta, ep_epochs, ep_lr)
    # --- REJECT corroboration: a jointly-UNSATISFIABLE null scored through the mouth (J must be ~0) ---
    unsat = make_instances("G2", n_inst, seed=seed, L=L, satisfiable=False)
    Utr, uytr, _, _, _ = feats_planted(g_inst[:half], signal=True, noise=0.20, seed=seed)     # mouth learns codebook
    Ute, _, uiid, uslot, ukept = feats_from_arm(unsat[half:], L, smap, n_settle, 990000 + seed * 100000,
                                                "arch", K_CRIT, seed, keep_unsat=True)          # unsat -> J=0
    reject_J_unsat = _score_J(Utr, uytr, Ute, uiid, uslot, ukept, seed, beta, ep_epochs, ep_lr)
    # --- HEADROOM gate: J(N1 no-settle) on the genuinely-joint surface (must leave headroom) ---
    n1 = score_headroom_arm(g_inst[:half], g_inst[half:], L, smap, n_settle, seed, "nosettle",
                            K_CRIT, seed, beta, ep_epochs, ep_lr)
    J_oracle = 1.0                                              # every scored instance is satisfiable by construction
    g_ok = g_frac >= GENUINELY_JOINT_FRAC_MIN
    headroom_ok = (J_oracle - n1["J"]) >= HEADROOM_MIN
    detect_ok = detect_J >= chance + PRECERT_J_MARGIN
    reject_ok = (reject_J_rand <= floor + PRECERT_NULL_J_TOL) and (reject_J_unsat <= chance + PRECERT_NULL_J_TOL)
    return {"g_frac": g_frac, "g0_frac": g0_frac, "n_genuine": n_g, "frac_unique": uq["frac_unique"],
            "max_n_sol": uq["max_n_sol"], "chance": chance,
            "detect_J": detect_J, "reject_J_random": reject_J_rand, "reject_J_unsat": reject_J_unsat,
            "shuffled_floor_J": floor, "J_no_settle_N1": n1["J"], "J_oracle": J_oracle,
            "g_ok": bool(g_ok), "headroom_ok": bool(headroom_ok),
            "detect_ok": bool(detect_ok), "reject_ok": bool(reject_ok),
            "pass": bool(g_ok and headroom_ok and detect_ok and reject_ok)}


def precert_passive_kernel(cfg, seed=0):
    """The §4 guard: certify BOTH rulers two-sidedly on BOTH tasks, the EP gradient, AND the headroom gates.
    A FAIL aborts to VOID before any arm is scored (w2_intervention.py:385-419,575-594 idiom)."""
    common = precert_common(cfg["C"], cfg["n_syn"], cfg["N_R"], cfg["beta"], cfg["ep_epochs"], cfg["ep_lr"], seed)
    headroom = precert_headroom(cfg["L"], cfg["precert_n_inst"], cfg["n_settle"], cfg["beta"],
                                cfg["ep_epochs"], cfg["ep_lr"], seed)
    ok = common["pass"] and headroom["pass"]
    return {"common": common, "headroom": headroom, "pass": bool(ok)}


# #####################################################################################################
# ###################  §5 FROZEN ADJUDICATOR — two axes, DAMAGING tokens checked FIRST  ###############
# #####################################################################################################
def adjudicate_headroom(J0, J1, J2, J3, chance, g, J_oracle, pre_cert):
    """The frozen §5.1 decision on the HEADROOM (decisive) task.  Precedence checks the DAMAGING tokens
    FIRST (void -> settle_inert -> physics_decor -> lattice_works), margins one-sided against N0, nulls win
    ties.  Returns (physics_token, learning_token_or_None, flags)."""
    void = ((not pre_cert) or (g < GENUINELY_JOINT_FRAC_MIN) or ((J_oracle - J1) < HEADROOM_MIN)
            or (J0 < chance + FLOOR_MARGIN))
    if void:
        phys = "VOID"
    elif J0 <= J1 + SETTLE_MARGIN:                              # ties/loses the no-settle raw drive
        phys = "SETTLE-IS-INERT"
    elif J0 < J3 + PHYS_MARGIN:                                 # beats no-settle but ties the generic reservoir
        phys = "PHYSICS-DECORATIVE"
    else:                                                       # beats no-settle AND the generic reservoir
        phys = "LATTICE-DOES-WORK"
    learn = None
    if phys in ("PHYSICS-DECORATIVE", "LATTICE-DOES-WORK"):
        learn = "PASSIVE-KERNEL" if (J0 < J2 + EP_MARGIN) else "EP-LEARNING-MATTERS"
    flags = {"void": bool(void), "J0": J0, "J1": J1, "J2": J2, "J3": J3, "chance": chance, "g": g,
             "J_oracle": J_oracle, "pre_cert": bool(pre_cert),
             "settle_gap": J0 - J1, "phys_gap": J0 - J3, "ep_gap": J0 - J2, "floor_gap": J0 - chance}
    return phys, learn, flags


def synthetic_token_battery():
    """Fire the frozen adjudicator on PLANTED (J0,J1,J2,J3,chance,g,J_oracle,pre_cert) tuples that each must
    trigger exactly the named token.  ALL SIX tokens (4 physics + 2 learning) must be reachable, and the
    THREE DAMAGING tokens (SETTLE-IS-INERT, PHYSICS-DECORATIVE, PASSIVE-KERNEL) must fire on a PLAUSIBLE
    synthetic (§5.3).  chance=0.04 (M^-2), FLOOR_MARGIN=0.15 so J0>=0.19 clears the floor."""
    cases = {
        # LATTICE-DOES-WORK + EP-LEARNING-MATTERS: settle solves what no-settle/reservoir can't; learned medium matters
        "LATTICE-DOES-WORK|EP-LEARNING-MATTERS": dict(
            J0=0.70, J1=0.06, J2=0.30, J3=0.10, chance=0.04, g=1.0, J_oracle=1.0, pre_cert=True,
            want=("LATTICE-DOES-WORK", "EP-LEARNING-MATTERS")),
        # LATTICE-DOES-WORK + PASSIVE-KERNEL (DAMAGING learning): substrate computes, but a matched-degree
        # random medium carrying the SAME constraints does as well -> the LEARNED placement is decorative.
        "LATTICE-DOES-WORK|PASSIVE-KERNEL": dict(
            J0=0.68, J1=0.06, J2=0.64, J3=0.10, chance=0.04, g=1.0, J_oracle=1.0, pre_cert=True,
            want=("LATTICE-DOES-WORK", "PASSIVE-KERNEL")),
        # SETTLE-IS-INERT (DAMAGING physics): on a task with headroom, the settle ties the raw drive that
        # already leaked partial constraint structure -> the lattice contributes nothing.
        "SETTLE-IS-INERT": dict(
            J0=0.30, J1=0.29, J2=0.29, J3=0.28, chance=0.04, g=1.0, J_oracle=0.80, pre_cert=True,
            want=("SETTLE-IS-INERT", None)),
        # PHYSICS-DECORATIVE (DAMAGING physics): N0 beats no-settle but a SWEPT generic reservoir matches it
        # -> our specific coupled-oscillator physics buys nothing over generic random features.
        "PHYSICS-DECORATIVE|EP-LEARNING-MATTERS": dict(
            J0=0.50, J1=0.08, J2=0.20, J3=0.45, chance=0.04, g=1.0, J_oracle=1.0, pre_cert=True,
            want=("PHYSICS-DECORATIVE", "EP-LEARNING-MATTERS")),
        # VOID via broken RAW-HEADROOM gate (the HEADROOM ASSERT — exactly what the CLASSIFICATION task fails):
        # the raw drive already solves the task, so it cannot discriminate.
        "VOID|headroom": dict(
            J0=0.80, J1=0.78, J2=0.70, J3=0.10, chance=0.04, g=1.0, J_oracle=0.85, pre_cert=True,
            want=("VOID", None)),
        # VOID via not-genuinely-joint (g below the gate — a FACTORIZED task):
        "VOID|not-joint": dict(
            J0=0.80, J1=0.05, J2=0.20, J3=0.10, chance=0.04, g=0.0, J_oracle=1.0, pre_cert=True,
            want=("VOID", None)),
        # VOID via pre-cert failure:
        "VOID|precert": dict(
            J0=0.80, J1=0.05, J2=0.20, J3=0.10, chance=0.04, g=1.0, J_oracle=1.0, pre_cert=False,
            want=("VOID", None)),
        # VOID via nothing clearing the floor:
        "VOID|floor": dict(
            J0=0.10, J1=0.05, J2=0.06, J3=0.05, chance=0.04, g=1.0, J_oracle=1.0, pre_cert=True,
            want=("VOID", None)),
    }
    out = {}
    ok = True
    fired = set()
    for name, kw in cases.items():
        want = kw.pop("want")
        phys, learn, _ = adjudicate_headroom(**kw)
        match = (phys == want[0]) and (learn == want[1])
        out[name] = {"want": want, "got": (phys, learn), "match": bool(match)}
        ok = ok and match
        fired.add(phys)
        if learn:
            fired.add(learn)
    all_tokens = {"VOID", "SETTLE-IS-INERT", "PHYSICS-DECORATIVE", "LATTICE-DOES-WORK",
                  "PASSIVE-KERNEL", "EP-LEARNING-MATTERS"}
    damaging = {"SETTLE-IS-INERT", "PHYSICS-DECORATIVE", "PASSIVE-KERNEL"}
    all_reached = all_tokens.issubset(fired)
    damaging_reached = damaging.issubset(fired)
    return {"all_pass": bool(ok and all_reached and damaging_reached), "cases": out,
            "tokens_fired": sorted(fired), "all_six_reached": bool(all_reached),
            "three_damaging_reached": bool(damaging_reached)}


# #####################################################################################################
# ##################################  GATE (mirror mouth_lattice.py:1078-1082)  #######################
# #####################################################################################################
def prereg_committed():
    """Refuse the verdict unless the prereg is git-committed clean (w2_intervention.py:531-547 idiom)."""
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))    # foundation/ (the NESTED repo)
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
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# #####################################################################################################
# ##################################  DETERMINISM SELF-CHECK  #########################################
# #####################################################################################################
def determinism_selfcheck(cfg, seed=0):
    """Run a representative slice TWICE (same integer seed) and confirm bit-identical output — the code uses
    ONLY numpy default_rng + sorted() set->list conversions, so it is invariant to PYTHONHASHSEED (verified
    externally by re-running the smoke under two PYTHONHASHSEED values)."""
    def slice_signature(s):
        smap = site_map_for(["E", "P", "R"], cfg["L"])
        insts = make_instances("G2", 12, seed=s, L=cfg["L"], satisfiable=True)
        th = arm_free_theta(insts[0], cfg["L"], smap, 40, 730000, "arch", K_CRIT, s)
        g_frac, _ = genuinely_joint_fraction(insts)
        return (float(np.sum(np.cos(th))), float(np.sum(np.sin(th))), round(g_frac, 6))
    a = slice_signature(seed)
    b = slice_signature(seed)
    return {"run_a": a, "run_b": b, "identical": bool(a == b)}


# #####################################################################################################
# ##################################  RUNTIME PROJECTION  #############################################
# #####################################################################################################
def project_runtime(cfg):
    L = cfg["L"]
    smap = site_map_for(["E", "P", "R"], L)
    inst = make_instances("G2", 1, 1, L)[0]
    # warm + time one CSP settle (N0) and one common settle
    for _ in range(2):
        arm_free_theta(inst, L, smap, cfg["n_settle"], 1, "arch", K_CRIT, 1)
    t0 = time.time(); nb = 4
    for _ in range(nb):
        arm_free_theta(inst, L, smap, cfg["n_settle"], 1, "arch", K_CRIT, 1)
    sec_csp = (time.time() - t0) / nb
    sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], 0)
    K = sub.K(cfg["g_op"])
    th0 = wrap(np.zeros(sub.N))
    cl = np.zeros(cfg["N_C"] + cfg["N_D"])
    for _ in range(2):
        sub.settle(K, th0, cl, cfg["n_iter"])
    t0 = time.time()
    for _ in range(nb):
        sub.settle(K, th0, cl, cfg["n_iter"])
    sec_common = (time.time() - t0) / nb
    # headroom grid (the decisive G2 surface only, matching run_verdict): (N0,N1,N2 + N3 rho-sweep) x seeds
    # x (train+test instances) x settle; each settle is N_RESTART basin restarts (already in sec_csp).
    n_arms_eff = 3 + cfg["n_rho"]                              # N0,N1,N2 + N3 rho-sweep
    n_inst_total = cfg["n_inst"] * 2                           # train + test
    headroom_sec = len(cfg["seeds"]) * n_arms_eff * n_inst_total * sec_csp
    # common grid: 4 arms x seeds x (n_tokens=C*n_syn*n_ctx) settles (reported, not decisive)
    n_tok = cfg["C"] * cfg["n_syn"] * cfg["n_ctx"]
    common_sec = 4 * len(cfg["seeds"]) * n_tok * sec_common
    # pre-cert (verdict-scale metric guard) + oracles: bounded, add a coarse constant
    precert_sec = 60.0
    total = headroom_sec + common_sec + precert_sec
    return {"sec_csp_settle_1_with_restarts": sec_csp, "sec_common_settle_1": sec_common,
            "projected_headroom_sec": headroom_sec, "projected_common_sec": common_sec,
            "projected_precert_sec": precert_sec,
            "projected_total_sec": total, "projected_total_hours": total / 3600.0,
            "note": "headroom = (N0,N1,N2,N3xrho) x |seeds| x 2*n_inst x (N_RESTART-restart settle); "
                    "common = 4 arms x |seeds| x (C*n_syn*n_ctx) settles; + verdict-scale pre-cert"}


# #####################################################################################################
# ##################################  CONFIG (smoke vs verdict)  ######################################
# #####################################################################################################
def make_config(mode):
    if mode == "smoke":
        return {"mode": "smoke",
                # COMMON (classification) — small
                "C": 4, "d_mean": 6, "n_syn": 6, "jitter": 0.15, "frac_train": 0.5,
                "N_C": 4, "N_D": 3, "N_R": 4, "N_H": 6, "n_ctx": 2, "n_iter": 20, "g_op": 3.0,
                # HEADROOM (CSP) — small
                "L": 6, "n_settle": 60, "n_inst": 20, "free_slots": 2,
                "families_headroom": ["G0", "G2"], "n_rho": 2, "rho_grid": [0.9, 1.2],
                # mouth / EP
                "beta": BETA, "ep_epochs": 300, "ep_lr": 0.5,
                # pre-cert (ALWAYS at VERDICT metric scale — identical to the verdict; the guard is
                # scale-dependent, so it is NOT shrunk by --smoke; only the ARM BATTERY above is small)
                "precert_C": 8, "precert_n_syn": 12, "precert_N_R": 8, "precert_L": 10,
                "precert_n_inst": 200, "precert_n_settle": 300, "precert_ep_epochs": 500, "precert_ep_lr": 0.7,
                "seeds": [0]}
    return {"mode": "verdict",
            "C": 8, "d_mean": 8, "n_syn": 12, "jitter": 0.15, "frac_train": 0.5,
            "N_C": 8, "N_D": 4, "N_R": 8, "N_H": 14, "n_ctx": 4, "n_iter": 40, "g_op": 3.0,
            "L": 10, "n_settle": 300, "n_inst": 300, "free_slots": 2,
            "families_headroom": ["G0", "G2"], "n_rho": 4, "rho_grid": [0.6, 0.9, 1.1, 1.3],
            "beta": BETA, "ep_epochs": 500, "ep_lr": 0.7,
            "precert_C": 8, "precert_n_syn": 12, "precert_N_R": 8, "precert_L": 10,
            "precert_n_inst": 200, "precert_n_settle": 300, "precert_ep_epochs": 500, "precert_ep_lr": 0.7,
            "seeds": [0, 1, 2]}


def _precert_cfg(cfg):
    """The pre-cert ALWAYS runs at VERDICT metric scale (independent of --smoke)."""
    return {"C": cfg["precert_C"], "n_syn": cfg["precert_n_syn"], "N_R": cfg["precert_N_R"],
            "L": cfg["precert_L"], "precert_n_inst": cfg["precert_n_inst"], "n_settle": cfg["precert_n_settle"],
            "beta": cfg["beta"], "ep_epochs": cfg["precert_ep_epochs"], "ep_lr": cfg["precert_ep_lr"]}


# #####################################################################################################
# ##################################  SMOKE  #########################################################
# #####################################################################################################
def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    out = {"mode": "smoke"}
    print("=" * 100)
    print("THE PASSIVE-KERNEL TRIAL [SMOKE] — machinery + two-sided pre-cert @ VERDICT scale + both-way")
    print("  self-test (all six tokens, three DAMAGING) + determinism + gate.  NOT the verdict (SAFE DEFAULT).")
    print("=" * 100)

    # --- 0. codebook + genuinely-joint construction sanity ---
    bal = codebook_balance()
    dec_ok = all(decode_band_nearest(codeword(v)) == v for v in range(M_VALUES))
    g2 = make_instances("G2", 200, seed=11, L=cfg["L"], satisfiable=True)
    g0 = make_instances("G0", 200, seed=11, L=cfg["L"])
    unsat = make_instances("G2", 200, seed=11, L=cfg["L"], satisfiable=False)
    g_g2, _ = genuinely_joint_fraction(g2)
    g_g0, _ = genuinely_joint_fraction(g0)
    uq2 = uniqueness_report(g2)
    unsat_solvable = sum(1 for i in unsat if global_min_oracle(i)[0]) / len(unsat)
    print(f"\n[0] codebook balance={bal:.3f}  decode round-trip={dec_ok}")
    print(f"    G2 genuinely-joint g={g_g2:.3f} (>= {GENUINELY_JOINT_FRAC_MIN}?), UNIQUE_frac={uq2['frac_unique']:.2f} "
          f"(max n_sol={uq2['max_n_sol']})   G0 g={g_g0:.3f} (factorized, ~0)   unsat-null solvable frac={unsat_solvable:.3f} (~0)")
    out["construction"] = {"codebook_balance": bal, "decode_roundtrip": bool(dec_ok), "G2_g": g_g2,
                           "G2_unique_frac": uq2["frac_unique"], "G0_g": g_g0, "unsat_solvable_frac": unsat_solvable}
    assert dec_ok, "codebook decode round-trip FAILED"
    assert g_g2 >= GENUINELY_JOINT_FRAC_MIN, f"G2 must be genuinely joint (g={g_g2} < {GENUINELY_JOINT_FRAC_MIN})"
    assert g_g0 < 0.05, f"G0 (factorized control) must have g~0 (got {g_g0})"
    assert uq2["frac_unique"] == 1.0, f"G2 must be UNIQUE (n_sol==1); got frac_unique={uq2['frac_unique']}"
    assert unsat_solvable < 0.05, f"unsat null must be jointly unsatisfiable (got {unsat_solvable})"

    # --- 1. METRIC PRE-CERT (HARD GATE, FIRST; two-sided; ALWAYS at VERDICT scale) ---
    print("\n[1] ANTI-PPL METRIC PRE-CERT — two-sided, HARD-GATED FIRST, @ VERDICT scale (§4):")
    pc = precert_passive_kernel(_precert_cfg(cfg), seed=0)
    cm, hd = pc["common"], pc["headroom"]
    print(f"  COMMON   planted decode={cm['planted_decode']:.3f} recov={cm['planted_recovery']:.3f} (detect={cm['detect_ok']}) | "
          f"null decode={cm['null_decode']:.3f} recov={cm['null_recovery']:.3f} (reject={cm['reject_ok']}) | "
          f"gradcheck fd={cm['gradcheck']['fd_residual']:.2e} null={cm['gradcheck']['null_grad_max']:.1e} (pass={cm['gradcheck']['pass']})")
    print(f"  HEADROOM detect J={hd['detect_J']:.3f} vs chance {hd['chance']:.3f}+{PRECERT_J_MARGIN} (detect={hd['detect_ok']}) | "
          f"reject J(random-band)={hd['reject_J_random']:.3f} J(unsat)={hd['reject_J_unsat']:.3f} floor={hd['shuffled_floor_J']:.3f} (reject={hd['reject_ok']})")
    print(f"  HEADROOM GATES: g={hd['g_frac']:.3f}>= {GENUINELY_JOINT_FRAC_MIN} ({hd['g_ok']}) | "
          f"J_oracle({hd['J_oracle']:.2f}) - J(N1 no-settle {hd['J_no_settle_N1']:.3f}) = "
          f"{hd['J_oracle']-hd['J_no_settle_N1']:.3f} >= {HEADROOM_MIN} ({hd['headroom_ok']})  [RAW-HEADROOM ASSERT]")
    print(f"  => PRE-CERT PASS = {pc['pass']}")
    out["precert"] = pc

    # --- 2. TWO-SIDED SELF-TEST — all six tokens fire; the three DAMAGING on plausible synthetics (§5.3) ---
    print("\n[2] FROZEN-ADJUDICATOR SELF-TEST (§5.3) — every token reachable; DAMAGING made easiest:")
    stb = synthetic_token_battery()
    for name, r in stb["cases"].items():
        mark = "OK" if r["match"] else "MISMATCH!"
        print(f"    {name:40s} want={str(r['want']):45s} got={str(r['got']):45s} {mark}")
    print(f"    tokens fired: {stb['tokens_fired']}")
    print(f"    all six reached={stb['all_six_reached']}  three DAMAGING reached={stb['three_damaging_reached']}  => {stb['all_pass']}")
    out["self_test"] = stb
    assert stb["all_pass"], "adjudicator self-test FAILED — a token does not fire, or a DAMAGING token unreachable"

    # --- 3. MATCHED-CAPACITY assert (numeric param counts) — the mouth is IDENTICAL across arms ---
    print("\n[3] MATCHED-CAPACITY — the mouth is IDENTICAL across all four arms (numeric DOF assert):")
    smap = site_map_for(["E", "P", "R"], cfg["L"])
    g2s = make_instances("G2", cfg["n_inst"], seed=0, L=cfg["L"], satisfiable=True)
    half = cfg["n_inst"] // 2
    hd_arms = {}
    for arm, tag in [("arch", "N0"), ("nosettle", "N1"), ("shuffle", "N2"), ("reservoir", "N3")]:
        sc = score_headroom_arm(g2s[:half], g2s[half:], cfg["L"], smap, cfg["n_settle"], 0, arm,
                                K_CRIT, 0, cfg["beta"], cfg["ep_epochs"], cfg["ep_lr"],
                                rho=cfg["rho_grid"][0])
        hd_arms[tag] = sc
    mc_hd = assert_matched_capacity_headroom(hd_arms)
    print(f"    HEADROOM mouth DOF = (2*B_BAND+1)*M = {mc_hd['mouth_dof_ref']}  feat_dim=2*B_BAND={mc_hd['feat_dim']}  "
          f"per-arm={mc_hd['per_arm_dof']}  (IDENTICAL)")
    # common-task arms capacity (mouth DOF (2*N_R+1)*C identical; feat 2*N_R)
    cm_arms = {a: {"mouth_dof": mouth_dof(cfg["N_R"], cfg["C"]), "feat_dim": 2 * cfg["N_R"]}
               for a in ("N0", "N1", "N2", "N3")}
    mc_cm = assert_matched_capacity_common(cfg, cm_arms)
    print(f"    COMMON   mouth DOF = (2*N_R+1)*C = {mc_cm['mouth_dof_ref']}  feat_dim=2*N_R={mc_cm['feat_dim']}  (IDENTICAL; N_C==N_R)")
    out["matched_capacity"] = {"headroom": mc_hd, "common": mc_cm,
                               "smoke_arm_J": {k: v["J"] for k, v in hd_arms.items()}}
    print(f"    [smoke arm J on G2, tiny scale, NOT the verdict] " +
          "  ".join(f"{k}={v['J']:.3f}" for k, v in hd_arms.items()))

    # --- 4. DETERMINISM self-check (same-seed bit-identical; PYTHONHASHSEED-invariant) ---
    det = determinism_selfcheck(cfg, seed=0)
    print(f"\n[4] DETERMINISM (same-seed re-run bit-identical): {det['identical']}  sig={det['run_a']}")
    out["determinism"] = det
    assert det["identical"], "determinism self-check FAILED (non-reproducible under a fixed seed)"

    # --- 5. RUNTIME projection (the VERDICT grid, timed at VERDICT scale) ---
    rt = project_runtime(make_config("verdict"))
    print(f"\n[5] RUNTIME projection (VERDICT grid, timed @ verdict scale): "
          f"csp-settle(+{N_RESTART} restarts)={rt['sec_csp_settle_1_with_restarts']*1000:.1f}ms  "
          f"common-settle={rt['sec_common_settle_1']*1000:.1f}ms  -> total ~{rt['projected_total_hours']:.2f} h "
          f"({rt['projected_total_sec']:.0f}s)  [headroom {rt['projected_headroom_sec']:.0f}s + common "
          f"{rt['projected_common_sec']:.0f}s + precert {rt['projected_precert_sec']:.0f}s]")
    out["runtime_projection"] = rt

    # --- 6. GATE status + BOTH refusal paths documented ---
    ok_git, why = prereg_committed()
    print(f"\n[6] GATE: prereg committed? {ok_git} ({why})  — verdict --run is {'UNLOCKED' if ok_git else 'GATED'}")
    print("    refusal path 1: `--run` without `--confirm-verdict` -> sys.exit (requires --confirm-verdict)")
    print("    refusal path 2: `--run --confirm-verdict` with prereg UNCOMMITTED/dirty -> sys.exit (freeze it BEFORE launch)")
    out["prereg_gate"] = {"committed": bool(ok_git), "why": why, "prereg": PREREG}

    out["smoke_seconds"] = round(time.time() - t0, 1)
    out["smoke_pass"] = bool(pc["pass"] and stb["all_pass"] and det["identical"])
    print(f"\n[SMOKE] {'PASS' if out['smoke_pass'] else 'INCOMPLETE'} in {out['smoke_seconds']}s "
          f"(construction + pre-cert + self-test + matched-capacity + determinism; NOT the verdict)")
    with open(os.path.join(_HERE, "passive_kernel_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print("=" * 100)
    return out


# #####################################################################################################
# ##################################  VERDICT (GATED; the pre-registered run)  ########################
# #####################################################################################################
def run_verdict():
    t0 = time.time()
    cfg = make_config("verdict")
    print("=" * 100)
    print("THE PASSIVE-KERNEL TRIAL [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 100)

    # --- PRE-CERT (HARD GATE, FIRST) ---
    pc = precert_passive_kernel(_precert_cfg(cfg), seed=0)
    if not pc["pass"]:
        json.dump({"config": cfg, "precert": pc, "VERDICT": {"physics": "VOID",
                   "why": "pre-cert failed its two-sided guard / headroom gate -> rulers UNCERTIFIED."}, "aborted": True},
                  open(os.path.join(_HERE, "passive_kernel_results.json"), "w"), indent=2, default=float)
        sys.exit("VERDICT ABORTED: pre-cert FAILED (ruler two-sidedness / EP gradient / headroom gate). VOID.")
    st = synthetic_token_battery()
    if not st["all_pass"]:
        sys.exit("VERDICT ABORTED: adjudicator self-test FAILED (a frozen token does not fire).")

    smap = site_map_for(["E", "P", "R"], cfg["L"])
    results = {"mode": "verdict", "config": cfg, "precert": pc, "self_test": st, "per_seed": {}}

    # --- HEADROOM (decisive) arm battery per seed ---
    per_seed = {}
    for sd in cfg["seeds"]:
        g2_tr = make_instances("G2", cfg["n_inst"], seed=sd * 1000, L=cfg["L"], satisfiable=True)
        g2_te = make_instances("G2", cfg["n_inst"], seed=sd * 1000 + 7, L=cfg["L"], satisfiable=True)
        chance = float(np.mean([analytic_chance(i) for i in g2_te]))
        arms = {}
        arms["N0"] = score_headroom_arm(g2_tr, g2_te, cfg["L"], smap, cfg["n_settle"], sd, "arch",
                                        K_CRIT, sd, cfg["beta"], cfg["ep_epochs"], cfg["ep_lr"])
        arms["N1"] = score_headroom_arm(g2_tr, g2_te, cfg["L"], smap, cfg["n_settle"], sd, "nosettle",
                                        K_CRIT, sd, cfg["beta"], cfg["ep_epochs"], cfg["ep_lr"])
        arms["N2"] = score_headroom_arm(g2_tr, g2_te, cfg["L"], smap, cfg["n_settle"], sd, "shuffle",
                                        K_CRIT, sd, cfg["beta"], cfg["ep_epochs"], cfg["ep_lr"])
        # N3: spectral-radius SWEPT to its BEST held-out rho (un-handicapped null, §5.4)
        n3_sweep = {}
        for rho in cfg["rho_grid"]:
            n3_sweep[rho] = score_headroom_arm(g2_tr, g2_te, cfg["L"], smap, cfg["n_settle"], sd, "reservoir",
                                               K_CRIT, sd, cfg["beta"], cfg["ep_epochs"], cfg["ep_lr"], rho=rho)
        best_rho = max(n3_sweep, key=lambda r: (n3_sweep[r]["J"] if not np.isnan(n3_sweep[r]["J"]) else -1))
        arms["N3"] = n3_sweep[best_rho]; arms["N3"]["best_rho"] = best_rho; arms["N3"]["sweep"] = {r: v["J"] for r, v in n3_sweep.items()}
        assert_matched_capacity_headroom({k: v for k, v in arms.items()})
        per_seed[sd] = {"chance": chance, "arms": arms}
        print(f"  [headroom seed{sd}] J0={arms['N0']['J']:.3f} J1={arms['N1']['J']:.3f} "
              f"J2={arms['N2']['J']:.3f} J3={arms['N3']['J']:.3f}(rho*={best_rho}) chance={chance:.3f}")
    results["per_seed"] = per_seed

    # --- seed-mean adjudication (2/3-seed majority per token) ---
    def mean(field, arm):
        return float(np.mean([per_seed[sd]["arms"][arm][field] for sd in cfg["seeds"]]))
    J0, J1, J2, J3 = mean("J", "N0"), mean("J", "N1"), mean("J", "N2"), mean("J", "N3")
    chance = float(np.mean([per_seed[sd]["chance"] for sd in cfg["seeds"]]))
    g_inst = make_instances("G2", cfg["precert_n_inst"], seed=999, L=cfg["L"], satisfiable=True)
    g_frac, _ = genuinely_joint_fraction(g_inst)
    phys, learn, flags = adjudicate_headroom(J0, J1, J2, J3, chance, g_frac, 1.0, pc["pass"])
    results["VERDICT"] = {"physics": phys, "learning": learn, "flags": flags, "g_frac": g_frac,
                          "J0": J0, "J1": J1, "J2": J2, "J3": J3, "chance": chance}
    print("\n" + "=" * 100)
    print(f"FROZEN VERDICT (HEADROOM, decisive) — PHYSICS: {phys}   LEARNING: {learn}")
    print(f"  J0(N0)={J0:.3f} J1(N1)={J1:.3f} J2(N2)={J2:.3f} J3(N3)={J3:.3f} chance={chance:.3f} g={g_frac:.3f}")
    print("=" * 100)

    # --- COMMON (classification) battery — REPORTED, NOT decisive (§1.1): raw drive AT CEILING, so the
    #     RAW-HEADROOM gate VOIDs it by construction (this rig SELF-DEMONSTRATES the §0 ceiling confound). ---
    common = {}
    for sd in cfg["seeds"]:
        toks, _ = make_semantics(cfg["C"], cfg["d_mean"], cfg["n_syn"], cfg["jitter"], sd)
        tr, te = split_syn(toks, cfg["frac_train"], sd)
        P = make_projection(cfg["d_mean"], cfg["N_C"], sd)
        maps = make_maps(P, cfg["d_mean"], 1.0, sd)
        sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], sd)
        sub_shuf = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], sd, shuffle=True)
        K, Ksh = sub.K(cfg["g_op"]), sub_shuf.K(cfg["g_op"])
        row = {}
        for arm, (s, mode, rho) in {
                "N0": (sub, "settle", None), "N1": (sub, "drive", None),
                "N2": (sub_shuf, "shuffle", None), "N3": (sub, "reservoir", cfg["rho_grid"][1])}.items():
            Kuse = Ksh if arm == "N2" else K
            X, y, grp = build_dataset_common(s, toks, maps["m1"], Kuse, cfg["n_ctx"], cfg["n_iter"], sd, mode=mode, rho=rho)
            trm = np.isin(grp, list(tr)); tem = np.isin(grp, list(te))
            acc, _ = ep_mouth_heldout_acc(X[trm], y[trm], X[tem], y[tem], cfg["C"], cfg["beta"],
                                          cfg["ep_epochs"], cfg["ep_lr"], seed=sd)
            row[arm] = {"decode": acc, "mouth_dof": mouth_dof(cfg["N_R"], cfg["C"]), "feat_dim": 2 * cfg["N_R"]}
        assert_matched_capacity_common(cfg, row)
        common[sd] = row
    cJ = {a: float(np.mean([common[sd][a]["decode"] for sd in cfg["seeds"]])) for a in ("N0", "N1", "N2", "N3")}
    cchance = 1.0 / cfg["C"]
    # adjudicate the COMMON task with the SAME frozen logic: J_oracle=1.0 ceiling, J1=raw-drive decode ->
    # the raw drive is AT CEILING so (J_oracle - J1) < HEADROOM_MIN => VOID (task cannot discriminate).
    cphys, clearn, cflags = adjudicate_headroom(cJ["N0"], cJ["N1"], cJ["N2"], cJ["N3"], cchance, 1.0, 1.0, True)
    results["COMMON"] = {"decode": cJ, "chance": cchance, "adjudication": {"physics": cphys, "learning": clearn, "flags": cflags},
                         "note": "REPORTED not decisive; raw-drive AT CEILING -> RAW-HEADROOM gate VOIDs it (the §0 confound, self-demonstrated)."}
    print(f"COMMON (reported, NOT decisive): decode N0={cJ['N0']:.3f} N1(raw drive)={cJ['N1']:.3f} "
          f"N2={cJ['N2']:.3f} N3={cJ['N3']:.3f} chance={cchance:.3f}")
    print(f"  -> COMMON adjudication = {cphys} (ceiling confound: raw drive solves it, RAW-HEADROOM gate VOIDs). §0/§1.1 confirmed.")
    print("=" * 100)
    results["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "passive_kernel_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + verdict-scale pre-cert + both-way self-test; NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
    # SAFE DEFAULT: --smoke, or ANY invocation without --run, runs the smoke.
    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND {PREREG} git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
