#!/usr/bin/env python3
"""
W2-INTERVENTION RIG — DOES THE M-1 SIMILARITY-PRESERVING INPUT MAP BREAK THE W2 WALL?  (OWN NEW FILE)

W2 (REPRESENTATION / SEPARATION — docs/READOUT_LEDGER_2026-07-08.md:104) is the GATING wall — the one on
which the (scoped-to-toy, RESOLVED-BY-CONCESSION) W3 readout result is itself conditional (ERRATA_2026-07-09.md
§E5): the invariant key is NOT written into the settled L1 state, so even a SUPERVISED upper bound reads only
d'~=1.0 (DG-FAILS-INFO-ABSENT, frozen token 062cd39, STATE.md:67).  The W2 DIAGNOSIS
(docs/W2_DIAGNOSIS_2026-07-08.md, probe w2_separation_diagnosis.py) localized W2 as MULTI-CAUSE, rank-1
INPUT-MAP-BOUND: under the golden-ratio hash the settled state carries NO separable concept identity
(held-out decode 0.118 ~ chance 0.125); swap the M-1 similarity-preserving map onto the SAME substrate
and separation appears (0.538, ~4.3x chance).  The top-ranked intervention (W2_DIAGNOSIS:231):

    "Replace the golden-ratio hash with the M-1 similarity-preserving distributed input map."

THIS RIG tests that intervention against HONEST anchors, and pre-registers a two-sided verdict.

  ARMS (all on the IDENTICAL substrate, same ordered/stiff operating point; capacity matched by
  construction between anchor and intervention):
    golden          DG-FAILS ANCHOR — the standing negative to beat (golden hash -> settled readout).
    m1              INTERVENTION    — M-1 similarity-preserving dense projection -> settled readout.
    scramble        MATCHED-CAPACITY CONTROL — the SAME dense projection DOF (identical params), applied
                    to a per-token PRIVATIZED meaning (cross-synonym similarity destroyed).  Isolates the
                    similarity-preservation MECHANISM from the dense-input-code CAPACITY.
    scramble_grown  MATCHED-DOF CAPACITY-MASQUERADE CONTROL — the scramble map + N_extra free reservoir
                    DOF (the growth lever, 31d108c GROWTH-HELPS-BUT-DOF-ONLY: +0.125 held-out was CAPACITY
                    not placement).  Adds the resource to the NO-mechanism arm: does pure capacity reach
                    the intervention?
    m1_drive        SUPERVISED CEILING / TARGET — M-1 read at the DRIVE (pre-settle), the d'=10.85 analog
                    (READOUT_LEDGER:158): what a trained probe achieves where the info provably lives.

  RULER (SCALE-ROBUST eigvec-recovery, per the cos-overlap-DILUTION lesson — never a cos magnitude):
    PRIMARY = held-out spectral-clustering RECOVERY ACCURACY of the C-concept partition (NJW: z-scored
    features -> median-sigma affinity -> symmetric-normalized Laplacian -> C lowest eigenVECTORS ->
    kmeans2 -> Hungarian match to true concepts), CHANCE-CORRECTED against a per-call permutation-null
    floor so chance_adj = 0 at EVERY scale (raw Hungarian recovery carries a finite-sample up-bias — the
    smoke caught it: +0.17 above 1/C even at C=8).  This is deep_substrate.py:311 `_recovery_acc`
    generalized to concept separation and de-biased: recovery is scale-robust where the eigenGAP and
    cos-overlap magnitude are not.  Scored ONLY on HELD-OUT (disjoint TEST) synonyms the map's geometry
    was never selected on.
    CORROBORATING = supervised held-out d' (DG-comparable) + held-out ridge-decode accuracy.

  METRIC PRE-CERT (HARD-GATED FIRST, at VERDICT scale; the guard the program earned after FOUR
  scale-sensitivity bites — PPL-blindness, eigengap-closure, cos-overlap dilution, the n=8 below-chance
  artifact): BOTH rulers must DETECT a planted concept signal that GENERALIZES across held-out synonyms
  AND REJECT a planted null of per-token-private codes with no cross-synonym structure.  Fail -> VOID.

  FROZEN both-way tokens (pinned BEFORE any scoring; see W2_INTERVENTION_PREREG_2026-07-08.md):
    W2-BROKEN                  intervention lifts held-out separation above the DG-FAILS anchor by the
                              pinned margin (BOTH rulers) AND beats BOTH matched-capacity controls.
    W2-HELPS-BUT-CAPACITY-ONLY intervention lifts above the anchor but does NOT beat a capacity control
                              -> the lift is capacity/richer-code, not the similarity-preservation mechanism.
    W2-STANDS                  no robust lift above the anchor -> the wall holds.
    VOID                       pre-cert fails, or the bench/ceiling sanity fails (control invalid).

Deterministic: numpy default_rng + scipy kmeans2/Hungarian with fixed integer seeds ONLY; NO raw hash().
No engine, no lake, no git write.  Substrate faithful to rolling_ep.py:63,156-236 (via
w2_separation_diagnosis.py).

  GATE, do NOT fire.  Run:
    python3 w2_intervention.py --smoke                    (machinery + verdict-scale pre-cert gate; NOT the verdict)
    python3 w2_intervention.py --run --confirm-verdict    (GATED 3-seed verdict; REFUSES unless the prereg is
                                                           git-committed clean; writes results json)
  A bare `python3 w2_intervention.py` runs the SMOKE (safe default) — it will NOT fire the verdict.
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
PREREG = "docs/W2_INTERVENTION_PREREG_2026-07-08.md"   # the frozen pre-registration this verdict answers to

# ---- physical constants (verified on disk this session) ----
PHI_GOLD = (1.0 + np.sqrt(5.0)) / 2.0     # golden ratio (rolling_ep.py:63) — the meaning-destroying base
TWO_OVER_PI = 2.0 / np.pi                  # BKT band K_R(Tc-) (R0Interval.lean:248)
R0_BKT = 0.30320246                        # R0(2/pi) canon (R0Interval.lean:248,253)

# ---- CARRIED frozen anchor (never re-run here; the standing negative) ----
DG_FAILS_DPRIME_CARRIED = 1.0              # DG-FAILS-INFO-ABSENT supervised upper bound d'~=1.0 (062cd39)

# =====================================================================================================
# PINNED VERDICT MARGINS (frozen a priori — declared BEFORE any scoring; mirrored in the prereg doc)
# =====================================================================================================
# NOTE: `recovery` below is the CHANCE-CORRECTED (adjusted) eigvec-recovery — chance_adj = 0 at EVERY
# scale (per-call permutation-null floor subtracted; see eigvec_recovery_acc).  All recovery margins are
# therefore in adjusted units on [0,1] with 0 = chance.
RECOV_LIFT_MARGIN = 0.15      # PRIMARY: intervention adj-recovery must exceed the DG-FAILS-anchor adj-recovery by >=
RECOV_CHANCE_MARGIN = 0.15    # ...AND exceed chance_adj(=0) by >= this (a lift off the floor, not anchor drift)
SUP_DECODE_MARGIN = 0.15      # SUPERVISED corroboration (DG-comparable): held-out decode acc must exceed BOTH
                              #   the golden anchor AND chance(1/C) by >= this — the "supervised probe now reads
                              #   above chance" test, the exact DG-FAILS "LEARNED-SEP accuracy" analog.
CTRL_MARGIN = 0.10            # intervention adj-recovery must beat EACH capacity control by >= this
CEILING_FLOOR_DPRIME = 2.0    # the drive CEILING must clear this, else the bench is broken -> VOID

# ---- pre-cert gates (certify BOTH rulers two-sidedly; adjusted-recovery chance = 0) ----
PRECERT_DETECT_RECOV_ADJ = 0.25            # planted: adj-recovery >= this (>> chance_adj=0)
PRECERT_DETECT_DPRIME_OVER_FLOOR = 1.0     # planted: supervised d' >= null-d'-floor + this
PRECERT_NULL_RECOV_ADJ_TOL = 0.10          # null: adj-recovery < this (near chance_adj=0 by construction)
PRECERT_NULL_DECODE_TOL = 0.08             # null: |decode_acc - chance| < this (the tight null gate)

# ---- eigvec-recovery ruler determinism ----
KMEANS_SEEDS = (0, 1, 2, 3, 4)             # average recovery over restarts (variance reduction; n=8 lesson)


def wrap(x):
    return np.angle(np.exp(1j * x))


# =====================================================================================================
# SUBSTRATE — clamped T=0 relaxation (faithful to w2_separation_diagnosis.Substrate / rolling_ep:169-236)
# =====================================================================================================
class Substrate:
    """N oscillators: content-input C, distractor-input D, readout R, hidden Hn.  Clamped set S=C+D
    (Dirichlet drive); free set F=R+Hn descends the RESTRICTED XY energy H=-sum K_ij cos(theta_i-theta_j)
    by gradient flow (BindingRelaxation.lean:90 restrictedEnergy_hasGradientAt; :148 the binding atom).
    `g` is the operating-point knob; default ferromagnetic base = the ORDERED phase (W2_DIAGNOSIS S3)."""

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
        B = (A + A.T) / np.sqrt(2.0)                           # symmetric bond structure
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
            g = self.grad(K, theta)
            g[self.S] = 0.0
            theta = theta - step * g
        return theta


# =====================================================================================================
# SEMANTICS — concepts (well-separated centroids), synonyms (paraphrases co-locate in meaning space)
# =====================================================================================================
def make_semantics(C, d_mean, n_syn, jitter, seed):
    rng = np.random.default_rng(seed)
    cents = rng.normal(0.0, 1.0, (C, d_mean))
    cents /= (np.linalg.norm(cents, axis=1, keepdims=True) + 1e-9)   # unit sphere -> well spread
    toks = {}
    tid = 0
    for c in range(C):
        lst = []
        for _ in range(n_syn):
            m = cents[c] + rng.normal(0.0, jitter, d_mean)              # paraphrase = centroid + jitter
            lst.append((tid, m))
            tid += 1
        toks[c] = lst
    return toks, cents


# =====================================================================================================
# INPUT MAPS — clamp phases on the N_C content sites
# =====================================================================================================
def golden_clamp(token_id, N_C):
    """Meaning-DESTROYING golden-ratio hash (rolling_ep.py:156-163): depends ONLY on token id, so two
    synonyms of one concept get uncorrelated codewords.  The map the real system fed -> DG-FAILS."""
    s = np.arange(N_C) + 1.0
    return wrap(2.0 * np.pi * (((token_id + 1) * s * PHI_GOLD) % 1.0))


def make_projection(d_mean, N_C, seed):
    """The M-1 dense projection matrix P (R^d -> R^{N_C}); shared by the intervention AND its
    capacity-matched control so their DOF/params are IDENTICAL — only the INPUT they see differs."""
    rng = np.random.default_rng(seed)
    return rng.normal(0.0, 1.0, (N_C, d_mean)) / np.sqrt(d_mean)


def privatize(token_id, d_mean, salt):
    """A per-token PRIVATE meaning vector (unit-norm, iid): identical marginal statistics to a real
    meaning centroid, but NO cross-synonym similarity -> destroys the M-1 mechanism, preserves capacity."""
    rng = np.random.default_rng((token_id + 1) * 100003 + salt)
    v = rng.normal(0.0, 1.0, d_mean)
    return v / (np.linalg.norm(v) + 1e-9)


def make_maps(P, d_mean, gain, seed):
    """Return the four content-clamp closures keyed by arm name.  `m1` and `scramble` route through the
    SAME P (matched capacity); `scramble` swaps the meaning for a token-private vector."""
    return {
        "golden":   (lambda tid, m: golden_clamp(tid, P.shape[0])),
        "m1":       (lambda tid, m: wrap(gain * (P @ m))),
        "scramble": (lambda tid, m: wrap(gain * (P @ privatize(tid, d_mean, salt=seed)))),
    }


# =====================================================================================================
# DATASET — (concept, token, context) -> settled readout feature (or DRIVE feature for the ceiling)
# =====================================================================================================
def feat_phase(theta):
    return np.concatenate([np.cos(theta), np.sin(theta)])


def build_dataset(sub, toks, clamp_fn, K, n_ctx, n_iter, seed, drive=False):
    """For every (token, context): golden nuisance on distractor sites, random free init (context),
    content clamp from clamp_fn, settle.  drive=True returns the pre-settle content-clamp feature (the
    d'=10.85 CEILING analog) instead of the settled readout.  Returns X, y (concept), grp (token id)."""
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
                    feats.append(feat_phase(cl_content))                        # read the DRIVE
                else:
                    th = sub.settle(K, theta0, clamp_S, n_iter)
                    feats.append(feat_phase(th[sub.R]))                          # read the settled READOUT
                labels.append(c)
                groups.append(tid)
    return np.array(feats), np.array(labels, dtype=int), np.array(groups, dtype=int)


# =====================================================================================================
# RULERS
# =====================================================================================================
def _standardize(X, mu=None, sd=None):
    if mu is None:
        mu = X.mean(0); sd = X.std(0) + 1e-8
    return (X - mu) / sd, mu, sd


def fit_ridge(X, y, C, ridge=1e-1):
    Xb = np.hstack([X, np.ones((len(X), 1))])
    Y = np.eye(C)[y]
    G = Xb.T @ Xb + ridge * np.eye(Xb.shape[1])
    W = np.linalg.solve(G, Xb.T @ Y)
    return W


def heldout_decode_acc(Xtr, ytr, Xte, yte, C, ridge=1e-1):
    """Supervised ridge multinomial probe FIT on train-synonym features, SCORED on held-out synonyms."""
    Xs, mu, sd = _standardize(Xtr)
    W = fit_ridge(Xs, ytr, C, ridge)
    Xte_s, _, _ = _standardize(Xte, mu, sd)
    pred = np.argmax(np.hstack([Xte_s, np.ones((len(Xte_s), 1))]) @ W, axis=1)
    return float(np.mean(pred == yte))


def _binary_dprime_pair(Xtr, ytr, Xte, yte, ca, cb):
    trm = np.isin(ytr, [ca, cb]); tem = np.isin(yte, [ca, cb])
    Xt, yt = Xtr[trm], (ytr[trm] == cb).astype(int)
    Xe, ye = Xte[tem], (yte[tem] == cb).astype(int)
    if len(np.unique(yt)) < 2 or len(np.unique(ye)) < 2:
        return 0.0
    Xs, mu, sd = _standardize(Xt)
    u = Xs[yt == 1].mean(0) - Xs[yt == 0].mean(0)
    nu = np.linalg.norm(u)
    if nu < 1e-12:
        return 0.0
    u /= nu
    Xe_s, _, _ = _standardize(Xe, mu, sd)
    p0 = Xe_s[ye == 0] @ u; p1 = Xe_s[ye == 1] @ u
    s = np.sqrt(0.5 * (p0.var() + p1.var())) + 1e-9
    return float(abs(p1.mean() - p0.mean()) / s)


def binary_dprime_heldout(Xtr, ytr, Xte, yte):
    """Held-out supervised d' averaged over all concept pairs (variance-reduced; the n=8 artifact lesson).
    Directly comparable to DG-FAILS d'~=1.0."""
    C = int(max(ytr.max(), yte.max())) + 1
    pairs = [(a, b) for a in range(C) for b in range(a + 1, C)]
    vals = [_binary_dprime_pair(Xtr, ytr, Xte, yte, a, b) for a, b in pairs]
    vals = [v for v in vals if v > 0.0]
    return float(np.mean(vals)) if vals else 0.0


def _hungarian_recovery(pred, y, C):
    """Recovery accuracy of a fixed clustering `pred` vs true labels `y`, matched by the optimal (Hungarian)
    cluster->label permutation.  This is deep_substrate.py:311 `_recovery_acc` inlined."""
    M = np.zeros((C, C), dtype=int)
    for t, p in zip(y, pred):
        M[int(t), int(p)] += 1
    ri, ci = linear_sum_assignment(-M)
    return M[ri, ci].sum() / len(y)


def eigvec_recovery_acc(X, y, C, n_shuffle=20):
    """SCALE-ROBUST PRIMARY RULER (deep_substrate.py:311 `_recovery_acc` generalized to concepts, then
    CHANCE-CORRECTED so the null sits at 0 at EVERY scale).
    NJW spectral clustering RECOVERY of the C-concept partition on HELD-OUT features:
      z-score -> median-sigma Gaussian affinity -> symmetric-normalized Laplacian L_sym=I-D^-1/2 W D^-1/2
      -> C lowest eigenVECTORS (numpy eigh, deterministic) -> row-normalize -> kmeans2 -> Hungarian match.
    CHANCE-CORRECTION (the smoke-caught fix): raw Hungarian recovery carries a finite-sample UP-BIAS
    (~+0.17 above 1/C at C=8 — the optimal permutation of a random clustering beats 1/C), so a raw-recovery
    null is NOT near chance and the ruler is NOT cleanly two-sided.  For each kmeans restart we estimate the
    per-call null FLOOR by re-matching the SAME clustering against `n_shuffle` random label permutations, and
    report the ADJUSTED recovery  adj = clip((raw - floor)/(1 - floor), 0, 1)  (0 = chance at any n/C,
    1 = perfect).  Averaged over KMEANS_SEEDS restarts.  Uses NO labels to fit (labels only set the post-hoc
    Hungarian permutation) -> a genuine held-out generalization read.  Scale-robust: chance-corrected recovery,
    not eigengap and not cos magnitude (dilution lesson).  Returns the adjusted scalar (chance_adj = 0)."""
    n = len(X)
    if n < C + 1:
        return float("nan")
    Xs, _, _ = _standardize(X)
    D2 = np.sum((Xs[:, None, :] - Xs[None, :, :]) ** 2, axis=2)       # (n,n) squared Euclidean
    iu = np.triu_indices(n, k=1)
    med = np.median(D2[iu])
    sig2 = med if med > 1e-12 else 1.0
    W = np.exp(-D2 / (2.0 * sig2))
    np.fill_diagonal(W, 0.0)
    deg = W.sum(1)
    dinv = 1.0 / np.sqrt(np.maximum(deg, 1e-12))
    Lsym = np.eye(n) - (dinv[:, None] * W * dinv[None, :])            # symmetric-normalized Laplacian
    Lsym = 0.5 * (Lsym + Lsym.T)                                      # enforce symmetry for eigh
    evals, evecs = np.linalg.eigh(Lsym)                              # ascending
    emb = evecs[:, :C]
    rn = np.linalg.norm(emb, axis=1, keepdims=True)
    emb = emb / np.maximum(rn, 1e-12)                                # NJW row-normalization
    adj = []
    for ks in KMEANS_SEEDS:
        try:
            _, pred = kmeans2(emb, C, seed=ks, minit="++", missing="warn")
        except Exception:
            continue
        raw = _hungarian_recovery(pred, y, C)
        shuf_rng = np.random.default_rng(1000 + ks)                  # deterministic permutation null
        floor = float(np.mean([_hungarian_recovery(pred, shuf_rng.permutation(y), C)
                               for _ in range(n_shuffle)]))
        adj.append(max(0.0, (raw - floor) / max(1.0 - floor, 1e-9))) # chance-corrected (0 = chance)
    return float(np.mean(adj)) if adj else float("nan")


def split_syn(toks, frac_train, seed):
    """Split each concept's synonyms into disjoint TRAIN / TEST token-id sets (the held-out split)."""
    rng = np.random.default_rng(seed + 5)
    tr, te = set(), set()
    for c, lst in toks.items():
        ids = [t for (t, _) in lst]
        rng.shuffle(ids)
        k = int(round(frac_train * len(ids)))
        tr.update(ids[:k]); te.update(ids[k:])
    return tr, te


def score_arm(X, y, grp, tr_ids, te_ids, C):
    """Score ONE arm on the held-out (TEST) synonyms:
      recovery  = SCALE-ROBUST eigvec-recovery accuracy (PRIMARY; unsupervised clustering, held-out)
      dprime    = supervised held-out d' (CORROBORATING; DG-comparable)
      decode    = supervised held-out ridge accuracy (CORROBORATING)."""
    trm = np.isin(grp, list(tr_ids)); tem = np.isin(grp, list(te_ids))
    recovery = eigvec_recovery_acc(X[tem], y[tem], C)                 # held-out geometry only
    dprime = binary_dprime_heldout(X[trm], y[trm], X[tem], y[tem])
    decode = heldout_decode_acc(X[trm], y[trm], X[tem], y[tem], C)
    return {"recovery": recovery, "dprime": dprime, "decode": decode}


# =====================================================================================================
# METRIC PRE-CERT (two-sided, hard-gated FIRST; certifies BOTH rulers at verdict scale)
# =====================================================================================================
def precert(C, n_syn, N_R, seed=0):
    """BOTH rulers must DETECT a planted concept signal that GENERALIZES across held-out synonyms (a
    shared per-concept mean on the readout features) AND REJECT a null of per-token-private codes with no
    cross-synonym structure (held-out generalization impossible)."""
    rng = np.random.default_rng(seed)
    d = 2 * N_R
    n_syn = max(n_syn, 12)
    n_ctx = 4
    dirs = rng.normal(0, 1, (C, d)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    Xp, yp, gp, Xn, yn, gn = [], [], [], [], [], []
    tid = 0
    for c in range(C):
        for _ in range(n_syn):
            syn_jit = rng.normal(0, 0.15, d)                          # within-concept paraphrase jitter
            priv = rng.normal(0, 1.0, d)                              # token-private (null) direction
            for _ in range(n_ctx):
                noise = rng.normal(0, 0.7, d)
                Xp.append(2.0 * dirs[c] + 0.5 * syn_jit + noise); yp.append(c); gp.append(tid)
                Xn.append(2.0 * priv + noise);                    yn.append(c); gn.append(tid)
            tid += 1
    Xp, yp, gp = np.array(Xp), np.array(yp), np.array(gp)
    Xn, yn, gn = np.array(Xn), np.array(yn), np.array(gn)
    toks_stub = {c: [(t, None) for t in range(c * n_syn, (c + 1) * n_syn)] for c in range(C)}
    tr, te = split_syn(toks_stub, 0.5, seed)
    pos = score_arm(Xp, yp, gp, tr, te, C)
    nul = score_arm(Xn, yn, gn, tr, te, C)
    chance = 1.0 / C                                     # decode/label chance; adj-recovery chance = 0
    detect_ok = ((pos["recovery"] >= PRECERT_DETECT_RECOV_ADJ) and
                 (pos["dprime"] >= nul["dprime"] + PRECERT_DETECT_DPRIME_OVER_FLOOR))
    null_ok = ((nul["recovery"] < PRECERT_NULL_RECOV_ADJ_TOL) and
               (abs(nul["decode"] - chance) < PRECERT_NULL_DECODE_TOL))
    return {"chance": chance,
            "planted_recovery": pos["recovery"], "planted_dprime": pos["dprime"], "planted_decode": pos["decode"],
            "null_recovery": nul["recovery"], "null_dprime_floor": nul["dprime"], "null_decode": nul["decode"],
            "detect_ok": bool(detect_ok), "null_ok": bool(null_ok), "pass": bool(detect_ok and null_ok)}


# =====================================================================================================
# ARM BATTERY (one seed)
# =====================================================================================================
def run_seed(cfg, seed):
    C = cfg["C"]
    toks, _ = make_semantics(C, cfg["d_mean"], cfg["n_syn"], cfg["jitter"], seed)
    tr, te = split_syn(toks, cfg["frac_train"], seed)
    P = make_projection(cfg["d_mean"], cfg["N_C"], seed)
    g = cfg["g_op"]

    sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], seed)
    maps = make_maps(P, cfg["d_mean"], cfg["gain"], seed)
    K = sub.K(g)
    out = {}

    # DG-FAILS anchor / intervention / matched-capacity control (identical substrate) ------------------
    for arm in ("golden", "m1", "scramble"):
        X, y, grp = build_dataset(sub, toks, maps[arm], K, cfg["n_ctx"], cfg["n_iter"], seed)
        out[arm] = score_arm(X, y, grp, tr, te, C)

    # matched-DOF capacity-masquerade control: scramble map + N_extra reservoir DOF -------------------
    sub_g = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"] + cfg["N_extra"], seed)
    maps_g = make_maps(P, cfg["d_mean"], cfg["gain"], seed)
    Xg, yg, gg = build_dataset(sub_g, toks, maps_g["scramble"], sub_g.K(g), cfg["n_ctx"], cfg["n_iter"], seed)
    out["scramble_grown"] = score_arm(Xg, yg, gg, tr, te, C)
    out["scramble_grown"]["N_H"] = cfg["N_H"] + cfg["N_extra"]

    # supervised CEILING / target: M-1 read at the DRIVE (pre-settle) ---------------------------------
    Xd, yd, gd = build_dataset(sub, toks, maps["m1"], K, cfg["n_ctx"], cfg["n_iter"], seed, drive=True)
    out["m1_drive"] = score_arm(Xd, yd, gd, tr, te, C)

    out["_g_op"] = g
    return out


# =====================================================================================================
# VERDICT (seed-mean, at verdict scale; FROZEN both-way tokens)
# =====================================================================================================
def adjudicate(means, chance):
    anchor_recov = means["golden"]["recovery"]        # DG-FAILS anchor on-bench (the standing negative)
    anchor_dec = means["golden"]["decode"]
    m1_recov = means["m1"]["recovery"]
    m1_dec = means["m1"]["decode"]
    m1_dpr = means["m1"]["dprime"]
    ceil_dpr = means["m1_drive"]["dprime"]
    scr_recov = means["scramble"]["recovery"]
    scrg_recov = means["scramble_grown"]["recovery"]

    # --- PRIMARY: scale-robust eigvec-recovery SEPARATION must lift above the DG-FAILS anchor (golden arm,
    #     SAME ruler) — chance_adj = 0, so RECOV_CHANCE_MARGIN is an absolute floor. This is the mandated,
    #     capacity-IMMUNE separation ruler (a supervised probe can exploit weak nuisance dims; clustering cannot).
    recov_lift_ok = (m1_recov >= anchor_recov + RECOV_LIFT_MARGIN) and (m1_recov >= RECOV_CHANCE_MARGIN)
    # --- SUPERVISED corroboration (DG-FAILS-comparable): a trained probe must now read concept identity above
    #     chance AND above the anchor. The carried DG-FAILS d'~=1.0 (062cd39) is the OFF-BENCH reference; on THIS
    #     bench the wall = golden decode ~= chance. Both must be cleared for the lift to count.
    sup_lift_ok = (m1_dec >= anchor_dec + SUP_DECODE_MARGIN) and (m1_dec >= chance + SUP_DECODE_MARGIN)
    # BOTH the capacity-immune geometry AND a supervised read must agree the wall broke:
    lift_ok = recov_lift_ok and sup_lift_ok

    # --- beats BOTH capacity controls on the PRIMARY ruler (mechanism, not capacity) ---
    beats_scramble = m1_recov >= scr_recov + CTRL_MARGIN
    beats_grown = m1_recov >= scrg_recov + CTRL_MARGIN
    ctrl_ok = beats_scramble and beats_grown

    # --- bench/ceiling sanity: the drive CEILING must actually separate, else VOID (broken bench) ---
    ceiling_ok = ceil_dpr >= CEILING_FLOOR_DPRIME

    checks = {
        "anchor_recovery": anchor_recov, "anchor_decode": anchor_dec,
        "intervention_recovery": m1_recov, "intervention_decode": m1_dec, "intervention_dprime": m1_dpr,
        "ceiling_drive_dprime": ceil_dpr,
        "scramble_recovery": scr_recov, "scramble_grown_recovery": scrg_recov,
        "recov_lift_ok": bool(recov_lift_ok), "sup_lift_ok": bool(sup_lift_ok),
        "lift_ok": bool(lift_ok), "beats_scramble": bool(beats_scramble),
        "beats_grown": bool(beats_grown), "ctrl_ok": bool(ctrl_ok), "ceiling_ok": bool(ceiling_ok),
        "DG_FAILS_carried_dprime": DG_FAILS_DPRIME_CARRIED,
    }

    if not ceiling_ok:
        token = "VOID"
        why = (f"bench/ceiling sanity FAIL: drive ceiling d'={ceil_dpr:.2f} < {CEILING_FLOOR_DPRIME} — the "
               "info does not even separate at the drive, so no arm can be trusted (control invalid).")
    elif lift_ok and ctrl_ok:
        token = "W2-BROKEN"
        why = (f"intervention lifts held-out SEPARATION above the DG-FAILS anchor on the scale-robust "
               f"eigvec-recovery ruler (adj-recovery {m1_recov:.3f} >= anchor {anchor_recov:.3f}+{RECOV_LIFT_MARGIN}), "
               f"CORROBORATED by a supervised read (decode {m1_dec:.3f} >= chance {chance:.3f}+{SUP_DECODE_MARGIN}), "
               f"AND beats BOTH capacity controls (scramble {scr_recov:.3f}, grown {scrg_recov:.3f} by >={CTRL_MARGIN}). "
               f"The wall was an INPUT wall — the M-1 similarity-preserving map writes recoverable concept identity "
               f"into the settled L1 state that the golden hash never could.")
    elif lift_ok and not ctrl_ok:
        token = "W2-HELPS-BUT-CAPACITY-ONLY"
        why = (f"intervention lifts above the anchor but does NOT beat a capacity control "
               f"(scramble {scr_recov:.3f} beat={beats_scramble}, grown {scrg_recov:.3f} beat={beats_grown}, "
               f"margin {CTRL_MARGIN}) — the lift is capacity/richer-code, not the similarity-preservation mechanism.")
    else:
        token = "W2-STANDS"
        why = (f"no robust lift above the DG-FAILS anchor on the SCALE-ROBUST separation ruler "
               f"(recov_lift_ok={recov_lift_ok}: adj-recovery {m1_recov:.3f} vs anchor {anchor_recov:.3f}; "
               f"sup_lift_ok={sup_lift_ok}: decode {m1_dec:.3f} vs chance {chance:.3f}). The wall holds under the "
               f"M-1 map. NOTE: if sup_lift_ok=True while recov_lift_ok=False, a trained probe reads the settled "
               f"readout (a W3-decodability effect) but the settle destroys the unsupervised-clusterable GEOMETRY "
               f"— the SEPARATION (W2) wall stands even though the info is linearly present.")
    return token, why, checks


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
# main
# =====================================================================================================
def _meanarm(S, arm, field):
    return float(np.mean([s[arm][field] for s in S]))


def run_flow(smoke, seeds):
    t0 = time.time()

    if smoke:
        cfg = {"C": 4, "d_mean": 6, "n_syn": 6, "jitter": 0.15, "frac_train": 0.5,
               "N_C": 6, "N_D": 3, "N_R": 6, "N_H": 8, "n_ctx": 2, "n_iter": 20,
               "g_op": 3.0, "gain": 1.0, "N_extra": 8, "seeds": seeds[:1]}
    else:
        cfg = {"C": 8, "d_mean": 8, "n_syn": 12, "jitter": 0.15, "frac_train": 0.5,
               "N_C": 8, "N_D": 4, "N_R": 8, "N_H": 14, "n_ctx": 4, "n_iter": 40,
               "g_op": 3.0, "gain": 1.0, "N_extra": 12, "seeds": seeds}
    chance = 1.0 / cfg["C"]

    print("=" * 98)
    print(f"W2-INTERVENTION RIG  (smoke={smoke}, seeds={cfg['seeds']}, C={cfg['C']}, chance={chance:.3f}, "
          f"g_op={cfg['g_op']} [ordered/stiff])")
    print("=" * 98)

    # -------- METRIC PRE-CERT (HARD GATE, FIRST; certifies BOTH rulers two-sidedly) --------
    # ALWAYS at VERDICT scale (C=8), independent of --smoke: the guard the program earned is a
    # verdict-scale guard (the raw-recovery Hungarian up-bias is itself scale-dependent; certifying at
    # the tiny smoke scale would be meaningless).  --smoke shrinks ONLY the arm battery below.
    print("\n[PRE-CERT] two-sided guard on BOTH rulers @ VERDICT scale (planted-generalizes DETECTED + "
          "private-null REJECTED):")
    pc = precert(C=8, n_syn=12, N_R=8, seed=0)
    print(f"  planted:  recovery={pc['planted_recovery']:.3f}  d'={pc['planted_dprime']:.2f}  "
          f"decode={pc['planted_decode']:.3f}   (detect_ok={pc['detect_ok']})")
    print(f"  null:     recovery={pc['null_recovery']:.3f}  d'_floor={pc['null_dprime_floor']:.2f}  "
          f"decode={pc['null_decode']:.3f}  chance={pc['chance']:.3f}   (null_ok={pc['null_ok']})")
    print(f"  => PRE-CERT PASS = {pc['pass']}")
    if not pc["pass"]:
        json.dump({"config": cfg, "precert": pc, "verdict": {"token": "VOID",
                   "why": "pre-cert failed its two-sided guard -> rulers UNCERTIFIED."}, "aborted": True},
                  open(os.path.join(_HERE, "w2_intervention_results%s.json" % ("_smoke" if smoke else "")), "w"),
                  indent=2, default=float)
        print("\nVERDICT: VOID (pre-cert failed -> rulers uncertified; results not scored).")
        print(f"\n({round(time.time()-t0,1)}s)")
        return

    # -------- ARM BATTERY --------
    S = []
    for sd in cfg["seeds"]:
        print(f"\n[seed {sd}]  (g_op={cfg['g_op']})")
        r = run_seed(cfg, sd); S.append(r)
        for arm, tag in [("golden", "DG-FAILS anchor "), ("m1", "INTERVENTION   "),
                         ("scramble", "cap-ctrl (proj) "), ("scramble_grown", "cap-ctrl (grown)"),
                         ("m1_drive", "CEILING (drive) ")]:
            a = r[arm]
            print(f"  {tag} {arm:15s} recovery={a['recovery']:.3f}  d'={a['dprime']:.2f}  decode={a['decode']:.3f}")

    # -------- seed-mean surface + verdict --------
    arms = ["golden", "m1", "scramble", "scramble_grown", "m1_drive"]
    means = {arm: {f: _meanarm(S, arm, f) for f in ("recovery", "dprime", "decode")} for arm in arms}
    token, why, checks = adjudicate(means, chance)

    print("\n" + "=" * 98)
    print("SEED-MEAN SURFACE   (recovery = SCALE-ROBUST eigvec-recovery, PRIMARY;  d' = supervised held-out)")
    print("=" * 98)
    print(f"  {'arm':16s} {'recovery':>9s} {'suphd-d':>9s} {'decode':>9s}   note")
    notes = {"golden": "DG-FAILS anchor (standing negative)", "m1": "INTERVENTION (M-1 sim-preserving)",
             "scramble": "matched-capacity control (proj DOF, sim destroyed)",
             "scramble_grown": "matched-DOF control (+reservoir capacity)",
             "m1_drive": "supervised CEILING / target (drive)"}
    for arm in arms:
        m = means[arm]
        print(f"  {arm:16s} {m['recovery']:9.3f} {m['dprime']:9.2f} {m['decode']:9.3f}   {notes[arm]}")
    print(f"  chance = {chance:.3f}   DG-FAILS carried d' = {DG_FAILS_DPRIME_CARRIED}")

    print("\nVERDICT CHECKS:")
    for k, v in checks.items():
        print(f"  {k:28s} = {v}")
    print(f"\n  >>> FROZEN TOKEN: {token}")
    print(f"      {why}")

    out = {"config": cfg, "precert": pc, "seeds": cfg["seeds"], "per_seed": S,
           "means": means, "verdict": {"token": token, "why": why, "checks": checks},
           "pinned_margins": {"RECOV_LIFT_MARGIN": RECOV_LIFT_MARGIN, "RECOV_CHANCE_MARGIN": RECOV_CHANCE_MARGIN,
                              "SUP_DECODE_MARGIN": SUP_DECODE_MARGIN, "CTRL_MARGIN": CTRL_MARGIN,
                              "CEILING_FLOOR_DPRIME": CEILING_FLOOR_DPRIME},
           "runtime_seconds": round(time.time() - t0, 1)}
    path = os.path.join(_HERE, "w2_intervention_results%s.json" % ("_smoke" if smoke else ""))
    json.dump(out, open(path, "w"), indent=2, default=float)
    print(f"\n({round(time.time()-t0,1)}s)  wrote {os.path.basename(path)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true",
                    help="machinery + verdict-scale pre-cert gate at smoke scale; NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen 3-seed verdict battery (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    args = ap.parse_args()
    # SAFE DEFAULT: --smoke, or ANY invocation without --run, runs the smoke — a bare
    # `python3 w2_intervention.py` can NOT fire the verdict (the punch this gate closes).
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
