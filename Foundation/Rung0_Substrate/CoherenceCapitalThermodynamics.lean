import Foundation.Rung0_Substrate.FiniteNonequilibriumFreeEnergy
import Foundation.Rung0_Substrate.CertifiedCoherenceGrowth

/-!
# Thermodynamic accounting for coherence capital

This module states the first honest generalized-second-law boundary for coherence capital.
It does **not** assert that capital rises spontaneously.  Instead it distinguishes:

* capital change `Delta C`;
* stored thermodynamic negentropy change `Delta N`;
* supplied dimensionless resource `beta W + I`;
* irreversible waste `Sigma`.

An explicit calibration witness may certify `scale * Delta C <= Delta N`, while an open-system
ledger certifies `beta W + I = Delta N + Sigma` with `Sigma >= 0`.  The derived law is

`0 <= beta W + I - scale * Delta C`.

Consequently a closed, unpowered step cannot have strict positive calibrated capital production.
At fixed positive temperature, the finite Gibbs identity further turns the stored-negentropy
bound into a nonequilibrium-free-energy bound.

The calibration and reservoir ledger remain named premises.  No theorem identifies Foundation's
model-defined capital with joules, KL divergence, heat, or mutual information without them.  A
path-probability-ratio construction and integral fluctuation theorem are the next layer.
-/

namespace Foundation.Rung0

open Foundation.Meta

namespace CoherenceCapitalThermodynamics

open FiniteMarkovThermodynamics
open FiniteNonequilibriumFreeEnergy
open CertifiedCoherenceGrowth

variable {S : Type*}

/-- Change in any nominated state resource. -/
def resourceChange (resource : S -> ℝ) (before after : S) : ℝ :=
  resource after - resource before

/-- Dimensionless resource supplied by isothermal work and usable information.  The chosen
normalization is `k_B = 1`, so `beta * work` and information are dimensionless. -/
def suppliedResource (beta workInput informationInput : ℝ) : ℝ :=
  beta * workInput + informationInput

/-- Residual resource not stored as the nominated negentropy. -/
def thermodynamicWaste
    (beta workInput informationInput negentropyChange : ℝ) : ℝ :=
  suppliedResource beta workInput informationInput - negentropyChange

/-- An open-system resource receipt.  It is deliberately an accounting predicate, not a claim
that a runtime or reservoir has supplied the values. -/
def IsOpenSystemResourceLedger
    (beta workInput informationInput negentropyChange : ℝ) : Prop :=
  0 <= thermodynamicWaste beta workInput informationInput negentropyChange

/-- A calibration witness for one transition: scaled coherence-capital gain fits inside the
increase of an operational negentropy resource. -/
def IsCapitalNegentropyConversion
    (scale capitalChange negentropyChange : ℝ) : Prop :=
  0 < scale ∧ scale * capitalChange <= negentropyChange

/-- Entropy-like residual after paying for a scaled coherence-capital change. -/
def generalizedCapitalEntropyProduction
    (scale beta workInput informationInput capitalChange : ℝ) : ℝ :=
  suppliedResource beta workInput informationInput - scale * capitalChange

/-- **Generalized capital second law, one-step form.**  A calibrated capital gain cannot exceed
the work-plus-information resource supplied to the open system.  The proof exposes the two
nonnegative pieces: unconverted negentropy headroom and thermodynamic waste. -/
theorem generalizedCapitalEntropyProduction_nonnegative
    {scale beta workInput informationInput capitalChange negentropyChange : ℝ}
    (hconversion : IsCapitalNegentropyConversion
      scale capitalChange negentropyChange)
    (hledger : IsOpenSystemResourceLedger
      beta workInput informationInput negentropyChange) :
    0 <= generalizedCapitalEntropyProduction
      scale beta workInput informationInput capitalChange := by
  unfold IsCapitalNegentropyConversion at hconversion
  unfold IsOpenSystemResourceLedger thermodynamicWaste at hledger
  unfold generalizedCapitalEntropyProduction
  linarith [hconversion.2, hledger]

/-- Equivalent budget presentation of the one-step law. -/
theorem scaledCapitalChange_le_suppliedResource
    {scale beta workInput informationInput capitalChange negentropyChange : ℝ}
    (hconversion : IsCapitalNegentropyConversion
      scale capitalChange negentropyChange)
    (hledger : IsOpenSystemResourceLedger
      beta workInput informationInput negentropyChange) :
    scale * capitalChange <= suppliedResource beta workInput informationInput := by
  exact sub_nonneg.mp
    (generalizedCapitalEntropyProduction_nonnegative hconversion hledger)

/-- A strictly positive calibrated capital gain requires strictly positive supplied resource.
This rejects creation of organized capital from a zero-resource void. -/
theorem positiveCapitalChange_requires_positiveResource
    {scale beta workInput informationInput capitalChange negentropyChange : ℝ}
    (hcapital : 0 < capitalChange)
    (hconversion : IsCapitalNegentropyConversion
      scale capitalChange negentropyChange)
    (hledger : IsOpenSystemResourceLedger
      beta workInput informationInput negentropyChange) :
    0 < suppliedResource beta workInput informationInput := by
  have hbound := scaledCapitalChange_le_suppliedResource hconversion hledger
  have hscaled : 0 < scale * capitalChange :=
    mul_pos hconversion.1 hcapital
  exact lt_of_lt_of_le hscaled hbound

/-- Hostile closed-system boundary: with zero work and zero imported information, calibrated
capital cannot increase. -/
theorem noInput_capitalChange_nonpositive
    {scale capitalChange negentropyChange : ℝ}
    (hconversion : IsCapitalNegentropyConversion scale capitalChange negentropyChange)
    (hledger : IsOpenSystemResourceLedger 0 0 0 negentropyChange) :
    capitalChange <= 0 := by
  have hbound := scaledCapitalChange_le_suppliedResource hconversion hledger
  unfold suppliedResource at hbound
  norm_num at hbound
  by_contra hnot
  have hcapital : 0 < capitalChange := lt_of_not_ge hnot
  have hpositive : 0 < scale * capitalChange :=
    mul_pos hconversion.1 hcapital
  linarith

/-- A certified nondecreasing-capital step with no supplied resource must be exactly neutral.
The transaction gate cannot turn bookkeeping into a perpetual-motion machine. -/
theorem certifiedNoInputStep_has_zeroProduction
    (capitalMeasure negentropyMeasure : S -> ℝ) (before after : S)
    {scale : ℝ}
    (hcertified : CertifiedStep capitalMeasure before after)
    (hconversion : IsCapitalNegentropyConversion scale
      (production capitalMeasure before after)
      (resourceChange negentropyMeasure before after))
    (hledger : IsOpenSystemResourceLedger 0 0 0
      (resourceChange negentropyMeasure before after)) :
    production capitalMeasure before after = 0 := by
  have hnonnegative := hcertified.productionNonnegative
  have hnonpositive := noInput_capitalChange_nonpositive hconversion hledger
  exact le_antisymm hnonpositive hnonnegative

/-- A finite collection of individually lawful transitions has nonnegative total generalized
capital entropy production. -/
theorem generalizedCapitalEntropyProduction_sum_nonnegative
    {κ : Type*} [Fintype κ]
    (scale beta workInput informationInput capitalChange negentropyChange : κ -> ℝ)
    (hconversion : forall k, IsCapitalNegentropyConversion
      (scale k) (capitalChange k) (negentropyChange k))
    (hledger : forall k, IsOpenSystemResourceLedger
      (beta k) (workInput k) (informationInput k) (negentropyChange k)) :
    0 <= ∑ k, generalizedCapitalEntropyProduction
      (scale k) (beta k) (workInput k) (informationInput k) (capitalChange k) :=
  Finset.sum_nonneg fun k _ =>
    generalizedCapitalEntropyProduction_nonnegative
      (hconversion k) (hledger k)

/-! ## Fixed-temperature Gibbs specialization -/

variable {ι : Type*} [Fintype ι] [Nonempty ι]

/-- At fixed energy landscape and temperature, a change in thermodynamic negentropy is exactly
`beta` times the corresponding change in nonequilibrium free energy. -/
theorem freeEnergyChange_eq_invBeta_mul_negentropyChange
    (beta : ℝ) (hbeta : beta ≠ 0) (energy : ι -> ℝ)
    (before after : StrictProbabilityDistribution ι) :
    nonequilibriumFreeEnergy beta energy after -
        nonequilibriumFreeEnergy beta energy before =
      (1 / beta) *
        (thermodynamicNegentropy beta energy after -
          thermodynamicNegentropy beta energy before) := by
  have hbefore := freeEnergy_sub_equilibrium_eq_relativeEntropy
    beta hbeta energy before
  have hafter := freeEnergy_sub_equilibrium_eq_relativeEntropy
    beta hbeta energy after
  linarith

/-- A calibrated increase in coherence capital requires at least the corresponding increase in
stored nonequilibrium free energy.  This theorem does not supply the calibration. -/
theorem capitalStorage_requires_freeEnergy
    (beta : ℝ) (hbeta : 0 < beta) (energy : ι -> ℝ)
    (before after : StrictProbabilityDistribution ι)
    (scale capitalChange : ℝ)
    (hconversion : IsCapitalNegentropyConversion scale capitalChange
      (thermodynamicNegentropy beta energy after -
        thermodynamicNegentropy beta energy before)) :
    (scale / beta) * capitalChange <=
      nonequilibriumFreeEnergy beta energy after -
        nonequilibriumFreeEnergy beta energy before := by
  have hfree := freeEnergyChange_eq_invBeta_mul_negentropyChange
    beta (ne_of_gt hbeta) energy before after
  have hscaled := mul_le_mul_of_nonneg_left hconversion.2
    (show 0 <= (1 / beta : ℝ) by positivity)
  rw [← hfree] at hscaled
  calc
    (scale / beta) * capitalChange =
        (1 / beta) * (scale * capitalChange) := by ring
    _ <= nonequilibriumFreeEnergy beta energy after -
        nonequilibriumFreeEnergy beta energy before := hscaled

/-! ## Registered proof nodes -/

def node_generalizedCapitalSecondLaw : NodeMeta :=
  { decl := ``generalizedCapitalEntropyProduction_nonnegative
    rung := 0
    kind := .proven
    root := .unrooted
    title := "GENERALIZED COHERENCE-CAPITAL SECOND LAW: explicit capital-to-negentropy calibration plus nonnegative open-system waste imply beta*W + I - scale*DeltaC >= 0"
    paper := "Oscillatory realization thermodynamics program; pathwise fluctuation theorem deferred" }

def node_positiveCapital_requiresResource : NodeMeta :=
  { decl := ``positiveCapitalChange_requires_positiveResource
    rung := 0
    kind := .proven
    root := .unrooted
    title := "NO FREE COHERENCE CAPITAL: every strictly positive calibrated capital increment requires strictly positive supplied work-or-information resource"
    paper := "Open-system negentropy accounting" }

def node_noInput_capitalNonpositive : NodeMeta :=
  { decl := ``noInput_capitalChange_nonpositive
    rung := 0
    kind := .proven
    root := .unrooted
    title := "HOSTILE CLOSED-SYSTEM BOUNDARY: zero work and zero information input forbid positive calibrated coherence-capital production"
    paper := "Open-system negentropy accounting; prevents perpetual-motion interpretation" }

def node_capitalStorage_requires_freeEnergy : NodeMeta :=
  { decl := ``capitalStorage_requires_freeEnergy
    rung := 0
    kind := .proven
    root := .unrooted
    title := "CAPITAL STORAGE COST: at fixed positive temperature, calibrated coherence-capital gain is bounded by the actual increase in finite nonequilibrium Gibbs free energy"
    paper := "Finite Gibbs resource specialization; physical calibration remains external" }

end CoherenceCapitalThermodynamics

end Foundation.Rung0
