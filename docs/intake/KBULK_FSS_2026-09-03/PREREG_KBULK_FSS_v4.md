# PREREG — K_bulk finite-size scaling, v4.1 (freeze candidate; v4 + the five pre-freeze fixes of PREREG_REFEREE_v4.md, §13)

- Intake: `docs/intake/KBULK_FSS_2026-09-03/` (OPS-INTAKE; creditless; DEVELOPMENT tier). Monorepo id `EXP-LT-218`.
- Author: Claude Fable 5.1 (`foundation-intake-scout`, session `20260903T200611Z-foundation-intake-scout-72a9460a`).
- Supersedes v3 + Addendum A after `PREREG_REFEREE_v3.md` (one fatal, three major, two minor; dispositions §12). Referee reports v1–v3 ship with the intake.
- Status: DRAFT until a fresh FATAL-capable referee passes; then FROZEN by hash in `FREEZE.json` with the rig.

## 0. Findings established before any verdict-scale dynamics (all reported regardless of outcome)

1. **The target is built into r, twice.** `paper.tex:777-789` fixes r* = 5.905 by bisection until the static bulk average on the chiral profile equals 16/π². The alternative operating point r = 5.893 was one of six da₁ = 0 crossings in `out/da1_vs_kbulk_L8.log` (K_bulk 1.17 / 1.26 / 1.43 / 1.65 / 1.80 / 1.96); the one at 1.654 was kept, and the only criterion visible in the record is proximity to 16/π². The selection budget for r is therefore: chosen by the target, on both routes.
2. **Static geometry alone gives κ_geom ≈ 1** at every L (v2 §0 table; `geom_kstar2.py`). Static plateau at large L (`geom_bigL.py`): κ_geom = 0.9971, 0.9955, 0.9975, 0.9953, 0.9971, 0.9969, 0.9972 at L = 16 … 64, i.e. **κ_geom,∞ = 0.9965**, defined as the midrange of the seven plateau values (midrange 0.9964, half-range 0.0011, rounded up to **u_geom = 0.0012**; the plateau mean is 0.9967 ± 0.0009), pinned here as a constant, not fitted from the dynamics grid. K_BKT enters this protocol nowhere.
3. **Uniform random phases give the same static number** (1.59–1.61).
4. **The dynamic anchor and the static baseline are means over different bond sets** (374 vs 554 bonds at L=8); the −2% deviation is an unresolved mixture of a per-bond shift and a selection effect (v3 §0.4).
5. **Process-history dependence:** the reference gives 1.5847 cold and 1.5987 warm (Addendum A, adopted below).
6. **The "Fiedler channel" in stage 0c is mostly the disconnected-graph fallback.** `184b:355-360`: if the live graph (K > 1e-12) has more than one component, the code returns λ₂ = 0 and v₂ = component labels. Statically, the chiral {cos > 0} bond graph is already disconnected at every L (L=8: 14 components, giant 666/1024, ~300 isolated nodes; {cos > 4/r}: 46 components, giant 342), and pruning of cos < 0 bonds (1084 by step 5000 in the da1 log) shatters it further. So for ≥ 95% of stage 0c the structural term S is a uniform negative offset on alive bonds plus positive drive on bridging dead bonds, not spectral steering. C2′ shatters the same bond set differently (giant 919–958 on {cos > 0}; 20–49 nodes on {cos > 4/r}). This is what Q2 actually tests (§2).

## 1. Object identity

As v3 §1 with these amendments:
- **Metrics per run (exact, on the same arrays):** κ_dyn = mean_{B_dyn} K_eq / (16/π²); κ_geom = mean_{B_geom} K_geom / (16/π²); Δ_bond = mean_{B_dyn}(K_eq − K_geom)/(16/π²); Δ_pop = [mean_{B_dyn} K_geom − mean_{B_geom} K_geom]/(16/π²); identity κ_dyn − κ_geom = Δ_bond + Δ_pop (telescopes exactly; the 1e-12 check is array-bookkeeping). **Three-way split** of B_dyn reported: B_dyn ∩ B_geom, B_dyn \ B_geom (slow zombies above 0.1; expected ≤ 8 at L=8, worst-case +0.003 in Δ_bond), B_geom \ B_dyn (pruned or decayed); plus percentiles (5, 50, 95) of K_eq − K_geom over B_dyn ∩ B_geom.
- **Graph-channel state per 2000-step window (new):** n_comp of the live graph, fraction of Fiedler calls returning λ₂ = 0 so far, giant-component fraction, n_pruned. Reported per L for both arms.
- **C2′ (verdict null):** one seeded permutation of bond indices applied to every cos array (0a, 30 birth steps, 0c), from a generator separate from the reference's RNG stream. Matched on κ_geom, B_geom, and per-bond cos histories; **not** matched on connectivity — that is the treatment. n_killed_on_birth is identical in A and C2′ by construction; n_pruned is not and is recorded.
- **Cold object:** every gate8/verdict/secondary run is first-in-its-own-process (Addendum A §3). The anchor stage runs sequentially in one process in reference order (Addendum A §1) plus 8 cold runs (§2).
- **Verdict-mode mechanism (stated):** stage 0c is a verbatim copy of `equilibrate_clr` inside the driver. In `--legacy` mode it is bit-exact with the reference (identity gate, |Δ| = 0.0 measured). In verdict mode the reference's own first-flag break is disabled and replaced by the §4 guard; the planted-convergence pair (§5) is the equality test between the two implementations at the first flag. n_bulk for the guard is counted on K_arr at window end; stability tolerance max(1%, 2 bonds).

## 2. Questions, hypotheses, power, priors

- **Q1 (α-chain step).** Statistic: Δ∞ from fitting per-run Δ = Δ_bond + Δ_pop (κ_geom(L) subtracted exactly, so commensurability cancels); κ_dyn,∞ := Δ∞ + 0.9965, with ±0.0012 added in quadrature. PASS/FAIL by the δ = 0.010 equivalence margin with the two-model agreement clause (§7.3). **Q1 is a live equivalence test at this budget.** Registered power (sd 0.0055 per run, 8 runs per cell at L ∈ {6, 8, 10}, 4 at L=12; referee simulation, 300 seeds): under the two-model agreement rule P(PASS | κ_dyn,∞ = 1.000) ≈ 0.2–0.37 and P(FAIL | κ_dyn,∞ = 0.977) ≈ 0.78–0.95, shape-dependent; without the agreement clause P(PASS | 1.000) ≈ 0.60–0.65 but the a/L versus a/L² intercepts differ by 0.005–0.009 (about the L=8 correction itself) and the bootstrap CI does not contain that difference, which is why the clause is required. |κ∞(i) − κ∞(ii)| is reported beside the token as a named systematic. The informative companion quantity is **S = κ_dyn(8; verdict-converged, cold) − κ_dyn(8; `kbulk_at_100k_legacy_return`, cold)**, paired by run, where the second term is the reference's own partial-window return at step 100000 (the anchor's object; the K_arr snapshot is reported alongside); H_pin requires S ≥ +0.015. The exact power table is produced by the frozen analyzer's `--power` mode and shipped with the freeze.
- **Q2 (arrangement dependence of the graph channel, including its fallback).** For each of Δ_bond, Δ_pop: is Arm A distinguishable from C2′? Because κ_geom and B_geom are identical, any difference is due to the spatial arrangement of the same bond histories, acting through the connectivity-dependent structural term. This is *not* a test of "the vortex constraint" as a mechanism.
- **Q3 (size stability), reported only.** Over L = 6–12, corr(1/L, L) = −0.98, so "settles" versus "drifts" is not identifiable by a two-parameter fit; Q3 is demoted to a **bounded-variation statement**: the bootstrap 95% CI of Δ(12) − Δ(6) for each of Δ_bond, Δ_pop, with the detectability measured by the frozen analyzer's power table (P(CI excludes 0) = 0.13 at zero drift, 0.73 at −0.02·L/16, 0.99 at −0.04·L/16; the v3 referee's ~50% estimate was superseded by the measurement). No token.
- **Priors.** Program: Q1 PASS, Q2 DISTINCT. Author: Q1 FAIL (P ≈ 0.9 if Δ ≈ −0.02 persists), S ≈ 0; Q2 DISTINCT for Δ_pop, uncertain for Δ_bond; f(12): ≈ 50% that fewer than 4 of the first 4 L=12 seeds converge under the wall cap (which would make Q1 INCONCLUSIVE by construction and trigger S3b); f(8): ≈ 40% on NOCONVERGE-L8 (0/24 at 100k; the eight slow zombies alone explain that and clear by ~150k steps; the unquantified risk is relabeling jumps as ~16 more zombies cross 1e-12 between 70k and 600k).

## 3. Grid and staging (reduced; conditional cells by flag only)

| Stage | Runs | Purpose |
|---|---|---|
| S0 identity | Arm A `--legacy` L=8 seed 42 r=5.893 ×3 (fresh processes); in-process `run_birth` ×3; one warm rerun; planted-convergence pair (tol 5e-2, driver vs reference) | identity, σ_rep, warm−cold, flag-branch equality |
| S1 anchor | 16 runs sequentially in one process in reference order (seeds 1–8 × r ∈ {5.892, 5.893}); plus 8 cold runs at r=5.893 | anchor gate; CACHE-SENSITIVE flag |
| S2 gate8 | verdict mode L=8 seeds 1–8 r=5.893, arms A and C2′ (16 runs: 8 per arm) — only flags inspected | f_A(8) gate |
| S3 verdict core | arms A and C2′: L=6 seeds 1–8 (16), L=10 seeds 1–8 (16), L=12 seeds 1–4 (8) | Q1, Q2, Q3 |
| S3b conditional | L=12 seeds 5–8 both arms **iff** either arm has < 4 verdict-converged among seeds 1–4 (flag-conditional, no value inspection); L=16 seeds 1–4 both arms **iff** f_A(12) ≥ 0.75 **evaluated after any seeds-5–8 fill** and median L=12 wall < 2700 s; the L=16 cell enters a fit iff all 4 runs are verdict-converged | fills cells by registered rule only |
| S4 secondary | Arm A L=8 seeds 1–4 r=5.905; uniform-random-phase L=8 seeds 1–4 | reported only |
| S5 Arm B | da1 co-evolution L ∈ {6, 8, 10}, seeds 1–4 | reported only |

Budget ≈ 19 core-hours core (≈ 2.5 h wall on 9 workers) plus conditional cells. Verdict mode: max_steps 600000, wall cap 5400 s, §4 guard. Seeds never re-rolled; crash → one rerun same seed, logged.

## 4. Convergence (guarded) — as v3 §4, with n_bulk tolerance max(1%, 2 bonds) and per-window graph-channel state recorded.

## 5. Gates — as v3 §5 with the planted-convergence pair required to agree on K_eq at the first flag to 1e-9, anchor gate on the sequential set (1.597 ± 0.009), CACHE-SENSITIVE flag if |warm − cold| > 0.009, gate8 f_A(8) ≥ 0.75.

## 6. Controls

- **C1 analyzer self-test, two parts (before freeze):**
  - *Logic tests* at per-run sd 5e-4 (rules, not power), **all planted flat in L** (no 1/L or 1/L² shape, so model selection cannot move the intercept): (a) Δ∞ = +0.004 → Q1-PASS; (b) Δ∞ = −0.020 → Q1-FAIL; (c) C2′ ≡ A + N(0, 1e-4) → Q2-INDISTINCT (both components); (d) case (a) with **f_A(10) = 3/8** → Q1-INCONCLUSIVE; (e′) Δ_bond,A − Δ_bond,C2′ = −0.015, Δ_pop equal → Q2bond-DISTINCT, Q2pop-INDISTINCT; (f) **Δ∞ = +0.0105 → Q1-PASS (κ 1.0070)**; **(g′) Δ∞ = 0 with κ_geom,∞ overridden to 0.975 → Q1-FAIL** (an analyzer testing Δ against 0 would PASS); (h) one synthetic run with explicit K_eq/K_geom arrays and B_dyn ≠ B_geom whose Δ_bond, Δ_pop, three-way split are checked against hand-computed values. Each required in 100% of 20 noise seeds.
  - *Power table* at sd 0.0055, 8 runs per cell (4 at L=12 core), 400 noise seeds, under the frozen §7 rule (two-model agreement, misfit clause, widening convention), for planted shapes flat, +0.3/L², +0.08/L; the readout's first paragraph quotes P(PASS | 1.000) and P(FAIL | 0.977): P(PASS), P(FAIL), P(INCONCLUSIVE) for κ_dyn,∞ ∈ {0.975, 0.985, 0.995, 1.000, 1.005}; P(Q2-DISTINCT) for offsets {0, 0.005, 0.010, 0.015}; P(bounded-variation CI excludes 0) for drifts {0, −0.02, −0.04}·L/16. Shipped with the freeze; no pass/fail criterion, disclosure only.
- **C2′** verdict null; **C2** uniform-random secondary; **C3** static check (driver κ_geom vs analyzer, 1e-6; C2′ equals A exactly); **C4** ring topology recorded; **C5** final-step vs converged; **C6** decomposition identity and three-way split; **C7 (new)** graph-channel state table per (arm, L).

## 7. Analysis and decision rule (frozen with the analyzer)

1. Per (arm, L): means and SEM of κ_dyn, κ_geom, Δ_bond, Δ_pop, Δ = Δ_bond + Δ_pop over verdict-converged runs; f(L); all-runs final-step values; three-way split; C7 table. Cells enter fits only with ≥ 4 verdict-converged runs.
2. Fit Δ̄_A(L) on (i) Δ∞ + a/L and (ii) Δ∞ + a/L²; χ²/dof each; bootstrap over runs within L (2000 resamples, numpy seed 20260903) → 95% percentile CI of Δ∞ for each model, with half-width h_boot. **Misfit clause:** if χ²/dof > 1 for a model, its h_boot is multiplied by sqrt(χ²/dof). **Widening convention:** half-width h = sqrt(h_boot² + u_geom²) with u_geom = 0.0012, applied to κ_dyn,∞ = Δ∞ + 0.9965 for each model. Held-out-only estimate on cells with L ≥ 10 with a fixed from the all-L fit (Δ∞ only). |κ∞(i) − κ∞(ii)| reported as a named systematic.
3. **Q1 (two-model agreement):** for each model m ∈ {i, ii}: verdict_m = PASS iff its widened CI ⊂ [0.990, 1.010]; FAIL iff its widened CI ∩ [0.990, 1.010] = ∅; else INCONCLUSIVE. **Q1 = PASS iff both models PASS; FAIL iff both models FAIL; INCONCLUSIVE otherwise**, or if any of L ∈ {6, 8, 10, 12} has < 4 verdict-converged Arm A runs. S with bootstrap CI always reported.
4. **Q2 (each component):** per L, bootstrap 95% CI of (mean_A − mean_C2′); DISTINCT iff CI excludes 0 with common sign at ≥ 3 of the sizes L ∈ {6, 8, 10, 12} having ≥ 4 converged runs in both arms; INDISTINCT iff CI ⊂ [−0.010, 0.010] at ≥ 3 of them; INCONCLUSIVE otherwise or with < 3 qualifying sizes. Precedence: DISTINCT is evaluated before INDISTINCT.
5. **Q3:** reported only — bootstrap CI of Δ(12) − Δ(6) per component; free-exponent fit reported.
6. Secondary: r = 5.905 cell; uniform-random C2; tier-2 fraction; dt-at-flip; Arm B; n_pruned, n_zombie, relabeling-jump count per run.

Terminal token: `KBULK-FSS-A-v4 | Q1-{PASS,FAIL,INCONCLUSIVE} | Q2bond-{DISTINCT,INDISTINCT,INCONCLUSIVE} | Q2pop-{…} | flags {CACHE-SENSITIVE?}`, or `KBULK-FSS-IDENTITY-FAIL` / `KBULK-FSS-ANCHOR-MISMATCH` / `KBULK-FSS-A-NOCONVERGE-L8`.

## 8. Honesty gates — as v3 §8, plus: the power table is part of the readout; Q1's low PASS power is stated in the first paragraph of the report; the §0.6 fallback finding is stated whether or not Q2 is DISTINCT.

## 9. What a perfect run can and cannot establish

It can establish: whether the cold, frozen-phase Shannon-CLR K-relaxation at r = 5.893 converges at 6× the historical budget; whether its bulk coupling moves from the 100k value (S); how the −2% deviation splits into per-bond shift and pruning selection; and whether the graph channel's structural term (mostly its disconnected-graph fallback) depends on the spatial arrangement of the same bond histories. It cannot establish that the dynamics selects 16/π² (geometry at r ≈ 5.9 supplies it, r was chosen by the target, K_BKT enters nowhere), cannot certify κ_dyn,∞ = 1 at this budget (PASS power ≈ 5%), and says nothing about the co-evolving protocol or about spectral steering on a connected graph.

## 10. Commands — as v3 §11 with `grid_v4.json`, stages `identity, anchor, gate8, verdict, verdict_cond, secondary, armb`, and `analyze_kbulk_fss.py --selftest` and `--power`.

## 11. Freeze contents — `FREEZE.json`: sha256 of kbulk_fss.py, run_kbulk_fss.py, analyze_kbulk_fss.py, run_arm_b.py, grid_v4.json, this file, Addendum A, the selftest output, the power table, git HEAD of both worktrees, timestamp.

## 12. Disposition of the v3 referee's items

| # | Severity | Disposition |
|---|---|---|
| 1 | fatal | Adopted: fit Δ per run; κ_geom,∞ = 0.9965 ± 0.0012 pinned from the static plateau; C1 split into logic tests + power table; PASS power disclosed; Q3 demoted to bounded-variation, reported only (§2, §6, §7). |
| 2 | major | Adopted: §0.6 fallback finding; per-window n_comp / λ₂ = 0 fraction / giant fraction / n_pruned; Q2 reworded (§0, §1, §2, C7). |
| 3 | major | Adopted: mechanism stated (verbatim copy, legacy bit-exact, verdict disables the reference stop; planted pair = equality test); n_bulk on K_arr with max(1%, 2) (§1, §4). |
| 4 | major | Adopted: r selection criterion stated (§0.1). |
| 5 | minor | Adopted: (g′) discriminating case; (h) explicit-array synthetic run (§6). |
| 6 | minor | Adopted: three-way split and percentiles; relabeling-jump risk registered (§1, §2). |
| cheaper version | — | Adopted: S3 core + flag-conditional S3b (§3). |

## 13. v4.1 changes (the five pre-freeze fixes of `PREREG_REFEREE_v4.md`, plus two text corrections from the rig referee: gate8 count 16 not 32; Q3 detectability quoted from the measured power table; no other section moved)

| Referee item | Change |
|---|---|
| 1 major | §6(d) planted at f_A(10) = 3/8 (4 of 8 would satisfy §7's ≥ 4 rule). |
| 2 major | Widening convention stated (sqrt(h_boot² + u_geom²), u_geom = 0.0012 = plateau half-range, κ_geom,∞ = midrange 0.9965); (f) re-planted at Δ∞ = +0.0105; all logic cases planted flat in L. |
| 3 major | Power disclosure recomputed under the v4 rule; Q1 stated as a live equivalence test; **two-model agreement clause** added to §7.3; |κ∞(i) − κ∞(ii)| reported as a named systematic; power table extended over planted shapes. |
| 4 major | Misfit clause: h_boot × sqrt(χ²/dof) when χ²/dof > 1. |
| 5 minor | S defined on `kbulk_at_100k_legacy_return` (the reference object), paired by run; snapshot reported alongside. |
| 6 minor | f_A(12) trigger evaluated after the seeds-5–8 fill; L=16 enters a fit iff all 4 converge; DISTINCT-before-INDISTINCT precedence; prior on f(12) registered. |

Known limitations logged, not fixed: a/L versus a/L² non-identifiability at this budget (handled by the agreement clause at a cost in power); L=12 wall-cap risk making Q1 INCONCLUSIVE by construction; Q1-PASS does not separate dynamics from geometry (§9).
