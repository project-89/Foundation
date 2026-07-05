# CANON LOCK — the whole 2026-07-04/05 arc, every claim at its tier (2026-07-05)

**Read this page first.** It is the locked-in ledger of the free-energy/EP → Edge-Law → edge-memory arc:
every claim, the tier it legitimately sits at, the artifact that holds it, and what would move it. Nothing here
is promoted; taxonomy is law. Narrative + doc pointers: `STATE.md ★ LATEST`. Full LT index: `docs/LT_MAP.md`.

**TAXONOMY (never rounded up):**
**PROVEN** = Lean kernel node, axiom basis ⊆ blessed three, no sorry (machine-enforced by `ci/check.sh`) ·
**DERIVED** = composed on paper from labelled inputs (not machine-checked end-to-end) ·
**EMPIRICAL** = measured, provenance cited, cert-/prereg-enforced where noted ·
**SUGGESTED** = an observation in the data, not adjudicated ·
**HYPOTHESIS** = a named open link ·
**IMPORTED** = external constant taken, not derived · **OPEN/FRONTIER** = not established.

---

## A. The Edge-Law statics (K_BKT pinning, statics half)

| # | Claim | Tier | Artifact | What would change it |
|---|---|---|---|---|
| A1 | Band hot edge IS the BKT line: `R₀(K/D)=τ* ⟺ K/D=2/π` | **PROVEN** | `BandEdge.lean band_edge_is_KBKT` (R₀ injectivity, `R0Monotone.lean:215`) | a proof error in R₀ strict-monotonicity (none known) |
| A2 | Hot-edge noise pinned: `D_high=πK/2`, `β_edge=2/π` exactly | **PROVEN** | `BandEdge.lean band_edge_D_high`; cert `lt03_decalibration` (root=2/π to ~2e-15) | as A1 |
| A3 | τ*-coherent bond ⇒ `cos>0` (the PD-sign) | **PROVEN** | `BandEdge.lean tau_star_coherent_pos` (R₀(2/π)>0.3031) | as A1 |
| A4 | 1-D inequality-KKT w/ complementary slackness; interior ⇒ μ=0, boundary ⇒ μ=−f′/g′≥0 | **PROVEN** | `KKT.lean:72 kkt_stationarity_1d`, `:163 gibbs_kkt_stationarity` | a Lean regression (gate would catch) |
| A5 | CLR bulk flow REPELS from K_BKT: drift `+0.1192≠0`, slope `+0.1428>0` | **EMPIRICAL** (cert) | `certs/clr_repulsion/repel_cert.py:44–62` (PASS) | a different emergent budget r* (currently 6.92) |
| A6 | Operating point is a BOUNDARY optimum on the BKT line, `μ=+0.1192η>0` (constrained ascent, not attraction) | **DERIVED** (conditional statics) | composition A1·A4·A5 in `EDGE_LAW_PINNING_2026-07-04.md §7` | landing L2 (A13) makes it unconditional; a wrong sector (G2) rewrites `g` |
| A7 | α read AT the edge is mechanical, not anthropic (system LIVES on the edge) | **DERIVED** | `EDGE_LAW_PINNING §5 (d.3)`; skeleton `inv_R0_pow4_skeleton` PROVEN | falls with A6/L2 |
| A8 | `paper.tex:763` IS the Edge Law (α paper derived the same pinning informally) | **DERIVED** (role audit) | `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md §4` | re-reading finds a structural mismatch (none found) |
| A9 | `K_BKT = 2/π` | **IMPORTED** | Kosterlitz vortex-marginality / Nelson–Kosterlitz universal jump | deriving 2/π from nothing (keystone-2, open) |

## B. The free-energy / EP theorem layer

| # | Claim | Tier | Artifact | What would change it |
|---|---|---|---|---|
| B1 | "Gradient descent via entropy & free energy": `∂_K⟨L⟩_free = −∂_λ|₀⟨∂_K u⟩_nudged` | **PROVEN** | `FiniteTempEP.lean` (Gap 2); covariance face = LT-21 score identity + task cost | Lean regression |
| B2 | Information face `C=−log I₀+βR₀ = log2π−S_vM = zpe−β(1−R₀)`; `dC/dβ=βχ>0` | **PROVEN** | `ChannelCapacity.lean` | Lean regression; **note: KERNEL-REFUTES LT-78 Cor 9.2** |
| B3 | E1 STATE-half: clamped Kuramoto Hessian = grounded weighted Laplacian, PD under coherent weights | **PROVEN** | `GroundedLaplacian.lean grounded_quadform_posDef`, `kuramoto_coherent_critical_strict` | Lean regression |
| B4 | E1 TRAJECTORY half (dynamics always REACHES a coherent min) | **OPEN** (wire-don't-prove) | replaced operationally by the O(E) τ*-coherence gate | a universal reachability theorem (nice-to-have, not blocking) |
| B5 | Certified thermal-average estimator (LSI→mixing→error budget) | **DERIVED** (paper; house synonym PROVEN-PAPER) + cert | `STOCHASTIC_ESTIMATOR_CERT_2026-07-04.md`, `certs/langevin_estimator` (9/9) | — |
| B6 | LT-18 §7.3 LSI constant is FALSE as a global low-noise statement | **EMPIRICAL** (counterexample) | same doc (twisted-state counterexample; repaired local Bakry-Émery) | — (erratum propagated to parent registry) |

## C. EP-vehicle + harmonic-sector verdicts (the nulls)

| # | Claim | Tier | Artifact | What would change it |
|---|---|---|---|---|
| C1 | EP UNDERPERFORMS on the recurrent vehicle (BRANCH 4): held-out 0.637 < BPTT-oracle 0.720 ≫ zo 0.205 | **EMPIRICAL** (prereg NEGATIVE) | `EP_VEHICLE_VERDICT_2026-07-04.md` (prereg gate 4c68470) | the isolated-recurrence run (Next-action; predicts EP≈BPTT single-block) |
| C2 | Equilibrium gradient is EXACT: `cos(ĝ_EP, implicit)=1.0`; deficit CARRY-LOCALIZED to backprop-through-time | **EMPIRICAL** | same | — (theorem confirmed) |
| C3 | Cross-block gradient IS the adjoint = BACKPROP (cos=1.0); no-backprop conjecture REFUTED; carry memory = discrete basin flip (π₀), not smooth π₁ holonomy | **EMPIRICAL** (refuted-w-redirect) | `BRIDGE_TEST_2026-07-04.md`, `TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md` | the T>0 nonequilibrium correction (untested) |
| C4 | Harmonic memory does NOT form on generic/spin-glass coupling (ω-vehicle NULL-by-CHAOS; basin-credit-T NULL) | **EMPIRICAL** (NULL) | `HARMONIC_SECTOR_FRONTIER_2026-07-04.md` | clean limit cycles at CRITICALITY / structured learned-K (OPEN HYPOTHESIS, new prereg) |
| C5 | Criticality (K-side) ⊥ EP-viability (D-side); A9′ time-multiplexes D at fixed K | **DERIVED** + measured | `BAND_INTERSECTION_2026-07-04.md` (84a2d76) | — (HARD RULE: D_noise=1.5 never hosts an EP measurement) |

## D. The edge-memory verdicts (v2)

| # | Claim | Tier | Artifact | What would change it |
|---|---|---|---|---|
| D1 | **Column A — algebraic (scale-free) memory in a marginal critical (QLRO) phase on the 2D-XY reference** (β=1.12/1.30/1.60 POWER-MARGINAL 3/3) | **EMPIRICAL** (v2, CONFIRMED; frozen token, fresh seeds, cert-calibrated instrument) | `EDGE_MEMORY_V2_VERDICT_2026-07-05.md`; `experiments/ep_kuramoto/edge_memory_v2_results.json` | a calibration failure of the unbiased estimator (battery passed both directions) |
| D2 | **The durable-vs-differentiable tension is NOT a law** — the critical/QLRO phase carries durable+smooth+long memory (the third kind) | **EMPIRICAL** (consequence of D1) | same | falls only with D1 |
| D3 | v1's NULL was an INSTRUMENT ARTIFACT (biased ACF estimator manufactured a false negative) | **EMPIRICAL** (demonstrated end-to-end) | v2 verdict + `EDGE_ADJUDICATION_SPLIT_2026-07-05.md §POST-ROWS` | — |
| D4 | **Column B — bare-wall placement of 2/π un-vindicated:** β=2/π is disordered BULK (r=0.025); window onset ≈ lattice's own bare BKT β_c≈1.12 | **EMPIRICAL** (banked pre-rows a4dfd2c, CONFIRMED) | `EDGE_MEMORY_TEST_2026-07-05.md`; `EDGE_ADJUDICATION_SPLIT_2026-07-05.md` | — (bare vs renormalized is the point) |
| D5 | **Column B — universal jump AT the true edge** (Nelson–Kosterlitz): per-L crossings β*(L)=1.080/1.098/1.117/1.209 → β_c≈1.12, β·Υ̃(1.12)≈2/π | **SUGGESTED** (not certified) | v2 verdict §Column B; helicity leg under-equilibrated at L≥64 | **v3 clean helicity leg** (hardened equilibration, ≥3 seeds) = the single remaining measurement |

## E. The two open links (the α ↔ homeostat prize) + the standing keystones

| # | Claim | Tier | Artifact | What would change it |
|---|---|---|---|---|
| E1 (L1) | **[H-STIFF]:** frozen-PLM local `K_eff` = the vortex-free-energy stiffness `K` in `F(R)=(πK−2)ln(R/a)`, up to `O(x)` | **HYPOTHESIS** | `paper.tex:773`; `L1_STIFFNESS_SCOPING_2026-07-05.md` (~1% cold; O(1) hot/frozen-J); registry LT-187/LT-214 | the ρ=K_R/K_eff bench check (`L1_STIFFNESS §4.4`, arms A/B/C) |
| E2 (L2) | Dynamics half: the full 3-timescale loop CONVERGES to a KKT point of (P) (T-PD, μ-boundedness) | **HYPOTHESIS / FRONTIER** | `EDGE_LAW_PINNING §8`, UNIFIED G3/G5 | a genuine T-PD convergence proof (new mathematics) |
| E3 | The unification (CLR criticality ⟺ α's 2/π = one geometry-independent anchor) | **HYPOTHESIS** (two counted links) | scoped in `EDGE_ADJUDICATION_SPLIT §THE PRIZE` | bar: helicity jumps at 2/π (v3, FSS) AND E1+E2 Lean-green |
| E4 | z=4 dynamical selection (crystallization) | **OPEN/FRONTIER** | structural floor PROVEN (BravaisBound/CodimTwo/Simplex); prereg `KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md` | the frozen keystone run (falsifiers both ways) |
| E5 | Single-λ CLR self-tunes to exactly K_BKT | **REFUTED** | LT-214 (three independent lines; registry ✗) | — (what survives: vortex NECESSARY = PROVEN; K_bulk≈16/π² EMPIRICAL-conditional) |

---

## The standing guard (why this arc keeps getting deeper)

**"SAME VALUE, WRONG OBJECT" — 4 instances:** keystone F-form · holonomy-as-adjoint (C3) · U(1)-vs-SU(2) winding ·
2/π bare-vs-renormalized-jump (D4/D5). Before importing ANY number or word into a derivation, ask WHICH OBJECT it
is (bare/renormalized · form/instance · static/dynamic · counter/recorder). Every catch produced a deeper result
than the naive claim. **`K_BKT=2/π` stays THE import (A9); τ* = definitional identification; [H-STIFF] stays
HYPOTHESIS (E1); L2 / T-PD stays OPEN (E2). No tier on this page is promoted.**

*Enforcement: PROVEN rows are gated by `ci/check.sh` (axiom basis + no-sorry + rung-monotonicity, both negative
tests proven). EMPIRICAL rows carry a prereg/cert token. SUGGESTED/HYPOTHESIS/OPEN rows carry the named next
measurement. Every file cited above was verified on disk 2026-07-05.*

## Addendum (referee punch, 2026-07-05): the rigor-lock kernel nodes (77→81)
| claim | tier | artifact |
|---|---|---|
| F(R)=(πK−2)log(R/a): three regimes + K=2/π the UNIQUE marginal coupling (role: universal-jump condition; [H-STIFF] NOT proven here) | PROVEN (kernel) | `VortexMarginality.lean: vortex_marginality` |
| Binding regime StrictMono (F→+∞ content) | PROVEN (kernel) | `vortex_free_energy_binding` |
| KKT point + nonvanishing gradient ⇒ boundary-pinned, μ>0 (the composed Edge Law statics; hf′ CERT-supplied +0.1192η) | PROVEN (kernel, cert-conditional premise) | `edge_law_pinned` |
| Gaussian/QLRO amplitude core: charFun(gaussianReal 0 v)(1) = exp(−v/2) (lattice log-divergence stays DERIVED-paper) | PROVEN (kernel) | `qlro_amplitude` |

## Addendum 2 (2026-07-05, helicity v3): D5 upgraded SUGGESTED → EMPIRICAL-CONFIRMED
| claim | tier | artifact |
|---|---|---|
| **The Nelson–Kosterlitz universal jump sits at the reference lattice's OWN edge**: β_c^WM = 1.109 (vs standard ≈1.12), per-L β*(L) = 1.072/1.094/1.087/1.092 (stable, all four sizes usable), g_∞@β_c = 0.668 vs 2/π = 0.637 (within frozen tol, WM log-corrections at finite L), 20/168 cells censored by the stationarity gate (v2's noise class eliminated) | **EMPIRICAL — CONFIRMED (frozen token JUMP-AT-EDGE-CONFIRMED)** | `HELICITY_V3_PREREG_2026-07-05.md` (gate 053bda1) + `helicity_v3_results.json` |

**What this buys the RG bridge:** the TARGET SPAN is now measured fact — 2/π is physically present
at the transition, in the RENORMALIZED column, geometry-extrapolated (the universal jump). The
bridge's remaining burden is exactly L1 (does OUR substrate's coupling equal that renormalized
object — the SCHA-mechanism wave in flight) and L2 (does the loop converge to the wall). v2's
JUMP-ELSEWHERE is superseded-by-better-instrument (the stationarity gate + per-L/WM analysis);
the v2 frozen token stays in the record as fired.
