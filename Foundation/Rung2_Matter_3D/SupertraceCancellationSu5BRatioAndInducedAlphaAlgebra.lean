/-
Rung 2 (matter / 3D) — EXACT SM UV SUPERTRACE `Str[1] = N_B - N_F`, SPLIT-MULTIPLET NECESSITY
FOR `SU(5)` `B`-RATIO UNIFICATION, TWO-THRESHOLD PLANCK-SCALE ADJOINT-FRAGMENT CLOSURE,
ROUTE D′ `1/α_em ↔ 1/α_U ↔ N₅ ↔ Λ/M_Pl` & CURVED-FOAM `O(F²)` DYNKIN UNIVERSALITY, AND
ZERO-KNOB `COHERENCE CAPITAL` 5D STACK THICKNESS SELECTION & KAPLAN HIERARCHY NO-GO (Module 49).

Formalizes four substantive, non-tautological pillars closing the algebraic, RG, induced-gauge,
and zero-knob bulk-stack selection sector of the 4-Diamond / Route D′ program:

1. **Part 1 — Exact SM UV Supertrace `Str[1] = N_B - N_F` & Split-Multiplet Necessity for
   `SU(5)` `B`-Ratio Unification (`root := .mathematics`):**
   - Exact real-DOF bosonic/fermionic counter `smBosonDOF withGraviton` (`28` without graviton,
     `30` with the 2 graviton helicities), `smFermionDOF nNuR = 90 + 2 nNuR`, and
     `smSupertrace1 nNuR withGraviton = smBosonDOF - smFermionDOF`: certifies exact values
     `-62` (`0, false`, linked directly to Mod 43 `sm_actual_supertrace_nonzero`), `-68`
     (`3, false`), `-60` (`0, true`), and `-66` (`3, true`);
   - Exact SM / `SU(5)` bosonic multiplet catalog `BosonSpectrum` (`nH`, `n3`, `n8`, `nS`, `n32`,
     `n24`, `n5`) comprising light proton-decay-safe fragments (`nH, n3, n8, nS` — the ONLY modes
     used in Part 2's simultaneous `Str[1] = 0` witnesses), leptoquark-type `(3, 2)_{1/6}`
     (`n32`), and complete `SU(5)` multiplets (`n24, n5`, included to prove `B`-ratio invariance,
     noting `n5` contains the heavy dim-6 proton-decay mediator color-triplet Higgs `(3, 1)_{-1/3}`),
     with exact rational 1-loop 4D beta shifts added to Mod 44's `(b1_SM, b2_SM, b3_SM) =
     (41/10, -19/6, -7)`;
   - `complete_su5_multiplets_preserve_B_ratio`: adding arbitrary complete `SU(5)` multiplets
     (`n24`, `n5`, `nS`) leaves `b₂ - b₃`, `b₁ - b₂`, and `B_ratio_4D` identically invariant
     (proving formally that split `SU(5)` multiplets are mathematically mandatory to move `B`
     from pure SM `115 / 218` to `Mod45.B_obs_MZ = 7172 / 10000`);
   - `pure_higgs_doublet_B_ratio_obstruction`: exact closed form
     `B_ratio_4D (totalBeta (pureHiggsSpec k)) = (115 + 5 k) / (218 - 2 k)`, strict monotonicity
     on `k ≤ 100`, exact threshold obstruction `∀ k ≤ 6, B < B_obs_MZ`, threshold crossing at
     `k = 7` (`25 / 34 > B_obs_MZ`) where `Str[1] = -34 ≠ 0`;
   - `pure_higgs_cannot_reach_planck_unification`: for all `k ≤ 7`,
     `b₁ - b₂ = (218 - 2 k) / 30 ≥ 34 / 5 > 51 / 10 > 5` (too steep for reduced-Planck-scale
     unification).
   - **HARD BOUNDARY:** Certifies exact 1-loop 4D rational beta-function algebra and real-DOF
     supertrace arithmetic; does NOT include 2-loop RG corrections, Yukawa feedback, or
     non-perturbative threshold matching.

2. **Part 2 — Exact 1-Loop Unification Criterion, Two-Threshold Mediant Matching, Adjoint-Fragment
   Witnesses & Simultaneous `Str[1] = 0` Closure (`root := .mathematics`):**
   - `exact_1loop_unification_iff`: under `a0 2 < a0 1 < a0 0`, exact 1-loop unification
     `∃ t > 0, ∃ aU, ∀ i, invAlpha1Loop a0 b t i = aU` holds iff
     `b 2 < b 1 ∧ b 1 < b 0 ∧ (b 1 - b 2) / (b 0 - b 1) = (a0 1 - a0 2) / (a0 0 - a0 1)`,
     with unique closed forms `t = 2 π (a0 0 - a0 1) / (b 0 - b 1)` and
     `aU = a0 0 - b 0 (a0 0 - a0 1) / (b 0 - b 1)`;
   - `two_threshold_exact_B_match`: for any two-stage 1-loop RG trajectory running with `b_low`
     up to `t_thr = θ t_U` and `b_high` from `t_thr` to `t_U` (`0 ≤ θ ≤ 1`), the effective
     slope ratio is the exact mediant of `(b_low, b_high)`; whenever `B_low < B_obs < B_high`,
     there exists a UNIQUE intermediate threshold fraction `θ* ∈ (0, 1)` with exported exact
     closed form `θ* = NH / (NL + NH)` giving exact 3-coupling unification at `B_obs`;
   - Three concrete non-vacuous simultaneous `Str[1] = 0` witnesses (using ONLY light
     proton-decay-safe fragments `nH, n3, n8, nS`):
     - `specLowThreshold` (`nH = 1, n3 = 2, nS = 52`): `Str[1] = 0`, `b = (21/5, -7/3, -7)`,
       `B = 5/7` (within `51/17500 < 3/1000` of `B_obs_MZ`);
     - `specPlanckAdjoint` (`n3 = 7, n8 = 5, nS = 1`, pure `A₄ = SU(5)` adjoint `24_R` fragments,
       `Δb₁ = 0`): `Str[1] = 0` (without graviton), `b = (41/10, -5/6, -9/2)`, above-threshold
       `b₁ - b₂ = 74/15 < 5`, `B = 55/74 > B_obs_MZ`, unique exact threshold
       `θ* = 1606 / 18835 < 1 / 10`, and exact blended two-stage slope
       `b_eff 0 - b_eff 1 = 58000 / 11301` (`5 < 58000/11301 < 514/100`, near-Planck /
       sub-Planckian `~4.1 × 10¹⁷ GeV`);
     - `specGutAdjointGraviton` (`n3 = 7, n8 = 4, nS = 7`, graviton-included GUT-scale
       adjoint-fragment witness): `Str[1] = 0` (`withGraviton := true`), `b = (41/10, -5/6, -5)`,
       above-threshold `b₁ - b₂ = 74/15 < 5`, `B = 125/148 > B_obs_MZ`, unique exact threshold
       `θ* = 7856 / 25085`, and exact blended two-stage slope
       `b_eff 0 - b_eff 1 = 85250 / 15051` (`566/100 < 85250/15051 < 567/100`, classic GUT
       scale `~1.4 × 10¹⁶ GeV`, NOT Planck scale).
   - **HARD BOUNDARY:** Certifies exact 1-loop algebraic unification and supertrace cancellation
     existence witnesses only; does NOT derive fragment masses from a microscopic lattice action,
     and excludes 2-loop gauge/quartic perturbativity, scalar-quartic Landau poles, finite
     threshold matching, and LHC collider bounds on TeV-scale color octets / weak triplets.

3. **Part 3 — Exact Route D′ `1/α_em ↔ 1/α_U ↔ N₅ ↔ Λ/M_Pl` Algebra & Curved-Foam `O(F²)`
   Dynkin Universality No-Go (`root := .mathematics`):**
   - `su5_em_eq_eight_thirds_unified`: under GUT normalization `αYInv = (5/3) α1Inv`,
     `αEmInv = αYInv + α2Inv`, unification `α1Inv = α2Inv = αUInv` gives exact
     `αEmInv = (8/3) αUInv` and `α2Inv / αEmInv = 3/8`, linked directly to Mod 44
     `su5_gut_weinberg_angle`;
   - `route_dprime_unified_cutoff_elimination`: for any positive `N_5, c_F, c_R, M_Pl_sq, a_sq,
     k_g, k_R` with `1 / α_U = k_g N_5 c_F` and `M_Pl_sq a_sq = k_R N_5 c_R`, proves exact
     inverse determination `N_5 = (1 / α_U) / (k_g c_F)` and exact `N_5`-elimination
     `1 / (M_Pl_sq a_sq) = (k_g / k_R) (c_F / c_R) α_U` (so `Λ / M_Pl` is independent of `N_5`),
     specializing directly to Mod 43 `route_dprime_N5_cancellation` with `α_em = (3/8) α_U`,
     `k_g = 2 / π`, `k_R = 4 / π`, `M_Pl_sq a_sq α_U = 2 (c_R / c_F)`;
   - `curved_foam_induced_stiffness_dynkin_universal`: on ANY finite curved 4D dual-plaquette
     complex `P` with arbitrary geometric weights `w : P → ℝ`, the quadratic `O(F²)` induced
     stiffness `Π_ind(w, T, i) = (∑ p, w p) * T i` is identically equal across all three SM
     gauge sectors for every complete SM fermion generation (importing Mod 43
     `sm_one_gen_dynkin_universality`, with or without `ν_R`), and its pairwise ratios
     `Π_ind(i) / Π_ind(j) = T i / T j` are identically independent of `w`.
   - **HARD BOUNDARY:** Proves exact quadratic `O(F²)` curved-foam Dynkin universality assuming
     trace-factorized, gauge-sector-independent plaquette weights `w` (so curved 4D foam geometry
     alone at `O(F²)` cannot split universal complete-generation fermion couplings; splitting must
     come from split-multiplet RG running [Parts 1–2], non-universal representation weights, or
     higher-order `O(F⁴)` non-Abelian plaquette terms); does NOT compute non-perturbative `O(F⁴)`
     lattice effective actions.

4. **Part 4 — Zero-Knob `Coherence Capital` Selection of 5D Stack Thickness `N₅`, Exact Kaplan
   Thickness Hierarchy No-Go, & `Spine.clr` Conformal Invariance (`root := .rooted` via
   `Foundation.Rung0.Spine.clr`, `Foundation.Rung0.capital`, and `Mod47`):**
   - `stackCapitalSq γ L := Foundation.Rung0.capital ((1 - exp(-(γ L)))²) (1 / L)`:
     proves exact derivative `(1 - exp(-x)) ((2 x + 1) exp(-x) - 1) / L²` (`x = γ L`), existence
     and uniqueness of `x* > 0` solving `exp(x*) = 2 x* + 1` with kernel-certified enclosure
     `5/4 < x* < 63/50`, and proves `L* = x* / γ` is the STRICT UNIQUE GLOBAL MAXIMUM on `(0, ∞)`;
   - `stackCapitalExp γ δ L := Foundation.Rung0.capital (1 - exp(-(γ L))) (exp(-(δ L)))`:
     proves exact strict unique global maximum at `L_exp* = (1 / γ) log(1 + γ / δ)` with exact
     residual chiral overlap `exp(-(γ L_exp*)) = δ / (γ + δ)` and exact hierarchy criterion
     `δ / (γ + δ) < ε ↔ δ (1 - ε) < ε γ`;
   - **Honest Kaplan Thickness No-Go:** under polynomial bulk dilution `stackCapitalSq γ`, the
     residual chiral overlap at the unique zero-knob optimum `L* = x* / γ` satisfies
     `exp(-(γ L*)) > exp(-63/50) > 1/4` — proving formally that polynomial `O(1)`-exponent
     `Coherence Capital` alone cannot generate an exponentially thick Kaplan fermion stack
     (`exp(-γ L) ≪ 10⁻¹⁶`) without an exponential dilution ratio `δ / γ ≪ 1`;
   - Chains explicitly to `Foundation.Rung0.Spine.clr`, `Foundation.Rung0.capital`, and Mod 47
     (`clr_supercritical_ordered_equilibrium_exists`, `F_Bessel_eq_capital`, and
     `guardrail3_conformal_coherence_breathing_and_radion_obstruction`) for supercritical
     ordered equilibrium `K* ∈ (0, r/2)` (`r > 4`) with zero conformal `∂_K ln α_eff = 0` drift.
   - **HARD BOUNDARY:** Certifies exact analytic optimization of 1D bulk-stack Coherence Capital
     profiles and exact `Spine.clr` / conformal-invariance rooting; does NOT derive the bulk
     dilution exponent `δ / γ` dynamically from a 5D lattice Hamiltonian.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 2, 3`
`root := .mathematics`, `Part 4` `root := .rooted`; completely kernel-certified with zero
placeholders, zero custom axioms, zero warnings, zero compiler option overrides, and zero global
instances; strictly standard Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung2_Matter_3D.AnomalyLedgerHoppingHexagonAndValleyObstructions
import Foundation.Rung2_Matter_3D.FourDiamondA4Su5AndRouteDPrimeGaugeSplit
import Foundation.Rung2_Matter_3D.FourDiamondReflectionPositivityAndRepSplitUnification
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity

namespace Foundation.Rung2.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine

/-! ## Part 1 — Exact SM UV Supertrace `Str[1] = N_B - N_F` & Split-Multiplet Necessity for `SU(5)` `B`-Ratio Unification -/

section SupertraceAndSplitMultipletNecessity

/-- Standard Model on-shell bosonic real degrees of freedom:
`16` gluons + `6` `W^a` + `2` `B` + `4` Higgs = `28` (or `30` including the `2` graviton
helicities). -/
def smBosonDOF (withGraviton : Bool) : ℤ :=
  if withGraviton then 30 else 28

/-- Standard Model fermionic real degrees of freedom for 3 generations of 15 Weyl fermions
(`3 * 15 * 2 = 90`) plus `nNuR` right-handed Weyl neutrinos (`2 * nNuR` real DOF). -/
def smFermionDOF (nNuR : ℕ) : ℤ :=
  90 + 2 * (nNuR : ℤ)

/-- Standard Model UV supertrace `Str[1] = N_B - N_F`. -/
def smSupertrace1 (nNuR : ℕ) (withGraviton : Bool) : ℤ :=
  smBosonDOF withGraviton - smFermionDOF nNuR

/-- Exact SM supertrace values with/without graviton and with `0` or `3` right-handed neutrinos,
linked directly to Mod 43's `sm_actual_supertrace_nonzero`. -/
theorem sm_supertrace1_exact_values :
    smSupertrace1 0 false = -62 ∧
    smSupertrace1 3 false = -68 ∧
    smSupertrace1 0 true = -60 ∧
    smSupertrace1 3 true = -66 ∧
    smSupertrace1 0 false = (28 : ℤ) - 90 ∧
    smSupertrace1 3 false = (28 : ℤ) - 96 ∧
    smSupertrace1 0 false ≠ 0 ∧
    smSupertrace1 3 false ≠ 0 ∧
    smSupertrace1 0 true ≠ 0 ∧
    smSupertrace1 3 true ≠ 0 := by
  have h43 :=
    Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.sm_actual_supertrace_nonzero
  have h0f : smSupertrace1 0 false = (28 : ℤ) - 90 := by
    unfold smSupertrace1 smBosonDOF smFermionDOF; simp
  have h3f : smSupertrace1 3 false = (28 : ℤ) - 96 := by
    unfold smSupertrace1 smBosonDOF smFermionDOF; simp
  have h0t : smSupertrace1 0 true = -60 := by
    unfold smSupertrace1 smBosonDOF smFermionDOF; norm_num
  have h3t : smSupertrace1 3 true = -66 := by
    unfold smSupertrace1 smBosonDOF smFermionDOF; norm_num
  exact ⟨h0f.trans h43.2.2.1.1, h3f.trans h43.2.2.2.1.1, h0t, h3t, h0f, h3f,
    by rw [h0f]; exact h43.2.2.1.2,
    by rw [h3f]; exact h43.2.2.2.1.2,
    by rw [h0t]; norm_num,
    by rw [h3t]; norm_num⟩

/-- SM / `SU(5)` bosonic multiplet catalog comprising:
- light proton-decay-safe fragments (the ONLY modes used in Part 2's `Str[1] = 0` witnesses):
  - `nH` : extra complex Higgs doublets `(1, 2)_{1/2}` (`ΔN_B = 4`, `Δb = (1/10, 1/6, 0)`)
  - `n3` : real weak triplets `(1, 3)_0` (`ΔN_B = 3`, `Δb = (0, 1/3, 0)`)
  - `n8` : real color octets `(8, 1)_0` (`ΔN_B = 8`, `Δb = (0, 0, 1/2)`)
  - `nS` : real gauge singlets `(1, 1)_0` (`ΔN_B = 1`, `Δb = (0, 0, 0)`)
- leptoquark-type scalar fragment:
  - `n32`: complex `(3, 2)_{1/6}` scalars (`ΔN_B = 12`, `Δb = (1/30, 1/2, 1/3)`)
- complete `SU(5)` multiplets (included to prove `B`-ratio invariance; note `n5` contains the
  heavy dim-6 proton-decay mediator color-triplet Higgs `(3, 1)_{-1/3}`):
  - `n24`: complete real `SU(5)` adjoints `24_R` (`ΔN_B = 24`, `Δb = (5/6, 5/6, 5/6)`)
  - `n5` : complete complex `SU(5)` fundamentals `5_C` (`ΔN_B = 10`, `Δb = (1/6, 1/6, 1/6)`). -/
structure BosonSpectrum where
  nH  : ℕ := 0
  n3  : ℕ := 0
  n8  : ℕ := 0
  nS  : ℕ := 0
  n32 : ℕ := 0
  n24 : ℕ := 0
  n5  : ℕ := 0

/-- Total added bosonic real DOF from `s : BosonSpectrum`. -/
def extraBosonDOF (s : BosonSpectrum) : ℤ :=
  4 * (s.nH : ℤ) + 3 * (s.n3 : ℤ) + 8 * (s.n8 : ℤ) + (s.nS : ℤ) +
    12 * (s.n32 : ℤ) + 24 * (s.n24 : ℤ) + 10 * (s.n5 : ℤ)

/-- Total UV supertrace `Str[1] = N_B - N_F` after adding bosonic spectrum `s`. -/
def totalStr1 (s : BosonSpectrum) (nNuR : ℕ) (withGraviton : Bool) : ℤ :=
  smSupertrace1 nNuR withGraviton + extraBosonDOF s

/-- Pure 4D Standard Model 1-loop gauge beta vector `(b1_SM, b2_SM, b3_SM)` imported directly
from Mod 44 (`41/10, -19/6, -7`). -/
def smBeta4D : Fin 3 → ℚ :=
  ![Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit.b1_SM,
    Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit.b2_SM,
    Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit.b3_SM]

/-- Exact 1-loop 4D gauge beta-function shift `Δb_i` contributed by `s : BosonSpectrum`. -/
def deltaBeta (s : BosonSpectrum) : Fin 3 → ℚ
  | ⟨0, _⟩ => (s.nH : ℚ) * (1 / 10) + (s.n32 : ℚ) * (1 / 30) +
      (s.n24 : ℚ) * (5 / 6) + (s.n5 : ℚ) * (1 / 6)
  | ⟨1, _⟩ => (s.nH : ℚ) * (1 / 6) + (s.n3 : ℚ) * (1 / 3) +
      (s.n32 : ℚ) * (1 / 2) + (s.n24 : ℚ) * (5 / 6) + (s.n5 : ℚ) * (1 / 6)
  | ⟨2, _⟩ => (s.n8 : ℚ) * (1 / 2) + (s.n32 : ℚ) * (1 / 3) +
      (s.n24 : ℚ) * (5 / 6) + (s.n5 : ℚ) * (1 / 6)

/-- Total 1-loop 4D gauge beta vector `b_SM + Δb(s)`. -/
def totalBeta (s : BosonSpectrum) : Fin 3 → ℚ :=
  fun i => smBeta4D i + deltaBeta s i

/-- 4D 1-loop unification slope ratio `B = (b₂ - b₃) / (b₁ - b₂)`. -/
def B_ratio_4D (b : Fin 3 → ℚ) : ℚ :=
  (b 1 - b 2) / (b 0 - b 1)

/-- Pure extra Higgs doublet spectrum `{ nH := k }`. -/
def pureHiggsSpec (k : ℕ) : BosonSpectrum :=
  { nH := k }

lemma smBeta4D_values :
    smBeta4D 0 = 41 / 10 ∧ smBeta4D 1 = -(19 / 6) ∧ smBeta4D 2 = -7 := by
  have h44 :=
    Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit.sm_and_5d_kk_gauge_beta_identities
  refine ⟨?_, ?_, ?_⟩
  · simpa [smBeta4D] using h44.2.1.1
  · simpa [smBeta4D] using h44.2.1.2.1
  · simpa [smBeta4D] using h44.2.1.2.2.1

/-- **Complete `SU(5)` Multiplets Preserve `B_ratio_4D` Identically:**
adding arbitrary complete real adjoints `24_R`, complete complex fundamentals `5_C`, and real
singlets `1_R` shifts all three gauge beta coefficients by the SAME amount `(5/6) k24 + (1/6) k5`,
leaving `b₂ - b₃`, `b₁ - b₂`, and `B_ratio_4D` identically invariant. In particular, pure SM plus
any number of complete `SU(5)` multiplets remains stuck at `B = 115 / 218 < B_obs_MZ`, proving
formally that **split `SU(5)` multiplets** are mathematically mandatory for 1-loop unification. -/
theorem complete_su5_multiplets_preserve_B_ratio :
    (∀ (s : BosonSpectrum) (k24 k5 kS : ℕ),
      let s' : BosonSpectrum := { s with n24 := s.n24 + k24, n5 := s.n5 + k5, nS := s.nS + kS }
      totalBeta s' 1 - totalBeta s' 2 = totalBeta s 1 - totalBeta s 2 ∧
      totalBeta s' 0 - totalBeta s' 1 = totalBeta s 0 - totalBeta s 1 ∧
      B_ratio_4D (totalBeta s') = B_ratio_4D (totalBeta s)) ∧
    (∀ (k24 k5 kS : ℕ),
      B_ratio_4D (totalBeta { nS := kS, n24 := k24, n5 := k5 }) = 115 / 218 ∧
      B_ratio_4D (totalBeta { nS := kS, n24 := k24, n5 := k5 }) <
        Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ) := by
  have hsm := smBeta4D_values
  have hinv : ∀ (s : BosonSpectrum) (k24 k5 kS : ℕ),
      let s' : BosonSpectrum := { s with n24 := s.n24 + k24, n5 := s.n5 + k5, nS := s.nS + kS }
      totalBeta s' 1 - totalBeta s' 2 = totalBeta s 1 - totalBeta s 2 ∧
      totalBeta s' 0 - totalBeta s' 1 = totalBeta s 0 - totalBeta s 1 ∧
      B_ratio_4D (totalBeta s') = B_ratio_4D (totalBeta s) := by
    intro s k24 k5 kS
    dsimp only
    have h23 : totalBeta { s with n24 := s.n24 + k24, n5 := s.n5 + k5, nS := s.nS + kS } 1 -
        totalBeta { s with n24 := s.n24 + k24, n5 := s.n5 + k5, nS := s.nS + kS } 2 =
        totalBeta s 1 - totalBeta s 2 := by
      simp only [totalBeta, deltaBeta, Nat.cast_add]
      ring
    have h12 : totalBeta { s with n24 := s.n24 + k24, n5 := s.n5 + k5, nS := s.nS + kS } 0 -
        totalBeta { s with n24 := s.n24 + k24, n5 := s.n5 + k5, nS := s.nS + kS } 1 =
        totalBeta s 0 - totalBeta s 1 := by
      simp only [totalBeta, deltaBeta, Nat.cast_add]
      ring
    refine ⟨h23, h12, ?_⟩
    unfold B_ratio_4D
    rw [h23, h12]
  refine ⟨hinv, ?_⟩
  intro k24 k5 kS
  have h0 : B_ratio_4D (totalBeta {}) = 115 / 218 := by
    unfold B_ratio_4D totalBeta deltaBeta
    rw [hsm.1, hsm.2.1, hsm.2.2]
    norm_num
  have hspec : B_ratio_4D (totalBeta { nS := kS, n24 := k24, n5 := k5 }) =
      B_ratio_4D (totalBeta {}) := by
    simpa using (hinv {} k24 k5 kS).2.2
  rw [hspec, h0]
  refine ⟨rfl, ?_⟩
  unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
  norm_num

/-- **Pure Extra Higgs Doublet `B`-Ratio Obstruction Theorem:**
for `k` extra complex Higgs doublets `(1, 2)_{1/2}` (total `k + 1` Higgs doublets):
1. Exact closed form `B_ratio_4D (totalBeta (pureHiggsSpec k)) = (115 + 5 k) / (218 - 2 k)`;
2. Strictly increasing for `k₁ < k₂ ≤ 100` (in fact `< 109`);
3. Obstruction: `∀ k ≤ 6, B_ratio_4D (totalBeta (pureHiggsSpec k)) < B_obs_MZ` (even 7 total
   Higgs doublets fail to reach `B_obs_MZ`);
4. Exact threshold crossing at `k = 7` (`150 / 204 = 25 / 34 > B_obs_MZ`), where `Str[1]` is
   still `-34 ≠ 0` (`-32 ≠ 0` with graviton). -/
theorem pure_higgs_doublet_B_ratio_obstruction :
    (∀ k : ℕ, B_ratio_4D (totalBeta (pureHiggsSpec k)) =
      (115 + 5 * (k : ℚ)) / (218 - 2 * (k : ℚ))) ∧
    (∀ k₁ k₂ : ℕ, k₁ < k₂ → k₂ ≤ 100 →
      B_ratio_4D (totalBeta (pureHiggsSpec k₁)) < B_ratio_4D (totalBeta (pureHiggsSpec k₂))) ∧
    (∀ k : ℕ, k ≤ 6 →
      B_ratio_4D (totalBeta (pureHiggsSpec k)) <
        Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ) ∧
    (B_ratio_4D (totalBeta (pureHiggsSpec 7)) = 25 / 34 ∧
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ <
        B_ratio_4D (totalBeta (pureHiggsSpec 7)) ∧
      totalStr1 (pureHiggsSpec 7) 0 false = -34 ∧
      totalStr1 (pureHiggsSpec 7) 0 false ≠ 0 ∧
      totalStr1 (pureHiggsSpec 7) 0 true = -32 ∧
      totalStr1 (pureHiggsSpec 7) 0 true ≠ 0) := by
  have hsm := smBeta4D_values
  have hclosed : ∀ k : ℕ, B_ratio_4D (totalBeta (pureHiggsSpec k)) =
      (115 + 5 * (k : ℚ)) / (218 - 2 * (k : ℚ)) := by
    intro k
    unfold B_ratio_4D totalBeta deltaBeta pureHiggsSpec
    rw [hsm.1, hsm.2.1, hsm.2.2]
    have hnum : -(19 / 6 : ℚ) + ((k : ℚ) * (1 / 6) + (0 : ℕ) * (1 / 3) + (0 : ℕ) * (1 / 2) +
        (0 : ℕ) * (5 / 6) + (0 : ℕ) * (1 / 6)) -
        (-7 + ((0 : ℕ) * (1 / 2) + (0 : ℕ) * (1 / 3) + (0 : ℕ) * (5 / 6) + (0 : ℕ) * (1 / 6))) =
        (115 + 5 * (k : ℚ)) / 30 := by
      simp only [Nat.cast_zero]; ring
    have hden : (41 / 10 : ℚ) + ((k : ℚ) * (1 / 10) + (0 : ℕ) * (1 / 30) +
        (0 : ℕ) * (5 / 6) + (0 : ℕ) * (1 / 6)) -
        (-(19 / 6 : ℚ) + ((k : ℚ) * (1 / 6) + (0 : ℕ) * (1 / 3) + (0 : ℕ) * (1 / 2) +
          (0 : ℕ) * (5 / 6) + (0 : ℕ) * (1 / 6))) =
        (218 - 2 * (k : ℚ)) / 30 := by
      simp only [Nat.cast_zero]; ring
    rw [hnum, hden, div_div_div_cancel_right₀ (by norm_num : (30 : ℚ) ≠ 0)]
  have hmono : ∀ k₁ k₂ : ℕ, k₁ < k₂ → k₂ ≤ 100 →
      B_ratio_4D (totalBeta (pureHiggsSpec k₁)) < B_ratio_4D (totalBeta (pureHiggsSpec k₂)) := by
    intro k₁ k₂ hlt hle
    rw [hclosed k₁, hclosed k₂]
    have h1 : (k₁ : ℚ) < (k₂ : ℚ) := Nat.cast_lt.mpr hlt
    have h2 : (k₂ : ℚ) ≤ 100 := by exact_mod_cast hle
    have hd1 : (0 : ℚ) < 218 - 2 * (k₁ : ℚ) := by linarith
    have hd2 : (0 : ℚ) < 218 - 2 * (k₂ : ℚ) := by linarith
    rw [div_lt_div_iff₀ hd1 hd2]
    nlinarith
  have h6 : B_ratio_4D (totalBeta (pureHiggsSpec 6)) <
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ := by
    rw [hclosed 6]
    unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
    norm_num
  have hle6 : ∀ k : ℕ, k ≤ 6 →
      B_ratio_4D (totalBeta (pureHiggsSpec k)) <
        Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ := by
    intro k hk
    rcases eq_or_lt_of_le hk with rfl | hlt
    · exact h6
    · exact lt_trans (hmono k 6 hlt (by omega)) h6
  have h7eq : B_ratio_4D (totalBeta (pureHiggsSpec 7)) = 25 / 34 := by
    rw [hclosed 7]; norm_num
  have h7gt : Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ <
      B_ratio_4D (totalBeta (pureHiggsSpec 7)) := by
    rw [h7eq]
    unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
    norm_num
  refine ⟨hclosed, hmono, hle6, h7eq, h7gt, ?_, ?_, ?_, ?_⟩
  · unfold totalStr1 smSupertrace1 smBosonDOF smFermionDOF extraBosonDOF pureHiggsSpec
    norm_num
  · unfold totalStr1 smSupertrace1 smBosonDOF smFermionDOF extraBosonDOF pureHiggsSpec
    norm_num
  · unfold totalStr1 smSupertrace1 smBosonDOF smFermionDOF extraBosonDOF pureHiggsSpec
    norm_num
  · unfold totalStr1 smSupertrace1 smBosonDOF smFermionDOF extraBosonDOF pureHiggsSpec
    norm_num

/-- **Pure Higgs Doublets Cannot Reach Reduced-Planck Unification:**
for `k ≤ 7` extra Higgs doublets, `b₁ - b₂ = (218 - 2 k) / 30 ≥ 204 / 30 = 34 / 5 > 51 / 10 > 5`,
far too steep to lift the unification scale to the reduced Planck scale (`t_U ≈ 37.8`, which
requires `b₁ - b₂ < 51 / 10`). -/
theorem pure_higgs_cannot_reach_planck_unification :
    ∀ k : ℕ, k ≤ 7 →
      totalBeta (pureHiggsSpec k) 0 - totalBeta (pureHiggsSpec k) 1 =
        (218 - 2 * (k : ℚ)) / 30 ∧
      (34 / 5 : ℚ) ≤ totalBeta (pureHiggsSpec k) 0 - totalBeta (pureHiggsSpec k) 1 ∧
      (51 / 10 : ℚ) < totalBeta (pureHiggsSpec k) 0 - totalBeta (pureHiggsSpec k) 1 ∧
      (5 : ℚ) < totalBeta (pureHiggsSpec k) 0 - totalBeta (pureHiggsSpec k) 1 := by
  have hsm := smBeta4D_values
  intro k hk
  have heq : totalBeta (pureHiggsSpec k) 0 - totalBeta (pureHiggsSpec k) 1 =
      (218 - 2 * (k : ℚ)) / 30 := by
    unfold totalBeta deltaBeta pureHiggsSpec
    rw [hsm.1, hsm.2.1]
    simp only [Nat.cast_zero]
    ring
  have hkQ : (k : ℚ) ≤ 7 := by exact_mod_cast hk
  refine ⟨heq, ?_, ?_, ?_⟩ <;> linarith

/-- **Headline Theorem 1 (Part 1 — Exact SM UV Supertrace & Split-Multiplet Necessity for `SU(5)`
`B`-Ratio Unification):** packages the exact SM supertrace ledger (`-62, -68, -60, -66`),
complete-`SU(5)`-multiplet invariance of `B_ratio_4D` (stuck at `115/218 < B_obs_MZ`), the pure
Higgs doublet threshold obstruction (`k ≤ 6` fail, `k = 7` crosses with `Str[1] = -34 ≠ 0`),
and the Planck-scale steepness obstruction (`b₁ - b₂ ≥ 34/5 > 5`). -/
theorem sm_supertrace_and_split_multiplet_b_ratio_necessity :
    (smSupertrace1 0 false = -62 ∧ smSupertrace1 3 false = -68 ∧
      smSupertrace1 0 true = -60 ∧ smSupertrace1 3 true = -66) ∧
    (∀ (s : BosonSpectrum) (k24 k5 kS : ℕ),
      let s' : BosonSpectrum := { s with n24 := s.n24 + k24, n5 := s.n5 + k5, nS := s.nS + kS }
      totalBeta s' 1 - totalBeta s' 2 = totalBeta s 1 - totalBeta s 2 ∧
      totalBeta s' 0 - totalBeta s' 1 = totalBeta s 0 - totalBeta s 1 ∧
      B_ratio_4D (totalBeta s') = B_ratio_4D (totalBeta s)) ∧
    (∀ k24 k5 kS : ℕ,
      B_ratio_4D (totalBeta { nS := kS, n24 := k24, n5 := k5 }) = 115 / 218 ∧
      B_ratio_4D (totalBeta { nS := kS, n24 := k24, n5 := k5 }) <
        Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ) ∧
    (∀ k : ℕ, B_ratio_4D (totalBeta (pureHiggsSpec k)) =
      (115 + 5 * (k : ℚ)) / (218 - 2 * (k : ℚ))) ∧
    (∀ k : ℕ, k ≤ 6 →
      B_ratio_4D (totalBeta (pureHiggsSpec k)) <
        Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ) ∧
    (B_ratio_4D (totalBeta (pureHiggsSpec 7)) = 25 / 34 ∧
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ <
        B_ratio_4D (totalBeta (pureHiggsSpec 7)) ∧
      totalStr1 (pureHiggsSpec 7) 0 false = -34) ∧
    (∀ k : ℕ, k ≤ 7 →
      (34 / 5 : ℚ) ≤ totalBeta (pureHiggsSpec k) 0 - totalBeta (pureHiggsSpec k) 1 ∧
      (5 : ℚ) < totalBeta (pureHiggsSpec k) 0 - totalBeta (pureHiggsSpec k) 1) := by
  have h1 := sm_supertrace1_exact_values
  have h2 := complete_su5_multiplets_preserve_B_ratio
  have h3 := pure_higgs_doublet_B_ratio_obstruction
  have h4 := pure_higgs_cannot_reach_planck_unification
  exact ⟨⟨h1.1, h1.2.1, h1.2.2.1, h1.2.2.2.1⟩, h2.1, h2.2, h3.1, h3.2.2.1,
    ⟨h3.2.2.2.1, h3.2.2.2.2.1, h3.2.2.2.2.2.1⟩,
    fun k hk => ⟨(h4 k hk).2.1, (h4 k hk).2.2.2⟩⟩

end SupertraceAndSplitMultipletNecessity

/-! ## Part 2 — Exact 1-Loop Unification Criterion, Two-Threshold Matching & Planck-Scale Adjoint-Fragment `Str[1] = 0` Witnesses -/

section OneLoopUnificationAndPlanckAdjointWitnesses

/-- 1-loop 4D running of inverse gauge couplings `α_i⁻¹(t) = α_i⁻¹(0) - b_i t / (2 π)`. -/
noncomputable def invAlpha1Loop (a0 b : Fin 3 → ℝ) (t : ℝ) (i : Fin 3) : ℝ :=
  a0 i - b i * t / (2 * Real.pi)

/-- Two-stage 1-loop 4D running with low-scale slopes `b_low` on `[0, t_thr]` and high-scale slopes
`b_high` on `[t_thr, t_U]`. -/
noncomputable def invAlphaTwoStage (a0 b_low b_high : Fin 3 → ℝ) (t_thr t_U : ℝ) (i : Fin 3) : ℝ :=
  a0 i - (b_low i * t_thr + b_high i * (t_U - t_thr)) / (2 * Real.pi)

/-- Effective convex-combination beta vector `b_eff(θ) = θ b_low + (1 - θ) b_high`. -/
def effectiveBeta (b_low b_high : Fin 3 → ℝ) (θ : ℝ) (i : Fin 3) : ℝ :=
  θ * b_low i + (1 - θ) * b_high i

lemma invAlphaTwoStage_eq_invAlpha1Loop (a0 b_low b_high : Fin 3 → ℝ) (θ t_U : ℝ) (i : Fin 3) :
    invAlphaTwoStage a0 b_low b_high (θ * t_U) t_U i =
      invAlpha1Loop a0 (effectiveBeta b_low b_high θ) t_U i := by
  unfold invAlphaTwoStage invAlpha1Loop effectiveBeta
  congr 1
  ring

/-- **Exact 1-Loop 3-Coupling Unification Theorem:**
assuming the measured coupling ordering `a0 2 < a0 1 < a0 0`:
1. Exact 1-loop unification at some positive log-scale `t > 0` holds iff
   `b 2 < b 1 ∧ b 1 < b 0 ∧ (b 1 - b 2) / (b 0 - b 1) = (a0 1 - a0 2) / (a0 0 - a0 1)`;
2. Whenever unification holds at `(t, aU)` with `t > 0`, both `t` and `aU` are UNIQUELY determined
   by the exact closed forms `t = 2 π (a0 0 - a0 1) / (b 0 - b 1)` and
   `aU = a0 0 - b 0 (a0 0 - a0 1) / (b 0 - b 1)`. -/
theorem exact_1loop_unification_iff (a0 b : Fin 3 → ℝ)
    (hord : a0 2 < a0 1 ∧ a0 1 < a0 0) :
    ((∃ t > 0, ∃ aU : ℝ, ∀ i : Fin 3, invAlpha1Loop a0 b t i = aU) ↔
      (b 2 < b 1 ∧ b 1 < b 0 ∧
        (b 1 - b 2) / (b 0 - b 1) = (a0 1 - a0 2) / (a0 0 - a0 1))) ∧
    (∀ t aU : ℝ, 0 < t → (∀ i : Fin 3, invAlpha1Loop a0 b t i = aU) →
      t = 2 * Real.pi * (a0 0 - a0 1) / (b 0 - b 1) ∧
      aU = a0 0 - b 0 * (a0 0 - a0 1) / (b 0 - b 1)) := by
  have hpi : 0 < Real.pi := Real.pi_pos
  have h2pi : (0 : ℝ) < 2 * Real.pi := by positivity
  have ha01 : 0 < a0 0 - a0 1 := sub_pos.mpr hord.2
  have ha12 : 0 < a0 1 - a0 2 := sub_pos.mpr hord.1
  have huniq : ∀ t aU : ℝ, 0 < t → (∀ i : Fin 3, invAlpha1Loop a0 b t i = aU) →
      b 2 < b 1 ∧ b 1 < b 0 ∧
      (b 1 - b 2) / (b 0 - b 1) = (a0 1 - a0 2) / (a0 0 - a0 1) ∧
      t = 2 * Real.pi * (a0 0 - a0 1) / (b 0 - b 1) ∧
      aU = a0 0 - b 0 * (a0 0 - a0 1) / (b 0 - b 1) := by
    intro t aU ht hall
    have h0 := hall 0
    have h1 := hall 1
    have h2 := hall 2
    unfold invAlpha1Loop at h0 h1 h2
    have hd01 : a0 0 - a0 1 = (b 0 - b 1) * (t / (2 * Real.pi)) := by
      have : a0 0 - b 0 * t / (2 * Real.pi) = a0 1 - b 1 * t / (2 * Real.pi) := h0.trans h1.symm
      linarith [show b 0 * t / (2 * Real.pi) - b 1 * t / (2 * Real.pi) =
        (b 0 - b 1) * (t / (2 * Real.pi)) by ring]
    have hd12 : a0 1 - a0 2 = (b 1 - b 2) * (t / (2 * Real.pi)) := by
      have : a0 1 - b 1 * t / (2 * Real.pi) = a0 2 - b 2 * t / (2 * Real.pi) := h1.trans h2.symm
      linarith [show b 1 * t / (2 * Real.pi) - b 2 * t / (2 * Real.pi) =
        (b 1 - b 2) * (t / (2 * Real.pi)) by ring]
    have htpi : 0 < t / (2 * Real.pi) := div_pos ht h2pi
    have hb01 : 0 < b 0 - b 1 := by
      by_contra hle
      push Not at hle
      have : (b 0 - b 1) * (t / (2 * Real.pi)) ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hle htpi.le
      linarith
    have hb12 : 0 < b 1 - b 2 := by
      by_contra hle
      push Not at hle
      have : (b 1 - b 2) * (t / (2 * Real.pi)) ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hle htpi.le
      linarith
    have hratio : (b 1 - b 2) / (b 0 - b 1) = (a0 1 - a0 2) / (a0 0 - a0 1) := by
      rw [hd12, hd01, mul_div_mul_right _ _ htpi.ne']
    have ht_eq : t = 2 * Real.pi * (a0 0 - a0 1) / (b 0 - b 1) := by
      rw [eq_div_iff hb01.ne']
      have h1' : (a0 0 - a0 1) * (2 * Real.pi) = (b 0 - b 1) * t := by
        rw [hd01]; field_simp [h2pi.ne']
      linarith
    have haU_eq : aU = a0 0 - b 0 * (a0 0 - a0 1) / (b 0 - b 1) := by
      rw [← h0, ht_eq]
      field_simp [h2pi.ne', hb01.ne']
    exact ⟨sub_pos.mp hb12, sub_pos.mp hb01, hratio, ht_eq, haU_eq⟩
  refine ⟨⟨?_, ?_⟩, fun t aU ht hall => let r := huniq t aU ht hall; ⟨r.2.2.2.1, r.2.2.2.2⟩⟩
  · rintro ⟨t, ht, aU, hall⟩
    have r := huniq t aU ht hall
    exact ⟨r.1, r.2.1, r.2.2.1⟩
  · rintro ⟨hb12, hb01, hratio⟩
    have hb01_pos : 0 < b 0 - b 1 := sub_pos.mpr hb01
    refine ⟨2 * Real.pi * (a0 0 - a0 1) / (b 0 - b 1), by positivity,
      a0 0 - b 0 * (a0 0 - a0 1) / (b 0 - b 1), ?_⟩
    intro i
    fin_cases i
    · change invAlpha1Loop a0 b (2 * Real.pi * (a0 0 - a0 1) / (b 0 - b 1)) 0 = _
      unfold invAlpha1Loop
      field_simp [h2pi.ne', hb01_pos.ne']
    · change invAlpha1Loop a0 b (2 * Real.pi * (a0 0 - a0 1) / (b 0 - b 1)) 1 = _
      unfold invAlpha1Loop
      field_simp [h2pi.ne', hb01_pos.ne']
      ring
    · change invAlpha1Loop a0 b (2 * Real.pi * (a0 0 - a0 1) / (b 0 - b 1)) 2 = _
      unfold invAlpha1Loop
      have hcross : (b 1 - b 2) * (a0 0 - a0 1) = (a0 1 - a0 2) * (b 0 - b 1) := by
        rwa [div_eq_div_iff hb01_pos.ne' ha01.ne'] at hratio
      field_simp [h2pi.ne', hb01_pos.ne']
      linarith

/-- **Exact Two-Threshold Intermediate-Scale Matching Theorem:**
if `b_low` and `b_high` satisfy `b_low 2 < b_low 1 < b_low 0`, `b_high 2 < b_high 1 < b_high 0`,
and their `B`-ratios bracket `B_obs`:
`(b_low 1 - b_low 2) / (b_low 0 - b_low 1) < B_obs < (b_high 1 - b_high 2) / (b_high 0 - b_high 1)`,
then:
1. There exists a **UNIQUE** threshold fraction `θ* ∈ (0, 1)` where the effective beta vector
   `b_eff(θ*) = θ* b_low + (1 - θ*) b_high` matches `B_obs` identically;
2. Its exact closed form is
   `θ* = ((b_high 1 - b_high 2) - B_obs (b_high 0 - b_high 1)) /
         ((B_obs (b_low 0 - b_low 1) - (b_low 1 - b_low 2)) +
          ((b_high 1 - b_high 2) - B_obs (b_high 0 - b_high 1)))`;
3. For ANY initial coupling vector `a0` with `a0 2 < a0 1 < a0 0` and
   `(a0 1 - a0 2) / (a0 0 - a0 1) = B_obs`, there exist `t_U > 0` and `aU : ℝ` such that
   all three couplings unify EXACTLY under `invAlphaTwoStage a0 b_low b_high (θ* * t_U) t_U`. -/
theorem two_threshold_exact_B_match (b_low b_high : Fin 3 → ℝ) (B_obs : ℝ)
    (hL : b_low 2 < b_low 1 ∧ b_low 1 < b_low 0)
    (hH : b_high 2 < b_high 1 ∧ b_high 1 < b_high 0)
    (hBL : (b_low 1 - b_low 2) / (b_low 0 - b_low 1) < B_obs)
    (hBH : B_obs < (b_high 1 - b_high 2) / (b_high 0 - b_high 1)) :
    (∃! θ : ℝ, 0 < θ ∧ θ < 1 ∧
      effectiveBeta b_low b_high θ 2 < effectiveBeta b_low b_high θ 1 ∧
      effectiveBeta b_low b_high θ 1 < effectiveBeta b_low b_high θ 0 ∧
      (effectiveBeta b_low b_high θ 1 - effectiveBeta b_low b_high θ 2) /
        (effectiveBeta b_low b_high θ 0 - effectiveBeta b_low b_high θ 1) = B_obs ∧
      (∀ a0 : Fin 3 → ℝ, a0 2 < a0 1 ∧ a0 1 < a0 0 →
        (a0 1 - a0 2) / (a0 0 - a0 1) = B_obs →
        ∃ t_U > 0, ∃ aU : ℝ, ∀ i : Fin 3,
          invAlphaTwoStage a0 b_low b_high (θ * t_U) t_U i = aU)) ∧
    (∀ θ : ℝ,
      effectiveBeta b_low b_high θ 1 < effectiveBeta b_low b_high θ 0 →
      (effectiveBeta b_low b_high θ 1 - effectiveBeta b_low b_high θ 2) /
        (effectiveBeta b_low b_high θ 0 - effectiveBeta b_low b_high θ 1) = B_obs →
      θ = ((b_high 1 - b_high 2) - B_obs * (b_high 0 - b_high 1)) /
          ((B_obs * (b_low 0 - b_low 1) - (b_low 1 - b_low 2)) +
            ((b_high 1 - b_high 2) - B_obs * (b_high 0 - b_high 1)))) := by
  have hD12L : 0 < b_low 0 - b_low 1 := sub_pos.mpr hL.2
  have hD23L : 0 < b_low 1 - b_low 2 := sub_pos.mpr hL.1
  have hD12H : 0 < b_high 0 - b_high 1 := sub_pos.mpr hH.2
  have hD23H : 0 < b_high 1 - b_high 2 := sub_pos.mpr hH.1
  set NL : ℝ := B_obs * (b_low 0 - b_low 1) - (b_low 1 - b_low 2)
  set NH : ℝ := (b_high 1 - b_high 2) - B_obs * (b_high 0 - b_high 1)
  have hNL_pos : 0 < NL := by
    have := (div_lt_iff₀ hD12L).mp hBL
    linarith
  have hNH_pos : 0 < NH := by
    have := (lt_div_iff₀ hD12H).mp hBH
    linarith
  set θ_star : ℝ := NH / (NL + NH)
  have hθ_pos : 0 < θ_star := div_pos hNH_pos (add_pos hNL_pos hNH_pos)
  have hθ_lt1 : θ_star < 1 := by
    rw [div_lt_one (add_pos hNL_pos hNH_pos)]
    linarith
  have h1mθ : 1 - θ_star = NL / (NL + NH) := by
    dsimp only [θ_star]
    field_simp [(add_pos hNL_pos hNH_pos).ne']
    ring
  have hdiff12 : ∀ θ : ℝ,
      effectiveBeta b_low b_high θ 0 - effectiveBeta b_low b_high θ 1 =
        θ * (b_low 0 - b_low 1) + (1 - θ) * (b_high 0 - b_high 1) := by
    intro θ; unfold effectiveBeta; ring
  have hdiff23 : ∀ θ : ℝ,
      effectiveBeta b_low b_high θ 1 - effectiveBeta b_low b_high θ 2 =
        θ * (b_low 1 - b_low 2) + (1 - θ) * (b_high 1 - b_high 2) := by
    intro θ; unfold effectiveBeta; ring
  have hord_star12 : effectiveBeta b_low b_high θ_star 1 < effectiveBeta b_low b_high θ_star 0 := by
    rw [← sub_pos, hdiff12]
    have h1 : 0 < 1 - θ_star := sub_pos.mpr hθ_lt1
    positivity
  have hord_star23 : effectiveBeta b_low b_high θ_star 2 < effectiveBeta b_low b_high θ_star 1 := by
    rw [← sub_pos, hdiff23]
    have h1 : 0 < 1 - θ_star := sub_pos.mpr hθ_lt1
    positivity
  have hratio_star :
      (effectiveBeta b_low b_high θ_star 1 - effectiveBeta b_low b_high θ_star 2) /
        (effectiveBeta b_low b_high θ_star 0 - effectiveBeta b_low b_high θ_star 1) = B_obs := by
    rw [div_eq_iff (sub_pos.mpr hord_star12).ne', hdiff23, hdiff12]
    have hbal : (1 - θ_star) * NH = θ_star * NL := by
      rw [h1mθ]; dsimp only [θ_star]; ring
    dsimp only [NL, NH] at hbal
    linarith
  have hclosed : ∀ θ : ℝ,
      effectiveBeta b_low b_high θ 1 < effectiveBeta b_low b_high θ 0 →
      (effectiveBeta b_low b_high θ 1 - effectiveBeta b_low b_high θ 2) /
        (effectiveBeta b_low b_high θ 0 - effectiveBeta b_low b_high θ 1) = B_obs →
      θ = θ_star := by
    intro θ hord12 hrat
    have hden_pos : 0 < effectiveBeta b_low b_high θ 0 - effectiveBeta b_low b_high θ 1 :=
      sub_pos.mpr hord12
    have hcross := (div_eq_iff hden_pos.ne').mp hrat
    rw [hdiff23, hdiff12] at hcross
    have hlin : θ * (NL + NH) = NH := by
      dsimp only [NL, NH]
      linarith
    rw [eq_div_iff (add_pos hNL_pos hNH_pos).ne']
    exact hlin
  refine ⟨⟨θ_star, ⟨hθ_pos, hθ_lt1, hord_star23, hord_star12, hratio_star, ?_⟩,
    fun θ h => hclosed θ h.2.2.2.1 h.2.2.2.2.1⟩, hclosed⟩
  intro a0 ha0 hB
  have hiff := (exact_1loop_unification_iff a0 (effectiveBeta b_low b_high θ_star) ha0).1
  obtain ⟨t_U, htU, aU, hall⟩ := hiff.mpr ⟨hord_star23, hord_star12, hratio_star.trans hB.symm⟩
  refine ⟨t_U, htU, aU, fun i => ?_⟩
  rw [invAlphaTwoStage_eq_invAlpha1Loop]
  exact hall i

/-- Witness A (low-threshold `Str[1] = 0` spectrum): `nH = 1, n3 = 2, nS = 52`
(`ΔN_B = 4 + 6 + 52 = 62`, `B = 5/7`). -/
def specLowThreshold : BosonSpectrum :=
  { nH := 1, n3 := 2, nS := 52 }

/-- Witness B (near-Planck `A₄ = SU(5)` adjoint-fragment `Str[1] = 0` spectrum, without graviton):
`n3 = 7, n8 = 5, nS = 1` (`ΔN_B = 21 + 40 + 1 = 62`, `Δb₁ = 0`, above-threshold
`b₁ - b₂ = 74/15 < 5`, `B = 55/74 > B_obs_MZ`, exact two-stage threshold `θ* = 1606/18835 < 1/10`,
and exact blended effective slope `58000/11301 ≈ 5.1323`, near-Planck / sub-Planckian
`~4.1 × 10¹⁷ GeV`). -/
def specPlanckAdjoint : BosonSpectrum :=
  { n3 := 7, n8 := 5, nS := 1 }

/-- Witness C (graviton-included GUT-scale `A₄ = SU(5)` adjoint-fragment `Str[1] = 0` spectrum):
`n3 = 7, n8 = 4, nS = 7` (`ΔN_B = 21 + 32 + 7 = 60`, `Δb₁ = 0`, above-threshold
`b₁ - b₂ = 74/15 < 5`, `B = 125/148 > B_obs_MZ`, exact two-stage threshold `θ* = 7856/25085`,
and exact blended effective slope `85250/15051 ≈ 5.6641`, classic GUT scale `~1.4 × 10¹⁶ GeV`,
NOT Planck scale). -/
def specGutAdjointGraviton : BosonSpectrum :=
  { n3 := 7, n8 := 4, nS := 7 }

/-- Exact certification of Witness A (`specLowThreshold`). -/
theorem witness_specLowThreshold_exact :
    totalStr1 specLowThreshold 0 false = 0 ∧
    totalBeta specLowThreshold 0 = 21 / 5 ∧
    totalBeta specLowThreshold 1 = -(7 / 3) ∧
    totalBeta specLowThreshold 2 = -7 ∧
    totalBeta specLowThreshold 0 - totalBeta specLowThreshold 1 = 98 / 15 ∧
    totalBeta specLowThreshold 1 - totalBeta specLowThreshold 2 = 14 / 3 ∧
    B_ratio_4D (totalBeta specLowThreshold) = 5 / 7 ∧
    |B_ratio_4D (totalBeta specLowThreshold) -
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ| =
      51 / 17500 ∧
    |B_ratio_4D (totalBeta specLowThreshold) -
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ| <
      3 / 1000 := by
  have hsm := smBeta4D_values
  have hb0 : totalBeta specLowThreshold 0 = 21 / 5 := by
    unfold totalBeta deltaBeta specLowThreshold; rw [hsm.1]; norm_num
  have hb1 : totalBeta specLowThreshold 1 = -(7 / 3) := by
    unfold totalBeta deltaBeta specLowThreshold; rw [hsm.2.1]; norm_num
  have hb2 : totalBeta specLowThreshold 2 = -7 := by
    unfold totalBeta deltaBeta specLowThreshold; rw [hsm.2.2]; norm_num
  have hB : B_ratio_4D (totalBeta specLowThreshold) = 5 / 7 := by
    unfold B_ratio_4D; rw [hb0, hb1, hb2]; norm_num
  refine ⟨?_, hb0, hb1, hb2, ?_, ?_, hB, ?_, ?_⟩
  · unfold totalStr1 smSupertrace1 smBosonDOF smFermionDOF extraBosonDOF specLowThreshold
    norm_num
  · rw [hb0, hb1]; norm_num
  · rw [hb1, hb2]; norm_num
  · rw [hB]
    unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
    norm_num
  · rw [hB]
    unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
    norm_num

/-- Exact certification of Witness B (`specPlanckAdjoint`, pure `SU(5)` adjoint fragments,
`Str[1] = 0`, `Δb₁ = 0`, above-threshold `b₁ - b₂ = 74/15 < 5`, `B = 55/74 > B_obs_MZ`, unique
exact intermediate threshold `θ* = 1606/18835 < 1/10`, and exact blended two-stage slope
`b_eff 0 - b_eff 1 = 58000/11301 ∈ (5, 514/100)` — near-Planck / sub-Planckian `~4.1 × 10¹⁷ GeV`). -/
theorem witness_specPlanckAdjoint_exact :
    totalStr1 specPlanckAdjoint 0 false = 0 ∧
    deltaBeta specPlanckAdjoint 0 = 0 ∧
    totalBeta specPlanckAdjoint 0 = 41 / 10 ∧
    totalBeta specPlanckAdjoint 1 = -(5 / 6) ∧
    totalBeta specPlanckAdjoint 2 = -(9 / 2) ∧
    totalBeta specPlanckAdjoint 0 - totalBeta specPlanckAdjoint 1 = 74 / 15 ∧
    totalBeta specPlanckAdjoint 0 - totalBeta specPlanckAdjoint 1 < 5 ∧
    totalBeta specPlanckAdjoint 1 - totalBeta specPlanckAdjoint 2 = 11 / 3 ∧
    B_ratio_4D (totalBeta specPlanckAdjoint) = 55 / 74 ∧
    Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ <
      B_ratio_4D (totalBeta specPlanckAdjoint) ∧
    (∃! θ : ℝ, 0 < θ ∧ θ < 1 ∧
      effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 2 <
        effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 ∧
      effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 <
        effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 ∧
      (effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 -
          effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 2) /
        (effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 -
          effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1) =
        (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) ∧
      (∀ a0 : Fin 3 → ℝ, a0 2 < a0 1 ∧ a0 1 < a0 0 →
        (a0 1 - a0 2) / (a0 0 - a0 1) =
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) →
        ∃ t_U > 0, ∃ aU : ℝ, ∀ i : Fin 3,
          invAlphaTwoStage a0 (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specPlanckAdjoint i : ℝ)) (θ * t_U) t_U i = aU)) ∧
    (∀ θ : ℝ,
      effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 <
        effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 →
      (effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 -
          effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 2) /
        (effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 -
          effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1) =
        (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) →
      θ = 1606 / 18835 ∧ θ < 1 / 10 ∧
      effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 -
        effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 =
        58000 / 11301) := by
  have hsm := smBeta4D_values
  have hd0 : deltaBeta specPlanckAdjoint 0 = 0 := by
    unfold deltaBeta specPlanckAdjoint; norm_num
  have hb0 : totalBeta specPlanckAdjoint 0 = 41 / 10 := by
    unfold totalBeta; rw [hsm.1, hd0]; norm_num
  have hb1 : totalBeta specPlanckAdjoint 1 = -(5 / 6) := by
    unfold totalBeta deltaBeta specPlanckAdjoint; rw [hsm.2.1]; norm_num
  have hb2 : totalBeta specPlanckAdjoint 2 = -(9 / 2) := by
    unfold totalBeta deltaBeta specPlanckAdjoint; rw [hsm.2.2]; norm_num
  have hB : B_ratio_4D (totalBeta specPlanckAdjoint) = 55 / 74 := by
    unfold B_ratio_4D; rw [hb0, hb1, hb2]; norm_num
  have hBgt : Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ <
      B_ratio_4D (totalBeta specPlanckAdjoint) := by
    rw [hB]
    unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
    norm_num
  have hmatch := two_threshold_exact_B_match
    (fun i => (smBeta4D i : ℝ))
    (fun i => (totalBeta specPlanckAdjoint i : ℝ))
    (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ)
    (by rw [hsm.1, hsm.2.1, hsm.2.2]; norm_num)
    (by rw [hb0, hb1, hb2]; norm_num)
    (by
      rw [hsm.1, hsm.2.1, hsm.2.2]
      unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
      norm_num)
    (by
      rw [hb0, hb1, hb2]
      unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
      norm_num)
  have hθ_val :
      (((totalBeta specPlanckAdjoint 1 : ℝ) - (totalBeta specPlanckAdjoint 2 : ℝ)) -
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) *
            ((totalBeta specPlanckAdjoint 0 : ℝ) - (totalBeta specPlanckAdjoint 1 : ℝ))) /
        (((Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) *
            ((smBeta4D 0 : ℝ) - (smBeta4D 1 : ℝ)) -
          ((smBeta4D 1 : ℝ) - (smBeta4D 2 : ℝ))) +
         (((totalBeta specPlanckAdjoint 1 : ℝ) - (totalBeta specPlanckAdjoint 2 : ℝ)) -
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) *
            ((totalBeta specPlanckAdjoint 0 : ℝ) - (totalBeta specPlanckAdjoint 1 : ℝ)))) =
        (1606 / 18835 : ℝ) := by
    rw [hsm.1, hsm.2.1, hsm.2.2, hb0, hb1, hb2]
    unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
    norm_num
  have hbeff_val :
      effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ))
          (1606 / 18835) 0 -
        effectiveBeta (fun i => (smBeta4D i : ℝ)) (fun i => (totalBeta specPlanckAdjoint i : ℝ))
          (1606 / 18835) 1 = 58000 / 11301 := by
    unfold effectiveBeta
    dsimp only
    rw [hsm.1, hsm.2.1, hb0, hb1]
    norm_num
  refine ⟨?_, hd0, hb0, hb1, hb2, ?_, ?_, ?_, hB, hBgt, hmatch.1, ?_⟩
  · unfold totalStr1 smSupertrace1 smBosonDOF smFermionDOF extraBosonDOF specPlanckAdjoint
    norm_num
  · rw [hb0, hb1]; norm_num
  · rw [hb0, hb1]; norm_num
  · rw [hb1, hb2]; norm_num
  · intro θ hord hrat
    have hθ_eq : θ = 1606 / 18835 := (hmatch.2 θ hord hrat).trans hθ_val
    exact ⟨hθ_eq, by rw [hθ_eq]; norm_num, by rw [hθ_eq]; exact hbeff_val⟩

/-- Exact certification of Witness C (`specGutAdjointGraviton`, graviton-included GUT-scale
adjoint-fragment witness: `Str[1] = 0` with `withGraviton := true`, `Δb₁ = 0`, above-threshold
`b₁ - b₂ = 74/15 < 5`, `B = 125/148 > B_obs_MZ`, unique exact intermediate threshold
`θ* = 7856/25085`, and exact blended two-stage slope
`b_eff 0 - b_eff 1 = 85250/15051 ≈ 5.6641` — classic GUT scale `~1.4 × 10¹⁶ GeV`, NOT Planck
scale). -/
theorem witness_specGutAdjointGraviton_exact :
    totalStr1 specGutAdjointGraviton 0 true = 0 ∧
    deltaBeta specGutAdjointGraviton 0 = 0 ∧
    totalBeta specGutAdjointGraviton 0 = 41 / 10 ∧
    totalBeta specGutAdjointGraviton 1 = -(5 / 6) ∧
    totalBeta specGutAdjointGraviton 2 = -5 ∧
    totalBeta specGutAdjointGraviton 0 - totalBeta specGutAdjointGraviton 1 = 74 / 15 ∧
    totalBeta specGutAdjointGraviton 0 - totalBeta specGutAdjointGraviton 1 < 5 ∧
    totalBeta specGutAdjointGraviton 1 - totalBeta specGutAdjointGraviton 2 = 25 / 6 ∧
    B_ratio_4D (totalBeta specGutAdjointGraviton) = 125 / 148 ∧
    Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ <
      B_ratio_4D (totalBeta specGutAdjointGraviton) ∧
    (∃! θ : ℝ, 0 < θ ∧ θ < 1 ∧
      effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 2 <
        effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 ∧
      effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 <
        effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 ∧
      (effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 -
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 2) /
        (effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 -
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1) =
        (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) ∧
      (∀ a0 : Fin 3 → ℝ, a0 2 < a0 1 ∧ a0 1 < a0 0 →
        (a0 1 - a0 2) / (a0 0 - a0 1) =
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) →
        ∃ t_U > 0, ∃ aU : ℝ, ∀ i : Fin 3,
          invAlphaTwoStage a0 (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) (θ * t_U) t_U i = aU)) ∧
    (∀ θ : ℝ,
      effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 <
        effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 →
      (effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 -
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 2) /
        (effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 -
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1) =
        (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) →
      θ = 7856 / 25085 ∧
      effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 -
        effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 = 85250 / 15051) := by
  have hsm := smBeta4D_values
  have hd0 : deltaBeta specGutAdjointGraviton 0 = 0 := by
    unfold deltaBeta specGutAdjointGraviton; norm_num
  have hb0 : totalBeta specGutAdjointGraviton 0 = 41 / 10 := by
    unfold totalBeta; rw [hsm.1, hd0]; norm_num
  have hb1 : totalBeta specGutAdjointGraviton 1 = -(5 / 6) := by
    unfold totalBeta deltaBeta specGutAdjointGraviton; rw [hsm.2.1]; norm_num
  have hb2 : totalBeta specGutAdjointGraviton 2 = -5 := by
    unfold totalBeta deltaBeta specGutAdjointGraviton; rw [hsm.2.2]; norm_num
  have hB : B_ratio_4D (totalBeta specGutAdjointGraviton) = 125 / 148 := by
    unfold B_ratio_4D; rw [hb0, hb1, hb2]; norm_num
  have hBgt : Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ <
      B_ratio_4D (totalBeta specGutAdjointGraviton) := by
    rw [hB]
    unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
    norm_num
  have hmatch := two_threshold_exact_B_match
    (fun i => (smBeta4D i : ℝ))
    (fun i => (totalBeta specGutAdjointGraviton i : ℝ))
    (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ)
    (by rw [hsm.1, hsm.2.1, hsm.2.2]; norm_num)
    (by rw [hb0, hb1, hb2]; norm_num)
    (by
      rw [hsm.1, hsm.2.1, hsm.2.2]
      unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
      norm_num)
    (by
      rw [hb0, hb1, hb2]
      unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
      norm_num)
  have hθ_val :
      (((totalBeta specGutAdjointGraviton 1 : ℝ) - (totalBeta specGutAdjointGraviton 2 : ℝ)) -
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) *
            ((totalBeta specGutAdjointGraviton 0 : ℝ) - (totalBeta specGutAdjointGraviton 1 : ℝ))) /
        (((Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) *
            ((smBeta4D 0 : ℝ) - (smBeta4D 1 : ℝ)) -
          ((smBeta4D 1 : ℝ) - (smBeta4D 2 : ℝ))) +
         (((totalBeta specGutAdjointGraviton 1 : ℝ) - (totalBeta specGutAdjointGraviton 2 : ℝ)) -
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) *
            ((totalBeta specGutAdjointGraviton 0 : ℝ) - (totalBeta specGutAdjointGraviton 1 : ℝ)))) =
        (7856 / 25085 : ℝ) := by
    rw [hsm.1, hsm.2.1, hsm.2.2, hb0, hb1, hb2]
    unfold Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ
    norm_num
  have hbeff_val :
      effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) (7856 / 25085) 0 -
        effectiveBeta (fun i => (smBeta4D i : ℝ))
          (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) (7856 / 25085) 1 = 85250 / 15051 := by
    unfold effectiveBeta
    dsimp only
    rw [hsm.1, hsm.2.1, hb0, hb1]
    norm_num
  refine ⟨?_, hd0, hb0, hb1, hb2, ?_, ?_, ?_, hB, hBgt, hmatch.1, ?_⟩
  · unfold totalStr1 smSupertrace1 smBosonDOF smFermionDOF extraBosonDOF specGutAdjointGraviton
    norm_num
  · rw [hb0, hb1]; norm_num
  · rw [hb0, hb1]; norm_num
  · rw [hb1, hb2]; norm_num
  · intro θ hord hrat
    have hθ_eq : θ = 7856 / 25085 := (hmatch.2 θ hord hrat).trans hθ_val
    exact ⟨hθ_eq, by rw [hθ_eq]; exact hbeff_val⟩

/-- **Headline Theorem 2 (Part 2 — Exact 1-Loop Unification Criterion, Two-Threshold Mediant
Matching & Adjoint-Fragment `Str[1] = 0` Closure):** -/
theorem one_loop_unification_two_threshold_and_planck_adjoint_closure :
    (∀ (a0 b : Fin 3 → ℝ), a0 2 < a0 1 ∧ a0 1 < a0 0 →
      ((∃ t > 0, ∃ aU : ℝ, ∀ i : Fin 3, invAlpha1Loop a0 b t i = aU) ↔
        (b 2 < b 1 ∧ b 1 < b 0 ∧
          (b 1 - b 2) / (b 0 - b 1) = (a0 1 - a0 2) / (a0 0 - a0 1))) ∧
      (∀ t aU : ℝ, 0 < t → (∀ i : Fin 3, invAlpha1Loop a0 b t i = aU) →
        t = 2 * Real.pi * (a0 0 - a0 1) / (b 0 - b 1) ∧
        aU = a0 0 - b 0 * (a0 0 - a0 1) / (b 0 - b 1))) ∧
    (totalStr1 specLowThreshold 0 false = 0 ∧
      B_ratio_4D (totalBeta specLowThreshold) = 5 / 7 ∧
      |B_ratio_4D (totalBeta specLowThreshold) -
        Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ| <
        3 / 1000) ∧
    (totalStr1 specPlanckAdjoint 0 false = 0 ∧
      totalBeta specPlanckAdjoint 0 - totalBeta specPlanckAdjoint 1 = 74 / 15 ∧
      B_ratio_4D (totalBeta specPlanckAdjoint) = 55 / 74 ∧
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ <
        B_ratio_4D (totalBeta specPlanckAdjoint) ∧
      (∃! θ : ℝ, 0 < θ ∧ θ < 1 ∧
        effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 2 <
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 ∧
        effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 <
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 ∧
        (effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 -
            effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 2) /
          (effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 -
            effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1) =
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) ∧
        (∀ a0 : Fin 3 → ℝ, a0 2 < a0 1 ∧ a0 1 < a0 0 →
          (a0 1 - a0 2) / (a0 0 - a0 1) =
            (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) →
          ∃ t_U > 0, ∃ aU : ℝ, ∀ i : Fin 3,
            invAlphaTwoStage a0 (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specPlanckAdjoint i : ℝ)) (θ * t_U) t_U i = aU)) ∧
      (∀ θ : ℝ,
        effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 <
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 →
        (effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 -
            effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 2) /
          (effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 -
            effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1) =
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) →
        θ = 1606 / 18835 ∧ θ < 1 / 10 ∧
        effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 0 -
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specPlanckAdjoint i : ℝ)) θ 1 = 58000 / 11301)) ∧
    (totalStr1 specGutAdjointGraviton 0 true = 0 ∧
      totalBeta specGutAdjointGraviton 0 - totalBeta specGutAdjointGraviton 1 = 74 / 15 ∧
      B_ratio_4D (totalBeta specGutAdjointGraviton) = 125 / 148 ∧
      Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ <
        B_ratio_4D (totalBeta specGutAdjointGraviton) ∧
      (∃! θ : ℝ, 0 < θ ∧ θ < 1 ∧
        effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 2 <
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 ∧
        effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 <
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 ∧
        (effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 -
            effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 2) /
          (effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 -
            effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1) =
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) ∧
        (∀ a0 : Fin 3 → ℝ, a0 2 < a0 1 ∧ a0 1 < a0 0 →
          (a0 1 - a0 2) / (a0 0 - a0 1) =
            (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) →
          ∃ t_U > 0, ∃ aU : ℝ, ∀ i : Fin 3,
            invAlphaTwoStage a0 (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) (θ * t_U) t_U i = aU)) ∧
      (∀ θ : ℝ,
        effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 <
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 →
        (effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 -
            effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 2) /
          (effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 -
            effectiveBeta (fun i => (smBeta4D i : ℝ))
              (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1) =
          (Foundation.Rung2.FourDiamondReflectionPositivityAndRepSplitUnification.B_obs_MZ : ℝ) →
        θ = 7856 / 25085 ∧
        effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 0 -
          effectiveBeta (fun i => (smBeta4D i : ℝ))
            (fun i => (totalBeta specGutAdjointGraviton i : ℝ)) θ 1 = 85250 / 15051)) := by
  have hA := witness_specLowThreshold_exact
  have hB := witness_specPlanckAdjoint_exact
  have hC := witness_specGutAdjointGraviton_exact
  exact ⟨fun a0 b hord => exact_1loop_unification_iff a0 b hord,
    ⟨hA.1, hA.2.2.2.2.2.2.1, hA.2.2.2.2.2.2.2.2⟩,
    ⟨hB.1, hB.2.2.2.2.2.1, hB.2.2.2.2.2.2.2.2.1, hB.2.2.2.2.2.2.2.2.2.1,
      hB.2.2.2.2.2.2.2.2.2.2.1, hB.2.2.2.2.2.2.2.2.2.2.2⟩,
    ⟨hC.1, hC.2.2.2.2.2.1, hC.2.2.2.2.2.2.2.2.1, hC.2.2.2.2.2.2.2.2.2.1,
      hC.2.2.2.2.2.2.2.2.2.2.1, hC.2.2.2.2.2.2.2.2.2.2.2⟩⟩

end OneLoopUnificationAndPlanckAdjointWitnesses

/-! ## Part 3 — Exact Route D′ `1/α_em ↔ 1/α_U ↔ N₅ ↔ Λ/M_Pl` Algebra & Curved-Foam `O(F²)` Dynkin Universality -/

section RouteDPrimeAndCurvedFoamUniversality

/-- Standard `SU(5)` GUT normalization `α_Y⁻¹ = (5 / 3) α_1⁻¹`. -/
noncomputable def alphaYInvOfGUT (α1Inv : ℝ) : ℝ :=
  (5 / 3 : ℝ) * α1Inv

/-- Electromagnetic inverse coupling `α_em⁻¹ = α_Y⁻¹ + α_2⁻¹`. -/
def alphaEmInvOf (αYInv α2Inv : ℝ) : ℝ :=
  αYInv + α2Inv

/-- **Exact `SU(5)` Electromagnetic–Unified Coupling Identity (`1/α_em = (8/3) (1/α_U)`):**
under `α_Y⁻¹ = (5/3) α_1⁻¹` and `α_em⁻¹ = α_Y⁻¹ + α_2⁻¹`, unification `α_1⁻¹ = α_2⁻¹ = α_U⁻¹`
gives `α_em⁻¹ = (8/3) α_U⁻¹` and `sin²θ_W = α_2⁻¹ / α_em⁻¹ = 3 / 8` (directly bridged to Mod 44's
matrix trace proof `su5_gut_weinberg_angle`). -/
theorem su5_em_eq_eight_thirds_unified (α1Inv α2Inv αUInv : ℝ)
    (h1 : α1Inv = αUInv) (h2 : α2Inv = αUInv) :
    alphaEmInvOf (alphaYInvOfGUT α1Inv) α2Inv = (8 / 3 : ℝ) * αUInv ∧
    (αUInv ≠ 0 → α2Inv / alphaEmInvOf (alphaYInvOfGUT α1Inv) α2Inv = 3 / 8) ∧
    (Matrix.trace
        (Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit.genT3 *
          Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit.genT3) /
      Matrix.trace
        (Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit.genQ5 *
          Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit.genQ5) = (3 / 8 : ℂ)) := by
  have h44 := Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit.su5_gut_weinberg_angle
  have hem : alphaEmInvOf (alphaYInvOfGUT α1Inv) α2Inv = (8 / 3 : ℝ) * αUInv := by
    unfold alphaEmInvOf alphaYInvOfGUT
    rw [h1, h2]
    ring
  refine ⟨hem, ?_, h44.2.2.2.2.2.2⟩
  intro hne
  rw [hem, h2]
  field_simp [hne]

/-- **Exact Route D′ Induced-`α_U` & Planck-Cutoff `N₅`-Elimination Theorem:**
1. General positive parameterization: given `1 / α_U = k_g N_5 c_F` and
   `M_Pl_sq a_sq = k_R N_5 c_R` (`N_5, c_F, c_R, M_Pl_sq, a_sq, k_g, k_R > 0`), proves
   `0 < α_U`, exact inverse stack thickness `N_5 = (1 / α_U) / (k_g c_F)`, exact `N_5`-free
   cutoff ratio `1 / (M_Pl_sq a_sq) = (k_g / k_R) (c_F / c_R) α_U`, and
   `√(1 / (M_Pl_sq a_sq)) = √((k_g / k_R) (c_F / c_R) α_U)`;
2. Exact `SU(5)` Route D′ specialization (`k_g = 2 / π`, `k_R = 4 / π`, `α_em = (3/8) α_U`):
   chains directly with Mod 43 `route_dprime_N5_cancellation` to yield
   `M_Pl_sq a_sq α_em = (3 / 4) (c_R / c_F)`, `M_Pl_sq a_sq α_U = 2 (c_R / c_F)`, and
   `1 / (M_Pl_sq a_sq) = (1 / 2) (c_F / c_R) α_U`. -/
theorem route_dprime_unified_cutoff_elimination :
    (∀ {N_5 c_F c_R M_Pl_sq a_sq α_U k_g k_R : ℝ},
      0 < N_5 → 0 < c_F → 0 < c_R → 0 < M_Pl_sq → 0 < a_sq → 0 < k_g → 0 < k_R →
      1 / α_U = k_g * N_5 * c_F →
      M_Pl_sq * a_sq = k_R * N_5 * c_R →
      0 < α_U ∧
      N_5 = (1 / α_U) / (k_g * c_F) ∧
      1 / (M_Pl_sq * a_sq) = (k_g / k_R) * (c_F / c_R) * α_U ∧
      Real.sqrt (1 / (M_Pl_sq * a_sq)) = Real.sqrt ((k_g / k_R) * (c_F / c_R) * α_U)) ∧
    (∀ {N_5 c_F c_R M_Pl_sq a_sq α_U : ℝ},
      0 < N_5 → 0 < c_F → 0 < c_R → 0 < M_Pl_sq → 0 < a_sq →
      1 / α_U = (2 / Real.pi) * c_F * N_5 →
      M_Pl_sq * a_sq = (4 / Real.pi) * c_R * N_5 →
      let α_em : ℝ := (3 / 8 : ℝ) * α_U
      1 / α_em = (16 / (3 * Real.pi)) * c_F * N_5 ∧
      M_Pl_sq * a_sq * α_em = (3 / 4 : ℝ) * (c_R / c_F) ∧
      M_Pl_sq * a_sq * α_U = 2 * (c_R / c_F) ∧
      1 / (M_Pl_sq * a_sq) = (1 / 2 : ℝ) * (c_F / c_R) * α_U) := by
  refine ⟨?_, ?_⟩
  · intro N_5 c_F c_R M_Pl_sq a_sq α_U k_g k_R hN hcF hcR hM ha hkg hkR hαU hMa
    have hinv_pos : 0 < 1 / α_U := by rw [hαU]; positivity
    have hαU_pos : 0 < α_U := one_div_pos.mp hinv_pos
    have hN_eq : N_5 = (1 / α_U) / (k_g * c_F) := by
      rw [hαU]
      field_simp [hkg.ne', hcF.ne']
    have hαU_val : α_U = 1 / (k_g * N_5 * c_F) := by
      have h1 : α_U * (1 / α_U) = 1 := mul_one_div_cancel hαU_pos.ne'
      rw [hαU] at h1
      exact eq_one_div_of_mul_eq_one_left (by linarith)
    have hcut : 1 / (M_Pl_sq * a_sq) = (k_g / k_R) * (c_F / c_R) * α_U := by
      rw [hMa, hαU_val]
      field_simp [hN.ne', hcF.ne', hcR.ne', hkg.ne', hkR.ne']
    exact ⟨hαU_pos, hN_eq, hcut, congrArg Real.sqrt hcut⟩
  · intro N_5 c_F c_R M_Pl_sq a_sq α_U hN hcF hcR hM ha hαU hMa
    dsimp only
    have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    have hαem_inv : 1 / ((3 / 8 : ℝ) * α_U) = (16 / (3 * Real.pi)) * c_F * N_5 := by
      have hdiv : 1 / ((3 / 8 : ℝ) * α_U) = (8 / 3 : ℝ) * (1 / α_U) := by ring
      rw [hdiv, hαU]
      field_simp [hpi]
      ring
    have h43 :=
      Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.route_dprime_N5_cancellation
        hN hcF hαem_inv hMa
    have hprodU : M_Pl_sq * a_sq * α_U = 2 * (c_R / c_F) := by
      have : M_Pl_sq * a_sq * ((3 / 8 : ℝ) * α_U) = (3 / 4 : ℝ) * (c_R / c_F) := h43
      linarith
    have hcut : 1 / (M_Pl_sq * a_sq) = (1 / 2 : ℝ) * (c_F / c_R) * α_U := by
      have hMa_ne : M_Pl_sq * a_sq ≠ 0 := (mul_pos hM ha).ne'
      rw [div_eq_iff hMa_ne]
      have : (1 / 2 : ℝ) * (c_F / c_R) * (M_Pl_sq * a_sq * α_U) = 1 := by
        rw [hprodU]
        field_simp [hcF.ne', hcR.ne']
      linarith
    exact ⟨hαem_inv, h43, hprodU, hcut⟩

/-- Quadratic `O(F²)` curved-4D-foam induced gauge stiffness for gauge sector `i ∈ Fin 3` over
any finite dual-plaquette complex `P` with geometric weights `w : P → ℝ` and representation
Dynkin sums `T : Fin 3 → ℝ`. -/
def curvedFoamStiffness {P : Type*} [Fintype P] (w : P → ℝ) (T : Fin 3 → ℝ) (i : Fin 3) : ℝ :=
  (∑ p : P, w p) * T i

/-- Single-generation SM Dynkin vector `((3/5) ∑ Y², ∑ T₂, ∑ T₃)` imported directly from Mod 43. -/
noncomputable def sm1GenDynkin : Fin 3 → ℝ :=
  ![(3 / 5 : ℝ) * (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.sumY2_1gen : ℝ),
    (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.sumT2_1gen : ℝ),
    (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.sumT3_1gen : ℝ)]

/-- Single-generation SM + `ν_R` Dynkin vector imported directly from Mod 43. -/
noncomputable def sm1GenDynkinWithNuR : Fin 3 → ℝ :=
  ![(3 / 5 : ℝ) *
      (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.sumY2_1gen_with_nuR : ℝ),
    (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.sumT2_1gen_with_nuR : ℝ),
    (Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.sumT3_1gen_with_nuR : ℝ)]

/-- **Curved-4D-Foam `O(F²)` Dynkin Universality No-Go Theorem:**
for ANY finite curved dual-plaquette complex `P` and ANY geometric plaquette weights `w : P → ℝ`:
1. If `T 0 = T 1 ∧ T 1 = T 2`, then `Π_ind(w, T, 0) = Π_ind(w, T, 1) = Π_ind(w, T, 2)`;
2. Whenever `∑ p, w p ≠ 0` and `T j ≠ 0`, the ratio `Π_ind(w, T, i) / Π_ind(w, T, j) = T i / T j`
   is identically independent of the curved foam weights `w`;
3. For every complete SM fermion generation (with or without `ν_R`, imported from Mod 43
   `sm_one_gen_dynkin_universality`) and any generation count `Ng`, all three SM sectors obtain
   the IDENTICAL `O(F²)` induced gauge stiffness `2 * Ng * ∑ p, w p`. Thus curved 4D foam geometry
   alone at quadratic Maxwell order `O(F²)` CANNOT split universal complete-generation fermion
   couplings. -/
theorem curved_foam_induced_stiffness_dynkin_universal :
    (∀ {P : Type} [Fintype P] (w : P → ℝ) (T : Fin 3 → ℝ),
      T 0 = T 1 ∧ T 1 = T 2 →
      curvedFoamStiffness w T 0 = curvedFoamStiffness w T 1 ∧
      curvedFoamStiffness w T 1 = curvedFoamStiffness w T 2) ∧
    (∀ {P : Type} [Fintype P] (w : P → ℝ) (T : Fin 3 → ℝ) (i j : Fin 3),
      (∑ p : P, w p) ≠ 0 → T j ≠ 0 →
      curvedFoamStiffness w T i / curvedFoamStiffness w T j = T i / T j) ∧
    (∀ {P : Type} [Fintype P] (w : P → ℝ) (Ng : ℝ),
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkin i) 0 =
        curvedFoamStiffness w (fun i => Ng * sm1GenDynkin i) 1 ∧
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkin i) 1 =
        curvedFoamStiffness w (fun i => Ng * sm1GenDynkin i) 2 ∧
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkin i) 0 = 2 * Ng * (∑ p : P, w p) ∧
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkinWithNuR i) 0 =
        curvedFoamStiffness w (fun i => Ng * sm1GenDynkinWithNuR i) 1 ∧
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkinWithNuR i) 1 =
        curvedFoamStiffness w (fun i => Ng * sm1GenDynkinWithNuR i) 2 ∧
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkinWithNuR i) 0 = 2 * Ng * (∑ p : P, w p)) := by
  have h43 :=
    Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.sm_one_gen_dynkin_universality
  have hsm15 : sm1GenDynkin 0 = 2 ∧ sm1GenDynkin 1 = 2 ∧ sm1GenDynkin 2 = 2 := by
    refine ⟨?_, ?_, ?_⟩
    · simp only [sm1GenDynkin, Matrix.cons_val_zero, h43.2.2.1]; norm_num
    · simp only [sm1GenDynkin, Matrix.cons_val_one, Matrix.cons_val_zero, h43.2.1]; norm_num
    · simp only [sm1GenDynkin, Matrix.cons_val_two, Matrix.tail_cons, Matrix.head_cons, h43.1]
      norm_num
  have hsm16 : sm1GenDynkinWithNuR 0 = 2 ∧ sm1GenDynkinWithNuR 1 = 2 ∧
      sm1GenDynkinWithNuR 2 = 2 := by
    have hYq : Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions.sumY2_1gen_with_nuR =
        10 / 3 := by linarith [h43.2.2.2.2.2.2]
    refine ⟨?_, ?_, ?_⟩
    · simp only [sm1GenDynkinWithNuR, Matrix.cons_val_zero, hYq]; norm_num
    · simp only [sm1GenDynkinWithNuR, Matrix.cons_val_one, Matrix.cons_val_zero,
        h43.2.2.2.2.2.1]
      norm_num
    · simp only [sm1GenDynkinWithNuR, Matrix.cons_val_two, Matrix.tail_cons, Matrix.head_cons,
        h43.2.2.2.2.1]
      norm_num
  refine ⟨?_, ?_, ?_⟩
  · intro P _ w T ⟨h01, h12⟩
    unfold curvedFoamStiffness
    exact ⟨by rw [h01], by rw [h12]⟩
  · intro P _ w T i j hw _
    unfold curvedFoamStiffness
    exact mul_div_mul_left (T i) (T j) hw
  · intro P _ w Ng
    unfold curvedFoamStiffness
    dsimp only
    rw [hsm15.1, hsm15.2.1, hsm15.2.2, hsm16.1, hsm16.2.1, hsm16.2.2]
    refine ⟨rfl, rfl, by ring, rfl, rfl, by ring⟩

/-- **Headline Theorem 3 (Part 3 — Exact Route D′ `1/α_em ↔ 1/α_U ↔ N₅ ↔ Λ/M_Pl` Algebra &
Curved-Foam `O(F²)` Dynkin Universality No-Go):** -/
theorem route_dprime_induced_alpha_and_curved_foam_dynkin_universality :
    (∀ α1Inv α2Inv αUInv : ℝ, α1Inv = αUInv → α2Inv = αUInv →
      alphaEmInvOf (alphaYInvOfGUT α1Inv) α2Inv = (8 / 3 : ℝ) * αUInv ∧
      (αUInv ≠ 0 → α2Inv / alphaEmInvOf (alphaYInvOfGUT α1Inv) α2Inv = 3 / 8)) ∧
    (∀ {N_5 c_F c_R M_Pl_sq a_sq α_U k_g k_R : ℝ},
      0 < N_5 → 0 < c_F → 0 < c_R → 0 < M_Pl_sq → 0 < a_sq → 0 < k_g → 0 < k_R →
      1 / α_U = k_g * N_5 * c_F →
      M_Pl_sq * a_sq = k_R * N_5 * c_R →
      0 < α_U ∧
      N_5 = (1 / α_U) / (k_g * c_F) ∧
      1 / (M_Pl_sq * a_sq) = (k_g / k_R) * (c_F / c_R) * α_U ∧
      Real.sqrt (1 / (M_Pl_sq * a_sq)) = Real.sqrt ((k_g / k_R) * (c_F / c_R) * α_U)) ∧
    (∀ {N_5 c_F c_R M_Pl_sq a_sq α_U : ℝ},
      0 < N_5 → 0 < c_F → 0 < c_R → 0 < M_Pl_sq → 0 < a_sq →
      1 / α_U = (2 / Real.pi) * c_F * N_5 →
      M_Pl_sq * a_sq = (4 / Real.pi) * c_R * N_5 →
      M_Pl_sq * a_sq * ((3 / 8 : ℝ) * α_U) = (3 / 4 : ℝ) * (c_R / c_F) ∧
      M_Pl_sq * a_sq * α_U = 2 * (c_R / c_F) ∧
      1 / (M_Pl_sq * a_sq) = (1 / 2 : ℝ) * (c_F / c_R) * α_U) ∧
    (∀ {P : Type} [Fintype P] (w : P → ℝ) (Ng : ℝ),
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkin i) 0 =
        curvedFoamStiffness w (fun i => Ng * sm1GenDynkin i) 1 ∧
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkin i) 1 =
        curvedFoamStiffness w (fun i => Ng * sm1GenDynkin i) 2 ∧
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkinWithNuR i) 0 =
        curvedFoamStiffness w (fun i => Ng * sm1GenDynkinWithNuR i) 1 ∧
      curvedFoamStiffness w (fun i => Ng * sm1GenDynkinWithNuR i) 1 =
        curvedFoamStiffness w (fun i => Ng * sm1GenDynkinWithNuR i) 2) ∧
    (∀ {P : Type} [Fintype P] (w : P → ℝ) (T : Fin 3 → ℝ) (i j : Fin 3),
      (∑ p : P, w p) ≠ 0 → T j ≠ 0 →
      curvedFoamStiffness w T i / curvedFoamStiffness w T j = T i / T j) := by
  have hrd := route_dprime_unified_cutoff_elimination
  refine ⟨fun a1 a2 aU h1 h2 =>
    let r := su5_em_eq_eight_thirds_unified a1 a2 aU h1 h2; ⟨r.1, r.2.1⟩,
    fun hN hcF hcR hM ha hkg hkR hα hMa => hrd.1 hN hcF hcR hM ha hkg hkR hα hMa,
    fun hN hcF hcR hM ha hα hMa =>
      let r := hrd.2 hN hcF hcR hM ha hα hMa; ⟨r.2.1, r.2.2.1, r.2.2.2⟩,
    fun w Ng =>
      let r := curved_foam_induced_stiffness_dynkin_universal.2.2 w Ng
      ⟨r.1, r.2.1, r.2.2.2.1, r.2.2.2.2.1⟩,
    fun w T i j hw hT => curved_foam_induced_stiffness_dynkin_universal.2.1 w T i j hw hT⟩

end RouteDPrimeAndCurvedFoamUniversality

/-! ## Part 4 — Zero-Knob `Coherence Capital` Selection of 5D Stack Thickness `N₅`, Exact Kaplan Thickness Hierarchy No-Go & `Spine.clr` Rooting -/

section BulkStackCapitalAndKaplanHierarchy

/-- Zero-knob polynomial bulk-stack Coherence Capital:
`C_sq(γ, L) = capital ((1 - exp(-(γ L)))²) (1 / L)`. -/
noncomputable def stackCapitalSq (γ L : ℝ) : ℝ :=
  capital ((1 - Real.exp (-(γ * L))) ^ 2) (1 / L)

/-- Exponentially damped bulk-stack Coherence Capital:
`C_exp(γ, δ, L) = capital (1 - exp(-(γ L))) (exp(-(δ L)))`. -/
noncomputable def stackCapitalExp (γ δ L : ℝ) : ℝ :=
  capital (1 - Real.exp (-(γ * L))) (Real.exp (-(δ * L)))

/-- Criticality residual `g(x) = exp(x) - (2 x + 1)` governing the stationary point of
`stackCapitalSq`. -/
noncomputable def stackCritFun (x : ℝ) : ℝ :=
  Real.exp x - (2 * x + 1)

lemma exp_five_fourths_lt : Real.exp (5 / 4 : ℝ) < 7 / 2 := by
  have he : Real.exp 1 < 272 / 100 := lt_trans Real.exp_one_lt_d9 (by norm_num)
  have hpow4 : (Real.exp (5 / 4 : ℝ)) ^ 4 = (Real.exp 1) ^ 5 := by
    rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]
    congr 1
    norm_num
  have hlt4 : (Real.exp (5 / 4 : ℝ)) ^ 4 < (7 / 2 : ℝ) ^ 4 := by
    rw [hpow4]
    have h1 : (Real.exp 1) ^ 5 < (272 / 100 : ℝ) ^ 5 :=
      pow_lt_pow_left₀ he (Real.exp_pos 1).le (by norm_num)
    exact lt_trans h1 (by norm_num)
  by_contra hge
  push Not at hge
  have : (7 / 2 : ℝ) ^ 4 ≤ (Real.exp (5 / 4 : ℝ)) ^ 4 :=
    pow_le_pow_left₀ (by norm_num) hge 4
  linarith

lemma exp_63_div_50_gt : (88 / 25 : ℝ) < Real.exp (63 / 50 : ℝ) := by
  have hsum := Real.sum_le_exp_of_nonneg (show (0 : ℝ) ≤ 63 / 50 by norm_num) 7
  have hval : (∑ i ∈ Finset.range 7, (63 / 50 : ℝ) ^ i / (i.factorial : ℝ)) > 88 / 25 := by
    simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, Nat.factorial]
    norm_num
  linarith

lemma exp_neg_63_div_50_gt_quarter : (1 / 4 : ℝ) < Real.exp (-(63 / 50 : ℝ)) := by
  have he : Real.exp 1 < 272 / 100 := lt_trans Real.exp_one_lt_d9 (by norm_num)
  have hpow3 : (Real.exp (4 / 3 : ℝ)) ^ 3 = (Real.exp 1) ^ 4 := by
    rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]
    congr 1
    norm_num
  have h43_lt4 : Real.exp (4 / 3 : ℝ) < 4 := by
    have hlt3 : (Real.exp (4 / 3 : ℝ)) ^ 3 < (4 : ℝ) ^ 3 := by
      rw [hpow3]
      have h1 : (Real.exp 1) ^ 4 < (272 / 100 : ℝ) ^ 4 :=
        pow_lt_pow_left₀ he (Real.exp_pos 1).le (by norm_num)
      exact lt_trans h1 (by norm_num)
    by_contra hge
    push Not at hge
    have : (4 : ℝ) ^ 3 ≤ (Real.exp (4 / 3 : ℝ)) ^ 3 :=
      pow_le_pow_left₀ (by norm_num) hge 3
    linarith
  have hlt4 : Real.exp (63 / 50 : ℝ) < 4 :=
    lt_trans (Real.exp_lt_exp.mpr (by norm_num : (63 / 50 : ℝ) < 4 / 3)) h43_lt4
  rw [Real.exp_neg, one_div]
  exact inv_strictAnti₀ (Real.exp_pos _) hlt4

lemma stackCritFun_hasDerivAt (x : ℝ) :
    HasDerivAt stackCritFun (Real.exp x - 2) x := by
  unfold stackCritFun
  have h1 : HasDerivAt Real.exp (Real.exp x) x := Real.hasDerivAt_exp x
  have h2 : HasDerivAt (fun t : ℝ => 2 * t + 1) 2 x := by
    simpa using ((hasDerivAt_id x).const_mul (2 : ℝ)).add_const (1 : ℝ)
  exact h1.sub h2

/-- Unique positive root `x* ∈ (5/4, 63/50)` of `exp(x) = 2 x + 1`, with exact sign law on
`(0, ∞)`. -/
theorem stackCritFun_unique_pos_root :
    ∃! x_star : ℝ, 0 < x_star ∧ Real.exp x_star = 2 * x_star + 1 ∧
      (5 / 4 : ℝ) < x_star ∧ x_star < 63 / 50 ∧
      (∀ x : ℝ, 0 < x → x < x_star → stackCritFun x < 0) ∧
      (∀ x : ℝ, x_star < x → 0 < stackCritFun x) := by
  have hcont : Continuous stackCritFun := by
    unfold stackCritFun; fun_prop
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hlog2_lt : Real.log 2 < 5 / 4 := by
    rw [Real.log_lt_iff_lt_exp (by norm_num)]
    have h := Real.add_one_le_exp (5 / 4 : ℝ)
    linarith
  have hanti : StrictAntiOn stackCritFun (Set.Icc 0 (Real.log 2)) := by
    refine strictAntiOn_of_deriv_neg (convex_Icc 0 (Real.log 2)) hcont.continuousOn ?_
    intro x hx
    rw [interior_Icc] at hx
    rw [(stackCritFun_hasDerivAt x).deriv]
    have hexp : Real.exp x < 2 := by
      calc Real.exp x < Real.exp (Real.log 2) := Real.exp_lt_exp.mpr hx.2
        _ = 2 := Real.exp_log (by norm_num)
    linarith
  have hmono : StrictMonoOn stackCritFun (Set.Ici (Real.log 2)) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici (Real.log 2)) hcont.continuousOn ?_
    intro x hx
    rw [interior_Ici] at hx
    rw [(stackCritFun_hasDerivAt x).deriv]
    have hexp : 2 < Real.exp x := by
      calc (2 : ℝ) = Real.exp (Real.log 2) := (Real.exp_log (by norm_num)).symm
        _ < Real.exp x := Real.exp_lt_exp.mpr hx
    linarith
  have hg0 : stackCritFun 0 = 0 := by unfold stackCritFun; norm_num
  have hg_left : stackCritFun (5 / 4) < 0 := by
    unfold stackCritFun; linarith [exp_five_fourths_lt]
  have hg_right : 0 < stackCritFun (63 / 50) := by
    unfold stackCritFun; linarith [exp_63_div_50_gt]
  have hmem : (0 : ℝ) ∈ Set.Icc (stackCritFun (5 / 4)) (stackCritFun (63 / 50)) :=
    ⟨hg_left.le, hg_right.le⟩
  obtain ⟨x_star, hx_icc, hx_zero⟩ := intermediate_value_Icc (by norm_num : (5 / 4 : ℝ) ≤ 63 / 50)
    hcont.continuousOn hmem
  have hx_gt : (5 / 4 : ℝ) < x_star := by
    rcases eq_or_lt_of_le hx_icc.1 with h | h
    · rw [← h] at hx_zero; linarith
    · exact h
  have hx_lt : x_star < 63 / 50 := by
    rcases eq_or_lt_of_le hx_icc.2 with h | h
    · rw [h] at hx_zero; linarith
    · exact h
  have hx_pos : 0 < x_star := by linarith
  have hx_eq : Real.exp x_star = 2 * x_star + 1 := by
    unfold stackCritFun at hx_zero; linarith
  have hneg : ∀ x : ℝ, 0 < x → x < x_star → stackCritFun x < 0 := by
    intro x hx0 hxx
    by_cases hle : x ≤ Real.log 2
    · have := hanti ⟨le_refl 0, hlog2_pos.le⟩ ⟨hx0.le, hle⟩ hx0
      linarith
    · push Not at hle
      have := hmono hle.le (le_of_lt (lt_trans hlog2_lt hx_gt)) hxx
      linarith
  have hpos : ∀ x : ℝ, x_star < x → 0 < stackCritFun x := by
    intro x hxx
    have hxs_ge : Real.log 2 ≤ x_star := le_of_lt (lt_trans hlog2_lt hx_gt)
    have := hmono hxs_ge (le_trans hxs_ge hxx.le) hxx
    linarith
  refine ⟨x_star, ⟨hx_pos, hx_eq, hx_gt, hx_lt, hneg, hpos⟩, ?_⟩
  intro y ⟨hy_pos, hy_eq, _, _, _, _⟩
  have hy_zero : stackCritFun y = 0 := by unfold stackCritFun; linarith
  rcases lt_trichotomy y x_star with hlt | heq | hgt
  · linarith [hneg y hy_pos hlt]
  · exact heq
  · linarith [hpos y hgt]

/-- Exact derivative of `stackCapitalSq γ` at any `L ≠ 0`. -/
theorem stackCapitalSq_hasDerivAt (γ L : ℝ) (hL : L ≠ 0) :
    HasDerivAt (stackCapitalSq γ)
      ((1 - Real.exp (-(γ * L))) * ((2 * (γ * L) + 1) * Real.exp (-(γ * L)) - 1) / L ^ 2) L := by
  have h1 : HasDerivAt (fun t : ℝ => -(γ * t)) (-γ) L := by
    have hmul : HasDerivAt (fun t : ℝ => γ * t) γ L := by
      simpa using (hasDerivAt_id L).const_mul γ
    exact hmul.fun_neg
  have h2 : HasDerivAt (fun t : ℝ => 1 - Real.exp (-(γ * t))) (γ * Real.exp (-(γ * L))) L := by
    have hs := (hasDerivAt_const L (1 : ℝ)).fun_sub h1.exp
    convert hs using 1
    ring
  have h3 : HasDerivAt (fun t : ℝ => (1 - Real.exp (-(γ * t))) ^ 2)
      (2 * (1 - Real.exp (-(γ * L))) * (γ * Real.exp (-(γ * L)))) L := by
    simpa [pow_one] using h2.fun_pow 2
  have h4 : HasDerivAt (fun t : ℝ => 1 / t) (-(1 / L ^ 2)) L := by
    have hd := (hasDerivAt_const L (1 : ℝ)).fun_div (hasDerivAt_id L) hL
    convert hd using 1
    simp only [id_eq]
    ring
  have hprod := h3.fun_mul h4
  have hfun : (fun t : ℝ => (1 - Real.exp (-(γ * t))) ^ 2 * (1 / t)) = stackCapitalSq γ := by
    funext t; unfold stackCapitalSq capital; rfl
  rw [hfun] at hprod
  convert hprod using 1
  field_simp [hL]
  ring

/-- **Zero-Knob Bulk-Stack `Coherence Capital` Unique Global Maximum & Polynomial Overlap Lower
Bound (`bulk_stack_capital_unique_max`):**
for ANY bulk localization rate `γ > 0`:
1. Exact derivative formula for `stackCapitalSq γ` on `(0, ∞)`;
2. There exists a **UNIQUE** global maximizer `L* > 0` (`L* = x* / γ` with `5/4 < γ L* < 63/50`
   and `Real.exp (γ L*) = 2 (γ L*) + 1`) such that
   `∀ L > 0, L ≠ L* → stackCapitalSq γ L < stackCapitalSq γ L*`;
3. **Honest Polynomial Kaplan No-Go:** at the unique zero-knob optimum `L*`, the residual chiral
   overlap satisfies `Real.exp (-(γ * L*)) > Real.exp (-(63 / 50)) > 1 / 4`, proving formally
   that polynomial `O(1)`-exponent `Coherence Capital` alone cannot produce an exponentially
   suppressed Kaplan zero-mode mass (`≪ 10⁻¹⁶`). -/
theorem bulk_stack_capital_unique_max (γ : ℝ) (hγ : 0 < γ) :
    (∀ L : ℝ, 0 < L →
      HasDerivAt (stackCapitalSq γ)
        ((1 - Real.exp (-(γ * L))) * ((2 * (γ * L) + 1) * Real.exp (-(γ * L)) - 1) / L ^ 2) L) ∧
    (∃! L_star : ℝ, 0 < L_star ∧
      Real.exp (γ * L_star) = 2 * (γ * L_star) + 1 ∧
      (5 / 4 : ℝ) < γ * L_star ∧ γ * L_star < 63 / 50 ∧
      (∀ L : ℝ, 0 < L → L ≠ L_star → stackCapitalSq γ L < stackCapitalSq γ L_star) ∧
      (1 / 4 : ℝ) < Real.exp (-(γ * L_star))) := by
  obtain ⟨x_star, ⟨hx_pos, hx_eq, hx_gt, hx_lt, hneg, hpos⟩, hx_uniq⟩ :=
    stackCritFun_unique_pos_root
  set L_star : ℝ := x_star / γ
  have hL_pos : 0 < L_star := div_pos hx_pos hγ
  have hγL : γ * L_star = x_star := mul_div_cancel₀ x_star hγ.ne'
  have hcontOn : ContinuousOn (stackCapitalSq γ) (Set.Ioi 0) := by
    intro L hL
    exact (stackCapitalSq_hasDerivAt γ L (ne_of_gt hL)).continuousAt.continuousWithinAt
  have hderiv_sign : ∀ L : ℝ, 0 < L →
      (1 - Real.exp (-(γ * L))) * ((2 * (γ * L) + 1) * Real.exp (-(γ * L)) - 1) / L ^ 2 =
        -(1 - Real.exp (-(γ * L))) * Real.exp (-(γ * L)) * stackCritFun (γ * L) / L ^ 2 := by
    intro L _
    unfold stackCritFun
    have hexp : Real.exp (-(γ * L)) * Real.exp (γ * L) = 1 := by
      rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
    have hlin : (2 * (γ * L) + 1) * Real.exp (-(γ * L)) - 1 =
        -Real.exp (-(γ * L)) * (Real.exp (γ * L) - (2 * (γ * L) + 1)) := by
      calc (2 * (γ * L) + 1) * Real.exp (-(γ * L)) - 1
          = (2 * (γ * L) + 1) * Real.exp (-(γ * L)) -
              Real.exp (-(γ * L)) * Real.exp (γ * L) := by rw [hexp]
        _ = -Real.exp (-(γ * L)) * (Real.exp (γ * L) - (2 * (γ * L) + 1)) := by ring
    rw [hlin]
    ring
  have hmono : StrictMonoOn (stackCapitalSq γ) (Set.Ioc 0 L_star) := by
    refine strictMonoOn_of_deriv_pos (convex_Ioc 0 L_star)
      (hcontOn.mono Set.Ioc_subset_Ioi_self) ?_
    intro L hL
    rw [interior_Ioc] at hL
    rw [(stackCapitalSq_hasDerivAt γ L hL.1.ne').deriv, hderiv_sign L hL.1]
    have hγL_pos : 0 < γ * L := mul_pos hγ hL.1
    have hγL_lt : γ * L < x_star := by
      calc γ * L < γ * L_star := mul_lt_mul_of_pos_left hL.2 hγ
        _ = x_star := hγL
    have h1m : 0 < 1 - Real.exp (-(γ * L)) := by
      have : Real.exp (-(γ * L)) < 1 := Real.exp_lt_one_iff.mpr (neg_lt_zero.mpr hγL_pos)
      linarith
    have hcrit : stackCritFun (γ * L) < 0 := hneg (γ * L) hγL_pos hγL_lt
    have he_pos : 0 < Real.exp (-(γ * L)) := Real.exp_pos _
    have hL2 : 0 < L ^ 2 := sq_pos_of_pos hL.1
    have hnum : 0 < -(1 - Real.exp (-(γ * L))) * Real.exp (-(γ * L)) * stackCritFun (γ * L) := by
      have hprod1 : 0 < (1 - Real.exp (-(γ * L))) * Real.exp (-(γ * L)) := mul_pos h1m he_pos
      nlinarith
    exact div_pos hnum hL2
  have hanti : StrictAntiOn (stackCapitalSq γ) (Set.Ici L_star) := by
    refine strictAntiOn_of_deriv_neg (convex_Ici L_star)
      (hcontOn.mono (fun L hL => lt_of_lt_of_le hL_pos hL)) ?_
    intro L hL
    rw [interior_Ici] at hL
    have hL0 : 0 < L := lt_trans hL_pos hL
    rw [(stackCapitalSq_hasDerivAt γ L hL0.ne').deriv, hderiv_sign L hL0]
    have hγL_pos : 0 < γ * L := mul_pos hγ hL0
    have hγL_gt : x_star < γ * L := by
      calc x_star = γ * L_star := hγL.symm
        _ < γ * L := mul_lt_mul_of_pos_left hL hγ
    have h1m : 0 < 1 - Real.exp (-(γ * L)) := by
      have : Real.exp (-(γ * L)) < 1 := Real.exp_lt_one_iff.mpr (neg_lt_zero.mpr hγL_pos)
      linarith
    have hcrit : 0 < stackCritFun (γ * L) := hpos (γ * L) hγL_gt
    have he_pos : 0 < Real.exp (-(γ * L)) := Real.exp_pos _
    have hL2 : 0 < L ^ 2 := sq_pos_of_pos hL0
    have hnum : -(1 - Real.exp (-(γ * L))) * Real.exp (-(γ * L)) * stackCritFun (γ * L) < 0 := by
      have hprod1 : 0 < (1 - Real.exp (-(γ * L))) * Real.exp (-(γ * L)) := mul_pos h1m he_pos
      nlinarith
    exact div_neg_of_neg_of_pos hnum hL2
  have hmax : ∀ L : ℝ, 0 < L → L ≠ L_star → stackCapitalSq γ L < stackCapitalSq γ L_star := by
    intro L hL hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · exact hmono ⟨hL, hlt.le⟩ ⟨hL_pos, le_refl _⟩ hlt
    · exact hanti Set.self_mem_Ici hgt.le hgt
  have hoverlap : (1 / 4 : ℝ) < Real.exp (-(γ * L_star)) := by
    rw [hγL]
    exact lt_trans exp_neg_63_div_50_gt_quarter (Real.exp_lt_exp.mpr (neg_lt_neg hx_lt))
  refine ⟨fun L hL => stackCapitalSq_hasDerivAt γ L hL.ne',
    ⟨L_star, ⟨hL_pos, by rw [hγL]; exact hx_eq, by rw [hγL]; exact hx_gt,
      by rw [hγL]; exact hx_lt, hmax, hoverlap⟩, ?_⟩⟩
  intro L' ⟨hL'pos, hL'eq, _, _, _, _⟩
  have hx' : γ * L' = x_star := by
    apply hx_uniq (γ * L')
    have hpos' : 0 < γ * L' := mul_pos hγ hL'pos
    have : γ * L' = x_star := by
      rcases lt_trichotomy (γ * L') x_star with hlt | heq | hgt
      · exfalso
        have := hneg (γ * L') hpos' hlt
        unfold stackCritFun at this; linarith
      · exact heq
      · exfalso
        have := hpos (γ * L') hgt
        unfold stackCritFun at this; linarith
    rw [this]
    exact ⟨hx_pos, hx_eq, hx_gt, hx_lt, hneg, hpos⟩
  rw [← hγL] at hx'
  exact mul_left_cancel₀ hγ.ne' hx'

/-- **Exact Exponential-Damped Stack Capital & Kaplan Thickness Hierarchy Theorem
(`kaplan_stack_hierarchy_theorem`):**
for ANY bulk localization rate `γ > 0` and exponential bulk dilution rate `δ > 0`:
1. Exact derivative `HasDerivAt (stackCapitalExp γ δ) (exp(-(δ L)) ((γ + δ) exp(-(γ L)) - δ)) L`;
2. `L_exp* = (1 / γ) * Real.log (1 + γ / δ) > 0` is the STRICT UNIQUE GLOBAL MAXIMUM of
   `stackCapitalExp γ δ` over ALL `L : ℝ` (hence over `(0, ∞)`):
   `∀ L : ℝ, L ≠ L_exp* → stackCapitalExp γ δ L < stackCapitalExp γ δ L_exp*`;
3. At the optimum `L_exp*`, the residual chiral overlap equals **`δ / (γ + δ)`** identically;
4. For ANY target hierarchy tolerance `ε ∈ (0, 1)`, the optimum achieves
   `Real.exp (-(γ * L_exp*)) < ε` iff `δ * (1 - ε) < ε * γ` (equivalently `δ / γ < ε / (1 - ε)`). -/
theorem kaplan_stack_hierarchy_theorem (γ δ : ℝ) (hγ : 0 < γ) (hδ : 0 < δ) :
    let L_exp : ℝ := (1 / γ) * Real.log (1 + γ / δ)
    0 < L_exp ∧
    (∀ L : ℝ, HasDerivAt (stackCapitalExp γ δ)
      (Real.exp (-(δ * L)) * ((γ + δ) * Real.exp (-(γ * L)) - δ)) L) ∧
    (∀ L : ℝ, L ≠ L_exp → stackCapitalExp γ δ L < stackCapitalExp γ δ L_exp) ∧
    Real.exp (-(γ * L_exp)) = δ / (γ + δ) ∧
    (∀ ε : ℝ, 0 < ε → ε < 1 →
      (Real.exp (-(γ * L_exp)) < ε ↔ δ * (1 - ε) < ε * γ)) := by
  dsimp only
  set L_exp : ℝ := (1 / γ) * Real.log (1 + γ / δ)
  have h1g : 1 < 1 + γ / δ := by
    have : 0 < γ / δ := div_pos hγ hδ
    linarith
  have hL_pos : 0 < L_exp := mul_pos (one_div_pos.mpr hγ) (Real.log_pos h1g)
  have hγL : γ * L_exp = Real.log (1 + γ / δ) := by
    dsimp only [L_exp]
    field_simp [hγ.ne']
  have hderiv : ∀ L : ℝ, HasDerivAt (stackCapitalExp γ δ)
      (Real.exp (-(δ * L)) * ((γ + δ) * Real.exp (-(γ * L)) - δ)) L := by
    intro L
    have h1 : HasDerivAt (fun t : ℝ => 1 - Real.exp (-(γ * t))) (γ * Real.exp (-(γ * L))) L := by
      have ha : HasDerivAt (fun t : ℝ => -(γ * t)) (-γ) L := by
        have hmul : HasDerivAt (fun t : ℝ => γ * t) γ L := by
          simpa using (hasDerivAt_id L).const_mul γ
        exact hmul.fun_neg
      convert (hasDerivAt_const L (1 : ℝ)).fun_sub ha.exp using 1
      ring
    have h2 : HasDerivAt (fun t : ℝ => Real.exp (-(δ * t))) (-δ * Real.exp (-(δ * L))) L := by
      have hb : HasDerivAt (fun t : ℝ => -(δ * t)) (-δ) L := by
        have hmul : HasDerivAt (fun t : ℝ => δ * t) δ L := by
          simpa using (hasDerivAt_id L).const_mul δ
        exact hmul.fun_neg
      convert hb.exp using 1
      ring
    have hprod := h1.fun_mul h2
    have hfun : (fun t : ℝ => (1 - Real.exp (-(γ * t))) * Real.exp (-(δ * t))) =
        stackCapitalExp γ δ := by
      funext t; unfold stackCapitalExp capital; rfl
    rw [hfun] at hprod
    convert hprod using 1
    ring
  have hcont : Continuous (stackCapitalExp γ δ) :=
    continuous_iff_continuousAt.mpr fun L => (hderiv L).continuousAt
  have hmono : StrictMonoOn (stackCapitalExp γ δ) (Set.Iic L_exp) := by
    refine strictMonoOn_of_deriv_pos (convex_Iic L_exp) hcont.continuousOn ?_
    intro L hL
    rw [interior_Iic] at hL
    rw [(hderiv L).deriv]
    have hγL_lt : γ * L < Real.log (1 + γ / δ) := by
      calc γ * L < γ * L_exp := mul_lt_mul_of_pos_left hL hγ
        _ = Real.log (1 + γ / δ) := hγL
    have hexp_lt : Real.exp (γ * L) < 1 + γ / δ := by
      calc Real.exp (γ * L) < Real.exp (Real.log (1 + γ / δ)) := Real.exp_lt_exp.mpr hγL_lt
        _ = 1 + γ / δ := Real.exp_log (by linarith)
    have hfac : 0 < (γ + δ) * Real.exp (-(γ * L)) - δ := by
      have h1 : δ * Real.exp (γ * L) < γ + δ := by
        have := mul_lt_mul_of_pos_left hexp_lt hδ
        have hEq : δ * (1 + γ / δ) = γ + δ := by field_simp [hδ.ne']; ring
        linarith
      have h2 := mul_lt_mul_of_pos_right h1 (Real.exp_pos (-(γ * L)))
      have hcancel : Real.exp (γ * L) * Real.exp (-(γ * L)) = 1 := by
        rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
      have h3 : δ * Real.exp (γ * L) * Real.exp (-(γ * L)) = δ := by
        rw [mul_assoc, hcancel, mul_one]
      linarith
    exact mul_pos (Real.exp_pos _) hfac
  have hanti : StrictAntiOn (stackCapitalExp γ δ) (Set.Ici L_exp) := by
    refine strictAntiOn_of_deriv_neg (convex_Ici L_exp) hcont.continuousOn ?_
    intro L hL
    rw [interior_Ici] at hL
    rw [(hderiv L).deriv]
    have hγL_gt : Real.log (1 + γ / δ) < γ * L := by
      calc Real.log (1 + γ / δ) = γ * L_exp := hγL.symm
        _ < γ * L := mul_lt_mul_of_pos_left hL hγ
    have hexp_gt : 1 + γ / δ < Real.exp (γ * L) := by
      calc 1 + γ / δ = Real.exp (Real.log (1 + γ / δ)) := (Real.exp_log (by linarith)).symm
        _ < Real.exp (γ * L) := Real.exp_lt_exp.mpr hγL_gt
    have hfac : (γ + δ) * Real.exp (-(γ * L)) - δ < 0 := by
      have h1 : γ + δ < δ * Real.exp (γ * L) := by
        have := mul_lt_mul_of_pos_left hexp_gt hδ
        have hEq : δ * (1 + γ / δ) = γ + δ := by field_simp [hδ.ne']; ring
        linarith
      have h2 := mul_lt_mul_of_pos_right h1 (Real.exp_pos (-(γ * L)))
      have hcancel : Real.exp (γ * L) * Real.exp (-(γ * L)) = 1 := by
        rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
      have h3 : δ * Real.exp (γ * L) * Real.exp (-(γ * L)) = δ := by
        rw [mul_assoc, hcancel, mul_one]
      linarith
    exact mul_neg_of_pos_of_neg (Real.exp_pos _) hfac
  have hmax : ∀ L : ℝ, L ≠ L_exp → stackCapitalExp γ δ L < stackCapitalExp γ δ L_exp := by
    intro L hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · exact hmono hlt.le Set.self_mem_Iic hlt
    · exact hanti Set.self_mem_Ici hgt.le hgt
  have hoverlap : Real.exp (-(γ * L_exp)) = δ / (γ + δ) := by
    rw [hγL, Real.exp_neg, Real.exp_log (by linarith)]
    field_simp [hδ.ne', (add_pos hγ hδ).ne']
    ring
  have hhier : ∀ ε : ℝ, 0 < ε → ε < 1 →
      (Real.exp (-(γ * L_exp)) < ε ↔ δ * (1 - ε) < ε * γ) := by
    intro ε _ _
    rw [hoverlap, div_lt_iff₀ (add_pos hγ hδ)]
    constructor <;> intro h <;> linarith
  exact ⟨hL_pos, hderiv, hmax, hoverlap, hhier⟩

/-- **Headline Theorem 4 (Part 4 — Zero-Knob `Coherence Capital` 5D Stack Thickness Selection,
Exact Kaplan Thickness Hierarchy No-Go, & `Spine.clr` Conformal Invariance; `root := .rooted`):**
combines:
1. `bulk_stack_capital_unique_max`: exact unique global maximum of polynomial `stackCapitalSq γ`
   at `L* = x* / γ` (`5/4 < γ L* < 63/50`, `exp(γ L*) = 2 (γ L*) + 1`) and the honest Kaplan
   overlap lower bound `exp(-(γ L*)) > 1/4`;
2. `kaplan_stack_hierarchy_theorem`: exact unique global maximum of exponentially damped
   `stackCapitalExp γ δ` at `L_exp* = (1 / γ) log(1 + γ / δ)` with residual overlap `δ / (γ + δ)`
   and exact hierarchy condition `δ / (γ + δ) < ε ↔ δ (1 - ε) < ε γ`;
3. Direct rooting to `Foundation.Rung0.Spine.clr`, `Foundation.Rung0.capital`, and Mod 47's
   supercritical `CLR` equilibrium (`∀ r > 4, η > 0, ∃ K* ∈ (0, r/2)` solving
   `Spine.clr η (1/r) 0 K* = 0` with `F_Bessel K* = capital (R₀(K*)) K* > 0`) AND conformal
   scale-invariance `HasDerivAt (fun x => Real.log (α_eff x)) 0 K` at `Λ(K) = √(F_Bessel K / c_R)`
   while `c_R Λ(K)² = F_Bessel K` breathes strictly monotonically. -/
theorem bulk_stack_coherence_capital_kaplan_hierarchy_and_clr_invariance :
    -- (4a) Polynomial bulk-stack Coherence Capital unique global max & Kaplan overlap lower bound
    (∀ γ : ℝ, 0 < γ →
      ∃! L_star : ℝ, 0 < L_star ∧
        Real.exp (γ * L_star) = 2 * (γ * L_star) + 1 ∧
        (5 / 4 : ℝ) < γ * L_star ∧ γ * L_star < 63 / 50 ∧
        (∀ L : ℝ, 0 < L → L ≠ L_star → stackCapitalSq γ L < stackCapitalSq γ L_star) ∧
        (1 / 4 : ℝ) < Real.exp (-(γ * L_star))) ∧
    -- (4b) Exponential-damped stack Capital unique global max & exact Kaplan hierarchy criterion
    (∀ γ δ : ℝ, 0 < γ → 0 < δ →
      let L_exp : ℝ := (1 / γ) * Real.log (1 + γ / δ)
      0 < L_exp ∧
      (∀ L : ℝ, L ≠ L_exp → stackCapitalExp γ δ L < stackCapitalExp γ δ L_exp) ∧
      Real.exp (-(γ * L_exp)) = δ / (γ + δ) ∧
      (∀ ε : ℝ, 0 < ε → ε < 1 →
        (Real.exp (-(γ * L_exp)) < ε ↔ δ * (1 - ε) < ε * γ))) ∧
    -- (4c) Direct Spine.clr supercritical ordered-equilibrium & conformal α_eff invariance bridge
    ((∀ r η : ℝ, 4 < r → 0 < η →
        ∃ K_star : ℝ,
          0 < K_star ∧ K_star < r / 2 ∧
          clr η (1 / r) 0 K_star = 0 ∧
          Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity.F_Bessel K_star =
            capital (Foundation.Bessel.R0 K_star) K_star ∧
          0 < capital (Foundation.Bessel.R0 K_star) K_star) ∧
     (∀ {ι : Type} [Fintype ι] [DecidableEq ι]
        (D_U D_1 : Matrix ι ι ℂ) (c_U c_R K : ℝ),
        D_U.det ≠ 0 → D_1.det ≠ 0 → 0 < c_U → 0 < c_R → 0 < K →
        0 < Real.log ‖D_U.det‖ - Real.log ‖D_1.det‖ →
        let Λ : ℝ → ℝ := fun x =>
          Real.sqrt (Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity.F_Bessel x / c_R);
        let ΔS : ℝ → ℝ := fun x =>
          Real.log ‖((Λ x : ℂ) • D_U).det‖ - Real.log ‖((Λ x : ℂ) • D_1).det‖;
        let α_eff : ℝ → ℝ := fun x => (c_U * ΔS x)⁻¹;
        0 < α_eff K ∧
        HasDerivAt (fun x : ℝ => Real.log (α_eff x)) 0 K ∧
        c_R * Λ K ^ 2 = Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity.F_Bessel K)) := by
  have h47 :=
    Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity.guardrail3_conformal_coherence_breathing_and_radion_obstruction
  refine ⟨fun γ hγ => (bulk_stack_capital_unique_max γ hγ).2,
    fun γ δ hγ hδ =>
      let r := kaplan_stack_hierarchy_theorem γ δ hγ hδ
      ⟨r.1, r.2.2.1, r.2.2.2.1, r.2.2.2.2⟩,
    ⟨?_, ?_⟩⟩
  · intro r η hr hη
    obtain ⟨K_star, hK0, hKr, hclr, _, _, hFpos, _⟩ := h47.2.2.2.2.2.2.2.1 r η hr hη
    have hFcap :=
      Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity.F_Bessel_eq_capital K_star
    refine ⟨K_star, hK0, hKr, hclr, hFcap, ?_⟩
    rwa [← hFcap]
  · intro ι _ _ D_U D_1 c_U c_R K hU h1 hcU hcR hK hΔ
    have hconf := h47.1.2 D_U D_1 c_U c_R K hU h1 hcU hcR hK hΔ
    exact ⟨hconf.1, hconf.2.1, hconf.2.2.1⟩

end BulkStackCapitalAndKaplanHierarchy

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_sm_supertrace_and_split_multiplet_b_ratio_necessity : NodeMeta :=
  { decl := ``sm_supertrace_and_split_multiplet_b_ratio_necessity,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod43.sm_actual_supertrace_nonzero, Mod44.{b1_SM, b2_SM, b3_SM, sm_and_5d_kk_gauge_beta_identities}, and Mod45.B_obs_MZ",
      "MODEL: exact real-DOF SM UV supertrace counter smSupertrace1 nNuR withGraviton = smBosonDOF - smFermionDOF, SM/SU(5) bosonic multiplet catalog BosonSpectrum comprising light proton-decay-safe fragments (nH, n3, n8, nS — the only modes used in Part 2 witnesses), leptoquark-type (3,2)_{1/6} (n32), and complete SU(5) multiplets (n24, n5, noting n5 contains the heavy color-triplet Higgs), exact rational 1-loop 4D beta vector totalBeta s = smBeta4D + deltaBeta s, and unification slope ratio B_ratio_4D b = (b 1 - b 2) / (b 0 - b 1)",
      "SCOPE: certifies exact SM UV supertraces (-62, -68, -60, -66), complete-SU(5)-multiplet invariance of b₁ - b₂, b₂ - b₃, and B_ratio_4D (stuck at 115/218 < B_obs_MZ, proving split SU(5) multiplets are mandatory), exact pure extra-Higgs closed form (115 + 5 k) / (218 - 2 k) with strict monotonicity for k ≤ 100, obstruction for all k ≤ 6 (< B_obs_MZ), threshold crossing at k = 7 (25/34 > B_obs_MZ with Str[1] = -34 ≠ 0), and steepness obstruction b₁ - b₂ ≥ 34/5 > 5 for all k ≤ 7. HARD BOUNDARY: 1-loop rational 4D RG beta algebra and DOF supertrace arithmetic only; excludes 2-loop running, Yukawa feedback, and non-perturbative threshold matching"
    ],
    title := "PART 1 (MOD 49) — EXACT SM UV SUPERTRACE Str[1] = N_B - N_F & SPLIT-MULTIPLET NECESSITY FOR SU(5) B-RATIO UNIFICATION: proves exact supertrace ledger (-62, -68, -60, -66), complete-SU(5)-multiplet B-ratio invariance (stuck at 115/218), pure extra-Higgs threshold obstruction (k ≤ 6 fail, k = 7 crosses at 25/34 with Str[1] = -34 ≠ 0), and Planck-scale steepness obstruction (b₁ - b₂ ≥ 34/5 > 5)",
    paper := "Foundation/Rung2_Matter_3D/SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra.lean (Module 49, Part 1)" }

def node_one_loop_unification_two_threshold_and_planck_adjoint_closure : NodeMeta :=
  { decl := ``one_loop_unification_two_threshold_and_planck_adjoint_closure,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod44.{b1_SM, b2_SM, b3_SM, sm_and_5d_kk_gauge_beta_identities}, Mod45.B_obs_MZ, and Part 1 {BosonSpectrum, totalStr1, totalBeta, B_ratio_4D}",
      "MODEL: 1-loop 4D running invAlpha1Loop a0 b t i = a0 i - b i t / (2 π), two-stage intermediate-threshold running invAlphaTwoStage with effective convex-combination slope vector effectiveBeta b_low b_high θ, and concrete light-fragment Str[1] = 0 witnesses specLowThreshold (nH = 1, n3 = 2, nS = 52), specPlanckAdjoint (n3 = 7, n8 = 5, nS = 1), and graviton-included GUT-scale witness specGutAdjointGraviton (n3 = 7, n8 = 4, nS = 7)",
      "SCOPE: proves exact 1-loop 3-coupling unification biconditional and unique closed forms for (t, aU), exact two-threshold mediant matching theorem (exporting unique closed form θ* = NH / (NL + NH) ∈ (0, 1) whenever B_low < B_obs < B_high), and non-vacuous simultaneous Str[1] = 0 witnesses using only light proton-decay-safe fragments: specLowThreshold (B = 5/7), near-Planck adjoint-fragment witness specPlanckAdjoint (Δb₁ = 0, above-threshold b₁ - b₂ = 74/15 < 5, B = 55/74, unique exact threshold θ* = 1606/18835 < 1/10, exact blended two-stage slope 58000/11301 ≈ 5.1323), and graviton-included GUT-scale witness specGutAdjointGraviton (Str[1] = 0 with graviton, B = 125/148, unique exact threshold θ* = 7856/25085, exact blended two-stage slope 85250/15051 ≈ 5.6641, classic GUT scale rather than Planck scale). HARD BOUNDARY: exact 1-loop algebraic unification and supertrace cancellation witnesses only; does NOT derive fragment masses from a microscopic lattice action, and excludes 2-loop gauge/quartic perturbativity, scalar-quartic Landau poles, finite threshold matching, and LHC collider bounds on TeV-scale color octets / weak triplets"
    ],
    title := "PART 2 (MOD 49) — EXACT 1-LOOP UNIFICATION CRITERION, TWO-THRESHOLD MEDIANT MATCHING & ADJOINT-FRAGMENT Str[1] = 0 CLOSURE: proves exact 1-loop unification iff & unique (t, aU), exact mediant threshold θ* = NH/(NL+NH), and simultaneous Str[1] = 0 witnesses specLowThreshold (B = 5/7), near-Planck specPlanckAdjoint (θ* = 1606/18835 < 1/10, blended slope 58000/11301), and graviton-included GUT-scale specGutAdjointGraviton (θ* = 7856/25085, blended slope 85250/15051)",
    paper := "Foundation/Rung2_Matter_3D/SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra.lean (Module 49, Part 2)" }

def node_route_dprime_induced_alpha_and_curved_foam_dynkin_universality : NodeMeta :=
  { decl := ``route_dprime_induced_alpha_and_curved_foam_dynkin_universality,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod43.{sumY2_1gen, sumT2_1gen, sumT3_1gen, sumY2_1gen_with_nuR, sumT2_1gen_with_nuR, sumT3_1gen_with_nuR, sm_one_gen_dynkin_universality, route_dprime_N5_cancellation} and Mod44.{genT3, genQ5, su5_gut_weinberg_angle}",
      "MODEL: GUT-normalized electromagnetic coupling alphaEmInvOf (alphaYInvOfGUT α1Inv) α2Inv, induced unified-gauge and gravity cutoff relations 1/α_U = k_g N_5 c_F and M_Pl² a² = k_R N_5 c_R, and quadratic O(F²) curved-4D-foam induced stiffness curvedFoamStiffness w T i = (∑ p, w p) T i over arbitrary finite dual-plaquette complexes P",
      "SCOPE: proves exact SU(5) electromagnetic–unified relation α_em⁻¹ = (8/3) α_U⁻¹ and sin²θ_W = 3/8 (bridged to Mod 44 matrix traces), exact N₅ inverse determination and N₅-elimination for Λ / M_Pl = √((k_g / k_R) (c_F / c_R) α_U) specialized to Mod 43 Route D′ (M_Pl² a² α_U = 2 c_R / c_F), and curved-4D-foam O(F²) Dynkin universality showing arbitrary geometric plaquette weights w cannot alter gauge-stiffness ratios or split complete SM fermion generations (with or without ν_R). HARD BOUNDARY: exact algebraic cutoff elimination and quadratic O(F²) Maxwell-order universality only; assumes trace-factorized, gauge-sector-independent plaquette weights w (excludes non-universal representation weights and higher-order O(F⁴) non-Abelian terms)"
    ],
    title := "PART 3 (MOD 49) — EXACT ROUTE D′ 1/α_em ↔ 1/α_U ↔ N₅ ↔ Λ/M_Pl ALGEBRA & CURVED-FOAM O(F²) DYNKIN UNIVERSALITY NO-GO: proves α_em⁻¹ = (8/3) α_U⁻¹, exact N₅ elimination in Λ/M_Pl bridged to Mod 43 Route D′ (M_Pl² a² α_U = 2 c_R / c_F), and curved-4D-foam O(F²) universality showing arbitrary dual-plaquette geometry preserves universal complete-generation gauge stiffness",
    paper := "Foundation/Rung2_Matter_3D/SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra.lean (Module 49, Part 3)" }

def node_bulk_stack_coherence_capital_kaplan_hierarchy_and_clr_invariance : NodeMeta :=
  { decl := ``bulk_stack_coherence_capital_kaplan_hierarchy_and_clr_invariance,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.capital, Foundation.Rung0.Spine.clr, Foundation.Bessel.R0, and Mod47.{F_Bessel, F_Bessel_eq_capital, guardrail3_conformal_coherence_breathing_and_radion_obstruction}",
      "MODEL: zero-knob polynomial bulk-stack Coherence Capital stackCapitalSq γ L = capital ((1 - exp(-(γ L)))²) (1 / L), exponential-damped stack Capital stackCapitalExp γ δ L = capital (1 - exp(-(γ L))) (exp(-(δ L))), and Rung-0 Spine.clr supercritical ordered equilibrium K* ∈ (0, r/2) with conformal cutoff Λ(K) = √(F_Bessel K / c_R)",
      "SCOPE: proves exact derivative & strict unique global maximum of stackCapitalSq γ at L* = x* / γ with unique root x* ∈ (5/4, 63/50) of exp(x*) = 2 x* + 1, honest Kaplan thickness no-go exp(-(γ L*)) > 1/4 under polynomial dilution, exact unique global maximum of stackCapitalExp γ δ at L_exp* = (1 / γ) log(1 + γ / δ) with residual chiral overlap δ / (γ + δ) and exact hierarchy criterion δ / (γ + δ) < ε ↔ δ (1 - ε) < ε γ, and direct Spine.clr / Capital rooting with zero conformal α_eff drift while M_Pl² = F_Bessel breathes. HARD BOUNDARY: exact analytic 1D bulk-stack optimization and Spine.clr conformal-invariance bridge only; does NOT derive the bulk dilution ratio δ / γ from a microscopic 5D lattice Hamiltonian"
    ],
    title := "PART 4 (MOD 49) — ZERO-KNOB COHERENCE CAPITAL 5D STACK THICKNESS SELECTION, EXACT KAPLAN HIERARCHY NO-GO & SPINE.CLR CONFORMAL INVARIANCE (ROOTED): proves unique global max of polynomial stackCapitalSq at x* ∈ (5/4, 63/50) with honest Kaplan no-go exp(-x*) > 1/4, exact unique max of exponential-damped stackCapitalExp at (1/γ) log(1 + γ/δ) with overlap δ/(γ + δ), and direct Spine.clr supercritical equilibrium & conformal α_eff invariance rooting",
    paper := "Foundation/Rung2_Matter_3D/SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra.lean (Module 49, Part 4)" }

end RegisteredNodes

end Foundation.Rung2.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra
