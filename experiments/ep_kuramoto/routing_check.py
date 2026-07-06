#!/usr/bin/env python3
"""
THE ROUTING EXPERIMENT — the decisive COMPUTATIONAL test.

Does the CLR-coupled Kuramoto substrate, held AT CRITICALITY, do the COMPUTATION attention
does — content-based associative recall (ROUTING) — not just LEARN (FiniteTempEP) and REMEMBER
(EDGE_MEMORY_V2)?  Implements docs/ROUTING_EXPERIMENT_PREREG_2026-07-05.md (frozen §3-§9).

TASK (§1.2): content-addressed associative recall / induction.  A context = R (key,value) binding
pairs (distinct keys, i.i.d. values), then a QUERY key seen earlier; retrieve the value BOUND to it.
The query position is INTERIOR (never first/last) and bindings are per-context random, so recency /
primacy / frequency / memorization carry ZERO information — the answer is content-addressed only.

ARMS (§3):
  (a) CRITICAL   : 2D-XY torus reservoir at the QLRO edge (K_int=K_CRIT), EP-learned readout (+ridge).
  (b) OFF-CRIT   : the SAME reservoir ORDERED (K_ORD, r->1, collapsed) and DISORDERED (K_DIS, r->0).
  (c) ATTENTION  : a single induction head — the analytic ceiling the substrate must approach.
  (d) MEMORY-ONLY: a contractive fading-memory ESN (rho<1) + ridge — must FAIL (the anti-cheat).

ANTI-CHEAT (§1.3 / A0, HARD GATE before any verdict row): four deterministic oracles (last/first/
most-frequent/prior) must be AT CHANCE, AND the memory-only control must FAIL — else a positive is
the CONFIRMED memory result re-run, not routing.  Fail => abort, NO rows.

REFEREE 2x2 DISSOCIATION (§11, frozen amendment — memory held constant by design): every substrate
arm ALSO runs a MEMORY-CONTROL task (position-addressed: the value at a FIXED lag MEM_CTRL_LAG from
the query; same stream stats / alphabet / settle budget / readouts — ONLY the answer-selection rule
differs, and it is provably recency-solvable).  The pre-registered routing metric is the INTERACTION
  ROUTING := [acc_a(routing) - acc_offcrit(routing)] - [acc_a(memory-ctrl) - acc_offcrit(memory-ctrl)]
(acc_a = critical arm EP, acc_offcrit = max(ordered, disordered)).  A critical win that is the SAME
size on both tasks (interaction ~ 0) is the already-proven QLRO MEMORY, not routing => MEMORY-CONFOUND.

NOTE (fast-settle, §11 build): fast_settle.py (FAST-CERTIFIED-CONFIRMED) accelerates a CERTIFIED-DEPTH
settle (N*~2000 -> N_fix) via a per-settle free-block-Hessian eigensolve; it pays off only in the deep-
basin regime.  This rig settles a FIXED N_SETTLE=60 steps per stream event (not certified depth), so the
eigensolve overhead would EXCEED the settle it replaces — fast_settle does NOT drop in cleanly here.
Integration is nontrivial; the critical-arm settles STAY BRUTE (ev.settle_n).  [noted per mandate]

REUSE (§9, import-and-rebind, NO fork): ev=ep_vehicle (T=0 physics: grad_theta/settle_n/dHdW_pairs/
upd_matrix), em=edge_memory_v2 (finite-T QLRO instrument: run_lattice/unbiased-ACF/lambda_mem for the
operating-point PHASE certificate).  patch_ev() rebinds ev's globals (critical_carry idiom).

Run:  python3 routing_check.py --smoke                       # machinery + phase-lock + anti-cheat (NOT the verdict)
      python3 routing_check.py --run --confirm-verdict       # GATED verdict (prereg committed + A0 passes)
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
sys.path.insert(0, _HERE)                                   # for edge_memory_v2 (same dir)
sys.path.insert(0, os.path.join(_HERE, "..", "ep_vehicle"))  # for ep_vehicle

import ep_vehicle as ev            # T=0 vehicle physics (rebound globals) — VERBATIM
import edge_memory_v2 as em        # finite-T QLRO instrument — the phase certificate

PREREG = "docs/ROUTING_EXPERIMENT_PREREG_2026-07-05.md"

# ============================================================================
# FROZEN CONSTANTS (prereg §3.6)
# ============================================================================
# --- task ---
N_KEY_CLASSES = 24
N_VAL_CLASSES = 8
CHANCE = 1.0 / N_VAL_CLASSES        # 0.125
R_BINDINGS = 8                      # interior query set {1..6}

# --- oscillator layout ---
N_KEY_OSC = 6
N_VAL_OSC = 6
N_OUT = 6
N_IN = N_KEY_OSC + N_VAL_OSC        # 12
L_INT_VERDICT = 10                  # internal torus side (verdict) => N_INT=100
L_INT_SMOKE = 6                     # tiny (smoke) => N_INT=36

# --- operating points (K_int); PHASE certified by the finite-T instrument (§3.3) ---
K_DIS = 0.30                        # disordered (incoherent bulk, r low)
K_CRIT = 0.90                       # critical edge (QLRO, EDGE_MEMORY_V2 finite-size marginal edge)
K_ORD = 3.00                        # ordered (synchronized, r->1)
OP_POINTS = [("disordered", K_DIS), ("critical", K_CRIT), ("ordered", K_ORD)]

# --- inherited vehicle constants (ep_vehicle) ---
W_IN_SCALE = 0.30                   # fixed input->internal reservoir scale
W_SCALE_TRAIN = 0.30                # trainable readout init
ANCHOR = 0.25                       # onsite anchor (clamped Hessian PD)
BETA_NUDGE = 0.003                  # symmetric EP nudge (validated continuation)
ETA = 0.05                          # matched per-update norm

# --- settling / readout shapes (verdict / smoke) ---
N_SETTLE_VERDICT = 60
N_SETTLE_SMOKE = 30
N_TRAIN_CTX_VERDICT = 4000
N_HO_CTX_VERDICT = 2000
EP_EPOCHS_VERDICT = 20
EP_BATCH = 32
RIDGE_LAMBDA = 1.0

# --- memory-only control (must fail) ---
ESN_UNITS = 200
ESN_RHO = 0.90                     # contractive => provable fading memory, no arbitrary-range binding
EWMA_TAUS = [1.0, 2.0, 4.0, 8.0]   # linear-EWMA floor timescales

# --- attention baseline ---
BETA_ATTN = 30.0                   # sharp softmax => near-exact induction head (the ceiling)

# --- seeds ---
CODE_SEED = 89                     # frozen phase codes + embeddings
SEEDS_VERDICT = [101, 102, 103]    # fresh (NOT ep_vehicle's {42,43,44})
TASK_TRAIN_SEED = 71001
TASK_HO_SEED = 71002
EVAL_INIT_SEED = 4242              # fixed reservoir init (all contexts start identically — no leak)

# --- anti-cheat (A0) ---
ORACLE_TOL = 0.03
N_ANTICHEAT_CTX = 4000
MEM_FAIL_CEIL = CHANCE + 0.10      # memory-only must score below this

# --- verdict thresholds (§5) ---
PEAK_MARGIN = 0.15
APPROACH_GAP = 0.15
BEAT_MEM_MARGIN = 0.15
ABOVE_CHANCE = 0.10
PARTIAL_DECAY = 0.15

# --- memory-control task + 2x2 dissociation (§11, referee-mandated, FROZEN) ---
MEM_CTRL_LAG = 4                   # FIXED query->answer lag: target = value at stream position R-LAG
#                                    (position-addressed => provably recency-solvable, NO content-routing)
MEM_MATCHED_MARGIN = CHANCE + 0.10 # the INTERACTION must exceed this for a routing (not memory) claim
TASK_ROUTING = "target"            # answer-selection key: content-addressed (value bound to query key)
TASK_MEMORY = "target_mem"         # answer-selection key: position-addressed (value at fixed lag)
TASKS = (TASK_ROUTING, TASK_MEMORY)

# --- phase-certificate bands (verified in smoke, then frozen) ---
R_DIS_MAX = 0.45                   # disordered: r_mean below this
R_ORD_MIN = 0.85                   # ordered: r_mean above this
CERT_NREC_VERDICT = 12000
CERT_ANNEAL_VERDICT = 8000
CERT_NREC_SMOKE = 2500
CERT_ANNEAL_SMOKE = 1500


# ============================================================================
# FROZEN PHASE CODES + EMBEDDINGS (seed CODE_SEED)
# ============================================================================
_code_rng = np.random.default_rng(CODE_SEED)
PHI_KEY = _code_rng.uniform(-np.pi, np.pi, (N_KEY_CLASSES, N_KEY_OSC))   # key -> key-band drive
PHI_VAL = _code_rng.uniform(-np.pi, np.pi, (N_VAL_CLASSES, N_VAL_OSC))   # value -> value-band drive
QUERY_CODE = _code_rng.uniform(-np.pi, np.pi, N_VAL_OSC)                 # blanked value slot at query
PSI_VAL = _code_rng.uniform(-np.pi, np.pi, (N_VAL_CLASSES, N_OUT))       # value -> output target code
# one-hot embeddings for the attention baseline + the memory-only ESN
E_KEY = np.eye(N_KEY_CLASSES)
E_VAL = np.eye(N_VAL_CLASSES)


def code_margin():
    """Min pairwise output-code cost (separation of the value targets)."""
    dmin = 1e18
    for a in range(N_VAL_CLASSES):
        for b in range(a + 1, N_VAL_CLASSES):
            dmin = min(dmin, float(np.sum(1.0 - np.cos(PSI_VAL[a] - PSI_VAL[b]))))
    return dmin


# ============================================================================
# TASK GENERATOR (§1.2) — content-addressed associative recall
# ============================================================================
def make_context(rng, R=R_BINDINGS):
    """One context: R distinct keys, R DISTINCT values (a permutation/bijection — with N_VAL==R the
    value set is ALWAYS all classes, so value-frequency carries ZERO info about the target), INTERIOR
    query {1..R-2}.  target = value bound to the queried key; dist = # distractor bindings AFTER it.
    Distinct values => any 'present-value' predictor is exactly chance (1/N_VAL); positional oracles are
    exactly 0 (a different position's value differs from the target). The ONLY route above chance is
    matching the query key to its binding by content.

    MEMORY-CONTROL answer (§11, SAME stream/alphabet, only the answer-selection rule differs):
    target_mem = value at the FIXED stream position `mem_idx = R - MEM_CTRL_LAG` (== lag MEM_CTRL_LAG
    before the query event, which is the last event at index R).  Position-addressed => a recency/
    position reader solves it EXACTLY; content-routing is NOT required (the dissociation control)."""
    keys = rng.choice(N_KEY_CLASSES, size=R, replace=False)
    vals = rng.choice(N_VAL_CLASSES, size=R, replace=False)     # DISTINCT (bijective binding)
    q = int(rng.integers(1, R - 1))            # interior {1,...,R-2}
    mem_idx = R - MEM_CTRL_LAG                  # fixed-lag answer position (0 <= mem_idx < R for R>LAG)
    return {"keys": keys.astype(int), "vals": vals.astype(int), "q": q,
            "target": int(vals[q]), "dist": int((R - 1) - q), "R": int(R),
            "target_mem": int(vals[mem_idx]), "mem_idx": int(mem_idx)}


def make_contexts(n, seed, R=R_BINDINGS):
    rng = np.random.default_rng(seed)
    return [make_context(rng, R) for _ in range(n)]


# ============================================================================
# DETERMINISTIC-SHORTCUT ORACLES (A0-i) — must be AT CHANCE (analytic + measured)
# ============================================================================
def oracle_accuracies(contexts):
    """last-value / first-value / most-frequent-value / global-prior. Interior query + i.i.d. values
    => all EXACTLY chance in expectation.  Measured here over `contexts`."""
    n = len(contexts)
    last = first = freq = prior = 0
    for c in contexts:
        v, tgt = c["vals"], c["target"]
        last += int(v[-1] == tgt)
        first += int(v[0] == tgt)
        counts = np.bincount(v, minlength=N_VAL_CLASSES)
        freq += int(int(np.argmax(counts)) == tgt)
        prior += int(0 == tgt)                 # fixed constant predictor
    return {"last_value": last / n, "first_value": first / n,
            "most_frequent_value": freq / n, "global_prior": prior / n,
            "chance": CHANCE, "n": n}


def mem_oracle_accuracies(contexts):
    """MEMORY-CONTROL solvability proof (§11): the fixed-lag position reader (value at `mem_idx`) is
    the memory-control target BY CONSTRUCTION => it scores EXACTLY 1.0 (provably recency-solvable, no
    content-routing).  The SAME fixed-lag reader on the ROUTING target is ~chance (position does NOT
    solve routing).  Together this certifies the 2x2 dissociation is real at the task-generator level:
    memory-control solvable by memory, routing NOT."""
    n = len(contexts)
    solves_mem = fixedlag_on_routing = 0
    for c in contexts:
        pred = int(c["vals"][c["mem_idx"]])                  # read the fixed-lag position
        solves_mem += int(pred == c["target_mem"])           # == 1 always (by construction)
        fixedlag_on_routing += int(pred == c["target"])      # fixed-lag vs ROUTING target => chance
    # Coincidence floor for the fixed-lag reader on the ROUTING target: distinct (bijective) values =>
    # vals[mem_idx]==vals[q] IFF mem_idx==q, and q is uniform over the R-2 interior positions, so the
    # reader hits the routing target with prob EXACTLY 1/(R-2) (pure coincidence, NO content signal).
    interior = R_BINDINGS - 2
    coincidence_floor = 1.0 / interior
    return {"fixed_lag_solves_memctrl": solves_mem / n,      # must be 1.000 (recency SOLVES memory-ctrl)
            "fixed_lag_on_routing_target": fixedlag_on_routing / n,  # must be ~1/(R-2) coincidence floor
            "routing_coincidence_floor": coincidence_floor,
            "chance": CHANCE, "mem_ctrl_lag": MEM_CTRL_LAG, "n": n}


# ============================================================================
# SUBSTRATE — the critical_carry reservoir at THREE operating points (§3.1)
# ============================================================================
IN_IDX = np.arange(0, N_IN)
KEY_SLC = slice(0, N_KEY_OSC)
VAL_SLC = slice(N_KEY_OSC, N_IN)


def _int_range(L_int):
    n_int = L_int * L_int
    return n_int, np.arange(N_IN, N_IN + n_int), np.arange(N_IN + n_int, N_IN + n_int + N_OUT)


def _internal_bonds_global(L_int):
    pI, pJ, _ = em.lattice_neighbors(L_int)
    return [(int(a) + N_IN, int(b) + N_IN) for a, b in zip(pI, pJ)]


def _readout_pairs(L_int):
    """Trainable readout = every pair with an OUTPUT endpoint. Fixed = input->internal + torus."""
    n_int = L_int * L_int
    n_tot = N_IN + n_int + N_OUT
    out_lo = N_IN + n_int
    return [(i, j) for i in range(n_tot) for j in range(i + 1, n_tot)
            if (i >= out_lo or j >= out_lo)]


def _input_internal_pairs(L_int):
    n_int = L_int * L_int
    return [(i, N_IN + k) for i in range(N_IN) for k in range(n_int)]


def patch_ev(L_int):
    """Rebind ep_vehicle globals so its VERBATIM physics runs on this layout (critical_carry idiom)."""
    n_int, int_idx, out_idx = _int_range(L_int)
    n_tot = N_IN + n_int + N_OUT
    ev.N_IN, ev.N_INT, ev.N_OUT, ev.N = N_IN, n_int, N_OUT, n_tot
    ev.IN_IDX = np.arange(0, N_IN)
    ev.FREE_IDX = np.arange(N_IN, n_tot)
    ev.OUT_IDX = out_idx
    fm = np.zeros(n_tot); fm[ev.FREE_IDX] = 1.0
    ev.FREE_MASK = fm
    pairs = _readout_pairs(L_int)
    ev.PAIRS = pairs
    ev.PI_ = np.array([p[0] for p in pairs])
    ev.PJ_ = np.array([p[1] for p in pairs])
    ev.P_DIM = len(pairs)
    ev.ANCHOR = ANCHOR
    ev.BETA = BETA_NUDGE
    return n_int, int_idx, out_idx, n_tot


def make_reservoir(seed, K_int, L_int):
    """Fixed input->internal (random, per-SEED so identical across K_int) + fixed torus at K_int +
    trainable readout init. Only the readout pairs are ever updated (upd_matrix writes only PI_,PJ_)."""
    n_int = L_int * L_int
    n_tot = N_IN + n_int + N_OUT
    rng = np.random.default_rng(seed)               # seeded by SEED only => 3 arms share the realization
    W = np.zeros((n_tot, n_tot))
    # trainable readout init
    ro = _readout_pairs(L_int)
    rvals = rng.normal(0.0, W_SCALE_TRAIN, size=len(ro))
    for (i, j), v in zip(ro, rvals):
        W[i, j] = v; W[j, i] = v
    # fixed input->internal random
    for (i, gj) in _input_internal_pairs(L_int):
        w = rng.normal(0.0, W_IN_SCALE)
        W[i, gj] = w; W[gj, i] = w
    # fixed 2D-XY torus (the operating point)
    for gi, gj in _internal_bonds_global(L_int):
        W[gi, gj] = K_int; W[gj, gi] = K_int
    np.fill_diagonal(W, 0.0)
    return W


def decode_value(theta, out_idx):
    out = theta[out_idx]
    costs = np.sum(1.0 - np.cos(out[None, :] - PSI_VAL), axis=1)
    return int(np.argmin(costs))


def _fixed_init(n_tot, free_idx):
    th = np.zeros(n_tot)
    th[free_idx] = np.random.default_rng(EVAL_INIT_SEED).uniform(-np.pi, np.pi, size=len(free_idx))
    return th


def run_to_query(W, ctx, n_settle, n_tot, free_idx):
    """Stream the R bindings (carry state) then clamp the query key + blank value; free-settle.
    Returns the settled state at the query step (T=0 vehicle relaxation, ev.settle_n)."""
    th = _fixed_init(n_tot, free_idx)
    for p in range(ctx["R"]):
        th[KEY_SLC] = PHI_KEY[ctx["keys"][p]]
        th[VAL_SLC] = PHI_VAL[ctx["vals"][p]]
        th = ev.settle_n(W, th, 0.0, None, n_settle)
    th[KEY_SLC] = PHI_KEY[ctx["keys"][ctx["q"]]]
    th[VAL_SLC] = QUERY_CODE
    th = ev.settle_n(W, th, 0.0, None, n_settle)
    return th


def substrate_features(theta, int_idx, out_idx):
    sel = np.concatenate([int_idx, out_idx])
    return np.concatenate([np.cos(theta[sel]), np.sin(theta[sel])])


# ---- ridge (closed-form multiclass) ----
def ridge_fit(X, y, n_classes, lam=RIDGE_LAMBDA):
    Xb = np.concatenate([X, np.ones((X.shape[0], 1))], axis=1)
    Y = np.eye(n_classes)[y]
    A = Xb.T @ Xb + lam * np.eye(Xb.shape[1])
    Wout = np.linalg.solve(A, Xb.T @ Y)
    return Wout


def ridge_predict(Wout, X):
    Xb = np.concatenate([X, np.ones((X.shape[0], 1))], axis=1)
    return np.argmax(Xb @ Wout, axis=1)


# ---- EP-learned readout (the pre-registered native mechanism, §3.3) ----
def ep_train_readout(W, train_ctx, n_settle, epochs, n_tot, free_idx, out_idx, seed,
                     batch=EP_BATCH, target_key=TASK_ROUTING):
    W = W.copy()
    rng = np.random.default_rng(seed + 5000)
    m = len(train_ctx)
    for _ in range(epochs):
        order = rng.permutation(m)
        i = 0
        while i < m:
            idx = order[i:i + batch]
            gacc = np.zeros(ev.P_DIM)
            for ci in idx:
                ctx = train_ctx[ci]
                th_q = run_to_query(W, ctx, n_settle, n_tot, free_idx)
                psi = PSI_VAL[ctx[target_key]]                     # length N_OUT (== OUT_IDX slice)
                th_p = ev.settle_n(W, th_q, +BETA_NUDGE, psi, n_settle)
                th_m = ev.settle_n(W, th_q, -BETA_NUDGE, psi, n_settle)
                gacc += (ev.dHdW_pairs(th_p) - ev.dHdW_pairs(th_m)) / (2.0 * BETA_NUDGE)
            gb = gacc / len(idx)
            gn = np.linalg.norm(gb)
            if gn > 1e-300:
                W = W + ev.upd_matrix(-ETA * gb / gn)
            i += batch
    return W


def eval_ep(W, ho_ctx, n_settle, n_tot, free_idx, out_idx, target_key=TASK_ROUTING):
    correct = 0
    per_dist = {}
    for ctx in ho_ctx:
        th = run_to_query(W, ctx, n_settle, n_tot, free_idx)
        p = decode_value(th, out_idx)
        ok = int(p == ctx[target_key])
        correct += ok
        per_dist.setdefault(ctx["dist"], []).append(ok)
    acc = correct / len(ho_ctx)
    accd = {int(d): float(np.mean(v)) for d, v in sorted(per_dist.items())}
    return acc, accd


def eval_substrate_arm(seed, K_int, L_int, n_settle, train_ctx, ho_ctx, ep_epochs, do_ep,
                       tasks=TASKS):
    """One operating point, BOTH tasks (§11 dissociation).  RIDGE readout (ceiling) + EP readout
    (native).  The settled features [cos,sin] are answer-INDEPENDENT (the stream is identical for both
    tasks; only the target LABEL differs), so they are computed ONCE and shared across tasks — only
    the ridge `y` and the EP nudge target differ.  (EP retrains W per task: the ±nudge is toward
    PSI_VAL[target_key], and upd_matrix mutates the readout, so the two tasks learn distinct W — they
    cannot share the trained model; only the base-W features are shared.)
    Returns {task_key: {K_int, acc_ridge, accd_ridge[, acc_ep, accd_ep]}}."""
    n_int, int_idx, out_idx, n_tot = patch_ev(L_int)
    free_idx = ev.FREE_IDX
    W = make_reservoir(seed, K_int, L_int)

    # answer-INDEPENDENT settled features (shared across both tasks — compute once)
    Xtr = np.array([substrate_features(run_to_query(W, c, n_settle, n_tot, free_idx), int_idx, out_idx)
                    for c in train_ctx])
    Xho = np.array([substrate_features(run_to_query(W, c, n_settle, n_tot, free_idx), int_idx, out_idx)
                    for c in ho_ctx])

    results = {}
    for tk in tasks:
        ytr = np.array([c[tk] for c in train_ctx])
        yho = np.array([c[tk] for c in ho_ctx])
        Wout = ridge_fit(Xtr, ytr, N_VAL_CLASSES)
        pred = ridge_predict(Wout, Xho)
        acc_ridge = float(np.mean(pred == yho))
        per_dist_r = {}
        for c, pr in zip(ho_ctx, pred):
            per_dist_r.setdefault(c["dist"], []).append(int(pr == c[tk]))
        accd_ridge = {int(d): float(np.mean(v)) for d, v in sorted(per_dist_r.items())}
        out = {"K_int": K_int, "acc_ridge": acc_ridge, "accd_ridge": accd_ridge}
        if do_ep:
            Wep = ep_train_readout(W, train_ctx, n_settle, ep_epochs, n_tot, free_idx, out_idx, seed,
                                   target_key=tk)
            acc_ep, accd_ep = eval_ep(Wep, ho_ctx, n_settle, n_tot, free_idx, out_idx, target_key=tk)
            out["acc_ep"] = acc_ep
            out["accd_ep"] = accd_ep
        results[tk] = out
    return results


def operating_point_certificate(K_int, L_int, seed, n_record, n_anneal):
    """PHASE label of K_int via the finite-T instrument (em.run_lattice): r_mean + tau_e/marginal."""
    sample_dt = em.SAMPLE_EVERY * em.DT
    res = em.run_lattice(L_int, K_int, seed=seed, n_record=n_record, n_anneal=n_anneal)
    Cu = em.phase_two_time_acf_unbiased(res["Z"])
    lm = em.lambda_mem(Cu, sample_dt)
    return {"K_int": K_int, "r_mean": res["r_mean"], "r_std": res["r_std"],
            "tau_e": lm["tau_e_time"], "marginal": bool(lm["marginal"]),
            "bulk": bool(lm["bulk"]), "censored": bool(lm["censored"])}


# ============================================================================
# (c) ATTENTION baseline — single induction head (analytic ceiling)
# ============================================================================
def attention_baseline(ho_ctx, target_key=TASK_ROUTING):
    """a_p = softmax(BETA_ATTN <e_k[k_q], e_k[k_p]>); o = sum a_p e_v[v_p]; pred = argmax_v o[v].
    One-hot embeddings + sharp softmax => near-exact retrieval (C3, one Hopfield update).  This is a
    CONTENT-router: it approaches ceiling on the routing target but is ~chance on the position-addressed
    memory-control target (reported for the dissociation; the routing token uses target_key=routing)."""
    correct = 0
    per_dist = {}
    for c in ho_ctx:
        kq = c["keys"][c["q"]]
        logits = BETA_ATTN * (E_KEY[c["keys"]] @ E_KEY[kq])       # (R,)
        a = np.exp(logits - logits.max()); a /= a.sum()
        o = a @ E_VAL[c["vals"]]                                  # (N_VAL,)
        pred = int(np.argmax(o))
        ok = int(pred == c[target_key]); correct += ok
        per_dist.setdefault(c["dist"], []).append(ok)
    acc = correct / len(ho_ctx)
    accd = {int(d): float(np.mean(v)) for d, v in sorted(per_dist.items())}
    return {"acc": acc, "accd": accd}


# ============================================================================
# (d) MEMORY-ONLY control — contractive ESN + linear-EWMA (must FAIL)
# ============================================================================
def _ctx_input_stream(c):
    """Per-event input vectors: [one-hot key ; one-hot value].  Query event blanks the value."""
    stream = []
    for p in range(c["R"]):
        stream.append(np.concatenate([E_KEY[c["keys"][p]], E_VAL[c["vals"][p]]]))
    kq = c["keys"][c["q"]]
    stream.append(np.concatenate([E_KEY[kq], np.zeros(N_VAL_CLASSES)]))   # query (value blanked)
    return np.array(stream)


def esn_features(contexts, seed):
    """Contractive tanh ESN (rho<1 => provable fading memory, NO arbitrary-range binding).
    Feature = reservoir state after the query event."""
    d_in = N_KEY_CLASSES + N_VAL_CLASSES
    rng = np.random.default_rng(seed)
    Wres = rng.normal(0.0, 1.0, size=(ESN_UNITS, ESN_UNITS))
    sr = max(abs(np.linalg.eigvals(Wres)))
    Wres *= (ESN_RHO / sr)                                   # spectral radius = ESN_RHO < 1
    Win = rng.normal(0.0, 0.5, size=(ESN_UNITS, d_in))
    feats = []
    for c in contexts:
        h = np.zeros(ESN_UNITS)
        for x in _ctx_input_stream(c):
            h = np.tanh(Wres @ h + Win @ x)
        feats.append(h)
    return np.array(feats)


def memory_only_control(train_ctx, ho_ctx, seed, target_key=TASK_ROUTING):
    """ESN + ridge and linear-EWMA + ridge.  On the ROUTING target this MUST FAIL (the A0 anti-cheat:
    fading memory cannot content-route).  On the MEMORY-CONTROL target it is EXPECTED to SUCCEED
    (position-addressed => recency solves it) — reported in the dissociation as the positive control
    that the memory-only model DOES have the matched memory depth."""
    Xtr = esn_features(train_ctx, seed); Xho = esn_features(ho_ctx, seed)
    ytr = np.array([c[target_key] for c in train_ctx]); yho = np.array([c[target_key] for c in ho_ctx])
    Wout = ridge_fit(Xtr, ytr, N_VAL_CLASSES)
    acc_esn = float(np.mean(ridge_predict(Wout, Xho) == yho))

    # linear-EWMA floor: ridge on [EWMA of value-embeddings ; one-hot query key]
    best_ewma = 0.0
    for tau in EWMA_TAUS:
        decay = math.exp(-1.0 / tau)
        def feat(c):
            e = np.zeros(N_VAL_CLASSES)
            for p in range(c["R"]):
                e = decay * e + E_VAL[c["vals"][p]]
            return np.concatenate([e, E_KEY[c["keys"][c["q"]]]])
        Xt = np.array([feat(c) for c in train_ctx]); Xh = np.array([feat(c) for c in ho_ctx])
        Wo = ridge_fit(Xt, ytr, N_VAL_CLASSES)
        best_ewma = max(best_ewma, float(np.mean(ridge_predict(Wo, Xh) == yho)))
    return {"acc_esn_ridge": acc_esn, "acc_ewma_ridge_best": best_ewma,
            "esn_rho": ESN_RHO, "esn_units": ESN_UNITS}


# ============================================================================
# A0 — ANTI-CHEAT HARD GATE (§3.5) — oracles at chance AND memory-only fails
# ============================================================================
def anticheat_battery(verbose=True):
    ctx = make_contexts(N_ANTICHEAT_CTX, seed=424242)
    orc = oracle_accuracies(ctx)
    # LEAK == an oracle EXCEEDS chance (below-or-at chance is safe: no shortcut).
    oracle_ok = all(orc[k] <= CHANCE + ORACLE_TOL
                    for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    # memory-only fail: a fresh train/ho split
    tr = make_contexts(min(1500, N_ANTICHEAT_CTX), seed=424243)
    ho = make_contexts(800, seed=424244)
    mem = memory_only_control(tr, ho, seed=90001)
    mem_fail = (mem["acc_esn_ridge"] < MEM_FAIL_CEIL) and (mem["acc_ewma_ridge_best"] < MEM_FAIL_CEIL)
    passed = bool(oracle_ok and mem_fail)
    rep = {"oracles": orc, "oracle_at_chance": bool(oracle_ok), "memory_only": mem,
           "memory_only_fails": bool(mem_fail), "mem_fail_ceil": MEM_FAIL_CEIL, "passed": passed}
    if verbose:
        print("\n[A0] ANTI-CHEAT BATTERY (oracles at chance AND memory-only fails) — HARD GATE")
        print(f"    oracles: last={orc['last_value']:.3f} first={orc['first_value']:.3f} "
              f"freq={orc['most_frequent_value']:.3f} prior={orc['global_prior']:.3f} "
              f"(chance={CHANCE:.3f}, tol={ORACLE_TOL}) -> {'AT CHANCE' if oracle_ok else 'LEAK!'}")
        print(f"    memory-only: ESN+ridge={mem['acc_esn_ridge']:.3f} EWMA+ridge={mem['acc_ewma_ridge_best']:.3f} "
              f"(ceil={MEM_FAIL_CEIL:.3f}) -> {'FAILS (good)' if mem_fail else 'CLEARS (leak!)'}")
        print(f"  [A0] => {'PASS (verdict may proceed)' if passed else 'FAIL (verdict ABORTS, no rows)'}")
    return passed, rep


# ============================================================================
# ADJUDICATION (§5) — frozen both-way tokens
# ============================================================================
def _partial_decay(accd):
    if not accd:
        return 0.0
    ds = sorted(accd)
    near = accd[ds[0]]                 # smallest distance (answer near the query)
    far = accd[ds[-1]]                 # largest distance (answer far from the query)
    return float(near - far)


def _adjudicate_one(c, o, s, A, M, decay):
    peaked = (c - max(o, s)) >= PEAK_MARGIN
    above = (c - CHANCE) >= ABOVE_CHANCE
    approaches = (A - c) <= APPROACH_GAP
    beats_mem = (c - M) >= BEAT_MEM_MARGIN
    if not above and max(o, s) - CHANCE < ABOVE_CHANCE:
        return "ROUTING-FAILS"
    if above and peaked and decay >= PARTIAL_DECAY:
        return "PARTIAL"
    if above and peaked and approaches and beats_mem:
        return "ROUTING-AT-CRITICALITY"
    if above and (not peaked or not beats_mem):
        return "ROUTING-FLAT"
    return "AMBIGUOUS"


def adjudicate_routing(per_seed_arms, attn, mem):
    """per_seed_arms[seed] = {opname: {acc_ep, accd_ep, acc_ridge, accd_ridge}}. Primary = EP acc."""
    def mean_over_seeds(opname, key):
        return float(np.mean([per_seed_arms[sd][opname][key] for sd in per_seed_arms]))
    c = mean_over_seeds("critical", "acc_ep")
    o = mean_over_seeds("ordered", "acc_ep")
    s = mean_over_seeds("disordered", "acc_ep")
    A = attn["acc"]; M = max(mem["acc_esn_ridge"], mem["acc_ewma_ridge_best"])
    # range decay at criticality (EP), averaged over seeds
    decays = [_partial_decay(per_seed_arms[sd]["critical"]["accd_ep"]) for sd in per_seed_arms]
    decay = float(np.mean(decays))
    token = _adjudicate_one(c, o, s, A, M, decay)

    # single-seed-removal robustness
    flips = []
    seeds = list(per_seed_arms)
    if len(seeds) >= 3:
        for drop in seeds:
            sub = [sd for sd in seeds if sd != drop]
            c2 = float(np.mean([per_seed_arms[sd]["critical"]["acc_ep"] for sd in sub]))
            o2 = float(np.mean([per_seed_arms[sd]["ordered"]["acc_ep"] for sd in sub]))
            s2 = float(np.mean([per_seed_arms[sd]["disordered"]["acc_ep"] for sd in sub]))
            d2 = float(np.mean([_partial_decay(per_seed_arms[sd]["critical"]["accd_ep"]) for sd in sub]))
            flips.append(_adjudicate_one(c2, o2, s2, A, M, d2))
        if any(f != token for f in flips):
            token = token + " (seed-removal flip: " + ",".join(flips) + ")"

    return {"acc_critical_ep": c, "acc_ordered_ep": o, "acc_disordered_ep": s,
            "acc_attention": A, "acc_memory_only": M, "chance": CHANCE,
            "range_decay_at_crit": decay,
            "acc_critical_ridge": mean_over_seeds("critical", "acc_ridge"),
            "acc_ordered_ridge": mean_over_seeds("ordered", "acc_ridge"),
            "acc_disordered_ridge": mean_over_seeds("disordered", "acc_ridge"),
            "leave_one_out": flips, "ROUTING_VERDICT": token}


# ============================================================================
# §11 — THE 2x2 DISSOCIATION ADJUDICATOR (interaction; memory held constant)
# ============================================================================
def _interaction(c_r, o_r, s_r, c_m, o_m, s_m):
    """ROUTING := [acc_a(routing) - acc_offcrit(routing)] - [acc_a(memory-ctrl) - acc_offcrit(memory-ctrl)]
    with acc_a = critical arm, acc_offcrit = max(ordered, disordered)  (§11.1, EP primary)."""
    adv_routing = c_r - max(o_r, s_r)
    adv_mem = c_m - max(o_m, s_m)
    return adv_routing - adv_mem, adv_routing, adv_mem


def _dissociation_token(c_r, o_r, s_r, c_m, o_m, s_m, A, M, decay):
    """§11.2 supersedes §5 for the criticality claim.  Start from the §5 routing-task token, then apply
    the interaction gate: a would-be ROUTING-AT-CRITICALITY whose critical win does NOT survive the
    memory dissociation (interaction <= MEM_MATCHED_MARGIN) is downgraded to MEMORY-CONFOUND.  All other
    §5 tokens (ROUTING-FLAT / ROUTING-FAILS / PARTIAL) carry through, with the interaction reported."""
    base = _adjudicate_one(c_r, o_r, s_r, A, M, decay)         # §5 read on the ROUTING task
    interaction, adv_r, adv_m = _interaction(c_r, o_r, s_r, c_m, o_m, s_m)
    interaction_clears = interaction > MEM_MATCHED_MARGIN      # frozen §11.3: MEM_MATCHED_MARGIN=chance+0.10
    if base == "ROUTING-AT-CRITICALITY" and not interaction_clears:
        return "MEMORY-CONFOUND", base, interaction, adv_r, adv_m, interaction_clears
    return base, base, interaction, adv_r, adv_m, interaction_clears


def adjudicate_dissociation(per_seed_routing, per_seed_mem, attn, mem):
    """The referee-mandated 2x2 dissociation verdict (§11).  Primary = EP acc.  `per_seed_routing`
    and `per_seed_mem` are each {seed: {opname: {acc_ep, accd_ep, acc_ridge, ...}}} for the routing
    and memory-control tasks respectively (same arms, same reservoir, same memory — only the answer-
    selection rule differs).  The routing claim rests on the INTERACTION, not the main effect."""
    def mean_ep(psa, op):
        return float(np.mean([psa[sd][op]["acc_ep"] for sd in psa]))

    c_r = mean_ep(per_seed_routing, "critical")
    o_r = mean_ep(per_seed_routing, "ordered")
    s_r = mean_ep(per_seed_routing, "disordered")
    c_m = mean_ep(per_seed_mem, "critical")
    o_m = mean_ep(per_seed_mem, "ordered")
    s_m = mean_ep(per_seed_mem, "disordered")
    A = attn["acc"]; M = max(mem["acc_esn_ridge"], mem["acc_ewma_ridge_best"])
    decays = [_partial_decay(per_seed_routing[sd]["critical"]["accd_ep"]) for sd in per_seed_routing]
    decay = float(np.mean(decays))

    token, base_token, interaction, adv_r, adv_m, clears = _dissociation_token(
        c_r, o_r, s_r, c_m, o_m, s_m, A, M, decay)

    # single-seed-removal robustness on the FULL dissociation token (mirrors §5 / ep_vehicle §8)
    flips = []
    seeds = list(per_seed_routing)
    if len(seeds) >= 3:
        for drop in seeds:
            sub = [sd for sd in seeds if sd != drop]
            def m2(psa, op):
                return float(np.mean([psa[sd][op]["acc_ep"] for sd in sub]))
            d2 = float(np.mean([_partial_decay(per_seed_routing[sd]["critical"]["accd_ep"]) for sd in sub]))
            t2 = _dissociation_token(m2(per_seed_routing, "critical"), m2(per_seed_routing, "ordered"),
                                     m2(per_seed_routing, "disordered"), m2(per_seed_mem, "critical"),
                                     m2(per_seed_mem, "ordered"), m2(per_seed_mem, "disordered"),
                                     A, M, d2)[0]
            flips.append(t2)
        if any(f != token for f in flips):
            token = token + " (seed-removal flip: " + ",".join(flips) + ")"

    return {"DISSOCIATION_VERDICT": token, "base_routing_token": base_token,
            "interaction_ROUTING": interaction, "interaction_clears_margin": bool(clears),
            "mem_matched_margin": MEM_MATCHED_MARGIN,
            "adv_routing_crit_minus_offcrit": adv_r, "adv_memory_crit_minus_offcrit": adv_m,
            "routing_task": {"crit_ep": c_r, "ord_ep": o_r, "dis_ep": s_r},
            "memory_task": {"crit_ep": c_m, "ord_ep": o_m, "dis_ep": s_m},
            "acc_attention": A, "acc_memory_only": M, "chance": CHANCE,
            "range_decay_at_crit": decay, "leave_one_out": flips}


# ============================================================================
# RUNTIME PROJECTION (honest, micro-benchmark based)
# ============================================================================
def project_runtime():
    L = L_INT_VERDICT
    n_int, int_idx, out_idx, n_tot = patch_ev(L)
    free_idx = ev.FREE_IDX
    W = make_reservoir(101, K_CRIT, L)
    ctx = make_context(np.random.default_rng(1))
    for _ in range(2):
        run_to_query(W, ctx, N_SETTLE_VERDICT, n_tot, free_idx)   # warm
    t0 = time.time(); nb = 6
    for _ in range(nb):
        run_to_query(W, ctx, N_SETTLE_VERDICT, n_tot, free_idx)
    sec_per_ctxrun = (time.time() - t0) / nb

    # §11: TWO tasks (routing + memory-control).  Ridge SETTLED FEATURES are answer-independent and
    # computed ONCE per (op x seed) [shared across tasks]; EP retrains per task (nudge target differs),
    # so the EP loop (the dominant cost) runs n_task times.
    n_op, n_seed, n_task = len(OP_POINTS), len(SEEDS_VERDICT), len(TASKS)
    ridge_feature_runs = (N_TRAIN_CTX_VERDICT + N_HO_CTX_VERDICT) * n_op * n_seed      # shared once
    ep_runs = EP_EPOCHS_VERDICT * N_TRAIN_CTX_VERDICT * 3 * n_op * n_seed * n_task     # per task
    ep_eval_runs = N_HO_CTX_VERDICT * n_op * n_seed * n_task                            # per task
    total_runs = ridge_feature_runs + ep_runs + ep_eval_runs
    sec_substrate = total_runs * sec_per_ctxrun
    return {"sec_per_context_run": sec_per_ctxrun, "substrate_context_runs": int(total_runs),
            "n_tasks": n_task, "ridge_feature_runs_shared": int(ridge_feature_runs),
            "ep_runs_both_tasks": int(ep_runs), "ep_eval_runs_both_tasks": int(ep_eval_runs),
            "projected_substrate_sec": float(sec_substrate),
            "projected_substrate_hours": float(sec_substrate / 3600.0),
            "note": "EP loop (dominant) runs BOTH tasks (§11 dissociation) => ~2x the pre-amendment "
                    "grid; ridge features shared across tasks; phase-cert/attention/memory small"}


# ============================================================================
# GATE — the prereg must be git-committed BEFORE a verdict launch
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))     # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


def frozen_constants():
    return {"N_KEY_CLASSES": N_KEY_CLASSES, "N_VAL_CLASSES": N_VAL_CLASSES, "chance": CHANCE,
            "R_BINDINGS": R_BINDINGS, "N_KEY_OSC": N_KEY_OSC, "N_VAL_OSC": N_VAL_OSC, "N_OUT": N_OUT,
            "N_IN": N_IN, "L_INT_verdict": L_INT_VERDICT, "K_DIS": K_DIS, "K_CRIT": K_CRIT,
            "K_ORD": K_ORD, "W_IN_SCALE": W_IN_SCALE, "W_SCALE_TRAIN": W_SCALE_TRAIN, "ANCHOR": ANCHOR,
            "BETA_NUDGE": BETA_NUDGE, "ETA": ETA, "N_SETTLE_verdict": N_SETTLE_VERDICT,
            "N_TRAIN_CTX": N_TRAIN_CTX_VERDICT, "N_HO_CTX": N_HO_CTX_VERDICT,
            "EP_EPOCHS": EP_EPOCHS_VERDICT, "RIDGE_LAMBDA": RIDGE_LAMBDA, "ESN_UNITS": ESN_UNITS,
            "ESN_RHO": ESN_RHO, "BETA_ATTN": BETA_ATTN, "SEEDS": SEEDS_VERDICT,
            "ORACLE_TOL": ORACLE_TOL, "MEM_FAIL_CEIL": MEM_FAIL_CEIL, "PEAK_MARGIN": PEAK_MARGIN,
            "APPROACH_GAP": APPROACH_GAP, "BEAT_MEM_MARGIN": BEAT_MEM_MARGIN,
            "ABOVE_CHANCE": ABOVE_CHANCE, "PARTIAL_DECAY": PARTIAL_DECAY,
            "R_DIS_MAX": R_DIS_MAX, "R_ORD_MIN": R_ORD_MIN}


# ============================================================================
# SMOKE — machinery + phase-lock + anti-cheat (NOT the verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L = L_INT_SMOKE
    n_settle = N_SETTLE_SMOKE
    out = {"mode": "smoke", "frozen_constants": frozen_constants()}
    print("=" * 90)
    print("THE ROUTING EXPERIMENT [SMOKE] — machinery + phase-lock + anti-cheat (NOT the verdict)")
    print("=" * 90)

    # --- A. task generator is genuinely content-addressed (oracles at chance) ---
    print("\n[A] TASK GENERATOR content-addressed?  deterministic-shortcut oracles must be at chance:")
    ctx = make_contexts(3000, seed=1)
    orc = oracle_accuracies(ctx)
    print(f"    last={orc['last_value']:.3f} first={orc['first_value']:.3f} "
          f"freq={orc['most_frequent_value']:.3f} prior={orc['global_prior']:.3f} "
          f"(chance={CHANCE:.3f}; leak == EXCEEDS chance)")
    oracle_ok = all(orc[k] <= CHANCE + ORACLE_TOL
                    for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    out["oracle_smoke"] = {"oracles": orc, "at_chance": bool(oracle_ok), "code_margin": code_margin()}
    print(f"    -> oracles at chance (content-addressed): {'PASS' if oracle_ok else 'FAIL'}")

    # --- A2. MEMORY-CONTROL task (§11): provably recency-solvable, and routing provably NOT ---
    print("\n[A2] MEMORY-CONTROL task (§11) generated correctly?  fixed-lag reader must SOLVE memory-ctrl "
          "and be ~chance on routing:")
    mo = mem_oracle_accuracies(ctx)
    print(f"    fixed-lag(pos R-{MEM_CTRL_LAG}) -> memory-ctrl target = {mo['fixed_lag_solves_memctrl']:.3f} "
          f"(must be 1.000: recency SOLVES it) | -> routing target = {mo['fixed_lag_on_routing_target']:.3f} "
          f"(must be ~coincidence floor 1/(R-2)={mo['routing_coincidence_floor']:.3f}: NO content signal, "
          f"NOWHERE NEAR solving routing)")
    mem_solvable = (abs(mo["fixed_lag_solves_memctrl"] - 1.0) < 1e-9)          # exact by construction
    # routing NOT recency-solvable: the position reader hits routing only at the pure-coincidence rate
    # 1/(R-2) (no ABOVE-coincidence content signal), i.e. it does NOT route.
    routing_not_positional = (mo["fixed_lag_on_routing_target"]
                              <= mo["routing_coincidence_floor"] + ORACLE_TOL)
    memctrl_ok = bool(mem_solvable and routing_not_positional)
    out["memctrl_task_smoke"] = {"mem_oracle": mo, "memory_ctrl_recency_solvable": bool(mem_solvable),
                                 "routing_not_positional": bool(routing_not_positional), "pass": memctrl_ok}
    print(f"    -> memory-ctrl recency-solvable AND routing not positional: {'PASS' if memctrl_ok else 'FAIL'}")

    # --- B. anti-cheat battery (the hard gate), full-size (independent of substrate) ---
    battery_pass, battery = anticheat_battery(verbose=True)
    out["anticheat_battery"] = battery

    # --- C. operating points sit at their target phase (finite-T certificate) ---
    print("\n[C] PHASE CERTIFICATE (finite-T instrument on the internal torus): r_mean + tau_e per K_int:")
    # SMOKE ONLY: shrink the beta-scaled equilibration burn (up to 100k at K=3.0) so the harness-proof
    # is fast; the VERDICT path uses the full em instrument. r-ordering is robust to burn length.
    _orig_nbb = em.n_burn_beta
    em.n_burn_beta = lambda beta, base=None: 3000
    phase = {}
    for name, K in OP_POINTS:
        cert = operating_point_certificate(K, L, seed=101,
                                           n_record=CERT_NREC_SMOKE, n_anneal=CERT_ANNEAL_SMOKE)
        phase[name] = cert
        print(f"    {name:11s} K={K:.2f}: r_mean={cert['r_mean']:.3f} tau_e={cert['tau_e']:7.2f} "
              f"marginal={cert['marginal']} bulk={cert['bulk']}")
    # phase-band checks (frozen bands; smoke reports measured r so bands can be corrected before freeze)
    dis_ok = phase["disordered"]["r_mean"] < R_DIS_MAX
    ord_ok = phase["ordered"]["r_mean"] > R_ORD_MIN
    crit_between = phase["disordered"]["r_mean"] < phase["critical"]["r_mean"] < phase["ordered"]["r_mean"]
    phase_ok = bool(dis_ok and ord_ok and crit_between)
    out["phase_certificate_smoke"] = {"phase": phase, "dis_below_max": bool(dis_ok),
                                      "ord_above_min": bool(ord_ok), "crit_between": bool(crit_between),
                                      "pass": phase_ok}
    print(f"    -> disordered(r<{R_DIS_MAX}) < critical < ordered(r>{R_ORD_MIN}): "
          f"{'PASS' if phase_ok else 'CHECK (measured r above; correct frozen K/bands before freeze)'}")
    em.n_burn_beta = _orig_nbb

    # --- D. all arms run mechanically on tiny sizes — BOTH tasks (§11 dissociation) ---
    print("\n[D] ARMS run mechanically (tiny): substrate 3 op-points x BOTH tasks (ridge all; EP on "
          "critical), attn, mem — routing vs memory-control:")
    train_ctx = make_contexts(60, seed=TASK_TRAIN_SEED)
    ho_ctx = make_contexts(40, seed=TASK_HO_SEED)
    arms = {}
    for name, K in OP_POINTS:
        do_ep = (name == "critical")           # EP machinery exercised on the critical arm in smoke
        r = eval_substrate_arm(101, K, L, n_settle, train_ctx, ho_ctx, ep_epochs=1, do_ep=do_ep,
                               tasks=TASKS)
        arms[name] = r
        msg = (f"    {name:11s}: ROUT ridge={r[TASK_ROUTING]['acc_ridge']:.3f} "
               f"MEM ridge={r[TASK_MEMORY]['acc_ridge']:.3f}")
        if do_ep:
            msg += (f"  | ROUT EP={r[TASK_ROUTING]['acc_ep']:.3f} MEM EP={r[TASK_MEMORY]['acc_ep']:.3f} "
                    f"(1 epoch, tiny — NOT a verdict)")
        print(msg)
    attn = attention_baseline(ho_ctx, target_key=TASK_ROUTING)
    attn_mem = attention_baseline(ho_ctx, target_key=TASK_MEMORY)
    mem = memory_only_control(train_ctx, ho_ctx, seed=90001, target_key=TASK_ROUTING)
    mem_on_memtask = memory_only_control(train_ctx, ho_ctx, seed=90001, target_key=TASK_MEMORY)
    print(f"    attention  : routing acc={attn['acc']:.3f} (content-router ceiling) | "
          f"memory-ctrl acc={attn_mem['acc']:.3f} (content-router on position target)")
    print(f"    memory-only: routing ESN={mem['acc_esn_ridge']:.3f} | "
          f"memory-ctrl ESN={mem_on_memtask['acc_esn_ridge']:.3f} (tiny)")
    arms_ran = (isinstance(arms["critical"][TASK_ROUTING].get("acc_ep"), float)
                and isinstance(arms["critical"][TASK_MEMORY].get("acc_ep"), float)
                and all(isinstance(arms[n][t]["acc_ridge"], float)
                        for n, _ in OP_POINTS for t in TASKS)
                and isinstance(attn["acc"], float) and isinstance(mem["acc_esn_ridge"], float))
    out["arms_smoke"] = {"substrate": arms, "attention": {"routing": attn, "memory_ctrl": attn_mem},
                         "memory_only": {"routing": mem, "memory_ctrl": mem_on_memtask},
                         "ran": bool(arms_ran)}

    # --- D2. INTERACTION ADJUDICATOR fires correctly on SYNTHETIC outcomes (§11.2 both-way) ---
    print("\n[D2] INTERACTION ADJUDICATOR on synthetic outcomes (does the 2x2 dissociation fire "
          "correctly?):")
    ch = CHANCE
    # scenario 1: critical peaks on ROUTING, FLAT on memory-ctrl => interaction large => ROUTING-AT-CRIT
    s1 = _dissociation_token(c_r=0.80, o_r=0.20, s_r=0.20,      # routing: strong critical peak
                             c_m=0.30, o_m=0.28, s_m=0.25,      # memory-ctrl: flat (no critical peak)
                             A=0.95, M=0.15, decay=0.0)
    # scenario 2: critical peaks the SAME on BOTH tasks => interaction ~0 => MEMORY-CONFOUND
    s2 = _dissociation_token(c_r=0.80, o_r=0.20, s_r=0.20,      # routing: strong critical peak
                             c_m=0.78, o_m=0.20, s_m=0.20,      # memory-ctrl: SAME peak (matched memory)
                             A=0.95, M=0.15, decay=0.0)
    # scenario 3: routing never clears chance => ROUTING-FAILS carries through (interaction reported)
    s3 = _dissociation_token(c_r=0.13, o_r=0.12, s_r=0.12,
                             c_m=0.60, o_m=0.20, s_m=0.20,
                             A=0.95, M=0.15, decay=0.0)
    print(f"    S1 routing-peak / mem-flat : token={s1[0]:22s} interaction={s1[2]:+.3f} "
          f"(> {MEM_MATCHED_MARGIN:.3f}? {s1[5]})  expect ROUTING-AT-CRITICALITY")
    print(f"    S2 same-peak-both-tasks    : token={s2[0]:22s} interaction={s2[2]:+.3f} "
          f"(> {MEM_MATCHED_MARGIN:.3f}? {s2[5]})  expect MEMORY-CONFOUND")
    print(f"    S3 routing-fails           : token={s3[0]:22s} interaction={s3[2]:+.3f}  "
          f"expect ROUTING-FAILS")
    adj_ok = bool(s1[0] == "ROUTING-AT-CRITICALITY" and s2[0] == "MEMORY-CONFOUND"
                  and s3[0] == "ROUTING-FAILS")
    out["adjudicator_smoke"] = {
        "scenario_routing":  {"token": s1[0], "interaction": s1[2], "clears": s1[5]},
        "scenario_confound": {"token": s2[0], "interaction": s2[2], "clears": s2[5]},
        "scenario_fails":    {"token": s3[0], "interaction": s3[2], "clears": s3[5]},
        "pass": adj_ok}
    print(f"    -> interaction adjudicator fires correctly (all 3 synthetic tokens): "
          f"{'PASS' if adj_ok else 'FAIL'}")

    # --- E. runtime projection for the frozen verdict grid ---
    print("\n[E] RUNTIME PROJECTION (micro-benchmark x frozen verdict grid):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/context-run(L={L_INT_VERDICT})={proj['sec_per_context_run']:.3e}  "
          f"substrate runs={proj['substrate_context_runs']:.2e}  "
          f"=> ~{proj['projected_substrate_hours']:.2f} h")

    # --- gate self-check (informational) ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    out["smoke_pass"] = bool(oracle_ok and memctrl_ok and battery_pass and arms_ran
                             and adj_ok)   # phase_ok reported, not gating
    out["battery_pass"] = bool(battery_pass)
    out["phase_pass"] = bool(phase_ok)
    out["memctrl_pass"] = bool(memctrl_ok)
    out["adjudicator_pass"] = bool(adj_ok)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 90)
    print(f"SMOKE SUMMARY: oracles={oracle_ok} memory-ctrl-task={memctrl_ok} anti-cheat={battery_pass} "
          f"arms-ran={arms_ran} interaction-adjudicator={adj_ok} phase-lock={phase_ok}  =>  "
          f"{'ALL PASS' if out['smoke_pass'] else 'FAIL'}")
    print(f"({out['runtime_seconds']}s)  — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed AND the A0 anti-cheat battery passing at run start.")
    print("=" * 90)
    with open(os.path.join(_HERE, "routing_check_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT RUN (GATED — prereg committed BEFORE launch AND the A0 battery passes)
# ============================================================================
def run_verdict():
    t0 = time.time()
    L = L_INT_VERDICT
    n_settle = N_SETTLE_VERDICT
    print("=" * 90)
    print("THE ROUTING EXPERIMENT [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 90)

    # --- A0 HARD GATE ---
    battery_pass, battery = anticheat_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (A0): a positional/frequency shortcut leaked OR the memory-only "
                 "control did not fail — a positive would be the memory result re-run. NO rows.")

    results = {"mode": "verdict", "frozen_constants": frozen_constants(),
               "anticheat_battery": battery, "phase_certificate": {}, "per_seed": {}}

    # --- phase certificates (once per op-point per seed) + PER-ARM r/tau_e LANDING (§11.4 punch) ---
    arm_phase_summary = {}
    for name, K in OP_POINTS:
        rows = [operating_point_certificate(K, L, seed=sd, n_record=CERT_NREC_VERDICT,
                                            n_anneal=CERT_ANNEAL_VERDICT) for sd in SEEDS_VERDICT]
        results["phase_certificate"][name] = rows
        r_mean = float(np.mean([r["r_mean"] for r in rows]))
        tau_e_mean = float(np.mean([r["tau_e"] for r in rows]))
        # does the arm LAND in its nominal band? (referee measurement punch — the phases are forced)
        if name == "disordered":
            lands = bool(r_mean < R_DIS_MAX)
        elif name == "ordered":
            lands = bool(r_mean > R_ORD_MIN)
        else:                                                 # critical: intermediate r + marginal tau_e
            lands = bool(any(r["marginal"] for r in rows))
        arm_phase_summary[name] = {"K_int": K, "r_mean_over_seeds": r_mean,
                                   "tau_e_mean_over_seeds": tau_e_mean,
                                   "r_per_seed": [r["r_mean"] for r in rows],
                                   "tau_e_per_seed": [r["tau_e"] for r in rows],
                                   "marginal_per_seed": [r["marginal"] for r in rows],
                                   "lands_in_nominal_band": lands}
        print(f"  [phase] {name:11s} K={K:.2f}: r={[round(r['r_mean'],3) for r in rows]} "
              f"tau_e={[round(r['tau_e'],1) for r in rows]} marginal={[r['marginal'] for r in rows]} "
              f"-> lands={lands}")
    crit_between = (arm_phase_summary["disordered"]["r_mean_over_seeds"]
                    < arm_phase_summary["critical"]["r_mean_over_seeds"]
                    < arm_phase_summary["ordered"]["r_mean_over_seeds"])
    arm_phase_summary["phases_land_as_forced"] = bool(
        all(arm_phase_summary[n]["lands_in_nominal_band"] for n, _ in OP_POINTS) and crit_between)
    arm_phase_summary["critical_between_off_arms"] = bool(crit_between)
    results["arm_phase_summary"] = arm_phase_summary
    print(f"  [phase] r-ordering dis<crit<ord = {crit_between}; "
          f"all arms land as forced = {arm_phase_summary['phases_land_as_forced']}")

    # --- substrate arms (3 op-points x seeds; BOTH tasks; ridge + EP) [§11 dissociation] ---
    train_ctx = make_contexts(N_TRAIN_CTX_VERDICT, seed=TASK_TRAIN_SEED)
    ho_ctx = make_contexts(N_HO_CTX_VERDICT, seed=TASK_HO_SEED)
    per_seed = {}                        # per_seed[sd][op] = {task: {acc_ep, acc_ridge, ...}}
    for sd in SEEDS_VERDICT:
        per_seed[sd] = {}
        for name, K in OP_POINTS:
            r = eval_substrate_arm(sd, K, L, n_settle, train_ctx, ho_ctx,
                                   ep_epochs=EP_EPOCHS_VERDICT, do_ep=True, tasks=TASKS)
            per_seed[sd][name] = r
            print(f"  [substrate] seed{sd} {name:11s}: "
                  f"ROUT EP={r[TASK_ROUTING]['acc_ep']:.3f} ridge={r[TASK_ROUTING]['acc_ridge']:.3f} | "
                  f"MEM EP={r[TASK_MEMORY]['acc_ep']:.3f} ridge={r[TASK_MEMORY]['acc_ridge']:.3f}")
    results["per_seed"] = per_seed
    # per-task views for the adjudicators
    per_seed_routing = {sd: {op: per_seed[sd][op][TASK_ROUTING] for op, _ in OP_POINTS} for sd in per_seed}
    per_seed_mem = {sd: {op: per_seed[sd][op][TASK_MEMORY] for op, _ in OP_POINTS} for sd in per_seed}

    # --- comparators (both tasks: attention = content-router; memory-only = fading memory) ---
    attn = attention_baseline(ho_ctx, target_key=TASK_ROUTING)
    attn_mem = attention_baseline(ho_ctx, target_key=TASK_MEMORY)
    mem = memory_only_control(train_ctx, ho_ctx, seed=90001, target_key=TASK_ROUTING)
    mem_on_memtask = memory_only_control(train_ctx, ho_ctx, seed=90001, target_key=TASK_MEMORY)
    results["attention"] = {"routing": attn, "memory_ctrl": attn_mem}
    results["memory_only"] = {"routing": mem, "memory_ctrl": mem_on_memtask}
    print(f"  [attention]   routing acc={attn['acc']:.3f}  memory-ctrl acc={attn_mem['acc']:.3f}")
    print(f"  [memory-only] routing ESN={mem['acc_esn_ridge']:.3f} (must fail) | "
          f"memory-ctrl ESN={mem_on_memtask['acc_esn_ridge']:.3f} (should succeed — matched memory)")

    # --- adjudicate: §5 routing-task read (detail) + §11 DISSOCIATION (the frozen criticality claim) ---
    routing_detail = adjudicate_routing(per_seed_routing, attn, mem)
    dissoc = adjudicate_dissociation(per_seed_routing, per_seed_mem, attn, mem)
    results["routing_task_detail"] = routing_detail
    results["VERDICT"] = dissoc
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 90)
    print("FROZEN VERDICT (§11 dissociation)  —  ", dissoc["DISSOCIATION_VERDICT"])
    print(f"  routing task : crit(EP)={dissoc['routing_task']['crit_ep']:.3f} "
          f"ord={dissoc['routing_task']['ord_ep']:.3f} dis={dissoc['routing_task']['dis_ep']:.3f}  "
          f"(adv={dissoc['adv_routing_crit_minus_offcrit']:+.3f})")
    print(f"  memory task  : crit(EP)={dissoc['memory_task']['crit_ep']:.3f} "
          f"ord={dissoc['memory_task']['ord_ep']:.3f} dis={dissoc['memory_task']['dis_ep']:.3f}  "
          f"(adv={dissoc['adv_memory_crit_minus_offcrit']:+.3f})")
    print(f"  INTERACTION (ROUTING) = {dissoc['interaction_ROUTING']:+.3f}  "
          f"> margin {dissoc['mem_matched_margin']:.3f}? {dissoc['interaction_clears_margin']}  | "
          f"attn={dissoc['acc_attention']:.3f} mem={dissoc['acc_memory_only']:.3f} chance={CHANCE:.3f}")
    print(f"  base §5 routing token = {dissoc['base_routing_token']}")
    print("=" * 90)
    with open(os.path.join(_HERE, "routing_check_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + phase-lock + anti-cheat (fast); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()

    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 f"({PREREG}) git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
