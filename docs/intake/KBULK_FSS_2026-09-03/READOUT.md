# READOUT — K_bulk finite-size scaling, prereg v4.1 (EXP-LT-218), 2026-09-03

- Tier: DEVELOPMENT. Grants no rung, claim, or packet credit. Custody: `PHY-ALPHA-CHAIN` / `PHY-KBULK-ALGEBRA` (OPS-INTAKE front door; backlog `RSCH-510c232f0c2e5b004137`).
- Frozen object: `FREEZE.json` (2026-09-03T22:23:46Z; 16 entries, 0 differences at every stage launch). Analyzer sha256 `a899a048…`; driver `b5ed85f5…`. Monorepo commits `c170359ad` (rig) and `66bb59691` (results, `experiments/fss/results/`).
- Author: Claude Fable 5.1 under the `foundation-intake-scout` lease. Referee reports v1–v4 and the rig referee are in `referee/`.
- Registered priors (v4.1 §2): program — Q1 PASS, Q2 DISTINCT; author — Q1 FAIL, ≈ 40% on `NOCONVERGE-L8`.

## Terminal token

    KBULK-FSS-A-NOCONVERGE-L8

Q tokens (frozen rule, no qualifying cells): `Q1-INCONCLUSIVE | Q2bond-INCONCLUSIVE | Q2pop-INCONCLUSIVE | flags none`. The verdict stage (L = 6, 10, 12) was refused by the orchestrator per §5 (f_A(8) = 0.000 < 0.75). Everything that ran is reported below; no seed was re-rolled and no bar was moved.

## 1. Gates

| Gate | Result |
|---|---|
| Identity (L=8, seed 42, r=5.893; driver vs reference, 3 fresh-process reps each) | PASS — 1.5846991719 both sides, |Δ| = 0.0, σ_rep = 0; K_eq sha256 identical; planted-convergence pair (tol 0.05) fires at the same step with identical K_eq; Fiedler shim pass-through verified (1250 calls, 1249 returned λ₂ = 0) |
| Anchor (16 legacy runs, sequential in one process, reference loop order = the registered warm object) | PASS — mean 1.6013 (sd 0.0093, SEM 0.0023; κ 0.9878) inside [1.588, 1.606]; r=5.892: 1.5985; r=5.893: 1.6041 |
| Cold object (8 fresh-process runs, r=5.893) | mean 1.5963 (sd 0.0111; κ 0.9847); paired warm − cold = +0.0078 (range −0.008 … +0.023); `CACHE-SENSITIVE` = false (threshold 0.009, narrowly) |
| gate8 (verdict mode, L=8, seeds 1–8, r=5.893) | **FAIL** — Arm A 0/8 verdict-converged; tier-1 flag fired 0/8; wall cap hit 0/8; all runs completed 600,000 steps. C2′ 0/8 |

## 2. Why the reference flag cannot fire (the finding behind the token)

The tier-1 criterion is a per-bond max-norm: the largest change of any alive bond's 2000-step window average must fall below 5e-3. In every run:

| Quantity (per 2000-step window, w ≥ 5) | Arm A | C2′ |
|---|---|---|
| per-bond max-norm delta, median (min) | 0.107 (0.036) | 0.376 (0.075) |
| bonds crossing 1e-12 upward / downward per window | ≈ 80–110 / 80–110 | ≈ 60–130 / 70–120 |
| relabel crossings after step 70k (per run) | ≈ 23,900 | ≈ 22,800 |
| n_pruned | frozen at 934 after window 0 | frozen at 934 |
| n_alive | fluctuates 656–700 | 613–685 |
| dt | at dt_max = 0.02 throughout; Σdt = 40 per window | same |
| λ₂-zero fraction of Fiedler calls | 0.9999 | 0.9999 |

So the flag is not budget-limited and not dt-starved. A permanent population of roughly a hundred alive, unprunable bonds (cos Δθ > 0, so the pruning rule never applies) flickers across the 1e-12 seeding threshold every window, and the max-norm criterion sees each flicker. This is a property of the protocol, and it explains why every historical artifact is `converged:false`. The base spec's premise — "blocked by compute, not by physics" — does not hold.

## 3. The bulk mean is stationary from ≈ 13k steps

| Run | K_bulk window mean, w ≥ 10 (sd) | at 100k (reference return) | at 600k |
|---|---|---|---|
| Arm A seed 1 | 1.6047 (0.0061) | κ 0.991 | κ 0.987 |
| Arm A seed 2 | 1.6073 (0.0060) | 0.987 | 0.985 |
| Arm A seed 3 | 1.6044 (0.0060) | 0.993 | 0.990 |
| C2′ seed 1 | 1.5499 (0.0105) | — | 0.952 |
| C2′ seed 2 | 1.5603 (0.0103) | — | 0.960 |
| C2′ seed 3 | 1.5121 (0.0097) | — | 0.925 |

Descriptive S over the 8 cold Arm A runs (final 600k value minus the reference's own 100k return, paired; **not** the frozen S, which requires verdict-converged runs): **+0.0002 ± 0.0015**. H_pin needed S ≥ +0.015. Lifting the budget six-fold leaves the number where the 100k runs had it.

## 4. Final-step values at L=8 (descriptive; every run listed in `REPORT.md`)

| Cell (L=8, 600k steps) | n | κ_dyn ± SEM | K_bulk | κ_geom | Δ_bond ± SEM | Δ_pop ± SEM | n_bulk | bulk sets both / dyn-only / geom-only |
|---|---|---|---|---|---|---|---|---|
| Arm A, r=5.893 (cold) | 8 | 0.9862 ± 0.0014 | 1.5988 | 1.0049 | −0.1912 ± 0.0008 | +0.1726 ± 0.0008 | 374 | 374 / 0 / 180 |
| C2′ shuffled-cos (matched null) | 8 | 0.9334 ± 0.0052 | 1.5131 | 1.0049 (identical by construction) | −0.2610 ± 0.0062 | +0.1896 ± 0.0019 | 344 | — |
| Arm A, r=5.905 (secondary) | 4 | 0.9899 ± 0.0018 | 1.6048 | 1.0103 | −0.1916 | +0.1712 | 376 | 376 / 0 / 178 |
| C2 uniform-random phases (secondary) | 4 | 0.9593 ± 0.0121 | 1.5551 | 0.986–1.013 | −0.2223 | +0.1798 | 344 | — |

Paired Arm A − C2′ at L=8: **+0.0528 ± 0.0052** in κ (min 0.025, max 0.065). Arm A ends with 50 live components and a giant component of 43% of sites; C2′ with 122 components and 19%.

Reading the decomposition (identity κ_dyn − κ_geom = Δ_bond + Δ_pop, residual ≤ 4e-16 in all 52 runs): the −1.9% gap between the dynamic bulk mean and the run's own static baseline is the near-cancellation of a per-bond shift of **−19%** (the dynamics pushes the bonds it keeps far below their static fixed points) and a selection term of **+17%** (the surviving bulk set is a strict subset of the static bulk set — 180 of 554 static-bulk bonds fall below 0.1 — and it is the high-K subset). Neither term is small; their difference happens to be.

## 5. Arm B (object-identity control, `da1_spontaneous_vortex.py` co-evolution, default arguments)

| L | K_bulk | κ | its own flag | steps | n_bulk / n_bonds |
|---|---|---|---|---|---|
| 6 | 2.0754 | 1.280 | fires | 8,001 | 864 / 864 |
| 8 | 1.2684 | 0.782 | fires | 16,001 | 1240 / 2048 |
| 10 | 1.9432 | 1.199 | fires | 26,001 | 1159 / 4000 |

Identical across seeds 1–4 as run (the script's seed does not enter the co-evolution as invoked). The L=8 value reproduces `scripts/out/da1_spontaneous_vortex.json` exactly. This protocol is a different object from Arm A and is erratic in L; any statement about "K_bulk" must name its protocol.

## 6. What this readout establishes, and what it does not

Established (EMPIRICAL-conditional, DEVELOPMENT tier, one protocol, L = 8 only):

1. The reference convergence flag of the 191-birth Shannon-CLR K-relaxation is unreachable at a six-fold budget in 16/16 runs, for a structural reason (permanent threshold flicker of ≈ 100 unprunable bonds), not a compute reason.
2. The bulk mean of that protocol is stationary from ≈ 13k steps; K_bulk(600k) = 1.599 ± 0.004 (cold), κ = 0.986, reproducing the historical anchor and sitting 1.9% below the run's own static baseline (κ_geom = 1.0049 at L=8).
3. That 1.9% is the difference of a −19% per-bond shift and a +17% population-selection term; the "≈ 16/π²" number is not a small correction on top of geometry but the residual of two large effects.
4. The matched null with identical bond histories and no spatial structure lands 5% lower at L=8 with more fragmentation, so arrangement matters at this size (descriptive; no frozen token).

Together with §0 of the prereg (r chosen by the target on both documented routes; static geometry alone giving κ ≈ 0.9965 for L = 16–64; random phases giving the same band; K_BKT entering nowhere; the Fiedler channel being the disconnected-graph fallback for 99.99% of calls): on this protocol, "K_bulk → 16/π² under the living dynamics" is a geometric consequence of the chosen r plus a −2% net dynamical residual, not a dynamical selection of 16/π².

Not established: anything at L ≠ 8 (the verdict stage did not run), scale invariance, anything about the co-evolving protocol beyond its being a different object, and any statement about spectral (connected-graph) steering.

## 7. Compute and process

Anchor stage 34 min (9 workers); gate8 16 runs 9 min; secondary 8 runs 4 min; Arm B 12 runs 30 s; total ≈ 48 min wall on 10 cores. Four preregistration referee rounds (FATAL, FATAL, FATAL, PASS-with-majors → fixed and diff-checked) and one rig referee round with one repair loop. Freeze verified at the launch of every frozen-only stage. One operational mistake is logged in `pipeline.log`'s absence for the first launch: a kill sequence during a relaunch attempt terminated the anchor runs of a first pipeline instance, which then advanced to gate8; all processes were stopped, no completed run file from that instance survived, and the pipeline was relaunched from a clean `out/` with the freeze re-verified. No run from the aborted instance is in the readout.

## 8. Suggested next steps (not run; each needs its own prereg and a fresh referee)

1. A v5 with a convergence criterion on the bulk mean over the stable set (window-mean stationarity with a registered tolerance) instead of the per-bond max-norm; the flicker population would be reported, not gated. Only then can the L-sweep and Q1–Q3 be decided.
2. The descriptive L-sweep of final-step values (Arm A and C2′ at L = 6, 10, 12) as a reported-only companion, explicitly unconverged.
3. Hold R_ring fixed in lattice units while L grows (the v1 referee's suggestion), as a separate object.
4. The transformer-Lohe intervention prereg (`PREREG_TRANSFORMER_LOHE_INTERVENTION_v1.md`, NOT RUN) for the substrate leg.

Evidence files in this directory: `summary.json`, `REPORT.md`, `power_table.json`, `static_baseline.json`, `FREEZE.json`, `pipeline.log`; all 69 run JSONs are in the monorepo at `experiments/fss/results/runs/`.
