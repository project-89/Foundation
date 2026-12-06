/-
Rung 2 (matter / 3D) — EXACT FREE-FERMION PESCHEL ENTANGLEMENT ENTROPY & BOUNDARY-CUT AREA LAW,
REPLICA-TRICK CONICAL-DEFICIT IDENTITY & SAKHAROV `S_EE = S_BH` CANCELLATION (WITH NON-MINIMAL
WALD / CONTACT-TERM SHIFT), 4D SCHWARZSCHILD THERMODYNAMICS & SIMPLICIAL ROUTE D′ ENTROPY PER
TRIANGLE, AND ZERO-KNOB `COHERENCE CAPITAL` & `SPINE.CLR` HORIZON ENTROPY (Module 51).

Formalizes four substantive, non-tautological pillars of black-hole horizon thermodynamics,
free-fermion entanglement entropy, induced Sakharov / Susskind–Uglum gravity, and zero-knob
Coherence Lattice horizon scaling:

1. **Part 1 — Exact Free-Fermion Peschel Entanglement Entropy, Strict Concavity, Rényi-2 Lower
   Bound & Boundary-Cut Area Law (`root := .mathematics`):**
   - Binary free-fermion mode entropy `binaryEntropy ν = -(ν log ν + (1 - ν) log (1 - ν))` and
     Rényi-2 mode entropy `renyi2Entropy ν = -log(ν² + (1 - ν)²)`;
   - Exact particle-hole symmetry `binaryEntropy (1 - ν) = binaryEntropy ν`, endpoint vanishing
     `binaryEntropy 0 = 0 ∧ binaryEntropy 1 = 0`, interior positivity `0 < binaryEntropy ν` on
     `(0, 1)`, exact first derivative `HasDerivAt binaryEntropy (Real.log ((1 - ν) / ν)) ν`, exact
     strictly negative second derivative `HasDerivAt (deriv binaryEntropy) (-(1 / (ν * (1 - ν)))) ν`
     on `(0, 1)` certifying `StrictConcaveOn ℝ (Set.Icc 0 1) binaryEntropy`;
   - Exact global upper bound `binaryEntropy ν ≤ Real.log 2` on `[0, 1]` with sharp uniqueness
     `binaryEntropy ν = Real.log 2 ↔ ν = 1 / 2` (maximal Bell-pair entanglement);
   - Exact Rényi-2 lower bound `renyi2Entropy ν ≤ binaryEntropy ν ≤ Real.log 2` on `[0, 1]` via
     the elementary `log x ≤ x - 1` inequality, with sharp equality characterization
     `renyi2Entropy ν = binaryEntropy ν ↔ ν = 0 ∨ ν = 1 / 2 ∨ ν = 1`;
   - Peschel entanglement entropy `peschelEE ν = ∑ i, binaryEntropy (ν i)` on `m * areaCut`
     boundary-cut modes: proves `0 ≤ peschelEE ν ≤ (m : ℝ) * Real.log 2 * (areaCut : ℝ)`,
     Rényi-2 lower bound `∑ i, renyi2Entropy (ν i) ≤ peschelEE ν`, exact Bell-pair saturation
     `peschelEE (fun _ => 1 / 2) = (m : ℝ) * Real.log 2 * (areaCut : ℝ)` (and iff `∀ i, ν i = 1/2`),
     and exact product-state vanishing `peschelEE (fun _ => 0) = 0` and `peschelEE (fun _ => 1) = 0`.
   - **HARD BOUNDARY:** Certifies exact finite-mode Peschel eigenvalue entropy calculus, strict
     concavity, Rényi-2 inequalities, and the boundary-mode counting area upper bound only; does
     NOT prove an area law for the ground state of an interacting 4D Hamiltonian or compute a
     microscopic lattice correlation matrix spectrum.

2. **Part 2 — Exact Replica-Trick Conical-Deficit Identity, Susskind–Uglum / Sakharov
   `S_EE = S_BH` Cancellation & Non-Minimal Wald / Contact-Term Shift (`root := .mathematics`):**
   - Conical Euclidean effective action `W_cone W_bulk c_hor A α = α * W_bulk + c_hor * (α - 1) * A`
     and replica entropy operator `replicaEntropy W α = α * deriv W α - W α`: proves via explicit
     `HasDerivAt` that `replicaEntropy (W_cone W_bulk c_hor A) 1 = c_hor * A` (exact cancellation
     of the bulk volume term `W_bulk` for ALL `W_bulk, c_hor, A : ℝ`), AND proves the nonlinear
     extension `replica_entropy_conical_nonlinear_remainder`: for ANY function `R : ℝ → ℝ`
     differentiable at `1`, `replicaEntropy (fun α => α W_bulk + c_hor (α - 1) A + (α - 1)² R α) 1
     = c_hor * A` (killing BOTH `α W_bulk` and arbitrary differentiable `O((α - 1)²)` curvature
     remainders at `α = 1`);
   - Euclidean Einstein–Hilbert conical action
     `I_EH_cone G_ind W_bulk A α = α * W_bulk - (1 / (16 π G_ind)) * (4 π (1 - α) A)`: proves
     `I_EH_cone G_ind W_bulk A α = W_cone W_bulk (1 / (4 * G_ind)) A α` and
     `replicaEntropy (I_EH_cone G_ind W_bulk A) 1 = A / (4 * G_ind)`;
   - Exact zero-tuning Sakharov / Susskind–Uglum match for ANY positive induced gravitational
     coefficient `κ_R > 0`: when bare `1 / G_0 = 0` and minimally coupled 1-loop matter
     (`N_5 > 0`, `κ_R > 0`, `a > 0`) induces both `1 / (16 π G_ind) = κ_R N_5 / a²` and the
     conical entanglement coefficient `c_EE = 4 π κ_R N_5 / a²`, proves `0 < c_EE ∧ 0 < c_EE * A`,
     `c_EE * A = A / (4 * G_ind)`, and `(c_EE * A) / (A / (4 * G_ind)) = 1` (exact cancellation of
     `κ_R`, `N_5`, and `a` with zero free parameters); specializes directly to the exact
     `EXP-LP-036` / Mod 43 / Mod 49 Route D′ normalization `κ_R = c_R / (4 π²)` giving
     `1 / (16 π G_ind) = N_5 c_R / (4 π² a²)`, `c_EE = N_5 c_R / (π a²)`, and
     `a² / G_ind = (4 / π) c_R N_5`;
   - Exact Jordan-frame non-minimal `F R` Wald entropy `S_Wald = F * A / (4 * G_0)` via replica
     differentiation of `I_Wald_cone`, and sharp Kabat–Solodukhin non-minimal scalar contact-term
     dichotomy `c_Wald * A = c_minimal * A ↔ ξ = 0` (where `c_Wald = c_minimal - c_contact * ξ`
     with `c_contact > 0`).
   - **HARD BOUNDARY:** Certifies exact 1-variable conical replica-trick functional-derivative
     identities (including arbitrary differentiable `O((α - 1)²)` remainders), Sakharov `N_5` / `a`
     algebraic cancellation under the minimally coupled conical heat-kernel ansatz, and non-minimal
     Wald / contact-term algebra only; does NOT evaluate an infinite-volume 4D curved-spacetime
     path integral, heat-kernel Seeley–DeWitt expansion, or UV renormalization counterterms.

3. **Part 3 — Exact 4D Schwarzschild Thermodynamics (First Law, Smarr, Negative Heat Capacity) &
   Discrete 4D Simplicial Horizon Area-Quantization Bridged to Route D′ (`root := .mathematics`):**
   - Exact 4D Schwarzschild geometry & thermodynamics (`G > 0, M > 0`):
     `r_s G M = 2 G M`, `areaBH G M = 4 π r_s² = 16 π G² M²`, `tempH G M = 1 / (8 π G M)`,
     `entropyBH G M = areaBH G M / (4 G) = 4 π G M²` (bridged at `G = 1` directly to Mod 39
     `kerrRadiusPlus M 0` and `kerrTempH M 0`);
   - Proves via explicit `HasDerivAt`:
     1. Exact First Law `HasDerivAt (entropyBH G) (8 π G M) M` with `tempH G M * (8 π G M) = 1`;
     2. Exact Smarr relation `2 * tempH G M * entropyBH G M = M`;
     3. Exact negative heat capacity `HasDerivAt (tempH G) (-(1 / (8 π G M²))) M` (`< 0`) and
        `heatCapBH G M = (-(1 / (8 π G M²)))⁻¹ = -8 π G M² < 0`;
   - Exact 4D simplicial horizon triangle area `triArea a = (√3 / 4) a²`, total simplicial area
     `simplicialHorizonArea N_tri a = N_tri * triArea a`, and discrete entropy per triangle
     `entropyPerTri G a = triArea a / (4 G)`, explicitly distinguishing BOTH Planck-mass
     conventions and proving they yield the IDENTICAL physical entropy per equilateral triangle
     when chained into Module 49 `route_dprime_unified_cutoff_elimination`:
     - **Unreduced convention** (`M_Pl_sq = 1 / G` + `M_Pl_sq a² = (4 / π) c_R N_5`, matching Mod 43
       & Mod 49 `.2`): `entropyPerTri G a = (√3 / 16) (M_Pl_sq a²) = (√3 c_R) / (8 c_F α_U) > 0`;
     - **Reduced convention** (`M_Pl_red_sq = 1 / (8 π G)` + `M_Pl_red_sq a² = (1 / (2 π²)) c_R N_5`,
       chaining into Mod 49 `.1`): `entropyPerTri G a = (√3 π / 2) (M_Pl_red_sq a²) =
       (√3 c_R) / (8 c_F α_U) > 0`;
     - **Direct Part 2 ↔ Part 3 Sakharov bridge:** under `1 / (16 π G_ind) = N_5 c_R / (4 π² a²)`
       and `c_EE = N_5 c_R / (π a²)`, proves `triArea a * c_EE = entropyPerTri G_ind a` and
       `simplicialHorizonArea N_tri a * c_EE = simplicialHorizonArea N_tri a / (4 G_ind)`.
   - **HARD BOUNDARY:** Certifies classical 4D Schwarzschild thermodynamic calculus and discrete
     equilateral simplicial triangle area / Route D′ algebraic substitution only; does NOT derive
     quantum microstate counting, greybody Hawking spectra, or dynamical horizon area quantization
     from a microscopic quantum gravity Hamiltonian.

4. **Part 4 — Zero-Knob `Coherence Capital` & `Spine.clr` Horizon Entropy Theorem
   (`root := .rooted` via `Foundation.Rung0.Spine.clr`, `Foundation.Rung0.capital`, Mod 47 & Mod 48):**
   - Coherence-Lattice black-hole entropy `entropyBH_CL K A = 2 π F_Bessel K * A` (corresponding to
     `M_Pl_red²(K) = 1 / (8 π G_eff(K)) = F_Bessel K`, so `A / (4 G_eff(K)) = 2 π F_Bessel(K) A`);
   - `coherence_capital_horizon_entropy_and_ascent_law` proves:
     1. Exact single-bond Capital identity:
        `entropyBH_CL K A = 2 π * Foundation.Rung0.capital (Foundation.Bessel.R0 K) K * A`;
     2. Melted-vacuum zero capacity: `entropyBH_CL 0 A = 0`;
     3. Coherence-ascent strict monotonicity (second-law direction) for all `A > 0` and
        `0 < K₁ < K₂`: `0 < entropyBH_CL K₁ A < entropyBH_CL K₂ A`, exact derivative
        `HasDerivAt (fun x => entropyBH_CL x A) (2 π A (K (1 - R₀(K)²))) K`, and
        `0 < deriv (fun x => entropyBH_CL x A) K₁`;
     4. Subcritical (`0 < r ≤ 4`) vs. supercritical (`4 < r`) `Spine.clr` horizon phase dichotomy:
        subcritical forces `∀ K > 0, clr η (1/r) 0 K < 0` with unique melted equilibrium `K = 0`
        (`entropyBH_CL 0 A = 0`); supercritical guarantees `∃ K* ∈ (0, r/2)` solving
        `clr η (1/r) 0 K* = 0` with `entropyBH_CL K* A = 4 π (K*)² A / r > 0` and
        `0 < deriv (fun x => entropyBH_CL x A) K*`;
     5. Conformal fine-structure protection during horizon breathing via Mod 47
        `guardrail3_conformal_coherence_breathing_and_radion_obstruction`: at
        `Λ(K) = √(F_Bessel K / c_R)`, determinant-derived `α_eff(K)` satisfies
        `HasDerivAt (fun x => Real.log (α_eff x)) 0 K` identically while
        `entropyBH_CL K A = 2 π (c_R Λ(K)²) A` breathes strictly monotonically.
   - **HARD BOUNDARY:** Certifies static single-coupling Coherence-Capital / `Spine.clr` monotonic
     horizon-entropy scaling and finite-matrix conformal `α_eff` protection only; does NOT prove
     dynamical black-hole evaporation, a unitary Page curve, or microscopic horizon information
     recovery.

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
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.FourDimPachnerInvariantsAndCapitalAntiCollapse
import Foundation.Rung2_Matter_3D.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra

namespace Foundation.Rung2.BlackHoleEntropySakharovAreaLawAndHorizonCoherence

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson (kerrRadiusPlus kerrTempH)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (F_Bessel F_Bessel_eq_capital guardrail3_conformal_coherence_breathing_and_radion_obstruction)
open Foundation.Rung2.FourDimPachnerInvariantsAndCapitalAntiCollapse
  (clr_subcritical_melted_unique)
open Foundation.Rung2.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra
  (route_dprime_unified_cutoff_elimination)

noncomputable section

/-! ## Part 1 — Exact Free-Fermion Peschel Entanglement Entropy, Strict Concavity, Rényi-2 Lower
Bound & Boundary-Cut Area Law -/

section PeschelEntanglementAndAreaLaw

/-- Binary free-fermion von Neumann mode entropy
`h(ν) = -(ν log ν + (1 - ν) log (1 - ν))` (with Mathlib's `Real.log 0 = 0`, giving
`binaryEntropy 0 = 0` and `binaryEntropy 1 = 0`). -/
def binaryEntropy (ν : ℝ) : ℝ :=
  -(ν * Real.log ν + (1 - ν) * Real.log (1 - ν))

/-- Binary Rényi-2 mode entropy `h₂(ν) = -log(ν² + (1 - ν)²)`. -/
def renyi2Entropy (ν : ℝ) : ℝ :=
  -Real.log (ν ^ 2 + (1 - ν) ^ 2)

/-- Free-fermion Peschel entanglement entropy summed over `k` correlation-matrix eigenvalues
`ν : Fin k → ℝ`. -/
def peschelEE {k : ℕ} (ν : Fin k → ℝ) : ℝ :=
  ∑ i : Fin k, binaryEntropy (ν i)

/-- Particle-hole symmetry `binaryEntropy (1 - ν) = binaryEntropy ν`. -/
theorem binaryEntropy_symm (ν : ℝ) : binaryEntropy (1 - ν) = binaryEntropy ν := by
  unfold binaryEntropy
  have h : (1 : ℝ) - (1 - ν) = ν := by ring
  rw [h]
  ring

/-- Endpoint vanishing `binaryEntropy 0 = 0 ∧ binaryEntropy 1 = 0`. -/
theorem binaryEntropy_zero_one : binaryEntropy 0 = 0 ∧ binaryEntropy 1 = 0 := by
  simp [binaryEntropy]

/-- Strict interior positivity `0 < binaryEntropy ν` for `ν ∈ (0, 1)`. -/
theorem binaryEntropy_pos {ν : ℝ} (h0 : 0 < ν) (h1 : ν < 1) : 0 < binaryEntropy ν := by
  unfold binaryEntropy
  have hlog1 : Real.log ν < 0 := Real.log_neg h0 h1
  have hlog2 : Real.log (1 - ν) < 0 := Real.log_neg (by linarith) (by linarith)
  have ht1 : ν * Real.log ν < 0 := mul_neg_of_pos_of_neg h0 hlog1
  have ht2 : (1 - ν) * Real.log (1 - ν) < 0 := mul_neg_of_pos_of_neg (by linarith) hlog2
  linarith

/-- Nonnegativity of `binaryEntropy` on `[0, 1]`. -/
theorem binaryEntropy_nonneg {ν : ℝ} (hν : ν ∈ Set.Icc (0 : ℝ) 1) : 0 ≤ binaryEntropy ν := by
  rcases eq_or_lt_of_le hν.1 with rfl | h0
  · simp [binaryEntropy]
  · rcases eq_or_lt_of_le hν.2 with rfl | h1
    · simp [binaryEntropy]
    · exact (binaryEntropy_pos h0 h1).le

/-- Exact first derivative `HasDerivAt binaryEntropy (Real.log ((1 - ν) / ν)) ν` on `(0, 1)`. -/
theorem binaryEntropy_hasDerivAt {ν : ℝ} (h0 : 0 < ν) (h1 : ν < 1) :
    HasDerivAt binaryEntropy (Real.log ((1 - ν) / ν)) ν := by
  have h1sub : 0 < 1 - ν := by linarith
  have hd1 : HasDerivAt (fun x : ℝ => x * Real.log x) (1 * Real.log ν + ν * ν⁻¹) ν :=
    (hasDerivAt_id ν).mul (Real.hasDerivAt_log h0.ne')
  have hd_sub : HasDerivAt (fun x : ℝ => (1 : ℝ) - x) (-1) ν :=
    (hasDerivAt_id ν).const_sub (1 : ℝ)
  have hd_log2 : HasDerivAt (fun x : ℝ => Real.log (1 - x)) ((1 - ν)⁻¹ * (-1)) ν :=
    (Real.hasDerivAt_log h1sub.ne').comp ν hd_sub
  have hd2 : HasDerivAt (fun x : ℝ => (1 - x) * Real.log (1 - x))
      ((-1) * Real.log (1 - ν) + (1 - ν) * ((1 - ν)⁻¹ * (-1))) ν :=
    hd_sub.mul hd_log2
  have hcomb := (hd1.add hd2).neg
  convert hcomb using 1
  rw [Real.log_div h1sub.ne' h0.ne']
  field_simp [h0.ne', h1sub.ne']
  ring

/-- Exact second derivative `HasDerivAt (deriv binaryEntropy) (-(1 / (ν * (1 - ν)))) ν` on `(0, 1)`
and strict negativity of the curvature `-(1 / (ν * (1 - ν))) < 0`. -/
theorem binaryEntropy_secondDeriv_neg {ν : ℝ} (h0 : 0 < ν) (h1 : ν < 1) :
    HasDerivAt (deriv binaryEntropy) (-(1 / (ν * (1 - ν)))) ν ∧
    -(1 / (ν * (1 - ν))) < 0 := by
  have h1sub : 0 < 1 - ν := by linarith
  have hev : deriv binaryEntropy =ᶠ[nhds ν] fun x : ℝ => Real.log ((1 - x) / x) := by
    filter_upwards [Ioo_mem_nhds h0 h1] with x hx
    exact (binaryEntropy_hasDerivAt hx.1 hx.2).deriv
  have hd_sub : HasDerivAt (fun x : ℝ => (1 : ℝ) - x) (-1) ν :=
    (hasDerivAt_id ν).const_sub (1 : ℝ)
  have hd_quot : HasDerivAt (fun x : ℝ => (1 - x) / x)
      (((-1) * ν - (1 - ν) * 1) / ν ^ 2) ν :=
    hd_sub.div (hasDerivAt_id ν) h0.ne'
  have hq_ne : (1 - ν) / ν ≠ 0 := div_ne_zero h1sub.ne' h0.ne'
  have hd_log : HasDerivAt (fun x : ℝ => Real.log ((1 - x) / x))
      ((((-1) * ν - (1 - ν) * 1) / ν ^ 2) / ((1 - ν) / ν)) ν :=
    hd_quot.log hq_ne
  have hd_val : HasDerivAt (fun x : ℝ => Real.log ((1 - x) / x))
      (-(1 / (ν * (1 - ν)))) ν := by
    convert hd_log using 1
    field_simp [h0.ne', h1sub.ne']
    ring
  refine ⟨hd_val.congr_of_eventuallyEq hev, ?_⟩
  have hpos : 0 < 1 / (ν * (1 - ν)) := by positivity
  linarith

/-- Continuity of `binaryEntropy` on `[0, 1]`. -/
theorem binaryEntropy_continuousOn : ContinuousOn binaryEntropy (Set.Icc (0 : ℝ) 1) := by
  have h1 : Continuous (fun x : ℝ => x * Real.log x) := Real.continuous_mul_log
  have h2 : Continuous (fun x : ℝ => (1 - x) * Real.log (1 - x)) :=
    Real.continuous_mul_log.comp (continuous_const.sub continuous_id)
  have hcont : Continuous binaryEntropy := by
    unfold binaryEntropy
    exact (h1.add h2).neg
  exact hcont.continuousOn

/-- Strict concavity of `binaryEntropy` on `[0, 1]`. -/
theorem binaryEntropy_strictConcaveOn : StrictConcaveOn ℝ (Set.Icc (0 : ℝ) 1) binaryEntropy := by
  refine strictConcaveOn_of_deriv2_neg (convex_Icc (0 : ℝ) 1) binaryEntropy_continuousOn ?_
  intro x hx
  rw [interior_Icc] at hx
  have h2 := binaryEntropy_secondDeriv_neg hx.1 hx.2
  change deriv (deriv binaryEntropy) x < 0
  rw [h2.1.deriv]
  exact h2.2

/-- Exact global maximum of `binaryEntropy` on `[0, 1]`: `binaryEntropy ν ≤ Real.log 2`, with
equality if and only if `ν = 1 / 2` (maximal Bell-pair entanglement). -/
theorem binaryEntropy_le_log_two_iff {ν : ℝ} (hν : ν ∈ Set.Icc (0 : ℝ) 1) :
    binaryEntropy ν ≤ Real.log 2 ∧ (binaryEntropy ν = Real.log 2 ↔ ν = 1 / 2) := by
  have hlog2_pos : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  have hhalf : binaryEntropy (1 / 2) = Real.log 2 := by
    unfold binaryEntropy
    have h1 : (1 : ℝ) - 1 / 2 = 1 / 2 := by norm_num
    rw [h1]
    have hlog_half : Real.log (1 / 2 : ℝ) = -Real.log 2 := by
      rw [one_div, Real.log_inv]
    rw [hlog_half]
    ring
  rcases eq_or_lt_of_le hν.1 with rfl | h0
  · refine ⟨by rw [binaryEntropy_zero_one.1]; exact hlog2_pos.le, ?_⟩
    constructor
    · intro h; rw [binaryEntropy_zero_one.1] at h; linarith
    · intro h; norm_num at h
  · rcases eq_or_lt_of_le hν.2 with rfl | h1
    · refine ⟨by rw [binaryEntropy_zero_one.2]; exact hlog2_pos.le, ?_⟩
      constructor
      · intro h; rw [binaryEntropy_zero_one.2] at h; linarith
      · intro h; norm_num at h
    · have h1sub : 0 < 1 - ν := by linarith
      have hdiff : binaryEntropy ν - Real.log 2 =
          ν * Real.log (1 / (2 * ν)) + (1 - ν) * Real.log (1 / (2 * (1 - ν))) := by
        unfold binaryEntropy
        rw [one_div, Real.log_inv, Real.log_mul (by norm_num) h0.ne',
            one_div, Real.log_inv, Real.log_mul (by norm_num) h1sub.ne']
        ring
      have hle1 : Real.log (1 / (2 * ν)) ≤ 1 / (2 * ν) - 1 :=
        Real.log_le_sub_one_of_pos (by positivity)
      have hle2 : Real.log (1 / (2 * (1 - ν))) ≤ 1 / (2 * (1 - ν)) - 1 :=
        Real.log_le_sub_one_of_pos (by positivity)
      have hsum_zero :
          ν * (1 / (2 * ν) - 1) + (1 - ν) * (1 / (2 * (1 - ν)) - 1) = 0 := by
        field_simp [h0.ne', h1sub.ne']
        ring
      have hle : binaryEntropy ν ≤ Real.log 2 := by
        have hm1 : ν * Real.log (1 / (2 * ν)) ≤ ν * (1 / (2 * ν) - 1) :=
          mul_le_mul_of_nonneg_left hle1 h0.le
        have hm2 : (1 - ν) * Real.log (1 / (2 * (1 - ν))) ≤
            (1 - ν) * (1 / (2 * (1 - ν)) - 1) :=
          mul_le_mul_of_nonneg_left hle2 h1sub.le
        linarith
      refine ⟨hle, ⟨?_, fun h => by rw [h, hhalf]⟩⟩
      intro heq
      by_contra hne
      have hne1 : 1 / (2 * ν) ≠ 1 := by
        intro h
        have : 2 * ν = 1 := by
          have h2ν : 2 * ν ≠ 0 := by linarith
          rw [div_eq_iff h2ν] at h
          linarith
        exact hne (by linarith)
      have hlt1 : Real.log (1 / (2 * ν)) < 1 / (2 * ν) - 1 :=
        Real.log_lt_sub_one_of_pos (by positivity) hne1
      have hm1 : ν * Real.log (1 / (2 * ν)) < ν * (1 / (2 * ν) - 1) :=
        mul_lt_mul_of_pos_left hlt1 h0
      have hm2 : (1 - ν) * Real.log (1 / (2 * (1 - ν))) ≤
          (1 - ν) * (1 / (2 * (1 - ν)) - 1) :=
        mul_le_mul_of_nonneg_left hle2 h1sub.le
      linarith

/-- Exact Rényi-2 lower bound `renyi2Entropy ν ≤ binaryEntropy ν ≤ Real.log 2` on `[0, 1]`,
with sharp equality characterization `renyi2Entropy ν = binaryEntropy ν ↔ ν = 0 ∨ ν = 1 / 2 ∨ ν = 1`. -/
theorem renyi2_le_binaryEntropy {ν : ℝ} (hν : ν ∈ Set.Icc (0 : ℝ) 1) :
    renyi2Entropy ν ≤ binaryEntropy ν ∧
    binaryEntropy ν ≤ Real.log 2 ∧
    (renyi2Entropy ν = binaryEntropy ν ↔ ν = 0 ∨ ν = 1 / 2 ∨ ν = 1) := by
  have hle_log2 := (binaryEntropy_le_log_two_iff hν).1
  have hD_pos : 0 < ν ^ 2 + (1 - ν) ^ 2 := by
    have hsq : ν ^ 2 + (1 - ν) ^ 2 = 2 * (ν - 1 / 2) ^ 2 + 1 / 2 := by ring
    nlinarith [sq_nonneg (ν - 1 / 2)]
  rcases eq_or_lt_of_le hν.1 with rfl | h0
  · refine ⟨by simp [renyi2Entropy, binaryEntropy], hle_log2, ?_⟩
    simp [renyi2Entropy, binaryEntropy]
  · rcases eq_or_lt_of_le hν.2 with rfl | h1
    · refine ⟨by simp [renyi2Entropy, binaryEntropy], hle_log2, ?_⟩
      simp [renyi2Entropy, binaryEntropy]
    · have h1sub : 0 < 1 - ν := by linarith
      set D : ℝ := ν ^ 2 + (1 - ν) ^ 2
      have hdiff : renyi2Entropy ν - binaryEntropy ν =
          ν * Real.log (ν / D) + (1 - ν) * Real.log ((1 - ν) / D) := by
        unfold renyi2Entropy binaryEntropy
        rw [Real.log_div h0.ne' hD_pos.ne', Real.log_div h1sub.ne' hD_pos.ne']
        ring
      have hle1 : Real.log (ν / D) ≤ ν / D - 1 :=
        Real.log_le_sub_one_of_pos (div_pos h0 hD_pos)
      have hle2 : Real.log ((1 - ν) / D) ≤ (1 - ν) / D - 1 :=
        Real.log_le_sub_one_of_pos (div_pos h1sub hD_pos)
      have hsum_zero : ν * (ν / D - 1) + (1 - ν) * ((1 - ν) / D - 1) = 0 := by
        have hD_def : ν ^ 2 + (1 - ν) ^ 2 = D := rfl
        field_simp [hD_pos.ne']
        linarith
      have hle : renyi2Entropy ν ≤ binaryEntropy ν := by
        have hm1 : ν * Real.log (ν / D) ≤ ν * (ν / D - 1) :=
          mul_le_mul_of_nonneg_left hle1 h0.le
        have hm2 : (1 - ν) * Real.log ((1 - ν) / D) ≤ (1 - ν) * ((1 - ν) / D - 1) :=
          mul_le_mul_of_nonneg_left hle2 h1sub.le
        linarith
      refine ⟨hle, hle_log2, ⟨?_, ?_⟩⟩
      · intro heq
        right; left
        by_contra hne
        have hne1 : ν / D ≠ 1 := by
          intro h
          rw [div_eq_iff hD_pos.ne'] at h
          have hfac : (2 * ν - 1) * (ν - 1) = 0 := by
            have : ν = ν ^ 2 + (1 - ν) ^ 2 := by simpa [D] using h
            linarith
          rcases mul_eq_zero.mp hfac with h2 | h3
          · exact hne (by linarith)
          · linarith
        have hlt1 : Real.log (ν / D) < ν / D - 1 :=
          Real.log_lt_sub_one_of_pos (div_pos h0 hD_pos) hne1
        have hm1 : ν * Real.log (ν / D) < ν * (ν / D - 1) :=
          mul_lt_mul_of_pos_left hlt1 h0
        have hm2 : (1 - ν) * Real.log ((1 - ν) / D) ≤ (1 - ν) * ((1 - ν) / D - 1) :=
          mul_le_mul_of_nonneg_left hle2 h1sub.le
        linarith
      · intro hcases
        rcases hcases with rfl | rfl | rfl
        · linarith
        · unfold renyi2Entropy binaryEntropy
          norm_num
          ring
        · linarith

/-- **Peschel Boundary-Cut Area-Law Upper Bound & Saturation Theorem:**
for any boundary-cut bond count `areaCut : ℕ` with `m : ℕ` localized boundary modes per cut bond
and any correlation-matrix eigenvalue spectrum `ν : Fin (m * areaCut) → ℝ` in `[0, 1]`:
1. `0 ≤ peschelEE ν ∧ peschelEE ν ≤ (m : ℝ) * Real.log 2 * (areaCut : ℝ)`;
2. `∑ i, renyi2Entropy (ν i) ≤ peschelEE ν`;
3. Exact Bell-pair saturation iff:
   `peschelEE ν = (m : ℝ) * Real.log 2 * (areaCut : ℝ) ↔ ∀ i, ν i = 1 / 2`;
4. Explicit extremal witnesses:
   `peschelEE (fun _ => 1 / 2) = (m : ℝ) * Real.log 2 * (areaCut : ℝ)`,
   `peschelEE (fun _ => 0) = 0`, and `peschelEE (fun _ => 1) = 0`. -/
theorem peschel_area_law_boundary_bound (m areaCut : ℕ) :
    (∀ ν : Fin (m * areaCut) → ℝ, (∀ i, ν i ∈ Set.Icc (0 : ℝ) 1) →
      0 ≤ peschelEE ν ∧
      peschelEE ν ≤ (m : ℝ) * Real.log 2 * (areaCut : ℝ) ∧
      (∑ i : Fin (m * areaCut), renyi2Entropy (ν i)) ≤ peschelEE ν ∧
      (peschelEE ν = (m : ℝ) * Real.log 2 * (areaCut : ℝ) ↔ ∀ i, ν i = 1 / 2)) ∧
    peschelEE (fun _ : Fin (m * areaCut) => (1 / 2 : ℝ)) =
      (m : ℝ) * Real.log 2 * (areaCut : ℝ) ∧
    peschelEE (fun _ : Fin (m * areaCut) => (0 : ℝ)) = 0 ∧
    peschelEE (fun _ : Fin (m * areaCut) => (1 : ℝ)) = 0 := by
  have hsum_const :
      (∑ _i : Fin (m * areaCut), Real.log 2) = (m : ℝ) * Real.log 2 * (areaCut : ℝ) := by
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Nat.cast_mul]
    ring
  have hhalf : binaryEntropy (1 / 2) = Real.log 2 :=
    (binaryEntropy_le_log_two_iff ⟨by norm_num, by norm_num⟩).2.mpr rfl
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro ν hν
    have hnn : 0 ≤ peschelEE ν :=
      Finset.sum_nonneg fun i _ => binaryEntropy_nonneg (hν i)
    have hle : peschelEE ν ≤ (m : ℝ) * Real.log 2 * (areaCut : ℝ) := by
      rw [← hsum_const]
      exact Finset.sum_le_sum fun i _ => (binaryEntropy_le_log_two_iff (hν i)).1
    have hren : (∑ i : Fin (m * areaCut), renyi2Entropy (ν i)) ≤ peschelEE ν :=
      Finset.sum_le_sum fun i _ => (renyi2_le_binaryEntropy (hν i)).1
    have hiff : peschelEE ν = (m : ℝ) * Real.log 2 * (areaCut : ℝ) ↔ ∀ i, ν i = 1 / 2 := by
      rw [← hsum_const]
      unfold peschelEE
      rw [Finset.sum_eq_sum_iff_of_le (fun i _ => (binaryEntropy_le_log_two_iff (hν i)).1)]
      constructor
      · intro h i
        exact (binaryEntropy_le_log_two_iff (hν i)).2.mp (h i (Finset.mem_univ i))
      · intro h i _
        exact (binaryEntropy_le_log_two_iff (hν i)).2.mpr (h i)
    exact ⟨hnn, hle, hren, hiff⟩
  · unfold peschelEE
    simp only [hhalf, hsum_const]
  · unfold peschelEE
    simp [binaryEntropy_zero_one.1]
  · unfold peschelEE
    simp [binaryEntropy_zero_one.2]

/-- **Part 1 Headline Theorem (Module 51, `.mathematics`):**
Unifies the exact analytic free-fermion Peschel mode entropy algebra (`binaryEntropy`,
`renyi2Entropy`), strict concavity (`StrictConcaveOn ℝ (Set.Icc 0 1) binaryEntropy` via
`d²h/dν² = -1/(ν(1-ν)) < 0`), sharp `renyi2Entropy ν ≤ binaryEntropy ν ≤ log 2` inequalities with
exact equality characterizations, and the `m * areaCut` boundary-cut area-law upper bound &
Bell-pair saturation theorem. -/
theorem peschel_entanglement_entropy_renyi2_and_boundary_area_law :
    (∀ ν : ℝ, binaryEntropy (1 - ν) = binaryEntropy ν) ∧
    (binaryEntropy 0 = 0 ∧ binaryEntropy 1 = 0) ∧
    (∀ ν : ℝ, 0 < ν → ν < 1 →
      0 < binaryEntropy ν ∧
      HasDerivAt binaryEntropy (Real.log ((1 - ν) / ν)) ν ∧
      HasDerivAt (deriv binaryEntropy) (-(1 / (ν * (1 - ν)))) ν ∧
      -(1 / (ν * (1 - ν))) < 0) ∧
    StrictConcaveOn ℝ (Set.Icc (0 : ℝ) 1) binaryEntropy ∧
    (∀ ν ∈ Set.Icc (0 : ℝ) 1,
      renyi2Entropy ν ≤ binaryEntropy ν ∧
      binaryEntropy ν ≤ Real.log 2 ∧
      (binaryEntropy ν = Real.log 2 ↔ ν = 1 / 2) ∧
      (renyi2Entropy ν = binaryEntropy ν ↔ ν = 0 ∨ ν = 1 / 2 ∨ ν = 1)) ∧
    (∀ m areaCut : ℕ,
      (∀ ν : Fin (m * areaCut) → ℝ, (∀ i, ν i ∈ Set.Icc (0 : ℝ) 1) →
        0 ≤ peschelEE ν ∧
        peschelEE ν ≤ (m : ℝ) * Real.log 2 * (areaCut : ℝ) ∧
        (∑ i : Fin (m * areaCut), renyi2Entropy (ν i)) ≤ peschelEE ν ∧
        (peschelEE ν = (m : ℝ) * Real.log 2 * (areaCut : ℝ) ↔ ∀ i, ν i = 1 / 2)) ∧
      peschelEE (fun _ : Fin (m * areaCut) => (1 / 2 : ℝ)) =
        (m : ℝ) * Real.log 2 * (areaCut : ℝ) ∧
      peschelEE (fun _ : Fin (m * areaCut) => (0 : ℝ)) = 0 ∧
      peschelEE (fun _ : Fin (m * areaCut) => (1 : ℝ)) = 0) := by
  refine ⟨binaryEntropy_symm, binaryEntropy_zero_one, ?_, binaryEntropy_strictConcaveOn, ?_,
    peschel_area_law_boundary_bound⟩
  · intro ν h0 h1
    have h2 := binaryEntropy_secondDeriv_neg h0 h1
    exact ⟨binaryEntropy_pos h0 h1, binaryEntropy_hasDerivAt h0 h1, h2.1, h2.2⟩
  · intro ν hν
    have hr := renyi2_le_binaryEntropy hν
    have hm := binaryEntropy_le_log_two_iff hν
    exact ⟨hr.1, hr.2.1, hm.2, hr.2.2⟩

end PeschelEntanglementAndAreaLaw

/-! ## Part 2 — Exact Replica-Trick Conical-Deficit Identity, Susskind–Uglum / Sakharov
`S_EE = S_BH` Cancellation & Non-Minimal Wald / Contact-Term Shift -/

section ReplicaConicalSakharovAndWald

/-- Conical Euclidean effective action on an `α`-sheeted cone with bulk volume action `W_bulk`,
horizon conical coefficient `c_hor`, and horizon area `A`:
`W_cone W_bulk c_hor A α = α * W_bulk + c_hor * (α - 1) * A`. -/
def W_cone (W_bulk c_hor A α : ℝ) : ℝ :=
  α * W_bulk + c_hor * (α - 1) * A

/-- Exact replica-trick entropy operator `S(α) = α W'(α) - W(α)` (corresponding to
`(1 - α ∂_α) ln Z(α)` for `Z(α) = exp(-W(α))`). -/
def replicaEntropy (W : ℝ → ℝ) (α : ℝ) : ℝ :=
  α * deriv W α - W α

/-- Euclidean Einstein–Hilbert effective action on a cone of deficit `δ(α) = 2π(1 - α)` where
`∫_tip R √g = 4π(1 - α) A`:
`I_EH_cone G_ind W_bulk A α = α * W_bulk - (1 / (16 π G_ind)) * (4 π (1 - α) A)`. -/
def I_EH_cone (G_ind W_bulk A α : ℝ) : ℝ :=
  α * W_bulk - (1 / (16 * Real.pi * G_ind)) * (4 * Real.pi * (1 - α) * A)

/-- Non-minimal Jordan-frame `F R` conical action with `1 / (16 π G_eff) = F / (16 π G_0)`:
`I_Wald_cone F G_0 W_bulk A α = α * W_bulk - (F / (16 π G_0)) * (4 π (1 - α) A)`. -/
def I_Wald_cone (F G_0 W_bulk A α : ℝ) : ℝ :=
  α * W_bulk - (F / (16 * Real.pi * G_0)) * (4 * Real.pi * (1 - α) * A)

/-- **Exact Replica-Trick Functional Derivative Identity:**
for ALL `W_bulk, c_hor, A, α : ℝ`, `W_cone W_bulk c_hor A` has exact derivative
`W_bulk + c_hor * A` everywhere, and `replicaEntropy (W_cone W_bulk c_hor A) α = c_hor * A`
identically (in particular at `α = 1`) — the bulk volume action `W_bulk` cancels identically. -/
theorem replica_entropy_conical_identity (W_bulk c_hor A α : ℝ) :
    HasDerivAt (W_cone W_bulk c_hor A) (W_bulk + c_hor * A) α ∧
    replicaEntropy (W_cone W_bulk c_hor A) α = c_hor * A ∧
    replicaEntropy (W_cone W_bulk c_hor A) 1 = c_hor * A := by
  have hderiv : ∀ x : ℝ, HasDerivAt (W_cone W_bulk c_hor A) (W_bulk + c_hor * A) x := by
    intro x
    have h1 : HasDerivAt (fun t : ℝ => t * W_bulk) (1 * W_bulk) x :=
      (hasDerivAt_id x).mul_const W_bulk
    have h2 : HasDerivAt (fun t : ℝ => c_hor * (t - 1) * A) (c_hor * 1 * A) x :=
      (((hasDerivAt_id x).sub_const 1).const_mul c_hor).mul_const A
    convert h1.add h2 using 1
    ring
  have hrep : ∀ x : ℝ, replicaEntropy (W_cone W_bulk c_hor A) x = c_hor * A := by
    intro x
    unfold replicaEntropy
    rw [(hderiv x).deriv]
    unfold W_cone
    ring
  exact ⟨hderiv α, hrep α, hrep 1⟩

/-- **Nonlinear `O((α - 1)²)` Conical-Remainder Cancellation Lemma:**
for ANY `W_bulk, c_hor, A, R' : ℝ` and ANY remainder function `R : ℝ → ℝ` differentiable at `α = 1`
(`HasDerivAt R R' 1`), the nonlinear conical effective action
`W_nl(α) = α * W_bulk + c_hor * (α - 1) * A + (α - 1)² * R(α)` has exact derivative
`W_bulk + c_hor * A` at `α = 1`, and `replicaEntropy W_nl 1 = c_hor * A` — BOTH the bulk volume
term `α * W_bulk` AND any differentiable `O((α - 1)²)` curvature remainder vanish identically at
`α = 1`. -/
theorem replica_entropy_conical_nonlinear_remainder
    (W_bulk c_hor A R' : ℝ) (R : ℝ → ℝ) (hR : HasDerivAt R R' 1) :
    let W_nl : ℝ → ℝ := fun α => α * W_bulk + c_hor * (α - 1) * A + (α - 1) ^ 2 * R α
    HasDerivAt W_nl (W_bulk + c_hor * A) 1 ∧
    replicaEntropy W_nl 1 = c_hor * A := by
  dsimp only
  have hlin := (replica_entropy_conical_identity W_bulk c_hor A 1).1
  have hsq : HasDerivAt (fun α : ℝ => (α - 1) ^ 2) 0 1 := by
    have h1 : HasDerivAt (fun α : ℝ => α - 1) 1 1 := (hasDerivAt_id (1 : ℝ)).sub_const 1
    convert h1.pow 2 using 1
    ring
  have hrem : HasDerivAt (fun α : ℝ => (α - 1) ^ 2 * R α) 0 1 := by
    convert hsq.mul hR using 1
    ring
  have htot : HasDerivAt
      (fun α : ℝ => α * W_bulk + c_hor * (α - 1) * A + (α - 1) ^ 2 * R α)
      (W_bulk + c_hor * A) 1 := by
    convert hlin.add hrem using 1
    ring
  refine ⟨htot, ?_⟩
  unfold replicaEntropy
  rw [htot.deriv]
  ring

/-- **Exact Sakharov / Susskind–Uglum Zero-Free-Parameter `S_EE = S_BH` Cancellation Theorem
(General Induced Gravitational Coefficient `κ_R > 0`):**
for any `G_ind > 0`, `A > 0`, `κ_R > 0`, `N_5 > 0`, `a > 0`, and any bulk action `W_bulk : ℝ`:
1. `I_EH_cone G_ind W_bulk A α = W_cone W_bulk (1 / (4 * G_ind)) A α` for all `α : ℝ`, with
   exact replica entropy `replicaEntropy (I_EH_cone G_ind W_bulk A) 1 = A / (4 * G_ind)`;
2. Under pure induced gravity (`1 / G_0 = 0`) where 1-loop minimally coupled matter induces both
   `1 / (16 π G_ind) = κ_R N_5 / a²` and the conical entanglement coefficient
   `c_EE = 4 π κ_R N_5 / a²`, proves `0 < c_EE ∧ 0 < c_EE * A`, `1 / (4 * G_ind) = c_EE`,
   `c_EE * A = A / (4 * G_ind)`, `(c_EE * A) / (A / (4 * G_ind)) = 1`, and
   `replicaEntropy (W_cone W_bulk c_EE A) 1 = replicaEntropy (I_EH_cone G_ind W_bulk A) 1`
   — `κ_R`, `N_5`, and `a` cancel identically with zero free parameters. -/
theorem sakharov_entanglement_eq_bekenstein_hawking
    {G_ind W_bulk A κ_R N_5 a : ℝ}
    (hG : 0 < G_ind) (hA : 0 < A) (hκR : 0 < κ_R) (hN5 : 0 < N_5) (ha : 0 < a) :
    (∀ α : ℝ, I_EH_cone G_ind W_bulk A α = W_cone W_bulk (1 / (4 * G_ind)) A α) ∧
    HasDerivAt (I_EH_cone G_ind W_bulk A) (W_bulk + A / (4 * G_ind)) 1 ∧
    replicaEntropy (I_EH_cone G_ind W_bulk A) 1 = A / (4 * G_ind) ∧
    (1 / (16 * Real.pi * G_ind) = κ_R * N_5 / a ^ 2 →
      let c_EE : ℝ := 4 * Real.pi * κ_R * N_5 / a ^ 2
      0 < c_EE ∧
      0 < c_EE * A ∧
      1 / (4 * G_ind) = c_EE ∧
      c_EE * A = A / (4 * G_ind) ∧
      (c_EE * A) / (A / (4 * G_ind)) = 1 ∧
      replicaEntropy (W_cone W_bulk c_EE A) 1 = replicaEntropy (I_EH_cone G_ind W_bulk A) 1) := by
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  have hGne : G_ind ≠ 0 := hG.ne'
  have heq : ∀ α : ℝ, I_EH_cone G_ind W_bulk A α = W_cone W_bulk (1 / (4 * G_ind)) A α := by
    intro α
    unfold I_EH_cone W_cone
    field_simp [hpi, hGne]
    ring
  have hfun : I_EH_cone G_ind W_bulk A = W_cone W_bulk (1 / (4 * G_ind)) A := funext heq
  have hrep_id := replica_entropy_conical_identity W_bulk (1 / (4 * G_ind)) A 1
  have hderiv : HasDerivAt (I_EH_cone G_ind W_bulk A) (W_bulk + A / (4 * G_ind)) 1 := by
    rw [hfun]
    convert hrep_id.1 using 1
    ring
  have hS_BH : replicaEntropy (I_EH_cone G_ind W_bulk A) 1 = A / (4 * G_ind) := by
    rw [hfun, hrep_id.2.2]
    ring
  refine ⟨heq, hderiv, hS_BH, ?_⟩
  intro hSak
  dsimp only
  have hcEE_pos : 0 < 4 * Real.pi * κ_R * N_5 / a ^ 2 := by
    have hpi_pos : 0 < Real.pi := Real.pi_pos
    positivity
  have hcEEA_pos : 0 < (4 * Real.pi * κ_R * N_5 / a ^ 2) * A := mul_pos hcEE_pos hA
  have h14 : 1 / (4 * G_ind) = 4 * Real.pi * κ_R * N_5 / a ^ 2 := by
    have hmul : (4 * Real.pi) * (1 / (16 * Real.pi * G_ind)) =
        (4 * Real.pi) * (κ_R * N_5 / a ^ 2) :=
      congrArg (fun x => (4 * Real.pi) * x) hSak
    have hlhs : (4 * Real.pi) * (1 / (16 * Real.pi * G_ind)) = 1 / (4 * G_ind) := by
      field_simp [hpi, hGne]
      ring
    have hrhs : (4 * Real.pi) * (κ_R * N_5 / a ^ 2) = 4 * Real.pi * κ_R * N_5 / a ^ 2 := by
      field_simp [ha.ne']
    linarith
  have hmatch : (4 * Real.pi * κ_R * N_5 / a ^ 2) * A = A / (4 * G_ind) := by
    rw [← h14]
    ring
  have hBH_pos : 0 < A / (4 * G_ind) := by positivity
  have hratio : ((4 * Real.pi * κ_R * N_5 / a ^ 2) * A) / (A / (4 * G_ind)) = 1 := by
    rw [hmatch]
    exact div_self hBH_pos.ne'
  have hrep_eq :
      replicaEntropy (W_cone W_bulk (4 * Real.pi * κ_R * N_5 / a ^ 2) A) 1 =
      replicaEntropy (I_EH_cone G_ind W_bulk A) 1 := by
    rw [(replica_entropy_conical_identity W_bulk (4 * Real.pi * κ_R * N_5 / a ^ 2) A 1).2.2,
        hS_BH, hmatch]
  exact ⟨hcEE_pos, hcEEA_pos, h14, hmatch, hratio, hrep_eq⟩

/-- **Exact `EXP-LP-036` / Mod 43 / Mod 49 Route D′ Normalization Specialization
(`κ_R = c_R / (4 π²)`):**
under `1 / (16 π G_ind) = N_5 c_R / (4 π² a²)`, the conical entanglement coefficient is
`c_EE = N_5 c_R / (π a²)`, the unreduced Planck scale satisfies
`a² / G_ind = (4 / π) c_R N_5` (matching Mod 43 `route_dprime_N5_cancellation` and Mod 49
`route_dprime_unified_cutoff_elimination.2` identically), and `S_EE = S_BH` holds with ratio `1`. -/
theorem sakharov_route_dprime_normalization
    {G_ind W_bulk A c_R N_5 a : ℝ}
    (hG : 0 < G_ind) (hA : 0 < A) (hcR : 0 < c_R) (hN5 : 0 < N_5) (ha : 0 < a)
    (hSak : 1 / (16 * Real.pi * G_ind) = N_5 * c_R / (4 * Real.pi ^ 2 * a ^ 2)) :
    let c_EE : ℝ := N_5 * c_R / (Real.pi * a ^ 2)
    0 < c_EE ∧
    0 < c_EE * A ∧
    a ^ 2 / G_ind = (4 / Real.pi) * c_R * N_5 ∧
    1 / (4 * G_ind) = c_EE ∧
    c_EE * A = A / (4 * G_ind) ∧
    (c_EE * A) / (A / (4 * G_ind)) = 1 ∧
    replicaEntropy (W_cone W_bulk c_EE A) 1 = replicaEntropy (I_EH_cone G_ind W_bulk A) 1 := by
  dsimp only
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  have hκR_pos : 0 < c_R / (4 * Real.pi ^ 2) := by positivity
  have hSak' : 1 / (16 * Real.pi * G_ind) = (c_R / (4 * Real.pi ^ 2)) * N_5 / a ^ 2 := by
    rw [hSak]
    field_simp [hpi, ha.ne']
  have hgen :=
    (sakharov_entanglement_eq_bekenstein_hawking (W_bulk := W_bulk) hG hA hκR_pos hN5 ha).2.2.2 hSak'
  have hcEE_eq : 4 * Real.pi * (c_R / (4 * Real.pi ^ 2)) * N_5 / a ^ 2 =
      N_5 * c_R / (Real.pi * a ^ 2) := by
    field_simp [hpi, ha.ne']
  rw [hcEE_eq] at hgen
  have hMPl : a ^ 2 / G_ind = (4 / Real.pi) * c_R * N_5 := by
    have hmul : (16 * Real.pi * a ^ 2) * (1 / (16 * Real.pi * G_ind)) =
        (16 * Real.pi * a ^ 2) * (N_5 * c_R / (4 * Real.pi ^ 2 * a ^ 2)) :=
      congrArg (fun x => (16 * Real.pi * a ^ 2) * x) hSak
    have hlhs : (16 * Real.pi * a ^ 2) * (1 / (16 * Real.pi * G_ind)) = a ^ 2 / G_ind := by
      field_simp [hpi, hG.ne']
    have hrhs : (16 * Real.pi * a ^ 2) * (N_5 * c_R / (4 * Real.pi ^ 2 * a ^ 2)) =
        (4 / Real.pi) * c_R * N_5 := by
      field_simp [hpi, ha.ne']
      ring
    linarith
  exact ⟨hgen.1, hgen.2.1, hMPl, hgen.2.2.1, hgen.2.2.2.1, hgen.2.2.2.2.1, hgen.2.2.2.2.2⟩

/-- **Exact Non-Minimal `F R` Wald Entropy & Kabat–Solodukhin Contact-Term Shift:**
1. For a non-minimal Jordan-frame coupling `F : ℝ` (`G_0 > 0`), the conical replica derivative of
   `I_Wald_cone F G_0 W_bulk A` equals the exact Wald entropy `F * A / (4 * G_0)`;
2. When a non-minimal scalar curvature coupling `ξ : ℝ` shifts the conical coefficient by
   `c_Wald = c_minimal - c_contact * ξ` (`c_contact > 0`, `A > 0`), exact Sakharov matching
   `c_Wald * A = c_minimal * A` holds if and only if `ξ = 0`. -/
theorem wald_entropy_and_nonminimal_contact_shift :
    (∀ F G_0 W_bulk A : ℝ, 0 < G_0 →
      (∀ α : ℝ, I_Wald_cone F G_0 W_bulk A α = W_cone W_bulk (F / (4 * G_0)) A α) ∧
      HasDerivAt (I_Wald_cone F G_0 W_bulk A) (W_bulk + F * A / (4 * G_0)) 1 ∧
      replicaEntropy (I_Wald_cone F G_0 W_bulk A) 1 = F * A / (4 * G_0)) ∧
    (∀ W_bulk c_minimal c_contact ξ A : ℝ, 0 < c_contact → 0 < A →
      let c_Wald : ℝ := c_minimal - c_contact * ξ
      replicaEntropy (W_cone W_bulk c_Wald A) 1 = c_minimal * A - c_contact * ξ * A ∧
      (c_Wald * A = c_minimal * A ↔ ξ = 0) ∧
      (replicaEntropy (W_cone W_bulk c_Wald A) 1 =
        replicaEntropy (W_cone W_bulk c_minimal A) 1 ↔ ξ = 0)) := by
  refine ⟨?_, ?_⟩
  · intro F G_0 W_bulk A hG0
    have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    have hGne : G_0 ≠ 0 := hG0.ne'
    have heq : ∀ α : ℝ, I_Wald_cone F G_0 W_bulk A α = W_cone W_bulk (F / (4 * G_0)) A α := by
      intro α
      unfold I_Wald_cone W_cone
      field_simp [hpi, hGne]
      ring
    have hfun : I_Wald_cone F G_0 W_bulk A = W_cone W_bulk (F / (4 * G_0)) A := funext heq
    have hrep := replica_entropy_conical_identity W_bulk (F / (4 * G_0)) A 1
    refine ⟨heq, ?_, ?_⟩
    · rw [hfun]
      convert hrep.1 using 1
      ring
    · rw [hfun, hrep.2.2]
      ring
  · intro W_bulk c_minimal c_contact ξ A hcc hA
    dsimp only
    have h1 := (replica_entropy_conical_identity W_bulk (c_minimal - c_contact * ξ) A 1).2.2
    have h2 := (replica_entropy_conical_identity W_bulk c_minimal A 1).2.2
    have hiff : (c_minimal - c_contact * ξ) * A = c_minimal * A ↔ ξ = 0 := by
      constructor
      · intro h
        have hzero : c_contact * ξ * A = 0 := by linarith
        have hmul : (c_contact * A) * ξ = 0 := by linarith
        exact (mul_eq_zero.mp hmul).resolve_left (mul_pos hcc hA).ne'
      · intro h; rw [h]; ring
    refine ⟨by rw [h1]; ring, hiff, ?_⟩
    rw [h1, h2]
    exact hiff

/-- **Part 2 Headline Theorem (Module 51, `.mathematics`):**
Unifies the exact replica-trick conical-deficit derivative identity (bulk `W_bulk` cancellation
plus arbitrary differentiable `O((α - 1)²)` curvature-remainder cancellation at `α = 1`), the
zero-free-parameter Sakharov / Susskind–Uglum `S_EE = S_BH` match for arbitrary `κ_R > 0` and its
exact `EXP-LP-036` / Mod 43 / Mod 49 Route D′ specialization `κ_R = c_R / (4 π²)`, and the exact
non-minimal `F R` Wald entropy and Kabat–Solodukhin `ξ = 0` contact-term shift dichotomy. -/
theorem replica_conical_sakharov_cancellation_and_wald_contact_shift :
    (∀ W_bulk c_hor A α : ℝ,
      HasDerivAt (W_cone W_bulk c_hor A) (W_bulk + c_hor * A) α ∧
      replicaEntropy (W_cone W_bulk c_hor A) α = c_hor * A ∧
      replicaEntropy (W_cone W_bulk c_hor A) 1 = c_hor * A) ∧
    (∀ (W_bulk c_hor A R' : ℝ) (R : ℝ → ℝ), HasDerivAt R R' 1 →
      let W_nl : ℝ → ℝ := fun α => α * W_bulk + c_hor * (α - 1) * A + (α - 1) ^ 2 * R α
      HasDerivAt W_nl (W_bulk + c_hor * A) 1 ∧
      replicaEntropy W_nl 1 = c_hor * A) ∧
    (∀ G_ind W_bulk A κ_R N_5 a : ℝ,
      0 < G_ind → 0 < A → 0 < κ_R → 0 < N_5 → 0 < a →
      (∀ α : ℝ, I_EH_cone G_ind W_bulk A α = W_cone W_bulk (1 / (4 * G_ind)) A α) ∧
      replicaEntropy (I_EH_cone G_ind W_bulk A) 1 = A / (4 * G_ind) ∧
      (1 / (16 * Real.pi * G_ind) = κ_R * N_5 / a ^ 2 →
        let c_EE : ℝ := 4 * Real.pi * κ_R * N_5 / a ^ 2
        0 < c_EE ∧
        0 < c_EE * A ∧
        1 / (4 * G_ind) = c_EE ∧
        c_EE * A = A / (4 * G_ind) ∧
        (c_EE * A) / (A / (4 * G_ind)) = 1 ∧
        replicaEntropy (W_cone W_bulk c_EE A) 1 = replicaEntropy (I_EH_cone G_ind W_bulk A) 1)) ∧
    (∀ G_ind W_bulk A c_R N_5 a : ℝ,
      0 < G_ind → 0 < A → 0 < c_R → 0 < N_5 → 0 < a →
      1 / (16 * Real.pi * G_ind) = N_5 * c_R / (4 * Real.pi ^ 2 * a ^ 2) →
      let c_EE : ℝ := N_5 * c_R / (Real.pi * a ^ 2)
      0 < c_EE ∧
      0 < c_EE * A ∧
      a ^ 2 / G_ind = (4 / Real.pi) * c_R * N_5 ∧
      1 / (4 * G_ind) = c_EE ∧
      c_EE * A = A / (4 * G_ind) ∧
      (c_EE * A) / (A / (4 * G_ind)) = 1 ∧
      replicaEntropy (W_cone W_bulk c_EE A) 1 = replicaEntropy (I_EH_cone G_ind W_bulk A) 1) ∧
    (∀ F G_0 W_bulk A : ℝ, 0 < G_0 →
      replicaEntropy (I_Wald_cone F G_0 W_bulk A) 1 = F * A / (4 * G_0)) ∧
    (∀ W_bulk c_minimal c_contact ξ A : ℝ, 0 < c_contact → 0 < A →
      let c_Wald : ℝ := c_minimal - c_contact * ξ
      replicaEntropy (W_cone W_bulk c_Wald A) 1 = c_minimal * A - c_contact * ξ * A ∧
      (c_Wald * A = c_minimal * A ↔ ξ = 0)) := by
  have hwald := wald_entropy_and_nonminimal_contact_shift
  refine ⟨replica_entropy_conical_identity,
    fun W_bulk c_hor A R' R hR => replica_entropy_conical_nonlinear_remainder W_bulk c_hor A R' R hR,
    ?_,
    fun G_ind W_bulk A c_R N_5 a hG hA hcR hN5 ha hSak =>
      sakharov_route_dprime_normalization (W_bulk := W_bulk) hG hA hcR hN5 ha hSak,
    fun F G_0 W_bulk A hG0 => (hwald.1 F G_0 W_bulk A hG0).2.2,
    fun W_bulk c_min c_con ξ A hcc hA =>
      ⟨(hwald.2 W_bulk c_min c_con ξ A hcc hA).1,
       (hwald.2 W_bulk c_min c_con ξ A hcc hA).2.1⟩⟩
  intro G_ind W_bulk A κ_R N_5 a hG hA hκR hN5 ha
  have hs := sakharov_entanglement_eq_bekenstein_hawking (W_bulk := W_bulk) hG hA hκR hN5 ha
  exact ⟨hs.1, hs.2.2.1, hs.2.2.2⟩

end ReplicaConicalSakharovAndWald

/-! ## Part 3 — Exact 4D Schwarzschild Thermodynamics (First Law, Smarr, Negative Heat Capacity) &
Discrete 4D Simplicial Horizon Area-Quantization Bridged to Route D′ -/

section SchwarzschildAndSimplicialRouteDPrime

/-- 4D Schwarzschild radius `r_s(G, M) = 2 G M`. -/
def r_s (G M : ℝ) : ℝ :=
  2 * G * M

/-- 4D Schwarzschild horizon area `A_BH(G, M) = 4 π r_s²`. -/
def areaBH (G M : ℝ) : ℝ :=
  4 * Real.pi * (r_s G M) ^ 2

/-- 4D Schwarzschild Hawking temperature `T_H(G, M) = 1 / (8 π G M)`. -/
def tempH (G M : ℝ) : ℝ :=
  1 / (8 * Real.pi * G * M)

/-- 4D Schwarzschild Bekenstein–Hawking entropy `S_BH(G, M) = A_BH(G, M) / (4 G)`. -/
def entropyBH (G M : ℝ) : ℝ :=
  areaBH G M / (4 * G)

/-- 4D Schwarzschild thermodynamic heat capacity `C_BH(G, M) = dM / dT_H = -8 π G M²`. -/
def heatCapBH (G M : ℝ) : ℝ :=
  -8 * Real.pi * G * M ^ 2

/-- Area of an equilateral triangle of side length `a`: `(√3 / 4) a²`. -/
def triArea (a : ℝ) : ℝ :=
  (Real.sqrt 3 / 4) * a ^ 2

/-- Total area of a discrete 4D simplicial horizon composed of `N_tri` equilateral triangles of
edge length `a`. -/
def simplicialHorizonArea (N_tri : ℕ) (a : ℝ) : ℝ :=
  (N_tri : ℝ) * triArea a

/-- Bekenstein–Hawking entropy carried by a single equilateral horizon triangle of edge length `a`:
`triArea a / (4 G)`. -/
def entropyPerTri (G a : ℝ) : ℝ :=
  triArea a / (4 * G)

/-- **Exact 4D Schwarzschild Black-Hole Thermodynamics Theorem:**
for ALL `G > 0, M > 0`:
1. Closed forms `areaBH G M = 16 π G² M²` and `entropyBH G M = 4 π G M²`, plus exact `G = 1`
   bridge to Mod 39 `kerrRadiusPlus M 0` and `kerrTempH M 0`;
2. **Exact First Law:** `HasDerivAt (entropyBH G) (8 π G M) M` AND `tempH G M * (8 π G M) = 1`;
3. **Exact Smarr Relation:** `2 * tempH G M * entropyBH G M = M`;
4. **Exact Negative Heat Capacity:** `HasDerivAt (tempH G) (-(1 / (8 π G M²))) M` with strictly
   negative derivative and exact reciprocal `(dT_H/dM)⁻¹ = heatCapBH G M = -8 π G M² < 0`. -/
theorem schwarzschild_thermodynamics_exact {G M : ℝ} (hG : 0 < G) (hM : 0 < M) :
    areaBH G M = 16 * Real.pi * G ^ 2 * M ^ 2 ∧
    entropyBH G M = 4 * Real.pi * G * M ^ 2 ∧
    (r_s 1 M = kerrRadiusPlus M 0 ∧ tempH 1 M = kerrTempH M 0) ∧
    (HasDerivAt (entropyBH G) (8 * Real.pi * G * M) M ∧
      tempH G M * (8 * Real.pi * G * M) = 1) ∧
    2 * tempH G M * entropyBH G M = M ∧
    (HasDerivAt (tempH G) (-(1 / (8 * Real.pi * G * M ^ 2))) M ∧
      -(1 / (8 * Real.pi * G * M ^ 2)) < 0 ∧
      (-(1 / (8 * Real.pi * G * M ^ 2)))⁻¹ = heatCapBH G M ∧
      heatCapBH G M < 0) := by
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  have hGne : G ≠ 0 := hG.ne'
  have hMne : M ≠ 0 := hM.ne'
  have harea : areaBH G M = 16 * Real.pi * G ^ 2 * M ^ 2 := by
    unfold areaBH r_s
    ring
  have hent_all : ∀ m : ℝ, entropyBH G m = 4 * Real.pi * G * m ^ 2 := by
    intro m
    unfold entropyBH areaBH r_s
    field_simp [hGne]
    ring
  have hmod39_r : r_s 1 M = kerrRadiusPlus M 0 := by
    unfold r_s kerrRadiusPlus
    simp
    ring
  have hmod39_T : tempH 1 M = kerrTempH M 0 := by
    unfold tempH kerrTempH kerrRadiusPlus
    simp
    field_simp [hpi, hMne]
    ring
  have hderiv_S : HasDerivAt (entropyBH G) (8 * Real.pi * G * M) M := by
    have hfun : entropyBH G = fun m : ℝ => (4 * Real.pi * G) * m ^ 2 := funext hent_all
    rw [hfun]
    have hd := ((hasDerivAt_pow 2 M).const_mul (4 * Real.pi * G))
    convert hd using 1
    ring
  have hfirst : tempH G M * (8 * Real.pi * G * M) = 1 := by
    unfold tempH
    field_simp [hpi, hGne, hMne]
  have hsmarr : 2 * tempH G M * entropyBH G M = M := by
    rw [hent_all M]
    unfold tempH
    field_simp [hpi, hGne, hMne]
    ring
  have hderiv_T : HasDerivAt (tempH G) (-(1 / (8 * Real.pi * G * M ^ 2))) M := by
    have hfun : tempH G = fun m : ℝ => (1 / (8 * Real.pi * G)) * m⁻¹ := by
      funext m
      unfold tempH
      ring
    rw [hfun]
    have hd := (hasDerivAt_inv hMne).const_mul (1 / (8 * Real.pi * G))
    convert hd using 1
    field_simp [hpi, hGne, hMne]
  have hT'_neg : -(1 / (8 * Real.pi * G * M ^ 2)) < 0 := by
    have hpos : 0 < 1 / (8 * Real.pi * G * M ^ 2) := by positivity
    linarith
  have hcap_eq : (-(1 / (8 * Real.pi * G * M ^ 2)))⁻¹ = heatCapBH G M := by
    unfold heatCapBH
    field_simp [hpi, hGne, hMne]
  have hcap_neg : heatCapBH G M < 0 := by
    unfold heatCapBH
    have hpos : 0 < 8 * Real.pi * G * M ^ 2 := by positivity
    linarith
  exact ⟨harea, hent_all M, ⟨hmod39_r, hmod39_T⟩, ⟨hderiv_S, hfirst⟩, hsmarr,
    ⟨hderiv_T, hT'_neg, hcap_eq, hcap_neg⟩⟩

/-- **Exact 4D Simplicial Horizon Entropy-Per-Triangle & Route D′ Cancellation Theorem
(Unreduced & Reduced Planck-Mass Conventions + Direct Part 2 Sakharov Bridge):**
1. **Unreduced Planck-Mass Convention (`M_Pl_sq = 1 / G`, matching Mod 43 & Mod 49 `.2`):**
   - `entropyPerTri G a = (√3 / 16) * (M_Pl_sq * a²) > 0` and
     `simplicialHorizonArea N_tri a / (4 G) = N_tri * entropyPerTri G a`;
   - Chaining directly into Mod 49 `route_dprime_unified_cutoff_elimination.2` from
     `1 / α_U = (2 / π) c_F N_5` and `M_Pl_sq * a² = (4 / π) c_R N_5` yields
     `M_Pl_sq * a² * α_U = 2 * (c_R / c_F)` and
     **`entropyPerTri G a = (√3 * c_R) / (8 * c_F * α_U) > 0`** (independent of `N_5` and `a`);
2. **Reduced Planck-Mass Convention (`M_Pl_red_sq = 1 / (8 π G)`, chaining into Mod 49 `.1`):**
   - `entropyPerTri G a = (√3 π / 2) * (M_Pl_red_sq * a²) > 0`;
   - Chaining directly into Mod 49 `route_dprime_unified_cutoff_elimination.1` from
     `1 / α_U = (2 / π) * N_5 * c_F` and `M_Pl_red_sq * a² = (1 / (2 π²)) * N_5 * c_R` yields
     `1 / (M_Pl_red_sq * a²) = 4 π * (c_F / c_R) * α_U` and the **IDENTICAL** physical value
     **`entropyPerTri G a = (√3 * c_R) / (8 * c_F * α_U) > 0`**;
3. **Direct Part 2 ↔ Part 3 Sakharov Triangle Bridge:**
   under Part 2's Route D′ normalization `1 / (16 π G_ind) = N_5 c_R / (4 π² a²)` and
   `c_EE = N_5 c_R / (π a²)`, proves `triArea a * c_EE = entropyPerTri G_ind a` and
   `simplicialHorizonArea N_tri a * c_EE = simplicialHorizonArea N_tri a / (4 * G_ind)`. -/
theorem simplicial_horizon_entropy_per_triangle_route_dprime :
    -- (1) Unreduced Planck mass convention M_Pl_sq = 1 / G (Mod 43 & Mod 49 .2)
    ((∀ (G a M_Pl_sq : ℝ) (N_tri : ℕ), 0 < G → 0 < a → M_Pl_sq = 1 / G →
        entropyPerTri G a = (Real.sqrt 3 / 16) * (M_Pl_sq * a ^ 2) ∧
        simplicialHorizonArea N_tri a / (4 * G) = (N_tri : ℝ) * entropyPerTri G a ∧
        0 < entropyPerTri G a) ∧
     (∀ N_5 c_F c_R G a M_Pl_sq α_U : ℝ,
        0 < N_5 → 0 < c_F → 0 < c_R → 0 < G → 0 < a →
        M_Pl_sq = 1 / G →
        1 / α_U = (2 / Real.pi) * c_F * N_5 →
        M_Pl_sq * a ^ 2 = (4 / Real.pi) * c_R * N_5 →
        0 < α_U ∧
        M_Pl_sq * a ^ 2 * α_U = 2 * (c_R / c_F) ∧
        entropyPerTri G a = (Real.sqrt 3 * c_R) / (8 * c_F * α_U) ∧
        0 < entropyPerTri G a)) ∧
    -- (2) Reduced Planck mass convention M_Pl_red_sq = 1 / (8 π G) (Mod 49 .1)
    ((∀ (G a M_Pl_red_sq : ℝ) (N_tri : ℕ), 0 < G → 0 < a →
        M_Pl_red_sq = 1 / (8 * Real.pi * G) →
        entropyPerTri G a = (Real.sqrt 3 * Real.pi / 2) * (M_Pl_red_sq * a ^ 2) ∧
        simplicialHorizonArea N_tri a / (4 * G) = (N_tri : ℝ) * entropyPerTri G a ∧
        0 < entropyPerTri G a) ∧
     (∀ N_5 c_F c_R G a M_Pl_red_sq α_U : ℝ,
        0 < N_5 → 0 < c_F → 0 < c_R → 0 < G → 0 < a →
        M_Pl_red_sq = 1 / (8 * Real.pi * G) →
        1 / α_U = (2 / Real.pi) * N_5 * c_F →
        M_Pl_red_sq * a ^ 2 = (1 / (2 * Real.pi ^ 2)) * N_5 * c_R →
        0 < α_U ∧
        1 / (M_Pl_red_sq * a ^ 2) = 4 * Real.pi * (c_F / c_R) * α_U ∧
        entropyPerTri G a = (Real.sqrt 3 * c_R) / (8 * c_F * α_U) ∧
        0 < entropyPerTri G a)) ∧
    -- (3) Direct Part 2 ↔ Part 3 Sakharov triangle bridge
    (∀ (N_5 c_R G_ind a : ℝ) (N_tri : ℕ),
      0 < N_5 → 0 < c_R → 0 < G_ind → 0 < a →
      1 / (16 * Real.pi * G_ind) = N_5 * c_R / (4 * Real.pi ^ 2 * a ^ 2) →
      let c_EE : ℝ := N_5 * c_R / (Real.pi * a ^ 2)
      triArea a * c_EE = entropyPerTri G_ind a ∧
      simplicialHorizonArea N_tri a * c_EE = simplicialHorizonArea N_tri a / (4 * G_ind)) := by
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  have hunred_geom : ∀ (G a M_Pl_sq : ℝ) (N_tri : ℕ), 0 < G → 0 < a → M_Pl_sq = 1 / G →
      entropyPerTri G a = (Real.sqrt 3 / 16) * (M_Pl_sq * a ^ 2) ∧
      simplicialHorizonArea N_tri a / (4 * G) = (N_tri : ℝ) * entropyPerTri G a ∧
      0 < entropyPerTri G a := by
    intro G a M_Pl_sq N_tri hG ha hMPl
    have htri : entropyPerTri G a = (Real.sqrt 3 / 16) * (M_Pl_sq * a ^ 2) := by
      rw [hMPl]
      unfold entropyPerTri triArea
      field_simp [hG.ne']
      ring
    have htot : simplicialHorizonArea N_tri a / (4 * G) = (N_tri : ℝ) * entropyPerTri G a := by
      unfold simplicialHorizonArea entropyPerTri
      ring
    have hpos : 0 < entropyPerTri G a := by
      unfold entropyPerTri triArea
      positivity
    exact ⟨htri, htot, hpos⟩
  have hred_geom : ∀ (G a M_Pl_red_sq : ℝ) (N_tri : ℕ), 0 < G → 0 < a →
      M_Pl_red_sq = 1 / (8 * Real.pi * G) →
      entropyPerTri G a = (Real.sqrt 3 * Real.pi / 2) * (M_Pl_red_sq * a ^ 2) ∧
      simplicialHorizonArea N_tri a / (4 * G) = (N_tri : ℝ) * entropyPerTri G a ∧
      0 < entropyPerTri G a := by
    intro G a M_Pl_red_sq N_tri hG ha hMPl
    have htri : entropyPerTri G a = (Real.sqrt 3 * Real.pi / 2) * (M_Pl_red_sq * a ^ 2) := by
      rw [hMPl]
      unfold entropyPerTri triArea
      field_simp [hpi, hG.ne']
      ring
    have htot : simplicialHorizonArea N_tri a / (4 * G) = (N_tri : ℝ) * entropyPerTri G a := by
      unfold simplicialHorizonArea entropyPerTri
      ring
    have hpos : 0 < entropyPerTri G a := by
      unfold entropyPerTri triArea
      positivity
    exact ⟨htri, htot, hpos⟩
  refine ⟨⟨hunred_geom, ?_⟩, ⟨hred_geom, ?_⟩, ?_⟩
  · intro N_5 c_F c_R G a M_Pl_sq α_U hN5 hcF hcR hG ha hMPl hαU hMa
    have hMPl_pos : 0 < M_Pl_sq := by rw [hMPl]; positivity
    have ha2_pos : 0 < a ^ 2 := sq_pos_of_pos ha
    have hαU_pos : 0 < α_U := by
      have hinv_pos : 0 < 1 / α_U := by rw [hαU]; positivity
      exact one_div_pos.mp hinv_pos
    have hrd49 :=
      route_dprime_unified_cutoff_elimination.2 hN5 hcF hcR hMPl_pos ha2_pos hαU hMa
    have hprodU : M_Pl_sq * a ^ 2 * α_U = 2 * (c_R / c_F) := hrd49.2.2.1
    have htri := (hunred_geom G a M_Pl_sq 1 hG ha hMPl).1
    have hMa_val : M_Pl_sq * a ^ 2 = (2 * c_R) / (c_F * α_U) := by
      rw [eq_div_iff (mul_pos hcF hαU_pos).ne']
      have h1' : (M_Pl_sq * a ^ 2 * α_U) * c_F = 2 * c_R := by
        rw [hprodU]
        field_simp [hcF.ne']
      linarith
    have hent : entropyPerTri G a = (Real.sqrt 3 * c_R) / (8 * c_F * α_U) := by
      rw [htri, hMa_val]
      field_simp [hcF.ne', hαU_pos.ne']
      ring
    exact ⟨hαU_pos, hprodU, hent, by rw [hent]; positivity⟩
  · intro N_5 c_F c_R G a M_Pl_red_sq α_U hN5 hcF hcR hG ha hMPl hαU hMa
    have hMPl_pos : 0 < M_Pl_red_sq := by rw [hMPl]; positivity
    have ha2_pos : 0 < a ^ 2 := sq_pos_of_pos ha
    have hkg_pos : 0 < 2 / Real.pi := by positivity
    have hkR_pos : 0 < 1 / (2 * Real.pi ^ 2) := by positivity
    have hrd49 :=
      route_dprime_unified_cutoff_elimination.1 hN5 hcF hcR hMPl_pos ha2_pos hkg_pos hkR_pos hαU hMa
    have hαU_pos : 0 < α_U := hrd49.1
    have hinv_eq : 1 / (M_Pl_red_sq * a ^ 2) = 4 * Real.pi * (c_F / c_R) * α_U := by
      have hratio_k : (2 / Real.pi) / (1 / (2 * Real.pi ^ 2)) = 4 * Real.pi := by
        field_simp [hpi]
        ring
      have hcut := hrd49.2.2.1
      rw [hratio_k] at hcut
      exact hcut
    have hMa_val : M_Pl_red_sq * a ^ 2 = c_R / (4 * Real.pi * c_F * α_U) := by
      have hden_pos : 0 < 4 * Real.pi * c_F * α_U := by positivity
      have hMa_ne : M_Pl_red_sq * a ^ 2 ≠ 0 := (mul_pos hMPl_pos ha2_pos).ne'
      have h1 : (M_Pl_red_sq * a ^ 2) * (1 / (M_Pl_red_sq * a ^ 2)) = 1 :=
        mul_one_div_cancel hMa_ne
      rw [hinv_eq] at h1
      rw [eq_div_iff hden_pos.ne']
      have h2 : (M_Pl_red_sq * a ^ 2) * (4 * Real.pi * (c_F / c_R) * α_U) * c_R = c_R := by
        rw [h1, one_mul]
      have h3 : (M_Pl_red_sq * a ^ 2) * (4 * Real.pi * (c_F / c_R) * α_U) * c_R =
          (M_Pl_red_sq * a ^ 2) * (4 * Real.pi * c_F * α_U) := by
        field_simp [hcR.ne']
      linarith
    have htri := (hred_geom G a M_Pl_red_sq 1 hG ha hMPl).1
    have hent : entropyPerTri G a = (Real.sqrt 3 * c_R) / (8 * c_F * α_U) := by
      rw [htri, hMa_val]
      field_simp [hpi, hcF.ne', hαU_pos.ne']
      ring
    exact ⟨hαU_pos, hinv_eq, hent, by rw [hent]; positivity⟩
  · intro N_5 c_R G_ind a N_tri hN5 hcR hG ha hSak
    dsimp only
    have htri_pos : 0 < triArea a := by unfold triArea; positivity
    have hpart2 := sakharov_route_dprime_normalization
      (W_bulk := 0) hG htri_pos hcR hN5 ha hSak
    have h1 : triArea a * (N_5 * c_R / (Real.pi * a ^ 2)) = entropyPerTri G_ind a := by
      unfold entropyPerTri
      linarith [hpart2.2.2.2.2.1]
    have h2 : simplicialHorizonArea N_tri a * (N_5 * c_R / (Real.pi * a ^ 2)) =
        simplicialHorizonArea N_tri a / (4 * G_ind) := by
      unfold simplicialHorizonArea
      rw [mul_assoc, h1]
      unfold entropyPerTri
      ring
    exact ⟨h1, h2⟩

/-- **Part 3 Headline Theorem (Module 51, `.mathematics`):**
Unifies exact 4D Schwarzschild black-hole thermodynamics (First Law, Smarr formula, negative
heat capacity, and Mod 39 Kerr `a_* = 0` bridge) with discrete 4D equilateral simplicial horizon
area quantization chained directly into Mod 49 Route D′ under BOTH unreduced (`M_Pl_sq = 1 / G`)
and reduced (`M_Pl_red_sq = 1 / (8 π G)`) Planck-mass conventions — yielding the identical physical
entropy per triangle `entropyPerTri G a = (√3 c_R) / (8 c_F α_U) > 0` (independent of `N_5` and
`a`) — plus the direct Part 2 Sakharov triangle bridge `triArea a * c_EE = entropyPerTri G_ind a`. -/
theorem schwarzschild_thermodynamics_and_simplicial_route_dprime_entropy :
    (∀ G M : ℝ, 0 < G → 0 < M →
      areaBH G M = 16 * Real.pi * G ^ 2 * M ^ 2 ∧
      entropyBH G M = 4 * Real.pi * G * M ^ 2 ∧
      (r_s 1 M = kerrRadiusPlus M 0 ∧ tempH 1 M = kerrTempH M 0) ∧
      (HasDerivAt (entropyBH G) (8 * Real.pi * G * M) M ∧
        tempH G M * (8 * Real.pi * G * M) = 1) ∧
      2 * tempH G M * entropyBH G M = M ∧
      (HasDerivAt (tempH G) (-(1 / (8 * Real.pi * G * M ^ 2))) M ∧
        -(1 / (8 * Real.pi * G * M ^ 2)) < 0 ∧
        (-(1 / (8 * Real.pi * G * M ^ 2)))⁻¹ = heatCapBH G M ∧
        heatCapBH G M < 0)) ∧
    -- Unreduced Planck mass convention M_Pl_sq = 1 / G (Mod 43 & Mod 49 .2)
    (∀ (G a M_Pl_sq : ℝ) (N_tri : ℕ), 0 < G → 0 < a → M_Pl_sq = 1 / G →
      entropyPerTri G a = (Real.sqrt 3 / 16) * (M_Pl_sq * a ^ 2) ∧
      simplicialHorizonArea N_tri a / (4 * G) = (N_tri : ℝ) * entropyPerTri G a) ∧
    (∀ N_5 c_F c_R G a M_Pl_sq α_U : ℝ,
      0 < N_5 → 0 < c_F → 0 < c_R → 0 < G → 0 < a →
      M_Pl_sq = 1 / G →
      1 / α_U = (2 / Real.pi) * c_F * N_5 →
      M_Pl_sq * a ^ 2 = (4 / Real.pi) * c_R * N_5 →
      M_Pl_sq * a ^ 2 * α_U = 2 * (c_R / c_F) ∧
      entropyPerTri G a = (Real.sqrt 3 * c_R) / (8 * c_F * α_U) ∧
      0 < entropyPerTri G a) ∧
    -- Reduced Planck mass convention M_Pl_red_sq = 1 / (8 π G) (Mod 49 .1)
    (∀ (G a M_Pl_red_sq : ℝ) (N_tri : ℕ), 0 < G → 0 < a →
      M_Pl_red_sq = 1 / (8 * Real.pi * G) →
      entropyPerTri G a = (Real.sqrt 3 * Real.pi / 2) * (M_Pl_red_sq * a ^ 2) ∧
      simplicialHorizonArea N_tri a / (4 * G) = (N_tri : ℝ) * entropyPerTri G a) ∧
    (∀ N_5 c_F c_R G a M_Pl_red_sq α_U : ℝ,
      0 < N_5 → 0 < c_F → 0 < c_R → 0 < G → 0 < a →
      M_Pl_red_sq = 1 / (8 * Real.pi * G) →
      1 / α_U = (2 / Real.pi) * N_5 * c_F →
      M_Pl_red_sq * a ^ 2 = (1 / (2 * Real.pi ^ 2)) * N_5 * c_R →
      1 / (M_Pl_red_sq * a ^ 2) = 4 * Real.pi * (c_F / c_R) * α_U ∧
      entropyPerTri G a = (Real.sqrt 3 * c_R) / (8 * c_F * α_U) ∧
      0 < entropyPerTri G a) ∧
    -- Direct Part 2 ↔ Part 3 Sakharov triangle bridge
    (∀ (N_5 c_R G_ind a : ℝ) (N_tri : ℕ),
      0 < N_5 → 0 < c_R → 0 < G_ind → 0 < a →
      1 / (16 * Real.pi * G_ind) = N_5 * c_R / (4 * Real.pi ^ 2 * a ^ 2) →
      let c_EE : ℝ := N_5 * c_R / (Real.pi * a ^ 2)
      triArea a * c_EE = entropyPerTri G_ind a ∧
      simplicialHorizonArea N_tri a * c_EE = simplicialHorizonArea N_tri a / (4 * G_ind)) := by
  have hsimp := simplicial_horizon_entropy_per_triangle_route_dprime
  refine ⟨fun G M hG hM => schwarzschild_thermodynamics_exact hG hM,
    fun G a M_Pl_sq N_tri hG ha hM =>
      ⟨(hsimp.1.1 G a M_Pl_sq N_tri hG ha hM).1, (hsimp.1.1 G a M_Pl_sq N_tri hG ha hM).2.1⟩,
    ?_,
    fun G a M_Pl_red_sq N_tri hG ha hM =>
      ⟨(hsimp.2.1.1 G a M_Pl_red_sq N_tri hG ha hM).1,
       (hsimp.2.1.1 G a M_Pl_red_sq N_tri hG ha hM).2.1⟩,
    ?_,
    hsimp.2.2⟩
  · intro N_5 c_F c_R G a M_Pl_sq α_U hN5 hcF hcR hG ha hM hαU hMa
    have hr := hsimp.1.2 N_5 c_F c_R G a M_Pl_sq α_U hN5 hcF hcR hG ha hM hαU hMa
    exact ⟨hr.2.1, hr.2.2.1, hr.2.2.2⟩
  · intro N_5 c_F c_R G a M_Pl_red_sq α_U hN5 hcF hcR hG ha hM hαU hMa
    have hr := hsimp.2.1.2 N_5 c_F c_R G a M_Pl_red_sq α_U hN5 hcF hcR hG ha hM hαU hMa
    exact ⟨hr.2.1, hr.2.2.1, hr.2.2.2⟩

end SchwarzschildAndSimplicialRouteDPrime

/-! ## Part 4 — Zero-Knob `Coherence Capital` & `Spine.clr` Horizon Entropy Theorem -/

section CoherenceCapitalHorizonEntropy

/-- Coherence-Lattice Bekenstein–Hawking horizon entropy
`S_BH^CL(K, A) = 2 π F_Bessel(K) A`, corresponding to reduced Planck mass squared
`M_Pl_red²(K) = 1 / (8 π G_eff(K)) = F_Bessel(K)` so `A / (4 G_eff(K)) = 2 π F_Bessel(K) A`. -/
def entropyBH_CL (K A : ℝ) : ℝ :=
  2 * Real.pi * F_Bessel K * A

/-- Exact single-bond Coherence Capital representation of `entropyBH_CL`. -/
theorem entropyBH_CL_eq_capital (K A : ℝ) :
    entropyBH_CL K A = 2 * Real.pi * capital (Foundation.Bessel.R0 K) K * A := by
  unfold entropyBH_CL
  rw [F_Bessel_eq_capital K]

/-- Melted-vacuum zero horizon entropy capacity `entropyBH_CL 0 A = 0`. -/
theorem entropyBH_CL_zero (A : ℝ) : entropyBH_CL 0 A = 0 := by
  rw [entropyBH_CL_eq_capital]
  unfold capital
  ring

/-- Exact derivative of `entropyBH_CL (·) A` with respect to coherence coupling `K`. -/
theorem entropyBH_CL_hasDerivAt (K A : ℝ) :
    HasDerivAt (fun x : ℝ => entropyBH_CL x A)
      (2 * Real.pi * A * (K * (1 - Foundation.Bessel.R0 K ^ 2))) K := by
  have hF_deriv :=
    guardrail3_conformal_coherence_breathing_and_radion_obstruction.2.2.2.2.1 K
  have hfun : (fun x : ℝ => entropyBH_CL x A) = fun x : ℝ => (2 * Real.pi * A) * F_Bessel x := by
    funext x
    unfold entropyBH_CL
    ring
  rw [hfun]
  exact hF_deriv.const_mul (2 * Real.pi * A)

/-- **Part 4 Headline Theorem (Module 51, `.rooted` via `Foundation.Rung0.Spine.clr`,
`Foundation.Rung0.capital`, Mod 47 & Mod 48):**
1. **Exact Single-Bond Capital Identity:**
   `entropyBH_CL K A = 2 π * Foundation.Rung0.capital (Foundation.Bessel.R0 K) K * A`;
2. **Melted-Vacuum Zero Capacity:** `entropyBH_CL 0 A = 0`;
3. **Coherence-Ascent Strict Monotonicity (Second-Law Direction):** for all `A > 0`,
   `StrictMonoOn (fun K => entropyBH_CL K A) (Set.Ici 0)`, and for all `0 < K₁ < K₂`,
   `0 < entropyBH_CL K₁ A < entropyBH_CL K₂ A` with `0 < deriv (fun x => entropyBH_CL x A) K₁`;
4. **Subcritical vs. Supercritical `Spine.clr` Horizon Phase Dichotomy:**
   - Subcritical (`0 < r ≤ 4, η > 0`): `∀ K > 0, clr η (1/r) 0 K < 0`, unique non-negative
     equilibrium `K = 0` with `entropyBH_CL 0 A = 0` and `capital (R0 0) 0 = 0`;
   - Supercritical (`4 < r, η > 0, A > 0`): `∃ K* ∈ (0, r/2)` solving `clr η (1/r) 0 K* = 0`
     with `entropyBH_CL K* A = 4 π (K*)² A / r > 0` and `0 < deriv (fun x => entropyBH_CL x A) K*`;
5. **Conformal Fine-Structure Protection During Horizon Breathing:** chained directly to Mod 47
   `guardrail3_conformal_coherence_breathing_and_radion_obstruction`, determinant-derived
   `α_eff(K)` satisfies `HasDerivAt (fun x => Real.log (α_eff x)) 0 K` identically while
   `entropyBH_CL K A = 2 π (c_R Λ(K)²) A` breathes strictly monotonically (`deriv > 0`). -/
theorem coherence_capital_horizon_entropy_and_ascent_law :
    (∀ K A : ℝ, entropyBH_CL K A = 2 * Real.pi * capital (Foundation.Bessel.R0 K) K * A) ∧
    (∀ A : ℝ, entropyBH_CL 0 A = 0) ∧
    (∀ A : ℝ, 0 < A →
      StrictMonoOn (fun K : ℝ => entropyBH_CL K A) (Set.Ici (0 : ℝ)) ∧
      (∀ K : ℝ, HasDerivAt (fun x : ℝ => entropyBH_CL x A)
        (2 * Real.pi * A * (K * (1 - Foundation.Bessel.R0 K ^ 2))) K) ∧
      (∀ K₁ K₂ : ℝ, 0 < K₁ → K₁ < K₂ →
        0 < entropyBH_CL K₁ A ∧
        entropyBH_CL K₁ A < entropyBH_CL K₂ A ∧
        0 < deriv (fun x : ℝ => entropyBH_CL x A) K₁)) ∧
    (∀ η r A : ℝ, 0 < η → 0 < r → r ≤ 4 →
      (∀ K : ℝ, 0 < K → clr η (1 / r) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r) 0 K = 0 ↔ K = 0)) ∧
      entropyBH_CL 0 A = 0 ∧
      capital (Foundation.Bessel.R0 0) 0 = 0) ∧
    (∀ η r A : ℝ, 0 < η → 4 < r → 0 < A →
      ∃ K_star : ℝ,
        0 < K_star ∧ K_star < r / 2 ∧
        clr η (1 / r) 0 K_star = 0 ∧
        entropyBH_CL K_star A = 4 * Real.pi * K_star ^ 2 * A / r ∧
        0 < entropyBH_CL K_star A ∧
        0 < deriv (fun x : ℝ => entropyBH_CL x A) K_star) ∧
    (∀ {ι : Type} [Fintype ι] [DecidableEq ι]
      (D_U D_1 : Matrix ι ι ℂ) (c_U c_R K A : ℝ),
      D_U.det ≠ 0 → D_1.det ≠ 0 → 0 < c_U → 0 < c_R → 0 < K → 0 < A →
      0 < Real.log ‖D_U.det‖ - Real.log ‖D_1.det‖ →
      let Λ : ℝ → ℝ := fun x => Real.sqrt (F_Bessel x / c_R);
      let ΔS : ℝ → ℝ := fun x =>
        Real.log ‖((Λ x : ℂ) • D_U).det‖ - Real.log ‖((Λ x : ℂ) • D_1).det‖;
      let α_eff : ℝ → ℝ := fun x => (c_U * ΔS x)⁻¹;
      0 < α_eff K ∧
      HasDerivAt (fun x : ℝ => Real.log (α_eff x)) 0 K ∧
      entropyBH_CL K A = 2 * Real.pi * (c_R * Λ K ^ 2) * A ∧
      0 < deriv (fun x : ℝ => entropyBH_CL x A) K) := by
  have h47 := guardrail3_conformal_coherence_breathing_and_radion_obstruction
  have hF_mono : StrictMonoOn F_Bessel (Set.Ici (0 : ℝ)) := h47.2.2.2.2.2.1
  have hF_regime := h47.2.2.2.2.2.2.1
  have hF_super := h47.2.2.2.2.2.2.2.1
  refine ⟨entropyBH_CL_eq_capital, entropyBH_CL_zero, ?_, ?_, ?_, ?_⟩
  · intro A hA
    have h2piA : 0 < 2 * Real.pi * A := by positivity
    have hmono : StrictMonoOn (fun K : ℝ => entropyBH_CL K A) (Set.Ici (0 : ℝ)) := by
      intro x hx y hy hxy
      have hFlt : F_Bessel x < F_Bessel y := hF_mono hx hy hxy
      unfold entropyBH_CL
      have hm := mul_lt_mul_of_pos_left hFlt h2piA
      linarith
    refine ⟨hmono, fun K => entropyBH_CL_hasDerivAt K A, ?_⟩
    intro K₁ K₂ hK1 hlt
    have hF1_pos : 0 < F_Bessel K₁ := (hF_regime K₁ hK1).2.2.1
    have hF1_dpos : 0 < K₁ * (1 - Foundation.Bessel.R0 K₁ ^ 2) := (hF_regime K₁ hK1).2.2.2.2.1
    have hS1_pos : 0 < entropyBH_CL K₁ A := by
      unfold entropyBH_CL
      positivity
    have hS_lt : entropyBH_CL K₁ A < entropyBH_CL K₂ A :=
      hmono hK1.le (lt_trans hK1 hlt).le hlt
    have hd_pos : 0 < deriv (fun x : ℝ => entropyBH_CL x A) K₁ := by
      rw [(entropyBH_CL_hasDerivAt K₁ A).deriv]
      exact mul_pos h2piA hF1_dpos
    exact ⟨hS1_pos, hS_lt, hd_pos⟩
  · intro η r A hη hr_pos hr_le
    have hsub := clr_subcritical_melted_unique hη hr_pos hr_le
    exact ⟨hsub.1, hsub.2.1, entropyBH_CL_zero A, hsub.2.2⟩
  · intro η r A hη hr hA
    obtain ⟨K_star, hKpos, hKlt, hclr, _, hF_eq, hF_pos, _⟩ := hF_super r η hr hη
    have hF_dpos : 0 < K_star * (1 - Foundation.Bessel.R0 K_star ^ 2) :=
      (hF_regime K_star hKpos).2.2.2.2.1
    have hS_eq : entropyBH_CL K_star A = 4 * Real.pi * K_star ^ 2 * A / r := by
      unfold entropyBH_CL
      rw [hF_eq]
      ring
    have hS_pos : 0 < entropyBH_CL K_star A := by
      unfold entropyBH_CL
      positivity
    have hd_pos : 0 < deriv (fun x : ℝ => entropyBH_CL x A) K_star := by
      rw [(entropyBH_CL_hasDerivAt K_star A).deriv]
      have h2piA : 0 < 2 * Real.pi * A := by positivity
      exact mul_pos h2piA hF_dpos
    exact ⟨K_star, hKpos, hKlt, hclr, hS_eq, hS_pos, hd_pos⟩
  · intro ι _ _ D_U D_1 c_U c_R K A hU h1 hcU hcR hK hA hΔ
    dsimp only
    have hconf := h47.1.2 D_U D_1 c_U c_R K hU h1 hcU hcR hK hΔ
    have hS_eq : entropyBH_CL K A =
        2 * Real.pi * (c_R * Real.sqrt (F_Bessel K / c_R) ^ 2) * A := by
      unfold entropyBH_CL
      rw [hconf.2.2.1]
    have hd_pos : 0 < deriv (fun x : ℝ => entropyBH_CL x A) K := by
      rw [(entropyBH_CL_hasDerivAt K A).deriv]
      have h2piA : 0 < 2 * Real.pi * A := by positivity
      exact mul_pos h2piA hconf.2.2.2.2
    exact ⟨hconf.1, hconf.2.1, hS_eq, hd_pos⟩

end CoherenceCapitalHorizonEntropy

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_peschel_entanglement_entropy_renyi2_and_boundary_area_law : NodeMeta :=
  { decl := ``peschel_entanglement_entropy_renyi2_and_boundary_area_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: binary free-fermion mode entropy binaryEntropy ν = -(ν log ν + (1 - ν) log (1 - ν)), binary Rényi-2 entropy renyi2Entropy ν = -log(ν² + (1 - ν)²), and finite-mode Peschel entanglement entropy peschelEE ν = ∑ i, binaryEntropy (ν i) over m * areaCut boundary-cut modes",
      "SCOPE: proves exact particle-hole symmetry, endpoint vanishing, strict interior positivity, exact first derivative log((1 - ν)/ν) and strictly negative second derivative -1/(ν(1-ν)) certifying StrictConcaveOn ℝ (Set.Icc 0 1) binaryEntropy, sharp global maximum binaryEntropy ν ≤ log 2 (with equality iff ν = 1/2), sharp Rényi-2 lower bound renyi2Entropy ν ≤ binaryEntropy ν ≤ log 2 (with equality iff ν ∈ {0, 1/2, 1}), and boundary-cut area-law upper bound 0 ≤ peschelEE ν ≤ m * log 2 * areaCut with summed Rényi-2 lower bound, exact Bell-pair saturation iff ∀ i, ν i = 1/2, and product-state vanishing witnesses. HARD BOUNDARY: finite-mode Peschel eigenvalue entropy algebra and boundary-mode counting area upper bound only; does NOT prove an area law for an interacting 4D Hamiltonian ground state or compute a microscopic lattice correlation matrix spectrum"
    ],
    title := "PART 1 (MOD 51) — EXACT FREE-FERMION PESCHEL ENTANGLEMENT ENTROPY, STRICT CONCAVITY, RÉNYI-2 LOWER BOUND & BOUNDARY-CUT AREA LAW: proves binaryEntropy strict concavity & unique Bell-pair max at ν = 1/2, sharp renyi2Entropy ≤ binaryEntropy ≤ log 2 with equality iff ν ∈ {0, 1/2, 1}, and peschelEE ≤ m log 2 · areaCut with exact saturation iff ∀ i, ν i = 1/2",
    paper := "Foundation/Rung2_Matter_3D/BlackHoleEntropySakharovAreaLawAndHorizonCoherence.lean (Module 51, Part 1)" }

def node_replica_conical_sakharov_cancellation_and_wald_contact_shift : NodeMeta :=
  { decl := ``replica_conical_sakharov_cancellation_and_wald_contact_shift,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: conical Euclidean effective action W_cone W_bulk c_hor A α = α W_bulk + c_hor (α - 1) A, nonlinear conical action α W_bulk + c_hor (α - 1) A + (α - 1)² R α, replica entropy operator replicaEntropy W α = α deriv W α - W α, Euclidean Einstein–Hilbert conical action I_EH_cone G_ind W_bulk A α, and Jordan-frame non-minimal action I_Wald_cone F G_0 W_bulk A α",
      "SCOPE: proves via explicit HasDerivAt that replicaEntropy (W_cone W_bulk c_hor A) 1 = c_hor * A (identical cancellation of W_bulk) and that any differentiable O((α - 1)²) remainder (α - 1)² R α also vanishes identically at α = 1, proves replicaEntropy (I_EH_cone G_ind W_bulk A) 1 = A / (4 G_ind), proves exact zero-free-parameter Sakharov / Susskind–Uglum S_EE = S_BH match (0 < c_EE, 0 < c_EE * A, c_EE * A = A / (4 G_ind), ratio = 1) for arbitrary induced gravitational coefficient κ_R > 0 under 1/(16π G_ind) = κ_R N_5 / a² and c_EE = 4π κ_R N_5 / a², specializes directly to the EXP-LP-036 / Mod 43 / Mod 49 Route D′ normalization κ_R = c_R / (4π²) (1/(16π G_ind) = N_5 c_R / (4π² a²), c_EE = N_5 c_R / (π a²), a²/G_ind = (4/π) c_R N_5), proves exact non-minimal F R Wald entropy F A / (4 G_0), and proves the sharp Kabat–Solodukhin contact-term shift dichotomy c_Wald * A = c_minimal * A ↔ ξ = 0. HARD BOUNDARY: exact 1-variable conical replica functional-derivative identities (including differentiable O((α - 1)²) remainders) and Sakharov algebraic cancellation under the minimally coupled conical heat-kernel ansatz only; does NOT evaluate an infinite-volume 4D path integral or Seeley–DeWitt UV expansion"
    ],
    title := "PART 2 (MOD 51) — EXACT REPLICA-TRICK CONICAL-DEFICIT IDENTITY (+ O((α-1)²) REMAINDER CANCELLATION), GENERAL & ROUTE D′ SAKHAROV S_EE = S_BH CANCELLATION & NON-MINIMAL WALD / CONTACT-TERM SHIFT: proves bulk-term & O((α-1)²) cancellation in replicaEntropy, exact A/(4 G_ind) replica entropy, zero-tuning κ_R / N_5 / a cancellation in S_EE / S_BH = 1 + EXP-LP-036/Mod 43/49 specialization κ_R = c_R/(4π²), exact F A / (4 G_0) Wald entropy, and c_Wald A = c_minimal A ↔ ξ = 0",
    paper := "Foundation/Rung2_Matter_3D/BlackHoleEntropySakharovAreaLawAndHorizonCoherence.lean (Module 51, Part 2)" }

def node_schwarzschild_thermodynamics_and_simplicial_route_dprime_entropy : NodeMeta :=
  { decl := ``schwarzschild_thermodynamics_and_simplicial_route_dprime_entropy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod39.{kerrRadiusPlus, kerrTempH} and Mod49.route_dprime_unified_cutoff_elimination",
      "MODEL: 4D Schwarzschild radius r_s G M = 2 G M, horizon area areaBH G M = 4 π r_s², Hawking temperature tempH G M = 1 / (8 π G M), Bekenstein–Hawking entropy entropyBH G M = areaBH G M / (4 G), heat capacity heatCapBH G M = -8 π G M², equilateral simplicial triangle area triArea a = (√3 / 4) a², and discrete entropy per triangle entropyPerTri G a = triArea a / (4 G) under both unreduced (M_Pl_sq = 1 / G) and reduced (M_Pl_red_sq = 1 / (8 π G)) Planck-mass conventions",
      "SCOPE: proves exact 4D Schwarzschild First Law (HasDerivAt (entropyBH G) (8π G M) M with tempH G M * (8π G M) = 1), exact Smarr relation 2 T_H S_BH = M, exact negative heat capacity (HasDerivAt (tempH G) (-(1/(8π G M²))) M < 0 with reciprocal -8π G M² < 0), exact G = 1 bridge to Mod 39 kerrRadiusPlus M 0 and kerrTempH M 0, and exact discrete simplicial horizon entropy per triangle chained directly into Mod 49 route_dprime_unified_cutoff_elimination under BOTH unreduced (M_Pl_sq = 1 / G, M_Pl_sq a² = (4/π) c_R N_5 via Mod 49 .2) and reduced (M_Pl_red_sq = 1 / (8π G), M_Pl_red_sq a² = (1/(2π²)) c_R N_5 via Mod 49 .1) conventions — both yielding the identical physical value entropyPerTri G a = (√3 c_R) / (8 c_F α_U) > 0 (independent of N_5 and a) — plus the direct Part 2 Sakharov triangle bridge triArea a * c_EE = entropyPerTri G_ind a. HARD BOUNDARY: classical 4D Schwarzschild thermodynamic calculus and simplicial triangle area / Route D′ algebraic substitution only; does NOT prove microscopic quantum state counting, greybody Hawking radiation, or dynamical area quantization"
    ],
    title := "PART 3 (MOD 51) — EXACT 4D SCHWARZSCHILD THERMODYNAMICS (FIRST LAW, SMARR, NEGATIVE HEAT CAPACITY) & DISCRETE 4D SIMPLICIAL HORIZON ENTROPY BRIDGED TO ROUTE D′ (UNREDUCED & REDUCED PLANCK MASS + SAKHAROV BRIDGE): proves T_H dS_BH/dM = 1, 2 T_H S_BH = M, C_BH = -8π G M² < 0, Mod 39 a_* = 0 bridge, exact entropyPerTri G a = (√3 c_R) / (8 c_F α_U) > 0 under both M_Pl_sq = 1/G and M_Pl_red_sq = 1/(8πG) via Mod 49 Route D′, and triArea a * c_EE = entropyPerTri G_ind a",
    paper := "Foundation/Rung2_Matter_3D/BlackHoleEntropySakharovAreaLawAndHorizonCoherence.lean (Module 51, Part 3)" }

def node_coherence_capital_horizon_entropy_and_ascent_law : NodeMeta :=
  { decl := ``coherence_capital_horizon_entropy_and_ascent_law,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr}, Foundation.Bessel.R0, Mod47.{F_Bessel, F_Bessel_eq_capital, guardrail3_conformal_coherence_breathing_and_radion_obstruction}, and Mod48.clr_subcritical_melted_unique",
      "MODEL: Coherence-Lattice horizon entropy entropyBH_CL K A = 2 π F_Bessel K * A = 2 π capital (R0 K) K * A (corresponding to M_Pl_red²(K) = 1 / (8 π G_eff(K)) = F_Bessel K) under Rung-0 Spine.clr coupling dynamics and Mod 47 conformal scale Λ(K) = √(F_Bessel K / c_R)",
      "SCOPE: proves exact single-bond Capital identity entropyBH_CL K A = 2 π capital (R0 K) K * A, melted-vacuum zero capacity entropyBH_CL 0 A = 0, strict coherence-ascent monotonicity StrictMonoOn (fun K => entropyBH_CL K A) (Set.Ici 0) and strictly positive derivative 2 π A K (1 - R0(K)²) > 0 for all K > 0, A > 0, subcritical (0 < r ≤ 4) vs. supercritical (4 < r) Spine.clr horizon phase dichotomy (unique melted K = 0 with zero capacity vs. ordered K* ∈ (0, r/2) with entropyBH_CL K* A = 4 π (K*)² A / r > 0 and deriv > 0), and conformal fine-structure protection ∂_K ln α_eff ≡ 0 during horizon entropy breathing via Mod 47. HARD BOUNDARY: static single-coupling Coherence-Capital / Spine.clr monotonic scaling of entropyBH_CL and finite-matrix conformal α_eff protection only; does NOT prove dynamical black-hole evaporation, a unitary Page curve, or microscopic horizon information recovery"
    ],
    title := "PART 4 (MOD 51) — ZERO-KNOB COHERENCE CAPITAL & SPINE.CLR HORIZON ENTROPY THEOREM (ROOTED): proves entropyBH_CL K A = 2π capital(R0 K, K) A, melted zero capacity at K = 0, strict coherence-ascent monotonicity & deriv > 0 on (0, ∞), subcritical vs. supercritical Spine.clr phase dichotomy, and conformal ∂_K ln α_eff ≡ 0 protection during horizon breathing",
    paper := "Foundation/Rung2_Matter_3D/BlackHoleEntropySakharovAreaLawAndHorizonCoherence.lean (Module 51, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.BlackHoleEntropySakharovAreaLawAndHorizonCoherence
