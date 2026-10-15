import Foundation.Rung0_Substrate.SparseOscillatorFluctuationTheorem

/-!
# Finite phase-grid generator consistency

This module supplies the next finite bridge toward a noisy Kuramoto/Langevin limit.  A thermal
edge at mesh width `h` has rate

`mu / (beta * h^2) * exp (-(beta/2) * (E(y)-E(x)))`.

The rate has exact local detailed balance and the diffusive `h^-2` clock.  For the two neighbors
of one coordinate, the jump generator decomposes exactly into a central first difference times a
drift coefficient plus a central second difference times a diffusion coefficient.  A quantitative
consistency theorem then exposes all four required errors rather than assuming a limiting SDE:
first-difference error, second-difference error, drift-coefficient error, and diffusion-coefficient
error.  The coordinatewise theorem sums to a finite multi-oscillator generator bound.

Concrete cyclic phase grids use Foundation's finite Kuramoto energy and a dyadic mesh that halves
exactly at each refinement level.  The module does not prove the four errors tend to zero, does not
construct a stochastic process, and does not claim runtime conformance.  Those are the remaining
analytic and implementation obligations.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace FinitePhaseGridGeneratorConsistency

open FiniteNoisyOscillatorThermodynamics
open FiniteNonequilibriumFreeEnergy
open SparseNoisyOscillatorThermodynamics

variable {State : Type*}

/-! ## Thermal edge rates and exact detailed balance -/

/-- Diffusion-scaled, symmetric-splitting thermal rate on one oriented edge. -/
noncomputable def thermalEdgeRate
    (mobility beta mesh : ℝ) (energy : State → ℝ) (x y : State) : ℝ :=
  mobility / (beta * mesh ^ 2) *
    Real.exp (-(beta / 2) * (energy y - energy x))

theorem thermalEdgeRate_positive
    (mobility beta mesh : ℝ) (energy : State → ℝ) (x y : State)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) (hmesh : 0 < mesh) :
    0 < thermalEdgeRate mobility beta mesh energy x y := by
  unfold thermalEdgeRate
  exact mul_pos (div_pos hmobility (mul_pos hbeta (sq_pos_of_pos hmesh)))
    (Real.exp_pos _)

/-- Exact edge-level detailed balance.  The `h^-2` prefactor cancels from the ratio. -/
theorem thermalEdgeRate_ratio
    (mobility beta mesh : ℝ) (energy : State → ℝ) (x y : State)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) (hmesh : 0 < mesh) :
    thermalEdgeRate mobility beta mesh energy x y /
      thermalEdgeRate mobility beta mesh energy y x =
      Real.exp (-beta * (energy y - energy x)) := by
  unfold thermalEdgeRate
  have hprefactor : mobility / (beta * mesh ^ 2) ≠ 0 :=
    ne_of_gt (div_pos hmobility (mul_pos hbeta (sq_pos_of_pos hmesh)))
  have hreverse : Real.exp (-(beta / 2) * (energy x - energy y)) ≠ 0 :=
    Real.exp_ne_zero _
  field_simp
  rw [← Real.exp_add]
  congr 1
  ring

theorem log_thermalEdgeRate_ratio
    (mobility beta mesh : ℝ) (energy : State → ℝ) (x y : State)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) (hmesh : 0 < mesh) :
    Real.log (thermalEdgeRate mobility beta mesh energy x y /
      thermalEdgeRate mobility beta mesh energy y x) =
      -beta * (energy y - energy x) := by
  rw [thermalEdgeRate_ratio mobility beta mesh energy x y
    hmobility hbeta hmesh, Real.log_exp]

/-! ## Exact local generator decomposition -/

noncomputable def centralFirstDifference
    (mesh _center forward backward : ℝ) : ℝ :=
  (forward - backward) / (2 * mesh)

noncomputable def centralSecondDifference
    (mesh center forward backward : ℝ) : ℝ :=
  (forward - 2 * center + backward) / mesh ^ 2

def localJumpGenerator
    (forwardRate backwardRate center forward backward : ℝ) : ℝ :=
  forwardRate * (forward - center) + backwardRate * (backward - center)

/-- Coefficient of the central second difference. -/
noncomputable def discreteDiffusionCoefficient
    (mesh forwardRate backwardRate : ℝ) : ℝ :=
  mesh ^ 2 / 2 * (forwardRate + backwardRate)

/-- Coefficient of the central first difference. -/
def discreteDriftCoefficient
    (mesh forwardRate backwardRate : ℝ) : ℝ :=
  mesh * (forwardRate - backwardRate)

/-- The jump generator is *exactly* central diffusion plus central drift. -/
theorem localJumpGenerator_eq_centralDecomposition
    (mesh forwardRate backwardRate center forward backward : ℝ)
    (hmesh : mesh ≠ 0) :
    localJumpGenerator forwardRate backwardRate center forward backward =
      discreteDiffusionCoefficient mesh forwardRate backwardRate *
          centralSecondDifference mesh center forward backward +
        discreteDriftCoefficient mesh forwardRate backwardRate *
          centralFirstDifference mesh center forward backward := by
  unfold localJumpGenerator discreteDiffusionCoefficient discreteDriftCoefficient
    centralFirstDifference centralSecondDifference
  field_simp
  ring

/-- The target overdamped Langevin generator at one coordinate:
`(mu/beta) f'' - mu E' f'`. -/
noncomputable def localLangevinGenerator
    (mobility beta energyDerivative observableDerivative observableSecondDerivative : ℝ) : ℝ :=
  mobility / beta * observableSecondDerivative -
    mobility * energyDerivative * observableDerivative

/-- Four visible approximation obligations for one grid stencil.  No convergence result is stored
in the certificate. -/
structure LocalGeneratorConsistencyCertificate
    (mesh forwardRate backwardRate center forward backward
      mobility beta energyDerivative observableDerivative
      observableSecondDerivative : ℝ) where
  firstError : ℝ
  secondError : ℝ
  diffusionError : ℝ
  driftError : ℝ
  firstError_nonnegative : 0 ≤ firstError
  secondError_nonnegative : 0 ≤ secondError
  diffusionError_nonnegative : 0 ≤ diffusionError
  driftError_nonnegative : 0 ≤ driftError
  first_bound :
    |centralFirstDifference mesh center forward backward - observableDerivative| ≤ firstError
  second_bound :
    |centralSecondDifference mesh center forward backward - observableSecondDerivative| ≤
      secondError
  diffusion_bound :
    |discreteDiffusionCoefficient mesh forwardRate backwardRate - mobility / beta| ≤
      diffusionError
  drift_bound :
    |discreteDriftCoefficient mesh forwardRate backwardRate +
      mobility * energyDerivative| ≤ driftError

namespace LocalGeneratorConsistencyCertificate

/-- Quantitative one-coordinate generator consistency.  Every term on the right is a checkable
finite-grid remainder. -/
theorem local_error_bound
    {mesh forwardRate backwardRate center forward backward
      mobility beta energyDerivative observableDerivative
      observableSecondDerivative : ℝ}
    (certificate : LocalGeneratorConsistencyCertificate mesh forwardRate backwardRate
      center forward backward mobility beta energyDerivative observableDerivative
      observableSecondDerivative)
    (hmesh : mesh ≠ 0) :
    |localJumpGenerator forwardRate backwardRate center forward backward -
        localLangevinGenerator mobility beta energyDerivative observableDerivative
          observableSecondDerivative| ≤
      |discreteDiffusionCoefficient mesh forwardRate backwardRate| *
          certificate.secondError +
        certificate.diffusionError * |observableSecondDerivative| +
        |discreteDriftCoefficient mesh forwardRate backwardRate| *
          certificate.firstError +
        certificate.driftError * |observableDerivative| := by
  let diffusion := discreteDiffusionCoefficient mesh forwardRate backwardRate
  let drift := discreteDriftCoefficient mesh forwardRate backwardRate
  let second := centralSecondDifference mesh center forward backward
  let first := centralFirstDifference mesh center forward backward
  have hexact :
      localJumpGenerator forwardRate backwardRate center forward backward -
          localLangevinGenerator mobility beta energyDerivative observableDerivative
            observableSecondDerivative =
        diffusion * (second - observableSecondDerivative) +
          (diffusion - mobility / beta) * observableSecondDerivative +
          drift * (first - observableDerivative) +
          (drift + mobility * energyDerivative) * observableDerivative := by
    rw [localJumpGenerator_eq_centralDecomposition _ _ _ _ _ _ hmesh]
    unfold localLangevinGenerator
    change diffusion * second + drift * first -
        (mobility / beta * observableSecondDerivative -
          mobility * energyDerivative * observableDerivative) = _
    ring
  rw [hexact]
  calc
    |diffusion * (second - observableSecondDerivative) +
        (diffusion - mobility / beta) * observableSecondDerivative +
        drift * (first - observableDerivative) +
        (drift + mobility * energyDerivative) * observableDerivative| ≤
      |diffusion * (second - observableSecondDerivative)| +
        |(diffusion - mobility / beta) * observableSecondDerivative| +
        |drift * (first - observableDerivative)| +
        |(drift + mobility * energyDerivative) * observableDerivative| := by
          calc
            _ ≤ |diffusion * (second - observableSecondDerivative) +
                (diffusion - mobility / beta) * observableSecondDerivative +
                drift * (first - observableDerivative)| +
                |(drift + mobility * energyDerivative) * observableDerivative| :=
              abs_add_le _ _
            _ ≤ (|diffusion * (second - observableSecondDerivative) +
                  (diffusion - mobility / beta) * observableSecondDerivative| +
                |drift * (first - observableDerivative)|) +
                |(drift + mobility * energyDerivative) * observableDerivative| := by
              gcongr
              exact abs_add_le _ _
            _ ≤ (|diffusion * (second - observableSecondDerivative)| +
                  |(diffusion - mobility / beta) * observableSecondDerivative| +
                |drift * (first - observableDerivative)|) +
                |(drift + mobility * energyDerivative) * observableDerivative| := by
              gcongr
              exact abs_add_le _ _
            _ = _ := by ring
    _ = |diffusion| * |second - observableSecondDerivative| +
        |diffusion - mobility / beta| * |observableSecondDerivative| +
        |drift| * |first - observableDerivative| +
        |drift + mobility * energyDerivative| * |observableDerivative| := by
          simp only [abs_mul]
    _ ≤ |diffusion| * certificate.secondError +
        certificate.diffusionError * |observableSecondDerivative| +
        |drift| * certificate.firstError +
        certificate.driftError * |observableDerivative| := by
          have hsecond : |diffusion| * |second - observableSecondDerivative| ≤
              |diffusion| * certificate.secondError := by
            exact mul_le_mul_of_nonneg_left certificate.second_bound
              (abs_nonneg diffusion)
          have hdiffusion : |diffusion - mobility / beta| *
              |observableSecondDerivative| ≤
              certificate.diffusionError * |observableSecondDerivative| := by
            exact mul_le_mul_of_nonneg_right certificate.diffusion_bound
              (abs_nonneg observableSecondDerivative)
          have hfirst : |drift| * |first - observableDerivative| ≤
              |drift| * certificate.firstError := by
            exact mul_le_mul_of_nonneg_left certificate.first_bound (abs_nonneg drift)
          have hdrift : |drift + mobility * energyDerivative| * |observableDerivative| ≤
              certificate.driftError * |observableDerivative| := by
            exact mul_le_mul_of_nonneg_right certificate.drift_bound
              (abs_nonneg observableDerivative)
          exact add_le_add (add_le_add (add_le_add hsecond hdiffusion) hfirst) hdrift

end LocalGeneratorConsistencyCertificate

/-! ## Finite multi-oscillator generator -/

variable {Coordinate : Type*} [Fintype Coordinate]

def finiteGridJumpGenerator
    (forwardRate backwardRate center forward backward : Coordinate → ℝ) : ℝ :=
  ∑ i, localJumpGenerator (forwardRate i) (backwardRate i)
    (center i) (forward i) (backward i)

noncomputable def finiteLangevinGenerator
    (mobility beta : ℝ)
    (energyDerivative observableDerivative observableSecondDerivative : Coordinate → ℝ) : ℝ :=
  ∑ i, localLangevinGenerator mobility beta (energyDerivative i)
    (observableDerivative i) (observableSecondDerivative i)

/-- Coordinatewise consistency sums to a finite-system consistency bound. -/
theorem finiteGridGenerator_error_bound
    (mesh mobility beta : ℝ)
    (forwardRate backwardRate center forward backward : Coordinate → ℝ)
    (energyDerivative observableDerivative observableSecondDerivative : Coordinate → ℝ)
    (certificate : ∀ i, LocalGeneratorConsistencyCertificate mesh
      (forwardRate i) (backwardRate i) (center i) (forward i) (backward i)
      mobility beta (energyDerivative i) (observableDerivative i)
      (observableSecondDerivative i))
    (hmesh : mesh ≠ 0) :
    |finiteGridJumpGenerator forwardRate backwardRate center forward backward -
        finiteLangevinGenerator mobility beta energyDerivative observableDerivative
          observableSecondDerivative| ≤
      ∑ i, (|discreteDiffusionCoefficient mesh (forwardRate i) (backwardRate i)| *
          (certificate i).secondError +
        (certificate i).diffusionError * |observableSecondDerivative i| +
        |discreteDriftCoefficient mesh (forwardRate i) (backwardRate i)| *
          (certificate i).firstError +
        (certificate i).driftError * |observableDerivative i|) := by
  unfold finiteGridJumpGenerator finiteLangevinGenerator
  rw [← Finset.sum_sub_distrib]
  apply le_trans (Finset.abs_sum_le_sum_abs
    (fun i => localJumpGenerator (forwardRate i) (backwardRate i)
      (center i) (forward i) (backward i) -
      localLangevinGenerator mobility beta (energyDerivative i)
        (observableDerivative i) (observableSecondDerivative i)) Finset.univ)
  exact Finset.sum_le_sum fun i _ => (certificate i).local_error_bound hmesh

/-! ## Concrete cyclic and dyadic phase grids -/

noncomputable def cyclicPhaseMesh (resolution : ℕ) : ℝ :=
  2 * Real.pi / resolution

theorem cyclicPhaseMesh_positive {resolution : ℕ} (hresolution : 0 < resolution) :
    0 < cyclicPhaseMesh resolution := by
  unfold cyclicPhaseMesh
  exact div_pos (mul_pos (by norm_num) Real.pi_pos) (Nat.cast_pos.mpr hresolution)

noncomputable def cyclicPhaseValue (resolution : ℕ) (phase : Fin resolution) : ℝ :=
  2 * Real.pi * phase / resolution

def cyclicSucc {resolution : ℕ} (hresolution : 0 < resolution)
    (phase : Fin resolution) : Fin resolution :=
  ⟨(phase + 1) % resolution, Nat.mod_lt _ hresolution⟩

def cyclicPred {resolution : ℕ} (hresolution : 0 < resolution)
    (phase : Fin resolution) : Fin resolution :=
  ⟨(phase + resolution - 1) % resolution, Nat.mod_lt _ hresolution⟩

abbrev CyclicPhaseConfiguration (sites resolution : ℕ) :=
  FinitePhaseConfiguration sites resolution

def cyclicForwardConfiguration {sites resolution : ℕ}
    (hresolution : 0 < resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) :
    CyclicPhaseConfiguration sites resolution :=
  Function.update configuration site (cyclicSucc hresolution (configuration site))

def cyclicBackwardConfiguration {sites resolution : ℕ}
    (hresolution : 0 < resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) :
    CyclicPhaseConfiguration sites resolution :=
  Function.update configuration site (cyclicPred hresolution (configuration site))

def dyadicResolution (level : ℕ) : ℕ := 4 * 2 ^ level

noncomputable def dyadicPhaseMesh (level : ℕ) : ℝ := cyclicPhaseMesh (dyadicResolution level)

theorem dyadicResolution_positive (level : ℕ) : 0 < dyadicResolution level := by
  unfold dyadicResolution
  exact Nat.mul_pos (by norm_num) (pow_pos (by norm_num) level)

theorem dyadicPhaseMesh_positive (level : ℕ) : 0 < dyadicPhaseMesh level :=
  cyclicPhaseMesh_positive (dyadicResolution_positive level)

/-- Every dyadic refinement halves the angular mesh exactly. -/
theorem dyadicPhaseMesh_succ (level : ℕ) :
    dyadicPhaseMesh (level + 1) = dyadicPhaseMesh level / 2 := by
  unfold dyadicPhaseMesh cyclicPhaseMesh dyadicResolution
  rw [pow_succ]
  push_cast
  ring

/-! ## Actual finite Kuramoto grid specialization -/

noncomputable def finiteGridKuramotoEdgeRate
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (x y : CyclicPhaseConfiguration sites resolution) : ℝ :=
  thermalEdgeRate mobility beta (cyclicPhaseMesh resolution)
    (finiteKuramotoEnergy K (cyclicPhaseValue resolution)) x y

theorem finiteGridKuramotoEdge_localDetailedBalance
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (x y : CyclicPhaseConfiguration sites resolution)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    Real.log (finiteGridKuramotoEdgeRate mobility beta K x y /
      finiteGridKuramotoEdgeRate mobility beta K y x) =
      -beta * (finiteKuramotoEnergy K (cyclicPhaseValue resolution) y -
        finiteKuramotoEnergy K (cyclicPhaseValue resolution) x) := by
  exact log_thermalEdgeRate_ratio mobility beta (cyclicPhaseMesh resolution)
    (finiteKuramotoEnergy K (cyclicPhaseValue resolution)) x y
    hmobility hbeta (cyclicPhaseMesh_positive (NeZero.pos resolution))

/-! ## Binding the scaled edge to sparse thermodynamics -/

variable {Allowed : State → State → Prop}

/-- The symmetric attempt clock whose destination-Boltzmann bias is exactly `thermalEdgeRate`.
The energy average in the attempt is not an extra physical force; it is the symmetric carrier that
turns the earlier sparse Gibbs construction into the half-energy-split rate. -/
noncomputable def diffusionScaledSupportedAttempts
    (allowed_symmetric : ∀ x y, Allowed x y ↔ Allowed y x)
    (allowed_irrefl : ∀ x, ¬Allowed x x)
    (mobility beta mesh : ℝ) (energy : State → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) (hmesh : 0 < mesh) :
    SymmetricSupportedAttempts State Allowed := by
  classical
  exact
    { attempt := fun x y => if Allowed x y then
        mobility / (beta * mesh ^ 2) *
          Real.exp ((beta / 2) * (energy x + energy y)) else 0
      zero_of_forbidden := fun x y h => by simp [h]
      positive_of_allowed := fun x y h => by
        simp only [if_pos h]
        exact mul_pos (div_pos hmobility (mul_pos hbeta (sq_pos_of_pos hmesh)))
          (Real.exp_pos _)
      symmetric := fun x y => by
        by_cases hxy : Allowed x y
        · have hyx := (allowed_symmetric x y).mp hxy
          simp only [if_pos hxy, if_pos hyx]
          congr 2
          ring
        · have hyx : ¬Allowed y x := fun hyx => hxy ((allowed_symmetric x y).mpr hyx)
          simp [hxy, hyx]
      allowed_symmetric := allowed_symmetric
      allowed_irrefl := allowed_irrefl }

/-- On every supported edge, the generic sparse Gibbs construction and the diffusion-scaled
half-energy-split rate are definitionally connected. -/
theorem diffusionScaled_boltzmannRate_eq_thermalEdgeRate
    (allowed_symmetric : ∀ x y, Allowed x y ↔ Allowed y x)
    (allowed_irrefl : ∀ x, ¬Allowed x x)
    (mobility beta mesh : ℝ) (energy : State → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) (hmesh : 0 < mesh)
    {x y : State} (hxy : Allowed x y) :
    ((diffusionScaledSupportedAttempts allowed_symmetric allowed_irrefl
      mobility beta mesh energy hmobility hbeta hmesh).boltzmannRates beta energy).rate x y =
      thermalEdgeRate mobility beta mesh energy x y := by
  rw [SymmetricSupportedAttempts.boltzmannRates_apply_of_allowed _ beta energy hxy]
  unfold diffusionScaledSupportedAttempts thermalEdgeRate
  simp only [if_pos hxy]
  rw [mul_assoc, ← Real.exp_add]
  congr 2
  ring

/-- Nearest-neighbor support on the cyclic phase alphabet.  The explicit inequality makes
irreflexivity independent of small-grid pathologies; the dyadic family has resolution at least 4. -/
def CyclicNearestNeighborMove {sites resolution : ℕ}
    (hresolution : 0 < resolution)
    (x y : CyclicPhaseConfiguration sites resolution) : Prop :=
  ∃ site, x ≠ y ∧
    (y site = cyclicSucc hresolution (x site) ∨
      x site = cyclicSucc hresolution (y site)) ∧
    ∀ other, other ≠ site → x other = y other

theorem cyclicNearestNeighborMove_symmetric {sites resolution : ℕ}
    (hresolution : 0 < resolution)
    (x y : CyclicPhaseConfiguration sites resolution) :
    CyclicNearestNeighborMove hresolution x y ↔
      CyclicNearestNeighborMove hresolution y x := by
  constructor <;> rintro ⟨site, hne, hneighbor, hother⟩
  · exact ⟨site, Ne.symm hne, hneighbor.symm,
      fun other h => (hother other h).symm⟩
  · exact ⟨site, Ne.symm hne, hneighbor.symm,
      fun other h => (hother other h).symm⟩

theorem cyclicNearestNeighborMove_irrefl {sites resolution : ℕ}
    (hresolution : 0 < resolution)
    (x : CyclicPhaseConfiguration sites resolution) :
    ¬CyclicNearestNeighborMove hresolution x x := by
  rintro ⟨_, hne, _, _⟩
  exact hne rfl

/-- Exact sparse CTMC obtained by inserting the cyclic nearest-neighbor support and actual
Kuramoto energy into the previous reversible sparse thermodynamic construction. -/
noncomputable def cyclicGridSparseKuramotoRates
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    ReversibleSparseMarkovRates (CyclicPhaseConfiguration sites resolution) :=
  (diffusionScaledSupportedAttempts
    (cyclicNearestNeighborMove_symmetric (NeZero.pos resolution))
    (cyclicNearestNeighborMove_irrefl (NeZero.pos resolution))
    mobility beta (cyclicPhaseMesh resolution)
    (finiteKuramotoEnergy K (cyclicPhaseValue resolution))
    hmobility hbeta (cyclicPhaseMesh_positive (NeZero.pos resolution))).boltzmannRates
      beta (finiteKuramotoEnergy K (cyclicPhaseValue resolution))

theorem cyclicGridSparseKuramotoRate_eq_thermalEdgeRate
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    {x y : CyclicPhaseConfiguration sites resolution}
    (hxy : CyclicNearestNeighborMove (NeZero.pos resolution) x y) :
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate x y =
      finiteGridKuramotoEdgeRate mobility beta K x y := by
  exact diffusionScaled_boltzmannRate_eq_thermalEdgeRate
    (cyclicNearestNeighborMove_symmetric (NeZero.pos resolution))
    (cyclicNearestNeighborMove_irrefl (NeZero.pos resolution))
    mobility beta (cyclicPhaseMesh resolution)
    (finiteKuramotoEnergy K (cyclicPhaseValue resolution))
    hmobility hbeta (cyclicPhaseMesh_positive (NeZero.pos resolution)) hxy

theorem cyclicGridSparseKuramoto_gibbsDetailedBalance
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).DetailedBalance
      (gibbsEquilibrium beta
        (finiteKuramotoEnergy K (cyclicPhaseValue resolution))) :=
  SymmetricSupportedAttempts.boltzmannRates_detailedBalance _ beta
    (finiteKuramotoEnergy K (cyclicPhaseValue resolution))

/-- The actual two-neighbor grid generator for one oscillator coordinate, using the certified
finite Kuramoto energy at the cyclic forward and backward configurations. -/
noncomputable def finiteGridKuramotoLocalGenerator
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (observable : CyclicPhaseConfiguration sites resolution → ℝ)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) : ℝ :=
  let forward := cyclicForwardConfiguration (NeZero.pos resolution) configuration site
  let backward := cyclicBackwardConfiguration (NeZero.pos resolution) configuration site
  localJumpGenerator
    (finiteGridKuramotoEdgeRate mobility beta K configuration forward)
    (finiteGridKuramotoEdgeRate mobility beta K configuration backward)
    (observable configuration) (observable forward) (observable backward)

/-- The concrete local Kuramoto grid generator has the exact central decomposition. -/
theorem finiteGridKuramotoLocalGenerator_eq_centralDecomposition
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (observable : CyclicPhaseConfiguration sites resolution → ℝ)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) :
    let forward := cyclicForwardConfiguration (NeZero.pos resolution) configuration site
    let backward := cyclicBackwardConfiguration (NeZero.pos resolution) configuration site
    finiteGridKuramotoLocalGenerator mobility beta K observable configuration site =
      discreteDiffusionCoefficient (cyclicPhaseMesh resolution)
          (finiteGridKuramotoEdgeRate mobility beta K configuration forward)
          (finiteGridKuramotoEdgeRate mobility beta K configuration backward) *
        centralSecondDifference (cyclicPhaseMesh resolution)
          (observable configuration) (observable forward) (observable backward) +
      discreteDriftCoefficient (cyclicPhaseMesh resolution)
          (finiteGridKuramotoEdgeRate mobility beta K configuration forward)
          (finiteGridKuramotoEdgeRate mobility beta K configuration backward) *
        centralFirstDifference (cyclicPhaseMesh resolution)
          (observable configuration) (observable forward) (observable backward) := by
  dsimp [finiteGridKuramotoLocalGenerator]
  exact localJumpGenerator_eq_centralDecomposition _ _ _ _ _ _
    (ne_of_gt (cyclicPhaseMesh_positive (NeZero.pos resolution)))

/-- The quantitative consistency theorem instantiated on the actual finite Kuramoto grid.  The
certificate contains only the four analytic remainder bounds; the generator itself is no longer
an abstract free scalar. -/
theorem finiteGridKuramotoLocalGenerator_error_bound
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (observable : CyclicPhaseConfiguration sites resolution → ℝ)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites)
    (energyDerivative observableDerivative observableSecondDerivative : ℝ)
    (certificate :
      let forward := cyclicForwardConfiguration (NeZero.pos resolution) configuration site
      let backward := cyclicBackwardConfiguration (NeZero.pos resolution) configuration site
      LocalGeneratorConsistencyCertificate (cyclicPhaseMesh resolution)
        (finiteGridKuramotoEdgeRate mobility beta K configuration forward)
        (finiteGridKuramotoEdgeRate mobility beta K configuration backward)
        (observable configuration) (observable forward) (observable backward)
        mobility beta energyDerivative observableDerivative observableSecondDerivative) :
    let forward := cyclicForwardConfiguration (NeZero.pos resolution) configuration site
    let backward := cyclicBackwardConfiguration (NeZero.pos resolution) configuration site
    |finiteGridKuramotoLocalGenerator mobility beta K observable configuration site -
        localLangevinGenerator mobility beta energyDerivative observableDerivative
          observableSecondDerivative| ≤
      |discreteDiffusionCoefficient (cyclicPhaseMesh resolution)
          (finiteGridKuramotoEdgeRate mobility beta K configuration forward)
          (finiteGridKuramotoEdgeRate mobility beta K configuration backward)| *
          certificate.secondError +
        certificate.diffusionError * |observableSecondDerivative| +
        |discreteDriftCoefficient (cyclicPhaseMesh resolution)
          (finiteGridKuramotoEdgeRate mobility beta K configuration forward)
          (finiteGridKuramotoEdgeRate mobility beta K configuration backward)| *
          certificate.firstError +
        certificate.driftError * |observableDerivative| := by
  dsimp only
  exact certificate.local_error_bound
    (ne_of_gt (cyclicPhaseMesh_positive (NeZero.pos resolution)))

/-! ## Registered proof nodes -/

def node_thermalGridEdge_localDetailedBalance : NodeMeta :=
  { decl := ``finiteGridKuramotoEdge_localDetailedBalance
    rung := 0
    kind := .proven
    root := .rooted
    title := "DIFFUSION-SCALED KURAMOTO EDGE LAW: h^-2 symmetric-splitting rates on every finite cyclic phase grid obey exact local detailed balance"
    paper := "Finite phase-grid bridge toward overdamped noisy Kuramoto dynamics" }

def node_gridGenerator_exactDecomposition : NodeMeta :=
  { decl := ``localJumpGenerator_eq_centralDecomposition
    rung := 0
    kind := .proven
    root := .mathematics
    title := "GRID GENERATOR DECOMPOSITION: every two-neighbor jump generator is exactly discrete diffusion times the central second difference plus discrete drift times the central first difference"
    paper := "Finite-difference generator algebra; no limit assumed" }

def node_gridGenerator_quantitativeConsistency : NodeMeta :=
  { decl := ``finiteGridGenerator_error_bound
    rung := 0
    kind := .proven
    root := .mathematics
    imports := ["receipt: FinitePhaseGridGeneratorConsistency.LocalGeneratorConsistencyCertificate"]
    title := "FINITE GRID-TO-LANGEVIN CONSISTENCY BOUND: explicit derivative and coefficient remainders control the full multi-oscillator generator error"
    paper := "Quantitative consistency target; analytic remainder convergence deferred" }

end FinitePhaseGridGeneratorConsistency

end Foundation.Rung0
