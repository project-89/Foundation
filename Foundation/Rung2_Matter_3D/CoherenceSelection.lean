/-
Rung 2 (matter / 3D) — COHERENCE-SELECTION WALLS FOR COORDINATION FOUR.

This file does not assume tetrahedral angles.  It studies a homogeneous, single-shell bond star
through two response tensors that the local Kuramoto operators expose near synchrony.  Their
zero/isotropic values are explicit selector premises; synchrony alone does not establish them:

* zero linear current in every spatial direction (`sum δᵢ = 0`), and
* direction-independent quadratic stiffness (`sum δᵢ δᵢᵀ = (z/3) I`).

The load-bearing new fact is a parity obstruction: five equal-response unit bonds in R^3 cannot be
both balanced and isotropically stiff.  Thus, inside a separately justified integer corridor
`4 ≤ z < 6`, those response premises force `z = 4`.  At four bonds the same premises
force the tetrahedral Gram matrix, so tetrahedrality is a consequence rather than a premise.

HONEST SCOPE.  The corridor ceiling `z < 6` is an explicit premise.  The synchronized-energy facts
proved here do not derive it: `E(0)` prefers larger `z` at fixed per-bond coupling and is
`z`-degenerate at fixed total coupling.  This does not exclude a selector from nonzero-twist or
thermodynamic free energy.  The program still owes a substrate-native sustainable-resource or
locality theorem (or must carry the separately adjudicated edge-law corridor).  Unequal bond weights
are also outside this theorem and genuinely evade the five-bond obstruction.
-/
import Foundation.Rung2_Matter_3D.BravaisBound
import Foundation.Meta

open scoped RealInnerProductSpace
open Finset

namespace Foundation.Rung2.CoherenceSelection

open Foundation.Meta

abbrev E3 := EuclideanSpace ℝ (Fin 3)
abbrev E5 := EuclideanSpace ℝ (Fin 5)

/-- Substrate-facing response premises for a homogeneous single-shell star: unit bond vectors, zero local
first-order current, and a direction-independent quadratic stiffness operator.  The coefficient
`n/3` is forced by taking the trace when all `n` bonds have unit norm. -/
def IsBalancedUnitTight {n : ℕ} (δ : Fin n → E3) : Prop :=
  (∀ i, (inner ℝ (δ i) (δ i) : ℝ) = 1) ∧
  (∑ i, δ i = 0) ∧
  (∀ x, ∑ i, (inner ℝ (δ i) x : ℝ) • δ i = ((n : ℝ) / 3) • x)

/-- Net local Kuramoto current under a plane-wave spatial twist `q`.  This is the actual sine
primitive of the substrate, restricted to a homogeneous star. -/
noncomputable def planeWaveCurrent {n : ℕ} (δ : Fin n → E3) (K : ℝ) (q : E3) : ℝ :=
  K * ∑ i, Real.sin (inner ℝ q (δ i) : ℝ)

/-- Local Kuramoto/XY bond energy under a plane-wave spatial twist `q`. -/
noncomputable def planeWaveEnergy {n : ℕ} (δ : Fin n → E3) (K : ℝ) (q : E3) : ℝ :=
  -K * ∑ i, Real.cos (inner ℝ q (δ i) : ℝ)

/-- The first derivative of the actual sine current at zero twist reads the bond-vector sum.
The registered corollary proves the direction `balance → zero response`.  The converse would require
nonzero `K` and testing every direction and is not registered here. -/
theorem planeWaveCurrent_directional_hasDerivAt {n : ℕ} (δ : Fin n → E3) (K : ℝ) (q : E3) :
    HasDerivAt (fun t : ℝ => planeWaveCurrent δ K (t • q))
      (K * (inner ℝ q (∑ i, δ i) : ℝ)) 0 := by
  have hterm : ∀ i : Fin n,
      HasDerivAt (fun t : ℝ => Real.sin (inner ℝ (t • q) (δ i) : ℝ))
        (inner ℝ q (δ i) : ℝ) 0 := by
    intro i
    convert ((hasDerivAt_id (𝕜 := ℝ) (x := 0)).mul_const
      (inner ℝ q (δ i) : ℝ)).sin using 1 <;>
      simp [real_inner_smul_left]
  have hsum : HasDerivAt
      (fun t : ℝ => ∑ i, Real.sin (inner ℝ (t • q) (δ i) : ℝ))
      (∑ i, (inner ℝ q (δ i) : ℝ)) 0 :=
    HasDerivAt.fun_sum fun i _ => hterm i
  simpa only [planeWaveCurrent, inner_sum] using hsum.const_mul K

/-- Balance kills the linear current response in every direction. -/
theorem balanced_planeWaveCurrent_derivative_zero {n : ℕ} (δ : Fin n → E3) (K : ℝ) (q : E3)
    (hbal : ∑ i, δ i = 0) :
    HasDerivAt (fun t : ℝ => planeWaveCurrent δ K (t • q)) 0 0 := by
  simpa [hbal] using planeWaveCurrent_directional_hasDerivAt δ K q

/-- First directional derivative of the local Kuramoto bond energy. -/
theorem planeWaveEnergy_directional_hasDerivAt {n : ℕ} (δ : Fin n → E3) (K t : ℝ) (q : E3) :
    HasDerivAt (fun s : ℝ => planeWaveEnergy δ K (s • q))
      (K * ∑ i, (inner ℝ q (δ i) : ℝ) *
        Real.sin (t * (inner ℝ q (δ i) : ℝ))) t := by
  have hterm : ∀ i : Fin n,
      HasDerivAt (fun s : ℝ => Real.cos (inner ℝ (s • q) (δ i) : ℝ))
        (-(inner ℝ q (δ i) : ℝ) * Real.sin (t * (inner ℝ q (δ i) : ℝ))) t := by
    intro i
    convert ((hasDerivAt_id (𝕜 := ℝ) (x := t)).mul_const
      (inner ℝ q (δ i) : ℝ)).cos using 1
    all_goals simp [real_inner_smul_left] <;> ring
  have hsum : HasDerivAt
      (fun s : ℝ => ∑ i, Real.cos (inner ℝ (s • q) (δ i) : ℝ))
      (∑ i, -(inner ℝ q (δ i) : ℝ) *
        Real.sin (t * (inner ℝ q (δ i) : ℝ))) t :=
    HasDerivAt.fun_sum fun i _ => hterm i
  have hraw := hsum.const_mul (-K)
  apply hraw.congr_deriv
  calc
    -K * ∑ i, -(inner ℝ q (δ i) : ℝ) * Real.sin (t * (inner ℝ q (δ i) : ℝ)) =
        -K * (-(∑ i, (inner ℝ q (δ i) : ℝ) *
          Real.sin (t * (inner ℝ q (δ i) : ℝ)))) := by
            congr 1
            rw [← Finset.sum_neg_distrib]
            apply Finset.sum_congr rfl
            intro i _
            ring
    _ = K * ∑ i, (inner ℝ q (δ i) : ℝ) *
        Real.sin (t * (inner ℝ q (δ i) : ℝ)) := by ring

/-- The derivative of the energy's directional derivative at zero is the stiffness quadratic form. -/
theorem planeWaveEnergy_directional_second_hasDerivAt {n : ℕ}
    (δ : Fin n → E3) (K : ℝ) (q : E3) :
    HasDerivAt
      (fun t : ℝ => K * ∑ i, (inner ℝ q (δ i) : ℝ) *
        Real.sin (t * (inner ℝ q (δ i) : ℝ)))
      (K * ∑ i, (inner ℝ q (δ i) : ℝ) ^ 2) 0 := by
  have hterm : ∀ i : Fin n,
      HasDerivAt (fun t : ℝ => (inner ℝ q (δ i) : ℝ) *
        Real.sin (t * (inner ℝ q (δ i) : ℝ)))
        ((inner ℝ q (δ i) : ℝ) ^ 2) 0 := by
    intro i
    convert (((hasDerivAt_id (𝕜 := ℝ) (x := 0)).mul_const
      (inner ℝ q (δ i) : ℝ)).sin).const_mul (inner ℝ q (δ i) : ℝ) using 1
    all_goals (simp; ring)
  exact (HasDerivAt.fun_sum fun i _ => hterm i).const_mul K

/-- The two derivative facts packaged as one live dependency: the displayed stiffness expression is
the derivative of the actual cosine energy's derivative, not an independently labelled surrogate. -/
theorem planeWaveEnergy_directional_second_response {n : ℕ}
    (δ : Fin n → E3) (K : ℝ) (q : E3) :
    (∀ t, HasDerivAt (fun s : ℝ => planeWaveEnergy δ K (s • q))
      (K * ∑ i, (inner ℝ q (δ i) : ℝ) *
        Real.sin (t * (inner ℝ q (δ i) : ℝ))) t) ∧
    HasDerivAt
      (fun t : ℝ => K * ∑ i, (inner ℝ q (δ i) : ℝ) *
        Real.sin (t * (inner ℝ q (δ i) : ℝ)))
      (K * ∑ i, (inner ℝ q (δ i) : ℝ) ^ 2) 0 := by
  exact ⟨fun t => planeWaveEnergy_directional_hasDerivAt δ K t q,
    planeWaveEnergy_directional_second_hasDerivAt δ K q⟩

/-- Isotropic tightness makes the Kuramoto energy Hessian direction-independent.  No converse from
measured isotropic quadratic response to the operator equation is registered here. -/
theorem tight_stiffness_quadratic {n : ℕ} (δ : Fin n → E3)
    (htight : ∀ x, ∑ i, (inner ℝ (δ i) x : ℝ) • δ i = ((n : ℝ) / 3) • x)
    (q : E3) :
    ∑ i, (inner ℝ q (δ i) : ℝ) ^ 2 = ((n : ℝ) / 3) * ‖q‖ ^ 2 := by
  have h := congrArg (fun v : E3 => (inner ℝ v q : ℝ)) (htight q)
  simp only [sum_inner, real_inner_smul_left] at h
  rw [real_inner_self_eq_norm_sq] at h
  calc
    ∑ i, (inner ℝ q (δ i) : ℝ) ^ 2 = ∑ i, (inner ℝ (δ i) q : ℝ) ^ 2 := by
      apply Finset.sum_congr rfl
      intro i _
      rw [real_inner_comm]
    _ = ((n : ℝ) / 3) * ‖q‖ ^ 2 := by simpa only [pow_two] using h

/-- At exact synchrony the raw local Kuramoto energy is geometry-blind and linear in bond count. -/
theorem planeWaveEnergy_zero {n : ℕ} (δ : Fin n → E3) (K : ℝ) :
    planeWaveEnergy δ K 0 = -K * n := by
  simp [planeWaveEnergy]

/-- With positive coupling per bond, raw synchronized Kuramoto energy strictly favors more bonds.
This is the kernel no-go against using unpenalized coherence energy itself as the `z=4` selector. -/
theorem planeWaveEnergy_zero_prefers_more_bonds {n m : ℕ} (δn : Fin n → E3) (δm : Fin m → E3)
    {K : ℝ} (hK : 0 < K) (hnm : n < m) :
    planeWaveEnergy δm K 0 < planeWaveEnergy δn K 0 := by
  rw [planeWaveEnergy_zero, planeWaveEnergy_zero]
  have hnmR : (n : ℝ) < (m : ℝ) := by exact_mod_cast hnm
  simpa only [neg_mul] using neg_lt_neg (mul_lt_mul_of_pos_left hnmR hK)

/-- With a fixed total coupling budget spread uniformly across a nonempty star, raw synchronized
Kuramoto energy is exactly bond-count degenerate.  A separate maintenance/locality term is therefore
required to produce the outstanding `z < 6` sustainability ceiling. -/
theorem planeWaveEnergy_zero_fixed_total {n : ℕ} (δ : Fin n → E3) (B : ℝ) (hn : 0 < n) :
    planeWaveEnergy δ (B / n) 0 = -B := by
  rw [planeWaveEnergy_zero]
  have hnR : (n : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hn)
  field_simp

/-- A triangular-bipyramid five-star.  It is the explicit counterexample showing why homogeneous
equal response is load-bearing: unequal positive weights can make this z=5 star balanced and
isotropically stiff. -/
noncomputable def weightedFiveStar : Fin 5 → E3 :=
  ![!₂[(1 : ℝ), 0, 0],
    !₂[-(1 / 2 : ℝ), Real.sqrt 3 / 2, 0],
    !₂[-(1 / 2 : ℝ), -(Real.sqrt 3 / 2), 0],
    !₂[(0 : ℝ), 0, 1],
    !₂[(0 : ℝ), 0, -1]]

/-- Equatorial bonds carry weight four; polar bonds carry weight three. -/
def weightedFiveCoupling : Fin 5 → ℝ := ![4, 4, 4, 3, 3]

theorem weightedFiveStar_unit (i : Fin 5) :
    (inner ℝ (weightedFiveStar i) (weightedFiveStar i) : ℝ) = 1 := by
  fin_cases i <;>
    rw [PiLp.inner_apply] <;>
    simp [weightedFiveStar, Fin.sum_univ_three] <;>
    nlinarith [Real.sq_sqrt (show (0 : ℝ) ≤ 3 by norm_num)]

theorem weightedFiveStar_balanced :
    ∑ i, weightedFiveCoupling i • weightedFiveStar i = 0 := by
  ext k
  fin_cases k
  · simp [weightedFiveCoupling, weightedFiveStar, Fin.sum_univ_five]
    ring
  · simp [weightedFiveCoupling, weightedFiveStar, Fin.sum_univ_five]
  · simp [weightedFiveCoupling, weightedFiveStar, Fin.sum_univ_five]

/-- The weighted triangular bipyramid has spherical second moment `6 I`. -/
theorem weightedFiveStar_isotropic (x : E3) :
    ∑ i, (weightedFiveCoupling i *
      (inner ℝ (weightedFiveStar i) x : ℝ)) • weightedFiveStar i = 6 • x := by
  have hsqrt3 : Real.sqrt 3 ^ 2 = (3 : ℝ) := Real.sq_sqrt (by norm_num)
  ext k
  fin_cases k
  · simp [weightedFiveCoupling, weightedFiveStar, Fin.sum_univ_five,
      PiLp.inner_apply, Fin.sum_univ_three]
    ring
  · simp [weightedFiveCoupling, weightedFiveStar, Fin.sum_univ_five,
      PiLp.inner_apply, Fin.sum_univ_three]
    ring_nf
    rw [hsqrt3]
    ring
  · simp [weightedFiveCoupling, weightedFiveStar, Fin.sum_univ_five,
      PiLp.inner_apply, Fin.sum_univ_three]
    ring

/-- Unequal positive responses evade the five-arm obstruction.  This packages the complete weighted
counterexample—positivity, unit shell, weighted balance, and weighted isotropic stiffness—so the
equal-response premise of the selector cannot disappear during reuse. -/
theorem weightedFiveStar_counterexample :
    (∀ i, 0 < weightedFiveCoupling i) ∧
    (∀ i, (inner ℝ (weightedFiveStar i) (weightedFiveStar i) : ℝ) = 1) ∧
    (∑ i, weightedFiveCoupling i • weightedFiveStar i = 0) ∧
    (∀ x, ∑ i, (weightedFiveCoupling i *
      (inner ℝ (weightedFiveStar i) x : ℝ)) • weightedFiveStar i = 6 • x) := by
  refine ⟨?_, weightedFiveStar_unit, weightedFiveStar_balanced, weightedFiveStar_isotropic⟩
  intro i
  fin_cases i <;> norm_num [weightedFiveCoupling]

/-- Coordinate form of a unit-shell, balanced, equal-weight tight frame in R^3. -/
def IsBalancedUnitTight5 (δ : Fin 5 → E3) : Prop :=
  (∀ i, (inner ℝ (δ i) (δ i) : ℝ) = 1) ∧
  (∀ k, ∑ i, δ i k = 0) ∧
  (∀ k l, ∑ i, δ i k * δ i l = if k = l then (5 / 3 : ℝ) else 0)

/-- The substrate-facing operator equations imply the coordinate moment equations used by the
five-arm parity proof. -/
lemma balancedUnitTight5_coordinates (δ : Fin 5 → E3) (hδ : IsBalancedUnitTight δ) :
    IsBalancedUnitTight5 δ := by
  rcases hδ with ⟨hunit, hbal, htight⟩
  refine ⟨hunit, ?_, ?_⟩
  · intro k
    have h := congrArg (fun v : E3 => v k) hbal
    simpa using h
  · intro k l
    have h := congrArg (fun v : E3 => v l) (htight (EuclideanSpace.single k (1 : ℝ)))
    simp only [PiLp.smul_apply, EuclideanSpace.inner_single_right,
      one_mul, PiLp.single_apply, smul_eq_mul] at h
    by_cases hkl : k = l
    · subst l
      simpa using h
    · simp [hkl, Ne.symm hkl] at h ⊢
      simpa [mul_comm] using h

private noncomputable def constantRow : E5 :=
  WithLp.toLp 2 (fun _ => Real.sqrt (1 / 5 : ℝ))

private noncomputable def coordinateRow (δ : Fin 5 → E3) (k : Fin 3) : E5 :=
  WithLp.toLp 2 (fun i => Real.sqrt (3 / 5 : ℝ) * δ i k)

/-- Four normalized rows: the constant balance row followed by the three spatial coordinate rows. -/
private noncomputable def seedRows (δ : Fin 5 → E3) : Fin 5 → E5 :=
  ![constantRow, coordinateRow δ 0, coordinateRow δ 1, coordinateRow δ 2, 0]

@[simp] private lemma seedRows_zero (δ : Fin 5 → E3) : seedRows δ 0 = constantRow := rfl
@[simp] private lemma seedRows_one (δ : Fin 5 → E3) : seedRows δ 1 = coordinateRow δ 0 := rfl
@[simp] private lemma seedRows_two (δ : Fin 5 → E3) : seedRows δ 2 = coordinateRow δ 1 := rfl
@[simp] private lemma seedRows_three (δ : Fin 5 → E3) : seedRows δ 3 = coordinateRow δ 2 := rfl
@[simp] private lemma seedRows_four (δ : Fin 5 → E3) : seedRows δ 4 = 0 := rfl

private def seedIndexSet : Set (Fin 5) := {0, 1, 2, 3}

private lemma sqrt_one_fifth_sq : Real.sqrt (1 / 5 : ℝ) ^ 2 = 1 / 5 := by
  rw [Real.sq_sqrt]
  norm_num

private lemma sqrt_three_fifths_sq : Real.sqrt (3 / 5 : ℝ) ^ 2 = 3 / 5 := by
  rw [Real.sq_sqrt]
  norm_num

@[simp] private lemma inner_constantRow_self :
    (inner ℝ constantRow constantRow : ℝ) = 1 := by
  rw [PiLp.inner_apply]
  simp only [constantRow, PiLp.toLp_apply, RCLike.inner_apply, conj_trivial]
  rw [Finset.sum_const, Finset.card_fin]
  norm_num [nsmul_eq_mul, ← pow_two, sqrt_one_fifth_sq]

@[simp] private lemma inner_constantRow_coordinateRow (δ : Fin 5 → E3) (k : Fin 3)
    (hbal : ∑ i, δ i k = 0) :
    (inner ℝ constantRow (coordinateRow δ k) : ℝ) = 0 := by
  rw [PiLp.inner_apply]
  simp only [constantRow, coordinateRow, PiLp.toLp_apply, RCLike.inner_apply, conj_trivial]
  calc
    (∑ x, Real.sqrt (3 / 5 : ℝ) * δ x k * Real.sqrt (1 / 5 : ℝ)) =
        (Real.sqrt (3 / 5 : ℝ) * Real.sqrt (1 / 5 : ℝ)) * ∑ x, δ x k := by
          rw [Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro i _
          ring
    _ = 0 := by rw [hbal, mul_zero]

@[simp] private lemma inner_coordinateRow_constantRow (δ : Fin 5 → E3) (k : Fin 3)
    (hbal : ∑ i, δ i k = 0) :
    (inner ℝ (coordinateRow δ k) constantRow : ℝ) = 0 := by
  rw [real_inner_comm]
  exact inner_constantRow_coordinateRow δ k hbal

@[simp] private lemma inner_coordinateRows (δ : Fin 5 → E3) (k l : Fin 3)
    (htight : ∑ i, δ i k * δ i l = if k = l then (5 / 3 : ℝ) else 0) :
    (inner ℝ (coordinateRow δ k) (coordinateRow δ l) : ℝ) = if k = l then 1 else 0 := by
  rw [PiLp.inner_apply]
  simp only [coordinateRow, PiLp.toLp_apply, RCLike.inner_apply, conj_trivial]
  calc
    (∑ x, (Real.sqrt (3 / 5 : ℝ) * δ x l) * (Real.sqrt (3 / 5 : ℝ) * δ x k)) =
        Real.sqrt (3 / 5 : ℝ) ^ 2 * ∑ x, δ x k * δ x l := by
          rw [Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro i _
          ring
    _ = Real.sqrt (3 / 5 : ℝ) ^ 2 * (if k = l then (5 / 3 : ℝ) else 0) := by rw [htight]
    _ = if k = l then 1 else 0 := by
      split_ifs
      · rw [sqrt_three_fifths_sq]
        norm_num
      · ring

private lemma seedRows_orthonormal (δ : Fin 5 → E3)
    (hbal : ∀ k, ∑ i, δ i k = 0)
    (htight : ∀ k l, ∑ i, δ i k * δ i l = if k = l then (5 / 3 : ℝ) else 0) :
    Orthonormal ℝ (seedIndexSet.restrict (seedRows δ)) := by
  constructor
  · rintro ⟨i, hi⟩
    simp only [seedIndexSet, Set.mem_insert_iff, Set.mem_singleton_iff] at hi
    have hself :
        (inner ℝ (seedRows δ i) (seedRows δ i) : ℝ) = 1 := by
      fin_cases i
      · simpa using inner_constantRow_self
      · simpa using inner_coordinateRows δ 0 0 (htight 0 0)
      · simpa using inner_coordinateRows δ 1 1 (htight 1 1)
      · simpa using inner_coordinateRows δ 2 2 (htight 2 2)
      · simp at hi
    rw [real_inner_self_eq_norm_sq] at hself
    change ‖seedRows δ i‖ = 1
    nlinarith [norm_nonneg (seedRows δ i)]
  · rintro ⟨i, hi⟩ ⟨j, hj⟩ hij
    simp only [seedIndexSet, Set.mem_insert_iff, Set.mem_singleton_iff] at hi hj
    change (inner ℝ (seedRows δ i) (seedRows δ j) : ℝ) = 0
    have hij' : i ≠ j := by
      intro h
      apply hij
      apply Subtype.ext
      exact h
    fin_cases i <;> fin_cases j <;> simp_all

/-- **Five-arm parity obstruction.** There is no equal-weight, unit-shell bond star in R^3 that
is simultaneously balanced and isotropically stiff.  The proof completes the normalized constant
row and the three normalized coordinate rows to an orthonormal basis of R^5.  The remaining row
would have five coordinates of equal nonzero magnitude but sum zero, which is impossible for an odd
number of signs. -/
theorem no_balanced_unit_tight_frame_fin5_dim3 (δ : Fin 5 → E3)
    (hδ : IsBalancedUnitTight5 δ) : False := by
  rcases hδ with ⟨hunit, hbal, htight⟩
  have hs := seedRows_orthonormal δ hbal htight
  have hdim : Module.finrank ℝ E5 = Fintype.card (Fin 5) := by
    simp [E5]
  obtain ⟨b, hb⟩ := hs.exists_orthonormalBasis_extension_of_card_eq hdim
  have hb0 : b 0 = seedRows δ 0 := hb 0 (by simp [seedIndexSet])
  have hb1 : b 1 = seedRows δ 1 := hb 1 (by simp [seedIndexSet])
  have hb2 : b 2 = seedRows δ 2 := hb 2 (by simp [seedIndexSet])
  have hb3 : b 3 = seedRows δ 3 := hb 3 (by simp [seedIndexSet])
  let u : E5 := b 4
  have hu_sum : ∑ i, u i = 0 := by
    have horth : (inner ℝ (b 0) (b 4) : ℝ) = 0 :=
      b.orthonormal.inner_eq_zero (by decide)
    rw [hb0] at horth
    change (inner ℝ (seedRows δ 0) u : ℝ) = 0 at horth
    simp only [seedRows, Matrix.cons_val_zero, constantRow, PiLp.inner_apply,
      RCLike.inner_apply, conj_trivial] at horth
    rw [← Finset.sum_mul] at horth
    exact (mul_eq_zero.mp horth).resolve_right (by positivity)
  have hu_sq : ∀ i, u i ^ 2 = (1 / 5 : ℝ) := by
    intro i
    have hp := b.sum_sq_inner_left (EuclideanSpace.single i (1 : ℝ))
    rw [Fin.sum_univ_five, hb0, hb1, hb2, hb3] at hp
    change _ + _ + _ + _ + (inner ℝ (EuclideanSpace.single i 1) u : ℝ) ^ 2 = _ at hp
    simp only [seedRows_zero, seedRows_one, seedRows_two, seedRows_three,
      constantRow, coordinateRow,
      EuclideanSpace.inner_single_left, map_one, one_mul, PiLp.norm_single, norm_one] at hp
    have hn := hunit i
    rw [PiLp.inner_apply, Fin.sum_univ_three] at hn
    simp only [RCLike.inner_apply, conj_trivial] at hn
    have hscale (x : ℝ) : (Real.sqrt (3 / 5 : ℝ) * x) ^ 2 = (3 / 5 : ℝ) * x ^ 2 := by
      rw [mul_pow, sqrt_three_fifths_sq]
    rw [sqrt_one_fifth_sq, hscale, hscale, hscale] at hp
    nlinarith
  -- Scale the last row by sqrt(5).  Each coordinate is a sign, but five signs cannot sum to zero.
  let s : Fin 5 → ℝ := fun i => Real.sqrt 5 * u i
  have hs_sq : ∀ i, s i ^ 2 = 1 := by
    intro i
    dsimp [s]
    rw [mul_pow, Real.sq_sqrt (by norm_num), hu_sq]
    norm_num
  have hs_sign : ∀ i, s i = 1 ∨ s i = -1 := by
    intro i
    exact (sq_eq_one_iff).mp (hs_sq i)
  have hs_sum : ∑ i, s i = 0 := by
    simp only [s, ← Finset.mul_sum, hu_sum, mul_zero]
  rw [Fin.sum_univ_five] at hs_sum
  rcases hs_sign 0 with h0 | h0 <;>
  rcases hs_sign 1 with h1 | h1 <;>
  rcases hs_sign 2 with h2 | h2 <;>
  rcases hs_sign 3 with h3 | h3 <;>
  rcases hs_sign 4 with h4 | h4 <;>
    rw [h0, h1, h2, h3, h4] at hs_sum <;> norm_num at hs_sum

/-- Operator-form public corollary of the five-arm parity obstruction. -/
theorem no_balanced_unit_tight_frame_fin5_dim3' (δ : Fin 5 → E3)
    (hδ : IsBalancedUnitTight δ) : False :=
  no_balanced_unit_tight_frame_fin5_dim3 δ (balancedUnitTight5_coordinates δ hδ)

/-- **Four-arm rigidity.** A homogeneous unit-shell four-bond star in R^3 that is balanced and
isotropically stiff has the tetrahedral Gram matrix: every off-diagonal inner product is `-1/3`.
Thus tetrahedrality is an output of the stated balance/tightness premises at `z=4`, not an assumed angle. -/
theorem balanced_unit_tight_four_equiangular (δ : Fin 4 → E3)
    (hδ : IsBalancedUnitTight δ) :
    ∀ i j, i ≠ j → (inner ℝ (δ i) (δ j) : ℝ) = -(1 / 3 : ℝ) := by
  rcases hδ with ⟨hunit, hbal, htight⟩
  intro i j hij
  let g : Fin 4 → ℝ := fun k => (inner ℝ (δ k) (δ j) : ℝ)
  have hsum_all : ∑ k, g k = 0 := by
    have h := congrArg (fun v : E3 => (inner ℝ v (δ j) : ℝ)) hbal
    simpa [g, sum_inner] using h
  have hsum_off : ∑ k ∈ Finset.univ.erase j, g k = -1 := by
    have hsplit := Finset.add_sum_erase (Finset.univ : Finset (Fin 4)) g (Finset.mem_univ j)
    have hgj : g j = 1 := hunit j
    rw [hgj, hsum_all] at hsplit
    linarith
  have hsquares_all : ∑ k, (g k) ^ 2 = (4 / 3 : ℝ) := by
    have h := congrArg (fun v : E3 => (inner ℝ v (δ j) : ℝ)) (htight (δ j))
    simp only [sum_inner, real_inner_smul_left] at h
    rw [hunit j] at h
    norm_num at h
    simpa only [g, pow_two] using h
  have hsquares_off : ∑ k ∈ Finset.univ.erase j, (g k) ^ 2 = (1 / 3 : ℝ) := by
    have hsplit := Finset.add_sum_erase (Finset.univ : Finset (Fin 4))
      (fun k => (g k) ^ 2) (Finset.mem_univ j)
    have hgj : g j = 1 := hunit j
    rw [hgj, hsquares_all] at hsplit
    norm_num at hsplit ⊢
    linarith
  have hvar : ∑ k ∈ Finset.univ.erase j, (g k + (1 / 3 : ℝ)) ^ 2 = 0 := by
    simp_rw [add_sq]
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
    have hmid :
        (∑ k ∈ Finset.univ.erase j, 2 * g k * (1 / 3 : ℝ)) =
          (2 / 3 : ℝ) * ∑ k ∈ Finset.univ.erase j, g k := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro k _
      ring
    rw [hsquares_off, hmid, hsum_off]
    norm_num [Finset.card_erase_of_mem]
  have hjmem : i ∈ Finset.univ.erase j := Finset.mem_erase.mpr ⟨hij, Finset.mem_univ i⟩
  have hzero : (g i + (1 / 3 : ℝ)) ^ 2 = 0 :=
    (Finset.sum_eq_zero_iff_of_nonneg (fun k _ => sq_nonneg (g k + (1 / 3 : ℝ)))).mp
      hvar i hjmem
  have : g i + (1 / 3 : ℝ) = 0 := sq_eq_zero_iff.mp hzero
  simpa [g] using (show g i = -(1 / 3 : ℝ) by linarith)

/-- **Conditional z=4 selector.** Within the explicit integer corridor `4 ≤ z < 6`, a homogeneous
unit-shell, balanced, isotropically stiff three-dimensional star has coordination exactly four.
The only competing integer is five, eliminated by `no_balanced_unit_tight_frame_fin5_dim3'`.

The `z < 6` premise is intentionally visible: this theorem does not pretend that the synchronized
Kuramoto-energy facts proved above supply the sustainable-resource ceiling. -/
theorem coherent_corridor_forces_z4 {z : ℕ} (δ : Fin z → E3)
    (hδ : IsBalancedUnitTight δ) (hfloor : 4 ≤ z) (hceil : z < 6) : z = 4 := by
  by_contra hz4
  have hz5 : z = 5 := by omega
  subst z
  exact no_balanced_unit_tight_frame_fin5_dim3' δ hδ

/-- The floor need not be imported as the numeral four: three-dimensional spanning supplies it by
`diamond_z_ge_four`.  Homogeneous balance/tightness then removes the only remaining integer (`z=5`)
below the explicit sustainability ceiling. -/
theorem coherent_spanning_corridor_forces_z4 {z : ℕ} (δ : Fin z → E3)
    (hδ : IsBalancedUnitTight δ)
    (hz : 0 < z)
    (hspan : vectorSpan ℝ
      (Set.range (fun i => (δ i : Fin 3 → ℝ))) = ⊤)
    (hceil : z < 6) : z = 4 := by
  apply coherent_corridor_forces_z4 δ hδ _ hceil
  exact Foundation.Rung2.diamond_z_ge_four hz (fun i => (δ i : Fin 3 → ℝ)) hspan

/-! ### Auditable DAG records

Every record below binds a theorem name.  In particular, the selector record binds the theorem with
the visible `z < 6` premise; it does not certify the still-open sustainability ceiling.
-/

def node_plane_wave_current_balance : NodeMeta :=
  { decl := ``planeWaveCurrent_directional_hasDerivAt, rung := 2, kind := .proven, root := .unrooted,
    title := "Plane-wave Kuramoto current: its zero-twist directional derivative reads the bond-vector sum",
    paper := "docs/Z4_COHERENCE_SELECTION_2026-07-21.md §2" }

def node_plane_wave_energy_stiffness : NodeMeta :=
  { decl := ``planeWaveEnergy_directional_second_response, rung := 2, kind := .proven, root := .unrooted,
    title := "Plane-wave Kuramoto energy: zero-twist second directional response is the bond-frame quadratic form",
    paper := "docs/Z4_COHERENCE_SELECTION_2026-07-21.md §2" }

def node_five_arm_parity_obstruction : NodeMeta :=
  { decl := ``no_balanced_unit_tight_frame_fin5_dim3', rung := 2, kind := .proven, root := .unrooted,
    title := "Five-arm parity obstruction: no equal-response balanced unit tight frame exists in ℝ³",
    paper := "docs/Z4_COHERENCE_SELECTION_2026-07-21.md §3" }

def node_four_arm_tetrahedral_rigidity : NodeMeta :=
  { decl := ``balanced_unit_tight_four_equiangular, rung := 2, kind := .proven, root := .unrooted,
    title := "Four-arm rigidity: balance plus isotropic unit stiffness forces the tetrahedral Gram matrix",
    paper := "docs/Z4_COHERENCE_SELECTION_2026-07-21.md §4" }

def node_conditional_z4_selector : NodeMeta :=
  { decl := ``coherent_spanning_corridor_forces_z4, rung := 2, kind := .proven, root := .unrooted,
    title := "CONDITIONAL z=4 selector: 3D spanning + homogeneous balance/tightness response premises + explicit z<6 ceiling force z=4",
    paper := "docs/Z4_COHERENCE_SELECTION_2026-07-21.md §5" }

def node_raw_energy_coordination_no_go : NodeMeta :=
  { decl := ``planeWaveEnergy_zero_prefers_more_bonds, rung := 2, kind := .proven, root := .unrooted,
    title := "Raw-energy no-go: synchronized Kuramoto energy at fixed positive per-bond coupling favors larger coordination",
    paper := "docs/Z4_COHERENCE_SELECTION_2026-07-21.md §6" }

def node_weighted_z5_counterexample : NodeMeta :=
  { decl := ``weightedFiveStar_counterexample, rung := 2, kind := .proven, root := .unrooted,
    title := "Weighted z=5 counterexample: unequal positive responses evade the homogeneous parity obstruction",
    paper := "docs/Z4_COHERENCE_SELECTION_2026-07-21.md §7" }

end Foundation.Rung2.CoherenceSelection
