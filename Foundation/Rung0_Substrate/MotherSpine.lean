/-
Rung 0 (substrate) — THE MOTHER SPINE: one matrix-oscillator energy H_G(U) = −Σ K_ij Re Tr(U_iᴴ R_ij U_j)
unifying the twisted U(1) phase sector (including the complex Hermitian Resonant Organism), the twisted SU(2)
frame sector, and the complex Hermitian Stuart–Landau + inhibition organism body.

Reviewed by an independent Opus 5.5 adversary (PASS-WITH-REPAIRS; M3, S1, S2 and reciprocity notes folded in).

WHAT THIS MODULE STITCHES TOGETHER (zero new primitives, zero new axioms; Mathlib + existing spine):
1. D = 1 PHASE SECTOR WITH BOND TWISTS (`MotherPrimitive` ↔ `SpineGauge`):
   * `motherEnergy_u1_eq_twistedEnergy`: at d = 1 with U_i = a_i e^{iφ_i} and R_ij = e^{i A_ij},
     `MotherPrimitive.motherEnergy` IS `SpineGauge.twistedEnergy` identically (genuine amplitudes, arbitrary U(1) twist).
   * `motherEnergy_u1_zero_eq_spine`: at zero twist A = 0, it IS `Spine.energy`.
   * `motherEnergy_u1_eq_cartesianEnergy`: for EVERY complex coupling matrix C and state w : Fin n → ℂ,
     the organism's coupling energy `−½ Re(w†Cw)` (`SpineGauge.cartesianEnergy`) IS `motherEnergy` at d = 1
     with K = |C|/2 and R_ij = e^{i arg C_ij}.
   * `u1Connection_reciprocal_of_antisymm`, `u1Connection_complexTwist_reciprocal`: antisymmetric twists
     (in particular, `complexTwist C` for any Hermitian `C`) give a reciprocal `1×1` connection `R_ji = R_ijᴴ`,
     which together with `complexCoupling_herm` satisfies `MotherPrimitive.motherEnergy_bond_symm`.
2. D = 2 FRAME SECTOR WITH CURVED SU(2) CONNECTIONS (`MotherPrimitive` ↔ `SpineSU2` ↔ `NetworkComposition`):
   * `su2TwistedEnergy`: spine A_H^SU(2) lifted to carry an arbitrary SU(2) bond connection `R : Fin n → Fin n → SU2`.
   * `motherEnergy_su2_eq_su2TwistedEnergy`: at d = 2 with U_i = a_i Q_i (Q_i ∈ SU(2)), `motherEnergy` IS
     `su2TwistedEnergy` identically.
   * `su2TwistedEnergy_one_eq_su2Energy`: at R ≡ 1, it reduces to `SpineSU2.su2Energy`.
   * `su2TwistedEnergy_embed`: **TWISTED U(1) ↪ SU(2) UNIFICATION** — embedding both the U(1) oscillators
     (`embedState`) and the U(1) bond twists (`embedTwist A_ij = diag(e^{i A_ij}, e^{−i A_ij})`) into SU(2)
     gives `su2TwistedEnergy K (embedTwist A) (embedState s) = 2 * twistedEnergy K A s` (factor 2 = tr I₂).
   * `su2TwistedEnergy_ofQuat_eq_twice_quatEnergy` (energy identity only): for unit-quaternion frames `q_i` and
     unit-quaternion connections `r_ij`, `su2TwistedEnergy` equals `2 * NetworkComposition.quatEnergy` on
     `a_i • q_i` (and at unit amplitude `a ≡ 1`, `su2TwistedEnergy_unit_ofQuat_eq_twice_quatEnergy` matches
     the unit-state energy to which `NetworkComposition.network_composition_descent` applies when `K` is
     symmetric and `r` is reciprocal).
3. COMPLEX HERMITIAN LANDAU + INHIBITION BODY ON THE MOTHER SPINE (`SpineGauge` + `SpineStuartLandau` + `SpineInhibition`):
   * `complexSLBodyEnergy`: coupling energy (`cartesianEnergy` = d=1 `motherEnergy`) + real-gain Landau potential
     `Σ_k V_k(|w_k|²)` + between-module inhibition `inhEnergy`.
   * `complexSLBodyEnergy_eq_mother`: expresses `complexSLBodyEnergy` directly with `motherEnergy` at d = 1.
   * `complexSLBody_hasDerivAt_line`: for EVERY Hermitian C (complex, signed, phase-twisted), real Landau
     parameters `(μ, g, s)`, and ANY finite family of modules `mods : Fin M → Finset (Fin n)`, the directional
     (Gateaux) derivative of `complexSLBodyEnergy` along `v` is minus the Euclidean (Cartesian) inner product
     of `v` with the Landau + `C w` drift plus the module-indexed `inhEnergy` inhibition force.
     Extends `SpineStuartLandau.organism_drift_eq_slLaw` from real nonnegative `C` to complex Hermitian `C`
     and adds `SpineInhibition.inhEnergy`.

SCOPE (honest; do not round up):
- Algebraic and pointwise Cartesian (Euclidean on `ℂⁿ`) directional derivative identities at fixed couplings `C`
  and fixed connections `R`. In polar coordinates the phase metric carries `a_k²` (singular at `a_k = 0`), so
  polar and Cartesian gradient flows differ.
- Real Landau gain only (no intrinsic frequencies `i ω_k` or nonisochronicity shear `c`).
- `mods : Fin M → Finset (Fin n)` is arbitrary (no disjointness assumed; disjoint modules avoid self-inhibition).
- `dynamics.py` uses lit-only inhibition `max(A_m − θ, 0)` (where `A_m = modPower` is module power), which is
  a separate mechanism from `SpineInhibition.inhEnergy` and is not covered here; neither are clamp drives,
  thermal noise, global ODE existence/convergence, EP learning legality, or dynamical emergence of `z = 4` / `2/π`.
- `su2TwistedEnergy_ofQuat_eq_twice_quatEnergy` is an energy identity only; Riemannian Lohe descent
  (`NetworkComposition.network_composition_descent`) additionally requires unit amplitudes (`a ≡ 1`), symmetric `K`,
  and reciprocal `r_ji = star r_ij`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.NetworkComposition
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.SpineStuartLandau
import Foundation.Rung0_Substrate.SpineInhibition

namespace Foundation.Rung0.MotherSpine

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.Spine
open Foundation.Rung0.SpineGauge
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.SpineStuartLandau (landau landauGain landau_hasDerivAt)
open Foundation.Rung0.SpineInhibition (inhEnergy inhEnergy_hasDerivAt_line modPower modAlign pair_sum_symm)
open scoped Matrix Quaternion RealInnerProductSpace

variable {n M : ℕ}

/-! ## Part 1: d = 1 Mother Primitive = Twisted U(1) Spine & Complex Organism -/

/-- A U(1) oscillator as a `1×1` complex matrix `[[a e^{iφ}]]`. -/
noncomputable def u1Matrix (o : Oscillator) : Matrix (Fin 1) (Fin 1) ℂ :=
  !![toComplex o]

/-- A U(1) bond twist `A_ij ∈ S¹` as a `1×1` unitary matrix `[[e^{i A_ij}]]`. -/
noncomputable def u1Connection (A : Twist n) (i j : Fin n) : Matrix (Fin 1) (Fin 1) ℂ :=
  !![((A i j).toCircle : ℂ)]

/-- Antisymmetric U(1) twists yield a reciprocal `1×1` connection `R_ji = R_ijᴴ`. -/
theorem u1Connection_reciprocal_of_antisymm (A : Twist n) (hA : ∀ i j, A j i = -A i j) (i j : Fin n) :
    u1Connection A j i = (u1Connection A i j)ᴴ := by
  ext a b
  fin_cases a; fin_cases b
  simp only [u1Connection, Matrix.conjTranspose_apply, Matrix.of_apply, Matrix.cons_val',
    Matrix.empty_val', Matrix.cons_val_fin_one, hA i j, Real.Angle.toCircle_neg, Circle.coe_inv_eq_conj]
  rfl

/-- For every Hermitian complex coupling `C`, its U(1) connection `u1Connection (complexTwist C)` is reciprocal
(`R_ji = R_ijᴴ`). Together with `SpineGauge.complexCoupling_herm`, this gives symmetric `K` and reciprocal `R`. -/
theorem u1Connection_complexTwist_reciprocal (C : Fin n → Fin n → ℂ)
    (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j)) (i j : Fin n) :
    u1Connection (complexTwist C) j i = (u1Connection (complexTwist C) i j)ᴴ :=
  u1Connection_reciprocal_of_antisymm (complexTwist C) (complexTwist_herm C hC) i j

private theorem u1_trace_bond (A : Twist n) (s : State n) (i j : Fin n) :
    (Matrix.trace ((u1Matrix (s i))ᴴ * u1Connection A i j * u1Matrix (s j))).re
      = ((s i).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.cos (bondPhase A s i j) := by
  have htr : Matrix.trace ((u1Matrix (s i))ᴴ * u1Connection A i j * u1Matrix (s j))
      = (starRingEnd ℂ) (toComplex (s i)) * ((A i j).toCircle : ℂ) * toComplex (s j) := by
    simp [u1Matrix, u1Connection, Matrix.trace, Matrix.mul_apply, Matrix.conjTranspose_apply]
  rw [htr]
  have h1 : (starRingEnd ℂ) ((s i).phase.toCircle : ℂ) = ((-(s i).phase).toCircle : ℂ) := by
    rw [Real.Angle.toCircle_neg, Circle.coe_inv_eq_conj]
  have h3 : ((-(bondPhase A s i j)).toCircle : ℂ)
      = ((-(s i).phase).toCircle : ℂ) * ((A i j).toCircle : ℂ) * ((s j).phase.toCircle : ℂ) := by
    rw [show -bondPhase A s i j = -(s i).phase + A i j + (s j).phase by unfold bondPhase; abel]
    simp only [Real.Angle.toCircle_add, Circle.coe_mul]
  have hprod : (starRingEnd ℂ) (toComplex (s i)) * ((A i j).toCircle : ℂ) * toComplex (s j)
      = ((((s i).amp : ℝ) * ((s j).amp : ℝ) : ℝ) : ℂ) * ((-(bondPhase A s i j)).toCircle : ℂ) := by
    unfold toComplex
    rw [map_mul, Complex.conj_ofReal, h1, h3]
    push_cast
    ring
  rw [hprod, Complex.re_ofReal_mul]
  have hre : ((-(bondPhase A s i j)).toCircle : ℂ).re = Real.Angle.cos (-bondPhase A s i j) := by
    induction (-bondPhase A s i j) using Real.Angle.induction_on with
    | h x => simp [Real.Angle.toCircle_coe, Circle.coe_exp, Complex.exp_ofReal_mul_I_re, Real.Angle.cos_coe]
  rw [hre, Real.Angle.cos_neg]

/-- **MOTHER PRIMITIVE AT d = 1 IS TWISTED SPINE A_H.** For every coupling `K`, U(1) twist `A`, and oscillator
state `s`, `motherEnergy` at `d = 1` equals `SpineGauge.twistedEnergy` identically. -/
theorem motherEnergy_u1_eq_twistedEnergy (K : Coupling (Fin n)) (A : Twist n) (s : State n) :
    motherEnergy (Kr K) (u1Connection A) (fun i => u1Matrix (s i)) = twistedEnergy K A s := by
  unfold motherEnergy twistedEnergy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [u1_trace_bond]
  ring

/-- **AT ZERO TWIST, d = 1 MOTHER ENERGY IS SPINE A_H.** -/
theorem motherEnergy_u1_zero_eq_spine (K : Coupling (Fin n)) (s : State n) :
    motherEnergy (Kr K) (u1Connection (fun _ _ => 0)) (fun i => u1Matrix (s i)) = energy K s := by
  rw [motherEnergy_u1_eq_twistedEnergy, twistedEnergy_zero]

/-- **THE ORGANISM'S COMPLEX COUPLING ENERGY IS d = 1 MOTHER ENERGY.** For every complex matrix `C` and every
Cartesian state `w : Fin n → ℂ`, `−½ Re(w†Cw)` equals `motherEnergy` at `d = 1` with `K = |C|/2` and `R = e^{i arg C}`. -/
theorem motherEnergy_u1_eq_cartesianEnergy (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) :
    motherEnergy (Kr (complexCoupling C)) (u1Connection (complexTwist C)) (fun i => !![w i])
      = cartesianEnergy C w := by
  have hmat : (fun i => !![w i]) = (fun i => u1Matrix (ofComplex (w i))) := by
    funext i; unfold u1Matrix; rw [toComplex_ofComplex]
  rw [hmat, motherEnergy_u1_eq_twistedEnergy, cartesianEnergy_eq_twistedEnergy]

/-! ## Part 2: d = 2 Mother Primitive = Twisted SU(2) Frame Sector & U(1) ↪ SU(2) with Twists -/

/-- A non-abelian `SU(2)` bond connection on `n` sites. -/
abbrev SU2Connection (n : ℕ) := Fin n → Fin n → SU2

/-- An `SU(2)` oscillator scaled by its amplitude as a `2×2` complex matrix: `a_i U_i`. -/
noncomputable def su2Matrix (o : SU2Oscillator) : Matrix (Fin 2) (Fin 2) ℂ :=
  ((o.amp : ℝ) : ℂ) • o.U

/-- **TWISTED A_H^SU(2).** `E_R(s) = −Σ_{ij} K_ij a_i a_j Re Tr(U_iᴴ R_ij U_j)`. -/
noncomputable def su2TwistedEnergy (K : Coupling (Fin n)) (R : SU2Connection n) (s : SU2State n) : ℝ :=
  - ∑ i, ∑ j, Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ)
      * (Matrix.trace (((s i).U)ᴴ * (R i j : Matrix (Fin 2) (Fin 2) ℂ) * (s j).U)).re

/-- **MOTHER PRIMITIVE AT d = 2 IS TWISTED A_H^SU(2).** -/
theorem motherEnergy_su2_eq_su2TwistedEnergy (K : Coupling (Fin n)) (R : SU2Connection n) (s : SU2State n) :
    motherEnergy (Kr K) (fun i j => (R i j : Matrix (Fin 2) (Fin 2) ℂ)) (fun i => su2Matrix (s i))
      = su2TwistedEnergy K R s := by
  unfold motherEnergy su2TwistedEnergy su2Matrix
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  dsimp only
  rw [Matrix.conjTranspose_smul, RCLike.star_def, Complex.conj_ofReal, Matrix.smul_mul, Matrix.smul_mul,
    Matrix.mul_smul, Matrix.trace_smul, Matrix.trace_smul, smul_eq_mul, smul_eq_mul,
    ← mul_assoc, ← Complex.ofReal_mul, Complex.re_ofReal_mul]
  ring

/-- **REDUCTION TO UNTWISTED SU(2) SPINE.** At identity connection `R ≡ 1`, `su2TwistedEnergy` IS `SpineSU2.su2Energy`. -/
theorem su2TwistedEnergy_one_eq_su2Energy (K : Coupling (Fin n)) (s : SU2State n) :
    su2TwistedEnergy K (fun _ _ => 1) s = su2Energy K s := by
  unfold su2TwistedEnergy su2Energy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  have h1 : ((1 : SU2) : Matrix (Fin 2) (Fin 2) ℂ) = 1 := rfl
  rw [h1, Matrix.mul_one]
  have htr : (Matrix.trace (((s i).U)ᴴ * (s j).U)).re = (Matrix.trace ((s i).U * ((s j).U)ᴴ)).re := by
    have hconj : Matrix.trace ((s i).U * ((s j).U)ᴴ) = star (Matrix.trace (((s j).U) * ((s i).U)ᴴ)) := by
      rw [← Matrix.trace_conjTranspose, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
    have hcyc : Matrix.trace (((s i).U)ᴴ * (s j).U) = Matrix.trace ((s j).U * ((s i).U)ᴴ) :=
      Matrix.trace_mul_comm _ _
    rw [hconj, RCLike.star_def, Complex.conj_re, hcyc]
  rw [htr]

/-- Embed a U(1) bond twist `A_ij` into `SU(2)` as `diag(e^{i A_ij}, e^{−i A_ij})`. -/
noncomputable def embedTwist (A : Twist n) : SU2Connection n :=
  fun i j => u1Frame (A i j)

private theorem u1Quat_mul_add (α β : Real.Angle) :
    u1Quat α * u1Quat β = u1Quat (α + β) := by
  induction α using Real.Angle.induction_on with
  | h x =>
    induction β using Real.Angle.induction_on with
    | h y =>
      ext
      · simp [u1Quat, Quaternion.re_mul, Real.Angle.cos_coe, Real.Angle.sin_coe, ← Real.Angle.coe_add, Real.cos_add]
      · simp [u1Quat, Quaternion.imI_mul, Real.Angle.cos_coe, Real.Angle.sin_coe, ← Real.Angle.coe_add, Real.sin_add]
        ring
      · simp [u1Quat, Quaternion.imJ_mul]
      · simp [u1Quat, Quaternion.imK_mul]

private theorem star_u1Quat (α : Real.Angle) : star (u1Quat α) = u1Quat (-α) := by
  ext <;> simp [u1Quat, Real.Angle.cos_neg, Real.Angle.sin_neg]

/-- **TWISTED PHASE-INSIDE-FRAME UNIFICATION.** Embedding both the U(1) oscillators and the U(1) bond twists into
SU(2) gives `su2TwistedEnergy K (embedTwist A) (embedState s) = 2 * twistedEnergy K A s` (`2 = tr I₂`). -/
theorem su2TwistedEnergy_embed (K : Coupling (Fin n)) (A : Twist n) (s : State n) :
    su2TwistedEnergy K (embedTwist A) (embedState s) = 2 * twistedEnergy K A s := by
  unfold su2TwistedEnergy twistedEnergy embedState embedOsc embedTwist
  simp only [SU2Oscillator.U, u1Frame]
  rw [mul_neg, neg_inj, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  have htr : (Matrix.trace ((Quaternion.toMatrixℂ (u1Quat (s i).phase))ᴴ
      * Quaternion.toMatrixℂ (u1Quat (A i j)) * Quaternion.toMatrixℂ (u1Quat (s j).phase))).re
      = 2 * Real.Angle.cos (bondPhase A s i j) := by
    rw [Quaternion.toMatrixℂ_conjTranspose, ← map_mul, ← map_mul, star_u1Quat,
      u1Quat_mul_add, u1Quat_mul_add, Quaternion.toMatrixℂ_trace, Complex.ofReal_re]
    have hang : -(s i).phase + A i j + (s j).phase = -bondPhase A s i j := by unfold bondPhase; abel
    rw [hang]
    simp [u1Quat, Real.Angle.cos_neg]
  rw [htr]
  ring

/-- **ONE MOTHER PRIMITIVE FOR BOTH SECTORS (TWISTED).** On embedded U(1) states and twists, the `d = 2`
`motherEnergy` is exactly twice the `d = 1` `motherEnergy`. -/
theorem motherEnergy_su2_embed_eq_twice_u1 (K : Coupling (Fin n)) (A : Twist n) (s : State n) :
    motherEnergy (Kr K) (fun i j => ((embedTwist A i j : SU2) : Matrix (Fin 2) (Fin 2) ℂ))
        (fun i => su2Matrix (embedState s i))
      = 2 * motherEnergy (Kr K) (u1Connection A) (fun i => u1Matrix (s i)) := by
  rw [motherEnergy_su2_eq_su2TwistedEnergy, motherEnergy_u1_eq_twistedEnergy, su2TwistedEnergy_embed]

/-- **CURVED SU(2) QUATERNION ENERGY IDENTITY.** For unit-quaternion frames `q_i`, amplitudes `a_i`, and
unit-quaternion connections `r_ij`, `su2TwistedEnergy` equals `2 * NetworkComposition.quatEnergy` on `a_i • q_i`.
(Energy identity only; Riemannian Lohe descent via `NetworkComposition.network_composition_descent` further
requires unit amplitudes `a ≡ 1`, symmetric `K`, and reciprocal `r_ji = star r_ij`.) -/
theorem su2TwistedEnergy_ofQuat_eq_twice_quatEnergy (K : Coupling (Fin n)) (a : Fin n → NNReal)
    (r : Fin n → Fin n → ℍ) (hr : ∀ i j, Quaternion.normSq (r i j) = 1)
    (q : Fin n → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1) :
    su2TwistedEnergy K
        (fun i j => ⟨Quaternion.toMatrixℂ (r i j), Quaternion.toMatrixℂ_mem_specialUnitaryGroup (hr i j)⟩)
        (fun i => ⟨⟨Quaternion.toMatrixℂ (q i), Quaternion.toMatrixℂ_mem_specialUnitaryGroup (hq i)⟩, a i⟩)
      = 2 * quatEnergy (Kr K) r (fun i => (a i : ℝ) • q i) := by
  unfold su2TwistedEnergy quatEnergy
  simp only [SU2Oscillator.U]
  rw [mul_neg, neg_inj, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  have htr : (Matrix.trace ((Quaternion.toMatrixℂ (q i))ᴴ * Quaternion.toMatrixℂ (r i j)
      * Quaternion.toMatrixℂ (q j))).re = 2 * ⟪q i, r i j * q j⟫ := by
    rw [Quaternion.toMatrixℂ_conjTranspose, ← map_mul, ← map_mul, Quaternion.toMatrixℂ_trace,
      Complex.ofReal_re, Quaternion.inner_def, mul_assoc]
    have hre : (star (q i) * (r i j * q j)).re = (q i * star (r i j * q j)).re := by
      rw [← Quaternion.re_star (q i * star (r i j * q j)), star_mul, star_star]
      simp [Quaternion.re_mul]; ring
    rw [hre]
  rw [htr, mul_smul_comm, real_inner_smul_left, real_inner_smul_right]
  ring

/-- Unit-amplitude slice (`a ≡ 1`) of `su2TwistedEnergy_ofQuat_eq_twice_quatEnergy`, matching the unit-quaternion
domain of `NetworkComposition.network_composition_descent` (under symmetric `K` and reciprocal `r`). -/
theorem su2TwistedEnergy_unit_ofQuat_eq_twice_quatEnergy (K : Coupling (Fin n))
    (r : Fin n → Fin n → ℍ) (hr : ∀ i j, Quaternion.normSq (r i j) = 1)
    (q : Fin n → ℍ) (hq : ∀ i, Quaternion.normSq (q i) = 1) :
    su2TwistedEnergy K
        (fun i j => ⟨Quaternion.toMatrixℂ (r i j), Quaternion.toMatrixℂ_mem_specialUnitaryGroup (hr i j)⟩)
        (fun i => ⟨⟨Quaternion.toMatrixℂ (q i), Quaternion.toMatrixℂ_mem_specialUnitaryGroup (hq i)⟩, 1⟩)
      = 2 * quatEnergy (Kr K) r q := by
  simpa using su2TwistedEnergy_ofQuat_eq_twice_quatEnergy K (fun _ => 1) r hr q hq

/-! ## Part 3: Complex Hermitian Landau + Inhibition Body on the Mother Spine -/

/-- Organism body energy (gradient form): complex Hermitian coupling (`d = 1` mother energy) +
real-gain local Landau potential + between-module inhibition `A_inh`. -/
noncomputable def complexSLBodyEnergy (C : Fin n → Fin n → ℂ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (w : Fin n → ℂ) : ℝ :=
  cartesianEnergy C w + ∑ k, landau (μ k) (g k) (s k) (‖w k‖ ^ 2) + inhEnergy lam mods w

/-- **THE ORGANISM BODY ENERGY IS d = 1 MOTHER ENERGY + LANDAU + A_inh.** -/
theorem complexSLBodyEnergy_eq_mother (C : Fin n → Fin n → ℂ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (w : Fin n → ℂ) :
    complexSLBodyEnergy C μ g s lam mods w
      = motherEnergy (Kr (complexCoupling C)) (u1Connection (complexTwist C)) (fun i => !![w i])
        + ∑ k, landau (μ k) (g k) (s k) (‖w k‖ ^ 2)
        + inhEnergy lam mods w := by
  unfold complexSLBodyEnergy
  rw [motherEnergy_u1_eq_cartesianEnergy]

private theorem landau_site_hasDerivAt_line (μ g s : ℝ) (z v : ℂ) :
    HasDerivAt (fun t : ℝ => landau μ g s (‖z + (t : ℂ) * v‖ ^ 2))
      (-(landauGain μ g s (‖z‖ ^ 2) * ((starRingEnd ℂ) v * z).re)) 0 := by
  have hnorm : (fun t : ℝ => landau μ g s (‖z + (t : ℂ) * v‖ ^ 2))
      = fun t : ℝ => landau μ g s (‖z‖ ^ 2 + 2 * t * ((starRingEnd ℂ) v * z).re + t ^ 2 * ‖v‖ ^ 2) := by
    funext t
    congr 1
    rw [Complex.sq_norm, Complex.sq_norm, Complex.sq_norm]
    simp only [Complex.normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im,
      Complex.ofReal_re, Complex.ofReal_im, Complex.conj_re, Complex.conj_im]
    ring
  rw [hnorm]
  have hlin : HasDerivAt (fun t : ℝ => ‖z‖ ^ 2 + 2 * t * ((starRingEnd ℂ) v * z).re + t ^ 2 * ‖v‖ ^ 2)
      (2 * ((starRingEnd ℂ) v * z).re) 0 := by
    have h1 := ((hasDerivAt_id (0 : ℝ)).const_mul 2).mul_const (((starRingEnd ℂ) v * z).re)
    have h2 := (hasDerivAt_pow 2 (0 : ℝ)).mul_const (‖v‖ ^ 2)
    have h3 := ((hasDerivAt_const (0 : ℝ) (‖z‖ ^ 2)).fun_add h1).fun_add h2
    simpa using h3
  have hcomp := (landau_hasDerivAt μ g s (‖z‖ ^ 2 + 2 * 0 * ((starRingEnd ℂ) v * z).re + 0 ^ 2 * ‖v‖ ^ 2)).comp 0 hlin
  convert hcomp using 1
  simp only [mul_zero, zero_mul, add_zero, zero_pow two_ne_zero]
  ring

/-- **COMPLEX HERMITIAN LANDAU + INHIBITION DIRECTIONAL GRADIENT (CARTESIAN METRIC).** For EVERY Hermitian `C`
(complex phase-twisted), real Landau parameters `(μ, g, s)`, and any finite family of modules `mods`, the
directional derivative of `complexSLBodyEnergy` along `v` at `t = 0` is minus the Euclidean inner product of `v`
with the Landau + `C w` drift plus the module-indexed `inhEnergy` inhibition sum. -/
theorem complexSLBody_hasDerivAt_line (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (w v : Fin n → ℂ) :
    HasDerivAt (fun t : ℝ => complexSLBodyEnergy C μ g s lam mods (fun i => w i + (t : ℂ) * v i))
      (-(∑ k, ((starRingEnd ℂ) (v k) * (landauGain (μ k) (g k) (s k) (‖w k‖ ^ 2) • w k + ∑ j, C k j * w j)).re)
       - (∑ a : Fin M, ∑ k ∈ mods a,
           ((starRingEnd ℂ) (v k) * ((-(2 * lam * ∑ b : Fin M, if b ≠ a then modPower w (mods b) else 0)) • w k)).re))
      0 := by
  have hc := cartesianEnergy_hasDerivAt_line C hC w v
  have hl : HasDerivAt (fun t : ℝ => ∑ k, landau (μ k) (g k) (s k) (‖w k + (t : ℂ) * v k‖ ^ 2))
      (∑ k, -(landauGain (μ k) (g k) (s k) (‖w k‖ ^ 2) * ((starRingEnd ℂ) (v k) * w k).re)) 0 :=
    HasDerivAt.fun_sum (fun k _ => landau_site_hasDerivAt_line (μ k) (g k) (s k) (w k) (v k))
  have hi := inhEnergy_hasDerivAt_line lam mods w v
  have htot := (hc.fun_add hl).fun_add hi
  convert htot using 1
  have h1 : -(∑ k, (starRingEnd ℂ) (v k) * ∑ j, C k j * w j).re
      + ∑ k, -(landauGain (μ k) (g k) (s k) (‖w k‖ ^ 2) * ((starRingEnd ℂ) (v k) * w k).re)
      = -(∑ k, ((starRingEnd ℂ) (v k) * (landauGain (μ k) (g k) (s k) (‖w k‖ ^ 2) • w k + ∑ j, C k j * w j)).re) := by
    rw [Complex.re_sum, Finset.sum_neg_distrib, ← neg_add, ← Finset.sum_add_distrib]
    congr 1
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [mul_add, Complex.add_re, Complex.real_smul, mul_left_comm, Complex.re_ofReal_mul]
    ring
  have h2 : lam * ∑ a : Fin M, ∑ b : Fin M, (if a < b then
        2 * modAlign w v (mods a) * modPower w (mods b) + modPower w (mods a) * (2 * modAlign w v (mods b)) else 0)
      = -(∑ a : Fin M, ∑ k ∈ mods a,
          ((starRingEnd ℂ) (v k) * ((-(2 * lam * ∑ b : Fin M, if b ≠ a then modPower w (mods b) else 0)) • w k)).re) := by
    have hstep : ∑ a : Fin M, ∑ b : Fin M, (if a < b then
          2 * modAlign w v (mods a) * modPower w (mods b) + modPower w (mods a) * (2 * modAlign w v (mods b)) else 0)
        = 2 * ∑ a : Fin M, ∑ b : Fin M, (if a < b then
          modAlign w v (mods a) * modPower w (mods b) + modPower w (mods a) * modAlign w v (mods b) else 0) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun b _ => ?_
      split_ifs <;> ring
    rw [hstep, pair_sum_symm (fun a => modAlign w v (mods a)) (fun a => modPower w (mods a))]
    rw [← mul_assoc, Finset.mul_sum, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    unfold modAlign
    rw [← Finset.sum_neg_distrib]
    set P_other : ℝ := ∑ b : Fin M, if b ≠ a then modPower w (mods b) else 0
    have hlhs : lam * 2 * ((∑ k ∈ mods a, ((starRingEnd ℂ) (w k) * v k).re) * P_other)
        = ∑ k ∈ mods a, (lam * 2 * P_other) * ((starRingEnd ℂ) (w k) * v k).re := by
      rw [← Finset.mul_sum]; ring
    rw [hlhs]
    refine Finset.sum_congr rfl fun k _ => ?_
    have hconj : ((starRingEnd ℂ) (v k) * w k).re = ((starRingEnd ℂ) (w k) * v k).re := by
      have : (starRingEnd ℂ) ((starRingEnd ℂ) (v k) * w k) = (starRingEnd ℂ) (w k) * v k := by
        simp [mul_comm]
      rw [← Complex.conj_re, this]
    rw [Complex.real_smul, mul_left_comm, Complex.re_ofReal_mul, hconj]
    ring
  linarith

/-! ## Registered nodes -/

def node_motherEnergy_u1_eq_twistedEnergy : NodeMeta :=
  { decl := ``motherEnergy_u1_eq_twistedEnergy, rung := 0, kind := .proven, root := .rooted,
    title := "MOTHER SPINE (d = 1): MotherPrimitive.motherEnergy with U_i = a_i e^{iφ_i} and R_ij = e^{i A_ij} equals SpineGauge.twistedEnergy identically (genuine amplitudes, arbitrary U(1) bond twist)",
    paper := "MotherSpine.lean; MotherPrimitive.lean; SpineGauge.lean" }

def node_motherEnergy_u1_eq_cartesianEnergy : NodeMeta :=
  { decl := ``motherEnergy_u1_eq_cartesianEnergy, rung := 0, kind := .proven, root := .rooted,
    title := "MOTHER SPINE (complex organism): for every complex coupling matrix C, the organism's coupling energy −½ Re(w†Cw) IS MotherPrimitive.motherEnergy at d = 1 with K = |C|/2 and R_ij = e^{i arg C_ij}",
    paper := "MotherSpine.lean; SpineGauge.lean" }

def node_u1Connection_complexTwist_reciprocal : NodeMeta :=
  { decl := ``u1Connection_complexTwist_reciprocal, rung := 0, kind := .proven, root := .rooted,
    title := "MOTHER SPINE (Hermitian reciprocity): for every Hermitian complex coupling C, the induced d = 1 connection u1Connection (complexTwist C) is reciprocal (R_ji = R_ijᴴ)",
    paper := "MotherSpine.lean; SpineGauge.lean" }

def node_motherEnergy_su2_eq_su2TwistedEnergy : NodeMeta :=
  { decl := ``motherEnergy_su2_eq_su2TwistedEnergy, rung := 0, kind := .proven, root := .rooted,
    title := "MOTHER SPINE (d = 2): MotherPrimitive.motherEnergy with U_i = a_i Q_i (Q_i ∈ SU(2)) and SU(2) connection R_ij equals su2TwistedEnergy identically",
    paper := "MotherSpine.lean; MotherPrimitive.lean; SpineSU2.lean" }

def node_su2TwistedEnergy_one_eq_su2Energy : NodeMeta :=
  { decl := ``su2TwistedEnergy_one_eq_su2Energy, rung := 0, kind := .proven, root := .rooted,
    title := "MOTHER SPINE (reduction): at identity SU(2) connection R ≡ 1, su2TwistedEnergy reduces identically to SpineSU2.su2Energy",
    paper := "MotherSpine.lean; SpineSU2.lean" }

def node_su2TwistedEnergy_embed : NodeMeta :=
  { decl := ``su2TwistedEnergy_embed, rung := 0, kind := .proven, root := .rooted,
    title := "TWISTED PHASE-INSIDE-FRAME UNIFICATION: embedding U(1) oscillators and U(1) twists into SU(2) gives su2TwistedEnergy = 2 * SpineGauge.twistedEnergy (factor 2 = tr I₂)",
    paper := "MotherSpine.lean; SpineSU2.lean; SpineGauge.lean" }

def node_su2TwistedEnergy_ofQuat_eq_twice_quatEnergy : NodeMeta :=
  { decl := ``su2TwistedEnergy_ofQuat_eq_twice_quatEnergy, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: energy identity only; Riemannian Lohe descent additionally requires a ≡ 1, symmetric K, and reciprocal r"],
    title := "MOTHER SPINE (curved SU(2) energy identity): for unit-quaternion frames q_i, amplitudes a_i, and unit-quaternion connections r_ij, su2TwistedEnergy equals 2 * NetworkComposition.quatEnergy on a_i • q_i",
    paper := "MotherSpine.lean; NetworkComposition.lean" }

def node_complexSLBodyEnergy_eq_mother : NodeMeta :=
  { decl := ``complexSLBodyEnergy_eq_mother, rung := 0, kind := .proven, root := .rooted,
    title := "ORGANISM BODY ON THE MOTHER SPINE: complex Hermitian coupling + real Landau potential + between-module inhibition A_inh equals d = 1 motherEnergy + Landau + inhEnergy",
    paper := "MotherSpine.lean; SpineGauge.lean; SpineStuartLandau.lean; SpineInhibition.lean" }

def node_complexSLBody_hasDerivAt_line : NodeMeta :=
  { decl := ``complexSLBody_hasDerivAt_line, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: Euclidean (Cartesian) directional gradient on ℂⁿ; real Landau gain only (no ω or shear); gradient-form inhEnergy (not dynamics.py lit-only max(A−θ,0)); arbitrary finite module family mods; fixed Hermitian C; no noise or clamp"],
    title := "COMPLEX HERMITIAN ORGANISM GRADIENT: for every Hermitian C, real Landau parameters (μ,g,s) and finite module family mods, the Landau + C w + module-indexed inhEnergy drift is minus the Cartesian directional gradient of complexSLBodyEnergy",
    paper := "MotherSpine.lean; extends SpineStuartLandau.organism_drift_eq_slLaw" }

end Foundation.Rung0.MotherSpine
