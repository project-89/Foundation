#!/usr/bin/env python3
"""
LM-HELLO v3 -- READ THE FLUX + GIVE THE SUBSTRATE MEMORY.

The third run of the transformer-teaches-lattice loop.  Prereg: docs/LM_HELLO_V3_PREREG_2026-07-18.md
(committed BEFORE any statistics).  Packet LM-HELLO-V3 (scout).  v1/v2 files are READ-ONLY.

WHY (the three deaths + the counterexample; prereg SS0):
  v1 (lm_hello.py): majority-degenerate vehicle (referee REFEREE_LM_HELLO_2026-07-18.md, R1-R7).
  v2 (lm_hello_v2.py): VOID-INFEASIBLE on the repaired balanced vehicle -- even BPTT (0.382) failed the
     majority+0.15 gate; THE WALL: a carried vector-Kuramoto settle with a TERMINAL-STATE readout has no
     usable sequence memory.
  Counterexample (receivability line): the SAME substrate family extracts temporal structure almost
     perfectly when you read its RESPONSE TRAJECTORY (STATIC_VS_LATTICE_2026-07-18.md: LATTICE-NECESSARY
     3/3 hard cells; LOHE_DRIVEN_R2_2026-07-18.md: driven arms CONFIRMED; feature machinery
     lohe_driven_r2.py:78-82,140-221).  Equilibrium endpoints lose; flux wins.

WHAT v3 CHANGES (and ONLY this):
  READOUT  = THE FLUX: per-token-window trajectory features (band order parameters, alignment-to-drive,
             dissipation, settle timing, ring windings) consumed by an EP-exact affine decoder
             (generalized emt.ep_grad_closed algebra; gradchecked EXACT at config).
  SUBSTRATE = memory-bearing: two anchored frustrated winding rings (n_ring=9, w=2, M=5; branch set
             {-1,0,1,2}, CycleWinding.lean:128/:209) coupled to the driven region through learnable
             cross-bonds; write-mechanism question resolved by a pre-registered latch probe (natural vs
             STEER-style transient token-keyed pulses, STEER_INTEGRATION_2026-07-17.md DEV-1/DEV-3).
  LEARNING stays the certified two-settle EP contrast on couplings -- per-window, warm-started from each
             window's free equilibrium (the ep_vehicle.py:273-283 ep_window idiom); truncations T1-T3
             disclosed in the prereg SS5 and measured by gradcheck_k at config.

ARM SEMANTICS NOTE (disambiguates a v1/v2 ambiguity, per prereg SS7): the SHUFFLE arm (c) shuffles ONLY
the K-nudge targets (pairing broken for the LEARNING channel); the decoder is trained normally on the
true teacher targets in EVERY arm.  So (c) differs from (b) frozen-K exactly by "K receives
pairing-broken EP updates" -- the clean pairing control for the coupling-learning claim.

EP-LEGALITY (prereg SS5 table): learnable-K update = CERTIFIED per-window estimator
(FiniteTempEP.lean:206) with a DERIVED-approximate window-sum; decoder update = PROVEN-exact affine
closed form; ring bonds/offsets/pins = FIXED anatomy; ear + pulse = frozen input protocol; BPTT = arm(d)
feasibility control ONLY.

numpy + torch (teacher + BPTT only).  NO lake, NO engine, NO git write from this rig (nested repo; the
authoring agent commits).  --run --confirm-verdict is GATED on the prereg being committed clean.
The authoring agent runs --smoke/--probe/--calibrate/--dev only (frozen verdict NOT self-supplied).

Run:  ../../../.venv/bin/python lm_hello_v3.py --smoke
      ../../../.venv/bin/python lm_hello_v3.py --probe        (latch probe only; decides pulse branch)
      ../../../.venv/bin/python lm_hello_v3.py --calibrate    (probe + BPTT-feasibility grid + anchors)
      ../../../.venv/bin/python lm_hello_v3.py --dev          (development arms, ungated, checkpointed)
      ../../../.venv/bin/python lm_hello_v3.py --run --confirm-verdict   (GATED; fresh referees only)
"""

import argparse
import json
import os
import subprocess
import sys
import threading
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP = os.path.join(_HERE, "..", "ep_kuramoto")
sys.path.insert(0, _EP)
import ear_mouth_training as emt  # noqa: E402  READ-ONLY reuse (gibbs_p, token_cost idioms)

PREREG = "docs/LM_HELLO_V3_PREREG_2026-07-18.md"
CKPT_DIR = os.path.join(_HERE, "v3_ckpt")


def _watchdog():
    """psutil watchdog (mandatory on this box): available < 6 GiB -> os._exit(1)."""
    try:
        import psutil
    except ImportError:
        return
    while True:
        if psutil.virtual_memory().available / 2**30 < 6.0:
            print("[watchdog] available memory < 6 GiB - os._exit(1)", flush=True)
            os._exit(1)
        time.sleep(5)


def wrap(x):
    return np.angle(np.exp(1j * x))


# ================================================================================================
# TASK -- balanced constant-bag "gappair" (prereg SS2).  g=0 == v2 tailpair.  Ordered pair (a,b):
# a at T-2-g, b at T-1; remaining C-2 value tokens scattered earlier (constant value bag).
# Balanced non-symmetric LUT copied with citation from lm_hello_v2.py:137-152 (referee R1).
# ================================================================================================
class Task:
    def __init__(self, C=3, n_filler=4, seq_len=8, gap=1, seed=0):
        self.C = C
        self.M = C
        self.n_filler = n_filler
        self.seq_len = seq_len
        self.gap = gap
        assert seq_len - 3 - gap >= 1, "need room for the remaining value tokens before the pair"
        rng = np.random.default_rng(seed)
        self.filler = np.arange(0, n_filler)
        self.items = np.arange(n_filler, n_filler + C)   # value-token j carries value j
        self.V = n_filler + C
        self.LUT = self._balanced_lut(C, rng)
        self.seed = seed

    @staticmethod
    def _balanced_lut(C, rng):
        pairs = [(a, b) for a in range(C) for b in range(C) if a != b]
        labels = list(range(C)) * (C - 1)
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

    def make_batch(self, n, seed):
        rng = np.random.default_rng(seed)
        T, g = self.seq_len, self.gap
        X = np.full((n, T), -1, dtype=int)
        y = np.zeros(n, dtype=int)
        pos_a, pos_b = T - 2 - g, T - 1
        for i in range(n):
            seq = rng.choice(self.filler, size=T)
            perm = rng.permutation(self.C)
            a, b = int(perm[-2]), int(perm[-1])
            early = rng.choice(pos_a, size=self.C - 2, replace=False)
            for k in range(self.C - 2):
                seq[early[k]] = self.items[perm[k]]
            seq[pos_a] = self.items[a]
            seq[pos_b] = self.items[b]
            y[i] = int(self.LUT[a, b])
            X[i] = seq
        return X, y


def majority_class_rate(y):
    """Majority-class control accuracy (referee R2; lm_hello_v2.py:444-448, cited copy)."""
    A = int(np.max(y)) + 1
    return float(np.bincount(y, minlength=A).max() / len(y))


# ================================================================================================
# TEACHER -- purpose-trained 2-layer transformer, frozen (lm_hello_v2.py:211-254, cited copy).
# ================================================================================================
def train_teacher(task, d_model=32, n_layer=2, n_head=4, epochs=60, n_train=4000, seed=0, quiet=False):
    import torch
    import torch.nn as nn
    torch.manual_seed(seed)

    class Tiny(nn.Module):
        def __init__(self):
            super().__init__()
            self.emb = nn.Embedding(task.V, d_model)
            self.pos = nn.Parameter(torch.zeros(1, task.seq_len, d_model))
            layer = nn.TransformerEncoderLayer(d_model, n_head, d_model * 2, batch_first=True,
                                               dropout=0.0)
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
        print(f"  teacher: acc={acc:.4f}  V={task.V} d_model={d_model} layers={n_layer} gap={task.gap}")
    return {"acc": float(acc), "emb": emb, "decide": decide}


# ================================================================================================
# EAR -- teacher-embedding JL soft-Zeeman drive (lm_hello.py EarEmb via lm_hello_v2.py:260-275, cited).
# ================================================================================================
class EarEmb:
    def __init__(self, emb, N_E, h0=1.0, gain=1.0, seed=0):
        self.emb = emb
        d = emb.shape[1]
        rng = np.random.default_rng(seed + 4433)
        self.P = rng.normal(0.0, 1.0, (N_E, d)) / np.sqrt(d)
        self.h0, self.gain, self.N_E = h0, gain, N_E
        nrm = np.linalg.norm(emb, axis=1, keepdims=True) + 1e-9
        self.u = emb / nrm
        self.Phi = wrap(self.gain * (self.u @ self.P.T))     # (V, N_E) phase table


# ================================================================================================
# SUBSTRATE -- driven region (E,R,H dense learnable sym K) + two anchored frustrated winding rings
# (prereg SS3).  Twisted-XY structural bonds via an ANTISYMMETRIC offset matrix Dd (the energy is a
# well-defined symmetric cosine energy: cos(ti-tj-D_ij) == cos(tj-ti-D_ji) iff D_ji = -D_ij).  Soft
# Zeeman pin on ring site 0 (FREE-substrate analog of the certified anchor; no hard clamps).  Settle:
# T=0 Lipschitz-bounded relaxation (emt.FreeSubstrate.settle:107-135 idiom, extended + BATCHED).
# ================================================================================================
K_CONS = 2.0
N_RING = 9
RING_W = 2
RING_M = 5
H_PIN = 2.0


class SubstrateV3:
    def __init__(self, N_E, N_R, N_H, seed, latch=True, k_scale=0.5, k_cross=0.15):
        self.N_E, self.N_R, self.N_H = N_E, N_R, N_H
        self.latch = latch
        n_drive = N_E + N_R + N_H
        self.N = n_drive + (2 * N_RING if latch else 0)
        self.E = np.arange(0, N_E)
        self.R = np.arange(N_E, N_E + N_R)
        self.H = np.arange(N_E + N_R, n_drive)
        self.rings = []
        if latch:
            self.rings = [np.arange(n_drive, n_drive + N_RING),
                          np.arange(n_drive + N_RING, n_drive + 2 * N_RING)]
        rng = np.random.default_rng(seed)
        N = self.N
        # learnable mask: dense (E u R u H)^2 off-diag + ring<->(R u H) cross.  EXCLUDED: ring-internal,
        # ring<->ring, ring<->E (prereg SS3: rings are latch anatomy / independent sectors).
        mask = np.zeros((N, N), dtype=bool)
        mask[:n_drive, :n_drive] = True
        rh = np.concatenate([self.R, self.H])
        for ring in self.rings:
            mask[np.ix_(ring, rh)] = True
            mask[np.ix_(rh, ring)] = True
        np.fill_diagonal(mask, False)
        self.mask = mask
        A = rng.normal(0.0, k_scale, size=(N, N))
        K = (A + A.T) / np.sqrt(2.0)
        Kc = rng.normal(0.0, k_cross, size=(N, N))
        Kc = (Kc + Kc.T) / np.sqrt(2.0)
        K_learn = np.zeros((N, N))
        K_learn[:n_drive, :n_drive] = K[:n_drive, :n_drive]
        for ring in self.rings:
            K_learn[np.ix_(ring, rh)] = Kc[np.ix_(ring, rh)]
            K_learn[np.ix_(rh, ring)] = Kc[np.ix_(rh, ring)].T.T
        K_learn = 0.5 * (K_learn + K_learn.T)
        K_learn *= mask
        np.fill_diagonal(K_learn, 0.0)
        self.K_random = K_learn
        # structural ring bonds + antisymmetric twist offsets + pins
        Ks = np.zeros((N, N))
        Dd = np.zeros((N, N))
        pin_idx, pin_phi = [], []
        for ring in self.rings:
            for k in range(N_RING):
                i, j = int(ring[k]), int(ring[(k + 1) % N_RING])
                Ks[i, j] = Ks[j, i] = K_CONS
            i_last, i_first = int(ring[N_RING - 1]), int(ring[0])
            delta = 2.0 * np.pi * RING_W / RING_M
            Dd[i_first, i_last] = delta          # bond prefers theta_first - theta_last = delta
            Dd[i_last, i_first] = -delta
            pin_idx.append(int(ring[0])); pin_phi.append(0.0)
        self.K_struct, self.Dd = Ks, Dd
        self.pin_idx = np.array(pin_idx, dtype=int)
        self.pin_phi = np.array(pin_phi)

    def K_total(self, K_learn):
        return K_learn * self.mask + self.K_struct

    def step_size(self, Ktot, h0, kappa_w):
        row = np.sum(np.abs(Ktot), axis=1).copy()
        row[self.E] += abs(h0)
        if len(self.pin_idx):
            row[self.pin_idx] += H_PIN
        if kappa_w > 0:
            for ring in self.rings:
                row[ring] += abs(kappa_w)
        return 0.9 / (2.0 * float(np.max(row)) + 1.0 + 1e-9)

    def settle_batch(self, K_learn, theta, h0, Phi, n_iter, pulse=None, nudge=None, lam=0.0,
                     collect_path=False):
        """One WINDOW settle, batched.  theta (B,N); Phi (B,N_E) per-example ear phases.  pulse: None or
        (Pphi (B,n_ring_total), kappa_w, n_pulse) transient token-keyed ring Zeeman.  nudge: None or
        callable theta_R (B,N_R) -> force (B,N_R), applied as lam*force on R (v1 D7: the physical
        +-beta enters ONCE via lam).  Returns theta_end [, disp (B,), settle_frac (B,)]."""
        Ktot = self.K_total(K_learn)
        kap = pulse[1] if pulse is not None else 0.0
        step = self.step_size(Ktot, h0, kap)
        B = theta.shape[0]
        th = theta.copy()
        disp = np.zeros(B)
        settled = np.full(B, float(n_iter))
        ring_all = np.concatenate(self.rings) if self.rings else np.array([], dtype=int)
        for it in range(n_iter):
            d = th[:, :, None] - th[:, None, :]          # d[b,i,j] = th_i - th_j
            g = np.einsum("ij,bij->bi", Ktot, np.sin(d - self.Dd[None, :, :]))
            g[:, self.E] += h0 * np.sin(th[:, self.E] - Phi)
            if len(self.pin_idx):
                g[:, self.pin_idx] += H_PIN * np.sin(th[:, self.pin_idx] - self.pin_phi[None, :])
            if pulse is not None and it < pulse[2]:
                g[:, ring_all] += pulse[1] * np.sin(th[:, ring_all] - pulse[0])
            if nudge is not None and lam != 0.0:
                g += lam * nudge(th)          # full-state smooth-feature nudge (D-V3-10 round 2)
            dth = -step * g
            th = th + dth
            if collect_path:
                mag = np.abs(wrap(dth))
                disp += mag.mean(axis=1)
                newly = (mag.max(axis=1) < 1e-3) & (settled == n_iter)
                settled[newly] = it + 1
        if collect_path:
            return th, disp / n_iter, settled / n_iter
        return th


# ================================================================================================
# FLUX FEATURES (prereg SS4 as AMENDED by D-V3-10, disclosed before any arm statistic).  The
# pre-registered per-site-per-window family made the readout an echo-state machine: the frozen
# reservoir oracle SATURATED the task (0.91-1.00, calibration round 1) leaving learning no room.
# The receivability counterexample's winning family is SUMMARY trajectory features
# (lohe_driven_r2.py:78-82 -- R_final/R_peak/align/energy/settle, NO per-site block), so v3 uses:
#   non-terminal window t: [R_R | R_H | R_E | align_E | qhat_1/2 (x0.5) | disp (x10) | settle_frac]
#   terminal window T-1:   [cos th_R, sin th_R (2 N_R) | R_R | ...same summaries]
# Smooth nudgeable prefix: R_R only (non-terminal; amplitude-only credit) / cos,sin,R_R (terminal,
# the v1-style phase-rich block).  Fixed constant scalings (no data-dependent fit).
# ================================================================================================
QHAT_SCALE = 0.5
DISP_SCALE = 10.0
KSTEP_CAP = 0.005      # trust region: max per-epoch ||dK||_F as a fraction of ||K_random||_F (run-4 small-step regime; run-3 used 0.02 — disclosed)
NUDGE_FMAX = 10.0      # safety clip on the per-site nudge force (inert at sane configs; counted)


def ring_winding(th, ring):
    """Continuous winding estimate (B,): sum of wrapped consecutive diffs / 2pi around the closed ring.
    An equilibrium observable; integer at a settled ring; pi0-discrete (readable, not creditable)."""
    nxt = np.roll(ring, -1)
    d = wrap(th[:, nxt] - th[:, ring])
    return d.sum(axis=1) / (2.0 * np.pi)


def win_dim(sub, terminal):
    return (2 * sub.N_R if terminal else 0) + 4 + len(sub.rings) + 2


def feat_offsets(sub, T):
    """Start offset of each window's feature block; terminal window is t == T-1."""
    offs, cur = [], 0
    for t in range(T):
        offs.append(cur)
        cur += win_dim(sub, t == T - 1)
    return offs, cur


def window_features(sub, th_end, Phi_tok, disp, sfrac, terminal):
    tr = th_end[:, sub.R]
    z = np.exp(1j * tr).mean(axis=1)
    R_R = np.abs(z)
    zh = np.exp(1j * th_end[:, sub.H]).mean(axis=1)
    ze = np.exp(1j * th_end[:, sub.E]).mean(axis=1)
    align_E = np.cos(th_end[:, sub.E] - Phi_tok).mean(axis=1)
    cols = []
    if terminal:
        cols += [np.cos(tr), np.sin(tr)]
    cols += [R_R[:, None], np.abs(zh)[:, None], np.abs(ze)[:, None], align_E[:, None]]
    for ring in sub.rings:
        cols.append((QHAT_SCALE * ring_winding(th_end, ring))[:, None])
    cols.append((DISP_SCALE * disp)[:, None])
    cols.append(sfrac[:, None])
    return np.concatenate(cols, axis=1)


def free_pass(sub, K_learn, ear, X, theta0, n_iter, pulse_cfg, want_trace=False):
    """Batched driven FREE pass over the token sequence.  Returns (F (B,D), eqs) where eqs[t] =
    (theta_star (B,N), Phi_tok (B,N_E)).  want_trace additionally returns the eligibility trace e_hat
    (B,N,N) accumulated over window equilibria (v2 settle_sequence_elig idiom, lm_hello_v2.py:294-311)."""
    B, T = X.shape
    th = np.repeat(theta0[None, :], B, axis=0)
    feats, eqs = [], []
    e = np.zeros((B, sub.N, sub.N)) if want_trace else None
    lam_elig = 0.8
    for t in range(T):
        Phi = ear.Phi[X[:, t]]
        pulse = None
        if pulse_cfg is not None and sub.rings:
            pulse = (pulse_cfg["Pphi"][X[:, t]], pulse_cfg["kappa_w"], pulse_cfg["n_pulse"])
        th, disp, sfrac = sub.settle_batch(K_learn, th, ear.h0, Phi, n_iter, pulse=pulse,
                                           collect_path=True)
        feats.append(window_features(sub, th, Phi, disp, sfrac, terminal=(t == T - 1)))
        eqs.append((th.copy(), Phi))
        if want_trace:
            d = th[:, :, None] - th[:, None, :]
            e = lam_elig * e + np.cos(d)
    F = np.concatenate(feats, axis=1)
    if want_trace:
        e_hat = (1.0 - lam_elig) * e
        for b in range(B):
            np.fill_diagonal(e_hat[b], 0.0)
        return F, eqs, e_hat
    return F, eqs


def make_pulse_cfg(emb, sub, kappa_w, n_pulse, seed=0):
    """Token-keyed transient ring write pulse (STEER-style; prereg SS3): fixed random projection of the
    unit teacher embedding -> per-ring-site phases.  Input protocol only -- no learned parameters,
    identical in every arm and settle phase."""
    if kappa_w <= 0.0 or not sub.rings:
        return None
    rng = np.random.default_rng(seed + 7788)
    d = emb.shape[1]
    n_ring_total = sum(len(r) for r in sub.rings)
    G = rng.normal(0.0, 1.0, (n_ring_total, d)) / np.sqrt(d)
    u = emb / (np.linalg.norm(emb, axis=1, keepdims=True) + 1e-9)
    Pphi = wrap(3.0 * (u @ G.T))
    return {"Pphi": Pphi, "kappa_w": float(kappa_w), "n_pulse": int(n_pulse)}


# ================================================================================================
# MOUTH -- flat affine decoder + EXACT EP closed form (generalized emt.ep_grad_closed:255-270 algebra).
# ================================================================================================
def mouth_u_flat(F, W, b):
    return F @ W + b[None, :]


def expected_loss_flat(F, W, b, y, beta, L=None):
    A = W.shape[1]
    if L is None:
        L = emt.token_cost(y, A)
    p = emt.gibbs_p(mouth_u_flat(F, W, b), beta)
    return float(np.mean(np.sum(p * L, axis=1)))


def ep_grad_closed_flat(F, W, b, y, beta, L=None):
    """d<L>/dW_da = beta E[F_d p_a (L_a - Lbar)]; d<L>/db_a = beta E[p_a (L_a - Lbar)] -- the certified
    finiteTempEP covariance for an affine-in-parameter mouth (emt.ep_grad_closed algebra, flat block)."""
    n, A = F.shape[0], W.shape[1]
    if L is None:
        L = emt.token_cost(y, A)
    p = emt.gibbs_p(mouth_u_flat(F, W, b), beta)
    Lbar = np.sum(p * L, axis=1, keepdims=True)
    coef = beta * p * (L - Lbar)
    return (F.T @ coef) / n, coef.mean(0)


def init_mouth_flat(D, A, seed):
    rng = np.random.default_rng(seed + 4242)
    return rng.normal(0, 0.05, (D, A)), np.zeros(A)


def gradcheck_mouth_flux(D, A, beta, seed=0, n=12, n_probe=160):
    """EXACT gradcheck of the generalized closed form vs central FD on a probed parameter subset + all
    biases; plus the null test (constant cost -> grad == 0 identically)."""
    rng = np.random.default_rng(seed)
    F = rng.normal(0, 1, (n, D)); y = rng.integers(0, A, n)
    W = rng.normal(0, 0.3, (D, A)); b = rng.normal(0, 0.1, A)
    gW, gb = ep_grad_closed_flat(F, W, b, y, beta)
    eps = 1e-5
    idx = list(zip(rng.integers(0, D, n_probe), rng.integers(0, A, n_probe)))
    fd, cl = [], []
    for (di, ai) in idx:
        di, ai = int(di), int(ai)
        W2 = W.copy(); W2[di, ai] += eps; lp = expected_loss_flat(F, W2, b, y, beta)
        W2 = W.copy(); W2[di, ai] -= eps; lm = expected_loss_flat(F, W2, b, y, beta)
        fd.append((lp - lm) / (2 * eps)); cl.append(gW[di, ai])
    for ai in range(A):
        b2 = b.copy(); b2[ai] += eps; lp = expected_loss_flat(F, W, b2, y, beta)
        b2 = b.copy(); b2[ai] -= eps; lm = expected_loss_flat(F, W, b2, y, beta)
        fd.append((lp - lm) / (2 * eps)); cl.append(gb[ai])
    fd, cl = np.array(fd), np.array(cl)
    res = float(np.max(np.abs(fd - cl)))
    denom = np.linalg.norm(fd) * np.linalg.norm(cl)
    cos = float(np.dot(fd, cl) / denom) if denom > 1e-15 else float("nan")
    Lconst = np.ones((n, A))
    gWn, gbn = ep_grad_closed_flat(F, W, b, y, beta, L=Lconst)
    null = float(max(np.max(np.abs(gWn)), np.max(np.abs(gbn))))
    return {"cos_sim": cos, "fd_residual": res, "null_grad_max": null,
            "pass": bool(res <= 2e-4 and cos > 0.999 and null <= 1e-12)}


# ================================================================================================
# K-EP -- per-window certified two-settle contrasts (prereg SS5; ep_window idiom ep_vehicle.py:273-283;
# raw single-beta nudge, v1 D7).  The window-t nudge reads window t's smooth R-band block of W with
# every other window's features FROZEN at their free values (u_base).
# ================================================================================================
def dHdW_batch(th):
    """-cos(theta_i - theta_j), batched (B,N,N) -- ep_vehicle.py:228 dHdW_pairs / lm_hello.py
    dHdW_matrix (cited).  Learnable edges are offset-free so dH/dK_ij = -cos(ti-tj) exactly."""
    d = th[:, :, None] - th[:, None, :]
    return -np.cos(d)


def _amp_and_grad(th_band):
    """Order-parameter amplitude R of a band + dR/dtheta_k for k in the band (v1 dr_dtheta formula,
    lm_hello_v2.py:326-328, generalized per band).  th_band (B,n) -> (R (B,), dR (B,n))."""
    n = th_band.shape[1]
    c, s = np.cos(th_band), np.sin(th_band)
    z = np.exp(1j * th_band).sum(axis=1)
    X_, Y_ = z.real, z.imag
    r = np.abs(z) / n
    safe = np.maximum(r, 1e-9)
    dr = (-X_[:, None] * s + Y_[:, None] * c) / (n * n * safe[:, None])
    dr[r < 1e-9, :] = 0.0
    return r, dr


def make_nudge_flux(sub, W, b, F_free, t, T, y_use, beta):
    """Batched RAW cost-gradient force (B,N) for window t over ALL smooth equilibrium features of that
    window's block (D-V3-10 round 2: R_R, R_H, R_E, align_E every window; + per-site cos/sin at the
    terminal window).  State-dependent p along the nudged descent; coef = p*(L-Lbar), NO beta factor
    (v1 D7).  F_free (B,D) freezes every other window's features.  pi0 windings and path stats carry
    no force (T3, disclosed).  The nudged energy is H +- beta*C_t with C_t smooth in theta -- the
    certified two-phase structure; the nudge never touches ring sites directly."""
    offs, Dtot = feat_offsets(sub, T)
    base = offs[t]
    terminal = (t == T - 1)
    A = W.shape[1]
    N_R = sub.N_R
    off_persite = 2 * N_R if terminal else 0
    # smooth rows of window t's block: [cos,sin (terminal)] + [R_R, R_H, R_E, align_E]
    smooth = np.zeros(F_free.shape[1], dtype=bool)
    smooth[base: base + off_persite + 4] = True
    u_base = F_free[:, ~smooth] @ W[~smooth, :] + b[None, :]
    wc = W[base: base + N_R, :] if terminal else None
    ws = W[base + N_R: base + 2 * N_R, :] if terminal else None
    w_RR = W[base + off_persite + 0, :]
    w_RH = W[base + off_persite + 1, :]
    w_RE = W[base + off_persite + 2, :]
    w_AL = W[base + off_persite + 3, :]
    L = emt.token_cost(y_use, A)
    nE = len(sub.E)

    def nudge(th):
        Phi = nudge.Phi                       # per-example ear phases for this window (set below)
        thR, thH, thE = th[:, sub.R], th[:, sub.H], th[:, sub.E]
        rR, dR = _amp_and_grad(thR)
        rH, dH = _amp_and_grad(thH)
        rE, dE = _amp_and_grad(thE)
        alE = np.cos(thE - Phi).mean(axis=1)
        u = (u_base + rR[:, None] * w_RR[None, :] + rH[:, None] * w_RH[None, :]
             + rE[:, None] * w_RE[None, :] + alE[:, None] * w_AL[None, :])
        if terminal:
            u = u + np.cos(thR) @ wc + np.sin(thR) @ ws
        p = emt.gibbs_p(u, beta)
        Lbar = np.sum(p * L, axis=1, keepdims=True)
        coef = p * (L - Lbar)                 # RAW: no beta (D7)
        force = np.zeros_like(th)
        force[:, sub.R] += dR * (coef @ w_RR)[:, None]
        force[:, sub.H] += dH * (coef @ w_RH)[:, None]
        force[:, sub.E] += dE * (coef @ w_RE)[:, None]
        force[:, sub.E] += (-np.sin(thE - Phi) / nE) * (coef @ w_AL)[:, None]
        if terminal:
            s, c = np.sin(thR), np.cos(thR)
            f = -s[:, :, None] * wc[None, :, :] + c[:, :, None] * ws[None, :, :]
            force[:, sub.R] += np.einsum("bra,ba->br", f, coef)
        np.clip(force, -NUDGE_FMAX, NUDGE_FMAX, out=force)   # safety clip (counted as inert insurance)
        return force
    return nudge


def k_contrast_batch(sub, K_learn, ear, W, b, F_free, eqs, y_use, beta, n_iter, e_hat=None):
    """Mean-over-windows per-window certified contrast, batched.  Returns (est, est_gated): (N,N)
    estimates of +dL/dK (descend K -= lr*est), masked+symmetrized.  est_gated is the eligibility-gated
    variant (per-example e_hat gate, v2 D-NM norm-matched) or None."""
    T = len(eqs)
    acc = np.zeros((sub.N, sub.N))
    acc_g = np.zeros((sub.N, sub.N)) if e_hat is not None else None
    for t in range(T):
        th_star, Phi = eqs[t]
        nudge = make_nudge_flux(sub, W, b, F_free, t, T, y_use, beta)
        nudge.Phi = Phi                       # this window's per-example ear phases (align_E force)
        th_p = sub.settle_batch(K_learn, th_star, ear.h0, Phi, n_iter, nudge=nudge, lam=+beta)
        th_m = sub.settle_batch(K_learn, th_star, ear.h0, Phi, n_iter, nudge=nudge, lam=-beta)
        m_ex = (dHdW_batch(th_p) - dHdW_batch(th_m)) / (2.0 * beta)   # (B,N,N)
        acc += m_ex.mean(axis=0)
        if e_hat is not None:
            acc_g += (e_hat * m_ex).mean(axis=0)
    est = acc / T
    est = 0.5 * (est + est.T) * sub.mask
    np.fill_diagonal(est, 0.0)
    est_g = None
    if e_hat is not None:
        est_g = acc_g / T
        est_g = 0.5 * (est_g + est_g.T) * sub.mask
        np.fill_diagonal(est_g, 0.0)
        ng, nu = np.linalg.norm(est_g), np.linalg.norm(est)
        if ng > 1e-12:
            est_g = est_g * (nu / ng)          # D-NM norm-match (lm_hello_v2.py:398-404, cited)
    return est, est_g


# ================================================================================================
# STUDENT TRAINING (arms a/b/c/f) + SCORING with collapse diagnostics (R3)
# ================================================================================================
def train_student(sub, ear, task, X, y_target, cfg, seed, arm="full", pulse_cfg=None):
    """D-V3-11 (disclosed, identical across arms): the decoder trains on STANDARDIZED features
    F' = (F - mu)/sd with (mu, sd) FROZEN from the arm's own epoch-0 TRAIN features — an affine
    reparametrization (the certified closed form is basis-independent), matching the probes'
    standardization; plus `mouth_inner` delta steps per epoch on the epoch's fixed features (free —
    no extra settles; still the exact closed form each step).  The K-nudge receives the RAW-space
    equivalent weights Wr = W/sd, br = b - (mu/sd)@W, so u(theta) is IDENTICAL in both bases."""
    beta, n_iter = cfg["beta"], cfg["settle_iter"]
    A = task.M
    D = feat_offsets(sub, task.seq_len)[1]
    rng = np.random.default_rng(seed + 777)
    K = sub.K_random.copy()
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    W, b = init_mouth_flat(D, A, seed)
    train_k = arm in ("full", "shuffle", "elig", "randk")
    y_nudge = y_target.copy()
    if arm == "shuffle":
        y_nudge = y_target[rng.permutation(len(y_target))]
    rng_drift = np.random.default_rng(seed + 9911)   # randk diagnostic arm's drift stream
    mu = sd = None
    inner = cfg.get("mouth_inner", 15)
    for epoch in range(cfg["epochs"]):
        want_trace = (arm == "elig")
        out = free_pass(sub, K, ear, X, theta_init, n_iter, pulse_cfg, want_trace=want_trace)
        if want_trace:
            F, eqs, e_hat = out
        else:
            (F, eqs), e_hat = out, None
        if mu is None:
            mu, sd = F.mean(0), F.std(0)             # frozen at epoch 0 (constants thereafter)
            sd = np.where(sd < 1e-3, 1.0, sd)        # DEAD-FEATURE floor: a near-constant feature
            # (e.g. sfrac==1 always) gets sd=1 -> F' ~ 0 and BOUNDED raw-space weights, instead of a
            # 1/sd ~ 1e6 nudge-weight explosion (run-2 instrument failure, disclosed)
        Fs = (F - mu) / sd
        # decoder delta rule on TRUE teacher targets in EVERY arm (arm-semantics note, docstring)
        gs = cfg["lr_mouth"] / beta
        for _ in range(inner):
            gW, gb = ep_grad_closed_flat(Fs, W, b, y_target, beta)
            W -= gs * gW; b -= gs * gb
        if train_k:
            if arm == "randk":
                # DIAGNOSTIC control (post-run-3, disclosed, not pre-registered): random symmetric
                # masked drift, norm-matched to the trust-region cap -- separates "EP-directed updates
                # specifically collapse" from "any K drift collapses the reservoir readout".
                R = rng_drift.normal(0, 1, K.shape)
                upd = 0.5 * (R + R.T) * sub.mask
                np.fill_diagonal(upd, 0.0)
                upd = upd * (np.linalg.norm(sub.K_random) / np.linalg.norm(upd))
            else:
                Wr = W / sd[:, None]
                br = b - (mu / sd) @ W
                est, est_g = k_contrast_batch(sub, K, ear, Wr, br, F, eqs, y_nudge, beta, n_iter,
                                              e_hat=e_hat)
                upd = est_g if arm == "elig" else est
            step_K = cfg["lr_k"] * upd
            # TRUST REGION (run-2 instrument failure, disclosed): cap the per-epoch K step at
            # KSTEP_CAP * ||K_random||_F so the update cannot wreck the substrate in one epoch.
            # Direction unchanged; identical across arms.
            cap = KSTEP_CAP * np.linalg.norm(sub.K_random)
            nrm = np.linalg.norm(step_K)
            if nrm > cap:
                step_K = step_K * (cap / nrm)
            K = K - step_K
            K = 0.5 * (K + K.T) * sub.mask
            np.fill_diagonal(K, 0.0)
    return K, (W, b, mu, sd), theta_init


def score_student(sub, K, ear, task, X, y_true, mouth, theta_init, cfg, pulse_cfg=None):
    W, b, mu, sd = mouth
    F, _ = free_pass(sub, K, ear, X, theta_init, cfg["settle_iter"], pulse_cfg)
    F = (F - mu) / sd
    preds = np.argmax(mouth_u_flat(F, W, b), axis=1)
    A = task.M
    hist = np.bincount(preds, minlength=A) / len(X)
    return {"acc": float(np.mean(preds == y_true)), "feat_std": float(np.mean(np.std(F, axis=0))),
            "pred_hist": [float(x) for x in hist], "n_distinct_pred": int(np.sum(hist > 0.01)),
            "pred_max": float(hist.max())}


# ================================================================================================
# CALIBRATION probes: pooled probe (v2 cited copy), reservoir-with-flux oracle, BPTT ceiling,
# latch probe (the write-mechanism decision, prereg SS3), K gradcheck at config (R6).
# ================================================================================================
def linear_probe_pooled(task, emb, Xtr, ytr, Xte, yte, seed=0):
    """Mean-pooled raw-embedding logistic probe (lm_hello_v2.py:455-470, cited copy)."""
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


def reservoir_flux_probe(sub, ear, task, Xtr, ytr, Xte, yte, cfg, pulse_cfg, seed=0):
    """Oracle logistic probe on FROZEN-K flux features -- arm (b)'s ceiling with a perfect readout."""
    rng = np.random.default_rng(seed + 777)
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    K = sub.K_random.copy()
    Ftr, _ = free_pass(sub, K, ear, Xtr, theta_init, cfg["settle_iter"], pulse_cfg)
    Fte, _ = free_pass(sub, K, ear, Xte, theta_init, cfg["settle_iter"], pulse_cfg)
    mu, sd = Ftr.mean(0), Ftr.std(0) + 1e-9
    Ftr = (Ftr - mu) / sd; Fte = (Fte - mu) / sd
    D = Ftr.shape[1]
    W = rng.normal(0, 0.01, (D, task.M)); bb = np.zeros(task.M)
    lr = 0.2
    for _ in range(600):
        z = Ftr @ W + bb; z -= z.max(1, keepdims=True)
        p = np.exp(z); p /= p.sum(1, keepdims=True)
        g = p.copy(); g[np.arange(len(ytr)), ytr] -= 1.0
        W -= lr * (Ftr.T @ g) / len(ytr); bb -= lr * g.mean(0)
    z = Fte @ W + bb
    return float((z.argmax(1) == yte).mean())


def bptt_ceiling(sub, ear, task, X, y_target, Xte, yte, cfg, pulse_cfg, seed):
    """Backprop through the FULL pipeline (settle + flux features + decoder) -- arm (d), the
    imbalance-proof vehicle-feasibility control (lm_hello_v2.py:498-548 idiom, extended to flux +
    offsets + pins + pulses).  EXCLUDED-AS-ILLEGAL for the claim; feasibility only.  settle_frac and
    ring windings are zero-gradient a.e. (computed but non-differentiable paths detached)."""
    import torch
    torch.manual_seed(seed)
    dtype = torch.float64
    n_iter = cfg["settle_iter"]
    A, N, N_R, T = task.M, sub.N, sub.N_R, task.seq_len
    Phi_tab = torch.tensor(ear.Phi, dtype=dtype)
    mask_t = torch.tensor(sub.mask.astype(float), dtype=dtype)
    Ks_t = torch.tensor(sub.K_struct, dtype=dtype)
    Dd_t = torch.tensor(sub.Dd, dtype=dtype)
    Ei = torch.tensor(np.asarray(sub.E)); Ri = torch.tensor(np.asarray(sub.R))
    Hi = torch.tensor(np.asarray(sub.H))
    has_pin = len(sub.pin_idx) > 0
    if has_pin:
        pin_i = torch.tensor(sub.pin_idx); pin_p = torch.tensor(sub.pin_phi, dtype=dtype)
    rings_np = [np.asarray(r) for r in sub.rings]
    ring_all = torch.tensor(np.concatenate(rings_np)) if rings_np else None
    if pulse_cfg is not None:
        Pphi_tab = torch.tensor(pulse_cfg["Pphi"], dtype=dtype)
        kap, npul = float(pulse_cfg["kappa_w"]), int(pulse_cfg["n_pulse"])
    else:
        Pphi_tab, kap, npul = None, 0.0, 0
    Kt = torch.tensor(sub.K_random.copy(), dtype=dtype, requires_grad=True)
    D = feat_offsets(sub, T)[1]
    Wm = torch.zeros(D, A, dtype=dtype, requires_grad=True)
    bm = torch.zeros(A, dtype=dtype, requires_grad=True)
    rng = np.random.default_rng(seed + 5)
    theta0 = torch.tensor(wrap(rng.uniform(-np.pi, np.pi, N)), dtype=dtype)
    h0 = float(ear.h0)

    def wrap_t(x):
        return torch.atan2(torch.sin(x), torch.cos(x))

    def run_batch(Xb):
        Bn = Xb.shape[0]
        Ksym = 0.5 * (Kt + Kt.T) * mask_t + Ks_t
        row = Ksym.abs().sum(1).detach().clone()
        row[Ei] += h0
        if has_pin:
            row[pin_i] += H_PIN
        if ring_all is not None and kap > 0:
            row[ring_all] += kap
        step = 0.9 / (2.0 * float(row.max()) + 1.0 + 1e-9)
        th = theta0.expand(Bn, N).clone()
        feats = []
        for t in range(T):
            toks = torch.tensor(Xb[:, t])
            Phi = Phi_tab[toks]
            disp_acc = torch.zeros(Bn, dtype=dtype)
            sfrac = torch.full((Bn,), float(n_iter), dtype=dtype)
            for it in range(n_iter):
                dmat = th.unsqueeze(2) - th.unsqueeze(1)
                g = torch.einsum("ij,bij->bi", Ksym, torch.sin(dmat - Dd_t.unsqueeze(0)))
                g = g.index_add(1, Ei, h0 * torch.sin(th[:, Ei] - Phi))
                if has_pin:
                    g = g.index_add(1, pin_i, H_PIN * torch.sin(th[:, pin_i] - pin_p.unsqueeze(0)))
                if Pphi_tab is not None and it < npul:
                    g = g.index_add(1, ring_all, kap * torch.sin(th[:, ring_all] - Pphi_tab[toks]))
                dth = -step * g
                th = th + dth
                mag = wrap_t(dth).abs()
                disp_acc = disp_acc + mag.mean(dim=1)
                with torch.no_grad():
                    newly = (mag.max(dim=1).values < 1e-3) & (sfrac == n_iter)
                    sfrac[newly] = it + 1
            tr = th[:, Ri]

            def _ord(block):
                cx = torch.cos(block).mean(dim=1)
                sx = torch.sin(block).mean(dim=1)
                return torch.sqrt(cx * cx + sx * sx + 1e-12)
            alignE = torch.cos(th[:, Ei] - Phi).mean(dim=1)
            cols = []
            if t == T - 1:
                cols += [torch.cos(tr), torch.sin(tr)]
            cols += [_ord(tr).unsqueeze(1), _ord(th[:, Hi]).unsqueeze(1),
                     _ord(th[:, Ei]).unsqueeze(1), alignE.unsqueeze(1)]
            for r_np in rings_np:
                ridx = torch.tensor(r_np); rnxt = torch.tensor(np.roll(r_np, -1))
                q = wrap_t(th[:, rnxt] - th[:, ridx]).sum(dim=1) / (2.0 * np.pi)
                cols.append((QHAT_SCALE * q).unsqueeze(1))
            cols.append((DISP_SCALE * disp_acc / n_iter).unsqueeze(1))
            cols.append((sfrac / n_iter).unsqueeze(1))
            feats.append(torch.cat(cols, dim=1))
        return torch.cat(feats, dim=1)

    nb = cfg.get("bptt_n", len(X))
    Xt, yt = X[:nb], y_target[:nb]
    # frozen feature standardization from the initial forward (optimization aid only; constants)
    with torch.no_grad():
        F0 = run_batch(Xt)
        mu = F0.mean(0); sd = F0.std(0) + 1e-6
    opt = torch.optim.Adam([{"params": [Kt], "lr": cfg.get("bptt_lr", 5e-3)},
                            {"params": [Wm, bm], "lr": cfg.get("bptt_lr_head", 5e-2)}])
    for ep in range(cfg.get("bptt_epochs", 60)):
        opt.zero_grad()
        feats = (run_batch(Xt) - mu) / sd
        u = feats @ Wm + bm
        loss = torch.nn.functional.cross_entropy(u, torch.tensor(yt))
        loss.backward()
        with torch.no_grad():
            Kt.grad *= mask_t                 # learnable edges only (same mask as EP)
        opt.step()
    with torch.no_grad():
        ne = cfg.get("bptt_n_eval", 240)
        feats = (run_batch(Xte[:ne]) - mu) / sd
        u = feats @ Wm + bm
        acc = float((u.argmax(1).numpy() == yte[:ne]).mean())
    return acc


def latch_probe(sub, ear, task, cfg, pulse_cfg, n_seq=90, seed=0):
    """The write-mechanism decision probe (prereg SS3): does the drive write latches naturally?
    (i) flip rate per window; (ii) content dependence = MI(value token a ; joint post-window-0 latch
    state) in bits; (iii) persistence = fraction of sequences whose post-a latch state survives g_max
    filler windows.  Pre-registered rule: natural OK iff MI >= 0.2 bits AND persistence >= 0.5."""
    if not sub.rings:
        return {"applicable": False}
    rng = np.random.default_rng(seed + 31)
    K = sub.K_random.copy()
    theta0 = wrap(np.random.default_rng(seed + 777).uniform(-np.pi, np.pi, sub.N))
    g_max = 4
    n_iter = cfg["settle_iter"]

    def state_of(th):
        qs = [int(np.round(ring_winding(th, ring))[0]) for ring in sub.rings]
        return tuple(qs)

    a_vals = rng.integers(0, task.C, n_seq)
    fill_seqs = rng.choice(task.filler, size=(n_seq, g_max))
    states0, states_end, flips = [], [], []
    for i in range(n_seq):
        th = theta0[None, :].copy()
        tok_a = int(task.items[a_vals[i]])
        seq = [tok_a] + [int(t) for t in fill_seqs[i]]
        st_prev, st_after_a = None, None
        nflip = 0
        for t, tok in enumerate(seq):
            Phi = ear.Phi[np.array([tok])]
            pulse = None
            if pulse_cfg is not None:
                pulse = (pulse_cfg["Pphi"][np.array([tok])], pulse_cfg["kappa_w"],
                         pulse_cfg["n_pulse"])
            th = sub.settle_batch(K, th, ear.h0, Phi, n_iter, pulse=pulse)
            st = state_of(th)
            if t == 0:
                st_after_a = st
            if st_prev is not None and st != st_prev:
                nflip += 1
            st_prev = st
        states0.append(st_after_a); states_end.append(st_prev)
        flips.append(nflip / max(1, len(seq) - 1))
    persistence = float(np.mean([a == b for a, b in zip(states0, states_end)]))
    # plug-in MI(a ; state after window 0)
    from collections import Counter
    joint = Counter(zip(a_vals.tolist(), states0))
    pa = Counter(a_vals.tolist()); ps = Counter(states0)
    n = float(n_seq)
    mi = 0.0
    for (a, s), c in joint.items():
        p_as = c / n; p_a = pa[a] / n; p_s = ps[s] / n
        mi += p_as * np.log2(p_as / (p_a * p_s))
    return {"applicable": True, "flip_rate": float(np.mean(flips)), "content_MI_bits": float(mi),
            "persistence": float(persistence), "n_states_seen": len(ps),
            "natural_ok": bool(mi >= 0.2 and persistence >= 0.5)}


def gradcheck_k_v3(sub, ear, task, cfg, pulse_cfg, n_seq=4, n_probe=24, seed=0):
    """R6: the summed per-window contrast vs central FD of the TOTAL held loss w.r.t. probed learnable
    edges, AT the operating config.  Measures the aggregate cost of truncations T1-T3 (prereg SS5).
    Direction-only gate cos >= 0.5."""
    beta, n_iter = cfg["beta"], cfg["settle_iter"]
    rng = np.random.default_rng(seed)
    K = sub.K_random.copy()
    theta0 = wrap(np.random.default_rng(seed + 777).uniform(-np.pi, np.pi, sub.N))
    D = feat_offsets(sub, task.seq_len)[1]
    W, b = init_mouth_flat(D, task.M, seed)
    W = W + rng.normal(0, 0.2, W.shape)        # non-degenerate readout for a meaningful loss surface
    coss = []
    for si in range(n_seq):
        Xg, yg = task.make_batch(1, seed=200 + si)
        y = np.array([int(yg[0])])
        F, eqs = free_pass(sub, K, ear, Xg, theta0, n_iter, pulse_cfg)
        est, _ = k_contrast_batch(sub, K, ear, W, b, F, eqs, y, beta, n_iter)

        def loss_at(Kx):
            Fx, _ = free_pass(sub, Kx, ear, Xg, theta0, n_iter, pulse_cfg)
            return expected_loss_flat(Fx, W, b, y, beta)
        eps = 1e-4
        ii, jj = np.where(np.triu(sub.mask, k=1))
        idx = rng.choice(len(ii), size=min(n_probe, len(ii)), replace=False)
        fd = np.zeros(len(idx)); ep_v = np.zeros(len(idx))
        for c, e in enumerate(idx):
            i, j = int(ii[e]), int(jj[e])
            Kp = K.copy(); Kp[i, j] += eps; Kp[j, i] += eps
            Km = K.copy(); Km[i, j] -= eps; Km[j, i] -= eps
            fd[c] = (loss_at(Kp) - loss_at(Km)) / (2 * eps)
            ep_v[c] = est[i, j]
        denom = np.linalg.norm(fd) * np.linalg.norm(ep_v)
        coss.append(float(np.dot(fd, ep_v) / denom) if denom > 1e-15 else float("nan"))
    cmean = float(np.nanmean(coss))
    return {"cos_vals": coss, "cos_mean": cmean, "pass": bool(cmean >= 0.5)}


# ================================================================================================
# ADJUDICATOR (prereg SS7) + reachability selftest
# ================================================================================================
def adjudicate(res, bars):
    floor, m = bars["floor"], bars["margin"]
    feas = res["bptt_ceil"]["mean"]
    a = res["full"]["mean"]; bb = res["frozen_k"]["mean"]; c = res["shuffle"]["mean"]
    collapsed = bool(res["full"].get("collapsed", False))
    if feas < bars["majority"] + bars["margin_feas"]:
        static = "VOID-INFEASIBLE"
    elif collapsed:
        static = "V3-COLLAPSE"
    elif a <= floor + m:
        static = "V3-NO-COMPETENCE"
    elif a <= c + m:
        static = "V3-PAIRING-INDEPENDENT"
    elif a <= bb + m:
        static = "V3-RESERVOIR-SUFFICIENT"
    else:
        static = "V3-CONFIRMED"
    if static != "V3-PAIRING-INDEPENDENT":
        elig_token = "ELIG-NOT-TRIGGERED"
    elif "elig" not in res:
        elig_token = "ELIG-PENDING"
    elif bool(res["elig"].get("collapsed", False)):
        elig_token = "ELIG-COLLAPSE"
    else:
        e = res["elig"]["mean"]
        if (e > floor + m) and (e > bb + m) and (e > c + m) and (e > a + m):
            elig_token = "ELIG-CONFIRMED"
        else:
            elig_token = "ELIG-NEUTRAL"
    return {"static_token": static, "elig_token": elig_token}


def reachability_selftest(bars):
    fl, m, mf, maj = bars["floor"], bars["margin"], bars["margin_feas"], bars["majority"]

    def arm(v, coll=False):
        return {"mean": v, "collapsed": coll}
    cases = {
        ("VOID-INFEASIBLE", "ELIG-NOT-TRIGGERED"):
            {"full": arm(fl + 4 * m), "frozen_k": arm(fl), "shuffle": arm(fl),
             "bptt_ceil": {"mean": maj}},
        ("V3-COLLAPSE", "ELIG-NOT-TRIGGERED"):
            {"full": arm(fl + 4 * m, True), "frozen_k": arm(fl), "shuffle": arm(fl),
             "bptt_ceil": {"mean": maj + 2 * mf}},
        ("V3-NO-COMPETENCE", "ELIG-NOT-TRIGGERED"):
            {"full": arm(fl), "frozen_k": arm(fl), "shuffle": arm(fl),
             "bptt_ceil": {"mean": maj + 2 * mf}},
        ("V3-PAIRING-INDEPENDENT", "ELIG-PENDING"):
            {"full": arm(fl + 4 * m), "frozen_k": arm(fl + 0.5 * m), "shuffle": arm(fl + 4 * m),
             "bptt_ceil": {"mean": maj + 2 * mf}},
        ("V3-PAIRING-INDEPENDENT", "ELIG-CONFIRMED"):
            {"full": arm(fl + 4 * m), "frozen_k": arm(fl + 0.5 * m), "shuffle": arm(fl + 4 * m),
             "elig": arm(fl + 10 * m), "bptt_ceil": {"mean": maj + 2 * mf}},
        ("V3-PAIRING-INDEPENDENT", "ELIG-NEUTRAL"):
            {"full": arm(fl + 4 * m), "frozen_k": arm(fl + 0.5 * m), "shuffle": arm(fl + 4 * m),
             "elig": arm(fl + 4 * m), "bptt_ceil": {"mean": maj + 2 * mf}},
        ("V3-RESERVOIR-SUFFICIENT", "ELIG-NOT-TRIGGERED"):
            {"full": arm(fl + 4 * m), "frozen_k": arm(fl + 4 * m), "shuffle": arm(fl + 0.5 * m),
             "bptt_ceil": {"mean": maj + 2 * mf}},
        ("V3-CONFIRMED", "ELIG-NOT-TRIGGERED"):
            {"full": arm(fl + 8 * m), "frozen_k": arm(fl + 0.5 * m), "shuffle": arm(fl + 0.5 * m),
             "bptt_ceil": {"mean": maj + 2 * mf}},
    }
    out = {}
    for (want_s, want_e), arms in cases.items():
        got = adjudicate(arms, bars)
        out[f"{want_s}|{want_e}"] = {"got": got,
                                     "ok": bool(got["static_token"] == want_s
                                                and got["elig_token"] == want_e)}
    return out


def ring_branch_selftest(n_init=200, seed=0):
    """Isolated anchored twisted ring must reproduce the certified branch structure: settles from
    random inits land ONLY on integer windings within {-2..2} with >= 3 distinct branches occupied
    (CycleWinding.lean:128 predicts 4 principal branches; the pin may bias occupancy)."""
    rng = np.random.default_rng(seed)
    n = N_RING
    K = np.zeros((n, n)); Dd = np.zeros((n, n))
    for k in range(n):
        i, j = k, (k + 1) % n
        K[i, j] = K[j, i] = K_CONS
    delta = 2.0 * np.pi * RING_W / RING_M
    Dd[0, n - 1] = delta; Dd[n - 1, 0] = -delta
    windings = []
    for _ in range(n_init):
        th = rng.uniform(-np.pi, np.pi, n)
        row = np.abs(K).sum(1); row[0] += H_PIN
        step = 0.9 / (2.0 * row.max() + 1.0)
        for _ in range(4000):
            d = th[:, None] - th[None, :]
            g = np.sum(K * np.sin(d - Dd), axis=1)
            g[0] += H_PIN * np.sin(th[0] - 0.0)
            th = th - step * g
        nxt = np.roll(np.arange(n), -1)
        q = wrap(th[nxt] - th).sum() / (2 * np.pi)
        windings.append(float(q))
    qr = np.round(windings)
    int_ok = bool(np.max(np.abs(np.array(windings) - qr)) < 0.05)
    occupied = sorted(set(int(q) for q in qr))
    in_range = bool(all(-2 <= q <= 2 for q in occupied))
    return {"occupied_branches": occupied, "integer_ok": int_ok, "in_range_ok": in_range,
            "n_branches": len(occupied), "pass": bool(int_ok and in_range and len(occupied) >= 3)}


# ================================================================================================
# CONFIG + gate
# ================================================================================================
def make_config(mode):
    if mode == "smoke":
        return dict(C=3, n_filler=3, seq_len=5, gap=0, N_E=6, N_R=6, N_H=6, latch=True,
                    beta=0.05, settle_iter=8, lr_mouth=0.02, lr_k=0.2, epochs=4,
                    n_train=40, n_heldout=60, seeds=[0],
                    teacher_epochs=15, teacher_dmodel=16, teacher_ntrain=800,
                    kappa_w=0.0, n_pulse=5,
                    bptt_epochs=8, bptt_n=40, bptt_n_eval=60, bptt_lr=5e-3)
    if mode == "dev":
        # SELECTED cell (calibration rounds 1-2 + depth study, prereg SS8, frozen before arms):
        # C=3, gap=1, latch=OFF (rings failed BOTH the latch probe [0 flips at kappa up to 6] AND the
        # K-gradcheck pre-cert [cos 0.348 < 0.5]; dropped by pre-registered gates), no pulse,
        # settle_iter=60 (the depth where the certified contrast approaches its equilibrium premise:
        # cos 0.649 vs 0.35-0.42 at 20-40).
        return dict(C=3, n_filler=4, seq_len=8, gap=1, N_E=10, N_R=10, N_H=12, latch=False,
                    beta=0.02, settle_iter=60, lr_mouth=0.01, lr_k=0.15, epochs=40,
                    n_train=240, n_heldout=300, seeds=[0, 1, 2],
                    teacher_epochs=50, teacher_dmodel=32, teacher_ntrain=3500,
                    kappa_w=0.0, n_pulse=12,
                    bptt_epochs=120, bptt_n=160, bptt_n_eval=300, bptt_lr=5e-3, bptt_lr_head=5e-2)
    # verdict
    return dict(C=3, n_filler=4, seq_len=8, gap=1, N_E=10, N_R=10, N_H=12, latch=False,
                beta=0.02, settle_iter=60, lr_mouth=0.01, lr_k=0.15, epochs=50,
                n_train=300, n_heldout=400, seeds=[0, 1, 2, 3, 4],
                teacher_epochs=50, teacher_dmodel=32, teacher_ntrain=3500,
                kappa_w=0.0, n_pulse=12,
                bptt_epochs=140, bptt_n=200, bptt_n_eval=400, bptt_lr=5e-3, bptt_lr_head=5e-2)


def build(cfg, seed=0, quiet=True):
    task = Task(C=cfg["C"], n_filler=cfg["n_filler"], seq_len=cfg["seq_len"], gap=cfg["gap"], seed=0)
    teacher = train_teacher(task, d_model=cfg["teacher_dmodel"], epochs=cfg["teacher_epochs"],
                            n_train=cfg["teacher_ntrain"], seed=0, quiet=quiet)
    sub = SubstrateV3(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=seed, latch=cfg["latch"])
    ear = EarEmb(teacher["emb"], cfg["N_E"], seed=0)
    pulse_cfg = make_pulse_cfg(teacher["emb"], sub, cfg["kappa_w"], cfg["n_pulse"], seed=0)
    return task, teacher, sub, ear, pulse_cfg


def prereg_committed():
    """Refuse --run/--confirm-verdict unless the v3 prereg is git-tracked and clean (idiom carried from
    w2_intervention.py:531-547 via lm_hello.py / lm_hello_v2.py:729-745)."""
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=_HERE,
                          capture_output=True, text=True)
    if root.returncode != 0:
        return False, "not a git repo"
    top = root.stdout.strip()
    if not os.path.exists(os.path.join(top, PREREG)):
        return False, f"missing {PREREG}"
    d = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG], cwd=top,
                       capture_output=True, text=True)
    if d.stdout.strip():
        return False, f"{PREREG} has uncommitted changes"
    ls = subprocess.run(["git", "ls-files", "--", PREREG], cwd=top, capture_output=True, text=True)
    if not ls.stdout.strip():
        return False, f"{PREREG} not git-tracked"
    return True, "ok"


# ================================================================================================
# DRIVERS
# ================================================================================================
def summarize(acc, diag=None):
    COLLAPSE_PRED_MAX = 0.85
    out = {}
    for a, v in acc.items():
        v = np.array(v)
        entry = {"mean": float(v.mean()), "std": float(v.std()), "n": len(v),
                 "vals": [float(x) for x in v]}
        if diag is not None and a in diag and diag[a]:
            pmax = [d["pred_max"] for d in diag[a]]
            entry["pred_max_mean"] = float(np.mean(pmax))
            entry["feat_std_mean"] = float(np.mean([d["feat_std"] for d in diag[a]]))
            entry["n_distinct_pred_mean"] = float(np.mean([d["n_distinct_pred"] for d in diag[a]]))
            entry["collapsed"] = bool(np.mean([p > COLLAPSE_PRED_MAX for p in pmax]) >= 0.5)
            entry["per_seed_diag"] = [{"acc": float(x), "pred_max": float(d["pred_max"]),
                                       "n_distinct": d["n_distinct_pred"],
                                       "feat_std": float(d["feat_std"]),
                                       "pred_hist": d["pred_hist"]} for x, d in zip(v, diag[a])]
        out[a] = entry
    return out


def probe_cmd(cfg=None, kappas=(0.0, 4.0, 6.0), quiet=False):
    """Latch probe across pulse strengths (0.0 = natural).  Selection: score = MI * persistence,
    pre-registered SS3/SS8 (natural wins outright if it passes its rule)."""
    cfg = cfg or make_config("dev")
    task, teacher, sub, ear, _ = build(cfg, seed=0)
    rows = {}
    for kap in kappas:
        pc = make_pulse_cfg(teacher["emb"], sub, kap, cfg["n_pulse"], seed=0)
        r = latch_probe(sub, ear, task, cfg, pc)
        r["kappa_w"] = kap
        r["score"] = r["content_MI_bits"] * r["persistence"]
        rows[str(kap)] = r
        if not quiet:
            print(f"  latch probe kappa_w={kap:.1f}: flip={r['flip_rate']:.2f} "
                  f"MI={r['content_MI_bits']:.3f}b persist={r['persistence']:.2f} "
                  f"states={r['n_states_seen']} score={r['score']:.3f}")
    nat = rows["0.0"]
    if nat["natural_ok"]:
        sel = 0.0
    else:
        sel = max(kappas, key=lambda k: rows[str(k)]["score"])
    if not quiet:
        print(f"  -> selected write mechanism: {'NATURAL (no pulse)' if sel == 0.0 else f'PULSE kappa_w={sel}'}")
    return {"rows": rows, "selected_kappa_w": float(sel), "natural_ok": bool(nat["natural_ok"])}


def calibrate_cmd(quiet=False):
    """Latch probe -> pulse branch; then the disclosed BPTT-feasibility grid (g x latch), reservoir
    probes, floors, gradchecks.  Writes lm_hello_v3_calib.json.  Selection rule prereg SS8."""
    t0 = time.time()
    out = {"grid": {}}
    base = make_config("dev")
    # --- latch probe (decides pulse for the latch-on family) ---
    probe = probe_cmd(dict(base), quiet=quiet)
    out["latch_probe"] = probe
    kap_sel = probe["selected_kappa_w"]
    # --- feasibility grid (round-2 axes disclosed as D-V3-10: + C, summary-feature family,
    #     settle_iter=20; round-1 grid retained in the committed calib JSON history) ---
    cells = []
    for g in (0, 1, 2):
        cells.append(dict(gap=g, C=3, latch=True, kappa_w=kap_sel))
        cells.append(dict(gap=g, C=3, latch=False, kappa_w=0.0))
    cells.append(dict(gap=1, C=4, latch=True, kappa_w=kap_sel))
    cells.append(dict(gap=1, C=4, latch=False, kappa_w=0.0))
    for cell in cells:
        cfg = dict(base); cfg.update(gap=cell["gap"], C=cell["C"], latch=cell["latch"],
                                     kappa_w=cell["kappa_w"])
        task, teacher, sub, ear, pulse_cfg = build(cfg, seed=0)
        Xtr, ytr = task.make_batch(cfg["n_train"], seed=100)
        Xte, yte = task.make_batch(cfg["n_heldout"], seed=300)
        ytr_teach = teacher["decide"](Xtr)
        majority = majority_class_rate(yte)
        pooled = linear_probe_pooled(task, teacher["emb"], Xtr, ytr, Xte, yte)
        ceil = bptt_ceiling(sub, ear, task, Xtr, ytr_teach, Xte, yte, cfg, pulse_cfg, seed=0)
        resv = reservoir_flux_probe(sub, ear, task, Xtr, ytr, Xte, yte, cfg, pulse_cfg)
        key = f"C{cell['C']}_g{cell['gap']}_latch{int(cell['latch'])}_k{cell['kappa_w']:.1f}"
        rec = {"gap": cell["gap"], "C": cell["C"], "latch": cell["latch"],
               "kappa_w": cell["kappa_w"],
               "teacher_acc": teacher["acc"], "majority": majority, "pooled": pooled,
               "bptt_ceiling": ceil, "reservoir_flux": resv,
               "feasible": bool(ceil >= majority + 0.15),
               "reservoir_gap": float(ceil - resv)}
        out["grid"][key] = rec
        if not quiet:
            print(f"  [{key}] teacher={teacher['acc']:.3f} maj={majority:.3f} pooled={pooled:.3f} "
                  f"bptt={ceil:.3f} resv={resv:.3f} feasible={rec['feasible']} "
                  f"gap_resv={rec['reservoir_gap']:+.3f}  ({time.time()-t0:.0f}s)", flush=True)
    # --- selection rule v2 (D-V3-10, disclosed): among FEASIBLE cells, room is the scarce resource
    #     after round 1 (the reservoir saturated everywhere) -> sort by reservoir_gap desc, then g
    #     desc.  No bar or seed is touched by this selection; the arms' floors/margins are unchanged. ---
    feas = [(k, r) for k, r in out["grid"].items() if r["feasible"]]
    sel_key = None
    if feas:
        feas.sort(key=lambda kr: (kr[1]["reservoir_gap"], kr[1]["gap"]), reverse=True)
        sel_key = feas[0][0]
    out["selected_cell"] = sel_key
    if sel_key is None:
        out["verdict_if_frozen"] = "VOID-INFEASIBLE (no feasible cell in the disclosed grid)"
        print("  NO FEASIBLE CELL -> VOID-INFEASIBLE (the decisive reportable finding); arms must not run.")
    else:
        sel = out["grid"][sel_key]
        cfg = dict(base); cfg.update(gap=sel["gap"], C=sel["C"], latch=sel["latch"],
                                     kappa_w=sel["kappa_w"])
        task, teacher, sub, ear, pulse_cfg = build(cfg, seed=0)
        D = feat_offsets(sub, task.seq_len)[1]
        gm = gradcheck_mouth_flux(D, task.M, cfg["beta"])
        gk = gradcheck_k_v3(sub, ear, task, cfg, pulse_cfg)
        out["selected"] = {"config": {k: v for k, v in cfg.items() if k != "seeds"},
                           "mouth_gradcheck": gm, "k_gradcheck": gk}
        print(f"  SELECTED {sel_key}: bptt={sel['bptt_ceiling']:.3f} maj={sel['majority']:.3f} "
              f"pooled={sel['pooled']:.3f} resv={sel['reservoir_flux']:.3f}")
        print(f"  mouth gradcheck: pass={gm['pass']} cos={gm['cos_sim']:.6f} resid={gm['fd_residual']:.2e} "
              f"null={gm['null_grad_max']:.1e}")
        print(f"  K gradcheck@config: pass={gk['pass']} cos_mean={gk['cos_mean']:.3f} "
              f"vals={[round(c,3) for c in gk['cos_vals']]}")
    out["elapsed_s"] = time.time() - t0
    with open(os.path.join(_HERE, "lm_hello_v3_calib.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(f"  wrote lm_hello_v3_calib.json ({out['elapsed_s']:.0f}s)")
    return out


def smoke_cmd():
    t0 = time.time()
    cfg = make_config("smoke")
    print("== LM-HELLO v3 SMOKE (machinery + gradchecks + ring branches + reachability; NOT a verdict) ==")
    rb = ring_branch_selftest()
    print(f"  ring-branch selftest: pass={rb['pass']} branches={rb['occupied_branches']} "
          f"integer_ok={rb['integer_ok']}")
    task, teacher, sub, ear, pulse_cfg = build(cfg, seed=0, quiet=False)
    D = feat_offsets(sub, task.seq_len)[1]
    gm = gradcheck_mouth_flux(D, task.M, cfg["beta"])
    print(f"  mouth(flux) gradcheck: pass={gm['pass']} cos={gm['cos_sim']:.6f} "
          f"resid={gm['fd_residual']:.2e} null={gm['null_grad_max']:.1e}")
    gk = gradcheck_k_v3(sub, ear, task, cfg, pulse_cfg, n_seq=2, n_probe=16)
    print(f"  K gradcheck (smoke cfg, NOT the verdict number): cos_mean={gk['cos_mean']:.3f}")
    Xc, yc = task.make_batch(300, seed=300)
    bars = {"chance": 1.0 / task.M, "majority": majority_class_rate(yc),
            "floor": max(majority_class_rate(yc), 1.0 / task.M), "margin": 0.05, "margin_feas": 0.15}
    reach = reachability_selftest(bars)
    rok = all(v["ok"] for v in reach.values())
    print(f"  reachability selftest: {'PASS' if rok else 'FAIL'} "
          f"({sum(v['ok'] for v in reach.values())}/{len(reach)})")
    # mini end-to-end arms (machinery only)
    Xtr, _ = task.make_batch(cfg["n_train"], seed=100)
    ytr_teach = teacher["decide"](Xtr)
    Xho, yho = task.make_batch(cfg["n_heldout"], seed=300)
    accs, diags = {}, {}
    for arm in ("full", "frozen_k", "shuffle"):
        K, mouth, th0 = train_student(sub, ear, task, Xtr, ytr_teach, cfg, seed=0, arm=arm,
                                      pulse_cfg=pulse_cfg)
        dsc = score_student(sub, K, ear, task, Xho, yho, mouth, th0, cfg, pulse_cfg)
        accs[arm] = [dsc["acc"]]; diags[arm] = [dsc]
    summ = summarize(accs, diags)
    print(f"  arm means (smoke, machinery only): full={summ['full']['mean']:.3f} "
          f"frozen_k={summ['frozen_k']['mean']:.3f} shuffle={summ['shuffle']['mean']:.3f}")
    out = {"mode": "smoke", "ring_branch": rb, "mouth_gradcheck": gm, "k_gradcheck_smoke": gk,
           "reachability_ok": rok, "reachability": reach, "arm_means_smoke": summ,
           "teacher_acc": teacher["acc"], "elapsed_s": time.time() - t0}
    with open(os.path.join(_HERE, "lm_hello_v3_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(f"  wrote lm_hello_v3_results_smoke.json ({out['elapsed_s']:.0f}s)")
    return out


def dev_cmd(gated=False, confirm=False):
    cfg = make_config("verdict" if gated else "dev")
    if gated:
        ok, msg = prereg_committed()
        if not (ok and confirm):
            print(f"REFUSED (gate): prereg_committed={ok} ({msg}); --confirm-verdict={confirm}")
            return None
    tag = "verdict" if gated else "dev"
    os.makedirs(CKPT_DIR, exist_ok=True)
    print(f"== LM-HELLO v3 {tag.upper()} readout ==", flush=True)
    task, teacher, sub0, ear, _ = build(cfg, seed=0)
    pulse_cfg0 = make_pulse_cfg(teacher["emb"], sub0, cfg["kappa_w"], cfg["n_pulse"], seed=0)
    Xtr, ytr = task.make_batch(cfg["n_train"], seed=100)
    Xho, yho = task.make_batch(cfg["n_heldout"], seed=300)
    ytr_teach = teacher["decide"](Xtr)
    majority = majority_class_rate(yho)
    pooled = linear_probe_pooled(task, teacher["emb"], Xtr, ytr, Xho, yho)
    floor = max(majority, pooled)
    resv = reservoir_flux_probe(sub0, ear, task, Xtr, ytr, Xho, yho, cfg, pulse_cfg0)
    print(f"  teacher={teacher['acc']:.3f} majority={majority:.3f} pooled={pooled:.3f} "
          f"floor={floor:.3f} reservoir_flux={resv:.3f}", flush=True)
    arms = ("full", "frozen_k", "shuffle")
    acc = {a: [] for a in arms}
    diag = {a: [] for a in arms}
    for s in cfg["seeds"]:
        sub = SubstrateV3(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=s, latch=cfg["latch"])
        pc = make_pulse_cfg(teacher["emb"], sub, cfg["kappa_w"], cfg["n_pulse"], seed=0)
        for a in arms:
            ck = os.path.join(CKPT_DIR, f"{tag}_{a}_{s}.json")
            if os.path.exists(ck):
                d = json.load(open(ck))
            else:
                t1 = time.time()
                K, mouth, th0 = train_student(sub, ear, task, Xtr, ytr_teach, cfg, seed=s, arm=a,
                                              pulse_cfg=pc)
                d = score_student(sub, K, ear, task, Xho, yho, mouth, th0, cfg, pc)
                d["train_s"] = time.time() - t1
                with open(ck, "w") as f:
                    json.dump(d, f)
            acc[a].append(d["acc"]); diag[a].append(d)
            print(f"  arm={a} seed={s} acc={d['acc']:.3f} pred_max={d['pred_max']:.2f} "
                  f"feat_std={d['feat_std']:.3f}", flush=True)
    summ = summarize(acc, diag)
    # BPTT feasibility (2 seeds at dev tier)
    ceils = []
    for s in cfg["seeds"][:2]:
        ck = os.path.join(CKPT_DIR, f"{tag}_bptt_{s}.json")
        if os.path.exists(ck):
            ceils.append(json.load(open(ck))["acc"])
        else:
            sub = SubstrateV3(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=s, latch=cfg["latch"])
            pc = make_pulse_cfg(teacher["emb"], sub, cfg["kappa_w"], cfg["n_pulse"], seed=0)
            c = bptt_ceiling(sub, ear, task, Xtr, ytr_teach, Xho, yho, cfg, pc, seed=s)
            with open(ck, "w") as f:
                json.dump({"acc": c}, f)
            ceils.append(c)
        print(f"  bptt seed={s} acc={ceils[-1]:.3f}", flush=True)
    summ["bptt_ceil"] = {"mean": float(np.mean(ceils)), "vals": [float(x) for x in ceils]}
    quantum = max(summ["full"]["std"], summ["frozen_k"]["std"], summ["shuffle"]["std"], 1e-3)
    bars = {"chance": 1.0 / task.M, "majority": majority, "floor": floor,
            "margin": 2.0 * quantum, "margin_feas": 0.15}
    verdict = adjudicate(summ, bars)
    # conditional eligibility arm (prereg SS7 f): run ONLY under its trigger
    if verdict["static_token"] == "V3-PAIRING-INDEPENDENT":
        eacc, ediag = [], []
        for s in cfg["seeds"]:
            sub = SubstrateV3(cfg["N_E"], cfg["N_R"], cfg["N_H"], seed=s, latch=cfg["latch"])
            pc = make_pulse_cfg(teacher["emb"], sub, cfg["kappa_w"], cfg["n_pulse"], seed=0)
            K, mouth, th0 = train_student(sub, ear, task, Xtr, ytr_teach, cfg, seed=s, arm="elig",
                                          pulse_cfg=pc)
            d = score_student(sub, K, ear, task, Xho, yho, mouth, th0, cfg, pc)
            eacc.append(d["acc"]); ediag.append(d)
        summ.update(summarize({"elig": eacc}, {"elig": ediag}))
        verdict = adjudicate(summ, bars)
    out = {"mode": tag, "tier": "DEVELOPMENT" if not gated else "FROZEN-CANDIDATE",
           "calibration": {"teacher_acc": teacher["acc"], "majority": majority, "pooled": pooled,
                           "floor": floor, "reservoir_flux": resv},
           "config": {k: v for k, v in cfg.items()},
           "arms": summ, "bars": bars, "quantum": quantum,
           "static_token": verdict["static_token"], "elig_token": verdict["elig_token"],
           "note": "DEVELOPMENT tier: a FROZEN verdict requires separately-assigned fresh referees; "
                   "this readout authorizes no stage transition."}
    fn = "lm_hello_v3_results.json" if gated else "lm_hello_v3_results_dev.json"
    with open(os.path.join(_HERE, fn), "w") as f:
        json.dump(out, f, indent=2)
    print(f"  full={summ['full']['mean']:.3f} frozen_k={summ['frozen_k']['mean']:.3f} "
          f"shuffle={summ['shuffle']['mean']:.3f} bptt={summ['bptt_ceil']['mean']:.3f} "
          f"margin={bars['margin']:.3f}")
    print(f"  STATIC TOKEN [{out['tier']}]: {verdict['static_token']}   ELIG: {verdict['elig_token']}")
    print(f"  wrote {fn}", flush=True)
    return out


def main():
    threading.Thread(target=_watchdog, daemon=True).start()
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--dev", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--confirm-verdict", action="store_true")
    a = ap.parse_args()
    if a.smoke:
        smoke_cmd()
    elif a.probe:
        probe_cmd()
    elif a.calibrate:
        calibrate_cmd()
    elif a.dev:
        dev_cmd(gated=False)
    elif a.run:
        dev_cmd(gated=True, confirm=a.confirm_verdict)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
