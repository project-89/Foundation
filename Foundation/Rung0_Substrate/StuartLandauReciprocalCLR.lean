/-
Rung 0 (substrate) — the finite Cartesian Stuart–Landau reciprocal-gradient/current seam.

This file is deliberately narrow.  It proves the exact ordered-pair `1/4` potential and the
gradient/current decomposition preregistered for LMFORMAL-0020, records finite witnesses for each
residual, and connects the fixed-radius tangent projection to the existing Kuramoto and CLR
conventions.  It proves no invariant manifold, convergence, stability, learning efficacy, or joint
state/parameter potential.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Cancellation
import Foundation.Rung0_Substrate.NonreciprocalFlow
import Foundation.Rung0_Substrate.CLR

namespace Foundation.Rung0

open Foundation.Meta
open InnerProductSpace

/-- A finite Stuart–Landau network in real Cartesian coordinates.  The second index is `x,y`. -/
abbrev SLState (n : ℕ) := EuclideanSpace ℝ (Fin n × Fin 2)

/-- One planar oscillator. -/
abbrev SLPlane := EuclideanSpace ℝ (Fin 2)

/-- Squared Cartesian amplitude at site `i`. -/
noncomputable def slNormSq {n : ℕ} (z : SLState n) (i : Fin n) : ℝ :=
  ∑ a : Fin 2, z (i, a) ^ 2

/-- Counter-clockwise quarter turn `J(x,y)=(-y,x)`, sitewise. -/
noncomputable def slJ {n : ℕ} (z : SLState n) : SLState n :=
  (WithLp.equiv 2 (Fin n × Fin 2 → ℝ)).symm fun p =>
    if p.2 = 0 then -z (p.1, 1) else z (p.1, 0)

/-- The rotational/nonisochronous residual `(omega-c|z|^2)Jz`. -/
noncomputable def rotationResidual {n : ℕ} (ω c : Fin n → ℝ) (z : SLState n) : SLState n :=
  (WithLp.equiv 2 (Fin n × Fin 2 → ℝ)).symm fun p =>
    (ω p.1 - c p.1 * slNormSq z p.1) * slJ z p

/-- Diffusive current carried only by the antisymmetric part of the directed coupling. -/
noncomputable def directedDiffusiveResidual {n : ℕ} (K : Fin n → Fin n → ℝ)
    (z : SLState n) : SLState n :=
  (WithLp.equiv 2 (Fin n × Fin 2 → ℝ)).symm fun p =>
    ∑ j : Fin n, antisymPart K p.1 j * (z (j, p.2) - z p)

/-- The full real-coordinate Stuart–Landau field, with `K i j` oriented `j → i`. -/
noncomputable def slFlow {n : ℕ} (μ ω c : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (z : SLState n) : SLState n :=
  (WithLp.equiv 2 (Fin n × Fin 2 → ℝ)).symm fun p =>
    (μ p.1 - slNormSq z p.1) * z p
      + (ω p.1 - c p.1 * slNormSq z p.1) * slJ z p
      + ∑ j : Fin n, K p.1 j * (z (j, p.2) - z p)

/-- The uncoupled quartic Stuart–Landau potential. -/
noncomputable def slRadialPotential {n : ℕ} (μ : Fin n → ℝ) (z : SLState n) : ℝ :=
  ∑ i : Fin n, (slNormSq z i ^ 2 / 4 - μ i * slNormSq z i / 2)

/-- Its explicit Cartesian gradient. -/
noncomputable def slRadialGradient {n : ℕ} (μ : Fin n → ℝ) (z : SLState n) : SLState n :=
  (∑ i : Fin n, ∑ a : Fin 2,
      ((slNormSq z i - μ i) * z (i, a)) • EuclideanSpace.single (i, a) (1 : ℝ))

open InnerProductSpace in
/-- The quartic radial potential has the declared gradient at every Cartesian state. -/
theorem slRadialPotential_hasGradientAt {n : ℕ} (μ : Fin n → ℝ) (z : SLState n) :
    HasGradientAt (slRadialPotential μ) (slRadialGradient μ z) z := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have hq (i : Fin n) : HasFDerivAt (fun w : SLState n => slNormSq w i)
      (∑ a : Fin 2, (2 * z (i, a)) •
        (EuclideanSpace.proj (i, a) : StrongDual ℝ (SLState n))) z := by
    unfold slNormSq
    refine HasFDerivAt.fun_sum (fun a _ => ?_)
    have hmul :=
      (PiLp.hasFDerivAt_apply (𝕜 := ℝ) (f := z) (i := (i, a))).mul
        (PiLp.hasFDerivAt_apply (𝕜 := ℝ) (f := z) (i := (i, a)))
    convert hmul using 1
    · funext w
      simp [pow_two]
    · ext w
      simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply, smul_eq_mul]
      ring
  have hbuild : HasFDerivAt (slRadialPotential μ)
      (∑ i : Fin n, (slNormSq z i - μ i) •
        (∑ a : Fin 2, z (i, a) •
          (EuclideanSpace.proj (i, a) : StrongDual ℝ (SLState n)))) z := by
    unfold slRadialPotential
    refine HasFDerivAt.fun_sum (fun i _ => ?_)
    have ht := (((hq i).pow 2).const_mul (1 / 4 : ℝ)).sub
      ((hq i).const_mul (μ i / 2))
    convert ht using 1
    · funext w
      change slNormSq w i ^ 2 / 4 - μ i * slNormSq w i / 2 =
        (1 / 4) * slNormSq w i ^ 2 - (μ i / 2) * slNormSq w i
      ring
    · ext w
      simp only [ContinuousLinearMap.sub_apply, ContinuousLinearMap.sum_apply,
        ContinuousLinearMap.smul_apply, smul_eq_mul, Nat.reduceSub, pow_one]
      simp_rw [Finset.mul_sum]
      ring_nf
      rw [Finset.sum_sub_distrib]
  have heq : (toDual ℝ (SLState n)) (slRadialGradient μ z) =
      ∑ i : Fin n, (slNormSq z i - μ i) •
        (∑ a : Fin 2, z (i, a) •
          (EuclideanSpace.proj (i, a) : StrongDual ℝ (SLState n))) := by
    ext w
    simp only [slRadialGradient, toDual_apply_apply, sum_inner, real_inner_smul_left,
      EuclideanSpace.inner_single_left, map_one, one_mul, ContinuousLinearMap.sum_apply,
      ContinuousLinearMap.smul_apply, Finset.sum_apply, EuclideanSpace.coe_proj, smul_eq_mul]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun a _ => ?_)
    ring
  rw [heq]
  exact hbuild

/-- Exact ordered-pair diffusive potential, including its load-bearing coefficient `1/4`. -/
noncomputable def slCouplingPotential {n : ℕ} (K : Fin n → Fin n → ℝ)
    (z : SLState n) : ℝ :=
  (1 / 4 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, K i j *
    (∑ a : Fin 2, (z (i, a) - z (j, a)) ^ 2)

/-- The coupling gradient after incoming and outgoing ordered terms combine. -/
noncomputable def slCouplingGradient {n : ℕ} (K : Fin n → Fin n → ℝ)
    (z : SLState n) : SLState n :=
  ∑ i : Fin n, ∑ a : Fin 2,
    (∑ j : Fin n, symPart K i j * (z (i, a) - z (j, a))) •
      EuclideanSpace.single (i, a) (1 : ℝ)

/-- Scalar ordered-pair identity underlying the `1/4 → K⁺` factor. -/
theorem ordered_pair_dual_identity {n : ℕ} (K : Fin n → Fin n → ℝ)
    (x w : Fin n → ℝ) :
    (∑ i : Fin n, ∑ j : Fin n, symPart K i j * (x i - x j) * w i) =
      (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n,
        K i j * (x i - x j) * (w i - w j) := by
  have hswap :
      (∑ i : Fin n, ∑ j : Fin n, K i j * (x i - x j) * w j) =
        -(∑ i : Fin n, ∑ j : Fin n, K j i * (x i - x j) * w i) := by
    rw [Finset.sum_comm, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    ring
  rw [show (∑ i : Fin n, ∑ j : Fin n, K i j * (x i - x j) * (w i - w j)) =
      (∑ i : Fin n, ∑ j : Fin n, K i j * (x i - x j) * w i) -
      (∑ i : Fin n, ∑ j : Fin n, K i j * (x i - x j) * w j) by
        simp_rw [mul_sub, Finset.sum_sub_distrib]]
  rw [hswap]
  simp only [sub_neg_eq_add]
  unfold symPart
  rw [mul_add, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  ring

open InnerProductSpace in
/-- The exact ordered `1/4` coupling potential has the symmetric diffusive gradient. -/
theorem slCouplingPotential_hasGradientAt {n : ℕ} (K : Fin n → Fin n → ℝ)
    (z : SLState n) :
    HasGradientAt (slCouplingPotential K) (slCouplingGradient K z) z := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have hbuild : HasFDerivAt (slCouplingPotential K)
      ((1 / 2 : ℝ) • ∑ i : Fin n, ∑ j : Fin n, ∑ a : Fin 2,
        (K i j * (z (i, a) - z (j, a))) •
          ((EuclideanSpace.proj (i, a) : StrongDual ℝ (SLState n)) -
            EuclideanSpace.proj (j, a))) z := by
    unfold slCouplingPotential
    have hterm (i j : Fin n) : HasFDerivAt
        (fun y : SLState n => ∑ a : Fin 2, (y (i, a) - y (j, a)) ^ 2)
        (∑ a : Fin 2, (2 * (z (i, a) - z (j, a))) •
          ((EuclideanSpace.proj (i, a) : StrongDual ℝ (SLState n)) -
            EuclideanSpace.proj (j, a))) z := by
      refine HasFDerivAt.fun_sum (fun a _ => ?_)
      have hd :=
        (PiLp.hasFDerivAt_apply (𝕜 := ℝ) (f := z) (i := (i, a))).sub
          (PiLp.hasFDerivAt_apply (𝕜 := ℝ) (f := z) (i := (j, a)))
      have hmul := hd.mul hd
      convert hmul using 1
      · funext w
        simp [pow_two]
      · ext w
        simp only [ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply,
          ContinuousLinearMap.sub_apply, EuclideanSpace.coe_proj, smul_eq_mul, PiLp.sub_apply]
        change 2 * (z (i, a) - z (j, a)) * (w (i, a) - w (j, a)) =
          (z (i, a) - z (j, a)) * (w (i, a) - w (j, a)) +
            (z (i, a) - z (j, a)) * (w (i, a) - w (j, a))
        ring
    have hsum : HasFDerivAt
        (fun y : SLState n => ∑ i : Fin n, ∑ j : Fin n, K i j *
          (∑ a : Fin 2, (y (i, a) - y (j, a)) ^ 2))
        (∑ i : Fin n, ∑ j : Fin n, K i j •
          (∑ a : Fin 2, (2 * (z (i, a) - z (j, a))) •
            ((EuclideanSpace.proj (i, a) : StrongDual ℝ (SLState n)) -
              EuclideanSpace.proj (j, a)))) z := by
      refine HasFDerivAt.fun_sum (fun i _ => HasFDerivAt.fun_sum (fun j _ => ?_))
      exact (hterm i j).const_mul (K i j)
    convert hsum.const_mul (1 / 4 : ℝ) using 1 <;>
      ext w <;>
      simp only [ContinuousLinearMap.smul_apply, ContinuousLinearMap.sum_apply,
        ContinuousLinearMap.sub_apply, Finset.sum_apply, smul_eq_mul] <;>
      simp_rw [Finset.mul_sum] <;>
      ring
  have heq : (toDual ℝ (SLState n)) (slCouplingGradient K z) =
      (1 / 2 : ℝ) • ∑ i : Fin n, ∑ j : Fin n, ∑ a : Fin 2,
        (K i j * (z (i, a) - z (j, a))) •
          ((EuclideanSpace.proj (i, a) : StrongDual ℝ (SLState n)) -
            EuclideanSpace.proj (j, a)) := by
    ext w
    simp only [slCouplingGradient, toDual_apply_apply, sum_inner, real_inner_smul_left,
      EuclideanSpace.inner_single_left, map_one, one_mul, ContinuousLinearMap.sum_apply,
      ContinuousLinearMap.smul_apply, ContinuousLinearMap.sub_apply, Finset.sum_apply,
      EuclideanSpace.coe_proj, smul_eq_mul]
    let F : Fin n → Fin n → Fin 2 → ℝ := fun i j a =>
      K i j * (z (i, a) - z (j, a)) * (w (i, a) - w (j, a))
    have hswap3 :
        (∑ a : Fin 2, ∑ i : Fin n, ∑ j : Fin n, F i j a) =
          ∑ i : Fin n, ∑ j : Fin n, ∑ a : Fin 2, F i j a := by
      calc
        (∑ a : Fin 2, ∑ i : Fin n, ∑ j : Fin n, F i j a) =
            ∑ i : Fin n, ∑ a : Fin 2, ∑ j : Fin n, F i j a := Finset.sum_comm
        _ = ∑ i : Fin n, ∑ j : Fin n, ∑ a : Fin 2, F i j a := by
          refine Finset.sum_congr rfl (fun i _ => ?_)
          exact Finset.sum_comm
    calc
      (∑ i : Fin n, ∑ a : Fin 2,
          (∑ j : Fin n, symPart K i j * (z (i, a) - z (j, a))) * w (i, a)) =
          ∑ a : Fin 2, ∑ i : Fin n, ∑ j : Fin n,
            symPart K i j * (z (i, a) - z (j, a)) * w (i, a) := by
              rw [Finset.sum_comm]
              refine Finset.sum_congr rfl (fun a _ => ?_)
              simp_rw [Finset.sum_mul]
      _ = ∑ a : Fin 2, (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, F i j a := by
            refine Finset.sum_congr rfl (fun a _ => ?_)
            simpa [F] using
              ordered_pair_dual_identity K (fun i => z (i, a)) (fun i => w (i, a))
      _ = (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, ∑ a : Fin 2, F i j a := by
            calc
              (∑ a : Fin 2, (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, F i j a) =
                  (1 / 2 : ℝ) * ∑ a : Fin 2, ∑ i : Fin n, ∑ j : Fin n, F i j a := by
                    rw [Finset.mul_sum]
              _ = (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, ∑ a : Fin 2, F i j a := by
                    rw [hswap3]
      _ = (1 / 2 : ℝ) * ∑ i : Fin n, ∑ j : Fin n, ∑ a : Fin 2,
          K i j * (z (i, a) - z (j, a)) * (w (i, a) - w (j, a)) := by rfl
  rw [heq]
  exact hbuild

/-- The exact preregistered radial-plus-coupling scalar potential. -/
noncomputable def slPotential {n : ℕ} (μ : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (z : SLState n) : ℝ :=
  slRadialPotential μ z + slCouplingPotential K z

/-- Its explicit Euclidean gradient. -/
noncomputable def slPotentialGrad {n : ℕ} (μ : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (z : SLState n) : SLState n :=
  slRadialGradient μ z + slCouplingGradient K z

/-- The exact Stuart–Landau scalar potential has the declared gradient everywhere. -/
theorem slPotential_hasGradientAt {n : ℕ} (μ : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (z : SLState n) : HasGradientAt (slPotential μ K) (slPotentialGrad μ K z) z := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have h := (slRadialPotential_hasGradientAt μ z).hasFDerivAt.add
    (slCouplingPotential_hasGradientAt K z).hasFDerivAt
  rw [slPotentialGrad, map_add]
  change HasFDerivAt
    (fun w : SLState n => slRadialPotential μ w + slCouplingPotential K w)
    ((toDual ℝ (SLState n)) (slRadialGradient μ z) +
      (toDual ℝ (SLState n)) (slCouplingGradient K z)) z
  exact h

private theorem sl_basis_sum_apply {n : ℕ} (f : Fin n → Fin 2 → ℝ)
    (p : Fin n × Fin 2) :
    (∑ i : Fin n, ∑ a : Fin 2, f i a • EuclideanSpace.single (i, a) (1 : ℝ) :
      SLState n) p = f p.1 p.2 := by
  classical
  let v : SLState n :=
    ∑ i : Fin n, ∑ a : Fin 2, f i a • EuclideanSpace.single (i, a) (1 : ℝ)
  calc
    v p = inner ℝ v (EuclideanSpace.single p (1 : ℝ)) := by
      rw [EuclideanSpace.inner_single_right]
      simp
    _ = f p.1 p.2 := by
      rcases p with ⟨k, b⟩
      fin_cases b <;>
        simp only [v, Fin.sum_univ_two, sum_inner] <;>
        rw [Finset.sum_eq_single k] <;>
        simp_all [inner_add_left, real_inner_smul_left,
          EuclideanSpace.inner_single_left]

/-- Coordinate form: the ordered `1/4` potential produces the symmetric coupling exactly once. -/
theorem slPotentialGrad_apply {n : ℕ} (μ : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (z : SLState n) (p : Fin n × Fin 2) :
    slPotentialGrad μ K z p =
      (slNormSq z p.1 - μ p.1) * z p
        + ∑ j : Fin n, symPart K p.1 j * (z p - z (j, p.2)) := by
  classical
  change slRadialGradient μ z p + slCouplingGradient K z p = _
  rw [show slRadialGradient μ z p =
      (slNormSq z p.1 - μ p.1) * z p by
        exact sl_basis_sum_apply
          (fun i a => (slNormSq z i - μ i) * z (i, a)) p,
    show slCouplingGradient K z p =
      ∑ j : Fin n, symPart K p.1 j * (z p - z (j, p.2)) by
        exact sl_basis_sum_apply
          (fun i a => ∑ j : Fin n, symPart K i j * (z (i, a) - z (j, a))) p]

/-- Algebraic full-field split before invoking calculus. -/
theorem slFlow_eq_neg_grad_add_residuals {n : ℕ} (μ ω c : Fin n → ℝ)
    (K : Fin n → Fin n → ℝ) (z : SLState n) :
    slFlow μ ω c K z =
      -slPotentialGrad μ K z + rotationResidual ω c z + directedDiffusiveResidual K z := by
  classical
  ext p
  simp only [PiLp.neg_apply, PiLp.add_apply]
  rw [slPotentialGrad_apply]
  change
    (μ p.1 - slNormSq z p.1) * z p
        + (ω p.1 - c p.1 * slNormSq z p.1) * slJ z p
        + ∑ j : Fin n, K p.1 j * (z (j, p.2) - z p) =
      -((slNormSq z p.1 - μ p.1) * z p
          + ∑ j : Fin n, symPart K p.1 j * (z p - z (j, p.2)))
        + (ω p.1 - c p.1 * slNormSq z p.1) * slJ z p
        + ∑ j : Fin n, antisymPart K p.1 j * (z (j, p.2) - z p)
  have hcoupling :
      (∑ j : Fin n, K p.1 j * (z (j, p.2) - z p)) =
        (∑ j : Fin n, symPart K p.1 j * (z (j, p.2) - z p))
          + ∑ j : Fin n, antisymPart K p.1 j * (z (j, p.2) - z p) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [coupling_split K p.1 j]
    ring
  rw [hcoupling]
  have hsym :
      (∑ j : Fin n, symPart K p.1 j * (z (j, p.2) - z p)) =
        -(∑ j : Fin n, symPart K p.1 j * (z p - z (j, p.2))) := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    ring
  rw [hsym]
  ring

/-- Symmetry kills the directed residual. -/
theorem directedDiffusiveResidual_eq_zero_of_symmetric {n : ℕ}
    (K : Fin n → Fin n → ℝ) (hK : ∀ i j, K i j = K j i) (z : SLState n) :
    directedDiffusiveResidual K z = 0 := by
  classical
  ext p
  simp [directedDiffusiveResidual, antisymPart, hK]

/-- Zero intrinsic frequency and zero nonisochronicity kill the rotational residual. -/
theorem rotationResidual_zero {n : ℕ} (z : SLState n) :
    rotationResidual (fun _ => 0) (fun _ => 0) z = 0 := by
  ext p
  simp [rotationResidual]

/-- The sign convention is pinned: `J(1,0)=(0,1)` on the one-site carrier. -/
theorem slJ_xAxis_one_site :
    let z : SLState 1 := EuclideanSpace.single (0, 0) (1 : ℝ)
    slJ z (0, 1) = 1 := by
  simp [slJ]

/-- Under reciprocal coupling and `omega=c=0`, the declared field is pointwise negative gradient. -/
theorem slFlow_eq_neg_grad_of_symmetric {n : ℕ} (μ : Fin n → ℝ)
    (K : Fin n → Fin n → ℝ) (hK : ∀ i j, K i j = K j i) (z : SLState n) :
    slFlow μ (fun _ => 0) (fun _ => 0) K z = -slPotentialGrad μ K z := by
  rw [slFlow_eq_neg_grad_add_residuals, rotationResidual_zero,
    directedDiffusiveResidual_eq_zero_of_symmetric K hK]
  simp

/-- A directed two-site edge makes the antisymmetric diffusive residual nonzero. -/
theorem directedDiffusiveResidual_two_site_nonzero :
    let K : Fin 2 → Fin 2 → ℝ := fun i j => if i = 0 ∧ j = 1 then 2 else 0
    let z : SLState 2 := EuclideanSpace.single (1, 0) (1 : ℝ)
    directedDiffusiveResidual K z ≠ 0 := by
  dsimp
  intro h
  have hp := congrArg (fun v : SLState 2 => v (0, 0)) h
  simpa [directedDiffusiveResidual, antisymPart, Fin.sum_univ_two] using hp

/-- Constant intrinsic rotation is already nonvacuous on one nonzero oscillator. -/
theorem rotationResidual_omega_nonzero :
    let z : SLState 1 := EuclideanSpace.single (0, 0) (1 : ℝ)
    rotationResidual (fun _ => 1) (fun _ => 0) z ≠ 0 := by
  dsimp
  intro h
  have hp := congrArg (fun v : SLState 1 => v (0, 1)) h
  simpa [rotationResidual, slJ, slNormSq, Fin.sum_univ_two] using hp

/-- Nonzero nonisochronicity is nonvacuous at a nonzero one-site state. -/
theorem rotationResidual_nonisochrony_nonzero :
    let z : SLState 1 := EuclideanSpace.single (0, 0) (1 : ℝ)
    rotationResidual (fun _ => 0) (fun _ => 1) z ≠ 0 := by
  dsimp
  intro h
  have hp := congrArg (fun v : SLState 1 => v (0, 1)) h
  simpa [rotationResidual, slJ, slNormSq, Fin.sum_univ_two] using hp

/-! ### Normalized observable, CLR instantiation, and fixed-radius phase projection. -/

/-- Unit carrier at phase `phi`. -/
noncomputable def unitVec (phi : ℝ) : SLPlane :=
  WithLp.toLp 2 (![Real.cos phi, Real.sin phi] : Fin 2 → ℝ)

/-- The same quarter-turn convention on a single oscillator plane. -/
noncomputable def slQuarterTurn (u : SLPlane) : SLPlane :=
  WithLp.toLp 2 (![-u 1, u 0] : Fin 2 → ℝ)

/-- Scale-free alignment.  Meaningful phase recovery is proved only under nonzero amplitudes. -/
noncomputable def normalizedAlignment {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] (u v : E) : ℝ :=
  inner ℝ u v / (‖u‖ * ‖v‖)

/-- The deliberately distinct amplitude-retaining observable. -/
noncomputable def amplitudeWeightedCoherence {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] (u v : E) : ℝ :=
  inner ℝ u v

theorem unitVec_inner_self (phi : ℝ) : inner ℝ (unitVec phi) (unitVec phi) = 1 := by
  rw [PiLp.inner_apply, Fin.sum_univ_two]
  simp [unitVec]

theorem norm_unitVec (phi : ℝ) : ‖unitVec phi‖ = 1 := by
  have h := unitVec_inner_self phi
  rw [real_inner_self_eq_norm_sq] at h
  nlinarith [norm_nonneg (unitVec phi)]

theorem unitVec_inner_unitVec (phi psi : ℝ) :
    inner ℝ (unitVec phi) (unitVec psi) = Real.cos (phi - psi) := by
  rw [PiLp.inner_apply, Fin.sum_univ_two]
  simp [unitVec, RCLike.inner_apply, Real.cos_sub]
  ring

/-- Unit-circle normalized alignment is exactly the existing phase cosine convention. -/
theorem normalizedAlignment_unitVec (phi psi : ℝ) :
    normalizedAlignment (unitVec phi) (unitVec psi) = Real.cos (phi - psi) := by
  simp [normalizedAlignment, unitVec_inner_unitVec, norm_unitVec]

/-- Away from zero amplitude, amplitude-weighted coherence is normalized alignment times norms. -/
theorem amplitudeWeighted_eq_normalized_mul_norms
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u v : E) (hu : u ≠ 0) (hv : v ≠ 0) :
    amplitudeWeightedCoherence u v = normalizedAlignment u v * (‖u‖ * ‖v‖) := by
  rw [amplitudeWeightedCoherence, normalizedAlignment]
  exact (div_mul_cancel₀ _ (mul_ne_zero (norm_ne_zero_iff.mpr hu)
    (norm_ne_zero_iff.mpr hv))).symm

/-- On the unit slice the two observables agree. -/
theorem amplitudeWeighted_eq_normalized_on_unit
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u v : E) (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) :
    amplitudeWeightedCoherence u v = normalizedAlignment u v := by
  simp [amplitudeWeightedCoherence, normalizedAlignment, hu, hv]

/-- A planar carrier with explicit positive amplitude. -/
noncomputable def amplitudeCarrier (r phi : ℝ) : SLPlane := r • unitVec phi

theorem amplitudeWeighted_amplitudeCarrier (r s phi psi : ℝ) :
    amplitudeWeightedCoherence (amplitudeCarrier r phi) (amplitudeCarrier s psi) =
      r * s * Real.cos (phi - psi) := by
  unfold amplitudeWeightedCoherence amplitudeCarrier
  rw [real_inner_smul_left, real_inner_smul_right, unitVec_inner_unitVec]
  ring

/-- Positive amplitudes cancel from normalized alignment; zero amplitude is intentionally excluded. -/
theorem normalizedAlignment_amplitudeCarrier
    (r s phi psi : ℝ) (hr : 0 < r) (hs : 0 < s) :
    normalizedAlignment (amplitudeCarrier r phi) (amplitudeCarrier s psi) =
      Real.cos (phi - psi) := by
  unfold normalizedAlignment amplitudeCarrier
  rw [real_inner_smul_left, real_inner_smul_right, norm_smul, norm_smul,
    norm_unitVec, norm_unitVec, Real.norm_eq_abs, Real.norm_eq_abs,
    abs_of_pos hr, abs_of_pos hs, unitVec_inner_unitVec]
  field_simp

/-- Explicit off-unit witness: amplitude-weighted coherence is `4`, normalized alignment is `1`. -/
theorem amplitudeWeighted_plane_off_unit_witness :
    amplitudeWeightedCoherence (amplitudeCarrier 2 0) (amplitudeCarrier 2 0) = 4 ∧
      normalizedAlignment (amplitudeCarrier 2 0) (amplitudeCarrier 2 0) = 1 := by
  constructor
  · rw [amplitudeWeighted_amplitudeCarrier]
    norm_num
  · rw [normalizedAlignment_amplitudeCarrier 2 2 0 0 (by norm_num) (by norm_num)]
    norm_num

/-- The existing CLR theorem instantiated with normalized Cartesian alignment as its scalar `c`. -/
theorem clrDrift_normalizedAlignment_eq_neg_grad_vonMisesPotential
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (eta cost K : ℝ) (u v : E) :
    HasDerivAt (vonMisesPotential eta cost (normalizedAlignment u v))
      (-(clrDrift eta cost (normalizedAlignment u v) K)) K :=
  clrDrift_eq_neg_grad_vonMisesPotential eta cost (normalizedAlignment u v) K

/-- On unit carriers the unchanged CLR drift is exactly its phase-cosine specialization. -/
theorem clrDrift_normalized_unitVec (eta cost K phi psi : ℝ) :
    clrDrift eta cost (normalizedAlignment (unitVec phi) (unitVec psi)) K =
      clrDrift eta cost (Real.cos (phi - psi)) K := by
  rw [normalizedAlignment_unitVec]

/-- The same exact unit-slice reduction for the scalar von-Mises potential. -/
theorem vonMisesPotential_normalized_unitVec (eta cost K phi psi : ℝ) :
    vonMisesPotential eta cost (normalizedAlignment (unitVec phi) (unitVec psi)) K =
      vonMisesPotential eta cost (Real.cos (phi - psi)) K := by
  rw [normalizedAlignment_unitVec]

theorem slQuarterTurn_unitVec_inner_difference (phi psi : ℝ) :
    inner ℝ (slQuarterTurn (unitVec phi)) (unitVec psi - unitVec phi) =
      Real.sin (psi - phi) := by
  rw [PiLp.inner_apply, Fin.sum_univ_two]
  simp [slQuarterTurn, unitVec, RCLike.inner_apply, Real.sin_sub]
  ring

/-- A common fixed-radius carrier.  This is an algebraic slice, not an invariance claim. -/
noncomputable def fixedRadiusCarrier {n : ℕ} (r : ℝ) (phi : EuclideanSpace ℝ (Fin n))
    (i : Fin n) : SLPlane :=
  r • unitVec (phi i)

/-- Tangential projection of the reciprocal diffusive coupling at fixed radius. -/
noncomputable def fixedRadiusProjectedComponent {n : ℕ} (K : Fin n → Fin n → ℝ)
    (r : ℝ) (phi : EuclideanSpace ℝ (Fin n)) (i : Fin n) : ℝ :=
  (1 / r) * inner ℝ (slQuarterTurn (unitVec (phi i)))
    (∑ j : Fin n, symPart K i j •
      (fixedRadiusCarrier r phi j - fixedRadiusCarrier r phi i))

/-- Termwise projection gives the existing directly oriented phase component. -/
theorem fixedRadiusProjectedComponent_eq_directPhaseComponent_symPart
    {n : ℕ} (K : Fin n → Fin n → ℝ) (r : ℝ) (hr : r ≠ 0)
    (phi : EuclideanSpace ℝ (Fin n)) (i : Fin n) :
    fixedRadiusProjectedComponent K r phi i =
      directPhaseComponent (symPart K) i phi := by
  classical
  simp only [fixedRadiusProjectedComponent, inner_sum, fixedRadiusCarrier, smul_sub,
    directPhaseComponent]
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [inner_sub_right]
  simp only [smul_smul, real_inner_smul_right]
  have hgeom := slQuarterTurn_unitVec_inner_difference (phi i) (phi j)
  rw [inner_sub_right] at hgeom
  rw [← hgeom]
  field_simp

/-- The complete projected reciprocal field assembled from its coordinates. -/
noncomputable def fixedRadiusProjectedFlow {n : ℕ} (K : Fin n → Fin n → ℝ)
    (r : ℝ) (phi : EuclideanSpace ℝ (Fin n)) : EuclideanSpace ℝ (Fin n) :=
  ∑ i : Fin n, (fixedRadiusProjectedComponent K r phi i) •
    EuclideanSpace.single i (1 : ℝ)

theorem fixedRadiusProjectedFlow_eq_directNonreciprocalFlow_symPart
    {n : ℕ} (K : Fin n → Fin n → ℝ) (r : ℝ) (hr : 0 < r)
    (phi : EuclideanSpace ℝ (Fin n)) :
    fixedRadiusProjectedFlow K r phi = directNonreciprocalFlow (symPart K) phi := by
  classical
  simp only [fixedRadiusProjectedFlow, directNonreciprocalFlow]
  apply Finset.sum_congr rfl
  intro i _
  rw [fixedRadiusProjectedComponent_eq_directPhaseComponent_symPart K r (ne_of_gt hr)]

/-- Exact common-radius phase reduction, retaining the existing ordered-energy factor `-1/2`. -/
theorem fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad
    {n : ℕ} (K : Fin n → Fin n → ℝ) (r : ℝ) (hr : 0 < r)
    (phi : EuclideanSpace ℝ (Fin n)) :
    fixedRadiusProjectedFlow K r phi = (-1 / 2 : ℝ) • kuramotoGrad K phi := by
  rw [fixedRadiusProjectedFlow_eq_directNonreciprocalFlow_symPart K r hr]
  exact directNonreciprocalFlow_symPart_eq_neg_half_kuramotoGrad K phi

theorem unitRadiusProjectedFlow_eq_neg_half_kuramotoGrad
    {n : ℕ} (K : Fin n → Fin n → ℝ) (phi : EuclideanSpace ℝ (Fin n)) :
    fixedRadiusProjectedFlow K 1 phi = (-1 / 2 : ℝ) • kuramotoGrad K phi :=
  fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad K 1 (by norm_num) phi

/-! ### Registry nodes — exact finite Stuart–Landau/CLR seam, with scope fences. -/

def node_slPotential_hasGradientAt : NodeMeta :=
  { decl := ``slPotential_hasGradientAt, rung := 0, kind := .proven, root := .unrooted,
    title := "STUART–LANDAU RECIPROCAL POTENTIAL: the frozen radial plus ordered-pair 1/4 coupling potential has exactly the declared Euclidean gradient; SCOPE: finite Cartesian field identity only — no convergence, stability, or invariant-slice claim",
    paper := "LMFORMAL-0020; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §2" }

def node_slFlow_eq_neg_grad_add_residuals : NodeMeta :=
  { decl := ``slFlow_eq_neg_grad_add_residuals, rung := 0, kind := .proven, root := .unrooted,
    title := "STUART–LANDAU GRADIENT/CURRENT SPLIT: full finite Cartesian flow equals negative reciprocal gradient plus exact rotational and antisymmetric directed residuals; SCOPE: pointwise decomposition, not a joint potential or descent theorem",
    paper := "LMFORMAL-0020; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §2" }

def node_slFlow_eq_neg_grad_of_symmetric : NodeMeta :=
  { decl := ``slFlow_eq_neg_grad_of_symmetric, rung := 0, kind := .proven, root := .unrooted,
    title := "RECIPROCAL ZERO-RESIDUAL SLICE: symmetric coupling with omega=c=0 reduces the declared finite Stuart–Landau field exactly to Euclidean gradient flow; SCOPE: vector-field identity only",
    paper := "LMFORMAL-0020; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §2" }

def node_slJ_xAxis_one_site : NodeMeta :=
  { decl := ``slJ_xAxis_one_site, rung := 0, kind := .proven, root := .unrooted,
    title := "STUART–LANDAU ROTATION SIGN: the one-site Cartesian x-axis carrier satisfies J(1,0)=(0,1); SCOPE: finite convention witness preventing silent sign reversal",
    paper := "LMFORMAL-0020; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §2 hostile control" }

def node_normalizedAlignment_unitVec : NodeMeta :=
  { decl := ``normalizedAlignment_unitVec, rung := 0, kind := .proven, root := .unrooted,
    title := "NORMALIZED CARTESIAN ALIGNMENT: unit planar carriers reduce exactly to cos(phi-psi); SCOPE: normalized nonzero-carrier observable, not amplitude-weighted coherence or a learned CLR law",
    paper := "LMFORMAL-0020; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §3" }

def node_amplitudeWeighted_plane_off_unit_witness : NodeMeta :=
  { decl := ``amplitudeWeighted_plane_off_unit_witness, rung := 0, kind := .proven, root := .unrooted,
    title := "OFF-UNIT CLR BOUNDARY: an explicit planar witness separates amplitude-weighted coherence 4 from normalized alignment 1; SCOPE: prevents silent substitution of observables away from the unit slice",
    paper := "LMFORMAL-0020; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §3" }

def node_fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad : NodeMeta :=
  { decl := ``fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad, rung := 0, kind := .proven, root := .rooted,
    title := "FIXED-RADIUS PHASE PROJECTION: the reciprocal diffusive tangent projection equals (-1/2) times the ordered-energy Kuramoto gradient under positive common radius; SCOPE: projection identity, not invariant-manifold or full-system equivalence",
    paper := "LMFORMAL-0020; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §4" }

end Foundation.Rung0
