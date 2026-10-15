import Foundation.Rung0_Substrate.FiniteMarkovThermodynamics

/-!
# Finite nonequilibrium free energy

For a finite energy landscape and inverse temperature `beta > 0`, this module constructs the
actual normalized Gibbs distribution and proves

`F[p] - F[equilibrium] = (1 / beta) * D(p || equilibrium)`.

Thus relative entropy is not merely a metaphorical "negative entropy": in this finite isothermal
model it is exactly excess free energy in thermal units.  The result is an equilibrium identity.
Work protocols, heat reservoirs, local detailed balance, and runtime calibration are not inferred.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace FiniteNonequilibriumFreeEnergy

open FiniteMarkovThermodynamics

variable {ι : Type*} [Fintype ι] [Nonempty ι]

/-- Finite Gibbs partition function for energy `energy` and inverse temperature `beta`. -/
noncomputable def gibbsPartition (beta : ℝ) (energy : ι -> ℝ) : ℝ :=
  ∑ i, Real.exp (-beta * energy i)

theorem gibbsPartition_positive (beta : ℝ) (energy : ι -> ℝ) :
    0 < gibbsPartition beta energy := by
  unfold gibbsPartition
  exact Finset.sum_pos (fun i _ => Real.exp_pos _) Finset.univ_nonempty

/-- The normalized full-support Gibbs equilibrium on a finite energy landscape. -/
noncomputable def gibbsEquilibrium
    (beta : ℝ) (energy : ι -> ℝ) : StrictProbabilityDistribution ι where
  probability i := Real.exp (-beta * energy i) / gibbsPartition beta energy
  positive i := div_pos (Real.exp_pos _) (gibbsPartition_positive beta energy)
  total := by
    rw [← Finset.sum_div, show (∑ i, Real.exp (-beta * energy i)) =
      gibbsPartition beta energy from rfl]
    exact div_self (ne_of_gt (gibbsPartition_positive beta energy))

/-- Mean internal energy. -/
def meanEnergy
    (p : StrictProbabilityDistribution ι) (energy : ι -> ℝ) : ℝ :=
  p.mean energy

/-- Isothermal nonequilibrium free energy in units with `k_B = 1`:
`F[p] = <E>_p - beta^-1 S[p]`. -/
noncomputable def nonequilibriumFreeEnergy
    (beta : ℝ) (energy : ι -> ℝ)
    (p : StrictProbabilityDistribution ι) : ℝ :=
  meanEnergy p energy - (1 / beta) * p.shannonEntropy

/-- Equilibrium Helmholtz free energy `-beta^-1 log Z`. -/
noncomputable def equilibriumFreeEnergy
    (beta : ℝ) (energy : ι -> ℝ) : ℝ :=
  -(1 / beta) * Real.log (gibbsPartition beta energy)

/-- Thermodynamic negentropy: relative entropy from the nominated Gibbs equilibrium. -/
noncomputable def thermodynamicNegentropy
    (beta : ℝ) (energy : ι -> ℝ)
    (p : StrictProbabilityDistribution ι) : ℝ :=
  p.relativeEntropy (gibbsEquilibrium beta energy)

theorem thermodynamicNegentropy_nonnegative
    (beta : ℝ) (energy : ι -> ℝ)
    (p : StrictProbabilityDistribution ι) :
    0 <= thermodynamicNegentropy beta energy p :=
  p.relativeEntropy_nonnegative (gibbsEquilibrium beta energy)

/-- Exact finite identity: excess nonequilibrium free energy is relative entropy divided by
inverse temperature. -/
theorem freeEnergy_sub_equilibrium_eq_relativeEntropy
    (beta : ℝ) (hbeta : beta ≠ 0) (energy : ι -> ℝ)
    (p : StrictProbabilityDistribution ι) :
    nonequilibriumFreeEnergy beta energy p -
        equilibriumFreeEnergy beta energy =
      (1 / beta) * thermodynamicNegentropy beta energy p := by
  let equilibrium := gibbsEquilibrium beta energy
  let Z := gibbsPartition beta energy
  have hZ : 0 < Z := gibbsPartition_positive beta energy
  have heqPositive : forall i, 0 < equilibrium.probability i :=
    equilibrium.positive
  have hlogEquilibrium : forall i,
      Real.log (equilibrium.probability i) =
        -beta * energy i - Real.log Z := by
    intro i
    change Real.log (Real.exp (-beta * energy i) / Z) = _
    rw [Real.log_div (Real.exp_ne_zero _) (ne_of_gt hZ), Real.log_exp]
  have hD : thermodynamicNegentropy beta energy p =
      (∑ i, p.probability i * Real.log (p.probability i)) +
        beta * meanEnergy p energy + Real.log Z := by
    unfold thermodynamicNegentropy StrictProbabilityDistribution.relativeEntropy
    change (∑ i, p.probability i *
      Real.log (p.probability i / equilibrium.probability i)) = _
    calc
      (∑ i, p.probability i *
          Real.log (p.probability i / equilibrium.probability i)) =
          ∑ i, (p.probability i * Real.log (p.probability i) +
            beta * (p.probability i * energy i) +
            Real.log Z * p.probability i) := by
        apply Finset.sum_congr rfl
        intro i _
        rw [Real.log_div (ne_of_gt (p.positive i))
          (ne_of_gt (heqPositive i)), hlogEquilibrium i]
        ring
      _ = (∑ i, p.probability i * Real.log (p.probability i)) +
          beta * (∑ i, p.probability i * energy i) +
          Real.log Z * (∑ i, p.probability i) := by
        rw [Finset.sum_add_distrib, Finset.sum_add_distrib,
          Finset.mul_sum, Finset.mul_sum]
      _ = (∑ i, p.probability i * Real.log (p.probability i)) +
          beta * meanEnergy p energy + Real.log Z := by
        rw [p.total, mul_one]
        rfl
  rw [hD]
  unfold nonequilibriumFreeEnergy equilibriumFreeEnergy
  unfold StrictProbabilityDistribution.shannonEntropy
  field_simp
  ring

/-- Gibbs equilibrium minimizes finite nonequilibrium free energy at positive temperature. -/
theorem equilibriumFreeEnergy_le
    (beta : ℝ) (hbeta : 0 < beta) (energy : ι -> ℝ)
    (p : StrictProbabilityDistribution ι) :
    equilibriumFreeEnergy beta energy <=
      nonequilibriumFreeEnergy beta energy p := by
  have hid := freeEnergy_sub_equilibrium_eq_relativeEntropy
    beta (ne_of_gt hbeta) energy p
  have hD := thermodynamicNegentropy_nonnegative beta energy p
  have hinv : 0 <= (1 / beta : ℝ) := by positivity
  have hnonneg : 0 <= (1 / beta) * thermodynamicNegentropy beta energy p :=
    mul_nonneg hinv hD
  linarith

def node_thermodynamicNegentropy_nonnegative : NodeMeta :=
  { decl := ``thermodynamicNegentropy_nonnegative
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE THERMODYNAMIC NEGENTROPY: KL distance from the exact Gibbs equilibrium is nonnegative; it is a resource distance, not negative total entropy"
    paper := "Finite nonequilibrium statistical mechanics" }

def node_freeEnergy_relativeEntropy : NodeMeta :=
  { decl := ``freeEnergy_sub_equilibrium_eq_relativeEntropy
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE NONEQUILIBRIUM FREE ENERGY: F[p]-F[eq] = beta^-1 D(p||eq), exactly identifying relative entropy with excess free energy in thermal units"
    paper := "Finite isothermal Gibbs ensemble; work protocol and runtime realization deferred" }

def node_equilibriumFreeEnergy_minimal : NodeMeta :=
  { decl := ``equilibriumFreeEnergy_le
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE GIBBS VARIATIONAL BOUND: at positive inverse temperature the normalized Gibbs state minimizes nonequilibrium free energy"
    paper := "Finite Gibbs variational principle" }

end FiniteNonequilibriumFreeEnergy

end Foundation.Rung0
