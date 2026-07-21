# N2 SUBSTRATE-CONFIG-SPACE SEARCH — preregistration + disclosed development readout

**Date:** 2026-07-17 · **Packet:** `LM-N2-SUBSTRATE-SEARCH` (NEW). · **Spine:**
`N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md` (the fail-closed certificate + prereg-safe
sequence) and `N2_C9_CONTINUATION_PREREG_2026-07-17.md` (the C9(w=2) continuation this search
follows on from). It emits **NO frozen feasibility token.** Same tier as the C9 continuation:
a disclosed development probe, not a verdict rig.

**STATUS AT OPEN:** the concurrent SCOUT (`SUBSTRATE_MULTISTABILITY_SCOUT_2026-07-17.md`) had not
yet landed when this prereg was written. Axes below are chosen from the C9 continuation's own
disclosed sub-findings, not from the scout. If the scout lands with ranked hypotheses before this
run is analyzed, the readout doc will note alignment/divergence explicitly.

---

## §0 THE QUESTION

Two vehicle families (chain, C9-winding) both died the same multistability death: the full N1
torus merges winding-branch seeds down to `<=2` certified decoder-distinct strict-minimum basins,
never the `>=4` the N2 steering organ needs (`STATE.md` N2 thread; `continue_c9_results.json`).
Rather than hand-pick a third candidate vehicle, this is a **systematic sweep of the substrate
config space** around the one config (C9(w=2), K_int=0.3) that came closest (2 basins), reusing
`continue_c9.py`'s exact certifier so results are directly comparable.

**Q (development):** does any tractable cell in {coupling strength, ring size, winding number,
symmetry-breaking field, independent-ring product topology} certify `>=4` decoder-distinct
strict-minimum basins, robust across seeds, at `>=1` non-trivial `K_int`? If none does, that is
itself the deliverable: the substrate family may be fundamentally low-multiplicity.

## §1 REUSED MACHINERY (identical to `continue_c9.py`, cited by line)

- Substrate: `binding_by_relaxation.py` twisted-XY torus, bond convention
  `H = -sum_e w_e cos(theta_i-theta_j-delta_e)` (:437-456); `M_VALUES=5`, `B_BAND=3`, `K_CONS=2.0`.
- Certifier: gradient descent to `||g_free||_inf < GRAD_TOL=1e-7` (budget `4e5`, step
  `0.9/Lipschitz`); strict-min iff free-Hessian `lambda_min > EIG_TOL=1e-6` (dense `eigvalsh` +
  Gershgorin cross-check, same float-not-interval ceiling disclosed below); decoder-clean iff
  `(2nd-nearest - nearest) codeword cost gap > DECODE_MARGIN_TOL=0.10`; distinctness = wrapped-phase
  L2 `< DISTINCT_PHASE_TOL=0.30 rad` clustering AND distinct decoded value tuple. A **certified
  distinct basin** = strict-min ∧ decoder-clean ∧ distinct phase cluster ∧ distinct value tuple —
  same definition as `N2_C9_CONTINUATION_PREREG_2026-07-17.md` §3, verbatim, so basin counts across
  the two documents are comparable.
- Generalization for this search only: (a) parametric ring size `N_RING` and winding `w` (the
  Lean-proven `{-1,0,1,2}` branch set is specific to `C9(w=2), M=5`; for other `(N_RING,w)` this
  script seeds a **heuristic** `M_VALUES`-wide window of consecutive integer `q` centered at 0 —
  disclosed as NOT a proven branch set, an empirical seed sweep only); (b) an explicit
  `ANCHOR_BIND` onsite symmetry-breaking term, added to gradient/Hessian exactly per
  `binding_by_relaxation.settle_offset`'s existing (currently-off, `ANCHOR_BIND=0.0`) convention;
  (c) a product-topology instance merging 2-3 independent rings onto one shared torus.

## §2 AXES (justified)

1. **`K_int` fine/weak sweep** `[0.02,0.05,0.1,0.15,0.2,0.25,0.3,0.45,0.6,0.9,1.5,3.0]` at baseline
   `C9(w=2)`. Motivated directly: the C9 continuation showed distinctness ONLY survived at the
   weakest grid point tested (`K_int=0.3`); this asks whether an even weaker window does better, or
   whether 0.3 is already the peak (roll-off on both sides).
2. **Ring size / room** `N_RING in {5,6,7,8,9,12}` at the best-known `K_int=0.3`. Tests whether
   more unconstrained band "room" per winding sector supports more surviving sectors, or whether
   merging is a property of the coupling regardless of ring length.
3. **Winding number / family** `w in {1,2,3,4}` at `N_RING=9, K_int=0.3`. Tests whether a different
   twist creates a different (possibly higher) number of curvature-positive branches, since `w=2`'s
   4-branch skeleton was itself a Lean-specific artifact of that particular residue arithmetic.
4. **Explicit symmetry-breaking field** `ANCHOR_BIND in {0.0,0.02,0.05,0.1,0.2}` at baseline
   `C9(w=2), K_int=0.3`. Tests the continuation's own diagnosis that branches "merge" (i.e. the
   degeneracy that the medium restores collapses distinctness) — an explicit onsite field that
   breaks the residual global-rotation degeneracy might preserve basins that otherwise fold
   together, at the cost of moving away from the "pure" winding mechanism.
5. **Product topology (independent winding loops)** two, then three, independent `C9(w=2)` rings
   sharing one substrate at `K_int in {0.3, 0.9}`. Tests whether basin count is a PRODUCT across
   independent sectors (2 rings x <=2 basins each -> up to 4) even though a single ring alone
   cannot reach 4. This is the most direct read on "does more independent structure help."

Each cell reuses the identical certifier; multiple seed combinations per cell (a heuristic
`M_VALUES`-wide `q`-window per ring, cartesian product across rings, capped at 30 combos per cell
for tractability) x `N_REPS=2` independent unconstrained-site reinitializations, to read
robustness. No axis or cell is a selection knob — every cell is reported, pass or fail.

## §3 SUCCESS BAR (stated before the run)

**Promising:** any cell yields `n_certified_distinct_basins >= 4`, with `>=1` `K_int` non-trivial
(not the `K_int->0` free-body limit), AND that count is **robust across the `N_REPS=2` reinit reps**
(`n_combos_certified_robust_across_reps` close to `n_combos_certified_total`).

**Doomed:** no cell reaches 4. Given the C9 continuation's own ceiling was 2, and the axes here are
perturbations/generalizations of that same failing family, a uniform `<4` ceiling across the whole
grid is itself informative: it would say the twisted-XY torus + ring-winding substrate family is
fundamentally low-multiplicity, and the N2 organ needs a genuinely different substrate primitive
(not a parameter tweak of this one).

## §4 SCOPE — WHAT THIS DOES NOT DO

No frozen feasibility token; no packet stage transition; no interval-certified enclosure; no
steering/predictability/reachability/occupancy claim; no living-K; no arm/null training sweep. Same
disclosed float-eigvalsh ceiling as `continue_c9.py` (Gershgorin cross-check reported but known to
go negative on frustrated rings, so it does not independently certify strict positivity). A
development probe only. Filled-in results: `docs/SUBSTRATE_MULTISTABILITY_SEARCH_2026-07-17.md`.
