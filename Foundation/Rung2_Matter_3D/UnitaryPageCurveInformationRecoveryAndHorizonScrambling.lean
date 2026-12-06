/-
Rung 2 (matter / 3D) — EXACT FREE-FERMION UNITARY PROJECTOR EVOLUTION, PURE-STATE COMPLEMENT
ISOSPECTRALITY & PAGE-CURVE CEILING, PURE-TRIPARTITE INFORMATION CONSERVATION & HAYDEN–PRESKILL
POST-PAGE JUMP, 4D SCHWARZSCHILD EVAPORATION ODE & FAST-SCRAMBLING HIERARCHY, AND COHERENCE-ASCENT
PAGE-TIME & ECHO–SCRAMBLING BRIDGE (Module 52).

Formalizes four substantive, non-tautological pillars of unitary black-hole evaporation, Page-curve
information recovery, 4D semiclassical Stefan–Boltzmann evaporation & fast scrambling, and
zero-knob Coherence-Lattice Page-time scaling bridged to LIGO horizon-echo absorption bounds:

1. **Part 1 — Exact Free-Fermion Unitary Projector Evolution, Pure-State Complement Isospectrality
   (`P_AA (1 - P_AA)` vs `P_BB (1 - P_BB)`), & Unitary Page-Curve Ceiling (`root := .mathematics`):**
   - Pure Gaussian/free-fermion projector predicate `IsFermionProj P := Pᴴ = P ∧ P * P = P` and
     unitary evolution predicate `IsUnitaryMat U := Uᴴ * U = 1 ∧ U * Uᴴ = 1`;
   - `unitary_preserves_fermionProj`: proves unitary conjugation `U * P * Uᴴ` preserves both
     `IsFermionProj` and total fermion number `(U * P * Uᴴ).trace = P.trace`;
   - `pure_projector_complement_isospectral`: for ANY `m, n : ℕ` and ANY block-partitioned pure
     free-fermion projector `P : Matrix (Fin m ⊕ Fin n) (Fin m ⊕ Fin n) ℂ` with `A := P.toBlocks₁₁`,
     `B := P.toBlocks₁₂`, `D := P.toBlocks₂₂`, proves:
     1. Exact block Hermiticity `Aᴴ = A`, `Dᴴ = D`, `P.toBlocks₂₁ = Bᴴ`;
     2. Exact off-diagonal entanglement-spectrum identities `A * (1 - A) = B * Bᴴ` and
        `D * (1 - D) = Bᴴ * B`;
     3. Both `A * (1 - A)` and `D * (1 - D)` are `Matrix.PosSemidef`;
     4. Exact all-moments isospectrality: for ALL `k ≥ 1`,
        `((A * (1 - A)) ^ k).trace = ((D * (1 - D)) ^ k).trace`;
   - `unitary_page_curve_ceiling`: for any `N_BH, N_rad : ℕ` and abstract subsystem spectra
     `ν_rad : Fin N_rad → [0, 1]`, `ν_BH : Fin N_BH → [0, 1]` satisfying the standalone pure-state
     Schmidt-symmetry input hypothesis `peschelEE ν_rad = peschelEE ν_BH`, proves
     `0 ≤ peschelEE ν_rad ≤ min (N_rad : ℝ) (N_BH : ℝ) * Real.log 2`, vanishing identically at
     both `N_rad = 0` and `N_BH = 0` (complete evaporation);
   - Page (1993) asymptotic Haar-random entanglement entropy
     `pageHaarEntropy dA dB := if dA ≤ dB then log dA - dA / (2 dB) else log dB - dB / (2 dA)`
     (note: Page's asymptotic form `log m - m / (2 n)` takes negative values `-1 / (2 d_max)` at
     trivial dimension `m = 1`, unlike Page's exact harmonic-sum formula
     `H_{mn} - H_n - (m - 1) / (2 n)`, while strict positivity is proved at the Page point
     `d = √d_tot` for `d_tot ≥ 4`):
     proves exact symmetry `pageHaarEntropy dA dB = pageHaarEntropy dB dA`, exact Page-point
     turnover `pageHaarEntropy (√d_tot) (√d_tot) = log (√d_tot) - 1 / 2 > 0` for all `d_tot ≥ 4`,
     and strict sub-maximal ceiling `pageHaarEntropy dA dB < min (log dA) (log dB)` for all
     `1 ≤ dA, 1 ≤ dB`;
   - Concrete non-vacuous `2 × 2` Bell-pair projector witness `bellProj` (`m = 1, n = 1`)
     certifying `IsFermionProj bellProj`, `A = D = [[1/2]]`, `A(1-A) = D(1-D) = [[1/4]]`, and
     `peschelEE (fun _ : Fin 1 => 1 / 2) = Real.log 2`.
   - **HARD BOUNDARY:** Certifies exact finite-dimensional free-fermion projector block algebra,
     all-moments trace isospectrality, Peschel capacity ceilings, and Page's asymptotic Haar
     formula (which is negative `-1 / (2 d_max)` at trivial dimension `m = 1`, unlike Page's exact
     harmonic-sum formula `H_{mn} - H_n - (m - 1) / (2 n)`) only; `unitary_page_curve_ceiling`
     takes `peschelEE ν_rad = peschelEE ν_BH` as a standalone pure-state Schmidt-symmetry input
     hypothesis on abstract vectors `ν_rad, ν_BH` rather than deriving non-zero eigenvalue-multiset
     equality of `A(1-A)` and `D(1-D)` from the all-moments trace identity and evaluating
     `peschelEE` on the Hermitian spectra of `A` and `D`; does NOT construct an interacting
     quantum-gravity S-matrix, prove dynamical thermalization of a chaotic many-body Hamiltonian,
     or integrate over the Haar measure on `U(d)`.

2. **Part 2 — Exact Pure-Tripartite Information Conservation, Hayden–Preskill Post-Page
   Mutual-Information Jump & Hawking Thermal-Paradox Contrast (`root := .mathematics`):**
   - Mutual information `mutualInfo S_X S_Y S_XY := S_X + S_Y - S_XY` and exact pure-tripartite
     information conservation `pure_tripartite_information_balance`: for any pure tripartite state
     `(B, R_E, R_L)` with `S_EL = S_B`, `S_BL = S_E`, `S_BE = S_L`, proves
     `mutualInfo S_E S_L S_EL + mutualInfo S_B S_E S_BE = 2 * S_E`;
   - Exact piecewise-linear unitary Page model `pageLinear N k := min k (N - k) * Real.log 2`
     partitioned as `N = n_B + n_E + n_L`:
     1. Pre-Page Silence (`n_E + n_L ≤ N / 2`): `I(R_E : R_L) = 0` and
        `I(B : R_E) = 2 n_E log 2`;
     2. Post-Page Hayden–Preskill Jump (`n_E = N / 2`, `0 < n_L ≤ N / 2`, `n_B = N / 2 - n_L`):
        `I(R_E : R_L) = 2 n_L log 2 > 0` and `I(B : R_E) = 2 n_B log 2` (every emitted mode after
        the Page time transfers `2 log 2` nats directly into early–late radiation correlations);
     3. Complete Evaporation Purification (`n_B = 0`, `n_E, n_L ≥ 0`, `n_E + n_L = N`): `S_B = 0`
        and `I(R_E : R_L) = 2 S_E`;
   - Exact Hawking thermal-paradox contrast (`S_thermal r t := r * t` vs
     `S_BH_lin S_0 r t := S_0 - r * t` with `t_Page = S_0 / (2 r)` and `t_evap = S_0 / r`):
     thermal agrees with the unitary bound on `[0, t_Page]`, strictly violates it for ALL
     `t > t_Page`, and ends at `S_BH_lin = 0 < S_0 = S_thermal` at complete evaporation.
   - **HARD BOUNDARY:** Certifies exact pure-state tripartite entropy conservation, piecewise-linear
     Page-model mutual-information transitions, and linear-rate Hawking-paradox contrast only; does
     NOT construct a quantum decoding circuit (Yoshida–Kitaev / Petz recovery map) or prove
     sub-leading `O(1)` corrections to tripartite mutual information.

3. **Part 3 — Exact 4D Schwarzschild Stefan–Boltzmann Evaporation ODE, Exact Page-Time Fraction
   (`1 - √2/4` & Page 2013 `1 - (β/(1+β))^{3/2}`) & Fast-Scrambling Hierarchy
   (`root := .mathematics`):**
   - Exact 4D Stefan–Boltzmann evaporation trajectory `tEvap G M_0 α_evap := G² M_0³ / (3 α_evap)`
     and `massEvap G M_0 α_evap t := M_0 (1 - t / tEvap)^{1/3}`:
     proves `0 < tEvap`, boundary conditions `massEvap 0 = M_0` and `massEvap tEvap = 0`, explicit
     ODE `HasDerivAt (massEvap G M_0 α_evap) (-(α_evap / (G² * (massEvap t)²))) t` for all
     `t < tEvap`, and exact Bekenstein–Hawking entropy decay law
     `entropyBH G (massEvap t) = entropyBH G M_0 * (1 - t / tEvap)^{2/3}` coupled to Mod 51
     `entropyBH`;
   - Exact 4D Page-time fraction `tPageFrac β_rad := 1 - (β_rad / (1 + β_rad))^{3/2}`:
     1. Exact turnover identity `β_rad * (S_0 - S_BH(t)) = S_BH(t)` at `t = tPageFrac β_rad * tEvap`;
     2. Symmetric case (`β_rad = 1`): `massEvap = M_0 / √2`, `tPageFrac 1 = 1 - √2 / 4`, and
        kernel-certified enclosure `16 / 25 < tPageFrac 1 < 65 / 100`;
     3. Irreversible Page (2013) shift (`1 < β_rad`): `tPageFrac β_rad < tPageFrac 1`, and at
        `β_rad = 3 / 2` certifies `53 / 100 < tPageFrac (3 / 2) < 54 / 100`;
   - Exact Sekino–Susskind fast-scrambling hierarchy
     `tScramble G M := (1 / (2 π tempH G M)) * log (entropyBH G M)`:
     proves `tScramble G M = 4 G M log (4 π G M²) > 0`, exact dimensionless ratio
     `tScramble G M / tEvap G M α_evap = (12 α_evap / (G M²)) log (4 π G M²) = (48 π α_evap / S) log S`,
     strict universal `O(1 / √S)` upper bound `< (48 π α_evap) / √S`, explicit macroscopic
     separation `48 π α_evap ≤ √S → tScramble G M < tEvap G M α_evap`, and asymptotic limit
     `Filter.Tendsto (fun M => tScramble G M / tEvap G M α_evap) Filter.atTop (nhds 0)`.
   - **HARD BOUNDARY:** Certifies semiclassical 4D Schwarzschild Stefan–Boltzmann ODE calculus,
     algebraic Page-time fractions, and elementary `log S < √S` scrambling-to-evaporation scaling
     only; excludes quantum backreaction near `M ~ M_Pl`, dynamical greybody-factor shifts with
     species thresholds, and microscopic OTOC Lyapunov chaos bounds.

4. **Part 4 — The Coherence-Ascent Page-Time Law & Echo–Scrambling Bridge
   (`root := .rooted` via `Foundation.Rung0.Spine.clr`, `Foundation.Rung0.capital`, Mod 39 & Mod 51):**
   - Coherence-Lattice Page time `tPage_CL K A r_rad := entropyBH_CL K A / (2 * r_rad)`;
   - `coherence_ascent_page_time_and_echo_scrambling` proves:
     1. Exact single-bond Capital identity
        `tPage_CL K A r_rad = Real.pi * Foundation.Rung0.capital (Foundation.Bessel.R0 K) K * A / r_rad`;
     2. Melted-vacuum zero Page time `tPage_CL 0 A r_rad = 0`;
     3. Coherence-ascent strict monotonicity for all `A > 0, r_rad > 0`:
        exact derivative `HasDerivAt (fun x => tPage_CL x A r_rad) (π A K (1 - R₀(K)²) / r_rad) K`,
        `StrictMonoOn (fun x => tPage_CL x A r_rad) (Set.Ici 0)`, and
        `∀ K > 0, 0 < tPage_CL K A r_rad ∧ 0 < deriv (fun x => tPage_CL x A r_rad) K`;
     4. Subcritical (`0 < r ≤ 4`) vs. supercritical (`4 < r`) `Spine.clr` Page-time phase dichotomy:
        subcritical forces `∀ K > 0, clr η (1/r) 0 K < 0` with unique melted equilibrium `K = 0`
        (`tPage_CL 0 A r_rad = 0`); supercritical guarantees `∃ K* ∈ (0, r/2)` solving
        `clr η (1/r) 0 K* = 0` with `tPage_CL K* A r_rad = 2 π (K*)² A / (r * r_rad) > 0`,
        `0 < deriv (fun x => tPage_CL x A r_rad) K*`, and strict Hawking thermal-paradox violation
        `S_BH_lin (entropyBH_CL K* A) r_rad t < S_thermal r_rad t` for every
        `t > tPage_CL K* A r_rad`;
     5. Non-singular echo–scrambling budget bridge via Mod 39
        `ligo_amplitude_to_energy_absorption_bounds`: any coherent lattice-core reflectivity
        `0 ≤ R_coh < 136 / 1000` (`EXP-LP-026`) forces absorbed/scrambled energy fraction
        `9815 / 10000 < 1 - R_coh²` (`> 98.15%`), instantiated by the live `EXP-LP-027A` core
        `R_coh = 118 / 1000` with `1 - (118 / 1000)² = 986076 / 1000000 > 9815 / 10000`.
   - **HARD BOUNDARY:** Certifies static single-coupling Coherence-Capital / `Spine.clr` monotonic
     Page-time scaling using the constant-rate formula `tPage_CL = entropyBH_CL / (2 * r_rad)`
     (rather than coupled 4D Stefan–Boltzmann backreaction) and algebraic per-bounce
     echo-absorption energy conservation only; `R_coh` is not formally derived from `K*` or coupled
     to `tScramble`; does NOT prove dynamical horizon evaporation under coupled lattice–radiation
     backreaction or solve nonlinear horizon-core wave scattering.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 2, 3`
`root := .mathematics`, `Part 4` `root := .rooted`; completely kernel-certified with zero
placeholders, zero custom axioms, zero warnings, zero compiler option overrides, and zero global
instances; strictly standard Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung2_Matter_3D.HorizonEchoScatteringBoltzmannAndLiebRobinson
import Foundation.Rung2_Matter_3D.BlackHoleEntropySakharovAreaLawAndHorizonCoherence

namespace Foundation.Rung2.UnitaryPageCurveInformationRecoveryAndHorizonScrambling

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson
  (ligo_amplitude_to_energy_absorption_bounds)
open Foundation.Rung2.BlackHoleEntropySakharovAreaLawAndHorizonCoherence
  (binaryEntropy binaryEntropy_nonneg binaryEntropy_le_log_two_iff peschelEE
   tempH entropyBH entropyBH_CL entropyBH_CL_eq_capital entropyBH_CL_zero
   entropyBH_CL_hasDerivAt coherence_capital_horizon_entropy_and_ascent_law)

open scoped Matrix ComplexOrder

noncomputable section

/-! ## Part 1 — Exact Free-Fermion Unitary Projector Evolution, Pure-State Complement Isospectrality
& Unitary Page-Curve Ceiling -/

section FreeFermionUnitaryPageCurve

/-- Pure free-fermion one-body correlation-matrix projector predicate: Hermitian (`Pᴴ = P`) and
idempotent (`P * P = P`). -/
def IsFermionProj {ι : Type*} [Fintype ι] [DecidableEq ι] (P : Matrix ι ι ℂ) : Prop :=
  Pᴴ = P ∧ P * P = P

/-- Unitary matrix predicate over `ℂ`: `Uᴴ * U = 1 ∧ U * Uᴴ = 1`. -/
def IsUnitaryMat {ι : Type*} [Fintype ι] [DecidableEq ι] (U : Matrix ι ι ℂ) : Prop :=
  Uᴴ * U = 1 ∧ U * Uᴴ = 1

/-- **Unitary Preservation of Pure Free-Fermion Projectors:**
conjugation `P ↦ U * P * Uᴴ` by any unitary matrix `U` preserves `IsFermionProj` and leaves total
fermion number `P.trace` strictly invariant. -/
theorem unitary_preserves_fermionProj {ι : Type*} [Fintype ι] [DecidableEq ι]
    {P U : Matrix ι ι ℂ} (hP : IsFermionProj P) (hU : IsUnitaryMat U) :
    IsFermionProj (U * P * Uᴴ) ∧ (U * P * Uᴴ).trace = P.trace := by
  have hH : (U * P * Uᴴ)ᴴ = U * P * Uᴴ := by
    calc (U * P * Uᴴ)ᴴ
        = (Uᴴ)ᴴ * (U * P)ᴴ := Matrix.conjTranspose_mul (U * P) Uᴴ
      _ = U * (Pᴴ * Uᴴ) := by rw [Matrix.conjTranspose_conjTranspose, Matrix.conjTranspose_mul]
      _ = U * (P * Uᴴ) := by rw [hP.1]
      _ = U * P * Uᴴ := (Matrix.mul_assoc U P Uᴴ).symm
  have hIdem : (U * P * Uᴴ) * (U * P * Uᴴ) = U * P * Uᴴ := by
    calc (U * P * Uᴴ) * (U * P * Uᴴ)
        = U * P * (Uᴴ * U) * P * Uᴴ := by simp only [Matrix.mul_assoc]
      _ = U * P * 1 * P * Uᴴ := by rw [hU.1]
      _ = U * (P * P) * Uᴴ := by simp only [Matrix.mul_one, Matrix.mul_assoc]
      _ = U * P * Uᴴ := by rw [hP.2]
  have hTr : (U * P * Uᴴ).trace = P.trace := by
    calc (U * P * Uᴴ).trace
        = (Uᴴ * (U * P)).trace := Matrix.trace_mul_comm (U * P) Uᴴ
      _ = ((Uᴴ * U) * P).trace := by rw [Matrix.mul_assoc]
      _ = (1 * P).trace := by rw [hU.1]
      _ = P.trace := by rw [Matrix.one_mul]
  exact ⟨⟨hH, hIdem⟩, hTr⟩

/-- Auxiliary rectangular Gram-matrix power shift `(B * Bᴴ) ^ (k + 1) = B * (Bᴴ * B) ^ k * Bᴴ`. -/
lemma mul_conjTranspose_pow_succ {m n : ℕ} (B : Matrix (Fin m) (Fin n) ℂ) :
    ∀ k : ℕ, (B * Bᴴ) ^ (k + 1) = B * (Bᴴ * B) ^ k * Bᴴ := by
  intro k
  induction k with
  | zero =>
    simp only [zero_add, pow_zero, pow_one, Matrix.mul_one]
  | succ k ih =>
    calc (B * Bᴴ) ^ (k + 2)
        = (B * Bᴴ) ^ (k + 1) * (B * Bᴴ) := pow_succ (B * Bᴴ) (k + 1)
      _ = (B * (Bᴴ * B) ^ k * Bᴴ) * (B * Bᴴ) := by rw [ih]
      _ = B * ((Bᴴ * B) ^ k * (Bᴴ * B)) * Bᴴ := by simp only [Matrix.mul_assoc]
      _ = B * (Bᴴ * B) ^ (k + 1) * Bᴴ := by rw [← pow_succ]

/-- Rectangular Gram matrices `B * Bᴴ` and `Bᴴ * B` are positive semidefinite. -/
lemma posSemidef_mul_conjTranspose_rect {m n : ℕ} (B : Matrix (Fin m) (Fin n) ℂ) :
    (B * Bᴴ).PosSemidef ∧ (Bᴴ * B).PosSemidef := by
  have hBBH : (B * Bᴴ).PosSemidef := by
    have hh : (B * Bᴴ).IsHermitian := by
      change (B * Bᴴ)ᴴ = B * Bᴴ
      rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hh fun x => ?_
    have hq : star x ⬝ᵥ (B * Bᴴ) *ᵥ x =
        ∑ j : Fin n, ((‖(Bᴴ *ᵥ x) j‖ ^ 2 : ℝ) : ℂ) := by
      calc star x ⬝ᵥ (B * Bᴴ) *ᵥ x
          = star x ⬝ᵥ (B *ᵥ (Bᴴ *ᵥ x)) := by rw [Matrix.mulVec_mulVec]
        _ = star (Bᴴ *ᵥ x) ⬝ᵥ (Bᴴ *ᵥ x) := by
            rw [Matrix.dotProduct_mulVec]
            congr 1
            ext j
            simp only [Matrix.vecMul, Matrix.mulVec, dotProduct, Matrix.conjTranspose_apply,
              Pi.star_apply, star_sum, star_mul', star_star]
            exact Finset.sum_congr rfl fun _ _ => mul_comm _ _
        _ = ∑ j : Fin n, ((‖(Bᴴ *ᵥ x) j‖ ^ 2 : ℝ) : ℂ) := by
            simp only [dotProduct, Pi.star_apply]
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Complex.star_def, Complex.conj_mul', Complex.ofReal_pow]
    rw [hq]
    refine Finset.sum_nonneg fun j _ => ?_
    exact_mod_cast sq_nonneg ‖(Bᴴ *ᵥ x) j‖
  have hBHB : (Bᴴ * B).PosSemidef := by
    have hh : (Bᴴ * B).IsHermitian := by
      change (Bᴴ * B)ᴴ = Bᴴ * B
      rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hh fun y => ?_
    have hq : star y ⬝ᵥ (Bᴴ * B) *ᵥ y =
        ∑ i : Fin m, ((‖(B *ᵥ y) i‖ ^ 2 : ℝ) : ℂ) := by
      calc star y ⬝ᵥ (Bᴴ * B) *ᵥ y
          = star y ⬝ᵥ (Bᴴ *ᵥ (B *ᵥ y)) := by rw [Matrix.mulVec_mulVec]
        _ = star (B *ᵥ y) ⬝ᵥ (B *ᵥ y) := by
            rw [Matrix.dotProduct_mulVec]
            congr 1
            ext i
            simp only [Matrix.vecMul, Matrix.mulVec, dotProduct, Matrix.conjTranspose_apply,
              Pi.star_apply, star_sum, star_mul']
            exact Finset.sum_congr rfl fun _ _ => mul_comm _ _
        _ = ∑ i : Fin m, ((‖(B *ᵥ y) i‖ ^ 2 : ℝ) : ℂ) := by
            simp only [dotProduct, Pi.star_apply]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Complex.star_def, Complex.conj_mul', Complex.ofReal_pow]
    rw [hq]
    refine Finset.sum_nonneg fun i _ => ?_
    exact_mod_cast sq_nonneg ‖(B *ᵥ y) i‖
  exact ⟨hBBH, hBHB⟩

/-- **Exact Pure-State Complement Block Isospectrality Theorem:**
for ANY bipartite cut `Fin m ⊕ Fin n` and ANY pure free-fermion projector `P` (`IsFermionProj P`),
letting `A := P.toBlocks₁₁`, `B := P.toBlocks₁₂`, `D := P.toBlocks₂₂`:
1. `Aᴴ = A`, `Dᴴ = D`, and `P.toBlocks₂₁ = Bᴴ`;
2. `A * (1 - A) = B * Bᴴ` and `D * (1 - D) = Bᴴ * B`;
3. Both `A * (1 - A)` and `D * (1 - D)` are `Matrix.PosSemidef`;
4. **All-Moments Isospectrality:** for every `k ≥ 1`,
   `((A * (1 - A)) ^ k).trace = ((D * (1 - D)) ^ k).trace`. -/
theorem pure_projector_complement_isospectral {m n : ℕ}
    (P : Matrix (Fin m ⊕ Fin n) (Fin m ⊕ Fin n) ℂ) (hP : IsFermionProj P) :
    let A := P.toBlocks₁₁
    let B := P.toBlocks₁₂
    let D := P.toBlocks₂₂
    (Aᴴ = A ∧ Dᴴ = D ∧ P.toBlocks₂₁ = Bᴴ) ∧
    (A * (1 - A) = B * Bᴴ ∧ D * (1 - D) = Bᴴ * B) ∧
    ((A * (1 - A)).PosSemidef ∧ (D * (1 - D)).PosSemidef) ∧
    (∀ k : ℕ, 1 ≤ k → ((A * (1 - A)) ^ k).trace = ((D * (1 - D)) ^ k).trace) := by
  dsimp only
  set A := P.toBlocks₁₁
  set B := P.toBlocks₁₂
  set C := P.toBlocks₂₁
  set D := P.toBlocks₂₂
  have hdecomp : P = Matrix.fromBlocks A B C D := (Matrix.fromBlocks_toBlocks P).symm
  have hHblocks : Matrix.fromBlocks Aᴴ Cᴴ Bᴴ Dᴴ = Matrix.fromBlocks A B C D := by
    calc Matrix.fromBlocks Aᴴ Cᴴ Bᴴ Dᴴ
        = (Matrix.fromBlocks A B C D)ᴴ := (Matrix.fromBlocks_conjTranspose A B C D).symm
      _ = Pᴴ := by rw [← hdecomp]
      _ = P := hP.1
      _ = Matrix.fromBlocks A B C D := hdecomp
  have hAH : Aᴴ = A := by
    have := congr_arg Matrix.toBlocks₁₁ hHblocks
    simpa [Matrix.toBlocks_fromBlocks₁₁] using this
  have hDH : Dᴴ = D := by
    have := congr_arg Matrix.toBlocks₂₂ hHblocks
    simpa [Matrix.toBlocks_fromBlocks₂₂] using this
  have hCB : C = Bᴴ := by
    have := congr_arg Matrix.toBlocks₂₁ hHblocks
    simpa [Matrix.toBlocks_fromBlocks₂₁] using this.symm
  have hP2 : Matrix.fromBlocks (A * A + B * Bᴴ) (A * B + B * D)
      (Bᴴ * A + D * Bᴴ) (Bᴴ * B + D * D) = Matrix.fromBlocks A B Bᴴ D := by
    have hdecomp' : P = Matrix.fromBlocks A B Bᴴ D := by rw [hdecomp, hCB]
    calc Matrix.fromBlocks (A * A + B * Bᴴ) (A * B + B * D)
            (Bᴴ * A + D * Bᴴ) (Bᴴ * B + D * D)
        = Matrix.fromBlocks A B Bᴴ D * Matrix.fromBlocks A B Bᴴ D :=
          (Matrix.fromBlocks_multiply A B Bᴴ D A B Bᴴ D).symm
      _ = P * P := by rw [← hdecomp']
      _ = P := hP.2
      _ = Matrix.fromBlocks A B Bᴴ D := hdecomp'
  have hAA : A * A + B * Bᴴ = A := by
    have := congr_arg Matrix.toBlocks₁₁ hP2
    simpa [Matrix.toBlocks_fromBlocks₁₁] using this
  have hDD : Bᴴ * B + D * D = D := by
    have := congr_arg Matrix.toBlocks₂₂ hP2
    simpa [Matrix.toBlocks_fromBlocks₂₂] using this
  have hA_eq : A * (1 - A) = B * Bᴴ := by
    rw [Matrix.mul_sub, Matrix.mul_one]
    exact sub_eq_of_eq_add' hAA.symm
  have hD_eq : D * (1 - D) = Bᴴ * B := by
    rw [Matrix.mul_sub, Matrix.mul_one]
    exact sub_eq_of_eq_add hDD.symm
  have hpsd := posSemidef_mul_conjTranspose_rect B
  have hA_psd : (A * (1 - A)).PosSemidef := by rw [hA_eq]; exact hpsd.1
  have hD_psd : (D * (1 - D)).PosSemidef := by rw [hD_eq]; exact hpsd.2
  have hmom : ∀ k : ℕ, 1 ≤ k → ((A * (1 - A)) ^ k).trace = ((D * (1 - D)) ^ k).trace := by
    intro k hk
    obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.one_le_iff_ne_zero.mp hk)
    rw [hA_eq, hD_eq, mul_conjTranspose_pow_succ B j]
    calc (B * (Bᴴ * B) ^ j * Bᴴ).trace
        = (Bᴴ * (B * (Bᴴ * B) ^ j)).trace := Matrix.trace_mul_comm (B * (Bᴴ * B) ^ j) Bᴴ
      _ = ((Bᴴ * B) * (Bᴴ * B) ^ j).trace := by rw [Matrix.mul_assoc]
      _ = ((Bᴴ * B) ^ (j + 1)).trace := by rw [← pow_succ']
  exact ⟨⟨hAH, hDH, hCB⟩, ⟨hA_eq, hD_eq⟩, ⟨hA_psd, hD_psd⟩, hmom⟩

/-- **Exact Unitary Page-Curve Capacity Ceiling:**
given pure-state complement entropy equality `peschelEE ν_rad = peschelEE ν_BH` for any
`ν_rad : Fin N_rad → [0, 1]` and `ν_BH : Fin N_BH → [0, 1]`, the radiation entanglement entropy
satisfies `0 ≤ peschelEE ν_rad ≤ min (N_rad : ℝ) (N_BH : ℝ) * Real.log 2`, and vanishes
identically both at initial formation (`N_rad = 0`) and complete evaporation (`N_BH = 0`). -/
theorem unitary_page_curve_ceiling {N_BH N_rad : ℕ}
    (ν_rad : Fin N_rad → ℝ) (ν_BH : Fin N_BH → ℝ)
    (hν_rad : ∀ i, ν_rad i ∈ Set.Icc (0 : ℝ) 1)
    (hν_BH : ∀ j, ν_BH j ∈ Set.Icc (0 : ℝ) 1)
    (hpure : peschelEE ν_rad = peschelEE ν_BH) :
    0 ≤ peschelEE ν_rad ∧
    peschelEE ν_rad ≤ min (N_rad : ℝ) (N_BH : ℝ) * Real.log 2 ∧
    (N_rad = 0 → peschelEE ν_rad = 0) ∧
    (N_BH = 0 → peschelEE ν_rad = 0) := by
  have hnn : 0 ≤ peschelEE ν_rad :=
    Finset.sum_nonneg fun i _ => binaryEntropy_nonneg (hν_rad i)
  have hle_rad : peschelEE ν_rad ≤ (N_rad : ℝ) * Real.log 2 := by
    calc peschelEE ν_rad
        = ∑ i : Fin N_rad, binaryEntropy (ν_rad i) := rfl
      _ ≤ ∑ _i : Fin N_rad, Real.log 2 :=
          Finset.sum_le_sum fun i _ => (binaryEntropy_le_log_two_iff (hν_rad i)).1
      _ = (N_rad : ℝ) * Real.log 2 := by
          simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hle_BH : peschelEE ν_rad ≤ (N_BH : ℝ) * Real.log 2 := by
    rw [hpure]
    calc peschelEE ν_BH
        = ∑ j : Fin N_BH, binaryEntropy (ν_BH j) := rfl
      _ ≤ ∑ _j : Fin N_BH, Real.log 2 :=
          Finset.sum_le_sum fun j _ => (binaryEntropy_le_log_two_iff (hν_BH j)).1
      _ = (N_BH : ℝ) * Real.log 2 := by
          simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hle_min : peschelEE ν_rad ≤ min (N_rad : ℝ) (N_BH : ℝ) * Real.log 2 := by
    rcases le_total (N_rad : ℝ) (N_BH : ℝ) with h | h
    · rw [min_eq_left h]; exact hle_rad
    · rw [min_eq_right h]; exact hle_BH
  have hzero_rad : N_rad = 0 → peschelEE ν_rad = 0 := by
    intro h0
    subst h0
    simp [peschelEE]
  have hzero_BH : N_BH = 0 → peschelEE ν_rad = 0 := by
    intro h0
    subst h0
    rw [hpure]
    simp [peschelEE]
  exact ⟨hnn, hle_min, hzero_rad, hzero_BH⟩

/-- Page's (1993) asymptotic Haar-random entanglement entropy for Hilbert-space subsystem dimensions
`dA, dB`: `log dA - dA / (2 dB)` when `dA ≤ dB`, and `log dB - dB / (2 dA)` otherwise. -/
def pageHaarEntropy (dA dB : ℝ) : ℝ :=
  if dA ≤ dB then Real.log dA - dA / (2 * dB) else Real.log dB - dB / (2 * dA)

/-- **Exact Properties of Page's (1993) Asymptotic Haar Entanglement Formula:**
1. Exact symmetry `pageHaarEntropy dA dB = pageHaarEntropy dB dA`;
2. Exact Page-point turnover value: for any total dimension `d_tot ≥ 4` with `d := √d_tot`,
   `pageHaarEntropy d d = Real.log d - 1 / 2` (exact `1/2`-nat Page deficit) and
   `0 < pageHaarEntropy d d`;
3. Strictly bounded above by `min (Real.log dA) (Real.log dB)` for all `1 ≤ dA, 1 ≤ dB`. -/
theorem pageHaarEntropy_properties :
    (∀ dA dB : ℝ, pageHaarEntropy dA dB = pageHaarEntropy dB dA) ∧
    (∀ d_tot : ℝ, 4 ≤ d_tot →
      let d := Real.sqrt d_tot
      d * d = d_tot ∧
      pageHaarEntropy d d = Real.log d - 1 / 2 ∧
      0 < pageHaarEntropy d d) ∧
    (∀ dA dB : ℝ, 1 ≤ dA → 1 ≤ dB →
      pageHaarEntropy dA dB < min (Real.log dA) (Real.log dB)) := by
  have hsymm : ∀ dA dB : ℝ, pageHaarEntropy dA dB = pageHaarEntropy dB dA := by
    intro dA dB
    unfold pageHaarEntropy
    rcases lt_trichotomy dA dB with hlt | rfl | hgt
    · rw [if_pos hlt.le, if_neg (not_le_of_gt hlt)]
    · simp
    · rw [if_neg (not_le_of_gt hgt), if_pos hgt.le]
  have hpage_pt : ∀ d_tot : ℝ, 4 ≤ d_tot →
      let d := Real.sqrt d_tot
      d * d = d_tot ∧
      pageHaarEntropy d d = Real.log d - 1 / 2 ∧
      0 < pageHaarEntropy d d := by
    intro d_tot h4
    dsimp only
    set d := Real.sqrt d_tot
    have hd_sq : d * d = d_tot := Real.mul_self_sqrt (by linarith)
    have h2_le_d : (2 : ℝ) ≤ d := by
      have : Real.sqrt 4 ≤ Real.sqrt d_tot := Real.sqrt_le_sqrt h4
      have hsq4 : Real.sqrt (4 : ℝ) = 2 := by
        rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
      linarith
    have hd_pos : 0 < d := by linarith
    have hval : pageHaarEntropy d d = Real.log d - 1 / 2 := by
      unfold pageHaarEntropy
      rw [if_pos le_rfl]
      have hdiv : d / (2 * d) = 1 / 2 := by field_simp [hd_pos.ne']
      rw [hdiv]
    have hhalf_lt_log2 : (1 / 2 : ℝ) < Real.log 2 := by
      rw [← Real.exp_lt_exp, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
      have hexp_sq : Real.exp (1 / 2 : ℝ) ^ 2 = Real.exp 1 := by
        rw [sq, ← Real.exp_add]
        norm_num
      have hexp_lt4 : Real.exp 1 < 4 := lt_trans Real.exp_one_lt_d9 (by norm_num)
      have hexp_pos : 0 < Real.exp (1 / 2 : ℝ) := Real.exp_pos _
      nlinarith
    have hlog2_le : Real.log 2 ≤ Real.log d := Real.log_le_log (by norm_num) h2_le_d
    have hpos : 0 < pageHaarEntropy d d := by
      rw [hval]
      linarith
    exact ⟨hd_sq, hval, hpos⟩
  have hlt_min : ∀ dA dB : ℝ, 1 ≤ dA → 1 ≤ dB →
      pageHaarEntropy dA dB < min (Real.log dA) (Real.log dB) := by
    intro dA dB hA hB
    have hA_pos : 0 < dA := by linarith
    have hB_pos : 0 < dB := by linarith
    unfold pageHaarEntropy
    split_ifs with hle
    · have hlog_le : Real.log dA ≤ Real.log dB := Real.log_le_log hA_pos hle
      rw [min_eq_left hlog_le]
      have hdef_pos : 0 < dA / (2 * dB) := by positivity
      linarith
    · have hlt : dB < dA := lt_of_not_ge hle
      have hlog_le : Real.log dB ≤ Real.log dA := Real.log_le_log hB_pos hlt.le
      rw [min_eq_right hlog_le]
      have hdef_pos : 0 < dB / (2 * dA) := by positivity
      linarith
  exact ⟨hsymm, hpage_pt, hlt_min⟩

/-- Concrete `2 × 2` Bell-pair free-fermion projector witness (`m = 1, n = 1`):
`bellProj = (1/2) [[1, 1], [1, 1]]`. -/
def bellProj : Matrix (Fin 1 ⊕ Fin 1) (Fin 1 ⊕ Fin 1) ℂ :=
  Matrix.fromBlocks
    (Matrix.of fun _ _ => (1 / 2 : ℂ)) (Matrix.of fun _ _ => (1 / 2 : ℂ))
    (Matrix.of fun _ _ => (1 / 2 : ℂ)) (Matrix.of fun _ _ => (1 / 2 : ℂ))

/-- Concrete Bell-pair witness certifying `IsFermionProj bellProj`, exact `A = D = [[1/2]]`,
exact entanglement spectra `A * (1 - A) = D * (1 - D) = [[1/4]]`, and maximal Peschel entropy
`S_A = S_B = Real.log 2`. -/
theorem bellProj_witness :
    IsFermionProj bellProj ∧
    bellProj.toBlocks₁₁ = Matrix.of (fun _ _ : Fin 1 => (1 / 2 : ℂ)) ∧
    bellProj.toBlocks₂₂ = Matrix.of (fun _ _ : Fin 1 => (1 / 2 : ℂ)) ∧
    bellProj.toBlocks₁₁ * (1 - bellProj.toBlocks₁₁) =
      Matrix.of (fun _ _ : Fin 1 => (1 / 4 : ℂ)) ∧
    bellProj.toBlocks₂₂ * (1 - bellProj.toBlocks₂₂) =
      Matrix.of (fun _ _ : Fin 1 => (1 / 4 : ℂ)) ∧
    peschelEE (fun _ : Fin 1 => (1 / 2 : ℝ)) = Real.log 2 := by
  set hmat : Matrix (Fin 1) (Fin 1) ℂ := Matrix.of fun _ _ => (1 / 2 : ℂ)
  have hhH : hmatᴴ = hmat := by
    ext i j
    simp [hmat, Matrix.conjTranspose_apply]
  have hh_sq : hmat * hmat = Matrix.of fun _ _ => (1 / 4 : ℂ) := by
    ext i j
    simp [hmat, Matrix.mul_apply]
    norm_num
  have hh_add : hmat * hmat + hmat * hmat = hmat := by
    ext i j
    simp [hmat, Matrix.mul_apply]
    norm_num
  have hproj : IsFermionProj bellProj := by
    constructor
    · unfold bellProj
      rw [Matrix.fromBlocks_conjTranspose, hhH]
    · unfold bellProj
      rw [Matrix.fromBlocks_multiply, hh_add]
  have h11 : bellProj.toBlocks₁₁ = hmat := by
    unfold bellProj
    exact Matrix.toBlocks_fromBlocks₁₁ hmat hmat hmat hmat
  have h22 : bellProj.toBlocks₂₂ = hmat := by
    unfold bellProj
    exact Matrix.toBlocks_fromBlocks₂₂ hmat hmat hmat hmat
  have hprod : hmat * (1 - hmat) = Matrix.of (fun _ _ : Fin 1 => (1 / 4 : ℂ)) := by
    ext i j
    rw [Matrix.mul_sub, Matrix.mul_one, Matrix.sub_apply, hh_sq]
    simp [hmat]
    norm_num
  have hS : peschelEE (fun _ : Fin 1 => (1 / 2 : ℝ)) = Real.log 2 := by
    simp only [peschelEE, Finset.univ_unique, Fin.default_eq_zero, Finset.sum_singleton]
    exact (binaryEntropy_le_log_two_iff ⟨by norm_num, by norm_num⟩).2.mpr rfl
  refine ⟨hproj, h11, h22, ?_, ?_, hS⟩
  · rw [h11]; exact hprod
  · rw [h22]; exact hprod

/-- **Part 1 Headline Theorem (Module 52, `.mathematics`):**
Unifies unitary free-fermion projector preservation, exact bipartite pure-state complement block
isospectrality (`A(1-A) = B Bᴴ`, `D(1-D) = Bᴴ B`, both `PosSemidef`, and equal trace moments
`∀ k ≥ 1`), the exact Peschel Page-curve capacity ceiling with zero-endpoint evaporation, Page's
(1993) asymptotic Haar entropy formula, and the concrete `2 × 2` Bell-pair projector witness. -/
theorem unitary_page_curve_and_haar_formula :
    (∀ {N : ℕ} (P U : Matrix (Fin N) (Fin N) ℂ),
      IsFermionProj P → IsUnitaryMat U →
      IsFermionProj (U * P * Uᴴ) ∧ (U * P * Uᴴ).trace = P.trace) ∧
    (∀ {m n : ℕ} (P : Matrix (Fin m ⊕ Fin n) (Fin m ⊕ Fin n) ℂ),
      IsFermionProj P →
      let A := P.toBlocks₁₁
      let B := P.toBlocks₁₂
      let D := P.toBlocks₂₂
      (Aᴴ = A ∧ Dᴴ = D ∧ P.toBlocks₂₁ = Bᴴ) ∧
      (A * (1 - A) = B * Bᴴ ∧ D * (1 - D) = Bᴴ * B) ∧
      ((A * (1 - A)).PosSemidef ∧ (D * (1 - D)).PosSemidef) ∧
      (∀ k : ℕ, 1 ≤ k → ((A * (1 - A)) ^ k).trace = ((D * (1 - D)) ^ k).trace)) ∧
    (∀ {N_BH N_rad : ℕ} (ν_rad : Fin N_rad → ℝ) (ν_BH : Fin N_BH → ℝ),
      (∀ i, ν_rad i ∈ Set.Icc (0 : ℝ) 1) →
      (∀ j, ν_BH j ∈ Set.Icc (0 : ℝ) 1) →
      peschelEE ν_rad = peschelEE ν_BH →
      0 ≤ peschelEE ν_rad ∧
      peschelEE ν_rad ≤ min (N_rad : ℝ) (N_BH : ℝ) * Real.log 2 ∧
      (N_rad = 0 → peschelEE ν_rad = 0) ∧
      (N_BH = 0 → peschelEE ν_rad = 0)) ∧
    ((∀ dA dB : ℝ, pageHaarEntropy dA dB = pageHaarEntropy dB dA) ∧
     (∀ d_tot : ℝ, 4 ≤ d_tot →
       let d := Real.sqrt d_tot
       d * d = d_tot ∧
       pageHaarEntropy d d = Real.log d - 1 / 2 ∧
       0 < pageHaarEntropy d d) ∧
     (∀ dA dB : ℝ, 1 ≤ dA → 1 ≤ dB →
       pageHaarEntropy dA dB < min (Real.log dA) (Real.log dB))) ∧
    (IsFermionProj bellProj ∧
     bellProj.toBlocks₁₁ = Matrix.of (fun _ _ : Fin 1 => (1 / 2 : ℂ)) ∧
     bellProj.toBlocks₂₂ = Matrix.of (fun _ _ : Fin 1 => (1 / 2 : ℂ)) ∧
     bellProj.toBlocks₁₁ * (1 - bellProj.toBlocks₁₁) =
       Matrix.of (fun _ _ : Fin 1 => (1 / 4 : ℂ)) ∧
     bellProj.toBlocks₂₂ * (1 - bellProj.toBlocks₂₂) =
       Matrix.of (fun _ _ : Fin 1 => (1 / 4 : ℂ)) ∧
     peschelEE (fun _ : Fin 1 => (1 / 2 : ℝ)) = Real.log 2) :=
  ⟨fun _ _ hP hU => unitary_preserves_fermionProj hP hU,
   fun P hP => pure_projector_complement_isospectral P hP,
   fun ν_rad ν_BH hr hb hp => unitary_page_curve_ceiling ν_rad ν_BH hr hb hp,
   pageHaarEntropy_properties,
   bellProj_witness⟩

end FreeFermionUnitaryPageCurve

/-! ## Part 2 — Exact Pure-Tripartite Information Conservation, Hayden–Preskill Post-Page
Mutual-Information Jump & Hawking Thermal-Paradox Contrast -/

section TripartiteHaydenPreskillAndHawkingParadox

/-- Bipartite mutual information `I(X : Y) = S_X + S_Y - S_XY`. -/
def mutualInfo (S_X S_Y S_XY : ℝ) : ℝ :=
  S_X + S_Y - S_XY

/-- **Exact Pure-Tripartite Information Conservation:**
for any pure tripartite state `(B, R_E, R_L)` with complement entropies `S_EL = S_B`,
`S_BL = S_E`, `S_BE = S_L`, the sum of early–late and black-hole–early mutual informations equals
`2 * S_E` (and symmetrically `I(R_E : R_L) + I(B : R_L) = 2 * S_L`). -/
theorem pure_tripartite_information_balance (S_B S_E S_L S_EL S_BL S_BE : ℝ)
    (hEL : S_EL = S_B) (hBL : S_BL = S_E) (hBE : S_BE = S_L) :
    mutualInfo S_E S_L S_EL + mutualInfo S_B S_E S_BE = 2 * S_E ∧
    mutualInfo S_E S_L S_EL + mutualInfo S_B S_L S_BL = 2 * S_L := by
  unfold mutualInfo
  rw [hEL, hBL, hBE]
  constructor <;> ring

/-- Exact piecewise-linear unitary Page-curve entropy for a subset of `k` modes out of `N` total
modes: `pageLinear N k = min k (N - k) * Real.log 2`. -/
def pageLinear (N k : ℝ) : ℝ :=
  min k (N - k) * Real.log 2

/-- Complement symmetry of the piecewise-linear Page model: `pageLinear N (N - k) = pageLinear N k`. -/
theorem pageLinear_complement (N k : ℝ) : pageLinear N (N - k) = pageLinear N k := by
  unfold pageLinear
  have h : N - (N - k) = k := by ring
  rw [h, min_comm]

/-- **Exact Hayden–Preskill Post-Page Mutual-Information Jump & Purification Theorem:**
for any tripartite mode partition `N = n_B + n_E + n_L` (`n_B, n_E, n_L ≥ 0`) with
`S_B = pageLinear N n_B`, `S_E = pageLinear N n_E`, `S_L = pageLinear N n_L`,
`S_EL = pageLinear N (n_E + n_L)`, `S_BE = pageLinear N (n_B + n_E)`:
1. Exact complement identities `S_EL = S_B` and `S_BE = S_L`;
2. **Pre-Page Silence (`n_E + n_L ≤ N / 2`):** `I(R_E : R_L) = 0` and
   `I(B : R_E) = 2 * n_E * Real.log 2`;
3. **Post-Page Hayden–Preskill Jump (`n_E = N / 2`, `0 < n_L ≤ N / 2`, `n_B = N / 2 - n_L`):**
   `I(R_E : R_L) = 2 * n_L * Real.log 2 > 0` and `I(B : R_E) = 2 * n_B * Real.log 2`;
4. **Complete Evaporation Purification (`n_B = 0`, `n_E, n_L ≥ 0`, `n_E + n_L = N`):**
   `S_B = 0`, `I(R_E : R_L) = 2 * S_E`, and `I(B : R_E) = 0`. -/
theorem hayden_preskill_post_page_jump :
    (∀ N n_B n_E n_L : ℝ, n_B + n_E + n_L = N →
      pageLinear N (n_E + n_L) = pageLinear N n_B ∧
      pageLinear N (n_B + n_E) = pageLinear N n_L) ∧
    (∀ N n_B n_E n_L : ℝ, 0 ≤ n_B → 0 ≤ n_E → 0 ≤ n_L →
      n_B + n_E + n_L = N → n_E + n_L ≤ N / 2 →
      let S_B := pageLinear N n_B
      let S_E := pageLinear N n_E
      let S_L := pageLinear N n_L
      let S_EL := pageLinear N (n_E + n_L)
      let S_BE := pageLinear N (n_B + n_E)
      mutualInfo S_E S_L S_EL = 0 ∧
      mutualInfo S_B S_E S_BE = 2 * n_E * Real.log 2) ∧
    (∀ N n_B n_E n_L : ℝ, n_E = N / 2 → 0 < n_L → n_L ≤ N / 2 → n_B = N / 2 - n_L →
      let S_B := pageLinear N n_B
      let S_E := pageLinear N n_E
      let S_L := pageLinear N n_L
      let S_EL := pageLinear N (n_E + n_L)
      let S_BE := pageLinear N (n_B + n_E)
      mutualInfo S_E S_L S_EL = 2 * n_L * Real.log 2 ∧
      0 < mutualInfo S_E S_L S_EL ∧
      mutualInfo S_B S_E S_BE = 2 * n_B * Real.log 2) ∧
    (∀ N n_E n_L : ℝ, 0 ≤ n_E → 0 ≤ n_L → n_E + n_L = N →
      let S_B := pageLinear N 0
      let S_E := pageLinear N n_E
      let S_L := pageLinear N n_L
      let S_EL := pageLinear N (n_E + n_L)
      let S_BE := pageLinear N (0 + n_E)
      S_B = 0 ∧
      mutualInfo S_E S_L S_EL = 2 * S_E ∧
      mutualInfo S_B S_E S_BE = 0) := by
  have hcomp : ∀ N n_B n_E n_L : ℝ, n_B + n_E + n_L = N →
      pageLinear N (n_E + n_L) = pageLinear N n_B ∧
      pageLinear N (n_B + n_E) = pageLinear N n_L := by
    intro N n_B n_E n_L hsum
    have h1 : n_E + n_L = N - n_B := by linarith
    have h2 : n_B + n_E = N - n_L := by linarith
    rw [h1, h2]
    exact ⟨pageLinear_complement N n_B, pageLinear_complement N n_L⟩
  refine ⟨hcomp, ?_, ?_, ?_⟩
  · intro N n_B n_E n_L _ hnE hnL hsum hpre
    dsimp only
    have hc := hcomp N n_B n_E n_L hsum
    have hE : pageLinear N n_E = n_E * Real.log 2 := by
      unfold pageLinear; rw [min_eq_left (by linarith)]
    have hL : pageLinear N n_L = n_L * Real.log 2 := by
      unfold pageLinear; rw [min_eq_left (by linarith)]
    have hEL : pageLinear N (n_E + n_L) = (n_E + n_L) * Real.log 2 := by
      unfold pageLinear; rw [min_eq_left (by linarith)]
    have hB : pageLinear N n_B = (n_E + n_L) * Real.log 2 := by
      rw [← hc.1, hEL]
    have hBE : pageLinear N (n_B + n_E) = n_L * Real.log 2 := by
      rw [hc.2, hL]
    unfold mutualInfo
    rw [hE, hL, hEL, hB, hBE]
    constructor <;> ring
  · intro N n_B n_E n_L hnE hnL_pos hnL_le hnB
    dsimp only
    have hsum : n_B + n_E + n_L = N := by linarith
    have hc := hcomp N n_B n_E n_L hsum
    have hE : pageLinear N n_E = (N / 2) * Real.log 2 := by
      unfold pageLinear; rw [hnE, min_eq_left (by linarith)]
    have hL : pageLinear N n_L = n_L * Real.log 2 := by
      unfold pageLinear; rw [min_eq_left (by linarith)]
    have hB : pageLinear N n_B = n_B * Real.log 2 := by
      unfold pageLinear; rw [min_eq_left (by linarith)]
    have hEL : pageLinear N (n_E + n_L) = n_B * Real.log 2 := by
      rw [hc.1, hB]
    have hBE : pageLinear N (n_B + n_E) = n_L * Real.log 2 := by
      rw [hc.2, hL]
    have hI_EL : mutualInfo (pageLinear N n_E) (pageLinear N n_L) (pageLinear N (n_E + n_L)) =
        2 * n_L * Real.log 2 := by
      unfold mutualInfo
      rw [hE, hL, hEL, hnB]
      ring
    have hI_BE : mutualInfo (pageLinear N n_B) (pageLinear N n_E) (pageLinear N (n_B + n_E)) =
        2 * n_B * Real.log 2 := by
      unfold mutualInfo
      rw [hB, hE, hBE, hnB]
      ring
    have hlog2_pos : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
    refine ⟨hI_EL, ?_, hI_BE⟩
    rw [hI_EL]
    positivity
  · intro N n_E n_L hnE hnL hsum
    dsimp only
    have hB0 : pageLinear N 0 = 0 := by
      unfold pageLinear
      rw [min_eq_left (by linarith), zero_mul]
    have hEL0 : pageLinear N (n_E + n_L) = 0 := by
      rw [hsum]
      unfold pageLinear
      rw [sub_self, min_eq_right (by linarith), zero_mul]
    have hL_eq : pageLinear N n_L = pageLinear N n_E := by
      have : n_L = N - n_E := by linarith
      rw [this, pageLinear_complement]
    have hBE_eq : pageLinear N (0 + n_E) = pageLinear N n_E := by rw [zero_add]
    unfold mutualInfo
    rw [hB0, hEL0, hL_eq, hBE_eq]
    refine ⟨rfl, by ring, by ring⟩

/-- Linearly accumulating thermal Hawking radiation entropy `S_thermal(r, t) = r * t`. -/
def S_thermal (r t : ℝ) : ℝ :=
  r * t

/-- Linearly decreasing remaining black-hole entropy capacity `S_BH_lin(S_0, r, t) = S_0 - r * t`. -/
def S_BH_lin (S_0 r t : ℝ) : ℝ :=
  S_0 - r * t

/-- **Exact Hawking Thermal-Paradox Unitarity Violation Theorem:**
for any initial black-hole entropy `S_0 > 0` and emission rate `r > 0`, with
`t_Page = S_0 / (2 * r)` and `t_evap = S_0 / r`:
1. `0 < t_Page < t_evap`;
2. Pre-Page agreement: for all `0 ≤ t ≤ t_Page`, `S_thermal r t ≤ S_BH_lin S_0 r t` (with exact
   equality at `t = t_Page`);
3. Post-Page strict unitarity violation: for ALL `t > t_Page`,
   `S_BH_lin S_0 r t < S_thermal r t`;
4. Complete evaporation paradox: at `t = t_evap`, `S_BH_lin S_0 r t_evap = 0 < S_0 = S_thermal r t_evap`. -/
theorem hawking_thermal_paradox_violation {S_0 r : ℝ} (hS : 0 < S_0) (hr : 0 < r) :
    let t_Page := S_0 / (2 * r)
    let t_evap := S_0 / r
    (0 < t_Page ∧ t_Page < t_evap) ∧
    (∀ t : ℝ, 0 ≤ t → t ≤ t_Page → S_thermal r t ≤ S_BH_lin S_0 r t) ∧
    S_thermal r t_Page = S_BH_lin S_0 r t_Page ∧
    (∀ t : ℝ, t_Page < t → S_BH_lin S_0 r t < S_thermal r t) ∧
    (S_BH_lin S_0 r t_evap = 0 ∧ S_thermal r t_evap = S_0 ∧
      S_BH_lin S_0 r t_evap < S_thermal r t_evap) := by
  dsimp only
  set t_Page := S_0 / (2 * r)
  set t_evap := S_0 / r
  have htp_pos : 0 < t_Page := by positivity
  have htp_lt : t_Page < t_evap := by
    have hdiff : t_evap - t_Page = S_0 / (2 * r) := by
      unfold t_evap t_Page; field_simp [hr.ne']; ring
    linarith
  have hrt_page : r * t_Page = S_0 / 2 := by
    unfold t_Page; field_simp [hr.ne']
  have hrt_evap : r * t_evap = S_0 := by
    unfold t_evap; field_simp [hr.ne']
  refine ⟨⟨htp_pos, htp_lt⟩, ?_, ?_, ?_, ?_⟩
  · intro t _ hle
    unfold S_thermal S_BH_lin
    have hmul : r * t ≤ r * t_Page := mul_le_mul_of_nonneg_left hle hr.le
    linarith
  · unfold S_thermal S_BH_lin
    linarith
  · intro t hgt
    unfold S_thermal S_BH_lin
    have hmul : r * t_Page < r * t := mul_lt_mul_of_pos_left hgt hr
    linarith
  · unfold S_thermal S_BH_lin
    refine ⟨by linarith, hrt_evap, by linarith⟩

/-- **Part 2 Headline Theorem (Module 52, `.mathematics`):**
Unifies exact pure-tripartite information conservation (`I(R_E : R_L) + I(B : R_E) = 2 S_E`), the
piecewise-linear unitary Page model (pre-Page silence, post-Page Hayden–Preskill `2 n_L log 2` jump,
and complete evaporation purification `I(R_E : R_L) = 2 S_E`), and the exact Hawking thermal-paradox
unitarity violation for all `t > t_Page`. -/
theorem pure_tripartite_hayden_preskill_and_hawking_paradox :
    (∀ S_B S_E S_L S_EL S_BL S_BE : ℝ,
      S_EL = S_B → S_BL = S_E → S_BE = S_L →
      mutualInfo S_E S_L S_EL + mutualInfo S_B S_E S_BE = 2 * S_E ∧
      mutualInfo S_E S_L S_EL + mutualInfo S_B S_L S_BL = 2 * S_L) ∧
    ((∀ N n_B n_E n_L : ℝ, n_B + n_E + n_L = N →
        pageLinear N (n_E + n_L) = pageLinear N n_B ∧
        pageLinear N (n_B + n_E) = pageLinear N n_L) ∧
     (∀ N n_B n_E n_L : ℝ, 0 ≤ n_B → 0 ≤ n_E → 0 ≤ n_L →
        n_B + n_E + n_L = N → n_E + n_L ≤ N / 2 →
        let S_B := pageLinear N n_B
        let S_E := pageLinear N n_E
        let S_L := pageLinear N n_L
        let S_EL := pageLinear N (n_E + n_L)
        let S_BE := pageLinear N (n_B + n_E)
        mutualInfo S_E S_L S_EL = 0 ∧
        mutualInfo S_B S_E S_BE = 2 * n_E * Real.log 2) ∧
     (∀ N n_B n_E n_L : ℝ, n_E = N / 2 → 0 < n_L → n_L ≤ N / 2 → n_B = N / 2 - n_L →
        let S_B := pageLinear N n_B
        let S_E := pageLinear N n_E
        let S_L := pageLinear N n_L
        let S_EL := pageLinear N (n_E + n_L)
        let S_BE := pageLinear N (n_B + n_E)
        mutualInfo S_E S_L S_EL = 2 * n_L * Real.log 2 ∧
        0 < mutualInfo S_E S_L S_EL ∧
        mutualInfo S_B S_E S_BE = 2 * n_B * Real.log 2) ∧
     (∀ N n_E n_L : ℝ, 0 ≤ n_E → 0 ≤ n_L → n_E + n_L = N →
        let S_B := pageLinear N 0
        let S_E := pageLinear N n_E
        let S_L := pageLinear N n_L
        let S_EL := pageLinear N (n_E + n_L)
        let S_BE := pageLinear N (0 + n_E)
        S_B = 0 ∧
        mutualInfo S_E S_L S_EL = 2 * S_E ∧
        mutualInfo S_B S_E S_BE = 0)) ∧
    (∀ S_0 r : ℝ, 0 < S_0 → 0 < r →
      let t_Page := S_0 / (2 * r)
      let t_evap := S_0 / r
      (0 < t_Page ∧ t_Page < t_evap) ∧
      (∀ t : ℝ, 0 ≤ t → t ≤ t_Page → S_thermal r t ≤ S_BH_lin S_0 r t) ∧
      S_thermal r t_Page = S_BH_lin S_0 r t_Page ∧
      (∀ t : ℝ, t_Page < t → S_BH_lin S_0 r t < S_thermal r t) ∧
      (S_BH_lin S_0 r t_evap = 0 ∧ S_thermal r t_evap = S_0 ∧
        S_BH_lin S_0 r t_evap < S_thermal r t_evap)) :=
  ⟨pure_tripartite_information_balance,
   hayden_preskill_post_page_jump,
   fun _ _ hS hr => hawking_thermal_paradox_violation hS hr⟩

end TripartiteHaydenPreskillAndHawkingParadox

/-! ## Part 3 — Exact 4D Schwarzschild Stefan–Boltzmann Evaporation ODE, Exact Page-Time Fraction
& Fast-Scrambling Hierarchy -/

section SchwarzschildEvaporationAndFastScrambling

/-- Semiclassical 4D Schwarzschild Stefan–Boltzmann evaporation lifetime
`t_evap(G, M_0, α_evap) = G² M_0³ / (3 α_evap)` solving `dM/dt = -α_evap / (G² M²)`. -/
def tEvap (G M_0 α_evap : ℝ) : ℝ :=
  G ^ 2 * M_0 ^ 3 / (3 * α_evap)

/-- Exact 4D Schwarzschild Stefan–Boltzmann evaporating mass trajectory
`M(t) = M_0 * (1 - t / t_evap)^{1/3}`. -/
def massEvap (G M_0 α_evap t : ℝ) : ℝ :=
  M_0 * (1 - t / tEvap G M_0 α_evap) ^ ((1 : ℝ) / 3)

/-- **Exact 4D Schwarzschild Stefan–Boltzmann Evaporation ODE & Entropy Decay Law:**
for all `G > 0, M_0 > 0, α_evap > 0`:
1. `0 < tEvap G M_0 α_evap`, `massEvap G M_0 α_evap 0 = M_0`, and
   `massEvap G M_0 α_evap (tEvap G M_0 α_evap) = 0`;
2. For EVERY `t < tEvap G M_0 α_evap`, `0 < massEvap G M_0 α_evap t` AND
   `HasDerivAt (massEvap G M_0 α_evap) (-(α_evap / (G² * (massEvap G M_0 α_evap t)²))) t`;
3. Exact Bekenstein–Hawking entropy decay law coupled to Mod 51 `entropyBH`: for all
   `t ≤ tEvap G M_0 α_evap`,
   `entropyBH G (massEvap G M_0 α_evap t) = entropyBH G M_0 * (1 - t / tEvap G M_0 α_evap)^{2/3}`. -/
theorem schwarzschild_evaporation_ode_exact {G M_0 α_evap : ℝ}
    (hG : 0 < G) (hM0 : 0 < M_0) (hα : 0 < α_evap) :
    0 < tEvap G M_0 α_evap ∧
    massEvap G M_0 α_evap 0 = M_0 ∧
    massEvap G M_0 α_evap (tEvap G M_0 α_evap) = 0 ∧
    (∀ t : ℝ, t < tEvap G M_0 α_evap →
      0 < massEvap G M_0 α_evap t ∧
      HasDerivAt (massEvap G M_0 α_evap)
        (-(α_evap / (G ^ 2 * (massEvap G M_0 α_evap t) ^ 2))) t) ∧
    (∀ t : ℝ, t ≤ tEvap G M_0 α_evap →
      entropyBH G (massEvap G M_0 α_evap t) =
        entropyBH G M_0 * (1 - t / tEvap G M_0 α_evap) ^ ((2 : ℝ) / 3)) := by
  have htE_pos : 0 < tEvap G M_0 α_evap := by unfold tEvap; positivity
  have hm0 : massEvap G M_0 α_evap 0 = M_0 := by
    unfold massEvap
    simp
  have hmE : massEvap G M_0 α_evap (tEvap G M_0 α_evap) = 0 := by
    unfold massEvap
    rw [div_self htE_pos.ne', sub_self, Real.zero_rpow (by norm_num), mul_zero]
  have hode : ∀ t : ℝ, t < tEvap G M_0 α_evap →
      0 < massEvap G M_0 α_evap t ∧
      HasDerivAt (massEvap G M_0 α_evap)
        (-(α_evap / (G ^ 2 * (massEvap G M_0 α_evap t) ^ 2))) t := by
    intro t ht
    set tE := tEvap G M_0 α_evap
    set u := 1 - t / tE
    have hu_pos : 0 < u := by
      have hdiv_lt : t / tE < 1 := (div_lt_one htE_pos).mpr ht
      linarith
    have hm_pos : 0 < massEvap G M_0 α_evap t := by
      unfold massEvap
      exact mul_pos hM0 (Real.rpow_pos_of_pos hu_pos _)
    have hd_u : HasDerivAt (fun x : ℝ => 1 - x / tE) (-(1 / tE)) t := by
      have h1 : HasDerivAt (fun x : ℝ => x / tE) (1 / tE) t :=
        (hasDerivAt_id t).div_const tE
      exact h1.const_sub 1
    have hd_rpow : HasDerivAt (fun x : ℝ => (1 - x / tE) ^ ((1 : ℝ) / 3))
        (-(1 / tE) * ((1 : ℝ) / 3) * u ^ ((1 : ℝ) / 3 - 1)) t :=
      hd_u.rpow_const (Or.inl hu_pos.ne')
    have hd_m : HasDerivAt (massEvap G M_0 α_evap)
        (M_0 * (-(1 / tE) * ((1 : ℝ) / 3) * u ^ ((1 : ℝ) / 3 - 1))) t :=
      hd_rpow.const_mul M_0
    have hu_pow_sq : (u ^ ((1 : ℝ) / 3)) ^ 2 = u ^ ((2 : ℝ) / 3) := by
      rw [← Real.rpow_natCast (u ^ ((1 : ℝ) / 3)) 2, ← Real.rpow_mul hu_pos.le]
      norm_num
    have hu_neg : u ^ ((1 : ℝ) / 3 - 1) = (u ^ ((2 : ℝ) / 3))⁻¹ := by
      have hexp : (1 : ℝ) / 3 - 1 = -((2 : ℝ) / 3) := by norm_num
      rw [hexp, Real.rpow_neg hu_pos.le]
    have hu23_ne : u ^ ((2 : ℝ) / 3) ≠ 0 := (Real.rpow_pos_of_pos hu_pos _).ne'
    have hval : M_0 * (-(1 / tE) * ((1 : ℝ) / 3) * u ^ ((1 : ℝ) / 3 - 1)) =
        -(α_evap / (G ^ 2 * (massEvap G M_0 α_evap t) ^ 2)) := by
      unfold massEvap
      rw [mul_pow, hu_pow_sq, hu_neg]
      have htE_def : tE = G ^ 2 * M_0 ^ 3 / (3 * α_evap) := rfl
      rw [htE_def]
      field_simp [hG.ne', hM0.ne', hα.ne', hu23_ne]
    rw [hval] at hd_m
    exact ⟨hm_pos, hd_m⟩
  have hent_decay : ∀ t : ℝ, t ≤ tEvap G M_0 α_evap →
      entropyBH G (massEvap G M_0 α_evap t) =
        entropyBH G M_0 * (1 - t / tEvap G M_0 α_evap) ^ ((2 : ℝ) / 3) := by
    intro t ht
    set tE := tEvap G M_0 α_evap
    set u := 1 - t / tE
    have hu_nn : 0 ≤ u := by
      have hdiv_le : t / tE ≤ 1 := (div_le_one htE_pos).mpr ht
      linarith
    have hu_pow_sq : (u ^ ((1 : ℝ) / 3)) ^ 2 = u ^ ((2 : ℝ) / 3) := by
      rw [← Real.rpow_natCast (u ^ ((1 : ℝ) / 3)) 2, ← Real.rpow_mul hu_nn]
      norm_num
    have hent_eq : ∀ m : ℝ, entropyBH G m = 4 * Real.pi * G * m ^ 2 := by
      intro m
      unfold entropyBH BlackHoleEntropySakharovAreaLawAndHorizonCoherence.areaBH
        BlackHoleEntropySakharovAreaLawAndHorizonCoherence.r_s
      field_simp [hG.ne']
      ring
    rw [hent_eq (massEvap G M_0 α_evap t), hent_eq M_0]
    unfold massEvap
    rw [mul_pow, hu_pow_sq]
    ring
  exact ⟨htE_pos, hm0, hmE, hode, hent_decay⟩

/-- Exact 4D Schwarzschild Page-time fraction `t_Page / t_evap = 1 - (β_rad / (1 + β_rad))^{3/2}`
for radiation-to-BH entropy production ratio `β_rad = dS_rad / (-dS_BH) > 0` (Page 2013). -/
def tPageFrac (β_rad : ℝ) : ℝ :=
  1 - (β_rad / (1 + β_rad)) ^ ((3 : ℝ) / 2)

/-- **Exact 4D Schwarzschild Page-Time Fraction Theorem (`1 - √2/4` & Page 2013 Irreversible
Shift):**
1. For ALL `G > 0, M_0 > 0, α_evap > 0, β_rad > 0`, at `t = tPageFrac β_rad * tEvap G M_0 α_evap`:
   `0 < tPageFrac β_rad < 1`, `entropyBH G (massEvap t) = (β_rad / (1 + β_rad)) * entropyBH G M_0`,
   and the exact Page turnover condition
   `β_rad * (entropyBH G M_0 - entropyBH G (massEvap t)) = entropyBH G (massEvap t)` holds
   identically;
2. **Symmetric reversible case (`β_rad = 1`):**
   `massEvap G M_0 α_evap (tPageFrac 1 * tEvap G M_0 α_evap) = M_0 / Real.sqrt 2`,
   `tPageFrac 1 = 1 - Real.sqrt 2 / 4`, and kernel-certified enclosure
   `16 / 25 < tPageFrac 1 ∧ tPageFrac 1 < 65 / 100`;
3. **Irreversible Page (2013) shift (`1 < β_rad`):**
   `tPageFrac β_rad < tPageFrac 1` (strictly earlier turnover!), and at `β_rad = 3 / 2`
   (near Page 2013's `1.4847`), certifies
   `53 / 100 < tPageFrac (3 / 2) ∧ tPageFrac (3 / 2) < 54 / 100`. -/
theorem schwarzschild_page_time_fraction :
    (∀ G M_0 α_evap β_rad : ℝ, 0 < G → 0 < M_0 → 0 < α_evap → 0 < β_rad →
      let t := tPageFrac β_rad * tEvap G M_0 α_evap
      0 < tPageFrac β_rad ∧ tPageFrac β_rad < 1 ∧
      entropyBH G (massEvap G M_0 α_evap t) = (β_rad / (1 + β_rad)) * entropyBH G M_0 ∧
      β_rad * (entropyBH G M_0 - entropyBH G (massEvap G M_0 α_evap t)) =
        entropyBH G (massEvap G M_0 α_evap t)) ∧
    (∀ G M_0 α_evap : ℝ, 0 < G → 0 < M_0 → 0 < α_evap →
      massEvap G M_0 α_evap (tPageFrac 1 * tEvap G M_0 α_evap) = M_0 / Real.sqrt 2) ∧
    (tPageFrac 1 = 1 - Real.sqrt 2 / 4 ∧
      (16 / 25 : ℝ) < tPageFrac 1 ∧ tPageFrac 1 < (65 / 100 : ℝ)) ∧
    (∀ β_rad : ℝ, 1 < β_rad → tPageFrac β_rad < tPageFrac 1) ∧
    ((53 / 100 : ℝ) < tPageFrac (3 / 2) ∧ tPageFrac (3 / 2) < (54 / 100 : ℝ)) := by
  have hgen : ∀ G M_0 α_evap β_rad : ℝ, 0 < G → 0 < M_0 → 0 < α_evap → 0 < β_rad →
      let t := tPageFrac β_rad * tEvap G M_0 α_evap
      0 < tPageFrac β_rad ∧ tPageFrac β_rad < 1 ∧
      entropyBH G (massEvap G M_0 α_evap t) = (β_rad / (1 + β_rad)) * entropyBH G M_0 ∧
      β_rad * (entropyBH G M_0 - entropyBH G (massEvap G M_0 α_evap t)) =
        entropyBH G (massEvap G M_0 α_evap t) := by
    intro G M_0 α_evap β_rad hG hM0 hα hβ
    dsimp only
    set q := β_rad / (1 + β_rad)
    have hq_pos : 0 < q := by positivity
    have hq_lt1 : q < 1 := by
      unfold q
      rw [div_lt_one (by linarith)]
      linarith
    have hq32_pos : 0 < q ^ ((3 : ℝ) / 2) := Real.rpow_pos_of_pos hq_pos _
    have hq32_lt1 : q ^ ((3 : ℝ) / 2) < 1 := Real.rpow_lt_one hq_pos.le hq_lt1 (by norm_num)
    have hfrac_pos : 0 < tPageFrac β_rad := by unfold tPageFrac; linarith
    have hfrac_lt1 : tPageFrac β_rad < 1 := by unfold tPageFrac; linarith
    have htE_pos : 0 < tEvap G M_0 α_evap := (schwarzschild_evaporation_ode_exact hG hM0 hα).1
    have ht_le : tPageFrac β_rad * tEvap G M_0 α_evap ≤ tEvap G M_0 α_evap := by nlinarith
    have hdecay := (schwarzschild_evaporation_ode_exact hG hM0 hα).2.2.2.2 _ ht_le
    have h1sub : 1 - tPageFrac β_rad * tEvap G M_0 α_evap / tEvap G M_0 α_evap =
        q ^ ((3 : ℝ) / 2) := by
      rw [mul_div_cancel_right₀ _ htE_pos.ne']
      unfold tPageFrac
      ring
    have hpow : (q ^ ((3 : ℝ) / 2)) ^ ((2 : ℝ) / 3) = q := by
      rw [← Real.rpow_mul hq_pos.le]
      norm_num
    have hS_eq : entropyBH G (massEvap G M_0 α_evap (tPageFrac β_rad * tEvap G M_0 α_evap)) =
        q * entropyBH G M_0 := by
      rw [hdecay, h1sub, hpow, mul_comm]
    have hturn : β_rad * (entropyBH G M_0 -
          entropyBH G (massEvap G M_0 α_evap (tPageFrac β_rad * tEvap G M_0 α_evap))) =
        entropyBH G (massEvap G M_0 α_evap (tPageFrac β_rad * tEvap G M_0 α_evap)) := by
      rw [hS_eq]
      unfold q
      field_simp [(by linarith : (1 : ℝ) + β_rad ≠ 0)]
      ring
    exact ⟨hfrac_pos, hfrac_lt1, hS_eq, hturn⟩
  have hhalf_rpow : ((1 : ℝ) / 2) ^ ((3 : ℝ) / 2) = Real.sqrt 2 / 4 := by
    have hsq_lhs : (((1 : ℝ) / 2) ^ ((3 : ℝ) / 2)) ^ 2 = 1 / 8 := by
      rw [← Real.rpow_natCast _ 2, ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 1 / 2)]
      norm_num
    have hsq_rhs : (Real.sqrt 2 / 4) ^ 2 = 1 / 8 := by
      rw [div_pow, Real.sq_sqrt (by norm_num)]
      norm_num
    have hlhs_nn : 0 ≤ ((1 : ℝ) / 2) ^ ((3 : ℝ) / 2) := Real.rpow_nonneg (by norm_num) _
    have hrhs_nn : 0 ≤ Real.sqrt 2 / 4 := by positivity
    nlinarith [sq_nonneg (((1 : ℝ) / 2) ^ ((3 : ℝ) / 2) - Real.sqrt 2 / 4)]
  have hmass1 : ∀ G M_0 α_evap : ℝ, 0 < G → 0 < M_0 → 0 < α_evap →
      massEvap G M_0 α_evap (tPageFrac 1 * tEvap G M_0 α_evap) = M_0 / Real.sqrt 2 := by
    intro G M_0 α_evap hG hM0 hα
    have htE_pos : 0 < tEvap G M_0 α_evap := (schwarzschild_evaporation_ode_exact hG hM0 hα).1
    unfold massEvap
    rw [mul_div_cancel_right₀ _ htE_pos.ne']
    have h1sub : 1 - tPageFrac 1 = ((1 : ℝ) / 2) ^ ((3 : ℝ) / 2) := by
      unfold tPageFrac; norm_num
    rw [h1sub, ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 1 / 2)]
    have hexp : ((3 : ℝ) / 2) * ((1 : ℝ) / 3) = 1 / 2 := by norm_num
    rw [hexp, ← Real.sqrt_eq_rpow, Real.sqrt_div (by norm_num), Real.sqrt_one]
    ring
  have h1_eq : tPageFrac 1 = 1 - Real.sqrt 2 / 4 := by
    unfold tPageFrac
    norm_num [hhalf_rpow]
  have hsqrt2_bounds : (7 / 5 : ℝ) < Real.sqrt 2 ∧ Real.sqrt 2 < (36 / 25 : ℝ) := by
    constructor
    · rw [Real.lt_sqrt (by norm_num)]; norm_num
    · rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have h1_encl : (16 / 25 : ℝ) < tPageFrac 1 ∧ tPageFrac 1 < (65 / 100 : ℝ) := by
    rw [h1_eq]
    constructor <;> linarith
  have hshift : ∀ β_rad : ℝ, 1 < β_rad → tPageFrac β_rad < tPageFrac 1 := by
    intro β_rad hβ
    unfold tPageFrac
    have hq_lt : (1 : ℝ) / (1 + 1) < β_rad / (1 + β_rad) := by
      rw [div_lt_div_iff₀ (by norm_num) (by linarith)]
      linarith
    have hrpow_lt : ((1 : ℝ) / (1 + 1)) ^ ((3 : ℝ) / 2) <
        (β_rad / (1 + β_rad)) ^ ((3 : ℝ) / 2) :=
      Real.rpow_lt_rpow (by norm_num) hq_lt (by norm_num)
    linarith
  have h32_encl : (53 / 100 : ℝ) < tPageFrac (3 / 2) ∧ tPageFrac (3 / 2) < (54 / 100 : ℝ) := by
    set x := ((3 / 2 : ℝ) / (1 + 3 / 2)) ^ ((3 : ℝ) / 2)
    have hq35 : (3 / 2 : ℝ) / (1 + 3 / 2) = 3 / 5 := by norm_num
    have hx_nn : 0 ≤ x := Real.rpow_nonneg (by norm_num) _
    have hx_sq : x ^ 2 = 27 / 125 := by
      unfold x
      rw [hq35, ← Real.rpow_natCast _ 2, ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 3 / 5)]
      norm_num
    have hx_gt : (46 / 100 : ℝ) < x := by nlinarith
    have hx_lt : x < (47 / 100 : ℝ) := by nlinarith
    have hdef : tPageFrac (3 / 2) = 1 - x := rfl
    rw [hdef]
    constructor <;> linarith
  exact ⟨hgen, hmass1, ⟨h1_eq, h1_encl⟩, hshift, h32_encl⟩

/-- Sekino–Susskind fast-scrambling time `t_*(G, M) = (1 / (2 π T_H)) log S_BH`. -/
def tScramble (G M : ℝ) : ℝ :=
  (1 / (2 * Real.pi * tempH G M)) * Real.log (entropyBH G M)

/-- Elementary strict inequality `Real.log S < Real.sqrt S` for every `S > 0`. -/
lemma log_lt_sqrt_of_pos {S : ℝ} (hS : 0 < S) : Real.log S < Real.sqrt S := by
  set x := Real.sqrt S
  have hx_pos : 0 < x := Real.sqrt_pos.mpr hS
  have hlog2_lt1 : Real.log 2 < 1 := by
    rw [Real.log_lt_iff_lt_exp (by norm_num)]
    linarith [Real.exp_one_gt_d9]
  have hle : Real.log (x / 2) ≤ x / 2 - 1 :=
    Real.log_le_sub_one_of_pos (by positivity)
  rw [Real.log_div hx_pos.ne' (by norm_num)] at hle
  have hlogS : Real.log S = 2 * Real.log x := by
    have hsq : S = x * x := (Real.mul_self_sqrt hS.le).symm
    conv_lhs => rw [hsq]
    rw [Real.log_mul hx_pos.ne' hx_pos.ne']
    ring
  linarith

/-- **Exact Sekino–Susskind Fast-Scrambling Hierarchy Theorem:**
for all `G > 0, M > 0, α_evap > 0` with `1 < entropyBH G M`:
1. Exact closed form `tScramble G M = 4 * G * M * Real.log (4 * Real.pi * G * M ^ 2)` and
   `0 < tScramble G M`;
2. Exact dimensionless scrambling-to-evaporation ratio:
   `tScramble G M / tEvap G M α_evap = (12 * α_evap / (G * M ^ 2)) * Real.log (4 * Real.pi * G * M ^ 2)`
   `= (48 * Real.pi * α_evap / entropyBH G M) * Real.log (entropyBH G M)`;
3. Universal strict `O(1 / √S)` upper bound:
   `tScramble G M / tEvap G M α_evap < (48 * Real.pi * α_evap) / Real.sqrt (entropyBH G M)`;
4. Explicit macroscopic black-hole separation: whenever
   `48 * Real.pi * α_evap ≤ Real.sqrt (entropyBH G M)`, `tScramble G M < tEvap G M α_evap`;
5. Asymptotic vanishing as `M → ∞` (for fixed `G > 0, α_evap > 0`):
   `Filter.Tendsto (fun M => tScramble G M / tEvap G M α_evap) Filter.atTop (nhds 0)`. -/
theorem fast_scrambling_lt_evaporation :
    (∀ G M α_evap : ℝ, 0 < G → 0 < M → 0 < α_evap → 1 < entropyBH G M →
      tScramble G M = 4 * G * M * Real.log (4 * Real.pi * G * M ^ 2) ∧
      0 < tScramble G M ∧
      tScramble G M / tEvap G M α_evap =
        (12 * α_evap / (G * M ^ 2)) * Real.log (4 * Real.pi * G * M ^ 2) ∧
      tScramble G M / tEvap G M α_evap =
        (48 * Real.pi * α_evap / entropyBH G M) * Real.log (entropyBH G M) ∧
      tScramble G M / tEvap G M α_evap <
        (48 * Real.pi * α_evap) / Real.sqrt (entropyBH G M) ∧
      (48 * Real.pi * α_evap ≤ Real.sqrt (entropyBH G M) →
        tScramble G M < tEvap G M α_evap)) ∧
    (∀ G α_evap : ℝ, 0 < G → 0 < α_evap →
      Filter.Tendsto (fun M : ℝ => tScramble G M / tEvap G M α_evap)
        Filter.atTop (nhds 0)) := by
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  have hent_eq : ∀ {G M : ℝ}, 0 < G → entropyBH G M = 4 * Real.pi * G * M ^ 2 := by
    intro G M hG
    unfold entropyBH BlackHoleEntropySakharovAreaLawAndHorizonCoherence.areaBH
      BlackHoleEntropySakharovAreaLawAndHorizonCoherence.r_s
    field_simp [hG.ne']
    ring
  have hratio_all : ∀ {G M α_evap : ℝ}, 0 < G → 0 < M → 0 < α_evap →
      tScramble G M = 4 * G * M * Real.log (4 * Real.pi * G * M ^ 2) ∧
      tScramble G M / tEvap G M α_evap =
        (12 * α_evap / (G * M ^ 2)) * Real.log (4 * Real.pi * G * M ^ 2) ∧
      tScramble G M / tEvap G M α_evap =
        (48 * Real.pi * α_evap / entropyBH G M) * Real.log (entropyBH G M) := by
    intro G M α_evap hG hM hα
    have hS_eq := hent_eq (M := M) hG
    have hts : tScramble G M = 4 * G * M * Real.log (4 * Real.pi * G * M ^ 2) := by
      unfold tScramble tempH
      rw [hS_eq]
      field_simp [hpi, hG.ne', hM.ne']
      ring
    have hr1 : tScramble G M / tEvap G M α_evap =
        (12 * α_evap / (G * M ^ 2)) * Real.log (4 * Real.pi * G * M ^ 2) := by
      rw [hts]
      unfold tEvap
      field_simp [hG.ne', hM.ne', hα.ne']
      ring
    have hr2 : tScramble G M / tEvap G M α_evap =
        (48 * Real.pi * α_evap / entropyBH G M) * Real.log (entropyBH G M) := by
      rw [hr1, hS_eq]
      field_simp [hpi, hG.ne', hM.ne']
      ring
    exact ⟨hts, hr1, hr2⟩
  refine ⟨?_, ?_⟩
  · intro G M α_evap hG hM hα hS1
    have hS_pos : 0 < entropyBH G M := by linarith
    have hlog_pos : 0 < Real.log (entropyBH G M) := Real.log_pos hS1
    have hS_eq := hent_eq (M := M) hG
    obtain ⟨hts, hr1, hr2⟩ := hratio_all hG hM hα
    have hts_pos : 0 < tScramble G M := by
      rw [hts, ← hS_eq]
      positivity
    have hsqrt_pos : 0 < Real.sqrt (entropyBH G M) := Real.sqrt_pos.mpr hS_pos
    have hlog_lt : Real.log (entropyBH G M) < Real.sqrt (entropyBH G M) :=
      log_lt_sqrt_of_pos hS_pos
    have hcoeff_pos : 0 < 48 * Real.pi * α_evap / entropyBH G M := by positivity
    have hbound : tScramble G M / tEvap G M α_evap <
        (48 * Real.pi * α_evap) / Real.sqrt (entropyBH G M) := by
      rw [hr2]
      calc (48 * Real.pi * α_evap / entropyBH G M) * Real.log (entropyBH G M)
          < (48 * Real.pi * α_evap / entropyBH G M) * Real.sqrt (entropyBH G M) :=
            mul_lt_mul_of_pos_left hlog_lt hcoeff_pos
        _ = (48 * Real.pi * α_evap) / Real.sqrt (entropyBH G M) := by
            have hsq : Real.sqrt (entropyBH G M) * Real.sqrt (entropyBH G M) = entropyBH G M :=
              Real.mul_self_sqrt hS_pos.le
            field_simp [hS_pos.ne', hsqrt_pos.ne']
            linarith
    have hlt_evap : 48 * Real.pi * α_evap ≤ Real.sqrt (entropyBH G M) →
        tScramble G M < tEvap G M α_evap := by
      intro hthr
      have hdiv_le1 : (48 * Real.pi * α_evap) / Real.sqrt (entropyBH G M) ≤ 1 :=
        (div_le_one hsqrt_pos).mpr hthr
      have hrat_lt1 : tScramble G M / tEvap G M α_evap < 1 := lt_of_lt_of_le hbound hdiv_le1
      have htE_pos : 0 < tEvap G M α_evap := by unfold tEvap; positivity
      exact (div_lt_one htE_pos).mp hrat_lt1
    exact ⟨hts, hts_pos, hr1, hr2, hbound, hlt_evap⟩
  · intro G α_evap hG hα
    set C : ℝ := 48 * Real.pi * α_evap / Real.sqrt (4 * Real.pi * G)
    have hupper : Filter.Tendsto (fun M : ℝ => C * M⁻¹) Filter.atTop (nhds 0) := by
      simpa using tendsto_inv_atTop_zero.const_mul C
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hupper ?_ ?_
    · filter_upwards [Filter.eventually_gt_atTop (1 / Real.sqrt (4 * Real.pi * G))] with M hM
      have hM_pos : 0 < M := lt_trans (by positivity) hM
      have hS_gt1 : 1 < entropyBH G M := by
        rw [hent_eq (M := M) hG]
        have hsqrt_pos : 0 < Real.sqrt (4 * Real.pi * G) := by positivity
        have h1 : 1 < M * Real.sqrt (4 * Real.pi * G) := by
          have := (div_lt_iff₀ hsqrt_pos).mp hM
          linarith
        have hsq : (1 : ℝ) < (M * Real.sqrt (4 * Real.pi * G)) ^ 2 := by nlinarith
        have hrew : (M * Real.sqrt (4 * Real.pi * G)) ^ 2 = 4 * Real.pi * G * M ^ 2 := by
          rw [mul_pow, Real.sq_sqrt (by positivity)]; ring
        linarith
      rw [(hratio_all hG hM_pos hα).2.2]
      have hlog_nn : 0 ≤ Real.log (entropyBH G M) := (Real.log_pos hS_gt1).le
      have hS_pos : 0 < entropyBH G M := by linarith
      positivity
    · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with M hM_pos
      have hS_eq := hent_eq (M := M) hG
      have hS_pos : 0 < entropyBH G M := by rw [hS_eq]; positivity
      have hsqrt_S : Real.sqrt (entropyBH G M) = Real.sqrt (4 * Real.pi * G) * M := by
        rw [hS_eq, Real.sqrt_mul (by positivity), Real.sqrt_sq hM_pos.le]
      rw [(hratio_all hG hM_pos hα).2.2]
      have hlog_lt := log_lt_sqrt_of_pos hS_pos
      have hcoeff_pos : 0 < 48 * Real.pi * α_evap / entropyBH G M := by positivity
      calc (48 * Real.pi * α_evap / entropyBH G M) * Real.log (entropyBH G M)
          ≤ (48 * Real.pi * α_evap / entropyBH G M) * Real.sqrt (entropyBH G M) :=
            mul_le_mul_of_nonneg_left hlog_lt.le hcoeff_pos.le
        _ = (48 * Real.pi * α_evap) / Real.sqrt (entropyBH G M) := by
            have hsqrt_pos : 0 < Real.sqrt (entropyBH G M) := Real.sqrt_pos.mpr hS_pos
            have hsq : Real.sqrt (entropyBH G M) * Real.sqrt (entropyBH G M) = entropyBH G M :=
              Real.mul_self_sqrt hS_pos.le
            field_simp [hS_pos.ne', hsqrt_pos.ne']
            linarith
        _ = C * M⁻¹ := by
            rw [hsqrt_S]
            unfold C
            have h4piG : Real.sqrt (4 * Real.pi * G) ≠ 0 := (by positivity : 0 < Real.sqrt (4 * Real.pi * G)).ne'
            field_simp [h4piG, hM_pos.ne']

/-- **Part 3 Headline Theorem (Module 52, `.mathematics`):**
Unifies the exact 4D Schwarzschild Stefan–Boltzmann evaporation ODE (`HasDerivAt` + Mod 51
`entropyBH` decay law), the exact 4D Page-time fraction `1 - (β_rad / (1 + β_rad))^{3/2}` (with
`β_rad = 1` value `1 - √2 / 4 ∈ (16/25, 65/100)` and irreversible Page 2013 shift
`tPageFrac (3/2) ∈ (53/100, 54/100)`), and the Sekino–Susskind fast-scrambling hierarchy
(`tScramble < tEvap` for macroscopic black holes and `tScramble / tEvap → 0` as `M → ∞`). -/
theorem schwarzschild_evaporation_page_fraction_and_fast_scrambling :
    (∀ G M_0 α_evap : ℝ, 0 < G → 0 < M_0 → 0 < α_evap →
      0 < tEvap G M_0 α_evap ∧
      massEvap G M_0 α_evap 0 = M_0 ∧
      massEvap G M_0 α_evap (tEvap G M_0 α_evap) = 0 ∧
      (∀ t : ℝ, t < tEvap G M_0 α_evap →
        0 < massEvap G M_0 α_evap t ∧
        HasDerivAt (massEvap G M_0 α_evap)
          (-(α_evap / (G ^ 2 * (massEvap G M_0 α_evap t) ^ 2))) t) ∧
      (∀ t : ℝ, t ≤ tEvap G M_0 α_evap →
        entropyBH G (massEvap G M_0 α_evap t) =
          entropyBH G M_0 * (1 - t / tEvap G M_0 α_evap) ^ ((2 : ℝ) / 3))) ∧
    ((∀ G M_0 α_evap β_rad : ℝ, 0 < G → 0 < M_0 → 0 < α_evap → 0 < β_rad →
        let t := tPageFrac β_rad * tEvap G M_0 α_evap
        0 < tPageFrac β_rad ∧ tPageFrac β_rad < 1 ∧
        entropyBH G (massEvap G M_0 α_evap t) = (β_rad / (1 + β_rad)) * entropyBH G M_0 ∧
        β_rad * (entropyBH G M_0 - entropyBH G (massEvap G M_0 α_evap t)) =
          entropyBH G (massEvap G M_0 α_evap t)) ∧
     (∀ G M_0 α_evap : ℝ, 0 < G → 0 < M_0 → 0 < α_evap →
        massEvap G M_0 α_evap (tPageFrac 1 * tEvap G M_0 α_evap) = M_0 / Real.sqrt 2) ∧
     (tPageFrac 1 = 1 - Real.sqrt 2 / 4 ∧
        (16 / 25 : ℝ) < tPageFrac 1 ∧ tPageFrac 1 < (65 / 100 : ℝ)) ∧
     (∀ β_rad : ℝ, 1 < β_rad → tPageFrac β_rad < tPageFrac 1) ∧
     ((53 / 100 : ℝ) < tPageFrac (3 / 2) ∧ tPageFrac (3 / 2) < (54 / 100 : ℝ))) ∧
    ((∀ G M α_evap : ℝ, 0 < G → 0 < M → 0 < α_evap → 1 < entropyBH G M →
        tScramble G M = 4 * G * M * Real.log (4 * Real.pi * G * M ^ 2) ∧
        0 < tScramble G M ∧
        tScramble G M / tEvap G M α_evap =
          (12 * α_evap / (G * M ^ 2)) * Real.log (4 * Real.pi * G * M ^ 2) ∧
        tScramble G M / tEvap G M α_evap =
          (48 * Real.pi * α_evap / entropyBH G M) * Real.log (entropyBH G M) ∧
        tScramble G M / tEvap G M α_evap <
          (48 * Real.pi * α_evap) / Real.sqrt (entropyBH G M) ∧
        (48 * Real.pi * α_evap ≤ Real.sqrt (entropyBH G M) →
          tScramble G M < tEvap G M α_evap)) ∧
     (∀ G α_evap : ℝ, 0 < G → 0 < α_evap →
        Filter.Tendsto (fun M : ℝ => tScramble G M / tEvap G M α_evap)
          Filter.atTop (nhds 0))) :=
  ⟨fun _ _ _ hG hM0 hα => schwarzschild_evaporation_ode_exact hG hM0 hα,
   schwarzschild_page_time_fraction,
   fast_scrambling_lt_evaporation⟩

end SchwarzschildEvaporationAndFastScrambling

/-! ## Part 4 — The Coherence-Ascent Page-Time Law & Echo–Scrambling Bridge -/

section CoherenceAscentPageTimeAndEchoScrambling

/-- Coherence-Lattice Page time `t_Page^CL(K, A, r_rad) = S_BH^CL(K, A) / (2 * r_rad)`, built
directly on Mod 51's Coherence-Capital horizon entropy `entropyBH_CL K A`. -/
def tPage_CL (K A r_rad : ℝ) : ℝ :=
  entropyBH_CL K A / (2 * r_rad)

/-- Exact single-bond Coherence Capital representation of `tPage_CL`. -/
theorem tPage_CL_eq_capital (K A r_rad : ℝ) :
    tPage_CL K A r_rad = Real.pi * capital (Foundation.Bessel.R0 K) K * A / r_rad := by
  unfold tPage_CL
  rw [entropyBH_CL_eq_capital]
  by_cases hr : r_rad = 0
  · simp [hr]
  · field_simp [hr]

/-- Melted-vacuum zero Page time `tPage_CL 0 A r_rad = 0`. -/
theorem tPage_CL_zero (A r_rad : ℝ) : tPage_CL 0 A r_rad = 0 := by
  unfold tPage_CL
  rw [entropyBH_CL_zero, zero_div]

/-- Exact derivative of `tPage_CL (·) A r_rad` with respect to coherence coupling `K`. -/
theorem tPage_CL_hasDerivAt (K A r_rad : ℝ) :
    HasDerivAt (fun x : ℝ => tPage_CL x A r_rad)
      (Real.pi * A * (K * (1 - Foundation.Bessel.R0 K ^ 2)) / r_rad) K := by
  have hd := (entropyBH_CL_hasDerivAt K A).div_const (2 * r_rad)
  have heq : (2 * Real.pi * A * (K * (1 - Foundation.Bessel.R0 K ^ 2))) / (2 * r_rad) =
      Real.pi * A * (K * (1 - Foundation.Bessel.R0 K ^ 2)) / r_rad := by
    by_cases hr : r_rad = 0
    · simp [hr]
    · field_simp [hr]
  rw [heq] at hd
  exact hd

/-- **Part 4 Headline Theorem (Module 52, `.rooted` via `Foundation.Rung0.Spine.clr`,
`Foundation.Rung0.capital`, Mod 39 & Mod 51):**
1. **Exact Single-Bond Capital Identity:**
   `tPage_CL K A r_rad = Real.pi * Foundation.Rung0.capital (Foundation.Bessel.R0 K) K * A / r_rad`;
2. **Melted-Vacuum Zero Page Time:** `tPage_CL 0 A r_rad = 0`;
3. **Coherence-Ascent Page-Time Monotonicity:** for all `A > 0, r_rad > 0`,
   exact `HasDerivAt`, `StrictMonoOn (fun x => tPage_CL x A r_rad) (Set.Ici 0)`, and
   `∀ K > 0, 0 < tPage_CL K A r_rad ∧ 0 < deriv (fun x => tPage_CL x A r_rad) K`;
4. **Subcritical vs. Supercritical `Spine.clr` Page-Time Phase Dichotomy:**
   - Subcritical (`0 < r ≤ 4, η > 0`): `∀ K > 0, clr η (1/r) 0 K < 0`, unique non-negative
     equilibrium `K = 0` with `tPage_CL 0 A r_rad = 0` and `capital (R0 0) 0 = 0`;
   - Supercritical (`4 < r, η > 0, A > 0, r_rad > 0`): `∃ K* ∈ (0, r/2)` solving
     `clr η (1/r) 0 K* = 0` with `tPage_CL K* A r_rad = 2 π (K*)² A / (r * r_rad) > 0`,
     `0 < deriv (fun x => tPage_CL x A r_rad) K*`, and strict Hawking thermal-paradox violation
     `S_BH_lin (entropyBH_CL K* A) r_rad t < S_thermal r_rad t` for all `t > tPage_CL K* A r_rad`;
5. **Non-Singular Echo–Scrambling Budget Bridge (Mod 39):**
   chaining directly to Mod 39 `ligo_amplitude_to_energy_absorption_bounds`, any lattice core with
   coherent echo reflectivity `0 ≤ R_coh < 136 / 1000` (`EXP-LP-026`) forces scrambled/absorbed
   energy fraction `9815 / 10000 < 1 - R_coh ^ 2`, instantiated by the `EXP-LP-027A` core
   `R_coh = 118 / 1000` (`1 - (118 / 1000)² = 986076 / 1000000 > 9815 / 10000`). -/
theorem coherence_ascent_page_time_and_echo_scrambling :
    (∀ K A r_rad : ℝ,
      tPage_CL K A r_rad = Real.pi * capital (Foundation.Bessel.R0 K) K * A / r_rad) ∧
    (∀ A r_rad : ℝ, tPage_CL 0 A r_rad = 0) ∧
    (∀ A r_rad : ℝ, 0 < A → 0 < r_rad →
      StrictMonoOn (fun x : ℝ => tPage_CL x A r_rad) (Set.Ici (0 : ℝ)) ∧
      (∀ K : ℝ, HasDerivAt (fun x : ℝ => tPage_CL x A r_rad)
        (Real.pi * A * (K * (1 - Foundation.Bessel.R0 K ^ 2)) / r_rad) K) ∧
      (∀ K : ℝ, 0 < K →
        0 < tPage_CL K A r_rad ∧
        0 < deriv (fun x : ℝ => tPage_CL x A r_rad) K)) ∧
    (∀ η r A r_rad : ℝ, 0 < η → 0 < r → r ≤ 4 →
      (∀ K : ℝ, 0 < K → clr η (1 / r) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r) 0 K = 0 ↔ K = 0)) ∧
      tPage_CL 0 A r_rad = 0 ∧
      capital (Foundation.Bessel.R0 0) 0 = 0) ∧
    (∀ η r A r_rad : ℝ, 0 < η → 4 < r → 0 < A → 0 < r_rad →
      ∃ K_star : ℝ,
        0 < K_star ∧ K_star < r / 2 ∧
        clr η (1 / r) 0 K_star = 0 ∧
        tPage_CL K_star A r_rad = 2 * Real.pi * K_star ^ 2 * A / (r * r_rad) ∧
        0 < tPage_CL K_star A r_rad ∧
        0 < deriv (fun x : ℝ => tPage_CL x A r_rad) K_star ∧
        (∀ t : ℝ, tPage_CL K_star A r_rad < t →
          S_BH_lin (entropyBH_CL K_star A) r_rad t < S_thermal r_rad t)) ∧
    ((∀ R_coh : ℝ, 0 ≤ R_coh → R_coh < 136 / 1000 → (9815 / 10000 : ℝ) < 1 - R_coh ^ 2) ∧
     ((118 / 1000 : ℝ) < 136 / 1000 ∧
      1 - (118 / 1000 : ℝ) ^ 2 = 986076 / 1000000 ∧
      (9815 / 10000 : ℝ) < 1 - (118 / 1000 : ℝ) ^ 2)) := by
  have h51 := coherence_capital_horizon_entropy_and_ascent_law
  have h39 := ligo_amplitude_to_energy_absorption_bounds
  refine ⟨tPage_CL_eq_capital, tPage_CL_zero, ?_, ?_, ?_, ?_⟩
  · intro A r_rad hA hrr
    have h51A := h51.2.2.1 A hA
    have h2r_pos : 0 < 2 * r_rad := by positivity
    have hmono : StrictMonoOn (fun x : ℝ => tPage_CL x A r_rad) (Set.Ici (0 : ℝ)) := by
      intro x hx y hy hxy
      unfold tPage_CL
      exact div_lt_div_of_pos_right (h51A.1 hx hy hxy) h2r_pos
    refine ⟨hmono, fun K => tPage_CL_hasDerivAt K A r_rad, ?_⟩
    intro K hK
    have hK_info := h51A.2.2 K (K + 1) hK (by linarith)
    have ht_pos : 0 < tPage_CL K A r_rad := div_pos hK_info.1 h2r_pos
    have hd_pos : 0 < deriv (fun x : ℝ => tPage_CL x A r_rad) K := by
      have hd51_pos : 0 < deriv (fun x : ℝ => entropyBH_CL x A) K := hK_info.2.2
      rw [(entropyBH_CL_hasDerivAt K A).deriv] at hd51_pos
      rw [(tPage_CL_hasDerivAt K A r_rad).deriv]
      have hrel : Real.pi * A * (K * (1 - Foundation.Bessel.R0 K ^ 2)) / r_rad =
          (2 * Real.pi * A * (K * (1 - Foundation.Bessel.R0 K ^ 2))) / (2 * r_rad) := by
        field_simp [hrr.ne']
      rw [hrel]
      exact div_pos hd51_pos h2r_pos
    exact ⟨ht_pos, hd_pos⟩
  · intro η r A r_rad hη hr_pos hr_le
    have hsub := h51.2.2.2.1 η r A hη hr_pos hr_le
    exact ⟨hsub.1, hsub.2.1, tPage_CL_zero A r_rad, hsub.2.2.2⟩
  · intro η r A r_rad hη hr hA hrr
    obtain ⟨K_star, hKpos, hKlt, hclr, hS_eq, hS_pos, hdS_pos⟩ :=
      h51.2.2.2.2.1 η r A hη hr hA
    have h2r_pos : 0 < 2 * r_rad := by positivity
    have ht_eq : tPage_CL K_star A r_rad = 2 * Real.pi * K_star ^ 2 * A / (r * r_rad) := by
      unfold tPage_CL
      rw [hS_eq]
      have hr_ne : r ≠ 0 := by linarith
      field_simp [hr_ne, hrr.ne']
      ring
    have ht_pos : 0 < tPage_CL K_star A r_rad := div_pos hS_pos h2r_pos
    have hd_pos : 0 < deriv (fun x : ℝ => tPage_CL x A r_rad) K_star := by
      rw [(entropyBH_CL_hasDerivAt K_star A).deriv] at hdS_pos
      rw [(tPage_CL_hasDerivAt K_star A r_rad).deriv]
      have hrel : Real.pi * A * (K_star * (1 - Foundation.Bessel.R0 K_star ^ 2)) / r_rad =
          (2 * Real.pi * A * (K_star * (1 - Foundation.Bessel.R0 K_star ^ 2))) / (2 * r_rad) := by
        field_simp [hrr.ne']
      rw [hrel]
      exact div_pos hdS_pos h2r_pos
    have hviol : ∀ t : ℝ, tPage_CL K_star A r_rad < t →
        S_BH_lin (entropyBH_CL K_star A) r_rad t < S_thermal r_rad t :=
      (hawking_thermal_paradox_violation hS_pos hrr).2.2.2.1
    exact ⟨K_star, hKpos, hKlt, hclr, ht_eq, ht_pos, hd_pos, hviol⟩
  · refine ⟨?_, by norm_num, h39.2.1, lt_trans (by norm_num) h39.2.2⟩
    intro R_coh hnn hlt
    have habs : |R_coh| ≤ 136 / 1000 := by
      rw [abs_of_nonneg hnn]
      exact hlt.le
    exact lt_of_lt_of_le (by norm_num) (h39.1 R_coh habs)

end CoherenceAscentPageTimeAndEchoScrambling

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_unitary_page_curve_and_haar_formula : NodeMeta :=
  { decl := ``unitary_page_curve_and_haar_formula,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod51.{peschelEE, binaryEntropy_nonneg, binaryEntropy_le_log_two_iff}",
      "MODEL: pure free-fermion correlation projectors IsFermionProj P := Pᴴ = P ∧ P * P = P under unitary conjugation IsUnitaryMat U, bipartite block decomposition P = fromBlocks A B C D on Fin m ⊕ Fin n, Peschel entanglement entropy peschelEE on complementary mode counts N_BH, N_rad, Page (1993) asymptotic Haar formula pageHaarEntropy dA dB, and 2×2 Bell-pair projector bellProj",
      "SCOPE: proves unitary preservation of IsFermionProj and P.trace, exact pure-state complement block identities Aᴴ = A, Dᴴ = D, P.toBlocks₂₁ = Bᴴ, A(1-A) = B Bᴴ, D(1-D) = Bᴴ B, Matrix.PosSemidef of both blocks, exact all-moments isospectrality ∀ k ≥ 1, ((A(1-A))^k).trace = ((D(1-D))^k).trace, Peschel unitary Page-curve ceiling 0 ≤ peschelEE ν_rad ≤ min N_rad N_BH * log 2 with vanishing at N_rad = 0 and N_BH = 0 (taking peschelEE ν_rad = peschelEE ν_BH as a standalone pure-state Schmidt-symmetry input hypothesis on abstract vectors ν_rad, ν_BH), exact Page (1993) Haar symmetry, turnover pageHaarEntropy (√d_tot) (√d_tot) = log (√d_tot) - 1/2 > 0 for d_tot ≥ 4 (note: asymptotic log m - m/(2n) is negative -1/(2 d_max) at trivial dimension m = 1, unlike Page's exact harmonic-sum formula H_{mn} - H_n - (m-1)/(2n)), strict ceiling pageHaarEntropy dA dB < min (log dA) (log dB), and concrete 2×2 Bell-pair witness with S_A = S_B = log 2. HARD BOUNDARY: finite-dimensional free-fermion projector block algebra, trace-moment isospectrality, Peschel capacity ceilings, and Page's asymptotic Haar formula only; unitary_page_curve_ceiling takes peschelEE ν_rad = peschelEE ν_BH as a standalone pure-state Schmidt-symmetry input hypothesis on abstract vectors ν_rad, ν_BH rather than deriving non-zero eigenvalue-multiset equality of A(1-A) and D(1-D) from the all-moments trace identity and evaluating peschelEE on the Hermitian spectra of A and D; does NOT construct an interacting quantum-gravity S-matrix or integrate over the Haar measure on U(d)"
    ],
    title := "PART 1 (MOD 52) — EXACT FREE-FERMION UNITARY PROJECTOR EVOLUTION, PURE-STATE COMPLEMENT ISOSPECTRALITY & UNITARY PAGE-CURVE CEILING: proves unitary preservation of IsFermionProj & trace, A(1-A) = B Bᴴ & D(1-D) = Bᴴ B PosSemidef with all-moments trace isospectrality ∀ k ≥ 1, Peschel Page-curve ceiling min(N_rad, N_BH) log 2, Page (1993) Haar turnover log(√d_tot) - 1/2 > 0, and 2×2 Bell-pair witness",
    paper := "Foundation/Rung2_Matter_3D/UnitaryPageCurveInformationRecoveryAndHorizonScrambling.lean (Module 52, Part 1)" }

def node_pure_tripartite_hayden_preskill_and_hawking_paradox : NodeMeta :=
  { decl := ``pure_tripartite_hayden_preskill_and_hawking_paradox,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: bipartite mutual information mutualInfo S_X S_Y S_XY := S_X + S_Y - S_XY on pure tripartite states (B, R_E, R_L), piecewise-linear unitary Page model pageLinear N k := min k (N - k) * log 2, and linear Hawking thermal vs. BH capacity profiles S_thermal r t := r * t and S_BH_lin S_0 r t := S_0 - r * t",
      "SCOPE: proves exact pure-tripartite information balance I(R_E : R_L) + I(B : R_E) = 2 S_E (and I(R_E : R_L) + I(B : R_L) = 2 S_L), exact pre-Page silence I(R_E : R_L) = 0 with I(B : R_E) = 2 n_E log 2 for n_E + n_L ≤ N/2, exact post-Page Hayden–Preskill jump I(R_E : R_L) = 2 n_L log 2 > 0 and I(B : R_E) = 2 n_B log 2 at n_E = N/2, complete evaporation purification S_B = 0 and I(R_E : R_L) = 2 S_E, and strict Hawking thermal-paradox violation S_BH_lin < S_thermal for all t > t_Page = S_0 / (2 r) culminating in 0 < S_0 at t_evap = S_0 / r. HARD BOUNDARY: exact pure-state tripartite entropy conservation, piecewise-linear Page-model mutual-information transitions, and linear-rate Hawking-paradox contrast only; does NOT construct a quantum decoding circuit (Petz / Yoshida–Kitaev map) or sub-leading O(1) Page-curve corrections"
    ],
    title := "PART 2 (MOD 52) — EXACT PURE-TRIPARTITE INFORMATION CONSERVATION, HAYDEN–PRESKILL POST-PAGE MUTUAL-INFORMATION JUMP & HAWKING THERMAL-PARADOX CONTRAST: proves I(R_E:R_L) + I(B:R_E) = 2 S_E, pre-Page silence I(R_E:R_L) = 0, post-Page 2 n_L log 2 Hayden–Preskill jump, complete-evaporation purification I(R_E:R_L) = 2 S_E, and strict Hawking thermal violation for all t > t_Page",
    paper := "Foundation/Rung2_Matter_3D/UnitaryPageCurveInformationRecoveryAndHorizonScrambling.lean (Module 52, Part 2)" }

def node_schwarzschild_evaporation_page_fraction_and_fast_scrambling : NodeMeta :=
  { decl := ``schwarzschild_evaporation_page_fraction_and_fast_scrambling,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod51.{tempH, entropyBH}",
      "MODEL: 4D Schwarzschild Stefan–Boltzmann evaporation lifetime tEvap G M_0 α_evap = G² M_0³ / (3 α_evap), mass trajectory massEvap G M_0 α_evap t = M_0 (1 - t / tEvap)^{1/3}, Page-time fraction tPageFrac β_rad = 1 - (β_rad / (1 + β_rad))^{3/2}, and Sekino–Susskind fast-scrambling time tScramble G M = (1 / (2 π tempH G M)) log (entropyBH G M)",
      "SCOPE: proves exact HasDerivAt evaporation ODE dM/dt = -α_evap / (G² M(t)²) for all t < tEvap, exact Mod 51 entropyBH decay law S_BH(t) = S_0 (1 - t / tEvap)^{2/3}, exact Page turnover identity β_rad (S_0 - S_BH(t)) = S_BH(t) at t = tPageFrac β_rad * tEvap, symmetric case M(t_Page) = M_0 / √2 and tPageFrac 1 = 1 - √2/4 ∈ (16/25, 65/100), irreversible Page (2013) shift tPageFrac β_rad < tPageFrac 1 for β_rad > 1 with tPageFrac (3/2) ∈ (53/100, 54/100), exact scrambling ratio tScramble / tEvap = (48 π α_evap / S) log S < (48 π α_evap) / √S, macroscopic separation 48 π α_evap ≤ √S → tScramble < tEvap, and Filter.Tendsto (tScramble / tEvap) atTop (nhds 0). HARD BOUNDARY: semiclassical 4D Schwarzschild Stefan–Boltzmann ODE calculus, algebraic Page-time fractions, and elementary log S < √S scaling only; excludes quantum backreaction near M ~ M_Pl, dynamical greybody-factor shifts, and microscopic OTOC chaos bounds"
    ],
    title := "PART 3 (MOD 52) — EXACT 4D SCHWARZSCHILD STEFAN–BOLTZMANN EVAPORATION ODE, PAGE-TIME FRACTION (1 - √2/4 & PAGE 2013 SHIFT) & FAST-SCRAMBLING HIERARCHY: proves HasDerivAt dM/dt = -α_evap/(G²M²), S_BH(t) = S_0(1 - t/t_evap)^{2/3}, exact turnover at tPageFrac β_rad with 1 - √2/4 ∈ (0.64, 0.65) and tPageFrac (3/2) ∈ (0.53, 0.54), tScramble < tEvap for macroscopic BHs, and tScramble/tEvap → 0",
    paper := "Foundation/Rung2_Matter_3D/UnitaryPageCurveInformationRecoveryAndHorizonScrambling.lean (Module 52, Part 3)" }

def node_coherence_ascent_page_time_and_echo_scrambling : NodeMeta :=
  { decl := ``coherence_ascent_page_time_and_echo_scrambling,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr}, Foundation.Bessel.R0, Mod39.ligo_amplitude_to_energy_absorption_bounds, and Mod51.{entropyBH_CL, entropyBH_CL_eq_capital, entropyBH_CL_zero, entropyBH_CL_hasDerivAt, coherence_capital_horizon_entropy_and_ascent_law}",
      "MODEL: Coherence-Lattice Page time tPage_CL K A r_rad := entropyBH_CL K A / (2 * r_rad) = π capital (R0 K) K * A / r_rad under Rung-0 Spine.clr coupling dynamics, linear thermal-paradox contrast S_BH_lin vs S_thermal, and Mod 39 LIGO EXP-LP-026 / EXP-LP-027A coherent echo reflectivity absorption budget",
      "SCOPE: proves exact single-bond Capital identity tPage_CL K A r_rad = π capital (R0 K) K * A / r_rad, melted-vacuum zero Page time tPage_CL 0 A r_rad = 0, strict coherence-ascent monotonicity StrictMonoOn (fun x => tPage_CL x A r_rad) (Set.Ici 0) with exact derivative π A K (1 - R0(K)²) / r_rad > 0 for all K, A, r_rad > 0, subcritical (0 < r ≤ 4) vs. supercritical (4 < r) Spine.clr Page-time phase dichotomy (unique melted K = 0 vs. ordered K* ∈ (0, r/2) with tPage_CL K* A r_rad = 2 π (K*)² A / (r r_rad) > 0, deriv > 0, and strict Hawking thermal-paradox violation for all t > tPage_CL K* A r_rad), and Mod 39 echo–scrambling absorption bridge 0 ≤ R_coh < 136/1000 → 9815/10000 < 1 - R_coh² instantiated at EXP-LP-027A R_coh = 118/1000. HARD BOUNDARY: static single-coupling Coherence-Capital / Spine.clr monotonic Page-time scaling using the static constant-rate formula tPage_CL = entropyBH_CL / (2 * r_rad) (rather than coupled 4D Stefan–Boltzmann backreaction) and algebraic per-bounce echo-absorption energy conservation only; R_coh is not formally derived from K* or coupled to tScramble; does NOT prove dynamical black-hole evaporation under lattice–radiation backreaction or solve nonlinear horizon-core wave scattering"
    ],
    title := "PART 4 (MOD 52) — COHERENCE-ASCENT PAGE-TIME LAW & ECHO–SCRAMBLING BRIDGE (ROOTED): proves tPage_CL = π capital(R0 K, K) A / r_rad, melted zero Page time at K = 0, strict coherence-ascent monotonicity & deriv > 0, subcritical vs. supercritical Spine.clr phase dichotomy with post-Page thermal violation, and Mod 39 EXP-LP-026 / EXP-LP-027A > 98.15% echo–scrambling absorption budget",
    paper := "Foundation/Rung2_Matter_3D/UnitaryPageCurveInformationRecoveryAndHorizonScrambling.lean (Module 52, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.UnitaryPageCurveInformationRecoveryAndHorizonScrambling
