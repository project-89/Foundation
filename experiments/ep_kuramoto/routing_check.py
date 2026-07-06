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
    matching the query key to its binding by content."""
    keys = rng.choice(N_KEY_CLASSES, size=R, replace=False)
    vals = rng.choice(N_VAL_CLASSES, size=R, replace=False)     # DISTINCT (bijective binding)
    q = int(rng.integers(1, R - 1))            # interior {1,...,R-2}
    return {"keys": keys.astype(int), "vals": vals.astype(int), "q": q,
            "target": int(vals[q]), "dist": int((R - 1) - q), "R": int(R)}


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
def ep_train_readout(W, train_ctx, n_settle, epochs, n_tot, free_idx, out_idx, seed, batch=EP_BATCH):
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
                psi = PSI_VAL[ctx["target"]]                       # length N_OUT (== OUT_IDX slice)
                th_p = ev.settle_n(W, th_q, +BETA_NUDGE, psi, n_settle)
                th_m = ev.settle_n(W, th_q, -BETA_NUDGE, psi, n_settle)
                gacc += (ev.dHdW_pairs(th_p) - ev.dHdW_pairs(th_m)) / (2.0 * BETA_NUDGE)
            gb = gacc / len(idx)
            gn = np.linalg.norm(gb)
            if gn > 1e-300:
                W = W + ev.upd_matrix(-ETA * gb / gn)
            i += batch
    return W


def eval_ep(W, ho_ctx, n_settle, n_tot, free_idx, out_idx):
    correct = 0
    per_dist = {}
    for ctx in ho_ctx:
        th = run_to_query(W, ctx, n_settle, n_tot, free_idx)
        p = decode_value(th, out_idx)
        ok = int(p == ctx["target"])
        correct += ok
        per_dist.setdefault(ctx["dist"], []).append(ok)
    acc = correct / len(ho_ctx)
    accd = {int(d): float(np.mean(v)) for d, v in sorted(per_dist.items())}
    return acc, accd


def eval_substrate_arm(seed, K_int, L_int, n_settle, train_ctx, ho_ctx, ep_epochs, do_ep):
    """One operating point: build the reservoir, RIDGE readout (ceiling), EP readout (native)."""
    n_int, int_idx, out_idx, n_tot = patch_ev(L_int)
    free_idx = ev.FREE_IDX
    W = make_reservoir(seed, K_int, L_int)

    # ridge (routing-present-in-representation ceiling)
    Xtr = np.array([substrate_features(run_to_query(W, c, n_settle, n_tot, free_idx), int_idx, out_idx)
                    for c in train_ctx])
    ytr = np.array([c["target"] for c in train_ctx])
    Wout = ridge_fit(Xtr, ytr, N_VAL_CLASSES)
    Xho = np.array([substrate_features(run_to_query(W, c, n_settle, n_tot, free_idx), int_idx, out_idx)
                    for c in ho_ctx])
    yho = np.array([c["target"] for c in ho_ctx])
    pred = ridge_predict(Wout, Xho)
    acc_ridge = float(np.mean(pred == yho))
    per_dist_r = {}
    for c, pr in zip(ho_ctx, pred):
        per_dist_r.setdefault(c["dist"], []).append(int(pr == c["target"]))
    accd_ridge = {int(d): float(np.mean(v)) for d, v in sorted(per_dist_r.items())}

    out = {"K_int": K_int, "acc_ridge": acc_ridge, "accd_ridge": accd_ridge}
    if do_ep:
        Wep = ep_train_readout(W, train_ctx, n_settle, ep_epochs, n_tot, free_idx, out_idx, seed)
        acc_ep, accd_ep = eval_ep(Wep, ho_ctx, n_settle, n_tot, free_idx, out_idx)
        out["acc_ep"] = acc_ep
        out["accd_ep"] = accd_ep
    return out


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
def attention_baseline(ho_ctx):
    """a_p = softmax(BETA_ATTN <e_k[k_q], e_k[k_p]>); o = sum a_p e_v[v_p]; pred = argmax_v o[v].
    One-hot embeddings + sharp softmax => near-exact retrieval (C3, one Hopfield update)."""
    correct = 0
    per_dist = {}
    for c in ho_ctx:
        kq = c["keys"][c["q"]]
        logits = BETA_ATTN * (E_KEY[c["keys"]] @ E_KEY[kq])       # (R,)
        a = np.exp(logits - logits.max()); a /= a.sum()
        o = a @ E_VAL[c["vals"]]                                  # (N_VAL,)
        pred = int(np.argmax(o))
        ok = int(pred == c["target"]); correct += ok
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


def memory_only_control(train_ctx, ho_ctx, seed):
    """ESN + ridge (primary, must fail) and linear-EWMA + ridge (floor)."""
    Xtr = esn_features(train_ctx, seed); Xho = esn_features(ho_ctx, seed)
    ytr = np.array([c["target"] for c in train_ctx]); yho = np.array([c["target"] for c in ho_ctx])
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

    # ridge: (train+ho) context-runs per (op x seed); EP: epochs x train x (~3 context-runs)
    n_op, n_seed = len(OP_POINTS), len(SEEDS_VERDICT)
    ridge_runs = (N_TRAIN_CTX_VERDICT + N_HO_CTX_VERDICT) * n_op * n_seed
    ep_runs = EP_EPOCHS_VERDICT * N_TRAIN_CTX_VERDICT * 3 * n_op * n_seed
    ep_eval_runs = N_HO_CTX_VERDICT * n_op * n_seed
    total_runs = ridge_runs + ep_runs + ep_eval_runs
    sec_substrate = total_runs * sec_per_ctxrun
    return {"sec_per_context_run": sec_per_ctxrun, "substrate_context_runs": int(total_runs),
            "projected_substrate_sec": float(sec_substrate),
            "projected_substrate_hours": float(sec_substrate / 3600.0),
            "note": "phase-certificate + attention + memory-only are small vs the EP substrate loop"}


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

    # --- D. all arms run mechanically on tiny sizes ---
    print("\n[D] ARMS run mechanically (tiny): substrate 3 op-points (ridge all; EP on critical), attn, mem:")
    train_ctx = make_contexts(60, seed=TASK_TRAIN_SEED)
    ho_ctx = make_contexts(40, seed=TASK_HO_SEED)
    arms = {}
    for name, K in OP_POINTS:
        do_ep = (name == "critical")           # EP machinery exercised on the critical arm in smoke
        r = eval_substrate_arm(101, K, L, n_settle, train_ctx, ho_ctx, ep_epochs=1, do_ep=do_ep)
        arms[name] = r
        msg = f"    {name:11s}: ridge acc={r['acc_ridge']:.3f}"
        if do_ep:
            msg += f"  EP acc={r['acc_ep']:.3f} (1 epoch, tiny — NOT a verdict)"
        print(msg)
    attn = attention_baseline(ho_ctx)
    mem = memory_only_control(train_ctx, ho_ctx, seed=90001)
    print(f"    attention  : acc={attn['acc']:.3f} (analytic ceiling)")
    print(f"    memory-only: ESN+ridge={mem['acc_esn_ridge']:.3f} EWMA={mem['acc_ewma_ridge_best']:.3f} (tiny)")
    arms_ran = (isinstance(arms["critical"].get("acc_ep"), float)
                and all(isinstance(arms[n]["acc_ridge"], float) for n, _ in OP_POINTS)
                and isinstance(attn["acc"], float) and isinstance(mem["acc_esn_ridge"], float))
    out["arms_smoke"] = {"substrate": arms, "attention": attn, "memory_only": mem, "ran": bool(arms_ran)}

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

    out["smoke_pass"] = bool(oracle_ok and battery_pass and arms_ran)   # phase_ok reported, not gating
    out["battery_pass"] = bool(battery_pass)
    out["phase_pass"] = bool(phase_ok)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 90)
    print(f"SMOKE SUMMARY: oracles={oracle_ok} anti-cheat={battery_pass} arms-ran={arms_ran} "
          f"phase-lock={phase_ok}  =>  {'ALL PASS' if out['smoke_pass'] else 'FAIL'}")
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

    # --- phase certificates (once per op-point per seed) ---
    for name, K in OP_POINTS:
        rows = [operating_point_certificate(K, L, seed=sd, n_record=CERT_NREC_VERDICT,
                                            n_anneal=CERT_ANNEAL_VERDICT) for sd in SEEDS_VERDICT]
        results["phase_certificate"][name] = rows
        print(f"  [phase] {name:11s} K={K:.2f}: r={[round(r['r_mean'],3) for r in rows]} "
              f"tau_e={[round(r['tau_e'],1) for r in rows]} marginal={[r['marginal'] for r in rows]}")

    # --- substrate arms (3 op-points x seeds; ridge + EP) ---
    train_ctx = make_contexts(N_TRAIN_CTX_VERDICT, seed=TASK_TRAIN_SEED)
    ho_ctx = make_contexts(N_HO_CTX_VERDICT, seed=TASK_HO_SEED)
    per_seed_arms = {}
    for sd in SEEDS_VERDICT:
        per_seed_arms[sd] = {}
        for name, K in OP_POINTS:
            r = eval_substrate_arm(sd, K, L, n_settle, train_ctx, ho_ctx,
                                   ep_epochs=EP_EPOCHS_VERDICT, do_ep=True)
            per_seed_arms[sd][name] = r
            print(f"  [substrate] seed{sd} {name:11s}: EP acc={r['acc_ep']:.3f} "
                  f"ridge acc={r['acc_ridge']:.3f}  accd_ep={r['accd_ep']}")
    results["per_seed"] = per_seed_arms

    # --- comparators ---
    attn = attention_baseline(ho_ctx)
    mem = memory_only_control(train_ctx, ho_ctx, seed=90001)
    results["attention"] = attn
    results["memory_only"] = mem
    print(f"  [attention]   acc={attn['acc']:.3f}")
    print(f"  [memory-only] ESN+ridge={mem['acc_esn_ridge']:.3f} EWMA={mem['acc_ewma_ridge_best']:.3f}")

    # --- adjudicate ---
    verdict = adjudicate_routing(per_seed_arms, attn, mem)
    results["VERDICT"] = verdict
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 90)
    print("FROZEN VERDICT  —  ROUTING:", verdict["ROUTING_VERDICT"])
    print(f"  acc: crit(EP)={verdict['acc_critical_ep']:.3f} ord={verdict['acc_ordered_ep']:.3f} "
          f"dis={verdict['acc_disordered_ep']:.3f} | attn={verdict['acc_attention']:.3f} "
          f"mem={verdict['acc_memory_only']:.3f} chance={CHANCE:.3f} | "
          f"range_decay={verdict['range_decay_at_crit']:.3f}")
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
