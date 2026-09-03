# PREREG — K_bulk finite-size scaling, v2: the dynamical deviation from the static geometric baseline

- Intake: `docs/intake/KBULK_FSS_2026-09-03/` (OPS-INTAKE front door; creditless; DEVELOPMENT tier)
- Author: Claude Fable 5.1 (`foundation-intake-scout`, session `20260903T200611Z-foundation-intake-scout-72a9460a`)
- Supersedes: `PREREG_KBULK_FSS_v1.md` after the FATAL referee report `PREREG_REFEREE_v1.md` (three fatal, six major, three minor items; all dispositions in §11).
- Base spec: `docs/EXP_KBULK_FSS_SPEC.md` (2026-05-31). Monorepo experiment id: `EXP-LT-218`.
- Status: DRAFT until a fresh FATAL-capable referee passes it; then FROZEN by content hash in `FREEZE.json`.

## 0. What the v1 referee found, verified independently (this is a finding, not a caveat)

The α chain's empirical step "K_bulk → 16/π² under the living dynamics" was to be tested by this experiment. Before any dynamics were run, the referee showed and the author reproduced (`scratchpad/geom_kstar.py`, `geom_kstar2.py`, importing only the canon module's lattice and phase-assignment functions) that:

1. **The target is built into r.** `paper.tex:777-789` states it in the program's own words: "The CLR parameter r* is not independent — it is determined by K_bulk = 16/π² through the CLR equilibrium on the chiral vortex phase profile," and tabulates r* found by bisection until the static bulk average equals 16/π² (r* → 5.905). The da₁ = 0 crossing r = 5.893 is "within 0.2%" of it.
2. **The static per-bond fixed point on the frozen profile already gives κ ≈ 1 at every size.** Solving K = (r/2)·cosΔθ·R₀(K) per bond on the exact chiral-ring phases and averaging over K > 0.1, with no Fiedler channel, no pruning, and no time evolution:

   | r | L=6 | 8 | 10 | 12 | 16 | 20 | 24 | 32 |
   |---|---|---|---|---|---|---|---|---|
   | 5.882 | 1.012 | 1.000 | 0.991 | 0.990 | 0.996 | 0.991 | 0.995 | 0.993 |
   | 5.893 | 0.985 | 1.005 | 0.996 | 0.994 | 0.997 | 0.996 | 0.998 | 0.995 |
   | 5.905 | 0.991 | 1.010 | 1.001 | 0.999 | 1.000 | 0.999 | 1.001 | 0.999 |

   dK_bulk/dr = 0.41 per unit r; the two candidate r differ by 0.3% in K.
3. **Random phases give the same number.** The same static solve on uniform random phases gives K*_bulk = 1.600, 1.590, 1.591, 1.608, 1.606 at L = 6, 8, 10, 12, 16 (κ ≈ 0.98–0.99). The value is a property of R₀, r ≈ 5.9, and the K > 0.1 threshold, shared by a configuration with no vortex at all.
4. **What the dynamics actually did at L=8:** the saved anchor 1.597 ± 0.009 sits 2.0% *below* the static chiral-ring baseline 1.629 at the same r. That deviation, Δ, is the only part of the number that the Fiedler channel, dead-bond pruning, and time evolution contribute.

Consequence: a v1-style PASS ("κ_dyn,∞ ≈ 1") would have been earned by geometry at r ≈ 5.9 and would have been shared by the random-phase null. The experiment is therefore re-centered on Δ.

## 1. Object identity (unchanged from v1 §1 except as noted)

- **Arm A (primary):** the 191-birth frozen-phase Shannon-CLR protocol, `kbulk_at_crossing.py::run_birth` stages 0a/0b verbatim, stage 0c with the budget lifted. Phases frozen at `theta_chiral`; R_ring = nn·L/4 (self-similar geometry); r = 5.893, η = 1, λ = 1/r.
- **Anchor:** `out/kbulk_at_crossing_L8.json` (24 runs, 1.597 ± 0.009, all `converged:false`, run in one process with the module-level Fiedler warm-start cache carried across runs). The 1.625 extrapolation and the 1.638 L=8 value in `paper.tex:700-703` come from a different run family (2/3 seeds converged, different populations) and are **not** attributed to Arm A. A third variant (LT-183, R_ring = L/3, r = 6.0) is out of scope.
- **Metric:** `K_bulk = mean(K_eq[K_eq > 0.1])`, K_eq the per-bond window average returned by the reference (for unconverged runs the final partial window, as in the reference). `k_eq_mean` over K_eq > 1e-3 recorded for contrast.
- **Static geometric baseline (new, per run):** on the run's own final frozen phases, `K_geom_ij = solve_clr(cosΔθ_ij, r)` (the reference's own per-bond fixed-point solver, `184b:295`), `K_geom_bulk = mean(K_geom[K_geom > 0.1])`, `κ_geom = K_geom_bulk / (16/π²)`. Zero dynamics. Computed by the driver and stored in the run JSON.
- **Per-run dynamical deviation:** `Δ = κ_dyn − κ_geom`, with `κ_dyn = K_bulk / (16/π²)`. Commensurability of the ring with the lattice enters κ_dyn and κ_geom identically and cancels in Δ.
- **C2 (verdict null, new status):** identical protocol with one fixed uniform-random phase field per seed replacing both `theta_acoustic` and `theta_chiral`; Δ_C2 computed the same way on those phases. Run at every size in the verdict grid.
- **Arm B (da1 co-evolution):** reported in a separate table with its own weaker convergence flag; no side-by-side verdict use.

## 2. The dimensionless quantities and the registered questions

- κ_geom(L; r): deterministic, computable to any L (table above).
- Δ(L) = κ_dyn(L) − κ_geom(L): the dynamical channel's contribution. This is the observable.
- Collapse variable: L. Held-out sizes: 10, 12, 16. Calibration: 6, 8.
- Correction models (all fitted, all reported; primary chosen before data by χ²/dof, ties broken toward L⁻¹ as the paper's own stated order, `paper.tex:777`): Δ∞ + a·L⁻¹; Δ∞ + a·L⁻²; Δ∞ + a·L⁻ᵖ with p free in [0.5, 3].
- Equivalence margin δ = 0.010 (1% of 16/π²), the same for every branch.

**Q1 (the properly posed α-chain step).** Is the *converged* bulk coupling equal to 16/π² beyond what the static baseline already gives? H_pin: Δ∞ = 1 − κ_geom,∞ (i.e. κ_dyn,∞ = 1), with κ_geom,∞ ≈ 0.996 at r = 5.893 from the table, so H_pin predicts Δ∞ ≈ +0.004. H_dyn (the reachable alternative, replacing v1's H_well which is unreachable with frozen phases): the Fiedler/pruning channel shifts the bulk by a nonzero, size-stable amount; the L=8 anchor suggests Δ ≈ −0.020.

**Q2 (does the vortex constraint do anything?).** Is Δ_A(L) distinguishable from Δ_C2(L)? If not, the "vortex-constrained fixed point" language has no empirical content in this protocol.

**Q3 (scale invariance of the dynamical channel).** Does Δ(L) converge, i.e. is a constant-plus-correction model adequate on the held-out sizes with |a·L⁻ᵖ| at L=16 below δ?

Registered priors: the program's H_pin predicts Q1 PASS. The author's prior: Q1 FAIL (Δ∞ ≈ −0.02, outside δ), Q2 uncertain, Q3 uncertain; recorded so neither side can claim it afterward.

## 3. Grid and staging

| Stage | Runs | Purpose |
|---|---|---|
| S0 identity | Arm A `--legacy` (max_steps 100000), L=8, seed 42, r=5.893, ×3 repeats in separate processes; in-process `run_birth` ×3 | code identity and same-seed repeat scatter (§5) |
| S1 anchor | Arm A `--legacy`, L=8, seeds 1–8, r ∈ {5.892, 5.893} (16 runs) | anchor gate (§5) |
| S2 convergence gate | Arm A verdict mode (max_steps 600000, wall cap 5400 s), L=8, seeds 1–8, r=5.893; C2 same (16 runs) | f(8) gate (§4); if f_A(8) < 0.75: token `KBULK-FSS-A-NOCONVERGE-L8`, verdict stage stops, everything is still reported |
| S3 verdict | Arm A and C2, L ∈ {6, 10, 12} × seeds 1–8 × r = 5.893 (48 runs); L=16 × seeds 1–4 × r=5.893 for A and C2 (8 runs) | Q1–Q3 |
| S4 sensitivity | Arm A, L=8, seeds 1–4, r=5.905 (4 runs) | r-selection sensitivity, reported only |
| S5 Arm B | da1 co-evolution, L ∈ {6, 8, 10}, seeds 1–4, default args | object-identity table, reported only |

r is not pooled in the verdict (v1 pooled it; the referee's point about r being the selection variable stands). Seeds are never re-rolled; a crashed run is rerun once with the same seed and logged. Each run is its own process; the module-level Fiedler cache therefore starts empty for every run in every stage (this is stated as a difference from the 24-run anchor, §5).

## 4. Convergence (guarded)

- Reference flag (tier-1): max over alive bonds of |ΔK_avg| between consecutive 2000-step window averages < 5e-3, burn-in 1000 — unchanged.
- **Guard against dt collapse** (referee item 5; `out/da1_vs_kbulk_L8.log` shows dt pinned at dt_min = 1e-4 for 60k steps while K drifted monotonically): a run is *verdict-converged* iff the reference flag fires AND the summed dt over the two windows that produced it is ≥ 20 (i.e. the windows are not dt_min-starved) AND the flag fires again on the following window with the same condition. The driver records dt at the flip, Σdt per window, and continues to the confirming window before stopping.
- Tier-2 scalar flag (|ΔK_bulk| < 1e-4 over three windows) recorded, not used.
- Trajectory (step, K_bulk on current K_arr, K_alive_mean, n_alive, n_bulk, dt, Σdt) every 2000 steps, via a read-only hook; verdict mode differs from `--legacy` only in max_steps, wall cap, the guard, and logging (the referee's item 9: no chunked calls, no state resets).
- `kbulk_at_100k`: K_bulk from the current K_arr at step 100000 (instantaneous, labeled as such).

## 5. Identity and anchor gates (before any verdict run is inspected)

- **Identity:** driver `--legacy` vs in-process `run_birth` for (L=8, seed 42, r=5.893), three repeats each in separate processes. Report the same-seed repeat scatter σ_rep. Pass iff |driver − reference| ≤ max(2e-3, 3·σ_rep). On failure: token `KBULK-FSS-IDENTITY-FAIL`, stop.
- **Anchor:** S1 mean K_bulk within 1.597 ± 0.009 (the referee's 3σ two-sample bound for n = 24 vs 16). On failure: token `KBULK-FSS-ANCHOR-MISMATCH`, stop and report; the most likely cause (per-process Fiedler cache vs the anchor's carried cache) is named in advance.

## 6. Controls

- **C1 analyzer self-test (planted, before freeze):** synthetic run sets for (a) Δ(L) = +0.004 + 0.3/L² + N(0, 0.003), C2 offset −0.015 → must return Q1 PASS, Q2 DISTINCT, Q3 CONVERGED; (b) Δ(L) = −0.020 + 0.3/L² + N → Q1 FAIL; (c) Δ_A ≡ Δ_C2 → Q2 INDISTINCT; (d) f(10) = 0.5 → INCONCLUSIVE; (e) Δ(L) = −0.02·L/16 (drifting) → Q3 NOT-CONVERGED. Exit nonzero if any planted case fails; output committed with the freeze.
- **C2 random-phase null:** verdict null at all sizes (§3).
- **C3 static baseline check:** the driver's per-run κ_geom must match the standalone `geom_kstar2.py` values at every L to 1e-6 (same phases, same solver semantics; the bisection solver and `solve_clr` must agree to 1e-9 on a sampled bond set).
- **C4 ring topology:** `check_ring_topology` recorded per run for the record; with frozen phases the collapse flag is vacuous and is not a gate.
- **C5 final-step versus converged:** κ_dyn at the final step for *every* run is reported next to the converged-only statistic; if the two per-L means differ by > 2·SEM the converged subset is flagged as selected (referee item 7).

## 7. Analysis and decision rule (frozen with the analyzer)

1. Per (arm, L): Δ̄, SEM, f(L) over verdict-converged runs; also the all-runs final-step values (C5). A cell enters a fit only with ≥ 4 verdict-converged runs.
2. Fits of Δ̄_A(L) on the three correction models; report χ²/dof for each; primary = lowest χ²/dof (tie → L⁻¹). Bootstrap over runs within each L (2000 resamples, numpy seed 20260903) → 95% percentile CI of Δ∞ and of κ_dyn,∞ = Δ∞ + κ_geom,∞ (κ_geom,∞ from the static fit on L up to 32). Held-out-only fit on {10, 12, 16} reported.
3. **Q1 decision (symmetric equivalence test, δ = 0.010):**
   - `Q1-PASS` iff the primary CI of κ_dyn,∞ ⊂ [1 − δ, 1 + δ].
   - `Q1-FAIL` iff the primary CI ∩ [1 − δ, 1 + δ] = ∅.
   - `Q1-INCONCLUSIVE` otherwise, or if any of L ∈ {6, 8, 10, 12} has < 4 verdict-converged Arm A runs, with the reason string.
4. **Q2 decision:** `Q2-DISTINCT` iff |Δ̄_A(L) − Δ̄_C2(L)| > 2·sqrt(SEM_A² + SEM_C2²) with a common sign at ≥ 3 of the 4 sizes L ≤ 12 that have ≥ 4 converged runs in both arms; `Q2-INDISTINCT` iff the difference is within that band at ≥ 3 of 4 sizes; else `Q2-INCONCLUSIVE`.
5. **Q3 decision:** `Q3-CONVERGED` iff the primary model's χ²/dof ≤ 2 and |a·16⁻ᵖ| ≤ δ; `Q3-NOT-CONVERGED` iff the free-exponent fit prefers p < 0.5 or the held-out-only fit's Δ∞ CI is disjoint from the all-L fit's CI; else `Q3-INCONCLUSIVE`.
6. Secondary, reported: r = 5.905 sensitivity cell; tier-2 fraction; kbulk_at_100k vs converged; dt-at-flip distribution; Arm B table.

Terminal token: `KBULK-FSS-A-v2 | Q1-{PASS,FAIL,INCONCLUSIVE} | Q2-{DISTINCT,INDISTINCT,INCONCLUSIVE} | Q3-{CONVERGED,NOT-CONVERGED,INCONCLUSIVE}`, or one of `KBULK-FSS-IDENTITY-FAIL`, `KBULK-FSS-ANCHOR-MISMATCH`, `KBULK-FSS-A-NOCONVERGE-L8`.

## 8. Honesty gates

- The §0 finding is reported regardless of the verdict, because it holds before any dynamics are run.
- No bar is lowered after freeze; a v3 requires a fresh referee. Every run, including budget-exceeded, crashed-and-rerun, and control runs, is in the readout.
- DEVELOPMENT tier; no rung, claim, or packet credit. Custody: `PHY-ALPHA-CHAIN` / `PHY-KBULK-ALGEBRA`.
- Both priors (§2) are disclosed. The referee must be able to return FATAL and did.

## 9. Budget

Reference timings: L=6 91 s and L=8 133 s for the full protocol at 100k final steps. At 600k: ≈ 8 min (L=6), 12 min (L=8), 25 min (L=10), 45 min (L=12), and L=16 expected to hit the 5400 s cap (a single LT-183 L=12 run took 7258 s). Total ≈ 40 core-hours on 9 workers ≈ 5 h wall. L=16 hitting the cap is registered as the expected outcome for that cell and does not by itself force INCONCLUSIVE.

## 10. Commands

    PY=/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python
    cd <monorepo worktree>/06_intelligence/coherence_lattice
    $PY experiments/fss/analyze_kbulk_fss.py --selftest
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v2.json --stage identity
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v2.json --stage anchor
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v2.json --stage gate8
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v2.json --stage verdict
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v2.json --stage sensitivity
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v2.json --stage armb
    $PY experiments/fss/analyze_kbulk_fss.py --runs experiments/fss/out/runs --out experiments/fss/out/summary.json

## 11. Disposition of the v1 referee's items

| # | Severity | Disposition |
|---|---|---|
| 1 | fatal | Adopted: κ_geom registered per run; verdict on Δ; r's selection budget stated (§0, §1, §2). |
| 2 | fatal | Adopted: C2 is a verdict null at every size (Q2). |
| 3 | fatal | Adopted: Δ cancels commensurability; L⁻¹, L⁻², free-exponent fits with χ²; κ_geom(L) to L=32 registered. R_ring held fixed in lattice units was *not* adopted because it would change the protocol away from the anchor; noted as a separate follow-up. |
| 4 | major | Adopted: 1.625/1.638 attribution removed; R_ring rule and r in the identity table. |
| 5 | major | Adopted: Σdt ≥ 20 guard plus confirming window; dt at flip recorded. |
| 6 | major | Adopted: single symmetric margin δ = 0.010 for PASS and FAIL. |
| 7 | major | Adopted: ≥ 4 converged runs per fitted cell; all-runs final-step values reported (C5). |
| 8 | major | Adopted: anchor gate ±0.009; repeat scatter measured; per-process cache stated; identity failure has a token. |
| 9 | major | Adopted: verdict mode = legacy + budget + guard + read-only logging; identity check on the verdict code path at 100k. |
| 10 | minor | Adopted: metric wording; Arm B separate table; C4 not a gate. |
| 11 | minor | Adopted: staged L=8 gate with its own token. |
| 12 | minor | Adopted: H_well replaced by H_dyn. |
