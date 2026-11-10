/-
Rung 0 (mathematics the program uses; DESIGN 11.219, 11.220) — THE COVARIANCE OF A THERMAL STATE IS A METRIC ON ITS
COUPLINGS: ITS FORM IS A VARIANCE, AN ENTRY IS A RESPONSE, AND PIECES THAT SHARE NOTHING DO NOT SEE EACH OTHER, SO A
TREE'S METRIC HAS NO ENTRY BETWEEN TWO DIFFERENT BONDS AT ANY TEMPERATURE. TAKING ONE UNIT OUT SPLITS THE METRIC IN
TWO: THE UNIT'S OWN FLUCTUATION IN THE FIELD OF THE REST, AND THE REST WITH THE UNIT SUMMED OUT.

WHY. A thermal state with energy `u` weights a configuration `i` by `exp (β * u i)`. When the energy is a sum of terms,
one for each coupling, `u i = ∑ e, θ e * A e i`, the table of covariances `gibbsCov β u (A e) (A f)` is the Fisher
information of the family of states in the couplings `θ`. DESIGN 11.219 reads that table as a metric on the space of
couplings: its entry between bonds `e` and `f` is what a small write on bond `f` does to the coherence read at bond `e`.
That entry studies the metric's dimension and curvature by number. This file proves the parts that hold for every
finite thermal state.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `gibbsMetric_form_eq`, `gibbsMetric_form_nonneg` (THE TABLE IS A METRIC): its quadratic form is the variance of the
  combined observable `∑ e, c e * A e`, so it is never negative.
* `gibbsResponse_hasDerivAt`, `gibbsMetric_response` (AN ENTRY IS A RESPONSE): the mean of one observable moves, when
  the couplings move along a direction `d`, at `β` times the metric applied to `d`.
* `gibbsCov_prod_cross`, `gibbsCov_prod_fst`, `gibbsCov_prod_snd` (PIECES THAT SHARE NOTHING): when a configuration is a
  pair and the energy is one term for each half, an observable of one half has covariance zero with an observable of
  the other, and the covariances inside a half are those of the half alone.
* `gibbsMeanOf_pi_prod`, `tree_metric_offdiag`, `tree_metric_diag` (A TREE): the same for any number of pieces. A tree
  written in its own coordinates has one free state for each bond, so its table has no entry between two different
  bonds, and the entry on one bond is that bond's own covariance.
* `gibbsMeanOf_unit_out`, `gibbsCov_unit_out`, `gibbsCov_unit_out_ge`, `gibbsCov_unit_out_fst` (TAKING A UNIT OUT):
  when a configuration is a pair (the rest, one unit) with any energy, a covariance over the whole is the mean of the
  unit's own covariance in the field the rest sets, plus the covariance, over the rest with the unit summed out, of
  the unit's two means. The rest with the unit summed out is the thermal state of `unitFree`, the logarithm of the
  unit's own sum of weights. So summing a unit out can only lose metric, and a bond that does not touch the unit
  meets every other bond through the unit's mean alone.

SCOPE.
* Everything is over a finite set of configurations, as in `FiniteTempEP.lean`, whose `gibbsMeanOf` and `gibbsCov` this
  file uses. The oscillators' phases are continuous; the finite statement is the same algebra.
* That a tree's energy is a sum of one term for each bond (the change of variables from phases to bond differences) is
  the reader's step, not a theorem here.
* The split by one unit is the law of total covariance (the chain rule of Fisher information). It is standard. It is
  here because DESIGN 11.220 reads it as the seed of the whole: a tree is the case where the unit is a leaf, and
  `TriangleSeed.lean` is the cold case, where the unit's free energy becomes one bond between its neighbours.
* No curvature is in this file. The triangle's exact geometry is `TriangleSeed.lean`; the curvature results of DESIGN
  11.219 are numbers, not theorems.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.FiniteTempEP

namespace Foundation.Rung0
open Foundation.Meta
open scoped BigOperators

section Metric

variable {ι : Type*} [Fintype ι] [Nonempty ι]

/-- The weights of a thermal state sum to a positive number. -/
theorem gibbsWeight_sum_pos (β : ℝ) (u : ι → ℝ) : 0 < ∑ i, Real.exp (β * u i) :=
  Finset.sum_pos (fun _ _ => Real.exp_pos _) Finset.univ_nonempty

omit [Nonempty ι] in
/-- The thermal mean of a sum is the sum of the means. -/
theorem gibbsMeanOf_add (β : ℝ) (u A B : ι → ℝ) :
    gibbsMeanOf β u (fun i => A i + B i) = gibbsMeanOf β u A + gibbsMeanOf β u B := by
  simp only [gibbsMeanOf]
  rw [← add_div]
  congr 1
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

omit [Nonempty ι] in
/-- A constant factor comes out of the thermal mean. -/
theorem gibbsMeanOf_smul (β c : ℝ) (u A : ι → ℝ) :
    gibbsMeanOf β u (fun i => c * A i) = c * gibbsMeanOf β u A := by
  simp only [gibbsMeanOf]
  rw [← mul_div_assoc, Finset.mul_sum]
  congr 1
  exact Finset.sum_congr rfl fun i _ => by ring

/-- The thermal mean of a constant is that constant. -/
theorem gibbsMeanOf_const (β c : ℝ) (u : ι → ℝ) : gibbsMeanOf β u (fun _ => c) = c := by
  have hZ := gibbsWeight_sum_pos β u
  simp only [gibbsMeanOf]
  rw [← Finset.mul_sum, mul_div_assoc, div_self hZ.ne', mul_one]

omit [Nonempty ι] in
/-- The covariance is additive in its first observable. -/
theorem gibbsCov_add_left (β : ℝ) (u A A' B : ι → ℝ) :
    gibbsCov β u (fun i => A i + A' i) B = gibbsCov β u A B + gibbsCov β u A' B := by
  simp only [gibbsCov]
  have h : (fun i => (A i + A' i) * B i) = fun i => A i * B i + A' i * B i := by
    funext i; ring
  rw [h, gibbsMeanOf_add, gibbsMeanOf_add]
  ring

omit [Nonempty ι] in
/-- A constant factor comes out of the covariance's first observable. -/
theorem gibbsCov_smul_left (β c : ℝ) (u A B : ι → ℝ) :
    gibbsCov β u (fun i => c * A i) B = c * gibbsCov β u A B := by
  simp only [gibbsCov]
  have h : (fun i => c * A i * B i) = fun i => c * (A i * B i) := by
    funext i; ring
  rw [h, gibbsMeanOf_smul, gibbsMeanOf_smul]
  ring

/-- A constant has covariance zero with every observable. -/
theorem gibbsCov_const_left (β c : ℝ) (u B : ι → ℝ) : gibbsCov β u (fun _ => c) B = 0 := by
  simp only [gibbsCov]
  rw [gibbsMeanOf_smul, gibbsMeanOf_const]
  ring

omit [Nonempty ι] in
/-- The covariance of a finite combination of observables with another observable. -/
theorem gibbsCov_sum_left {E : Type*} (s : Finset E) (β : ℝ) (u : ι → ℝ) (c : E → ℝ) (A : E → ι → ℝ)
    (B : ι → ℝ) :
    gibbsCov β u (fun i => ∑ e ∈ s, c e * A e i) B = ∑ e ∈ s, c e * gibbsCov β u (A e) B := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [gibbsCov, gibbsMeanOf]
  | insert a s ha ih =>
    simp only [Finset.sum_insert ha]
    rw [gibbsCov_add_left, gibbsCov_smul_left, ih]

/-- **A variance is never negative.** The covariance of an observable with itself is at least zero
(Cauchy and Schwarz, with the weights split into two square roots). -/
theorem gibbsCov_self_nonneg (β : ℝ) (u A : ι → ℝ) : 0 ≤ gibbsCov β u A A := by
  have hZ := gibbsWeight_sum_pos β u
  have hZne : (∑ i, Real.exp (β * u i)) ≠ 0 := hZ.ne'
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
    (fun i => A i * Real.sqrt (Real.exp (β * u i))) (fun i => Real.sqrt (Real.exp (β * u i)))
  have h1 : ∀ i, A i * Real.sqrt (Real.exp (β * u i)) * Real.sqrt (Real.exp (β * u i))
      = A i * Real.exp (β * u i) := fun i => by
    rw [mul_assoc, Real.mul_self_sqrt (Real.exp_pos _).le]
  have h2 : ∀ i, (A i * Real.sqrt (Real.exp (β * u i))) ^ 2 = A i * A i * Real.exp (β * u i) :=
    fun i => by rw [mul_pow, Real.sq_sqrt (Real.exp_pos _).le]; ring
  have h3 : ∀ i, Real.sqrt (Real.exp (β * u i)) ^ 2 = Real.exp (β * u i) :=
    fun i => Real.sq_sqrt (Real.exp_pos _).le
  simp only [h1, h2, h3] at hcs
  have hkey : gibbsCov β u A A
      = ((∑ i, A i * A i * Real.exp (β * u i)) * (∑ i, Real.exp (β * u i))
          - (∑ i, A i * Real.exp (β * u i)) ^ 2) / (∑ i, Real.exp (β * u i)) ^ 2 := by
    simp only [gibbsCov, gibbsMeanOf]
    field_simp
  rw [hkey]
  exact div_nonneg (sub_nonneg.mpr hcs) (sq_nonneg _)

omit [Nonempty ι] in
/-- **The table of covariances is a quadratic form of one observable.** For observables `A e` and weights `c e`,
the form `∑ e, ∑ f, c e * c f * Cov (A e) (A f)` is the variance of the combined observable `∑ e, c e * A e`. -/
theorem gibbsMetric_form_eq {E : Type*} [Fintype E] (β : ℝ) (u : ι → ℝ) (c : E → ℝ) (A : E → ι → ℝ) :
    ∑ e, ∑ f, c e * c f * gibbsCov β u (A e) (A f)
      = gibbsCov β u (fun i => ∑ e, c e * A e i) (fun i => ∑ e, c e * A e i) := by
  rw [gibbsCov_sum_left]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [gibbsCov_symm β u (A e) (fun i => ∑ f, c f * A f i), gibbsCov_sum_left, Finset.mul_sum]
  refine Finset.sum_congr rfl fun f _ => ?_
  rw [gibbsCov_symm β u (A f) (A e)]
  ring

/-- **The table of covariances is a metric.** Its quadratic form is never negative, in any direction `c` of the
space of couplings. -/
theorem gibbsMetric_form_nonneg {E : Type*} [Fintype E] (β : ℝ) (u : ι → ℝ) (c : E → ℝ) (A : E → ι → ℝ) :
    0 ≤ ∑ e, ∑ f, c e * c f * gibbsCov β u (A e) (A f) := by
  rw [gibbsMetric_form_eq]
  exact gibbsCov_self_nonneg β u _

/-- **An entry of the metric is a response.** Raise the strength `s` of a term `B` in the energy: the mean of any
observable `A` moves at the rate `β * Cov (A, B)`. A small write on one coupling changes what is read at another
by their covariance. -/
theorem gibbsResponse_hasDerivAt (β : ℝ) (u A B : ι → ℝ) (t : ℝ) :
    HasDerivAt (fun s => gibbsMeanOf β (fun i => u i + s * B i) A)
      (β * gibbsCov β (fun i => u i + t * B i) A B) t := by
  have hu : ∀ i, HasDerivAt (fun s : ℝ => u i + s * B i) (B i) t := fun i => by
    have h := ((hasDerivAt_id t).mul_const (B i)).const_add (u i)
    simpa using h
  exact gibbsLossGrad_hasDerivAt β (fun s i => u i + s * B i) B A t hu

/-- **The response along a direction of coupling space.** With the energy `∑ e, θ e * A e` and the couplings moved
along `d`, the mean of `A e₀` moves at the rate `β * ∑ f, d f * Cov (A e₀, A f)`: the row `e₀` of the metric applied
to the direction. -/
theorem gibbsMetric_response {E : Type*} [Fintype E] (β : ℝ) (A : E → ι → ℝ) (θ d : E → ℝ) (e₀ : E) (t : ℝ) :
    HasDerivAt (fun s => gibbsMeanOf β (fun i => ∑ e, (θ e + s * d e) * A e i) (A e₀))
      (β * ∑ f, d f * gibbsCov β (fun i => ∑ e, (θ e + t * d e) * A e i) (A e₀) (A f)) t := by
  have hu : ∀ i, HasDerivAt (fun s : ℝ => ∑ e, (θ e + s * d e) * A e i) (∑ e, d e * A e i) t := by
    intro i
    refine HasDerivAt.fun_sum fun e _ => ?_
    have h := (((hasDerivAt_id t).mul_const (d e)).const_add (θ e)).mul_const (A e i)
    simpa using h
  have h := gibbsLossGrad_hasDerivAt β (fun s i => ∑ e, (θ e + s * d e) * A e i)
    (fun i => ∑ e, d e * A e i) (A e₀) t hu
  have hc : gibbsCov β (fun i => ∑ e, (θ e + t * d e) * A e i) (A e₀) (fun i => ∑ e, d e * A e i)
      = ∑ f, d f * gibbsCov β (fun i => ∑ e, (θ e + t * d e) * A e i) (A e₀) (A f) := by
    rw [gibbsCov_symm, gibbsCov_sum_left]
    exact Finset.sum_congr rfl fun f _ => by rw [gibbsCov_symm]
  rw [← hc]
  exact h

omit [Nonempty ι] in
/-- The thermal mean of a difference is the difference of the means. -/
theorem gibbsMeanOf_sub (β : ℝ) (u A B : ι → ℝ) :
    gibbsMeanOf β u (fun i => A i - B i) = gibbsMeanOf β u A - gibbsMeanOf β u B := by
  simp only [gibbsMeanOf]
  rw [← sub_div]
  congr 1
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

omit [Nonempty ι] in
/-- The thermal mean of an observable that is never negative is not negative. -/
theorem gibbsMeanOf_nonneg (β : ℝ) (u A : ι → ℝ) (hA : ∀ i, 0 ≤ A i) : 0 ≤ gibbsMeanOf β u A :=
  div_nonneg (Finset.sum_nonneg fun i _ => mul_nonneg (hA i) (Real.exp_pos _).le)
    (Finset.sum_nonneg fun _ _ => (Real.exp_pos _).le)

end Metric

section Product

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- The energy of two pieces that share nothing: the configuration is a pair, and the energy is one term for each
half. -/
def sumEnergy (u₁ : ι → ℝ) (u₂ : κ → ℝ) : ι × κ → ℝ := fun p => u₁ p.1 + u₂ p.2

/-- **The mean of a product of one observable from each half is the product of the means.** -/
theorem gibbsMeanOf_prod_mul (β : ℝ) (u₁ : ι → ℝ) (u₂ : κ → ℝ) (A : ι → ℝ) (B : κ → ℝ) :
    gibbsMeanOf β (sumEnergy u₁ u₂) (fun p => A p.1 * B p.2)
      = gibbsMeanOf β u₁ A * gibbsMeanOf β u₂ B := by
  have hw : ∀ p : ι × κ, Real.exp (β * (u₁ p.1 + u₂ p.2))
      = Real.exp (β * u₁ p.1) * Real.exp (β * u₂ p.2) := fun p => by
    rw [mul_add, Real.exp_add]
  simp only [gibbsMeanOf, sumEnergy, hw]
  rw [div_mul_div_comm, Fintype.sum_mul_sum, Fintype.sum_mul_sum]
  simp only [Fintype.sum_prod_type]
  congr 1
  exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

/-- An observable of the first half has the mean it has in the first half alone. -/
theorem gibbsMeanOf_prod_fst [Nonempty κ] (β : ℝ) (u₁ : ι → ℝ) (u₂ : κ → ℝ) (A : ι → ℝ) :
    gibbsMeanOf β (sumEnergy u₁ u₂) (fun p => A p.1) = gibbsMeanOf β u₁ A := by
  have h := gibbsMeanOf_prod_mul β u₁ u₂ A (fun _ => 1)
  rw [gibbsMeanOf_const, mul_one] at h
  simpa using h

/-- An observable of the second half has the mean it has in the second half alone. -/
theorem gibbsMeanOf_prod_snd [Nonempty ι] (β : ℝ) (u₁ : ι → ℝ) (u₂ : κ → ℝ) (B : κ → ℝ) :
    gibbsMeanOf β (sumEnergy u₁ u₂) (fun p => B p.2) = gibbsMeanOf β u₂ B := by
  have h := gibbsMeanOf_prod_mul β u₁ u₂ (fun _ => 1) B
  rw [gibbsMeanOf_const, one_mul] at h
  simpa using h

/-- **Pieces that share nothing do not see each other.** An observable of one half has covariance zero with an
observable of the other half, at every temperature. The metric has no entry between the two pieces. -/
theorem gibbsCov_prod_cross [Nonempty ι] [Nonempty κ] (β : ℝ) (u₁ : ι → ℝ) (u₂ : κ → ℝ) (A : ι → ℝ)
    (B : κ → ℝ) :
    gibbsCov β (sumEnergy u₁ u₂) (fun p => A p.1) (fun p => B p.2) = 0 := by
  simp only [gibbsCov]
  rw [gibbsMeanOf_prod_mul, gibbsMeanOf_prod_fst, gibbsMeanOf_prod_snd]
  ring

/-- **Attaching a second piece changes nothing inside the first.** The covariance of two observables of the first
half is the covariance they have in the first half alone. -/
theorem gibbsCov_prod_fst [Nonempty κ] (β : ℝ) (u₁ : ι → ℝ) (u₂ : κ → ℝ) (A A' : ι → ℝ) :
    gibbsCov β (sumEnergy u₁ u₂) (fun p => A p.1) (fun p => A' p.1) = gibbsCov β u₁ A A' := by
  simp only [gibbsCov]
  rw [gibbsMeanOf_prod_fst β u₁ u₂ (fun i => A i * A' i), gibbsMeanOf_prod_fst, gibbsMeanOf_prod_fst]

/-- The same for the second half. -/
theorem gibbsCov_prod_snd [Nonempty ι] (β : ℝ) (u₁ : ι → ℝ) (u₂ : κ → ℝ) (B B' : κ → ℝ) :
    gibbsCov β (sumEnergy u₁ u₂) (fun p => B p.2) (fun p => B' p.2) = gibbsCov β u₂ B B' := by
  simp only [gibbsCov]
  rw [gibbsMeanOf_prod_snd β u₁ u₂ (fun j => B j * B' j), gibbsMeanOf_prod_snd, gibbsMeanOf_prod_snd]

end Product

section Tree

variable {E : Type*} [Fintype E] [DecidableEq E] {S : Type*} [Fintype S]

/-- The energy of a tree in its own coordinates. A tree with one unit held fixed is described by the state of each
of its bonds, and its energy is one term for each bond, a function of that bond's state alone. -/
def bondEnergy (u : E → S → ℝ) : (E → S) → ℝ := fun x => ∑ e, u e (x e)

/-- **The mean of a product of one observable for each bond is the product of the bonds' own means.** -/
theorem gibbsMeanOf_pi_prod (β : ℝ) (u F : E → S → ℝ) :
    gibbsMeanOf β (bondEnergy u) (fun x => ∏ e, F e (x e)) = ∏ e, gibbsMeanOf β (u e) (F e) := by
  simp only [gibbsMeanOf, bondEnergy]
  rw [Finset.prod_div_distrib, Fintype.prod_sum, Fintype.prod_sum]
  congr 1
  · refine Finset.sum_congr rfl fun x _ => ?_
    rw [Finset.mul_sum, Real.exp_sum, ← Finset.prod_mul_distrib]
  · refine Finset.sum_congr rfl fun x _ => ?_
    rw [Finset.mul_sum, Real.exp_sum]

variable [Nonempty S]

/-- An observable of one bond has the mean it has in that bond alone. -/
theorem gibbsMeanOf_pi_single (β : ℝ) (u : E → S → ℝ) (e : E) (A : S → ℝ) :
    gibbsMeanOf β (bondEnergy u) (fun x => A (x e)) = gibbsMeanOf β (u e) A := by
  have h := gibbsMeanOf_pi_prod β u (fun e' => if e' = e then A else fun _ => 1)
  have h1 : (fun x : E → S => ∏ e', (if e' = e then A else fun _ => 1) (x e')) = fun x => A (x e) := by
    funext x
    rw [Fintype.prod_eq_single e (fun e' he' => by simp [he'])]
    simp
  have h2 : ∏ e', gibbsMeanOf β (u e') (if e' = e then A else fun _ => 1) = gibbsMeanOf β (u e) A := by
    rw [Fintype.prod_eq_single e (fun e' he' => by simp [he', gibbsMeanOf_const])]
    simp
  rw [h1, h2] at h
  exact h

/-- The mean of a product of observables of two different bonds is the product of their means. -/
theorem gibbsMeanOf_pi_pair (β : ℝ) (u : E → S → ℝ) {e f : E} (hef : e ≠ f) (A B : S → ℝ) :
    gibbsMeanOf β (bondEnergy u) (fun x => A (x e) * B (x f))
      = gibbsMeanOf β (u e) A * gibbsMeanOf β (u f) B := by
  have h := gibbsMeanOf_pi_prod β u (fun e' => if e' = e then A else if e' = f then B else fun _ => 1)
  have h1 : (fun x : E → S => ∏ e', (if e' = e then A else if e' = f then B else fun _ => 1) (x e'))
      = fun x => A (x e) * B (x f) := by
    funext x
    rw [Fintype.prod_eq_mul e f hef (fun e' he' => by simp [he'.1, he'.2])]
    simp [hef.symm]
  have h2 : ∏ e', gibbsMeanOf β (u e') (if e' = e then A else if e' = f then B else fun _ => 1)
      = gibbsMeanOf β (u e) A * gibbsMeanOf β (u f) B := by
    rw [Fintype.prod_eq_mul e f hef (fun e' he' => by simp [he'.1, he'.2, gibbsMeanOf_const])]
    simp [hef.symm]
  rw [h1, h2] at h
  exact h

/-- **A tree's metric has no entry between two different bonds, at any temperature.** -/
theorem tree_metric_offdiag (β : ℝ) (u : E → S → ℝ) {e f : E} (hef : e ≠ f) (A B : S → ℝ) :
    gibbsCov β (bondEnergy u) (fun x => A (x e)) (fun x => B (x f)) = 0 := by
  simp only [gibbsCov]
  rw [gibbsMeanOf_pi_pair β u hef, gibbsMeanOf_pi_single, gibbsMeanOf_pi_single]
  ring

/-- **A tree's metric on one bond is that bond's own covariance.** With `tree_metric_offdiag`: in its own
coordinates a tree's metric is diagonal, and each diagonal entry depends on that bond's coupling alone. -/
theorem tree_metric_diag (β : ℝ) (u : E → S → ℝ) (e : E) (A B : S → ℝ) :
    gibbsCov β (bondEnergy u) (fun x => A (x e)) (fun x => B (x e)) = gibbsCov β (u e) A B := by
  simp only [gibbsCov]
  rw [gibbsMeanOf_pi_single β u e (fun s => A s * B s), gibbsMeanOf_pi_single, gibbsMeanOf_pi_single]

end Tree

section UnitOut

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- What the rest feels of one unit: the logarithm of the unit's own sum of weights, in the field the rest sets. With
the unit summed out, the rest is the thermal state of this energy at `β = 1`. -/
noncomputable def unitFree (β : ℝ) (u : ι × κ → ℝ) (z : ι) : ℝ := Real.log (∑ v, Real.exp (β * u (z, v)))

/-- The unit's own mean of an observable, in the field the rest sets. -/
noncomputable def unitMean (β : ℝ) (u A : ι × κ → ℝ) (z : ι) : ℝ :=
  gibbsMeanOf β (fun v => u (z, v)) (fun v => A (z, v))

/-- The unit's own covariance of two observables, in the field the rest sets. -/
noncomputable def unitCov (β : ℝ) (u A B : ι × κ → ℝ) (z : ι) : ℝ :=
  gibbsCov β (fun v => u (z, v)) (fun v => A (z, v)) (fun v => B (z, v))

omit [Fintype ι] in
/-- The weight the rest gives a configuration, once the unit is summed out. -/
theorem unitFree_exp [Nonempty κ] (β : ℝ) (u : ι × κ → ℝ) (z : ι) :
    Real.exp (1 * unitFree β u z) = ∑ v, Real.exp (β * u (z, v)) := by
  rw [one_mul, unitFree, Real.exp_log (gibbsWeight_sum_pos β fun v => u (z, v))]

/-- **Taking a unit out: means.** A mean over the whole is the mean, over the rest with the unit summed out, of the
unit's own mean in the field the rest sets. -/
theorem gibbsMeanOf_unit_out [Nonempty κ] (β : ℝ) (u A : ι × κ → ℝ) :
    gibbsMeanOf β u A = gibbsMeanOf 1 (unitFree β u) (unitMean β u A) := by
  have hnum : ∑ z, unitMean β u A z * Real.exp (1 * unitFree β u z) = ∑ p, A p * Real.exp (β * u p) := by
    rw [Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun z _ => ?_
    have hW := gibbsWeight_sum_pos β fun v => u (z, v)
    rw [unitFree_exp]
    exact div_mul_cancel₀ _ hW.ne'
  have hden : ∑ z, Real.exp (1 * unitFree β u z) = ∑ p, Real.exp (β * u p) := by
    rw [Fintype.sum_prod_type]
    exact Finset.sum_congr rfl fun z _ => unitFree_exp β u z
  simp only [gibbsMeanOf]
  rw [hnum, hden]

/-- **Taking a unit out: the metric splits in two.** A covariance over the whole is the mean of the unit's own
covariance in the field the rest sets, plus the covariance, over the rest with the unit summed out, of the unit's two
means. -/
theorem gibbsCov_unit_out [Nonempty κ] (β : ℝ) (u A B : ι × κ → ℝ) :
    gibbsCov β u A B
      = gibbsMeanOf 1 (unitFree β u) (unitCov β u A B)
        + gibbsCov 1 (unitFree β u) (unitMean β u A) (unitMean β u B) := by
  have hcov : unitCov β u A B
      = fun z => unitMean β u (fun p => A p * B p) z - unitMean β u A z * unitMean β u B z := rfl
  rw [hcov, gibbsMeanOf_sub, gibbsCov, gibbsCov, gibbsMeanOf_unit_out β u (fun p => A p * B p),
    gibbsMeanOf_unit_out β u A, gibbsMeanOf_unit_out β u B]
  ring

omit [Fintype ι] in
/-- The unit's own part is a variance at every configuration of the rest. -/
theorem unitCov_self_nonneg [Nonempty κ] (β : ℝ) (u A : ι × κ → ℝ) (z : ι) : 0 ≤ unitCov β u A A z :=
  gibbsCov_self_nonneg β _ _

/-- **Summing a unit out can only lose metric.** The variance of an observable over the whole is at least the
variance, over the rest, of the unit's mean of it. -/
theorem gibbsCov_unit_out_ge [Nonempty κ] (β : ℝ) (u A : ι × κ → ℝ) :
    gibbsCov 1 (unitFree β u) (unitMean β u A) (unitMean β u A) ≤ gibbsCov β u A A := by
  rw [gibbsCov_unit_out β u A A]
  linarith [gibbsMeanOf_nonneg 1 (unitFree β u) (unitCov β u A A) (unitCov_self_nonneg β u A)]

/-- **A bond that does not touch the unit.** Its entry with any other observable is the rest's covariance of it with
the unit's mean of the other: the unit's own fluctuation adds nothing. -/
theorem gibbsCov_unit_out_fst [Nonempty ι] [Nonempty κ] (β : ℝ) (u : ι × κ → ℝ) (A : ι → ℝ) (B : ι × κ → ℝ) :
    gibbsCov β u (fun p => A p.1) B = gibbsCov 1 (unitFree β u) A (unitMean β u B) := by
  have h1 : unitCov β u (fun p => A p.1) B = fun _ => 0 :=
    funext fun z => gibbsCov_const_left β (A z) (fun v => u (z, v)) (fun v => B (z, v))
  have h2 : unitMean β u (fun p => A p.1) = A :=
    funext fun z => gibbsMeanOf_const β (A z) (fun v => u (z, v))
  rw [gibbsCov_unit_out, h1, h2, gibbsMeanOf_const, zero_add]

end UnitOut

/-! ## Registry nodes -/

def node_gibbsCov_self_nonneg : NodeMeta :=
  { decl := ``gibbsCov_self_nonneg, rung := 0, kind := .proven, root := .mathematics,
    title := "In a finite thermal state the covariance of an observable with itself is never negative",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.219, 11.220" }

def node_gibbsMetric_form_eq : NodeMeta :=
  { decl := ``gibbsMetric_form_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "The table of covariances of the coupling terms, as a quadratic form, is the variance of one combined observable",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.219, 11.220" }

def node_gibbsMetric_form_nonneg : NodeMeta :=
  { decl := ``gibbsMetric_form_nonneg, rung := 0, kind := .proven, root := .mathematics,
    title := "The table of covariances of the coupling terms is a metric on coupling space: its quadratic form is never negative",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.219, 11.220" }

def node_gibbsResponse_hasDerivAt : NodeMeta :=
  { decl := ``gibbsResponse_hasDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "An entry of the metric is a response: raising one term of the energy moves the mean of any observable at the rate of their covariance",
    paper := "GibbsMetric.lean (on FiniteTempEP.gibbsLossGrad_hasDerivAt); v15/DESIGN.md 11.219, 11.220" }

def node_gibbsMetric_response : NodeMeta :=
  { decl := ``gibbsMetric_response, rung := 0, kind := .proven, root := .mathematics,
    title := "Moving the couplings along a direction moves the mean read at one coupling by that coupling's row of the metric applied to the direction",
    paper := "GibbsMetric.lean (on FiniteTempEP.gibbsLossGrad_hasDerivAt); v15/DESIGN.md 11.219, 11.220" }

def node_gibbsCov_prod_cross : NodeMeta :=
  { decl := ``gibbsCov_prod_cross, rung := 0, kind := .proven, root := .mathematics,
    title := "Two pieces that share nothing: an observable of one has covariance zero with an observable of the other, at every temperature",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.219, 11.220" }

def node_gibbsCov_prod_fst : NodeMeta :=
  { decl := ``gibbsCov_prod_fst, rung := 0, kind := .proven, root := .mathematics,
    title := "Attaching a second piece that shares nothing leaves the covariances inside the first piece unchanged",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.219, 11.220" }

def node_gibbsMeanOf_pi_prod : NodeMeta :=
  { decl := ``gibbsMeanOf_pi_prod, rung := 0, kind := .proven, root := .mathematics,
    title := "When the energy is one term for each bond, the mean of a product of one observable for each bond is the product of the bonds' own means",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tree_metric_offdiag : NodeMeta :=
  { decl := ``tree_metric_offdiag, rung := 0, kind := .proven, root := .mathematics,
    title := "A tree in its own coordinates: the metric has no entry between two different bonds, at any temperature",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.219, 11.220" }

def node_tree_metric_diag : NodeMeta :=
  { decl := ``tree_metric_diag, rung := 0, kind := .proven, root := .mathematics,
    title := "A tree in its own coordinates: the metric on one bond is that bond's own covariance, a function of that bond alone",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.219, 11.220" }

def node_gibbsMeanOf_unit_out : NodeMeta :=
  { decl := ``gibbsMeanOf_unit_out, rung := 0, kind := .proven, root := .mathematics,
    title := "Taking a unit out: a mean over the whole is the rest's mean of the unit's own mean in the field the rest sets",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.220" }

def node_gibbsCov_unit_out : NodeMeta :=
  { decl := ``gibbsCov_unit_out, rung := 0, kind := .proven, root := .mathematics,
    title := "Taking a unit out splits the metric in two: the mean of the unit's own covariance, plus the rest's covariance of the unit's means",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.220" }

def node_gibbsCov_unit_out_ge : NodeMeta :=
  { decl := ``gibbsCov_unit_out_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "Summing a unit out can only lose metric: the whole's variance is at least the rest's variance of the unit's mean",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.220" }

def node_gibbsCov_unit_out_fst : NodeMeta :=
  { decl := ``gibbsCov_unit_out_fst, rung := 0, kind := .proven, root := .mathematics,
    title := "A bond that does not touch the unit meets any other bond through the unit's mean alone",
    paper := "GibbsMetric.lean; v15/DESIGN.md 11.220" }

end Foundation.Rung0

#print axioms Foundation.Rung0.gibbsMetric_form_nonneg
#print axioms Foundation.Rung0.gibbsMetric_response
#print axioms Foundation.Rung0.gibbsCov_prod_cross
#print axioms Foundation.Rung0.gibbsCov_prod_fst
#print axioms Foundation.Rung0.tree_metric_offdiag
#print axioms Foundation.Rung0.tree_metric_diag
#print axioms Foundation.Rung0.gibbsCov_unit_out
#print axioms Foundation.Rung0.gibbsCov_unit_out_ge
#print axioms Foundation.Rung0.gibbsCov_unit_out_fst
