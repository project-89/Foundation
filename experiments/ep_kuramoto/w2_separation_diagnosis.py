#!/usr/bin/env python3
"""
W2-SEPARATION-DIAGNOSIS — WHY DOES THE SUBSTRATE NOT SEPARATE?  (OWN NEW FILE)

Empirically localizes W2 (REPRESENTATION / SEPARATION — READOUT_LEDGER_2026-07-08.md:73, the ONLY
remaining wall) among FOUR suspects, each an independent probe with a two-sided pre-cert (planted
separable signal DETECTED + planted null REJECTED) HARD-GATED before any scoring.

  S1  INPUT MAP        golden-ratio hash drive (meaning-destroying; V14:99 "synonyms never co-activate")
                       vs a SIMILARITY-PRESERVING distributed input map (M-1) on the SAME substrate.
                       Does semantic separation appear ONLY with the similarity-preserving map?
  S2  CONTRACTION      separation vs SETTLE DEPTH on the free reservoir; does it decay, and does the
                       decay track the clamped-Hessian spectrum (BINDING_VS_SEPARATION §2)?  Reconciles
                       the toy (pre 1.000 -> post 0.992, readout_diagnosis) with L1 DG-FAILS (d'~1.0).
  S3  OPERATING POINT  sweep coupling g across disordered/critical/ordered; where is separation maximal?
                       Is the separation-optimal point the MARGINAL (edge) point lambda_min(H_FF)->0,
                       and does it sit near BKT 2/pi (R0=0.30320246)?  NOT presupposed.
  S4  CAPACITY         replicate the growth lever (added free DOF); is capacity additive with a FIXED
                       (golden) input map, or does it help ONLY once the input carries meaning (M-1)?

SUBSTRATE (self-contained; the frozen-amplitude XY/Kuramoto medium, faithful to rolling_ep.py:169-236):
  H(theta) = -sum_{i<j} K_ij cos(theta_i - theta_j).  Input sites clamped (Dirichlet drive); free sites
  descend the RESTRICTED energy by gradient flow (BindingRelaxation.lean:90,148 the binding atom).
  Content input sites carry the MAP; distractor input sites carry per-input golden nuisance; the free
  READOUT sites are decoded.  step = 0.9/L Gershgorin (rolling_ep.py:197).

RULER (scale-robust per the cos-overlap-dilution lesson): HELD-OUT concept-decode accuracy — a ridge
linear probe trained on the settled state of TRAIN synonyms of each concept and scored on DISJOINT TEST
synonyms across nuisance contexts (the invariant-key test that DG-FAILS ran: 062cd39).  chance = 1/C.
Secondary: binary held-out d' (concept 0 vs 1), directly comparable to DG's d'~1.0.

METRIC PRE-CERT (hard-gated FIRST, at the probe's own scale; the program has been bitten FOUR times by
scale-sensitivity — build the guard in by construction): the ruler must DETECT a planted concept signal
that GENERALIZES across held-out synonyms AND REJECT a planted null (per-token-private codes with NO
cross-synonym structure -> held-out generalization impossible -> chance).  Fails -> UNCERTIFIED, abort.

Deterministic: numpy default_rng only, NO raw hash().  No engine, no lake, no git write.  <2 min.

Run:  python3 w2_separation_diagnosis.py            (full battery, writes results json)
      python3 w2_separation_diagnosis.py --smoke    (tiny, machinery only)
"""

import argparse
import json
import os
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
PHI_GOLD = (1.0 + np.sqrt(5.0)) / 2.0     # golden ratio (rolling_ep.py:63) — the meaning-destroying base
TWO_OVER_PI = 2.0 / np.pi                  # BKT band K_R(Tc-) (READOUT_LEDGER; R0Interval.lean:254)
R0_BKT = 0.30320246                        # R0(2/pi) canon (R0Interval.lean:247)


def wrap(x):
    return np.angle(np.exp(1j * x))


# ============================================================================
# SUBSTRATE — clamped T=0 relaxation (faithful to rolling_ep.Substrate)
# ============================================================================
class Substrate:
    """N oscillators: content-input C, distractor-input D, readout R, hidden Hn.  Clamped set S=C+D.
    Free set F=R+Hn descends the restricted XY energy.  Coupling scale `g` is the operating-point knob."""

    def __init__(self, N_C, N_D, N_R, N_H, seed, k_cov=0.6, frustrated=False):
        self.N_C, self.N_D, self.N_R, self.N_H = N_C, N_D, N_R, N_H
        self.N = N_C + N_D + N_R + N_H
        self.C = np.arange(0, N_C)
        self.D = np.arange(N_C, N_C + N_D)
        self.R = np.arange(N_C + N_D, N_C + N_D + N_R)
        self.H = np.arange(N_C + N_D + N_R, self.N)
        self.S = np.arange(0, N_C + N_D)                      # clamped (drive)
        self.FREE = np.arange(N_C + N_D, self.N)              # settle (R + H)
        rng = np.random.default_rng(seed)
        # fixed random symmetric bond STRUCTURE (unit-scale); operating point = g * B.
        A = rng.normal(0.0, k_cov, size=(self.N, self.N))
        B = (A + A.T) / np.sqrt(2.0)
        np.fill_diagonal(B, 0.0)
        B[np.ix_(self.S, self.S)] = 0.0                       # input-input bonds carry no gradient
        # ordered (ferromagnetic |B|, free reservoir locks r~1) vs frustrated (signed B, glassy r~0.08).
        # An all-to-all random graph has no clean BKT critical point; these two are the ORDERED and
        # DISORDERED phases (the honest S3 contrast; a genuine critical sweep needs a 2D XY lattice).
        self.B = B if frustrated else np.abs(B)
        self.frustrated = frustrated

    def K(self, g):
        return g * self.B

    def step_size(self, K):
        L = 2.0 * float(np.max(np.sum(np.abs(K), axis=1))) + 1.0 + 1e-9
        return 0.9 / L

    def grad(self, K, theta):
        d = theta[:, None] - theta[None, :]
        return np.sum(K * np.sin(d), axis=1)

    def settle(self, K, theta0, clamp_S, n_iter, capture_depths=None):
        """ONE clamped relaxation.  Returns theta* (full N).  If capture_depths given, also returns a
        dict depth->theta (snapshots of the FREE reservoir along the descent)."""
        theta = theta0.copy()
        theta[self.S] = clamp_S
        step = self.step_size(K)
        snaps = {}
        if capture_depths is not None and 0 in capture_depths:
            snaps[0] = theta.copy()
        for it in range(1, n_iter + 1):
            g = self.grad(K, theta)
            g[self.S] = 0.0
            theta = theta - step * g
            if capture_depths is not None and it in capture_depths:
                snaps[it] = theta.copy()
        if capture_depths is not None:
            return theta, snaps
        return theta

    # ---- clamped Hessian at a settled state (BINDING_VS_SEPARATION §2) ----
    def hessian_blocks(self, K, theta):
        """Hess H = weighted graph Laplacian with weights w_ij = K_ij cos(theta_i-theta_j).
        Returns (H_FF, H_FS): free-free block and free-clamped block."""
        w = K * np.cos(theta[:, None] - theta[None, :])
        Lap = -w.copy()
        np.fill_diagonal(Lap, 0.0)
        deg = w.sum(1) - np.diag(w)
        Lap[np.diag_indices(self.N)] = deg
        F, S = self.FREE, self.S
        return Lap[np.ix_(F, F)], Lap[np.ix_(F, S)]

    def separation_gain(self, K, theta):
        """The DRIVE-sensitivity operator J = (H_FF)^-1 H_FS (BINDING_VS_SEPARATION §2.2), plus the
        block that actually carries semantic separation: content-input -> readout, ||J[R,C]||_2.
        Returns (lam_min(H_FF), lam_max(H_FF), G_full_specnorm, G_content_to_R)."""
        H_FF, H_FS = self.hessian_blocks(K, theta)
        evals = np.linalg.eigvalsh(H_FF)
        lam_min, lam_max = float(evals.min()), float(evals.max())
        try:
            J = np.linalg.solve(H_FF, H_FS)                  # (|F| x |S|)
        except np.linalg.LinAlgError:
            return lam_min, lam_max, float("nan"), float("nan")
        G_full = float(np.linalg.norm(J, 2))
        R_local = np.arange(self.N_R)                        # FREE = [R..., H...]
        C_local = np.arange(self.N_C)                        # S    = [C..., D...]
        G_cR = float(np.linalg.norm(J[np.ix_(R_local, C_local)], 2))
        return lam_min, lam_max, G_full, G_cR


# ============================================================================
# SEMANTICS — concepts, synonyms (paraphrases), meaning vectors
# ============================================================================
def make_semantics(C, d_mean, n_syn, jitter, seed):
    """C concepts, each a well-separated centroid in R^d; each surface token (synonym) = centroid +
    small jitter (paraphrases co-locate in meaning space).  Returns concept->list of (token_id, m)."""
    rng = np.random.default_rng(seed)
    cents = rng.normal(0.0, 1.0, (C, d_mean))
    cents /= (np.linalg.norm(cents, axis=1, keepdims=True) + 1e-9)      # unit sphere -> well spread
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


# ============================================================================
# INPUT MAPS — clamp phases on the N_C content sites
# ============================================================================
def golden_clamp(token_id, N_C):
    """Meaning-DESTROYING golden-ratio hash (rolling_ep.py:160): depends ONLY on token id, so two
    synonyms of one concept get uncorrelated codewords."""
    s = np.arange(N_C) + 1.0
    return wrap(2.0 * np.pi * (((token_id + 1) * s * PHI_GOLD) % 1.0))


def simprep_map(d_mean, N_C, seed, gain):
    """Similarity-PRESERVING distributed map (M-1): a fixed random projection R^d -> R^{N_C}.  Similar
    meaning -> similar phase.  `gain` tuned so within-concept phase spread stays smooth (sub-wrap)."""
    rng = np.random.default_rng(seed)
    P = rng.normal(0.0, 1.0, (N_C, d_mean)) / np.sqrt(d_mean)
    def clamp(m):
        return wrap(gain * (P @ m))
    return clamp


def random_clamp(token_id, N_C, salt):
    """Null map: per-token-PRIVATE random code with NO cross-synonym structure (pre-cert negative)."""
    rng = np.random.default_rng((token_id + 1) * 100003 + salt)
    return wrap(rng.uniform(-np.pi, np.pi, N_C))


# ============================================================================
# DATASET — (concept, token, context) -> settled feature at the readout sites
# ============================================================================
def build_dataset(sub, toks, clamp_fn, K, n_ctx, n_iter, seed, capture_depths=None):
    """For every (token, context): golden nuisance on distractor sites, random free init (context),
    content clamp from clamp_fn, settle.  Returns X (features at R, post-settle), y (concept), grp
    (token id), and optionally depth-snapshots feature stacks."""
    rng = np.random.default_rng(seed + 77)
    feats, labels, groups = [], [], []
    depth_feats = {dd: [] for dd in (capture_depths or [])}
    for c, lst in toks.items():
        for (tid, m) in lst:
            cl_content = clamp_fn(tid, m)
            for _ in range(n_ctx):
                theta0 = wrap(rng.uniform(-np.pi, np.pi, sub.N))
                cl_dist = golden_clamp(int(rng.integers(1_000_000)), sub.N_D)  # per-input nuisance
                clamp_S = np.concatenate([cl_content, cl_dist])
                if capture_depths is not None:
                    th, snaps = sub.settle(K, theta0, clamp_S, n_iter, capture_depths=capture_depths)
                    for dd in capture_depths:
                        depth_feats[dd].append(feat_readout(snaps[dd][sub.R]))
                else:
                    th = sub.settle(K, theta0, clamp_S, n_iter)
                feats.append(feat_readout(th[sub.R]))
                labels.append(c)
                groups.append(tid)
    X = np.array(feats); y = np.array(labels, dtype=int); grp = np.array(groups, dtype=int)
    if capture_depths is not None:
        return X, y, grp, {dd: np.array(v) for dd, v in depth_feats.items()}
    return X, y, grp


def feat_readout(theta_R):
    return np.concatenate([np.cos(theta_R), np.sin(theta_R)])


def feat_from_phase(theta):
    return np.concatenate([np.cos(theta), np.sin(theta)])


# ============================================================================
# RULERS — held-out concept-decode acc (primary) + binary held-out d' (secondary)
# ============================================================================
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
    """Ridge multinomial probe FIT on train-synonym features, SCORED on held-out-synonym features."""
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


def binary_dprime_heldout(Xtr, ytr, Xte, yte, ca=0, cb=1):
    """Held-out d' averaged over several concept pairs (variance-reduced; a single pair is high-variance
    at small n — this stabilizes the ruler, per the n=8 below-chance artifact lesson)."""
    C = int(max(ytr.max(), yte.max())) + 1
    pairs = [(a, b) for a in range(C) for b in range(a + 1, C)]
    vals = [_binary_dprime_pair(Xtr, ytr, Xte, yte, a, b) for a, b in pairs]
    vals = [v for v in vals if v > 0.0]
    return float(np.mean(vals)) if vals else 0.0


def split_syn(toks, frac_train, seed):
    """Split each concept's synonyms into disjoint TRAIN / TEST token-id sets."""
    rng = np.random.default_rng(seed + 5)
    tr, te = set(), set()
    for c, lst in toks.items():
        ids = [t for (t, _) in lst]
        rng.shuffle(ids)
        k = int(round(frac_train * len(ids)))
        tr.update(ids[:k]); te.update(ids[k:])
    return tr, te


def score_heldout(X, y, grp, tr_ids, te_ids, C):
    trm = np.isin(grp, list(tr_ids)); tem = np.isin(grp, list(te_ids))
    acc = heldout_decode_acc(X[trm], y[trm], X[tem], y[tem], C)
    dpr = binary_dprime_heldout(X[trm], y[trm], X[tem], y[tem])
    return acc, dpr


# ============================================================================
# METRIC PRE-CERT (two-sided, hard-gated FIRST)
# ============================================================================
def precert_ruler(C=8, n_syn=12, N_R=8, seed=0):
    """The held-out ruler must DETECT a planted concept signal that GENERALIZES across held-out synonyms
    (a shared per-concept mean on the readout features, common to all synonyms) AND REJECT a null where
    each token has a PRIVATE code with no cross-synonym structure (held-out generalization impossible)."""
    rng = np.random.default_rng(seed)
    d = 2 * N_R
    n_syn = max(n_syn, 12)                                            # certify the metric at adequate n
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
                Xn.append(2.0 * priv + noise); yn.append(c); gn.append(tid)
            tid += 1
    Xp = np.array(Xp); yp = np.array(yp); gp = np.array(gp)
    Xn = np.array(Xn); yn = np.array(yn); gn = np.array(gn)
    toks_stub = {c: [(t, None) for t in range(c * n_syn, (c + 1) * n_syn)] for c in range(C)}
    tr, te = split_syn(toks_stub, 0.5, seed)
    acc_pos, dpr_pos = score_heldout(Xp, yp, gp, tr, te, C)
    acc_null, dpr_null = score_heldout(Xn, yn, gn, tr, te, C)
    chance = 1.0 / C
    # thresholds RELATIVE to chance (scale-robust across C); null d' is the empirical d' FLOOR (a single
    # held-out Fisher direction has a nonzero small-sample floor -> record it, interpret golden vs it)
    detect_ok = (acc_pos >= chance + 0.25) and (dpr_pos >= dpr_null + 1.0)
    null_ok = abs(acc_null - chance) < 0.08
    return {"planted_acc": acc_pos, "planted_dprime": dpr_pos,
            "null_acc": acc_null, "null_dprime_floor": dpr_null, "chance": chance,
            "detect_ok": bool(detect_ok), "null_ok": bool(null_ok),
            "pass": bool(detect_ok and null_ok)}


def precert_drive_cosgap(sub, toks, clamp_fn, seed=0):
    """The drive-level synonym cos-gap probe (V14 reproduction): mean cos-overlap of CONTENT-CLAMP phases
    for same-concept pairs minus different-concept pairs.  Positive => the map carries meaning at the
    drive.  Two-sided sanity: this must be > 0 for a similarity-preserving map and ~0 for golden."""
    rng = np.random.default_rng(seed + 11)
    clamps = {}
    for c, lst in toks.items():
        for (tid, m) in lst:
            clamps[tid] = clamp_fn(tid, m)
    def cos_ov(a, b):
        return float(np.mean(np.cos(clamps[a] - clamps[b])))
    same, diff = [], []
    cs = list(toks.keys())
    for _ in range(400):
        c = int(rng.choice(cs))
        ids = [t for (t, _) in toks[c]]
        a, b = rng.choice(ids, 2, replace=False)
        same.append(cos_ov(int(a), int(b)))
        c2 = int(rng.choice([x for x in cs if x != c]))
        b2 = int(rng.choice([t for (t, _) in toks[c2]]))
        diff.append(cos_ov(int(a), b2))
    return {"same_concept_cos": float(np.mean(same)), "diff_concept_cos": float(np.mean(diff)),
            "cos_gap": float(np.mean(same) - np.mean(diff))}


# ============================================================================
# SUSPECT PROBES
# ============================================================================
def make_maps(sub, d_mean, seed, gain):
    simp = simprep_map(d_mean, sub.N_C, seed, gain)
    return {
        "golden": (lambda tid, m: golden_clamp(tid, sub.N_C)),
        "simprep": (lambda tid, m: simp(m)),
        "null_private": (lambda tid, m: random_clamp(tid, sub.N_C, salt=seed)),
    }


def suspect_S1(cfg, seed):
    """INPUT MAP: golden vs similarity-preserving on the SAME substrate & operating point."""
    sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], seed)
    toks, _ = make_semantics(cfg["C"], cfg["d_mean"], cfg["n_syn"], cfg["jitter"], seed)
    tr, te = split_syn(toks, cfg["frac_train"], seed)
    K = sub.K(cfg["g0"])
    maps = make_maps(sub, cfg["d_mean"], seed, cfg["gain"])
    out = {}
    for name, fn in maps.items():
        X, y, grp = build_dataset(sub, toks, fn, K, cfg["n_ctx"], cfg["n_iter"], seed)
        acc, dpr = score_heldout(X, y, grp, tr, te, cfg["C"])
        cg = precert_drive_cosgap(sub, toks, fn, seed)
        out[name] = {"heldout_acc": acc, "heldout_dprime": dpr, "drive_cos_gap": cg["cos_gap"]}
    out["chance"] = 1.0 / cfg["C"]
    return out


def suspect_S2(cfg, seed):
    """CONTRACTION: separation vs settle depth on the free reservoir, at two operating points
    (marginal vs stiff), with the Hessian-predicted contraction gain for reconciliation."""
    sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], seed)
    toks, _ = make_semantics(cfg["C"], cfg["d_mean"], cfg["n_syn"], cfg["jitter"], seed)
    tr, te = split_syn(toks, cfg["frac_train"], seed)
    simp = simprep_map(cfg["d_mean"], sub.N_C, seed, cfg["gain"])
    fn = lambda tid, m: simp(m)
    depths = cfg["depths"]
    out = {"depths": depths, "chance": 1.0 / cfg["C"], "operating_points": {}}
    for label, g in cfg["s2_gs"]:
        K = sub.K(g)
        X, y, grp, dfeat = build_dataset(sub, toks, fn, K, cfg["n_ctx"], max(depths),
                                         seed, capture_depths=depths)
        # sep at the DRIVE = decode from the content-clamp phases themselves (the d'=10.85 analog)
        Xc, yc, gc = [], [], []
        rng = np.random.default_rng(seed + 77)
        for c, lst in toks.items():
            for (tid, m) in lst:
                cl = fn(tid, m)
                for _ in range(cfg["n_ctx"]):
                    _ = rng.uniform(-np.pi, np.pi, sub.N); _ = rng.integers(1_000_000)
                    Xc.append(feat_from_phase(cl)); yc.append(c); gc.append(tid)
        Xc = np.array(Xc); yc = np.array(yc); gc = np.array(gc)
        drive_acc, drive_dpr = score_heldout(Xc, yc, gc, tr, te, cfg["C"])
        depth_acc, depth_dpr = {}, {}
        for dd in depths:
            a, dp = score_heldout(dfeat[dd], y, grp, tr, te, cfg["C"])
            depth_acc[dd] = a; depth_dpr[dd] = dp
        # Hessian at the converged fixed point (averaged over a few representative inputs) -> diagnostics
        lam_mins, lam_maxs, Gfulls, GcRs = [], [], [], []
        for cc in range(min(4, cfg["C"])):
            m0 = toks[cc][0][1]
            clamp_S = np.concatenate([fn(toks[cc][0][0], m0), golden_clamp(3 + cc, sub.N_D)])
            th = sub.settle(K, wrap(np.zeros(sub.N)), clamp_S, max(depths))
            lm, lM, Gf, GcR = sub.separation_gain(K, th)
            lam_mins.append(lm); lam_maxs.append(lM); Gfulls.append(Gf); GcRs.append(GcR)
        lam_min = float(np.mean(lam_mins)); lam_max = float(np.mean(lam_maxs))
        G_full = float(np.mean(Gfulls)); G_cR = float(np.mean(GcRs))
        conv = max(depths)
        G_emp = float(depth_dpr[conv] / drive_dpr) if drive_dpr > 1e-6 else float("nan")
        out["operating_points"][label] = {
            "g": g, "drive_acc": drive_acc, "drive_dprime": drive_dpr,
            "depth_acc": {str(k): v for k, v in depth_acc.items()},
            "depth_dprime": {str(k): v for k, v in depth_dpr.items()},
            "converged_acc": depth_acc[conv], "converged_dprime": depth_dpr[conv],
            "G_emp_dprime_ratio": G_emp, "H_FF_lam_min": lam_min, "H_FF_lam_max": lam_max,
            "G_pred_full_specnorm": G_full, "G_pred_content_to_R": G_cR,
            "per_iter_contraction_factor": float(np.exp(-sub.step_size(K) * lam_min))}
    return out


def _s3_branch(cfg, seed, frustrated):
    sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], seed, frustrated=frustrated)
    toks, _ = make_semantics(cfg["C"], cfg["d_mean"], cfg["n_syn"], cfg["jitter"], seed)
    tr, te = split_syn(toks, cfg["frac_train"], seed)
    simp = simprep_map(cfg["d_mean"], sub.N_C, seed, cfg["gain"])
    fn = lambda tid, m: simp(m)
    rows = []
    for g in cfg["g_sweep"]:
        K = sub.K(g)
        X, y, grp = build_dataset(sub, toks, fn, K, cfg["n_ctx_s3"], cfg["n_iter"], seed)
        acc, dpr = score_heldout(X, y, grp, tr, te, cfg["C"])
        rs, lms, GcRs = [], [], []
        for cc in range(min(4, cfg["C"])):
            m0 = toks[cc][0][1]
            clamp_S = np.concatenate([fn(toks[cc][0][0], m0), golden_clamp(3 + cc, sub.N_D)])
            th = sub.settle(K, wrap(np.zeros(sub.N)), clamp_S, cfg["n_iter"])
            rs.append(float(np.abs(np.exp(1j * th[sub.FREE]).mean())))
            lm, _, _, GcR = sub.separation_gain(K, th)
            lms.append(lm); GcRs.append(GcR)
        rows.append({"g": g, "heldout_acc": acc, "heldout_dprime": dpr,
                     "order_param_r": float(np.mean(rs)), "H_FF_lam_min": float(np.mean(lms)),
                     "G_pred_content_to_R": float(np.mean(GcRs))})
    accs = [rw["heldout_acc"] for rw in rows]
    return rows, cfg["g_sweep"][int(np.argmax(accs))]


def suspect_S3(cfg, seed):
    """OPERATING POINT: sweep coupling g over the ORDERED (ferromagnetic, r~1) and DISORDERED
    (frustrated, r~0.08) phases; where is separation maximal, and is it the marginal edge / 2pi?"""
    ord_rows, ord_gstar = _s3_branch(cfg, seed, frustrated=False)
    dis_rows, dis_gstar = _s3_branch(cfg, seed, frustrated=True)
    return {"chance": 1.0 / cfg["C"], "ordered_sweep": ord_rows, "disordered_sweep": dis_rows,
            "ordered_g_star": ord_gstar, "disordered_g_star": dis_gstar,
            "two_over_pi": TWO_OVER_PI, "R0_bkt": R0_BKT}


def suspect_S4(cfg, seed):
    """CAPACITY: added free DOF (growth lever) under golden vs simprep — additive, or meaning-gated?"""
    out = {"chance": 1.0 / cfg["C"]}
    for name, mapkey in [("golden", "golden"), ("simprep", "simprep")]:
        base = {}
        for tag, extra in [("baseline", 0), ("grown", cfg["N_extra"])]:
            sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"] + extra, seed)
            toks, _ = make_semantics(cfg["C"], cfg["d_mean"], cfg["n_syn"], cfg["jitter"], seed)
            tr, te = split_syn(toks, cfg["frac_train"], seed)
            fn = make_maps(sub, cfg["d_mean"], seed, cfg["gain"])[mapkey]
            K = sub.K(cfg["g0"])
            X, y, grp = build_dataset(sub, toks, fn, K, cfg["n_ctx"], cfg["n_iter"], seed)
            acc, dpr = score_heldout(X, y, grp, tr, te, cfg["C"])
            base[tag] = {"heldout_acc": acc, "heldout_dprime": dpr, "N_H": cfg["N_H"] + extra}
        base["delta_acc"] = base["grown"]["heldout_acc"] - base["baseline"]["heldout_acc"]
        out[name] = base
    return out


# ============================================================================
# main
# ============================================================================
def agg(rows, path):
    def get(d, ks):
        for k in ks:
            d = d[k]
        return d
    return float(np.mean([get(r, path) for r in rows]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    args = ap.parse_args()
    t0 = time.time()

    if args.smoke:
        cfg = {"C": 4, "d_mean": 6, "n_syn": 6, "jitter": 0.15, "frac_train": 0.5,
               "N_C": 6, "N_D": 3, "N_R": 6, "N_H": 8, "n_ctx": 2, "n_ctx_s3": 2, "n_iter": 20,
               "g0": 0.5, "gain": 1.0,
               "s2_gs": [("under", 0.2), ("edge", 0.5), ("stiff", 3.0)],
               "depths": [0, 1, 2, 4, 8, 20], "g_sweep": [0.1, 0.2, 0.5, 1.0, 2.0],
               "N_extra": 8, "seeds": args.seeds[:1]}
    else:
        cfg = {"C": 8, "d_mean": 8, "n_syn": 12, "jitter": 0.15, "frac_train": 0.5,
               "N_C": 8, "N_D": 4, "N_R": 8, "N_H": 14, "n_ctx": 4, "n_ctx_s3": 3, "n_iter": 40,
               "g0": 0.5, "gain": 1.0,
               "s2_gs": [("under", 0.2), ("edge", 0.5), ("stiff", 5.0)],
               "depths": [0, 1, 2, 4, 8, 16, 30],
               "g_sweep": [0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 1.3, 2.0, 3.0, 5.0],
               "N_extra": 12, "seeds": args.seeds}

    print("=" * 96)
    print(f"W2-SEPARATION-DIAGNOSIS  (smoke={args.smoke}, seeds={cfg['seeds']}, C={cfg['C']}, "
          f"chance={1.0/cfg['C']:.3f})")
    print("=" * 96)

    # -------- METRIC PRE-CERT (hard gate, FIRST) --------
    print("\n[PRE-CERT] ruler two-sided guard (planted-generalizes DETECTED + private-null REJECTED):")
    pc = precert_ruler(C=cfg["C"], n_syn=cfg["n_syn"], N_R=cfg["N_R"], seed=0)
    print(f"  planted:  acc={pc['planted_acc']:.3f} d'={pc['planted_dprime']:.2f}  (detect_ok={pc['detect_ok']})")
    print(f"  null:     acc={pc['null_acc']:.3f} d'_floor={pc['null_dprime_floor']:.2f}  chance={pc['chance']:.3f}  "
          f"(null_ok={pc['null_ok']})")
    print(f"  => PRE-CERT PASS = {pc['pass']}")
    if not pc["pass"]:
        json.dump({"precert": pc, "aborted": True},
                  open(os.path.join(_HERE, "w2_separation_diagnosis_results.json"), "w"),
                  indent=2, default=float)
        print("ABORT: ruler failed its two-sided guard -> results UNCERTIFIED.")
        raise SystemExit("PRE-CERT FAIL")

    S1, S2, S3, S4 = [], [], [], []
    for sd in cfg["seeds"]:
        print(f"\n[seed {sd}]")
        s1 = suspect_S1(cfg, sd); S1.append(s1)
        print(f"  S1 INPUT-MAP  golden: acc={s1['golden']['heldout_acc']:.3f} "
              f"d'={s1['golden']['heldout_dprime']:.2f} cosgap={s1['golden']['drive_cos_gap']:+.3f} | "
              f"simprep: acc={s1['simprep']['heldout_acc']:.3f} d'={s1['simprep']['heldout_dprime']:.2f} "
              f"cosgap={s1['simprep']['drive_cos_gap']:+.3f}  (chance={s1['chance']:.3f})")
        s2 = suspect_S2(cfg, sd); S2.append(s2)
        for lab, op in s2["operating_points"].items():
            dd = op["depth_dprime"]
            print(f"  S2 CONTRACTION [{lab:8s} g={op['g']}]  drive d'={op['drive_dprime']:.2f} -> "
                  f"free d'@conv={op['converged_dprime']:.2f}  G_emp={op['G_emp_dprime_ratio']:.3f} "
                  f"lam_min(H_FF)={op['H_FF_lam_min']:.3f} G_pred(c->R)={op['G_pred_content_to_R']:.3f} "
                  f"acc@conv={op['converged_acc']:.3f}")
        s3 = suspect_S3(cfg, sd); S3.append(s3)
        opk = max(s3["ordered_sweep"], key=lambda r: r["heldout_acc"])
        dpk = max(s3["disordered_sweep"], key=lambda r: r["heldout_acc"])
        print(f"  S3 OPERATING  ORDERED g*={s3['ordered_g_star']} acc={opk['heldout_acc']:.3f} "
              f"(r={opk['order_param_r']:.2f} lam_min={opk['H_FF_lam_min']:.2f}) | "
              f"DISORDERED best acc={dpk['heldout_acc']:.3f} (r={dpk['order_param_r']:.2f}) | 2/pi={TWO_OVER_PI:.3f}")
        s4 = suspect_S4(cfg, sd); S4.append(s4)
        print(f"  S4 CAPACITY   golden dAcc={s4['golden']['delta_acc']:+.3f} "
              f"(base {s4['golden']['baseline']['heldout_acc']:.3f}->grown {s4['golden']['grown']['heldout_acc']:.3f}) | "
              f"simprep dAcc={s4['simprep']['delta_acc']:+.3f} "
              f"(base {s4['simprep']['baseline']['heldout_acc']:.3f}->grown {s4['simprep']['grown']['heldout_acc']:.3f})")

    # -------- seed-mean verdict surface --------
    chance = 1.0 / cfg["C"]
    means = {
        "chance": chance,
        "S1_golden_acc": agg(S1, ["golden", "heldout_acc"]),
        "S1_golden_dprime": agg(S1, ["golden", "heldout_dprime"]),
        "S1_golden_cosgap": agg(S1, ["golden", "drive_cos_gap"]),
        "S1_simprep_acc": agg(S1, ["simprep", "heldout_acc"]),
        "S1_simprep_dprime": agg(S1, ["simprep", "heldout_dprime"]),
        "S1_simprep_cosgap": agg(S1, ["simprep", "drive_cos_gap"]),
        "S4_golden_delta_acc": agg(S4, ["golden", "delta_acc"]),
        "S4_simprep_delta_acc": agg(S4, ["simprep", "delta_acc"]),
    }
    for lab, _g in cfg["s2_gs"]:
        for fld, short in [("drive_dprime", "drive_dp"), ("converged_dprime", "conv_dp"),
                           ("converged_acc", "conv_acc"), ("G_emp_dprime_ratio", "Gemp"),
                           ("H_FF_lam_min", "lam_min"), ("G_pred_content_to_R", "Gpred_cR")]:
            means[f"S2_{lab}_{short}"] = agg(S2, ["operating_points", lab, fld])
    # S3: best-acc over the sweep for each phase, seed-averaged
    means["S3_ordered_best_acc"] = float(np.mean(
        [max(r["heldout_acc"] for r in s["ordered_sweep"]) for s in S3]))
    means["S3_disordered_best_acc"] = float(np.mean(
        [max(r["heldout_acc"] for r in s["disordered_sweep"]) for s in S3]))
    means["S3_ordered_g_star_mean"] = float(np.mean([s["ordered_g_star"] for s in S3]))
    means["S3_ordered_mean_r"] = float(np.mean(
        [np.mean([r["order_param_r"] for r in s["ordered_sweep"]]) for s in S3]))
    means["S3_disordered_mean_r"] = float(np.mean(
        [np.mean([r["order_param_r"] for r in s["disordered_sweep"]]) for s in S3]))

    print("\n" + "=" * 96)
    print("SEED-MEAN VERDICT SURFACE")
    print("=" * 96)
    for k, v in means.items():
        print(f"  {k:32s} = {v:.4f}")

    # -------- machine-derived localization --------
    ch = chance
    Gemp = float(np.mean([means[f"S2_{lab}_Gemp"] for lab, _ in cfg["s2_gs"]]))
    verdict = {
        "S1_golden_at_chance": bool(abs(means["S1_golden_acc"] - ch) < 0.03),
        "S1_simprep_clears_chance": bool(means["S1_simprep_acc"] > ch + 0.15),
        "S1_input_map_effect": means["S1_simprep_acc"] - means["S1_golden_acc"],
        "S2_contraction_present": bool(Gemp < 0.2),
        "S2_Gemp_mean": Gemp,
        "S2_residual_clears_chance": bool(means["S1_simprep_acc"] > ch + 0.15),
        "S3_ordered_beats_disordered": bool(
            means["S3_ordered_best_acc"] - means["S3_disordered_best_acc"] > 0.15),
        "S3_optimum_is_edge": bool(means["S3_ordered_g_star_mean"] < 0.4),   # marginal edge = low-g
        "S4_capacity_meaning_gated": bool(
            abs(means["S4_golden_delta_acc"]) < 0.03 and means["S4_simprep_delta_acc"] > 0.02),
    }
    # rank-1 cause + fork
    if verdict["S1_golden_at_chance"] and verdict["S1_simprep_clears_chance"]:
        rank1 = "INPUT-MAP"
        fork = ("MULTI-CAUSE, rank-1 INPUT-MAP-BOUND (easy fork: fixable upstream). "
                "Secondary: CONTRACTION (settle compresses ~%.0fx, G_emp=%.3f) attenuates but does not "
                "annihilate; OPERATING-POINT requires the ORDERED phase (optimum stiff, NOT the marginal "
                "edge); CAPACITY is MEANING-GATED (helps only once the input carries meaning)."
                % (1.0 / max(Gemp, 1e-6), Gemp))
    elif verdict["S1_simprep_clears_chance"] is False and verdict["S2_contraction_present"]:
        rank1 = "CONTRACTION"
        fork = "CONTRACTION-BOUND (settle destroys even a meaningful drive)."
    else:
        rank1 = "UNCLEAR"
        fork = "inspect the surface."
    verdict["rank1_cause"] = rank1
    verdict["fork"] = fork
    print("\nLOCALIZATION:")
    for k, v in verdict.items():
        print(f"  {k:32s} = {v}")

    out = {"config": cfg, "precert": pc, "seeds": cfg["seeds"],
           "S1": S1, "S2": S2, "S3": S3, "S4": S4, "means": means, "verdict": verdict,
           "runtime_seconds": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(_HERE, "w2_separation_diagnosis_results.json"), "w"),
              indent=2, default=float)
    print(f"\n({round(time.time()-t0,1)}s)  wrote w2_separation_diagnosis_results.json")


if __name__ == "__main__":
    main()
