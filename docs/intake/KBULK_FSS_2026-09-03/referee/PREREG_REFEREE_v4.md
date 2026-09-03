# Referee report — PREREG_KBULK_FSS_v4.md (with v3 + Addendum A)

Referee: fresh, FATAL-capable, prereg stage, no dynamics run. Recomputed: anchor JSON (1.5971 ± 0.0091, n_bulk 374.4 ± 2.4, 0 converged); static plateau (`geom_bigL.py` rerun, values reproduce); §0.6 connectivity (`c2prime_percolation.py`, L=8 reproduces exactly); driver `experiments/fss/kbulk_fss.py:356-376`; the v4 §7 rule applied to the §6 cases with the registered bootstrap-percentile CI (`scratchpad/rule_sim_v4.py`, `rule_sim_v4b.py`).

## VERDICT: PASS-WITH-MAJORS — not freezable as written; freezable after the pre-freeze fixes below (all text-level; no new physics, no new runs).

## v3 disposition audit
All seven §12 rows are substantive, not relabeled. Two fail in execution (issues 1–2); one disclosure was copied from the v3 report instead of recomputed under the new rule (issue 3).

## Issues

1. **MAJOR (pre-freeze) — §6(d) contradicts §7.3.** f_A(10) = 0.5 of 8 seeds is 4 converged runs; §7.1/7.3 admit a cell at ≥ 4, so the analyzer returns PASS (20/20 seeds), not INCONCLUSIVE. Fix the case, not the rule: plant f_A(10) = 3/8.

2. **MAJOR (pre-freeze) — §6(f) is not deliverable at 100%; widening convention unstated.** κ = 1.0085 is 0.0015 from the PASS edge and the widening term is 0.0012 (added as-is) or 0.0024 (×1.96 first). Simulated (f): PASS 19/20, 1/20, 14/20 under as-is / ×1.96 / linear. Fix: state the convention (recommend sqrt(h_boot² + 0.0012²), naming 0.0012 as the plateau half-range — the seven values give midrange 0.9964 ± 0.0011, mean 0.9967 ± 0.0009; say which 0.9965 is); re-plant (f) at Δ∞ = +0.0105 (κ 1.007: 20/20 under every convention, still fails a Δ-vs-0 analyzer); plant all logic cases flat in L, because with a +0.3/L² shape the a/L model is selected in ~30% of seeds and returns κ 0.9946 for planted 1.0005.

3. **MAJOR (pre-freeze) — registered power is wrong; model choice is an undisclosed 0.005–0.009 systematic.** Under the v4 rule (pin ±0.0012, not the v3 report's ±0.004), P(PASS | κ∞ = 1) ≈ 0.60–0.65, P(INC) ≈ 0.35, P(FAIL | 0.977) ≈ 0.93–0.99 (300 seeds). Q1 is a live equivalence test, not "a FAIL/INCONCLUSIVE detector"; §2/§8 must say so. Worse: at sd 0.0055 the two fixed-p models have χ²/dof 0.00 vs 0.02 on noiseless data — selection is a coin flip — while their intercepts differ by 0.0047 (truth 0.3/L²), 0.0049 (0.08/L), 0.0092 (0.15/L), about the L=8 correction itself, and the bootstrap CI does not contain it. This, not the pin, is where an assumption about the dynamics' finite-size corrections is smuggled. Fix (symmetric, one sentence in §7.3): PASS/FAIL only if both fixed-p models give the same verdict, else INCONCLUSIVE; with issue 4 this gives P(PASS | 1.000) ≈ 0.2–0.37, P(FAIL | 0.977) ≈ 0.78–0.95 (shape-dependent) — register those. Alternative: register a/L as primary a priori (the paper's own O(1/L)) and report |κ∞(i) − κ∞(ii)| as a named systematic beside the token.

4. **MAJOR (pre-freeze, one sentence) — no misfit clause (§7.2).** If Δ_pop inherits part of the geometry's commensurability, χ²/dof reaches 2–8 (simulated at 30% of the geometric oscillation) and the run-bootstrap CI is silently too narrow. Fix: scale the bootstrap half-width by sqrt(χ²/dof) when > 1. Costs ~5–10% of decisive outcomes, symmetrically.

5. **MINOR (pre-freeze, one word) — S mixes objects (§2).** "Instantaneous at 100k" is the K_arr snapshot `kbulk_at_100k`; the anchor, the Addendum's cold 1.5847 and the 0.015 threshold are the reference's partial-window return, already recorded as `kbulk_at_100k_legacy_return` (`kbulk_fss.py:360-364`). Define S on that field (paired by run), report the snapshot alongside. Likely moot numerically (identity JSON: the two agree to 16 digits at L=8), but the definition must name the reference object.

6. **MINOR — state:** whether f_A(12) for the L=16 trigger is evaluated after the seeds-5–8 fill; L=16 enters the fit iff all 4 converge; DISTINCT-before-INDISTINCT precedence. The analyzer on disk is still the v1 selftest (`_fabricate(noise=0.004)`, κ-fit) and `grid_v4.json` does not exist: freeze is conditional on the shipped selftest showing 100% on the corrected cases and a power table consistent with issue 3.

## Answers to the round's questions
- **The pin is legitimate.** Same profile, solver, threshold and r as the per-run κ_geom; κ_dyn(L) − κ_geom(L) = Δ(L) is exact at every grid L, so κ_dyn,∞ = Δ∞ + κ_geom,∞ needs only that Δ(L) has a limit — no assumption that dynamical corrections mimic geometric ones. The residual assumption is the Δ-fit model (issue 3). PASS is also what "dynamics does nothing" yields (0.9965 is in-band); §9 says so — keep it.
- **Q2 rewording is honest; C7 suffices** to say how much of each run is fallback and how the arms differ in n_comp/giant fraction. Optional: mean structural term on alive vs bridging-dead bonds per window, so the readout can say through which term A and C2′ differ.
- **S3b is free of value inspection** (flags and wall time only).
- **§0.1:** the only same-value/wrong-object residual is S (issue 5); nothing smuggled in the pin; C2′ can beat A; no aesthetic prior. **Worth ~19 core-h:** yes — f(8), S, the Δ_bond/Δ_pop split, A vs C2′ and the n_comp traces are each informative whatever Q1 returns, and §9 does not overclaim.

## Pre-freeze vs known limitations
Must fix before freeze: 1–5 (§2/§6/§7 text; issue 3's clause is the only rule change and is specified verbatim — a diff check suffices, not a fifth round, provided nothing else in §7 moves). Log as known limitations: a/L vs a/L² non-identifiability at this budget; L=12 wall-cap risk making Q1 INCONCLUSIVE by construction (register a prior on f(12)); Q1-PASS not separating dynamics from geometry.
