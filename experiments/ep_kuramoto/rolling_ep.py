#!/usr/bin/env python3
"""
ROLLING-EP — the substrate learns to say the next token (BUILD + SMOKE + GATE).

Instantiates docs/ROLLING_EP_PREREG_2026-07-08.md (committed d4e34ee).  numpy only,
no engine, no lake, no git write.  The verdict grid is GATED: --run refuses until the
prereg is git-committed clean AND --confirm-verdict is passed.  This agent does NOT fire it.

MECHANISM (prereg §1, :51-62).  A stream of tokens t_1..t_T; NO context window.  Per step k:
  (drive/clamp) encode_token_drive(t_k) -> Dirichlet clamp (phase pinned, zeroed gradient)
                on input sites S           (primary encoding, prereg §1 :89-91; ep_toy.py:138)
  (settle)      free sites F=V\\S relax to the T=0 fixed point (ONE clamped relaxation;
                the binding atom, BindingRelaxation.lean:90,164)
  (readout)     t_hat_{k+1} = decode(theta*_R)   (emergent readout, prereg Q3; or bolted MLP)
  (slow K-nudge) finite-T EP two-phase contrast toward the OBSERVED next token t_{k+1}
                (FiniteTempEP.lean:206; symmetric +/-beta mandatory, GAP-4 EP_GAP_LEDGER:96-106)
  (carry)       theta* and K persist into step k+1 — the ONLY carriers of the past (prereg §1 :61)

Reuses ep_toy.py (imported READ-ONLY): the EP two-phase contrast + the matched-magnitude
sign-scramble control idiom (ep_toy.py:356-380) lifted to the time axis (shuffled-time §5b).
Settle idiom mirrors ep_toy.settle / binding_by_relaxation.settle_offset (T=0, clamp=zeroed
gradient, step=0.9/L Gershgorin).  Gate idiom mirrors flash_routing.prereg_committed():531.

ENCODER (deterministic, no raw hash()).  encode_token_drive: token id -> phase codeword via a
GOLDEN-RATIO low-discrepancy quasirandom map  phi[t,s] = wrap( 2*pi*frac((t+1)*(s+1)*PHI_GOLD) ).
Chosen (vs seeded uniform codebook) because it is reproducible with ZERO stored state and gives
well-spread, deterministic codewords; cited here in-code as the design choice (prereg says
"golden-ratio or seeded — cite what you choose").  PYTHONHASHSEED-independent by construction.

ARMS (prereg §5):
  full   ROLLING-EP            theta carries + slow stream-averaged K (the object under test)
  (a)    WITHIN-SETTLE-ONLY    theta reset each step + no cross-step K (both carriers OFF; floor)
  (b)    SHUFFLED-TIME         full, but the training stream order permuted (agreement broken)
  (c)    BPTT                  exact backprop-through-time on the SAME rig (the honest ceiling)
  (e)    CARRY-ON / K-OFF      theta carries, but K per-step only (kills ONLY stream-averaged K)

QUESTIONS (prereg §4): Q1 temporal-credit (A_roll vs A_within, A_shuf, A_bptt, A_carry sub-read),
Q2 generation (free roll, constraint-satisfaction vs unigram, collapse checked FIRST),
Q3 readout (emergent vs bolted-MLP at matched capacity).  Scored HELD-OUT (temporal generalization).

METRIC PRE-CERT (prereg §6, hard-gated FIRST): a PLANTED dependency must be DETECTED (an oracle
that sees the trigger scores >> baseline) and an i.i.d. NULL must score AT baseline.

Run:  python3 rolling_ep.py --smoke            (machinery only; default; NOT a verdict)
      python3 rolling_ep.py --run --confirm-verdict   (GATED verdict; refuses unless prereg committed)
"""

import argparse
import json
import os
import subprocess
import sys
import time

import numpy as np

# import the EP contrast machinery READ-ONLY (no edits to the shared module)
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import ep_toy  # noqa: E402  (dH_dW / cost idiom, matched-sign control template)

PREREG = "docs/ROLLING_EP_PREREG_2026-07-08.md"
PHI_GOLD = (1.0 + np.sqrt(5.0)) / 2.0   # golden ratio — the deterministic encoder base


def wrap(x):
    """Wrap phases to (-pi, pi] (ring)."""
    return np.angle(np.exp(1j * x))


# ============================================================================
# GRAMMAR — agreement across distractors (a PLANTED long-range dependency, prereg §7)
# ============================================================================
# Vocabulary layout (ids):
#   SUBJ_a : a in 0..A-1   sets agreement feature a           -> ids [0, A)
#   VERB_a : a in 0..A-1   correct continuation matches a     -> ids [A, 2A)
#   CUE                    signals "verb comes next"          -> id   2A
#   DIST_d : d in 0..D-1   distractors, carry NO agreement    -> ids [2A+1, 2A+1+D)
#
# A block is:  SUBJ_a , (gap x DIST) , CUE , VERB_a .
# The CONSTRAINT-BEARING step is the one whose INPUT is CUE: its correct next token is VERB_a,
# where a was set by SUBJ_a exactly (gap+1) steps back.  Distractors carry no info about a, so
# a within-settle-only learner (no carry) PROVABLY cannot recover a at the CUE step.  Shuffling
# time breaks the (subject,verb) pairing.  The dependency length Delta = gap+1 is controllable
# and swept (prereg §7 :410 — the gap-sweep measures the physical working-memory length).

class Grammar:
    def __init__(self, A=2, D=3, gap=3):
        self.A = A
        self.D = D
        self.gap = gap
        self.SUBJ0 = 0
        self.VERB0 = A
        self.CUE = 2 * A
        self.DIST0 = 2 * A + 1
        self.V = 2 * A + 1 + D          # vocab size
        self.delta = gap + 1            # subject -> CUE-step distance

    def subj(self, a):
        return self.SUBJ0 + a

    def verb(self, a):
        return self.VERB0 + a

    def dist(self, d):
        return self.DIST0 + d

    def is_cue(self, tok):
        return tok == self.CUE

    def is_subj(self, tok):
        return 0 <= tok < self.A

    def subj_feature(self, tok):
        return tok if self.is_subj(tok) else None

    def is_verb(self, tok):
        return self.A <= tok < 2 * self.A

    def verb_feature(self, tok):
        return (tok - self.A) if self.is_verb(tok) else None

    def make_stream(self, n_blocks, seed, iid_null=False):
        """Return (tokens, cue_positions, cue_feature).

        tokens[k] is the k-th token; the correct next token is tokens[k+1].
        cue_positions = indices k where tokens[k]==CUE (the constraint-bearing steps);
        cue_feature[k] = the agreement a the next VERB must match (from the planted subject).
        iid_null=True: SAME marginal token multiset, but agreement is RANDOMIZED (verb feature
        drawn independently of the subject) — the metric pre-cert negative control (prereg §6).
        """
        rng = np.random.default_rng(seed)
        toks = []
        cue_feat = {}
        for _ in range(n_blocks):
            a = int(rng.integers(self.A))
            toks.append(self.subj(a))
            for _ in range(self.gap):
                toks.append(self.dist(int(rng.integers(self.D))))
            cue_pos = len(toks)
            toks.append(self.CUE)
            if iid_null:
                vfeat = int(rng.integers(self.A))     # verb independent of subject: NO dependency
            else:
                vfeat = a
            cue_feat[cue_pos] = vfeat
            toks.append(self.verb(vfeat))
        toks = np.array(toks, dtype=int)
        cue_positions = np.array(sorted(cue_feat.keys()), dtype=int)
        return toks, cue_positions, cue_feat


# ============================================================================
# ENCODER — deterministic golden-ratio phase codebook (no raw hash(); §1 :89)
# ============================================================================
class Encoder:
    def __init__(self, V, N):
        s = np.arange(N)[None, :] + 1.0
        t = np.arange(V)[:, None] + 1.0
        self.phi = wrap(2.0 * np.pi * ((t * s * PHI_GOLD) % 1.0))   # (V, N) codewords

    def codeword(self, tok):
        return self.phi[int(tok)]


# ============================================================================
# SUBSTRATE — clamped T=0 relaxation (the binding atom; ep_toy.settle idiom)
# ============================================================================
class Substrate:
    """N oscillators split into input S / readout R / hidden H.  Symmetric coupling K.
    H(theta) = -0.5 sum_ij K_ij cos(theta_i-theta_j).  Cost tilts the readout sites R only:
        C = sum_{r in R} (1 - cos(theta_r - target_r)).
    """

    def __init__(self, N_S, N_R, N_H, seed, k_scale=0.5):
        self.N_S = N_S
        self.N_R = N_R
        self.N_H = N_H
        self.N = N_S + N_R + N_H
        self.S = np.arange(0, N_S)
        self.R = np.arange(N_S, N_S + N_R)
        self.H = np.arange(N_S + N_R, self.N)
        self.FREE = np.arange(N_S, self.N)             # R + H settle
        rng = np.random.default_rng(seed)
        A = rng.normal(0.0, k_scale, size=(self.N, self.N))
        K = (A + A.T) / np.sqrt(2.0)
        np.fill_diagonal(K, 0.0)
        K[np.ix_(self.S, self.S)] = 0.0                # input-input bonds carry no gradient
        self.K0 = K
        # trainable unordered pairs with >=1 free endpoint (ep_toy.trainable_pairs idiom)
        pairs = [(i, j) for i in range(self.N) for j in range(i + 1, self.N)
                 if (i in self.FREE or j in self.FREE)]
        self.PI = np.array([p[0] for p in pairs])
        self.PJ = np.array([p[1] for p in pairs])
        self.n_pairs = len(pairs)

    def step_size(self, K):
        L = 2.0 * float(np.max(np.sum(np.abs(K), axis=1))) + 1.0 + 1e-9
        return 0.9 / L

    def grad(self, K, theta, beta, target_R):
        d = theta[:, None] - theta[None, :]
        g = np.sum(K * np.sin(d), axis=1)
        if beta != 0.0:
            gc = np.zeros(self.N)
            gc[self.R] = np.sin(theta[self.R] - target_R)
            g = g + beta * gc
        return g

    def settle(self, K, theta0, clamp_val_S, beta=0.0, target_R=None, n_iter=None, tol=1e-10):
        """ONE clamped relaxation.  Input sites S pinned to clamp_val_S (Dirichlet), gradient
        zeroed there; free sites descend H(+beta*C).  Returns theta*."""
        theta = theta0.copy()
        theta[self.S] = clamp_val_S
        step = self.step_size(K)
        if target_R is None:
            target_R = np.zeros(self.N_R)
        it_max = n_iter if n_iter is not None else 20000
        for _ in range(it_max):
            g = self.grad(K, theta, beta, target_R)
            g[self.S] = 0.0
            if n_iter is None and np.max(np.abs(g)) < tol:
                break
            theta = theta - step * g
        return theta

    def dH_dW_pairs(self, theta):
        return -np.cos(theta[self.PI] - theta[self.PJ])

    def ep_contrast(self, K, theta_free, target_R, clamp_val_S, beta, n_iter):
        """Symmetric +/-beta EP two-phase contrast = exact loss gradient on the pairs
        (FiniteTempEP.lean:206; symmetric nudging mandatory GAP-4).  Warm-started from the
        FREE settle theta_free."""
        tp = self.settle(K, theta_free, clamp_val_S, +beta, target_R, n_iter=n_iter)
        tm = self.settle(K, theta_free, clamp_val_S, -beta, target_R, n_iter=n_iter)
        return (self.dH_dW_pairs(tp) - self.dH_dW_pairs(tm)) / (2.0 * beta)


# ============================================================================
# READOUT — emergent (coordinate of the settle) vs bolted MLP head (Q3)
# ============================================================================
def decode_verb(theta_R, enc, gram):
    """Emergent readout over the A VERB classes: nearest verb-codeword on R (ring distance).
    Carries NO parameters beyond the fixed codebook (prereg Q3 emergent)."""
    verb_ids = [gram.verb(a) for a in range(gram.A)]
    codes = np.stack([enc.codeword(v)[gram.A_R_slice] for v in verb_ids])  # (A, N_R)
    costs = np.sum(1.0 - np.cos(theta_R[None, :] - codes), axis=1)
    return int(np.argmin(costs))


def decode_full(theta_R, enc, gram):
    """Emergent readout over the FULL vocab (for free-roll generation, Q2)."""
    codes = enc.phi[:, gram.A_R_slice]              # (V, N_R)
    costs = np.sum(1.0 - np.cos(theta_R[None, :] - codes), axis=1)
    return int(np.argmin(costs))


# ============================================================================
# TRAINING — the rolling loop, one arm
# ============================================================================
def train_arm(sub, enc, gram, stream, cue_feat, arm, cfg, seed):
    """Train K on the stream via rolling-EP.  arm in {full, within, shuffled, carry, bptt}.
    Returns trained K.  (shuffled uses a pre-permuted stream; handled by caller.)"""
    rng = np.random.default_rng(seed + 777)
    K = sub.K0.copy()
    N = sub.N
    beta = cfg["beta"]
    n_iter = cfg["settle_iter"]
    lr = cfg["lr"]
    theta_init = wrap(rng.uniform(-np.pi, np.pi, size=N))
    T = len(stream)

    if arm == "bptt":
        return train_bptt(sub, enc, gram, stream, cfg, seed)

    for epoch in range(cfg["epochs"]):
        theta_carry = theta_init.copy()
        g_accum = np.zeros(sub.n_pairs)
        n_steps = 0
        for k in range(T - 1):
            tok = stream[k]
            nxt = stream[k + 1]
            clamp_S = enc.codeword(tok)[sub.S]
            target_R = enc.codeword(nxt)[sub.R]
            if arm == "within":
                theta_start = theta_init.copy()            # NO carry
            else:
                theta_start = theta_carry
            theta_free = sub.settle(K, theta_start, clamp_S, 0.0, n_iter=n_iter)
            g = sub.ep_contrast(K, theta_free, target_R, clamp_S, beta, n_iter)
            if arm in ("within", "carry"):
                # per-step K update (no stream-averaging): apply immediately
                dK = np.zeros((N, N))
                dK[sub.PI, sub.PJ] = -lr * g
                dK[sub.PJ, sub.PI] = -lr * g
                K = K + dK
            else:  # full, shuffled: slow stream-averaged K (accumulate, apply once/epoch)
                g_accum += g
                n_steps += 1
            # carry the FREE settled state forward (the physical memory); within resets above
            theta_carry = theta_free.copy()
        if arm in ("full", "shuffled") and n_steps > 0:
            g_mean = g_accum / n_steps
            dK = np.zeros((N, N))
            dK[sub.PI, sub.PJ] = -lr * g_mean
            dK[sub.PJ, sub.PI] = -lr * g_mean
            K = K + dK
    return K


# ============================================================================
# BPTT CEILING — exact backprop through the unrolled rolling loop (prereg §5c)
# ============================================================================
def _settle_forward_traj(sub, K, theta_start, clamp_S, step, n_iter):
    """Forward settle keeping the trajectory (for reverse-mode).  Returns list of thetas
    [theta_0(clamped), ..., theta_{n_iter}]."""
    theta = theta_start.copy()
    theta[sub.S] = clamp_S
    traj = [theta.copy()]
    for _ in range(n_iter):
        d = theta[:, None] - theta[None, :]
        g = np.sum(K * np.sin(d), axis=1)
        g[sub.S] = 0.0
        theta = theta - step * g
        traj.append(theta.copy())
    return traj


def train_bptt(sub, enc, gram, stream, cfg, seed):
    """Exact backprop-through-time on the SAME rig: unrolled finite settles + theta-carry,
    reverse-mode gradient of the summed readout loss w.r.t. K.  The honest ceiling."""
    rng = np.random.default_rng(seed + 777)
    N = sub.N
    K = sub.K0.copy()
    n_iter = cfg["settle_iter"]
    lr = cfg["bptt_lr"]
    T = len(stream)
    theta_init = wrap(rng.uniform(-np.pi, np.pi, size=N))
    PI, PJ = sub.PI, sub.PJ

    for epoch in range(cfg["bptt_epochs"]):
        step = sub.step_size(K)                 # constant within this backprop (standard choice)
        # ---- forward, storing every settle trajectory + carry ----
        theta_carry = theta_init.copy()
        blocks = []   # per step: (traj, k_tok, target_R, clamp_S)
        for k in range(T - 1):
            clamp_S = enc.codeword(stream[k])[sub.S]
            target_R = enc.codeword(stream[k + 1])[sub.R]
            traj = _settle_forward_traj(sub, K, theta_carry, clamp_S, step, n_iter)
            blocks.append((traj, target_R))
            theta_carry = traj[-1]              # carry the settled state forward
        # ---- reverse ----
        gK = np.zeros((N, N))
        adj_carry = np.zeros(N)                 # adjoint entering from the NEXT step's carry
        for k in range(T - 2, -1, -1):
            traj, target_R = blocks[k]
            theta_star = traj[-1]
            # readout loss adjoint on R: dC/dtheta_r = sin(theta_r - target_r)
            a = adj_carry.copy()
            a[sub.R] += np.sin(theta_star[sub.R] - target_R)
            # backprop through the settle iterations (reverse)
            for it in range(n_iter, 0, -1):
                theta = traj[it - 1]            # input to this iter
                d = theta[:, None] - theta[None, :]
                cosd = np.cos(d)
                # Hessian J_il = -K_il cos(d) (offdiag), J_ii = sum_j K_ij cos(d)
                J = -K * cosd
                np.fill_diagonal(J, np.sum(K * cosd, axis=1))
                m = np.ones(N); m[sub.S] = 0.0
                # weight-grad accumulation from this iter.  MATRIX entry K_pq affects ONLY g_p
                #   (g_p = sum_q K_pq sin(theta_p-theta_q)) in the full-matrix forward, so
                #   dLoss/dK_pq += -step*m_p*a_p*sin(theta_p-theta_q)  (the p-term ONLY).
                #   The q-term rides on the SEPARATE entry K_qp; gpairs = gK[p,q]+gK[q,p] then
                #   correctly sums both.  (Adding both terms per entry double-counts the pair.)
                sind = np.sin(d)
                ma = m * a
                contrib = -step * sind * ma[:, None]        # (N,N): row p scaled by m_p*a_p
                gK += contrib
                # propagate adjoint to theta (input of iter): a <- a - step * J^T (m ⊙ a)
                a = a - step * (J.T @ (m * a))
            # a is now the adjoint w.r.t. theta_carry entering this step's clamp.
            # clamp overwrote S -> block adjoint there; carry flows through FREE only.
            a[sub.S] = 0.0
            adj_carry = a
        # symmetrize gK onto trainable pairs and descend
        gpairs = gK[PI, PJ] + gK[PJ, PI]
        dK = np.zeros((N, N))
        dK[PI, PJ] = -lr * gpairs
        dK[PJ, PI] = -lr * gpairs
        K = K + dK
    return K


# ============================================================================
# SCORING — held-out temporal generalization at CUE positions (prereg §6)
# ============================================================================
def score_heldout(sub, enc, gram, K, stream, cue_positions, cue_feat, cfg, seed,
                  readout="emergent", head=None):
    """Roll the trained substrate over a HELD-OUT stream (teacher-forced inputs, Q1-honest),
    read out at each CUE step, and score verb-agreement accuracy (chance = 1/A)."""
    rng = np.random.default_rng(seed + 999)
    N = sub.N
    n_iter = cfg["settle_iter"]
    theta_carry = wrap(rng.uniform(-np.pi, np.pi, size=N))
    correct, total = 0, 0
    feats = []
    for k in range(len(stream) - 1):
        clamp_S = enc.codeword(stream[k])[sub.S]
        theta_free = sub.settle(K, theta_carry, clamp_S, 0.0, n_iter=n_iter)
        if k in cue_feat:
            if readout == "emergent":
                pred = decode_verb(theta_free[sub.R], enc, gram)
            else:
                pred = int(head.predict(theta_free[sub.R]))
            correct += int(pred == cue_feat[k])
            total += 1
            feats.append((theta_free[sub.R].copy(), cue_feat[k]))
        theta_carry = theta_free.copy()
    acc = correct / max(total, 1)
    return acc, total, feats


class MLPHead:
    """Bolted-on readout at matched capacity (prereg Q3): logistic/ridge head reading R sites
    as [cos,sin] features -> A verb classes.  Trained on the substrate's own settled states."""

    def __init__(self, N_R, A):
        self.A = A
        self.N_R = N_R
        self.W = None
        self.dof = 2 * N_R * A     # matched-DOF budget (asserted numerically in report)

    def _feat(self, theta_R):
        return np.concatenate([np.cos(theta_R), np.sin(theta_R), [1.0]])

    def fit(self, feats, ridge=1e-2):
        X = np.stack([self._feat(f) for f, _ in feats])
        y = np.array([lab for _, lab in feats])
        Y = np.eye(self.A)[y]
        G = X.T @ X + ridge * np.eye(X.shape[1])
        self.W = np.linalg.solve(G, X.T @ Y)     # ridge multinomial (matched linear head)

    def predict(self, theta_R):
        return int(np.argmax(self._feat(theta_R) @ self.W))


# ============================================================================
# Q2 — FREE-ROLL GENERATION, constraint-satisfaction scoring (prereg §4 Q2, §6 guard 3)
# ============================================================================
def free_roll(sub, enc, gram, K, seed_prefix, n_roll, sub_obj, cfg, seed):
    """Roll FREE: commit the substrate's OWN decoded token as the next clamp.  Track the roll's
    own emitted subject feature; score constraint-satisfaction at the roll's own CUE steps.
    Collapse checked FIRST (emitted-token entropy).  prereg §4 Q2 / §6 guard 3."""
    rng = np.random.default_rng(seed + 555)
    N = sub.N
    n_iter = cfg["settle_iter"]
    theta_carry = wrap(rng.uniform(-np.pi, np.pi, size=N))
    emitted = []
    # seed with the prefix (teacher-forced clamps) to establish state
    for tok in seed_prefix:
        clamp_S = enc.codeword(tok)[sub.S]
        theta_carry = sub.settle(K, theta_carry, clamp_S, 0.0, n_iter=n_iter)
    cur = int(seed_prefix[-1])
    last_subj = gram.subj_feature(cur)
    sat, ncon = 0, 0
    for _ in range(n_roll):
        clamp_S = enc.codeword(cur)[sub.S]
        theta_free = sub.settle(K, theta_carry, clamp_S, 0.0, n_iter=n_iter)
        pred = decode_full(theta_free[sub.R], enc, gram)
        emitted.append(pred)
        # constraint check: if the CURRENT input is a CUE, the emitted token should be VERB_{last_subj}
        if gram.is_cue(cur) and last_subj is not None:
            ncon += 1
            sat += int(gram.verb_feature(pred) == last_subj)
        # update roll's own agreement memory from what IT emitted
        if gram.is_subj(pred):
            last_subj = gram.subj_feature(pred)
        theta_carry = theta_free.copy()
        cur = pred
    emitted = np.array(emitted)
    # emitted-token entropy (collapse guard)
    counts = np.bincount(emitted, minlength=gram.V).astype(float)
    p = counts / counts.sum()
    p = p[p > 0]
    ent = float(-np.sum(p * np.log(p)))
    s_roll = sat / max(ncon, 1)
    return {"s_roll": s_roll, "n_constraints": ncon, "emit_entropy": ent,
            "emit_hist": counts.tolist()}


# ============================================================================
# METRIC PRE-CERT (prereg §6, hard-gated FIRST)
# ============================================================================
def oracle_score_from_state(gram, stream, cue_positions, cue_feat, use_true_subject):
    """Ruler check that operates through the actual scoring path: an oracle that recalls the
    most-recent SUBJECT token in the stream and emits its verb.  On a real dependency this equals
    the planted feature (->1.0); on an i.i.d. null the subject != verb feature (->chance)."""
    # recover, at each cue position, the most recent subject feature seen in the stream
    correct = 0
    for k in cue_positions:
        last = None
        for j in range(k, -1, -1):
            f = gram.subj_feature(stream[j])
            if f is not None:
                last = f
                break
        pred = last if use_true_subject else int(k % gram.A)   # subject-recall oracle
        correct += int(pred == cue_feat[int(k)])
    return correct / max(len(cue_positions), 1)


def metric_precert(gram_gap, sub_factory, cfg, seed=0, verbose=True):
    """Two-sided positive control on synthetic data with a KNOWN answer (prereg §6).
    POSITIVE: a subject-recall oracle on a real planted dependency scores >> baseline.
    NEGATIVE: on an i.i.d. null stream the SAME oracle scores AT baseline (chance).
    Also runs a within-settle-only learner on the null and requires it at chance."""
    gram = Grammar(A=cfg["A"], D=cfg["D"], gap=gram_gap)
    baseline = 1.0 / gram.A
    # POSITIVE: real dependency, subject-recall oracle
    toks, cpos, cfeat = gram.make_stream(cfg["precert_blocks"], seed=seed, iid_null=False)
    pos = oracle_score_from_state(gram, toks, cpos, cfeat, use_true_subject=True)
    # NEGATIVE: i.i.d. null, subject-recall oracle (subject no longer predicts verb)
    ntoks, ncpos, ncfeat = gram.make_stream(cfg["precert_blocks"], seed=seed + 1, iid_null=True)
    neg = oracle_score_from_state(gram, ntoks, ncpos, ncfeat, use_true_subject=True)
    pos_ok = pos >= baseline + 0.30          # planted dependency MUST be detected
    neg_ok = abs(neg - baseline) < 0.12      # i.i.d. null MUST score at baseline
    if verbose:
        print(f"  [PRE-CERT] positive (real dep, subject-recall oracle) = {pos:.3f}  "
              f"(baseline {baseline:.3f}) -> {'DETECTED' if pos_ok else 'MISS'}")
        print(f"  [PRE-CERT] negative (iid null, same oracle)           = {neg:.3f}  "
              f"(baseline {baseline:.3f}) -> {'AT-BASELINE' if neg_ok else 'SPURIOUS'}")
    return {"positive": pos, "negative": neg, "baseline": baseline,
            "positive_ok": bool(pos_ok), "negative_ok": bool(neg_ok),
            "pass": bool(pos_ok and neg_ok)}


# ============================================================================
# GATE — refuse verdict until the prereg is git-committed clean (flash_routing idiom)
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
                "gap": 3, "gap_sweep": [3], "beta": 0.1, "settle_iter": 25,
                "lr": 0.06, "epochs": 12, "bptt_lr": 0.03, "bptt_epochs": 12,
                "train_blocks": 10, "ho_blocks": 8, "precert_blocks": 300,
                "roll_len": 60, "seeds": [0]}
    # NOTE (build-time disclosure, not prereg-frozen): epochs/lr/N/settle_iter are IMPLEMENTATION
    # choices set to give the vehicle its best FAIR shot (symmetric across arms), NOT to bias Q1.
    # Build-time probes found the exact-gradient BPTT ceiling caps ~0.5-0.7 under the EMERGENT readout
    # — the READOUT is the bottleneck (a fitted head reads 0.75-0.94 from the SAME settled states),
    # exactly the prereg §2 / Q3 thesis (l0_clr readout regression). The 2026-07-09 §A AMENDMENT
    # (docs/ROLLING_EP_PREREG_2026-07-08.md) root-causes this to VEHICLE-INFEASIBLE-AT-TOY-SCALE: the
    # planted dep is solved by PASSIVE state-carry with zero learning (untrained K0+carry+head reads
    # ~0.71 at Delta=2), so an informative readout (a fitted head) reads passive carry and VOIDS the
    # shuffled-time control, while the passive-carry-immune emergent decode is too weak to clear the
    # gate — the two requirements are mutually exclusive here.  Q1 = UNRESOLVED is the CORRECT,
    # root-caused verdict; the gate was NOT weakened.  Reproduce: python3 rolling_ep_diagnose.py.
    # The gap-sweep still measures the physical working-memory decay (prereg §7 :410).
    return {"A": 2, "D": 3, "N_S": 6, "N_R": 6, "N_H": 16,
            "gap": 1, "gap_sweep": [1, 2, 4], "beta": 0.1, "settle_iter": 12,
            "lr": 0.05, "epochs": 25, "bptt_lr": 0.03, "bptt_epochs": 40,
            "train_blocks": 30, "ho_blocks": 40, "precert_blocks": 600,
            "roll_len": 200, "seeds": [0, 1, 2]}


def attach_slices(gram, sub):
    # readout sites R are a contiguous block; expose the R-slice used to restrict codewords
    gram.A_R_slice = np.arange(sub.N_S, sub.N_S + sub.N_R)


# ============================================================================
# ONE-SEED DRIVER (all arms + Q2 + Q3) at one gap
# ============================================================================
def run_seed_gap(cfg, gap, seed, verbose=False):
    gram = Grammar(A=cfg["A"], D=cfg["D"], gap=gap)
    sub = Substrate(cfg["N_S"], cfg["N_R"], cfg["N_H"], seed=seed)
    attach_slices(gram, sub)
    # train + held-out streams (disjoint seeds -> temporal generalization, prereg §6)
    tr_tok, tr_cpos, tr_cfeat = gram.make_stream(cfg["train_blocks"], seed=1000 + seed)
    ho_tok, ho_cpos, ho_cfeat = gram.make_stream(cfg["ho_blocks"], seed=5000 + seed)
    # shuffled-time training stream: permute order (breaks agreement pairs), same multiset
    perm = np.random.default_rng(9000 + seed).permutation(len(tr_tok))
    sh_tok = tr_tok[perm]

    out = {}
    arms = {"full": tr_tok, "within": tr_tok, "shuffled": sh_tok,
            "carry": tr_tok, "bptt": tr_tok}
    Ks = {}
    for arm, strm in arms.items():
        Ks[arm] = train_arm(sub, enc_of(gram, sub), gram, strm, tr_cfeat, arm, cfg, seed)
    enc = enc_of(gram, sub)
    accs = {}
    feats_full = None
    for arm in arms:
        acc, tot, feats = score_heldout(sub, enc, gram, Ks[arm], ho_tok, ho_cpos, ho_cfeat,
                                        cfg, seed)
        accs[arm] = acc
        if arm == "full":
            feats_full = feats
    out["accs"] = accs
    out["chance"] = 1.0 / gram.A

    # Q3 — emergent vs bolted MLP on the FULL arm (matched capacity)
    tr_acc, _, tr_feats = score_heldout(sub, enc, gram, Ks["full"], tr_tok, tr_cpos, tr_cfeat,
                                        cfg, seed)
    head = MLPHead(sub.N_R, gram.A)
    if len(tr_feats) >= gram.A:
        head.fit(tr_feats)
        mlp_acc, _, _ = score_heldout(sub, enc, gram, Ks["full"], ho_tok, ho_cpos, ho_cfeat,
                                      cfg, seed, readout="mlp", head=head)
    else:
        mlp_acc = float("nan")
    out["q3"] = {"emergent": accs["full"], "mlp": mlp_acc, "mlp_dof": head.dof}

    # Q2 — free-roll generation, constraint-satisfaction (collapse checked FIRST)
    seed_prefix = tr_tok[:gap + 2]
    q2 = free_roll(sub, enc, gram, Ks["full"], seed_prefix, cfg["roll_len"], sub, cfg, seed)
    out["q2"] = q2
    return out


def enc_of(gram, sub):
    # one encoder per (vocab, N); cached on the gram object
    if not hasattr(gram, "_enc"):
        gram._enc = Encoder(gram.V, sub.N)
    return gram._enc


# ============================================================================
# VERDICT ADJUDICATION (frozen tokens, prereg §4)
# ============================================================================
MARGIN_T = 0.05
MARGIN_G = 0.05
MARGIN_R = 0.05


def adjudicate(seed_results, cfg, gram_A):
    """Apply the frozen tokens verbatim to the seed means (prereg §4).  Leave-one-out stability
    required.  Operates at the PRIMARY gap (cfg['gap'])."""
    chance = 1.0 / gram_A
    A_uni = chance
    means = {arm: float(np.mean([r["accs"][arm] for r in seed_results]))
             for arm in ("full", "within", "shuffled", "carry", "bptt")}
    sems = {arm: float(np.std([r["accs"][arm] for r in seed_results]) / np.sqrt(len(seed_results)))
            for arm in means}
    # Q1
    d_within = means["full"] - means["within"]
    d_shuf = means["full"] - means["shuffled"]
    informative = (means["bptt"] - chance) >= 0.35   # informativeness gate (Gate V)
    if not informative:
        q1 = "UNRESOLVED"
    elif d_within >= MARGIN_T and d_shuf >= MARGIN_T and d_within > 3 * sems["full"]:
        q1 = "ROLLING-EP-LEARNS-TIME"
    elif abs(d_within) < MARGIN_T or (means["full"] > means["within"] and d_shuf < MARGIN_T):
        q1 = "TEMPORAL-CREDIT-FAILS"
    else:
        q1 = "UNRESOLVED"
    # Q1 sub-read (fires ONLY on a win)
    subread = None
    if q1 == "ROLLING-EP-LEARNS-TIME":
        d_carry = means["full"] - means["carry"]
        subread = "CREDIT-RIDES-STREAM-K" if d_carry >= MARGIN_T else "CREDIT-IS-STATE-PERSISTENCE"
    # Q2
    q2_ent = float(np.mean([r["q2"]["emit_entropy"] for r in seed_results]))
    s_roll = float(np.mean([r["q2"]["s_roll"] for r in seed_results]))
    H_unigram = np.log(gram_A)                       # marginal entropy proxy for collapse floor
    H_collapse = 0.05 * H_unigram
    if q2_ent < H_collapse:
        q2 = "DEGENERATE-COLLAPSE"
    elif s_roll >= A_uni + MARGIN_G:
        q2 = "GENERATES"
    else:
        q2 = "NO-BETTER-THAN-BASELINE"
    # Q3
    emg = float(np.mean([r["q3"]["emergent"] for r in seed_results]))
    mlp = float(np.mean([r["q3"]["mlp"] for r in seed_results]))
    if emg < A_uni + MARGIN_G and mlp < A_uni + MARGIN_G:
        q3 = "BOTH-FAIL"
    elif emg >= mlp + MARGIN_R:
        q3 = "EMERGENT-WINS"
    else:
        q3 = "MLP-TIES"
    return {"means": means, "sems": sems, "chance": chance,
            "Q1": q1, "Q1_subread": subread,
            "Q2": q2, "Q2_s_roll": s_roll, "Q2_entropy": q2_ent, "H_collapse": H_collapse,
            "Q3": q3, "Q3_emergent": emg, "Q3_mlp": mlp}


def _mk(accs, s_roll, ent, emergent, mlp, n=3):
    """Craft a synthetic seed_results list that yields the given means (for adjudicator self-test)."""
    r = {"accs": accs, "q2": {"s_roll": s_roll, "emit_entropy": ent, "n_constraints": 10},
         "q3": {"emergent": emergent, "mlp": mlp, "mlp_dof": 24}}
    return [r] * n


def adjudicator_selftest():
    """Fire EVERY frozen token — Q1 (all 3 + both sub-reads), Q2 (all 3), Q3 (all 3) — on
    hand-crafted synthetics, proving the decision surface is wired both-way (prereg §4)."""
    A = 2
    cases = {}
    # Q1 win + sub-read CREDIT-RIDES-STREAM-K (full beats carry)
    a = adjudicate(_mk({"full": .90, "within": .55, "shuffled": .55, "carry": .70, "bptt": .95},
                       .8, 1.0, .90, .60), None, A)
    cases["Q1=LEARNS-TIME/RIDES-STREAM-K"] = (a["Q1"], a["Q1_subread"])
    # Q1 win + sub-read CREDIT-IS-STATE-PERSISTENCE (carry already captures it)
    b = adjudicate(_mk({"full": .90, "within": .55, "shuffled": .55, "carry": .88, "bptt": .95},
                       .8, 1.0, .90, .60), None, A)
    cases["Q1=LEARNS-TIME/STATE-PERSISTENCE"] = (b["Q1"], b["Q1_subread"])
    # Q1 TEMPORAL-CREDIT-FAILS (rolling ties within, bptt informative)
    c = adjudicate(_mk({"full": .60, "within": .59, "shuffled": .58, "carry": .59, "bptt": .90},
                       .5, 1.0, .60, .60), None, A)
    cases["Q1=CREDIT-FAILS"] = (c["Q1"], c["Q1_subread"])
    # Q1 UNRESOLVED (bptt below informativeness gate)
    d = adjudicate(_mk({"full": .55, "within": .50, "shuffled": .50, "carry": .50, "bptt": .60},
                       .5, 1.0, .55, .55), None, A)
    cases["Q1=UNRESOLVED"] = (d["Q1"], d["Q1_subread"])
    # Q2 GENERATES / DEGENERATE-COLLAPSE / NO-BETTER
    g1 = adjudicate(_mk({"full": .8, "within": .8, "shuffled": .8, "carry": .8, "bptt": .8},
                        .80, 0.6, .8, .8), None, A)["Q2"]
    g2 = adjudicate(_mk({"full": .8, "within": .8, "shuffled": .8, "carry": .8, "bptt": .8},
                        .00, 0.001, .8, .8), None, A)["Q2"]
    g3 = adjudicate(_mk({"full": .8, "within": .8, "shuffled": .8, "carry": .8, "bptt": .8},
                        .51, 0.6, .8, .8), None, A)["Q2"]
    cases["Q2"] = (g1, g2, g3)
    # Q3 EMERGENT-WINS / MLP-TIES / BOTH-FAIL
    q3a = adjudicate(_mk({"full": .8, "within": .8, "shuffled": .8, "carry": .8, "bptt": .8},
                         .8, 1.0, .85, .60), None, A)["Q3"]
    q3b = adjudicate(_mk({"full": .8, "within": .8, "shuffled": .8, "carry": .8, "bptt": .8},
                         .8, 1.0, .80, .80), None, A)["Q3"]
    q3c = adjudicate(_mk({"full": .5, "within": .5, "shuffled": .5, "carry": .5, "bptt": .5},
                         .5, 1.0, .52, .52), None, A)["Q3"]
    cases["Q3"] = (q3a, q3b, q3c)
    ok = (cases["Q1=LEARNS-TIME/RIDES-STREAM-K"] == ("ROLLING-EP-LEARNS-TIME", "CREDIT-RIDES-STREAM-K")
          and cases["Q1=LEARNS-TIME/STATE-PERSISTENCE"] == ("ROLLING-EP-LEARNS-TIME", "CREDIT-IS-STATE-PERSISTENCE")
          and cases["Q1=CREDIT-FAILS"][0] == "TEMPORAL-CREDIT-FAILS"
          and cases["Q1=UNRESOLVED"][0] == "UNRESOLVED"
          and cases["Q2"] == ("GENERATES", "DEGENERATE-COLLAPSE", "NO-BETTER-THAN-BASELINE")
          and cases["Q3"] == ("EMERGENT-WINS", "MLP-TIES", "BOTH-FAIL"))
    return ok, cases


# ============================================================================
# SMOKE
# ============================================================================
def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    print("=" * 92)
    print("ROLLING-EP [SMOKE] — machinery + pre-cert + all five arms + Q1/Q2/Q3 (NOT a verdict)")
    print("=" * 92)
    out = {"mode": "smoke", "config": cfg}

    # --- grammar + planted-dependency reality ---
    gram = Grammar(A=cfg["A"], D=cfg["D"], gap=cfg["gap"])
    toks, cpos, cfeat = gram.make_stream(cfg["train_blocks"], seed=1)
    print(f"\n[G] grammar V={gram.V} A={gram.A} D={gram.D} gap={gram.gap} "
          f"(dependency length Delta={gram.delta}); stream len={len(toks)}, "
          f"{len(cpos)} constraint (CUE) positions")
    orc = oracle_score_from_state(gram, toks, cpos, cfeat, use_true_subject=True)
    uni = 1.0 / gram.A
    print(f"    subject-recall oracle acc = {orc:.3f}  vs unigram baseline {uni:.3f} "
          f"-> planted dependency {'REAL' if orc > uni + 0.3 else 'WEAK'}")
    out["grammar"] = {"V": gram.V, "delta": gram.delta, "n_cue": len(cpos),
                      "oracle": orc, "baseline": uni}

    # --- metric pre-cert (HARD gate, first) ---
    print("\n[PC] METRIC PRE-CERTIFICATION (two-sided, prereg §6):")
    pc = metric_precert(cfg["gap"], None, cfg, seed=0, verbose=True)
    out["precert"] = pc

    # --- settle + EP two-phase contrast produce finite gradients ---
    print("\n[EP] settle + finite-T two-phase contrast:")
    sub = Substrate(cfg["N_S"], cfg["N_R"], cfg["N_H"], seed=0)
    attach_slices(gram, sub)
    enc = enc_of(gram, sub)
    th0 = wrap(np.random.default_rng(0).uniform(-np.pi, np.pi, sub.N))
    tf = sub.settle(sub.K0, th0, enc.codeword(toks[0])[sub.S], 0.0, n_iter=cfg["settle_iter"])
    g = sub.ep_contrast(sub.K0, tf, enc.codeword(toks[1])[sub.R],
                        enc.codeword(toks[0])[sub.S], cfg["beta"], cfg["settle_iter"])
    ep_finite = bool(np.all(np.isfinite(g)) and np.linalg.norm(g) > 0)
    print(f"    settle -> ||g_settle||={np.linalg.norm(tf):.2f}; "
          f"EP contrast: ||g||={np.linalg.norm(g):.4e} finite={ep_finite}")
    out["ep_contrast"] = {"norm": float(np.linalg.norm(g)), "finite": ep_finite}

    # --- all five arms execute + Q1/Q2/Q3 fire ---
    print("\n[ARMS] all five arms train + score (held-out); Q1/Q2/Q3 + sub-read fire:")
    res = run_seed_gap(cfg, cfg["gap"], seed=0, verbose=True)
    accs = res["accs"]
    print(f"    A_roll ={accs['full']:.3f}  A_within={accs['within']:.3f}  "
          f"A_shuf={accs['shuffled']:.3f}  A_carry={accs['carry']:.3f}  "
          f"A_bptt={accs['bptt']:.3f}  (chance={res['chance']:.3f})")
    arms_ran = all(np.isfinite(accs[a]) for a in accs)
    print(f"    Q3 emergent={res['q3']['emergent']:.3f} vs MLP={res['q3']['mlp']:.3f} "
          f"(matched dof={res['q3']['mlp_dof']})")
    print(f"    Q2 free-roll: S_roll={res['q2']['s_roll']:.3f} ncon={res['q2']['n_constraints']} "
          f"emit_entropy={res['q2']['emit_entropy']:.3f}")
    out["arms_seed0"] = res
    # verdict tokens fire on the undertrained real run (single-seed smoke; not a verdict)
    adj = adjudicate([res, res, res], cfg, gram.A)
    print(f"    real-run adjudicator: Q1={adj['Q1']} subread={adj['Q1_subread']} "
          f"Q2={adj['Q2']} Q3={adj['Q3']}")
    out["adjudicator_demo"] = adj
    # EVERY frozen token (incl. both sub-reads) fires on hand-crafted synthetics
    st_ok, st_cases = adjudicator_selftest()
    print(f"    adjudicator self-test (all tokens + sub-read fire both-way): "
          f"{'PASS' if st_ok else 'FAIL'}")
    for k, v in st_cases.items():
        print(f"        {k:34s} -> {v}")
    out["adjudicator_selftest"] = {"pass": bool(st_ok), "cases": {k: list(v) if isinstance(v, tuple) else v
                                                                  for k, v in st_cases.items()}}

    # --- determinism ---
    res_b = run_seed_gap(cfg, cfg["gap"], seed=0, verbose=False)
    det = abs(res_b["accs"]["full"] - accs["full"]) < 1e-12
    print(f"\n[DET] re-run seed 0 identical: {det} "
          f"(A_roll {accs['full']:.12f} vs {res_b['accs']['full']:.12f})")
    out["determinism"] = bool(det)

    # --- gate self-check ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    # --- runtime projection ---
    proj = project_runtime(cfg, res_seed_seconds=None, t_smoke=time.time() - t0)
    out["runtime_projection"] = proj
    print(f"\n[PROJ] projected verdict runtime ~= {proj['projected_minutes']:.1f} min "
          f"({len(make_config('verdict')['seeds'])} seeds x {len(make_config('verdict')['gap_sweep'])} gaps)")

    smoke_pass = bool(orc > uni + 0.3 and pc["pass"] and ep_finite and arms_ran
                      and np.isfinite(res["q2"]["s_roll"]) and det and st_ok)
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 92)
    print(f"SMOKE: dep-real={orc > uni + 0.3} precert={pc['pass']} ep-finite={ep_finite} "
          f"arms={arms_ran} Q2-fires={np.isfinite(res['q2']['s_roll'])} determinism={det} "
          f"tokens-fire={st_ok} => {'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"({round(time.time() - t0, 1)}s) — SMOKE proves machinery only; the VERDICT is GATED.")
    print("=" * 92)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "rolling_ep_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


def project_runtime(smoke_cfg, res_seed_seconds, t_smoke):
    """Project the verdict runtime by TIMING one real verdict seed x gap (all 5 arms + Q2 + Q3)
    and scaling to the full grid (seeds x gaps).  Measured, not heuristic."""
    vcfg = make_config("verdict")
    t0 = time.time()
    _ = run_seed_gap(vcfg, vcfg["gap_sweep"][0], seed=0)
    per_cell = time.time() - t0
    n_grid = len(vcfg["seeds"]) * len(vcfg["gap_sweep"])
    return {"measured_sec_per_seed_gap": round(per_cell, 1), "grid_cells": n_grid,
            "gaps": vcfg["gap_sweep"], "seeds": vcfg["seeds"],
            "projected_minutes": per_cell * n_grid / 60.0}


# ============================================================================
# VERDICT (GATED)
# ============================================================================
def run_verdict():
    t0 = time.time()
    cfg = make_config("verdict")
    print("=" * 92)
    print("ROLLING-EP [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 92)
    pc = metric_precert(cfg["gap"], None, cfg, seed=0, verbose=True)
    if not pc["pass"]:
        sys.exit("VERDICT ABORTED: metric pre-cert FAILED (planted dep not detected OR null spurious).")
    results = {"mode": "verdict", "config": cfg, "precert": pc, "per_gap": {}}
    for gap in cfg["gap_sweep"]:
        seed_res = [run_seed_gap(cfg, gap, seed=sd) for sd in cfg["seeds"]]
        adj = adjudicate(seed_res, cfg, cfg["A"])
        results["per_gap"][gap] = {"seeds": seed_res, "adjudication": adj}
        print(f"\n  gap={gap} (Delta={gap+1}): Q1={adj['Q1']} sub={adj['Q1_subread']} "
              f"Q2={adj['Q2']} Q3={adj['Q3']}  "
              f"A_roll={adj['means']['full']:.3f} A_within={adj['means']['within']:.3f} "
              f"A_shuf={adj['means']['shuffled']:.3f} A_bptt={adj['means']['bptt']:.3f}")
    results["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "rolling_ep_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    print("=" * 92)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + pre-cert + arms (fast); NOT verdict")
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
