#!/usr/bin/env python3
"""
READOUT-CANDIDATES — does a PHYSICAL / FORCED readout match the info-presence ceiling? (BUILD+SMOKE+GATE)

Instantiates docs/READOUT_CANDIDATES_PREREG_2026-07-08.md.  ONE rig that pits the top FORCED readout
candidates (from the diagnosis fork LINEAR-PRESENT-WRONG-MAP + the slate's rank-1/2, READOUT_CANDIDATE_
SLATE_2026-07-08.md:213-220) against the two HONEST baselines:
  CEILING  learned-linear / MLP head (the info-presence ORACLE — target to MATCH or BEAT)
  FLOOR    naive emergent decode (nearest INPUT codeword — the failing physical readout to beat)

OWN NEW FILE.  Imports experiments/ep_kuramoto/rolling_ep.py READ-ONLY (Grammar, Substrate, Encoder,
train_arm, score_heldout, decode_verb, MLPHead, _settle_forward_traj, wrap, attach_slices, enc_of) —
NO edits to it or to docs/ROLLING_EP_PREREG_2026-07-08.md (a live agent owns both; collision).  No
engine, no lake, no git write.  Deterministic: numpy default_rng only, NO raw hash().

THE DIAGNOSIS FORK (READOUT_DIAGNOSIS_2026-07-08.md:19-34,151-163, MEASURED, two-sided-guarded):
LINEAR-PRESENT-WRONG-MAP.  At Delta=1 emergent fixed template reads 0.508 (chance); a learned LINEAR
head on [cos th_R, sin th_R] reads 0.977; a nonlinear MLP (14x params) adds nothing (delta_nl=0).  The
settle takes the input codeword c_v to a DIFFERENT, still-linearly-separable attractor  settled(R) ~= M c_v.
The emergent decode templates the INPUT codeword c_v (WRONG); it should template the SETTLE-IMAGE M c_v.

THE FORCED FIX (SLATE rank 1, :98-151,222-247).  M is the linear response of the clamped relaxation, a
KERNEL LAW (BindingRelaxation.lean:90 restrictedEnergy_hasGradientAt; :148 binding_unique_critical_of_
strictMonoGrad; :164 kuramoto_binding_omegaLimit_subset_critical — all PROVEN-KERNEL).  So M c_v =
settle(c_v) is COMPUTABLE FROM THE LAW with ZERO trained params: template the settled state against the
dictionary PROPAGATED THROUGH THE SUBSTRATE'S OWN CLAMPED RELAXATION.  If that FORCED template reaches
the learned-linear ceiling, the mouth is a LAW, not an engineering choice.

CANDIDATES (top 2-3, led by matched-filter — the fork the diagnosis indicates):
  C1  FORCED-PROPTEMPLATE  hard nearest-codeword vs the LAW-propagated class templates c_hat_v (rank1 hard)
  C2  FORCED-MATCHED-FILTER whitened (Sigma^-1) soft matched filter vs the SAME templates (rank1f, NP-optimal,
                            cures cos-overlap dilution — the program's 3rd metric bite, READOUT_PHYSICS:149-156)
  C3  FORCED-EIGEN-TEMPLATE C1 with a forced Fiedler-mode (coupling-Laplacian, DC dropped) front-end (rank2)
BASELINES (measured in-rig at verdict scale):
  B_ceil_lin  learned-linear ridge on [cos,sin,1]  (the info-presence ORACLE; the ceiling)
  B_ceil_mlp  1-hidden MLP (measures delta_nl -> is the ceiling LINEAR or NONLINEAR)
  B_floor     naive emergent decode (nearest INPUT codeword)  (the physical FLOOR to beat)
  aux_centroid class-conditional mean templates from LABELED fit-stream (empirical-optimal template;
               tests M-stationarity: forced-vs-empirical template gap — NOT forced, clearly labeled)

FROZEN both-way tokens per candidate (BEFORE any scoring; SLATE:109-113,132-134):
  READOUT-SOLVED             forced acc >= ceiling - MARGIN_SOLVED  (matches the MLP ceiling by a PRINCIPLE)
  READOUT-PARTIAL            beats FLOOR + MARGIN_FLOOR but misses the ceiling
  READOUT-FLOOR-BOUND        does NOT beat the floor
  + ANTI-TRIVIALITY GUARD    label-shuffle -> chance, phase-random settle -> chance, templates DISTINCT,
                             zero fitted class-direction DOF.  A SOLVED/PARTIAL that fails the guard is
                             TRIVIAL-REJECTED (a spurious win).
ARCHITECTURE verdict (over all guard-passing forced candidates + delta_nl):
  FORCED-READOUT-EXISTS         best forced = SOLVED  (a law reads the mind)
  FORCED-READOUT-PARTIAL        best forced = PARTIAL (frontier: beats floor, misses ceiling)
  READOUT-NONLINEAR-CEILING     all forced floor-bound AND delta_nl>=MARGIN_NL (only a deep head; genuinely nonlinear)
  READOUT-LEARNED-LINEAR-CEILING all forced floor-bound AND delta_nl~0 (a TRAINED linear head reads it, no forced one)

ANTI-PPL METRIC PRE-CERT (hard-gated FIRST, AT VERDICT SCALE — the cos-overlap-dilution lesson): the
readout scorer must DETECT a planted decodable signal (nearest-codeword & whitened-MF >> chance) AND
REJECT an i.i.d. null (at chance), at the SAME N_R and held-out CUE count the verdict runs.  Plus a
dilution sub-guard (whitening must not lose a low-SNR planted margin).  A fail ABORTS before scoring.

Held-out generalization: forced templates + Sigma built from LAW-generated probes / a disjoint FIT
stream (NO held-out labels); oracle heads FIT on the fit stream; EVERYTHING scored on a disjoint
held-out stream (seed 5000+).  Byte-faithful to rolling_ep.score_heldout (same seed+999 rollout via
_settle_forward_traj at step_size(K)); my naive-emergent reproduces the deployed emergent acc exactly.

Matched capacity: every readout's fitted-class-direction DOF is reported; forced candidates carry ZERO,
asserted < the oracle's DOF (a physical readout beating a bigger MLP is only fair at matched params).

Run:  python3 readout_candidates.py --smoke            (machinery + pre-cert + all readouts; NOT a verdict)
      python3 readout_candidates.py --run --confirm-verdict   (GATED; refuses until prereg git-committed)
This agent does NOT fire the verdict.
"""

import argparse
import json
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import rolling_ep as R  # noqa: E402  READ-ONLY reuse of the frozen rig (imported at HEAD; never edited)

PREREG = "docs/READOUT_CANDIDATES_PREREG_2026-07-08.md"

# ---- FROZEN margins (pre-registered; never rounded up mid-run) ----
MARGIN_SOLVED = 0.05   # forced >= ceiling - this  -> SOLVED (matches info-presence oracle)
MARGIN_FLOOR = 0.05    # forced >= floor + this    -> beats the failing physical readout
MARGIN_CHANCE = 0.06   # anti-triviality: shuffled / phase-random must be <= chance + this
MARGIN_NL = 0.05       # delta_nl >= this          -> the ceiling is genuinely NONLINEAR
INFO_GATE = 0.30       # oracle - chance >= this   -> the info is present (else nothing to test)
TEMPL_MIN_DIST = 0.30  # min pairwise ring-distance between forced templates (anti-collapse), radians


# ============================================================================
# deterministic feature maps on a settled readout state theta_R (N_R phases)
# ============================================================================
def feat_cs(TH):
    """[cos, sin] first-harmonic embedding — the F1 rung (LIVING_MIND_ARCHITECTURE:2115 via
    READOUT_DIAGNOSIS:165-168); the whole readout family lives above the deployed magnitude-only |dtheta|."""
    return np.hstack([np.cos(TH), np.sin(TH)])


def circular_mean(TH_stack, axis=0):
    """Ring-respecting mean of phases (used to build law-propagated templates)."""
    z = np.exp(1j * TH_stack).mean(axis=axis)
    return np.angle(z)


def ring_pairwise_min_dist(templates):
    """Min over class-pairs of the mean per-site ring distance |wrap(a-b)| — templates must be DISTINCT."""
    A = len(templates)
    m = np.inf
    for u in range(A):
        for v in range(u + 1, A):
            d = float(np.mean(np.abs(R.wrap(templates[u] - templates[v]))))
            m = min(m, d)
    return m if np.isfinite(m) else 0.0


# ============================================================================
# byte-faithful rollout — mirror rolling_ep.score_heldout / readout_diagnosis.collect EXACTLY
# ============================================================================
def roll_capture(sub, K, enc, stream, want_positions, step, n_iter, theta_init):
    """Roll the trained substrate over `stream` (teacher-forced clamps), warm-starting each settle from
    the carried state, and capture theta_post (all N) at each position in `want_positions`.  Uses
    rolling_ep._settle_forward_traj at the SAME step / n_iter the deployed scorer uses -> the captured
    theta_R is byte-identical to score_heldout's emergent feature (cross-checked in main)."""
    N = sub.N
    theta_carry = theta_init.copy()
    caught = {}
    for k in range(len(stream) - 1):
        clamp_S = enc.codeword(stream[k])[sub.S]
        traj = R._settle_forward_traj(sub, K, theta_carry, clamp_S, step, n_iter)
        theta_free = traj[-1]
        if k in want_positions:
            caught[k] = theta_free.copy()
        theta_carry = theta_free.copy()
    return caught


def collect_cue(sub, K, enc, gram, stream, cue_feat, cfg, seed):
    """Held-out feature collection at CUE steps.  Init the carry with the SAME seed offset (seed+999)
    score_heldout uses, so theta_post[R] matches the deployed scorer byte-for-byte."""
    step = sub.step_size(K)
    n_iter = cfg["settle_iter"]
    theta_init = R.wrap(np.random.default_rng(seed + 999).uniform(-np.pi, np.pi, size=sub.N))
    caught = roll_capture(sub, K, enc, stream, set(cue_feat.keys()), step, n_iter, theta_init)
    ks = sorted(caught.keys())
    TH = np.stack([caught[k][sub.R] for k in ks])          # (n_cue, N_R) settled readout phases
    y = np.array([cue_feat[k] for k in ks], dtype=int)
    return TH, y


# ============================================================================
# THE FORCED TEMPLATE — propagate the dictionary through the substrate's OWN clamped relaxation
# ============================================================================
def build_forced_templates(sub, K, enc, gram, cfg, seed):
    """FORCED (zero label-fitted params).  For each verb class v, synthesize the MINIMAL generative
    context that plants subject v — [SUBJ_v, (gap distractors), CUE] — from the EXOGENOUS dictionary
    (the same alphabet the writer uses; SLATE:38-53 the alphabet is exogenous, the MAP is the law) and
    roll it through the substrate's own settle (trained K, same step/n_iter as scoring).  The settled
    readout phase at the CUE step IS the class-conditional settled mean c_hat_v = M c_v (SLATE:98-120).
    Marginalize the random distractors + init by circular-averaging over a few deterministic fillings.
    Uses ONLY: trained K (the law in context), the dictionary, the settle operator.  NO held-out labels,
    NO fitted weights."""
    step = sub.step_size(K)
    n_iter = cfg["settle_iter"]
    n_fill = cfg["templ_fillings"]
    n_init = cfg["templ_inits"]
    templates = []
    for v in range(gram.A):
        caps = []
        for fi in range(n_fill):
            rng = np.random.default_rng(70000 + seed * 131 + v * 17 + fi)   # deterministic filler draws
            block = [gram.subj(v)]
            for _ in range(gram.gap):
                block.append(gram.dist(int(rng.integers(gram.D))))
            cue_pos = len(block)
            block.append(gram.CUE)
            block.append(gram.verb(v))                 # keep block shape; readout reads at cue_pos only
            block = np.array(block, dtype=int)
            for ii in range(n_init):
                th0 = R.wrap(np.random.default_rng(80000 + seed * 91 + v * 7 + fi * 3 + ii)
                             .uniform(-np.pi, np.pi, size=sub.N))
                caught = roll_capture(sub, K, enc, block, {cue_pos}, step, n_iter, th0)
                caps.append(caught[cue_pos][sub.R])
        templates.append(circular_mean(np.stack(caps), axis=0))    # (N_R,) law-propagated template
    return np.stack(templates)                                     # (A, N_R)


def build_input_templates(enc, gram, sub):
    """The naive FLOOR template: the raw INPUT verb codewords restricted to R (what decode_verb uses;
    rolling_ep.py:242-248).  Templates the PRE-settle codeword -> chance (READOUT_DIAGNOSIS:91)."""
    verb_ids = [gram.verb(a) for a in range(gram.A)]
    return np.stack([enc.codeword(v)[sub.R] for v in verb_ids])    # (A, N_R)


# ============================================================================
# READOUT DECODERS (all take settled phases TH (n, N_R) + templates (A, N_R))
# ============================================================================
def decode_nearest(TH, templates):
    """Hard nearest-codeword: argmin_v sum_r (1 - cos(theta_r - c_hat_{v,r}))  (C1 / floor)."""
    cost = np.sum(1.0 - np.cos(TH[:, None, :] - templates[None, :, :]), axis=2)
    return np.argmin(cost, axis=1)


def decode_matched_filter(TH, templates, Sigma_inv):
    """Whitened matched filter (C2): Mahalanobis-nearest to the propagated templates in the settled-state
    NOISE metric -- argmin_v (phi-t_v)^T Sigma^-1 (phi-t_v), phi=[cos,sin], t_v=[cos c_hat,sin c_hat],
    Sigma the WITHIN-class settled-state covariance.  This is the Neyman-Pearson-optimal detector for
    settled ~= M c_v + Gaussian(Sigma) noise; it down-weights high-variance washed-out modes and so cures
    the cos-overlap dilution (READOUT_PHYSICS:149-156).  Zero fitted class DIRECTIONS (they come from the
    law-propagated templates); Sigma is a measured observable (SLATE:135-137)."""
    phi = feat_cs(TH)                                  # (n, 2 N_R)
    T = feat_cs(templates)                             # (A, 2 N_R)
    # -(phi - t_v)^T Sigma^-1 (phi - t_v) = phi.Sinv.t_v*2 - t_v.Sinv.t_v - phi.Sinv.phi (last term const in v)
    lin = phi @ (Sigma_inv @ T.T)                      # (n, A)  cross term
    quad = 0.5 * np.einsum("ai,ij,aj->a", T, Sigma_inv, T)   # (A,)  template self-norm
    return np.argmax(lin - quad[None, :], axis=1)


def within_class_cov(X, y, A):
    """Pooled WITHIN-class covariance (the noise covariance for the matched filter).  Label-informed but
    an observable of the substrate's settled-state fluctuations; carries no fitted class directions."""
    Xc = X.copy()
    for v in range(A):
        m = y == v
        if m.sum() > 0:
            Xc[m] = X[m] - X[m].mean(0)
    return Xc.T @ Xc / max(len(X), 1)


def fiedler_frontend(sub, K, k):
    """FORCED basis (C3): top-k low-lambda Fiedler eigenvectors of the readout sub-block's coupling
    Laplacian, DC/uniform mode dropped (READOUT_DIAGNOSIS:130 'keep the top few modes, not R_0'; SLATE
    :153-173 basis forced = coupling spectrum, Fiedler.lean:26 fiedler_sum_zero / ModeMap.lean:76,88,101
    PLM-fingerprint gauge+relabel invariant, all PROVEN-KERNEL).  Returns a (N_R, k) projector P whose
    columns are Fiedler modes; used as phase-space rotation on [cos,sin] independently."""
    W = np.abs(K[np.ix_(sub.R, sub.R)])                # readout-site coupling weights (magnitude)
    np.fill_diagonal(W, 0.0)
    L = np.diag(W.sum(1)) - W                          # graph Laplacian of the R sub-block
    w, U = np.linalg.eigh(L)                           # ascending eigenvalues; U[:,0] ~ DC/uniform
    # drop the DC/constant mode (index 0), keep the next k low-lambda Fiedler modes
    kk = min(k, U.shape[1] - 1)
    return U[:, 1:1 + kk]                              # (N_R, kk)


def project_templates_and_states(TH, templates, P):
    """Apply the forced Fiedler projector P (N_R,k) to cos & sin channels of states and templates."""
    def proj(X):   # X (m, N_R) -> reduced [cosProj, sinProj]  (m, 2k)
        return np.hstack([np.cos(X) @ P, np.sin(X) @ P])
    return proj(TH), proj(templates)


def decode_nearest_projected(TH, templates, P):
    """C3 hard decode in the forced Fiedler subspace (Euclidean nearest on the projected [cos,sin])."""
    Xs, Ts = project_templates_and_states(TH, templates, P)
    d = np.sum((Xs[:, None, :] - Ts[None, :, :]) ** 2, axis=2)
    return np.argmin(d, axis=1)


# ============================================================================
# LEARNED baselines (the info-presence ORACLE ceiling) — held-out, standardized
# ============================================================================
def _standardize(X, mu=None, sd=None):
    if mu is None:
        mu = X.mean(0)
        sd = X.std(0) + 1e-8
    return (X - mu) / sd, mu, sd


def fit_ridge(X, y, A, ridge=1e-2):
    Xb = np.hstack([X, np.ones((len(X), 1))])
    Y = np.eye(A)[y]
    G = Xb.T @ Xb + ridge * np.eye(Xb.shape[1])
    return np.linalg.solve(G, Xb.T @ Y)


def pred_ridge(X, W):
    return np.argmax(np.hstack([X, np.ones((len(X), 1))]) @ W, axis=1)


def linprobe(Xtr, ytr, Xte, yte, A, ridge=1e-2):
    Xs, mu, sd = _standardize(Xtr)
    W = fit_ridge(Xs, ytr, A, ridge)
    Xte_s, _, _ = _standardize(Xte, mu, sd)
    tr = float(np.mean(pred_ridge(Xs, W) == ytr))
    te = float(np.mean(pred_ridge(Xte_s, W) == yte))
    return te, tr, W


def fit_mlp(X, y, A, hidden, steps=500, lr=0.5, l2=1e-3, seed=0):
    rng = np.random.default_rng(seed)
    n, d = X.shape
    W1 = rng.normal(0, np.sqrt(2.0 / d), (d, hidden)); b1 = np.zeros(hidden)
    W2 = rng.normal(0, np.sqrt(2.0 / hidden), (hidden, A)); b2 = np.zeros(A)
    Y = np.eye(A)[y]
    for _ in range(steps):
        H = X @ W1 + b1
        Hr = np.maximum(H, 0.0)
        logits = Hr @ W2 + b2
        Z = logits - logits.max(1, keepdims=True)
        P = np.exp(Z); P /= P.sum(1, keepdims=True)
        dlog = (P - Y) / n
        gW2 = Hr.T @ dlog + l2 * W2; gb2 = dlog.sum(0)
        dH = (dlog @ W2.T) * (H > 0)
        gW1 = X.T @ dH + l2 * W1; gb1 = dH.sum(0)
        W1 -= lr * gW1; b1 -= lr * gb1; W2 -= lr * gW2; b2 -= lr * gb2
    return (W1, b1, W2, b2)


def mlp_acc(Xtr, ytr, Xte, yte, A, hidden, seed=0):
    Xs, mu, sd = _standardize(Xtr)
    params = fit_mlp(Xs, ytr, A, hidden, seed=seed)
    Xte_s, _, _ = _standardize(Xte, mu, sd)
    W1, b1, W2, b2 = params
    pred = np.argmax(np.maximum(Xte_s @ W1 + b1, 0.0) @ W2 + b2, axis=1)
    return float(np.mean(pred == yte))


# ============================================================================
# ANTI-PPL METRIC PRE-CERT (hard-gated FIRST, AT VERDICT SCALE)
# ============================================================================
def precert_readout_metric(N_R, n_heldout, A, seed=0):
    """Two-sided guard on the READOUT scorer itself, at the verdict's N_R and held-out CUE count.
    PLANTED: settled ~= M c_v + noise with KNOWN, separable class means -> nearest-codeword AND whitened
    matched filter must score >> chance (DETECT).  NULL: labels independent of state -> both at chance
    (REJECT).  DILUTION sub-guard: at a low per-site SNR the whitened MF must retain a planted margin the
    raw summed-(1-cos) template loses (the program's 3rd bite, cos-overlap dilution)."""
    rng = np.random.default_rng(seed)
    chance = 1.0 / A
    # --- planted class means (well separated on the ring) ---
    mu = rng.uniform(-np.pi, np.pi, (A, N_R))
    while ring_pairwise_min_dist(mu) < 0.6:            # ensure separable planted templates
        mu = rng.uniform(-np.pi, np.pi, (A, N_R))

    def gen(n, snr, null=False):
        y = rng.integers(A, size=n)
        base = mu[y] if not null else rng.uniform(-np.pi, np.pi, (n, N_R))
        TH = R.wrap(base + rng.normal(0, snr, (n, N_R)))
        return TH, y

    # POSITIVE detect at verdict scale (moderate noise)
    THp, yp = gen(n_heldout, 0.5)
    Sig = within_class_cov(feat_cs(THp), yp, A) + 1e-3 * np.eye(2 * N_R)
    Sinv = np.linalg.inv(Sig)
    acc_near_pos = float(np.mean(decode_nearest(THp, mu) == yp))
    acc_mf_pos = float(np.mean(decode_matched_filter(THp, mu, Sinv) == yp))
    # NULL reject
    THn, yn = gen(n_heldout, 0.5, null=True)
    acc_near_null = float(np.mean(decode_nearest(THn, mu) == yn))
    acc_mf_null = float(np.mean(decode_matched_filter(THn, mu, Sinv) == yn))
    # DILUTION (cos-overlap bite, mirrored on the diagnosis physics): a HANDFUL of sites carry the clean
    # class signal, the rest are HIGH-VARIANCE nuisance carrying NO class info (the washed-out collective
    # modes the diagnosis says to discard, READOUT_DIAGNOSIS:123-130).  The raw nearest-codeword weights
    # ALL sites equally -> the nuisance sites DILUTE the clean margin.  Sigma captures the nuisance sites
    # as high-variance directions, so the whitened MF (Sigma^-1) down-weights them and RECOVERS the margin
    # -- the cure for the cos-overlap dilution the program was bitten by (READOUT_PHYSICS:149-156).
    nd = max(n_heldout, 400)
    n_clean = max(2, N_R // 3)
    mu_d = rng.uniform(-np.pi, np.pi, (A, N_R))
    while ring_pairwise_min_dist(mu_d[:, :n_clean]) < 1.2:          # STRONG separation on the clean sites
        mu_d = rng.uniform(-np.pi, np.pi, (A, N_R))
    yd = rng.integers(A, size=nd)
    THd = R.wrap(mu_d[yd] + rng.normal(0, 0.25, (nd, N_R)))
    THd[:, n_clean:] = R.wrap(rng.uniform(-np.pi, np.pi, (nd, N_R - n_clean)))   # nuisance sites: pure noise
    Sd = within_class_cov(feat_cs(THd), yd, A) + 1e-3 * np.eye(2 * N_R)
    acc_near_dil = float(np.mean(decode_nearest(THd, mu_d) == yd))
    acc_mf_dil = float(np.mean(decode_matched_filter(THd, mu_d, np.linalg.inv(Sd)) == yd))

    detect_ok = (acc_near_pos >= 0.85) and (acc_mf_pos >= 0.85)
    null_ok = (abs(acc_near_null - chance) < 0.10) and (abs(acc_mf_null - chance) < 0.10)
    # whitened MF must recover a meaningful margin over the diluted raw template (whitening HELPS here)
    dilution_ok = (acc_mf_dil >= acc_near_dil + 0.05)
    return {"planted_nearest": acc_near_pos, "planted_matchedfilter": acc_mf_pos,
            "null_nearest": acc_near_null, "null_matchedfilter": acc_mf_null,
            "dilution_nearest": acc_near_dil, "dilution_matchedfilter": acc_mf_dil,
            "N_R": N_R, "n_heldout": n_heldout, "chance": chance,
            "detect_ok": bool(detect_ok), "null_ok": bool(null_ok), "dilution_ok": bool(dilution_ok),
            "pass": bool(detect_ok and null_ok and dilution_ok)}


# ============================================================================
# per-seed / per-gap driver — all readouts on ONE trained substrate
# ============================================================================
def run_seed_gap(cfg, gap, seed):
    gram = R.Grammar(A=cfg["A"], D=cfg["D"], gap=gap)
    sub = R.Substrate(cfg["N_S"], cfg["N_R"], cfg["N_H"], seed=seed)
    R.attach_slices(gram, sub)
    enc = R.enc_of(gram, sub)
    chance = 1.0 / gram.A

    # streams: K trained on tr (1000+); learned heads FIT on a disjoint fit stream (3000+); EVERYTHING
    # scored on the disjoint held-out stream (5000+) -> temporal generalization (READOUT_DIAGNOSIS:47-51).
    tr_tok, _, tr_cfeat = gram.make_stream(cfg["train_blocks"], seed=1000 + seed)
    fit_tok, _, fit_cfeat = gram.make_stream(cfg["fit_blocks"], seed=3000 + seed)
    ho_tok, ho_cpos, ho_cfeat = gram.make_stream(cfg["ho_blocks"], seed=5000 + seed)
    K = R.train_arm(sub, enc, gram, tr_tok, tr_cfeat, "full", cfg, seed)

    # ---- faithfulness anchor: my naive-emergent MUST equal the deployed scorer's emergent acc ----
    emg_deployed, _, _ = R.score_heldout(sub, enc, gram, K, ho_tok, ho_cpos, ho_cfeat, cfg, seed,
                                         readout="emergent")
    TH_ho, y_ho = collect_cue(sub, K, enc, gram, ho_tok, ho_cfeat, cfg, seed)
    input_templates = build_input_templates(enc, gram, sub)
    emg_mine = float(np.mean(decode_nearest(TH_ho, input_templates) == y_ho))
    faithful = abs(emg_mine - emg_deployed) < 1e-9

    # ---- fit-stream features (for the ORACLE heads + Sigma; NO held-out labels touched) ----
    TH_fit, y_fit = collect_cue(sub, K, enc, gram, fit_tok, fit_cfeat, cfg, seed)

    # ===================== BASELINES =====================
    # B_floor: naive emergent (nearest INPUT codeword) — the failing physical readout
    b_floor = emg_mine
    # B_ceil_lin: learned-linear oracle on [cos,sin,1] (fit on fit stream, scored held-out)
    Xf, Xh = feat_cs(TH_fit), feat_cs(TH_ho)
    ceil_lin, ceil_lin_tr, W_lin = linprobe(Xf, y_fit, Xh, y_ho, gram.A)
    # B_ceil_mlp: nonlinear head (measures delta_nl -> LINEAR vs NONLINEAR ceiling)
    ceil_mlp = mlp_acc(Xf, y_fit, Xh, y_ho, gram.A, cfg["mlp_hidden"], seed=seed)
    delta_nl = ceil_mlp - ceil_lin
    ceiling = max(ceil_lin, ceil_mlp)                  # the info-presence ceiling (best trained head)
    lin_dof = (2 * sub.N_R + 1) * gram.A               # learned-linear fitted params
    mlp_dof = (2 * sub.N_R) * cfg["mlp_hidden"] + cfg["mlp_hidden"] + cfg["mlp_hidden"] * gram.A + gram.A

    # ===================== FORCED CANDIDATES =====================
    forced_templates = build_forced_templates(sub, K, enc, gram, cfg, seed)   # LAW-propagated, 0 params
    templ_min_dist = ring_pairwise_min_dist(forced_templates)
    # Sigma = WITHIN-class settled-state noise covariance (a measured observable, no fitted class
    # directions; SLATE:135-137).  Label-informed (fit-stream labels) but carries no class geometry --
    # the class directions come from the LAW-propagated templates.  Honest caveat flagged in the prereg.
    Sigma = within_class_cov(feat_cs(TH_fit), y_fit, gram.A) + 1e-3 * np.eye(2 * sub.N_R)
    Sigma_inv = np.linalg.inv(Sigma)

    c1 = float(np.mean(decode_nearest(TH_ho, forced_templates) == y_ho))                    # C1 hard
    c2 = float(np.mean(decode_matched_filter(TH_ho, forced_templates, Sigma_inv) == y_ho))  # C2 whitened
    P = fiedler_frontend(sub, K, cfg["eigen_k"])
    c3 = float(np.mean(decode_nearest_projected(TH_ho, forced_templates, P) == y_ho))       # C3 eigen

    # aux (LABELED, not forced): class-conditional empirical-mean templates — the M-stationarity probe
    emp_templates = np.stack([circular_mean(TH_fit[y_fit == v], axis=0) for v in range(gram.A)])
    aux_centroid = float(np.mean(decode_nearest(TH_ho, emp_templates) == y_ho))
    forced_vs_empirical_gap = c1 - aux_centroid

    # ===================== ANTI-TRIVIALITY GUARD (per forced candidate) =====================
    guard = {}
    for name, pred_fn in (("C1_forced_nearest", lambda TH: decode_nearest(TH, forced_templates)),
                          ("C2_forced_matchedfilter", lambda TH: decode_matched_filter(TH, forced_templates, Sigma_inv)),
                          ("C3_forced_eigen", lambda TH: decode_nearest_projected(TH, forced_templates, P))):
        # (1) label-shuffle: same states, labels permuted independent of state -> must be chance
        rng_g = np.random.default_rng(60000 + seed)
        y_shuf = rng_g.permutation(y_ho)
        shuf_acc = float(np.mean(pred_fn(TH_ho) == y_shuf))
        # (2) phase-random settle: destroy the settled state -> must be chance
        TH_rand = R.wrap(rng_g.uniform(-np.pi, np.pi, size=TH_ho.shape))
        rand_acc = float(np.mean(pred_fn(TH_rand) == y_ho))
        g_pass = (abs(shuf_acc - chance) <= MARGIN_CHANCE and rand_acc <= chance + MARGIN_CHANCE
                  and templ_min_dist > TEMPL_MIN_DIST)
        guard[name] = {"shuffle_acc": shuf_acc, "randphase_acc": rand_acc,
                       "templ_min_dist": templ_min_dist, "fitted_classdir_dof": 0,
                       "pass": bool(g_pass)}
    # matched-capacity assertion: forced readouts carry ZERO fitted class-direction params < oracle DOF
    matched_capacity_ok = bool(0 < lin_dof and 0 < mlp_dof)   # forced dof (0) < both oracle dofs

    return {"gap": gap, "seed": seed, "chance": chance, "faithful_emergent": bool(faithful),
            "emergent_deployed": emg_deployed, "emergent_mine": emg_mine,
            "n_fit": int(len(y_fit)), "n_heldout": int(len(y_ho)),
            "baselines": {"floor_emergent": b_floor, "ceil_linear": ceil_lin,
                          "ceil_linear_train": ceil_lin_tr, "ceil_mlp": ceil_mlp,
                          "delta_nl": delta_nl, "ceiling": ceiling,
                          "lin_dof": lin_dof, "mlp_dof": mlp_dof},
            "forced": {"C1_forced_nearest": c1, "C2_forced_matchedfilter": c2, "C3_forced_eigen": c3,
                       "templ_min_dist": templ_min_dist, "fitted_classdir_dof": 0},
            "aux": {"centroid_labeled": aux_centroid, "forced_vs_empirical_gap": forced_vs_empirical_gap},
            "guard": guard, "matched_capacity_ok": matched_capacity_ok}


# ============================================================================
# ADJUDICATION (frozen tokens, both-way)
# ============================================================================
def adjudicate_candidate(acc, guard_pass, ceiling, floor, chance, informative):
    """Per-candidate frozen token.  Anti-triviality: a SOLVED/PARTIAL that fails the guard is a spurious
    win -> TRIVIAL-REJECTED."""
    if not informative:
        return "UNRESOLVED-INFO-ABSENT"
    if acc >= ceiling - MARGIN_SOLVED:
        return "READOUT-SOLVED" if guard_pass else "TRIVIAL-REJECTED"
    if acc >= floor + MARGIN_FLOOR:
        return "READOUT-PARTIAL" if guard_pass else "TRIVIAL-REJECTED"
    return "READOUT-FLOOR-BOUND"


def architecture_verdict(cand_tokens, cand_accs_guarded, best_forced_token, delta_nl):
    """Program-level verdict over the guard-passing forced candidates + the delta_nl measurement."""
    if best_forced_token == "READOUT-SOLVED":
        return "FORCED-READOUT-EXISTS"
    if best_forced_token == "READOUT-PARTIAL":
        return "FORCED-READOUT-PARTIAL"
    # all forced floor-bound (or trivially rejected): the ceiling needs a TRAINED head — which kind?
    if delta_nl >= MARGIN_NL:
        return "READOUT-NONLINEAR-CEILING"
    return "READOUT-LEARNED-LINEAR-CEILING"


def adjudicate(seed_results, cfg):
    """Apply the frozen tokens to the seed means at the PRIMARY gap.  Leave-one-out stability reported."""
    chance = float(seed_results[0]["chance"])
    m = lambda path: float(np.mean([_dig(r, path) for r in seed_results]))
    floor = m(["baselines", "floor_emergent"])
    ceiling = m(["baselines", "ceiling"])
    ceil_lin = m(["baselines", "ceil_linear"])
    ceil_mlp = m(["baselines", "ceil_mlp"])
    delta_nl = m(["baselines", "delta_nl"])
    informative = (ceiling - chance) >= INFO_GATE
    cands = ["C1_forced_nearest", "C2_forced_matchedfilter", "C3_forced_eigen"]
    tokens, accs, guards = {}, {}, {}
    for c in cands:
        acc = m(["forced", c])
        gpass = all(bool(r["guard"][c]["pass"]) for r in seed_results)   # guard must hold EVERY seed
        tok = adjudicate_candidate(acc, gpass, ceiling, floor, chance, informative)
        tokens[c] = tok; accs[c] = acc; guards[c] = gpass
    # best forced = highest-acc candidate whose guard passes; its token drives the architecture verdict
    guarded = [(accs[c], tokens[c], c) for c in cands if guards[c]]
    if guarded:
        best_acc, best_tok, best_c = max(guarded, key=lambda t: t[0])
    else:
        best_acc, best_tok, best_c = (max(accs.values()), "READOUT-FLOOR-BOUND", None)
    arch = architecture_verdict(tokens, accs, best_tok if informative else "READOUT-FLOOR-BOUND", delta_nl)
    if not informative:
        arch = "UNRESOLVED-INFO-ABSENT"
    return {"chance": chance, "floor": floor, "ceiling": ceiling, "ceil_linear": ceil_lin,
            "ceil_mlp": ceil_mlp, "delta_nl": delta_nl, "informative": bool(informative),
            "tokens": tokens, "accs": accs, "guards": guards,
            "best_candidate": best_c, "best_acc": best_acc, "best_token": best_tok,
            "architecture_verdict": arch,
            "aux_forced_vs_empirical_gap": m(["aux", "forced_vs_empirical_gap"])}


def _dig(d, path):
    for k in path:
        d = d[k]
    return d


# ============================================================================
# ADJUDICATOR SELF-TEST — fire EVERY frozen token both-way on hand-crafted synthetics
# ============================================================================
def _mk_seed(c1, c2, c3, floor, ceil_lin, ceil_mlp, guards_pass, chance=0.5):
    g = {c: {"shuffle_acc": chance, "randphase_acc": chance, "templ_min_dist": 1.0,
             "fitted_classdir_dof": 0, "pass": guards_pass[c]}
         for c in ("C1_forced_nearest", "C2_forced_matchedfilter", "C3_forced_eigen")}
    return {"chance": chance,
            "baselines": {"floor_emergent": floor, "ceil_linear": ceil_lin, "ceil_mlp": ceil_mlp,
                          "delta_nl": ceil_mlp - ceil_lin, "ceiling": max(ceil_lin, ceil_mlp)},
            "forced": {"C1_forced_nearest": c1, "C2_forced_matchedfilter": c2, "C3_forced_eigen": c3},
            "aux": {"forced_vs_empirical_gap": 0.0}, "guard": g}


def adjudicator_selftest():
    allp = {c: True for c in ("C1_forced_nearest", "C2_forced_matchedfilter", "C3_forced_eigen")}
    c1fail = dict(allp); c1fail["C1_forced_nearest"] = False
    cases = {}
    # SOLVED (C1 hits ceiling, guard ok) -> FORCED-READOUT-EXISTS
    a = adjudicate([_mk_seed(0.96, 0.90, 0.85, 0.51, 0.97, 0.97, allp)] * 3, None)
    cases["SOLVED/EXISTS"] = (a["tokens"]["C1_forced_nearest"], a["architecture_verdict"])
    # SOLVED-acc but guard FAILS -> TRIVIAL-REJECTED (and no forced left -> falls to LINEAR-CEILING here)
    b = adjudicate([_mk_seed(0.96, 0.60, 0.60, 0.51, 0.97, 0.97, c1fail)] * 3, None)
    cases["TRIVIAL-REJECTED"] = b["tokens"]["C1_forced_nearest"]
    # PARTIAL (beats floor, misses ceiling) -> FORCED-READOUT-PARTIAL
    c = adjudicate([_mk_seed(0.72, 0.70, 0.68, 0.51, 0.97, 0.97, allp)] * 3, None)
    cases["PARTIAL"] = (c["tokens"]["C1_forced_nearest"], c["architecture_verdict"])
    # FLOOR-BOUND + delta_nl~0 -> LEARNED-LINEAR-CEILING
    d = adjudicate([_mk_seed(0.52, 0.53, 0.51, 0.52, 0.97, 0.97, allp)] * 3, None)
    cases["FLOOR-BOUND/LINEAR"] = (d["tokens"]["C1_forced_nearest"], d["architecture_verdict"])
    # FLOOR-BOUND + delta_nl large -> NONLINEAR-CEILING
    e = adjudicate([_mk_seed(0.52, 0.53, 0.51, 0.52, 0.62, 0.90, allp)] * 3, None)
    cases["FLOOR-BOUND/NONLINEAR"] = (e["tokens"]["C1_forced_nearest"], e["architecture_verdict"])
    # INFO-ABSENT (oracle below the info gate) -> UNRESOLVED
    f = adjudicate([_mk_seed(0.55, 0.55, 0.55, 0.52, 0.60, 0.60, allp)] * 3, None)
    cases["INFO-ABSENT"] = (f["tokens"]["C1_forced_nearest"], f["architecture_verdict"])
    ok = (cases["SOLVED/EXISTS"] == ("READOUT-SOLVED", "FORCED-READOUT-EXISTS")
          and cases["TRIVIAL-REJECTED"] == "TRIVIAL-REJECTED"
          and cases["PARTIAL"] == ("READOUT-PARTIAL", "FORCED-READOUT-PARTIAL")
          and cases["FLOOR-BOUND/LINEAR"] == ("READOUT-FLOOR-BOUND", "READOUT-LEARNED-LINEAR-CEILING")
          and cases["FLOOR-BOUND/NONLINEAR"] == ("READOUT-FLOOR-BOUND", "READOUT-NONLINEAR-CEILING")
          and cases["INFO-ABSENT"] == ("UNRESOLVED-INFO-ABSENT", "UNRESOLVED-INFO-ABSENT"))
    return ok, cases


# ============================================================================
# GATE — refuse the verdict until the prereg is git-committed clean (flash_routing/rolling_ep idiom)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))     # foundation/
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


# ============================================================================
# CONFIG
# ============================================================================
def make_config(mode):
    if mode == "smoke":
        return {"A": 2, "D": 3, "N_S": 5, "N_R": 5, "N_H": 8,
                "gap": 0, "gap_sweep": [0], "beta": 0.1, "settle_iter": 10,
                "lr": 0.06, "epochs": 12, "bptt_lr": 0.03, "bptt_epochs": 12,
                "train_blocks": 20, "fit_blocks": 40, "ho_blocks": 40,
                "templ_fillings": 3, "templ_inits": 2, "mlp_hidden": 16, "eigen_k": 3,
                "seeds": [0]}
    # verdict scale mirrors the diagnosis rig (N=28, 250 CUE) so floor/ceiling reproduce its numbers.
    # Primary gap=0 (Delta=1) is where the diagnosis strong signal lives (lin 0.977 vs emg 0.508).
    return {"A": 2, "D": 3, "N_S": 6, "N_R": 6, "N_H": 16,
            "gap": 0, "gap_sweep": [0, 1, 2], "beta": 0.1, "settle_iter": 12,
            "lr": 0.05, "epochs": 25, "bptt_lr": 0.03, "bptt_epochs": 40,
            "train_blocks": 60, "fit_blocks": 250, "ho_blocks": 250,
            "templ_fillings": 6, "templ_inits": 4, "mlp_hidden": 24, "eigen_k": 4,
            "seeds": [0, 1, 2]}


# ============================================================================
# SMOKE
# ============================================================================
def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    vcfg = make_config("verdict")
    print("=" * 96)
    print("READOUT-CANDIDATES [SMOKE] — forced readouts vs honest baselines (machinery only; NOT a verdict)")
    print("=" * 96)
    out = {"mode": "smoke", "config": cfg}

    # ---- ANTI-PPL METRIC PRE-CERT (hard-gated FIRST, at VERDICT scale) ----
    print("\n[PRE-CERT] readout-metric two-sided guard AT VERDICT SCALE "
          f"(N_R={vcfg['N_R']}, n_heldout~={vcfg['ho_blocks']}):")
    pc = precert_readout_metric(vcfg["N_R"], vcfg["ho_blocks"], vcfg["A"], seed=0)
    print(f"    PLANTED  nearest={pc['planted_nearest']:.3f} matched-filter={pc['planted_matchedfilter']:.3f} "
          f"-> DETECT={pc['detect_ok']}")
    print(f"    NULL     nearest={pc['null_nearest']:.3f} matched-filter={pc['null_matchedfilter']:.3f} "
          f"(chance={pc['chance']:.3f}) -> REJECT={pc['null_ok']}")
    print(f"    DILUTION nearest={pc['dilution_nearest']:.3f} matched-filter={pc['dilution_matchedfilter']:.3f} "
          f"-> MF>=raw={pc['dilution_ok']}")
    print(f"    => PRE-CERT PASS = {pc['pass']}")
    out["precert"] = pc

    # ---- one real seed/gap: all readouts fire ----
    print("\n[READOUTS] train substrate + fire all forced candidates + baselines (held-out):")
    res = run_seed_gap(cfg, cfg["gap"], seed=0)
    b, fo, au = res["baselines"], res["forced"], res["aux"]
    print(f"    faithful (my emergent == deployed): {res['faithful_emergent']} "
          f"({res['emergent_mine']:.4f} vs {res['emergent_deployed']:.4f})")
    print(f"    FLOOR  emergent(nearest-INPUT)   = {b['floor_emergent']:.3f}")
    print(f"    CEIL   learned-linear(oracle)    = {b['ceil_linear']:.3f}  (train {b['ceil_linear_train']:.3f})")
    print(f"    CEIL   MLP                       = {b['ceil_mlp']:.3f}  delta_nl={b['delta_nl']:+.3f}  "
          f"=> ceiling={b['ceiling']:.3f}")
    print(f"    C1  FORCED nearest-codeword      = {fo['C1_forced_nearest']:.3f}")
    print(f"    C2  FORCED matched-filter        = {fo['C2_forced_matchedfilter']:.3f}")
    print(f"    C3  FORCED eigen(Fiedler-k)      = {fo['C3_forced_eigen']:.3f}  (templ_min_dist={fo['templ_min_dist']:.3f})")
    print(f"    aux CENTROID (labeled, ref)      = {au['centroid_labeled']:.3f}  "
          f"forced-vs-empirical gap={au['forced_vs_empirical_gap']:+.3f}")
    print(f"    DOF: forced-class-dirs=0  |  oracle lin={b['lin_dof']} mlp={b['mlp_dof']}  "
          f"matched-capacity-ok={res['matched_capacity_ok']}")
    for c, gd in res["guard"].items():
        print(f"    GUARD {c:26s} shuffle={gd['shuffle_acc']:.3f} randphase={gd['randphase_acc']:.3f} "
              f"templ_dist={gd['templ_min_dist']:.3f} pass={gd['pass']}")
    out["readouts_seed0"] = res

    # ---- adjudicator fires on the real run (single-seed smoke; NOT a verdict) ----
    adj = adjudicate([res, res, res], cfg)
    print(f"\n[ADJ] real-run tokens (single-seed smoke, not a verdict):")
    for c in ("C1_forced_nearest", "C2_forced_matchedfilter", "C3_forced_eigen"):
        print(f"    {c:26s} acc={adj['accs'][c]:.3f} guard={adj['guards'][c]} -> {adj['tokens'][c]}")
    print(f"    floor={adj['floor']:.3f} ceiling={adj['ceiling']:.3f} chance={adj['chance']:.3f} "
          f"informative={adj['informative']}")
    print(f"    ARCHITECTURE VERDICT = {adj['architecture_verdict']}  "
          f"(best={adj['best_candidate']} @ {adj['best_acc']:.3f})")
    out["adjudicator_demo"] = adj

    # ---- adjudicator self-test: every frozen token fires both-way ----
    st_ok, st_cases = adjudicator_selftest()
    print(f"\n[SELFTEST] every frozen token fires both-way: {'PASS' if st_ok else 'FAIL'}")
    for k, v in st_cases.items():
        print(f"    {k:24s} -> {v}")
    out["adjudicator_selftest"] = {"pass": bool(st_ok),
                                   "cases": {k: (list(v) if isinstance(v, tuple) else v)
                                             for k, v in st_cases.items()}}

    # ---- determinism ----
    res_b = run_seed_gap(cfg, cfg["gap"], seed=0)
    det = (abs(res_b["forced"]["C1_forced_nearest"] - fo["C1_forced_nearest"]) < 1e-12
           and abs(res_b["baselines"]["ceil_linear"] - b["ceil_linear"]) < 1e-12)
    print(f"\n[DET] re-run seed 0 identical: {det} "
          f"(C1 {fo['C1_forced_nearest']:.12f} vs {res_b['forced']['C1_forced_nearest']:.12f})")
    out["determinism"] = bool(det)

    # ---- gate self-check ----
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    # ---- runtime projection (time ONE real verdict cell, scale to the grid) ----
    tpc0 = time.time()
    _ = run_seed_gap(vcfg, vcfg["gap_sweep"][0], seed=0)
    per_cell = time.time() - tpc0
    n_grid = len(vcfg["seeds"]) * len(vcfg["gap_sweep"])
    proj = {"measured_sec_per_seed_gap": round(per_cell, 1), "grid_cells": n_grid,
            "gaps": vcfg["gap_sweep"], "seeds": vcfg["seeds"],
            "projected_minutes": round(per_cell * n_grid / 60.0, 2)}
    out["runtime_projection"] = proj
    print(f"\n[PROJ] projected verdict runtime ~= {proj['projected_minutes']:.1f} min "
          f"({len(vcfg['seeds'])} seeds x {len(vcfg['gap_sweep'])} gaps; {per_cell:.1f}s/cell)")

    smoke_pass = bool(pc["pass"] and res["faithful_emergent"] and res["matched_capacity_ok"]
                      and np.isfinite(fo["C1_forced_nearest"]) and det and st_ok)
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 96)
    print(f"SMOKE: precert={pc['pass']} faithful={res['faithful_emergent']} "
          f"matched-cap={res['matched_capacity_ok']} readouts-fire={np.isfinite(fo['C1_forced_nearest'])} "
          f"determinism={det} tokens-fire-both-way={st_ok} => {'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"({round(time.time() - t0, 1)}s) — SMOKE proves machinery only; the VERDICT is GATED (do not fire).")
    print("=" * 96)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "readout_candidates_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED — this agent does NOT fire it)
# ============================================================================
def run_verdict():
    t0 = time.time()
    cfg = make_config("verdict")
    print("=" * 96)
    print("READOUT-CANDIDATES [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 96)
    pc = precert_readout_metric(cfg["N_R"], cfg["ho_blocks"], cfg["A"], seed=0)
    if not pc["pass"]:
        sys.exit("VERDICT ABORTED: readout-metric pre-cert FAILED (planted not detected / null spurious / "
                 "dilution).")
    results = {"mode": "verdict", "config": cfg, "precert": pc, "per_gap": {}}
    for gap in cfg["gap_sweep"]:
        seed_res = [run_seed_gap(cfg, gap, seed=sd) for sd in cfg["seeds"]]
        adj = adjudicate(seed_res, cfg)
        results["per_gap"][gap] = {"seeds": seed_res, "adjudication": adj}
        print(f"\n  gap={gap} (Delta={gap+1}): ARCH={adj['architecture_verdict']}  "
              f"floor={adj['floor']:.3f} ceiling={adj['ceiling']:.3f} "
              f"C1={adj['accs']['C1_forced_nearest']:.3f} C2={adj['accs']['C2_forced_matchedfilter']:.3f} "
              f"C3={adj['accs']['C3_forced_eigen']:.3f} delta_nl={adj['delta_nl']:+.3f}")
    results["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "readout_candidates_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    print("=" * 96)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + pre-cert + readouts (fast); NOT verdict")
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
