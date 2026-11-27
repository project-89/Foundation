# Opus Adversarial Referee Review & Resolution Ledger — Module 11 (`ZeroNNFrontierTheorems.lean`, E7 Frontier Formalization, 2026-11-27)

- **Branch / Worktree:** `feat/manifold-unification-e7-theorems` stacked cleanly off `feat/manifold-unification-lean` (`39543df4d`, untouched 10/10 PASS milestone)
- **Module Reviewed:** `Foundation/Rung0_Substrate/ZeroNNFrontierTheorems.lean` (2,223 lines, 26 `theorem` declarations, 26 `NodeMeta` nodes, 26 `#print axioms` checks, wired into `Foundation.lean` and `generated/registry.yaml`)
- **Referee Model:** Claude Opus (`claude -p --model opus --strict-mcp-config --mcp-config '{"mcpServers":{}}' --tools ""`, 3 independent adversarial rounds, zero rubber-stamping)
- **Compiler, Axiom & Anti-Drift Registry Gates (verified AFTER final v3 edit):**
  - `lake build Foundation.Rung0_Substrate.ZeroNNFrontierTheorems` → **`Built Foundation.Rung0_Substrate.ZeroNNFrontierTheorems (40s)`** (**0 errors, 0 warnings**)
  - `lake build Foundation` → **`Build completed successfully (8921 jobs).`**
  - `#print axioms` across all **26/26** registered declarations → strictly `[propext, Classical.choice, Quot.sound]` (**0 `sorryAx`**, **0 custom axioms**, **0 `sorry`**)
  - `lake env lean --run Tools/GenViews.lean` (matching `ci/check.sh` L113; `lake exe gen_views` also verified on v2) → **`gen_views OK — 2092 nodes; all proven nodes ⊆ allowlist, no sorry; rung-clean (no cross-rung leaks); root flags checked.`**
  - Mechanical parity: **26 theorems = 26 header entries = 26 `NodeMeta` = 26 `#print axioms` = 26 `generated/registry.yaml` entries**.

---

## Executive Scorecard Across All 3 Review Rounds

| Round | Version | Verdict | P0 | P1 | P2 | Summary |
|---|---|---|---:|---:|---:|---|
| Round 1 | v1 (25 nodes) | **CONDITIONAL** | **0** | 7 | 12 | Every Lean statement verified true and non-vacuous, 0 P0; 7 P1s covering retraction non-monotonicity past `1/a`, Family 1 moment vs. cumulant/uncentered naming, 2 redundant `hD` hypotheses, prose-vs-Lean alignment (including rank lower bound `D ≤ N`), stale count `21`, 4c `O(r)` equality iff, and 4c `r ≤ D` existence iff. |
| Round 2 | v2 (26 nodes) | **CONDITIONAL** | **0** | 2 | 13 | All **7/7** Round-1 P1s **RESOLVED** (plus `|gramAut G| = K!` tightness and nontrivial `D=2, r=1` Grassmann witness). Two 1-line P1s introduced in v2 prose/docstring (`N-1` degenerate `tangProj = 0` qualification in 2c-3 prose; `N-2` `frobSq (Q_Aᵀ Q_B) = 0` in 4c witness docstring), plus 3 evidence requests (`E-1`, `E-2`, `E-3`). |
| **Round 3 (Final)** | **v3 (26 nodes)** | **`PASS`** | **0** | **0** | **13** | **Unconditional PASS (`0 P0`, `0 P1`).** `N-1` and `N-2` resolved and kernel-verified (including new conjunct 4 in `retraction_first_order_ascent` and `frobSq (Q_Aᵀ Q_B) = 0` in `orthoProjector_nonvacuity_witness`), `E-2` and `E-3` satisfied, zero new P0/P1. |

---

## Complete Resolution Ledger (7 R1 P1 + 2 R2 P1 → **PASS** in Round 3)

| ID | Round / Sev | Finding Summary | Resolution in v2 / v3 | Status |
|---|---|---|---|---|
| **P1-1** | R1 P1 | "Monotone" ascent misnomer in 2c-3 (`retraction_first_order_ascent`): alignment `f(η)` has derivative `s(1 - aη)/(1 + η²s)^{3/2}`, decreasing past `η = 1/a` when `a > 0`; `ηa ≤ 2` is sufficient but not sharp. | Proved exact all-`η` derivative `s(1 - aη)/(√(1 + η²s))³`, specialization `s` at `η = 0`, sharp iff `f(η) > a ↔ η(a² - s) < 2a` (for `a > 0, η > 0, tangProj ≠ 0`), unconditional ascent for `a ≤ 0`, and sufficient bound `ηa ≤ 2`. | **RESOLVED (R2)** |
| **P1-2** | R1 P1 | Family 1 naming: proven identity is the second-order *moment* truncation (not second *cumulant* `‖M₂‖² - ‖μ‖⁴` or log-sum-exp `‖M₂‖² - μᵀM₂μ`), and `nematicCov` is *uncentered* (`M₂ = (1/N)∑ z_i z_iᵀ`), not mean-centered covariance. | Updated header, `HARD BOUNDARY`, docstrings, and `NodeMeta.title` across Family 1 to "second-order pairwise kernel moment expansion" and "uncentered empirical second-moment / nematic orientation tensor", explicitly noting agreement with cumulant / centered covariance iff `meanVec z = 0`. | **RESOLVED (R2)** |
| **P1-3** | R1 P1 | Two redundant `hD : 0 < D` hypotheses (`frobSq_traceless_pythagorean` holds at `D = 0` with `0/0 = 0`; `unit_sphere_nematic_isotropy_bound` derives `0 < D` from `hN` and `hz`). | Removed `hD` from both theorems; handled `D = 0` explicitly in `frobSq_traceless_pythagorean` and derived + exported `0 < D` in `unit_sphere_nematic_isotropy_bound`. | **RESOLVED (R2)** |
| **P1-4** | R1 P1 | Five prose-vs-Lean discrepancies: (a) trace identity unregistered; (b) `λ = ⟨g, z⟩` uniqueness unstated in 2b; (c) `0 < s ↔ tangProj ≠ 0` unstated in 2c-3; (d) `N ≥ D` rank bound unproven; (e) "repulsive" requires `γ ≥ 0` and "Lohe force" undefined. | (a) Added trace identity directly to `nematic_cov_frobSq_lower_bound`; (b) added `∀ lam, g = lam • z → lam = dot g z` to `tangProj_ascent_nonneg`; (c) added `0 < normSq (tangProj z g) ↔ tangProj z g ≠ 0` to `retraction_first_order_ascent`; (d) proved & registered `isotropic_nematicCov_requires_card_ge_dim` (`D ≤ N`); (e) qualified repulsive descent with `γ_m, γ_nem ≥ 0` and removed undefined "Lohe force" references. | **RESOLVED (R2)** |
| **P1-5** | R1 P1 | Stale section header count ("All 21 Headline Theorems") vs. actual count. | Updated header and `section RegisteredNodes` to exact count 26; verified 26/26 parity mechanically across theorems, header, `NodeMeta`, `#print axioms`, and `generated/registry.yaml`. | **RESOLVED (R2)** |
| **P1-6** | R1 P1 | Theorem 4c (`orthoProjector_grassmann_transfer_bound`) lacked full Grassmann equality characterization `P_A = P_B ↔ ‖Q_Aᵀ Q_B‖_F² = r ↔ ∃ R ∈ O(r), Q_B = Q_A R`. | Proved both equivalences directly inside `orthoProjector_grassmann_transfer_bound` (constructing `R := Q_Aᵀ Q_B ∈ O(r)` in the forward direction and applying `hgauge` in the reverse direction). | **RESOLVED (R2)** |
| **P1-7** | R1 P1 | Theorem 4c silently vacuous for `r > D` without existence iff `(∃ Q, Qᵀ Q = 1) ↔ r ≤ D`. | Upgraded `orthoProjector_nonvacuity_witness` to prove `(∃ Q : Matrix (Fin D) (Fin r) ℝ, Qᵀ * Q = 1) ↔ r ≤ D` (via injectivity of `Matrix.mulVecLin Q` and `LinearMap.finrank_le_finrank_of_injective`) plus a nontrivial `D = 2, r = 1` pair with `P_A ≠ P_B`, `‖P_A - P_B‖_F² = 2`, and documented the `r ≤ D` boundary in `HARD BOUNDARY`. | **RESOLVED (R2)** |
| **N-1** | R2 P1 | New v2 prose in 2c-3 claimed derivative turns negative for `η > 1/a` when `a > 0` without qualifying `tangProj z g ≠ 0` (counterexample `g = z` gives `s = 0, f' ≡ 0`) or scoping to `[0, ∞)`. | Added kernel-checked 4th conjunct to `retraction_first_order_ascent` proving `0 < a → tangProj z g ≠ 0 → 1 / a < η → f'(η) < 0`; qualified header, `HARD BOUNDARY`, and docstring with `tangProj z g ≠ 0`, `a > 0`, and `[0, ∞)`; updated `NodeMeta.title`. | **RESOLVED (R3)** |
| **N-2** | R2 P1 | `orthoProjector_nonvacuity_witness` docstring listed `frobSq (Q_Aᵀ Q_B) = 0`, which was not exported in the Lean statement. | Added `frobSq (Q_Aᵀ * Q_B) = 0` directly to `orthoProjector_nonvacuity_witness` (proved by `simp [frobSq, Matrix.mul_apply, Q_A, Q_B]`) and aligned header, docstring, and `NodeMeta.title` 1-to-1. | **RESOLVED (R3)** |

### Additional P2 Polish Applied Across Rounds 2–3
- Proved exact `|gramAut G| = K!` tightness (for `0 < m`) on the Euclidean Gram matrix witness in `domain_symmetric_gram_witness`.
- Removed unused `hN_ne` in `isotropic_nematicCov_requires_card_ge_dim` and changed "Exact rank lower bound" to "Rank lower bound" (P2-1).
- Clarified internal helper list in `HARD BOUNDARY` (`frobSq_nonneg`, `frobSq_add` instead of `frobSq_*`) to avoid clashing with registered `frobSq_traceless_pythagorean` (P2-4).
- Added direction condition `along k₁ - k₂ = u` in header and `HARD BOUNDARY` for rank-1 sharpness (P2-5).
- Cleaned up `NodeMeta.title` wording in 2c-3 and 2d-2 (P2-9) and noted the `|α|²` scaling of `gwQuadraticLoss` relative to uniform-weight GW (P2-10).

### Evidence Checks Verified in Round 3
- **E-1 (Public-Safety / IP Check):** Verified no IP-fence script exists in `ci/`; verified zero proprietary/held-IP compression terms (no KV, cache, bit-width, quantization, pruning, fold, etc.) appear in `ZeroNNFrontierTheorems.lean`. All 26 theorems are pure textbook finite-dimensional mathematics. (Opus noted under R3-2 that owner sign-off on public naming/method disclosure remains an organizational decision outside mathematical refereeing.)
- **E-2 (Cross-Reference to `PlatonicProcrustes`):** Verified `Foundation/Rung0_Substrate/PlatonicProcrustes.lean:455,647,993,1000` and `generated/registry.yaml:7574,7670` register both `orthogonal_procrustes_optimal` and `exists_orthogonal_procrustes_minimizer` as `kind: proven, sorry: false` with `[propext, Classical.choice, Quot.sound]`.
- **E-3 (Build Provenance & 26/26 Parity):** Verified fresh single-run module compile (`40s`, 0 errors, 0 warnings, 26 unique `#print axioms` lines at L2198–2223), root `lake build Foundation` (`8921 jobs`), `lake env lean --run Tools/GenViews.lean` (`2092 nodes`, allowlist-clean, rung-clean, root-flags checked), and exact 26/26 parity across theorems, header, `NodeMeta`, `#print axioms`, and `generated/registry.yaml`.

---

## Inventory of All 26 Proven & Registered Declarations (`Foundation.Rung0.ZeroNNFrontier`)

All 26 declarations have `rung := 0`, `kind := .proven`, `root := .mathematics`, `imports := []`, `sorry: false`, and transitive axiom basis strictly `[propext, Classical.choice, Quot.sound]`:

### Theorem Family 1 — Second-Order Pairwise Kernel Moment Expansion & Nematic Uniformity (7 nodes)
1. `infonce_second_order_eq_mean_plus_nematic`
2. `frobSq_traceless_pythagorean`
3. `nematic_cov_frobSq_lower_bound`
4. `unit_sphere_nematic_isotropy_bound`
5. `isotropic_nematicCov_requires_card_ge_dim`
6. `antipodal_basis_isotropic_equilibrium_witness` *(non-vacuity & global minimum witness for `N = 2D`)*
7. `nematic_mean_uniformity_directional_deriv`

### Theorem Family 2 — Frozen-Bath Online Insertion, Sphere Retraction & Matrix Lipschitz Stability (9 nodes)
8. `tangProj_orthogonal`
9. `tangProj_ascent_nonneg`
10. `retraction_normSq_ge_one`
11. `retraction_on_sphere`
12. `retraction_first_order_ascent`
13. `frozen_bath_zero_anchor_drift`
14. `frozen_bath_retracted_query_persistence`
15. `nystrom_operator_lipschitz`
16. `nystrom_lipschitz_rank1_sharp` *(sharpness witness)*

### Theorem Family 3 — Discrete Gauge-Symmetry Obstruction for Unsupervised Metric Alignment (5 nodes)
17. `gramAut_subgroup`
18. `block_domain_swap_obstruction`
19. `domain_symmetric_gram_witness` *(Euclidean Gram matrix witness with exact `|gramAut G| = K!` tightness)*
20. `one_anchor_per_domain_breaks_swap_symmetry`
21. `domain_separated_anchors_prevent_cross_domain_leakage`

### Theorem Family 4 — Cross-Modal Orthogonal Alignment Composition & Grassmann Projector Bounds (5 nodes)
22. `ortho_preserves_frobSq`
23. `frob_triangle_bound`
24. `cross_modal_procrustes_transfer_bound`
25. `orthoProjector_grassmann_transfer_bound`
26. `orthoProjector_nonvacuity_witness` *(exact `(∃ Q, QᵀQ = 1) ↔ r ≤ D` iff + nontrivial `D = 2, r = 1` pair)*

---

## Carried-Forward Optional Polish Items (13 P2, Non-Blocking)

Recorded verbatim for completeness without modifying the audited v3 artifact:
- **Carried from Round 2 (8):** naming residue (`infonce_*` / `nematicCov` identifiers retained per task API, P2-2); "Spherical" in Family 1 section titles (P2-3); exporting explicit `G_in, G_out` formulas in `domain_symmetric_gram_witness` (P2-6); generalizing nontrivial Grassmann pair to `0 < r < D` (P2-7); Part 1 of 3C derivable from Part 2 for `K ≥ 1` (P2-8); structural nature of `frozen_bath_zero_anchor_drift` (P2-11); `Subgroup` field restatement in 3A conjuncts 1–3 (P2-12); optional `N ≥ D + 1` zero-mean isotropic theorem (P2-13).
- **Noted in Round 3 (5):** optional explicit non-monotonicity / constant-curve conjuncts in 2c-3 (R3-1); explicit public-release owner sign-off & reproducible term-list grep (R3-2); minor `NodeMeta.title` notation polish (`a, s` definitions and `Matrix` type in 4c title, R3-3); `R ↦ Rᵀ` convention note linking `PlatonicProcrustes.orthogonal_procrustes_optimal` (R3-4); full `ci/check.sh` run prior to main merge (R3-5).

---

**Final Independent Claude Opus Verdict (Round 3):** **`VERDICT: PASS (0 P0, 0 P1, 13 P2)`**
