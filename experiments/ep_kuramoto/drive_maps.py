#!/usr/bin/env python3
"""
DRIVE-MAPS — WHICH INPUT MAP MAXIMIZES HELD-OUT SEPARATION, AND IS ANY PHYSICALLY FORCED?  (OWN NEW FILE)

THE QUESTION (rank-1 for the program, from W2_DIAGNOSIS_2026-07-08.md §7 — W2 is rank-1 INPUT-MAP-BOUND):
the single most consequential lever is the drive map that turns meaning into a substrate drive.  This rig
puts the candidate maps on ONE bench and asks:
    (Q1) which map maximizes HELD-OUT concept separation on the same substrate?
    (Q2) is a PHYSICALLY-MOTIVATED map (native to the coupled-oscillator substrate) as good as / better
         than the HAND-DESIGNED similarity-preserving anchor (M-1)?  i.e. is the winning map FORCED by the
         physics, or merely a good hand choice?

ARMS (track P ranked slate, DRIVE_MAPS_2026-07-08.md §3 — top-3 physical + the two anchors):
  golden_phase     FLOOR anchor.  Golden-ratio hash -> content-phase clamp (encoding.rs:19-23,
                   organism.rs:267-273 is what the engine actually feeds).  Meaning-BLIND BY DESIGN;
                   must reproduce ~chance (W2: 0.118).
  m1_phase         HAND-DESIGNED anchor (== JL, DRIVE_MAPS §3c: "the map that WON W2", 0.538).  A fixed
                   JL random projection R^d -> content phases.  Similarity-preserving (nearby meaning ->
                   nearby clamp).  The target every physical map must match/beat.
  omega_jl         PHYSICAL RANK-1 (DRIVE_MAPS §3a).  The SAME JL projection as m1_phase, but injected on
                   the engine's NATIVE channel: natural frequency omega (organism.rs:273 self.l1.omega[i]
                   = drive[i]; kuramoto.rs "let mut d = phase.omega[i]; // natural frequency").  FORCED:
                   the engine already drives omega.  m1_phase vs omega_jl isolates CHANNEL (identical code).
  population_phase PHYSICAL RANK-3 (DRIVE_MAPS §3b).  Place/overlap code: N_C RBF place fields; graded
                   field-overlap == semantic similarity (a metric code, not a lookup) -> content phases.
  omega_golden     CHANNEL-ONLY control: golden code on the omega channel.  Isolates that the native
                   channel alone (without meaning) does NOT separate ("OMEGA-MAP-SEPARATES ... >> golden-
                   omega", DRIVE_MAPS §4).

CONTROLS (decisive):
  (a) SCRAMBLE per similarity-preserving map: SAME projection / SAME DOF, similarity DESTROYED (each token
      gets a private meaning vector, so synonyms no longer co-activate).  Isolates the MECHANISM
      (similarity preservation) from raw INPUT-CODE CAPACITY.  A map whose win survives scrambling is
      winning on capacity, not on similarity -> its "win" is void.
  (b) MATCHED-DOF across maps, asserted NUMERICALLY: every arm drives N_C content dims and decodes 2*N_R
      readout dims; every projection is (N_C x d); every scramble reuses the IDENTICAL projection object.
  (c) DRIVE-SIDE CEILING: supervised held-out decode AT THE DRIVE ITSELF (before the settle).  A map that
      fails at the readout is attributed to the MAP (drive ceiling ~chance) vs the SUBSTRATE (drive
      ceiling clears chance but settled readout ~chance).

RULER (SCALE-ROBUST, never a raw recovery — the W2 raw-Hungarian up-bias of +0.167 at C=8 is exactly the
trap this avoids): HELD-OUT concept-decode accuracy — a ridge probe FIT on TRAIN synonyms, SCORED on
DISJOINT TEST synonyms (w2_separation_diagnosis.py:252 heldout_decode_acc; :279 binary_dprime_heldout).
Machinery (Substrate / semantics / ruler / anti-PPL pre-cert) is copied faithfully from that file and
cited; the NEW physics here is the omega channel, the population code, the per-map scramble, the drive
ceiling, and the adjudicator.

FROZEN both-way tokens (pre-committed BEFORE scoring; adjudicator self-tested on planted leaderboards):
  PHYSICAL-MAP-WINS            a physical map matches/beats M-1 AND beats its own scramble -> FORCED.
  HAND-DESIGN-STILL-BEST       M-1 wins; physical maps beat golden but miss M-1.
  SIMILARITY-IS-ALL-THAT-MATTERS  all similarity-preserving maps tie regardless of physics; scrambles drop
                               -> the mechanism is similarity, the physics is decoration.
  ALL-FAIL                     nothing beats golden even though meaning IS at the drive -> the substrate
                               cannot use ANY input map: a HARD NEGATIVE that would OVERTURN the W2 dx.
  VOID                         pre-cert / matched-DOF / self-test / floor gate failed.

Deterministic: numpy default_rng only, NO raw hash().  No engine, no lake, no git write.  Anti-PPL metric
pre-cert two-sided, hard-gated FIRST at VERDICT scale.  Verdict GATED (--confirm-verdict + prereg
git-committed-clean, mirroring mouth_lattice.py:1078-1082) — this agent does NOT fire it.

Run:  python3 drive_maps.py --smoke                 (machinery + pre-cert + self-test + tiny pass; <2 min)
      python3 drive_maps.py --run --confirm-verdict (the frozen grid; GATED on committed prereg)
"""

import argparse
import json
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
PREREG = "docs/DRIVE_MAPS_PREREG_2026-07-08.md"
PHI_GOLD = (1.0 + np.sqrt(5.0)) / 2.0     # golden ratio (encoding.rs:11 PHI; rolling_ep.py:63)

# ---- FROZEN adjudication thresholds (pre-committed; identical in DRIVE_MAPS_PREREG_2026-07-08.md §4) ----
CLEAR_MARGIN = 0.15    # "clears chance": acc > chance + 0.15   (W2 verdict S1_simprep_clears_chance)
TIE_BAND = 0.05        # "matches / ties": |a-b| <= 0.05
SCR_DROP = 0.08        # scramble "drops to chance": |scr-chance| < 0.08   (W2 null_ok)
SCR_BEAT = 0.10        # "beats own scramble": arm - scramble > 0.10
FLOOR_TOL = 0.06       # golden floor "at chance": |golden-chance| < 0.06


def wrap(x):
    return np.angle(np.exp(1j * x))


def circmean(theta):
    return float(np.angle(np.mean(np.exp(1j * theta))))


# ============================================================================
# SUBSTRATE — clamped T=0 relaxation, PLUS the native omega channel
# (phase-clamp path copied faithfully from w2_separation_diagnosis.py:63-116)
# ============================================================================
class Substrate:
    """N oscillators: content C, distractor D, readout R, hidden Hn.  Two drive channels:
        PHASE : S=C+D clamped (Dirichlet); free F=R+Hn descends restricted XY energy (binding atom,
                BindingRelaxation.lean:90,148,164).
        OMEGA : only D clamped (golden nuisance); C+R+Hn free and evolve theta_dot = omega - grad(H)
                (Kuramoto natural frequency; kuramoto.rs 'let mut d = phase.omega[i]').  Readout is taken
                in the CO-ROTATING frame (subtract circmean of the free set) so the map is invariant to
                the global drift a constant omega-tilt induces."""

    def __init__(self, N_C, N_D, N_R, N_H, seed, k_cov=0.6, frustrated=False):
        self.N_C, self.N_D, self.N_R, self.N_H = N_C, N_D, N_R, N_H
        self.N = N_C + N_D + N_R + N_H
        self.C = np.arange(0, N_C)
        self.D = np.arange(N_C, N_C + N_D)
        self.R = np.arange(N_C + N_D, N_C + N_D + N_R)
        self.H = np.arange(N_C + N_D + N_R, self.N)
        self.S_phase = np.arange(0, N_C + N_D)                 # clamped in the PHASE channel
        self.FREE_phase = np.arange(N_C + N_D, self.N)         # R+H
        self.FREE_omega = np.concatenate([self.C, self.R, self.H])  # C+R+H (only D clamped)
        rng = np.random.default_rng(seed)
        A = rng.normal(0.0, k_cov, size=(self.N, self.N))
        B = (A + A.T) / np.sqrt(2.0)
        np.fill_diagonal(B, 0.0)
        B[np.ix_(self.S_phase, self.S_phase)] = 0.0           # input-input bonds carry no gradient
        self.B = B if frustrated else np.abs(B)               # ordered (ferro) vs disordered (glassy)
        self.frustrated = frustrated

    def K(self, g):
        return g * self.B

    def step_size(self, K):
        L = 2.0 * float(np.max(np.sum(np.abs(K), axis=1))) + 1.0 + 1e-9
        return 0.9 / L                                        # Gershgorin (rolling_ep.py:197)

    def grad(self, K, theta):
        d = theta[:, None] - theta[None, :]
        return np.sum(K * np.sin(d), axis=1)                  # = +grad(H), H=-sum K cos(dtheta)

    def settle_phase(self, K, theta0, clamp_S, n_iter):
        theta = theta0.copy()
        theta[self.S_phase] = clamp_S
        step = self.step_size(K)
        for _ in range(n_iter):
            g = self.grad(K, theta)
            g[self.S_phase] = 0.0
            theta = theta - step * g                          # theta_dot = -grad(H)
        return theta

    def settle_omega(self, K, theta0, clamp_D, omega_full, n_iter):
        """theta_dot_i = omega_i - grad_i(H); D clamped, C+R+H free.  Wrap each step (only differences
        matter) so the constant-tilt drift stays numerically bounded."""
        theta = theta0.copy()
        theta[self.D] = clamp_D
        step = self.step_size(K)
        mask = np.zeros(self.N, dtype=bool)
        mask[self.FREE_omega] = True
        for _ in range(n_iter):
            g = self.grad(K, theta)
            dth = omega_full - g
            dth[~mask] = 0.0
            theta = wrap(theta + step * dth)
        return theta


# ============================================================================
# SEMANTICS (copied from w2_separation_diagnosis.py:151-166)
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
# DRIVE MAPS — each returns an N_C-vector; channel decides how it is injected
# ============================================================================
def golden_code(token_id, N_C):
    """Meaning-BLIND golden-ratio hash (encoding.rs:19-23; rolling_ep.py:160): depends on token id only,
    so synonyms get uncorrelated codewords."""
    s = np.arange(N_C) + 1.0
    return wrap(2.0 * np.pi * (((token_id + 1) * s * PHI_GOLD) % 1.0))


def jl_projection(N_C, d_mean, seed):
    """Fixed JL random projection R^d -> R^{N_C} (Johnson-Lindenstrauss; encoding.rs:56 det_uniform 'fixed
    projection, no new plastic learner').  Similar meaning -> similar output.  Returns the P matrix so it
    can be SHARED between the phase-clamp (M-1) and the omega arms (matched DOF)."""
    rng = np.random.default_rng(seed)
    return rng.normal(0.0, 1.0, (N_C, d_mean)) / np.sqrt(d_mean)


def population_centers(N_C, d_mean, seed):
    """N_C place-field centers in meaning space (fixed)."""
    rng = np.random.default_rng(seed + 909)
    return rng.normal(0.0, 1.0, (N_C, d_mean))


def population_activation(m, centers, sigma):
    """RBF place code: field j activation = exp(-||m - c_j||^2 / 2 sigma^2).  Graded overlap == similarity
    (DRIVE_MAPS §3b) — a metric code, not a one-hot lookup."""
    d2 = np.sum((centers - m[None, :]) ** 2, axis=1)
    return np.exp(-d2 / (2.0 * sigma ** 2))


def private_meaning(token_id, d_mean, salt):
    """Per-token PRIVATE meaning vector (the SCRAMBLE input): destroys cross-synonym similarity while
    leaving the projection/DOF untouched."""
    rng = np.random.default_rng((token_id + 1) * 100003 + salt)
    return rng.normal(0.0, 1.0, d_mean)


def zscore(v):
    return (v - v.mean()) / (v.std() + 1e-9)


# ---- arm registry: name -> (channel, factory(knob)->code_fn, knob_grid, is_sim, scramble_of) ----
# Each arm is evaluated at its BEST operating point over a pre-committed knob grid (the "concept spread vs
# tongue width" knob, DRIVE_MAPS §2.5).  The operating point is SELECTED on a TRAIN-internal validation
# split (never the test labels) so the sweep cannot introduce a selection-on-test up-bias.  The substrate
# coupling g0 (deep-ordered) is fixed and shared across all maps; only each map's own drive amplitude
# sweeps — a fair, per-map operating point, not a substrate tune.
def make_arms(sub, cfg, seed):
    N_C = sub.N_C
    d = cfg["d_mean"]
    P = jl_projection(N_C, d, seed)                    # SHARED by m1_phase and omega_jl (matched DOF)
    centers = population_centers(N_C, d, seed)
    sig = cfg["pop_sigma"]
    salt = seed
    kph, kom, kpop = cfg["knobs_phase"], cfg["knobs_omega"], cfg["knobs_pop"]

    def m1_factory(g):    return lambda tid, m: wrap(g * (P @ m))
    def om_factory(g):    return lambda tid, m: g * zscore(P @ m)
    def pop_factory(g):   return lambda tid, m: wrap(g * population_activation(m, centers, sig))
    def omg_factory(g):   return lambda tid, m: g * zscore(golden_code(tid, N_C))

    def scr(factory):     # same factory, PRIVATE meaning input (similarity destroyed, DOF preserved)
        return lambda g: (lambda tid, m: factory(g)(tid, private_meaning(tid, d, salt)))

    arms = {
        # name              channel  factory(knob)->code   knob_grid  is_sim  scramble_of
        "golden_phase":        ("phase", lambda g: (lambda tid, m: golden_code(tid, N_C)), [1.0], False, None),
        "m1_phase":            ("phase", m1_factory,  kph,  True,  None),
        "omega_jl":            ("omega", om_factory,  kom,  True,  None),
        "population_phase":    ("phase", pop_factory, kpop, True,  None),
        "omega_golden":        ("omega", omg_factory, kom,  False, None),
        # SCRAMBLES: identical factory, private meaning; SAME knob grid
        "m1_phase_SCR":        ("phase", scr(m1_factory),  kph,  True, "m1_phase"),
        "omega_jl_SCR":        ("omega", scr(om_factory),  kom,  True, "omega_jl"),
        "population_phase_SCR": ("phase", scr(pop_factory), kpop, True, "population_phase"),
    }
    meta = {"P_shape": P.shape, "centers_shape": centers.shape, "N_C": N_C, "d_mean": d}
    return arms, meta


# ============================================================================
# DATASET — settled readout feature + drive-ceiling feature, per arm
# ============================================================================
def feat_phase(theta):
    return np.concatenate([np.cos(theta), np.sin(theta)])


def build_arm_dataset(sub, toks, channel, code_fn, K, cfg, seed):
    """Returns X_read (settled readout feature), y, grp, X_drive (drive-ceiling feature)."""
    rng = np.random.default_rng(seed + 77)
    n_iter = cfg["n_iter"]
    Xr, Xd, y, grp = [], [], [], []
    for c, lst in toks.items():
        for (tid, m) in lst:
            code = code_fn(tid, m)                             # N_C vector (phases or omegas)
            assert code.shape == (sub.N_C,), f"drive dim {code.shape} != N_C={sub.N_C}"
            for _ in range(cfg["n_ctx"]):
                theta0 = wrap(rng.uniform(-np.pi, np.pi, sub.N))
                cl_dist = golden_code(int(rng.integers(1_000_000)), sub.N_D)  # per-input nuisance on D
                if channel == "phase":
                    clamp_S = np.concatenate([code, cl_dist])
                    th = sub.settle_phase(K, theta0, clamp_S, n_iter)
                    Xr.append(feat_phase(th[sub.R]))
                    Xd.append(feat_phase(code))               # drive ceiling = the clamp phases
                else:  # omega
                    omega_full = np.zeros(sub.N)
                    omega_full[sub.C] = code
                    th = sub.settle_omega(K, theta0, cl_dist, omega_full, n_iter)
                    ref = circmean(th[sub.FREE_omega])         # co-rotating frame
                    Xr.append(feat_phase(wrap(th[sub.R] - ref)))
                    Xd.append(code.copy())                     # drive ceiling = the omega vector itself
                y.append(c)
                grp.append(tid)
    return (np.array(Xr), np.array(y, dtype=int), np.array(grp, dtype=int), np.array(Xd))


# ============================================================================
# RULER — held-out concept decode (copied from w2_separation_diagnosis.py:238-305)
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


def split_syn(toks, frac_train, seed):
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


def split_syn3(toks, frac_fit, frac_val, seed):
    """3-way disjoint split of each concept's synonyms: TRAIN-FIT / TRAIN-VAL / TEST.  Selection of the
    operating-point knob uses FIT->VAL (train-internal); the reported held-out number fits FIT+VAL and
    scores TEST — so the sweep never selects on the test labels."""
    rng = np.random.default_rng(seed + 5)
    fit, val, te = set(), set(), set()
    for c, lst in toks.items():
        ids = [t for (t, _) in lst]
        rng.shuffle(ids)
        nf = int(round(frac_fit * len(ids)))
        nv = int(round(frac_val * len(ids)))
        nv = max(1, min(nv, len(ids) - nf - 1))          # keep TEST non-empty
        fit.update(ids[:nf]); val.update(ids[nf:nf + nv]); te.update(ids[nf + nv:])
    return fit, val, te


def _decode_ids(X, y, grp, fit_ids, score_ids, C):
    fm = np.isin(grp, list(fit_ids)); sm = np.isin(grp, list(score_ids))
    return heldout_decode_acc(X[fm], y[fm], X[sm], y[sm], C)


def score_arm(sub, toks, channel, factory, knobs, K, cfg, seed, splits, C):
    """Sweep the knob grid; SELECT the operating point on FIT->VAL; REPORT held-out acc + drive ceiling on
    (FIT+VAL)->TEST at the selected knob.  Returns the selected knob and both numbers."""
    fit_ids, val_ids, test_ids = splits
    best = None
    for kn in knobs:
        Xr, y, grp, Xd = build_arm_dataset(sub, toks, channel, factory(kn), K, cfg, seed)
        val_acc = _decode_ids(Xr, y, grp, fit_ids, val_ids, C)     # SELECTION (train-internal)
        if best is None or val_acc > best[1]:
            best = (kn, val_acc, Xr, y, grp, Xd)
    kn, val_acc, Xr, y, grp, Xd = best
    train_ids = fit_ids | val_ids
    test_acc = _decode_ids(Xr, y, grp, train_ids, test_ids, C)     # REPORT (held-out test)
    ceil_acc = _decode_ids(Xd, y, grp, train_ids, test_ids, C)     # drive-side ceiling at selected knob
    return {"channel": channel, "best_knob": kn, "val_acc": float(val_acc),
            "heldout_acc": float(test_acc), "drive_ceiling_acc": float(ceil_acc),
            "knobs": [float(k) for k in knobs]}


# ============================================================================
# ANTI-PPL METRIC PRE-CERT (two-sided, hard-gated FIRST; copied from
# w2_separation_diagnosis.py:311-345 — DETECT planted-generalizes + REJECT private-null)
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
    tr, te = split_syn(toks_stub, 0.5, seed)
    acc_pos, dpr_pos = score_heldout(Xp, yp, gp, tr, te, C)
    acc_null, dpr_null = score_heldout(Xn, yn, gn, tr, te, C)
    chance = 1.0 / C
    detect_ok = (acc_pos >= chance + 0.25) and (dpr_pos >= dpr_null + 1.0)
    null_ok = abs(acc_null - chance) < 0.08
    return {"planted_acc": acc_pos, "planted_dprime": dpr_pos, "null_acc": acc_null,
            "null_dprime_floor": dpr_null, "chance": chance,
            "detect_ok": bool(detect_ok), "null_ok": bool(null_ok),
            "pass": bool(detect_ok and null_ok)}


# ============================================================================
# MATCHED-DOF ASSERTION (control b — numeric)
# ============================================================================
def assert_matched_dof(sub, toks, arms, meta, K, cfg, seed):
    """Every arm drives N_C dims and decodes 2*N_R; every projection is (N_C x d); scrambles reuse the
    SAME projection object as their parent (checked by identical output on a shared private draw)."""
    N_C, N_R, d = sub.N_C, sub.N_R, meta["d_mean"]
    checks = {}
    checks["P_shape_NCxd"] = (meta["P_shape"] == (N_C, d))
    checks["centers_shape_NCxd"] = (meta["centers_shape"] == (N_C, d))
    # drive dim + readout dim identical across every arm (at each arm's first knob)
    c0, lst0 = next(iter(toks.items()))
    tid0, m0 = lst0[0]
    drive_dims, read_dims = set(), set()
    for name, (channel, factory, knobs, _is_sim, _scr) in arms.items():
        code_fn = factory(knobs[0])
        code = code_fn(tid0, m0)
        drive_dims.add(int(code.shape[0]))
        Xr, _, _, _ = build_arm_dataset(sub, {c0: lst0[:1]}, channel, code_fn, K,
                                        {**cfg, "n_ctx": 1}, seed)
        read_dims.add(int(Xr.shape[1]))
    checks["all_drive_dims_eq_NC"] = (drive_dims == {N_C})
    checks["all_read_dims_eq_2NR"] = (read_dims == {2 * N_R})
    # scramble shares parent projection: the SCR arm on m0 must equal the PARENT code on
    # private_meaning(tid0) at the SAME knob (proves same P/centers, only the INPUT was privatized).
    scr_ok = True
    for name, (channel, factory, knobs, _is_sim, scr_of) in arms.items():
        if scr_of is None:
            continue
        parent_factory, parent_knobs = arms[scr_of][1], arms[scr_of][2]
        assert list(knobs) == list(parent_knobs), f"{name} knob grid != parent"
        k0 = knobs[0]
        if not np.allclose(factory(k0)(tid0, m0),
                           parent_factory(k0)(tid0, private_meaning(tid0, d, seed))):
            scr_ok = False
    checks["scramble_shares_parent_projection"] = bool(scr_ok)
    ok = all(checks.values())
    return ok, checks


# ============================================================================
# ADJUDICATOR — the FROZEN both-way tokens (identical logic in the prereg §4)
# ============================================================================
def adjudicate(means):
    ch = means["chance"]
    g = means

    def clears(a):    return g[a] > ch + CLEAR_MARGIN
    def tie(a, b):    return abs(g[a] - g[b]) <= TIE_BAND
    def dropped(a):   return abs(g[a] - ch) < SCR_DROP

    structural_ok = (means.get("precert_pass", True) and means.get("dof_ok", True)
                     and means.get("selftest_ok", True))
    floor_ok = abs(g["acc_golden_phase"] - ch) < FLOOR_TOL

    if not structural_ok:
        return {"verdict": "VOID", "reason": "structural gate failed (precert/dof/selftest)",
                "structural_ok": False}
    if not floor_ok:
        return {"verdict": "VOID",
                "reason": f"floor gate: golden acc {g['acc_golden_phase']:.3f} not at chance {ch:.3f} "
                          f"(|.|>{FLOOR_TOL}) -> anchor broken", "structural_ok": True}

    phys = {"omega_jl": g["acc_omega_jl"], "population_phase": g["acc_population_phase"]}
    phys_best_arm = max(phys, key=phys.get)
    phys_best = phys[phys_best_arm]
    scr_key = {"omega_jl": "scr_omega_jl", "population_phase": "scr_population_phase"}[phys_best_arm]
    m1 = g["acc_m1_phase"]
    sim_arms = ["m1_phase", "omega_jl", "population_phase"]
    sim_vals = [g[f"acc_{a}"] for a in sim_arms]

    # --- 1. ALL-FAIL: no map (not even M-1) separates, yet meaning IS at the drive (drive ceiling clears)
    none_clear = (not clears("acc_m1_phase")) and (not clears("acc_omega_jl")) \
        and (not clears("acc_population_phase"))
    meaning_at_drive = g["ceil_m1_phase"] > ch + CLEAR_MARGIN
    if none_clear:
        if meaning_at_drive:
            return {"verdict": "ALL-FAIL", "phys_best_arm": phys_best_arm,
                    "reason": "no input map beats chance though the drive ceiling carries meaning -> "
                              "substrate cannot use ANY input map (OVERTURNS W2 input-map claim)",
                    "structural_ok": True}
        return {"verdict": "VOID", "reason": "no map clears AND drive ceiling ~chance -> map/rig broken, "
                "not a substrate result", "structural_ok": True}

    # --- 2. SIMILARITY-IS-ALL: all sim maps clear + all pairwise-tie + all scrambles drop
    all_clear = all(clears(f"acc_{a}") for a in sim_arms)
    all_tie = (max(sim_vals) - min(sim_vals)) <= TIE_BAND
    scr_all_drop = dropped("scr_m1_phase") and dropped("scr_omega_jl") and dropped("scr_population_phase")
    if all_clear and all_tie and scr_all_drop:
        return {"verdict": "SIMILARITY-IS-ALL-THAT-MATTERS", "phys_best_arm": phys_best_arm,
                "reason": "every similarity-preserving map ties (spread<=TIE) regardless of channel/code, "
                          "scrambles drop -> mechanism=similarity, physics is decoration",
                "structural_ok": True}

    # --- 3. PHYSICAL-MAP-WINS: phys matches/beats M-1 AND beats its scramble (which drops)
    phys_matches_or_beats = clears(f"acc_{phys_best_arm}") and (phys_best >= m1 - TIE_BAND)
    beats_scr = (phys_best - g[scr_key]) > SCR_BEAT and dropped(scr_key)
    if phys_matches_or_beats and beats_scr:
        return {"verdict": "PHYSICAL-MAP-WINS", "phys_best_arm": phys_best_arm,
                "reason": f"{phys_best_arm} ({phys_best:.3f}) matches/beats M-1 ({m1:.3f}) and beats its "
                          f"scramble ({g[scr_key]:.3f}) -> the drive map is FORCED, not chosen",
                "structural_ok": True}

    # --- 4. HAND-DESIGN-STILL-BEST: M-1 clears, physical clears (beats golden), but misses M-1
    if clears("acc_m1_phase") and clears(f"acc_{phys_best_arm}") and (phys_best < m1 - TIE_BAND):
        return {"verdict": "HAND-DESIGN-STILL-BEST", "phys_best_arm": phys_best_arm,
                "reason": f"M-1 ({m1:.3f}) > best physical ({phys_best_arm} {phys_best:.3f}) by >TIE; "
                          f"physical maps beat golden but miss the hand-designed anchor",
                "structural_ok": True}

    return {"verdict": "UNRESOLVED", "phys_best_arm": phys_best_arm,
            "reason": "leaderboard fits no frozen token cleanly; inspect surface", "structural_ok": True}


def adjudicator_selftest():
    """Planted leaderboards, one per token: assert the adjudicator both-way fires the intended verdict."""
    ch = 0.125
    base = {"chance": ch, "precert_pass": True, "dof_ok": True, "selftest_ok": True,
            "acc_golden_phase": 0.125, "ceil_m1_phase": 0.90,
            "scr_m1_phase": 0.13, "scr_omega_jl": 0.13, "scr_population_phase": 0.13}

    def L(**kw):
        d = dict(base); d.update(kw); return d

    cases = {
        # PHYSICAL-MAP-WINS: omega strictly beats M-1, population lags (so NOT all-tie), scrambles drop
        "PHYSICAL-MAP-WINS": L(acc_m1_phase=0.54, acc_omega_jl=0.66, acc_population_phase=0.40),
        # HAND-DESIGN-STILL-BEST: M-1 top, physical clear golden but miss M-1
        "HAND-DESIGN-STILL-BEST": L(acc_m1_phase=0.60, acc_omega_jl=0.40, acc_population_phase=0.38),
        # SIMILARITY-IS-ALL: all three sim maps within TIE and clear, scrambles drop
        "SIMILARITY-IS-ALL-THAT-MATTERS": L(acc_m1_phase=0.54, acc_omega_jl=0.55,
                                            acc_population_phase=0.52),
        # ALL-FAIL: nothing clears but the drive ceiling carries meaning
        "ALL-FAIL": L(acc_m1_phase=0.14, acc_omega_jl=0.13, acc_population_phase=0.13, ceil_m1_phase=0.90),
        # VOID (structural): precert failed
        "VOID_precert": L(acc_m1_phase=0.54, acc_omega_jl=0.55, acc_population_phase=0.52,
                          precert_pass=False),
        # VOID (floor): golden not at chance
        "VOID_floor": L(acc_golden_phase=0.40, acc_m1_phase=0.54, acc_omega_jl=0.55,
                        acc_population_phase=0.52),
        # VOID (map broken): nothing clears AND drive ceiling ~chance
        "VOID_mapbroken": L(acc_m1_phase=0.13, acc_omega_jl=0.13, acc_population_phase=0.13,
                            ceil_m1_phase=0.13),
    }
    results = {}
    ok = True
    for want, means in cases.items():
        got = adjudicate(means)["verdict"]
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
                "N_C": 6, "N_D": 3, "N_R": 6, "N_H": 8, "n_ctx": 2, "n_iter": 20,
                "g0": 1.5, "pop_sigma": 1.0,
                "knobs_phase": [1.0, 2.0], "knobs_omega": [1.0, 3.0], "knobs_pop": [3.0],
                "seeds": [0]}
    # verdict scale mirrors W2 (w2_separation_diagnosis.py:535) so the golden floor / M-1 anchor reproduce.
    # Knob grids = each channel's "concept spread vs tongue width" operating point (DRIVE_MAPS §2.5),
    # SELECTED on the train-internal val split (score_arm) — never on the test labels.
    return {"C": 8, "d_mean": 8, "n_syn": 12, "jitter": 0.15, "frac_fit": 0.5, "frac_val": 0.25,
            "N_C": 8, "N_D": 4, "N_R": 8, "N_H": 14, "n_ctx": 4, "n_iter": 40,
            "g0": 3.0, "pop_sigma": 1.0,
            "knobs_phase": [0.5, 1.0, 2.0], "knobs_omega": [1.0, 3.0, 5.0, 8.0], "knobs_pop": [1.0, 3.0, 6.0],
            "seeds": [0, 1, 2]}


# ============================================================================
# ONE SEED — score every arm
# ============================================================================
def run_seed(cfg, seed):
    sub = Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], seed)
    toks, _ = make_semantics(cfg["C"], cfg["d_mean"], cfg["n_syn"], cfg["jitter"], seed)
    splits = split_syn3(toks, cfg["frac_fit"], cfg["frac_val"], seed)
    K = sub.K(cfg["g0"])
    arms, meta = make_arms(sub, cfg, seed)
    dof_ok, dof_checks = assert_matched_dof(sub, toks, arms, meta, K, cfg, seed)
    per_arm = {}
    for name, (channel, factory, knobs, _is_sim, _scr) in arms.items():
        per_arm[name] = score_arm(sub, toks, channel, factory, knobs, K, cfg, seed, splits, cfg["C"])
    return {"seed": seed, "chance": 1.0 / cfg["C"], "per_arm": per_arm,
            "dof_ok": bool(dof_ok), "dof_checks": dof_checks}


def aggregate(seed_rows, precert_pass, selftest_ok):
    arms = list(seed_rows[0]["per_arm"].keys())
    means = {"chance": seed_rows[0]["chance"], "precert_pass": bool(precert_pass),
             "selftest_ok": bool(selftest_ok),
             "dof_ok": bool(all(r["dof_ok"] for r in seed_rows))}
    for a in arms:
        means[f"acc_{a}"] = float(np.mean([r["per_arm"][a]["heldout_acc"] for r in seed_rows]))
        means[f"ceil_{a}"] = float(np.mean([r["per_arm"][a]["drive_ceiling_acc"] for r in seed_rows]))
        means[f"knob_{a}"] = float(np.mean([r["per_arm"][a]["best_knob"] for r in seed_rows]))
    # scramble keys the adjudicator reads: scr_<parent> := acc of <parent>_SCR
    for parent in ["m1_phase", "omega_jl", "population_phase"]:
        means[f"scr_{parent}"] = means[f"acc_{parent}_SCR"]
    return means


def print_leaderboard(means):
    ch = means["chance"]
    order = ["golden_phase", "m1_phase", "omega_jl", "population_phase", "omega_golden",
             "m1_phase_SCR", "omega_jl_SCR", "population_phase_SCR"]
    print(f"\n  {'arm':22s} {'held-out acc':>12s} {'drive ceiling':>14s} {'best knob':>10s}   (chance={ch:.3f})")
    for a in order:
        k = f"acc_{a}"
        if k in means:
            print(f"  {a:22s} {means[k]:>12.3f} {means['ceil_'+a]:>14.3f} {means['knob_'+a]:>10.2f}")


# ============================================================================
# SMOKE  (machinery + pre-cert + self-test + tiny pass; NOT the verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    print("=" * 100)
    print(f"DRIVE-MAPS [SMOKE]  (C={cfg['C']}, chance={1.0/cfg['C']:.3f}, seeds={cfg['seeds']}) — "
          "machinery only, NOT the verdict")
    print("=" * 100)

    print("\n[1] ANTI-PPL METRIC PRE-CERT (two-sided, hard-gated FIRST):")
    pc = precert_ruler(cfg["C"], cfg["n_syn"], cfg["N_R"], seed=0)
    print(f"    planted acc={pc['planted_acc']:.3f} d'={pc['planted_dprime']:.2f} (detect_ok={pc['detect_ok']})  "
          f"null acc={pc['null_acc']:.3f} floor d'={pc['null_dprime_floor']:.2f} (null_ok={pc['null_ok']})")
    print(f"    => PRE-CERT PASS = {pc['pass']}")

    print("\n[2] ADJUDICATOR SELF-TEST (planted leaderboards, both-way):")
    st_ok, st = adjudicator_selftest()
    for want, r in st.items():
        print(f"    {want:34s} want={r['want']:30s} got={r['got']:30s} {'OK' if r['pass'] else 'FAIL'}")
    print(f"    => SELF-TEST PASS = {st_ok}")

    print("\n[3] MATCHED-DOF ASSERTION (control b) + tiny scoring pass:")
    row = run_seed(cfg, cfg["seeds"][0])
    for k, v in row["dof_checks"].items():
        print(f"    dof.{k:34s} = {v}")
    print(f"    => MATCHED-DOF OK = {row['dof_ok']}")

    means = aggregate([row], pc["pass"], st_ok)
    print_leaderboard(means)
    adj = adjudicate(means)
    print(f"\n[4] ADJUDICATION (on the tiny smoke numbers — machinery check, magnitudes NOT the verdict):")
    print(f"    verdict = {adj['verdict']}")
    print(f"    reason  = {adj['reason']}")

    all_ok = pc["pass"] and st_ok and row["dof_ok"]
    print("\n" + "=" * 100)
    print(f"SMOKE {'PASS' if all_ok else 'FAIL'}  (pre-cert={pc['pass']}, self-test={st_ok}, "
          f"matched-DOF={row['dof_ok']})   ({round(time.time()-t0,1)}s)")
    print("=" * 100)
    out = {"mode": "smoke", "config": cfg, "precert": pc, "selftest": st,
           "seed_row": row, "means": means, "adjudication": adj,
           "smoke_pass": bool(all_ok), "runtime_seconds": round(time.time() - t0, 1)}
    with open(os.path.join(_HERE, "drive_maps_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED — this agent does NOT fire it)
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
    print("=" * 100)
    print("DRIVE-MAPS [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 100)
    pc = precert_ruler(cfg["C"], cfg["n_syn"], cfg["N_R"], seed=0)
    if not pc["pass"]:
        sys.exit("VERDICT ABORTED: anti-PPL metric pre-cert FAILED -> VOID (results UNCERTIFIED).")
    st_ok, st = adjudicator_selftest()
    if not st_ok:
        sys.exit("VERDICT ABORTED: adjudicator self-test FAILED (a frozen token does not fire both-way) -> VOID.")
    seed_rows = []
    for sd in cfg["seeds"]:
        row = run_seed(cfg, sd)
        seed_rows.append(row)
        pa = row["per_arm"]
        print(f"\n[seed {sd}] (matched-DOF ok={row['dof_ok']})")
        for a in ["golden_phase", "m1_phase", "omega_jl", "population_phase", "omega_golden"]:
            print(f"    {a:18s} acc={pa[a]['heldout_acc']:.3f} ceil={pa[a]['drive_ceiling_acc']:.3f}")
    means = aggregate(seed_rows, pc["pass"], st_ok)
    print_leaderboard(means)
    adj = adjudicate(means)
    print("\n" + "=" * 100)
    print(f"VERDICT = {adj['verdict']}")
    print(f"  {adj['reason']}")
    print("=" * 100)
    out = {"mode": "verdict", "config": cfg, "precert": pc, "selftest_ok": st_ok,
           "seed_rows": seed_rows, "means": means, "adjudication": adj,
           "runtime_seconds": round(time.time() - t0, 1)}
    with open(os.path.join(_HERE, "drive_maps_results.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + pre-cert + self-test + tiny pass; NOT verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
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
