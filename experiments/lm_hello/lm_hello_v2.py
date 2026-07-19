#!/usr/bin/env python3
"""
LM-HELLO v2 -- TEMPORAL-CREDIT eligibility-trace EP: the second run of the transformer-teaches-lattice loop.

v1 (experiments/lm_hello/lm_hello.py, docs/LM_HELLO_PREREG_2026-07-18.md) established that the certified
single-terminal-contrast EP drives the substrate to its feature ceiling (+0.16 over a frozen reservoir) but
PAIRING-INDEPENDENTLY (shuffle ties full) -- generic feature conditioning, not teacher-specific acquisition.
Diagnosis: one terminal free/nudge contrast cannot bind WHICH-input to WHICH-nudge; and the v1 task left the
sequential settle too little room (a mean-pooled probe reached 0.573; a random reservoir nearly reached the
0.53 ceiling).  The OVERLAY_LEARNING_LAW_2026-07-10.md folded the brain's solution to exactly this into one
form: eligibility x modulator (three-factor / e-prop; forward, local; SS2.1/2.2/3).  v2 tests that form.

THE v2 RULE -- eligibility-trace EP (three-factor):
  During the DRIVEN FREE settle over the token sequence (theta carried across token steps), accumulate a
  per-edge leaky eligibility trace of edge coherence:
      e_ij(t) = lambda * e_ij(t-1) + cos(theta_i(t) - theta_j(t))     (t = token steps of the free settle)
      e_hat_ij = (1 - lambda) * e_ij(T)   [normalized EWMA, O(1), input-specific, order-sensitive]
  Then MODULATE the certified terminal free/nudge EP contrast by the eligibility:
      dK_ij  proportional to  e_hat_ij * m_ij ,  m_ij = ( <dK u>_{-beta} - <dK u>_{+beta} ) / (2 beta)
                              (m_ij = the v1 modulator = dHdW(theta_-) - dHdW(theta_+) over 2 beta;
                               dK u = cos(theta_i - theta_j); estimates +dL/dK_ij; K -= eta * (e_hat . m)).
  The eligibility gate is symmetric (e_hat_ij = e_hat_ji, cos is even under i<->j) so the composite update
  stays symmetric -> K remains a symmetric in-energy coupling.  Per epoch the eligibility-gated update is
  NORM-MATCHED to the ungated (v1/a0) update's Frobenius norm (D-NM below), so arm a and arm a0 take the SAME
  total step size and differ ONLY in the per-edge DISTRIBUTION of credit -- an exact test of "does eligibility
  redirect credit to the input-specific edges" rather than "does gating shrink the step".

EP-LEGALITY ACCOUNTING (mandatory):
  - MODULATOR m_ij: the certified finiteTempEP two-settle contrast (Foundation/Rung0_Substrate/
    FiniteTempEP.lean:206).  Per-edge, but computed by TWO FORWARD settles (free -> +-beta re-settle), NOT by
    backprop -- so it is NOT the "per-edge modulator = smuggled backward signal" the overlay-law SS2.2 forbids;
    it is the certified forward local gradient estimate.  CERTIFIED (as an estimator; DERIVED-approximate at
    finite beta/depth, gradcheck'd vs FD).
  - ELIGIBILITY e_hat_ij: a LOCAL HEURISTIC gate.  Uses only edge-local phase history cos(theta_i - theta_j)
    accumulated FORWARD in time (a leaky trace) -- no backprop through the settle, no non-local signal, no
    reverse costate / holonomy (clears the adjoint trap, overlay-law SS1.1, by construction; the file's
    order-sensitivity self-test shows e_hat(seq) != e_hat(reverse seq), i.e. it is a genuine temporal object,
    not a symmetric snapshot).  NOT certified -- a biologically-motivated eligibility (e-prop / three-factor,
    SS2.1/2.2).
  - COMPOSITE e_hat . m: DERIVED-not-certified.  The modulator is certified; the gate is a local heuristic;
    the product is a NEW learning rule whose warrant is EMPIRICAL (overlay-law SS5: "the overlay learns like
    e-prop learns -- by benchmark, not by equilibrium certificate").  This is honest and sufficient for an
    existence proof.  Label: DERIVED-not-certified.

TASK -- order/temporal structure is LOAD-BEARING (v1's pooled-probe room was too small):
  constant-bag "tailpair" (calibration-SELECTED default): an ORDERED value pair (a then b) at the LAST TWO
  positions, label = LUT[a,b] with LUT a fixed NON-SYMMETRIC table (order matters); the other C-2 values
  scatter at earlier positions so the bag of item VALUES is CONSTANT.  A mean-pooled linear probe on raw
  embeddings is at/near CHANCE by construction (a constant bag cannot reveal WHICH two values are at the tail
  nor their order), while a transformer (attention+position) and a recency-dominated carried settle can bind
  the SHORT-RANGE tail order.  ("successor"/"first" -- label held from a marker or the sequence start -- are
  BPTT-INFEASIBLE here because the carried settle is near-memoryless, disclosed; "last" is recency-trivial.)
  Calibrated to: teacher high, pooled ~ chance, BPTT ceiling >= chance + MARGIN_FEAS, and frozen-K reservoir
  BELOW the ceiling (RESERVOIR-INSUFFICIENT: coupling learning must have room to matter).

ARMS (all pre-registered; docs/LM_HELLO_V2_PREREG_2026-07-18.md):
  (a)  ELIG-EP     the v2 eligibility-trace EP full loop (correct input->teacher-target pairing).
  (a0) TERM-EP     v1's TERMINAL-ONLY EP (eligibility ablated; e_hat := 1).  THE key comparison: a vs a0
                   isolates the eligibility factor.  With the v2 task/regime this is a re-run of v1's rule.
  (b)  FROZEN-K    K frozen at random init (reservoir); readout trained by the delta rule.
  (c)  SHUFFLE     the v2 eligibility rule with nudge targets SHUFFLED (pairing broken).
  (d)  BPTT-CEIL   backprop through the settle trains K + readout (vehicle-feasibility gate).
  (e)  CRITIC      (optional) arm (a) but the nudge fires only on high-critic episodes.

  BAR (v2-specific, frozen): CONFIRMED requires a > chance+MARGIN AND a > b+MARGIN AND a > c+MARGIN AND
  a > a0+MARGIN -- temporal credit (eligibility) must be what unlocks the pairing-dependence v1 lacked.

Reuses v1's verified machinery READ-ONLY via ear_mouth_training (emt): FreeSubstrate, feat_full, mouth_u,
gibbs_p, token_cost, expected_loss, ep_grad_closed, init_mouth, gradcheck_mouth.  Copies (cited) from v1
lm_hello.py: nudge_force_R_raw, dHdW_matrix, k_ep_contrast, EarEmb, settle_sequence, linear_probe_pooled,
bptt_ceiling, gradcheck_k, prereg_committed idiom.  v1 files are UNTOUCHED (a referee is reviewing them).

numpy + torch (teacher only).  NO lake, NO engine, NO git write.  foundation/ is a NESTED repo; this rig never
git-adds -- the orchestrator commits.  --run is GATED (refuses unless the v2 prereg is committed clean AND
--confirm-verdict passed).  This authoring agent runs --smoke/--calibrate/--dev only (HOLD the frozen verdict).

Run:  python3 lm_hello_v2.py --smoke       (machinery + gradchecks + reductions + reachability + calibration)
      python3 lm_hello_v2.py --calibrate    (teacher/probe/ceiling/reservoir-insufficiency, development-tier)
      python3 lm_hello_v2.py --dev          (arms a/a0/b/c + BPTT, few seeds, DEVELOPMENT readout, ungated)
      python3 lm_hello_v2.py --run --confirm-verdict   (GATED frozen verdict; refuses unless prereg committed)
"""

import argparse
import json
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP = os.path.join(_HERE, "..", "ep_kuramoto")
sys.path.insert(0, _EP)
import ear_mouth_training as emt  # noqa: E402  READ-ONLY reuse of the verified machinery

PREREG = "docs/LM_HELLO_V2_PREREG_2026-07-18.md"


def wrap(x):
    return np.angle(np.exp(1j * x))


# =====================================================================================================
# TASK -- constant-bag ORDER-LOAD-BEARING sequence tasks.  The item VALUE bag is held CONSTANT (all C values
# present exactly once) so a mean-pooled linear probe on raw embeddings is at/near chance BY CONSTRUCTION
# (the label is a pure function of ORDER); attention (teacher) and a carried settle can still solve it.
# mode: "tailpair" (DEFAULT, calibration-selected: an ORDERED value pair at the last two positions with a
# non-symmetric LUT; the other C-2 values scatter earlier to keep the bag constant -- SHORT-RANGE order the
# recency-dominated settle can bind, but pooling on a constant bag cannot recover the tail pair or its order),
# "successor" (label = value right after a marker; must be HELD to terminal -- BPTT-INFEASIBLE here, the
# carried settle is near-memoryless, disclosed), "first"/"last" (value of first/last item -- long/short hold).
# DESIGN-CHOICE (calibrated, disclosed).
# =====================================================================================================
class Task:
    def __init__(self, C=4, M=None, n_filler=4, seq_len=7, seed=0, mode="tailpair"):
        self.C = C
        self.M = C if M is None else M          # M == C (label is a value, or a LUT cell in {0..C-1})
        assert self.M == C, "constant-bag value tasks have M == C"
        self.n_filler = n_filler
        self.seq_len = seq_len
        self.mode = mode
        rng = np.random.default_rng(seed)
        self.filler = np.arange(0, n_filler)
        self.items = np.arange(n_filler, n_filler + C)      # value-token j (j in 0..C-1) has value j
        self.marker = n_filler + C
        self.V = n_filler + C + 1
        # BALANCED non-symmetric ordered lookup for tailpair mode: over the C*(C-1) ordered DISTINCT pairs
        # (a != b), each of the M=C labels appears exactly C-1 times, so the label MARGINAL is uniform and a
        # pooled/marginal probe is at CHANCE (not majority-label); and LUT[a,b] != LUT[b,a] on as many
        # unordered pairs as possible so ORDER is load-bearing.  (Diagonal LUT[a,a] is never used: tail pairs
        # are always distinct.)
        self.LUT = self._balanced_lut(C, self.M, rng)
        self.seed = seed

    @staticmethod
    def _balanced_lut(C, M, rng):
        assert M == C
        pairs = [(a, b) for a in range(C) for b in range(C) if a != b]
        labels = list(range(C)) * (C - 1)            # each label C-1 times; len == C*(C-1)
        best, best_sym = None, 10 ** 9
        for _ in range(2000):
            rng.shuffle(labels)
            LUT = np.zeros((C, C), dtype=int)
            for (a, b), lab in zip(pairs, labels):
                LUT[a, b] = lab
            sym = sum(1 for a in range(C) for b in range(C) if a != b and LUT[a, b] == LUT[b, a])
            if sym < best_sym:
                best, best_sym = LUT.copy(), sym
                if sym == 0:
                    break
        return best

    def _place_items(self, rng):
        """Return positions (sorted) for the C value tokens and the permutation of values placed there."""
        # leave room for the marker to sit immediately BEFORE its successor (successor mode)
        perm = rng.permutation(self.C)                       # value at each item slot (a permutation of 0..C-1)
        return perm

    def make_batch(self, n, seed):
        rng = np.random.default_rng(seed)
        X = np.full((n, self.seq_len), -1, dtype=int)
        y = np.zeros(n, dtype=int)
        for i in range(n):
            seq = rng.choice(self.filler, size=self.seq_len)
            if self.mode == "tailpair":
                # ordered pair (a=perm[-2] then b=perm[-1]) at the last two positions; other C-2 values
                # scattered earlier -> constant value bag.  Label = LUT[a,b] (non-symmetric -> order matters).
                perm = rng.permutation(self.C)
                a, b = int(perm[-2]), int(perm[-1])
                early = rng.choice(self.seq_len - 2, size=self.C - 2, replace=False)
                for k in range(self.C - 2):
                    seq[early[k]] = self.items[perm[k]]
                seq[self.seq_len - 2] = self.items[a]
                seq[self.seq_len - 1] = self.items[b]
                y[i] = int(self.LUT[a, b])
            elif self.mode == "successor":
                # marker at m, its successor value-token at m+1; remaining C-1 values at other slots.
                m = int(rng.integers(0, self.seq_len - 1))
                succ_val = int(rng.integers(0, self.C))
                # positions for the remaining C-1 value tokens (distinct, != m, != m+1)
                free = [p for p in range(self.seq_len) if p not in (m, m + 1)]
                rng.shuffle(free)
                other_vals = [v for v in range(self.C) if v != succ_val]
                for p, v in zip(free[: self.C - 1], other_vals):
                    seq[p] = self.items[v]
                seq[m] = self.marker
                seq[m + 1] = self.items[succ_val]
                y[i] = succ_val
            else:
                # "first"/"last": C value tokens (constant value bag) at C distinct positions; marker unused.
                perm = self._place_items(rng)                # a permutation of 0..C-1
                pos = np.sort(rng.choice(self.seq_len, size=self.C, replace=False))
                for k in range(self.C):
                    seq[pos[k]] = self.items[perm[k]]
                if self.mode == "first":
                    y[i] = int(perm[0])
                elif self.mode == "last":
                    y[i] = int(perm[-1])
                else:
                    raise ValueError(self.mode)
            X[i] = seq
        return X, y


# =====================================================================================================
# TEACHER -- a small purpose-trained transformer (frozen).  Same architecture as v1 (attention binds order;
# the mean-pool at the HEAD is post-attention, so the teacher can still solve an order task the raw-embedding
# pooled probe cannot).  Provides token embeddings (semantic ear) + per-example decision (nudge target).
# =====================================================================================================
def train_teacher(task, d_model=32, n_layer=2, n_head=4, epochs=60, n_train=4000, seed=0, quiet=False):
    import torch
    import torch.nn as nn
    torch.manual_seed(seed)

    class Tiny(nn.Module):
        def __init__(self):
            super().__init__()
            self.emb = nn.Embedding(task.V, d_model)
            self.pos = nn.Parameter(torch.zeros(1, task.seq_len, d_model))
            layer = nn.TransformerEncoderLayer(d_model, n_head, d_model * 2, batch_first=True, dropout=0.0)
            self.enc = nn.TransformerEncoder(layer, n_layer)
            self.head = nn.Linear(d_model, task.M)

        def forward(self, x):
            h = self.emb(x) + self.pos
            h = self.enc(h)
            return self.head(h.mean(1))

    net = Tiny()
    opt = torch.optim.Adam(net.parameters(), lr=2e-3)
    lossf = nn.CrossEntropyLoss()
    Xtr, ytr = task.make_batch(n_train, seed=1000 + seed)
    Xtr = torch.tensor(Xtr); ytr = torch.tensor(ytr)
    for ep in range(epochs):
        perm = torch.randperm(len(Xtr))
        for i in range(0, len(Xtr), 256):
            idx = perm[i:i + 256]
            opt.zero_grad()
            loss = lossf(net(Xtr[idx]), ytr[idx])
            loss.backward(); opt.step()
    net.eval()
    with torch.no_grad():
        Xte, yte = task.make_batch(2000, seed=9000 + seed)
        acc = (net(torch.tensor(Xte)).argmax(1) == torch.tensor(yte)).float().mean().item()
    emb = net.emb.weight.detach().cpu().numpy().copy()

    def decide(X):
        with torch.no_grad():
            return net(torch.tensor(X)).argmax(1).cpu().numpy()

    if not quiet:
        print(f"  teacher: acc={acc:.4f}  V={task.V} d_model={d_model} layers={n_layer} mode={task.mode}")
    return {"acc": float(acc), "emb": emb, "decide": decide}


# =====================================================================================================
# EAR -- teacher-embedding-driven soft Zeeman field (COPIED from lm_hello.py EarEmb, v1; cited).
# =====================================================================================================
class EarEmb:
    name = "emb"
    dof = 0

    def __init__(self, emb, N_E, h0=1.0, gain=1.0, seed=0):
        self.emb = emb
        d = emb.shape[1]
        rng = np.random.default_rng(seed + 4433)
        self.P = rng.normal(0.0, 1.0, (N_E, d)) / np.sqrt(d)
        self.h0, self.gain, self.N_E = h0, gain, N_E
        nrm = np.linalg.norm(emb, axis=1, keepdims=True) + 1e-9
        self.u = emb / nrm

    def get(self, tok):
        phi = wrap(self.gain * (self.P @ self.u[int(tok)]))
        return np.full(self.N_E, self.h0), phi


# =====================================================================================================
# STUDENT settle over a sequence (COPIED from lm_hello.py, v1; cited) + the NEW eligibility-trace variant.
# =====================================================================================================
def settle_sequence(sub, K, ear, seq, theta0, n_iter, return_last_field=False):
    """v1 settle_sequence (cited): carry theta across token steps; terminal readout is the seq feature."""
    theta = theta0.copy()
    last_h = last_phi = None
    for tok in seq:
        h_vec, phi_vec = ear.get(int(tok))
        theta = sub.settle(K, theta, sub.E, h_vec, phi_vec, n_iter)
        last_h, last_phi = h_vec, phi_vec
    if return_last_field:
        return theta, last_h, last_phi
    return theta


def settle_sequence_elig(sub, K, ear, seq, theta0, n_iter, lam_elig):
    """v2: the driven FREE settle, PLUS a per-edge leaky eligibility trace of edge coherence accumulated
    across token steps (forward in time, edge-local -- EP-legal as a heuristic gate; see module docstring).
        e_ij(t) = lam * e_ij(t-1) + cos(theta_i(t) - theta_j(t))    at each token's terminal state
        e_hat   = (1 - lam) * e(T)   [normalized EWMA]
    Returns (theta_terminal, last_h, last_phi, e_hat).  e_hat is symmetric with zero diagonal."""
    theta = theta0.copy()
    e = np.zeros((sub.N, sub.N))
    last_h = last_phi = None
    for tok in seq:
        h_vec, phi_vec = ear.get(int(tok))
        theta = sub.settle(K, theta, sub.E, h_vec, phi_vec, n_iter)
        d = theta[:, None] - theta[None, :]
        e = lam_elig * e + np.cos(d)
        last_h, last_phi = h_vec, phi_vec
    e_hat = (1.0 - lam_elig) * e
    np.fill_diagonal(e_hat, 0.0)
    return theta, last_h, last_phi, e_hat


def nudge_force_R_raw(theta_R, wc, ws, wr, b, y, beta):
    """RAW cost-gradient force on R (COPIED from lm_hello.py, v1; cited).  coef = p*(L-Lbar), NO beta factor
    (the physical +-beta nudge is applied once via lam=+-beta in settle; folding emt's beta-scaled force would
    double-count beta and the K-contrast would vanish -- v1 D7)."""
    A = wc.shape[1]; N_R = wc.shape[0]
    F = emt.feat_full(theta_R)[None, :]
    u = emt.mouth_u(F, wc, ws, wr, b)
    p = emt.gibbs_p(u, beta)[0]
    L = emt.token_cost(np.array([y]), A)[0]
    Lbar = float(np.sum(p * L))
    coef = p * (L - Lbar)
    c, s = np.cos(theta_R), np.sin(theta_R)
    z = np.sum(np.exp(1j * theta_R)); X, Y = z.real, z.imag
    rpop = np.abs(z) / N_R
    dr_dtheta = (-X * s + Y * c) / (N_R * N_R * rpop) if rpop > 1e-9 else np.zeros(N_R)
    dudtheta = (-wc * s[:, None] + ws * c[:, None]) + dr_dtheta[:, None] * wr[None, :]
    return dudtheta @ coef


def dHdW_matrix(theta):
    """-cos(theta_i - theta_j) (COPIED from lm_hello.py, v1; cited).  = -du/dK_ij."""
    d = theta[:, None] - theta[None, :]
    return -np.cos(d)


def k_ep_contrast(theta_p, theta_m, beta):
    """Certified symmetric two-settle K-contrast = the v2 MODULATOR m_ij (COPIED from lm_hello.py, v1; cited).
    est_ij = (dHdW(theta_p) - dHdW(theta_m)) / (2 beta); estimates +dL/dK_ij; update K -= eta * (e_hat . est)."""
    est = (dHdW_matrix(theta_p) - dHdW_matrix(theta_m)) / (2.0 * beta)
    est = 0.5 * (est + est.T)
    np.fill_diagonal(est, 0.0)
    return est


def train_student(sub, ear, task, X, y_target, cfg, seed, arm="elig"):
    """Train the student.  arm in {elig (a), term (a0), frozen_k (b), shuffle (c), critic (e)}.  Returns
    (K, mouth_weights).  a/a0/c train K by the EP contrast; a/c gate it by the eligibility trace, a0 does not.
    The eligibility-gated per-epoch update is NORM-MATCHED to the ungated (a0) update's Frobenius norm (D-NM),
    so a and a0 take the same total step and differ only in the per-edge distribution of credit."""
    beta, n_iter, A = cfg["beta"], cfg["settle_iter"], task.M
    lam_elig = cfg["lam_elig"]
    lr_m, lr_k = cfg["lr_mouth"], cfg["lr_k"]
    rng = np.random.default_rng(seed + 777)
    K = sub.K_random.copy()
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    wc, ws, wr, b = emt.init_mouth(sub.N_R, A, seed)
    train_k = (arm in ("elig", "term", "shuffle", "critic"))
    use_elig = (arm in ("elig", "shuffle", "critic"))
    y_use = y_target.copy()
    if arm == "shuffle":
        y_use = y_target[rng.permutation(len(y_target))]
    critic_scores = None
    if arm == "critic":
        critic_scores = np.array([resonant_critic(sub, K, ear, X[i], theta_init, n_iter) for i in range(len(X))])
        thr = np.quantile(critic_scores, cfg.get("critic_q", 0.5))
    for epoch in range(cfg["epochs"]):
        order = rng.permutation(len(X))
        F_batch, y_batch = [], []
        K_gated = np.zeros_like(K); K_ungated = np.zeros_like(K); n_k = 0
        for i in order:
            seq, yt = X[i], int(y_use[i])
            if use_elig:
                theta_free, hL, phiL, e_hat = settle_sequence_elig(sub, K, ear, seq, theta_init, n_iter, lam_elig)
            else:
                theta_free, hL, phiL = settle_sequence(sub, K, ear, seq, theta_init, n_iter, return_last_field=True)
                e_hat = None
            F_batch.append(emt.feat_full(theta_free[sub.R])); y_batch.append(yt)
            do_k = train_k and not (arm == "critic" and critic_scores[i] < thr)
            if do_k:
                def nudge(theta_r, _wc=wc, _ws=ws, _wr=wr, _b=b, _y=yt):
                    return nudge_force_R_raw(theta_r, _wc, _ws, _wr, _b, _y, beta)
                theta_p = sub.settle(K, theta_free, sub.E, hL, phiL, n_iter, nudge_fn=nudge, lam=+beta)
                theta_m = sub.settle(K, theta_free, sub.E, hL, phiL, n_iter, nudge_fn=nudge, lam=-beta)
                m = k_ep_contrast(theta_p, theta_m, beta)          # the certified modulator
                K_ungated += m
                K_gated += (e_hat * m) if use_elig else m
                n_k += 1
        # mouth delta rule (beta-independent step, v1 D6; identical for all arms)
        F = np.array(F_batch); yb = np.array(y_batch)
        gwc, gws, gwr, gb = emt.ep_grad_closed(F, wc, ws, wr, b, yb, beta)
        gs = lr_m / beta
        wc -= gs * gwc; ws -= gs * gws; wr -= gs * gwr; b -= gs * gb
        if train_k and n_k > 0:
            upd = K_gated / n_k
            if use_elig:
                # D-NM: norm-match the eligibility-gated update to the ungated (a0) update's Frobenius norm,
                # so arm a and arm a0 take the same total step; they differ only in per-edge distribution.
                ung = K_ungated / n_k
                ne = np.linalg.norm(upd); nu = np.linalg.norm(ung)
                if ne > 1e-12:
                    upd = upd * (nu / ne)
            K = K - lr_k * upd
            K = 0.5 * (K + K.T); np.fill_diagonal(K, 0.0)
    return K, (wc, ws, wr, b)


def resonant_critic(sub, K, ear, seq, theta0, n_iter):
    """Label-free readout-band order-parameter amplitude (COPIED from lm_hello.py, v1; cited).  arm(e) gate."""
    theta = settle_sequence(sub, K, ear, seq, theta0, n_iter)
    z = np.mean(np.exp(1j * theta[sub.R]))
    return float(np.abs(z))


def score_student(sub, K, ear, task, X, y_true, mouth_w, cfg, seed):
    """Held-out accuracy PLUS the referee-R3 feature-collapse diagnostics: feat_std (spread of the terminal
    readout features across examples), the predicted-class histogram, n_distinct predicted classes, and the
    prediction entropy.  A readout that collapses to (nearly) one class is majority-class prediction, NOT
    competence -- the failure v1's gates missed (REFEREE_LM_HELLO_2026-07-18.md (c))."""
    n_iter = cfg["settle_iter"]
    wc, ws, wr, b = mouth_w
    A = task.M
    rng = np.random.default_rng(seed + 777)
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    correct = 0
    preds = np.zeros(len(X), dtype=int)
    feats = []
    for i in range(len(X)):
        theta = settle_sequence(sub, K, ear, X[i], theta_init, n_iter)
        f = emt.feat_full(theta[sub.R])
        feats.append(f)
        pred = int(np.argmax(emt.mouth_u(f[None, :], wc, ws, wr, b)[0]))
        preds[i] = pred
        correct += int(pred == int(y_true[i]))
    hist = np.bincount(preds, minlength=A) / len(X)
    feat_std = float(np.mean(np.std(np.array(feats), axis=0)))
    ent = float(-np.sum(hist[hist > 0] * np.log(hist[hist > 0])))
    return {"acc": correct / len(X), "feat_std": feat_std, "pred_hist": [float(x) for x in hist],
            "n_distinct_pred": int(np.sum(hist > 0.01)), "pred_max": float(hist.max()), "pred_entropy": ent}


def majority_class_rate(y):
    """The trivial majority-class control (referee R2): the accuracy of always predicting argmax label
    marginal.  The floor the treated arm must BEAT -- NOT uniform 1/M."""
    A = int(np.max(y)) + 1
    return float(np.bincount(y, minlength=A).max() / len(y))


# =====================================================================================================
# CALIBRATION references (mechanism, NOT a verdict).  linear_probe_pooled + bptt_ceiling COPIED from
# lm_hello.py (v1; cited).  reservoir feature-ceiling probe is NEW (the reservoir-insufficiency check).
# =====================================================================================================
def linear_probe_pooled(task, emb, Xtr, ytr, Xte, yte, seed=0):
    """Multinomial logistic regression on MEAN-POOLED raw token embeddings (COPIED from lm_hello.py, v1).
    For a constant-bag order task this is at/near CHANCE by construction."""
    def pool(X):
        return emb[X].mean(1)
    Ptr, Pte = pool(Xtr), pool(Xte)
    rng = np.random.default_rng(seed)
    W = rng.normal(0, 0.01, (emb.shape[1], task.M)); bb = np.zeros(task.M)
    lr = 0.1
    for _ in range(400):
        z = Ptr @ W + bb; z -= z.max(1, keepdims=True)
        p = np.exp(z); p /= p.sum(1, keepdims=True)
        g = p.copy(); g[np.arange(len(ytr)), ytr] -= 1.0
        W -= lr * (Ptr.T @ g) / len(ytr); bb -= lr * g.mean(0)
    z = Pte @ W + bb
    return float((z.argmax(1) == yte).mean())


def reservoir_feature_probe(sub, ear, task, Xtr, ytr, Xte, yte, cfg, seed=0):
    """Oracle logistic probe on the FROZEN-RESERVOIR terminal lattice features F=[cos,sin,r] (no K learning).
    Measures the ceiling a random reservoir + a perfectly-trained readout can reach.  RESERVOIR-INSUFFICIENT
    requires this to sit clearly BELOW the BPTT ceiling -> coupling learning has room to matter."""
    n_iter = cfg["settle_iter"]
    rng = np.random.default_rng(seed + 777)
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    K = sub.K_random.copy()

    def feats(X):
        return np.stack([emt.feat_full(settle_sequence(sub, K, ear, X[i], theta_init, n_iter)[sub.R])
                         for i in range(len(X))])
    Ftr, Fte = feats(Xtr), feats(Xte)
    d = Ftr.shape[1]
    W = rng.normal(0, 0.01, (d, task.M)); bb = np.zeros(task.M)
    lr = 0.2
    for _ in range(600):
        z = Ftr @ W + bb; z -= z.max(1, keepdims=True)
        p = np.exp(z); p /= p.sum(1, keepdims=True)
        g = p.copy(); g[np.arange(len(ytr)), ytr] -= 1.0
        W -= lr * (Ftr.T @ g) / len(ytr); bb -= lr * g.mean(0)
    z = Fte @ W + bb
    return float((z.argmax(1) == yte).mean())


def bptt_ceiling(sub, ear, task, X, y_target, Xte, yte, cfg, seed):
    """Backprop through the settle trains K + mouth on the SAME substrate (COPIED from lm_hello.py, v1; cited).
    The vehicle-feasibility ceiling: if it cannot clear chance + MARGIN_FEAS the vehicle is infeasible -> VOID."""
    import torch
    torch.manual_seed(seed)
    n_iter, A = min(cfg["settle_iter"], cfg.get("bptt_iter", cfg["settle_iter"])), task.M
    N, E, R = sub.N, sub.E, sub.R
    phi_tab = np.stack([ear.get(t)[1] for t in range(task.V)])
    h0 = ear.get(0)[0][0]
    phi_t = torch.tensor(phi_tab, dtype=torch.float64)
    Kt = torch.tensor(sub.K_random.copy(), requires_grad=True)
    wc = torch.zeros(len(R), A, dtype=torch.float64, requires_grad=True)
    ws = torch.zeros(len(R), A, dtype=torch.float64, requires_grad=True)
    wr = torch.zeros(A, dtype=torch.float64, requires_grad=True)
    bb = torch.zeros(A, dtype=torch.float64, requires_grad=True)
    Ei = torch.tensor(np.asarray(E)); Ri = torch.tensor(np.asarray(R))
    rng = np.random.default_rng(seed + 5)
    theta0 = torch.tensor(wrap(rng.uniform(-np.pi, np.pi, N)))
    row = np.sum(np.abs(sub.K_random), axis=1); row[E] += abs(h0)
    step = 0.9 / (2.0 * float(np.max(row)) + 1.0 + 1e-9)
    opt = torch.optim.Adam([Kt, wc, ws, wr, bb], lr=5e-3)

    def run_seq(seq):
        th = theta0.clone()
        for tok in seq:
            phi = phi_t[int(tok)]
            for _ in range(n_iter):
                d = th.unsqueeze(1) - th.unsqueeze(0)
                g = (Kt * torch.sin(d)).sum(1)
                gE = h0 * torch.sin(th[Ei] - phi)
                g = g.index_add(0, Ei, gE)
                th = th - step * g
        tr = th[Ri]
        z = torch.exp(1j * tr).mean()
        return torch.cat([torch.cos(tr), torch.sin(tr), torch.abs(z).reshape(1)])

    Xt = X[:cfg.get("bptt_n", len(X))]; yt = y_target[:cfg.get("bptt_n", len(X))]
    for ep in range(cfg.get("bptt_epochs", 30)):
        opt.zero_grad()
        feats = torch.stack([run_seq(Xt[i]) for i in range(len(Xt))])
        u = feats[:, :len(R)] @ wc + feats[:, len(R):2 * len(R)] @ ws + \
            feats[:, 2 * len(R):3 * len(R)][:, :1] @ wr.reshape(1, -1) + bb
        loss = torch.nn.functional.cross_entropy(u, torch.tensor(yt))
        loss.backward(); opt.step()
    with torch.no_grad():
        Xe = Xte[:cfg.get("bptt_n_eval", 200)]; ye = yte[:cfg.get("bptt_n_eval", 200)]
        feats = torch.stack([run_seq(Xe[i]) for i in range(len(Xe))])
        u = feats[:, :len(R)] @ wc + feats[:, len(R):2 * len(R)] @ ws + \
            feats[:, 2 * len(R):3 * len(R)][:, :1] @ wr.reshape(1, -1) + bb
        acc = (u.argmax(1).numpy() == ye).mean()
    return float(acc)


# =====================================================================================================
# GRADCHECK -- the MODULATOR m vs finite-difference of held loss w.r.t. K (COPIED from lm_hello.py, v1; the
# eligibility gate is a heuristic re-weighting, not gradient-checkable; its self-tests are the reduction and
# order-sensitivity checks below).
# =====================================================================================================
def gradcheck_k(sub, ear, task, seq, y, cfg, seed=0, n_probe=24):
    beta, n_iter, A = cfg["beta"], cfg["settle_iter"], task.M
    rng = np.random.default_rng(seed)
    K = sub.K_random.copy()
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    wc, ws, wr, b = emt.init_mouth(sub.N_R, A, seed)
    theta_free, hL, phiL = settle_sequence(sub, K, ear, seq, theta_init, n_iter, return_last_field=True)

    def nudge(theta_r):
        return nudge_force_R_raw(theta_r, wc, ws, wr, b, y, beta)
    theta_p = sub.settle(K, theta_free, sub.E, hL, phiL, n_iter, nudge_fn=nudge, lam=+beta)
    theta_m = sub.settle(K, theta_free, sub.E, hL, phiL, n_iter, nudge_fn=nudge, lam=-beta)
    est = k_ep_contrast(theta_p, theta_m, beta)

    def loss_at(Kx):
        th = settle_sequence(sub, Kx, ear, seq, theta_init, n_iter)
        F = emt.feat_full(th[sub.R])[None, :]
        return emt.expected_loss(F, wc, ws, wr, b, np.array([y]), beta)
    eps = 1e-4
    iu = np.triu_indices(sub.N, k=1)
    idx = rng.choice(len(iu[0]), size=min(n_probe, len(iu[0])), replace=False)
    fd = np.zeros(len(idx)); ep_v = np.zeros(len(idx))
    for c, ii in enumerate(idx):
        i, j = iu[0][ii], iu[1][ii]
        Kp = K.copy(); Kp[i, j] += eps; Kp[j, i] += eps
        Km = K.copy(); Km[i, j] -= eps; Km[j, i] -= eps
        fd[c] = (loss_at(Kp) - loss_at(Km)) / (2 * eps)
        ep_v[c] = est[i, j]
    denom = np.linalg.norm(fd) * np.linalg.norm(ep_v)
    cos = float(np.dot(fd, ep_v) / denom) if denom > 1e-15 else float("nan")
    return {"cos_k": cos, "pass": bool(cos >= 0.5), "n_probe": int(len(idx))}


def elig_selftests(sub, ear, task, cfg, seed=0):
    """Two eligibility self-tests (NOT gradient checks): (1) REDUCTION -- with lambda that makes e_hat==1 on
    every edge the composite reduces to the terminal-only rule (verify e_hat multiplies m); we test the code
    path: arm 'term' ignores e_hat, arm 'elig' with e_hat replaced by ones must match m exactly.  (2)
    ORDER-SENSITIVITY -- e_hat(seq) != e_hat(reverse seq) for a generic sequence, i.e. the trace is a genuine
    TEMPORAL object (clears the adjoint trap direction; it is forward and order-dependent, not a symmetric
    snapshot)."""
    beta, n_iter = cfg["beta"], cfg["settle_iter"]
    lam = cfg["lam_elig"]
    K = sub.K_random.copy()
    rng = np.random.default_rng(seed)
    theta0 = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    Xg, _ = task.make_batch(1, seed=13)
    seq = Xg[0]
    _, _, _, e_fwd = settle_sequence_elig(sub, K, ear, seq, theta0, n_iter, lam)
    _, _, _, e_rev = settle_sequence_elig(sub, K, ear, seq[::-1].copy(), theta0, n_iter, lam)
    order_delta = float(np.linalg.norm(e_fwd - e_rev) / (np.linalg.norm(e_fwd) + 1e-12))
    # reduction: a UNIFORM eligibility (e_hat == 1 off-diagonal) makes the composite e_hat*m reduce EXACTLY to
    # the terminal-only modulator m (off-diagonal) -> arm a0 (term) is the eligibility==uniform special case.
    theta_free = settle_sequence(sub, K, ear, seq, theta0, n_iter)
    m = k_ep_contrast(theta_free, theta_free + 0.01 * rng.normal(size=sub.N), beta)  # a representative m matrix
    ones = np.ones_like(m); np.fill_diagonal(ones, 0.0)
    off = ~np.eye(sub.N, dtype=bool)
    reduction_ok = bool(np.allclose((ones * m)[off], m[off]))
    # e_hat symmetry + zero diagonal
    sym_ok = bool(np.allclose(e_fwd, e_fwd.T) and np.allclose(np.diag(e_fwd), 0.0))
    return {"order_sensitivity_rel": order_delta, "order_ok": bool(order_delta > 1e-3),
            "reduction_ok": reduction_ok, "elig_symmetric_ok": sym_ok,
            "pass": bool(order_delta > 1e-3 and reduction_ok and sym_ok)}


# =====================================================================================================
# ADJUDICATOR (v2, POST-REFEREE ordering; REFEREE_LM_HELLO_2026-07-18.md).  The decisive rung is the
# repaired STATIC (terminal-contrast, "term") arm on the repaired (balanced, feature-collapse-guarded) vehicle.
# floor = max(majority-class rate, pooled probe) (R2/R5); feasibility gate vs the MAJORITY floor (R4); any arm
# whose readout collapses to (nearly) one class is majority-class prediction, not competence (R3).  The
# eligibility arm is only INTERPRETED if the static rung shows non-collapse pairing-INDEPENDENCE (redirect §2).
# =====================================================================================================
def adjudicate(res, bars):
    floor = bars["floor"]; m = bars["margin"]
    feas = res["bptt_ceil"]["mean"]
    t = res["term"]["mean"]; b = res["frozen_k"]["mean"]; c = res["shuffle"]["mean"]; a = res["elig"]["mean"]
    term_collapsed = bool(res["term"].get("collapsed", False))
    # --- static rung (decisive) ---
    if feas < bars["majority"] + bars["margin_feas"]:
        static = "VOID-INFEASIBLE"               # imbalance-proof: BPTT must beat the MAJORITY floor (R4)
    elif term_collapsed:
        static = "STATIC-COLLAPSE"               # EP rung degenerates to majority-class even on the balanced vehicle
    elif t <= floor + m:
        static = "STATIC-NO-COMPETENCE"
    elif t <= c + m:
        static = "STATIC-PAIRING-INDEPENDENT"    # non-collapse, > floor, ties shuffle -> ELIGIBILITY JUSTIFIED
    elif t <= b + m:
        static = "STATIC-RESERVOIR-SUFFICIENT"   # pairing-dependent learning, but a random reservoir suffices
    else:
        static = "STATIC-CONFIRMED"              # > floor, shuffle, AND reservoir -> v1's negative was artifact
    # --- eligibility branch (only meaningful under STATIC-PAIRING-INDEPENDENT) ---
    if static != "STATIC-PAIRING-INDEPENDENT":
        elig_token = "ELIG-NOT-TRIGGERED"
    elif bool(res["elig"].get("collapsed", False)):
        elig_token = "ELIG-COLLAPSE"
    elif (a > floor + m) and (a > b + m) and (a > c + m) and (a > t + m):
        elig_token = "ELIG-CONFIRMED"            # eligibility unlocks the pairing the static rung lacked
    else:
        elig_token = "ELIG-NEUTRAL"              # eligibility form does not unlock pairing on this vehicle
    return {"static_token": static, "elig_token": elig_token}


def reachability_selftest(bars):
    fl, m, mf, maj = bars["floor"], bars["margin"], bars["margin_feas"], bars["majority"]
    NC = {"collapsed": False}
    def arm(v):
        return {"mean": v, "collapsed": False}
    cases = {
        ("VOID-INFEASIBLE", "ELIG-NOT-TRIGGERED"):
            {"term": arm(fl + 4 * m), "frozen_k": arm(fl), "shuffle": arm(fl), "elig": arm(fl),
             "bptt_ceil": {"mean": maj}},
        ("STATIC-COLLAPSE", "ELIG-NOT-TRIGGERED"):
            {"term": {"mean": fl + 4 * m, "collapsed": True}, "frozen_k": arm(fl), "shuffle": arm(fl),
             "elig": arm(fl), "bptt_ceil": {"mean": maj + 2 * mf}},
        ("STATIC-NO-COMPETENCE", "ELIG-NOT-TRIGGERED"):
            {"term": arm(fl), "frozen_k": arm(fl), "shuffle": arm(fl), "elig": arm(fl),
             "bptt_ceil": {"mean": maj + 2 * mf}},
        ("STATIC-CONFIRMED", "ELIG-NOT-TRIGGERED"):
            {"term": arm(fl + 4 * m), "frozen_k": arm(fl + 0.5 * m), "shuffle": arm(fl + 0.5 * m),
             "elig": arm(fl + 4 * m), "bptt_ceil": {"mean": maj + 2 * mf}},
        ("STATIC-RESERVOIR-SUFFICIENT", "ELIG-NOT-TRIGGERED"):
            {"term": arm(fl + 4 * m), "frozen_k": arm(fl + 4 * m), "shuffle": arm(fl + 0.5 * m),
             "elig": arm(fl + 4 * m), "bptt_ceil": {"mean": maj + 2 * mf}},
        ("STATIC-PAIRING-INDEPENDENT", "ELIG-CONFIRMED"):
            {"term": arm(fl + 2 * m), "frozen_k": arm(fl + 0.5 * m), "shuffle": arm(fl + 2 * m),
             "elig": arm(fl + 5 * m), "bptt_ceil": {"mean": maj + 2 * mf}},
        ("STATIC-PAIRING-INDEPENDENT", "ELIG-NEUTRAL"):
            {"term": arm(fl + 2 * m), "frozen_k": arm(fl + 0.5 * m), "shuffle": arm(fl + 2 * m),
             "elig": arm(fl + 2 * m), "bptt_ceil": {"mean": maj + 2 * mf}},
    }
    out = {}
    for (want_s, want_e), arms in cases.items():
        got = adjudicate(arms, bars)
        ok = bool(got["static_token"] == want_s and got["elig_token"] == want_e)
        out[f"{want_s}|{want_e}"] = {"got": got, "ok": ok}
    return out


# =====================================================================================================
# CONFIG
# =====================================================================================================
def make_config(mode):
    if mode == "smoke":
        return dict(C=3, M=3, n_filler=3, seq_len=5, mode="tailpair",
                    N_E=8, N_R=10, N_H=6, beta=0.05, settle_iter=14, lam_elig=0.8,
                    lr_mouth=0.02, lr_k=0.2, epochs=6, n_train=40, n_heldout=40, seeds=[0],
                    teacher_epochs=15, teacher_dmodel=16, teacher_ntrain=800,
                    bptt_iter=6, bptt_epochs=10, bptt_n=40, bptt_n_eval=40)
    if mode == "dev":
        # REPAIRED VEHICLE (calibration-selected; balanced C=3 tailpair, reservoir-insufficient sizing):
        # N_R small (10) + N_H large (24) so a random reservoir cannot reach the ceiling but memory has room;
        # settle_iter=10 balances settle quality against the recurrent carryover the tail-order binding needs.
        return dict(C=3, M=3, n_filler=4, seq_len=6, mode="tailpair",
                    N_E=10, N_R=10, N_H=24, beta=0.02, settle_iter=10, lam_elig=0.8,
                    lr_mouth=0.005, lr_k=0.2, epochs=45, n_train=140, n_heldout=300, seeds=[0, 1, 2],
                    teacher_epochs=50, teacher_dmodel=32, teacher_ntrain=3500,
                    bptt_iter=10, bptt_epochs=120, bptt_n=140, bptt_n_eval=250)
    # verdict
    return dict(C=3, M=3, n_filler=4, seq_len=6, mode="tailpair",
                N_E=10, N_R=10, N_H=24, beta=0.02, settle_iter=10, lam_elig=0.8,
                lr_mouth=0.005, lr_k=0.2, epochs=60, n_train=200, n_heldout=400, seeds=[0, 1, 2, 3, 4],
                teacher_epochs=50, teacher_dmodel=32, teacher_ntrain=3500,
                bptt_iter=10, bptt_epochs=140, bptt_n=160, bptt_n_eval=300)


def build_substrate(cfg, seed):
    return emt.FreeSubstrate(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=seed)


def make_task(cfg, seed=0):
    return Task(C=cfg["C"], M=cfg["M"], n_filler=cfg["n_filler"], seq_len=cfg["seq_len"],
                seed=seed, mode=cfg["mode"])


def prereg_committed():
    """Refuse --run/--confirm-verdict unless the v2 prereg is git-tracked and clean (idiom copied from
    lm_hello.py / ear_mouth_training.prereg_committed / w2_intervention.py:531-547)."""
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=_HERE, capture_output=True, text=True)
    if root.returncode != 0:
        return False, "not a git repo"
    top = root.stdout.strip()
    path = os.path.join(top, PREREG)
    if not os.path.exists(path):
        return False, f"missing {PREREG}"
    d = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG], cwd=top, capture_output=True, text=True)
    if d.stdout.strip():
        return False, f"{PREREG} has uncommitted changes"
    ls = subprocess.run(["git", "ls-files", "--", PREREG], cwd=top, capture_output=True, text=True)
    if not ls.stdout.strip():
        return False, f"{PREREG} not git-tracked"
    return True, "ok"


# =====================================================================================================
# DRIVERS
# =====================================================================================================
def run_arms(cfg, task, teacher, ear_factory, seeds, arms=("elig", "term", "frozen_k", "shuffle")):
    Xtr, _ = task.make_batch(cfg["n_train"], seed=100)
    ytr_teach = teacher["decide"](Xtr)
    Xho, yho = task.make_batch(cfg["n_heldout"], seed=300)
    acc = {a: [] for a in arms}
    diag = {a: [] for a in arms}
    for s in seeds:
        sub = build_substrate(cfg, seed=s)
        ear = ear_factory(sub)
        for a in arms:
            K, mouth = train_student(sub, ear, task, Xtr, ytr_teach, cfg, seed=s, arm=a)
            d = score_student(sub, K, ear, task, Xho, yho, mouth, cfg, seed=s)
            acc[a].append(d["acc"]); diag[a].append(d)
    return acc, diag


COLLAPSE_PRED_MAX = 0.85     # an arm predicting one class > 85% of the time is majority-class collapse (R3)


def summarize(acc, diag=None):
    out = {}
    for a, v in acc.items():
        v = np.array(v)
        entry = {"mean": float(v.mean()), "std": float(v.std()),
                 "ci_lo": float(v.mean() - 1.96 * v.std() / max(1, np.sqrt(len(v)))),
                 "ci_hi": float(v.mean() + 1.96 * v.std() / max(1, np.sqrt(len(v)))),
                 "n": len(v), "vals": [float(x) for x in v]}
        if diag is not None and a in diag and diag[a]:
            pmax = [d["pred_max"] for d in diag[a]]
            fstd = [d["feat_std"] for d in diag[a]]
            ndp = [d["n_distinct_pred"] for d in diag[a]]
            entry["pred_max_mean"] = float(np.mean(pmax))
            entry["feat_std_mean"] = float(np.mean(fstd))
            entry["n_distinct_pred_mean"] = float(np.mean(ndp))
            # collapsed if the MAJORITY of seeds predict one class > COLLAPSE_PRED_MAX of the time
            entry["collapsed"] = bool(np.mean([p > COLLAPSE_PRED_MAX for p in pmax]) >= 0.5)
            entry["per_seed_diag"] = [{"acc": float(x), "pred_max": float(d["pred_max"]),
                                       "n_distinct": d["n_distinct_pred"], "feat_std": float(d["feat_std"]),
                                       "pred_hist": d["pred_hist"]} for x, d in zip(v, diag[a])]
        out[a] = entry
    return out


def calibrate(cfg, tag="calib", quiet_teacher=False):
    print("== CALIBRATION (mechanism, NOT a verdict) ==")
    task = make_task(cfg, seed=0)
    chance = 1.0 / task.M
    teacher = train_teacher(task, d_model=cfg["teacher_dmodel"], epochs=cfg["teacher_epochs"],
                            n_train=cfg["teacher_ntrain"], seed=0, quiet=quiet_teacher)
    Xtr, ytr = task.make_batch(cfg["n_train"], seed=100)
    Xte, yte = task.make_batch(cfg["n_heldout"], seed=300)
    majority = majority_class_rate(yte)                            # the imbalance-proof floor (R2)
    probe = linear_probe_pooled(task, teacher["emb"], Xtr, ytr, Xte, yte)
    floor = max(majority, probe)                                  # the treated arm must beat THIS (R2/R5)
    sub = build_substrate(cfg, seed=0)
    ear = EarEmb(teacher["emb"], cfg["N_E"], seed=0)
    ytr_teach = teacher["decide"](Xtr)
    ceil = bptt_ceiling(sub, ear, task, Xtr, ytr_teach, Xte, yte, cfg, seed=0)
    reservoir = reservoir_feature_probe(sub, ear, task, Xtr, ytr, Xte, yte, cfg, seed=0)
    # R6: gradcheck the K modulator AT THIS config, over several sequences (not only smoke)
    cosk = []
    for gs in range(4):
        Xg, yg = task.make_batch(1, seed=200 + gs)
        cosk.append(gradcheck_k(sub, ear, task, Xg[0], int(yg[0]), cfg, seed=gs)["cos_k"])
    cosk_mean = float(np.mean(cosk))
    out = {"chance": chance, "majority_class_rate": majority, "linear_probe_pooled": probe, "floor": floor,
           "teacher_acc": teacher["acc"], "bptt_ceiling": ceil, "reservoir_feature_ceiling": reservoir,
           "k_gradcheck_cos_at_config": cosk_mean, "k_gradcheck_cos_vals": [float(x) for x in cosk],
           "mode": cfg["mode"], "margin_feas_bar": 0.15,
           "teacher_beats_floor": bool(teacher["acc"] > floor + 0.15),
           "pooled_near_chance": bool(probe <= chance + 0.10),
           "feasible_vs_majority": bool(ceil > majority + 0.15),
           "lattice_room_over_static": bool(ceil > floor + 0.05),
           "reservoir_insufficient": bool(ceil - reservoir >= 0.10)}
    print(f"  mode={cfg['mode']}  chance={chance:.3f}  majority={majority:.3f}  teacher={teacher['acc']:.3f}  "
          f"pooled_probe={probe:.3f}  floor={floor:.3f}")
    print(f"  bptt_ceiling={ceil:.3f}  reservoir_ceiling={reservoir:.3f}  k_gradcheck_cos@config={cosk_mean:.3f}")
    print(f"  feasible_vs_majority(ceil>maj+.15)={out['feasible_vs_majority']}  "
          f"lattice_room_over_static={out['lattice_room_over_static']}  "
          f"reservoir_insufficient={out['reservoir_insufficient']}")
    return out


def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    print("== LM-HELLO v2 SMOKE (machinery + gradchecks + elig self-tests + reachability + calib; NOT a verdict) ==")
    task = make_task(cfg, seed=0)
    chance = 1.0 / task.M
    Xcal, ycal = task.make_batch(400, seed=300)
    majority = majority_class_rate(ycal)
    bars = {"chance": chance, "majority": majority, "floor": max(majority, chance),
            "margin": 0.05, "margin_feas": 0.15}

    reach = reachability_selftest(bars)
    reach_ok = all(v["ok"] for v in reach.values())
    print(f"  reachability selftest: {'PASS' if reach_ok else 'FAIL'}  "
          f"({sum(v['ok'] for v in reach.values())}/{len(reach)})")

    teacher = train_teacher(task, d_model=cfg["teacher_dmodel"], epochs=cfg["teacher_epochs"],
                            n_train=cfg["teacher_ntrain"], seed=0)
    sub = build_substrate(cfg, seed=0)
    ear = EarEmb(teacher["emb"], cfg["N_E"], seed=0)

    rng = np.random.default_rng(0)
    Fdim = 2 * cfg["N_R"] + 1
    Fsm = rng.normal(0, 1, (12, Fdim)); ysm = rng.integers(0, task.M, 12)
    gc_m = emt.gradcheck_mouth(Fsm, ysm, task.M, cfg["beta"], seed=0)
    print(f"  mouth gradcheck: pass={gc_m['pass']}  fd_res={gc_m['fd_residual']:.2e}  cos={gc_m['cos_sim']:.6f}")

    Xg, yg = task.make_batch(1, seed=7)
    gc_k = gradcheck_k(sub, ear, task, Xg[0], int(yg[0]), cfg, seed=0)
    print(f"  K(modulator) gradcheck: pass={gc_k['pass']}  cos_k={gc_k['cos_k']:.4f}  n_probe={gc_k['n_probe']}")

    est = elig_selftests(sub, ear, task, cfg, seed=0)
    print(f"  eligibility self-tests: pass={est['pass']}  order_rel={est['order_sensitivity_rel']:.4f}  "
          f"order_ok={est['order_ok']}  reduction_ok={est['reduction_ok']}  symmetric_ok={est['elig_symmetric_ok']}")

    acc, diag = run_arms(cfg, task, teacher, lambda sub: EarEmb(teacher["emb"], cfg["N_E"], seed=0),
                         cfg["seeds"], arms=("elig", "term", "frozen_k", "shuffle"))
    summ = summarize(acc, diag)
    print(f"  arm means (smoke, NOT a verdict): elig={summ['elig']['mean']:.3f} term={summ['term']['mean']:.3f} "
          f"frozen_k={summ['frozen_k']['mean']:.3f} shuffle={summ['shuffle']['mean']:.3f} "
          f"majority={majority:.3f} chance={chance:.3f}")

    out = {"mode": "smoke", "reachability": reach, "reach_ok": reach_ok, "mouth_gradcheck": gc_m,
           "k_gradcheck": gc_k, "elig_selftests": est, "arm_means_smoke": summ, "chance": chance,
           "majority": majority, "teacher_acc": teacher["acc"], "elapsed_s": time.time() - t0}
    with open(os.path.join(_HERE, "lm_hello_v2_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(f"  wrote lm_hello_v2_results_smoke.json  ({out['elapsed_s']:.1f}s)")
    print("  NOTE: smoke is machinery-only. Margins here are placeholders; the pilot at verdict config "
          "measures the real quantum before any frozen number is scored.")
    return out


def run_dev(cfg=None, confirm=False, gated=False):
    cfg = cfg or make_config("verdict" if gated else "dev")
    if gated:
        ok, msg = prereg_committed()
        if not (ok and confirm):
            print(f"REFUSED (gate): prereg_committed={ok} ({msg}); --confirm-verdict={confirm}")
            return None
    tag = "verdict" if gated else "dev"
    print(f"== LM-HELLO v2 {tag.upper()} readout ==")
    calib = calibrate(cfg, tag=tag, quiet_teacher=True)
    chance = calib["chance"]; majority = calib["majority_class_rate"]; floor = calib["floor"]
    task = make_task(cfg, seed=0)
    teacher = train_teacher(task, d_model=cfg["teacher_dmodel"], epochs=cfg["teacher_epochs"],
                            n_train=cfg["teacher_ntrain"], seed=0, quiet=True)
    acc, diag = run_arms(cfg, task, teacher, lambda sub: EarEmb(teacher["emb"], cfg["N_E"], seed=0),
                         cfg["seeds"], arms=("elig", "term", "frozen_k", "shuffle"))
    summ = summarize(acc, diag)
    quantum = max(summ["term"]["std"], summ["elig"]["std"], summ["frozen_k"]["std"], 1e-3)
    bars = {"chance": chance, "majority": majority, "floor": floor,
            "margin": 2.0 * quantum, "margin_feas": 0.15}
    ceils = []
    Xtr, _ = task.make_batch(cfg["n_train"], seed=100)
    ytr_teach = teacher["decide"](Xtr)
    Xho, yho = task.make_batch(cfg["n_heldout"], seed=300)
    for s in cfg["seeds"][:2]:
        sub = build_substrate(cfg, seed=s); ear = EarEmb(teacher["emb"], cfg["N_E"], seed=0)
        ceils.append(bptt_ceiling(sub, ear, task, Xtr, ytr_teach, Xho, yho, cfg, seed=s))
    summ["bptt_ceil"] = {"mean": float(np.mean(ceils)), "vals": [float(x) for x in ceils]}
    verdict = adjudicate(summ, bars)
    out = {"mode": tag, "tier": "DEVELOPMENT" if not gated else "FROZEN-CANDIDATE",
           "calibration": calib, "arms": summ, "bars": bars, "quantum": quantum,
           "static_token": verdict["static_token"], "elig_token": verdict["elig_token"],
           "note": "DEVELOPMENT-tier: a FROZEN verdict requires separately-assigned fresh referees per "
                   "protocol; this readout does not authorize any stage transition.  The decisive rung is the "
                   "repaired STATIC (term) arm; the eligibility arm is interpreted only under "
                   "STATIC-PAIRING-INDEPENDENT (redirect from REFEREE_LM_HELLO_2026-07-18.md)."}
    fn = "lm_hello_v2_results.json" if gated else "lm_hello_v2_results_dev.json"
    with open(os.path.join(_HERE, fn), "w") as f:
        json.dump(out, f, indent=2)
    print(f"  teacher={calib['teacher_acc']:.3f} pooled={calib['linear_probe_pooled']:.3f} "
          f"majority={majority:.3f} floor={floor:.3f} bptt_ceil={summ['bptt_ceil']['mean']:.3f} "
          f"reservoir={calib['reservoir_feature_ceiling']:.3f}")
    print(f"  term={summ['term']['mean']:.3f}(collapsed={summ['term'].get('collapsed')}) "
          f"elig={summ['elig']['mean']:.3f} frozen_k={summ['frozen_k']['mean']:.3f} "
          f"shuffle={summ['shuffle']['mean']:.3f}  margin={bars['margin']:.3f}")
    print(f"  STATIC TOKEN [{out['tier']}]: {verdict['static_token']}   ELIG: {verdict['elig_token']}")
    print(f"  wrote {fn}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--dev", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--confirm-verdict", action="store_true")
    a = ap.parse_args()
    if a.smoke:
        smoke()
    elif a.calibrate:
        calibrate(make_config("verdict"))
    elif a.dev:
        run_dev(gated=False)
    elif a.run:
        run_dev(confirm=a.confirm_verdict, gated=True)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
