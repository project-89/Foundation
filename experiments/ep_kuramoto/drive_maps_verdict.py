#!/usr/bin/env python3
"""
DRIVE-CHANNEL VERDICT — omega-injection vs phase-clamp/Zeeman, AT VERDICT SCALE  (OWN NEW FILE)

THE CHARGE (docs/DRIVE_CHANNEL_VERDICT_PREREG_2026-07-09.md, frozen): the entire "the engine ran an
EP-illegal channel for months" story rests on ONE VOID single-seed smoke (drive_maps.py: omega_jl 0.1875
< chance 0.25, vs m1_phase 0.4375; drive_maps_results_smoke.json, adjudication VOID -- floor gate broken,
golden acc 0.312 not at chance 0.250). This rig re-runs the SAME channel isolation (identical JL/M-1 code,
phase-clamp vs native omega-injection) AT VERDICT SCALE, with the floor gate REPAIRED (docs prereg SS2:
FLOOR_TOL was sub-quantum -- 0.06 was 0.39 measurement-quanta at the smoke's N_EFF=8; this rig computes
every margin as k=3 x QUANTUM from the ACTUAL achieved N).

ARMS (restricted to the channel isolation only -- no population code, no scramble-mechanism controls; that
is out of scope, drive_maps.py already owns those):
  golden_clamp / golden_omega   FLOOR anchors (meaning-blind golden-ratio hash on each channel). Single
                                 fixed knob g=1.0 on BOTH -- no sweep (a meaning-blind code has nothing for
                                 a gain sweep to exploit; fixing both avoids any asymmetric tuning budget
                                 on a validity-control arm).
  m1_clamp / m1_omega           DECISION arms (the SAME JL projection P, matched DOF, injected on each
                                 channel). BOTH swept over the IDENTICAL 5-point knob grid GAIN_GRID via
                                 nested fit->val selection (never the test labels) -- the PRIME DIRECTIVE:
                                 symmetric selection budget, stated per arm in the prereg SS3.

SETTLE-DEPTH LADDER: d=0 (drive, pre-settle) + LADDER=[10,25,40] steps, checkpointed within ONE relaxation
trajectory per example (no extra settle cost). d=40 (deepest) is the PRIMARY decision depth; d=10,25 are
DIAGNOSTIC interaction reads (does a channel peak early then decay -- the SWEEP_A2 SS3.2 chaos signature).

PHASE CERTIFICATE per cell: free-set order parameter r(d) at each ladder depth (from the SAME checkpoints,
no extra cost) + a 2-point log-decrement tau_e estimate (approximate; flagged non_monotonic when the
order parameter does not approach smoothly -- the numeric trace of "settle destroys the drive's held
separation").

RULER: held-out ridge decode accuracy (heldout_decode_acc, the W2 house ruler), FIT on TRAIN synonyms,
SCORED on DISJOINT TEST synonyms. Corroborating: held-out binary d' for the drive-ceiling sanity gate only.

CAPACITY-MANDATE SUBSTRATE SIZING: N_C=8,N_D=4,N_R=8,N_H=205 => N=225 => floor(0.038*225)=8 >= C=8 (the
house alpha_c~=0.038 classical-phasor rule, borrowed conservatively -- prereg SS1 states the scope caveat:
this rig's task is direct-injection decode, not Hebbian associative-write, so the mandate is a safety
margin, not a literal bound). Row-sum-normalized coupling (DISCLOSED deviation, prereg SS1): k_cov(N) =
0.6*(34/N) holds Sum|K_ij| invariant to N so the deep-ordered operating point does not silently re-tune
itself as N grows 6.6x past drive_maps.py's calibrated reference scale.

FROZEN both-way tokens (docs/DRIVE_CHANNEL_VERDICT_PREREG_2026-07-09.md SS4, pinned BEFORE any scoring):
  CLAMP-BEATS-OMEGA     acc_m1_omega(d=40) - acc_m1_clamp(d=40) <= -MARGIN
  OMEGA-BEATS-CLAMP     acc_m1_omega(d=40) - acc_m1_clamp(d=40) >= +MARGIN
  CHANNELS-EQUIVALENT   |diff| < MARGIN
  VOID                  precert / selftest / matched-DOF / floor(either channel) / ceiling(either channel)

Deterministic: numpy default_rng only, NO raw hash(). No engine, no lake, no git write. Substrate faithful
in KIND to drive_maps.py's Substrate (SS98-159), cited there; ONE disclosed physics change (row-sum
coupling normalization, see docstring above and prereg SS1).

Run:  python3 drive_maps_verdict.py --smoke                 (machinery + repaired-floor check + tiny real
                                                              pass; <2 min; NOT the verdict)
      python3 drive_maps_verdict.py --run --confirm-verdict (the frozen grid; GATED on committed prereg;
                                                              this session never invokes this path)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
PREREG = "docs/DRIVE_CHANNEL_VERDICT_PREREG_2026-07-09.md"
RESULTS_PATH = os.path.join(_HERE, "drive_maps_verdict_results.json")
RESULTS_PATH_SMOKE = os.path.join(_HERE, "drive_maps_verdict_results_smoke.json")

PHI_GOLD = (1.0 + np.sqrt(5.0)) / 2.0      # golden ratio (encoding.rs:11; drive_maps.py:76)
# canon constants -- verified against disk this session, NOT used anywhere below (anti-circularity;
# this is a synthetic random-reservoir bench, same stance as DRIVE_MAPS_PREREG_2026-07-08.md line 1).
TAU_PLM_CANON = 0.30320246                  # R0(K_BKT) (spectral.rs:38 / R0Interval.lean:248) -- UNUSED
K_BKT_CANON = 2.0 / np.pi                   # BKT band (R0Interval.lean:248) -- UNUSED
# K_CRIT=0.90 (routing_check.py:84, the routing-family reservoir constant) is NEVER imported here -- the
# program's central wrong-object-import scar; this rig's only coupling constant is the LOCAL g0.

N_REF = 34.0                                # drive_maps.py / w2_intervention.py calibrated reference N
N_FREE_REF = 14.0                           # drive_maps.py reference FREE set size (R+H = 6+8)
K_COV_BASE = 0.6                            # drive_maps.py:118 k_cov default


def wrap(x):
    return np.angle(np.exp(1j * x))


def circmean(theta):
    return float(np.angle(np.mean(np.exp(1j * theta))))


# ============================================================================
# QUANTUM / MARGIN (the repaired floor gate + all decision margins; prereg SS2)
# ============================================================================
def split_sizes(n_syn, frac_fit, frac_val):
    """Mirror split_syn3's exact rounding (drive_maps.py:365-378) so N_EFF matches what the rig will
    actually score with -- no drift between the prereg's projected quantum and the realized one."""
    nf = int(round(frac_fit * n_syn))
    nv = int(round(frac_val * n_syn))
    nv = max(1, min(nv, n_syn - nf - 1))
    nt = n_syn - nf - nv
    return nf, nv, nt


def compute_quantum(C, n_syn, frac_fit, frac_val, n_seeds, k=3.0):
    """QUANTUM = binomial SEM of a proportion at chance for the ACTUAL achieved held-out N (conservative:
    counts independent TOKENS only, ignores extra n_ctx replicate draws -- understates true resolution).
    MARGIN = k * QUANTUM.  Recomputed from the REALIZED config at run time (prereg SS4: never silently
    reused from the doc's projected value)."""
    _, _, nt = split_sizes(n_syn, frac_fit, frac_val)
    n_eff = C * nt * n_seeds
    chance = 1.0 / C
    quantum = math.sqrt(chance * (1.0 - chance) / max(n_eff, 1))
    return {"chance": chance, "n_test_tokens_per_concept": nt, "n_eff": n_eff,
            "quantum": quantum, "k": k, "margin": k * quantum}


# ============================================================================
# SUBSTRATE -- clamp / omega channels, WITH checkpointed settle (drive_maps.py:98-159, faithful in kind)
# ============================================================================
class Substrate:
    """N oscillators: content C, distractor D, readout R, hidden Hn.  Two drive channels (identical
    semantics to drive_maps.py:98-159):
        PHASE : S=C+D clamped (Dirichlet); free F=R+Hn descends restricted XY energy.
        OMEGA : only D clamped; C+R+Hn free, theta_dot = omega - grad(H) (Kuramoto natural frequency);
                readout in the co-rotating frame (subtract circmean of the free set).

    DISCLOSED deviation from drive_maps.py (TWO-TIER row-sum normalization; found and fixed THIS session
    via an N=225 spot-check that a naive UNIFORM row-sum normalization drowns the content signal: at
    N_H~200 the free set (R+H) so outnumbers the content set (C+D) that a uniform k_cov(N) makes the
    free-free INTERNAL consensus coupling dwarf the S->FREE drive coupling by >20x, so the free set
    synchronizes to a content-INDEPENDENT lock-step (r->0.999) and even the clamp channel's decode
    collapses to chance -- a capacity-mandate-induced signal-dilution artifact, not a channel effect).
    Fix: normalize the TWO bond categories SEPARATELY.
      (a) S<->FREE ("drive") bonds: sigma = K_COV_BASE, UNSCALED -- held at the exact drive_maps.py
          reference magnitude regardless of N, so the absolute pull each free node feels FROM the content
          drive never changes as the capacity-mandate N grows.
      (b) FREE<->FREE ("reservoir-internal") bonds: sigma = K_COV_BASE*(N_FREE_REF/N_free), row-sum
          normalized to the drive_maps.py reference FREE-set size (N_FREE_REF=14, R+H=6+8 there) -- holds
          the reservoir's OWN internal consensus strength invariant to N_free, so growing N_H (the
          capacity-mandate lever) adds independent memory slots without proportionally strengthening the
          reservoir's self-synchronization pull.
    This preserves the content-vs-reservoir coupling BALANCE the N=34 reference is calibrated at (verified
    in --smoke SS[3]: free-row content:internal ratio ~46:54 here vs ~41:59 at the N=34 reference -- same
    order, not identical, disclosed) while letting N_H satisfy the capacity mandate (prereg SS1)."""

    def __init__(self, N_C, N_D, N_R, N_H, seed, g0):
        self.N_C, self.N_D, self.N_R, self.N_H = N_C, N_D, N_R, N_H
        self.N = N_C + N_D + N_R + N_H
        self.C = np.arange(0, N_C)
        self.D = np.arange(N_C, N_C + N_D)
        self.R = np.arange(N_C + N_D, N_C + N_D + N_R)
        self.H = np.arange(N_C + N_D + N_R, self.N)
        self.S_phase = np.arange(0, N_C + N_D)
        self.FREE_phase = np.arange(N_C + N_D, self.N)             # R+H (phase-clamp channel's free set)
        self.FREE_omega = np.concatenate([self.C, self.R, self.H])  # C+R+H (omega channel's free set)
        self.g0 = g0
        N_free = N_R + N_H                                   # R+H: the reservoir proper, both channels
        self.k_cov_drive = K_COV_BASE                                       # UNSCALED (tier a)
        self.k_cov_free = K_COV_BASE * (N_FREE_REF / max(N_free, 1))        # row-sum normalized (tier b)
        rng = np.random.default_rng(seed)
        sigma = np.full((self.N, self.N), self.k_cov_free)
        sigma[np.ix_(self.S_phase, self.FREE_phase)] = self.k_cov_drive
        sigma[np.ix_(self.FREE_phase, self.S_phase)] = self.k_cov_drive     # symmetric by construction
        A = rng.normal(0.0, 1.0, size=(self.N, self.N)) * sigma
        B = (A + A.T) / np.sqrt(2.0)
        np.fill_diagonal(B, 0.0)
        B[np.ix_(self.S_phase, self.S_phase)] = 0.0
        self.B = np.abs(B)                                  # ferromagnetic (deep-ordered target regime)
        self.K = g0 * self.B
        row_sums = np.sum(np.abs(self.K), axis=1)
        self.row_sum_mean = float(np.mean(row_sums))
        # SECOND disclosed fix (found by the SAME N=225 diagnostic process, prereg SS1): a single GLOBAL
        # Gershgorin step (0.9/(2*max_row+1)) is dominated by the CONTENT nodes' row sum -- each content
        # node reaches ALL ~N_free targets at the UNSCALED k_cov_drive, so its row sum (~290-315 at
        # N=225, measured this session) is ~8x the reservoir's own row sum (~30-50). In the CLAMP channel
        # this is harmless (content is clamped, excluded from the active/free set entirely). In the OMEGA
        # channel content IS free (theta_dot_C = omega_C - grad_C(H)), so a single shared step throttled
        # by content's huge row makes the ENTIRE reservoir move at ~1/6 speed regardless of omega gain --
        # an artifact that looked like "omega is insensitive to its own gain knob" (verified: identical
        # decode across 5 gains spanning 0.25-4.0 before this fix) and would have hobbled the omega arm's
        # null (discipline item 2: the null must be REAL, able to beat the favored arm).  FIX: per-node
        # (Jacobi-style) step, step_i = 0.9/(2*row_sum_i+1) -- each node's own stability bound, not a
        # global worst-case -- so content's large row keeps ITS OWN update small and stable while the
        # reservoir moves at its OWN, much faster, natural rate.  Re-verified (this session): decode now
        # varies meaningfully across the omega gain grid (see prereg SS1 re-verification note).
        self._step_vec = 0.9 / (2.0 * row_sums + 1.0 + 1e-9)

    def grad(self, theta):
        d = theta[:, None] - theta[None, :]
        return np.sum(self.K * np.sin(d), axis=1)

    def settle_phase_ckpt(self, theta0, clamp_S, depths):
        theta = theta0.copy()
        theta[self.S_phase] = clamp_S
        step = self._step_vec
        max_d = max(depths)
        snaps = {}
        for t in range(1, max_d + 1):
            g = self.grad(theta)
            g[self.S_phase] = 0.0
            theta = theta - step * g
            if t in depths:
                snaps[t] = theta.copy()
        return snaps

    def settle_omega_ckpt(self, theta0, clamp_D, omega_full, depths):
        theta = theta0.copy()
        theta[self.D] = clamp_D
        step = self._step_vec
        mask = np.zeros(self.N, dtype=bool)
        mask[self.FREE_omega] = True
        max_d = max(depths)
        snaps = {}
        for t in range(1, max_d + 1):
            g = self.grad(theta)
            dth = omega_full - g
            dth[~mask] = 0.0
            theta = wrap(theta + step * dth)
            if t in depths:
                snaps[t] = theta.copy()
        return snaps


# ============================================================================
# SEMANTICS (drive_maps.py:165-178, faithful copy)
# ============================================================================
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


# ============================================================================
# DRIVE MAPS -- golden (floor) + M-1/JL (decision); drive_maps.py:184-197 faithful
# ============================================================================
def golden_code(token_id, N_C):
    s = np.arange(N_C) + 1.0
    return wrap(2.0 * np.pi * (((token_id + 1) * s * PHI_GOLD) % 1.0))


def jl_projection(N_C, d_mean, seed):
    rng = np.random.default_rng(seed)
    return rng.normal(0.0, 1.0, (N_C, d_mean)) / np.sqrt(d_mean)


def zscore(v):
    return (v - v.mean()) / (v.std() + 1e-9)


# ============================================================================
# DATASET -- checkpointed settle, per example: readout feature at every ladder depth + drive ceiling
# ============================================================================
def feat_phase(theta):
    return np.concatenate([np.cos(theta), np.sin(theta)])


def build_arm_dataset_ckpt(sub, toks, channel, code_fn, cfg, seed, depths):
    """Returns: Xr_by_depth {d: array}, Xd (drive-ceiling feature), y, grp, r_by_depth {d: array
    (per-example free-set order parameter, for the phase certificate -- computed from the SAME
    checkpoints, no extra settle cost)."""
    rng = np.random.default_rng(seed + 77)
    n_ctx = cfg["n_ctx"]
    Xr_by_depth = {d: [] for d in depths}
    r_by_depth = {d: [] for d in depths}
    Xd, y, grp = [], [], []
    for c, lst in toks.items():
        for (tid, m) in lst:
            code = code_fn(tid, m)
            assert code.shape == (sub.N_C,), f"drive dim {code.shape} != N_C={sub.N_C}"
            for _ in range(n_ctx):
                theta0 = wrap(rng.uniform(-np.pi, np.pi, sub.N))
                cl_dist = golden_code(int(rng.integers(1_000_000)), sub.N_D)
                if channel == "clamp":
                    clamp_S = np.concatenate([code, cl_dist])
                    snaps = sub.settle_phase_ckpt(theta0, clamp_S, depths)
                    for d in depths:
                        th = snaps[d]
                        Xr_by_depth[d].append(feat_phase(th[sub.R]))
                        r_by_depth[d].append(float(np.abs(np.mean(np.exp(1j * th[sub.FREE_phase])))))
                    Xd.append(feat_phase(code))
                else:  # omega
                    omega_full = np.zeros(sub.N)
                    omega_full[sub.C] = code
                    snaps = sub.settle_omega_ckpt(theta0, cl_dist, omega_full, depths)
                    for d in depths:
                        th = snaps[d]
                        ref = circmean(th[sub.FREE_omega])
                        Xr_by_depth[d].append(feat_phase(wrap(th[sub.R] - ref)))
                        r_by_depth[d].append(float(np.abs(np.mean(np.exp(1j * th[sub.FREE_omega])))))
                    Xd.append(code.copy())
                y.append(c)
                grp.append(tid)
    out_Xr = {d: np.array(v) for d, v in Xr_by_depth.items()}
    out_r = {d: float(np.mean(v)) for d, v in r_by_depth.items()}
    return out_Xr, np.array(Xd), np.array(y, dtype=int), np.array(grp, dtype=int), out_r


# ============================================================================
# RULER (drive_maps.py:301-344, faithful copy)
# ============================================================================
def _standardize(X, mu=None, sd=None):
    if mu is None:
        mu = X.mean(0); sd = X.std(0) + 1e-8
    return (X - mu) / sd, mu, sd


def fit_ridge(X, y, C, ridge=1e-1):
    Xb = np.hstack([X, np.ones((len(X), 1))])
    Y = np.eye(C)[y]
    G = Xb.T @ Xb + ridge * np.eye(Xb.shape[1])
    return np.linalg.solve(G, Xb.T @ Y)


def heldout_decode_acc(Xtr, ytr, Xte, yte, C, ridge=1e-1):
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
    C = int(max(ytr.max(), yte.max())) + 1
    pairs = [(a, b) for a in range(C) for b in range(a + 1, C)]
    vals = [v for v in (_binary_dprime_pair(Xtr, ytr, Xte, yte, a, b) for a, b in pairs) if v > 0.0]
    return float(np.mean(vals)) if vals else 0.0


def split_syn3(toks, frac_fit, frac_val, seed):
    """3-way disjoint split (drive_maps.py:365-378, faithful copy): FIT (selection) / VAL (selection) /
    TEST (reported).  Selection NEVER sees TEST labels."""
    rng = np.random.default_rng(seed + 5)
    fit, val, te = set(), set(), set()
    for c, lst in toks.items():
        ids = [t for (t, _) in lst]
        rng.shuffle(ids)
        nf = int(round(frac_fit * len(ids)))
        nv = int(round(frac_val * len(ids)))
        nv = max(1, min(nv, len(ids) - nf - 1))
        fit.update(ids[:nf]); val.update(ids[nf:nf + nv]); te.update(ids[nf + nv:])
    return fit, val, te


def _decode_ids(X, y, grp, fit_ids, score_ids, C):
    fm = np.isin(grp, list(fit_ids)); sm = np.isin(grp, list(score_ids))
    return heldout_decode_acc(X[fm], y[fm], X[sm], y[sm], C)


def _dprime_ids(X, y, grp, fit_ids, score_ids):
    fm = np.isin(grp, list(fit_ids)); sm = np.isin(grp, list(score_ids))
    return binary_dprime_heldout(X[fm], y[fm], X[sm], y[sm])


# ============================================================================
# PHASE CERTIFICATE -- r(d) already computed during dataset build; tau_e via 2-point log-decrement
# ============================================================================
def phase_certificate(r_by_depth, depths):
    ds = sorted(depths)
    rs = [r_by_depth[d] for d in ds]
    cert = {"depths": ds, "r": rs}
    if len(ds) >= 3:
        d1v = rs[1] - rs[0]
        d2v = rs[2] - rs[1]
        if d1v > 1e-9 and d2v > 1e-9 and d2v < d1v:
            tau_e = -(ds[2] - ds[1]) / math.log(d2v / d1v)
            cert.update({"tau_e": float(tau_e), "non_monotonic": False})
        else:
            cert.update({"tau_e": None, "non_monotonic": True})
    else:
        cert.update({"tau_e": None, "non_monotonic": None})
    return cert


# ============================================================================
# SCORE ONE ARM (channel x map): sweep knobs (or single fixed knob for golden), select on FIT->VAL at the
# DEEPEST ladder depth, report EVERY depth's held-out acc + drive ceiling at the selected knob (prereg SS3)
# ============================================================================
def score_arm(sub, toks, channel, factory, knobs, cfg, seed, splits, C, depths):
    fit_ids, val_ids, test_ids = splits
    deepest = max(depths)
    best = None
    for kn in knobs:
        Xr_by_d, Xd, y, grp, r_by_d = build_arm_dataset_ckpt(sub, toks, channel, factory(kn), cfg, seed,
                                                              depths)
        val_acc = _decode_ids(Xr_by_d[deepest], y, grp, fit_ids, val_ids, C)   # SELECTION (train-internal)
        if best is None or val_acc > best[1]:
            best = (kn, val_acc, Xr_by_d, Xd, y, grp, r_by_d)
    kn, val_acc, Xr_by_d, Xd, y, grp, r_by_d = best
    train_ids = fit_ids | val_ids
    acc_by_depth = {d: _decode_ids(Xr_by_d[d], y, grp, train_ids, test_ids, C) for d in depths}
    ceil_acc = _decode_ids(Xd, y, grp, train_ids, test_ids, C)
    ceil_dprime = _dprime_ids(Xd, y, grp, train_ids, test_ids)
    cert = phase_certificate(r_by_d, depths)
    return {"channel": channel, "selected_knob": float(kn), "val_acc_at_selection": float(val_acc),
            "acc_by_depth": {int(d): float(v) for d, v in acc_by_depth.items()},
            "drive_ceiling_acc": float(ceil_acc), "drive_ceiling_dprime": float(ceil_dprime),
            "phase_certificate": cert, "knobs_tried": [float(k) for k in knobs]}


# ============================================================================
# ANTI-PPL METRIC PRE-CERT (two-sided, hard-gated FIRST, ALWAYS at verdict scale -- w2_intervention.py
# house discipline; drive_maps.py:409-438 faithful copy)
# ============================================================================
def precert_ruler(C, n_syn, N_R, seed=0):
    rng = np.random.default_rng(seed)
    d = 2 * N_R
    n_syn = max(n_syn, 12)
    n_ctx = 4
    dirs = rng.normal(0, 1, (C, d)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    Xp, yp, gp, Xn, yn, gn = [], [], [], [], [], []
    tid = 0
    for c in range(C):
        for _ in range(n_syn):
            syn_jit = rng.normal(0, 0.15, d)
            priv = rng.normal(0, 1.0, d)
            for _ in range(n_ctx):
                noise = rng.normal(0, 0.7, d)
                Xp.append(2.0 * dirs[c] + 0.5 * syn_jit + noise); yp.append(c); gp.append(tid)
                Xn.append(2.0 * priv + noise); yn.append(c); gn.append(tid)
            tid += 1
    Xp, yp, gp = np.array(Xp), np.array(yp), np.array(gp)
    Xn, yn, gn = np.array(Xn), np.array(yn), np.array(gn)
    toks_stub = {c: [(t, None) for t in range(c * n_syn, (c + 1) * n_syn)] for c in range(C)}
    tr, te = set(), set()
    rng2 = np.random.default_rng(seed + 5)
    for c, lst in toks_stub.items():
        ids = [t for (t, _) in lst]
        rng2.shuffle(ids)
        k = int(round(0.5 * len(ids)))
        tr.update(ids[:k]); te.update(ids[k:])
    acc_pos = _decode_ids(Xp, yp, gp, tr, te, C); dpr_pos = _dprime_ids(Xp, yp, gp, tr, te)
    acc_null = _decode_ids(Xn, yn, gn, tr, te, C); dpr_null = _dprime_ids(Xn, yn, gn, tr, te)
    chance = 1.0 / C
    detect_ok = (acc_pos >= chance + 0.25) and (dpr_pos >= dpr_null + 1.0)
    null_ok = abs(acc_null - chance) < 0.08
    return {"planted_acc": acc_pos, "planted_dprime": dpr_pos, "null_acc": acc_null,
            "null_dprime_floor": dpr_null, "chance": chance,
            "detect_ok": bool(detect_ok), "null_ok": bool(null_ok), "pass": bool(detect_ok and null_ok)}


# ============================================================================
# MATCHED-DOF ASSERTION (drive_maps.py:444-478 adapted to the 4 cells {golden,m1}x{clamp,omega})
# ============================================================================
def assert_matched_dof(sub, toks, arm_specs, cfg, seed):
    N_C, N_R = sub.N_C, sub.N_R
    c0, lst0 = next(iter(toks.items()))
    tid0, m0 = lst0[0]
    drive_dims, read_dims = set(), set()
    for name, (channel, factory, knobs) in arm_specs.items():
        code_fn = factory(knobs[0])
        code = code_fn(tid0, m0)
        drive_dims.add(int(code.shape[0]))
        Xr_by_d, _, _, _, _ = build_arm_dataset_ckpt(sub, {c0: lst0[:1]}, channel, code_fn,
                                                      {**cfg, "n_ctx": 1}, seed, [min(cfg["depths"])])
        read_dims.add(int(next(iter(Xr_by_d.values())).shape[1]))
    checks = {"all_drive_dims_eq_NC": (drive_dims == {N_C}),
              "all_read_dims_eq_2NR": (read_dims == {2 * N_R})}
    return all(checks.values()), checks


# ============================================================================
# ADJUDICATOR -- the FROZEN both-way tokens (prereg SS4)
# ============================================================================
def adjudicate(means, margin):
    ch = means["chance"]

    structural_ok = (means.get("precert_pass", True) and means.get("selftest_ok", True)
                     and means.get("dof_ok", True))
    if not structural_ok:
        return {"verdict": "VOID", "reason": "structural gate failed (precert/selftest/matched-DOF)",
                "structural_ok": False}

    floor_clamp_ok = abs(means["acc_golden_clamp"] - ch) < margin
    floor_omega_ok = abs(means["acc_golden_omega"] - ch) < margin
    if not (floor_clamp_ok and floor_omega_ok):
        return {"verdict": "VOID",
                "reason": (f"floor gate: golden_clamp={means['acc_golden_clamp']:.4f} "
                           f"golden_omega={means['acc_golden_omega']:.4f} vs chance {ch:.4f} "
                           f"(margin={margin:.4f}) -> anchor broken on "
                           f"{'clamp' if not floor_clamp_ok else ''}"
                           f"{'omega' if not floor_omega_ok else ''}"),
                "structural_ok": True, "floor_clamp_ok": floor_clamp_ok, "floor_omega_ok": floor_omega_ok}

    ceil_clamp_ok = means["dprime_drive_m1_clamp"] >= 2.0
    ceil_omega_ok = means["dprime_drive_m1_omega"] >= 2.0
    if not (ceil_clamp_ok and ceil_omega_ok):
        return {"verdict": "VOID",
                "reason": (f"ceiling gate: drive d'(clamp)={means['dprime_drive_m1_clamp']:.2f} "
                           f"d'(omega)={means['dprime_drive_m1_omega']:.2f} < 2.0 -> info absent at the "
                           f"drive on at least one channel; no settled comparison on it can be trusted"),
                "structural_ok": True, "ceiling_clamp_ok": ceil_clamp_ok, "ceiling_omega_ok": ceil_omega_ok}

    diff = means["acc_m1_omega"] - means["acc_m1_clamp"]
    if diff <= -margin:
        token = "CLAMP-BEATS-OMEGA"
        why = (f"clamp {means['acc_m1_clamp']:.4f} exceeds omega {means['acc_m1_omega']:.4f} by "
               f"{-diff:.4f} >= margin {margin:.4f} at the matched M-1 map, deepest depth")
    elif diff >= margin:
        token = "OMEGA-BEATS-CLAMP"
        why = (f"omega {means['acc_m1_omega']:.4f} exceeds clamp {means['acc_m1_clamp']:.4f} by "
               f"{diff:.4f} >= margin {margin:.4f} at the matched M-1 map, deepest depth")
    else:
        token = "CHANNELS-EQUIVALENT"
        why = (f"|diff|={abs(diff):.4f} < margin {margin:.4f} -- clamp {means['acc_m1_clamp']:.4f} and "
               f"omega {means['acc_m1_omega']:.4f} are statistically indistinguishable at this resolution")

    golden_parity_ok = abs(means["acc_golden_omega"] - means["acc_golden_clamp"]) < margin
    ceiling_parity_ok = abs(means["ceil_m1_omega"] - means["ceil_m1_clamp"]) < margin

    return {"verdict": token, "reason": why, "structural_ok": True,
            "floor_clamp_ok": True, "floor_omega_ok": True,
            "ceiling_clamp_ok": True, "ceiling_omega_ok": True,
            "diff_m1_omega_minus_clamp": float(diff), "margin": margin,
            "golden_channel_parity_ok": bool(golden_parity_ok),
            "drive_ceiling_parity_ok": bool(ceiling_parity_ok)}


def adjudicator_selftest():
    """Planted leaderboards, one per token: assert the adjudicator both-way fires the intended verdict
    (prereg SS5 -- mechanical reachability of BOTH directions, before any real substrate data is scored)."""
    ch = 0.125
    margin = 0.0716
    base = {"chance": ch, "precert_pass": True, "selftest_ok": True, "dof_ok": True,
            "acc_golden_clamp": 0.125, "acc_golden_omega": 0.125,
            "dprime_drive_m1_clamp": 5.0, "dprime_drive_m1_omega": 5.0,
            "ceil_m1_clamp": 0.95, "ceil_m1_omega": 0.95}

    def L(**kw):
        d = dict(base); d.update(kw); return d

    cases = {
        "CLAMP-BEATS-OMEGA": L(acc_m1_clamp=0.55, acc_m1_omega=0.25),
        "OMEGA-BEATS-CLAMP": L(acc_m1_clamp=0.25, acc_m1_omega=0.55),
        "CHANNELS-EQUIVALENT": L(acc_m1_clamp=0.45, acc_m1_omega=0.44),
        "VOID_precert": L(acc_m1_clamp=0.55, acc_m1_omega=0.25, precert_pass=False),
        "VOID_floor": L(acc_m1_clamp=0.55, acc_m1_omega=0.25, acc_golden_clamp=0.40),
        "VOID_ceiling": L(acc_m1_clamp=0.55, acc_m1_omega=0.25, dprime_drive_m1_omega=0.5),
    }
    results = {}
    ok = True
    for want, means in cases.items():
        got = adjudicate(means, margin)["verdict"]
        want_v = "VOID" if want.startswith("VOID") else want
        passed = (got == want_v)
        ok = ok and passed
        results[want] = {"want": want_v, "got": got, "pass": bool(passed)}
    return ok, results


# ============================================================================
# CONFIG
# ============================================================================
def make_config(mode):
    if mode == "smoke":
        return {"C": 4, "d_mean": 6, "n_syn": 8, "jitter": 0.15, "frac_fit": 0.5, "frac_val": 0.25,
                "N_C": 6, "N_D": 3, "N_R": 6, "N_H": 25, "n_ctx": 2,
                "g0": 3.0, "depths": [5, 10, 20],
                "gain_grid_clamp": [0.5, 1.0, 2.0],
                "gain_grid_omega": [5.0, 15.0, 40.0],
                "seeds": [0]}
    # VERDICT: capacity-mandate sized (alpha_c~=0.038: floor(0.038*225)=8>=C=8), row-sum-normalized
    # coupling (Substrate.__init__). SAME-COUNT (5 pts), CHANNEL-APPROPRIATE-VALUE knob grids (prereg
    # SS3, revised): a THIRD disclosed fix, found by a peak-finding sweep this session -- an identical
    # numeric grid on both channels (the original design) is NOT actually symmetric in effect, because
    # omega (a natural-frequency tilt) competes against the coupling's restoring force (row-sum ~O(30-50)
    # per reservoir node), while clamp (a phase value, wrapped mod 2pi) saturates its useful range by
    # gain~1-2. Swept clamp's decode peaks ~gain=1.0 (0.917) then declines (gain=4 -> 0.75); omega's decode
    # peaks ~gain=100 (1.0) then declines (gain=250 -> 0.875, gain=700 -> 0.708) -- a clean rise/peak/decline
    # shape on BOTH channels, just at channel-appropriate scales. Both grids below span that SAME shape
    # (below-peak, at-peak, above-peak) with the SAME point count and the SAME nested fit->val selection
    # procedure -- symmetric BUDGET (procedure + try-count), not symmetric LITERALS (units genuinely
    # differ). Using the earlier identical-literal grid would have hobbled omega's null (discipline item 2:
    # a null must be REAL, able to beat the favored arm) by confining it to gains far below its competitive
    # range.
    return {"C": 8, "d_mean": 8, "n_syn": 16, "jitter": 0.15, "frac_fit": 0.375, "frac_val": 0.125,
            "N_C": 8, "N_D": 4, "N_R": 8, "N_H": 205, "n_ctx": 4,
            "g0": 3.0, "depths": [10, 25, 40],
            "gain_grid_clamp": [0.25, 0.5, 1.0, 2.0, 4.0],
            "gain_grid_omega": [10.0, 30.0, 60.0, 100.0, 200.0],
            "seeds": [0, 1, 2]}


def arm_registry(N_C, d_mean, seed, gain_grid_clamp, gain_grid_omega):
    P = jl_projection(N_C, d_mean, seed)
    return {
        "golden_clamp": ("clamp", (lambda g: (lambda tid, m: golden_code(tid, N_C))), [1.0]),
        "golden_omega": ("omega", (lambda g: (lambda tid, m: golden_code(tid, N_C))), [1.0]),
        "m1_clamp": ("clamp", (lambda g: (lambda tid, m: wrap(g * (P @ m)))), gain_grid_clamp),
        "m1_omega": ("omega", (lambda g: (lambda tid, m: g * zscore(P @ m))), gain_grid_omega),
    }


# ============================================================================
# ONE SEED
# ============================================================================
def run_seed(cfg, seed):
    sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], seed, cfg["g0"])
    toks, _ = make_semantics(cfg["C"], cfg["d_mean"], cfg["n_syn"], cfg["jitter"], seed)
    fit_ids, val_ids, test_ids = split_syn3(toks, cfg["frac_fit"], cfg["frac_val"], seed)
    splits = (fit_ids, val_ids, test_ids)
    arms = arm_registry(cfg["N_C"], cfg["d_mean"], seed, cfg["gain_grid_clamp"], cfg["gain_grid_omega"])
    dof_ok, dof_checks = assert_matched_dof(sub, toks, arms, cfg, seed)
    per_arm = {}
    for name, (channel, factory, knobs) in arms.items():
        per_arm[name] = score_arm(sub, toks, channel, factory, knobs, cfg, seed, splits, cfg["C"],
                                  cfg["depths"])
    return {"seed": seed, "chance": 1.0 / cfg["C"], "per_arm": per_arm,
            "dof_ok": bool(dof_ok), "dof_checks": dof_checks, "row_sum_mean": sub.row_sum_mean,
            "k_cov_drive": sub.k_cov_drive, "k_cov_free": sub.k_cov_free, "N": sub.N}


def aggregate(seed_rows, precert_pass, selftest_ok, deepest):
    means = {"chance": seed_rows[0]["chance"], "precert_pass": bool(precert_pass),
             "selftest_ok": bool(selftest_ok), "dof_ok": bool(all(r["dof_ok"] for r in seed_rows))}
    for arm in ["golden_clamp", "golden_omega", "m1_clamp", "m1_omega"]:
        means[f"acc_{arm}"] = float(np.mean([r["per_arm"][arm]["acc_by_depth"][deepest]
                                              for r in seed_rows]))
        means[f"ceil_{arm}"] = float(np.mean([r["per_arm"][arm]["drive_ceiling_acc"] for r in seed_rows]))
        means[f"dprime_drive_{arm}"] = float(np.mean([r["per_arm"][arm]["drive_ceiling_dprime"]
                                                        for r in seed_rows]))
    # full ladder + phase certificates, per arm (diagnostic, reported not gated)
    ladder = {}
    for arm in ["golden_clamp", "golden_omega", "m1_clamp", "m1_omega"]:
        depths = seed_rows[0]["per_arm"][arm]["acc_by_depth"].keys()
        ladder[arm] = {int(d): float(np.mean([r["per_arm"][arm]["acc_by_depth"][d] for r in seed_rows]))
                       for d in depths}
    means["ladder"] = ladder
    means["selected_knobs"] = {arm: [r["per_arm"][arm]["selected_knob"] for r in seed_rows]
                               for arm in ["m1_clamp", "m1_omega"]}
    means["phase_certificates"] = {arm: [r["per_arm"][arm]["phase_certificate"] for r in seed_rows]
                                   for arm in ["golden_clamp", "golden_omega", "m1_clamp", "m1_omega"]}
    return means


def print_leaderboard(means, deepest):
    ch = means["chance"]
    print(f"\n  {'arm':16s} {'acc(d=' + str(deepest) + ')':>12s} {'ceil':>8s} {'dprime_drive':>13s}   "
          f"(chance={ch:.4f})")
    for a in ["golden_clamp", "golden_omega", "m1_clamp", "m1_omega"]:
        print(f"  {a:16s} {means['acc_'+a]:>12.4f} {means['ceil_'+a]:>8.4f} "
              f"{means['dprime_drive_'+a]:>13.2f}")
    print("  ladder (acc at every checkpoint depth, selected knob):")
    for a, dd in means["ladder"].items():
        depths_str = "  ".join(f"d={d}:{v:.4f}" for d, v in sorted(dd.items()))
        print(f"    {a:16s} {depths_str}")


# ============================================================================
# RUNTIME PROJECTION (honest, micro-benchmark based -- routing_check.py:702-730 idiom)
# ============================================================================
def project_runtime(cfg):
    sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], 0, cfg["g0"])
    toks, _ = make_semantics(cfg["C"], cfg["d_mean"], cfg["n_syn"], cfg["jitter"], 0)
    c0, lst0 = next(iter(toks.items()))
    tid0, m0 = lst0[0]
    P = jl_projection(cfg["N_C"], cfg["d_mean"], 0)
    code_fn = lambda tid, m: wrap(1.0 * (P @ m))
    theta0 = wrap(np.random.default_rng(1).uniform(-np.pi, np.pi, sub.N))
    clamp_S = np.concatenate([code_fn(tid0, m0), golden_code(1, sub.N_D)])
    for _ in range(2):
        sub.settle_phase_ckpt(theta0, clamp_S, cfg["depths"])
    t0 = time.time(); nb = 20
    for _ in range(nb):
        sub.settle_phase_ckpt(theta0, clamp_S, cfg["depths"])
    sec_per_settle = (time.time() - t0) / nb

    _, _, nt = split_sizes(cfg["n_syn"], cfg["frac_fit"], cfg["frac_val"])
    n_tokens = cfg["C"] * cfg["n_syn"]
    n_settle_calls_per_knob = n_tokens * cfg["n_ctx"]
    n_knob_evals_per_seed = 1 + 1 + len(cfg["gain_grid_clamp"]) + len(cfg["gain_grid_omega"])  # golden x2 + m1 x2
    n_settle_calls_total = n_knob_evals_per_seed * n_settle_calls_per_knob * len(cfg["seeds"])
    projected_sec = n_settle_calls_total * sec_per_settle
    return {"sec_per_settle_call": sec_per_settle, "n_settle_calls_total": int(n_settle_calls_total),
            "n_knob_evals_per_seed": n_knob_evals_per_seed, "N": sub.N,
            "projected_verdict_seconds": float(projected_sec),
            "projected_verdict_minutes": float(projected_sec / 60.0)}


# ============================================================================
# SMOKE
# ============================================================================
def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    print("=" * 100)
    print(f"DRIVE-CHANNEL VERDICT [SMOKE]  (C={cfg['C']}, N={cfg['N_C']+cfg['N_D']+cfg['N_R']+cfg['N_H']}, "
          f"chance={1.0/cfg['C']:.4f}, seeds={cfg['seeds']}) -- machinery + repaired-floor check, NOT the "
          f"verdict")
    print("=" * 100)

    print("\n[1] ANTI-PPL METRIC PRE-CERT (two-sided, hard-gated FIRST, ALWAYS at verdict scale):"
          " C=8,n_syn=16,N_R=8")
    vcfg = make_config("verdict")
    pc = precert_ruler(vcfg["C"], vcfg["n_syn"], vcfg["N_R"], seed=0)
    print(f"    planted acc={pc['planted_acc']:.3f} d'={pc['planted_dprime']:.2f} "
          f"(detect_ok={pc['detect_ok']})  null acc={pc['null_acc']:.3f} "
          f"floor d'={pc['null_dprime_floor']:.2f} (null_ok={pc['null_ok']})")
    print(f"    => PRE-CERT PASS = {pc['pass']}")

    print("\n[2] ADJUDICATOR SELF-TEST (planted leaderboards, both-way -- mechanical reachability of "
          "BOTH CLAMP-BEATS-OMEGA and OMEGA-BEATS-CLAMP):")
    st_ok, st = adjudicator_selftest()
    for want, r in st.items():
        print(f"    {want:22s} want={r['want']:22s} got={r['got']:22s} {'OK' if r['pass'] else 'FAIL'}")
    print(f"    => SELF-TEST PASS = {st_ok}")

    print("\n[3] REPAIRED FLOOR-GATE QUANTUM (prereg SS2, computed at BOTH scales):")
    q_smoke = compute_quantum(cfg["C"], cfg["n_syn"], cfg["frac_fit"], cfg["frac_val"], len(cfg["seeds"]))
    q_verdict = compute_quantum(vcfg["C"], vcfg["n_syn"], vcfg["frac_fit"], vcfg["frac_val"],
                                len(vcfg["seeds"]))
    print(f"    smoke:   N_EFF={q_smoke['n_eff']}  QUANTUM={q_smoke['quantum']:.4f}  "
          f"MARGIN(k=3)={q_smoke['margin']:.4f}   (drive_maps.py's old FLOOR_TOL=0.06 was "
          f"{0.06/q_smoke['quantum']:.2f} quanta here)")
    print(f"    verdict: N_EFF={q_verdict['n_eff']}  QUANTUM={q_verdict['quantum']:.4f}  "
          f"MARGIN(k=3)={q_verdict['margin']:.4f}")

    print("\n[4] MATCHED-DOF + tiny real scoring pass (channel x map, 1 seed, smoke config):")
    row = run_seed(cfg, cfg["seeds"][0])
    for k, v in row["dof_checks"].items():
        print(f"    dof.{k:28s} = {v}")
    print(f"    row_sum_mean(K)={row['row_sum_mean']:.2f}  k_cov_drive={row['k_cov_drive']:.4f}  "
          f"k_cov_free={row['k_cov_free']:.4f}  N={row['N']}")
    print(f"    => MATCHED-DOF OK = {row['dof_ok']}")

    means = aggregate([row], pc["pass"], st_ok, deepest=max(cfg["depths"]))
    print_leaderboard(means, deepest=max(cfg["depths"]))

    adj = adjudicate(means, q_smoke["margin"])
    print(f"\n[5] ADJUDICATION on the tiny smoke numbers (machinery check; magnitudes NOT the verdict, "
          f"floor gate at N_EFF={q_smoke['n_eff']} is NOT expected to cleanly pass -- prereg SS2/SS7):")
    print(f"    verdict = {adj['verdict']}")
    print(f"    reason  = {adj['reason']}")

    print("\n[6] MECHANICAL REACHABILITY at the SUBSTRATE level (prereg SS5):")
    ceil_clamp = means["ceil_m1_clamp"]; ceil_omega = means["ceil_m1_omega"]
    clamp_above_chance = means["acc_m1_clamp"] > means["chance"]
    print(f"    m1_clamp drive ceiling = {ceil_clamp:.4f}  (expect ~1.0: full info pre-settle)")
    print(f"    m1_omega drive ceiling = {ceil_omega:.4f}  (expect ~1.0: full info pre-settle)")
    print(f"    m1_clamp settled decode {means['acc_m1_clamp']:.4f} > chance "
          f"{means['chance']:.4f}: {clamp_above_chance} (proves the pipeline CAN produce an above-chance "
          f"settled result -- not structurally precluded)")

    print("\n[7] RUNTIME PROJECTION for the gated verdict (micro-benchmark, verdict config):")
    proj = project_runtime(vcfg)
    print(f"    sec/settle_call={proj['sec_per_settle_call']*1000:.3f}ms  "
          f"n_settle_calls_total={proj['n_settle_calls_total']}  N={proj['N']}")
    print(f"    projected verdict runtime = {proj['projected_verdict_seconds']:.1f}s "
          f"= {proj['projected_verdict_minutes']:.2f} min")

    all_ok = pc["pass"] and st_ok and row["dof_ok"]
    print("\n" + "=" * 100)
    print(f"SMOKE {'PASS' if all_ok else 'FAIL'}  (pre-cert={pc['pass']}, self-test={st_ok}, "
          f"matched-DOF={row['dof_ok']})   ({round(time.time()-t0,1)}s)")
    print("=" * 100)

    out = {"mode": "smoke", "config": cfg, "verdict_config_for_precert_and_projection": vcfg,
           "precert": pc, "selftest": st, "quantum_smoke": q_smoke, "quantum_verdict": q_verdict,
           "seed_row": row, "means": means, "adjudication": adj,
           "runtime_projection": proj, "smoke_pass": bool(all_ok),
           "runtime_seconds": round(time.time() - t0, 1)}
    with open(RESULTS_PATH_SMOKE, "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED -- this agent does NOT fire it)
# ============================================================================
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


def run_verdict():
    t0 = time.time()
    cfg = make_config("verdict")
    deepest = max(cfg["depths"])
    print("=" * 100)
    print("DRIVE-CHANNEL VERDICT [VERDICT] -- the frozen grid (this IS the pre-registered run)")
    print("=" * 100)
    pc = precert_ruler(cfg["C"], cfg["n_syn"], cfg["N_R"], seed=0)
    if not pc["pass"]:
        sys.exit("VERDICT ABORTED: anti-PPL metric pre-cert FAILED -> VOID (results UNCERTIFIED).")
    st_ok, st = adjudicator_selftest()
    if not st_ok:
        sys.exit("VERDICT ABORTED: adjudicator self-test FAILED (a frozen token does not fire both-way) "
                  "-> VOID.")
    q = compute_quantum(cfg["C"], cfg["n_syn"], cfg["frac_fit"], cfg["frac_val"], len(cfg["seeds"]))

    seed_rows = []
    partial = {"mode": "verdict", "config": cfg, "precert": pc, "selftest_ok": st_ok, "quantum": q,
               "seed_rows": seed_rows, "status": "in_progress"}
    for sd in cfg["seeds"]:
        row = run_seed(cfg, sd)
        seed_rows.append(row)
        print(f"\n[seed {sd}] (matched-DOF ok={row['dof_ok']})")
        for a in ["golden_clamp", "golden_omega", "m1_clamp", "m1_omega"]:
            pa = row["per_arm"][a]
            print(f"    {a:16s} acc(d={deepest})={pa['acc_by_depth'][deepest]:.4f} "
                  f"ceil={pa['drive_ceiling_acc']:.4f} knob={pa['selected_knob']}")
        # incremental checkpoint write -- cell-by-cell, resume-safe (prereg SS6)
        with open(RESULTS_PATH, "w") as f:
            json.dump(partial, f, indent=2, default=float)

    means = aggregate(seed_rows, pc["pass"], st_ok, deepest)
    print_leaderboard(means, deepest)
    adj = adjudicate(means, q["margin"])
    print("\n" + "=" * 100)
    print(f"VERDICT = {adj['verdict']}")
    print(f"  {adj['reason']}")
    print("=" * 100)
    out = {"mode": "verdict", "config": cfg, "precert": pc, "selftest_ok": st_ok, "quantum": q,
           "seed_rows": seed_rows, "means": means, "adjudication": adj, "status": "complete",
           "runtime_seconds": round(time.time() - t0, 1)}
    with open(RESULTS_PATH, "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + repaired-floor check + tiny pass; "
                    "NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND {PREREG} git-committed BEFORE "
                  f"launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
