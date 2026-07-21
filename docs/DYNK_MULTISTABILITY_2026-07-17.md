# DYNAMICAL-K MULTISTABILITY — disclosed development readout (2026-07-17)

**STATUS: DISCLOSED DEVELOPMENT PROBE, NOT A FROZEN VERDICT.** Packet `LM-N2-DYNK-MULTISTABILITY`.
Prereg: `docs/DYNK_MULTISTABILITY_PREREG_2026-07-17.md` (read first — instrument-change disclosure).
Instrument: `experiments/n2_strict_minima/dynk_multistability.py` (reuses `continue_c9.py` and
`substrate_search.py` read-only: `gen_c9`/`seed_winding_root`/`wrapped_dist`, `merge_instances`/
`gen_ring`/`decode_margins`). Artifact: `experiments/n2_strict_minima/dynk_multistability_results.json`
(9 cells, wall 42s).

## The question and prediction (restated)

`docs/SUBSTRATE_MULTISTABILITY_SEARCH_2026-07-17.md` found a single C9(w=2) ring embedded in the
full torus tops out at <=2-4 (noisy, non-robust) certified distinct basins under a static uniform
K_int medium; only multi-ring TOPOLOGY (spatial separation) robustly cleared >=4. This probe tested
whether that ceiling is a property of the static medium specifically: does an ADAPTIVE (state-blind
→ content-gated) K_int rescue single-ring multistability by protecting distinctness through gating
instead of distance? Pre-registered success bar: >=4 distinct perturb-stable joint (theta,K)
configurations in a SINGLE ring, robust across seeds, under some (rule, eta, K_int) combination.

## The count map

| cell | rule | eta | K_int | joint_converged/8 | decoder_clean/8 | perturb_stable/8 | **certified distinct basins** |
|---|---|---:|---:|---:|---:|---:|---:|
| hebbian_eta0.05_K0.3 | Hebbian | 0.05 | 0.3 | 8 | **0** | 0 | 0 |
| hebbian_eta0.05_K0.9 | Hebbian | 0.05 | 0.9 | 8 | 0 | 0 | 0 |
| hebbian_eta0.2_K0.3  | Hebbian | 0.2  | 0.3 | 8 | 0 | 0 | 0 |
| hebbian_eta0.2_K0.9  | Hebbian | 0.2  | 0.9 | 8 | 0 | 0 | 0 |
| gated_eta0.05_K0.3   | Gated   | 0.05 | 0.3 | 7 | 6 | 6 | **3** |
| gated_eta0.05_K0.9   | Gated   | 0.05 | 0.9 | 8 | 8 | 8 | 2 |
| gated_eta0.2_K0.3    | Gated   | 0.2  | 0.3 | 7 | 6 | 6 | **3** |
| gated_eta0.2_K0.9    | Gated   | 0.2  | 0.9 | 7 | 7 | 6 | 2 |
| two_ring_check (gated, eta=0.05, K=0.3, 8 seeds only) | Gated | 0.05 | 0.3 | 4 | 3 | 3 | 3 |

Best single-ring result: **3 certified distinct basins**, at gated/K_int=0.3 (both etas tested), 6/8
seeds converging and landing on one of the 3 phase-clusters (the other 2 seeds either failed to
joint-converge inside the 4000-outer-step budget or decoded below the margin threshold). This does
**not** clear the pre-registered >=4 bar in any of the 8 single-ring cells.

Detail (gated_eta0.05_K0.3, the best cell): 4 of the 4 Lean-proven winding seeds (`q in {-1,0,1,2}`)
converged and were perturb-stable, landing on exactly 2 distinct value-tuples/phase-clusters
(`q=-1,0` -> one tuple; `q=1,2` -> another — the same adjacent-branch merging pattern
`SUBSTRATE_MULTISTABILITY_SCOUT...` described for the static case); 2 of 4 random seeds converged
and were stable, one landing on a 3rd, genuinely distinct tuple/cluster and one re-landing on the
`q=-1,0` cluster; the remaining 2 random seeds either failed to converge in budget or had
decode-margin below `DECODE_MARGIN_TOL`. So: 3 distinct basins, populated by 6 of 8 seeds — a real,
robust-in-the-sense-of-multiple-independent-seeds count, just short of 4.

## Verdict vs. prediction: **NOT SUPPORTED — the prediction did not hold**

The pre-registered prediction was that an adaptive/gated medium would sustain >=4 distinct
perturb-stable basins in a single C9(w=2) ring, where the identical topology gave <=2 under a
static medium. The measured ceiling here is **3**, reached only by the content-gated rule and only
at the lower tested K_int (0.3); the naive Hebbian rule is strictly worse than the static baseline —
it **fully homogenizes** the ring (0/8 seeds decoder-clean at any eta or K_int: every seed converges
to the same near-global-consensus configuration, margin ≈0.026 everywhere, i.e. essentially 0
distinct decodable states). This is the textbook regime-(a) collapse from
`SUBSTRATE_MULTISTABILITY_SCOUT_2026-07-17.md` §1.1 (global-average collapse) — Hebbian
coupling that simply chases local phase alignment amplifies exactly the same runaway synchronization
that destroys multistability under static K, only faster and more completely, because it actively
strengthens whichever bonds are already most aligned.

The content-gated rule is measurably better than both the naive-Hebbian dynamical rule (0 basins)
and is at or slightly above the static single-ring ceiling (continue_c9's own <=2, and
substrate_search's noisy 0-4 spread) — 3 basins, robust across 6/8 seeds, is a real if modest
improvement. But it is still bounded by the same low ceiling the static sweep found: **gating
alone, in the concrete form tested here, does not rescue single-ring multistability up to the >=4
bar.** The synthesis under test ("gating protects distinctness where distance does") is **partially
right in direction (gated > Hebbian > naive-static in this cell) but wrong in magnitude** — it does
not close the gap to 4, let alone exceed it.

**Two-ring cheap check:** under the best single-ring (gated, eta=0.05, K_int=0.3) rule, the two-ring
product topology gave the *same* 3 basins as the single ring, not more — a marked contrast with the
static-K case, where the identical two-ring product jumped to 7-8 basins. This is a much weaker
two-ring result than the static sweep found, but the comparison is **not apples-to-apples**: this
probe seeded the two-ring cell with only 8 continuations (4 Lean-branch-style + 4 random), versus
`substrate_search.py`'s up to 50 continuations (25 q-combinations x 2 reps) for its two-ring cells.
Only 4/8 seeds even joint-converged in the shared 4000-outer-step budget at the larger `L=20` torus.
This under-sampling is disclosed as a real limitation, not swept aside: it is plausible dynamical-K
still helps the multi-ring case at a larger seed budget, this probe simply did not spend the budget
to find out. Report the two-ring number as directional/under-sampled, not a ceiling.

## Instrument-change caveat (repeated from the prereg, load-bearing)

The stability certificate here is **perturb-and-return** (3 independent small kicks to theta and
K, re-relaxed, checked for return to the same decoded value tuple and phase cluster), NOT the
free-Hessian `eigvalsh` strict-min certificate `continue_c9.py`/`substrate_search.py` use. That
certificate is only a valid second-order stability object for a fixed-K static energy; once K
itself is dynamical, "the Hessian of H at frozen K" is not the right object for the joint flow's
stability. Perturb-and-return is a weaker, numerical Lyapunov proxy — it can miss slow instabilities
outside the tested kick amplitude (`THETA_KICK_STD=0.05` rad, `K_KICK_FRAC=10%`) and 3-trial budget.
Every "perturb_stable" count in the table above should be read with that ceiling in mind: it is
"returned under these specific small kicks, 3/3 times," not "proved locally asymptotically stable."

## Honest limits / deviations from prereg

- No deviations from the pre-registered grid (2 rules x 2 etas x 2 K_int = 8 single-ring cells, plus
  1 two-ring cheap check at the best single-ring combo, all as pre-registered).
- The two "standard forms" (Hebbian, gated/anti-Hebbian) are, as disclosed in the prereg, NOT a
  direct citation of a specific repo K-dynamics theorem (LT-21/LT-38/LT-60/LT-78 name the general
  program, not this exact torus+ring ODE) — they are the two standard adaptive-coupling forms from
  the coupled-oscillator/Hopfield literature, concretely instantiated and justified in the prereg.
- `MAX_OUTER=4000` outer steps (each = 50 theta micro-steps) is a budget choice, not a proof of
  asymptotic joint convergence; 1-3 seeds per cell failed to joint-converge in budget (see per-root
  detail in the results JSON) rather than being certified non-stationary.
- The two-ring check is explicitly under-sampled (8 seeds vs. `substrate_search.py`'s up to 50) and
  its 3-basin count should not be read as a ceiling on dynamical-K's multi-ring potential.

## Bottom line

**The static-K "crutch" framing survives, qualified.** Adaptive K does not rescue single-ring
multistability to the pre-registered >=4 bar with either concrete rule tested; a naive Hebbian rule
makes things strictly worse (full homogenization); a content-gated rule is measurably better than
naive Hebbian and roughly matches or modestly beats the static ceiling (3 vs. <=2-4 noisy), but
still tops out well short of 4. The multi-ring topology result from
`SUBSTRATE_MULTISTABILITY_SEARCH_2026-07-17.md` remains the only mechanism in this substrate family
that has robustly cleared the >=4 bar. This probe does not overturn that; it adds one more disclosed
negative-for-the-vehicle data point specifically for adaptive-K-as-a-single-ring-rescue, while
showing gating is directionally the better of the two dynamical forms tried.

## Files

- `experiments/n2_strict_minima/dynk_multistability.py` — the probe instrument.
- `experiments/n2_strict_minima/dynk_multistability_results.json` — full per-cell/per-root results.
- `experiments/n2_strict_minima/dynk_multistability_progress.json` — checkpoint (identical content).
- `experiments/n2_strict_minima/dynk_multistability_run.log` — run log (wall 42s).
- `docs/DYNK_MULTISTABILITY_PREREG_2026-07-17.md` — this probe's preregistration.
