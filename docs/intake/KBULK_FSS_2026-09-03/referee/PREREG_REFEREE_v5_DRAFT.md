# Referee report — PREREG_KBULK_FSS_v5_DRAFT.md (round 2, repair draft)

Referee: fresh, FATAL-capable, prereg stage. Every number recomputed (`scratchpad/opus_ref5/`). No frozen
file touched, no seed re-rolled. Round 1 preserved as `PREREG_REFEREE_v5_round1.md`.

## VERDICT: FATAL — two kills, both in how Q4 walks the r-grid; no new physics needed.

## Verified (the draft's arithmetic is honest)
An independent reimplementation of §2 over `gate8_*.json` reproduces **all 16 rows exactly** (A s1
196,999/w97/1.6053/+0.0055/−0.0018; C2′ s8 112,999/w55/1.4997/−0.0035/+0.0072), 16/16. Σdt census exact:
8,507 windows, `== 40.0` 0×, ≥ 40−1e-6 8,470, 37 below (all w = 0, min 32.210), `dt_end == 0.02` in all;
since 2000·dt_max = 40, condition (4) forces dt_max throughout — **not dt-starvable**, and a no-op at
L = 8. τ reproduces at burn-in w ≥ 30 (0.00345/0.00354/0.00565/0.00564); both static bands reproduce
(L/3 0.99346 ± 0.00319, L/4 0.99626 ± 0.00109); LT-191 facts confirmed (`:284`, `:323/:413`, `:988`,
shell defaults, grid 5.8910–5.8980). **Q4's decision is target-free end to end.**

## FATAL

1. **§4 — the Q4 grid is 100× coarser than the object that produced 5.8927, and its warm r-continuation
   cannot equilibrate at that spacing; the artifact grows with L and mimics DRIFT.** The reference swept
   Δr = 0.0005 (dense 0.0001) over 0.007 (`run_lt191_overnight_full.sh:38-45`); v5 sweeps 0.05/0.005 over
   0.50 (2.1 with extension). Each point warm-continues from the previous r (`:302`,
   `max_steps=60000, tol=5e-3`) — and `tol=5e-3` is exactly the per-bond max-norm criterion v4.1 proved
   **never fires in 600,000 steps** (READOUT §2). So every r point runs to its cap carrying 100× the
   reference's history; relaxation slows with L, so residual history — hence r*(L) and h_hyst — drifts
   with L for a numerical reason. Q4 cannot separate that from physical drift, and rule (1) turns
   inflated h_hyst into INCONCLUSIVE. The LT-105 drift being tested may be this artifact. **Fix:** a
   grid-refinement control at L = 6 (one seed, both directions, reference Δr = 0.0005 across the fine
   bracket, ≈ 1 core-h): require |r*(0.005) − r*(0.0005)| ≤ δ_r/2 and identical branch purity, else
   `Q4-GRID`; register per-point `clr_converged` (`:925`) and step count with a stop rule.

2. **§4 — coarse-grid bracket selection is unregistered.** MULTICROSS enumerates sign changes **"in the
   fine window"**, but that window is chosen from the coarse sweep and "the bracket" presupposes one.
   With ≥ 2 coarse sign changes the operator — holding 5.893 — picks: the v3 fatal ("six da₁ = 0
   crossings, 1.654 was kept") relocated one grid level up. Not hypothetical: those six span K_bulk
   1.17–1.96, and at dκ/dr = 0.239 the v5 window [4.80, 6.90] spans K_bulk ≈ 0.97–2.06 — all six.
   **Fix (one sentence):** enumerate all sign changes on the coarse *and* extension grids; > 1 ⇒
   `Q4-MULTICROSS-L{n}`; refine only when exactly one coarse bracket exists.

## MAJOR

3. **§2 — Directive #0 residual: τ was symmetrised, the tail-slope threshold was not.** |slope| ≤ 0.010
   per 100k crosses arms. On sliding 50-window tails: slope sd **0.0040 (A) vs 0.0065 (C2′)**;
   P(|slope| > 0.010) = **0.012 vs 0.119** — 10× asymmetry in a rule that excludes runs from fits and
   counts them against f(L), and that sets each arm's drift blindness (A ≈ 0.010/100k, C2′ ≈ 0.016).
   u_stop covers the stopping bias, not this. **Fix:** |slope| ≤ c_s·s_slope,arm from S0c.
4. **§2 — s_arm's burn-in is unregistered: a 1.5× lever on τ.** Over all windows s_A(10) = 0.00529; from
   w ≥ 30, 0.00345. τ sets the stop time (median 90,999 → 148,999 over c_τ ∈ [0.6,1.5]) and the stopping
   bias. S0c must register the burn-in cut, not only the seeds.
5. **§7 — the extension grid breaches every cap, and it fires precisely under DRIFT.** 38 points not 22:
   L6 3.2 (cap 3), L8 17.3 (14), L10 70.8 (50), L12 236 (60). Under the LT-105 shape r*(12) ≈ 4.95 leaves
   the coarse window, so the extension is mandatory and each stage returns `Q4-BUDGET`: the budget pays
   for the program prior and not its alternative. **Fix:** size caps on 38 points, or drop L = 12.
6. **§4 — the Q4 power table has no false-PLATEAU row.** Both DRIFT alternatives are ≥ 2 δ_r (LT-105 is a
   0.43 drift against δ_r ≤ 0.04). P(PLATEAU | drift = 0.5 δ_r, 0.8 δ_r) is unregistered, and
   δ_r = max(0.010, 2σ̂) *grows* with noise: a sloppier measurement more readily returns PLATEAU.
7. **§4/§6 — the consequence leg is ~5× weaker than its registered prior.** I locate the L/3 lower lip at
   **r = 5.8921** (min-over-L κ = 0.98994 at 5.8920, 0.99041 at 5.8930); r*_ref = 5.8927 sits **0.0006**
   above it. CONSISTENT needs the whole CI above the lip; at the table's best σ̂ = 0.002 the n = 8 t
   half-width is 0.0017 ≫ 0.0006, so P(CONSISTENT | r̄* = 5.893) ≲ 0.1, not §6's 0.5. L = 10 + 12 (72% of
   the budget) buy a near-certain EDGE. State that prior, or make the consequence a κ-interval overlap.
8. **§2/§3 — the gate watches the aggregate, the verdict is on the decomposition.** All four conditions
   watch K_bulk and n_bulk; Q2 is decided on Δ_bond and Δ_pop, which READOUT §4 shows are −19% and +17%
   terms whose *difference* is small — both can drift in compensation through a passing gate, and ~90 up
   / 90 down relabel crossings per window persist after fire. Add a Δ_bond stationarity condition, or
   register that Q2's components are ungated and report their trailing drift.

## MINOR

9. **§3 — the L = 8 verdict cell is the data the criterion was built on** (same driver, seeds 1–8,
   r = 5.893, 600k), and f(8) ≥ 0.75 is the gate that killed v4.1. Minor because firing is robust: 16/16
   across N ∈ {8,10,12,15,20}, N_c ∈ {2,3,4,5}, c_τ ∈ [0.6,1.5]. Still state the criterion's own
   selection budget (§0); prefer fresh L = 8 seeds.
10. **§1** — "Object II widened by the r-local L/3 half-range" names no quantity; §4's band already
    absorbs the L-spread, so this is unused or double-counted.
11. **§4** — dκ/dr on L/3 is **0.239**, not 0.255. The coarse window's provenance is unstated; it is
    centred on the target-derived cluster (5.885/5.893/5.905/6.0).
12. **§2/§6** — v5 is a metric swap *after* a gate fired (§0.1): say so, name this round the independent
    adjudication, and state that `KBULK-FSS-A-NOCONVERGE-L8` is not retracted.

## What survives
§2 is the right instrument, honest, and not dt-starvable. §4's separation of a target-free token from a
16/π² consequence is the draft's best feature and is intact. §8 does not overclaim. Both kills are about
how the r-grid is walked, not about what is measured.
