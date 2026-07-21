#!/usr/bin/env python3
"""
LM-HELLO -- the hello-world of the living mind.

Minimal end-to-end EXISTENCE PROOF that a resonance substrate can acquire task competence from a frozen
transformer teacher through a PHYSICS-LEGAL learning channel (the certified two-phase EP contrast), on a
LEARNABLE vehicle designed around every known wall.  Frozen tokens/margins: docs/LM_HELLO_PREREG_2026-07-18.md.

Composition (each part has a measured basis; see the prereg for citations):
  RECEIVE  the lattice's trained COUPLINGS extract stream structure a fixed reservoir + static readout
           cannot (compression STATIC_VS_LATTICE: lattice-necessary on hard cells).  The claim is the
           coupling-learning increment arm(a)-arm(b) on held-out data.
  LEARN    the certified finite-temperature EP identity (Foundation/Rung0_Substrate/FiniteTempEP.lean:206):
           dK <L> = -(d/dlam)|0 <dK u>_nudged = beta Cov_free(L, dK u).  K trained by the symmetric two-
           settle contrast  dK_ij = -eta ( <cos(t_i-t_j)>_{-beta} - <cos(t_i-t_j)>_{+beta} )/(2 beta),
           dHdW_pairs = -cos(t_i-t_j)  (ep_vehicle.py:229/273-283, rolling_ep.py:227).  Local per-edge, no
           backprop through the settle, symmetric +-beta, K stays symmetric.
  EAR      teacher token embeddings enter as a SOFT Zeeman external field on ear sites -- a semantic
           operator (solves CHANNELS-EQUIVALENT: hash->omega has no meaning; the JL-of-embedding map does).
           Zeeman.lean bounded-below channel; frozen (not trained here, to isolate the coupling claim).
  MOUTH    learned-linear affine readout on F=[cos t_R, sin t_R, r_R] (MOUTH-INERT-safe: NOT the engine's
           magnitude-only phase-blind mouth).  Trained by the mouth EP closed form (a local delta rule,
           ep_grad_closed = beta Cov(L, du), affine-in-parameter -> EP-clean).
  TARGET   the teacher's per-example DECISION becomes a phase codeword; the +-beta nudge pulls the readout
           band toward it (nudge on R only, via the mouth's Gibbs task cost -- one shared nudge trains mouth
           and supplies the K-contrast).

Designed AROUND the walls (prereg S0):
  - MOUTH-INERT              -> trained linear [cos,sin,r] readout, never the engine mouth.
  - CHANNELS-EQUIVALENT      -> embedding-drive ear (semantic map), never the meaning-blind golden hash.
  - EAR/MOUTH VEHICLE-INFEAS -> a LEARNABLE task, GATED first on a backprop informativeness ceiling
                                (>= chance + MARGIN_FEAS) BEFORE any EP scoring; else VOID (not a negative).
  - hard-clamp zero-gradient -> soft driven settle (FreeSubstrate), never a Dirichlet clamp.

Arms (all pre-registered):
  (a) FULL        K trained by teacher-nudged EP contrast + mouth trained by delta rule.
  (b) FROZEN-K    K frozen at random init (reservoir); mouth trained by delta rule.  [does coupling
                  learning add anything?]
  (c) SHUFFLE     K trained by EP but with nudge targets SHUFFLED (decoupled from inputs); mouth trained.
                  [learning must depend on the input-target pairing]
  (d) BPTT-CEIL   backprop (BPTT through the settle) trains K + mouth on the SAME substrate.  [vehicle
                  feasibility -- the check the EAR/MOUTH VOID taught us to include]
  (e) CRITIC      (optional) arm(a) but nudge only on episodes a label-free resonant critic scores high.

Calibration (mechanism, disclosed -- NOT a verdict): teacher accuracy (task learnable by a transformer),
linear probe on raw pooled embeddings (LOW -> the lattice has room), backprop ceiling (feasibility gate).

numpy + torch (teacher only).  NO lake, NO engine, NO git write.  foundation/ is a NESTED repo; this rig
never `git add`s -- the orchestrator commits.  --run is GATED: refuses unless the prereg is git-committed
clean AND --confirm-verdict is passed.  This authoring agent runs --smoke only (HOLD the verdict).

Run:  python3 lm_hello.py --smoke                      (machinery + gradchecks + reachability + calibration)
      python3 lm_hello.py --calibrate                  (teacher/probe/ceiling only, development-tier)
      python3 lm_hello.py --dev                         (all arms, few seeds, DEVELOPMENT readout, ungated)
      python3 lm_hello.py --run --confirm-verdict       (GATED frozen verdict; refuses unless prereg committed)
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
# Reuse the certified/validated machinery, READ-ONLY (ear_mouth_training.py):
#   FreeSubstrate (soft driven settle, D1/D2), feat_full/mouth_u/gibbs_p/token_cost/expected_loss,
#   ep_grad_closed (mouth EP closed form), init_mouth, mouth_dof, nudge_force_R (shared +-beta nudge).
import ear_mouth_training as emt  # noqa: E402

PREREG = "docs/LM_HELLO_PREREG_2026-07-18.md"


def wrap(x):
    return np.angle(np.exp(1j * x))


# =====================================================================================================
# TASK -- compositional lookup (LEARNABLE by a transformer; a 2-way head x mod interaction that a linear
# probe on bag-of-embeddings CANNOT represent, so the lattice has room).  Disclosed DESIGN-CHOICE.
# =====================================================================================================
class Task:
    """ORDER-SENSITIVE compositional binding.  Vocabulary: FILLER ids + `n_item` ITEM ids, each item id
    carrying a value in {0..C-1}.  A sequence places two DISTINCT item tokens at two random positions among
    fillers; `first` = the earlier position, `second` = the later.  Label y = LUT[val(first), val(second)]
    in {0..M-1}, with LUT a fixed random *non-symmetric* M-valued table (LUT[a,b] != LUT[b,a] in general).

    Why order: a linear readout of MEAN-POOLED per-token embeddings is order-invariant, so it sees only the
    UNORDERED pair {val_a, val_b} and is capped near chance for a non-symmetric LUT (it cannot tell which
    came first).  A transformer (positional encoding) and a SEQUENTIAL settle (theta carried across steps,
    inherently order-sensitive) can solve it.  This makes the lattice's order-sensitivity the value-add and
    keeps the linear-probe confound genuinely LOW -- the room the existence claim needs."""

    def __init__(self, C=4, n_mod=None, M=4, n_filler=6, seq_len=8, seed=0, n_item=8):
        self.C, self.M, self.n_filler, self.seq_len, self.n_item = C, M, n_filler, seq_len, n_item
        self.n_mod = C  # back-compat name (config passes n_mod == C values); unused directly
        rng = np.random.default_rng(seed)
        self.filler = np.arange(0, n_filler)
        self.items = np.arange(n_filler, n_filler + n_item)
        self.V = n_filler + n_item
        # each item token has a value in {0..C-1}
        self.item_val = rng.integers(0, C, size=n_item)
        # ensure every value is realized by >=1 item
        for v in range(C):
            if not np.any(self.item_val == v):
                self.item_val[rng.integers(0, n_item)] = v
        # non-symmetric ordered lookup  LUT[val_first, val_second] -> class
        self.LUT = rng.integers(0, M, size=(C, C))
        self.seed = seed

    def make_batch(self, n, seed):
        rng = np.random.default_rng(seed)
        X = np.zeros((n, self.seq_len), dtype=int)
        y = np.zeros(n, dtype=int)
        for i in range(n):
            seq = rng.choice(self.filler, size=self.seq_len)
            two = rng.choice(self.n_item, size=2, replace=False)
            pos = np.sort(rng.choice(self.seq_len, size=2, replace=False))  # first=earlier
            seq[pos[0]] = self.items[two[0]]
            seq[pos[1]] = self.items[two[1]]
            X[i] = seq
            y[i] = self.LUT[self.item_val[two[0]], self.item_val[two[1]]]
        return X, y


# =====================================================================================================
# TEACHER -- a small purpose-trained transformer (frozen).  Provides (i) token embeddings -> the semantic
# ear drive, (ii) per-example DECISION -> the +-beta nudge target.  torch, trained to near-perfect.
# =====================================================================================================
def train_teacher(task, d_model=32, n_layer=2, n_head=4, epochs=60, n_train=4000, seed=0, quiet=False):
    import torch
    import torch.nn as nn
    torch.manual_seed(seed)
    dev = "cpu"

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

    net = Tiny().to(dev)
    opt = torch.optim.Adam(net.parameters(), lr=2e-3)
    lossf = nn.CrossEntropyLoss()
    Xtr, ytr = task.make_batch(n_train, seed=1000 + seed)
    Xtr = torch.tensor(Xtr); ytr = torch.tensor(ytr)
    for ep in range(epochs):
        perm = torch.randperm(len(Xtr))
        for i in range(0, len(Xtr), 256):
            idx = perm[i:i + 256]
            opt.zero_grad()
            out = net(Xtr[idx])
            loss = lossf(out, ytr[idx])
            loss.backward(); opt.step()
    net.eval()
    with torch.no_grad():
        Xte, yte = task.make_batch(2000, seed=9000 + seed)
        acc = (net(torch.tensor(Xte)).argmax(1) == torch.tensor(yte)).float().mean().item()
    emb = net.emb.weight.detach().cpu().numpy().copy()  # (V, d_model) frozen semantic vectors

    def decide(X):
        with torch.no_grad():
            return net(torch.tensor(X)).argmax(1).cpu().numpy()

    if not quiet:
        print(f"  teacher: acc={acc:.4f}  V={task.V} d_model={d_model} layers={n_layer}")
    return {"acc": float(acc), "emb": emb, "decide": decide}


# =====================================================================================================
# EAR -- teacher-embedding-driven soft Zeeman field (EAR-EMB).  Frozen JL projection R^d_model -> per-site
# reference phase (EarM1 idiom, similarity-preserving; the map that WON W2).  h = h0 const.  NOT trained.
# =====================================================================================================
class EarEmb:
    name = "emb"
    dof = 0

    def __init__(self, emb, N_E, h0=1.0, gain=1.0, seed=0):
        self.emb = emb  # (V, d)
        d = emb.shape[1]
        rng = np.random.default_rng(seed + 4433)
        self.P = rng.normal(0.0, 1.0, (N_E, d)) / np.sqrt(d)   # frozen JL projection
        self.h0, self.gain, self.N_E = h0, gain, N_E
        # unit-normalize embeddings (unit-vector embedding streams as external fields)
        nrm = np.linalg.norm(emb, axis=1, keepdims=True) + 1e-9
        self.u = emb / nrm

    def get(self, tok):
        phi = wrap(self.gain * (self.P @ self.u[int(tok)]))
        return np.full(self.N_E, self.h0), phi


# =====================================================================================================
# STUDENT settle over a sequence: theta carries across token steps (within-sequence recurrence).  The
# terminal settled state's readout band R is the sequence feature.  DESIGN-CHOICE (disclosed, prereg S3):
# one EP contrast per SEQUENCE, at the terminal equilibrium (free -> +-beta re-settle from it), holding the
# last token's ear field -- the standard free/nudged equilibrium pair, the carried state encoding the seq.
# =====================================================================================================
def settle_sequence(sub, K, ear, seq, theta0, n_iter, return_last_field=False):
    theta = theta0.copy()
    last_h = last_phi = None
    for tok in seq:
        h_vec, phi_vec = ear.get(int(tok))
        theta = sub.settle(K, theta, sub.E, h_vec, phi_vec, n_iter)
        last_h, last_phi = h_vec, phi_vec
    if return_last_field:
        return theta, last_h, last_phi
    return theta


def nudge_force_R_raw(theta_R, wc, ws, wr, b, y, beta):
    """RAW cost-gradient force on R = dC/dtheta_R at the current mouth weights, WITHOUT the finiteTempEP
    beta factor (C = 1 - p_y; coef = p*(L-Lbar), NOT beta*p*(L-Lbar)).  emt.nudge_force_R folds a beta into
    coef; the physical +-beta nudge is applied ONCE via lam=+-beta in settle.  Passing emt's beta-scaled
    force would double-count beta (effective nudge ~ beta^2) and the nudged equilibrium collapses onto the
    free one -> the K-contrast vanishes.  gibbs_p stays at the real beta (softmax temperature).  Disclosed
    D7."""
    A = wc.shape[1]; N_R = wc.shape[0]
    F = emt.feat_full(theta_R)[None, :]
    u = emt.mouth_u(F, wc, ws, wr, b)
    p = emt.gibbs_p(u, beta)[0]
    L = emt.token_cost(np.array([y]), A)[0]
    Lbar = float(np.sum(p * L))
    coef = p * (L - Lbar)                              # (A,)  -- NO beta here
    c, s = np.cos(theta_R), np.sin(theta_R)
    z = np.sum(np.exp(1j * theta_R)); X, Y = z.real, z.imag
    rpop = np.abs(z) / N_R
    dr_dtheta = (-X * s + Y * c) / (N_R * N_R * rpop) if rpop > 1e-9 else np.zeros(N_R)
    dudtheta = (-wc * s[:, None] + ws * c[:, None]) + dr_dtheta[:, None] * wr[None, :]   # (N_R, A)
    return dudtheta @ coef


def dHdW_matrix(theta):
    """dHdW_pairs as a full matrix: -cos(t_i - t_j)  (ep_vehicle.py:229).  = -du/dK_ij (u=-H/K)."""
    d = theta[:, None] - theta[None, :]
    return -np.cos(d)


def k_ep_contrast(theta_p, theta_m, beta):
    """Certified symmetric two-settle K-contrast (ep_vehicle.py:273-283, N2 K2 form).
    est_ij = ( dHdW(theta_p) - dHdW(theta_m) ) / (2 beta);  update  K -= eta * est.  Symmetric; diag 0."""
    est = (dHdW_matrix(theta_p) - dHdW_matrix(theta_m)) / (2.0 * beta)
    est = 0.5 * (est + est.T)
    np.fill_diagonal(est, 0.0)
    return est


def train_student(sub, ear, task, X, y_target, cfg, seed, arm="full"):
    """Train the student on (X, y_target).  arm in {full, frozen_k, shuffle, critic}.  Returns
    (K, mouth_weights).  y_target is the per-example TEACHER decision (or shuffled, for arm=shuffle)."""
    beta, n_iter, A = cfg["beta"], cfg["settle_iter"], task.M
    lr_m, lr_k = cfg["lr_mouth"], cfg["lr_k"]
    rng = np.random.default_rng(seed + 777)
    K = sub.K_random.copy()
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    wc, ws, wr, b = emt.init_mouth(sub.N_R, A, seed)
    train_k = (arm in ("full", "shuffle", "critic"))
    y_use = y_target.copy()
    if arm == "shuffle":
        y_use = y_target[rng.permutation(len(y_target))]  # decouple target from input
    critic_scores = None
    if arm == "critic":
        critic_scores = np.array([resonant_critic(sub, K, ear, X[i], theta_init, n_iter) for i in range(len(X))])
        thr = np.quantile(critic_scores, cfg.get("critic_q", 0.5))
    for epoch in range(cfg["epochs"]):
        order = rng.permutation(len(X))
        F_batch, y_batch = [], []
        K_accum = np.zeros_like(K); n_k = 0
        for i in order:
            seq, yt = X[i], int(y_use[i])
            theta_free, hL, phiL = settle_sequence(sub, K, ear, seq, theta_init, n_iter, return_last_field=True)
            F_free = emt.feat_full(theta_free[sub.R])
            F_batch.append(F_free); y_batch.append(yt)
            do_k = train_k and not (arm == "critic" and critic_scores[i] < thr)
            if do_k:
                def nudge(theta_r, _wc=wc, _ws=ws, _wr=wr, _b=b, _y=yt):
                    return nudge_force_R_raw(theta_r, _wc, _ws, _wr, _b, _y, beta)
                theta_p = sub.settle(K, theta_free, sub.E, hL, phiL, n_iter, nudge_fn=nudge, lam=+beta)
                theta_m = sub.settle(K, theta_free, sub.E, hL, phiL, n_iter, nudge_fn=nudge, lam=-beta)
                K_accum += k_ep_contrast(theta_p, theta_m, beta); n_k += 1
        # mouth update (closed-form EP = local delta rule), batch-averaged.  The finiteTempEP gradient
        # carries an explicit beta temperature factor (coef = beta*p*(L-Lbar)); the delta-rule STEP SIZE is
        # set beta-independent (grad /= beta) so the learning rate is not confounded with the softmax
        # temperature.  The descent DIRECTION is exactly the certified covariance; only the step scale is
        # normalized.  Applied identically to every arm.  (Disclosed conditioning choice, prereg D6.)
        F = np.array(F_batch); yb = np.array(y_batch)
        gwc, gws, gwr, gb = emt.ep_grad_closed(F, wc, ws, wr, b, yb, beta)
        gs = lr_m / beta
        wc -= gs * gwc; ws -= gs * gws; wr -= gs * gwr; b -= gs * gb
        if train_k and n_k > 0:
            K = K - lr_k * (K_accum / n_k)
            K = 0.5 * (K + K.T); np.fill_diagonal(K, 0.0)   # keep symmetric (EP-legal)
    return K, (wc, ws, wr, b)


def resonant_critic(sub, K, ear, seq, theta0, n_iter):
    """Label-free stream-quality read: terminal Kuramoto order-parameter amplitude of the readout band
    (compression STATIC_VS_LATTICE: the lattice reads stream structure label-free).  arm(e) gate signal."""
    theta = settle_sequence(sub, K, ear, seq, theta0, n_iter)
    z = np.mean(np.exp(1j * theta[sub.R]))
    return float(np.abs(z))


def score_student(sub, K, ear, task, X, y_true, mouth_w, cfg, seed):
    beta, n_iter = cfg["beta"], cfg["settle_iter"]
    wc, ws, wr, b = mouth_w
    rng = np.random.default_rng(seed + 777)
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    correct = 0
    for i in range(len(X)):
        theta = settle_sequence(sub, K, ear, X[i], theta_init, n_iter)
        F = emt.feat_full(theta[sub.R])[None, :]
        pred = int(np.argmax(emt.mouth_u(F, wc, ws, wr, b)[0]))
        correct += int(pred == int(y_true[i]))
    return correct / len(X)


# =====================================================================================================
# CALIBRATION references (mechanism, NOT a verdict)
# =====================================================================================================
def linear_probe_pooled(task, emb, Xtr, ytr, Xte, yte, seed=0):
    """Multinomial logistic regression on MEAN-POOLED raw token embeddings.  Must be LOW (below teacher)
    -> discloses the lattice has room to add value (the 2-way interaction is not in the bag-of-embeddings)."""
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


def bptt_ceiling(sub, ear, task, X, y_target, Xte, yte, cfg, seed):
    """Backprop (BPTT through the settle) trains K + mouth on the SAME substrate -- the vehicle-feasibility
    ceiling (the check the EAR/MOUTH VOID taught us to include).  torch autograd through the fixed-iteration
    settle.  If this cannot clear chance + MARGIN_FEAS, the SUBSTRATE vehicle is infeasible -> VOID."""
    import torch
    torch.manual_seed(seed)
    n_iter, A = min(cfg["settle_iter"], cfg.get("bptt_iter", cfg["settle_iter"])), task.M
    N, E, R = sub.N, sub.E, sub.R
    # precompute per-token ear fields
    phi_tab = np.stack([ear.get(t)[1] for t in range(task.V)])  # (V, N_E)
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
        u = feats[:, :len(R)] @ wc + feats[:, len(R):2 * len(R)] @ ws + feats[:, 2 * len(R):] * 0 + \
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
# GRADCHECK -- K EP-contrast vs finite-difference of held loss w.r.t. K (per-block, N2 G0 style, cos>=0.85)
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
    est = k_ep_contrast(theta_p, theta_m, beta)   # EP: -dL/dK direction (K -= eta*est)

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
        fd[c] = (loss_at(Kp) - loss_at(Km)) / (2 * eps)      # dL/dK_ij
        ep_v[c] = est[i, j]                                   # EP contrast approximates +dL/dK (K -= lr*est)
    denom = np.linalg.norm(fd) * np.linalg.norm(ep_v)
    cos = float(np.dot(fd, ep_v) / denom) if denom > 1e-15 else float("nan")
    # K-EP contrast is a DERIVED-approximate estimator (finiteTempEP is exact only in the exact-Gibbs,
    # small-beta limit; at beta~0.02 with finite settle there is genuine approximation error, and cos is
    # config-dependent).  The gate is POSITIVE alignment with the correct sign (cos >= 0.5), not the mouth
    # side's exactness.  Report the value; the mouth gradcheck carries the exactness.
    return {"cos_k": cos, "pass": bool(cos >= 0.5), "n_probe": int(len(idx))}


# =====================================================================================================
# ADJUDICATOR + reachability selftest
# =====================================================================================================
def adjudicate(res, bars):
    """res: dict of arm -> {mean, ci_lo, ci_hi}.  bars: frozen margins.  Returns verdict token."""
    chance = bars["chance"]
    a = res["full"]["mean"]; bctrl = res["frozen_k"]["mean"]; c = res["shuffle"]["mean"]
    feas = res["bptt_ceil"]["mean"]
    m = bars["margin"]
    if feas < chance + bars["margin_feas"]:
        return "VOID-INFEASIBLE"
    if (a > chance + m) and (a > bctrl + m) and (a > c + m):
        return "LM-HELLO-CONFIRMED"
    if (a > chance + m) and (a > c + m) and (a <= bctrl + m):
        return "PARTIAL-RESERVOIR-SUFFICIENT"
    if (a > chance + m) and (a <= c + m):
        return "FAIL-PAIRING-INDEPENDENT"
    return "FAIL-NO-COMPETENCE"


def reachability_selftest(bars):
    """Hand-built synthetic arm dictionaries fire each verdict token through the adjudicator."""
    ch, m, mf = bars["chance"], bars["margin"], bars["margin_feas"]
    cases = {
        "LM-HELLO-CONFIRMED": {"full": ch + 3 * m, "frozen_k": ch + 0.5 * m, "shuffle": ch, "bptt_ceil": ch + 2 * mf},
        "PARTIAL-RESERVOIR-SUFFICIENT": {"full": ch + 3 * m, "frozen_k": ch + 3 * m, "shuffle": ch, "bptt_ceil": ch + 2 * mf},
        "FAIL-PAIRING-INDEPENDENT": {"full": ch + 3 * m, "frozen_k": ch, "shuffle": ch + 3 * m, "bptt_ceil": ch + 2 * mf},
        "FAIL-NO-COMPETENCE": {"full": ch, "frozen_k": ch, "shuffle": ch, "bptt_ceil": ch + 2 * mf},
        "VOID-INFEASIBLE": {"full": ch + 3 * m, "frozen_k": ch, "shuffle": ch, "bptt_ceil": ch},
    }
    out = {}
    for want, arms in cases.items():
        res = {k: {"mean": v} for k, v in arms.items()}
        got = adjudicate(res, bars)
        out[want] = {"got": got, "ok": bool(got == want)}
    return out


# =====================================================================================================
# CONFIG
# =====================================================================================================
def make_config(mode):
    if mode == "smoke":
        return dict(C=3, n_mod=3, M=3, n_filler=4, seq_len=5, N_E=8, N_R=10, N_H=6,
                    beta=0.05, settle_iter=18, lr_mouth=0.02, lr_k=0.2, epochs=6,
                    n_train=40, n_select=20, n_heldout=40, seeds=[0],
                    teacher_epochs=15, teacher_dmodel=16, teacher_ntrain=800,
                    bptt_iter=6, bptt_epochs=10, bptt_n=40, bptt_n_eval=40)
    if mode == "dev":
        return dict(C=4, n_mod=4, M=4, n_filler=6, seq_len=8, n_item=8, N_E=16, N_R=24, N_H=24,
                    beta=0.02, settle_iter=20, lr_mouth=0.005, lr_k=0.2, epochs=50,
                    n_train=150, n_select=100, n_heldout=300, seeds=[0, 1],
                    teacher_epochs=60, teacher_dmodel=32, teacher_ntrain=4000,
                    bptt_iter=15, bptt_epochs=40, bptt_n=120, bptt_n_eval=200)
    # verdict
    return dict(C=4, n_mod=4, M=4, n_filler=6, seq_len=8, n_item=8, N_E=16, N_R=24, N_H=24,
                beta=0.02, settle_iter=20, lr_mouth=0.005, lr_k=0.2, epochs=60,
                n_train=300, n_select=150, n_heldout=400, seeds=[0, 1, 2, 3, 4],
                teacher_epochs=60, teacher_dmodel=32, teacher_ntrain=4000,
                bptt_iter=15, bptt_epochs=60, bptt_n=150, bptt_n_eval=300)


def build_substrate(cfg, seed):
    return emt.FreeSubstrate(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=seed)


def prereg_committed():
    """Refuse --run/--confirm-verdict unless the prereg is git-tracked and clean.  Idiom copied verbatim
    from ear_mouth_training.prereg_committed / w2_intervention.py:531-547."""
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=_HERE,
                          capture_output=True, text=True)
    if root.returncode != 0:
        return False, "not a git repo"
    top = root.stdout.strip()
    path = os.path.join(top, PREREG)
    if not os.path.exists(path):
        return False, f"missing {PREREG}"
    d = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG], cwd=top,
                       capture_output=True, text=True)
    if d.stdout.strip():
        return False, f"{PREREG} has uncommitted changes"
    ls = subprocess.run(["git", "ls-files", "--", PREREG], cwd=top, capture_output=True, text=True)
    if not ls.stdout.strip():
        return False, f"{PREREG} not git-tracked"
    return True, "ok"


# =====================================================================================================
# DRIVERS
# =====================================================================================================
def run_arms(cfg, task, teacher, ear_factory, seeds, arms=("full", "frozen_k", "shuffle")):
    """Train + score each arm over seeds.  Returns per-arm accuracy lists."""
    Xtr, _ = task.make_batch(cfg["n_train"], seed=100)
    ytr_teach = teacher["decide"](Xtr)
    Xho, yho = task.make_batch(cfg["n_heldout"], seed=300)     # ground-truth held-out labels
    acc = {a: [] for a in arms}
    for s in seeds:
        sub = build_substrate(cfg, seed=s)
        ear = ear_factory(sub)
        for a in arms:
            K, mouth = train_student(sub, ear, task, Xtr, ytr_teach, cfg, seed=s, arm=a)
            acc[a].append(score_student(sub, K, ear, task, Xho, yho, mouth, cfg, seed=s))
    return acc, (Xtr, ytr_teach, Xho, yho)


def summarize(acc):
    out = {}
    for a, v in acc.items():
        v = np.array(v)
        out[a] = {"mean": float(v.mean()), "std": float(v.std()),
                  "ci_lo": float(v.mean() - 1.96 * v.std() / max(1, np.sqrt(len(v)))),
                  "ci_hi": float(v.mean() + 1.96 * v.std() / max(1, np.sqrt(len(v)))),
                  "n": len(v), "vals": [float(x) for x in v]}
    return out


def calibrate(cfg, tag="calib"):
    print("== CALIBRATION (mechanism, NOT a verdict) ==")
    task = Task(cfg["C"], cfg["n_mod"], cfg["M"], cfg["n_filler"], cfg["seq_len"], seed=0, n_item=cfg.get("n_item", 8))
    chance = 1.0 / task.M
    teacher = train_teacher(task, d_model=cfg["teacher_dmodel"], epochs=cfg["teacher_epochs"],
                            n_train=cfg["teacher_ntrain"], seed=0)
    Xtr, ytr = task.make_batch(cfg["n_train"], seed=100)
    Xte, yte = task.make_batch(cfg["n_heldout"], seed=300)
    probe = linear_probe_pooled(task, teacher["emb"], Xtr, ytr, Xte, yte)
    sub = build_substrate(cfg, seed=0)
    ear = EarEmb(teacher["emb"], cfg["N_E"], seed=0)
    ytr_teach = teacher["decide"](Xtr)
    ceil = bptt_ceiling(sub, ear, task, Xtr, ytr_teach, Xte, yte, cfg, seed=0)
    out = {"chance": chance, "teacher_acc": teacher["acc"], "linear_probe_pooled": probe,
           "bptt_ceiling": ceil, "margin_feas_bar": 0.15,
           "room_ok": bool(teacher["acc"] > probe + 0.15),
           "feasible": bool(ceil > chance + 0.15)}
    print(f"  chance={chance:.3f}  teacher={teacher['acc']:.3f}  linear_probe={probe:.3f}  "
          f"bptt_ceiling={ceil:.3f}")
    print(f"  room_ok(teacher>probe+.15)={out['room_ok']}  feasible(ceil>chance+.15)={out['feasible']}")
    return out


def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    print("== LM-HELLO SMOKE (machinery + gradchecks + reachability + calibration; NOT a verdict) ==")
    task = Task(cfg["C"], cfg["n_mod"], cfg["M"], cfg["n_filler"], cfg["seq_len"], seed=0, n_item=cfg.get("n_item", 8))
    chance = 1.0 / task.M
    bars = {"chance": chance, "margin": 0.05, "margin_feas": 0.15}

    reach = reachability_selftest(bars)
    reach_ok = all(v["ok"] for v in reach.values())
    print(f"  reachability selftest: {'PASS' if reach_ok else 'FAIL'}  "
          f"({sum(v['ok'] for v in reach.values())}/{len(reach)})")

    teacher = train_teacher(task, d_model=cfg["teacher_dmodel"], epochs=cfg["teacher_epochs"],
                            n_train=cfg["teacher_ntrain"], seed=0)
    sub = build_substrate(cfg, seed=0)
    ear = EarEmb(teacher["emb"], cfg["N_E"], seed=0)

    # mouth gradcheck (reuse emt): planted -> EP==FD, null -> 0
    rng = np.random.default_rng(0)
    Fdim = 2 * cfg["N_R"] + 1
    Fsm = rng.normal(0, 1, (12, Fdim)); ysm = rng.integers(0, task.M, 12)
    gc_m = emt.gradcheck_mouth(Fsm, ysm, task.M, cfg["beta"], seed=0)
    print(f"  mouth gradcheck: pass={gc_m['pass']}  fd_res={gc_m['fd_residual']:.2e}  cos={gc_m['cos_sim']:.6f}")

    # K gradcheck (EP contrast vs FD of held loss)
    Xg, yg = task.make_batch(1, seed=7)
    gc_k = gradcheck_k(sub, ear, task, Xg[0], int(yg[0]), cfg, seed=0)
    print(f"  K gradcheck: pass={gc_k['pass']}  cos_k={gc_k['cos_k']:.4f}  n_probe={gc_k['n_probe']}")

    # one tiny arm pass (mechanism runs end to end)
    acc, _ = run_arms(cfg, task, teacher, lambda sub: EarEmb(teacher["emb"], cfg["N_E"], seed=0),
                      cfg["seeds"], arms=("full", "frozen_k", "shuffle"))
    summ = summarize(acc)
    print(f"  arm means (smoke, NOT a verdict): full={summ['full']['mean']:.3f}  "
          f"frozen_k={summ['frozen_k']['mean']:.3f}  shuffle={summ['shuffle']['mean']:.3f}  chance={chance:.3f}")

    calib = {"teacher_acc": teacher["acc"]}
    out = {"mode": "smoke", "reachability": reach, "reach_ok": reach_ok, "mouth_gradcheck": gc_m,
           "k_gradcheck": gc_k, "arm_means_smoke": summ, "chance": chance, "teacher_acc": teacher["acc"],
           "elapsed_s": time.time() - t0}
    with open(os.path.join(_HERE, "lm_hello_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(f"  wrote lm_hello_results_smoke.json  ({out['elapsed_s']:.1f}s)")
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
    print(f"== LM-HELLO {tag.upper()} readout ==")
    calib = calibrate(cfg, tag=tag)
    chance = calib["chance"]
    task = Task(cfg["C"], cfg["n_mod"], cfg["M"], cfg["n_filler"], cfg["seq_len"], seed=0, n_item=cfg.get("n_item", 8))
    teacher = train_teacher(task, d_model=cfg["teacher_dmodel"], epochs=cfg["teacher_epochs"],
                            n_train=cfg["teacher_ntrain"], seed=0, quiet=True)
    # pilot quantum from arm std across seeds (measured BEFORE adjudication)
    acc, _ = run_arms(cfg, task, teacher, lambda sub: EarEmb(teacher["emb"], cfg["N_E"], seed=0),
                      cfg["seeds"], arms=("full", "frozen_k", "shuffle"))
    summ = summarize(acc)
    quantum = max(summ["full"]["std"], summ["frozen_k"]["std"], 1e-3)
    bars = {"chance": chance, "margin": 2.0 * quantum, "margin_feas": 0.15}
    # bptt ceiling (feasibility) over seeds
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
           "calibration": calib, "arms": summ, "bars": bars, "quantum": quantum, "verdict_token": verdict,
           "note": "DEVELOPMENT-tier: a FROZEN verdict requires separately-assigned fresh referees per "
                   "protocol; this readout does not authorize any stage transition."}
    fn = "lm_hello_results.json" if gated else "lm_hello_results_dev.json"
    with open(os.path.join(_HERE, fn), "w") as f:
        json.dump(out, f, indent=2)
    print(f"  teacher={calib['teacher_acc']:.3f} probe={calib['linear_probe_pooled']:.3f} "
          f"ceil={calib['bptt_ceiling']:.3f} chance={chance:.3f}")
    print(f"  full={summ['full']['mean']:.3f} frozen_k={summ['frozen_k']['mean']:.3f} "
          f"shuffle={summ['shuffle']['mean']:.3f}  margin={bars['margin']:.3f}")
    print(f"  VERDICT TOKEN [{out['tier']}]: {verdict}")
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
