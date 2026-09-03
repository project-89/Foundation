# PREREG — K_bulk finite-size scaling, v3: per-bond shift versus population selection under the frozen-phase Shannon-CLR fixed point

- Intake: `docs/intake/KBULK_FSS_2026-09-03/` (OPS-INTAKE front door; creditless; DEVELOPMENT tier). Monorepo experiment id `EXP-LT-218`.
- Author: Claude Fable 5.1 (`foundation-intake-scout`, session `20260903T200611Z-foundation-intake-scout-72a9460a`).
- Supersedes v2 after `PREREG_REFEREE_v2.md` (one fatal, five major, two minor; dispositions §12). v1 was killed by `PREREG_REFEREE_v1.md`. Both referee reports are part of this intake.
- Status: DRAFT until a fresh FATAL-capable referee passes it; then FROZEN by content hash in `FREEZE.json`.

## 0. Findings established before any dynamics (carried from v2 §0, verified twice)

1. **The target is built into r.** `paper.tex:777-789`: "r* is not independent — it is determined by K_bulk = 16/π² through the CLR equilibrium on the chiral vortex phase profile" (bisection to r* → 5.905; the da₁ = 0 crossing r = 5.893 is "within 0.2%"). Selection budget for r, stated here because no earlier document states it: `out/da1_vs_kbulk_L8.log` shows six da₁ = 0 crossings with K_bulk from 1.17 to 1.96; r = 5.893 was one choice among them.
2. **The static per-bond fixed point on the frozen chiral-ring profile already gives κ_geom ≈ 0.985–1.005 at every L from 6 to 32** (table in v2 §0; `scratchpad/geom_kstar2.py`). K_BKT enters this protocol nowhere.
3. **Uniform random phases give the same static number** (K*_bulk 1.59–1.61).
4. **At L=8 the dynamic anchor (1.597, 374 ± 2 bulk bonds) and the static baseline (1.629, 554 bulk bonds) are means over different bond sets.** The static K* distribution is broad (5th percentile 0.74, median 1.78, max 2.10); the top 374 static bonds average 1.916. So the −2% difference is an unmeasured mixture of a per-bond shift and a selection effect. This is the k_eq-versus-k_bulk scar in a new coat (`journal/theory/2026-03-06-kbulk-crossing-reconciliation.md`), and it is what v3 measures.

## 1. Object identity

- **Arm A (primary):** the 191-birth frozen-phase Shannon-CLR protocol, `kbulk_at_crossing.py::run_birth` stages 0a/0b verbatim; stage 0c with the budget lifted and the guard of §4. Phases frozen at `theta_chiral`; R_ring = nn·L/4; r = 5.893; η = 1; λ = 1/r. One process per run; the module-level Fiedler cache starts empty for every run (the 24-run anchor carried it across runs; the referee estimates < 10% chance this breaks the anchor gate, and expects scatter rather than bias).
- **Anchor:** `out/kbulk_at_crossing_L8.json`, 1.5971 ± 0.0089 (sd), n_bulk 374.4 ± 2.4, all `converged:false` at 100k. The 1.625/1.638 numbers in `paper.tex:700-703` are a different run family and are not attributed to Arm A.
- **Bond populations (recorded per run):** B_dyn = {K_eq > 0.1}; B_geom = {K_geom > 0.1}; |B_dyn ∩ B_geom|; n_killed_on_birth (bonds with cos < 0 at any birth step, hence prunable); n_zombie (0 < cos ≤ 4/r, decaying but never pruned).
- **Metrics (per run, all dimensionless by 16/π²):**
  - κ_dyn = mean_{B_dyn} K_eq / (16/π²) (the reference metric).
  - κ_geom = mean_{B_geom} K_geom / (16/π²), K_geom from the reference solver `solve_clr(cosΔθ, r)` on the run's own frozen phases (`184b:295`).
  - **Δ_bond = mean_{B_dyn}(K_eq − K_geom) / (16/π²)** — same bonds, same values: the per-bond dynamical shift.
  - **Δ_pop = [mean_{B_dyn} K_geom − mean_{B_geom} K_geom] / (16/π²)** — the selection term.
  - Identity: κ_dyn − κ_geom = Δ_bond + Δ_pop (exact, checked per run to 1e-12).
- **C2′ (verdict null, new):** the same protocol with the bond-cosine array permuted by one seeded permutation applied identically at stages 0a, 0b, and 0c. The dynamics consumes only `cos_dth`, so C2′ has exactly the same κ_geom and B_geom as Arm A while all spatial structure (ring, cores, Fiedler geometry) is destroyed. This is the matched null. Uniform-random phases (v2's C2) become a secondary, reported control.
- **Arm B (da1 co-evolution):** separate table, own weaker flag, no verdict use.

## 2. Questions, hypotheses, registered priors

- **Q1 (α-chain step, properly posed):** is the verdict-converged κ_dyn,∞ within δ = 0.010 of 1? Registered expectation: **Q1-FAIL is the likely outcome** — per-cell SEM ≈ 0.002 and the anchor sits at κ = 0.985, twelve SEM below 1; PASS requires the extra 500k steps to move L=8 by ≥ +0.015. The informative quantity is therefore **S = κ_dyn(8; verdict-converged) − κ_dyn(8; instantaneous at 100k)**; H_pin needs S ≥ +0.015, H_dyn predicts |S| < 0.005. κ_geom,∞ carries its own model uncertainty (0.995–1.003 across fit forms; L = 24, 32 still oscillate ±0.002) which is added in quadrature to the κ_dyn,∞ CI.
- **Q2 (does spatial structure matter?):** is Δ_bond(L) for Arm A distinguishable from Δ_bond(L) for C2′, and likewise Δ_pop? Because κ_geom is identical by construction, any difference is due to spatial structure alone.
- **Q3 (is the dynamical channel size-stable?):** do Δ_bond(L) and Δ_pop(L) each settle, i.e. is a constant-plus-fixed-power model adequate over L = 6–12 (and 16 if it converges)?
- **Priors.** Program: Q1 PASS, Q2 DISTINCT, Q3 CONVERGED. Author: Q1 FAIL (S ≈ 0), Q2 DISTINCT for Δ_pop (pruning follows the ring geometry) and uncertain for Δ_bond, Q3 uncertain; **f(8) prior: the flag has never fired (0/24 at 100k; none at 200k in `da1_vs_kbulk_L8.log`), so the author assigns ≈ 40% to `KBULK-FSS-A-NOCONVERGE-L8`**.

## 3. Grid and staging

| Stage | Runs | Purpose |
|---|---|---|
| S0 identity | Arm A `--legacy` (100k), L=8, seed 42, r=5.893 ×3 separate processes; in-process `run_birth` ×3; **plus one planted-convergence pair** with tol loosened to 5e-2 so the flag fires in both implementations, comparing K_eq at the first flag | code identity, σ_rep (may be exactly 0), and exercise of the flag branch |
| S1 anchor | Arm A `--legacy`, L=8, seeds 1–8, r ∈ {5.892, 5.893} (16) | anchor gate |
| S2 gate8 | verdict mode, L=8, seeds 1–8, r=5.893: Arm A, C2′ (32); values are **not inspected** beyond the converged flags before S3 launches | f_A(8) gate |
| S3 verdict | verdict mode, Arm A and C2′, L ∈ {6, 10, 12} × seeds 1–8 (48); L=16 × seeds 1–4, both arms (8) | Q1–Q3 |
| S4 secondary | Arm A L=8 seeds 1–4 r=5.905 (4); uniform-random-phase C2 L=8 seeds 1–4 (4) | reported only |
| S5 Arm B | da1 co-evolution L ∈ {6, 8, 10}, seeds 1–4 | reported only |

Verdict mode = `--legacy` plus: max_steps 600000, wall cap 5400 s, the §4 guard, read-only logging. Seeds never re-rolled; a crash is rerun once with the same seed and logged. L=16 is registered as likely to hit the cap; that does not force INCONCLUSIVE.

## 4. Convergence (guarded)

- Reference tier-1 flag unchanged (max over alive bonds |ΔK_avg| < 5e-3 between consecutive 2000-step window averages; burn-in 1000).
- **verdict-converged** iff the flag fires on window w, fires again on window w+1, **each of windows w−1, w, w+1 has Σdt ≥ 10** (dt_max window = 40, dt_min window = 0.2), and n_bulk(K_arr) changes by ≤ 1% between windows w−1 and w+1. K_eq for a verdict-converged run is the confirming window's average. Recorded: dt_at_flip, step_at_flip, step_at_confirm, Σdt per window, n_bulk per window.
- Trajectory every 2000 steps via a read-only hook: step, K_bulk (instantaneous), K_alive_mean, n_alive, n_bulk, dt, Σdt. `kbulk_at_100k` instantaneous, labeled.

## 5. Gates

- **Identity:** |driver − reference| ≤ max(2e-3, 3σ_rep) on k_bulk_mean, n_alive, n_bulk agreeing exactly if σ_rep = 0; planted-convergence pair agrees on K_eq at first flag to 1e-9. Failure → `KBULK-FSS-IDENTITY-FAIL`.
- **Anchor:** S1 mean within 1.597 ± 0.009. Failure → `KBULK-FSS-ANCHOR-MISMATCH` (named likely cause: per-process cache).
- **gate8:** f_A(8) ≥ 0.75 (verdict-converged). Failure → `KBULK-FSS-A-NOCONVERGE-L8`; S3 does not run; everything is reported.

## 6. Controls

- **C1 analyzer self-test (before freeze), planted with per-run noise sd 0.0055 in κ, 8 runs per cell (4 at L=16), over ≥ 100 noise seeds, each planted verdict required in ≥ 95% of seeds:** (a) κ_dyn = 1.004 + 0.3/L², C2′ Δ_bond offset −0.015 → Q1-PASS, Q2-DISTINCT, Q3-CONVERGED; (b) κ_dyn = 0.980 + 0.3/L² → Q1-FAIL; (c) C2′ ≡ A + N(0, 0.001) → Q2-INDISTINCT; (d) case (a) with f_A(10) = 0.5 → Q1-INCONCLUSIVE; (e) Δ_bond = −0.02·L/16 → Q3-NOT-CONVERGED; **(f) Δ∞ = +0.012 with κ_geom,∞ = 0.996 → Q1-PASS (κ_dyn,∞ = 1.008); (g) Δ∞ = −0.008 → Q1-INCONCLUSIVE (κ 0.988, CI straddles 0.990); (h) L⁻¹-shaped data → Q1 decided under the L⁻¹ model by χ² selection.** An analyzer that tests Δ∞ against 0 instead of κ_dyn,∞ against 1 must fail (f)/(g).
- **C2′ shuffled-cos:** verdict null (§1). **C2 uniform-random:** secondary (S4).
- **C3 static check:** driver κ_geom vs the analyzer's standalone static computation to 1e-6; `solve_clr` vs the bisection solver to 1e-9 on sampled bonds.
- **C4 ring topology:** recorded, not a gate.
- **C5 final-step vs converged:** all-runs final-step κ_dyn next to the converged-only statistic; flag if per-L means differ by > 2·SEM.
- **C6 decomposition identity:** κ_dyn − κ_geom = Δ_bond + Δ_pop per run to 1e-12; overlap |B_dyn ∩ B_geom| / |B_dyn| reported per L.

## 7. Analysis and decision rule (frozen with the analyzer)

1. Per (arm, L): means and SEM of κ_dyn, κ_geom, Δ_bond, Δ_pop over verdict-converged runs; f(L); all-runs final-step values. A cell enters a fit only with ≥ 4 verdict-converged runs.
2. Fits (for κ_dyn, Δ_bond, Δ_pop separately, Arm A): (i) c∞ + a/L, (ii) c∞ + a/L²; χ²/dof each; primary = lower χ²/dof, tie → (i). Free exponent p ∈ [0.5, 3] fitted and **reported only**. Bootstrap over runs within L (2000 resamples, numpy seed 20260903) → 95% percentile CIs. Held-out-only estimate on {10, 12, 16}: with a fixed from the all-L fit, c∞ only (0-dof-safe).
3. **Q1:** PASS iff CI(κ_dyn,∞) ⊕ κ_geom,∞ model uncertainty ⊂ [0.990, 1.010]; FAIL iff that CI ∩ [0.990, 1.010] = ∅; INCONCLUSIVE otherwise or if any L ∈ {6, 8, 10, 12} has < 4 verdict-converged Arm A runs. S reported with its CI regardless.
4. **Q2 (each of Δ_bond, Δ_pop):** DISTINCT iff the 95% CI of (Δ_A − Δ_C2′)(L) excludes 0 with a common sign at ≥ 3 of the 4 sizes L ≤ 12 that have ≥ 4 converged runs in both arms; INDISTINCT iff that CI ⊂ [−δ, δ] at ≥ 3 of 4 (equivalence, not failure-to-detect); INCONCLUSIVE otherwise or with < 3 qualifying sizes.
5. **Q3 (each of Δ_bond, Δ_pop):** CONVERGED iff the primary fixed-p model has χ²/dof ≤ 2 and |a·16⁻ᵖ| ≤ δ; NOT-CONVERGED iff χ²/dof > 2 for both fixed-p models, or the drift is monotone across L = 6, 8, 10, 12 with |Δ(12) − Δ(10)| ≥ |Δ(8) − Δ(6)|; INCONCLUSIVE otherwise.
6. Secondary, reported: r = 5.905 cell; uniform-random C2; tier-2 fraction; dt-at-flip distribution; Arm B table; n_killed_on_birth and n_zombie per L.

Terminal token: `KBULK-FSS-A-v3 | Q1-{PASS,FAIL,INCONCLUSIVE} | Q2bond-{…} | Q2pop-{…} | Q3bond-{…} | Q3pop-{…}`, or `KBULK-FSS-IDENTITY-FAIL` / `KBULK-FSS-ANCHOR-MISMATCH` / `KBULK-FSS-A-NOCONVERGE-L8`.

## 8. Honesty gates

- §0 is reported regardless of the verdict.
- No bar is lowered after freeze; a v4 requires a fresh referee. Every run is in the readout.
- DEVELOPMENT tier; no rung, claim, or packet credit. Custody: `PHY-ALPHA-CHAIN` / `PHY-KBULK-ALGEBRA`.
- Both priors are disclosed, including the author's 40% on non-convergence at L=8.
- The two referee reports, with their FATAL verdicts, ship with the intake.

## 9. What a perfect run can and cannot establish (registered)

It can establish, EMPIRICAL-conditional, whether frozen-phase Shannon-CLR K-relaxation at the chosen r = 5.893, run to its own convergence flag, lands within 1% of 16/π² for L = 6–12; whether the −2% deviation seen at 100k is a per-bond shift or a pruning-selection effect; and whether either differs from a null with identical geometry and no spatial structure. It cannot establish that the dynamics selects 16/π² (geometry at r ≈ 5.9 supplies it and K_BKT enters nowhere), nor scale invariance beyond a factor 2 in L, nor anything about the co-evolving protocol.

## 10. Budget

As v2 §9: ≈ 45 core-hours with C2′ doubled, ≈ 5–6 h wall on 9 workers; L=16 likely capped.

## 11. Commands

    PY=/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python
    cd <monorepo worktree>/06_intelligence/coherence_lattice
    $PY experiments/fss/analyze_kbulk_fss.py --selftest
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v3.json --stage identity
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v3.json --stage anchor
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v3.json --stage gate8
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v3.json --stage verdict
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v3.json --stage secondary
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v3.json --stage armb
    $PY experiments/fss/analyze_kbulk_fss.py --runs experiments/fss/out/runs --out experiments/fss/out/summary.json

`grid_v3.json` and the v3 self-test cases are to be written before freeze; the freeze hashes them.

## 12. Disposition of the v2 referee's items

| # | Severity | Disposition |
|---|---|---|
| 1 | fatal | Adopted: Δ_bond / Δ_pop decomposition, populations recorded, n_bulk stability in the guard, Q2/Q3 stated per component (§1, §4, §7). |
| 2 | major | Adopted: Q1 registered as expected FAIL; S defined; κ_geom,∞ uncertainty in quadrature; r selection budget stated (§0, §2). |
| 3 | major | Adopted: C2′ shuffled-cos is the verdict null; uniform-random secondary; INDISTINCT is an equivalence test; < 3 sizes → INCONCLUSIVE (§1, §7.4). |
| 4 | major | Adopted: free p reported only; NOT-CONVERGED by χ² or monotone-drift rule; held-out fallback with a fixed (§7.2, §7.5). |
| 5 | major | Adopted: Σdt ≥ 10 on each of three windows; K_eq = confirming window; planted-convergence identity pair (§3, §4, §5). |
| 6 | major | Adopted: C1 cases (f), (g), (h); ≥ 100 noise seeds; ≥ 95% (§6). |
| 7 | minor | Adopted as stated expectation (§1). |
| 8 | minor | Adopted: grid_v3 to be written before freeze; f(8) prior; S2 non-inspection (§2, §3, §11). |
| v1-9 residual | — | Adopted: identity check now exercises the flag branch (planted-convergence pair). |
