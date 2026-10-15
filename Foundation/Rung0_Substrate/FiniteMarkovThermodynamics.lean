import Mathlib
import Foundation.Meta

/-!
# Finite-state stochastic thermodynamics

This module supplies the probability-dynamics kernel missing from Foundation's existing
finite Gibbs identities.  It works on a finite, strictly positive distribution and a finite
continuous-time jump-rate family with strictly positive off-diagonal rates.  The strict-support
restriction keeps every logarithmic force honest; sparse reversible supports are a later extension.

The main derived result is not an assumed entropy sign.  Each oriented edge contributes

`(pᵢ qᵢⱼ - pⱼ qⱼᵢ) * (log (pᵢ qᵢⱼ) - log (pⱼ qⱼᵢ)) >= 0`,

because `log` is strictly monotone.  Summing the edge contributions proves nonnegative mean
entropy production.  Detailed balance is represented separately and implies stationarity.

The module also defines Shannon entropy and relative entropy and proves finite KL
nonnegativity directly from `log x <= x - 1`.  It does not claim that a Python runtime, a noisy
oscillator integrator, or a physical reservoir realizes these rates.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace FiniteMarkovThermodynamics

variable {ι : Type*} [Fintype ι]

/-- A normalized finite probability distribution with full support. -/
structure StrictProbabilityDistribution (ι : Type*) [Fintype ι] where
  probability : ι -> ℝ
  positive : forall i, 0 < probability i
  total : (∑ i, probability i) = 1

namespace StrictProbabilityDistribution

/-- Expectation of a finite observable. -/
def mean (p : StrictProbabilityDistribution ι) (observable : ι -> ℝ) : ℝ :=
  ∑ i, p.probability i * observable i

/-- Shannon entropy in natural units (`k_B = 1`). -/
noncomputable def shannonEntropy (p : StrictProbabilityDistribution ι) : ℝ :=
  -(∑ i, p.probability i * Real.log (p.probability i))

/-- Kullback--Leibler divergence `D(p || reference)` in natural units. -/
noncomputable def relativeEntropy
    (p reference : StrictProbabilityDistribution ι) : ℝ :=
  ∑ i, p.probability i *
    Real.log (p.probability i / reference.probability i)

theorem relativeEntropy_self (p : StrictProbabilityDistribution ι) :
    relativeEntropy p p = 0 := by
  unfold relativeEntropy
  apply Finset.sum_eq_zero
  intro i _
  rw [div_self (ne_of_gt (p.positive i)), Real.log_one, mul_zero]

/-- Finite Gibbs inequality.  This is proved from the scalar tangent bound
`log x <= x - 1`; no entropy sign is stored in the distribution. -/
theorem relativeEntropy_nonnegative
    (p reference : StrictProbabilityDistribution ι) :
    0 <= relativeEntropy p reference := by
  have hterm : forall i,
      p.probability i - reference.probability i <=
        p.probability i *
          Real.log (p.probability i / reference.probability i) := by
    intro i
    have hp : 0 < p.probability i := p.positive i
    have hr : 0 < reference.probability i := reference.positive i
    have hlog := Real.log_le_sub_one_of_pos (div_pos hr hp)
    have hmul := mul_le_mul_of_nonneg_left hlog hp.le
    have hreverseLog :
        Real.log (reference.probability i / p.probability i) =
          -Real.log (p.probability i / reference.probability i) := by
      rw [Real.log_div (ne_of_gt hr) (ne_of_gt hp),
        Real.log_div (ne_of_gt hp) (ne_of_gt hr)]
      ring
    rw [hreverseLog] at hmul
    have hratio :
        p.probability i *
            (reference.probability i / p.probability i - 1) =
          reference.probability i - p.probability i := by
      field_simp
    rw [hratio] at hmul
    linarith
  calc
    0 = ∑ i, (p.probability i - reference.probability i) := by
      rw [Finset.sum_sub_distrib, p.total, reference.total, sub_self]
    _ <= ∑ i, p.probability i *
        Real.log (p.probability i / reference.probability i) :=
      Finset.sum_le_sum (fun i _ => hterm i)
    _ = relativeEntropy p reference := rfl

end StrictProbabilityDistribution

/-- A complete-support finite continuous-time jump-rate family.

The diagonal is zero and every off-diagonal transition rate is strictly positive.  A generator's
negative diagonal is represented by the explicit outflow term in `probabilityVelocity`. -/
structure StrictFiniteMarkovRates (ι : Type*) where
  rate : ι -> ι -> ℝ
  diagonal_zero : forall i, rate i i = 0
  offDiagonal_positive : forall i j, i ≠ j -> 0 < rate i j

namespace StrictFiniteMarkovRates

variable (rates : StrictFiniteMarkovRates ι)

/-- Forward-equation velocity: total inflow minus total outflow at a state. -/
def probabilityVelocity
    (p : StrictProbabilityDistribution ι) (i : ι) : ℝ :=
  ∑ j, (p.probability j * rates.rate j i -
    p.probability i * rates.rate i j)

/-- The master equation conserves total probability exactly. -/
theorem probabilityVelocity_total_zero
    (p : StrictProbabilityDistribution ι) :
    (∑ i, rates.probabilityVelocity p i) = 0 := by
  unfold probabilityVelocity
  rw [Finset.sum_comm]
  simp only [Finset.sum_sub_distrib]
  have hswap :
      (∑ x, ∑ x_1, p.probability x_1 * rates.rate x_1 x) =
        ∑ x, ∑ x_1, p.probability x * rates.rate x x_1 := by
    rw [Finset.sum_comm]
  rw [hswap, sub_self]

/-- Detailed balance of a nominated equilibrium distribution. -/
def DetailedBalance (equilibrium : StrictProbabilityDistribution ι) : Prop :=
  forall i j,
    equilibrium.probability i * rates.rate i j =
      equilibrium.probability j * rates.rate j i

/-- Detailed balance kills every probability current and therefore makes the equilibrium
distribution stationary under the master equation. -/
theorem stationary_of_detailedBalance
    (equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium) :
    forall i, rates.probabilityVelocity equilibrium i = 0 := by
  intro i
  unfold probabilityVelocity
  apply Finset.sum_eq_zero
  intro j _
  rw [hbalance j i]
  ring

/-- Oriented probability activity on an edge. -/
def edgeActivity (p : StrictProbabilityDistribution ι) (i j : ι) : ℝ :=
  p.probability i * rates.rate i j

theorem edgeActivity_positive
    (p : StrictProbabilityDistribution ι) {i j : ι} (hij : i ≠ j) :
    0 < rates.edgeActivity p i j :=
  mul_pos (p.positive i) (rates.offDiagonal_positive i j hij)

/-- Antisymmetric probability current. -/
def probabilityCurrent (p : StrictProbabilityDistribution ι) (i j : ι) : ℝ :=
  rates.edgeActivity p i j - rates.edgeActivity p j i

/-- Logarithmic thermodynamic force.  It is used only off the diagonal, where strict support
makes both activities positive. -/
noncomputable def thermodynamicForce
    (p : StrictProbabilityDistribution ι) (i j : ι) : ℝ :=
  Real.log (rates.edgeActivity p i j) -
    Real.log (rates.edgeActivity p j i)

variable [DecidableEq ι]

/-- One ordered edge's entropy-production contribution. -/
noncomputable def pairEntropyProduction
    (p : StrictProbabilityDistribution ι) (i j : ι) : ℝ :=
  if i = j then 0 else
    rates.probabilityCurrent p i j * rates.thermodynamicForce p i j

/-- The scalar monotonicity engine `(a-b)(log a-log b) >= 0`. -/
theorem pairEntropyProduction_nonnegative
    (p : StrictProbabilityDistribution ι) (i j : ι) :
    0 <= rates.pairEntropyProduction p i j := by
  by_cases hij : i = j
  · simp [pairEntropyProduction, hij]
  · rw [pairEntropyProduction, if_neg hij]
    let a := rates.edgeActivity p i j
    let b := rates.edgeActivity p j i
    have ha : 0 < a := rates.edgeActivity_positive p hij
    have hb : 0 < b := rates.edgeActivity_positive p (Ne.symm hij)
    have hloga : a ∈ Set.Ioi (0 : ℝ) := ha
    have hlogb : b ∈ Set.Ioi (0 : ℝ) := hb
    by_cases hab : a <= b
    · have hlog : Real.log a <= Real.log b :=
        Real.strictMonoOn_log.monotoneOn hloga hlogb hab
      exact mul_nonneg_of_nonpos_of_nonpos
        (sub_nonpos.mpr hab) (sub_nonpos.mpr hlog)
    · have hba : b <= a := le_of_not_ge hab
      have hlog : Real.log b <= Real.log a :=
        Real.strictMonoOn_log.monotoneOn hlogb hloga hba
      exact mul_nonneg (sub_nonneg.mpr hba) (sub_nonneg.mpr hlog)

/-- Mean entropy-production rate, with `1/2` correcting the double count of unoriented edges. -/
noncomputable def entropyProduction
    (p : StrictProbabilityDistribution ι) : ℝ :=
  (1 / 2 : ℝ) * ∑ i, ∑ j, rates.pairEntropyProduction p i j

/-- Finite-state second law: mean entropy production is nonnegative. -/
theorem entropyProduction_nonnegative
    (p : StrictProbabilityDistribution ι) :
    0 <= rates.entropyProduction p := by
  unfold entropyProduction
  apply mul_nonneg (by norm_num)
  exact Finset.sum_nonneg fun i _ =>
    Finset.sum_nonneg fun j _ => rates.pairEntropyProduction_nonnegative p i j

theorem pairEntropyProduction_eq_zero_iff
    (p : StrictProbabilityDistribution ι) {i j : ι} (hij : i ≠ j) :
    rates.pairEntropyProduction p i j = 0 ↔
      rates.edgeActivity p i j = rates.edgeActivity p j i := by
  rw [pairEntropyProduction, if_neg hij]
  constructor
  · intro hzero
    rcases mul_eq_zero.mp hzero with hcurrent | hforce
    · exact sub_eq_zero.mp hcurrent
    · have hlog :
          Real.log (rates.edgeActivity p i j) =
            Real.log (rates.edgeActivity p j i) := sub_eq_zero.mp hforce
      have ha := rates.edgeActivity_positive p hij
      have hb := rates.edgeActivity_positive p (Ne.symm hij)
      calc
        rates.edgeActivity p i j =
            Real.exp (Real.log (rates.edgeActivity p i j)) :=
          (Real.exp_log ha).symm
        _ = Real.exp (Real.log (rates.edgeActivity p j i)) := by rw [hlog]
        _ = rates.edgeActivity p j i := Real.exp_log hb
  · intro hequal
    unfold probabilityCurrent
    rw [hequal, sub_self, zero_mul]

/-- Equality case of the finite second law: total entropy production vanishes exactly when every
oriented edge activity is balanced by its reverse. -/
theorem entropyProduction_eq_zero_iff_edgeBalance
    (p : StrictProbabilityDistribution ι) :
    rates.entropyProduction p = 0 ↔
      forall i j, rates.edgeActivity p i j = rates.edgeActivity p j i := by
  constructor
  · intro hzero i j
    have hsum : (∑ i, ∑ j, rates.pairEntropyProduction p i j) = 0 := by
      unfold entropyProduction at hzero
      rcases mul_eq_zero.mp hzero with hhalf | hsum
      · norm_num at hhalf
      · exact hsum
    have houterNonnegative : forall i,
        0 <= ∑ j, rates.pairEntropyProduction p i j := fun i =>
      Finset.sum_nonneg fun j _ => rates.pairEntropyProduction_nonnegative p i j
    have hinner : forall i,
        (∑ j, rates.pairEntropyProduction p i j) = 0 :=
      fun i => (Finset.sum_eq_zero_iff_of_nonneg
        (fun i _ => houterNonnegative i)).mp hsum i (Finset.mem_univ i)
    have hpairs : forall i j, rates.pairEntropyProduction p i j = 0 := by
      intro a b
      exact (Finset.sum_eq_zero_iff_of_nonneg
        (fun j _ => rates.pairEntropyProduction_nonnegative p a j)).mp
          (hinner a) b (Finset.mem_univ b)
    by_cases hij : i = j
    · rw [hij]
    · exact (rates.pairEntropyProduction_eq_zero_iff p hij).mp (hpairs i j)
  · intro hbalance
    unfold entropyProduction
    apply mul_eq_zero_of_right
    apply Finset.sum_eq_zero
    intro i _
    apply Finset.sum_eq_zero
    intro j _
    by_cases hij : i = j
    · simp [hij, pairEntropyProduction]
    · exact (rates.pairEntropyProduction_eq_zero_iff p hij).mpr
        (hbalance i j)

/-- At detailed balance every edge current vanishes, so equilibrium entropy production is zero. -/
theorem entropyProduction_eq_zero_of_detailedBalance
    (equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium) :
    rates.entropyProduction equilibrium = 0 := by
  unfold entropyProduction pairEntropyProduction probabilityCurrent edgeActivity
  apply mul_eq_zero_of_right
  apply Finset.sum_eq_zero
  intro i _
  apply Finset.sum_eq_zero
  intro j _
  by_cases hij : i = j
  · simp [hij]
  · rw [if_neg hij, hbalance i j, sub_self, zero_mul]

/-! ## Relative-entropy dissipation at detailed balance -/

/-- Log density relative to a nominated equilibrium. -/
noncomputable def equilibriumLogDensity
    (p equilibrium : StrictProbabilityDistribution ι) (i : ι) : ℝ :=
  Real.log (p.probability i / equilibrium.probability i)

/-- Directional rate of relative entropy along the master-equation velocity.  Conservation of
total probability removes the usual `+1` term from the derivative of `x log x`. -/
noncomputable def relativeEntropyVelocity
    (p equilibrium : StrictProbabilityDistribution ι) : ℝ :=
  ∑ i, rates.probabilityVelocity p i *
    equilibriumLogDensity p equilibrium i

omit [DecidableEq ι] in
theorem thermodynamicForce_eq_equilibriumLogDensity_sub
    (p equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium)
    {i j : ι} (hij : i ≠ j) :
    rates.thermodynamicForce p i j =
      equilibriumLogDensity p equilibrium i -
        equilibriumLogDensity p equilibrium j := by
  have hpi : p.probability i ≠ 0 := ne_of_gt (p.positive i)
  have hpj : p.probability j ≠ 0 := ne_of_gt (p.positive j)
  have hei : equilibrium.probability i ≠ 0 := ne_of_gt (equilibrium.positive i)
  have hej : equilibrium.probability j ≠ 0 := ne_of_gt (equilibrium.positive j)
  have hqij : rates.rate i j ≠ 0 :=
    ne_of_gt (rates.offDiagonal_positive i j hij)
  have hqji : rates.rate j i ≠ 0 :=
    ne_of_gt (rates.offDiagonal_positive j i (Ne.symm hij))
  have hbalanceLog :
      Real.log (equilibrium.probability i) + Real.log (rates.rate i j) =
        Real.log (equilibrium.probability j) + Real.log (rates.rate j i) := by
    rw [← Real.log_mul hei hqij, ← Real.log_mul hej hqji,
      hbalance i j]
  unfold thermodynamicForce edgeActivity equilibriumLogDensity
  rw [Real.log_mul hpi hqij, Real.log_mul hpj hqji,
    Real.log_div hpi hei, Real.log_div hpj hej]
  linarith

theorem pairEntropyProduction_eq_relativeLogDensity
    (p equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium) (i j : ι) :
    rates.pairEntropyProduction p i j =
      rates.probabilityCurrent p i j *
        (equilibriumLogDensity p equilibrium i -
          equilibriumLogDensity p equilibrium j) := by
  by_cases hij : i = j
  · subst j
    simp [pairEntropyProduction, probabilityCurrent]
  · rw [pairEntropyProduction, if_neg hij,
      rates.thermodynamicForce_eq_equilibriumLogDensity_sub
        p equilibrium hbalance hij]

/-- Under detailed balance, current-times-force entropy production equals the negative
master-equation directional derivative of relative entropy.  This is the finite H-theorem's
load-bearing algebraic identity. -/
theorem relativeEntropyVelocity_eq_neg_entropyProduction
    (p equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium) :
    rates.relativeEntropyVelocity p equilibrium =
      -(rates.entropyProduction p) := by
  let activity : ι -> ι -> ℝ := fun i j => rates.edgeActivity p i j
  let logDensity : ι -> ℝ := fun i => equilibriumLogDensity p equilibrium i
  have hpair : forall i j,
      rates.pairEntropyProduction p i j =
        (activity i j - activity j i) * (logDensity i - logDensity j) := by
    intro i j
    exact rates.pairEntropyProduction_eq_relativeLogDensity
      p equilibrium hbalance i j
  have hswap :
      (∑ i, ∑ j, activity j i * (logDensity i - logDensity j)) =
        -(∑ i, ∑ j, activity i j * (logDensity i - logDensity j)) := by
    rw [Finset.sum_comm]
    simp_rw [show forall i j,
      activity i j * (logDensity j - logDensity i) =
        -(activity i j * (logDensity i - logDensity j)) by
          intro i j
          ring]
    simp only [Finset.sum_neg_distrib]
  have hproduction : rates.entropyProduction p =
      ∑ i, ∑ j, activity i j * (logDensity i - logDensity j) := by
    unfold entropyProduction
    simp_rw [hpair, sub_mul]
    simp_rw [Finset.sum_sub_distrib]
    rw [hswap]
    ring
  have hvelocity : rates.relativeEntropyVelocity p equilibrium =
      -(∑ i, ∑ j, activity i j *
        (logDensity i - logDensity j)) := by
    unfold relativeEntropyVelocity probabilityVelocity
    change (∑ i, (∑ j, (activity j i - activity i j)) * logDensity i) = _
    simp_rw [Finset.sum_mul, sub_mul, Finset.sum_sub_distrib]
    have hinflow :
        (∑ i, ∑ j, activity j i * logDensity i) =
          ∑ i, ∑ j, activity i j * logDensity j := by
      rw [Finset.sum_comm]
    rw [hinflow]
    simp_rw [mul_sub, Finset.sum_sub_distrib]
    ring
  rw [hvelocity, hproduction]

/-- Detailed-balance relative entropy has a nonpositive master-equation directional rate. -/
theorem relativeEntropyVelocity_nonpositive
    (p equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium) :
    rates.relativeEntropyVelocity p equilibrium <= 0 := by
  rw [rates.relativeEntropyVelocity_eq_neg_entropyProduction
    p equilibrium hbalance]
  exact neg_nonpos.mpr (rates.entropyProduction_nonnegative p)

/-! ## Time-dependent H-theorem -/

/-- Relative entropy of a raw positive trajectory against a fixed strict equilibrium.  Positivity
and normalization are hypotheses of the derivative theorem rather than hidden in this function. -/
noncomputable def relativeEntropyAlong
    (trajectory : ℝ -> ι -> ℝ)
    (equilibrium : StrictProbabilityDistribution ι) (t : ℝ) : ℝ :=
  ∑ i, trajectory t i *
    Real.log (trajectory t i / equilibrium.probability i)

/- Chain rule for relative entropy along a trajectory whose instantaneous derivative is the
master-equation velocity. -/
omit [DecidableEq ι] in
theorem relativeEntropyAlong_hasDerivAt
    (p equilibrium : StrictProbabilityDistribution ι)
    (trajectory : ℝ -> ι -> ℝ) (t : ℝ)
    (hvalue : forall i, trajectory t i = p.probability i)
    (hfollows : forall i, HasDerivAt (fun s => trajectory s i)
      (rates.probabilityVelocity p i) t) :
    HasDerivAt (fun s => relativeEntropyAlong trajectory equilibrium s)
      (rates.relativeEntropyVelocity p equilibrium) t := by
  have hterm : forall i, HasDerivAt
      (fun s => trajectory s i *
        Real.log (trajectory s i / equilibrium.probability i))
      (rates.probabilityVelocity p i *
        (equilibriumLogDensity p equilibrium i + 1)) t := by
    intro i
    have heq : equilibrium.probability i ≠ 0 :=
      ne_of_gt (equilibrium.positive i)
    have hp : p.probability i ≠ 0 := ne_of_gt (p.positive i)
    have hquot := (hfollows i).div_const (equilibrium.probability i)
    have hquotValue :
        trajectory t i / equilibrium.probability i ≠ 0 := by
      rw [hvalue i]
      exact div_ne_zero hp heq
    have hlog := hquot.log hquotValue
    have hproduct := (hfollows i).fun_mul hlog
    convert hproduct using 1
    rw [hvalue i]
    unfold equilibriumLogDensity
    field_simp
  have hsum := HasDerivAt.fun_sum
    (u := Finset.univ) (fun i _ => hterm i)
  change HasDerivAt (fun s => relativeEntropyAlong trajectory equilibrium s)
    (rates.relativeEntropyVelocity p equilibrium) t
  convert hsum using 1
  unfold relativeEntropyVelocity
  simp_rw [mul_add, Finset.sum_add_distrib, mul_one]
  rw [rates.probabilityVelocity_total_zero p, add_zero]

/-- Time-dependent detailed-balance H-theorem identity: the derivative of relative entropy is
exactly minus the finite entropy-production rate. -/
theorem relativeEntropyAlong_hasDerivAt_eq_neg_entropyProduction
    (p equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium)
    (trajectory : ℝ -> ι -> ℝ) (t : ℝ)
    (hvalue : forall i, trajectory t i = p.probability i)
    (hfollows : forall i, HasDerivAt (fun s => trajectory s i)
      (rates.probabilityVelocity p i) t) :
    HasDerivAt (fun s => relativeEntropyAlong trajectory equilibrium s)
      (-(rates.entropyProduction p)) t := by
  rw [← rates.relativeEntropyVelocity_eq_neg_entropyProduction
    p equilibrium hbalance]
  exact rates.relativeEntropyAlong_hasDerivAt
    p equilibrium trajectory t hvalue hfollows

/-- Time-dependent finite H-theorem sign. -/
theorem relativeEntropyAlong_deriv_nonpositive
    (p equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium)
    (trajectory : ℝ -> ι -> ℝ) (t : ℝ)
    (hvalue : forall i, trajectory t i = p.probability i)
    (hfollows : forall i, HasDerivAt (fun s => trajectory s i)
      (rates.probabilityVelocity p i) t) :
    deriv (fun s => relativeEntropyAlong trajectory equilibrium s) t <= 0 := by
  rw [(rates.relativeEntropyAlong_hasDerivAt_eq_neg_entropyProduction
    p equilibrium hbalance trajectory t hvalue hfollows).deriv]
  exact neg_nonpos.mpr (rates.entropyProduction_nonnegative p)

theorem relativeEntropyAlong_deriv_eq_zero_iff_edgeBalance
    (p equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium)
    (trajectory : ℝ -> ι -> ℝ) (t : ℝ)
    (hvalue : forall i, trajectory t i = p.probability i)
    (hfollows : forall i, HasDerivAt (fun s => trajectory s i)
      (rates.probabilityVelocity p i) t) :
    deriv (fun s => relativeEntropyAlong trajectory equilibrium s) t = 0 ↔
      forall i j, rates.edgeActivity p i j = rates.edgeActivity p j i := by
  rw [(rates.relativeEntropyAlong_hasDerivAt_eq_neg_entropyProduction
    p equilibrium hbalance trajectory t hvalue hfollows).deriv,
    neg_eq_zero, rates.entropyProduction_eq_zero_iff_edgeBalance p]

/-- Away from balanced edge activities, detailed-balance relaxation strictly consumes
thermodynamic negentropy. -/
theorem relativeEntropyAlong_deriv_negative_of_unbalanced
    (p equilibrium : StrictProbabilityDistribution ι)
    (hbalance : rates.DetailedBalance equilibrium)
    (trajectory : ℝ -> ι -> ℝ) (t : ℝ)
    (hvalue : forall i, trajectory t i = p.probability i)
    (hfollows : forall i, HasDerivAt (fun s => trajectory s i)
      (rates.probabilityVelocity p i) t)
    (hunbalanced : ¬(forall i j,
      rates.edgeActivity p i j = rates.edgeActivity p j i)) :
    deriv (fun s => relativeEntropyAlong trajectory equilibrium s) t < 0 := by
  rw [(rates.relativeEntropyAlong_hasDerivAt_eq_neg_entropyProduction
    p equilibrium hbalance trajectory t hvalue hfollows).deriv]
  apply neg_lt_zero.mpr
  have hnonnegative := rates.entropyProduction_nonnegative p
  have hnonzero : rates.entropyProduction p ≠ 0 := by
    intro hzero
    exact hunbalanced
      ((rates.entropyProduction_eq_zero_iff_edgeBalance p).mp hzero)
  exact lt_of_le_of_ne hnonnegative (Ne.symm hnonzero)

end StrictFiniteMarkovRates

/-! ## Registered proof nodes -/

def node_relativeEntropy_nonnegative : NodeMeta :=
  { decl := ``StrictProbabilityDistribution.relativeEntropy_nonnegative
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE KL NONNEGATIVITY: full-support probability distributions satisfy D(p||q) >= 0 by the scalar log tangent inequality; equality/physical realization boundaries remain explicit"
    paper := "Finite Gibbs inequality; stochastic-thermodynamics phase-1 kernel" }

def node_probabilityVelocity_total_zero : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.probabilityVelocity_total_zero
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE MASTER-EQUATION CONSERVATION: explicit inflow-minus-outflow jump dynamics preserve total probability exactly"
    paper := "Finite continuous-time Markov jump process algebra" }

def node_entropyProduction_nonnegative : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.entropyProduction_nonnegative
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE STOCHASTIC SECOND LAW: the current-times-log-force entropy-production sum is nonnegative edgewise and globally for strictly supported jump rates"
    paper := "Finite stochastic thermodynamics; sparse support and pathwise fluctuation theorem deferred" }

def node_entropyProduction_zero_iff_edgeBalance : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.entropyProduction_eq_zero_iff_edgeBalance
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE SECOND-LAW EQUALITY CASE: entropy production is zero exactly when every oriented probability activity equals its reverse"
    paper := "Finite stochastic thermodynamics; strict full support" }

def node_detailedBalance_stationary_zeroProduction : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.entropyProduction_eq_zero_of_detailedBalance
    rung := 0
    kind := .proven
    root := .mathematics
    title := "DETAILED-BALANCE EQUILIBRIUM: pairwise balanced activities are stationary and have exactly zero finite Markov entropy production"
    paper := "Finite continuous-time Markov jump process detailed balance" }

def node_relativeEntropyVelocity_eq_negProduction : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.relativeEntropyVelocity_eq_neg_entropyProduction
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE H-THEOREM IDENTITY: under detailed balance, the master-equation directional derivative of D(p||equilibrium) is exactly minus current-times-log-force entropy production"
    paper := "Finite stochastic thermodynamics; integrated semigroup and pathwise fluctuation layers deferred" }

def node_relativeEntropyAlong_deriv_nonpositive : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.relativeEntropyAlong_deriv_nonpositive
    rung := 0
    kind := .proven
    root := .mathematics
    title := "TIME-DEPENDENT FINITE H-THEOREM: any positive differentiable trajectory following the detailed-balance master equation has d/dt D(p_t||equilibrium) = -entropyProduction <= 0"
    paper := "Finite stochastic thermodynamics; full-support differentiable trajectory" }

def node_relativeEntropyAlong_strictAwayFromBalance : NodeMeta :=
  { decl := ``StrictFiniteMarkovRates.relativeEntropyAlong_deriv_negative_of_unbalanced
    rung := 0
    kind := .proven
    root := .mathematics
    title := "STRICT FINITE H-THEOREM: detailed-balance relaxation strictly decreases D(p_t||equilibrium) whenever any oriented edge activity is unbalanced"
    paper := "Finite stochastic thermodynamics equality case" }

end FiniteMarkovThermodynamics

end Foundation.Rung0
