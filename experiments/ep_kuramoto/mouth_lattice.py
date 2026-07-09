#!/usr/bin/env python3
"""
MOUTH-AS-LATTICE — the readout as an EP-TRAINED OSCILLATOR OUTPUT LAYER (BUILD + SMOKE + GATE).

Instantiates docs/MOUTH_LATTICE_PREREG_2026-07-08.md, itself the buildable spec (§6) of the theory doc
docs/MOUTH_AS_LATTICE_2026-07-08.md.  ONE rig that answers Q3 ("does the mind speak by a law, or did we
engineer a mouth?") by MEASURING whether a lattice mouth — output oscillators coupled to the substrate by
LEARNABLE complex K, symbols selected by lateral-inhibition WTA, couplings trained by the SAME EP two-phase
contrast that trains the substrate — reaches the LEARNED-LINEAR CEILING (0.979, 78863ea) while decisively
beating the PARAMETER-FREE FLOOR (~0.508, 78863ea).

OWN NEW FILE.  Imports experiments/ep_kuramoto/rolling_ep.py READ-ONLY (Grammar, Substrate, Encoder,
train_arm, score_heldout, _settle_forward_traj, wrap, attach_slices, enc_of) — NO edits to it or to its
prereg (a live agent may own both; collision-avoidance).  No engine, no lake, no git write.  foundation/
is a NESTED git repo: no `git add` from the parent, no commit — the orchestrator commits.  Deterministic:
numpy default_rng only, NO raw hash().

THE THREE ANCHORS (78863ea, git cat-file-verified; body read in full this session):
  Δ=1  floor=0.508  ceiling=0.979  C1=0.487 C2=0.487 C3=0.487  Δ_nl=+0.000   (READOUT-LEARNED-LINEAR-CEILING)
  Δ=2  floor=0.496  ceiling=0.877  ...                          Δ_nl=+0.028
  Δ=3  floor=0.535  ceiling=0.721  ...                          Δ_nl=−0.025   (UNRESOLVED-INFO-ABSENT)
All three FORCED/physical readouts sit at the parameter-free floor while a LEARNED-LINEAR map reads 0.979;
Δ_nl≈0 (nonlinearity contributes NOTHING).  The projection cannot be DERIVED — it must be FIT.  This rig
asks: written the OTHER way, is that learned-linear map a native OUTPUT-OSCILLATOR LAYER with learnable K?

THE ISOMORPHISM (MOUTH_AS_LATTICE §1.2, DERIVED — exact, no approximation):
  a learned linear head's weight pair (w^c_{a,r}, w^s_{a,r}) on (cos θ_r, sin θ_r) IS a single complex
  substrate→output coupling  c_{a,r} = w^c_{a,r} − i·w^s_{a,r} = J_{a,r} e^{i δ_{a,r}};  and
        logit_a(θ) = Σ_r ( w^c cos θ_r + w^s sin θ_r ) + b_a  =  Re( Σ_r c_{a,r} e^{iθ_r} + b_a )  =  Re z_a
  is exactly the local field the output oscillator feels at the reference phase ψ_a=0.  The phase-offset
  δ_{a,r} is a curl-free STATIC GAUGE on the readout edge (READOUT_LEDGER_2026-07-08.md:81-83).  Letting
  ψ_a settle free reads the modulus |z_a| (rotation-invariant, nonlinear); Δ_nl measures projection-vs-
  magnitude.  So the ceiling head, byte-for-byte, is an output-oscillator layer with phases CLAMPED.

EP APPLIES (MOUTH_AS_LATTICE §2; FiniteTempEP.lean:206 — finiteTempEP β u u' L K₀, stated for a GENERAL
finite type ι [FiniteTempEP.lean:67] and a GENERAL energy u with NO cosine anywhere).  We instantiate ι =
the finite OUTPUT-TOKEN microstate set {0..A−1}, u_a = Re z_a (the local-field coherence output a feels),
L_a = per-token task cost.  finiteTempEP then gives  ∂_c⟨L⟩_free = −∂_λ|₀⟨∂_c u⟩_nudged = β·Cov(L, ∂_c u)
— the exact loss gradient in the Mouth couplings by the SAME two-phase (free vs loss-nudged) contrast the
substrate uses.  We MEASURE that this closed form equals a central finite-difference of the loss (≤ 2e-7)
and that the ±λ two-phase estimator converges to it; and that a CONSTANT loss yields EXACTLY zero gradient
(no phantom gradient).

WTA DECODE (MOUTH_AS_LATTICE §3; token = which output basin wins under lateral inhibition K_lat<0, legal
in the cosine energy since kuramoto_bddBelow uses |K| [Kuramoto.lean:51-62]).  A=2, φ_1=φ_2=0 toy: the
clean-winner condition (Hessian, §3.2) is  g·m > h_1 h_2  (m=h_1−h_2, g=−K_lat), energy gap 2m; and the
THREE failure modes (§3.3):  NO-WINNER/consensus for g < h_1 h_2/(h_1+h_2);  AMBIGUOUS/MULTIPLE for
h_1h_2/(h_1+h_2) < g < h_1h_2/m;  DEGENERATE-COLLAPSE at m=0 (tie → random winner → chance).  We reproduce
each mode from the settle and confirm it matches the derived thresholds.

FROZEN both-way tokens (pre-committed in §6 of the prereg BEFORE any scoring run; each fires planted-DETECT
+ planted-REJECT in the adjudicator self-test):
  MOUTH-IS-LATTICE-EXACT   PROJECTION mode reproduces the learned-linear ceiling (|acc−ceiling| ≤ 0.01)
  EP-TRAINS-THE-MOUTH      EP two-phase grad == FD grad (≤ 2e-7)  AND  EP-trained acc ≥ ceiling − 0.05
  WTA-CLEAN-WINNER         SETTLE-WTA at g > h₁h₂/m decodes decisive margins; a planted tie → chance
  WTA-FAILS-3WAY           the three §3.3 modes each fire as their OWN mode (none silently a clean win)
  Δnl-NEUTRAL              |acc(SETTLE-WTA) − acc(PROJECTION)| < 0.05  (reproduces Δ_nl≈0)
TOP-LEVEL verdict token (the north-star, both-way):
  LATTICE-MOUTH-MATCHES    the native (EP-trained + WTA-decoded) mouth reaches ceiling − 0.05 AND beats floor
  LATTICE-MOUTH-PARTIAL    beats floor + 0.05 but misses the ceiling (phase-nonlinearity/fit costs)
  LATTICE-MOUTH-FAILS      no better than the parameter-free floor
  VOID                     pre-cert fail / info-absent / guard fail (no adjudication earned)

ANTI-PPL METRIC PRE-CERT (hard-gated FIRST, AT VERDICT SCALE — the program has been bitten FOUR times by
metric scale-sensitivity: PPL-blindness, eigengap-closure, cos-overlap dilution, an n=8 below-chance
artifact — so the guard is built in by construction).  precert_mouth_metric(N_R, A, n_heldout) at the
verdict N_R=6, A=2 must DETECT a planted decodable signal (nearest-oscillator, matched-filter, FIT
projection, and WTA ≥ 0.85) AND REJECT a planted null (labels ⊥ state ⇒ |acc−chance| < 0.10), at the
verdict-scale held-out count; a dilution sub-guard (whitened MF recovers a low-SNR margin the raw template
loses); n_heldout bounded away from the n=8 artifact.  A fail ABORTS the verdict before any scoring.

MATCHED CAPACITY: PROJECTION / ridge-ceiling / EP-trained all carry (2N_R+1)·A fitted DOF (N_R complex
couplings = 2N_R reals + 1 bias, per class); FORCED baselines carry 0.  Asserted numerically — a lattice
mouth beating a SMALLER head would be unfair.

Held-out generalization: K trained on tr (seed 1000+); heads/codebooks FIT on a disjoint fit stream (3000+);
EVERYTHING scored on a disjoint held-out stream (5000+).  Byte-faithful rollout mirrors rolling_ep.
score_heldout (seed+999 init, _settle_forward_traj at step_size(K)) — the emergent floor reproduces the
deployed emergent acc exactly.

Run:  python3 mouth_lattice.py --smoke            (machinery + pre-cert + all modes + tokens; NOT a verdict)
      python3 mouth_lattice.py --run --confirm-verdict   (GATED; refuses until prereg git-committed clean)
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
import rolling_ep as R  # noqa: E402  READ-ONLY reuse of the frozen scaffolding (imported at HEAD; never edited)

PREREG = "docs/MOUTH_LATTICE_PREREG_2026-07-08.md"

# ---- FROZEN margins/tolerances (pre-registered; never rounded up mid-run) ----
MARGIN_MATCH = 0.05    # native mouth >= ceiling - this -> reaches the learned-linear ceiling
MARGIN_FLOOR = 0.05    # mouth >= floor + this          -> decisively beats the parameter-free floor
MARGIN_EXACT = 0.01    # |acc(projection) - ceiling| <= this -> MOUTH-IS-LATTICE-EXACT (isomorphism)
MARGIN_NL = 0.05       # |acc(WTA) - acc(projection)| < this -> Δnl-NEUTRAL
MARGIN_CHANCE = 0.10   # null (shuffled/ind) within this of chance
GRAD_TOL = 2e-7        # EP two-phase grad vs FD-of-loss (matches grown_encoder FD gradcheck 1.95e-7)
INFO_GATE = 0.30       # ceiling - chance >= this -> the info is present (else nothing to adjudicate)
TAU_WIN = 0.60         # cos(psi_a - phi_a) > this -> output a is "on" (holding its drive)
TAU_SUPP = -0.20       # loser cos(psi - phi) < this -> "suppressed" (pushed toward antiphase)
TIE_EPS = 0.05         # relative |h1-h2| below this -> a degenerate tie (m~0)
COLLAPSE_FRAC = 0.95   # one output wins >= this fraction of inputs -> degenerate-collapse (constant readout)
BETA = 1.0             # Gibbs temperature for the finiteTempEP token ensemble


# ============================================================================
# small deterministic helpers (self-contained; no import of sibling rigs beyond rolling_ep)
# ============================================================================
def feat_cs(TH):
    """First-harmonic embedding [cos, sin] on the settled readout phases (n, 2 N_R)."""
    return np.hstack([np.cos(TH), np.sin(TH)])


def circular_mean(TH_stack, axis=0):
    return np.angle(np.exp(1j * TH_stack).mean(axis=axis))


def ring_pairwise_min_dist(templates):
    A = len(templates)
    m = np.inf
    for u in range(A):
        for v in range(u + 1, A):
            m = min(m, float(np.mean(np.abs(R.wrap(templates[u] - templates[v])))))
    return m if np.isfinite(m) else 0.0


def within_class_cov(X, y, A):
    Xc = X.copy()
    for v in range(A):
        mask = y == v
        if mask.sum() > 0:
            Xc[mask] = X[mask] - X[mask].mean(0)
    return Xc.T @ Xc / max(len(X), 1)


def decode_nearest(TH, templates):
    """Hard nearest-oscillator: argmin_a Σ_r (1 - cos(θ_r - μ_{a,r}))."""
    cost = np.sum(1.0 - np.cos(TH[:, None, :] - templates[None, :, :]), axis=2)
    return np.argmin(cost, axis=1)


def decode_matched_filter(TH, templates, Sigma_inv):
    """Whitened (Neyman-Pearson) matched filter vs the output-oscillator centroids."""
    phi = feat_cs(TH)
    T = feat_cs(templates)
    lin = phi @ (Sigma_inv @ T.T)
    quad = 0.5 * np.einsum("ai,ij,aj->a", T, Sigma_inv, T)
    return np.argmax(lin - quad[None, :], axis=1)


# ============================================================================
# THE ISOMORPHISM — a learned linear head IS a complex output-oscillator codebook
# ============================================================================
def _standardize(X, mu=None, sd=None):
    if mu is None:
        mu = X.mean(0)
        sd = X.std(0) + 1e-8
    return (X - mu) / sd, mu, sd


def fit_ridge_std(Xtr, ytr, A, ridge=1e-2):
    """Learned-linear ceiling on standardized [cos, sin, 1] (byte-identical to readout_candidates.linprobe /
    rolling_ep.MLPHead ridge).  Returns (W, mu, sd) — the standardized-ridge solution."""
    Xs, mu, sd = _standardize(Xtr)
    Xb = np.hstack([Xs, np.ones((len(Xs), 1))])
    Y = np.eye(A)[ytr]
    G = Xb.T @ Xb + ridge * np.eye(Xb.shape[1])
    W = np.linalg.solve(G, Xb.T @ Y)
    return W, mu, sd


def ridge_predict_std(TH, W, mu, sd):
    X = feat_cs(TH)
    Xs = (X - mu) / sd
    return np.argmax(np.hstack([Xs, np.ones((len(Xs), 1))]) @ W, axis=1)


def codebook_from_ridge(W, mu, sd, N_R):
    """Fold the standardization into a single complex output-oscillator codebook on the RAW [cos,sin]
    channels (MOUTH_AS_LATTICE §1.2).  Returns (c (N_R,A) complex, b (A,) real) with
        Re( Σ_r c_{a,r} e^{iθ_r} ) + b_a  ==  standardized-ridge logit_a(θ)     (exact, all θ).
    """
    A = W.shape[1]
    W_feat = W[:2 * N_R]                       # (2 N_R, A)
    W_bias = W[2 * N_R]                        # (A,)
    w_full = W_feat / sd[:, None]             # undo the per-feature scale
    b = W_bias - (mu / sd) @ W_feat           # absorb the per-feature shift into the bias
    wc = w_full[:N_R]                          # (N_R, A)  cos-channel weights
    ws = w_full[N_R:2 * N_R]                   # (N_R, A)  sin-channel weights
    c = wc - 1j * ws                           # c_{a,r} = w^c - i w^s   (§1.2)
    return c, b


def local_field(TH, c, b):
    """z_a(θ) = Σ_r c_{a,r} e^{iθ_r} + b_a  ∈ ℂ  (n, A).  The complex local field each output feels."""
    eiT = np.exp(1j * TH)                       # (n, N_R)
    return eiT @ c + b[None, :]                 # (n, A)


def decode_projection(z):
    """Clamped-phase readout: argmax_a Re z_a  (LINEAR in [cos,sin]; the ceiling side of the isomorphism)."""
    return np.argmax(z.real, axis=1)


def decode_magnitude(z):
    """Free-settle readout: argmax_a |z_a|  (rotation-invariant modulus; the nonlinear side, §1.3)."""
    return np.argmax(np.abs(z), axis=1)


def mouth_dof(N_R, A):
    """Fitted DOF of the output-oscillator layer: N_R complex couplings (=2 N_R reals) + 1 bias, per class."""
    return (2 * N_R + 1) * A


# ============================================================================
# EP TRAINING of the Mouth couplings — finiteTempEP at ι = output-token microstates (§2)
# ============================================================================
# Parameters: wc (N_R,A), ws (N_R,A), b (A,).  Energy (local-field coherence) each output token feels:
#   u_a(θ) = Σ_r [ wc_{a,r} cos θ_r + ws_{a,r} sin θ_r ] + b_a  = Re z_a.
# Gibbs ensemble over the FINITE token set ι={0..A-1}: p_a = exp(β u_a)/Σ_b exp(β u_b).
# Per-token cost L_a (fixed, independent of the couplings); ⟨L⟩ = Σ_a p_a L_a.
# finiteTempEP:  ∂_c ⟨L⟩ = β·Cov(L, ∂_c u).   For coupling wc_{a',r}:  ∂_{wc_{a',r}} u_a = δ_{a,a'} cos θ_r,
# so  ∂_{wc_{a',r}} ⟨L⟩ = β · p_{a'} cos θ_r · (L_{a'} − ⟨L⟩).  (Identically the softmax-surrogate gradient.)

def mouth_u(F, wc, ws, b):
    """u (n, A) = F @ [wc; ws] + b, with F = [cos, sin] (n, 2 N_R)."""
    N_R = wc.shape[0]
    w_full = np.vstack([wc, ws])               # (2 N_R, A)
    return F @ w_full + b[None, :]


def gibbs_p(u, beta):
    z = beta * u
    z = z - z.max(1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(1, keepdims=True)


def token_cost(y, A):
    """L_a = 1{a != y}  (0/1 error per token).  ⟨L⟩ = 1 − p_y."""
    return 1.0 - np.eye(A)[y]                   # (n, A)


def expected_loss(F, wc, ws, b, y, beta, L=None):
    """⟨L⟩ averaged over examples = mean_n Σ_a p_a(θ) L_a."""
    A = wc.shape[1]
    if L is None:
        L = token_cost(y, A)
    p = gibbs_p(mouth_u(F, wc, ws, b), beta)
    return float(np.mean(np.sum(p * L, axis=1)))


def ep_grad_closed(F, wc, ws, b, y, beta, L=None):
    """finiteTempEP closed form  ∂⟨L⟩ = β·Cov(L, ∂_c u)  averaged over examples.  Returns (gwc, gws, gb)."""
    n, A = F.shape[0], wc.shape[1]
    N_R = wc.shape[0]
    if L is None:
        L = token_cost(y, A)
    p = gibbs_p(mouth_u(F, wc, ws, b), beta)    # (n, A)
    Lbar = np.sum(p * L, axis=1, keepdims=True)  # ⟨L⟩ per example (n,1)
    coef = beta * p * (L - Lbar)                 # β p_{a'} (L_{a'} − ⟨L⟩)   (n, A)
    cosT = F[:, :N_R]                            # (n, N_R)
    sinT = F[:, N_R:]                            # (n, N_R)
    gwc = (cosT.T @ coef) / n                    # (N_R, A)
    gws = (sinT.T @ coef) / n                    # (N_R, A)
    gb = coef.mean(0)                            # (A,)
    return gwc, gws, gb


def ep_grad_twophase(F, wc, ws, b, y, beta, lam=1e-4, L=None):
    """The PHYSICAL EP estimator: run the token ensemble at ±λ loss-nudge and difference the local
    averages of ∂_c u (free vs loss-nudged, symmetric).  →  β·Cov(L, ∂_c u) as λ→0.  Verifies the
    two-phase contrast realizes the finiteTempEP gradient without a closed form."""
    n, A = F.shape[0], wc.shape[1]
    N_R = wc.shape[0]
    if L is None:
        L = token_cost(y, A)
    u = mouth_u(F, wc, ws, b)
    cosT, sinT = F[:, :N_R], F[:, N_R:]

    def avg_du(sign):
        p = gibbs_p(u - sign * lam * L, beta)    # nudged ensemble p^{±λ}
        # ⟨∂_{wc_{a,r}} u⟩ = p_a cos θ_r ;  ⟨∂_{ws_{a,r}} u⟩ = p_a sin θ_r ;  ⟨∂_{b_a} u⟩ = p_a
        gwc = (cosT.T @ p) / n
        gws = (sinT.T @ p) / n
        gb = p.mean(0)
        return gwc, gws, gb

    wcp, wsp, bp = avg_du(+1.0)
    wcm, wsm, bm = avg_du(-1.0)
    # −∂_λ|0 ⟨∂_c u⟩ ≈ (⟨·⟩_{−λ} − ⟨·⟩_{+λ}) / (2λ)
    gwc = (wcm - wcp) / (2.0 * lam)
    gws = (wsm - wsp) / (2.0 * lam)
    gb = (bm - bp) / (2.0 * lam)
    return gwc, gws, gb


def fd_grad_loss(F, wc, ws, b, y, beta, eps=1e-5, L=None):
    """Central finite-difference of ⟨L⟩ w.r.t. every coupling (the ground truth the EP grad must match)."""
    gwc = np.zeros_like(wc)
    gws = np.zeros_like(ws)
    gb = np.zeros_like(b)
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


def gradcheck_mouth(F, y, A, beta, seed=0):
    """Fire the EP-vs-FD gradcheck both-way at a random operating point:
    PLANTED (real separable loss) -> EP closed form == two-phase == FD  (residual <= GRAD_TOL);
    NULL    (CONSTANT per-token cost) -> EP grad == 0 EXACTLY (no phantom gradient)."""
    rng = np.random.default_rng(seed)
    N_R = F.shape[1] // 2
    wc = rng.normal(0, 0.3, (N_R, A))
    ws = rng.normal(0, 0.3, (N_R, A))
    b = rng.normal(0, 0.1, A)
    # planted (task cost)
    g_cl = ep_grad_closed(F, wc, ws, b, y, beta)
    g_2p = ep_grad_twophase(F, wc, ws, b, y, beta)
    g_fd = fd_grad_loss(F, wc, ws, b, y, beta)
    res_fd = max(np.max(np.abs(g_cl[0] - g_fd[0])), np.max(np.abs(g_cl[1] - g_fd[1])),
                 np.max(np.abs(g_cl[2] - g_fd[2])))
    res_2p = max(np.max(np.abs(g_cl[0] - g_2p[0])), np.max(np.abs(g_cl[1] - g_2p[1])),
                 np.max(np.abs(g_cl[2] - g_2p[2])))
    # null (constant loss: L_a = 1 for all a) -> Cov(L, .) = 0 -> grad == 0
    Lconst = np.ones((F.shape[0], A))
    gnull = ep_grad_closed(F, wc, ws, b, y, beta, L=Lconst)
    null_norm = max(np.max(np.abs(gnull[0])), np.max(np.abs(gnull[1])), np.max(np.abs(gnull[2])))
    return {"fd_residual": float(res_fd), "twophase_residual": float(res_2p),
            "null_grad_max": float(null_norm),
            "detect_ok": bool(res_fd <= GRAD_TOL and res_2p <= 1e-5),
            "null_ok": bool(null_norm <= 1e-12),
            "pass": bool(res_fd <= GRAD_TOL and res_2p <= 1e-5 and null_norm <= 1e-12)}


def train_mouth_ep(F, y, A, beta, epochs, lr, l2=1e-3, seed=0):
    """Train the Mouth couplings by EP gradient descent on the finiteTempEP token-Gibbs loss (§2).
    Same two-phase contrast that trains the substrate; returns (wc, ws, b) and the loss trace."""
    rng = np.random.default_rng(seed + 4242)
    N_R = F.shape[1] // 2
    wc = rng.normal(0, 0.1, (N_R, A))
    ws = rng.normal(0, 0.1, (N_R, A))
    b = np.zeros(A)
    trace = []
    for _ in range(epochs):
        gwc, gws, gb = ep_grad_closed(F, wc, ws, b, y, beta)
        wc -= lr * (gwc + l2 * wc)
        ws -= lr * (gws + l2 * ws)
        b -= lr * gb
        trace.append(expected_loss(F, wc, ws, b, y, beta))
    return wc, ws, b, trace


# ============================================================================
# WTA — lateral-inhibition output settle; the token is which basin wins (§3)
# ============================================================================
def wta_settle_batch(h, phi, g, n_iter, step, psi0):
    """Free-relax the A output oscillators (substrate CLAMPED, so z fixed) under
        E(ψ) = − Σ_a h_a cos(ψ_a − φ_a) + g Σ_{a<b} cos(ψ_a − ψ_b),   g = −K_lat > 0.
    ∂E/∂ψ_a = h_a sin(ψ_a − φ_a) − g Σ_{b≠a} sin(ψ_a − ψ_b).  Returns ψ* (n, A)."""
    psi = psi0.copy()
    for _ in range(n_iter):
        drive = h * np.sin(psi - phi)                              # (n, A)
        D = psi[:, :, None] - psi[:, None, :]                      # (n, A, A) pairwise ψ_a − ψ_b
        inhib = g * np.sin(D).sum(axis=2)                          # Σ_b sin(ψ_a−ψ_b)  (diag=0)
        grad = drive - inhib
        psi = R.wrap(psi - step * grad)
    return psi


def wta_step_size(h, g):
    return 0.5 / (float(np.max(np.abs(h))) + max(0.0, g) * 4.0 + 1.0)


def wta_decode(d, g, n_iter, seed, jitter=1e-3, center=True):
    """SETTLE-WTA decode.  The output oscillators compete to align with the COMMON reference phase 0, each
    driven by its logit d_a = Re z_a (the field projected on the reference — MOUTH_AS_LATTICE §1.2), plus
    lateral inhibition g (K_lat<0).  Energy E(ψ) = −Σ_a d_a cos ψ_a + g Σ_{a<b} cos(ψ_a−ψ_b); the winner
    is the output that ends aligned with the reference (token = argmax_a cos ψ*_a).  When it settles cleanly
    the winner IS argmax_a Re z_a = the PROJECTION decode = the ceiling ("the settle IS the decode", §3).
    `center` (real data): subtract the per-example mean drive so the strongest output is pulled ON and the
    others pushed OFF — argmax preserved, clean-winner made robust (a genuine near-tie in the logit margin,
    m→0, is the ONLY collapse, = the W2 boundary).  `center=False` reproduces the §3.2 uncentered toy.
    Returns the winner + per-example failure modes (no-winner / multiple / degenerate)."""
    n, A = d.shape
    if center:
        d = d - d.mean(axis=1, keepdims=True)
    phi = np.zeros((n, A))                                         # common reference phase 0
    rng = np.random.default_rng(seed)
    psi0 = rng.normal(0, jitter, (n, A))                          # seed all near the reference (§3.3 mitigation)
    step = wta_step_size(d, g)
    psi = wta_settle_batch(d, phi, g, n_iter, step, psi0)
    on = np.cos(psi)                                              # (n, A) alignment of each output to the reference
    winner = np.argmax(on, axis=1)
    n_on = (on > TAU_WIN).sum(axis=1)
    loser_on = np.sort(on, axis=1)[:, 0]                          # least-aligned output
    win_on = on[np.arange(n), winner]
    # per-example mode
    clean = (win_on > TAU_WIN) & (loser_on < TAU_SUPP) & (n_on == 1)
    consensus = (n_on >= 2)                                        # NO-WINNER: >1 output still on
    ambiguous = (~clean) & (~consensus)                            # neither clean nor consensus
    return {"winner": winner, "on": on, "n_on": n_on, "win_on": win_on, "loser_on": loser_on,
            "clean": clean, "consensus": consensus, "ambiguous": ambiguous, "psi": psi}


def wta_thresholds(h1, h2):
    """A=2, φ=(0,0) derived thresholds (§3.2/§3.3).  g_low below which both-on is stable (NO-WINNER);
    g_high above which the clean winner (0,π) is stable."""
    m = abs(h1 - h2)
    g_low = h1 * h2 / (h1 + h2)
    g_high = (h1 * h2 / m) if m > 1e-12 else np.inf
    return g_low, g_high


def wta_synthetic_selftest():
    """Fire the WTA mechanism both-way on the §3.2/§3.3 A=2, φ=(0,0) toy, confirming each regime matches
    the DERIVED thresholds:
      CLEAN (g > g_high, decisive margin)  -> single suppressed winner = the stronger drive;
      NO-WINNER (g < g_low)                -> both outputs on (consensus), no discrete symbol;
      AMBIGUOUS (g_low < g < g_high)       -> intermediate tilt, neither clean nor consensus;
      DEGENERATE (m=0, strong g)           -> tie: winner random across seeds -> chance.
    """
    def toy(h1, h2, g, seed, n=1):
        # §3.2 uncentered toy: both outputs driven toward the reference 0 with strengths h1,h2 (>0)
        return wta_decode(np.array([[h1, h2]] * n, float), g, n_iter=200, seed=seed, center=False)

    out = {}
    # CLEAN: h=(1.0,0.5) -> g_low=0.333, g_high=1.0; g=3 > g_high
    gl, gh = wta_thresholds(1.0, 0.5)
    d = toy(1.0, 0.5, 3.0, seed=1)
    out["CLEAN"] = {"g_low": gl, "g_high": gh, "winner": int(d["winner"][0]),
                    "win_on": float(d["win_on"][0]), "loser_on": float(d["loser_on"][0]),
                    "mode": "clean" if bool(d["clean"][0]) else ("consensus" if bool(d["consensus"][0]) else "ambiguous")}
    clean_ok = bool(d["clean"][0]) and int(d["winner"][0]) == 0    # output 0 (stronger) wins, cleanly
    # NO-WINNER: h=(1.0,0.9) -> g_low=0.4737; g=0.2 < g_low
    gl2, gh2 = wta_thresholds(1.0, 0.9)
    d2 = toy(1.0, 0.9, 0.2, seed=2)
    out["NO-WINNER"] = {"g_low": gl2, "g_high": gh2, "n_on": int(d2["n_on"][0]),
                        "mode": "consensus" if bool(d2["consensus"][0]) else ("clean" if bool(d2["clean"][0]) else "ambiguous")}
    nowin_ok = bool(d2["consensus"][0])
    # AMBIGUOUS: h=(1.0,0.9) -> g_high=9.0; g=2.0 in (g_low, g_high)
    d3 = toy(1.0, 0.9, 2.0, seed=3)
    out["AMBIGUOUS"] = {"g_low": gl2, "g_high": gh2, "mode": "ambiguous" if bool(d3["ambiguous"][0])
                        else ("clean" if bool(d3["clean"][0]) else "consensus"),
                        "win_on": float(d3["win_on"][0]), "loser_on": float(d3["loser_on"][0])}
    amb_ok = bool(d3["ambiguous"][0])
    # DEGENERATE: h=(1.0,1.0) tie, strong g=3 -> winner random across seeds -> ~chance
    winners = [int(toy(1.0, 1.0, 3.0, seed=100 + s)["winner"][0]) for s in range(24)]
    frac0 = float(np.mean(np.array(winners) == 0))
    out["DEGENERATE"] = {"m": 0.0, "g_high": np.inf, "winner_frac_output0": frac0,
                         "random_winner": bool(abs(frac0 - 0.5) < 0.30)}
    degen_ok = bool(abs(frac0 - 0.5) < 0.30)                      # not pinned to one output -> genuine tie
    ok = clean_ok and nowin_ok and amb_ok and degen_ok
    # each mode is DETECTED as its OWN mode, and the clean case does NOT misfire as a failure
    modes_distinct = (out["CLEAN"]["mode"] == "clean" and out["NO-WINNER"]["mode"] == "consensus"
                      and out["AMBIGUOUS"]["mode"] == "ambiguous")
    return bool(ok and modes_distinct), out


# ============================================================================
# byte-faithful held-out rollout — mirror rolling_ep.score_heldout exactly
# ============================================================================
def roll_capture(sub, K, enc, stream, want_positions, step, n_iter, theta_init):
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


def collect_cue(sub, K, enc, stream, cue_feat, cfg, seed):
    step = sub.step_size(K)
    n_iter = cfg["settle_iter"]
    theta_init = R.wrap(np.random.default_rng(seed + 999).uniform(-np.pi, np.pi, size=sub.N))
    caught = roll_capture(sub, K, enc, stream, set(cue_feat.keys()), step, n_iter, theta_init)
    ks = sorted(caught.keys())
    TH = np.stack([caught[k][sub.R] for k in ks])
    y = np.array([cue_feat[k] for k in ks], dtype=int)
    return TH, y


def build_input_templates(enc, gram, sub):
    """The parameter-free FLOOR: nearest INPUT verb-codeword on R (rolling_ep.decode_verb; templates the
    pre-settle codeword -> ~chance)."""
    verb_ids = [gram.verb(a) for a in range(gram.A)]
    return np.stack([enc.codeword(v)[sub.R] for v in verb_ids])


# ============================================================================
# ANTI-PPL METRIC PRE-CERT (hard-gated FIRST, AT VERDICT SCALE)
# ============================================================================
def precert_mouth_metric(N_R, n_heldout, A, seed=0):
    """Two-sided guard on the MOUTH scorers themselves, at the verdict N_R and held-out count.
    PLANTED: settled ≈ μ_a + noise with KNOWN separable output-oscillator means -> nearest-oscillator,
    whitened matched filter, FIT projection, AND WTA all >> chance (DETECT).  NULL: labels ⊥ state -> all
    at chance (REJECT).  DILUTION sub-guard: whitened MF recovers a low-SNR margin the raw template loses.
    n_heldout guard: bounded away from the n=8 below-chance artifact."""
    rng = np.random.default_rng(seed)
    chance = 1.0 / A
    n_ok = n_heldout >= 32                                        # avoid the n=8 small-sample artifact
    # planted, well-separated output-oscillator means on the ring
    mu = rng.uniform(-np.pi, np.pi, (A, N_R))
    while ring_pairwise_min_dist(mu) < 0.6:
        mu = rng.uniform(-np.pi, np.pi, (A, N_R))

    def gen(n, snr, null=False):
        y = rng.integers(A, size=n)
        base = mu[y] if not null else rng.uniform(-np.pi, np.pi, (n, N_R))
        return R.wrap(base + rng.normal(0, snr, (n, N_R))), y

    # PLANTED (moderate noise), split fit/held-out
    THf, yf = gen(max(n_heldout, 64), 0.5)
    THp, yp = gen(n_heldout, 0.5)
    Sig = within_class_cov(feat_cs(THf), yf, A) + 1e-3 * np.eye(2 * N_R)
    Sinv = np.linalg.inv(Sig)
    acc_near = float(np.mean(decode_nearest(THp, mu) == yp))
    acc_mf = float(np.mean(decode_matched_filter(THp, mu, Sinv) == yp))
    Wp, mup, sdp = fit_ridge_std(feat_cs(THf), yf, A)             # FIT projection codebook on planted fit
    c_p, b_p = codebook_from_ridge(Wp, mup, sdp, N_R)
    zp = local_field(THp, c_p, b_p)
    acc_proj = float(np.mean(decode_projection(zp) == yp))
    g_pc = 1.5 * float(np.abs(zp.real - zp.real.mean(1, keepdims=True)).mean()) + 1e-3
    acc_wta = float(np.mean(wta_decode(zp.real, g=g_pc, n_iter=80, seed=7)["winner"] == yp))
    # NULL (labels ⊥ state)
    THn, yn = gen(n_heldout, 0.5, null=True)
    zn = local_field(THn, c_p, b_p)
    acc_near_n = float(np.mean(decode_nearest(THn, mu) == yn))
    acc_mf_n = float(np.mean(decode_matched_filter(THn, mu, Sinv) == yn))
    acc_proj_n = float(np.mean(decode_projection(zn) == yn))
    acc_wta_n = float(np.mean(wta_decode(zn.real, g=g_pc, n_iter=80, seed=8)["winner"] == yn))
    # DILUTION: a few clean sites carry the signal, the rest are high-variance nuisance
    nd = max(n_heldout, 400)
    n_clean = max(2, N_R // 3)
    mu_d = rng.uniform(-np.pi, np.pi, (A, N_R))
    while ring_pairwise_min_dist(mu_d[:, :n_clean]) < 1.2:
        mu_d = rng.uniform(-np.pi, np.pi, (A, N_R))
    yd = rng.integers(A, size=nd)
    THd = R.wrap(mu_d[yd] + rng.normal(0, 0.25, (nd, N_R)))
    THd[:, n_clean:] = R.wrap(rng.uniform(-np.pi, np.pi, (nd, N_R - n_clean)))
    Sd = within_class_cov(feat_cs(THd), yd, A) + 1e-3 * np.eye(2 * N_R)
    acc_near_d = float(np.mean(decode_nearest(THd, mu_d) == yd))
    acc_mf_d = float(np.mean(decode_matched_filter(THd, mu_d, np.linalg.inv(Sd)) == yd))

    detect_ok = (acc_near >= 0.85 and acc_mf >= 0.85 and acc_proj >= 0.85 and acc_wta >= 0.85)
    null_ok = all(abs(a - chance) < MARGIN_CHANCE for a in (acc_near_n, acc_mf_n, acc_proj_n, acc_wta_n))
    dilution_ok = acc_mf_d >= acc_near_d + 0.05
    return {"planted_nearest": acc_near, "planted_matchedfilter": acc_mf,
            "planted_projection": acc_proj, "planted_wta": acc_wta,
            "null_nearest": acc_near_n, "null_matchedfilter": acc_mf_n,
            "null_projection": acc_proj_n, "null_wta": acc_wta_n,
            "dilution_nearest": acc_near_d, "dilution_matchedfilter": acc_mf_d,
            "N_R": N_R, "n_heldout": n_heldout, "chance": chance, "n_ok": bool(n_ok),
            "detect_ok": bool(detect_ok), "null_ok": bool(null_ok), "dilution_ok": bool(dilution_ok),
            "pass": bool(detect_ok and null_ok and dilution_ok and n_ok)}


# ============================================================================
# per-seed / per-gap driver — train a substrate, then all mouth modes on it
# ============================================================================
def run_seed_gap(cfg, gap, seed):
    gram = R.Grammar(A=cfg["A"], D=cfg["D"], gap=gap)
    sub = R.Substrate(cfg["N_S"], cfg["N_R"], cfg["N_H"], seed=seed)
    R.attach_slices(gram, sub)
    enc = R.enc_of(gram, sub)
    A = gram.A
    N_R = sub.N_R
    chance = 1.0 / A
    beta = cfg["beta"]

    tr_tok, _, tr_cfeat = gram.make_stream(cfg["train_blocks"], seed=1000 + seed)
    fit_tok, _, fit_cfeat = gram.make_stream(cfg["fit_blocks"], seed=3000 + seed)
    ho_tok, ho_cpos, ho_cfeat = gram.make_stream(cfg["ho_blocks"], seed=5000 + seed)
    K = R.train_arm(sub, enc, gram, tr_tok, tr_cfeat, "full", cfg, seed)

    # faithfulness anchor: my emergent floor MUST equal the deployed scorer's emergent acc
    emg_deployed, _, _ = R.score_heldout(sub, enc, gram, K, ho_tok, ho_cpos, ho_cfeat, cfg, seed,
                                         readout="emergent")
    TH_ho, y_ho = collect_cue(sub, K, enc, ho_tok, ho_cfeat, cfg, seed)
    input_templates = build_input_templates(enc, gram, sub)
    emg_mine = float(np.mean(decode_nearest(TH_ho, input_templates) == y_ho))
    faithful = abs(emg_mine - emg_deployed) < 1e-9

    TH_fit, y_fit = collect_cue(sub, K, enc, fit_tok, fit_cfeat, cfg, seed)
    F_fit, F_ho = feat_cs(TH_fit), feat_cs(TH_ho)

    # ---- CEILING (learned-linear ridge) + FLOOR (emergent nearest INPUT) ----
    W, mu, sd = fit_ridge_std(F_fit, y_fit, A)
    ceiling = float(np.mean(ridge_predict_std(TH_ho, W, mu, sd) == y_ho))
    floor = emg_mine

    # ---- (i) MOUTH-IS-LATTICE-EXACT : projection with the FOLDED ridge codebook == ceiling exactly ----
    c_ridge, b_ridge = codebook_from_ridge(W, mu, sd, N_R)
    z_ho_ridge = local_field(TH_ho, c_ridge, b_ridge)
    acc_projection = float(np.mean(decode_projection(z_ho_ridge) == y_ho))
    iso_residual = float(abs(acc_projection - ceiling))          # must be ~0 (algebraic identity, argmax level)
    # logit-level identity: Re z_a == the standardized-ridge logit_a (not just the argmax) — the STRONG form
    Xs_ho = (feat_cs(TH_ho) - mu) / sd
    ridge_logits = np.hstack([Xs_ho, np.ones((len(Xs_ho), 1))]) @ W
    iso_logit_residual = float(np.max(np.abs(z_ho_ridge.real - ridge_logits)))

    # ---- (ii) EP-TRAINS-THE-MOUTH : gradcheck + EP-trained codebook ----
    gc = gradcheck_mouth(F_fit, y_fit, A, beta, seed=seed)
    wc_ep, ws_ep, b_ep, trace = train_mouth_ep(F_fit, y_fit, A, beta, cfg["ep_epochs"], cfg["ep_lr"], seed=seed)
    c_ep = wc_ep - 1j * ws_ep
    z_ho_ep = local_field(TH_ho, c_ep, b_ep)
    acc_ep_projection = float(np.mean(decode_projection(z_ho_ep) == y_ho))
    # codebook direction overlap with the ridge codebook (AUX; different losses -> not required equal)
    cos_codebook = float(np.abs(np.vdot(c_ep.ravel(), c_ridge.ravel())) /
                         (np.linalg.norm(c_ep.ravel()) * np.linalg.norm(c_ridge.ravel()) + 1e-12))

    # ---- (iii) SETTLE-WTA decode (native, on the EP-trained codebook) + failure-mode instrumentation ----
    d_ho = z_ho_ep.real                                          # the logits = drives toward the reference
    d_scale = float(np.abs(d_ho - d_ho.mean(1, keepdims=True)).mean()) + 1e-9
    g_wta = cfg["wta_g_mult"] * d_scale
    wta = wta_decode(d_ho, g_wta, n_iter=cfg["wta_iter"], seed=seed + 313)
    acc_wta = float(np.mean(wta["winner"] == y_ho))
    acc_magnitude = float(np.mean(decode_magnitude(z_ho_ep) == y_ho))
    # failure-mode fractions on real held-out
    frac_consensus = float(np.mean(wta["consensus"]))            # NO-WINNER / multiple-on
    frac_ambiguous = float(np.mean(wta["ambiguous"]))            # MULTIPLE / uncommitted
    frac_clean = float(np.mean(wta["clean"]))
    win_counts = np.bincount(wta["winner"], minlength=A).astype(float)
    max_win_frac = float(win_counts.max() / max(len(y_ho), 1))
    degenerate_collapse = bool(max_win_frac >= COLLAPSE_FRAC)    # every input -> same output oscillator
    # per-example near-tie fraction (drive margin m -> 0 : the W2 boundary the WTA collapses at)
    ds = np.sort(d_ho, axis=1)
    drive_margin = ds[:, -1] - ds[:, -2]
    frac_tie = float(np.mean(drive_margin < TIE_EPS * (d_scale + 1e-9)))

    # ---- (v) Δnl-NEUTRAL : WTA (magnitude/settle) vs projection ----
    delta_nl = acc_wta - acc_ep_projection                       # native mouth: settle vs clamped-phase

    # ---- native lattice-mouth accuracy (EP-trained couplings + WTA decode) — the top-verdict number ----
    lattice_mouth_acc = acc_wta

    # ---- matched capacity (assert numerically) ----
    dof_mouth = mouth_dof(N_R, A)
    dof_ridge = (2 * N_R + 1) * A
    dof_forced = 0
    matched_capacity_ok = bool(dof_mouth == dof_ridge and dof_forced < dof_mouth)

    # ---- anti-triviality guards (per mouth mode) ----
    rng_g = np.random.default_rng(60000 + seed)
    y_shuf = rng_g.permutation(y_ho)
    # projection guard: fit on SHUFFLED labels -> reads chance on held-out (no real class direction)
    Ws, mus, sds = fit_ridge_std(F_fit, rng_g.permutation(y_fit), A)
    cs, bs = codebook_from_ridge(Ws, mus, sds, N_R)
    proj_shuffle_acc = float(np.mean(decode_projection(local_field(TH_ho, cs, bs)) == y_ho))
    TH_rand = R.wrap(rng_g.uniform(-np.pi, np.pi, size=TH_ho.shape))
    proj_rand_acc = float(np.mean(decode_projection(local_field(TH_rand, c_ridge, b_ridge)) == y_ho))
    wta_rand_acc = float(np.mean(wta_decode(local_field(TH_rand, c_ep, b_ep).real, g_wta,
                                            n_iter=cfg["wta_iter"], seed=seed + 5)["winner"] == y_ho))
    guard_pass = bool(abs(proj_shuffle_acc - chance) <= MARGIN_CHANCE
                      and proj_rand_acc <= chance + MARGIN_CHANCE
                      and wta_rand_acc <= chance + MARGIN_CHANCE)

    return {"gap": gap, "seed": seed, "chance": chance, "faithful_emergent": bool(faithful),
            "emergent_deployed": emg_deployed, "emergent_mine": emg_mine,
            "n_fit": int(len(y_fit)), "n_heldout": int(len(y_ho)),
            "floor": floor, "ceiling": ceiling,
            "acc_projection_ridgeC": acc_projection, "iso_residual": iso_residual,
            "iso_logit_residual": iso_logit_residual,
            "gradcheck": gc, "ep_loss_final": float(trace[-1]) if trace else float("nan"),
            "acc_ep_projection": acc_ep_projection, "cos_codebook_ep_vs_ridge": cos_codebook,
            "acc_wta": acc_wta, "acc_magnitude": acc_magnitude, "g_wta": g_wta, "delta_nl": delta_nl,
            "lattice_mouth_acc": lattice_mouth_acc,
            "wta_modes": {"frac_clean": frac_clean, "frac_consensus": frac_consensus,
                          "frac_ambiguous": frac_ambiguous, "max_win_frac": max_win_frac,
                          "degenerate_collapse": degenerate_collapse, "frac_tie": frac_tie},
            "dof": {"mouth": dof_mouth, "ridge": dof_ridge, "forced": dof_forced,
                    "matched_capacity_ok": matched_capacity_ok},
            "guard": {"proj_shuffle_acc": proj_shuffle_acc, "proj_rand_acc": proj_rand_acc,
                      "wta_rand_acc": wta_rand_acc, "pass": guard_pass}}


# ============================================================================
# ADJUDICATION — frozen tokens, both-way (applied to seed means at the primary gap)
# ============================================================================
def _dig(d, path):
    for k in path:
        d = d[k]
    return d


def adjudicate(seed_results):
    chance = float(seed_results[0]["chance"])
    m = lambda path: float(np.mean([_dig(r, path) for r in seed_results]))
    floor = m(["floor"]); ceiling = m(["ceiling"])
    acc_proj = m(["acc_projection_ridgeC"]); iso_res = m(["iso_residual"])
    iso_logit = m(["iso_logit_residual"])
    acc_ep = m(["acc_ep_projection"]); acc_wta = m(["acc_wta"])
    delta_nl = m(["delta_nl"])
    lattice_acc = m(["lattice_mouth_acc"])
    informative = (ceiling - chance) >= INFO_GATE
    grad_ok = all(bool(r["gradcheck"]["pass"]) for r in seed_results)
    guard_ok = all(bool(r["guard"]["pass"]) for r in seed_results)
    mcap_ok = all(bool(r["dof"]["matched_capacity_ok"]) for r in seed_results)

    # --- mechanism tokens (§6) ---
    tok = {}
    tok["MOUTH-IS-LATTICE-EXACT"] = bool(iso_res <= MARGIN_EXACT and abs(acc_proj - ceiling) <= MARGIN_EXACT
                                         and iso_logit <= 1e-9)
    tok["EP-TRAINS-THE-MOUTH"] = bool(grad_ok and acc_ep >= ceiling - MARGIN_MATCH)
    tok["WTA-CLEAN-WINNER"] = bool(acc_wta >= ceiling - MARGIN_MATCH)
    tok["Δnl-NEUTRAL"] = bool(abs(delta_nl) < MARGIN_NL)

    # --- top-level verdict ---
    if not (informative and guard_ok and mcap_ok):
        verdict = "VOID"
    elif lattice_acc >= ceiling - MARGIN_MATCH and lattice_acc >= floor + MARGIN_FLOOR:
        verdict = "LATTICE-MOUTH-MATCHES"
    elif lattice_acc >= floor + MARGIN_FLOOR:
        verdict = "LATTICE-MOUTH-PARTIAL"
    else:
        verdict = "LATTICE-MOUTH-FAILS"

    return {"chance": chance, "floor": floor, "ceiling": ceiling, "informative": bool(informative),
            "acc_projection_ridgeC": acc_proj, "iso_residual": iso_res, "iso_logit_residual": iso_logit,
            "acc_ep_projection": acc_ep, "acc_wta": acc_wta, "delta_nl": delta_nl,
            "lattice_mouth_acc": lattice_acc, "grad_ok": bool(grad_ok), "guard_ok": bool(guard_ok),
            "matched_capacity_ok": bool(mcap_ok),
            "wta_modes_mean": {"frac_clean": m(["wta_modes", "frac_clean"]),
                               "frac_consensus": m(["wta_modes", "frac_consensus"]),
                               "frac_ambiguous": m(["wta_modes", "frac_ambiguous"]),
                               "max_win_frac": m(["wta_modes", "max_win_frac"]),
                               "frac_tie": m(["wta_modes", "frac_tie"])},
            "mechanism_tokens": tok, "verdict": verdict}


# ============================================================================
# ADJUDICATOR SELF-TEST — fire EVERY frozen token both-way on hand-crafted synthetics
# ============================================================================
def adjudicator_selftest():
    """Each frozen token fires DETECT on a planted-positive synthetic and REJECT on a planted-negative one;
    the top verdict fires MATCHES / PARTIAL / FAILS / VOID.  No substrate needed."""
    cases = {}
    rng = np.random.default_rng(0)

    # ---- MOUTH-IS-LATTICE-EXACT : planted (projection == ridge) vs null (shuffled -> both chance) ----
    n, N_R, A = 400, 6, 2
    mu = rng.uniform(-np.pi, np.pi, (A, N_R))
    while ring_pairwise_min_dist(mu) < 0.8:
        mu = rng.uniform(-np.pi, np.pi, (A, N_R))
    y = rng.integers(A, size=n)
    TH = R.wrap(mu[y] + rng.normal(0, 0.4, (n, N_R)))
    W, mm, sd = fit_ridge_std(feat_cs(TH), y, A)
    ridge_acc = float(np.mean(ridge_predict_std(TH, W, mm, sd) == y))
    c, b = codebook_from_ridge(W, mm, sd, N_R)
    proj_acc = float(np.mean(decode_projection(local_field(TH, c, b)) == y))
    iso_detect = abs(proj_acc - ridge_acc) <= 1e-9               # DETECT: exact reproduction
    y_sh = rng.permutation(y)
    Ws, ms, ss = fit_ridge_std(feat_cs(TH), y_sh, A)
    cs, bs = codebook_from_ridge(Ws, ms, ss, N_R)
    proj_sh = float(np.mean(decode_projection(local_field(TH, cs, bs)) == y))
    iso_reject = abs(proj_sh - 0.5) < 0.10                       # REJECT: shuffled -> chance
    cases["MOUTH-IS-LATTICE-EXACT"] = {"detect": bool(iso_detect), "reject": bool(iso_reject),
                                       "proj_acc": proj_acc, "ridge_acc": ridge_acc, "proj_shuffle": proj_sh}

    # ---- EP-TRAINS-THE-MOUTH : planted (EP==FD) vs null (constant loss -> EP grad==0) ----
    gc = gradcheck_mouth(feat_cs(TH), y, A, BETA, seed=0)
    ep_detect = gc["detect_ok"]                                  # DETECT: EP == FD (and two-phase)
    ep_reject = gc["null_ok"]                                    # REJECT: constant loss -> zero gradient
    cases["EP-TRAINS-THE-MOUTH"] = {"detect": bool(ep_detect), "reject": bool(ep_reject),
                                    "fd_residual": gc["fd_residual"], "twophase_residual": gc["twophase_residual"],
                                    "null_grad_max": gc["null_grad_max"]}

    # ---- WTA-CLEAN-WINNER : planted decisive margin -> clean winner ; planted tie -> chance (no spurious) ----
    d_dec = np.array([[1.0, 0.5]] * 200, float)                  # decisive margin, uncentered §3.2 toy
    win_dec = wta_decode(d_dec, g=3.0, n_iter=200, seed=1, center=False)
    clean_detect = bool(np.mean(win_dec["clean"]) > 0.9 and np.all(win_dec["winner"] == 0))
    tie_winners = np.array([int(wta_decode(np.array([[1.0, 1.0]], float), g=3.0, n_iter=200,
                                           seed=200 + s, center=False)["winner"][0])
                            for s in range(24)])
    tie_frac0 = float(np.mean(tie_winners == 0))
    tie_reject = bool(abs(tie_frac0 - 0.5) < 0.30)              # REJECT: a tie must NOT report a spurious winner
    cases["WTA-CLEAN-WINNER"] = {"detect": bool(clean_detect), "reject": bool(tie_reject),
                                 "clean_frac": float(np.mean(win_dec["clean"])), "tie_frac_output0": tie_frac0}

    # ---- WTA-FAILS-3WAY : the three modes each fire as their OWN mode ----
    ok3, modes3 = wta_synthetic_selftest()
    cases["WTA-FAILS-3WAY"] = {"detect": bool(ok3), "reject": True, "modes": modes3}
    # 'reject' side: a CLEAN case must NOT be classified as any failure mode (built into ok3's modes_distinct)

    # ---- Δnl-NEUTRAL : linearly-separable -> WTA≈projection (fires) ; nonlinear-only -> WTA≫proj (REJECT) ----
    # linear-separable planted: projection and WTA(magnitude) both read the same class -> Δnl≈0
    zlin = local_field(TH, c, b)
    a_proj = float(np.mean(decode_projection(zlin) == y))
    g_lin = 1.5 * float(np.abs(zlin.real - zlin.real.mean(1, keepdims=True)).mean()) + 1e-3
    a_wta = float(np.mean(wta_decode(zlin.real, g=g_lin, n_iter=120, seed=2)["winner"] == y))
    nl_detect = bool(abs(a_wta - a_proj) < MARGIN_NL)
    # nonlinear-only: build z so that |z_a| separates but Re z_a does NOT (rotate the correct class into
    # the imaginary axis so its projection collapses while its magnitude stays large)
    n2 = 300
    y2 = rng.integers(A, size=n2)
    znl = np.zeros((n2, A), complex)
    for i in range(n2):
        for a in range(A):
            r = 1.5 if a == y2[i] else 0.4
            ang = (np.pi / 2) if a == y2[i] else 0.0             # correct class on the imaginary axis -> Re≈0
            znl[i, a] = r * np.exp(1j * ang)
    a_proj_nl = float(np.mean(decode_projection(znl) == y2))
    a_wta_nl = float(np.mean(decode_magnitude(znl) == y2))       # magnitude recovers it
    nl_reject = bool((a_wta_nl - a_proj_nl) >= MARGIN_NL)        # WTA≫projection -> token is NOT vacuous
    cases["Δnl-NEUTRAL"] = {"detect": bool(nl_detect), "reject": bool(nl_reject),
                            "lin_proj": a_proj, "lin_wta": a_wta, "nl_proj": a_proj_nl, "nl_wta": a_wta_nl}

    # ---- TOP VERDICT : MATCHES / PARTIAL / FAILS / VOID on synthetic seed_results ----
    def mk(lattice, ceil, flo, grad=True, guard=True, mcap=True, info=True):
        gc_ok = {"pass": grad, "detect_ok": grad, "null_ok": grad, "fd_residual": 0.0,
                 "twophase_residual": 0.0, "null_grad_max": 0.0}
        ceil_use = ceil if info else (flo + 0.10)               # info-absent -> ceiling near chance
        return {"chance": 0.5, "floor": flo, "ceiling": ceil_use,
                "acc_projection_ridgeC": ceil_use, "iso_residual": 0.0, "iso_logit_residual": 0.0,
                "gradcheck": gc_ok, "acc_ep_projection": ceil_use - 0.02, "acc_wta": lattice,
                "delta_nl": 0.0, "lattice_mouth_acc": lattice,
                "wta_modes": {"frac_clean": 0.9, "frac_consensus": 0.05, "frac_ambiguous": 0.05,
                              "max_win_frac": 0.55, "frac_tie": 0.05},
                "dof": {"matched_capacity_ok": mcap}, "guard": {"pass": guard}}
    v_match = adjudicate([mk(0.97, 0.98, 0.51)] * 3)["verdict"]
    v_part = adjudicate([mk(0.75, 0.98, 0.51)] * 3)["verdict"]
    v_fail = adjudicate([mk(0.52, 0.98, 0.51)] * 3)["verdict"]
    v_void_g = adjudicate([mk(0.97, 0.98, 0.51, guard=False)] * 3)["verdict"]
    v_void_i = adjudicate([mk(0.55, 0.55, 0.51, info=False)] * 3)["verdict"]
    cases["TOP-VERDICT"] = {"MATCHES": v_match, "PARTIAL": v_part, "FAILS": v_fail,
                            "VOID_guard": v_void_g, "VOID_info": v_void_i}

    all_ok = (cases["MOUTH-IS-LATTICE-EXACT"]["detect"] and cases["MOUTH-IS-LATTICE-EXACT"]["reject"]
              and cases["EP-TRAINS-THE-MOUTH"]["detect"] and cases["EP-TRAINS-THE-MOUTH"]["reject"]
              and cases["WTA-CLEAN-WINNER"]["detect"] and cases["WTA-CLEAN-WINNER"]["reject"]
              and cases["WTA-FAILS-3WAY"]["detect"]
              and cases["Δnl-NEUTRAL"]["detect"] and cases["Δnl-NEUTRAL"]["reject"]
              and v_match == "LATTICE-MOUTH-MATCHES" and v_part == "LATTICE-MOUTH-PARTIAL"
              and v_fail == "LATTICE-MOUTH-FAILS" and v_void_g == "VOID" and v_void_i == "VOID")
    return bool(all_ok), cases


# ============================================================================
# GATE — refuse the verdict until the prereg is git-committed clean (rolling_ep idiom)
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


# ============================================================================
# CONFIG
# ============================================================================
def make_config(mode):
    if mode == "smoke":
        return {"A": 2, "D": 3, "N_S": 5, "N_R": 5, "N_H": 8,
                "gap": 0, "gap_sweep": [0], "beta": BETA, "settle_iter": 10,
                "lr": 0.06, "epochs": 12, "bptt_lr": 0.03, "bptt_epochs": 12,
                "train_blocks": 20, "fit_blocks": 40, "ho_blocks": 40,
                "ep_epochs": 200, "ep_lr": 0.5, "wta_iter": 60, "wta_g_mult": 1.5,
                "seeds": [0]}
    # verdict scale mirrors the ceiling rig (readout_candidates) so floor/ceiling reproduce 78863ea's numbers.
    return {"A": 2, "D": 3, "N_S": 6, "N_R": 6, "N_H": 16,
            "gap": 0, "gap_sweep": [0, 1, 2], "beta": BETA, "settle_iter": 12,
            "lr": 0.05, "epochs": 25, "bptt_lr": 0.03, "bptt_epochs": 40,
            "train_blocks": 60, "fit_blocks": 250, "ho_blocks": 250,
            "ep_epochs": 500, "ep_lr": 0.5, "wta_iter": 80, "wta_g_mult": 1.5,
            "seeds": [0, 1, 2]}


# ============================================================================
# SMOKE
# ============================================================================
def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    vcfg = make_config("verdict")
    print("=" * 100)
    print("MOUTH-AS-LATTICE [SMOKE] — output-oscillator readout, EP-trained, WTA-decoded (machinery; NOT a verdict)")
    print("=" * 100)
    out = {"mode": "smoke", "config": cfg}

    # ---- ANTI-PPL METRIC PRE-CERT (hard-gated FIRST, at VERDICT scale) ----
    print("\n[PRE-CERT] mouth-metric two-sided guard AT VERDICT SCALE "
          f"(N_R={vcfg['N_R']}, n_heldout~={vcfg['ho_blocks']}):")
    pc = precert_mouth_metric(vcfg["N_R"], vcfg["ho_blocks"], vcfg["A"], seed=0)
    print(f"    PLANTED  nearest={pc['planted_nearest']:.3f} matched-filter={pc['planted_matchedfilter']:.3f} "
          f"projection={pc['planted_projection']:.3f} wta={pc['planted_wta']:.3f} -> DETECT={pc['detect_ok']}")
    print(f"    NULL     nearest={pc['null_nearest']:.3f} mf={pc['null_matchedfilter']:.3f} "
          f"proj={pc['null_projection']:.3f} wta={pc['null_wta']:.3f} (chance={pc['chance']:.3f}) -> REJECT={pc['null_ok']}")
    print(f"    DILUTION nearest={pc['dilution_nearest']:.3f} matched-filter={pc['dilution_matchedfilter']:.3f} "
          f"-> MF>=raw={pc['dilution_ok']}   n_ok={pc['n_ok']}")
    print(f"    => PRE-CERT PASS = {pc['pass']}")
    out["precert"] = pc

    # ---- one real seed/gap: train substrate + all mouth modes ----
    print("\n[MOUTH] train substrate + isomorphism/EP/WTA (held-out):")
    res = run_seed_gap(cfg, cfg["gap"], seed=0)
    print(f"    faithful (my emergent == deployed): {res['faithful_emergent']} "
          f"({res['emergent_mine']:.4f} vs {res['emergent_deployed']:.4f})")
    print(f"    FLOOR  emergent(nearest-INPUT)        = {res['floor']:.3f}")
    print(f"    CEIL   learned-linear ridge (oracle)  = {res['ceiling']:.3f}")
    print(f"    (i)  PROJECTION (folded ridge codebook)= {res['acc_projection_ridgeC']:.3f}  "
          f"iso_residual={res['iso_residual']:.2e} logit_residual={res['iso_logit_residual']:.2e}  "
          f"(isomorphism: Re z_a == ridge logit_a)")
    gc = res["gradcheck"]
    print(f"    (ii) EP gradcheck: FD_res={gc['fd_residual']:.2e} 2phase_res={gc['twophase_residual']:.2e} "
          f"null_grad={gc['null_grad_max']:.2e} -> pass={gc['pass']}")
    print(f"         EP-trained projection acc         = {res['acc_ep_projection']:.3f}  "
          f"(loss {res['ep_loss_final']:.4f}; codebook cos vs ridge={res['cos_codebook_ep_vs_ridge']:.3f})")
    print(f"    (iii)SETTLE-WTA (native, g={res['g_wta']:.3f})  = {res['acc_wta']:.3f}  "
          f"magnitude={res['acc_magnitude']:.3f}")
    wm = res["wta_modes"]
    print(f"         WTA modes: clean={wm['frac_clean']:.2f} consensus(no-winner)={wm['frac_consensus']:.2f} "
          f"ambiguous(multi)={wm['frac_ambiguous']:.2f} max_win={wm['max_win_frac']:.2f} "
          f"collapse={wm['degenerate_collapse']} tie_frac={wm['frac_tie']:.2f}")
    print(f"    (v)  Δnl = acc(WTA) - acc(EP-projection)= {res['delta_nl']:+.3f}")
    d = res["dof"]
    print(f"    DOF: mouth={d['mouth']} ridge={d['ridge']} forced={d['forced']} "
          f"matched-capacity-ok={d['matched_capacity_ok']}")
    gd = res["guard"]
    print(f"    GUARD proj-shuffle={gd['proj_shuffle_acc']:.3f} proj-randphase={gd['proj_rand_acc']:.3f} "
          f"wta-randphase={gd['wta_rand_acc']:.3f} -> pass={gd['pass']}")
    out["mouth_seed0"] = res

    # ---- adjudicator fires on the real run (single-seed smoke; NOT a verdict) ----
    adj = adjudicate([res, res, res])
    print(f"\n[ADJ] real-run tokens (single-seed smoke, not a verdict):")
    for k, v in adj["mechanism_tokens"].items():
        print(f"    {k:24s} -> {v}")
    print(f"    floor={adj['floor']:.3f} ceiling={adj['ceiling']:.3f} lattice_mouth_acc={adj['lattice_mouth_acc']:.3f} "
          f"informative={adj['informative']}")
    print(f"    TOP VERDICT = {adj['verdict']}")
    out["adjudicator_demo"] = adj

    # ---- adjudicator self-test: every frozen token fires both-way ----
    st_ok, st_cases = adjudicator_selftest()
    print(f"\n[SELFTEST] every frozen token fires both-way + top verdict 4-way: {'PASS' if st_ok else 'FAIL'}")
    for k, v in st_cases.items():
        if k == "TOP-VERDICT":
            print(f"    {k:22s} -> {v}")
        elif k == "WTA-FAILS-3WAY":
            mm = v["modes"]
            print(f"    {k:22s} detect={v['detect']} modes: CLEAN={mm['CLEAN']['mode']} "
                  f"NO-WINNER={mm['NO-WINNER']['mode']} AMBIGUOUS={mm['AMBIGUOUS']['mode']} "
                  f"DEGENERATE(rand={mm['DEGENERATE']['random_winner']})")
        else:
            print(f"    {k:22s} detect={v['detect']} reject={v['reject']}")
    out["adjudicator_selftest"] = {"pass": bool(st_ok), "cases": st_cases}

    # ---- WTA synthetic threshold check (echo the derived g_low/g_high) ----
    _, wmodes = wta_synthetic_selftest()
    print("\n[WTA-THRESHOLDS] derived vs settled (A=2, φ=0):")
    print(f"    CLEAN     h=(1.0,0.5) g_low={wmodes['CLEAN']['g_low']:.3f} g_high={wmodes['CLEAN']['g_high']:.3f} "
          f"g=3.0 -> {wmodes['CLEAN']['mode']} winner={wmodes['CLEAN']['winner']}")
    print(f"    NO-WINNER h=(1.0,0.9) g_low={wmodes['NO-WINNER']['g_low']:.3f} g=0.2 -> {wmodes['NO-WINNER']['mode']} "
          f"(n_on={wmodes['NO-WINNER']['n_on']})")
    print(f"    AMBIGUOUS h=(1.0,0.9) g_high={wmodes['AMBIGUOUS']['g_high']:.3f} g=2.0 -> {wmodes['AMBIGUOUS']['mode']}")
    print(f"    DEGENERATE h=(1.0,1.0) m=0 g=3.0 -> winner_frac(out0)={wmodes['DEGENERATE']['winner_frac_output0']:.2f} "
          f"random={wmodes['DEGENERATE']['random_winner']}")

    # ---- determinism ----
    res_b = run_seed_gap(cfg, cfg["gap"], seed=0)
    det = (abs(res_b["acc_projection_ridgeC"] - res["acc_projection_ridgeC"]) < 1e-12
           and abs(res_b["acc_wta"] - res["acc_wta"]) < 1e-12
           and abs(res_b["ceiling"] - res["ceiling"]) < 1e-12)
    print(f"\n[DET] re-run seed 0 identical: {det} "
          f"(proj {res['acc_projection_ridgeC']:.12f} vs {res_b['acc_projection_ridgeC']:.12f})")
    out["determinism"] = bool(det)

    # ---- gate self-check ----
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    # ---- runtime projection (time ONE verdict cell, scale to the grid) ----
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

    smoke_pass = bool(pc["pass"] and res["faithful_emergent"] and res["dof"]["matched_capacity_ok"]
                      and res["iso_residual"] <= MARGIN_EXACT and res["gradcheck"]["pass"]
                      and det and st_ok)
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 100)
    print(f"SMOKE: precert={pc['pass']} faithful={res['faithful_emergent']} matched-cap={res['dof']['matched_capacity_ok']} "
          f"isomorphism={res['iso_residual'] <= MARGIN_EXACT} EP-gradcheck={res['gradcheck']['pass']} "
          f"determinism={det} tokens-both-way={st_ok} => {'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"({round(time.time() - t0, 1)}s) — SMOKE proves machinery only; the VERDICT is GATED (do not fire).")
    print("=" * 100)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "mouth_lattice_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED — this agent does NOT fire it)
# ============================================================================
def run_verdict():
    t0 = time.time()
    cfg = make_config("verdict")
    print("=" * 100)
    print("MOUTH-AS-LATTICE [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 100)
    pc = precert_mouth_metric(cfg["N_R"], cfg["ho_blocks"], cfg["A"], seed=0)
    if not pc["pass"]:
        sys.exit("VERDICT ABORTED: mouth-metric pre-cert FAILED (planted not detected / null spurious / "
                 "dilution / small-n).")
    st_ok, _ = adjudicator_selftest()
    if not st_ok:
        sys.exit("VERDICT ABORTED: adjudicator self-test FAILED (a frozen token does not fire both-way).")
    results = {"mode": "verdict", "config": cfg, "precert": pc, "per_gap": {}}
    for gap in cfg["gap_sweep"]:
        seed_res = [run_seed_gap(cfg, gap, seed=sd) for sd in cfg["seeds"]]
        adj = adjudicate(seed_res)
        results["per_gap"][gap] = {"seeds": seed_res, "adjudication": adj}
        print(f"\n  gap={gap} (Δ={gap+1}): VERDICT={adj['verdict']}  floor={adj['floor']:.3f} "
              f"ceiling={adj['ceiling']:.3f} proj={adj['acc_projection_ridgeC']:.3f} "
              f"ep={adj['acc_ep_projection']:.3f} wta={adj['acc_wta']:.3f} Δnl={adj['delta_nl']:+.3f}")
        print(f"           tokens: {adj['mechanism_tokens']}")
    results["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "mouth_lattice_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    print("=" * 100)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + pre-cert + all modes + tokens; NOT verdict")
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
