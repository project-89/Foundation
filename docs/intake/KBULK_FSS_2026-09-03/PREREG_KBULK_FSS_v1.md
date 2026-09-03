# PREREG — K_bulk finite-size scaling under the vortex-constrained Shannon-CLR fixed point (v1)

- Intake: `docs/intake/KBULK_FSS_2026-09-03/` (OPS-INTAKE front door; creditless; DEVELOPMENT tier)
- Author: Claude Fable 5.1 (`foundation-intake-scout`, session `20260903T200611Z-foundation-intake-scout-72a9460a`)
- Lead: Michael (orchestrator, OPS-INTAKE). The lead asked the reviewer to run the experiment the reviewer proposed, through the program's own protocol.
- Base spec: `docs/EXP_KBULK_FSS_SPEC.md` (2026-05-31, "NOT YET RUN"). This document supersedes it where they differ; every difference is listed in §9.
- Status: DRAFT until a FATAL-capable referee passes it; then FROZEN by content hash recorded in `FREEZE.json`. No verdict-scale run may be inspected before the freeze.

## 0. Why this experiment

The program's central claim is a substrate-agnostic, scale-invariant law. The nearest concrete, cheap, already-specced test of *scale* invariance inside the program is whether the bulk coupling selected by the living dynamics is size-independent and lands on the value the α chain needs, `K_bulk = z·K_BKT² = 16/π² = 1.62114`. Every saved artifact for this claim is `converged:false`, and the extrapolation to L→∞ rests on two sizes. This run lifts the step budget so that `converged` can actually flip, adds three held-out sizes, and fixes the object identity that the base spec left ambiguous.

## 1. Object identity (fixed here, because the base spec conflates two protocols)

Two different Python protocols both produce a number called `K_bulk`. They are different objects and give different numbers at L=8:

| Arm | Protocol | Phases | K dynamics | L=8 anchor on disk |
|---|---|---|---|---|
| **A (primary)** | "191 birth protocol": `experiments/lattice_theory/scripts/kbulk_at_crossing.py::run_birth` calling `184b_lt183_vortex_ring_g2_convergence.py` (`assign_vortex_ring_phases`, `assign_chiral_vortex_ring_phases`, `equilibrate_clr`, `shannon_clr_Kdot`) | **frozen** at the analytic chiral vortex-ring configuration after an adiabatic acoustic→chiral birth | Shannon-CLR relaxation of K only (bulk channel `η(R₀cosΔθ − 2λK)` + Fiedler channel `η·I_phase·S`), dead-bond pruning, adaptive dt | `K_bulk = 1.597 ± 0.009` (24 runs, all `converged:false` at 100k steps) — the number cited by `COHERENCE_FIRST_FOUNDATION.md:156` |
| **B (object-identity control)** | "da1 co-evolution": `papers/publication/coherence_lattice_alpha/scripts/da1_spontaneous_vortex.py` | co-evolving Kuramoto phases | Shannon-CLR K step interleaved with phase steps | `K_bulk = 1.268`, `converged:true` (`scripts/out/da1_spontaneous_vortex.json`) |

The claim under test is stated for Arm A, because Arm A is the source of the 1.597 anchor and of the L=8,10 extrapolation `K_∞ = 1.625`. Arm B is run at small L only to document that the claim is protocol-specific; its numbers enter no verdict.

**Metric (fixed):** `K_bulk` = mean of `K_eq` over bonds with `K_eq > 0.1`, where `K_eq` is the per-bond 2000-step window average returned by `equilibrate_clr` (identical to the reference). `k_eq_mean` over `K > 1e-3` is recorded for contrast only. The "0.83 ≠ 1.621" trap (`journal/theory/2026-03-06-kbulk-crossing-reconciliation.md`) is a metric mismatch; the metric is pinned here.

## 2. The dimensionless law under test

Define the dimensionless bulk coupling

    κ(L) := K_bulk(L) / (z · K_BKT²),   z = 4,  K_BKT = 2/π,   so  z·K_BKT² = 16/π² = 1.6211389

- **Collapse variable:** linear size L of the diamond-cubic lattice (`make_d_diamond_adjacency(3, L)`, N = 2L³ sites).
- **Universal parameters:** none free. z = 4 is the diamond coordination (selected, per `VISION.md`); K_BKT = 2/π is imported (the program's single `assumed` node). Both are inputs, not fitted. r (= η/λ) is a nuisance parameter restricted to the documented r* window.
- **Correction budget:** finite-size corrections modeled as κ(L) = κ∞ + a·L⁻² (primary); κ∞ + a·L⁻³ and κ∞ + a·L⁻² + b·L⁻³ as robustness fits. No other correction may be added after unblinding.
- **Calibration scales:** L = 6, 8 (the only sizes ever run before; L=8 must reproduce the anchor, §5).
- **Held-out scales:** L = 10, 12, 16. None has ever produced a converged number.

**H_pin (the program's claim):** κ∞ = 1 within the correction budget; equivalently the vortex-constrained CLR fixed point pins the bulk coupling at 16/π² independent of L.

**H_well (the program's own alternative, `COHERENCE_FIRST_FOUNDATION.md:114,165,188`):** the unconstrained bulk/Shannon CLR well sits at ⟨K⟩ ≈ 2.17–2.40 (κ ≈ 1.34–1.48); the 16/π² landing is a finite-L, finite-budget artifact and κ(L) rises with L once converged.

**Registered priors (for honesty, not for the verdict):** the lead's program predicts PASS. The author's prior is FAIL-or-INCONCLUSIVE, because the unconverged L=12 trend in the Python era already rose past 1.621 (`EXP_KBULK_FSS_SPEC.md` §1) and lifting a budget usually continues a drift rather than reversing it. Both priors are recorded so that neither can be claimed after the fact.

## 3. Grid (Arm A)

| Parameter | Value | Note |
|---|---|---|
| L | 6, 8, 10, 12, 16 | 16 required, 4 seeds × r=5.893 only (§3a) |
| seeds | 1, 2, 3, 4, 5, 6, 7, 8 | fresh; the anchor used 42–47 |
| r | 5.892, 5.893 | inside the documented window [5.891, 5.894]; r is pooled as a nuisance |
| η | 1.0 | so λ = 1/r |
| k_seed_val, dt, birth steps, prune thresholds, spec_interval, lobpcg | identical to `run_birth` | stages 0a/0b are called verbatim |
| final-stage `max_steps` | 600,000 (was 100,000) | the one change that lets `converged` flip |
| final-stage per-bond tol | 5e-3 | reference definition, unchanged |
| wall cap per run | 5400 s | a run that hits the cap is `converged:false`, never re-rolled |

3a. **L=16 budget rule.** L=16 runs 4 seeds (1–4) at r=5.893 only. If the first L=16 run exceeds 5400 s the cell is reported as `budget-exceeded` and the verdict uses held-out {10, 12} plus whatever L=16 runs finished; this does not by itself force INCONCLUSIVE.

Total: 4 L × 8 seeds × 2 r = 64 runs, plus 4 L=16 runs, plus controls (§6).

## 4. Convergence (what "converged" means here)

- **Tier-1 (verdict):** the reference criterion, unchanged — max over alive bonds of |ΔK_avg| between consecutive 2000-step window averages < 5e-3 — reached before `max_steps` and before the wall cap. This is exactly the flag that has never been `true`.
- **Tier-2 (robustness, recorded, not used for the verdict):** |Δ K_bulk| < 1e-4 across three consecutive windows.
- Every run records a trajectory of (step, K_bulk, K_alive_mean, n_alive, n_bulk, dt) every 2000 steps, plus `kbulk_at_100k` (the value the old budget would have reported).

## 5. Anchor gate (must pass before any verdict run is inspected)

- **Code identity:** in `--legacy` mode (max_steps=100000, reference convergence) the new driver calls the same functions with the same arguments as `run_birth`. For (L=8, seed=42, r=5.893) its `k_bulk_mean` must agree with an in-process rerun of `kbulk_at_crossing.run_birth` on the same machine to |Δ| < 2e-3 (in-process rerun rather than the saved JSON because the Fiedler solver's warm start may not be bit-reproducible).
- **Anchor reproduction:** the L=8 legacy-mode cell with seeds 1–8 × r ∈ {5.892, 5.893} must give mean K_bulk within [1.577, 1.617] (1.597 ± 0.020). If not: terminal token `KBULK-FSS-ANCHOR-MISMATCH`, stop, report; no verdict.

## 6. Controls (planted positives, planted negatives, wrong-sector null)

- **C1 analyzer self-test (planted, before any real data):** the frozen analyzer must return PASS on synthetic κ(L) = 1 + 0.6/L² + N(0, 0.004) with converged fraction 1; FAIL on κ(L) = 1.06 + 0.6/L² + N(0, 0.004); INCONCLUSIVE on the PASS input with converged fraction 0.5 at L=10. The self-test output is committed with the freeze.
- **C2 wrong-sector null:** L=8, seeds 1–4, r=5.893, legacy budget, with **random initial phases** instead of the vortex-ring phases (everything else identical). Documents that K_bulk without the vortex is a different number (`EXP_KBULK_FSS_SPEC.md` §3: "a dead vortex silently moves you to the wrong sector"). Enters no verdict.
- **C3 object-identity control (Arm B):** `da1_spontaneous_vortex.py` co-evolution at L = 6, 8, 10, seeds 1–4, default arguments; K_bulk recorded with the same metric. Enters no verdict.
- **C4 vortex-ring integrity:** every Arm A run records `check_ring_topology` (R_eff, collapsed flag). Runs with `collapsed = true` are reported and excluded from the verdict statistic; the count is part of the readout.

## 7. Analysis and decision rule (frozen with the analyzer)

1. Per L: κ̄(L) and SEM over **tier-1 converged, non-collapsed** runs, pooling r; per-r means also reported. Converged fraction f(L) reported for every L.
2. Primary fit: weighted least squares of κ̄(L) on L⁻² over all L with ≥ 1 converged run; κ∞ 95% CI by bootstrap over runs within each L (2000 resamples, percentile). Robustness: L⁻³ fit; L⁻² + L⁻³ fit; held-out-only fit on L ∈ {10, 12, 16}.
3. Decision (Arm A):
   - **PASS** iff f(L) ≥ 0.75 for every L ∈ {6, 8, 10, 12}, each held-out cell {10, 12} has ≥ 4 converged runs, the primary 95% CI contains 1.000, and its half-width ≤ 0.020.
   - **FAIL** iff f(L) ≥ 0.75 for every L ∈ {6, 8, 10, 12}, each held-out cell {10, 12} has ≥ 4 converged runs, the primary 95% CI excludes 1.000, sign(κ̄(L) − 1) is the same for all held-out L that have ≥ 4 converged runs, and |κ̄(12) − 1| > 3·SEM(12).
   - **INCONCLUSIVE** otherwise. An INCONCLUSIVE driven by f(L) < 0.75 is reported as "does not converge at this budget," which is itself the finding the base spec asked for.
4. Secondary (reported, no verdict): slope of κ̄ vs r within the window (prediction under H_pin: consistent with 0); tier-2 converged fraction; kbulk_at_100k vs converged K_bulk per run (how far the old budget was from convergence).

Terminal tokens: `KBULK-FSS-A-PASS`, `KBULK-FSS-A-FAIL`, `KBULK-FSS-A-INCONCLUSIVE`, `KBULK-FSS-ANCHOR-MISMATCH`.

## 8. Honesty gates

- No frozen bar is lowered and no seed is re-rolled after a run starts. A crashed run is re-run once with the same seed and the crash logged.
- All runs, including controls and budget-exceeded runs, are in the readout table. Nothing is dropped except `collapsed = true` runs, which are listed.
- The readout states the tier (DEVELOPMENT), grants no rung, claim, or packet credit, and is an intake artifact for `PHY-ALPHA-CHAIN` / `PHY-KBULK-ALGEBRA` custody to adjudicate.
- The analyzer, the driver, and this document are hashed in `FREEZE.json` before the first verdict-scale run is inspected; any later edit produces a v2 and a fresh referee.
- The author's prior (§2) is disclosed. The referee must be able to return FATAL.

## 9. Differences from `EXP_KBULK_FSS_SPEC.md`

| Base spec | This prereg | Why |
|---|---|---|
| New Rust binary composing `ShannonCLR` etc. | Python driver reusing the reference functions verbatim | The Rust `ShannonCLR::step` implements only the Fiedler channel (`dK = η·I_phase·S`), not the reference's bulk+Fiedler rule; a port would have changed the object. Timing at L=6 (91 s) and L=8 (~2 min) shows Python at 6× budget is tractable. |
| "living (Kuramoto + CLR + vortex)" | Arm A = frozen-phase 191 protocol; Arm B = co-evolution, control only | The anchor 1.597 comes from Arm A; the two protocols differ (1.597 vs 1.268 at L=8). |
| tol 1e-6 over 10k window | tier-1 = reference per-bond 5e-3 with lifted budget; tier-2 = scalar 1e-4 | The reference flag is the one that has never flipped; changing its definition would change the object. |
| λ grid of 4 | r ∈ {5.892, 5.893} | The 24-run table shows no r dependence beyond seed scatter; compute goes to L=16 instead. |
| `--emit-a1` r* flatness | dropped | Out of scope for this claim; a separate prereg if wanted. |

## 10. Commands (registered form)

    PY=/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python
    cd <monorepo worktree>/06_intelligence/coherence_lattice
    $PY experiments/fss/analyze_kbulk_fss.py --selftest                                  # C1, before freeze
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v1.json --stage anchor   # §5
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v1.json --stage verdict  # §3
    $PY experiments/fss/run_kbulk_fss.py --config experiments/fss/grid_v1.json --stage controls # §6 C2, C3
    $PY experiments/fss/analyze_kbulk_fss.py --runs experiments/fss/out/runs --out experiments/fss/out/summary.json

Outputs: `experiments/fss/out/runs/*.json` (one per run), `experiments/fss/out/summary.json`, `experiments/fss/out/REPORT.md`.
