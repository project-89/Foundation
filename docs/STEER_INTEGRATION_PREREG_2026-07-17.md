# STEER-INTEGRATION PREREG — can content-addressed K STEER the multi-ring substrate between basins?

**Date:** 2026-07-17 · Packet `LM-N2-STEER-INTEGRATION` (DISCLOSED DEVELOPMENT PROBE, NOT a frozen
verdict). Written before any steering statistics were computed.
Instrument (to be written): `experiments/n2_strict_minima/steer_integration.py`.
Reuses read-only: `substrate_search.py` (gen_ring / merge_instances / seed_ring / full_seed /
converge / free_hessian_eigs / decode_margins / wrapped_dist / q_candidates) and
`binding_by_relaxation.py` (site_map_for / build_scaffold / codeword / decode_band / PHI / M_VALUES).

## The two mechanisms being composed

1. **Multistable substrate** (`SUBSTRATE_MULTISTABILITY_SEARCH_2026-07-17.md`): two anchored C9(w=2)
   rings A,B on one L=22 twisted-XY torus, static uniform medium K_int. Certified decoder-distinct
   strict-minimum basins: 7 at K_int=0.3 (3/4 robust), 8 at K_int=0.9 (7/9 robust). We use the
   **K_int=0.9 cell** as the primary substrate (more basins, more robust) and report K_int=0.3 as a
   secondary check. Each basin is a fixed point of the static energy H = -Σ wmag·cos(θ_i-θ_j-δ),
   decoded to an 18-value tuple (first 9 = ring A, last 9 = ring B; values in Z_5).

2. **Content-addressed K router** (`router_test/ROUTER_TEST_2026-07-17.md`): a coupling recomputed
   from current node states, K_ij = softmax_j(β·⟨x_i,x_j⟩), routes a structured payload where a
   static (even optimized) coupling of the same topology sits at chance. Static K averages / cannot
   route the structured payload; content-addressed K delivers it.

## The operation (steering write pulse)

From an initial basin I (substrate sitting at θ*_I), STEER to a target basin T:
1. **WRITE PULSE** (n_pulse steps, transient): free sites evolve under the ORDINARY static medium
   gradient PLUS a transient content-addressed write drive toward a cue bank C that holds the
   target basin's phase pattern θ*_T. **Gating scheme (justified below):** the content-addressed
   coupling is active ONLY during the pulse; the medium is the ordinary static K_int at all other
   times. This respects `DYNK_MULTISTABILITY_2026-07-17.md`'s finding that a permanently-on Hebbian
   K *destroys* the basins (full homogenization). A brief gated write pulse cannot homogenize.
2. **RELEASE + RELAX**: drop the write drive, relax under the static medium alone (converge to a
   fixed point, grad_tol as in substrate_search).
3. **DECODE + CERTIFY**: decode the 18-tuple, certify the final state is a free-Hessian strict min
   (eigvalsh > EIG_TOL) and decoder-clean (min margin > DECODE_MARGIN_TOL) — the SAME certification
   `substrate_search.py` uses. Arrival basin = which catalog basin the final tuple matches.

### The write drive (content-addressed, router-form)

Cue bank C = θ*_T (one cue phase per free site). Free sites are partitioned by ring (A / B); each
substrate site attends ONLY over the cue nodes of its OWN ring (fixed ring-local topology, exactly
as router_test uses a fixed query↔source topology and lets K vary within it). Two drive modes:

- **CONTENT-ADDRESSED** (test arm): site i attends over its ring's cue nodes by phase similarity,
  w_ij = softmax_j(β·cos(θ_i − C_j)); attended target phase p_i = arg Σ_j w_ij e^{iC_j}; drive
  D_i = sin(p_i − θ_i). This is associative recall of the target ring pattern (the router's winning
  softmax-row form on the phase-similarity content signal).
- **STATIC-PUSH control** (same energy): identical cue bank, identical ring-local topology, but
  UNIFORM weights w_ij = 1/deg — site i is pulled toward the circular mean of its ring's cue phases,
  the same total drive magnitude, no content routing. If a dumb uniform push of matched energy
  steers equally well, content-addressing does not matter for the WRITE and we say so plainly.

Update per pulse step (free sites only, clamp sites fixed): θ ← θ − step·g_static + η·D.

### Controls

- **RANDOM-PATTERN pulse**: content-addressed drive toward a RANDOM cue (uniform random phases) of
  the same amplitude — should NOT reach the specific target basin.
- **NO-PULSE**: η=0 — should stay in the initial basin (medium alone does not move it).
- **STATIC-PUSH** (above): does content-addressing matter for the write, or does any strong push work?

## Basin catalog + non-disturbance targets

Catalog: rerun substrate_search's continuation grid (q-combos × reps) for the cell, collect all
certified (strict-min AND decoder-clean) roots, cluster by wrapped phase distance (DISTINCT_PHASE_TOL),
keep one representative θ* + 18-tuple per distinct basin. For NON-DISTURBANCE we additionally build
**single-ring-swap targets**: take basin X's θ*, replace its ring-A sub-block phases with basin Y's
ring-A phases (leaving ring B identical), relax under the static medium; if it certifies to a
distinct basin whose ring-B tuple equals X's ring-B tuple, it is a valid "ring-A-only-differs"
target for the non-disturbance test (and symmetrically for ring B).

## Pre-registered metrics + bars

- **(a) TARGET-ARRIVAL rate** over all ordered (initial-basin, target-basin) pairs among certified
  basins (arrival = final certified 18-tuple == target 18-tuple), mean over pairs × seeds:
  **>0.9 = steering works; 0.5–0.9 = partial; <0.5 = fail.**
- **(b) NON-DISTURBANCE**: on single-ring-swap targets (target differs from initial in ONE ring
  only), fraction of runs where the UNCHANGED ring's 9-tuple is preserved in the final state.
  **Bar: >0.9 preservation.**
- **(c) CONTROLS**: RANDOM-cue arrival should be ≪ content-arm arrival (near chance); NO-PULSE
  should stay (arrival-to-initial ≈ 1, arrival-to-target ≈ chance); STATIC-PUSH arrival vs
  content-arm arrival adjudicates whether content-addressing matters for the write.

Multiple seeds (≥3; per-seed initial-phase jitter + pulse RNG). Same decoder-distinctness
certification as substrate_search for ALL final states.

## Verdict logic (organ-existence-proof)

- **YES**: content-arm arrival >0.9 AND non-disturbance >0.9 AND random-cue ≪ content AND
  (no-pulse stays) — content-addressed K is a working steering organ over this substrate.
- **PARTIAL**: arrival 0.5–0.9, or arrival high but non-disturbance <0.9, or content beats static
  only modestly. Report which sub-bars pass.
- **NO**: content-arm arrival <0.5, or indistinguishable from random/no-pulse.
- If STATIC-PUSH matches content on BOTH arrival and non-disturbance: report that content-addressing
  is NOT load-bearing for the write in this substrate (honest, against the router prediction).

## Disclosed instrument ceiling

Same float `eigvalsh` strict-min certificate + Gershgorin cross-check as substrate_search — NOT an
interval-Newton / Krawczyk / exact-LDLᵀ enclosure. Development readout, never a closed proof. Arrival
is an empirical property of THIS instance + these pulse hyperparameters (n_pulse, η, β, amplitude),
not a theorem. The ring-local write topology is fixed structural knowledge (as in router_test) — the
probe tests dynamical-K routing WITHIN a fixed topology, not topology discovery.

## Frozen hyperparameters (pinned before stats)

n_pulse, η, β, A_pulse and the exact grid are pinned in the script header before the full run; a
short smoke-scale amplitude check may set η/β but is disclosed if it does. No basin-set or verdict
threshold is tuned on the arrival numbers they are graded on.
