#!/usr/bin/env python3
"""
THE GROWN ENCODER — a LEARNED invariance map on the L0/DRIVE side — CROSS-CONTEXT ROUTING PRE-TEST.

BUILD + SMOKE ONLY.  The verdict grid is GATED (refuses --run until
docs/GROWN_ENCODER_PREREG_2026-07-08.md is git-committed clean).  Implements that prereg (frozen spec).

------------------------------------------------------------------------------------------------
WHERE THIS SITS (the last live routing route).  Seven frozen routing verdicts converge: NO UNTRAINED
readout crosses the cross-context invariance wall.  The L0-KEYED router (commit 0cae979, L0-RAW-ONLY)
showed both UNTRAINED L0 keys (RAW drive + WORLD_I manifold) collapse cross-context (world_i_confirmed=
False); the anchor (exact-match, same surface) still routes ~0.99.  The untested cell of the matrix is a
TRAINED invariance map on the L0/DRIVE side — the hippocampal frame: the dentate gyrus is GROWN by
experience, not hand-wired.  This build tests whether a small encoder, trained by contrastive supervision
on style-variation pairs, can extract a paraphrase-invariant identity code from the SAME L0 drive read the
anchor uses — and, critically, whether it GENERALIZES to identities and styles never seen in training.

THE CONTROLLED REUSE.  The harness is l0_keyed_router.py VERBATIM (task = IDENTITY x STYLE paraphrase
drive; the PROVEN Flash wire fr.ca3_retrieve + fr.eval_flash_arm; the cross-context runner
l0.run_context_xctx; the section-11 memory-control dissociation; the exact-match anchor + VOID control;
the L1-fingerprint floor + ID-ceiling reference lines; the anti-rig seed-disjointness; A0).  The ONLY new
machinery is (1) a trainable encoder f: drive-read -> key; (2) a supervised-contrastive training loop;
(3) an AIRTIGHT generalization split (train identities ∩ test = ∅ AND train styles ∩ test = ∅); (4) the
2x2 [seen/unseen identity x seen/unseen style] evaluation + the anti-lookup gap.

*** THE MAKE-OR-BREAK (the whole experiment) ***
  The encoder must GENERALIZE.  An encoder that only routes TRAINED identities/styles is a LOOKUP =
  the FLASH-ROUTES-BUT-TRIVIAL failure re-dressed.  The HEADLINE cell is unseen-identity x unseen-style
  (pure generalization).  The anti-lookup gap = acc(seen x seen) − acc(unseen x unseen); a large gap with
  a collapsed headline == memorization.  Two anti-triviality guards bind: (i) the DEPLOYED key path is
  ID-FREE — key = f(drive-read), and the ground-truth identity appears ONLY in the training LABELS (a
  legitimate supervision signal), NEVER in the encoder input or the retrieval path (asserted in code);
  (ii) the encoder must beat its OWN UNTRAINED (random-weight) version on the headline cell, so TRAINING —
  not the architecture — is what carries any routing.

TRAINING RULE — TIERED (honest).  This build ships (a) the SUPERVISED-CONTRASTIVE upper bound — the
CAN-IT-BE-DONE ceiling.  A readout map trained by cheap SGD is legitimate: the EP cancellation theorem
(ROUTING_SCOUT_FASTWEIGHT S2) forbids asymmetry in the MEDIUM's plasticity, NOT in a READOUT map computed
downstream of the settled state.  The (b) EP-NATIVE local rule (the program-native question — the encoder
as a small settled map nudged by the EP contrastive signal) is the NAMED FOLLOW-ON, built only if (a)
succeeds; it is NOT claimed here.  A GROWN-ENCODER-ROUTES verdict on (a) is an UPPER BOUND on learnability,
not a program-native mechanism — stated so in every summary.

Run:  python3 grown_encoder.py           # SMOKE (default): train + guard + 2x2 grid + arms (NOT a verdict)
      python3 grown_encoder.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)
"""

import argparse
import contextlib
import inspect
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import l0_keyed_router as l0            # THE HARNESS (task + wire + anchor + control + refs + A0)  VERBATIM

fr = l0.fr                             # flash_routing  (ca3_retrieve + eval_flash_arm + guard)  VERBATIM
dg = l0.dg                             # dg_key_encoder (reference-line idiom)                    VERBATIM
st = l0.st                             # settle_timecourse_key (settle_n_depth + _raw_over)       VERBATIM
rc = l0.rc                             # routing_check  (task + reservoir + anti-cheat)           VERBATIM
wr = l0.wr                             # winding_readout_proto (Fiedler basis + mem-ctrl)         VERBATIM
ev = l0.ev                             # ep_vehicle (T=0 settle; ev.settle_n == st.settle_n_depth)

PREREG = "docs/GROWN_ENCODER_PREREG_2026-07-08.md"

# ============================================================================
# SCALES (inherited from l0/fr VERBATIM — the swap holds every scale fixed)
# ============================================================================
L_INT_SMOKE = l0.L_INT_SMOKE            # 6
N_SETTLE_SMOKE = l0.N_SETTLE_SMOKE      # 30
FP_BINS_SMOKE = l0.FP_BINS_SMOKE        # 32
L_INT_VERDICT = l0.L_INT_VERDICT        # 15
N_SETTLE_VERDICT = l0.N_SETTLE_VERDICT  # 60
FP_BINS_VERDICT = l0.FP_BINS_VERDICT    # 64
N_FIEDLER_VERDICT = l0.N_FIEDLER_VERDICT  # 16
SEEDS_VERDICT = l0.SEEDS_VERDICT        # [101,102,103]

CHANCE = l0.CHANCE                      # 0.125
R = l0.R_BINDINGS                       # 8
KEY_IDX = l0.KEY_IDX                    # arange(0, N_KEY_OSC) — the clamped L0 KEY drive band
TASK_TRAIN_SEED = l0.TASK_TRAIN_SEED
TASK_HO_SEED = l0.TASK_HO_SEED

N_HO_SMOKE = 48
N_HO_VERDICT = 1500

# ============================================================================
# THE ENCODER (§ENC) — a small trainable map f: L0 drive-read -> key.  numpy MLP; cheap SGD.
# ----------------------------------------------------------------------------
# INPUT = the SAME drive-side read the anchor uses: _raw_over(trajectory[0], KEY_IDX) = [cosφ, sinφ] over
#   the KEY band (l0_keyed_router fingerprint_l0 / settle_timecourse_key.py:181 DRIVE0).  ID-FREE:
#   a lossy function of (identity, style, σ_in-noise), NEVER the ground-truth id integer.
# OUTPUT dim >= R (capacity-compliant); ca3_retrieve does nearest-cosine on the encoder embedding.
# ============================================================================
IN_DIM = 2 * rc.N_KEY_OSC               # 12  (== the anchor's drive-read dim; NOT N_KEY_CLASSES => not one-hot id)
HIDDEN = 32                             # DESIGN-CHOICE
OUT_DIM = 16                            # DESIGN-CHOICE; OUT_DIM >= R (capacity-compliant key)
assert OUT_DIM >= R, "encoder key dim must be capacity-compliant (>= R bindings)"
assert IN_DIM != rc.N_KEY_CLASSES, "encoder input must be the drive read, never a one-hot id vector"

# training hyperparameters (frozen DESIGN-CHOICE)
MARGIN = 0.25                           # cosine-embedding margin for negatives
LR = 0.05
MOMENTUM = 0.9
BATCH_IDS = 12                          # identities per minibatch (2 style-views each)
NEG_PER = 4                             # cross-identity negatives sampled per anchor
N_STEPS_SMOKE = 700
N_STEPS_VERDICT = 2500

# anti-rig seeds — DISJOINT from reservoir (101..103), rc.CODE_SEED(89), l0.CODE_SEED_XCTX(606061),
# and every measurement seed (asserted at run start; mirrors l0.assert_codes_disjoint).
ENCODER_INIT_SEED = 717171
TRAIN_DATA_SEED = 818181
UNTRAINED_SEED = 919191                 # the random-weight (never-trained) encoder floor

# ============================================================================
# THE AIRTIGHT GENERALIZATION SPLIT (§SPLIT) — train ∩ test = ∅ on BOTH identity and style
# ----------------------------------------------------------------------------
# identities: rc.N_KEY_CLASSES = 24 -> 14 train / 10 test (|TEST_IDS| >= R so the headline routing task
#   still draws R DISTINCT unseen keys per context).  styles: l0.P_STYLES = 8 -> 5 train / 3 test.
# ============================================================================
TRAIN_IDS = tuple(range(0, 14))
TEST_IDS = tuple(range(14, rc.N_KEY_CLASSES))     # 14..23  (10 ids)
TRAIN_STYLES = (0, 1, 2, 3, 4)
TEST_STYLES = (5, 6, 7)
assert set(TRAIN_IDS).isdisjoint(TEST_IDS), "identity split not disjoint"
assert set(TRAIN_STYLES).isdisjoint(TEST_STYLES), "style split not disjoint"
assert len(TEST_IDS) >= R, "|TEST_IDS| must be >= R (R distinct unseen keys per headline context)"
assert set(TRAIN_STYLES) | set(TEST_STYLES) == set(range(l0.P_STYLES)), "styles must tile [0,P_STYLES)"

CELLS_2X2 = (("seen", "seen"), ("seen", "unseen"), ("unseen", "seen"), ("unseen", "unseen"))
HEADLINE_CELL = ("unseen", "unseen")

# ============================================================================
# ADJUDICATION MARGINS (PINNED — VERBATIM l0 + the anti-lookup additions)
# ============================================================================
ABOVE_CHANCE = l0.ABOVE_CHANCE          # 0.10
BEAT_L1_MARGIN = l0.BEAT_L1_MARGIN      # 0.10
DPRIME_MIN = l0.DPRIME_MIN              # 1.0
DPRIME_LIFT = l0.DPRIME_LIFT            # 0.5
MEM_MATCHED_MARGIN = l0.MEM_MATCHED_MARGIN   # 0.225
PARTIAL_DECAY = l0.PARTIAL_DECAY        # 0.15
ID_CEILING_MIN = l0.ID_CEILING_MIN      # 0.90
XCTX_CONTROL_MAX = l0.XCTX_CONTROL_MAX  # 0.225
BEAT_UNTRAINED_MARGIN = BEAT_L1_MARGIN  # the headline must beat the UNTRAINED encoder by this (training load-bearing)
GAP_TOL = 0.10                          # PINNED (prereg §2.3/§5/§8): anti-lookup gap tolerance. GROWN-ENCODER-
#                                         ROUTES requires GAP = acc(seen×seen)−acc(unseen×unseen) <= GAP_TOL
#                                         (generalization); a LARGE gap with the headline collapsed => MEMORIZES.


# ============================================================================
# ENCODER FORWARD / BACKWARD (numpy MLP; tanh hidden; linear key head)
# ============================================================================
def init_encoder(rng):
    """Xavier-ish init.  Deterministic given rng."""
    return {"W1": rng.normal(0.0, 1.0 / math.sqrt(IN_DIM), (HIDDEN, IN_DIM)),
            "b1": np.zeros(HIDDEN),
            "W2": rng.normal(0.0, 1.0 / math.sqrt(HIDDEN), (OUT_DIM, HIDDEN)),
            "b2": np.zeros(OUT_DIM)}


def encoder_forward(enc, X):
    """X: (n, IN_DIM) -> Z: (n, OUT_DIM); returns cache for backward."""
    A1 = X @ enc["W1"].T + enc["b1"]        # (n, HIDDEN)
    H = np.tanh(A1)
    Z = H @ enc["W2"].T + enc["b2"]         # (n, OUT_DIM)
    return Z, (X, H)


def encoder_backward(enc, cache, gZ):
    """gZ: (n, OUT_DIM) dLoss/dZ -> grads dict (summed over the batch)."""
    X, H = cache
    dW2 = gZ.T @ H                           # (OUT, HIDDEN)
    db2 = gZ.sum(0)
    gH = gZ @ enc["W2"]                       # (n, HIDDEN)
    gA1 = gH * (1.0 - H * H)                  # tanh'
    dW1 = gA1.T @ X                           # (HIDDEN, IN)
    db1 = gA1.sum(0)
    return {"W1": dW1, "b1": db1, "W2": dW2, "b2": db2}


def encoder_apply(enc, x):
    """Single drive-read x (IN_DIM,) -> key (OUT_DIM,).  The DEPLOYED map (ID-free)."""
    h = np.tanh(enc["W1"] @ x + enc["b1"])
    return enc["W2"] @ h + enc["b2"]


def _cos_and_grad(u, v):
    """cos(u,v) and d cos/du, d cos/dv (numpy vectors)."""
    nu = math.sqrt(float(u @ u)) + 1e-12
    nv = math.sqrt(float(v @ v)) + 1e-12
    c = float(u @ v) / (nu * nv)
    dcdu = v / (nu * nv) - c * u / (nu * nu)
    dcdv = u / (nu * nv) - c * v / (nv * nv)
    return c, dcdu, dcdv


def pair_loss_gradZ(Z, pairs, labels):
    """Cosine-embedding pairwise loss over Z (n, OUT).  label 1 = positive (same id, diff style):
    L=1−cos.  label 0 = negative (diff id): L=max(0, cos−MARGIN).  Returns (mean_loss, gZ, diag)."""
    gZ = np.zeros_like(Z)
    tot = 0.0
    pos_cos, neg_cos = [], []
    for (i, j), y in zip(pairs, labels):
        c, dcdu, dcdv = _cos_and_grad(Z[i], Z[j])
        if y == 1:
            tot += (1.0 - c); dc = -1.0; pos_cos.append(c)
        else:
            tot += max(0.0, c - MARGIN); dc = 1.0 if c > MARGIN else 0.0; neg_cos.append(c)
        gZ[i] += dc * dcdu
        gZ[j] += dc * dcdv
    npair = max(1, len(pairs))
    diag = {"mean_pos_cos": float(np.mean(pos_cos)) if pos_cos else float("nan"),
            "mean_neg_cos": float(np.mean(neg_cos)) if neg_cos else float("nan")}
    return tot / npair, gZ / npair, diag


# ============================================================================
# THE DRIVE READ (§ENC) — faithful to the anchor's read: [cosφ, sinφ] over the KEY band of trajectory[0]
# ----------------------------------------------------------------------------
# trajectory[0] KEY band == the injected drive drive_phi(id,style) + σ_in noise (settle_n_depth:146), which
# is W-INDEPENDENT (the clamped input band, before any settle step) — exactly st._raw_over(traj[0],KEY_IDX).
# Training reads come from this SAME construction (a faithfulness gate asserts equality at σ_in=0, §S0).
# ============================================================================
def drive_read(k, s, rng):
    """The L0 drive read for identity k in style s, with a fresh σ_in draw.  == _raw_over(traj[0],KEY_IDX)."""
    phi = l0.drive_phi(k, s) + rng.normal(0.0, st.INPUT_NOISE_SIGMA, rc.N_KEY_OSC)
    return np.concatenate([np.cos(phi), np.sin(phi)])


# ============================================================================
# THE CONTRASTIVE TRAINING LOOP (§TRAIN) — supervised-contrastive UPPER BOUND (tiered)
# ============================================================================
def train_encoder(id_pool, style_pool, n_steps, data_seed=TRAIN_DATA_SEED, init_seed=ENCODER_INIT_SEED,
                  log_every=25):
    """Train f on (id_pool x style_pool) drive reads.  Positive pair = 2 style-views of the SAME identity;
    negatives = cross-identity.  Cheap momentum SGD.  Returns (encoder, history).  The identity label is
    used ONLY to form pairs (supervision) — it never enters the encoder input."""
    enc = init_encoder(np.random.default_rng(init_seed))
    vel = {k: np.zeros_like(v) for k, v in enc.items()}
    rng = np.random.default_rng(data_seed)
    ids = np.asarray(id_pool); styles = np.asarray(style_pool)
    nB = min(BATCH_IDS, len(ids))
    history = {"step": [], "loss": [], "pos_cos": [], "neg_cos": []}
    for step in range(n_steps):
        bids = rng.choice(ids, size=nB, replace=False)
        X, sid = [], []
        for k in bids:
            s2 = rng.choice(styles, size=2, replace=False)          # two DISTINCT styles (the invariance axis)
            for s in s2:
                X.append(drive_read(int(k), int(s), rng)); sid.append(int(k))
        X = np.asarray(X); sid = np.asarray(sid)
        pairs, labels = [], []
        for b in range(nB):                                          # positives: the 2 views of each id
            pairs.append((2 * b, 2 * b + 1)); labels.append(1)
        for i in range(len(X)):                                      # negatives: cross-id
            cand = np.where(sid != sid[i])[0]
            for j in rng.choice(cand, size=min(NEG_PER, len(cand)), replace=False):
                pairs.append((i, int(j))); labels.append(0)
        Z, cache = encoder_forward(enc, X)
        loss, gZ, diag = pair_loss_gradZ(Z, pairs, labels)
        grads = encoder_backward(enc, cache, gZ)
        for key in enc:
            vel[key] = MOMENTUM * vel[key] - LR * grads[key]
            enc[key] = enc[key] + vel[key]
        if step % log_every == 0 or step == n_steps - 1:
            history["step"].append(step); history["loss"].append(float(loss))
            history["pos_cos"].append(diag["mean_pos_cos"]); history["neg_cos"].append(diag["mean_neg_cos"])
    return enc, history


def gradcheck(seed=13):
    """Finite-difference certification of the analytic encoder gradient (the training is only as trustworthy
    as this).  Returns max relative error over a random tiny net + batch + pair set."""
    rng = np.random.default_rng(seed)
    enc = init_encoder(rng)
    X = rng.normal(0, 1, (6, IN_DIM))
    pairs = [(0, 1), (2, 3), (0, 3), (1, 4), (2, 5)]
    labels = [1, 1, 0, 0, 0]

    def loss_of(e):
        Z, _ = encoder_forward(e, X)
        return pair_loss_gradZ(Z, pairs, labels)[0]

    Z, cache = encoder_forward(enc, X)
    _, gZ, _ = pair_loss_gradZ(Z, pairs, labels)
    grads = encoder_backward(enc, cache, gZ)
    eps = 1e-6
    max_rel = 0.0
    for key in enc:
        flat = enc[key].ravel(); g = grads[key].ravel()
        for idx in range(0, len(flat), max(1, len(flat) // 8)):    # sample a few entries per tensor
            orig = flat[idx]
            flat[idx] = orig + eps; lp = loss_of(enc)
            flat[idx] = orig - eps; lm = loss_of(enc)
            flat[idx] = orig
            num = (lp - lm) / (2 * eps)
            rel = abs(num - g[idx]) / (abs(num) + abs(g[idx]) + 1e-9)
            max_rel = max(max_rel, rel)
    return float(max_rel)


# ============================================================================
# THE DEPLOYED KEY PATH (§DEPLOY) — fr.fingerprint swap; reads trajectory[0] (ID-free), applies the encoder
# ============================================================================
_ENCODER = None                          # the installed encoder (set by use_grown)


def fingerprint_grown(theta, family, int_idx, out_idx, L_int, fp_bins, evecs=None):
    """Same signature as fr.fingerprint (theta first, NO id/style/keys).  Reads the L0 drive read
    _raw_over(trajectory[0], KEY_IDX) — the anchor's read — and applies the TRAINED encoder.  The ID never
    touches this path (asserted structurally by the signature + the anti-triviality guard)."""
    traj = st._TRAJ["t"]
    assert traj is not None, "fingerprint_grown called with no recorded trajectory"
    assert np.allclose(theta, traj[-1]), "trajectory/theta mismatch — the L0 read is off its own settle"
    assert _ENCODER is not None, "no encoder installed (use_grown)"
    x = st._raw_over(traj[0], KEY_IDX)                              # L0 drive read (ID-FREE)
    return encoder_apply(_ENCODER, x)


@contextlib.contextmanager
def use_grown(encoder, seed=0, inject=True):
    """Install the trained encoder as the KEY source: rebind fr.fingerprint -> fingerprint_grown and
    fr.run_context_flash -> l0.run_context_xctx (the paraphrase task), set st._STATE (σ_in injection).
    depth is fixed at 0 (the drive read); no wire function is edited; every original restored on exit."""
    global _ENCODER
    old_fp, old_fam, old_prim = fr.fingerprint, fr.FP_FAMILIES, fr.FP_PRIMARY
    old_rcf = fr.run_context_flash
    old_state = dict(st._STATE)
    old_enc = _ENCODER
    fr.fingerprint = fingerprint_grown
    fr.FP_FAMILIES = ("GROWN",)
    fr.FP_PRIMARY = "GROWN"
    fr.run_context_flash = l0.run_context_xctx
    st._STATE["depth"] = 0
    st._STATE["inject"] = bool(inject)
    st._STATE["rng"] = np.random.default_rng(seed)
    st._STATE["sigma"] = st.INPUT_NOISE_SIGMA
    _ENCODER = encoder
    try:
        yield
    finally:
        fr.fingerprint, fr.FP_FAMILIES, fr.FP_PRIMARY = old_fp, old_fam, old_prim
        fr.run_context_flash = old_rcf
        st._STATE.update(old_state)
        _ENCODER = old_enc


# ============================================================================
# SPLIT-RESTRICTED TASK BUILDERS (§SPLIT) — rc.make_context VERBATIM, restricted to a cell's id/style pools
# ============================================================================
def _restrict(c, rng, id_pool, style_pool):
    """Override a base rc context: R distinct keys from id_pool; write/query styles from style_pool with
    s_query != s_write[q] (GENUINE cross-context).  target/mem-target untouched (value-bound, id-agnostic)."""
    c = dict(c)
    ids = np.asarray(id_pool)
    assert len(ids) >= c["R"], "id_pool smaller than R — cannot draw R distinct keys"
    c["keys"] = rng.choice(ids, size=c["R"], replace=False).astype(int)
    sp = np.asarray(style_pool)
    s_write = rng.choice(sp, size=c["R"], replace=True).astype(int)
    others = [int(s) for s in sp if int(s) != int(s_write[c["q"]])]
    c["s_write"] = s_write
    c["s_query"] = int(rng.choice(others))
    return c


def make_split_routing(n, seed, id_pool, style_pool):
    rng = np.random.default_rng(seed)
    return [_restrict(rc.make_context(rng, R), rng, id_pool, style_pool) for _ in range(n)]


def make_split_mem(n, seed, id_pool, style_pool, lag):
    """§11 position-addressed mem-control, restricted to the cell's pools (wr.make_mem_ctrl_contexts idiom)."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        c = rc.make_context(rng, R)
        src = max(0, c["q"] - lag)
        c = dict(c); c["target"] = int(c["vals"][src]); c["dist"] = int(lag)
        out.append(_restrict(c, rng, id_pool, style_pool))
    return out


def cell_pools(cell):
    """(id_axis, style_axis) in {seen,unseen} -> (id_pool, style_pool)."""
    id_pool = TRAIN_IDS if cell[0] == "seen" else TEST_IDS
    style_pool = TRAIN_STYLES if cell[1] == "seen" else TEST_STYLES
    return id_pool, style_pool


# ============================================================================
# TRAIN-POOL STYLE-GAIN RECALIBRATION (§SPLIT, BLOCKER-1 — the calibration must NOT peek at the test pools)
# ----------------------------------------------------------------------------
# l0_keyed_router pins STYLE_GAIN at import over ALL rc.N_KEY_CLASSES x l0.P_STYLES (l0:266 — _code_dprime
# scans range(N_KEY_CLASSES)/range(P_STYLES); _control_acc_at over full-bank make_xctx_contexts).  That is a
# SPLIT LEAK: the test identities/styles enter a fitted quantity the rig consumes via l0.drive_phi.  The
# prereg (§2.1 "Calibration must not peek") froze the pin on TRAIN_IDS x TRAIN_STYLES ONLY.  We re-run the
# IDENTICAL calibration scan (l0._calibrate_style_gain, VERBATIM rule: among gains whose exact-match control
# FAILS keep raw-code d' closest to 1.0) restricted to the train pools, then rebind l0.STYLE_GAIN so every
# downstream drive_phi (anchor, references, cells) uses the calibration-clean gain.
# ============================================================================
def _code_dprime_train(gain, id_pool, style_pool):
    """RAW-code cross-context d' (l0._code_dprime VERBATIM rule) restricted to the TRAIN pools: S = cross-
    IDENTITY (same style style_pool[0]), Nz = same-IDENTITY cross-STYLE over style_pool (the invariance axis)."""
    ids = list(id_pool); styles = list(style_pool)
    keys0 = {k: l0._code_key(k, styles[0], gain) for k in ids}
    inter = [1.0 - fr._cos(keys0[a], keys0[b])
             for i, a in enumerate(ids) for b in ids[i + 1:]]
    intra = []
    for k in ids:
        ks = {s: l0._code_key(k, s, gain) for s in styles}
        for i in range(len(styles)):
            for j in range(i + 1, len(styles)):
                intra.append(1.0 - fr._cos(ks[styles[i]], ks[styles[j]]))
    S = float(np.mean(inter)); Nz = float(np.mean(intra))
    return S / Nz if Nz > 1e-12 else float("inf")


def recalibrate_style_gain_train(calib_n=600, calib_seed=515151):
    """Re-run l0's style-gain calibration on TRAIN_IDS x TRAIN_STYLES ONLY (no test id/style may touch a
    fitted quantity).  ASSERTS the calibration inputs are a subset of the train pools.  Returns a diag dict;
    does NOT mutate l0.STYLE_GAIN (the caller installs it)."""
    calib = make_split_routing(calib_n, calib_seed, TRAIN_IDS, TRAIN_STYLES)
    # ASSERT: every calibration context draws only from the train pools (the split's whole point).
    train_id_set, train_st_set = set(TRAIN_IDS), set(TRAIN_STYLES)
    for c in calib:
        assert set(int(k) for k in c["keys"]).issubset(train_id_set), "calib key leaks a TEST identity"
        assert set(int(s) for s in c["s_write"]).issubset(train_st_set), "calib s_write leaks a TEST style"
        assert int(c["s_query"]) in train_st_set, "calib s_query leaks a TEST style"
    ceil = CHANCE + l0.CONTROL_CALIB_MARGIN
    scan, passing = [], []
    for gain in np.geomspace(0.3, 12.0, 120):
        dp = _code_dprime_train(gain, TRAIN_IDS, TRAIN_STYLES)
        ca = l0._control_acc_at(gain, calib)                 # VERBATIM l0 control on TRAIN-only contexts
        scan.append({"gain": float(gain), "dprime": float(dp), "control_acc": float(ca)})
        # STRICT in-band [RAW_DPRIME_LO, RAW_DPRIME_HI] (was RAW_DPRIME_HI+0.05, which admitted an aliased
        # high-gain crossing) AND train-control below the calibration ceiling.
        if ca <= ceil and l0.RAW_DPRIME_LO <= dp <= l0.RAW_DPRIME_HI:
            passing.append((float(gain), float(dp), float(ca)))
    # ------------------------------------------------------------------------------------------------------
    # SELECTION RULE — LOWEST GAIN in band (MINIMAL-PERTURBATION), leak-free.  [SCALE-RECALIBRATION FIX]
    # The verdict was VOID (commit ddc61a5): the old rule ("d' closest to 1.0" over dp<=1.15) selected an
    # ALIASED high-gain crossing (gain=9.9633, train-d'=0.999) whose surface codes are torus-wrap-scrambled;
    # that gain's train-pool control failed (0.102) but the HEADLINE (TEST-pool: 3 styles vs train's 5) control
    # ROUTED (0.288 > 0.225), voiding the task.  The MINIMAL gain reaching d' in-band is the smallest style
    # perturbation that equalizes the surface d' (style-variation == identity-variation) with NO torus wrap,
    # so the surface geometry is faithful and extrapolates monotonically to any id/style SUBSET (incl. the
    # held-out headline).  Decided WITHOUT reference to any TEST-pool measurement (leak-free); the independent
    # PRE-RUN HEADLINE GATE (headline_control_gate) is the arbiter that the control actually fails at scale.
    # ------------------------------------------------------------------------------------------------------
    if passing:
        gain, dp, ca = min(passing, key=lambda t: t[0])      # LOWEST gain in band (minimal perturbation)
        selection_rule = "lowest_gain_in_band(minimal_style_perturbation)"
    else:
        s = min(scan, key=lambda r: r["control_acc"]); gain, dp, ca = s["gain"], s["dprime"], s["control_acc"]
        selection_rule = "fallback_min_control(NO_in_band_gate_passer)"
    in_band = bool(l0.RAW_DPRIME_LO <= dp <= l0.RAW_DPRIME_HI)
    return {"gain_train": float(gain), "raw_code_dprime": float(dp), "control_acc": float(ca),
            "in_band": in_band, "n_passing": len(passing), "calib_n": calib_n, "calib_seed": calib_seed,
            "control_calib_ceil": float(ceil), "selection_rule": selection_rule,
            "dprime_band": [float(l0.RAW_DPRIME_LO), float(l0.RAW_DPRIME_HI)], "scan": scan}


# INSTALL the train-calibrated gain at import (mirrors l0:266's import-time pin, but LEAK-FREE): rebind
# l0.STYLE_GAIN so every drive_phi downstream (training reads, anchor, references, cells) is consistent and
# calibration-clean.  The original global (leaky) pin is retained for the disclosed old-vs-new report.
STYLE_GAIN_GLOBAL_LEAKY = l0.STYLE_GAIN                       # l0's all-24x8 pin (the leak we are replacing)
_CALIB_TRAIN = recalibrate_style_gain_train()
STYLE_GAIN_TRAIN = _CALIB_TRAIN["gain_train"]
l0.STYLE_GAIN = STYLE_GAIN_TRAIN                              # <-- the rebind: all downstream drive_phi uses this
# VOID controls re-verified at the new gain (both must hold, else the calibration broke the task):
#   (i) raw cross-context d' still ~1.0 (in-band) — the paraphrase surface has no usable margin; AND
#   (ii) exact-match control FAILS (< XCTX_CONTROL_MAX) — surface matching does not solve the held-out task.
_CALIB_TRAIN["void_dprime_in_band"] = _CALIB_TRAIN["in_band"]
_CALIB_TRAIN["void_control_fails"] = bool(_CALIB_TRAIN["control_acc"] < XCTX_CONTROL_MAX)
_CALIB_TRAIN["style_gain_leaky_global"] = float(STYLE_GAIN_GLOBAL_LEAKY)
_CALIB_TRAIN["gain_shift_abs"] = float(abs(STYLE_GAIN_TRAIN - STYLE_GAIN_GLOBAL_LEAKY))
_CALIB_TRAIN["gain_shift_frac"] = float(abs(STYLE_GAIN_TRAIN - STYLE_GAIN_GLOBAL_LEAKY)
                                        / max(1e-12, STYLE_GAIN_GLOBAL_LEAKY))


# ============================================================================
# PRE-RUN HEADLINE CONTROL GATE (§A5, SCALE-RECALIBRATION) — the control-fails condition asserted AT SCALE
# ----------------------------------------------------------------------------
# The verdict VOID (commit ddc61a5) tripped because the exact-match control was verified only on the TRAIN-pool
# CALIBRATION contexts (train-control 0.102), never on the HEADLINE (TEST-pool) cell the VOID gate actually
# measures — where it ROUTED (0.288 >= XCTX_CONTROL_MAX).  This gate closes that hole: it computes the exact
# genuine-invariance VOID object — l0.exact_match_control (pure surface-code nearest-cosine) — on the ACTUAL
# headline (unseen id x unseen style) verdict contexts, at the train-calibrated gain, BEFORE the grid runs.
# It is LEAK-LEGAL: the gain is already fit train-only (leak-free); this is the VOID *measurement* the verdict
# performs anyway, moved earlier so an infeasible task aborts before wasting the grid (task requirement).
# If it fails, the task is not certifiably cross-context at this scale -> TASK-INFEASIBLE-AT-SCALE (honest).
# ============================================================================
def headline_control_gate(n=N_HO_VERDICT, seed=TASK_HO_SEED):
    """Compute the exact-match VOID control on the ACTUAL headline (TEST-pool) contexts at the installed gain.
    Returns {control_acc, gate, passes, raw_code_dprime_train, dprime_in_band, n}.  A measurement, not a fit."""
    assert l0.STYLE_GAIN == STYLE_GAIN_TRAIN, "headline gate run before the train-calibrated gain was installed"
    hl_ids, hl_styles = cell_pools(HEADLINE_CELL)
    xctx_hl = make_split_routing(n, seed, hl_ids, hl_styles)
    ctl = l0.exact_match_control(xctx_hl)["acc"]
    return {"control_acc": float(ctl), "gate": float(XCTX_CONTROL_MAX),
            "passes": bool(ctl < XCTX_CONTROL_MAX),
            "raw_code_dprime_train": float(_CALIB_TRAIN["raw_code_dprime"]),
            "dprime_in_band": bool(_CALIB_TRAIN["in_band"]), "n": int(n),
            "headline_pools": {"ids": list(hl_ids), "styles": list(hl_styles)}}


_HEADLINE_GATE = headline_control_gate()   # deterministic (pure code); surfaced in smoke, enforced in verdict


# ============================================================================
# CROSS-CONTEXT PATTERN SEPARATION restricted to a cell's pools (l0.pattern_separation_xctx idiom)
# ============================================================================
def pattern_separation_split(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, fam,
                             id_pool, style_pool, n_key_probe=10, seed=707):
    """S/Nz/d' on the cell's identities.  Nz = same identity, TWO DIFFERENT styles from style_pool (the
    invariance axis); S = different identities (shared style).  Reads fr.fingerprint (the grown key)."""
    free_idx = ev.FREE_IDX
    rng = np.random.default_rng(seed)
    ids = np.asarray(id_pool)
    ids = rng.choice(ids, size=min(n_key_probe, len(ids)), replace=False)
    sp = np.asarray(style_pool)
    fps = {}
    for k in ids:
        fps[int(k)] = []
        s_pair = rng.choice(sp, size=2, replace=False)
        for s in s_pair:
            distractors = rng.choice([x for x in id_pool if x != int(k)], size=R - 1, replace=False)
            th = rc._fixed_init(n_tot, free_idx)
            for kk in distractors:
                th[rc.KEY_SLC] = l0.drive_phi(int(kk), int(rng.choice(sp)))
                th[rc.VAL_SLC] = rc.PHI_VAL[int(rng.integers(rc.N_VAL_CLASSES))]
                th = ev.settle_n(W, th, 0.0, None, n_settle)
            th[rc.KEY_SLC] = l0.drive_phi(int(k), int(s))
            th[rc.VAL_SLC] = rc.QUERY_CODE
            th_key = ev.settle_n(W, th, 0.0, None, n_settle)
            fps[int(k)].append(fr.fingerprint(th_key, fam, int_idx, out_idx, L_int, fp_bins, evecs))
    intra = [1.0 - fr._cos(fps[k][0], fps[k][1]) for k in fps]
    ks = list(fps)
    inter = [1.0 - fr._cos(fps[ks[a]][0], fps[ks[b]][0])
             for a in range(len(ks)) for b in range(a + 1, len(ks))]
    S = float(np.mean(inter)); Nz = float(np.mean(intra))
    dprime = float(S / Nz) if Nz > 1e-9 else float("inf")
    return {"family": fam, "inter_key_sep_S": S, "intra_key_noise_Nz": Nz, "dprime_S_over_Nz": dprime,
            "intra_key_noise_positive": bool(Nz > 1e-6)}


# ============================================================================
# MEASURE ONE 2x2 CELL through the UNCHANGED wire (§DEPLOY)
# ============================================================================
def measure_cell_grown(encoder, cell, contexts, mem_contexts, W, L_int, n_settle, int_idx, out_idx, n_tot,
                       evecs, fp_bins, seed):
    id_pool, style_pool = cell_pools(cell)
    with use_grown(encoder, seed=seed, inject=True):
        arm = fr.eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                "GROWN", beta_flash=None, target_key="target")
        sep = pattern_separation_split(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins, "GROWN",
                                       id_pool, style_pool, n_key_probe=min(10, len(id_pool)), seed=seed)
        interaction = mem_acc = None
        if mem_contexts is not None:
            mem = fr.eval_flash_arm(mem_contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                                    fp_bins, "GROWN", beta_flash=None, target_key="target")
            mem_acc = mem["acc"]; interaction = arm["acc"] - mem["acc"]
    return {"cell": list(cell), "id_axis": cell[0], "style_axis": cell[1], "acc": arm["acc"],
            "accd": arm["accd"], "frac_margin_pos": arm["frac_margin_pos"],
            "dprime": sep["dprime_S_over_Nz"], "intra_key_noise_Nz": sep["intra_key_noise_Nz"],
            "decay": dg._decay(arm["accd"]), "interaction": interaction, "mem_ctrl_acc": mem_acc,
            "headline": bool(tuple(cell) == HEADLINE_CELL)}


# ============================================================================
# THE ADJUDICATOR — frozen both-way tokens (§VERDICT)
# ============================================================================
def _routes(cell, floor_acc, floor_dp, fixedk_crit):
    return l0._routes(cell, floor_acc, fixedk_crit) and l0._lifts(cell, floor_dp)


def adjudicate_grown(cells, floor, untrained_acc, anchor_acc, control_acc, id_ceiling_acc, fixedk_crit,
                     split_ok, anticheat_pass=True):
    """cells: dict {(id_axis,style_axis): cell dict}.  Frozen tokens:
      VOID          : A0 fails / split not disjoint / anchor does NOT route / exact-match control ROUTES.
      GROWN-ENCODER-ROUTES        : the HEADLINE cell (unseen id x unseen style) routes AND lifts d' AND is
                                    memory-dissociated AND beats the UNTRAINED encoder by BEAT_UNTRAINED =>
                                    the invariance is LEARNABLE from experience => routing closes
                                    constructively (an UPPER BOUND via supervised contrastive; EP-native TBD).
      CANT-LEARN                  : even the TRAINED cell (seen x seen) fails to route => the invariance is
                                    not extractable even with supervision at L0 (contradicts the anchor => diagnose).
      PARTIAL                     : one generalization axis routes (unseen-style OR unseen-id) but the
                                    headline does not; OR the headline lifts d'/beats chance but not the full gate.
      MEMORIZES-NOT-GENERALIZES   : the trained cell routes but NOTHING generalizes (headline collapsed) =>
                                    the encoder is a LOOKUP (the FLASH-ROUTES-BUT-TRIVIAL failure re-dressed)."""
    floor_dp, floor_acc = floor["dprime"], floor["acc"]
    void = []
    if not anticheat_pass:
        void.append("A0_anticheat_fail")
    if not split_ok:
        void.append("split_not_disjoint")
    if anchor_acc < ID_CEILING_MIN:
        void.append(f"anchor_does_not_route({anchor_acc:.3f}<{ID_CEILING_MIN})")
    if control_acc >= XCTX_CONTROL_MAX:
        void.append(f"exact_match_control_routes({control_acc:.3f}>={XCTX_CONTROL_MAX})")
    if void:
        return {"TOKEN": "VOID", "void_reasons": void, "anchor_acc": anchor_acc,
                "control_acc": control_acc, "id_ceiling_acc": id_ceiling_acc}

    ss = cells[("seen", "seen")]; su = cells[("seen", "unseen")]
    us = cells[("unseen", "seen")]; uu = cells[HEADLINE_CELL]
    routes = lambda c: _routes(c, floor_acc, floor_dp, fixedk_crit)   # noqa: E731
    lookup_gap = float(ss["acc"] - uu["acc"])
    gap_small = bool(lookup_gap <= GAP_TOL)                            # prereg §2.3/§5 anti-lookup conjunct
    # GROWN-ENCODER-ROUTES (prereg §5): headline routes AND lifts d' AND beats the UNTRAINED encoder AND
    # GENERALIZES (gap <= GAP_TOL).  The gap_small conjunct is LOAD-BEARING: without it a lookup that routes
    # only trained keys (big gap) could be awarded the headline token — the FLASH-ROUTES-BUT-TRIVIAL failure.
    headline_routes = (routes(uu) and (uu["acc"] - untrained_acc) >= BEAT_UNTRAINED_MARGIN and gap_small)
    trained_routes = routes(ss)
    partial_signal = (routes(su) or routes(us)
                      or (l0._lifts(uu, floor_dp) and (uu["acc"] - CHANCE) >= ABOVE_CHANCE))

    if headline_routes:
        token = "GROWN-ENCODER-ROUTES"
    elif not trained_routes:
        token = "CANT-LEARN"
    elif partial_signal:
        token = "PARTIAL"
    else:
        token = "MEMORIZES-NOT-GENERALIZES"

    return {"TOKEN": token, "void_reasons": [],
            "headline_routes": bool(headline_routes), "trained_routes": bool(trained_routes),
            "anti_lookup_gap": lookup_gap, "gap_small": gap_small, "GAP_TOL": GAP_TOL,
            "generalizes": bool(token == "GROWN-ENCODER-ROUTES"),
            "cell_acc": {f"{a}_{b}": cells[(a, b)]["acc"] for (a, b) in CELLS_2X2},
            "cell_dprime": {f"{a}_{b}": cells[(a, b)]["dprime"] for (a, b) in CELLS_2X2},
            "cell_interaction": {f"{a}_{b}": cells[(a, b)]["interaction"] for (a, b) in CELLS_2X2},
            "unseen_style_only_routes": bool(routes(su)), "unseen_id_only_routes": bool(routes(us)),
            "floor": floor, "untrained_headline_acc": untrained_acc, "anchor_acc": anchor_acc,
            "control_acc": control_acc, "id_ceiling_acc": id_ceiling_acc, "fixedk_crit": fixedk_crit,
            "margins": {"ABOVE_CHANCE": ABOVE_CHANCE, "BEAT_L1_MARGIN": BEAT_L1_MARGIN,
                        "DPRIME_MIN": DPRIME_MIN, "DPRIME_LIFT": DPRIME_LIFT,
                        "MEM_MATCHED_MARGIN": MEM_MATCHED_MARGIN, "PARTIAL_DECAY": PARTIAL_DECAY,
                        "BEAT_UNTRAINED_MARGIN": BEAT_UNTRAINED_MARGIN, "ID_CEILING_MIN": ID_CEILING_MIN,
                        "XCTX_CONTROL_MAX": XCTX_CONTROL_MAX, "MARGIN": MARGIN, "GAP_TOL": GAP_TOL},
            "TRAINING_RULE": "supervised-contrastive (CAN-IT-BE-DONE upper bound); EP-native = named follow-on",
            "ANTI_TRIVIALITY": "key = f(drive-read); id only in training LABELS; deployed path id-free"}


# ============================================================================
# ANTI-RIG (§ANTI) — encoder seeds DISJOINT from reservoir/basis/measurement seeds; deployed path id-free
# ============================================================================
def assert_encoder_disjoint(measurement_seeds, reservoir_seeds):
    disjoint_from = set(measurement_seeds) | set(reservoir_seeds) | {rc.CODE_SEED, l0.CODE_SEED_XCTX}
    for s in (ENCODER_INIT_SEED, TRAIN_DATA_SEED, UNTRAINED_SEED):
        assert s not in disjoint_from, f"encoder seed {s} overlaps a reservoir/basis/measurement seed"
    # structural: the deployed key path takes ONLY theta; the encoder input is the drive read, not the id
    fp_args = list(inspect.signature(fingerprint_grown).parameters)
    assert "keys" not in fp_args and "id" not in fp_args and "style" not in fp_args, \
        "fingerprint_grown signature leaks a task label"
    for fn in (drive_read, encoder_apply):
        args = list(inspect.signature(fn).parameters)
        assert "ctx" not in args and "keys" not in args, f"{fn.__name__} leaks the task labels"
    return {"encoder_init_seed": ENCODER_INIT_SEED, "train_data_seed": TRAIN_DATA_SEED,
            "untrained_seed": UNTRAINED_SEED, "reservoir_seeds": list(reservoir_seeds),
            "code_seed": rc.CODE_SEED, "xctx_code_seed": l0.CODE_SEED_XCTX, "disjoint": True}


# ============================================================================
# RUNTIME PROJECTION (micro-bench × the frozen verdict grid)
# ============================================================================
def project_runtime(encoder):
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    ctx = make_split_routing(1, 1, TRAIN_IDS, TRAIN_STYLES)[0]
    with use_grown(encoder, seed=0):
        l0.run_context_xctx(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
        t0 = time.time(); nb = 2
        for _ in range(nb):
            l0.run_context_xctx(W, ctx, ns, n_tot, ev.FREE_IDX, int_idx, out_idx, L, FP_BINS_VERDICT, evecs)
        sec_flash = (time.time() - t0) / nb
    n_phase, n_seed = 1, len(SEEDS_VERDICT)      # grown key is W-independent; run at critical only
    n_cells = len(CELLS_2X2)
    ctx_total = 2 * N_HO_VERDICT                  # routing + mem-ctrl per cell
    cell_runs = n_phase * n_seed * n_cells * ctx_total
    ref_runs = n_phase * n_seed * (2 * N_HO_VERDICT + N_HO_VERDICT)   # L1 floor + anchor + untrained headline
    total = (cell_runs + ref_runs) * sec_flash
    return {"sec_per_flash_context_run": sec_flash, "cell_context_runs": int(cell_runs),
            "reference_context_runs": int(ref_runs), "N_INT": n_int,
            "capacity_compliant": bool(R <= math.floor(l0.PHASOR_ALPHA_C * n_int)),
            "R_over_Pmax": float(R / (l0.PHASOR_ALPHA_C * n_int)),
            "projected_hours": total / 3600.0,
            "note": "grown key reads trajectory[0] (W-independent, like the RAWDRIVE anchor); the verdict "
                    "runs at criticality across 3 seeds (σ_in varies the read); the reservoir enters only "
                    "the L1-floor reference + the certificates."}


# ============================================================================
# GATE — refuse --run until the prereg is git-committed clean (house idiom; VERBATIM shape)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))    # foundation/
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
# SMOKE — train + guards + the 2x2 grid + anti-lookup gap (NOT a verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns, fpb = L_INT_SMOKE, N_SETTLE_SMOKE, FP_BINS_SMOKE
    print("=" * 110)
    print("THE GROWN ENCODER — CROSS-CONTEXT ROUTING PRE-TEST [SMOKE] — train a learned L0 invariance map; "
          "the airtight 2x2 generalization split + the anti-lookup gap (NOT a verdict)")
    print("=" * 110)
    out = {"mode": "smoke",
           "scale": {"L_INT": L, "N_SETTLE": ns, "FP_BINS": fpb, "K_CRIT": rc.K_CRIT, "R": R,
                     "sigma_in": st.INPUT_NOISE_SIGMA, "STYLE_GAIN": l0.STYLE_GAIN,
                     "STYLE_GAIN_leaky_global": STYLE_GAIN_GLOBAL_LEAKY, "STYLE_GAIN_train": STYLE_GAIN_TRAIN,
                     "IN_DIM": IN_DIM, "HIDDEN": HIDDEN, "OUT_DIM": OUT_DIM},
           "split": {"train_ids": list(TRAIN_IDS), "test_ids": list(TEST_IDS),
                     "train_styles": list(TRAIN_STYLES), "test_styles": list(TEST_STYLES),
                     "headline_cell": list(HEADLINE_CELL)},
           "training_rule": "supervised-contrastive UPPER BOUND (EP-native = named follow-on)",
           "chance": CHANCE}

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    Wc = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = wr._torus_laplacian_low_evecs(L, wr.N_FIEDLER)
    meas_seed = 707

    # --- S0. read-pathway faithfulness (training read == deployment read at σ_in=0) + gradcheck ---
    print("\n[S0] read-pathway faithfulness (drive_read == _raw_over(traj[0]) at σ_in=0) + encoder gradcheck:")
    st._STATE["inject"] = False; st._STATE["depth"] = 0
    th = rc._fixed_init(n_tot, ev.FREE_IDX); th[rc.KEY_SLC] = l0.drive_phi(3, 2); th[rc.VAL_SLC] = rc.QUERY_CODE
    th = ev.settle_n(Wc, th, 0.0, None, ns)
    wire_read = st._raw_over(st._TRAJ["t"][0], KEY_IDX)
    direct_read = np.concatenate([np.cos(l0.drive_phi(3, 2)), np.sin(l0.drive_phi(3, 2))])
    faithful = bool(np.allclose(wire_read, direct_read))
    grc = gradcheck()
    grad_ok = bool(grc < 1e-4)
    print(f"    training-read == wire traj[0] read (σ_in=0): {faithful}   |   gradcheck max-rel-err={grc:.2e} "
          f"-> {'PASS' if grad_ok else 'FAIL'}")
    out["s0_faithful_read"] = faithful; out["s0_gradcheck_max_rel"] = grc; out["s0_grad_ok"] = grad_ok

    # --- S1. A0: task content-addressed (rc anti-cheat VERBATIM) ---
    print("\n[S1] A0 — TASK content-addressed?  rc recency oracles at chance + memory-only ESN fails (VERBATIM):")
    orc = rc.oracle_accuracies(rc.make_contexts(3000, seed=1))
    recency_ok = all(orc[k] <= CHANCE + rc.ORACLE_TOL
                     for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    memc = rc.memory_only_control(rc.make_contexts(1200, seed=2), rc.make_contexts(600, seed=3),
                                  seed=90001, target_key="target")
    mem_fails = (memc["acc_esn_ridge"] < CHANCE + 0.10) and (memc["acc_ewma_ridge_best"] < CHANCE + 0.10)
    s1_ok = bool(recency_ok and mem_fails)
    print(f"    oracles last={orc['last_value']:.3f} first={orc['first_value']:.3f} "
          f"freq={orc['most_frequent_value']:.3f} prior={orc['global_prior']:.3f} (chance={CHANCE:.3f}); "
          f"memory-only ESN={memc['acc_esn_ridge']:.3f} EWMA={memc['acc_ewma_ridge_best']:.3f} -> "
          f"{'PASS' if s1_ok else 'FAIL'}")
    out["s1_content_addressed"] = {"oracles": orc, "memory_only": memc, "pass": s1_ok}

    # --- S2. the AIRTIGHT SPLIT is disjoint (identity AND style), and the deployed path is id-free ---
    print("\n[S2] AIRTIGHT SPLIT disjoint (train ∩ test = ∅ on identity AND style) + anti-rig seed-disjoint:")
    split_ok = bool(set(TRAIN_IDS).isdisjoint(TEST_IDS) and set(TRAIN_STYLES).isdisjoint(TEST_STYLES))
    disj = assert_encoder_disjoint([meas_seed, TASK_TRAIN_SEED, TASK_HO_SEED], [101, 102, 103])
    fp_args = list(inspect.signature(fingerprint_grown).parameters)
    id_free = ("keys" not in fp_args and "id" not in fp_args and IN_DIM != rc.N_KEY_CLASSES)
    print(f"    id-split disjoint={set(TRAIN_IDS).isdisjoint(TEST_IDS)} "
          f"style-split disjoint={set(TRAIN_STYLES).isdisjoint(TEST_STYLES)}  "
          f"deployed-key-path id-free={id_free} (input dim {IN_DIM}!=id-dim {rc.N_KEY_CLASSES})  "
          f"anti-rig-disjoint={disj['disjoint']}")
    out["s2_split"] = {"split_disjoint": split_ok, "deployed_key_id_free": bool(id_free),
                       "anti_rig": disj, "pass": bool(split_ok and id_free and disj["disjoint"])}

    # --- S2b. STYLE-GAIN CALIBRATED ON TRAIN POOLS ONLY (BLOCKER-1 — no test id/style touches a fitted number)
    print("\n[S2b] STYLE-GAIN recalibrated on TRAIN_IDS x TRAIN_STYLES ONLY (leak-free; l0's import pin used "
          "ALL 24x8 — a split leak).  Calibration inputs asserted ⊆ train pools; VOID controls re-verified:")
    cal = _CALIB_TRAIN
    hg = _HEADLINE_GATE
    # calib_clean now REQUIRES the headline (TEST-pool) control-fails gate at scale — the void-ddc61a5 fix.
    calib_clean = bool(cal["void_dprime_in_band"] and cal["void_control_fails"] and hg["passes"])
    print(f"    gain: LEAKY-global(all 24x8)={cal['style_gain_leaky_global']:.4f}  ->  "
          f"TRAIN-only(14x5)={cal['gain_train']:.4f}  (shift {cal['gain_shift_abs']:.4f} = "
          f"{100*cal['gain_shift_frac']:.1f}%, n_passing={cal['n_passing']}, rule={cal['selection_rule']})")
    print(f"    train-only re-verify @ train gain: raw cross-context d'={cal['raw_code_dprime']:.3f} "
          f"(in-band [0.9,1.1]={cal['void_dprime_in_band']}) AND TRAIN-pool control acc={cal['control_acc']:.3f} "
          f"(< {XCTX_CONTROL_MAX} FAILS={cal['void_control_fails']})")
    print(f"    *** HEADLINE (TEST-pool) control-fails gate AT SCALE [void-ddc61a5 fix]: acc={hg['control_acc']:.3f} "
          f"(< {XCTX_CONTROL_MAX} FAILS={hg['passes']}) -> {'CLEAN' if calib_clean else 'CHECK'}")
    print(f"    l0.STYLE_GAIN now = {l0.STYLE_GAIN:.4f} (rebound; every downstream drive_phi is calibration-clean)")
    out["s2b_style_gain_calibration"] = {k: v for k, v in cal.items() if k != "scan"}
    out["s2b_style_gain_calibration"]["calib_clean"] = calib_clean
    out["s2b_style_gain_calibration"]["installed_gain"] = float(l0.STYLE_GAIN)
    out["s2b_style_gain_calibration"]["headline_control_gate"] = hg

    # --- TRAIN the encoder (supervised-contrastive upper bound) on TRAIN ids x TRAIN styles ---
    print("\n[train] SUPERVISED-CONTRASTIVE encoder on TRAIN_IDS x TRAIN_STYLES (the CAN-IT-BE-DONE upper bound):")
    enc, hist = train_encoder(TRAIN_IDS, TRAIN_STYLES, N_STEPS_SMOKE, log_every=100)
    loss0, lossF = hist["loss"][0], hist["loss"][-1]
    pos0, posF = hist["pos_cos"][0], hist["pos_cos"][-1]
    neg0, negF = hist["neg_cos"][0], hist["neg_cos"][-1]
    loss_decreases = bool(lossF < 0.85 * loss0)
    sep_grows = bool((posF - negF) > (pos0 - neg0))
    print(f"    loss {loss0:.4f} -> {lossF:.4f} ({'DECREASES' if loss_decreases else 'FLAT'});  "
          f"pos_cos {pos0:.3f}->{posF:.3f}  neg_cos {neg0:.3f}->{negF:.3f}  "
          f"(pos-neg gap {pos0-neg0:.3f}->{posF-negF:.3f}, {'grows' if sep_grows else 'flat'})")
    out["train_history"] = hist
    out["s3_training"] = {"loss_first": loss0, "loss_final": lossF, "loss_decreases": loss_decreases,
                          "pos_cos_final": posF, "neg_cos_final": negF, "separation_grows": sep_grows,
                          "n_steps": N_STEPS_SMOKE}

    # --- the UNTRAINED encoder (random weights) — the training-is-load-bearing floor ---
    untrained = init_encoder(np.random.default_rng(UNTRAINED_SEED))

    # --- reference lines on the HEADLINE cell (L1 floor + ID-ceiling), anchor, VOID control ---
    print("\n[ref] REFERENCE LINES on the HEADLINE cell (unseen id x unseen style): L1-fingerprint floor + "
          "ID-ceiling; the same-surface EXACT-MATCH anchor; the cross-context EXACT-MATCH VOID control:")
    hl_ids, hl_styles = cell_pools(HEADLINE_CELL)
    xctx_hl = make_split_routing(N_HO_SMOKE, TASK_HO_SEED, hl_ids, hl_styles)
    anchor_ho = l0.make_anchor_contexts(N_HO_SMOKE, seed=TASK_HO_SEED)
    ref = l0.reference_lines_xctx(xctx_hl, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=meas_seed)
    floor = {"dprime": ref["l1_floor"]["dprime"], "acc": ref["l1_floor"]["acc"]}
    anchor = l0.measure_anchor(anchor_ho, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=meas_seed)
    control = l0.exact_match_control(xctx_hl)
    untrained_cell = measure_cell_grown(untrained, HEADLINE_CELL, xctx_hl, None, Wc, L, ns, int_idx, out_idx,
                                        n_tot, evecs, fpb, seed=meas_seed)
    print(f"    L1-fingerprint FLOOR (F3, headline): acc={floor['acc']:.3f} d'={floor['dprime']:.2f}   |   "
          f"ID-ceiling acc={ref['id_ceiling']['acc']:.3f}")
    print(f"    EXACT-MATCH ANCHOR (same-surface): acc={anchor['acc']:.3f} (must ROUTE >= {ID_CEILING_MIN})   |   "
          f"VOID control (xctx surface): acc={control['acc']:.3f} (must FAIL < {XCTX_CONTROL_MAX})")
    print(f"    UNTRAINED-encoder headline floor: acc={untrained_cell['acc']:.3f} (must be ~chance {CHANCE:.3f} "
          f"— training is load-bearing)")
    out["reference_lines"] = ref; out["anchor"] = anchor; out["exact_match_control"] = control
    out["untrained_headline"] = untrained_cell

    # --- fixed-K in-medium baseline (A≡0; ≈chance) ---
    fixedk = fr.eval_fixedk_baseline(rc.make_contexts(200, seed=TASK_TRAIN_SEED), xctx_hl, Wc, L, ns,
                                     int_idx, out_idx, n_tot, evecs, fpb, target_key="target")

    # --- S4. THE 2x2 GENERALIZATION GRID (the KEY deliverable) ---
    print("\n[S4] *** THE 2x2 GENERALIZATION GRID (the KEY deliverable) *** trained-encoder routing acc / d' / "
          "dissociation, per [id x style] cell; headline = unseen x unseen:")
    cells = {}
    for cell in CELLS_2X2:
        cid, cst = cell_pools(cell)
        ctx = make_split_routing(N_HO_SMOKE, TASK_HO_SEED + 11, cid, cst)
        mem = make_split_mem(N_HO_SMOKE, TASK_HO_SEED + 12, cid, cst, lag=wr.MEM_CTRL_LAG)
        c = measure_cell_grown(enc, cell, ctx, mem, Wc, L, ns, int_idx, out_idx, n_tot, evecs, fpb,
                               seed=meas_seed)
        cells[cell] = c
        tag = f"{cell[0][:2]}-id x {cell[1][:2]}-style"
        hl = "  <== HEADLINE" if c["headline"] else ""
        print(f"    {tag:22s}: acc={c['acc']:.3f} d'={c['dprime']:6.3f} inter={c['interaction']:+.3f} "
              f"Nz={c['intra_key_noise_Nz']:.4f}{hl}")
    out["s4_grid"] = {f"{a}_{b}": cells[(a, b)] for (a, b) in CELLS_2X2}
    ss_acc = cells[("seen", "seen")]["acc"]; uu_acc = cells[HEADLINE_CELL]["acc"]
    print(f"    ANTI-LOOKUP GAP = acc(seen x seen) − acc(unseen x unseen) = {ss_acc:.3f} − {uu_acc:.3f} = "
          f"{ss_acc-uu_acc:+.3f}  (large gap + collapsed headline == memorization)")
    out["anti_lookup_gap"] = float(ss_acc - uu_acc)

    # sanity: the TRAINED (seen x seen) cell routes above the UNTRAINED floor (training works at all)
    trained_beats_untrained = bool(ss_acc > untrained_cell["acc"] + 0.05)
    print(f"    trained(seen x seen) acc={ss_acc:.3f} > untrained floor {untrained_cell['acc']:.3f}+0.05 "
          f"-> {'PASS' if trained_beats_untrained else 'CHECK'}")
    out["s4_trained_beats_untrained"] = trained_beats_untrained

    # --- S5. the adjudicator fires correctly on synthetic 2x2 grids (both-way tokens) ---
    print("\n[S5] ADJUDICATOR on synthetic 2x2 grids (does the both-way token logic fire correctly?):")
    floor_syn = {"dprime": 1.0, "acc": 0.10}

    def syn(acc, dp, inter=0.6, decay=0.0):
        return {"acc": acc, "dprime": dp, "interaction": inter, "decay": decay}

    def grid(ss, su, us, uu):
        return {("seen", "seen"): ss, ("seen", "unseen"): su, ("unseen", "seen"): us,
                ("unseen", "unseen"): uu}
    ch = syn(0.11, 1.03, 0.0)                          # a chance/no-route cell
    # T_GROWN: headline routes strongly, beats untrained
    tG = adjudicate_grown(grid(syn(0.85, 2.5), syn(0.83, 2.4), syn(0.82, 2.4), syn(0.80, 2.4)),
                          floor_syn, untrained_acc=0.12, anchor_acc=1.0, control_acc=0.10,
                          id_ceiling_acc=1.0, fixedk_crit=0.15, split_ok=True)
    # T_MEM: trained routes, nothing generalizes -> MEMORIZES
    tM = adjudicate_grown(grid(syn(0.85, 2.5), ch, ch, ch), floor_syn, untrained_acc=0.12, anchor_acc=1.0,
                          control_acc=0.10, id_ceiling_acc=1.0, fixedk_crit=0.15, split_ok=True)
    # T_CANT: even trained cell fails -> CANT-LEARN
    tC = adjudicate_grown(grid(ch, ch, ch, ch), floor_syn, untrained_acc=0.12, anchor_acc=1.0,
                          control_acc=0.10, id_ceiling_acc=1.0, fixedk_crit=0.15, split_ok=True)
    # T_PARTIAL: trained routes, unseen-id (us) generalizes, but headline does not -> PARTIAL
    tP = adjudicate_grown(grid(syn(0.85, 2.5), ch, syn(0.80, 2.4), ch), floor_syn, untrained_acc=0.12,
                          anchor_acc=1.0, control_acc=0.10, id_ceiling_acc=1.0, fixedk_crit=0.15, split_ok=True)
    # T_VOID: the exact-match control routes -> VOID
    tV = adjudicate_grown(grid(syn(0.85, 2.5), syn(0.83, 2.4), syn(0.82, 2.4), syn(0.80, 2.4)),
                          floor_syn, untrained_acc=0.12, anchor_acc=1.0, control_acc=0.60,
                          id_ceiling_acc=1.0, fixedk_crit=0.15, split_ok=True)
    # T_BIGGAP (the NEW gap gate, BLOCKER-2): the headline ROUTES + beats untrained, BUT the train-headline
    # gap is LARGE (0.95-0.78=0.17 > GAP_TOL=0.10) => must be DENIED GROWN (a lookup with slack), token=PARTIAL.
    tGap = adjudicate_grown(grid(syn(0.95, 3.0), ch, ch, syn(0.78, 2.4)), floor_syn, untrained_acc=0.12,
                            anchor_acc=1.0, control_acc=0.10, id_ceiling_acc=1.0, fixedk_crit=0.15, split_ok=True)
    print(f"    T_GROWN   headline-routes+beats-untrained -> {tG['TOKEN']:26s} expect GROWN-ENCODER-ROUTES")
    print(f"    T_MEM     trained-routes/no-generalization-> {tM['TOKEN']:26s} expect MEMORIZES-NOT-GENERALIZES")
    print(f"    T_CANT    trained-cell-fails             -> {tC['TOKEN']:26s} expect CANT-LEARN")
    print(f"    T_PARTIAL one-axis-generalizes           -> {tP['TOKEN']:26s} expect PARTIAL")
    print(f"    T_VOID    exact-match-control-routes      -> {tV['TOKEN']:26s} expect VOID")
    print(f"    T_BIGGAP  headline-routes-but-gap>GAP_TOL -> {tGap['TOKEN']:26s} expect PARTIAL "
          f"(gap={tGap.get('anti_lookup_gap'):+.3f}>{GAP_TOL}; GROWN DENIED by the gap conjunct)")
    adj_ok = (tG["TOKEN"] == "GROWN-ENCODER-ROUTES" and tM["TOKEN"] == "MEMORIZES-NOT-GENERALIZES"
              and tC["TOKEN"] == "CANT-LEARN" and tP["TOKEN"] == "PARTIAL" and tV["TOKEN"] == "VOID"
              and tGap["TOKEN"] == "PARTIAL" and not tGap["generalizes"])
    print(f"    -> adjudicator fires correctly (all 6 synthetic tokens): {'PASS' if adj_ok else 'FAIL'}")
    out["s5_biggap_denied_grown"] = {"token": tGap["TOKEN"], "gap": tGap.get("anti_lookup_gap"),
                                     "generalizes": tGap["generalizes"]}
    out["s5_adjudicator"] = {"T_GROWN": tG["TOKEN"], "T_MEM": tM["TOKEN"], "T_CANT": tC["TOKEN"],
                             "T_PARTIAL": tP["TOKEN"], "T_VOID": tV["TOKEN"], "pass": bool(adj_ok)}

    # --- live adjudication on the tiny smoke grid (NOT a verdict, eyeball only) ---
    split_ok_full = out["s2_split"]["pass"]
    live = adjudicate_grown(cells, floor, untrained_cell["acc"], anchor["acc"], control["acc"],
                            ref["id_ceiling"]["acc"], fixedk["best_structured"], split_ok_full,
                            anticheat_pass=True)
    out["live_smoke_adjudication_NONVERDICT"] = {"TOKEN": live["TOKEN"],
                                                 "anti_lookup_gap": live.get("anti_lookup_gap"),
                                                 "void_reasons": live["void_reasons"]}
    print(f"    [tiny-smoke live token, NOT a verdict]: {live['TOKEN']} (gap={live.get('anti_lookup_gap')}, "
          f"void={live['void_reasons']})")

    # --- E. capacity + runtime projection ---
    print("\n[E] CAPACITY + RUNTIME PROJECTION (micro-benchmark × the frozen verdict grid):")
    proj = project_runtime(enc)
    out["runtime_projection"] = proj
    print(f"    N_INT={proj['N_INT']} capacity_compliant={proj['capacity_compliant']} "
          f"(R/Pmax={proj['R_over_Pmax']:.2f}); sec/flash-context(L={L_INT_VERDICT})="
          f"{proj['sec_per_flash_context_run']:.3e}  => ~{proj['projected_hours']:.2f} h")

    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    out["verdict_launch_command"] = ("cd foundation/experiments/ep_kuramoto && "
                                     "python3 -u grown_encoder.py --run --confirm-verdict")
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    calib_clean = out["s2b_style_gain_calibration"]["calib_clean"]
    smoke_pass = bool(faithful and grad_ok and s1_ok and out["s2_split"]["pass"] and calib_clean
                      and loss_decreases and sep_grows and adj_ok and proj["capacity_compliant"])
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 110)
    print(f"SMOKE SUMMARY: faithful-read={faithful} gradcheck={grad_ok} A0={s1_ok} split-disjoint+id-free="
          f"{out['s2_split']['pass']} calib-clean(train-only-gain)={calib_clean} loss-decreases={loss_decreases} "
          f"separation-grows={sep_grows} adjudicator={adj_ok} capacity={proj['capacity_compliant']}  =>  "
          f"{'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"KEY DELIVERABLE (smoke, machinery-only): trained(seen x seen) acc={ss_acc:.3f}  "
          f"HEADLINE(unseen x unseen) acc={uu_acc:.3f}  anti-lookup-gap={ss_acc-uu_acc:+.3f}  |  "
          f"untrained floor={untrained_cell['acc']:.3f}  L1 floor={floor['acc']:.3f}  anchor={anchor['acc']:.3f}  "
          f"control={control['acc']:.3f}")
    print(f"({round(time.time()-t0,1)}s) — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed.")
    print("=" * 110)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "grown_encoder_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED) — the frozen grid: train once, evaluate the 2x2 at criticality across seeds
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns, fpb = L_INT_VERDICT, N_SETTLE_VERDICT, FP_BINS_VERDICT
    print("=" * 110)
    print("THE GROWN ENCODER — CROSS-CONTEXT ROUTING PRE-TEST [VERDICT] — the frozen 2x2 generalization grid")
    print("=" * 110)

    battery_pass, battery = rc.anticheat_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (A0): a shortcut leaked OR memory-only did not fail. NO rows.")

    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    assert_encoder_disjoint([TASK_TRAIN_SEED, TASK_HO_SEED] + list(SEEDS_VERDICT), list(SEEDS_VERDICT))
    split_ok = bool(set(TRAIN_IDS).isdisjoint(TEST_IDS) and set(TRAIN_STYLES).isdisjoint(TEST_STYLES))

    # --- PRE-RUN HEADLINE CONTROL GATE (§A5) — the control-fails condition enforced AT SCALE, before the grid.
    # If the exact-match control ROUTES on the actual headline (TEST-pool) contexts, the task is not certifiably
    # cross-context at this scale: abort NOW as TASK-INFEASIBLE-AT-SCALE (do not waste the grid, do not VOID late).
    hg = _HEADLINE_GATE
    print(f"[PRE-RUN GATE] headline exact-match control acc={hg['control_acc']:.3f} "
          f"(< {hg['gate']} FAILS={hg['passes']}) @ train-calibrated gain={STYLE_GAIN_TRAIN:.4f}; "
          f"raw-code d'(train)={hg['raw_code_dprime_train']:.3f} in-band={hg['dprime_in_band']}")
    if not (hg["passes"] and hg["dprime_in_band"]):
        infeasible = {"mode": "verdict", "VERDICT": {"TOKEN": "TASK-INFEASIBLE-AT-SCALE",
                      "reason": ("headline exact-match control ROUTES at scale "
                                 f"({hg['control_acc']:.3f} >= {hg['gate']})" if not hg["passes"]
                                 else f"raw-code d'(train)={hg['raw_code_dprime_train']:.3f} out of band"),
                      "headline_gate": hg},
                      "style_gain_calibration": {k: v for k, v in _CALIB_TRAIN.items() if k != "scan"},
                      "split_disjoint": split_ok}
        with open(os.path.join(_HERE, "grown_encoder_results.json"), "w") as f:
            json.dump(infeasible, f, indent=2, default=float)
        print("\n" + "=" * 110)
        print("TASK-INFEASIBLE-AT-SCALE — the style axis cannot be made simultaneously disruptive-enough "
              "(control fails) and identity-preserving (d' in-band) at this scale; NO grid run, NO verdict token.")
        print("=" * 110)
        return infeasible

    # TRAIN ONCE (the encoder reads trajectory[0] — W-independent; the σ_in draw at eval provides seed spread)
    enc, hist = train_encoder(TRAIN_IDS, TRAIN_STYLES, N_STEPS_VERDICT, log_every=100)
    untrained = init_encoder(np.random.default_rng(UNTRAINED_SEED))

    assert l0.STYLE_GAIN == STYLE_GAIN_TRAIN, "l0.STYLE_GAIN not the train-calibrated pin (leak guard)"
    results = {"mode": "verdict", "anticheat_battery": battery, "split_disjoint": split_ok,
               "training_rule": "supervised-contrastive UPPER BOUND (EP-native follow-on)",
               "style_gain_calibration": {k: v for k, v in _CALIB_TRAIN.items() if k != "scan"},
               "train_history": hist, "n_steps": N_STEPS_VERDICT, "per_seed": {}, "phase_cert": {}}
    for name, K in rc.OP_POINTS:
        results["phase_cert"][name] = [rc.operating_point_certificate(K, L, seed=sd,
                                       n_record=rc.CERT_NREC_VERDICT, n_anneal=rc.CERT_ANNEAL_VERDICT)
                                       for sd in SEEDS_VERDICT]

    per_seed = {}
    for sd in SEEDS_VERDICT:
        W = rc.make_reservoir(sd, rc.K_CRIT, L)
        hl_ids, hl_styles = cell_pools(HEADLINE_CELL)
        xctx_hl = make_split_routing(N_HO_VERDICT, TASK_HO_SEED, hl_ids, hl_styles)
        anchor_ho = l0.make_anchor_contexts(N_HO_VERDICT, TASK_HO_SEED)
        ref = l0.reference_lines_xctx(xctx_hl, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=sd + 7000)
        anchor = l0.measure_anchor(anchor_ho, W, L, ns, int_idx, out_idx, n_tot, evecs, fpb, seed=sd + 7000)
        control = l0.exact_match_control(xctx_hl)
        untrained_cell = measure_cell_grown(untrained, HEADLINE_CELL, xctx_hl, None, W, L, ns, int_idx,
                                            out_idx, n_tot, evecs, fpb, seed=sd + 7000)
        fixedk = fr.eval_fixedk_baseline(rc.make_contexts(4000, TASK_TRAIN_SEED), xctx_hl, W, L, ns,
                                         int_idx, out_idx, n_tot, evecs, fpb, target_key="target")
        cells = {}
        for cell in CELLS_2X2:
            cid, cst = cell_pools(cell)
            ctx = make_split_routing(N_HO_VERDICT, TASK_HO_SEED + 11, cid, cst)
            mem = make_split_mem(N_HO_VERDICT, TASK_HO_SEED + 12, cid, cst, lag=wr.MEM_CTRL_LAG_VERDICT)
            cells[cell] = measure_cell_grown(enc, cell, ctx, mem, W, L, ns, int_idx, out_idx, n_tot,
                                             evecs, fpb, seed=sd + 7000)
        per_seed[sd] = {"reference": ref, "anchor": anchor, "control": control,
                        "untrained_headline": untrained_cell, "fixedk": fixedk,
                        "cells": {f"{a}_{b}": cells[(a, b)] for (a, b) in CELLS_2X2}}
        uu = cells[HEADLINE_CELL]; ssq = cells[("seen", "seen")]
        print(f"  seed{sd}: L1floor acc={ref['l1_floor']['acc']:.3f} anchor={anchor['acc']:.3f} "
              f"control={control['acc']:.3f} untrained={untrained_cell['acc']:.3f} | trained(ss)={ssq['acc']:.3f} "
              f"HEADLINE(uu)={uu['acc']:.3f} d'={uu['dprime']:.2f} gap={ssq['acc']-uu['acc']:+.3f}")
    results["per_seed"] = per_seed

    def mean_over_seeds(getter):
        vals = [getter(per_seed[sd]) for sd in per_seed]
        vals = [v for v in vals if v is not None]
        return float(np.mean(vals)) if vals else None

    cells_agg = {}
    for (a, b) in CELLS_2X2:
        key = f"{a}_{b}"
        agg = {"cell": [a, b], "id_axis": a, "style_axis": b, "headline": bool((a, b) == HEADLINE_CELL)}
        for m in ("acc", "dprime", "interaction", "decay"):
            agg[m] = mean_over_seeds(lambda x, key=key, m=m: x["cells"][key][m])
        cells_agg[(a, b)] = agg
    floor = {"dprime": mean_over_seeds(lambda x: x["reference"]["l1_floor"]["dprime"]),
             "acc": mean_over_seeds(lambda x: x["reference"]["l1_floor"]["acc"])}
    untrained_acc = mean_over_seeds(lambda x: x["untrained_headline"]["acc"])
    anchor_acc = mean_over_seeds(lambda x: x["anchor"]["acc"])
    control_acc = mean_over_seeds(lambda x: x["control"]["acc"])
    id_ceiling = mean_over_seeds(lambda x: x["reference"]["id_ceiling"]["acc"])
    fixedk_crit = mean_over_seeds(lambda x: x["fixedk"]["best_structured"])

    verdict = adjudicate_grown(cells_agg, floor, untrained_acc, anchor_acc, control_acc, id_ceiling,
                               fixedk_crit, split_ok, anticheat_pass=battery_pass)
    results["VERDICT"] = verdict
    results["cells_critical"] = {f"{a}_{b}": cells_agg[(a, b)] for (a, b) in CELLS_2X2}
    results["floor_critical"] = floor
    results["untrained_headline_acc"] = untrained_acc
    results["anchor_acc_critical"] = anchor_acc
    results["control_acc_critical"] = control_acc
    results["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "grown_encoder_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    def _f(v, spec=".3f"):
        return ("None" if v is None else format(v, spec))
    print("\n" + "=" * 110)
    print("FROZEN VERDICT  —  ", verdict["TOKEN"])
    print(f"  headline(unseen x unseen) acc={_f(cells_agg[HEADLINE_CELL]['acc'])} "
          f"d'={_f(cells_agg[HEADLINE_CELL]['dprime'], '.2f')}  anti-lookup-gap={_f(verdict.get('anti_lookup_gap'), '+.3f')}  "
          f"untrained floor={_f(untrained_acc)}  L1 floor={_f(floor['acc'])}  anchor={_f(anchor_acc)}  "
          f"control={_f(control_acc)}  generalizes={verdict.get('generalizes')}")
    print("=" * 110)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="train + guards + 2x2 grid (fast); NOT verdict")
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
