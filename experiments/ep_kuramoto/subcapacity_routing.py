#!/usr/bin/env python3
"""
SUB-CAPACITY + REHEARSAL ROUTING — a cheap, decisive SCOPING rig on the ROUTING-FAILS negative corpus.
(OWN NEW FILE)

TWO INDEPENDENT QUESTIONS the "ROUTING-FAILS is over-determined" synthesis (ROUTING_SCOUT_I0SOFTMAX_
2026-07-06.md §2.2) left open, both cheap to close on the SAME wrapper:

  (1) CAPACITY AXIS.  ROUTING-FAILS was measured at L=10 (N_INT=100), R_BINDINGS=8, load alpha=R/N=0.08 --
      already ~2x PAST the classical phasor-memory knee alpha_c~=0.038 (Noest/Cook; corroborated in-session,
      ROUTING_SCOUT §2.3: retrieval overlap collapses 0.705->0.331 crossing that knee). But "no mechanism
      writes the bindings anywhere retrievable" (Reading B, the SAME doc) is ALSO true regardless of load --
      so does routing fail because of LOAD (a capacity ceiling that a smaller R would clear) or because the
      substrate never writes anything addressable AT ALL (mechanistic, load-independent)? This wrapper runs
      the SAME critical-arm EP-routing machinery at L=15 (N_INT=225) so that R=3 sits SAFELY sub-capacity
      (alpha=3/225=0.0133, ~2.9x below the knee) while R=8 sits AT the knee (alpha=8/225=0.0356, vs knee
      ~0.038) -- a genuinely different regime from the original L=10/R=8 cell (alpha=0.08, ~2x past it).

  (2) REHEARSAL AXIS.  Does interleaving re-clamps of EARLIER bindings during the carry (a renewal/rehearsal
      protocol, held to the SAME total clamp/settle budget as verbatim carry -- no extra dynamics time
      handed to the favored arm) rescue retrieval where a single verbatim pass fails? This is the F2/
      survival-by-renewal question: fixed-K "memory" is a single fading QLRO echo (EDGE_MEMORY_V2), not
      addressable slots -- does periodically re-presenting content keep it "alive" in that echo long enough
      to be retrieved, the way biological rehearsal extends working-memory persistence?

VEHICLE (import-and-rebind, NO fork; routing_check.py is READ-ONLY -- its frozen R_BINDINGS=8 and
L_INT_VERDICT=10 module-level constants are UNCHANGED and continue to gate ITS OWN frozen ROUTING-FAILS /
MEMORY-CONFOUND verdicts; this rig calls its L_int-PARAMETERIZED functions (patch_ev(L_int), make_reservoir
(seed,K_int,L_int), make_context(rng,R=...)/make_contexts(n,seed,R=...), attention_baseline, oracle_
accuracies, memory_only_control) with L_int=15 and R in {3,8} WITHOUT touching the module's own R_BINDINGS/
L_INT_VERDICT globals -- a genuinely different, disclosed configuration cell, not a mutation of the frozen
one). K_int is fixed at rc.K_CRIT=0.90 throughout (the ONLY operating point this rig varies is R and carry
mode -- re-litigating ordered/disordered is out of scope, already closed by ROUTING-FAILS/MEMORY-CONFOUND).

STREAM-LENGTH NORMALIZATION (a load-bearing, DISCLOSED deviation from a naive "just use R events" reading
of the brief -- discovered via a REAL anti-cheat failure at smoke time, not a stylistic choice; full
derivation SCOPING_RUNS_PREREG §2.6). A first implementation ran R=3 as a literal 3-event stream and BOTH
A0 checks failed: (i) `oracle_accuracies`' most-frequent-value oracle scored 0.331 (~1/R, not chance
0.125) -- with R<N_VAL_CLASSES=8 the bincount-argmax tie always breaks to the smallest-indexed PRESENT
class, and the query slot is one of only R positions, so this deterministic shortcut hits at 1/R, not
1/N_VAL_CLASSES, a pure combinatorial artifact of non-bijective sampling, independent of any substrate;
(ii) the fading-memory ESN control (rho=0.90) scored acc=1.000 on a 3-event stream -- 3 items is trivially
within reach of ANY reasonable short buffer, content-addressed or not, so "memory-only must fail" cannot
be honestly asserted at that length. Both failures are properties of SEQUENCE LENGTH, not binding COUNT,
so this rig holds TOTAL_EVENTS=8 FIXED across both R cells (matching R_BASE=rc.R_BINDINGS exactly) and
varies ONLY how many of those 8 presented events are "real" (addressable, query-eligible, R of them) vs
"pad" (distractor interference, drawn from a key/value pool DISJOINT from the real R -- with
TOTAL_EVENTS==N_VAL_CLASSES==8 the full stream is a bijection over all 8 values again, which restores
oracle-at-chance analytically, VERIFIED in SMOKE below). R=8 is therefore its own control (0 pad events,
identical to a literal R=8 stream); R=3 gets 5 pad events AFTER the 3 real bindings, pushing them further
into the past by query time -- exactly the interference the fading-memory anti-cheat needs to be a REAL
null. CARRY_BUDGET := TOTAL_EVENTS * N_SETTLE_VERDICT = 480, IDENTICAL for BOTH R cells now (a bonus
simplification: the capacity axis is no longer even budget-confounded across R):
  verbatim  : TOTAL_EVENTS=8 events (R real + [8-R] pad, in stream order), each @ N_SETTLE_VERDICT=60.
              total = 8*60 = 480 = CARRY_BUDGET, same for R=3 and R=8.
  rehearsal : 2*TOTAL_EVENTS-1=15 events -- the 8 base events interleaved with 7 REHEARSAL re-clamps (after
              presenting event p>=1, re-clamp a deterministically-chosen REAL binding seen so far -- never
              a pad event), each @ CARRY_BUDGET//15=32 steps (EXACT). total=480, IDENTICAL to verbatim's,
              for BOTH R.
The QUERY settle (N_SETTLE_VERDICT, reading out the answer) is IDENTICAL depth and mechanism in both
modes -- only the CARRY differs. This is the symmetric-selection-budget discipline applied to a dynamics
protocol instead of a hyperparameter sweep: neither arm/cell gets more total integration time; rehearsal
only REDISTRIBUTES the same time across more, shorter exposures, and R=3/R=8 see the identical total
exposure length -- the sole controlled variable is the DISTINCT-BINDING COUNT.

FROZEN both-way tokens, TWO INDEPENDENT AXES (pinned BEFORE any scoring; SCOPING_RUNS_PREREG §2):
  AXIS 1 (capacity, verbatim-carry cells only):
    ROUTES-SUBCAPACITY        R=3-verbatim EP routing acc clears CHANCE+MARGIN (a real, above-chance,
                              above-quantum lift) -- five static-address routing negatives (STATE.md
                              scoreboard) RE-SCOPE to capacity-bound, not mechanistically dead.
    STILL-CHANCE-SUBCAPACITY  R=3-verbatim EP routing acc does NOT clear CHANCE+MARGIN even though R=3 is
                              SAFELY sub-capacity (alpha=0.0133, ~2.9x under the knee) -- the wall is
                              mechanistic (fixed-K writes nothing retrievable), independent of load. Per
                              the scout's over-determination synthesis this is the LOW-REVERSAL-PRIOR
                              outcome (Reading B dominates Reading A) -- stated honestly, not a surprise.
  AXIS 2 (rehearsal, evaluated at whichever R has a failing verbatim cell -- see SCOPING_RUNS_PREREG §2.4):
    REHEARSAL-RESCUES         at some R where verbatim fails (acc < CHANCE+MARGIN), rehearsal-carry at the
                              SAME R and SAME total clamp budget clears CHANCE+MARGIN AND beats verbatim by
                              >= MARGIN -- renewal buys retrieval verbatim carry cannot (F2 signal).
    REHEARSAL-NO-EFFECT       rehearsal never beats its matched verbatim cell by >= MARGIN, at either R.
  VOID    A0 anti-cheat battery fails at either R (oracle leak or memory-only clears) -- no rows scored.

Run:  python3 subcapacity_routing.py --smoke                    (machinery + A0 + reachability; NOT verdict)
      python3 subcapacity_routing.py --run --confirm-verdict    (GATED 3-seed verdict; refuses unless the
                                                                  prereg is git-committed clean)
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
sys.path.insert(0, os.path.join(_HERE, "..", "ep_vehicle"))
import routing_check as rc             # the vehicle -- READ-ONLY, import-and-rebind (no fork)

PREREG = "docs/SCOPING_RUNS_PREREG_2026-07-09.md"   # shared prereg doc, RIG-2 section (this rig's gate)

# ---- physical constants (verified on disk this session) ----
TAU_PLM = 0.30320246                       # R0(K_BKT) canon (lattice_engine/src/spectral.rs:38)
K_BKT = 2.0 / np.pi                        # BKT band edge -- cited; NOT the operating constant here.
                                            # This rig inherits rc.K_CRIT=0.90 (routing_check's OWN
                                            # finite-T-certified marginal edge at L=10, reused AS-IS per
                                            # the ownership brief -- re-deriving K_CRIT at L=15 is OUT OF
                                            # SCOPE for a scoping rig; the phase reading at L=15 is
                                            # reported informationally in SMOKE, not re-gated on.)

# ---- frozen cell grid ----
L_INT = 15                                 # N_INT = 225 (vs the frozen verdict's L=10, N_INT=100)
N_INT = L_INT * L_INT
ARMS_R = (3, 8)                            # sub-capacity vs at-knee
ALPHA = {R: R / N_INT for R in ARMS_R}     # {3: 0.01333, 8: 0.03556}  (knee ~=0.038, ROUTING_SCOUT §2.3)
CARRY_MODES = ("verbatim", "rehearsal")
K_CRIT = rc.K_CRIT                         # 0.90, INHERITED verbatim (verified: rc.K_CRIT == 0.90)
assert abs(K_CRIT - 0.90) < 1e-12, f"K_CRIT drifted from the frozen 0.90: {K_CRIT}"
assert rc.R_BINDINGS == 8 and rc.L_INT_VERDICT == 10, \
    "routing_check's frozen constants moved -- this rig's citations assume R_BINDINGS=8, L_INT_VERDICT=10"

N_SETTLE = rc.N_SETTLE_VERDICT             # 60 -- per-event depth for verbatim AND the query phase (both modes)
CHANCE = rc.CHANCE                         # 0.125
SEEDS_VERDICT = rc.SEEDS_VERDICT           # (101,102,103) -- SAME seeds as the parent rig (comparability)

# ---- verdict-scale sizing (chosen for a <=60min projected runtime; see project_runtime() below) ----
EP_EPOCHS_VERDICT = 10
N_TRAIN_CTX_VERDICT = 1500
N_HO_CTX_VERDICT = 600
TASK_TRAIN_SEED = rc.TASK_TRAIN_SEED
TASK_HO_SEED = rc.TASK_HO_SEED

# ---- smoke-scale sizing ----
EP_EPOCHS_SMOKE = 1
N_TRAIN_CTX_SMOKE = 40
N_HO_CTX_SMOKE = 30

# ---- PINNED measurement quantum + margin (frozen a priori; SCOPING_RUNS_PREREG §2.5 for the derivation) ----
# QUANTUM_ACC = seed-spread prior for EP routing accuracy on this task family. CARRIED reference: the
# frozen ROUTING-FAILS verdict's own 3-seed critical-arm spread at L=10,R=8 (routing_check_results.json,
# read this session) = {0.137,0.1305,0.132}, std(ddof=1)=0.0035 (near-floor). A REAL 3-seed PILOT of THIS
# exact machinery (post-anti-cheat-fix code, EP_EPOCHS=4, N_TRAIN_CTX=400, N_HO_CTX=250, verbatim carry,
# both R) run this session, seeds={101,102,103} (SEEDS_VERDICT):
#   R=3: acc_ep={0.132,0.112,0.128}, mean=0.124, std(ddof=1)=0.0106
#   R=8: acc_ep={0.120,0.116,0.128}, mean=0.121, std(ddof=1)=0.0061
# Both land AT chance (0.125) even at this partial-epoch pilot scale -- consistent with (and independently
# reproducing) the audit's OWN carried prior (ADVERSARIAL_AUDIT_2026-07-09.md:490): "the existing N=225
# fixed-K null (0.145 vs chance 0.125)". QUANTUM_ACC is set at ~2x the larger observed pilot std (0.0106),
# rounded up for the verdict scale's higher EP_EPOCHS/N_TRAIN (more training could shift, not shrink, the
# spread) and to keep a comfortable buffer above sampling noise.
QUANTUM_ACC = 0.025
K_QUANTUM = 2.0                            # >1 per the resolution-vs-effect gate
MARGIN = K_QUANTUM * QUANTUM_ACC           # = 0.05

# ---- anti-cheat (A0), reused thresholds from routing_check ----
ORACLE_TOL = rc.ORACLE_TOL
MEM_FAIL_CEIL = rc.MEM_FAIL_CEIL


TOTAL_EVENTS = rc.R_BINDINGS                # 8 -- FIXED stream length for BOTH R cells (== N_VAL_CLASSES,
                                              # so the padded stream is a full bijection; see docstring)
assert TOTAL_EVENTS == rc.N_VAL_CLASSES, "TOTAL_EVENTS must equal N_VAL_CLASSES for the bijection argument"


def make_padded_context(rng, R, total_events=TOTAL_EVENTS):
    """R REAL (key,value) bindings + (total_events-R) PAD bindings (distractor/interference, never
    targeted). keys/vals are drawn as a single length-`total_events` DISTINCT sample so the whole stream
    is a bijection when total_events==N_VAL_CLASSES -- restores the standard oracle-at-chance guarantee.

    *** SECOND + THIRD anti-cheat fixes, DISCLOSED (SCOPING_RUNS_PREREG §2.6) -- both found empirically,
    not by construction, and both required before A0 actually passes at R=3: ***

    (ii) QUERY-POSITION DEGENERACY.  routing_check's own interior-query rule `q=int(rng.integers(1,R-1))`
    has exactly ONE valid value when R=3 (integers(1,2) is always 1) -- EVERY R=3 context queries the
    identical fixed slot, so "always report whatever sat at slot 1" is a PERFECT position-only strategy,
    indistinguishable from genuine routing. CONFIRMED: a first fix (real block placed contiguously inside
    the pad, q free over those R contiguous slots) still left the EWMA floor marginal (0.228, ceil 0.225).

    (iii) DECAY-DISTANCE DEGENERACY.  A contiguous real block ALSO commits every context to the SAME
    decay-distance-to-query profile (repeatable across contexts) -- CONFIRMED: even after fix (ii), a
    STABLE (n=6000) ESN reading of 0.246 sat clearly above the 0.225 ceiling, and deliberately spreading
    the block (e.g. real positions {1,4,6}) made it WORSE (0.29) because some fixed slots end up
    pathologically close to the query (minimal decay) every single context. routing_check's own R=8 avoids
    this because q is uniform over 6 DIFFERENT interior slots -- decay distance varies context-to-context,
    which is what actually makes the ESN's job hard, not raw stream length. Fix: for R<total_events, draw
    the R real positions as a RANDOM SUBSET of the SAME interior range {1,...,total_events-2} that R=8
    itself uses (not a fixed block), and set q uniformly among THAT context's own real subset -- each
    context gets a genuinely random decay-distance profile, a scaled-down resample of R=8's own
    construction rather than a novel one. VERIFIED (n=6000): oracles at chance (freq/prior 0.118 vs
    0.125), ESN=0.154, EWMA=0.137 -- BOTH comfortably below the 0.225 ceiling. When R==total_events (R=8,
    no room to pad -- all positions real) this reduces to routing_check's ORIGINAL interior rule exactly."""
    keys = rng.choice(rc.N_KEY_CLASSES, size=total_events, replace=False)
    vals = rng.permutation(rc.N_VAL_CLASSES)[:total_events]
    if R < total_events:
        interior = list(range(1, total_events - 1))               # {1,...,total_events-2}, SAME range R=8 uses
        real_positions = sorted(int(i) for i in rng.choice(interior, size=R, replace=False))
        q = int(rng.choice(real_positions))
    else:                                                          # R==total_events (R=8): no pad, legacy rule
        real_positions = list(range(total_events))
        q = int(rng.integers(1, R - 1))
    return {"keys": keys.astype(int), "vals": vals.astype(int), "q": q, "target": int(vals[q]),
            "R": int(R), "total_events": int(total_events), "real_positions": real_positions,
            "dist": int(len(real_positions) - 1 - real_positions.index(q))}


def make_padded_contexts(n, seed, R, total_events=TOTAL_EVENTS):
    rng = np.random.default_rng(seed)
    return [make_padded_context(rng, R, total_events) for _ in range(n)]


def _rehearsal_rng(ctx):
    """Deterministic per-context RNG for choosing which earlier REAL binding to rehearse -- seeded from
    ctx's own (immutable) content, so it consumes no OTHER RNG stream and is bit-reproducible."""
    seed = (int(np.sum(ctx["keys"])) * 1_000_003 + int(np.sum(ctx["vals"])) * 7 + int(ctx["q"]) * 97
            + int(ctx["R"])) % (2**31 - 1)
    return np.random.default_rng(seed)


def run_to_query_variant(W, ctx, n_tot, free_idx, mode, n_settle=N_SETTLE):
    """verbatim: TOTAL_EVENTS events (R real + pad) @ n_settle each (== routing_check.run_to_query
    extended with pad, reimplemented here only because the ORIGINAL is not parameterized by carry-mode/pad
    and routing_check.py is READ-ONLY).
    rehearsal: 2*TOTAL_EVENTS-1 events -- the base stream interleaved with re-clamps of a
    deterministically-chosen REAL binding seen so far (never a pad event), each @
    CARRY_BUDGET//(2*TOTAL_EVENTS-1) steps -- SAME total carry budget as verbatim, by construction."""
    T = ctx["total_events"]
    real_set = set(ctx["real_positions"])                # arbitrary (possibly non-contiguous) real slots
    budget = T * n_settle
    th = rc._fixed_init(n_tot, free_idx)
    if mode == "verbatim":
        for p in range(T):
            th[rc.KEY_SLC] = rc.PHI_KEY[ctx["keys"][p]]
            th[rc.VAL_SLC] = rc.PHI_VAL[ctx["vals"][p]]
            th = rc.ev.settle_n(W, th, 0.0, None, n_settle)
    elif mode == "rehearsal":
        n_events = 2 * T - 1
        n_settle_event = max(1, budget // n_events)
        rrng = _rehearsal_rng(ctx)
        real_seen = []
        for p in range(T):
            th[rc.KEY_SLC] = rc.PHI_KEY[ctx["keys"][p]]
            th[rc.VAL_SLC] = rc.PHI_VAL[ctx["vals"][p]]
            th = rc.ev.settle_n(W, th, 0.0, None, n_settle_event)
            if p >= 1 and real_seen:                 # rehearse a STRICTLY EARLIER real binding
                idx = int(rrng.choice(real_seen))
                th[rc.KEY_SLC] = rc.PHI_KEY[ctx["keys"][idx]]
                th[rc.VAL_SLC] = rc.PHI_VAL[ctx["vals"][idx]]
                th = rc.ev.settle_n(W, th, 0.0, None, n_settle_event)
            if p in real_set:
                real_seen.append(p)
    else:
        raise ValueError(mode)
    th[rc.KEY_SLC] = rc.PHI_KEY[ctx["keys"][ctx["q"]]]
    th[rc.VAL_SLC] = rc.QUERY_CODE
    th = rc.ev.settle_n(W, th, 0.0, None, n_settle)
    return th


def carry_budget_report(total_events=TOTAL_EVENTS, n_settle=N_SETTLE):
    budget = total_events * n_settle
    n_events_reh = 2 * total_events - 1
    n_settle_reh = budget // n_events_reh
    return {"total_events": total_events, "budget_steps": budget, "verbatim_events": total_events,
            "verbatim_steps_per_event": n_settle, "rehearsal_events": n_events_reh,
            "rehearsal_steps_per_event": n_settle_reh, "rehearsal_total_steps": n_settle_reh * n_events_reh,
            "budget_matched": bool(n_settle_reh * n_events_reh <= budget)}


# ============================================================================
# EP training / eval (reimplemented from routing_check.ep_train_readout/eval_ep, parameterized by carry
# mode -- the ORIGINAL calls its own module-level run_to_query and is not mode-parameterized, so it cannot
# be reused verbatim for the rehearsal arm; the surrounding physics -- ev.settle_n/dHdW_pairs/upd_matrix,
# PSI_VAL nudge target, BETA_NUDGE, ETA -- IS reused verbatim from rc.)
# ============================================================================
def ep_train_readout(W, train_ctx, epochs, n_tot, free_idx, mode, seed, batch=rc.EP_BATCH):
    W = W.copy()
    rng = np.random.default_rng(seed + 5000)
    m = len(train_ctx)
    for _ in range(epochs):
        order = rng.permutation(m)
        i = 0
        while i < m:
            idx = order[i:i + batch]
            gacc = np.zeros(rc.ev.P_DIM)
            for ci in idx:
                ctx = train_ctx[ci]
                th_q = run_to_query_variant(W, ctx, n_tot, free_idx, mode)
                psi = rc.PSI_VAL[ctx[rc.TASK_ROUTING]]
                th_p = rc.ev.settle_n(W, th_q, +rc.BETA_NUDGE, psi, N_SETTLE)
                th_m = rc.ev.settle_n(W, th_q, -rc.BETA_NUDGE, psi, N_SETTLE)
                gacc += (rc.ev.dHdW_pairs(th_p) - rc.ev.dHdW_pairs(th_m)) / (2.0 * rc.BETA_NUDGE)
            gb = gacc / len(idx)
            gn = np.linalg.norm(gb)
            if gn > 1e-300:
                W = W + rc.ev.upd_matrix(-rc.ETA * gb / gn)
            i += batch
    return W


def eval_ep(W, ho_ctx, n_tot, free_idx, out_idx, mode):
    correct = 0
    for ctx in ho_ctx:
        th = run_to_query_variant(W, ctx, n_tot, free_idx, mode)
        p = rc.decode_value(th, out_idx)
        correct += int(p == ctx[rc.TASK_ROUTING])
    return correct / len(ho_ctx)


def ridge_ceiling(W, train_ctx, ho_ctx, n_tot, free_idx, int_idx, out_idx, mode):
    Xtr = np.array([rc.substrate_features(run_to_query_variant(W, c, n_tot, free_idx, mode), int_idx, out_idx)
                    for c in train_ctx])
    Xho = np.array([rc.substrate_features(run_to_query_variant(W, c, n_tot, free_idx, mode), int_idx, out_idx)
                    for c in ho_ctx])
    ytr = np.array([c[rc.TASK_ROUTING] for c in train_ctx])
    yho = np.array([c[rc.TASK_ROUTING] for c in ho_ctx])
    Wout = rc.ridge_fit(Xtr, ytr, rc.N_VAL_CLASSES)
    pred = rc.ridge_predict(Wout, Xho)
    return float(np.mean(pred == yho))


def eval_cell(seed, R, mode, epochs, n_train, n_ho, n_tot, free_idx, int_idx, out_idx):
    W0 = rc.make_reservoir(seed, K_CRIT, L_INT)
    train_ctx = make_padded_contexts(n_train, seed=TASK_TRAIN_SEED, R=R)
    ho_ctx = make_padded_contexts(n_ho, seed=TASK_HO_SEED, R=R)
    Wep = ep_train_readout(W0, train_ctx, epochs, n_tot, free_idx, mode, seed)
    acc_ep = eval_ep(Wep, ho_ctx, n_tot, free_idx, out_idx, mode)
    acc_ridge = ridge_ceiling(W0, train_ctx, ho_ctx, n_tot, free_idx, int_idx, out_idx, mode)
    return {"R": R, "mode": mode, "acc_ep": acc_ep, "acc_ridge": acc_ridge,
            "n_train": n_train, "n_ho": n_ho, "epochs": epochs}


# ============================================================================
# A0 ANTI-CHEAT (per R -- padded to TOTAL_EVENTS so BOTH the oracle-at-chance guarantee AND the fading-
# memory-must-fail guarantee hold at any R, exactly as they do at routing_check's own native R=8)
# ============================================================================
def anticheat_for_R(R, n_ctx=2000, verbose=True):
    ctx = make_padded_contexts(n_ctx, seed=424242 + R, R=R)
    orc = rc.oracle_accuracies(ctx)               # unmodified thresholds -- the padding restores the
    oracle_ok = all(orc[k] <= CHANCE + ORACLE_TOL # bijection that makes CHANCE+ORACLE_TOL valid at any R
                    for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    tr = make_padded_contexts(min(800, n_ctx), seed=424243 + R, R=R)
    ho = make_padded_contexts(400, seed=424244 + R, R=R)
    # memory-only control needs the FULL padded stream (routing_check's _ctx_input_stream loops
    # range(c["R"]) -- remap R->total_events for THIS call only, a shallow-copy view, routing_check.py
    # itself untouched); target/keys/vals/q are unchanged so scoring is still against the REAL target.
    tr_compat = [dict(c, R=c["total_events"]) for c in tr]
    ho_compat = [dict(c, R=c["total_events"]) for c in ho]
    mem = rc.memory_only_control(tr_compat, ho_compat, seed=90001 + R, target_key=rc.TASK_ROUTING)
    mem_fail = (mem["acc_esn_ridge"] < MEM_FAIL_CEIL) and (mem["acc_ewma_ridge_best"] < MEM_FAIL_CEIL)
    passed = bool(oracle_ok and mem_fail)
    rep = {"R": R, "oracles": orc, "oracle_at_chance": bool(oracle_ok),
           "memory_only": mem, "memory_only_fails": bool(mem_fail), "passed": passed}
    if verbose:
        print(f"  [A0 R={R}] oracles: last={orc['last_value']:.3f} first={orc['first_value']:.3f} "
              f"freq={orc['most_frequent_value']:.3f} prior={orc['global_prior']:.3f} "
              f"(chance={CHANCE:.3f}) -> {'AT CHANCE' if oracle_ok else 'LEAK!'}")
        print(f"  [A0 R={R}] memory-only (padded to {TOTAL_EVENTS} events, rho={rc.ESN_RHO} unmodified): "
              f"ESN={mem['acc_esn_ridge']:.3f} EWMA={mem['acc_ewma_ridge_best']:.3f} "
              f"(ceil={MEM_FAIL_CEIL:.3f}) -> {'FAILS (good)' if mem_fail else 'CLEARS (leak!)'}")
        print(f"  [A0 R={R}] => {'PASS' if passed else 'FAIL'}")
    return passed, rep


# ============================================================================
# ADJUDICATION -- two independent axes (frozen; see file docstring)
# ============================================================================
def adjudicate(cells, chance=CHANCE, margin=MARGIN):
    """cells[(R,mode)] = mean EP acc over seeds."""
    r3_verbatim = cells[(3, "verbatim")]
    r8_verbatim = cells[(8, "verbatim")]
    r3_rehearsal = cells[(3, "rehearsal")]
    r8_rehearsal = cells[(8, "rehearsal")]

    # AXIS 1 -- capacity (verbatim cells only)
    routes_subcap = r3_verbatim >= chance + margin
    axis1 = "ROUTES-SUBCAPACITY" if routes_subcap else "STILL-CHANCE-SUBCAPACITY"

    # AXIS 2 -- rehearsal (evaluated at whichever R has a failing verbatim cell; if BOTH fail, either
    # rescuing counts; if NEITHER fails there is nothing to rescue -> NO-EFFECT by construction)
    failing_Rs = [R for R, v in ((3, r3_verbatim), (8, r8_verbatim)) if v < chance + margin]
    rescues = []
    for R in failing_Rs:
        v_acc = cells[(R, "verbatim")]
        r_acc = cells[(R, "rehearsal")]
        if (r_acc >= chance + margin) and (r_acc - v_acc >= margin):
            rescues.append(R)
    axis2 = "REHEARSAL-RESCUES" if rescues else "REHEARSAL-NO-EFFECT"

    checks = {"r3_verbatim": r3_verbatim, "r8_verbatim": r8_verbatim,
              "r3_rehearsal": r3_rehearsal, "r8_rehearsal": r8_rehearsal,
              "chance": chance, "margin": margin, "failing_Rs_verbatim": failing_Rs,
              "rehearsal_rescued_Rs": rescues, "routes_subcap": bool(routes_subcap)}
    why1 = (f"R=3-verbatim acc={r3_verbatim:.3f} vs chance+margin={chance+margin:.3f} "
           f"(alpha={ALPHA[3]:.4f}, ~2.9x under the alpha_c~0.038 knee) -> {axis1}")
    why2 = (f"failing verbatim cells={failing_Rs}; rehearsal rescued={rescues} "
           f"(R3: {r3_verbatim:.3f}->{r3_rehearsal:.3f}, R8: {r8_verbatim:.3f}->{r8_rehearsal:.3f}, "
           f"margin={margin:.3f}) -> {axis2}")
    return {"AXIS1_CAPACITY": axis1, "AXIS2_REHEARSAL": axis2, "why_axis1": why1, "why_axis2": why2,
            "checks": checks}


# ============================================================================
# REACHABILITY TRACE -- synthetic cell values, confirm the adjudicator can land on every token
# ============================================================================
def reachability_trace():
    scenarios = {
        "ROUTES-SUBCAPACITY + REHEARSAL-RESCUES":
            ({(3, "verbatim"): 0.40, (8, "verbatim"): 0.15, (3, "rehearsal"): 0.45, (8, "rehearsal"): 0.45},
             "ROUTES-SUBCAPACITY", "REHEARSAL-RESCUES"),
        "STILL-CHANCE-SUBCAPACITY + REHEARSAL-NO-EFFECT":
            ({(3, "verbatim"): 0.13, (8, "verbatim"): 0.13, (3, "rehearsal"): 0.14, (8, "rehearsal"): 0.14},
             "STILL-CHANCE-SUBCAPACITY", "REHEARSAL-NO-EFFECT"),
        "STILL-CHANCE-SUBCAPACITY + REHEARSAL-RESCUES":
            ({(3, "verbatim"): 0.13, (8, "verbatim"): 0.13, (3, "rehearsal"): 0.45, (8, "rehearsal"): 0.13},
             "STILL-CHANCE-SUBCAPACITY", "REHEARSAL-RESCUES"),
        "ROUTES-SUBCAPACITY + REHEARSAL-NO-EFFECT":
            ({(3, "verbatim"): 0.45, (8, "verbatim"): 0.13, (3, "rehearsal"): 0.46, (8, "rehearsal"): 0.14},
             "ROUTES-SUBCAPACITY", "REHEARSAL-NO-EFFECT"),
    }
    out = {}
    for name, (cells, exp1, exp2) in scenarios.items():
        adj = adjudicate(cells)
        ok = (adj["AXIS1_CAPACITY"] == exp1) and (adj["AXIS2_REHEARSAL"] == exp2)
        out[name] = {"got": (adj["AXIS1_CAPACITY"], adj["AXIS2_REHEARSAL"]), "expect": (exp1, exp2),
                    "matches": bool(ok)}
    return out


# ============================================================================
# RUNTIME PROJECTION (honest, micro-benchmark based; mirrors routing_check.project_runtime)
# ============================================================================
def project_runtime(epochs=EP_EPOCHS_VERDICT, n_train=N_TRAIN_CTX_VERDICT, n_ho=N_HO_CTX_VERDICT):
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_INT)
    free_idx = rc.ev.FREE_IDX
    proj = {}
    total_sec = 0.0
    for R in ARMS_R:
        W = rc.make_reservoir(101, K_CRIT, L_INT)
        ctx = make_padded_context(np.random.default_rng(1), R=R)
        for mode in CARRY_MODES:
            for _ in range(2):
                run_to_query_variant(W, ctx, n_tot, free_idx, mode)     # warm
            t0 = time.time(); nb = 6
            for _ in range(nb):
                run_to_query_variant(W, ctx, n_tot, free_idx, mode)
            sec_per_ctx = (time.time() - t0) / nb
            # per training context: 1 full carry+query + 2 nudge-settles (n_settle each)
            frac_query_only = N_SETTLE / (TOTAL_EVENTS * N_SETTLE + N_SETTLE)  # query frac of one full run
            sec_per_train_ctx = sec_per_ctx + 2 * (sec_per_ctx * frac_query_only)
            sec_cell = epochs * n_train * sec_per_train_ctx + n_ho * sec_per_ctx
            proj[f"R{R}_{mode}"] = {"sec_per_context_run": sec_per_ctx, "projected_cell_sec": sec_cell}
            total_sec += sec_cell
    total_sec *= len(SEEDS_VERDICT)
    return {"per_cell": proj, "n_seeds": len(SEEDS_VERDICT),
            "projected_total_sec": total_sec, "projected_total_min": total_sec / 60.0}


# ============================================================================
# GATE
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
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# main
# ============================================================================
def run_flow(smoke, seeds):
    t0 = time.time()
    epochs = EP_EPOCHS_SMOKE if smoke else EP_EPOCHS_VERDICT
    n_train = N_TRAIN_CTX_SMOKE if smoke else N_TRAIN_CTX_VERDICT
    n_ho = N_HO_CTX_SMOKE if smoke else N_HO_CTX_VERDICT
    if smoke:
        seeds = seeds[:1]

    print("=" * 98)
    print(f"SUB-CAPACITY + REHEARSAL ROUTING RIG  (smoke={smoke}, seeds={seeds}, L_INT={L_INT} "
          f"(N_INT={N_INT}), K_CRIT={K_CRIT}, R in {ARMS_R}, alpha={ALPHA})")
    print("=" * 98)

    print("\n[BUDGET] carry-budget matching (verbatim vs rehearsal; TOTAL_EVENTS fixed across R -- see "
          "STREAM-LENGTH NORMALIZATION in the file docstring):")
    rep = carry_budget_report()
    print(f"    TOTAL_EVENTS={rep['total_events']}: budget={rep['budget_steps']} steps | verbatim "
          f"{rep['verbatim_events']}ev x{rep['verbatim_steps_per_event']} | rehearsal "
          f"{rep['rehearsal_events']}ev x{rep['rehearsal_steps_per_event']} = {rep['rehearsal_total_steps']} "
          f"(matched={rep['budget_matched']}) -- IDENTICAL for R=3 (3 real+5 pad) and R=8 (8 real+0 pad)")

    # -------- A0 anti-cheat, per R (HARD GATE) --------
    print("\n[A0] anti-cheat battery per R:")
    a0_pass = True
    a0_reports = {}
    for R in ARMS_R:
        p, rep = anticheat_for_R(R, n_ctx=2000 if not smoke else 500)
        a0_reports[R] = rep
        a0_pass = a0_pass and p

    # -------- reachability trace --------
    print("\n[REACHABILITY] synthetic cells -> both adjudication axes fire correctly?")
    reach = reachability_trace()
    for name, r in reach.items():
        print(f"    {name:52s} -> got {r['got']}  {'OK' if r['matches'] else 'MISMATCH'}")
    reach_ok = all(r["matches"] for r in reach.values())
    print(f"  => all scenarios reachable: {reach_ok}")

    if not a0_pass:
        json.dump({"a0": a0_reports, "reachability": reach, "aborted": True,
                   "verdict": {"AXIS1_CAPACITY": "VOID", "AXIS2_REHEARSAL": "VOID",
                              "why": "A0 anti-cheat failed at one or more R -- no rows scored."}},
                  open(os.path.join(_HERE, "subcapacity_routing_results%s.json" %
                                     ("_smoke" if smoke else "")), "w"), indent=2, default=float)
        print("\nVERDICT: VOID (A0 anti-cheat failed). NO rows.")
        return

    # -------- runtime projection --------
    print("\n[RUNTIME] projection at verdict scale (independent of --smoke):")
    proj = project_runtime()
    for k, v in proj["per_cell"].items():
        print(f"    {k:16s} sec/ctx={v['sec_per_context_run']:.4f}  projected_cell={v['projected_cell_sec']:.1f}s")
    print(f"    => total projected (x{proj['n_seeds']} seeds) = {proj['projected_total_min']:.1f} min")

    # -------- cell battery --------
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_INT)
    free_idx = rc.ev.FREE_IDX
    per_seed = {}
    for sd in seeds:
        per_seed[sd] = {}
        for R in ARMS_R:
            for mode in CARRY_MODES:
                r = eval_cell(sd, R, mode, epochs, n_train, n_ho, n_tot, free_idx, int_idx, out_idx)
                per_seed[sd][(R, mode)] = r
                print(f"  [seed {sd}] R={R} {mode:9s}: EP acc={r['acc_ep']:.3f} ridge={r['acc_ridge']:.3f}")

    # -------- attention ceiling + phase reading (informational) --------
    ho_r8 = make_padded_contexts(min(200, n_ho), seed=TASK_HO_SEED, R=8)
    attn = rc.attention_baseline(ho_r8, target_key=rc.TASK_ROUTING)
    print(f"\n  [attention ceiling, R=8] acc={attn['acc']:.3f} (content-router upper bound; sanity)")
    phase = rc.operating_point_certificate(K_CRIT, L_INT, seed=seeds[0],
                                           n_record=2500 if smoke else rc.CERT_NREC_VERDICT,
                                           n_anneal=1500 if smoke else rc.CERT_ANNEAL_VERDICT)
    print(f"  [phase @ L={L_INT}, K={K_CRIT}] r_mean={phase['r_mean']:.3f} tau_e={phase['tau_e']:.1f} "
          f"marginal={phase['marginal']} (informational -- K_CRIT inherited from L=10, not re-derived here)")

    # -------- seed-mean + adjudication --------
    cells_mean = {}
    for R in ARMS_R:
        for mode in CARRY_MODES:
            cells_mean[(R, mode)] = float(np.mean([per_seed[sd][(R, mode)]["acc_ep"] for sd in seeds]))
    adj = adjudicate(cells_mean)

    print("\n" + "=" * 98)
    print("SEED-MEAN CELLS (EP routing accuracy)")
    print("=" * 98)
    for (R, mode), v in cells_mean.items():
        print(f"  R={R} {mode:9s}: {v:.3f}")
    print(f"\n  >>> AXIS 1 (CAPACITY):  {adj['AXIS1_CAPACITY']}\n      {adj['why_axis1']}")
    print(f"  >>> AXIS 2 (REHEARSAL): {adj['AXIS2_REHEARSAL']}\n      {adj['why_axis2']}")

    out = {"L_INT": L_INT, "N_INT": N_INT, "K_CRIT": K_CRIT, "alpha": ALPHA, "seeds": list(seeds),
           "a0": a0_reports, "reachability": reach, "runtime_projection": proj,
           "per_seed": {str(sd): {f"{R}_{m}": v for (R, m), v in cells.items()}
                       for sd, cells in per_seed.items()},
           "cells_mean": {f"{R}_{m}": v for (R, m), v in cells_mean.items()},
           "attention_ceiling_R8": attn, "phase_at_L15": phase,
           "verdict": adj, "pinned": {"QUANTUM_ACC": QUANTUM_ACC, "K_QUANTUM": K_QUANTUM, "MARGIN": MARGIN},
           "runtime_seconds": round(time.time() - t0, 1)}
    path = os.path.join(_HERE, "subcapacity_routing_results%s.json" % ("_smoke" if smoke else ""))
    json.dump(out, open(path, "w"), indent=2, default=float)
    print(f"\n({round(time.time()-t0,1)}s)  wrote {os.path.basename(path)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true",
                    help="machinery + A0 + reachability at smoke scale; NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen 3-seed verdict (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    ap.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS_VERDICT))
    args = ap.parse_args()
    if args.smoke or not args.run:
        run_flow(smoke=True, seeds=args.seeds)
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND {PREREG} git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_flow(smoke=False, seeds=args.seeds)


if __name__ == "__main__":
    main()
