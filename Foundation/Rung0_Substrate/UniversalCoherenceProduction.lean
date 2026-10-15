/-
UNIVERSAL COHERENCE PRODUCTION

This module formalizes a substrate-agnostic *conditional* production law for coherence capital.
"Universal" here means that the algebra is polymorphic over the physical carrier and composes over
finite families of subsystems.  It does NOT assert that the universe, every physical substrate, or
every learning rule satisfies the premises.  In particular, this file does not prove:

* that arbitrary dynamics make phase alignment or structural richness nondecreasing;
* that deployed PAS equals negative Kuramoto energy outside the stated single-band, fixed-weight,
  rank-one coupling bridge;
* that CLR's negative von-Mises potential is PAS or coherence capital;
* that the structural NPD recursion is the PAS-gated deployed NPD instrument;
* that a Nat-valued depth is differentiable during topology-changing events;
* that physical capital is additive across subsystems or invariant under rescaling without the
  explicit weighted-sum/nonnegative-scale hypotheses below;
* that local organization evades an energy/entropy accounting obligation.

The proved spine is deliberately narrower and reusable:

1. STATE: nonnegative phase integrity and richness imply nonnegative capital; the documented
   `rho_base * (1 + beta * NPD)` model gives a discrete nested-depth specialization.
2. CONTINUOUS FLOW: capital production is exactly `I' * rho + I * rho'`; a transparent legality
   gate, sector-wise ascent, or cross-sector compensation is sufficient for `dC/dt >= 0`.
3. MECHANISMS: centered Fiedler motion is uphill for a genuine richness gradient; fixed-`c` scalar
   CLR descends its own potential; a genuine rank-one Kuramoto flow gives an exact PAS-squared rate
   and, away from the zero-PAS cusp, nonnegative unsquared PAS rate.
4. COMPOSITION: finite sums and nonnegative weights/scales preserve nonnegative production and
   order, conditional on choosing an additive aggregate.

-/

import Foundation.Rung0_Substrate.Ascent
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.Fiedler
import Foundation.Rung0_Substrate.NestedDepth
import Foundation.Rung0_Substrate.PhaseAlignmentInstantiation

namespace Foundation.Rung0.UniversalCoherence

open Foundation.Meta InnerProductSpace

noncomputable section

/-! ## 1. State algebra and the discrete nested-depth bridge -/

/-- Dimensionless multiplier in the documented model `rho = rho_base * (1 + beta * NPD)`. -/
def depthMultiplier (beta : ℝ) (depth : ℕ) : ℝ :=
  1 + beta * (depth : ℝ)

/-- Enrich an abstract base richness by an explicitly supplied nested depth.  Keeping `base`
abstract permits normalized, intensive, extensive, or substrate-specific richness choices. -/
def nestedStructuralRichness (base beta : ℝ) (depth : ℕ) : ℝ :=
  base * depthMultiplier beta depth

/-- Exact specialization of the documented richness formula to the existing structural `npd`. -/
def npdStructuralRichness (active meanCoupling feedback beta : ℝ)
    (comp : ℕ → ℕ) (n : ℕ) : ℝ :=
  nestedStructuralRichness (active * meanCoupling * feedback) beta (npd comp n)

def nestedCapital (alignment base beta : ℝ) (depth : ℕ) : ℝ :=
  capital alignment (nestedStructuralRichness base beta depth)

def npdCapital (alignment active meanCoupling feedback beta : ℝ)
    (comp : ℕ → ℕ) (n : ℕ) : ℝ :=
  capital alignment (npdStructuralRichness active meanCoupling feedback beta comp n)

theorem depthMultiplier_nonneg {beta : ℝ} {depth : ℕ} (hbeta : 0 ≤ beta) :
    0 ≤ depthMultiplier beta depth := by
  unfold depthMultiplier
  positivity

theorem depthMultiplier_mono {beta : ℝ} {depth₀ depth₁ : ℕ}
    (hbeta : 0 ≤ beta) (hdepth : depth₀ ≤ depth₁) :
    depthMultiplier beta depth₀ ≤ depthMultiplier beta depth₁ := by
  unfold depthMultiplier
  have hcast : (depth₀ : ℝ) ≤ (depth₁ : ℝ) := by exact_mod_cast hdepth
  gcongr

theorem nestedStructuralRichness_nonneg {base beta : ℝ} {depth : ℕ}
    (hbase : 0 ≤ base) (hbeta : 0 ≤ beta) :
    0 ≤ nestedStructuralRichness base beta depth := by
  exact mul_nonneg hbase (depthMultiplier_nonneg hbeta)

theorem npdStructuralRichness_nonneg
    {active meanCoupling feedback beta : ℝ} {comp : ℕ → ℕ} {n : ℕ}
    (hactive : 0 ≤ active) (hmean : 0 ≤ meanCoupling)
    (hfeedback : 0 ≤ feedback) (hbeta : 0 ≤ beta) :
    0 ≤ npdStructuralRichness active meanCoupling feedback beta comp n := by
  exact nestedStructuralRichness_nonneg
    (mul_nonneg (mul_nonneg hactive hmean) hfeedback) hbeta

theorem nestedStructuralRichness_mono
    {base₀ base₁ beta : ℝ} {depth₀ depth₁ : ℕ}
    (hbase₀ : 0 ≤ base₀) (hbase : base₀ ≤ base₁)
    (hbeta : 0 ≤ beta) (hdepth : depth₀ ≤ depth₁) :
    nestedStructuralRichness base₀ beta depth₀ ≤
      nestedStructuralRichness base₁ beta depth₁ := by
  unfold nestedStructuralRichness
  have hbase₁ : 0 ≤ base₁ := le_trans hbase₀ hbase
  exact mul_le_mul hbase (depthMultiplier_mono hbeta hdepth)
    (depthMultiplier_nonneg hbeta) hbase₁

/-- State-level nonnegativity: this is `C >= 0`, not the dynamical arrow `dC/dt >= 0`. -/
theorem capital_nonneg_of_factors {alignment richness : ℝ}
    (halignment : 0 ≤ alignment) (hrichness : 0 ≤ richness) :
    0 ≤ capital alignment richness :=
  mul_nonneg halignment hrichness

theorem nestedCapital_nonneg {alignment base beta : ℝ} {depth : ℕ}
    (halignment : 0 ≤ alignment) (hbase : 0 ≤ base) (hbeta : 0 ≤ beta) :
    0 ≤ nestedCapital alignment base beta depth := by
  exact capital_nonneg_of_factors halignment
    (nestedStructuralRichness_nonneg hbase hbeta)

theorem npdCapital_nonneg
    {alignment active meanCoupling feedback beta : ℝ} {comp : ℕ → ℕ} {n : ℕ}
    (halignment : 0 ≤ alignment) (hactive : 0 ≤ active)
    (hmean : 0 ≤ meanCoupling) (hfeedback : 0 ≤ feedback)
    (hbeta : 0 ≤ beta) :
    0 ≤ npdCapital alignment active meanCoupling feedback beta comp n := by
  exact capital_nonneg_of_factors halignment
    (npdStructuralRichness_nonneg hactive hmean hfeedback hbeta)

/-- Hybrid/discrete growth law.  It applies only when the accepted step exposes the stated
coordinatewise order; it does not assert that raw NPD is monotone through every reorganization. -/
theorem nestedCapital_mono
    {alignment₀ alignment₁ base₀ base₁ beta : ℝ} {depth₀ depth₁ : ℕ}
    (halignment₀ : 0 ≤ alignment₀) (halignment : alignment₀ ≤ alignment₁)
    (hbase₀ : 0 ≤ base₀) (hbase : base₀ ≤ base₁)
    (hbeta : 0 ≤ beta) (hdepth : depth₀ ≤ depth₁) :
    nestedCapital alignment₀ base₀ beta depth₀ ≤
      nestedCapital alignment₁ base₁ beta depth₁ := by
  apply capital_le_of_le halignment₀
    (nestedStructuralRichness_nonneg hbase₀ hbeta) halignment
  exact nestedStructuralRichness_mono hbase₀ hbase hbeta hdepth

/-! ## 2. Continuous production and the two-sector legality gate -/

/-- Exact instantaneous production ledger: phase sector plus structural sector. -/
def capitalProduction (alignment richness : ℝ → ℝ) (t : ℝ) : ℝ :=
  deriv alignment t * richness t + alignment t * deriv richness t

/-- Capital legality at one instant.  Either sector may be negative if the other compensates it. -/
def CapitalLegalAt (alignment richness : ℝ → ℝ) (t : ℝ) : Prop :=
  0 ≤ capitalProduction alignment richness t

/-- Exact product-rule witness with named sector rates. -/
theorem capital_hasDerivAt_of_sector_rates
    (alignment richness : ℝ → ℝ) (t alignmentRate richnessRate : ℝ)
    (halignment : HasDerivAt alignment alignmentRate t)
    (hrichness : HasDerivAt richness richnessRate t) :
    HasDerivAt (fun s => capital (alignment s) (richness s))
      (alignmentRate * richness t + alignment t * richnessRate) t := by
  change HasDerivAt (alignment * richness)
    (alignmentRate * richness t + alignment t * richnessRate) t
  exact halignment.mul hrichness

theorem capital_deriv_eq_production (alignment richness : ℝ → ℝ) (t : ℝ)
    (halignment : DifferentiableAt ℝ alignment t)
    (hrichness : DifferentiableAt ℝ richness t) :
    deriv (fun s => capital (alignment s) (richness s)) t =
      capitalProduction alignment richness t := by
  exact capital_deriv alignment richness t halignment hrichness

/-- Definition-level equivalence used by the control ledger. This is not itself a dynamics law:
`CapitalLegalAt` was deliberately defined to be the product-rule production inequality. -/
theorem capital_deriv_nonneg_iff_legal (alignment richness : ℝ → ℝ) (t : ℝ)
    (halignment : DifferentiableAt ℝ alignment t)
    (hrichness : DifferentiableAt ℝ richness t) :
    0 ≤ deriv (fun s => capital (alignment s) (richness s)) t ↔
      CapitalLegalAt alignment richness t := by
  rw [capital_deriv_eq_production alignment richness t halignment hrichness]
  rfl

theorem capital_deriv_nonneg_of_legal (alignment richness : ℝ → ℝ) (t : ℝ)
    (halignment : DifferentiableAt ℝ alignment t)
    (hrichness : DifferentiableAt ℝ richness t)
    (hlegal : CapitalLegalAt alignment richness t) :
    0 ≤ deriv (fun s => capital (alignment s) (richness s)) t :=
  (capital_deriv_nonneg_iff_legal alignment richness t halignment hrichness).2 hlegal

/-- Universal sufficient condition with every load-bearing state/rate sign exposed. -/
theorem capital_deriv_nonneg_of_sector_rates
    (alignment richness : ℝ → ℝ) (t alignmentRate richnessRate : ℝ)
    (halignment : HasDerivAt alignment alignmentRate t)
    (hrichness : HasDerivAt richness richnessRate t)
    (halignment_nonneg : 0 ≤ alignment t)
    (hrichness_nonneg : 0 ≤ richness t)
    (halignmentRate_nonneg : 0 ≤ alignmentRate)
    (hrichnessRate_nonneg : 0 ≤ richnessRate) :
    0 ≤ deriv (fun s => capital (alignment s) (richness s)) t := by
  rw [(capital_hasDerivAt_of_sector_rates alignment richness t alignmentRate richnessRate
    halignment hrichness).deriv]
  exact add_nonneg (mul_nonneg halignmentRate_nonneg hrichness_nonneg)
    (mul_nonneg halignment_nonneg hrichnessRate_nonneg)

/-- Weaker compensation form: structural production may pay for a negative phase flux. -/
theorem capital_deriv_nonneg_of_structural_compensation
    (alignment richness : ℝ → ℝ) (t : ℝ)
    (halignment : DifferentiableAt ℝ alignment t)
    (hrichness : DifferentiableAt ℝ richness t)
    (hcompensates :
      -(deriv alignment t * richness t) ≤ alignment t * deriv richness t) :
    0 ≤ deriv (fun s => capital (alignment s) (richness s)) t := by
  apply capital_deriv_nonneg_of_legal alignment richness t halignment hrichness
  dsimp [CapitalLegalAt, capitalProduction]
  linarith

/-- Hostile control: positive capital at one instant does not, by itself, force positive
production.  The trajectory `I(t) = 1 - t`, `rho(t) = 1` starts with positive capital but has
strictly negative derivative.  Any universal ascent claim therefore needs a dynamics law, a
legality certificate, or an equivalent production premise. -/
theorem positive_capital_does_not_force_nonnegative_derivative :
    0 < capital (1 : ℝ) 1 ∧
      deriv (fun t : ℝ => capital (1 - t) 1) 0 < 0 := by
  constructor
  · norm_num [capital]
  · have h : HasDerivAt (fun t : ℝ => capital (1 - t) 1) (-1) 0 := by
      simpa [capital] using
        (((hasDerivAt_const (x := (0 : ℝ)) (c := (1 : ℝ))).sub
          (hasDerivAt_id (x := (0 : ℝ)))).mul_const 1)
    rw [h.deriv]
    norm_num

/-- An explicit scalar energy-to-alignment seam.  No energy/alignment identification is hidden. -/
theorem alignment_deriv_nonneg_of_energy_bridge
    (alignment energy : ℝ → ℝ) (t : ℝ)
    (henergy : deriv energy t ≤ 0)
    (hbridge : deriv alignment t = -deriv energy t) :
    0 ≤ deriv alignment t := by
  rw [hbridge]
  exact neg_nonneg.mpr henergy

theorem capital_deriv_nonneg_of_energy_bridge
    (alignment richness energy : ℝ → ℝ) (t : ℝ)
    (halignment : DifferentiableAt ℝ alignment t)
    (hrichness : DifferentiableAt ℝ richness t)
    (halignmentValue : 0 ≤ alignment t) (hrichnessValue : 0 ≤ richness t)
    (henergy : deriv energy t ≤ 0)
    (hbridge : deriv alignment t = -deriv energy t)
    (hrichnessRate : 0 ≤ deriv richness t) :
    0 ≤ deriv (fun s => capital (alignment s) (richness s)) t := by
  exact capital_deriv_nonneg_of_sector_rates alignment richness t
    (deriv alignment t) (deriv richness t) halignment.hasDerivAt hrichness.hasDerivAt
    halignmentValue hrichnessValue
    (alignment_deriv_nonneg_of_energy_bridge alignment energy t henergy hbridge)
    hrichnessRate

/-! ## 3. Mechanism leaves -/

/-- Exact Euclidean projection identity for the centered Fiedler direction. Turning this algebra
into structural-richness production still requires identifying `g` with the gradient of a stated
richness observable and choosing compatible positive-mobility dynamics. -/
theorem fiedlerCentered_pairing_eq_sum_sq {n : ℕ} (hn : 0 < n)
    (g : Fin n → ℝ) :
    ∑ i, g i * fiedlerCentered g i =
      ∑ i, (fiedlerCentered g i) ^ 2 := by
  have hcentered : ∑ i, fiedlerCentered g i = 0 := fiedler_sum_zero hn g
  calc
    ∑ i, g i * fiedlerCentered g i =
        ∑ i, (fiedlerCentered g i + (∑ j, g j) / (n : ℝ)) *
          fiedlerCentered g i := by
            apply Finset.sum_congr rfl
            intro i _
            unfold fiedlerCentered
            ring
    _ = ∑ i, ((fiedlerCentered g i) ^ 2 +
        ((∑ j, g j) / (n : ℝ)) * fiedlerCentered g i) := by
          apply Finset.sum_congr rfl
          intro i _
          ring
    _ = (∑ i, (fiedlerCentered g i) ^ 2) +
        ((∑ j, g j) / (n : ℝ)) * (∑ i, fiedlerCentered g i) := by
          rw [Finset.sum_add_distrib, Finset.mul_sum]
    _ = ∑ i, (fiedlerCentered g i) ^ 2 := by rw [hcentered]; ring

/-- The centered direction has nonnegative Euclidean pairing with its raw vector. -/
theorem fiedler_structural_production_nonneg {n : ℕ} (hn : 0 < n)
    (g : Fin n → ℝ) :
    0 ≤ ∑ i, g i * fiedlerCentered g i := by
  rw [fiedlerCentered_pairing_eq_sum_sq hn g]
  exact Finset.sum_nonneg fun i _ => sq_nonneg (fiedlerCentered g i)

/-- Fixed-`c` scalar CLR descends its own von-Mises potential at an exact square rate. -/
theorem clrPotential_along_drift_hasDerivAt
    (eta r c : ℝ) (K : ℝ → ℝ) (t : ℝ)
    (hK : HasDerivAt K (clrDrift eta r c (K t)) t) :
    HasDerivAt (fun s => vonMisesPotential eta r c (K s))
      (-(clrDrift eta r c (K t)) ^ 2) t := by
  have h := (clrDrift_eq_neg_grad_vonMisesPotential eta r c (K t)).comp t hK
  convert h using 1
  ring

theorem clrPotential_along_drift_deriv_nonpos
    (eta r c : ℝ) (K : ℝ → ℝ) (t : ℝ)
    (hK : HasDerivAt K (clrDrift eta r c (K t)) t) :
    deriv (fun s => vonMisesPotential eta r c (K s)) t ≤ 0 := by
  rw [(clrPotential_along_drift_hasDerivAt eta r c K t hK).deriv]
  exact neg_nonpos.mpr (sq_nonneg (clrDrift eta r c (K t)))

/-- Negative energy ascends at the exact squared-gradient rate along any genuine gradient flow. -/
theorem negEnergy_hasDerivAt_of_gradientFlow
    {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {H : F → ℝ} {trajectory : ℝ → F} {gradient : F} {t : ℝ}
    (hH : HasGradientAt H gradient (trajectory t))
    (htrajectory : HasDerivAt trajectory (-gradient) t) :
    HasDerivAt (fun s => -H (trajectory s)) (‖gradient‖ ^ 2) t := by
  change HasDerivAt (-fun s => H (trajectory s)) (‖gradient‖ ^ 2) t
  simpa only [neg_neg] using (gradientFlow_hasDerivAt hH htrajectory).neg

/-- Generic gradient-flow-to-capital lift with the `-H >= 0` legality premise exposed. -/
theorem negEnergyCapital_deriv_nonneg_of_gradientFlow
    {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
    {H : F → ℝ} {trajectory : ℝ → F} {gradient : F} {t richnessRate : ℝ}
    (richness : ℝ → ℝ)
    (hH : HasGradientAt H gradient (trajectory t))
    (htrajectory : HasDerivAt trajectory (-gradient) t)
    (hrichness : HasDerivAt richness richnessRate t)
    (hphase_legal : 0 ≤ -H (trajectory t))
    (hrichness_nonneg : 0 ≤ richness t)
    (hrichnessRate_nonneg : 0 ≤ richnessRate) :
    0 ≤ deriv (fun s => capital (-H (trajectory s)) (richness s)) t := by
  exact capital_deriv_nonneg_of_sector_rates
    (fun s => -H (trajectory s)) richness t (‖gradient‖ ^ 2) richnessRate
    (negEnergy_hasDerivAt_of_gradientFlow hH htrajectory) hrichness hphase_legal
    hrichness_nonneg (sq_nonneg ‖gradient‖) hrichnessRate_nonneg

/-! ### Exact finite-system PAS bridge -/

/-- For the stated rank-one Kuramoto gradient flow, fixed-weight single-band PAS squared has the
exact nonnegative rate `norm(grad H)^2 / denominator^2`. -/
theorem pasSingleBand_sq_hasDerivAt_of_kuramotoFlow
    {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ) (active : Finset (Fin n))
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (-(kuramotoGrad (pasRankOneCoupling eps tau amplitude active) (trajectory t))) t) :
    HasDerivAt
      (fun s => pasSingleBand eps tau amplitude active (trajectory s) ^ 2)
      (‖kuramotoGrad (pasRankOneCoupling eps tau amplitude active) (trajectory t)‖ ^ 2 /
        ((∑ i : Fin n, pasActiveWeight eps tau amplitude active i) + eps) ^ 2) t := by
  let K := pasRankOneCoupling eps tau amplitude active
  let denominator := (∑ i : Fin n, pasActiveWeight eps tau amplitude active i) + eps
  have henergy : HasDerivAt
      (fun s => kuramotoEnergy K (trajectory s))
      (-‖kuramotoGrad K (trajectory t)‖ ^ 2) t :=
    gradientFlow_hasDerivAt (kuramoto_hasGradientAt K (trajectory t)) htrajectory
  have hnormalized : HasDerivAt
      (fun s => -kuramotoEnergy K (trajectory s) / denominator ^ 2)
      (‖kuramotoGrad K (trajectory t)‖ ^ 2 / denominator ^ 2) t := by
    convert henergy.neg.div_const (denominator ^ 2) using 1
    all_goals simp only [neg_neg]
  convert hnormalized using 1
  all_goals simp only [K, denominator, pasSingleBand_sq_eq_neg_kuramotoEnergy]

/-- Away from the zero-PAS norm cusp, every existing unsquared PAS derivative is nonnegative. -/
theorem pasSingleBand_rate_nonneg_of_kuramotoFlow
    {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ) (active : Finset (Fin n))
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t pasRate : ℝ)
    (htrajectory : HasDerivAt trajectory
      (-(kuramotoGrad (pasRankOneCoupling eps tau amplitude active) (trajectory t))) t)
    (hpas : HasDerivAt (fun s => pasSingleBand eps tau amplitude active (trajectory s)) pasRate t)
    (hpas_pos : 0 < pasSingleBand eps tau amplitude active (trajectory t)) :
    0 ≤ pasRate := by
  have hfrom_pas := hpas.pow 2
  have hexact :=
    pasSingleBand_sq_hasDerivAt_of_kuramotoFlow eps tau amplitude active trajectory t htrajectory
  have hrates := hfrom_pas.unique hexact
  have hgradient_rate :
      0 ≤ ‖kuramotoGrad (pasRankOneCoupling eps tau amplitude active) (trajectory t)‖ ^ 2 /
        ((∑ i : Fin n, pasActiveWeight eps tau amplitude active i) + eps) ^ 2 :=
    div_nonneg (sq_nonneg _) (sq_nonneg _)
  simp only [Nat.cast_ofNat] at hrates
  nlinarith

/-- Actual unsquared PAS capital ascends under the restricted PAS bridge, positive differentiable
PAS, and an independently nonnegative/nondecreasing structural sector. -/
theorem pasCapital_deriv_nonneg_of_kuramotoFlow
    {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ) (active : Finset (Fin n))
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n))
    (richness : ℝ → ℝ) (t pasRate richnessRate : ℝ)
    (htrajectory : HasDerivAt trajectory
      (-(kuramotoGrad (pasRankOneCoupling eps tau amplitude active) (trajectory t))) t)
    (hpas : HasDerivAt (fun s => pasSingleBand eps tau amplitude active (trajectory s)) pasRate t)
    (hpas_pos : 0 < pasSingleBand eps tau amplitude active (trajectory t))
    (hrichness : HasDerivAt richness richnessRate t)
    (hrichness_nonneg : 0 ≤ richness t)
    (hrichnessRate_nonneg : 0 ≤ richnessRate) :
    0 ≤ deriv
      (fun s => capital (pasSingleBand eps tau amplitude active (trajectory s))
        (richness s)) t := by
  exact capital_deriv_nonneg_of_sector_rates
    (fun s => pasSingleBand eps tau amplitude active (trajectory s)) richness
    t pasRate richnessRate hpas hrichness hpas_pos.le hrichness_nonneg
    (pasSingleBand_rate_nonneg_of_kuramotoFlow eps tau amplitude active trajectory t pasRate
      htrajectory hpas hpas_pos)
    hrichnessRate_nonneg

/-- Global restricted capstone: when the exact rank-one Kuramoto equation, positive differentiable
single-band PAS, and the nonnegative/nondecreasing richness law hold at every time, the original
unsquared coherence capital is monotone.  This is not a deployed multi-band or arbitrary-coupling
claim. -/
theorem pasCapital_monotone_of_kuramotoFlow
    {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ) (active : Finset (Fin n))
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (richness : ℝ → ℝ)
    (htrajectory : ∀ t, HasDerivAt trajectory
      (-(kuramotoGrad (pasRankOneCoupling eps tau amplitude active) (trajectory t))) t)
    (hpas : Differentiable ℝ
      (fun t => pasSingleBand eps tau amplitude active (trajectory t)))
    (hpas_pos : ∀ t, 0 < pasSingleBand eps tau amplitude active (trajectory t))
    (hrichness : Differentiable ℝ richness)
    (hrichness_nonneg : ∀ t, 0 ≤ richness t)
    (hrichnessRate_nonneg : ∀ t, 0 ≤ deriv richness t) :
    Monotone (fun t => capital
      (pasSingleBand eps tau amplitude active (trajectory t)) (richness t)) := by
  apply monotone_of_deriv_nonneg
  · change Differentiable ℝ
      ((fun t => pasSingleBand eps tau amplitude active (trajectory t)) * richness)
    exact hpas.mul hrichness
  · intro t
    exact pasCapital_deriv_nonneg_of_kuramotoFlow
      eps tau amplitude active trajectory richness t
      (deriv (fun s => pasSingleBand eps tau amplitude active (trajectory s)) t)
      (deriv richness t) (htrajectory t) (hpas t).hasDerivAt (hpas_pos t)
      (hrichness t).hasDerivAt (hrichness_nonneg t) (hrichnessRate_nonneg t)

/-- PAS-squared capital ascent does not need differentiability of unsquared PAS at the zero cusp. -/
theorem pasSquaredCapital_deriv_nonneg_of_kuramotoFlow
    {n : ℕ} (eps tau : ℝ) (amplitude : Fin n → ℝ) (active : Finset (Fin n))
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n))
    (richness : ℝ → ℝ) (t richnessRate : ℝ)
    (htrajectory : HasDerivAt trajectory
      (-(kuramotoGrad (pasRankOneCoupling eps tau amplitude active) (trajectory t))) t)
    (hrichness : HasDerivAt richness richnessRate t)
    (hrichness_nonneg : 0 ≤ richness t)
    (hrichnessRate_nonneg : 0 ≤ richnessRate) :
    0 ≤ deriv
      (fun s => capital (pasSingleBand eps tau amplitude active (trajectory s) ^ 2)
        (richness s)) t := by
  let phaseRate :=
    ‖kuramotoGrad (pasRankOneCoupling eps tau amplitude active) (trajectory t)‖ ^ 2 /
      ((∑ i : Fin n, pasActiveWeight eps tau amplitude active i) + eps) ^ 2
  have hphase : HasDerivAt
      (fun s => pasSingleBand eps tau amplitude active (trajectory s) ^ 2) phaseRate t :=
    pasSingleBand_sq_hasDerivAt_of_kuramotoFlow eps tau amplitude active trajectory t htrajectory
  have hphaseRate_nonneg : 0 ≤ phaseRate :=
    div_nonneg (sq_nonneg _) (sq_nonneg _)
  exact capital_deriv_nonneg_of_sector_rates
    (fun s => pasSingleBand eps tau amplitude active (trajectory s) ^ 2)
    richness t phaseRate richnessRate hphase hrichness (sq_nonneg _)
    hrichness_nonneg hphaseRate_nonneg hrichnessRate_nonneg

/-! ## 4. Finite composition and nonnegative rescaling -/

/-- A chosen weighted aggregate of finitely many substrate-local observables.  This definition
makes additivity an explicit modeling choice rather than a purported law of all composites. -/
def weightedAggregate {ι : Type*} (sites : Finset ι) (weight : ι → ℝ)
    (observable : ι → ℝ → ℝ) (t : ℝ) : ℝ :=
  ∑ i ∈ sites, weight i * observable i t

def finiteAggregate {ι : Type*} (sites : Finset ι)
    (observable : ι → ℝ → ℝ) (t : ℝ) : ℝ :=
  ∑ i ∈ sites, observable i t

theorem nonnegative_rescale_nonneg {scale value : ℝ}
    (hscale : 0 ≤ scale) (hvalue : 0 ≤ value) :
    0 ≤ scale * value :=
  mul_nonneg hscale hvalue

theorem nonnegative_rescale_order {scale x y : ℝ}
    (hscale : 0 ≤ scale) (hxy : x ≤ y) :
    scale * x ≤ scale * y :=
  mul_le_mul_of_nonneg_left hxy hscale

theorem nonnegative_rescale_deriv_nonneg
    (scale : ℝ) (observable : ℝ → ℝ) (t rate : ℝ)
    (hscale : 0 ≤ scale) (hobservable : HasDerivAt observable rate t)
    (hrate : 0 ≤ rate) :
    0 ≤ deriv (fun s => scale * observable s) t := by
  rw [(hobservable.const_mul scale).deriv]
  exact mul_nonneg hscale hrate

theorem weightedAggregate_nonneg
    {ι : Type*} (sites : Finset ι) (weight : ι → ℝ)
    (observable : ι → ℝ → ℝ) (t : ℝ)
    (hweight : ∀ i ∈ sites, 0 ≤ weight i)
    (hobservable : ∀ i ∈ sites, 0 ≤ observable i t) :
    0 ≤ weightedAggregate sites weight observable t := by
  unfold weightedAggregate
  exact Finset.sum_nonneg fun i hi => mul_nonneg (hweight i hi) (hobservable i hi)

theorem weightedAggregate_order
    {ι : Type*} (sites : Finset ι) (weight : ι → ℝ)
    (observable₀ observable₁ : ι → ℝ → ℝ) (t : ℝ)
    (hweight : ∀ i ∈ sites, 0 ≤ weight i)
    (hobservable : ∀ i ∈ sites, observable₀ i t ≤ observable₁ i t) :
    weightedAggregate sites weight observable₀ t ≤
      weightedAggregate sites weight observable₁ t := by
  unfold weightedAggregate
  exact Finset.sum_le_sum fun i hi =>
    mul_le_mul_of_nonneg_left (hobservable i hi) (hweight i hi)

theorem weightedAggregate_hasDerivAt
    {ι : Type*} (sites : Finset ι) (weight : ι → ℝ)
    (observable : ι → ℝ → ℝ) (rate : ι → ℝ) (t : ℝ)
    (hobservable : ∀ i ∈ sites, HasDerivAt (observable i) (rate i) t) :
    HasDerivAt (fun s => weightedAggregate sites weight observable s)
      (∑ i ∈ sites, weight i * rate i) t := by
  unfold weightedAggregate
  exact HasDerivAt.fun_sum fun i hi => (hobservable i hi).const_mul (weight i)

/-- Weighted finite composition preserves nonnegative production. -/
theorem weightedAggregate_deriv_nonneg
    {ι : Type*} (sites : Finset ι) (weight : ι → ℝ)
    (observable : ι → ℝ → ℝ) (rate : ι → ℝ) (t : ℝ)
    (hweight : ∀ i ∈ sites, 0 ≤ weight i)
    (hobservable : ∀ i ∈ sites, HasDerivAt (observable i) (rate i) t)
    (hrate : ∀ i ∈ sites, 0 ≤ rate i) :
    0 ≤ deriv (fun s => weightedAggregate sites weight observable s) t := by
  rw [(weightedAggregate_hasDerivAt sites weight observable rate t hobservable).deriv]
  exact Finset.sum_nonneg fun i hi => mul_nonneg (hweight i hi) (hrate i hi)

theorem finiteAggregate_hasDerivAt
    {ι : Type*} (sites : Finset ι) (observable : ι → ℝ → ℝ)
    (rate : ι → ℝ) (t : ℝ)
    (hobservable : ∀ i ∈ sites, HasDerivAt (observable i) (rate i) t) :
    HasDerivAt (fun s => finiteAggregate sites observable s)
      (∑ i ∈ sites, rate i) t := by
  unfold finiteAggregate
  exact HasDerivAt.fun_sum hobservable

/-- Unweighted finite sums preserve nonnegative production. -/
theorem finiteAggregate_deriv_nonneg
    {ι : Type*} (sites : Finset ι) (observable : ι → ℝ → ℝ)
    (rate : ι → ℝ) (t : ℝ)
    (hobservable : ∀ i ∈ sites, HasDerivAt (observable i) (rate i) t)
    (hrate : ∀ i ∈ sites, 0 ≤ rate i) :
    0 ≤ deriv (fun s => finiteAggregate sites observable s) t := by
  rw [(finiteAggregate_hasDerivAt sites observable rate t hobservable).deriv]
  exact Finset.sum_nonneg hrate

/-! ## Bounded theorem-DAG proposals (not registered by this scratch artifact) -/

def node_two_sector_capital_ascent : NodeMeta :=
  { decl := ``capital_deriv_nonneg_of_sector_rates, rung := 0, kind := .proven, root := .unrooted,
    title := "Universal two-sector capital ascent: nonnegative phase and richness values with nonnegative supplied sector rates imply d(I*rho)/dt >= 0 (conditional algebra; no sector dynamics inferred)",
    paper := "UniversalCoherenceProduction.lean; LT-01 capital product rule" }

def node_nested_capital_growth : NodeMeta :=
  { decl := ``nestedCapital_mono, rung := 0, kind := .proven, root := .unrooted,
    title := "Nested capital discrete growth: coordinatewise nondecrease of nonnegative alignment/base-richness and Nat depth implies C_next >= C_old (does not assert raw NPD monotonicity)",
    paper := "UniversalCoherenceProduction.lean; NestedDepth.lean structural npd" }

def node_fiedler_structural_production : NodeMeta :=
  { decl := ``fiedlerCentered_pairing_eq_sum_sq, rung := 0, kind := .proven, root := .mathematics,
    title := "Exact centered-direction projection identity: sum g_i(g_i-mean g) = sum(g_i-mean g)^2 (Euclidean algebra only; gradient, mobility, and richness-dynamics bridges remain open)",
    paper := "UniversalCoherenceProduction.lean; Fiedler.lean" }

def node_clr_potential_production : NodeMeta :=
  { decl := ``clrPotential_along_drift_hasDerivAt, rung := 0, kind := .proven, root := .rooted,
    title := "Fixed-c scalar CLR trajectory descends its own von-Mises potential at -clrDrift^2 (not an identification of -V with PAS or capital; joint c(t) dynamics excluded)",
    paper := "UniversalCoherenceProduction.lean; CLR.lean N-CLR-GRAD" }

def node_pas_squared_rate : NodeMeta :=
  { decl := ``pasSingleBand_sq_hasDerivAt_of_kuramotoFlow, rung := 0, kind := .proven, root := .rooted,
    title := "Exact PAS-squared production for fixed-weight single-band rank-one Kuramoto flow: derivative = norm(grad H)^2/denominator^2 >= 0 (restricted bridge, not deployed-general PAS)",
    paper := "UniversalCoherenceProduction.lean; PhaseAlignmentInstantiation.lean" }

def node_pas_capital_ascent : NodeMeta :=
  { decl := ``pasCapital_monotone_of_kuramotoFlow, rung := 0, kind := .proven, root := .rooted,
    title := "Global unsquared PAS capital monotonicity away from PAS=0 under the all-time restricted rank-one Kuramoto bridge plus differentiable positive PAS and nonnegative/nondecreasing richness premises",
    paper := "UniversalCoherenceProduction.lean; Capital.lean + PhaseAlignmentInstantiation.lean" }

def node_weighted_composition : NodeMeta :=
  { decl := ``weightedAggregate_deriv_nonneg, rung := 0, kind := .proven, root := .unrooted,
    title := "Finite substrate composition: a chosen weighted sum of local observables has nonnegative derivative when every included weight and certified local rate is nonnegative (additivity explicitly modeled)",
    paper := "UniversalCoherenceProduction.lean; algebraic composition only" }

end

end Foundation.Rung0.UniversalCoherence
