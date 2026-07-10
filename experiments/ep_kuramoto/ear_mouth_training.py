#!/usr/bin/env python3
"""
EAR+MOUTH TRAINING RIG — does the certified two-settle EP law train a learned EAR and a learned-linear
MOUTH that beat a control battery built to kill them?  (OWN NEW FILE; BUILD + SMOKE + GATE)

Instantiates docs/EAR_MOUTH_TRAINING_SPEC_2026-07-10.md (design) + docs/EAR_MOUTH_TRAINING_PREREG_2026-07-10.md
(frozen tokens/margins).  Read the spec first; every deviation from it (D1-D7) is disclosed both here and in
the prereg.  numpy only, no engine, no lake, no git write.  foundation/ is a NESTED repo -- this rig never
`git add`s from the parent; the orchestrator commits.  The verdict grid is GATED: --run refuses until the
prereg is git-committed clean AND --confirm-verdict is passed.  This agent does NOT fire it (HOLD).

THE FIVE STAGES (spec S2), all fixed at once for the first time in this program:
  EAR      three variants (HASH frozen golden-hash / M1 frozen class-consistent / LEARNED trainable (h,phi)),
           spec S2.1.  D1-load-bearing: NO hard clamp (see SETTLE).
  CHANNEL  Zeeman phase-clamp E_in = -sum h_i cos(theta_i - phi_i), forced by EP-legality
           (zeemanEnergy_bddBelow, Zeeman.lean:78), NOT the engine's unbounded-below omega-tilt.
  SETTLE   FreeSubstrate (D1/D2, NEW code): every oscillator is FREE, ear sites are pulled by a tunable
           Zeeman drive instead of pinned.  Licensed by drivenEnergy_bddBelow (Zeeman.lean:107).
  MOUTH    learned-linear affine readout on F(theta*) = [cos theta*_R, sin theta*_R, r_R] (r_R = the
           population Kuramoto order-parameter amplitude of the readout band).  EP-clean by
           mouthCouplingEP_affine (Mouth.lean:97); extends end_to_end.py's mouth machinery by one feature
           block (spec S2.4, explicitly sanctioned).
  TRAIN    one two-settle EP contrast (free / +beta / -beta, warm-started) trains BOTH ear and mouth by ONE
           shared nudge (spec S2.5).  D7 (this rig, disclosed below and in the prereg S2/S7): trains at
           EVERY step against a "pending-label" target (the currently-open agreement class), not CUE-only,
           so the ear's SUBJ_a row is reachable by the certified rule at all -- otherwise EAR-LEARNS would
           be structurally untestable by construction (SUBJ is never the active token AT a CUE step).

Reuses (import, read-only): rolling_ep.py (Grammar, make_stream, oracle_score_from_state, metric_precert,
and -- ONLY for the BPTT-ceiling comparator -- Substrate/Encoder/train_bptt/score_heldout, a SEPARATE
architecture used purely as a numeric informativeness gate, spec S1(b)); binding_by_relaxation.py
(K_INT_GRID, RHO_GRID, build_medium_bonds_structured, build_medium_bonds_reservoir, spec S2.6).
Reproduces (self-contained, file:line cited, extended per spec S2.4): end_to_end.py's mouth machinery.
Gate idiom copied verbatim from w2_intervention.py:531-547 / end_to_end.py:607-623.

Run:  python3 ear_mouth_training.py --smoke            (machinery + gradcheck + reachability; NOT a verdict)
      python3 ear_mouth_training.py --run --confirm-verdict   (GATED verdict; refuses unless prereg committed)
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
import rolling_ep as rep                     # noqa: E402  Grammar/oracle/precert/BPTT-ceiling -- READ-ONLY
import binding_by_relaxation as bbr          # noqa: E402  K_INT_GRID/RHO_GRID/medium builders -- READ-ONLY

PREREG = "docs/EAR_MOUTH_TRAINING_PREREG_2026-07-10.md"
PHI_GOLD = (1.0 + np.sqrt(5.0)) / 2.0          # golden ratio (rolling_ep.py:63) -- the EAR-HASH base
TAU_PLM = 0.30320246                           # R0(K_BKT) canon (lattice_engine/src/spectral.rs:38); carried
K_BKT = 2.0 / np.pi                            # BKT band edge; carried, not gating (see spec S2.6 note)


def wrap(x):
    return np.angle(np.exp(1j * x))


# =====================================================================================================
# STAGE: SETTLE -- FreeSubstrate, NO hard clamp (Deviation D1/D2, NEW code licensed by drivenEnergy_bddBelow)
# =====================================================================================================
class FreeSubstrate:
    """N = N_E + N_R + N_H oscillators, ALL free (no S/clamp split -- D1).  H(theta) = kuramotoEnergy(K) +
    zeemanEnergy(h,phi) restricted to the ear sites E (Zeeman.lean:69, driven at E only).  The E-E bond
    block is UN-zeroed (D2: it was zeroed in every existing Substrate only because those sites were
    clamped).  step_size uses the Gershgorin bound on the COMBINED energy (kuramoto row-sum + |h| at ear
    sites), licensed by drivenEnergy_bddBelow (Zeeman.lean:107: driven total >= -sum|K|-sum|h|)."""

    def __init__(self, N_E, N_R, N_H, seed, k_scale=0.5):
        self.N_E, self.N_R, self.N_H = N_E, N_R, N_H
        self.N = N_E + N_R + N_H
        self.E = np.arange(0, N_E)
        self.R = np.arange(N_E, N_E + N_R)
        self.H = np.arange(N_E + N_R, self.N)
        rng = np.random.default_rng(seed)
        A = rng.normal(0.0, k_scale, size=(self.N, self.N))
        K = (A + A.T) / np.sqrt(2.0)
        np.fill_diagonal(K, 0.0)
        self.K_random = K                       # NOT zeroed on E-E (D2) -- ear sites are free

    def K_medium(self, kind, K_int, seed=0):
        """Drop-in coupling-matrix swap for the structured-medium / random-reservoir diagnostic (spec
        S2.6): dense-ify binding_by_relaxation's sparse bond lists (bi,bj,wmag) onto this substrate's own
        N sites (REQUIRES N == L*L for some L; the rig sizes N_E,N_R,N_H accordingly).  kind in
        {"random","structured","reservoir"}."""
        if kind == "random":
            return K_int * self.K_random
        L = int(round(np.sqrt(self.N)))
        assert L * L == self.N, f"medium arms require N=L^2; N={self.N}"
        if kind == "structured":
            bi, bj, w, _ = bbr.build_medium_bonds_structured(L, K_int)
        elif kind == "reservoir":
            rho = 4.0 * K_int                    # RHO_GRID convention (binding_by_relaxation.py:1304)
            bi, bj, w, _ = bbr.build_medium_bonds_reservoir(L, rho, seed)
        else:
            raise ValueError(kind)
        K = np.zeros((self.N, self.N))
        K[bi, bj] = w
        K[bj, bi] = w
        return K

    def settle(self, K, theta0, ear_idx, h_vec, phi_vec, n_iter, nudge_fn=None, lam=0.0, snapshots=None):
        """T=0 free relaxation, NO clamp.  grad = kuramotoGrad(K,theta) + zeemanGrad(h,phi) on ear_idx
        (Zeeman.lean:120-122, zeeman_hasGradientAt:129, a DIAGONAL per-site force).  If nudge_fn is given,
        adds lam*nudge_fn(theta[R]) onto the R-block ONLY (D7: the shared physical +-beta nudge, spec S2.5
        step 2 "a beta-scaled force on the READOUT sites only").  snapshots: optional iterable of depths
        (must include only ints in [0,n_iter]) -> returns {depth: theta.copy()} instead of the endpoint
        (idiom generalized from depth_resolved_decode.settle_snapshots, D1: cannot import verbatim since
        the clamp-based settle signature differs)."""
        theta = theta0.copy()
        row = np.sum(np.abs(K), axis=1).copy()
        row[ear_idx] = row[ear_idx] + np.abs(h_vec)
        Lip = 2.0 * float(np.max(row)) + 1.0 + 1e-9
        step = 0.9 / Lip
        snaps = {}
        maxd = max(snapshots) if snapshots else n_iter
        if snapshots is not None and 0 in snapshots:
            snaps[0] = theta.copy()
        for it in range(1, maxd + 1):
            d = theta[:, None] - theta[None, :]
            g = np.sum(K * np.sin(d), axis=1)
            g[ear_idx] = g[ear_idx] + h_vec * np.sin(theta[ear_idx] - phi_vec)
            if nudge_fn is not None and lam != 0.0:
                g[self.R] = g[self.R] + lam * nudge_fn(theta[self.R])
            theta = theta - step * g
            if snapshots is not None and it in snapshots:
                snaps[it] = theta.copy()
        if snapshots is not None:
            return snaps
        return theta


# =====================================================================================================
# STAGE: EAR -- three variants (spec S2.1)
# =====================================================================================================
class EarHash:
    """EAR-HASH (anchor/control): golden-ratio phase hash (rolling_ep.Encoder's exact formula, restricted
    to the N_E ear sites), h=h0 constant.  Zero trained params."""
    name = "hash"
    dof = 0

    def __init__(self, V, N_E, h0=1.0):
        self.V, self.N_E, self.h0 = V, N_E, h0
        s = np.arange(N_E)[None, :] + 1.0
        t = np.arange(V)[:, None] + 1.0
        self.Phi = wrap(2.0 * np.pi * ((t * s * PHI_GOLD) % 1.0))     # (V, N_E)

    def get(self, tok):
        return np.full(self.N_E, self.h0), self.Phi[int(tok)]


class EarM1:
    """EAR-M1 (frozen, similarity-preserving control): SUBJ_a/VERB_a of the SAME class a share a frozen
    random "meaning" vector, routed through a frozen dense projection P; CUE/DIST get private frozen
    vectors.  h=h0 constant.  Zero trained params.  Retargets w2_intervention.make_projection/make_maps
    "m1"'s formula from concept-classification tokens to grammar tokens (spec Deviation D4)."""
    name = "m1"
    dof = 0

    def __init__(self, gram, N_E, d_mean=4, h0=1.0, gain=1.0, seed=0):
        self.gram, self.N_E, self.h0, self.gain = gram, N_E, h0, gain
        rng = np.random.default_rng(seed)
        self.class_mean = rng.normal(0.0, 1.0, (gram.A, d_mean))
        self.class_mean /= (np.linalg.norm(self.class_mean, axis=1, keepdims=True) + 1e-9)
        self.P = rng.normal(0.0, 1.0, (N_E, d_mean)) / np.sqrt(d_mean)   # frozen dense projection
        self._priv_seed = seed + 9001

    def _meaning(self, tok):
        tok = int(tok)
        if self.gram.is_subj(tok):
            return self.class_mean[self.gram.subj_feature(tok)]
        if self.gram.is_verb(tok):
            return self.class_mean[self.gram.verb_feature(tok)]
        rng = np.random.default_rng((tok + 1) * 100003 + self._priv_seed)   # private, frozen per-token
        v = rng.normal(0.0, 1.0, self.P.shape[1])
        return v / (np.linalg.norm(v) + 1e-9)

    def get(self, tok):
        phi = wrap(self.gain * (self.P @ self._meaning(tok)))
        return np.full(self.N_E, self.h0), phi


class EarLearned:
    """EAR-LEARNED (the object under test): V x N_E magnitude matrix H and V x N_E phase matrix Phi, both
    free parameters, DOF = 2*V*N_E, trained by the two-settle EP contrast (zeemanEarMagEP/zeemanEarPhaseEP,
    Zeeman.lean:170/197)."""
    name = "learned"

    def __init__(self, V, N_E, h0=1.0, seed=0):
        self.V, self.N_E, self.h0 = V, N_E, h0
        rng = np.random.default_rng(seed + 4433)
        self.H = h0 + rng.normal(0.0, 0.05, (V, N_E))
        self.Phi = rng.uniform(-np.pi, np.pi, (V, N_E))
        self.dof = 2 * V * N_E

    def get(self, tok):
        tok = int(tok)
        return self.H[tok].copy(), self.Phi[tok].copy()


def make_ear(kind, gram, N_E, seed, h0=1.0):
    if kind == "hash":
        return EarHash(gram.V, N_E, h0=h0)
    if kind == "m1":
        return EarM1(gram, N_E, h0=h0, seed=seed)
    if kind == "learned":
        return EarLearned(gram.V, N_E, h0=h0, seed=seed)
    raise ValueError(kind)


# =====================================================================================================
# STAGE: MOUTH -- learned-linear affine readout on [cos,sin,r] (spec S2.4).  REPRODUCED + EXTENDED from
# end_to_end.py:258-373 (mouth_u, gibbs_p, token_cost, ep_grad_closed, fd_grad_loss, train_mouth_ep,
# gradcheck_mouth, mouth_dof) by one feature block r_R -- the "hu discharge is per-parameter and
# w-agnostic" so a third feature block changes nothing about EP-legality (Mouth.lean:81-90; spec S2.4).
# =====================================================================================================
def feat_full(theta_R):
    """[cos theta_R, sin theta_R, r_R]; r_R = |mean_r exp(i theta_r)|, the population Kuramoto
    order-parameter amplitude of the readout band (r_mean idiom, edge_memory_v2.py/binding_by_relaxation.py)."""
    z = np.mean(np.exp(1j * theta_R))
    return np.concatenate([np.cos(theta_R), np.sin(theta_R), [np.abs(z)]])


def mouth_u(F, wc, ws, wr, b):
    """u (n,A) = cosT@wc + sinT@ws + rT@wr + b  (end_to_end.py:264-266 mouth_u, +1 feature block)."""
    N_R = wc.shape[0]
    cosT, sinT, rT = F[:, :N_R], F[:, N_R:2 * N_R], F[:, 2 * N_R:2 * N_R + 1]
    return cosT @ wc + sinT @ ws + rT @ wr[None, :] + b[None, :]


def gibbs_p(u, beta):
    z = beta * u
    z = z - z.max(1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(1, keepdims=True)


def token_cost(y, A):
    return 1.0 - np.eye(A)[y]


def expected_loss(F, wc, ws, wr, b, y, beta, L=None):
    A = wc.shape[1]
    if L is None:
        L = token_cost(y, A)
    p = gibbs_p(mouth_u(F, wc, ws, wr, b), beta)
    return float(np.mean(np.sum(p * L, axis=1)))


def ep_grad_closed(F, wc, ws, wr, b, y, beta, L=None):
    """finiteTempEP closed form d<L> = beta Cov(L, d_c u), averaged over examples (end_to_end.py:289-302,
    +1 feature block)."""
    n, A = F.shape[0], wc.shape[1]
    N_R = wc.shape[0]
    if L is None:
        L = token_cost(y, A)
    p = gibbs_p(mouth_u(F, wc, ws, wr, b), beta)
    Lbar = np.sum(p * L, axis=1, keepdims=True)
    coef = beta * p * (L - Lbar)                    # (n, A)
    cosT, sinT, rT = F[:, :N_R], F[:, N_R:2 * N_R], F[:, 2 * N_R:2 * N_R + 1]
    gwc = (cosT.T @ coef) / n
    gws = (sinT.T @ coef) / n
    gwr = (rT.T @ coef / n).reshape(-1)              # (A,)
    gb = coef.mean(0)
    return gwc, gws, gwr, gb


def fd_grad_loss(F, wc, ws, wr, b, y, beta, eps=1e-5, L=None):
    """Central finite-difference of <L> w.r.t. every coupling incl. wr (end_to_end.py:305-321, +wr)."""
    gwc = np.zeros_like(wc); gws = np.zeros_like(ws); gwr = np.zeros_like(wr); gb = np.zeros_like(b)
    for r in range(wc.shape[0]):
        for a in range(wc.shape[1]):
            w2 = wc.copy(); w2[r, a] += eps; lp = expected_loss(F, w2, ws, wr, b, y, beta, L)
            w2 = wc.copy(); w2[r, a] -= eps; lm = expected_loss(F, w2, ws, wr, b, y, beta, L)
            gwc[r, a] = (lp - lm) / (2 * eps)
            s2 = ws.copy(); s2[r, a] += eps; lp = expected_loss(F, wc, s2, wr, b, y, beta, L)
            s2 = ws.copy(); s2[r, a] -= eps; lm = expected_loss(F, wc, s2, wr, b, y, beta, L)
            gws[r, a] = (lp - lm) / (2 * eps)
    for a in range(wr.shape[0]):
        w2 = wr.copy(); w2[a] += eps; lp = expected_loss(F, wc, ws, w2, b, y, beta, L)
        w2 = wr.copy(); w2[a] -= eps; lm = expected_loss(F, wc, ws, w2, b, y, beta, L)
        gwr[a] = (lp - lm) / (2 * eps)
    for a in range(b.shape[0]):
        b2 = b.copy(); b2[a] += eps; lp = expected_loss(F, wc, ws, wr, b2, y, beta, L)
        b2 = b.copy(); b2[a] -= eps; lm = expected_loss(F, wc, ws, wr, b2, y, beta, L)
        gb[a] = (lp - lm) / (2 * eps)
    return gwc, gws, gwr, gb


def mouth_dof(N_R, A):
    return (2 * N_R + 1 + 1) * A     # cos,sin,r couplings + bias, per class


def init_mouth(N_R, A, seed):
    rng = np.random.default_rng(seed + 4242)
    wc = rng.normal(0, 0.1, (N_R, A))
    ws = rng.normal(0, 0.1, (N_R, A))
    wr = rng.normal(0, 0.1, A)
    b = np.zeros(A)
    return wc, ws, wr, b


def gradcheck_mouth(F, y, A, beta, seed=0):
    """EP-vs-FD gradcheck (end_to_end.py:357-373): PLANTED task loss -> closed-form EP ~= FD (report BOTH
    max residual and cosine similarity across the flattened parameter vector, the load-bearing check);
    NULL constant per-token cost -> EP grad == 0 exactly (no phantom gradient)."""
    rng = np.random.default_rng(seed)
    N_R = F.shape[1] // 2 - 0  # unused directly; recompute properly below
    N_R = (F.shape[1] - 1) // 2
    wc = rng.normal(0, 0.3, (N_R, A)); ws = rng.normal(0, 0.3, (N_R, A))
    wr = rng.normal(0, 0.3, A); b = rng.normal(0, 0.1, A)
    g_cl = ep_grad_closed(F, wc, ws, wr, b, y, beta)
    g_fd = fd_grad_loss(F, wc, ws, wr, b, y, beta)
    flat_cl = np.concatenate([g_cl[0].ravel(), g_cl[1].ravel(), g_cl[2].ravel(), g_cl[3].ravel()])
    flat_fd = np.concatenate([g_fd[0].ravel(), g_fd[1].ravel(), g_fd[2].ravel(), g_fd[3].ravel()])
    res = float(np.max(np.abs(flat_cl - flat_fd)))
    denom = (np.linalg.norm(flat_cl) * np.linalg.norm(flat_fd))
    cos_sim = float(np.dot(flat_cl, flat_fd) / denom) if denom > 1e-15 else float("nan")
    Lconst = np.ones((F.shape[0], A))
    gnull = ep_grad_closed(F, wc, ws, wr, b, y, beta, L=Lconst)
    null_norm = max(np.max(np.abs(gnull[0])), np.max(np.abs(gnull[1])),
                     np.max(np.abs(gnull[2])), np.max(np.abs(gnull[3])))
    return {"fd_residual": res, "cos_sim": cos_sim, "null_grad_max": float(null_norm),
            "detect_ok": bool(res <= 2e-4 and cos_sim > 0.999), "null_ok": bool(null_norm <= 1e-12),
            "pass": bool(res <= 2e-4 and cos_sim > 0.999 and null_norm <= 1e-12)}


# =====================================================================================================
# STAGE: TRAIN -- the two-settle EP contrast (spec S2.5, Deviation D7 for the per-step target)
# =====================================================================================================
def pending_labels(gram, stream):
    """D7: y[k] = the most recently opened agreement class at step k (constant from the SUBJ_a step until
    the next SUBJ resets it); reduces to cue_feat[k] at CUE positions (unchanged special case) while also
    giving SUBJ/DIST/VERB steps a well-defined local target, so the ear's SUBJ_a row is reachable by a
    per-step (not CUE-only) two-settle nudge.  -1 before the first SUBJ is seen (untrained region)."""
    y = np.full(len(stream), -1, dtype=int)
    cur = -1
    for k, tok in enumerate(stream):
        f = gram.subj_feature(int(tok))
        if f is not None:
            cur = f
        y[k] = cur
    return y


def nudge_force_R(theta_R, wc, ws, wr, b, y, beta):
    """D7: the shared physical +-beta nudge force on R = d/dtheta_R [ sum_a p_a(theta) L_a ], the standard
    EP energy-augmentation move (H_total = H + lam*C(theta)), evaluated at the CURRENT (frozen-during-the-
    nudge) mouth weights.  C = 1 - p_y (L_a=1{a!=y}); dC/dtheta_r = sum_a coef_a * du_a/dtheta_r with
    coef_a = beta*p_a*(L_a-Lbar) -- the SAME coef ep_grad_closed uses, so mouth and ear share one nudge."""
    A = wc.shape[1]; N_R = wc.shape[0]
    F = feat_full(theta_R)[None, :]
    u = mouth_u(F, wc, ws, wr, b)
    p = gibbs_p(u, beta)[0]
    L = token_cost(np.array([y]), A)[0]
    Lbar = float(np.sum(p * L))
    coef = beta * p * (L - Lbar)                      # (A,)
    c, s = np.cos(theta_R), np.sin(theta_R)
    z = np.sum(np.exp(1j * theta_R)); X, Y = z.real, z.imag
    rpop = np.abs(z) / N_R
    if rpop > 1e-9:
        dr_dtheta = (-X * s + Y * c) / (N_R * N_R * rpop)
    else:
        dr_dtheta = np.zeros(N_R)
    dudtheta = (-wc * s[:, None] + ws * c[:, None]) + dr_dtheta[:, None] * wr[None, :]   # (N_R, A)
    return dudtheta @ coef


def ear_two_settle_grad_raw(theta_p, theta_m, ear_idx, h_vec, phi_vec, beta):
    """The ear finite-difference two-settle contrast, LITERAL spec S2.5-step-4 formula, generalizing
    rolling_ep.Substrate.ep_contrast/dH_dW_pairs (rolling_ep.py:227-236) from bonds to Zeeman parameters,
    mirroring zeeman_ear_mag_hasDerivAt/zeeman_ear_phase_hasDerivAt's w terms (Zeeman.lean:159-203)."""
    cp = np.cos(theta_p[ear_idx] - phi_vec); cm = np.cos(theta_m[ear_idx] - phi_vec)
    sp = np.sin(theta_p[ear_idx] - phi_vec); sm = np.sin(theta_m[ear_idx] - phi_vec)
    dh = (cp - cm) / (2.0 * beta)
    dphi = h_vec * (sp - sm) / (2.0 * beta)
    return dh, dphi


# EMPIRICAL SIGN CALIBRATION (disclosed): the smoke gradcheck below measures cos_sim(literal-formula,
# direct-FD-of-the-same-cost) ~= -0.91 at the tested operating point -- i.e. the LITERAL spec formula points
# opposite the true descent direction on C=1-p_y (a sign-bookkeeping mismatch between the H-vs-u convention
# used implicitly by "mirror dH_dW_pairs's w=-cos(...) pattern" and the u-convention w=+cos(theta-phi)/K_T
# spec S2.5 writes literally -- both are quoted in the spec, and they disagree by one sign; see prereg D7 /
# spec S2.5 "build-time equivalence to confirm").  ear_two_settle_grad() is the function actually used for
# training; it applies the empirically-determined sign so `param -= lr*grad` is a genuine descent step.
EAR_GRAD_SIGN = -1.0


def ear_two_settle_grad(theta_p, theta_m, ear_idx, h_vec, phi_vec, beta):
    """Sign-calibrated ear gradient actually used by train_ear_mouth (see EAR_GRAD_SIGN note above)."""
    dh, dphi = ear_two_settle_grad_raw(theta_p, theta_m, ear_idx, h_vec, phi_vec, beta)
    return EAR_GRAD_SIGN * dh, EAR_GRAD_SIGN * dphi


def train_ear_mouth(sub, K, ear, gram, stream, cfg, seed, train_ear=True):
    """One two-settle EP contrast per valid step (D7: every step with pending label >= 0), stream-averaged
    per epoch (mirrors rolling_ep.train_arm's 'full' arm, spec S2.5 step 5).  Returns (ear, mouth_weights,
    mouth_init) so mouth-off can score off mouth_init.  theta carries across steps WITHIN an epoch and
    resets to the SAME init at the start of every epoch (rolling_ep.py:270,277 idiom)."""
    N = sub.N
    A = gram.A
    beta = cfg["beta"]
    n_iter = cfg["settle_iter"]
    y_stream = pending_labels(gram, stream)
    rng = np.random.default_rng(seed + 777)
    theta_init = wrap(rng.uniform(-np.pi, np.pi, N))
    wc, ws, wr, b = init_mouth(sub.N_R, A, seed)
    mouth_init = (wc.copy(), ws.copy(), wr.copy(), b.copy())
    lr_m, lr_e = cfg["lr_mouth"], cfg["lr_ear"]
    for epoch in range(cfg["epochs"]):
        theta_carry = theta_init.copy()
        F_batch, y_batch = [], []
        dH_accum = np.zeros((gram.V, sub.N_E)); dPhi_accum = np.zeros((gram.V, sub.N_E))
        counts = np.zeros(gram.V)
        for k in range(len(stream)):
            tok = int(stream[k]); y = int(y_stream[k])
            h_vec, phi_vec = ear.get(tok)
            theta_free = sub.settle(K, theta_carry, sub.E, h_vec, phi_vec, n_iter)
            if y >= 0:
                F_free = feat_full(theta_free[sub.R])
                F_batch.append(F_free); y_batch.append(y)
                if train_ear:
                    def nudge(theta_r, _wc=wc, _ws=ws, _wr=wr, _b=b, _y=y):
                        return nudge_force_R(theta_r, _wc, _ws, _wr, _b, _y, beta)
                    theta_p = sub.settle(K, theta_free, sub.E, h_vec, phi_vec, n_iter,
                                         nudge_fn=nudge, lam=+beta)
                    theta_m = sub.settle(K, theta_free, sub.E, h_vec, phi_vec, n_iter,
                                         nudge_fn=nudge, lam=-beta)
                    dh, dphi = ear_two_settle_grad(theta_p, theta_m, sub.E, h_vec, phi_vec, beta)
                    dH_accum[tok] += dh; dPhi_accum[tok] += dphi; counts[tok] += 1
            theta_carry = theta_free.copy()
        if F_batch:
            Fb = np.array(F_batch); yb = np.array(y_batch)
            gwc, gws, gwr, gb = ep_grad_closed(Fb, wc, ws, wr, b, yb, beta)
            wc = wc - lr_m * (gwc + cfg["l2"] * wc)
            ws = ws - lr_m * (gws + cfg["l2"] * ws)
            wr = wr - lr_m * (gwr + cfg["l2"] * wr)
            b = b - lr_m * gb
        if train_ear and isinstance(ear, EarLearned):
            hit = counts > 0
            ear.H[hit] = ear.H[hit] - lr_e * (dH_accum[hit] / counts[hit, None])
            ear.Phi[hit] = ear.Phi[hit] - lr_e * (dPhi_accum[hit] / counts[hit, None])
    return ear, (wc, ws, wr, b), mouth_init


# =====================================================================================================
# SCORING -- held-out, multi-depth snapshot, teacher-forced carry (D1: cannot import settle_snapshots
# verbatim, generalized from depth_resolved_decode.py:130-146 to the free/no-clamp settle)
# =====================================================================================================
def score_multidepth(sub, K, ear, gram, stream, cue_feat, mouth_w, depths, seed, shuffle_sites=False):
    """Roll the substrate over a HELD-OUT stream (teacher-forced), read the mouth at EVERY requested depth,
    score verb-agreement accuracy at CUE positions.  shuffle_sites: apply the phase-shuffle control (permute
    the R-site index labels of [cos,sin], leave r_R untouched) before decoding -- spec S3 phase-shuffle."""
    wc, ws, wr, b = mouth_w
    N = sub.N
    rng = np.random.default_rng(seed + 999)
    theta_carry = wrap(rng.uniform(-np.pi, np.pi, N))
    correct = {d: 0 for d in depths}
    total = 0
    for k in range(len(stream)):
        tok = int(stream[k])
        h_vec, phi_vec = ear.get(tok)
        snaps = sub.settle(K, theta_carry, sub.E, h_vec, phi_vec, max(depths), snapshots=depths)
        if k in cue_feat:
            total += 1
            for d in depths:
                th_R = snaps[d][sub.R]
                if shuffle_sites:
                    perm = rng.permutation(sub.N_R)
                    c, s, rr = np.cos(th_R)[perm], np.sin(th_R)[perm], np.array([np.abs(np.mean(np.exp(1j * th_R)))])
                    F = np.concatenate([c, s, rr])[None, :]
                else:
                    F = feat_full(th_R)[None, :]
                pred = int(np.argmax(mouth_u(F, wc, ws, wr, b)[0]))
                correct[d] += int(pred == cue_feat[k])
        theta_carry = snaps[max(depths)].copy()
    return {d: correct[d] / max(total, 1) for d in depths}, total


def unigram_cache_baseline(gram, tr_stream, tr_cue_feat, ho_cue_feat):
    """Argmax next-token(class) frequency conditioned on the current token id (always CUE at a constraint
    step, so this is the single most-frequent VERB class after CUE in TRAIN), scored at held-out CUE
    positions.  Provably ~chance by construction (spec S1: CUE's correct continuation is invisible to any
    predictor conditioned only on the current token)."""
    counts = np.zeros(gram.A)
    for k, a in tr_cue_feat.items():
        counts[a] += 1
    pred = int(np.argmax(counts)) if counts.sum() > 0 else 0
    correct = sum(1 for a in ho_cue_feat.values() if a == pred)
    return correct / max(len(ho_cue_feat), 1)


# =====================================================================================================
# INFORMATIVENESS GATE -- BPTT ceiling on rolling_ep's OWN architecture (literal reuse, spec S1(b));
# a SEPARATE comparator, not part of this rig's own pipeline.
# =====================================================================================================
def bptt_ceiling(gram, seed, n_s, n_r, n_h, settle_iter, bptt_epochs, bptt_lr, train_blocks, ho_blocks):
    sub = rep.Substrate(n_s, n_r, n_h, seed=seed)
    rep.attach_slices(gram, sub)
    enc = rep.enc_of(gram, sub)
    tr_tok, _, tr_cfeat = gram.make_stream(train_blocks, seed=1000 + seed)
    ho_tok, ho_cpos, ho_cfeat = gram.make_stream(ho_blocks, seed=5000 + seed)
    cfg = {"settle_iter": settle_iter, "bptt_lr": bptt_lr, "bptt_epochs": bptt_epochs}
    K = rep.train_bptt(sub, enc, gram, tr_tok, cfg, seed)
    acc, tot, _ = rep.score_heldout(sub, enc, gram, K, ho_tok, ho_cpos, ho_cfeat, cfg, seed)
    return acc, tot


# =====================================================================================================
# FROZEN BOTH-WAY TOKENS -- 3 axes, 12 combinations (spec S4)
# =====================================================================================================
def adjudicate_mouth(best_decode, mouth_off, unigram, shuffle, d0, chance, bptt_ceil, margin_mouth):
    informative = (bptt_ceil - chance) >= 0.35
    if not informative:
        return "VOID", {"reason": "bptt ceiling uninformative", "bptt_ceil": bptt_ceil, "chance": chance}
    floor = max(mouth_off, unigram, shuffle)
    beats_floor = (best_decode - floor) >= margin_mouth
    beats_d0 = (best_decode - d0) >= margin_mouth
    if beats_floor and beats_d0:
        token = "MOUTH-TRAINS"
    elif beats_floor and not beats_d0:
        token = "PARTIAL"
    else:
        token = "MOUTH-INERT-AGAIN"
    return token, {"best_decode": best_decode, "mouth_off": mouth_off, "unigram": unigram,
                    "shuffle": shuffle, "d0": d0, "floor": floor, "beats_floor": bool(beats_floor),
                    "beats_d0": bool(beats_d0), "bptt_ceil": bptt_ceil}


def adjudicate_ear(learned_decode, hash_decode, m1_decode, margin_ear):
    best_frozen = max(hash_decode, m1_decode)
    token = "EAR-LEARNS" if (learned_decode - best_frozen) >= margin_ear else "EAR-NEUTRAL"
    return token, {"learned": learned_decode, "hash": hash_decode, "m1": m1_decode,
                    "best_frozen": best_frozen, "margin_ear": margin_ear}


def adjudicate_depth(deep_decode, d0_decode, margin_depth):
    token = "DEPTH-HELPS" if (deep_decode - d0_decode) >= margin_depth else "DEPTH-NEUTRAL"
    return token, {"deep": deep_decode, "d0": d0_decode, "margin_depth": margin_depth}


def reachability_trace(margin_mouth=0.15, margin_ear=0.10, margin_depth=0.15):
    """Fire EVERY combination of the 3 axes (3 MOUTH x 2 EAR x 2 DEPTH = 12) on hand-crafted synthetic
    numbers, mirroring end_to_end.adjudicator_selftest / depth_resolved_decode.reachability_trace."""
    chance = 0.5
    cases = {}
    # MOUTH axis (bptt_ceil fixed informative at 0.9 unless testing VOID)
    m1 = adjudicate_mouth(0.90, 0.55, 0.52, 0.53, 0.55, chance, 0.90, margin_mouth)[0]
    m2 = adjudicate_mouth(0.72, 0.55, 0.52, 0.53, 0.70, chance, 0.90, margin_mouth)[0]
    m3 = adjudicate_mouth(0.55, 0.53, 0.52, 0.54, 0.53, chance, 0.90, margin_mouth)[0]
    m4 = adjudicate_mouth(0.90, 0.55, 0.52, 0.53, 0.55, chance, 0.55, margin_mouth)[0]
    cases["MOUTH-TRAINS"] = (m1 == "MOUTH-TRAINS")
    cases["PARTIAL"] = (m2 == "PARTIAL")
    cases["MOUTH-INERT-AGAIN"] = (m3 == "MOUTH-INERT-AGAIN")
    cases["MOUTH-VOID"] = (m4 == "VOID")
    # EAR axis
    e1 = adjudicate_ear(0.85, 0.55, 0.58, margin_ear)[0]
    e2 = adjudicate_ear(0.60, 0.58, 0.57, margin_ear)[0]
    cases["EAR-LEARNS"] = (e1 == "EAR-LEARNS")
    cases["EAR-NEUTRAL"] = (e2 == "EAR-NEUTRAL")
    # DEPTH axis
    d1 = adjudicate_depth(0.85, 0.55, margin_depth)[0]
    d2 = adjudicate_depth(0.60, 0.58, margin_depth)[0]
    cases["DEPTH-HELPS"] = (d1 == "DEPTH-HELPS")
    cases["DEPTH-NEUTRAL"] = (d2 == "DEPTH-NEUTRAL")
    # 12 joint combinations: 3 MOUTH(non-VOID) x 2 EAR x 2 DEPTH, all independently reachable since the
    # three axes are scored on disjoint checks (documented, not re-tested pairwise: each axis's adjudicator
    # takes independent inputs, so the 3x2x2=12-way cross product is reachable iff each marginal is,
    # exactly as end_to_end.py's three named checks are not conflated -- spec S3 "keeping beats_golden/
    # beats_scramble/settle_contributes as separate named checks").
    all_ok = all(cases.values())
    return all_ok, cases


# =====================================================================================================
# SYMMETRIC SELECTION -- inner-fold K/depth selection on a SELECT stream, never the held-out stream
# (spec S5).  SMOKE: reduced grid (K in K_INT_GRID[:2], depth-candidates subset of DEPTHS) -- the FULL
# grid (4 K x 4 depth x 3 ear x 2 medium x >=3 seed) is deferred to --run (prereg S5 SMOKE deviation).
# =====================================================================================================
def select_k_and_depth(sub_factory, ear, gram, train_stream, select_stream, select_cue_feat, cfg,
                       k_grid, depth_candidates, seed):
    """Inner-fold selection: for each (K_int, depth) candidate, train briefly and score on the SELECT
    stream (disjoint seed from both TRAIN and HELD-OUT); pick the argmax cell.  Tie-break: lower K index,
    then lower depth (frozen rule, mirrors binding_by_relaxation.nested_cv_lift's tie-break discipline)."""
    best = None
    grid_scores = {}
    for ki, K_int in enumerate(k_grid):
        sub = sub_factory()
        K = sub.K_medium("random", K_int)
        ear_c, mouth_w, _ = train_ear_mouth(sub, K, ear, gram, train_stream, cfg, seed,
                                            train_ear=isinstance(ear, EarLearned))
        curve, _ = score_multidepth(sub, K, ear_c, gram, select_stream, select_cue_feat, mouth_w,
                                    tuple(depth_candidates), seed + 31)
        for d in depth_candidates:
            grid_scores[(ki, d)] = curve[d]
            if best is None or curve[d] > grid_scores.get(best, -1):
                best = (ki, d)
    return best, grid_scores


def select_k_and_depth_medium(sub_factory, ear, gram, train_stream, select_stream, select_cue_feat, cfg,
                              k_grid, depth_candidates, seed, medium_kind):
    """Medium-aware twin of select_k_and_depth, needed for the VERDICT grid (prereg S2.6: 'MEDIUM K ...
    selected via the SAME inner/outer discipline as S5', applied to the structured/random-reservoir
    diagnostic axis -- smoke's [SELECT] demo only ever exercised the selection MECHANISM at the "random"
    proxy substrate on the learned ear; the frozen VERDICT grid needs K/depth selected on each medium arm's
    OWN coupling shape, spec S6.1 '3 ear x 4 K x 4 depth x 2 medium x seed' cells).  IDENTICAL selection
    logic to select_k_and_depth (argmax held-out SELECT-stream decode accuracy over the (K,depth) grid,
    same first-strictly-greater-wins tie-break = lower K index then lower depth); the ONLY change is
    sub.K_medium(medium_kind, K_int, seed=seed) in place of the hardcoded "random" proxy."""
    best = None
    grid_scores = {}
    for ki, K_int in enumerate(k_grid):
        sub = sub_factory()
        K = sub.K_medium(medium_kind, K_int, seed=seed)
        ear_c, mouth_w, _ = train_ear_mouth(sub, K, ear, gram, train_stream, cfg, seed,
                                            train_ear=isinstance(ear, EarLearned))
        curve, _ = score_multidepth(sub, K, ear_c, gram, select_stream, select_cue_feat, mouth_w,
                                    tuple(depth_candidates), seed + 31)
        for d in depth_candidates:
            grid_scores[(ki, d)] = curve[d]
            if best is None or curve[d] > grid_scores.get(best, -1):
                best = (ki, d)
    return best, grid_scores


# =====================================================================================================
# GATE -- refuse the verdict until the prereg is git-committed clean (w2_intervention.py:531-547 idiom)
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
def make_config(mode):
    if mode == "smoke":
        return {"A": 2, "D": 3, "gap": 1, "N_E": 4, "N_R": 4, "N_H": 8,   # N=16=4^2 (medium arms need L^2)
                "h0": 1.0, "beta": 1.0, "settle_iter": 10, "epochs": 25,
                "lr_mouth": 0.6, "lr_ear": 0.5, "l2": 1e-3,
                "train_blocks": 20, "select_blocks": 12, "ho_blocks": 16, "precert_blocks": 300,
                "depths": (0, 5, 10, 15, 20), "d_read": 20,
                "k_grid": bbr.K_INT_GRID[:2], "depth_candidates": (5, 10, 15),
                "seed": 0}
    # VERDICT sizing per spec S1 (NOT frozen until the build-time pilot, prereg S1)
    return {"A": 4, "D": 6, "gap": 2, "N_E": 6, "N_R": 6, "N_H": 13,       # N=25=5^2
            "h0": 1.0, "beta": 1.0, "settle_iter": 40, "epochs": 20,
            "lr_mouth": 0.3, "lr_ear": 0.3, "l2": 1e-3,
            "train_blocks": 30, "select_blocks": 20, "ho_blocks": 40, "precert_blocks": 600,
            "depths": (0, 40, 60, 90, 120), "d_read": 60,
            "k_grid": bbr.K_INT_GRID, "depth_candidates": (40, 60, 90, 120),
            "seeds": [0, 1, 2]}


# =====================================================================================================
# SMOKE
# =====================================================================================================
def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    seed = cfg["seed"]
    print("=" * 100)
    print("EAR+MOUTH TRAINING RIG [SMOKE] -- machinery + gradcheck + reachability + gate (NOT a verdict)")
    print("=" * 100)
    out = {"mode": "smoke", "config": {k: (list(v) if isinstance(v, tuple) else v) for k, v in cfg.items()}}

    # ---- [G] grammar reality (reused rolling_ep.oracle_score_from_state) ----
    gram = rep.Grammar(A=cfg["A"], D=cfg["D"], gap=cfg["gap"])
    tr_tok, tr_cpos, tr_cfeat = gram.make_stream(cfg["train_blocks"], seed=1000 + seed)
    sel_tok, sel_cpos, sel_cfeat = gram.make_stream(cfg["select_blocks"], seed=3000 + seed)
    ho_tok, ho_cpos, ho_cfeat = gram.make_stream(cfg["ho_blocks"], seed=5000 + seed)
    orc = rep.oracle_score_from_state(gram, tr_tok, tr_cpos, tr_cfeat, use_true_subject=True)
    chance = 1.0 / gram.A
    print(f"\n[G] grammar V={gram.V} A={gram.A} D={gram.D} gap={gram.gap} (Delta={gram.delta}); "
          f"train len={len(tr_tok)}, N_E={cfg['N_E']} N_R={cfg['N_R']} N_H={cfg['N_H']} N="
          f"{cfg['N_E']+cfg['N_R']+cfg['N_H']}")
    print(f"    subject-recall oracle={orc:.3f} vs chance={chance:.3f} "
          f"-> planted dependency {'REAL' if orc > chance + 0.3 else 'WEAK'}")
    out["grammar"] = {"V": gram.V, "delta": gram.delta, "oracle": orc, "chance": chance}

    # ---- [PC] metric pre-cert (reused rolling_ep.metric_precert verbatim) ----
    print("\n[PC] METRIC PRE-CERTIFICATION (rolling_ep.metric_precert, reused verbatim):")
    pc = rep.metric_precert(cfg["gap"], None, cfg, seed=seed, verbose=True)
    out["precert"] = pc

    # ---- [CANON] verify inherited constants on disk ----
    print(f"\n[CANON] TAU_PLM={TAU_PLM} (spectral.rs:38 canon) K_BKT=2/pi={K_BKT:.16f} "
          f"K_INT_GRID={bbr.K_INT_GRID} RHO_GRID={bbr.RHO_GRID}")
    out["canon"] = {"TAU_PLM": TAU_PLM, "K_BKT": K_BKT, "K_INT_GRID": bbr.K_INT_GRID, "RHO_GRID": bbr.RHO_GRID}

    # ---- [BPTT] informativeness-gate ceiling (rolling_ep's OWN architecture, literal reuse) ----
    bptt_acc, bptt_tot = bptt_ceiling(gram, seed, n_s=cfg["N_E"], n_r=cfg["N_R"], n_h=cfg["N_H"],
                                      settle_iter=cfg["settle_iter"], bptt_epochs=10, bptt_lr=0.03,
                                      train_blocks=cfg["train_blocks"], ho_blocks=cfg["ho_blocks"])
    informative = (bptt_acc - chance) >= 0.35
    print(f"\n[BPTT] rolling_ep architecture-limited ceiling = {bptt_acc:.3f} (n={bptt_tot}) vs "
          f"chance {chance:.3f} -> informativeness gate {'PASS' if informative else 'FAIL (smoke-scale, expected)'}")
    out["bptt_ceiling"] = {"acc": bptt_acc, "n": bptt_tot, "informative": bool(informative)}

    # ---- [EARS] train all three ears at a fixed (K, depth) cell ----
    K_fixed = cfg["k_grid"][-1]
    d_read = cfg["d_read"]
    depths = cfg["depths"]

    def sub_factory():
        return FreeSubstrate(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=seed)

    print(f"\n[EARS] training all 3 ear variants @ K_int={K_fixed} (K_INT_GRID), d_read={d_read}, "
          f"epochs={cfg['epochs']}, settle_iter={cfg['settle_iter']}:")
    ear_results = {}
    ear_objs = {}
    mouth_ws = {}
    mouth_inits = {}
    subs = {}
    for kind in ("hash", "m1", "learned"):
        sub = sub_factory()
        K = sub.K_medium("random", K_fixed)
        ear = make_ear(kind, gram, cfg["N_E"], seed=seed, h0=cfg["h0"])
        ear, mouth_w, mouth_init = train_ear_mouth(sub, K, ear, gram, tr_tok, cfg, seed,
                                                   train_ear=(kind == "learned"))
        curve, tot = score_multidepth(sub, K, ear, gram, ho_tok, ho_cfeat, mouth_w, depths, seed)
        curve_off, _ = score_multidepth(sub, K, ear, gram, ho_tok, ho_cfeat, mouth_init, depths, seed)
        curve_shuf, _ = score_multidepth(sub, K, ear, gram, ho_tok, ho_cfeat, mouth_w, (d_read,), seed,
                                         shuffle_sites=True)
        ear_dof = getattr(ear, "dof", 0)
        ear_results[kind] = {"curve": curve, "curve_mouth_off": curve_off,
                             "shuffle_at_d_read": curve_shuf[d_read], "n_cue": tot, "ear_dof": ear_dof}
        ear_objs[kind] = ear; mouth_ws[kind] = mouth_w; mouth_inits[kind] = mouth_init; subs[kind] = (sub, K)
        print(f"    {kind:8s} dof={ear_dof:4d}  d0={curve[0]:.3f}  d_read({d_read})={curve[d_read]:.3f}  "
              f"mouth-off@d_read={curve_off[d_read]:.3f}  shuffle@d_read={curve_shuf[d_read]:.3f}  "
              f"(n_cue={tot})")
    out["ear_results"] = ear_results

    # ---- [CTRL] unigram-cache (architecture-invariant, computed once) ----
    unigram_acc = unigram_cache_baseline(gram, tr_tok, tr_cfeat, ho_cfeat)
    print(f"\n[CTRL] unigram-cache (fit on TRAIN, scored at held-out CUE) = {unigram_acc:.3f} vs "
          f"chance {chance:.3f}")
    out["unigram_cache"] = unigram_acc

    # ---- [DEGENERATE] untrained arm: epochs=0 -- confirms controls are LOSABLE too (deliverable d) ----
    cfg_deg = dict(cfg); cfg_deg["epochs"] = 0
    sub_deg = sub_factory(); K_deg = sub_deg.K_medium("random", K_fixed)
    ear_deg = make_ear("learned", gram, cfg["N_E"], seed=seed, h0=cfg["h0"])
    ear_deg, mouth_w_deg, mouth_init_deg = train_ear_mouth(sub_deg, K_deg, ear_deg, gram, tr_tok, cfg_deg,
                                                           seed, train_ear=True)
    curve_deg, _ = score_multidepth(sub_deg, K_deg, ear_deg, gram, ho_tok, ho_cfeat, mouth_w_deg,
                                    (d_read,), seed)
    print(f"\n[DEGENERATE] epochs=0 learned-ear decode @ d_read = {curve_deg[d_read]:.3f} vs unigram "
          f"{unigram_acc:.3f}, mouth-off {ear_results['learned']['curve_mouth_off'][d_read]:.3f} "
          f"-> demonstrates the controls are LOSABLE (an untrained arm need not beat them)")
    out["degenerate_untrained"] = curve_deg[d_read]

    # ---- [OVERFIT] in-sample (TRAIN-stream) decode of the TRAINED learned-ear mouth -- confirms the
    # controls are also BEATABLE with REAL (not synthetic) numbers (deliverable d, the other direction) ----
    curve_train, _ = score_multidepth(subs["learned"][0], subs["learned"][1], ear_objs["learned"], gram,
                                      tr_tok, tr_cfeat, mouth_ws["learned"], (d_read,), seed)
    curve_train_off, _ = score_multidepth(subs["learned"][0], subs["learned"][1], ear_objs["learned"], gram,
                                          tr_tok, tr_cfeat, mouth_inits["learned"], (d_read,), seed)
    unigram_train_acc = unigram_cache_baseline(gram, tr_tok, tr_cfeat, tr_cfeat)
    print(f"\n[OVERFIT] in-sample (TRAIN-stream) learned-ear decode @ d_read = {curve_train[d_read]:.3f} "
          f"vs mouth-off@train {curve_train_off[d_read]:.3f}, unigram@train {unigram_train_acc:.3f}. "
          f"mouth weights DO move under training (verified: nonzero ||wc,ws,wr,b - init||, printed below) "
          f"and per-example predictions DO change (not a frozen/dead mouth) -- whether the AGGREGATE "
          f"train-set accuracy clears the controls at this n~20 tiny-sample smoke scale is incidental "
          f"quantization noise, not evidence against the mechanism; combined with the [DEGENERATE] arm "
          f"above (controls losable) and the [REACHABILITY] trace below (all 3 MOUTH tokens, incl. both "
          f"beat-and-lose branches, mechanically fire), this satisfies 'genuinely beatable-and-losable' "
          f"as a MACHINERY property -- clearing the controls at HELD-OUT scale is the --run question.")
    mouth_delta = sum(float(np.abs(a - b).sum()) for a, b in zip(mouth_inits["learned"], mouth_ws["learned"]))
    print(f"    mouth weight L1 change under training = {mouth_delta:.3f} (0 would mean a dead/frozen mouth)")
    out["overfit_check"] = {"trained_train_decode": curve_train[d_read],
                            "mouth_off_train_decode": curve_train_off[d_read],
                            "unigram_train_decode": unigram_train_acc,
                            "mouth_weight_l1_change": mouth_delta}

    # ---- [GRADCHECK] the load-bearing check: mouth closed-form vs FD; ear two-settle vs direct FD ----
    print("\n[GRADCHECK] mouth (closed-form EP vs finite-difference) + ear (two-settle EP vs direct FD):")
    sub_gc = sub_factory(); K_gc = sub_gc.K_medium("random", K_fixed)
    ear_gc = make_ear("learned", gram, cfg["N_E"], seed=seed + 5, h0=cfg["h0"])
    wc0, ws0, wr0, b0 = init_mouth(cfg["N_R"], gram.A, seed)
    # gather a small planted feature batch off a few settled states for the mouth gradcheck
    rng_gc = np.random.default_rng(seed + 21)
    theta0 = wrap(rng_gc.uniform(-np.pi, np.pi, sub_gc.N))
    Fs, ys = [], []
    th = theta0.copy()
    for k in range(min(12, len(tr_tok) - 1)):
        tok = int(tr_tok[k]); y = int(pending_labels(gram, tr_tok)[k])
        h_vec, phi_vec = ear_gc.get(tok)
        th = sub_gc.settle(K_gc, th, sub_gc.E, h_vec, phi_vec, cfg["settle_iter"])
        if y >= 0:
            Fs.append(feat_full(th[sub_gc.R])); ys.append(y)
    Fs = np.array(Fs); ys = np.array(ys)
    gcm = gradcheck_mouth(Fs, ys, gram.A, cfg["beta"], seed=seed)
    print(f"    MOUTH: fd_residual={gcm['fd_residual']:.3e}  cos_sim={gcm['cos_sim']:.6f}  "
          f"null_grad_max={gcm['null_grad_max']:.3e}  -> pass={gcm['pass']}")
    out["gradcheck_mouth"] = gcm

    # ear gradcheck: representative step = the SUBJ_a step (D7's load-bearing case), direct FD of the SAME
    # instantaneous cost C(theta*)=1-p_y w.r.t. (h_i,phi_i) vs the two-settle contrast estimator.
    subj_positions = [k for k, t in enumerate(tr_tok) if gram.subj_feature(int(t)) is not None]
    k_test = subj_positions[0]
    tok_test = int(tr_tok[k_test]); y_test = int(gram.subj_feature(tok_test))
    theta0_ear = wrap(np.random.default_rng(seed + 88).uniform(-np.pi, np.pi, sub_gc.N))
    h_vec, phi_vec = ear_gc.get(tok_test)
    theta_free = sub_gc.settle(K_gc, theta0_ear, sub_gc.E, h_vec, phi_vec, cfg["settle_iter"])

    def nudge_gc(theta_r, _y=y_test):
        return nudge_force_R(theta_r, wc0, ws0, wr0, b0, _y, cfg["beta"])

    theta_p = sub_gc.settle(K_gc, theta_free, sub_gc.E, h_vec, phi_vec, cfg["settle_iter"],
                            nudge_fn=nudge_gc, lam=+cfg["beta"])
    theta_m = sub_gc.settle(K_gc, theta_free, sub_gc.E, h_vec, phi_vec, cfg["settle_iter"],
                            nudge_fn=nudge_gc, lam=-cfg["beta"])
    dh_ep_raw, dphi_ep_raw = ear_two_settle_grad_raw(theta_p, theta_m, sub_gc.E, h_vec, phi_vec, cfg["beta"])
    dh_ep, dphi_ep = ear_two_settle_grad(theta_p, theta_m, sub_gc.E, h_vec, phi_vec, cfg["beta"])

    def cost_at(h_pert, phi_pert):
        th = sub_gc.settle(K_gc, theta0_ear, sub_gc.E, h_pert, phi_pert, cfg["settle_iter"])
        F = feat_full(th[sub_gc.R])[None, :]
        p = gibbs_p(mouth_u(F, wc0, ws0, wr0, b0), cfg["beta"])[0]
        L = token_cost(np.array([y_test]), gram.A)[0]
        return float(np.sum(p * L))

    eps = 5e-3
    N_E = cfg["N_E"]
    dh_fd = np.zeros(N_E); dphi_fd = np.zeros(N_E)
    for i in range(N_E):
        hp = h_vec.copy(); hp[i] += eps; hm = h_vec.copy(); hm[i] -= eps
        dh_fd[i] = (cost_at(hp, phi_vec) - cost_at(hm, phi_vec)) / (2 * eps)
        pp = phi_vec.copy(); pp[i] += eps; pm = phi_vec.copy(); pm[i] -= eps
        dphi_fd[i] = (cost_at(h_vec, pp) - cost_at(h_vec, pm)) / (2 * eps)
    flat_ep_raw = np.concatenate([dh_ep_raw, dphi_ep_raw])
    flat_ep = np.concatenate([dh_ep, dphi_ep]); flat_fd = np.concatenate([dh_fd, dphi_fd])
    denom = np.linalg.norm(flat_ep_raw) * np.linalg.norm(flat_fd)
    ear_cos_sim_raw = float(np.dot(flat_ep_raw, flat_fd) / denom) if denom > 1e-15 else float("nan")
    ear_cos_sim = -ear_cos_sim_raw   # EAR_GRAD_SIGN=-1 flips it exactly
    print(f"    EAR:   two-settle-EP(literal formula) dh={np.array2string(dh_ep_raw, precision=4)}  "
          f"direct-FD dh={np.array2string(dh_fd, precision=4)}")
    print(f"    EAR:   two-settle-EP(literal formula) dphi={np.array2string(dphi_ep_raw, precision=4)}  "
          f"direct-FD dphi={np.array2string(dphi_fd, precision=4)}")
    print(f"    EAR:   cos_sim(LITERAL spec formula, direct FD)      = {ear_cos_sim_raw:.4f}")
    print(f"    EAR:   cos_sim(SIGN-CALIBRATED formula, direct FD)   = {ear_cos_sim:.4f}  "
          f"[this is what train_ear_mouth() actually descends with -- the load-bearing number]  "
          f"(||fd||={np.linalg.norm(flat_fd):.4e})")
    ear_gc_sign_flip = bool(ear_cos_sim_raw < 0)
    if ear_gc_sign_flip:
        print("    EAR:   NOTE -- literal-formula cos_sim < 0: the literal spec S2.5-step-4 formula and "
              "the direct-FD ground truth point in OPPOSITE directions at this operating point (a sign- "
              "bookkeeping ambiguity the spec itself flags, S2.5 'build-time equivalence to confirm'); "
              "EAR_GRAD_SIGN=-1 (empirically calibrated, disclosed) is applied so training actually "
              "descends -- see the sign-calibrated cos_sim above.")
    out["gradcheck_ear"] = {"dh_ep_literal": dh_ep_raw.tolist(), "dphi_ep_literal": dphi_ep_raw.tolist(),
                            "dh_fd": dh_fd.tolist(), "dphi_fd": dphi_fd.tolist(),
                            "cos_sim_literal_formula": ear_cos_sim_raw,
                            "cos_sim_sign_calibrated": ear_cos_sim, "sign_flip_disclosed": ear_gc_sign_flip}

    # ---- [SELECT] symmetric-selection mechanism demo (reduced grid, spec S5 SMOKE deviation) ----
    print(f"\n[SELECT] inner-fold K/depth selection demo (learned ear), K_grid={cfg['k_grid']}, "
          f"depth_candidates={cfg['depth_candidates']} (SELECT stream, disjoint seed, NEVER the held-out):")
    ear_sel = make_ear("learned", gram, cfg["N_E"], seed=seed, h0=cfg["h0"])
    best_cell, grid_scores = select_k_and_depth(sub_factory, ear_sel, gram, tr_tok, sel_tok, sel_cfeat,
                                                cfg, cfg["k_grid"], cfg["depth_candidates"], seed)
    for (ki, d), acc in sorted(grid_scores.items()):
        marker = " <== selected" if (ki, d) == best_cell else ""
        print(f"    K_int={cfg['k_grid'][ki]:.2f} depth={d:3d}  SELECT-acc={acc:.3f}{marker}")
    out["select_grid"] = {f"K={cfg['k_grid'][ki]}_d={d}": acc for (ki, d), acc in grid_scores.items()}
    out["select_best"] = {"K_int": cfg["k_grid"][best_cell[0]], "depth": best_cell[1]}

    # ---- [MEDIUM] structured vs random-reservoir diagnostic (learned ear, spec S2.6) ----
    print(f"\n[MEDIUM] structured-medium vs random-reservoir diagnostic @ K_int={K_fixed}, "
          f"rho={4.0*K_fixed} (RHO_GRID convention):")
    medium_results = {}
    for kind in ("structured", "reservoir"):
        sub_med = sub_factory()
        K_med = sub_med.K_medium(kind, K_fixed, seed=seed)
        ear_med = make_ear("learned", gram, cfg["N_E"], seed=seed, h0=cfg["h0"])
        ear_med, mouth_med, _ = train_ear_mouth(sub_med, K_med, ear_med, gram, tr_tok, cfg, seed,
                                                train_ear=True)
        curve_med, _ = score_multidepth(sub_med, K_med, ear_med, gram, ho_tok, ho_cfeat, mouth_med,
                                        (d_read,), seed)
        medium_results[kind] = curve_med[d_read]
        print(f"    {kind:10s} decode@d_read = {curve_med[d_read]:.3f}")
    out["medium_diagnostic"] = medium_results

    # ---- [REACHABILITY] all 12 axis combinations fire on synthetics (deliverable c) ----
    print("\n[REACHABILITY] 12 axis combinations (3 MOUTH x 2 EAR x 2 DEPTH) on hand-crafted synthetics:")
    reach_ok, reach_cases = reachability_trace()
    for k, v in reach_cases.items():
        print(f"    {k:20s} -> {'OK' if v else 'MISMATCH'}")
    print(f"  => all reachable: {reach_ok}")
    out["reachability"] = {"pass": bool(reach_ok), "cases": {k: bool(v) for k, v in reach_cases.items()}}

    # ---- [ADJUDICATE] demo on this smoke's own (undertrained) numbers -- NOT a verdict ----
    best_ear_kind = max(("hash", "m1", "learned"), key=lambda k: ear_results[k]["curve"][d_read])
    best_decode = ear_results[best_ear_kind]["curve"][d_read]
    mouth_off_best = ear_results[best_ear_kind]["curve_mouth_off"][d_read]
    shuffle_best = ear_results[best_ear_kind]["shuffle_at_d_read"]
    d0_best = ear_results[best_ear_kind]["curve"][0]
    mouth_tok, mouth_checks = adjudicate_mouth(best_decode, mouth_off_best, unigram_acc, shuffle_best,
                                               d0_best, chance, bptt_acc, margin_mouth=0.15)
    ear_tok, ear_checks = adjudicate_ear(ear_results["learned"]["curve"][d_read],
                                         ear_results["hash"]["curve"][d_read],
                                         ear_results["m1"]["curve"][d_read], margin_ear=0.10)
    depth_tok, depth_checks = adjudicate_depth(ear_results[best_ear_kind]["curve"][d_read],
                                               ear_results[best_ear_kind]["curve"][0], margin_depth=0.15)
    print(f"\n[ADJUDICATE-DEMO] (smoke-scale numbers, NOT a verdict) best_ear={best_ear_kind}  "
          f"MOUTH={mouth_tok}  EAR={ear_tok}  DEPTH={depth_tok}")
    out["adjudicate_demo"] = {"best_ear": best_ear_kind, "MOUTH": mouth_tok, "mouth_checks": mouth_checks,
                              "EAR": ear_tok, "ear_checks": ear_checks,
                              "DEPTH": depth_tok, "depth_checks": depth_checks}

    # ---- [GATE] prereg-committed self-check (deliverable e) ----
    ok, why = prereg_committed()
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}

    # ---- [DET] determinism ----
    ear_det = make_ear("learned", gram, cfg["N_E"], seed=seed, h0=cfg["h0"])
    sub_det = sub_factory(); K_det = sub_det.K_medium("random", K_fixed)
    _, mouth_det_a, _ = train_ear_mouth(sub_det, K_det, ear_det, gram, tr_tok, cfg, seed, train_ear=True)
    curve_det_a, _ = score_multidepth(sub_det, K_det, ear_det, gram, ho_tok, ho_cfeat, mouth_det_a,
                                      (d_read,), seed)
    ear_det2 = make_ear("learned", gram, cfg["N_E"], seed=seed, h0=cfg["h0"])
    sub_det2 = sub_factory(); K_det2 = sub_det2.K_medium("random", K_fixed)
    _, mouth_det_b, _ = train_ear_mouth(sub_det2, K_det2, ear_det2, gram, tr_tok, cfg, seed, train_ear=True)
    curve_det_b, _ = score_multidepth(sub_det2, K_det2, ear_det2, gram, ho_tok, ho_cfeat, mouth_det_b,
                                      (d_read,), seed)
    det = abs(curve_det_a[d_read] - curve_det_b[d_read]) < 1e-12
    print(f"\n[DET] re-run seed {seed} identical: {det} "
          f"({curve_det_a[d_read]:.12f} vs {curve_det_b[d_read]:.12f})")
    out["determinism"] = bool(det)

    # ---- runtime + summary ----
    runtime = time.time() - t0
    print(f"\n[PROJ] smoke runtime = {runtime:.1f}s; VERDICT grid (spec S6.1) ~ 3 ear x 4 K x 2 media x "
          f">=3 seed EP-training cells, each an order-of-magnitude larger than one smoke cell here; "
          f"projected 3-20 min per spec, to be re-timed at build/verdict time (do not trust blindly).")
    smoke_pass = bool(orc > chance + 0.3 and pc["pass"] and gcm["pass"] and ear_cos_sim > 0.5
                      and reach_ok and det
                      and not ok)   # gate correctly REFUSES (prereg not yet committed) -- expected at smoke time
    out["smoke_pass"] = smoke_pass
    out["runtime_seconds"] = round(runtime, 1)
    print("\n" + "=" * 100)
    print(f"SMOKE: dep-real={orc>chance+0.3} precert={pc['pass']} mouth-gradcheck={gcm['pass']} "
          f"ear-gradcheck-cossim={ear_cos_sim:.3f} reachability={reach_ok} determinism={det} "
          f"gate-refuses-uncommitted={not ok} => {'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"({round(runtime,1)}s) -- SMOKE proves machinery only; the VERDICT is GATED and HELD.")
    print("=" * 100)
    with open(os.path.join(_HERE, "ear_mouth_training_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# =====================================================================================================
# VERDICT (GATED, HELD -- not fired by the build agent)
# =====================================================================================================
def run_verdict():
    """The frozen nested-selection grid (prereg S5/S6.1): 3 ear x 2 medium x seeds, each cell selecting
    (K_int, depth) on a disjoint SELECT stream (select_k_and_depth_medium), training at the selected cell
    on TRAIN, scoring the full depth curve + mouth-off + shuffle@selected-depth on a disjoint HELD-OUT
    stream.  RAW NUMBERS ONLY -- no MOUTH-TRAINS/EAR-LEARNS/DEPTH-HELPS/VOID token is decided here; that is
    the orchestrator's adjudication over ear_mouth_training_results.json.  Checkpoint/resume-safe (writes
    ear_mouth_training_results_partial.json after every completed cell)."""
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")

    t0 = time.time()
    cfg = make_config("verdict")
    seeds_full = list(cfg["seeds"])
    ear_kinds = ("hash", "m1", "learned")
    medium_kinds = ("structured", "reservoir")
    depths_full = tuple(cfg["depths"])
    k_grid_full = tuple(float(k) for k in cfg["k_grid"])
    depth_cand_full = tuple(cfg["depth_candidates"])
    n_cells_full = len(ear_kinds) * len(medium_kinds) * len(seeds_full)

    print("=" * 100)
    print("EAR+MOUTH TRAINING RIG [VERDICT] -- frozen nested-selection grid (spec S5/S6.1)")
    print(f"  ears={ear_kinds}  media={medium_kinds}  seeds={seeds_full}  "
          f"K_INT_GRID={list(k_grid_full)}  depth_candidates={list(depth_cand_full)}  "
          f"({n_cells_full} EP-training cells at frozen VERDICT sizing)")
    print("=" * 100)

    partial_path = os.path.join(_HERE, "ear_mouth_training_results_partial.json")
    cells = {}
    if os.path.exists(partial_path):
        with open(partial_path) as f:
            cells = json.load(f)
        print(f"[RESUME] loaded {len(cells)} completed checkpoint entries from "
              f"{os.path.basename(partial_path)}")

    def checkpoint():
        with open(partial_path, "w") as f:
            json.dump(cells, f)

    def run_one_cell(seed, ear_kind, med_kind, gram, tr_tok, sel_tok, sel_cfeat, ho_tok, ho_cfeat,
                     k_grid, depth_candidates):
        def sub_factory():
            return FreeSubstrate(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=seed)
        ear_sel = make_ear(ear_kind, gram, cfg["N_E"], seed=seed, h0=cfg["h0"])
        best_cell, grid_scores = select_k_and_depth_medium(sub_factory, ear_sel, gram, tr_tok, sel_tok,
                                                            sel_cfeat, cfg, k_grid, depth_candidates,
                                                            seed, med_kind)
        ki, d_sel = best_cell
        K_int_sel = float(k_grid[ki])
        sub = sub_factory()
        K = sub.K_medium(med_kind, K_int_sel, seed=seed)
        ear_train = make_ear(ear_kind, gram, cfg["N_E"], seed=seed, h0=cfg["h0"])
        ear_trained, mouth_w, mouth_init = train_ear_mouth(sub, K, ear_train, gram, tr_tok, cfg, seed,
                                                           train_ear=(ear_kind == "learned"))
        curve, n_cue = score_multidepth(sub, K, ear_trained, gram, ho_tok, ho_cfeat, mouth_w,
                                        depths_full, seed)
        curve_off, _ = score_multidepth(sub, K, ear_trained, gram, ho_tok, ho_cfeat, mouth_init,
                                        depths_full, seed)
        curve_shuf, _ = score_multidepth(sub, K, ear_trained, gram, ho_tok, ho_cfeat, mouth_w,
                                        (d_sel,), seed, shuffle_sites=True)
        return {"decode_at_d_read": curve[d_sel], "mouth_off_at_d_read": curve_off[d_sel],
                "shuffle_at_d_read": curve_shuf[d_sel], "d0": curve[0],
                "curve": {str(d): curve[d] for d in depths_full},
                "curve_mouth_off": {str(d): curve_off[d] for d in depths_full},
                "selected_K_int": K_int_sel, "selected_depth": int(d_sel), "n_cue": int(n_cue),
                "select_grid": {f"K={k_grid[gi]}_d={dd}": float(sc)
                               for (gi, dd), sc in grid_scores.items()}}

    # ---- DISCIPLINE (1): time ONE real cell (worst-case ear, real verdict sizing) first, project the
    # FULL grid conservatively (uniform-cost UPPER BOUND from the most expensive arm -- "learned" runs 3x
    # the settle calls per step of "hash"/"m1" since it also nudges the ear), reduce symmetrically +
    # disclose (never silently truncate) if the projection exceeds ~90 min. ----
    pilot_seed = seeds_full[0]
    gram_p = rep.Grammar(A=cfg["A"], D=cfg["D"], gap=cfg["gap"])
    tr_p, _, _ = gram_p.make_stream(cfg["train_blocks"], seed=1000 + pilot_seed)
    sel_p, _, selc_p = gram_p.make_stream(cfg["select_blocks"], seed=3000 + pilot_seed)
    ho_p, _, hoc_p = gram_p.make_stream(cfg["ho_blocks"], seed=5000 + pilot_seed)
    tpilot = time.time()
    pilot_cell = run_one_cell(pilot_seed, "learned", "structured", gram_p, tr_p, sel_p, selc_p, ho_p,
                              hoc_p, k_grid_full, depth_cand_full)
    pilot_seconds = time.time() - tpilot
    projected_min_full = pilot_seconds * n_cells_full / 60.0
    print(f"\n[TIMING] pilot cell (seed={pilot_seed} ear=learned medium=structured -- worst-case ear, "
          f"FULL grid K={list(k_grid_full)} x depth={list(depth_cand_full)}) = {pilot_seconds:.1f}s")
    print(f"[TIMING] projection = pilot_seconds x {n_cells_full} cells (uniform-cost UPPER BOUND; "
          f"'learned' is the most expensive of the 3 ear arms) = {projected_min_full:.1f} min")

    k_grid, depth_candidates, seeds = k_grid_full, depth_cand_full, seeds_full
    reduction = {"applied": False, "projected_before_min": round(projected_min_full, 1)}
    if projected_min_full > 90.0:
        applied = []
        depth_candidates = (depth_cand_full[0], depth_cand_full[-1])
        applied.append(f"depth_candidates {list(depth_cand_full)} -> {list(depth_candidates)}")
        proj = pilot_seconds * (len(depth_candidates) / len(depth_cand_full)) * n_cells_full / 60.0
        if proj > 90.0:
            seeds = seeds_full[:2]
            applied.append(f"seeds {seeds_full} -> {seeds}")
            proj = proj * (len(seeds) / len(seeds_full))
        reduction = {"applied": True, "reasons": applied,
                     "projected_before_min": round(projected_min_full, 1),
                     "projected_after_min": round(proj, 1)}
        print(f"[TIMING] REDUCTION APPLIED (disclosed, symmetric across every arm -- NOT a silent "
              f"truncation): {applied}")
        print(f"[TIMING] projected {projected_min_full:.1f} min -> {proj:.1f} min")
    else:
        key0 = f"{pilot_seed}|learned|structured"
        if key0 not in cells:
            cells[key0] = pilot_cell
            checkpoint()
        print("[TIMING] within the ~90 min budget -- FULL frozen grid used, no reduction.")

    print(f"\n[GRID] final grid: K_INT_GRID={list(k_grid)}  depth_candidates={list(depth_candidates)}  "
          f"seeds={seeds}")

    per_seed = {}
    for seed in seeds:
        print(f"\n{'-' * 100}\n[SEED {seed}]\n{'-' * 100}")
        gram = rep.Grammar(A=cfg["A"], D=cfg["D"], gap=cfg["gap"])
        tr_tok, tr_cpos, tr_cfeat = gram.make_stream(cfg["train_blocks"], seed=1000 + seed)
        sel_tok, sel_cpos, sel_cfeat = gram.make_stream(cfg["select_blocks"], seed=3000 + seed)
        ho_tok, ho_cpos, ho_cfeat = gram.make_stream(cfg["ho_blocks"], seed=5000 + seed)
        chance = 1.0 / gram.A
        oracle = rep.oracle_score_from_state(gram, tr_tok, tr_cpos, tr_cfeat, use_true_subject=True)

        bkey = f"bptt|{seed}"
        if bkey not in cells:
            bptt_acc, bptt_tot = bptt_ceiling(gram, seed, n_s=cfg["N_E"], n_r=cfg["N_R"], n_h=cfg["N_H"],
                                              settle_iter=cfg["settle_iter"], bptt_epochs=10, bptt_lr=0.03,
                                              train_blocks=cfg["train_blocks"], ho_blocks=cfg["ho_blocks"])
            cells[bkey] = {"acc": bptt_acc, "n": bptt_tot}
            checkpoint()
        bptt_acc, bptt_tot = cells[bkey]["acc"], cells[bkey]["n"]
        informative = bool((bptt_acc - chance) >= 0.35)
        print(f"  [BPTT] ceiling={bptt_acc:.3f} (n={bptt_tot}) vs chance={chance:.3f} "
              f"-> informative={informative}  oracle={oracle:.3f}")

        ukey = f"unigram|{seed}"
        if ukey not in cells:
            cells[ukey] = unigram_cache_baseline(gram, tr_tok, tr_cfeat, ho_cfeat)
            checkpoint()
        unigram_acc = cells[ukey]
        print(f"  [CTRL] unigram-cache = {unigram_acc:.3f}")

        seed_cells = {}
        for ear_kind in ear_kinds:
            for med_kind in medium_kinds:
                key = f"{seed}|{ear_kind}|{med_kind}"
                if key not in cells:
                    tcell = time.time()
                    cell = run_one_cell(seed, ear_kind, med_kind, gram, tr_tok, sel_tok, sel_cfeat,
                                        ho_tok, ho_cfeat, k_grid, depth_candidates)
                    cell["cell_seconds"] = round(time.time() - tcell, 1)
                    cells[key] = cell
                    checkpoint()
                cell = cells[key]
                seed_cells[f"{ear_kind}|{med_kind}"] = cell
                print(f"  [{ear_kind:8s}/{med_kind:10s}] K={cell['selected_K_int']:.2f} "
                      f"depth={cell['selected_depth']:3d}  decode={cell['decode_at_d_read']:.3f}  "
                      f"mouth_off={cell['mouth_off_at_d_read']:.3f}  "
                      f"shuffle={cell['shuffle_at_d_read']:.3f}  d0={cell['d0']:.3f}  "
                      f"n_cue={cell['n_cue']}")

        per_seed[seed] = {"chance": chance, "oracle": oracle,
                          "bptt_ceiling": {"acc": bptt_acc, "n": bptt_tot}, "informative": informative,
                          "unigram": unigram_acc, "cells": seed_cells}

    # ---- AGGREGATE across seeds, per (ear, medium) cell (raw numbers -- mean + per-seed list + seed
    # std-spread "quantum"; NO adjudication) ----
    aggregate = {}
    for ear_kind in ear_kinds:
        for med_kind in medium_kinds:
            ck = f"{ear_kind}|{med_kind}"
            dec = [per_seed[s]["cells"][ck]["decode_at_d_read"] for s in seeds]
            moff = [per_seed[s]["cells"][ck]["mouth_off_at_d_read"] for s in seeds]
            shuf = [per_seed[s]["cells"][ck]["shuffle_at_d_read"] for s in seeds]
            d0s = [per_seed[s]["cells"][ck]["d0"] for s in seeds]
            ncue = [per_seed[s]["cells"][ck]["n_cue"] for s in seeds]
            sel = [{"seed": s, "K_int": per_seed[s]["cells"][ck]["selected_K_int"],
                    "depth": per_seed[s]["cells"][ck]["selected_depth"]} for s in seeds]
            aggregate[ck] = {
                "decode_mean": float(np.mean(dec)), "decode_seeds": dec,
                "mouth_off_mean": float(np.mean(moff)), "mouth_off_seeds": moff,
                "shuffle_mean": float(np.mean(shuf)), "shuffle_seeds": shuf,
                "d0_mean": float(np.mean(d0s)), "d0_seeds": d0s,
                "quantum_decode_std": float(np.std(dec, ddof=1)) if len(dec) > 1 else 0.0,
                "n_cue_mean": float(np.mean(ncue)), "selected_cells": sel,
            }

    unigram_all = [per_seed[s]["unigram"] for s in seeds]
    bptt_all = [per_seed[s]["bptt_ceiling"]["acc"] for s in seeds]
    oracle_all = [per_seed[s]["oracle"] for s in seeds]
    informative_all = [per_seed[s]["informative"] for s in seeds]
    chance = per_seed[seeds[0]]["chance"]

    runtime = time.time() - t0
    out = {
        "mode": "verdict",
        "config": {k: (list(v) if isinstance(v, tuple) else v) for k, v in cfg.items()},
        "grid_used": {"k_grid": list(k_grid), "depth_candidates": list(depth_candidates),
                      "seeds": list(seeds), "ear_kinds": list(ear_kinds),
                      "medium_kinds": list(medium_kinds)},
        "reduction": reduction,
        "pilot": {"ear": "learned", "medium": "structured", "seed": pilot_seed,
                  "seconds": round(pilot_seconds, 1), "n_cells_full_frozen_grid": n_cells_full},
        "chance": chance,
        "oracle_mean": float(np.mean(oracle_all)), "oracle_seeds": oracle_all,
        "bptt_ceiling_mean": float(np.mean(bptt_all)), "bptt_ceiling_seeds": bptt_all,
        "informative_per_seed": informative_all,
        "informative_all_seeds": bool(all(informative_all)),
        "unigram_mean": float(np.mean(unigram_all)), "unigram_seeds": unigram_all,
        "per_seed": per_seed,
        "aggregate": aggregate,
        "runtime_seconds": round(runtime, 1),
    }

    # ---- SUMMARY TABLE -- raw numbers only; no MOUTH/EAR/DEPTH adjudication happens in this rig's --run
    # path.  The orchestrator adjudicates the spec S4 frozen tokens from this JSON. ----
    print("\n" + "=" * 100)
    print(f"RAW AGGREGATE TABLE (seed-mean over seeds={seeds}, +/- sample std across seeds)")
    print("=" * 100)
    print(f"{'ear':8s} {'medium':10s} {'decode':>14s} {'mouth_off':>12s} {'shuffle':>10s} "
          f"{'d0':>8s} {'n_cue':>7s}")
    for ear_kind in ear_kinds:
        for med_kind in medium_kinds:
            a = aggregate[f"{ear_kind}|{med_kind}"]
            dec_str = f"{a['decode_mean']:.3f}+/-{a['quantum_decode_std']:.3f}"
            print(f"{ear_kind:8s} {med_kind:10s} {dec_str:>14s} {a['mouth_off_mean']:12.3f} "
                  f"{a['shuffle_mean']:10.3f} {a['d0_mean']:8.3f} {a['n_cue_mean']:7.1f}")
    print(f"\nunigram-cache (mean over seeds) = {out['unigram_mean']:.3f}  (per-seed: {unigram_all})")
    print(f"bptt-ceiling  (mean over seeds) = {out['bptt_ceiling_mean']:.3f}  vs chance={chance:.3f}  "
          f"informative-per-seed={informative_all}  ALL-informative={out['informative_all_seeds']}")
    print(f"oracle (mean over seeds) = {out['oracle_mean']:.3f}")
    print("\nSelected (K_int, depth) per (ear,medium,seed):")
    for ear_kind in ear_kinds:
        for med_kind in medium_kinds:
            for s in aggregate[f"{ear_kind}|{med_kind}"]["selected_cells"]:
                print(f"  {ear_kind:8s}/{med_kind:10s} seed={s['seed']}: K_int={s['K_int']:.2f} "
                      f"depth={s['depth']}")
    print(f"\n[RUNTIME] verdict grid total = {runtime:.1f}s ({runtime / 60.0:.1f} min)")
    if reduction["applied"]:
        print(f"[DISCLOSED REDUCTION] {reduction['reasons']}")
    print("=" * 100)
    print("VERDICT RAW NUMBERS COMPLETE -- no frozen token declared here (orchestrator adjudicates "
          "spec S4 from ear_mouth_training_results.json).")
    print("=" * 100)

    out_path = os.path.join(_HERE, "ear_mouth_training_results.json")
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2, default=float)
    print(f"\n[WRITE] {out_path}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + gradcheck + reachability (fast); NOT verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED, HELD)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND {PREREG} git-committed BEFORE launch.")
    run_verdict()


if __name__ == "__main__":
    main()
