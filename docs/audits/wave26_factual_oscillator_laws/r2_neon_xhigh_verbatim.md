# Wave 26 Cold-Start Lean 4 R2 Referee Report (`Neon xhigh`)

- **Worktree / Commit:** `/Users/parzival/workspace/oneirocom/project89/wt-wave26-factual-oscillator-laws` · `exp/wave26-factual-oscillator-laws` @ `2badfd85804fd73ff5e6361427810431e6045728`
- **Module:** `Foundation/Rung0_Substrate/FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean` (2,531 lines; 5 registered Rung-0 `.proven` `.rooted` theorems)
- **Diff Footprint:** `78f7df66e..2badfd858` modifies 2 files (+830 / −463); `main..HEAD` modifies strictly 3 files (`Foundation.lean` +1, Wave-26 `.lean` +2,531, `generated/registry.yaml` ±42) — zero frozen Wave 24/25 files touched. Worktree strictly clean before and after audit.

---

## 1. Verdict

**`APPROVE`**

---

## 2. Issue Tally

**`0 Blockers / 0 Substantials / 0 Minors` (`0B / 0S / 0m`)**

---

## 3. R1 Closure Verification Table

### R1 Opus 5.5 xhigh Findings (`S1–S2, m1–m9`)

| R1 ID | Summary | Status | R2 Verification Evidence (`2badfd858`) |
|---|---|---|---|
| **Opus S1** | Thm 4(b3)/(c): Anti-symmetric "eigenvalue" off by factor of 2 (`-4(1-γ)μ/(1+γ)` vs `-2(1-γ)μ/(1+γ)`) | **CLOSED** | Exact eigenvalue `-2 * (1 - γ) * μ_shared / (1 + γ) < 0` proved on `vAnti3 = ![1, -1, 0]` in `slCompJac_eigenbasis` (L1710) and Thm 4(b3) (L1876–1877); Thm 4(c) witness updated to `-(2 / 3 : ℝ)` via actual `HasDerivAt` (L1900–1903); synced across SCOPE (L165), docstring (L1759), `NodeMeta` (L2521), and `generated/registry.yaml` (L4587). Zero residual `-4*` hits in file or registry. |
| **Opus S2** | Thm 4(b3): "Full 3D linear stability" claimed but only 3 scalar directional projections proved (6 off-block Jacobian entries missing) | **CLOSED** | Complete 3×3 Jacobian `slCompJac` defined (L1453–1456) and proved as exact directional derivative `∀ (v : Fin 3 → ℝ) (i : Fin 3), HasDerivAt ... (slCompJac μ_shared μ₃ γ v i) 0` (L1869–1871, covering all 9 partial derivatives); explicit spanning decomposition `u = ((u 0 + u 1)/2) • vSym3 + ((u 0 - u 1)/2) • vAnti3 + (u 2) • vTrans3` and all 3 vector eigenvector equations proved (L1873–1880); scoped explicitly to the real 3-mode amplitude manifold (zero-phase invariant manifold of `slCanonFlow + inhForce`, L161–168). Live Probe `R2-P1` confirms `slCompJac` equals the exact Fréchet derivative `HasFDerivAt` on `Fin 3 → ℝ`, and Probe `R2-P2` verifies pairwise orthogonality & nonzero norms of `(vSym3, vAnti3, vTrans3)`. |
| **Opus m1** | Thm 1(b)(i): Unused `1 ≤ p` hypothesis; `p = 0` degeneracy belongs on off-episode bound | **CLOSED** | Unused `1 ≤ p` removed from 1(b)(i) (L535–538, L642–643); load-bearing `1 ≤ p → 0 < lam → capPenalty p lam u_conf V < 0` added in 1(b)(ii) (L545, L649–651) with `p = 0` degeneracy explicitly documented (L115–116, L519, L2500). Probe `R2-P3` confirms `capPenalty 0 4 = 0` vs `capPenalty 1 4 < 0`. |
| **Opus m2** | Thm 4(b1): Unused `0 < α_Q`, `dip_n < dip_v`, tautological `hflip`, unconnected `Q₂` and `λ` | **CLOSED** | Defined `clauseCritCharge` (L1419–1420); proved `0 < Q_crit` and universal iff `clauseEffScore α_Q Q E_v dip_v < clauseEffScore α_Q Q E_n dip_n ↔ Q_crit < Q` (L1800–1801, L1973–1982) using `0 < α_Q` and `dip_n < dip_v` load-bearingly (Probe `R2-P5` confirms counterexample at `α_Q = -2`); wired `Q₂ = lam * Q₁` directly into Turn-2 leaky persistence (`Q_crit < Q₂`, L1822–1829) AND Turn-2 leaky recovery (`Q₂ < Q_crit`, L1831–1834) inside `loheRHS`, witnessed concretely at `lam = 3/4` vs `lam = 1/4` in 4(c) (L1884–1891). |
| **Opus m3** | Thm 5: Empty for `k > D` (`σ ≠ 0`) undisclosed; "Coherence-weighted", "Variance", "Procrustes" labels exceed Lean | **CLOSED** | Generalized 5(b)–(c) to arbitrary weights `w : Fin k → ℝ` (`∑ w = 1`, interior convex `0 ≤ w_r < 1`) using `weightedMean w`, proving `‖weightedMean w x - s‖² = σ² * ∑ w_r²`, strict `< σ²` beating, and Cauchy–Schwarz optimality `1/k ≤ ∑ w_r²` (equality iff `w_r = 1/k`, attained by `empMean`), plus concrete `D = 2, k = 2` witness (`![1/2, 1/2]` → `1/2` vs `![3/4, 1/4]` → `5/8 < 1`). Rewrote titles/SCOPE/docstrings/`NodeMeta` to "Convex-Weighted Squared-Error Denoising" and "Orthogonal Linear-Isometry Re-Basing Invariance", explicitly disclosing `k ≤ D` satisfiability for `σ ≠ 0` (L180–182, L2284, L2528), deterministic `‖·‖²` squared error (not stochastic variance, L174–175), and no SVD Procrustes solver (L171). |
| **Opus m4** | Thm 4(b3): Private `_private.…coActiveEq_nonneg` inside registered theorem type | **CLOSED** | Made `coActiveEq_nonneg` a public `lemma` (L1433). Live `ci.type.getUsedConstants` check returns `type_private_consts: []` across all 5 registered theorems. |
| **Opus m5** | Thm 2(d): `O(D)` trajectory invariance covered only lag-0, omitted lead-2 | **CLOSED** | Added `g_lead2_Q`, `q_lead2_Q`, and `∀ τ : ℝ, q_lead2_Q τ = q_lead2 τ` to Thm 2(d) (L935, L939, L941, proved L1059) and updated docstring/SCOPE/`NodeMeta` to state BOTH lag-0 and lead-2. |
| **Opus m6** | Thm 3(d)(i): Junction "tie freeze" compared `g_junc` against literal `0` | **CLOSED** | Upgraded 3(d)(i) (L1234–1251) to arbitrary base state `x` and arbitrary junction shift `x + α • u_junc`, proving `g_shift_orth = g_base_orth` and `loheRHS = 0` under `d_orth`, directly contrasted against unorthogonalized `d_raw` leaking spurious drive (`g_base_raw < g_shift_raw`, `-‖loheRHS‖² < 0`, `re → 1, imI → 0`) whenever `0 < α * ⟨u_junc, d_raw⟩`. Probe `R2-P4` verifies non-vacuity with nonzero baseline `g_base_orth = 1` vs raw leakage `1 < 2`. |
| **Opus m7** | Thm 4(c): Witness disconnected bare arithmetic & carried S1 error | **CLOSED** | Thm 4(c) (L1884–1909) now instantiates actual Turn-0/1/2 persistence (`lam = 3/4`) and recovery (`lam = 1/4`) via `clauseCritCharge`/`clauseEffScore`/`clauseChargeStep`, AND actual equilibrium, coordinate-wise `HasDerivAt` eigenvector equations (`∀ i : Fin 3`) on `slCompField ![1, 1, 1/2] (1/2)` at `coActiveEq 1 (1/2)` with exact eigenvalues `-2`, `-2/3`, `-1/6`, and actual strict transverse-ray drift for all `x > 0`. |
| **Opus m8** | Docstring notation `α•K_0` vs `α•k_topic`; "strictly O(D)-equivariant" vs invariance | **CLOSED** | Fixed `α•K_0` → `α•k_topic` everywhere (L10, L126, L874; grep confirms 0 residual `K_0`). Fixed Thm 1(b) to `O(D)-invariant` (L7, L118, L520, L2500), Thm 2(a) to `O(D)` equivariance of encoding/recovery & `O(D)` invariance of stepped inner products (L10–11, L126–128, L874–876, L2507), and Thm 3(a) to `O(D)-equivariant` (L2514). |
| **Opus m9** | Third private duplicate `twoOsc_tie_freeze_w26` | **CLOSED** | Exported cleanly as public `lemma twoOsc_tie_freeze` (L262–308) with explicit header note (L80–82), leaving frozen Wave 24/25 files completely untouched. |

### R1 Neon xhigh Findings (`S1–S2, m1–m6`)

| R1 ID | Summary | Status | R2 Verification Evidence (`2badfd858`) |
|---|---|---|---|
| **Neon S1** | Thm 4(b3)/(c): Factor-of-2 anti-symmetric eigenvalue error, incomplete 3D Jacobian, zero-phase invariant manifold scope | **CLOSED** | Full 9-component `slCompJac` directional Jacobian (`∀ v i, HasDerivAt`, L1869–1871), exact eigenvalues `-2 μ`, `-2(1-γ)μ/(1+γ)`, `μ₃ - 2γμ/(1+γ)` (L1875–1881), witness `-2, -2/3, -1/6` (L1896–1907), zero-phase invariant manifold scope disclosed (L161–168), verified via Fréchet Probe `R2-P1`. |
| **Neon S2** | Thm 5: "Coherence-Weighted SNR Denoising" had zero weights anywhere in Lean | **CLOSED** | Closed via Option A + honest naming: `weightedMean w` generalizes 5(b)–(c) to arbitrary convex weights (`∑ w = 1`, `0 ≤ w_r < 1`) with exact `σ² ∑ w_r²`, strict `< σ²` beating, Cauchy–Schwarz optimality `1/k ≤ ∑ w_r²` (iff `w_r = 1/k`, attained by `empMean`), concrete `D = 2, k = 2` witness (`![1/2, 1/2]` vs `![3/4, 1/4]`), and renamed headers/docstrings/`NodeMeta` to "Convex-Weighted Squared-Error Denoising". |
| **Neon m1** | Thm 2 header/docstring `α•K_0` instead of `α•k_topic` | **CLOSED** | Fixed at L10, L126, L874; residual grep confirms 0 occurrences of `K_0` in module or registry. |
| **Neon m2** | Thm 4(b3) "global strict negative drift" omitted "along the transverse ray `(a*₀, a*₁, x)`" | **CLOSED** | Clarified consistently at L25–26, L166–167, L1760, and `NodeMeta` L2521 to "strict negative drift along the full transverse ray `(aStar 0, aStar 1, x)` for all `x > 0`". |
| **Neon m3** | Thm 2(d) omitted `O(D)` trajectory invariance for `q_lead2` | **CLOSED** | Added `g_lead2_Q`, `q_lead2_Q`, and `∀ τ : ℝ, q_lead2_Q τ = q_lead2 τ` (L935, L939, L941, L1059). |
| **Neon m4** | Thm 1(b): `E_base` bound over 1(b)(iv)(2), docstring omitted `β = 1, E_base = 0`, unused `1 ≤ p` in 1(b)(i) | **CLOSED** | `E_base` moved inside 1(b)(iv)(1) (L562); docstring explicitly documents `β = 1, E_base = 0` (L522); unused `1 ≤ p` dropped from 1(b)(i) (L537) and made load-bearing in 1(b)(ii) (L545, Probe `R2-P3`). |
| **Neon m5** | Thm 4(b2) shared `Γ, G`; 4(b1) unused sign hypotheses; 2(b) redundant `< 1` copies | **CLOSED** | Independent `(Γ, G)` and `(Γ_reset, G_reset)` in 4(b2) (L1837–1844, Probe `R2-P5` confirms instantiation with `Γ ≠ Γ_reset`); `0 < α_Q` and `dip_n < dip_v` strictly load-bearing in 4(b1) (L1973–1982); redundant `< 1` copies removed from 2(b) (L900–914). |
| **Neon m6** | Thm 4(a) SCOPE `γ = 1` note; Thm 5(b) SCOPE `k ≤ D` note; Thm 4(c) witness linkage | **CLOSED** | Added `γ = 1` SCOPE note for 4(a) (L149–151), `k ≤ D` satisfiability disclosure for 5(b) (L180–182, L2284, L2528), and linked 4(c) witnesses directly to Turn-0/1/2 persistence/recovery and `HasDerivAt` eigenvector equations + transverse-ray drift (L1884–1909). |

---

## 4. Live Kernel & Tool Receipts

### 4.1 Git State & Diff Footprint
```text
$ git rev-parse HEAD && git status --short && git diff 78f7df66e3a3f9d1597bb2160d503a1dc7ec348d..2badfd85804fd73ff5e6361427810431e6045728 --stat
2badfd85804fd73ff5e6361427810431e6045728
 Foundation/Rung0_Substrate/FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean | 1277 +++++++++++++-------
 generated/registry.yaml                                                                 |   16 +-
 2 files changed, 830 insertions(+), 463 deletions(-)

$ wc -l Foundation/Rung0_Substrate/FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean
    2531 Foundation/Rung0_Substrate/FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean

$ git diff main..HEAD --stat
 Foundation.lean                                                                         |    1 +
 Foundation/Rung0_Substrate/FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean | 2531 ++++++++++++++++++++
 generated/registry.yaml                                                                 |   42 +-
 3 files changed, 2573 insertions(+), 1 deletion(-)
```
(Worktree confirmed clean at end of audit as well: `git status --short` empty.)

### 4.2 Fresh Single-File Lean Kernel Check
```text
$ time lake env lean Foundation/Rung0_Substrate/FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean
Command exited with code 0.
lake env lean   27.72s user 9.66s system 158% cpu 23.593 total
```
**0 errors, 0 warnings** (with `set_option linter.unusedVariables.analyzeTactics true` active at L196).

### 4.3 `#print axioms` & `getUsedConstants` Zero-Private / Trust-Boundary Audit (`lake env lean --stdin`)
```text
Command exited with code 0.
'Foundation.Rung0.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.centroid_cone_confabulation_vs_sharp_spherical_cap_exclusion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Foundation.Rung0.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.affine_key_phase_recovery_contiguity_and_centered_radar_cancellation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Foundation.Rung0.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.centered_incoming_hyperplane_cone_removal_and_orthogonal_predicate_dipole' depends on axioms: [propext, Classical.choice, Quot.sound]
'Foundation.Rung0.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.reset_oneshot_c0_argmax_equivalence_vs_recurrent_oscillator_separation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Foundation.Rung0.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.equal_capacity_coherence_consolidation_and_procrustes_rebase_invariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Foundation.Rung0.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.twoOsc_tie_freeze' depends on axioms: [propext, Classical.choice, Quot.sound]
'Foundation.Rung0.FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.coActiveEq_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]

DECL: ...centroid_cone_confabulation_vs_sharp_spherical_cap_exclusion
  axioms: [propext, Classical.choice, Quot.sound] (offlist=[])
  type_used_total: 180 | type_private_consts: [] | type_bad_consts: [] | val_bad_consts: []
  spine objects directly in type: Foundation.Rung0.loheRHS (+ Wave-25 withinClassPoEDist/IsPosSimplex/classMass/contentZ)

DECL: ...affine_key_phase_recovery_contiguity_and_centered_radar_cancellation
  axioms: [propext, Classical.choice, Quot.sound] (offlist=[])
  type_used_total: 169 | type_private_consts: [] | type_bad_consts: [] | val_bad_consts: []
  spine objects directly in type: Foundation.Rung0.loheRHS

DECL: ...centered_incoming_hyperplane_cone_removal_and_orthogonal_predicate_dipole
  axioms: [propext, Classical.choice, Quot.sound] (offlist=[])
  type_used_total: 176 | type_private_consts: [] | type_bad_consts: [] | val_bad_consts: []
  spine objects directly in type: Foundation.Rung0.loheRHS

DECL: ...reset_oneshot_c0_argmax_equivalence_vs_recurrent_oscillator_separation
  axioms: [propext, Classical.choice, Quot.sound] (offlist=[])
  type_used_total: 155 | type_private_consts: [] | type_bad_consts: [] | val_bad_consts: []
  spine objects directly in type: Foundation.Rung0.loheRHS, Foundation.Rung0.SpineStuartLandau.slCanonFlow, Foundation.Rung0.SpineInhibition.inhForce, Foundation.Rung0.SpineInhibition.inhEnergy, Foundation.Rung0.SpineStuartLandau.cart, Foundation.Rung0.SpineStuartLandau.zeroC (and public coActiveEq_nonneg)

DECL: ...equal_capacity_coherence_consolidation_and_procrustes_rebase_invariance
  axioms: [propext, Classical.choice, Quot.sound] (offlist=[])
  type_used_total: 182 | type_private_consts: [] | type_bad_consts: [] | val_bad_consts: []
  spine objects directly in type: Foundation.Rung0.loheRHS
```

### 4.4 Forbidden-Token Grep & Residual R1 Wording Check
```text
$ grep -nE '\b(sorry|admit|axiom|native_decide|unsafe|opaque|implemented_by|extern|maxHeartbeats)\b|/Users/|linter\..*false' Foundation/Rung0_Substrate/FactualCapExclusionAffinePhaseAndRecurrentOscillatorLaws.lean || echo "NO_FORBIDDEN_TOKENS"
NO_FORBIDDEN_TOKENS
```
Residual wording check across the Lean module and `generated/registry.yaml`: **0 hits** for `K_0`, `-4*`, `coherence-weighted`, `full 3d linear stability`, or `strictly O(D)-equivariant`; the only occurrences of `variance` and `Procrustes` in prose are explicit SCOPE disclaimers (`not a stochastic variance`, `without formalizing an SVD Procrustes solver`) plus the stable theorem/section identifier `equal_capacity_coherence_consolidation_and_procrustes_rebase_invariance`.

### 4.5 `./foundationctl check --strict` & Exact `NodeMeta` ↔ `generated/registry.yaml` Comparison
```text
$ PYTHONDONTWRITEBYTECODE=1 ./foundationctl check --strict
PROGRAM CHECK PASS: 31 claims, 21 packets, 2542 events, 18 organs, 2650 Lean nodes

$ python3 -I (NodeMeta vs. generated/registry.yaml verifier)
registry header node_count=2650, actual_rows=2650, sorted=True
Found 5 Wave-26 registry rows / Found 5 Wave-26 NodeMeta defs
  affine_key_phase_recovery_contiguity_and_centered_radar_cancellation: exact_match=True rung=0 kind=proven root=rooted sorry=false axs=[propext, Classical.choice, Quot.sound]
  centered_incoming_hyperplane_cone_removal_and_orthogonal_predicate_dipole: exact_match=True rung=0 kind=proven root=rooted sorry=false axs=[propext, Classical.choice, Quot.sound]
  centroid_cone_confabulation_vs_sharp_spherical_cap_exclusion: exact_match=True rung=0 kind=proven root=rooted sorry=false axs=[propext, Classical.choice, Quot.sound]
  equal_capacity_coherence_consolidation_and_procrustes_rebase_invariance: exact_match=True rung=0 kind=proven root=rooted sorry=false axs=[propext, Classical.choice, Quot.sound]
  reset_oneshot_c0_argmax_equivalence_vs_recurrent_oscillator_separation: exact_match=True rung=0 kind=proven root=rooted sorry=false axs=[propext, Classical.choice, Quot.sound]
ALL_REGISTRY_MATCH: True
```

### 4.6 Independent Adversarial Live Lean Probes (`R2-P1`–`R2-P5`, `lake env lean --stdin`)
- **`R2-P1` (Full Fréchet Jacobian):** Independently proved `HasFDerivAt (slCompField ![μ_shared, μ_shared, μ₃] γ) (ContinuousLinearMap slCompJac) (coActiveEq μ_shared γ)` on `Fin 3 → ℝ`, confirming all 9 partial derivatives of `slCompField` match `slCompJac` identically with zero sign or factor-of-2 errors.
- **`R2-P2` (Eigenbasis Geometry):** Verified pairwise orthogonality (`vSym3 · vAnti3 = vSym3 · vTrans3 = vAnti3 · vTrans3 = 0`) and nonzero squared norms (`2, 2, 1`).
- **`R2-P3` (Thm 1(b)(ii) `1 ≤ p` load-bearing):** Verified `capPenalty 0 4 capConfW26 capBankW26 = 0` vs `capPenalty 1 4 capConfW26 capBankW26 < 0`.
- **`R2-P4` (Thm 3(d)(i) non-vacuity):** Verified nonzero baseline `⟨e₁, d_orth⟩ = 1 = ⟨e₁ + u_junc, d_orth⟩` contrasted with raw leakage `⟨e₁, d_raw⟩ = 1 < 2 = ⟨e₁ + u_junc, d_raw⟩`.
- **`R2-P5` (Thm 4(b1) & 4(b2) sharpness):** Verified `α_Q = -2` breaks the `clauseCritCharge` iff (confirming `0 < α_Q` is load-bearing), and instantiated Thm 4(b2) with genuinely distinct inhibition profiles `Γ(t) = 1 ≠ 2 = Γ_reset(t)`.
- **Result:** `Command exited with code 0.` (0 errors, 0 warnings).

---

## 5. Remaining Findings

**None — `0B / 0S / 0m`.**

Every single R1 Opus (`S1–S2, m1–m9`) and R1 Neon (`S1–S2, m1–m6`) finding is genuinely, mathematically, and watertightly closed with zero regressions, zero vacuity, zero `_private.` leakage, zero off-allowlist axioms, zero compiler warnings, byte-exact `NodeMeta` ↔ `generated/registry.yaml` sync, and honest SCOPE/title alignment across all 2,531 lines.

**Wave 26 (`2badfd85804fd73ff5e6361427810431e6045728`) is cleanly `APPROVE`d (`0B / 0S / 0m`) for merge to `Foundation/main`.**
