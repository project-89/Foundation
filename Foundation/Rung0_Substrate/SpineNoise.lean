import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.SpineDrive
import Foundation.Rung0_Substrate.SpineEP
import Foundation.Rung0_Substrate.FiniteNoisyOscillatorThermodynamics
import Foundation.Rung0_Substrate.SparseNoisyOscillatorThermodynamics
import Foundation.Rung0_Substrate.FiniteOscillatorFluctuationTheorem
import Foundation.Rung0_Substrate.SparseOscillatorFluctuationTheorem
import Foundation.Rung0_Substrate.FinitePhaseGridGeneratorConsistency
import Foundation.Rung0_Substrate.FinitePeriodicGeneratorConvergence
import Foundation.Rung0_Substrate.DyadicKuramotoGeneratorDynkinBinding
import Foundation.Rung0_Substrate.SparseKuramotoGibbsLimitBinding
import Foundation.Rung0_Substrate.ThermalJointCoherenceAscent
import Foundation.Rung0_Substrate.DyadicClockedOscillatorBinding

/-!
# Rung 0 (substrate) — THE NOISE LAW ON THE SPINE: A_φ + ξ at temperature T

Canon §3 (`docs/COHERENCE_FIRST_FOUNDATION.md`) writes `φ̇_i = ω_i + Σ_j K_ij a_i a_j sin(φ_j − φ_i) + d_i + ξ_i`.
`Spine.lean` states the deterministic part (`phaseDrift`, `canonPhaseFlow`) and omits `ξ`. Decision 2026-10-15
(Michael) adds the noise law to the spine. This file states it as DEFINITIONS over the Primitives at temperature `T`, in
the three forms the tree already uses, and proves ROOTING LEMMAS that identify the tree's noisy-oscillator objects (the
`unrooted` NOISE family) with them. No new axioms (decision 2026-10-14); that a physical substrate obeys the law is
empirical.

THE LAW (definitions over `Oscillator`, `Coupling`, `Spine.State`):
* Gibbs law. `boltzmannWeight T K s = exp(−A_H(s)/T)`. `gibbsLaw T K amp phaseValue` is the Gibbs law on a finite phase
  grid, amplitudes frozen at `amp`. `torusGibbsLaw T K` is the continuum law: Haar measure on the phase torus tilted by
  `exp(−A_H/T)`, unit amplitude.
* Grid jump form. `jumpRate`: a symmetric attempt clock times the destination's Boltzmann weight. `jumpRates` has full
  support; `singleSiteRates` moves one oscillator at a time.
* Diffusive form. `edgeRate T μ h`: a hop `φ → ψ` at rate `μT/h² · exp(−(A_H(ψ) − A_H(φ))/(2T))`. `cyclicNoiseRates`
  is this law on the cyclic grid `2πk/m`; `gridGenerator` is its jump generator on real phases.
* Continuum form. `langevinGenerator T K amp`: `𝓛f = Σ_i (A_φ,i ∂_i f + T ∂_i² f)`, the generator of
  `dφ_i = A_φ,i dt + √(2T) dW_i` with `A_φ = phaseDrift` (gradient form). `canonLangevinGenerator` uses `canonPhaseFlow`
  (with `ω`, `d`, non-symmetric `K`).
* Organism coordinates. `complexState w` (phase `arg w`, amplitude `|w|`) and `cartesianDrift K w = (K + Kᵀ) w`.

WHAT IS PROVEN (kernel-checked; Mathlib + the existing tree; `propext`, `Classical.choice`, `Quot.sound` only).
Spine level, at any frozen amplitudes, proved directly:
- `jumpRate_detailedBalance`, `singleSiteRates_detailedBalance`, `edgeRate_detailedBalance`,
  `cyclicNoiseRates_detailedBalance`: every grid form of the law is in detailed balance with `exp(−A_H/T)`.
  `gibbsLaw_stationary`: the spine Gibbs law is stationary for all three rate families.
- `eq_jumpRate_of_detailedBalance`: the jump form is GENERAL. Every zero-diagonal rate family in detailed balance with
  `exp(−A_H/T)` is a spine jump rate, with the symmetric attempt clock `r(x,y)·exp(A_H(y)/T)`.
- `hasDerivAt_energy_update`: `A_φ,i = −∂A_H/∂φ_i` at any frozen amplitudes (the tree had it at unit amplitude only).
- `probabilityCurrent_gibbs_eq_zero`, `fokkerPlanck_gibbs_stationary`: the continuum probability current
  `A_φ,i ρ − T ∂_i ρ` vanishes for `ρ = exp(−A_H/T)`, so `ρ` solves the stationary equation `Σ_i ∂_i J_i = 0`.
- The factor 2: `canonLangevinGenerator_symm_eq_half` (canon form, symmetric `K` = gradient form of `K/2`) and
  `canon_probabilityCurrent_eq_zero` (the canon form at temperature `T` has Gibbs density `exp(−A_H/(2T))`).
- `noise_hTheorem`; `noise_fluctuation_law` (the medium entropy of every uniformized path is `−ΔA_H/T`, and the
  integral fluctuation theorem holds); `cyclicNoise_secondLaw`; `gibbsLaw_minimizes_freeEnergy`.
ROOTING LEMMAS (unit amplitude, `β = 1/T`, `K ≥ 0` through `Kr`):
- `energy_gridState_eq_finiteKuramotoEnergy`, `gridPartition_unit_eq_gibbsPartition`,
  `gibbsLaw_unit_eq_gibbsEquilibrium`. `epEnsemble_eq_gibbsLaw_mean`: the EP ensemble of `SpineEP` IS the spine Gibbs
  law (temperature `1/β`, coupling `κK₀`), so EP's thermal averages are averages over the noise law's stationary law.
- `jumpRates_unit_eq_finiteNoisyKuramotoRates`, `singleSiteRates_unit_eq_sparseNoisyKuramotoRates` (structure
  equalities).
- `gridEdgeRate_cyclic_eq_finiteGridKuramotoEdgeRate`; `cyclicNoiseRates_unit_eq` (= `cyclicGridSparseKuramotoRates`,
  the chain of the generator-consistency, Dynkin, clocked-increment and continuum-transfer modules).
- `edgeRate_unit_eq_thermalEdgeRate`, `energy_phaseState_one_eq_realKuramotoEnergy`,
  `coordinateDerivative_periodicKuramotoEnergy`.
- `langevinGenerator_unit_eq` and `multivariatePeriodicLangevinGenerator_eq_spine` (mobility `μ` gives `μ ×` the spine
  generator); `canonLangevinGenerator_symm_eq` (mobility `1/2`, `β = 1/(2T)`); `gridGenerator_unit_eq`.
- `energy_torusState_eq_torusKuramotoEnergy`, `torusKuramotoGibbsPotential_eq`,
  `torusGibbsLaw_eq_torusHaarKuramotoGibbsLaw`, `pushedGibbsLaw_eq`.
- Through `SpineCoherenceAscent.bondCoupling`: `alignment_eq_neg_energy`, `thermalGibbs_eq_gibbsLaw`,
  `thermalPartition_eq_gridPartition`, `thermalCapital_eq_spine`, and `meanClr_eq_clrDrift` (the phase-averaged spine
  A_K IS `clrDrift` on the ensemble alignment).
ROOTED CONSEQUENCES:
- `thermal_coherence_ascent_on_spine`: noisy phases plus the phase-averaged spine A_K make the spine thermal capital
  `−⟨A_H⟩ + T·S − Σ_e U(k_e)` rise at rate `T·σ + Σ_e η R₀(k_e)(U′(k_e) − ⟨cos Δφ_e⟩)² ≥ 0`.
  `thermalCapital_eq_equilibrium_sub_negentropy_spine` is the bridge `𝒞_T = T log Z − ΣU − T·D(q ‖ Gibbs)`.
- `gridGenerator_dyadic_tendsto`: along the dyadic meshes the grid law's generator converges, pointwise, to `μ` times
  the continuum generator.
- `pushedGibbsLaw_dyadic_tendsto`: the grid Gibbs laws converge weakly to the continuum Gibbs law.
- `cyclicNoise_poissonClockedIncrement_le`: one dyadic process estimate, transported. Every theorem stated over
  `cyclicGridSparseKuramotoRates` transports the same way.
ORGANISM BODY (`experiments/lm_core/nursery_gate_v0/w1/organism_w1.py`: `fast_drift`, `langevin`):
- `energy_complexState`: spine A_H at the organism's complex state IS `−Σ_ij K_ij Re(w̄_i w_j)`, at any amplitudes.
- `organism_couplingDrift_eq_neg_cartesianGradient`: `w @ C.T` with `C = K + Kᵀ` (`C = 2K` for symmetric `K`) IS
  `−∇_cart A_H(K)`.
- `organism_phaseComponent_eq_phaseDrift`: `Im(w̄_k (Cw)_k)` IS spine A_φ, with the exact `a_k a_j` product; the
  organism's phase velocity is `A_φ,k / a_k²`.
- `cartesianDrift_clamp`: `(Cw)_k + h_k e^{iψ_k}` (coupling plus clamp drive) IS the Cartesian drift of spine A_H on
  free sites plus held unit phasors (`SpineDrive.clampCoupling`).
- `organism_zeroCurrent`, `organism_clamped_zeroCurrent`: with the noise `√(2T dt)(ξ_re + iξ_im)` (diffusion coefficient
  `T` per real coordinate), `exp(−A_H/T)` carries zero Cartesian probability current. So `phys.T` enters as the spine's
  `T`: the zero-current density is the spine Boltzmann weight at the same `T`, with `K = C/2`.

HOW THE ORGANISM'S PIECES ARE EXPRESSED. The update `w ← w + dt·f + √(2T dt)(ξ_re + iξ_im)` of `langevin` is the
Euler–Maruyama step of `dw = f dt + √(2T)(dW_re + i dW_im)`. Its coupling part `f = Cw` (real symmetric `C ≥ 0`) is
`cartesianDrift (C/2)`. Its clamp part `h e^{iψ}` (and the L-site nudge `(nudge/16) e^{i·target}` for `nudge ≥ 0`, the
same form) is coupling to held unit phasors. `phys.T` is the spine `T`.

SCOPE (do not round up):
- Every rooting lemma is at unit amplitude (the tree's scope), with `β = 1/T` and `K ≥ 0`. The phase-coordinate
  theorems hold at any frozen amplitudes; amplitudes do not move under the phase law. In the Cartesian (organism)
  statements amplitudes are free.
- Finite grids are exact. The continuum results are generator identities, a pointwise generator limit, the
  zero-current (stationary Fokker–Planck) identity and weak convergence of Gibbs laws. No SDE, semigroup, martingale
  problem or path-law convergence is constructed; those stay the tree's open items.
- `T > 0` is the physical regime. Most identities also hold at `T = 0` through Lean's `x/0 = 0`, where they are not
  physics.
- (c) keeps the tree's scope: finite grid, full-support rates, unit amplitude, fixed `T`.
- The organism theorems cover the linear coupling drift for REAL symmetric `C ≥ 0`, the clamp drive and the noise.
  The organism's default `C` (`v05.build_structure`, `hermitian=True`) is Hermitian with signed complex entries, so
  this is a special case; the general case needs the bond-twist law. On `ℂⁿ` the density `exp(−A_H/T)` alone is not
  normalizable (A_H is unbounded below in `|w|`). Normalization needs the Stuart–Landau confinement or the `amp_max`
  cap, which are not covered here.

NOT COVERED:
- "Bounded noise" (canon §3). The law here is thermal: Gaussian white noise in the continuum (unbounded increments),
  bounded `±h` hops on the grid. No bound on `ξ` is formalized.
- Noise on amplitudes. The polar Itô reading of the organism's noise (`dφ = Im(dw/w)`, phase diffusion `T/a²`, equal to
  `T` at unit amplitude) is prose only.
- Stationary statements with intrinsic frequencies `ω`, drive `d` or non-symmetric `K`. The canon generator is defined
  with them, but then there is no Gibbs law, and non-equilibrium steady states are not treated.
- In the organism: Hermitian `C` with complex entries (the bond-twist law), negative entries, the Stuart–Landau local
  term, the between-module inhibition, the triadic organ, the `amp_max` cap, and the Euler–Maruyama time-step error.
- `ThermalJointCoherenceAscent.thermal_joint_ascent_hebbian`: its coupling law has no `R₀`, so it is not spine A_K.
- The generic tree theorems (any energy, any alignment `c`, abstract process certificates) are mathematics. They have
  no substrate object to root.
-/

namespace Foundation.Rung0.SpineNoise

open Foundation.Rung0 Foundation.Rung0.Spine
open FiniteMarkovThermodynamics FiniteNonequilibriumFreeEnergy FiniteNoisyOscillatorThermodynamics
open SparseNoisyOscillatorThermodynamics FinitePhaseGridGeneratorConsistency

variable {n m : ℕ}

/-! ## Carriers: phase configurations as spine states -/

/-- Real phases `φ` with frozen amplitudes `amp`, as a spine state. -/
noncomputable def phaseState (amp : Fin n → NNReal) (φ : Fin n → ℝ) : State n :=
  fun i => ⟨(φ i : Real.Angle), amp i⟩

theorem phaseState_one (φ : Fin n → ℝ) : phaseState 1 φ = unitState φ := rfl

/-- A configuration on a finite phase alphabet: site `i` sits at the grid phase `phaseValue (g i)`. -/
noncomputable def gridState (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ) (g : Fin n → Fin m) : State n :=
  phaseState amp (fun i => phaseValue (g i))

/-- Spine A_H at real phases, written out. -/
theorem energy_phaseState (K : Coupling (Fin n)) (amp : Fin n → NNReal) (ψ : Fin n → ℝ) :
    energy K (phaseState amp ψ) =
      -∑ a, ∑ b, Kr K a b * (amp a : ℝ) * (amp b : ℝ) * Real.cos (ψ a - ψ b) := by
  unfold energy phaseState
  simp only [← Real.Angle.coe_sub, Real.Angle.cos_coe]

/-- **ROOTING THE GRID ENERGY.** Spine A_H of a unit-amplitude grid configuration IS `finiteKuramotoEnergy`. -/
theorem energy_gridState_eq_finiteKuramotoEnergy (K : Coupling (Fin n)) (phaseValue : Fin m → ℝ)
    (g : Fin n → Fin m) :
    energy K (gridState 1 phaseValue g) = finiteKuramotoEnergy (Kr K) phaseValue g := by
  unfold finiteKuramotoEnergy
  rw [← energy_unit_eq_kuramoto]
  rfl

/-! ## (a) The Gibbs law of spine A_H at temperature T on a finite phase grid -/

/-- **THE BOLTZMANN WEIGHT** of spine A_H at temperature `T`: `exp(−A_H(s)/T)`. -/
noncomputable def boltzmannWeight (T : ℝ) (K : Coupling (Fin n)) (s : State n) : ℝ :=
  Real.exp (-(energy K s) / T)

theorem boltzmannWeight_pos (T : ℝ) (K : Coupling (Fin n)) (s : State n) : 0 < boltzmannWeight T K s :=
  Real.exp_pos _

/-- The grid partition function `Z = Σ_g exp(−A_H(g)/T)`. -/
noncomputable def gridPartition (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ) : ℝ :=
  ∑ g : Fin n → Fin m, boltzmannWeight T K (gridState amp phaseValue g)

theorem gridPartition_pos [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (phaseValue : Fin m → ℝ) : 0 < gridPartition T K amp phaseValue :=
  Finset.sum_pos (fun _ _ => boltzmannWeight_pos T K _) Finset.univ_nonempty

/-- **THE GIBBS LAW OF SPINE A_H AT TEMPERATURE T** on a finite phase grid (amplitudes frozen at `amp`). -/
noncomputable def gibbsLaw [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (phaseValue : Fin m → ℝ) : StrictProbabilityDistribution (Fin n → Fin m) where
  probability g := boltzmannWeight T K (gridState amp phaseValue g) / gridPartition T K amp phaseValue
  positive g := div_pos (boltzmannWeight_pos T K _) (gridPartition_pos T K amp phaseValue)
  total := by
    rw [← Finset.sum_div]
    exact div_self (gridPartition_pos T K amp phaseValue).ne'

/-- Two strict distributions with the same probabilities are equal. -/
theorem strictDist_ext {ι : Type*} [Fintype ι] {p q : StrictProbabilityDistribution ι}
    (h : ∀ i, p.probability i = q.probability i) : p = q := by
  cases p; cases q
  simp only [StrictProbabilityDistribution.mk.injEq]
  funext i; exact h i

theorem boltzmannWeight_grid_unit (T : ℝ) (K : Coupling (Fin n)) (phaseValue : Fin m → ℝ) (g : Fin n → Fin m) :
    boltzmannWeight T K (gridState 1 phaseValue g) =
      Real.exp (-(1 / T) * finiteKuramotoEnergy (Kr K) phaseValue g) := by
  unfold boltzmannWeight
  rw [energy_gridState_eq_finiteKuramotoEnergy]
  congr 1; ring

/-- **ROOTING THE GRID PARTITION.** The spine grid partition (unit amplitude) IS `gibbsPartition (1/T)` of the
finite Kuramoto energy. -/
theorem gridPartition_unit_eq_gibbsPartition (T : ℝ) (K : Coupling (Fin n)) (phaseValue : Fin m → ℝ) :
    gridPartition T K 1 phaseValue = gibbsPartition (1 / T) (finiteKuramotoEnergy (Kr K) phaseValue) := by
  unfold gridPartition gibbsPartition
  exact Finset.sum_congr rfl (fun g _ => boltzmannWeight_grid_unit T K phaseValue g)

/-- **ROOTING THE GIBBS LAW.** The spine Gibbs law at temperature `T` (unit amplitude) IS
`gibbsEquilibrium (1/T) (finiteKuramotoEnergy …)`, the equilibrium of the finite noisy-oscillator thermodynamics. -/
theorem gibbsLaw_unit_eq_gibbsEquilibrium [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (phaseValue : Fin m → ℝ) :
    gibbsLaw T K 1 phaseValue = gibbsEquilibrium (1 / T) (finiteKuramotoEnergy (Kr K) phaseValue) := by
  apply strictDist_ext
  intro g
  change boltzmannWeight T K (gridState 1 phaseValue g) / gridPartition T K 1 phaseValue =
    Real.exp (-(1 / T) * finiteKuramotoEnergy (Kr K) phaseValue g) /
      gibbsPartition (1 / T) (finiteKuramotoEnergy (Kr K) phaseValue)
  rw [boltzmannWeight_grid_unit, gridPartition_unit_eq_gibbsPartition]

/-- The cyclic grid state is `SpineEP.gridState` (oscillator `i` at `2π·g(i)/m`, unit amplitude). -/
theorem gridState_cyclic_eq_spineEP (g : Fin n → Fin m) :
    gridState 1 (cyclicPhaseValue m) g = SpineEP.gridState g := rfl

/-- **THE EP ENSEMBLE IS THE NOISE LAW'S STATIONARY LAW.** The thermal average `gibbsMeanOf β` of `SpineEP` (utility
`−κ·A_H(K₀)` on the cyclic grid) IS the average under the spine Gibbs law at temperature `1/β` of the coupling `κK₀`:
the equilibrium that every grid form of the noise law leaves stationary (`gibbsLaw_stationary`). -/
theorem epEnsemble_eq_gibbsLaw_mean [NeZero m] (β : ℝ) (K0 : Coupling (Fin n)) (κ : NNReal)
    (L : (Fin n → Fin m) → ℝ) :
    gibbsMeanOf β (SpineEP.gridUtility K0 κ) L =
      ∑ g, (gibbsLaw (1 / β) (fun i j => κ * K0 i j) 1 (cyclicPhaseValue m)).probability g * L g := by
  have hw : ∀ g : Fin n → Fin m, Real.exp (β * SpineEP.gridUtility K0 κ g) =
      boltzmannWeight (1 / β) (fun i j => κ * K0 i j) (gridState 1 (cyclicPhaseValue m) g) := by
    intro g
    rw [SpineEP.gridUtility_eq_neg_energy, gridState_cyclic_eq_spineEP]
    unfold boltzmannWeight
    congr 1
    rw [one_div, div_inv_eq_mul]
    ring
  unfold gibbsMeanOf
  simp_rw [hw]
  change (∑ g, L g * boltzmannWeight (1 / β) (fun i j => κ * K0 i j) (gridState 1 (cyclicPhaseValue m) g)) /
      gridPartition (1 / β) (fun i j => κ * K0 i j) 1 (cyclicPhaseValue m) =
    ∑ g, boltzmannWeight (1 / β) (fun i j => κ * K0 i j) (gridState 1 (cyclicPhaseValue m) g) /
      gridPartition (1 / β) (fun i j => κ * K0 i j) 1 (cyclicPhaseValue m) * L g
  rw [Finset.sum_div]
  refine Finset.sum_congr rfl (fun g _ => ?_)
  ring

/-! ## (a) The noise law on a finite phase grid: reversible jump rates -/

/-- **THE NOISE LAW ON A FINITE PHASE GRID (jump form).** A symmetric attempt clock proposes `x → y`; the move is
weighted by the spine Boltzmann weight `exp(−A_H(y)/T)` of the destination. -/
noncomputable def jumpRate (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ)
    (attempt : (Fin n → Fin m) → (Fin n → Fin m) → ℝ) (x y : Fin n → Fin m) : ℝ :=
  if x = y then 0 else attempt x y * boltzmannWeight T K (gridState amp phaseValue y)

/-- **DETAILED BALANCE OF THE NOISE LAW** (spine-level, any amplitudes): for a symmetric attempt clock,
`exp(−A_H(x)/T)·r(x→y) = exp(−A_H(y)/T)·r(y→x)`. -/
theorem jumpRate_detailedBalance (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ)
    (attempt : (Fin n → Fin m) → (Fin n → Fin m) → ℝ) (hsym : ∀ x y, attempt x y = attempt y x)
    (x y : Fin n → Fin m) :
    boltzmannWeight T K (gridState amp phaseValue x) * jumpRate T K amp phaseValue attempt x y =
      boltzmannWeight T K (gridState amp phaseValue y) * jumpRate T K amp phaseValue attempt y x := by
  unfold jumpRate
  by_cases h : x = y
  · subst h; rfl
  · rw [if_neg h, if_neg (Ne.symm h), hsym x y]; ring

/-- **THE JUMP FORM IS GENERAL.** Every rate family with zero diagonal in detailed balance with the spine Boltzmann
weights IS a spine jump rate, for the symmetric attempt clock `a(x,y) = r(x,y)·exp(A_H(y)/T)`. -/
theorem eq_jumpRate_of_detailedBalance (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (phaseValue : Fin m → ℝ) (r : (Fin n → Fin m) → (Fin n → Fin m) → ℝ) (hdiag : ∀ x, r x x = 0)
    (hdb : ∀ x y, boltzmannWeight T K (gridState amp phaseValue x) * r x y =
      boltzmannWeight T K (gridState amp phaseValue y) * r y x) :
    (∀ x y, r x y / boltzmannWeight T K (gridState amp phaseValue y) =
        r y x / boltzmannWeight T K (gridState amp phaseValue x)) ∧
      ∀ x y, r x y = jumpRate T K amp phaseValue
        (fun x y => r x y / boltzmannWeight T K (gridState amp phaseValue y)) x y := by
  refine ⟨fun x y => ?_, fun x y => ?_⟩
  · have hx := (boltzmannWeight_pos T K (gridState amp phaseValue x)).ne'
    have hy := (boltzmannWeight_pos T K (gridState amp phaseValue y)).ne'
    rw [div_eq_div_iff hy hx]
    linarith [hdb x y]
  · unfold jumpRate
    by_cases h : x = y
    · subst h; rw [if_pos rfl, hdiag]
    · rw [if_neg h, div_mul_cancel₀ _ (boltzmannWeight_pos T K _).ne']

/-- The noise law with a full-support symmetric attempt clock, as continuous-time Markov rates. -/
noncomputable def jumpRates (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ)
    (attempts : SymmetricAttemptRates (Fin n → Fin m)) : StrictFiniteMarkovRates (Fin n → Fin m) where
  rate := jumpRate T K amp phaseValue attempts.attempt
  diagonal_zero x := by simp [jumpRate]
  offDiagonal_positive x y hxy := by
    rw [jumpRate, if_neg hxy]
    exact mul_pos (attempts.offDiagonal_positive x y hxy) (boltzmannWeight_pos T K _)

/-- Two strict rate families with the same rates are equal. -/
theorem strictRates_ext {ι : Type*} {r s : StrictFiniteMarkovRates ι} (h : ∀ x y, r.rate x y = s.rate x y) :
    r = s := by
  cases r; cases s
  simp only [StrictFiniteMarkovRates.mk.injEq]
  funext x y; exact h x y

/-- **ROOTING THE NOISY KURAMOTO RATES.** The spine noise law with a full-support attempt clock, at unit amplitude,
IS `finiteNoisyKuramotoRates` at inverse temperature `1/T`. -/
theorem jumpRates_unit_eq_finiteNoisyKuramotoRates (T : ℝ) (K : Coupling (Fin n)) (phaseValue : Fin m → ℝ)
    (attempts : SymmetricAttemptRates (Fin n → Fin m)) :
    jumpRates T K 1 phaseValue attempts = finiteNoisyKuramotoRates (Kr K) phaseValue attempts (1 / T) := by
  apply strictRates_ext
  intro x y
  change jumpRate T K 1 phaseValue attempts.attempt x y =
    (attempts.boltzmannRates (1 / T) (finiteKuramotoEnergy (Kr K) phaseValue)).rate x y
  by_cases h : x = y
  · subst h
    rw [(attempts.boltzmannRates (1 / T) (finiteKuramotoEnergy (Kr K) phaseValue)).diagonal_zero]
    simp [jumpRate]
  · rw [attempts.boltzmannRates_apply_of_ne _ _ h, jumpRate, if_neg h, boltzmannWeight_grid_unit]

/-- The spine noise rates are in detailed balance with the spine Gibbs law (spine-level; realizability). -/
theorem jumpRates_detailedBalance [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (phaseValue : Fin m → ℝ) (attempts : SymmetricAttemptRates (Fin n → Fin m)) :
    (jumpRates T K amp phaseValue attempts).DetailedBalance (gibbsLaw T K amp phaseValue) := by
  intro x y
  change boltzmannWeight T K (gridState amp phaseValue x) / gridPartition T K amp phaseValue *
      jumpRate T K amp phaseValue attempts.attempt x y =
    boltzmannWeight T K (gridState amp phaseValue y) / gridPartition T K amp phaseValue *
      jumpRate T K amp phaseValue attempts.attempt y x
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div,
    jumpRate_detailedBalance T K amp phaseValue attempts.attempt attempts.symmetric x y]

/-! ## (a) The local noise law: one oscillator moves at a time -/

/-- **THE LOCAL NOISE LAW.** Unit attempts on single-site moves, weighted by the destination's spine Boltzmann
weight. -/
noncomputable def singleSiteRate (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ)
    (x y : Fin n → Fin m) : ℝ := by
  classical
  exact if SingleSiteMove x y then boltzmannWeight T K (gridState amp phaseValue y) else 0

/-- The local noise law as sparse reversible Markov rates. -/
noncomputable def singleSiteRates (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ) :
    ReversibleSparseMarkovRates (Fin n → Fin m) where
  rate := singleSiteRate T K amp phaseValue
  diagonal_zero x := by
    unfold singleSiteRate
    rw [if_neg (singleSiteMove_irrefl x)]
  nonnegative x y := by
    unfold singleSiteRate
    split_ifs
    · exact (boltzmannWeight_pos T K _).le
    · exact le_rfl
  reciprocal_support x y := by
    unfold singleSiteRate
    constructor
    · intro h
      by_cases hm : SingleSiteMove x y
      · rw [if_pos ((singleSiteMove_symmetric x y).mp hm)]; exact boltzmannWeight_pos T K _
      · rw [if_neg hm] at h; exact absurd h (lt_irrefl 0)
    · intro h
      by_cases hm : SingleSiteMove y x
      · rw [if_pos ((singleSiteMove_symmetric x y).mpr hm)]; exact boltzmannWeight_pos T K _
      · rw [if_neg hm] at h; exact absurd h (lt_irrefl 0)

/-- Two sparse reversible rate families with the same rates are equal. -/
theorem sparseRates_ext {ι : Type*} {r s : ReversibleSparseMarkovRates ι} (h : ∀ x y, r.rate x y = s.rate x y) :
    r = s := by
  cases r; cases s
  simp only [ReversibleSparseMarkovRates.mk.injEq]
  funext x y; exact h x y

/-- **ROOTING THE LOCAL NOISY KURAMOTO RATES.** The spine local noise law, at unit amplitude, IS
`sparseNoisyKuramotoRates` at inverse temperature `1/T`. -/
theorem singleSiteRates_unit_eq_sparseNoisyKuramotoRates (T : ℝ) (K : Coupling (Fin n)) (phaseValue : Fin m → ℝ) :
    singleSiteRates T K 1 phaseValue = sparseNoisyKuramotoRates (Kr K) phaseValue (1 / T) := by
  apply sparseRates_ext
  intro x y
  change singleSiteRate T K 1 phaseValue x y = (sparseNoisyKuramotoRates (Kr K) phaseValue (1 / T)).rate x y
  by_cases h : SingleSiteMove x y
  · unfold singleSiteRate
    rw [if_pos h, sparseNoisyKuramotoRates, SymmetricSupportedAttempts.boltzmannRates_apply_of_allowed _ _ _ h,
      boltzmannWeight_grid_unit]
    simp [unitSingleSiteAttempts, h]
  · unfold singleSiteRate
    rw [if_neg h, sparseNoisyKuramoto_forbidden_rate_zero _ _ _ h]

/-- The local noise law is in detailed balance with the spine Gibbs law (spine level, any amplitudes). -/
theorem singleSiteRates_detailedBalance [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (phaseValue : Fin m → ℝ) :
    (singleSiteRates T K amp phaseValue).DetailedBalance (gibbsLaw T K amp phaseValue) := by
  intro x y
  change boltzmannWeight T K (gridState amp phaseValue x) / gridPartition T K amp phaseValue *
      singleSiteRate T K amp phaseValue x y =
    boltzmannWeight T K (gridState amp phaseValue y) / gridPartition T K amp phaseValue *
      singleSiteRate T K amp phaseValue y x
  unfold singleSiteRate
  by_cases h : SingleSiteMove x y
  · rw [if_pos h, if_pos ((singleSiteMove_symmetric x y).mp h)]; ring
  · rw [if_neg h, if_neg (fun h' => h ((singleSiteMove_symmetric x y).mpr h'))]; ring

/-! ## (a) The diffusive noise law: nearest-neighbour hops with the symmetric (half-split) Arrhenius rate -/

/-- **THE DIFFUSIVE NOISE LAW (edge form).** A hop `φ → ψ` at mesh `h` and mobility `μ` has rate
`μT/h² · exp(−(A_H(ψ) − A_H(φ))/(2T))`: the `h⁻²` diffusive clock and the half-split Boltzmann bias. -/
noncomputable def edgeRate (T μ h : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ ψ : Fin n → ℝ) : ℝ :=
  μ * T / h ^ 2 * Real.exp (-(energy K (phaseState amp ψ) - energy K (phaseState amp φ)) / (2 * T))

/-- Edge-level detailed balance of the diffusive noise law (spine level, any amplitudes). -/
theorem edgeRate_detailedBalance (T μ h : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ ψ : Fin n → ℝ) :
    boltzmannWeight T K (phaseState amp φ) * edgeRate T μ h K amp φ ψ =
      boltzmannWeight T K (phaseState amp ψ) * edgeRate T μ h K amp ψ φ := by
  unfold boltzmannWeight edgeRate
  rw [mul_left_comm, ← Real.exp_add, mul_left_comm (Real.exp _), ← Real.exp_add]
  congr 2
  ring

/-- Spine A_H at unit amplitude, on real phases, IS the coordinate Kuramoto energy `realKuramotoEnergy`. -/
theorem energy_phaseState_one_eq_realKuramotoEnergy (K : Coupling (Fin n)) (φ : Fin n → ℝ) :
    energy K (phaseState 1 φ) = DyadicKuramotoGeneratorDynkinBinding.realKuramotoEnergy (Kr K) φ := by
  rw [energy_phaseState]
  unfold DyadicKuramotoGeneratorDynkinBinding.realKuramotoEnergy
  simp

/-- The scalar identity behind the edge rootings: `β = 1/T` in the tree's `μ/(βh²)·exp(−(β/2)ΔE)`. -/
theorem edge_scalar (μ T h a b : ℝ) :
    μ * T / h ^ 2 * Real.exp (-(b - a) / (2 * T)) = μ / (1 / T * h ^ 2) * Real.exp (-(1 / T / 2) * (b - a)) := by
  congr 1
  · rw [one_div, div_eq_mul_inv μ, mul_inv, inv_inv]; ring
  · congr 1; ring

/-- **ROOTING THE THERMAL EDGE RATE.** The spine diffusive rate (unit amplitude) between real configurations IS
`thermalEdgeRate μ (1/T) h` of the periodic Kuramoto energy, the rate of the multivariate grid generator. -/
theorem edgeRate_unit_eq_thermalEdgeRate (T μ h : ℝ) (K : Coupling (Fin n)) (φ ψ : Fin n → ℝ) :
    edgeRate T μ h K 1 φ ψ =
      thermalEdgeRate μ (1 / T) h (DyadicKuramotoGeneratorDynkinBinding.periodicKuramotoEnergy (Kr K)) φ ψ := by
  unfold edgeRate thermalEdgeRate
  rw [energy_phaseState_one_eq_realKuramotoEnergy, energy_phaseState_one_eq_realKuramotoEnergy]
  exact edge_scalar μ T h _ _

/-- The diffusive edge rate between two configurations of a finite phase grid. -/
noncomputable def gridEdgeRate (T μ h : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ)
    (x y : Fin n → Fin m) : ℝ :=
  edgeRate T μ h K amp (fun i => phaseValue (x i)) (fun i => phaseValue (y i))

/-- **ROOTING THE CYCLIC GRID EDGE RATE.** On the cyclic grid of `m` phases (mesh `2π/m`), the spine diffusive
rate (unit amplitude) IS `finiteGridKuramotoEdgeRate μ (1/T)`. -/
theorem gridEdgeRate_cyclic_eq_finiteGridKuramotoEdgeRate [NeZero m] (T μ : ℝ) (K : Coupling (Fin n))
    (x y : Fin n → Fin m) :
    gridEdgeRate T μ (cyclicPhaseMesh m) K 1 (cyclicPhaseValue m) x y =
      finiteGridKuramotoEdgeRate μ (1 / T) (Kr K) x y := by
  unfold gridEdgeRate edgeRate finiteGridKuramotoEdgeRate thermalEdgeRate
  rw [show phaseState 1 (fun i => cyclicPhaseValue m (y i)) = gridState 1 (cyclicPhaseValue m) y from rfl,
    show phaseState 1 (fun i => cyclicPhaseValue m (x i)) = gridState 1 (cyclicPhaseValue m) x from rfl,
    energy_gridState_eq_finiteKuramotoEnergy, energy_gridState_eq_finiteKuramotoEnergy]
  exact edge_scalar μ T _ _ _

theorem gridEdgeRate_pos [NeZero m] (T μ : ℝ) (hμ : 0 < μ) (hT : 0 < T) (K : Coupling (Fin n))
    (amp : Fin n → NNReal) (x y : Fin n → Fin m) :
    0 < gridEdgeRate T μ (cyclicPhaseMesh m) K amp (cyclicPhaseValue m) x y := by
  unfold gridEdgeRate edgeRate
  have hh := cyclicPhaseMesh_positive (NeZero.pos m)
  positivity

/-- **THE DIFFUSIVE NOISE LAW ON THE CYCLIC GRID**: nearest-neighbour hops of one oscillator by `±2π/m`, at the
spine diffusive rate. -/
noncomputable def cyclicNoiseRates [NeZero m] (T μ : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (hμ : 0 < μ) (hT : 0 < T) : ReversibleSparseMarkovRates (CyclicPhaseConfiguration n m) := by
  classical
  exact
    { rate := fun x y => if CyclicNearestNeighborMove (NeZero.pos m) x y then
        gridEdgeRate T μ (cyclicPhaseMesh m) K amp (cyclicPhaseValue m) x y else 0
      diagonal_zero := fun x => by
        simp only [cyclicNearestNeighborMove_irrefl, if_false]
      nonnegative := fun x y => by
        split_ifs
        · exact (gridEdgeRate_pos T μ hμ hT K amp x y).le
        · exact le_rfl
      reciprocal_support := fun x y => by
        constructor
        · intro h
          by_cases hm : CyclicNearestNeighborMove (NeZero.pos m) x y
          · rw [if_pos ((cyclicNearestNeighborMove_symmetric _ x y).mp hm)]
            exact gridEdgeRate_pos T μ hμ hT K amp y x
          · rw [if_neg hm] at h; exact absurd h (lt_irrefl 0)
        · intro h
          by_cases hm : CyclicNearestNeighborMove (NeZero.pos m) y x
          · rw [if_pos ((cyclicNearestNeighborMove_symmetric _ x y).mpr hm)]
            exact gridEdgeRate_pos T μ hμ hT K amp x y
          · rw [if_neg hm] at h; exact absurd h (lt_irrefl 0) }

/-- **ROOTING THE DYADIC/CYCLIC KURAMOTO CHAIN.** The spine diffusive noise law on the cyclic grid, at unit
amplitude, IS `cyclicGridSparseKuramotoRates μ (1/T)`: the chain of the generator-consistency, Dynkin, clocked
increment and continuum-transfer modules. -/
theorem cyclicNoiseRates_unit_eq [NeZero m] (T μ : ℝ) (K : Coupling (Fin n)) (hμ : 0 < μ) (hT : 0 < T) :
    cyclicNoiseRates (m := m) T μ K 1 hμ hT =
      cyclicGridSparseKuramotoRates μ (1 / T) (Kr K) hμ (one_div_pos.mpr hT) := by
  classical
  apply sparseRates_ext
  intro x y
  change (if CyclicNearestNeighborMove (NeZero.pos m) x y then
      gridEdgeRate T μ (cyclicPhaseMesh m) K 1 (cyclicPhaseValue m) x y else 0) = _
  by_cases h : CyclicNearestNeighborMove (NeZero.pos m) x y
  · rw [if_pos h, gridEdgeRate_cyclic_eq_finiteGridKuramotoEdgeRate,
      cyclicGridSparseKuramotoRate_eq_thermalEdgeRate μ (1 / T) (Kr K) hμ (one_div_pos.mpr hT) h]
  · rw [if_neg h]
    simp [cyclicGridSparseKuramotoRates, SymmetricSupportedAttempts.boltzmannRates, h]

/-! ## (c) Thermal coherence ascent on the spine -/

section Thermal

open JointCoherenceAscent SpineCoherenceAscent

variable {nb : ℕ}

/-- Bond `e`'s alignment `cos Δφ_e` in a unit-amplitude grid configuration, read off the oscillators' phases. -/
noncomputable def bondAlign (g : BondGraph n nb) (phaseValue : Fin m → ℝ) (ω : Fin n → Fin m) (e : Fin nb) : ℝ :=
  Real.Angle.cos ((gridState 1 phaseValue ω (g.src e)).phase - (gridState 1 phaseValue ω (g.dst e)).phase)

/-- Bond `e`'s phase difference `Δφ_e ∈ (−π, π]`, read off the oscillators' phases. -/
noncomputable def bondDelta (g : BondGraph n nb) (phaseValue : Fin m → ℝ) (ω : Fin n → Fin m) (e : Fin nb) : ℝ :=
  ((gridState 1 phaseValue ω (g.src e)).phase - (gridState 1 phaseValue ω (g.dst e)).phase).toReal

theorem bondAlign_eq_cos (g : BondGraph n nb) (phaseValue : Fin m → ℝ) (ω : Fin n → Fin m) (e : Fin nb) :
    bondAlign g phaseValue ω e = Real.cos (bondDiff g (fun i => phaseValue (ω i)) e) := by
  unfold bondAlign gridState phaseState bondDiff
  rw [← Real.Angle.coe_sub, Real.Angle.cos_coe]

theorem cos_bondDelta (g : BondGraph n nb) (phaseValue : Fin m → ℝ) (ω : Fin n → Fin m) (e : Fin nb) :
    Real.cos (bondDelta g phaseValue ω e) = bondAlign g phaseValue ω e :=
  Real.Angle.cos_toReal _

/-- **ROOTING THE THERMAL ALIGNMENT.** With the grid bond alignments `c_e(ω) = cos Δφ_e`, the coupling-weighted
alignment of `ThermalJointCoherenceAscent` IS minus spine A_H of the bond-induced coupling. -/
theorem alignment_eq_neg_energy (g : BondGraph n nb) (k : Fin nb → NNReal) (phaseValue : Fin m → ℝ)
    (ω : Fin n → Fin m) :
    ThermalJointCoherenceAscent.alignment (bondAlign g phaseValue) (fun e => (k e : ℝ)) ω =
      -(energy (bondCoupling g k) (gridState 1 phaseValue ω)) := by
  rw [show gridState 1 phaseValue ω = unitState (fun i => phaseValue (ω i)) from rfl, energy_unit_eq_bondEnergy]
  unfold ThermalJointCoherenceAscent.alignment JointCoherenceAscent.energy
  simp only [bondAlign_eq_cos, neg_neg]

/-- **ROOTING THE THERMAL GIBBS LAW.** `ThermalJointCoherenceAscent.gibbs` on the grid bond alignments IS the spine
Gibbs law of the bond-induced coupling. -/
theorem thermalGibbs_eq_gibbsLaw [NeZero m] (T : ℝ) (g : BondGraph n nb) (k : Fin nb → NNReal)
    (phaseValue : Fin m → ℝ) :
    ThermalJointCoherenceAscent.gibbs T (bondAlign g phaseValue) (fun e => (k e : ℝ)) =
      gibbsLaw T (bondCoupling g k) 1 phaseValue := by
  have hw : ∀ ω, Real.exp (-(1 / T) *
      -ThermalJointCoherenceAscent.alignment (bondAlign g phaseValue) (fun e => (k e : ℝ)) ω) =
        boltzmannWeight T (bondCoupling g k) (gridState 1 phaseValue ω) := by
    intro ω
    rw [alignment_eq_neg_energy, neg_neg]
    unfold boltzmannWeight
    congr 1; ring
  apply strictDist_ext
  intro ω
  change Real.exp (-(1 / T) *
      -ThermalJointCoherenceAscent.alignment (bondAlign g phaseValue) (fun e => (k e : ℝ)) ω) /
      gibbsPartition (1 / T)
        (fun ω => -ThermalJointCoherenceAscent.alignment (bondAlign g phaseValue) (fun e => (k e : ℝ)) ω) =
    boltzmannWeight T (bondCoupling g k) (gridState 1 phaseValue ω) / gridPartition T (bondCoupling g k) 1 phaseValue
  rw [hw]
  congr 1
  unfold gibbsPartition gridPartition
  exact Finset.sum_congr rfl (fun ω _ => hw ω)

/-- **ROOTING THE THERMAL PARTITION.** -/
theorem thermalPartition_eq_gridPartition (T : ℝ) (g : BondGraph n nb) (k : Fin nb → NNReal)
    (phaseValue : Fin m → ℝ) :
    ThermalJointCoherenceAscent.partition T (bondAlign g phaseValue) (fun e => (k e : ℝ)) =
      gridPartition T (bondCoupling g k) 1 phaseValue := by
  unfold ThermalJointCoherenceAscent.partition gibbsPartition gridPartition
  refine Finset.sum_congr rfl (fun ω _ => ?_)
  dsimp only
  rw [alignment_eq_neg_energy, neg_neg]
  unfold boltzmannWeight
  congr 1; ring

/-- **THE THERMAL FREE CAPITAL ON THE SPINE**: `−⟨A_H⟩_q + T·S[q] − Σ_e U(k_e)`, `S[q] = −Σ_ω q_ω log q_ω`, for the
coupling a bond graph induces (unit amplitude). -/
noncomputable def thermalCapital (T : ℝ) (U : ℝ → ℝ) (g : BondGraph n nb) (phaseValue : Fin m → ℝ)
    (q : (Fin n → Fin m) → ℝ) (k : Fin nb → NNReal) : ℝ :=
  -(∑ ω, q ω * energy (bondCoupling g k) (gridState 1 phaseValue ω)) - T * ∑ ω, q ω * Real.log (q ω) -
    ∑ e, U (k e)

/-- **ROOTING THE THERMAL CAPITAL.** `ThermalJointCoherenceAscent.thermalCapital` on the grid bond alignments IS the
spine thermal capital. -/
theorem thermalCapital_eq_spine (T : ℝ) (U : ℝ → ℝ) (g : BondGraph n nb) (phaseValue : Fin m → ℝ)
    (q : (Fin n → Fin m) → ℝ) (k : Fin nb → NNReal) :
    ThermalJointCoherenceAscent.thermalCapital T U (bondAlign g phaseValue) q (fun e => (k e : ℝ)) =
      thermalCapital T U g phaseValue q k := by
  unfold ThermalJointCoherenceAscent.thermalCapital thermalCapital
  simp only [alignment_eq_neg_energy, mul_neg, Finset.sum_neg_distrib]

/-- **THE THERMAL A_K**: spine A_K averaged over the phase law `q`, `Σ_ω q_ω · clr η λ Δφ_e(ω) k`. -/
noncomputable def meanClr (η lam : ℝ) (g : BondGraph n nb) (phaseValue : Fin m → ℝ) (q : (Fin n → Fin m) → ℝ)
    (e : Fin nb) (k : ℝ) : ℝ :=
  ∑ ω, q ω * clr η lam (bondDelta g phaseValue ω e) k

/-- **ROOTING THE THERMAL CLR.** For a normalized phase law, the phase-averaged spine A_K IS `clrDrift` driven by the
ensemble alignment `⟨cos Δφ_e⟩_q` (the coupling law of `ThermalJointCoherenceAscent`). -/
theorem meanClr_eq_clrDrift (η lam : ℝ) (g : BondGraph n nb) (phaseValue : Fin m → ℝ) (q : (Fin n → Fin m) → ℝ)
    (hq : ∑ ω, q ω = 1) (e : Fin nb) (k : ℝ) :
    meanClr η lam g phaseValue q e k =
      clrDrift η (1 / lam) (ThermalJointCoherenceAscent.meanAlign (bondAlign g phaseValue) q e) k := by
  unfold meanClr ThermalJointCoherenceAscent.meanAlign
  simp_rw [clr_eq_clrDrift, cos_bondDelta]
  unfold clrDrift
  have hterm : ∀ ω, q ω * (η * (bondAlign g phaseValue ω e * Bessel.R0 k - 2 * k / (1 / lam))) =
      η * Bessel.R0 k * (q ω * bondAlign g phaseValue ω e) - η * (2 * k / (1 / lam)) * q ω := by
    intro ω; ring
  simp_rw [hterm, Finset.sum_sub_distrib, ← Finset.mul_sum, hq]
  ring

/-- **THE THERMAL CAPITAL BRIDGE ON THE SPINE**: the spine thermal free capital is the equilibrium capital
`T log Z_T − Σ_e U(k_e)` minus `T` times the relative entropy to the spine Gibbs law (`T ≠ 0`). -/
theorem thermalCapital_eq_equilibrium_sub_negentropy_spine [NeZero m] (T : ℝ) (hT : T ≠ 0) (U : ℝ → ℝ)
    (g : BondGraph n nb) (phaseValue : Fin m → ℝ) (k : Fin nb → NNReal)
    (p : StrictProbabilityDistribution (Fin n → Fin m)) :
    thermalCapital T U g phaseValue p.probability k =
      T * Real.log (gridPartition T (bondCoupling g k) 1 phaseValue) - ∑ e, U (k e) -
        T * p.relativeEntropy (gibbsLaw T (bondCoupling g k) 1 phaseValue) := by
  rw [← thermalCapital_eq_spine, ← thermalPartition_eq_gridPartition, ← thermalGibbs_eq_gibbsLaw]
  exact ThermalJointCoherenceAscent.thermalCapital_eq_equilibrium_sub_negentropy T hT U (bondAlign g phaseValue)
    (fun e => (k e : ℝ)) p

/-- **THERMAL COHERENCE ASCENT ON THE SPINE.** Phases are noisy: their law follows the master equation of any rates
in detailed balance with the spine Gibbs law of the current couplings (the spine noise law `jumpRates` is one,
`jumpRates_detailedBalance`). Couplings follow the phase-averaged spine A_K (`meanClr`). Then the spine thermal free
capital `−⟨A_H⟩ + T·S − Σ_e U(k_e)` has derivative `T·σ + Σ_e η R₀(k_e)(U′(k_e) − ⟨cos Δφ_e⟩)² ≥ 0`. The phase law,
the coupling law and the capital are spine objects; the structure cost `U = clrCost`, its slope and the mobility are
the tree's (`JointCoherenceAscent`), as in `SpineCoherenceAscent.coherence_ascent_on_spine`. -/
theorem thermal_coherence_ascent_on_spine [NeZero m] (g : BondGraph n nb) (phaseValue : Fin m → ℝ)
    (η r T : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0) (hT : 0 < T)
    (q : ℝ → (Fin n → Fin m) → ℝ) (k : ℝ → Fin nb → NNReal) (t : ℝ)
    (rates : StrictFiniteMarkovRates (Fin n → Fin m)) (p : StrictProbabilityDistribution (Fin n → Fin m))
    (hbal : rates.DetailedBalance (gibbsLaw T (bondCoupling g (k t)) 1 phaseValue))
    (hvalue : ∀ ω, q t ω = p.probability ω)
    (hq : ∀ ω, HasDerivAt (fun s => q s ω) (rates.probabilityVelocity p ω) t)
    (hpos : ∀ e, 0 < k t e)
    (hk : ∀ e, HasDerivAt (fun s => (k s e : ℝ)) (meanClr η r⁻¹ g phaseValue p.probability e (k t e)) t) :
    HasDerivAt (fun s => thermalCapital T (clrCost r) g phaseValue (q s) (k s))
        (T * rates.entropyProduction p +
          ∑ e, clrMobility η (k t e) *
            (clrCostSlope r (k t e) -
              ThermalJointCoherenceAscent.meanAlign (bondAlign g phaseValue) p.probability e) ^ 2) t ∧
      0 ≤ deriv (fun s => thermalCapital T (clrCost r) g phaseValue (q s) (k s)) t := by
  have hbal' : rates.DetailedBalance
      (ThermalJointCoherenceAscent.gibbs T (bondAlign g phaseValue) (fun e => (k t e : ℝ))) := by
    rw [thermalGibbs_eq_gibbsLaw]; exact hbal
  have hk' : ∀ e, HasDerivAt (fun s => (k s e : ℝ))
      (clrDrift η r (ThermalJointCoherenceAscent.meanAlign (bondAlign g phaseValue) p.probability e) (k t e)) t := by
    intro e
    have h := hk e
    rwa [meanClr_eq_clrDrift η r⁻¹ g phaseValue p.probability p.total e, one_div, inv_inv] at h
  have hfun : (fun s => thermalCapital T (clrCost r) g phaseValue (q s) (k s)) =
      fun s => ThermalJointCoherenceAscent.thermalCapital T (clrCost r) (bondAlign g phaseValue) (q s)
        (fun e => (k s e : ℝ)) := by
    funext s; rw [thermalCapital_eq_spine]
  rw [hfun]
  exact ThermalJointCoherenceAscent.thermal_joint_coherence_ascent η r T hη hr hT (bondAlign g phaseValue) q
    (fun s e => (k s e : ℝ)) t rates p hbal' hvalue hq (fun e => NNReal.coe_pos.mpr (hpos e)) hk'

end Thermal

/-! ## (b) The continuum noise law: the Langevin generator of A_φ + ξ -/

/-- The derivative of an observable along phase coordinate `i`. -/
noncomputable def phasePartial (f : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) : ℝ :=
  deriv (fun θ => f (Function.update φ i θ)) (φ i)

/-- The second derivative of an observable along phase coordinate `i`. -/
noncomputable def phasePartial2 (f : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) : ℝ :=
  iteratedDeriv 2 (fun θ => f (Function.update φ i θ)) (φ i)

/-- **THE NOISE LAW (continuum, gradient form).** The generator of `dφ_i = A_φ,i dt + √(2T) dW_i` at frozen
amplitudes: `𝓛f = Σ_i (A_φ,i ∂_i f + T ∂_i² f)`. -/
noncomputable def langevinGenerator (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (f : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) : ℝ :=
  ∑ i, (phaseDrift K (phaseState amp φ) i * phasePartial f φ i + T * phasePartial2 f φ i)

/-- **THE NOISE LAW (continuum, canon form).** The generator of
`φ̇_i = ω_i + Σ_j K_ij a_i a_j sin(φ_j − φ_i) + d_i + ξ_i`, `⟨ξ_i(t) ξ_j(s)⟩ = 2T δ_ij δ(t − s)`. -/
noncomputable def canonLangevinGenerator (T : ℝ) (K : Coupling (Fin n)) (ω d : Fin n → ℝ) (amp : Fin n → NNReal)
    (f : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) : ℝ :=
  ∑ i, (canonPhaseFlow K ω d (phaseState amp φ) i * phasePartial f φ i + T * phasePartial2 f φ i)

/-- The Kronecker double sum: `Σ_a Σ_b c_ab (δ_ai − δ_bi) = Σ_b c_ib − Σ_a c_ai`. -/
theorem sum_mul_single_sub (c : Fin n → Fin n → ℝ) (i : Fin n) :
    ∑ a, ∑ b, c a b * ((Pi.single i (1 : ℝ) : Fin n → ℝ) a - (Pi.single i (1 : ℝ) : Fin n → ℝ) b) =
      ∑ b, c i b - ∑ a, c a i := by
  simp only [mul_sub, Finset.sum_sub_distrib]
  congr 1
  · rw [Fintype.sum_eq_single i (fun a ha => Finset.sum_eq_zero (fun b _ => by simp [ha]))]
    simp
  · refine Finset.sum_congr rfl (fun a _ => ?_)
    rw [Fintype.sum_eq_single i (fun b hb => by simp [hb])]
    simp

/-- **A_φ IS MINUS THE COORDINATE DERIVATIVE OF A_H, at any frozen amplitudes.** -/
theorem hasDerivAt_energy_update (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    HasDerivAt (fun θ => energy K (phaseState amp (Function.update φ i θ)))
      (-(phaseDrift K (phaseState amp φ) i)) (φ i) := by
  simp_rw [energy_phaseState]
  have hu : ∀ a, HasDerivAt (fun θ => Function.update φ i θ a) ((Pi.single i (1 : ℝ) : Fin n → ℝ) a) (φ i) :=
    fun a => hasDerivAt_pi.1 (hasDerivAt_update φ i (φ i)) a
  have hterm : ∀ a b, HasDerivAt
      (fun θ => Kr K a b * (amp a : ℝ) * (amp b : ℝ) * Real.cos (Function.update φ i θ a - Function.update φ i θ b))
      (Kr K a b * (amp a : ℝ) * (amp b : ℝ) *
        (-Real.sin (φ a - φ b) * ((Pi.single i (1 : ℝ) : Fin n → ℝ) a - (Pi.single i (1 : ℝ) : Fin n → ℝ) b)))
      (φ i) := by
    intro a b
    have h := ((hu a).fun_sub (hu b)).cos
    simp only [Function.update_eq_self] at h
    exact h.const_mul _
  have hsum := (HasDerivAt.fun_sum (u := Finset.univ) fun a _ =>
    HasDerivAt.fun_sum (u := Finset.univ) fun b _ => hterm a b).fun_neg
  convert hsum using 1
  have hc : ∀ a b, Kr K a b * (amp a : ℝ) * (amp b : ℝ) *
      (-Real.sin (φ a - φ b) * ((Pi.single i (1 : ℝ) : Fin n → ℝ) a - (Pi.single i (1 : ℝ) : Fin n → ℝ) b)) =
      (-(Kr K a b * (amp a : ℝ) * (amp b : ℝ) * Real.sin (φ a - φ b))) *
        ((Pi.single i (1 : ℝ) : Fin n → ℝ) a - (Pi.single i (1 : ℝ) : Fin n → ℝ) b) := fun a b => by ring
  simp_rw [hc]
  rw [sum_mul_single_sub]
  simp only [phaseDrift, phaseState, ← Real.Angle.coe_sub, Real.Angle.sin_coe, Finset.sum_neg_distrib]
  rw [neg_neg, sub_neg_eq_add, neg_add, neg_neg, ← sub_eq_add_neg, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [show φ j - φ i = -(φ i - φ j) by ring, Real.sin_neg]
  ring

section Generator

open FinitePeriodicGeneratorConvergence DyadicKuramotoGeneratorDynkinBinding Filter Topology

/-- The periodic Kuramoto energy's coordinate derivative is minus spine A_φ (unit amplitude). -/
theorem coordinateDerivative_periodicKuramotoEnergy (K : Coupling (Fin n)) (φ : Fin n → ℝ) (i : Fin n) :
    coordinateDerivative (periodicKuramotoEnergy (Kr K)) φ i = -(phaseDrift K (phaseState 1 φ) i) := by
  unfold coordinateDerivative
  have hfun : ((coordinateSlice (periodicKuramotoEnergy (Kr K)) φ i) : ℝ → ℝ) =
      fun θ => energy K (phaseState 1 (Function.update φ i θ)) := by
    funext θ
    rw [energy_phaseState_one_eq_realKuramotoEnergy]
    rfl
  rw [hfun]
  exact (hasDerivAt_energy_update K 1 φ i).deriv

/-- **THE TREE'S LANGEVIN GENERATOR IS THE SPINE NOISE LAW.** With mobility `μ` and `β = 1/T`, the multivariate
periodic Langevin generator of the periodic Kuramoto energy IS `μ` times the spine generator (unit amplitude). -/
theorem multivariatePeriodicLangevinGenerator_eq_spine (μ T : ℝ) (K : Coupling (Fin n))
    (obs : PeriodicCoordinateFunction (Coordinate := Fin n) 4) (φ : Fin n → ℝ) :
    multivariatePeriodicLangevinGenerator μ (1 / T) (periodicKuramotoEnergy (Kr K)) obs φ =
      μ * langevinGenerator T K 1 obs φ := by
  unfold multivariatePeriodicLangevinGenerator finiteLangevinGenerator localLangevinGenerator langevinGenerator
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [coordinateDerivative_periodicKuramotoEnergy,
    show coordinateDerivative obs φ i = phasePartial obs φ i from rfl,
    show coordinateSecondDerivative obs φ i = phasePartial2 obs φ i from rfl,
    show μ / (1 / T) = μ * T by rw [one_div, div_inv_eq_mul]]
  ring

/-- **ROOTING THE LANGEVIN GENERATOR.** At unit mobility and `β = 1/T`, `multivariatePeriodicLangevinGenerator` of the
periodic Kuramoto energy IS the spine noise law's generator (unit amplitude). -/
theorem langevinGenerator_unit_eq (T : ℝ) (K : Coupling (Fin n))
    (obs : PeriodicCoordinateFunction (Coordinate := Fin n) 4) (φ : Fin n → ℝ) :
    langevinGenerator T K 1 obs φ =
      multivariatePeriodicLangevinGenerator 1 (1 / T) (periodicKuramotoEnergy (Kr K)) obs φ := by
  rw [multivariatePeriodicLangevinGenerator_eq_spine, one_mul]

/-- **THE CANON FORM ROOTS WITH THE FACTOR-2 CONVENTION.** For symmetric `K` (no `ω`, no `d`), the canon-form noise
law IS the tree's Langevin generator at mobility `1/2` and `β = 1/(2T)`. -/
theorem canonLangevinGenerator_symm_eq (T : ℝ) (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i)
    (obs : PeriodicCoordinateFunction (Coordinate := Fin n) 4) (φ : Fin n → ℝ) :
    canonLangevinGenerator T K 0 0 1 obs φ =
      multivariatePeriodicLangevinGenerator (1 / 2) (1 / (2 * T)) (periodicKuramotoEnergy (Kr K)) obs φ := by
  unfold multivariatePeriodicLangevinGenerator finiteLangevinGenerator localLangevinGenerator
    canonLangevinGenerator
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [coordinateDerivative_periodicKuramotoEnergy, canonPhaseFlow_symm_eq_half_phaseDrift K hK]
  change phaseDrift K (phaseState 1 φ) i / 2 * phasePartial obs φ i + T * phasePartial2 obs φ i =
    1 / 2 / (1 / (2 * T)) * phasePartial2 obs φ i -
      1 / 2 * -phaseDrift K (phaseState 1 φ) i * phasePartial obs φ i
  rw [show (1 : ℝ) / 2 / (1 / (2 * T)) = T by rw [div_div_eq_mul_div, div_one]; ring]
  ring

/-- **THE DIFFUSIVE NOISE LAW AS A GENERATOR.** Each oscillator hops `±h` at the spine diffusive rate:
`𝓛_h f(φ) = Σ_i [r(φ → φ + h e_i)(f(φ + h e_i) − f(φ)) + r(φ → φ − h e_i)(f(φ − h e_i) − f(φ))]`. -/
noncomputable def gridGenerator (T μ h : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (f : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) : ℝ :=
  ∑ i, (edgeRate T μ h K amp φ (Function.update φ i (φ i + h)) * (f (Function.update φ i (φ i + h)) - f φ) +
    edgeRate T μ h K amp φ (Function.update φ i (φ i - h)) * (f (Function.update φ i (φ i - h)) - f φ))

/-- **ROOTING THE GRID GENERATOR.** The spine diffusive generator (unit amplitude) IS
`multivariateThermalGridGenerator μ (1/T)` of the periodic Kuramoto energy. -/
theorem gridGenerator_unit_eq (T μ h : ℝ) (K : Coupling (Fin n))
    (obs : PeriodicCoordinateFunction (Coordinate := Fin n) 4) (φ : Fin n → ℝ) :
    gridGenerator T μ h K 1 obs φ =
      multivariateThermalGridGenerator μ (1 / T) (periodicKuramotoEnergy (Kr K)) obs φ h := by
  unfold gridGenerator multivariateThermalGridGenerator finiteGridJumpGenerator localJumpGenerator
    multivariateForwardRate multivariateBackwardRate forwardConfiguration backwardConfiguration
  simp only [edgeRate_unit_eq_thermalEdgeRate]

/-- **THE GRID NOISE LAW CONVERGES TO THE CONTINUUM NOISE LAW** (generator level, pointwise). At every fixed real
phase configuration and every periodic `C⁴` observable, the spine diffusive generator along the dyadic meshes
`2π/(4·2^ℓ)` converges to `μ` times the spine Langevin generator. A rooted consequence of
`multivariateThermalGridGenerator_dyadic_tendsto_at_configuration`. -/
theorem gridGenerator_dyadic_tendsto (T μ : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n))
    (obs : PeriodicCoordinateFunction (Coordinate := Fin n) 4) (φ : Fin n → ℝ) :
    Tendsto (fun level => gridGenerator T μ (dyadicPhaseMesh level) K 1 obs φ) atTop
      (𝓝 (μ * langevinGenerator T K 1 obs φ)) := by
  have h := multivariateThermalGridGenerator_dyadic_tendsto_at_configuration μ (1 / T) (one_div_ne_zero hT)
    (periodicKuramotoEnergy (Kr K)) obs φ
  rw [multivariatePeriodicLangevinGenerator_eq_spine] at h
  simpa only [gridGenerator_unit_eq] using h

end Generator

/-- The probability current of the spine noise law along coordinate `i` for a density `ρ`:
`J_i = A_φ,i ρ − T ∂_i ρ`. -/
noncomputable def probabilityCurrent (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (ρ : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) : ℝ :=
  phaseDrift K (phaseState amp φ) i * ρ φ - T * phasePartial ρ φ i

/-- The Gibbs density of the continuum noise law, `ρ(φ) = exp(−A_H(φ)/T)` (frozen amplitudes). -/
noncomputable def gibbsDensity (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ) : ℝ :=
  boltzmannWeight T K (phaseState amp φ)

/-- The Gibbs density is differentiable along every phase coordinate, with `∂_i ρ = (A_φ,i / T) ρ`. -/
theorem hasDerivAt_gibbsDensity (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ)
    (i : Fin n) :
    HasDerivAt (fun θ => gibbsDensity T K amp (Function.update φ i θ))
      (phaseDrift K (phaseState amp φ) i / T * gibbsDensity T K amp φ) (φ i) := by
  unfold gibbsDensity boltzmannWeight
  have h := ((hasDerivAt_energy_update K amp φ i).fun_neg.div_const T).exp
  simp only [Function.update_eq_self] at h
  convert h using 1
  ring

/-- **ZERO PROBABILITY CURRENT AT THE GIBBS DENSITY** (continuum detailed balance, any frozen amplitudes). Along
every phase coordinate, the drift flux `A_φ,i ρ` of the spine noise law is exactly balanced by the diffusive flux
`T ∂_i ρ` for `ρ = exp(−A_H/T)`. -/
theorem probabilityCurrent_gibbs_eq_zero (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (φ : Fin n → ℝ) (i : Fin n) :
    probabilityCurrent T K amp (gibbsDensity T K amp) φ i = 0 := by
  unfold probabilityCurrent phasePartial
  rw [(hasDerivAt_gibbsDensity T K amp φ i).deriv]
  field_simp
  ring

/-- **THE GIBBS DENSITY IS A STATIONARY SOLUTION OF THE FOKKER–PLANCK EQUATION** of the spine noise law,
`∂_t ρ = −Σ_i ∂_i J_i`: every current vanishes identically, so its divergence vanishes (any frozen amplitudes). -/
theorem fokkerPlanck_gibbs_stationary (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (φ : Fin n → ℝ) :
    ∑ i, phasePartial (fun ψ => probabilityCurrent T K amp (gibbsDensity T K amp) ψ i) φ i = 0 := by
  refine Finset.sum_eq_zero (fun i _ => ?_)
  unfold phasePartial
  have hzero : (fun θ => probabilityCurrent T K amp (gibbsDensity T K amp) (Function.update φ i θ) i) =
      fun _ => 0 := by
    funext θ; exact probabilityCurrent_gibbs_eq_zero T hT K amp _ i
  rw [hzero, deriv_const]

/-- Half a coupling, `(K/2)_ij = K_ij/2` (the factor-2 convention). -/
noncomputable def halfCoupling (K : Coupling (Fin n)) : Coupling (Fin n) := fun i j => K i j / 2

theorem phaseDrift_halfCoupling (K : Coupling (Fin n)) (s : State n) (i : Fin n) :
    phaseDrift (halfCoupling K) s i = phaseDrift K s i / 2 := by
  unfold phaseDrift halfCoupling Kr
  rw [neg_div, Finset.sum_div]
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  push_cast
  ring

theorem energy_halfCoupling (K : Coupling (Fin n)) (s : State n) :
    energy (halfCoupling K) s = energy K s / 2 := by
  unfold energy halfCoupling Kr
  rw [neg_div, Finset.sum_div]
  congr 1
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Finset.sum_div]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  push_cast
  ring

/-- **THE CANON-FORM NOISE LAW IS THE GRADIENT-FORM NOISE LAW OF K/2** (symmetric `K`, no `ω`, no `d`, any
amplitudes). -/
theorem canonLangevinGenerator_symm_eq_half (T : ℝ) (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i)
    (amp : Fin n → NNReal) (f : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) :
    canonLangevinGenerator T K 0 0 amp f φ = langevinGenerator T (halfCoupling K) amp f φ := by
  unfold canonLangevinGenerator langevinGenerator
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [canonPhaseFlow_symm_eq_half_phaseDrift K hK, phaseDrift_halfCoupling]

/-- **THE CANON-FORM GIBBS DENSITY IS `exp(−A_H/(2T))`** (symmetric `K`, any amplitudes): the probability current of
the canon-form noise law at temperature `T` vanishes for `ρ = exp(−A_H/(2T))`, with A_H the double-sum energy. -/
theorem canon_probabilityCurrent_eq_zero (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i)
    (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    canonPhaseFlow K 0 0 (phaseState amp φ) i * Real.exp (-(energy K (phaseState amp φ)) / (2 * T)) -
      T * phasePartial (fun ψ => Real.exp (-(energy K (phaseState amp ψ)) / (2 * T))) φ i = 0 := by
  have hρ : (fun ψ => Real.exp (-(energy K (phaseState amp ψ)) / (2 * T))) = gibbsDensity T (halfCoupling K) amp := by
    funext ψ
    unfold gibbsDensity boltzmannWeight
    rw [energy_halfCoupling]
    congr 1; ring
  have hρφ : Real.exp (-(energy K (phaseState amp φ)) / (2 * T)) = gibbsDensity T (halfCoupling K) amp φ :=
    congrFun hρ φ
  have h := probabilityCurrent_gibbs_eq_zero T hT (halfCoupling K) amp φ i
  unfold probabilityCurrent at h
  rw [hρφ, hρ, canonPhaseFlow_symm_eq_half_phaseDrift K hK, ← phaseDrift_halfCoupling]
  exact h

/-! ## Second law and fluctuation theorems of the spine noise law (any frozen amplitudes) -/

section SecondLaw

open FiniteOscillatorFluctuationTheorem

/-- The spine Gibbs law is the generic finite Gibbs equilibrium of the energy `g ↦ A_H(g)` at `β = 1/T` (any
amplitudes); every theorem of `FiniteNonequilibriumFreeEnergy` applies to it. -/
theorem gibbsLaw_eq_gibbsEquilibrium [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (phaseValue : Fin m → ℝ) :
    gibbsLaw T K amp phaseValue = gibbsEquilibrium (1 / T) (fun g => energy K (gridState amp phaseValue g)) := by
  have hw : ∀ g, boltzmannWeight T K (gridState amp phaseValue g) =
      Real.exp (-(1 / T) * energy K (gridState amp phaseValue g)) := fun g => by
    unfold boltzmannWeight; congr 1; ring
  apply strictDist_ext
  intro g
  change boltzmannWeight T K (gridState amp phaseValue g) / gridPartition T K amp phaseValue =
    Real.exp (-(1 / T) * energy K (gridState amp phaseValue g)) /
      gibbsPartition (1 / T) (fun g => energy K (gridState amp phaseValue g))
  rw [hw]
  congr 1
  unfold gridPartition gibbsPartition
  exact Finset.sum_congr rfl (fun g _ => hw g)

/-- **THE GIBBS VARIATIONAL PRINCIPLE FOR THE SPINE** (`T > 0`, any amplitudes): the spine Gibbs law minimizes the
free energy `⟨A_H⟩_p − T·S[p]` over all full-support phase laws. -/
theorem gibbsLaw_minimizes_freeEnergy [NeZero m] (T : ℝ) (hT : 0 < T) (K : Coupling (Fin n))
    (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ) (p : StrictProbabilityDistribution (Fin n → Fin m)) :
    nonequilibriumFreeEnergy (1 / T) (fun g => energy K (gridState amp phaseValue g)) (gibbsLaw T K amp phaseValue) ≤
      nonequilibriumFreeEnergy (1 / T) (fun g => energy K (gridState amp phaseValue g)) p := by
  have hbeta : 0 < 1 / T := one_div_pos.mpr hT
  have hle := equilibriumFreeEnergy_le (1 / T) hbeta (fun g => energy K (gridState amp phaseValue g)) p
  have hid := freeEnergy_sub_equilibrium_eq_relativeEntropy (1 / T) hbeta.ne'
    (fun g => energy K (gridState amp phaseValue g))
    (gibbsEquilibrium (1 / T) (fun g => energy K (gridState amp phaseValue g)))
  unfold thermodynamicNegentropy at hid
  rw [StrictProbabilityDistribution.relativeEntropy_self, mul_zero, sub_eq_zero] at hid
  rw [gibbsLaw_eq_gibbsEquilibrium, hid]
  exact hle

/-- **THE H-THEOREM OF THE SPINE NOISE LAW** (any amplitudes): relative entropy to the spine Gibbs law decays at
exactly the entropy-production rate. -/
theorem noise_hTheorem [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ)
    (attempts : SymmetricAttemptRates (Fin n → Fin m)) (p : StrictProbabilityDistribution (Fin n → Fin m)) :
    (jumpRates T K amp phaseValue attempts).relativeEntropyVelocity p (gibbsLaw T K amp phaseValue) =
      -((jumpRates T K amp phaseValue attempts).entropyProduction p) :=
  (jumpRates T K amp phaseValue attempts).relativeEntropyVelocity_eq_neg_entropyProduction p _
    (jumpRates_detailedBalance T K amp phaseValue attempts)

/-- Local detailed balance of the spine noise law: `log(r(x→y)/r(y→x)) = −(A_H(y) − A_H(x))/T`. -/
theorem jumpRates_localDetailedBalance (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (phaseValue : Fin m → ℝ) (attempts : SymmetricAttemptRates (Fin n → Fin m)) {x y : Fin n → Fin m}
    (hxy : x ≠ y) :
    Real.log ((jumpRates T K amp phaseValue attempts).rate x y / (jumpRates T K amp phaseValue attempts).rate y x) =
      -(1 / T) * (energy K (gridState amp phaseValue y) - energy K (gridState amp phaseValue x)) := by
  change Real.log (jumpRate T K amp phaseValue attempts.attempt x y /
    jumpRate T K amp phaseValue attempts.attempt y x) = _
  unfold jumpRate boltzmannWeight
  rw [if_neg hxy, if_neg (Ne.symm hxy), attempts.symmetric x y]
  have ha : attempts.attempt y x ≠ 0 := (attempts.offDiagonal_positive y x (Ne.symm hxy)).ne'
  rw [mul_div_mul_left _ _ ha, ← Real.exp_sub, Real.log_exp]
  ring

/-- **THE FLUCTUATION LAW OF THE SPINE NOISE** (any amplitudes). Uniformize the spine noise rates with any clock.
Along every trajectory, the entropy delivered to the medium is `−(A_H(end) − A_H(start))/T` (heat over temperature),
and the total path entropy production obeys the integral fluctuation theorem `E[exp(−Σ)] = 1`. -/
theorem noise_fluctuation_law [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (phaseValue : Fin m → ℝ) (attempts : SymmetricAttemptRates (Fin n → Fin m))
    (clock : Uniformization.Clock (jumpRates T K amp phaseValue attempts)) (steps : ℕ)
    (forwardInitial backwardInitial : StrictProbabilityDistribution (Fin n → Fin m)) :
    (∀ path : FinitePath (Fin n → Fin m) steps,
      mediumEntropy (clock.kernel (jumpRates T K amp phaseValue attempts)) path =
        -(1 / T) * (energy K (gridState amp phaseValue (path (Fin.last steps))) -
          energy K (gridState amp phaseValue (path 0)))) ∧
    (∑ path : FinitePath (Fin n → Fin m) steps,
      pathProbability forwardInitial (clock.kernel (jumpRates T K amp phaseValue attempts)) path *
        Real.exp (-markovPathEntropyProduction steps forwardInitial backwardInitial
          (clock.kernel (jumpRates T K amp phaseValue attempts)) path)) = 1 := by
  refine ⟨fun path => ?_, markov_integral_fluctuation_theorem steps forwardInitial backwardInitial _⟩
  exact mediumEntropy_eq_negBeta_energyChange _ (1 / T) (fun g => energy K (gridState amp phaseValue g))
    (clock.log_transition_ratio_of_localDetailedBalance (jumpRates T K amp phaseValue attempts) (1 / T)
      (fun g => energy K (gridState amp phaseValue g))
      (fun hxy => jumpRates_localDetailedBalance T K amp phaseValue attempts hxy)) path

/-- The diffusive noise law on the cyclic grid is in detailed balance with the spine Gibbs law (any amplitudes). -/
theorem cyclicNoiseRates_detailedBalance [NeZero m] (T μ : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (hμ : 0 < μ) (hT : 0 < T) :
    (cyclicNoiseRates T μ K amp hμ hT).DetailedBalance (gibbsLaw T K amp (cyclicPhaseValue m)) := by
  classical
  intro x y
  change boltzmannWeight T K (gridState amp (cyclicPhaseValue m) x) / gridPartition T K amp (cyclicPhaseValue m) *
      (if CyclicNearestNeighborMove (NeZero.pos m) x y then
        gridEdgeRate T μ (cyclicPhaseMesh m) K amp (cyclicPhaseValue m) x y else 0) =
    boltzmannWeight T K (gridState amp (cyclicPhaseValue m) y) / gridPartition T K amp (cyclicPhaseValue m) *
      (if CyclicNearestNeighborMove (NeZero.pos m) y x then
        gridEdgeRate T μ (cyclicPhaseMesh m) K amp (cyclicPhaseValue m) y x else 0)
  by_cases h : CyclicNearestNeighborMove (NeZero.pos m) x y
  · rw [if_pos h, if_pos ((cyclicNearestNeighborMove_symmetric _ x y).mp h), div_mul_eq_mul_div,
      div_mul_eq_mul_div]
    unfold gridEdgeRate
    rw [show gridState amp (cyclicPhaseValue m) x = phaseState amp (fun i => cyclicPhaseValue m (x i)) from rfl,
      show gridState amp (cyclicPhaseValue m) y = phaseState amp (fun i => cyclicPhaseValue m (y i)) from rfl,
      edgeRate_detailedBalance]
  · rw [if_neg h, if_neg (fun h' => h ((cyclicNearestNeighborMove_symmetric _ x y).mpr h')), mul_zero, mul_zero]

/-- **THE SPINE GIBBS LAW IS STATIONARY UNDER EVERY FORM OF THE GRID NOISE LAW** (any amplitudes): full-support
jumps, single-site jumps, and the diffusive nearest-neighbour hops on the cyclic grid. -/
theorem gibbsLaw_stationary [NeZero m] (T μ : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (phaseValue : Fin m → ℝ) (attempts : SymmetricAttemptRates (Fin n → Fin m)) (hμ : 0 < μ) (hT : 0 < T) :
    (∀ x, (jumpRates T K amp phaseValue attempts).probabilityVelocity (gibbsLaw T K amp phaseValue) x = 0) ∧
      (∀ x, (singleSiteRates T K amp phaseValue).probabilityVelocity (gibbsLaw T K amp phaseValue) x = 0) ∧
      (∀ x, (cyclicNoiseRates T μ K amp hμ hT).probabilityVelocity (gibbsLaw T K amp (cyclicPhaseValue m)) x = 0) :=
  ⟨(jumpRates T K amp phaseValue attempts).stationary_of_detailedBalance _
      (jumpRates_detailedBalance T K amp phaseValue attempts),
    (singleSiteRates T K amp phaseValue).stationary_of_detailedBalance _
      (singleSiteRates_detailedBalance T K amp phaseValue),
    (cyclicNoiseRates T μ K amp hμ hT).stationary_of_detailedBalance _
      (cyclicNoiseRates_detailedBalance T μ K amp hμ hT)⟩

/-- **THE SECOND LAW OF THE DIFFUSIVE SPINE NOISE** (any amplitudes). Along any master-equation trajectory of the
cyclic-grid noise law, the relative entropy to the spine Gibbs law has derivative `−σ ≤ 0`. -/
theorem cyclicNoise_secondLaw [NeZero m] (T μ : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (hμ : 0 < μ) (hT : 0 < T) (p : StrictProbabilityDistribution (CyclicPhaseConfiguration n m))
    (trajectory : ℝ → CyclicPhaseConfiguration n m → ℝ) (t : ℝ)
    (hvalue : ∀ x, trajectory t x = p.probability x)
    (hfollows : ∀ x, HasDerivAt (fun s => trajectory s x)
      ((cyclicNoiseRates T μ K amp hμ hT).probabilityVelocity p x) t) :
    HasDerivAt (fun s => ReversibleSparseMarkovRates.relativeEntropyAlong trajectory
        (gibbsLaw T K amp (cyclicPhaseValue m)) s) (-((cyclicNoiseRates T μ K amp hμ hT).entropyProduction p)) t ∧
      deriv (fun s => ReversibleSparseMarkovRates.relativeEntropyAlong trajectory
        (gibbsLaw T K amp (cyclicPhaseValue m)) s) t ≤ 0 :=
  ⟨(cyclicNoiseRates T μ K amp hμ hT).relativeEntropyAlong_hasDerivAt_eq_neg_entropyProduction p _
      (cyclicNoiseRates_detailedBalance T μ K amp hμ hT) trajectory t hvalue hfollows,
    (cyclicNoiseRates T μ K amp hμ hT).relativeEntropyAlong_deriv_nonpositive p _
      (cyclicNoiseRates_detailedBalance T μ K amp hμ hT) trajectory t hvalue hfollows⟩

end SecondLaw

/-! ## The continuum Gibbs law on the phase torus -/

section Torus

open PeriodicPhaseGridRemainder TorusHaarGibbsLimit SparseKuramotoGibbsLimitBinding MeasureTheory Filter Topology

/-- Phases on the circle `ℝ/2πℤ` at unit amplitude, as a spine state. -/
noncomputable def torusState (φ : Fin n → AddCircle phasePeriod) : State n := fun i => ⟨φ i, 1⟩

theorem angleCos_eq_phaseCircleCos (θ : AddCircle phasePeriod) : Real.Angle.cos θ = phaseCircleCos θ := by
  induction θ using QuotientAddGroup.induction_on with
  | H x => exact (Real.Angle.cos_coe x).trans (phaseCircleCos_coe x).symm

/-- **ROOTING THE TORUS ENERGY.** Spine A_H on the phase torus (unit amplitude) IS `torusKuramotoEnergy`. -/
theorem energy_torusState_eq_torusKuramotoEnergy (K : Coupling (Fin n)) (φ : Fin n → AddCircle phasePeriod) :
    energy K (torusState φ) = torusKuramotoEnergy (Kr K) φ := by
  unfold energy torusState torusKuramotoEnergy
  simp only [NNReal.coe_one, mul_one, angleCos_eq_phaseCircleCos]
  rfl

theorem torusPotential_continuous (T : ℝ) (K : Coupling (Fin n)) :
    Continuous (fun φ : Fin n → AddCircle phasePeriod => -(energy K (torusState φ)) / T) := by
  simp_rw [energy_torusState_eq_torusKuramotoEnergy]
  exact (torusKuramotoEnergy_continuous (Kr K)).neg.div_const T

/-- **THE CONTINUUM GIBBS LAW OF SPINE A_H AT TEMPERATURE T**: normalized Haar measure on the phase torus, tilted by
`exp(−A_H/T)` (unit amplitude). -/
noncomputable def torusGibbsLaw (T : ℝ) (K : Coupling (Fin n)) : ProbabilityMeasure (Fin n → AddCircle phasePeriod) :=
  @torusHaarGibbsLaw n phasePeriod ⟨phasePeriod_pos⟩ (fun φ => -(energy K (torusState φ)) / T)
    (torusPotential_continuous T K)

/-- **ROOTING THE TORUS GIBBS POTENTIAL.** -/
theorem torusKuramotoGibbsPotential_eq (T : ℝ) (K : Coupling (Fin n)) (φ : Fin n → AddCircle phasePeriod) :
    torusKuramotoGibbsPotential (1 / T) (Kr K) φ = -(energy K (torusState φ)) / T := by
  unfold torusKuramotoGibbsPotential
  rw [energy_torusState_eq_torusKuramotoEnergy]
  ring

/-- **ROOTING THE CONTINUUM GIBBS LAW.** The spine continuum Gibbs law IS `torusHaarKuramotoGibbsLaw` at
`β = 1/T`. -/
theorem torusGibbsLaw_eq_torusHaarKuramotoGibbsLaw (T : ℝ) (K : Coupling (Fin n)) :
    torusGibbsLaw T K = torusHaarKuramotoGibbsLaw n (1 / T) (Kr K) := by
  have hpot : (fun φ : Fin n → AddCircle phasePeriod => -(energy K (torusState φ)) / T) =
      torusKuramotoGibbsPotential (1 / T) (Kr K) := by
    funext φ; rw [torusKuramotoGibbsPotential_eq]
  unfold torusGibbsLaw torusHaarKuramotoGibbsLaw
  congr 1

/-- The spine Gibbs law of the `q`-point cyclic grid, embedded in the phase torus. -/
noncomputable def pushedGibbsLaw (T : ℝ) (K : Coupling (Fin n)) (q : ℕ) [NeZero q] :
    ProbabilityMeasure (Fin n → AddCircle phasePeriod) :=
  (strictDistributionProbabilityMeasure (gibbsLaw T K 1 (cyclicPhaseValue q))).map
    (measurable_of_finite (f := configurationGridPoint n phasePeriod q)).aemeasurable

/-- **ROOTING THE EMBEDDED GRID GIBBS LAW.** -/
theorem pushedGibbsLaw_eq (T : ℝ) (K : Coupling (Fin n)) (q : ℕ) [NeZero q] :
    pushedGibbsLaw T K q = pushedFiniteKuramotoGibbsLaw n q (1 / T) (Kr K) := by
  simp only [pushedGibbsLaw, pushedFiniteKuramotoGibbsLaw, finiteKuramotoGibbsLaw, gibbsLaw_unit_eq_gibbsEquilibrium]

/-- **THE GRID GIBBS LAWS CONVERGE TO THE CONTINUUM GIBBS LAW** (weakly, on the phase torus, along the dyadic
grids). A rooted consequence of `dyadicPushedFiniteKuramotoGibbsLaw_tendsto_torusHaarKuramotoGibbsLaw`. -/
theorem pushedGibbsLaw_dyadic_tendsto (T : ℝ) (K : Coupling (Fin n)) :
    Tendsto (fun level => @pushedGibbsLaw n T K (FinitePhaseGridGeneratorConsistency.dyadicResolution level)
        ⟨(FinitePhaseGridGeneratorConsistency.dyadicResolution_positive level).ne'⟩) atTop
      (𝓝 (torusGibbsLaw T K)) := by
  rw [torusGibbsLaw_eq_torusHaarKuramotoGibbsLaw]
  have h := dyadicPushedFiniteKuramotoGibbsLaw_tendsto_torusHaarKuramotoGibbsLaw n (1 / T) (Kr K)
  refine h.congr' (Eventually.of_forall fun level => ?_)
  exact (@pushedGibbsLaw_eq n T K (FinitePhaseGridGeneratorConsistency.dyadicResolution level)
    ⟨(FinitePhaseGridGeneratorConsistency.dyadicResolution_positive level).ne'⟩).symm

end Torus

/-! ## The organism's Cartesian form: drift = −∇_cart A_H, noise √(2T dt) per real coordinate -/

section Organism

/-- The oscillator a complex amplitude encodes: `w = a e^{iφ}`, phase `arg w`, amplitude `|w|`. -/
noncomputable def complexState (w : Fin n → ℂ) : State n := fun i => ⟨((w i).arg : Real.Angle), ‖w i‖₊⟩

/-- **SPINE A_H IN THE ORGANISM'S CARTESIAN COORDINATES** (any amplitudes):
`A_H = −Σ_ij K_ij (Re w_i Re w_j + Im w_i Im w_j) = −Σ_ij K_ij Re(w̄_i w_j)`. -/
theorem energy_complexState (K : Coupling (Fin n)) (w : Fin n → ℂ) :
    energy K (complexState w) = -∑ i, ∑ j, Kr K i j * ((w i).re * (w j).re + (w i).im * (w j).im) := by
  unfold energy complexState
  congr 1
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
  rw [← Real.Angle.coe_sub, Real.Angle.cos_coe, Real.cos_sub, coe_nnnorm, coe_nnnorm,
    ← Complex.norm_mul_cos_arg (w i), ← Complex.norm_mul_cos_arg (w j), ← Complex.norm_mul_sin_arg (w i),
    ← Complex.norm_mul_sin_arg (w j)]
  ring

theorem update_add_re (w : Fin n → ℂ) (k : Fin n) (z : ℂ) (a : Fin n) :
    (Function.update w k (w k + z) a).re = (w a).re + z.re * (Pi.single k (1 : ℝ) : Fin n → ℝ) a := by
  by_cases h : a = k
  · subst h; simp
  · simp [h]

theorem update_add_im (w : Fin n → ℂ) (k : Fin n) (z : ℂ) (a : Fin n) :
    (Function.update w k (w k + z) a).im = (w a).im + z.im * (Pi.single k (1 : ℝ) : Fin n → ℝ) a := by
  by_cases h : a = k
  · subst h; simp
  · simp [h]

theorem sum_single_left (c : Fin n → Fin n → ℝ) (k : Fin n) :
    ∑ a, ∑ b, (Pi.single k (1 : ℝ) : Fin n → ℝ) a * c a b = ∑ b, c k b := by
  rw [Fintype.sum_eq_single k (fun a ha => Finset.sum_eq_zero (fun b _ => by simp [ha]))]
  simp

theorem sum_single_right (c : Fin n → Fin n → ℝ) (k : Fin n) :
    ∑ a, ∑ b, (Pi.single k (1 : ℝ) : Fin n → ℝ) b * c a b = ∑ a, c a k := by
  refine Finset.sum_congr rfl (fun a _ => ?_)
  rw [Fintype.sum_eq_single k (fun b hb => by simp [hb])]
  simp

/-- The derivative of spine A_H (Cartesian form) along the complex direction `z` at site `k`:
`d/dt A_H(w + t z e_k)|₀ = −Σ_j (K_kj + K_jk)(Re z Re w_j + Im z Im w_j)`. -/
theorem hasDerivAt_energy_complex (K : Coupling (Fin n)) (w : Fin n → ℂ) (k : Fin n) (z : ℂ) :
    HasDerivAt (fun t : ℝ => energy K (complexState (Function.update w k (w k + t * z))))
      (-∑ j, (Kr K k j + Kr K j k) * (z.re * (w j).re + z.im * (w j).im)) 0 := by
  simp_rw [energy_complexState, update_add_re, update_add_im]
  set s : Fin n → ℝ := (Pi.single k (1 : ℝ) : Fin n → ℝ) with hs
  have hre : ∀ a, HasDerivAt (fun t : ℝ => (w a).re + ((t : ℂ) * z).re * s a) (z.re * s a) 0 := by
    intro a
    have h := (((hasDerivAt_id (0 : ℝ)).mul_const z.re).mul_const (s a)).const_add (w a).re
    convert h using 1
    · funext t; simp
    · simp
  have him : ∀ a, HasDerivAt (fun t : ℝ => (w a).im + ((t : ℂ) * z).im * s a) (z.im * s a) 0 := by
    intro a
    have h := (((hasDerivAt_id (0 : ℝ)).mul_const z.im).mul_const (s a)).const_add (w a).im
    convert h using 1
    · funext t; simp
    · simp
  have hterm : ∀ a b, HasDerivAt
      (fun t : ℝ => Kr K a b * (((w a).re + ((t : ℂ) * z).re * s a) * ((w b).re + ((t : ℂ) * z).re * s b) +
        ((w a).im + ((t : ℂ) * z).im * s a) * ((w b).im + ((t : ℂ) * z).im * s b)))
      (Kr K a b * (z.re * s a * (w b).re + (w a).re * (z.re * s b) +
        (z.im * s a * (w b).im + (w a).im * (z.im * s b)))) 0 := by
    intro a b
    have h := (((hre a).fun_mul (hre b)).fun_add ((him a).fun_mul (him b))).const_mul (Kr K a b)
    convert h using 2
    simp
  have hsum := (HasDerivAt.fun_sum (u := Finset.univ) fun a _ =>
    HasDerivAt.fun_sum (u := Finset.univ) fun b _ => hterm a b).fun_neg
  convert hsum using 1
  have hsplit : ∀ a b, Kr K a b * (z.re * s a * (w b).re + (w a).re * (z.re * s b) +
      (z.im * s a * (w b).im + (w a).im * (z.im * s b))) =
      s a * (Kr K a b * (z.re * (w b).re + z.im * (w b).im)) +
        s b * (Kr K a b * (z.re * (w a).re + z.im * (w a).im)) := by
    intro a b; ring
  simp_rw [hsplit, Finset.sum_add_distrib]
  rw [hs, sum_single_left (fun a b => Kr K a b * (z.re * (w b).re + z.im * (w b).im)) k,
    sum_single_right (fun a b => Kr K a b * (z.re * (w a).re + z.im * (w a).im)) k, ← Finset.sum_add_distrib]
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  ring

/-- **THE CARTESIAN DRIFT OF SPINE A_H**: `b_k = Σ_j (K_kj + K_jk) w_j`. This is the organism's linear coupling drift
`(Cw)_k = Σ_j C_kj w_j` (`fast_drift`, `w @ C.T`) for the real matrix `C = K + Kᵀ`. -/
noncomputable def cartesianDrift (K : Coupling (Fin n)) (w : Fin n → ℂ) (k : Fin n) : ℂ :=
  ∑ j, (((Kr K k j + Kr K j k : ℝ)) : ℂ) * w j

/-- **THE ORGANISM'S COUPLING DRIFT IS THE CARTESIAN GRADIENT FLOW OF SPINE A_H.** For `C = K + Kᵀ` (for a symmetric
`K`, `C = 2K`: the factor-2 convention `K_Lean = C_runtime/2`), the drift `(Cw)_k` has real part `−∂A_H/∂(Re w_k)`
and imaginary part `−∂A_H/∂(Im w_k)`, at every amplitude. -/
theorem organism_couplingDrift_eq_neg_cartesianGradient (K : Coupling (Fin n)) (w : Fin n → ℂ) (k : Fin n) :
    HasDerivAt (fun t : ℝ => energy K (complexState (Function.update w k (w k + t))))
        (-(cartesianDrift K w k).re) 0 ∧
      HasDerivAt (fun t : ℝ => energy K (complexState (Function.update w k (w k + t * Complex.I))))
        (-(cartesianDrift K w k).im) 0 := by
  unfold cartesianDrift
  constructor
  · have h := hasDerivAt_energy_complex K w k 1
    simp only [Complex.one_re, Complex.one_im, one_mul, zero_mul, add_zero, mul_one] at h
    convert h using 1
    simp [Complex.re_sum]
  · have h := hasDerivAt_energy_complex K w k Complex.I
    simp only [Complex.I_re, Complex.I_im, zero_mul, one_mul, zero_add] at h
    convert h using 1
    simp [Complex.im_sum]

/-- **THE ORGANISM'S PHASE FLOW IS SPINE A_φ** (any amplitudes). The phase-direction component of the Cartesian
drift, `Im(w̄_k b_k)`, IS spine A_φ in gradient form, with the exact `a_k a_j` product. The organism's phase velocity
is therefore `A_φ,k / a_k²`: the per-site metric rescaling of the same descent named in the canon erratum
(2026-07-03); it equals A_φ at unit amplitude. -/
theorem organism_phaseComponent_eq_phaseDrift (K : Coupling (Fin n)) (w : Fin n → ℂ) (k : Fin n) :
    (starRingEnd ℂ (w k) * cartesianDrift K w k).im = phaseDrift K (complexState w) k := by
  unfold cartesianDrift phaseDrift complexState
  rw [Finset.mul_sum, Complex.im_sum, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← Real.Angle.coe_sub, Real.Angle.sin_coe, Real.sin_sub, coe_nnnorm, coe_nnnorm]
  have hkj : ‖w k‖ * ‖w j‖ * (Real.sin (w k).arg * Real.cos (w j).arg - Real.cos (w k).arg * Real.sin (w j).arg) =
      (w k).im * (w j).re - (w k).re * (w j).im := by
    rw [← Complex.norm_mul_cos_arg (w k), ← Complex.norm_mul_cos_arg (w j), ← Complex.norm_mul_sin_arg (w k),
      ← Complex.norm_mul_sin_arg (w j)]
    ring
  have hlhs : (starRingEnd ℂ (w k) * ((((Kr K k j + Kr K j k : ℝ)) : ℂ) * w j)).im =
      (Kr K k j + Kr K j k) * ((w k).re * (w j).im - (w k).im * (w j).re) := by
    simp only [Complex.mul_im, Complex.mul_re, Complex.conj_re, Complex.conj_im, Complex.ofReal_re,
      Complex.ofReal_im]
    ring
  rw [hlhs]
  linear_combination (Kr K k j + Kr K j k) * hkj

/-- **THE ORGANISM'S NOISE TEMPERATURE IS THE SPINE TEMPERATURE.** For the coupling drift `b = cartesianDrift K w`
(the organism's `Cw`, `C = K + Kᵀ`), the Cartesian probability current `b ρ − T ∇ρ` of the density
`ρ = exp(−A_H(K)/T)` vanishes along both real coordinates of every site, with the diffusion coefficient `T` that the
Euler–Maruyama noise `√(2T dt)(ξ_re + iξ_im)` carries per real coordinate. So the zero-current density of the
organism's coupling law at noise parameter `T` is the spine Boltzmann weight at the same `T` (with `K = C/2` for
symmetric `C`). -/
theorem organism_zeroCurrent (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (w : Fin n → ℂ) (k : Fin n) :
    (cartesianDrift K w k).re * boltzmannWeight T K (complexState w) -
        T * deriv (fun t : ℝ => boltzmannWeight T K (complexState (Function.update w k (w k + t)))) 0 = 0 ∧
      (cartesianDrift K w k).im * boltzmannWeight T K (complexState w) -
        T * deriv (fun t : ℝ => boltzmannWeight T K (complexState (Function.update w k (w k + t * Complex.I)))) 0
          = 0 := by
  obtain ⟨hx, hy⟩ := organism_couplingDrift_eq_neg_cartesianGradient K w k
  have hw0 : Function.update w k (w k + (((0 : ℝ)) : ℂ)) = w := by simp
  have hw0' : Function.update w k (w k + (((0 : ℝ)) : ℂ) * Complex.I) = w := by simp
  constructor
  · have h := (hx.fun_neg.div_const T).exp
    unfold boltzmannWeight
    rw [h.deriv]
    simp only [hw0]
    field_simp
    ring
  · have h := (hy.fun_neg.div_const T).exp
    unfold boltzmannWeight
    rw [h.deriv]
    simp only [hw0']
    field_simp
    ring

/-- **THE ORGANISM'S CLAMP DRIVE IS COUPLING TO HELD OSCILLATORS, IN CARTESIAN FORM** (any free amplitudes). On `n`
free sites plus `n` held unit phasors `e^{iψ}` (the clamp coupling of `SpineDrive`), the Cartesian drift of spine A_H
at free site `k` is the organism's coupling drift plus its clamp drive, `(Cw)_k + h_k e^{iψ_k}`. -/
theorem cartesianDrift_clamp (K : Coupling (Fin n)) (h : Fin n → NNReal) (w : Fin n → ℂ) (ψ : Fin n → ℝ)
    (k : Fin n) :
    cartesianDrift (SpineDrive.clampCoupling K h) (Fin.append w (fun i => Complex.exp ((ψ i : ℂ) * Complex.I)))
        (Fin.castAdd n k) =
      cartesianDrift K w k + ((h k : ℝ) : ℂ) * Complex.exp ((ψ k : ℂ) * Complex.I) := by
  unfold cartesianDrift SpineDrive.clampCoupling Kr
  simp only [Fin.sum_univ_add, Fin.addCases_left, Fin.addCases_right, Fin.append_left, Fin.append_right]
  congr 1
  rw [Finset.sum_eq_single k (fun b _ hb => by simp [Ne.symm hb, hb]) (by simp)]
  simp only [if_true, NNReal.coe_div]
  push_cast
  ring

/-- **THE CLAMPED ORGANISM'S NOISE TEMPERATURE IS THE SPINE TEMPERATURE.** For the organism's drift
`(Cw)_k + h_k e^{iψ_k}` at a free site (`C = K + Kᵀ`), the Cartesian probability current of
`ρ = exp(−A_H(free + held)/T)` vanishes along both real coordinates. -/
theorem organism_clamped_zeroCurrent (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (h : Fin n → NNReal)
    (w : Fin n → ℂ) (ψ : Fin n → ℝ) (k : Fin n) :
    let W := Fin.append w (fun i => Complex.exp ((ψ i : ℂ) * Complex.I))
    let C := SpineDrive.clampCoupling K h
    (cartesianDrift K w k + ((h k : ℝ) : ℂ) * Complex.exp ((ψ k : ℂ) * Complex.I)).re *
          boltzmannWeight T C (complexState W) -
        T * deriv (fun t : ℝ => boltzmannWeight T C
          (complexState (Function.update W (Fin.castAdd n k) (W (Fin.castAdd n k) + t)))) 0 = 0 ∧
      (cartesianDrift K w k + ((h k : ℝ) : ℂ) * Complex.exp ((ψ k : ℂ) * Complex.I)).im *
          boltzmannWeight T C (complexState W) -
        T * deriv (fun t : ℝ => boltzmannWeight T C
          (complexState (Function.update W (Fin.castAdd n k) (W (Fin.castAdd n k) + t * Complex.I)))) 0 = 0 := by
  intro W C
  rw [← cartesianDrift_clamp K h w ψ k]
  exact organism_zeroCurrent T hT C W (Fin.castAdd n k)

end Organism

/-! ## Transport: the dyadic process estimates are theorems about the spine noise law -/

section DyadicTransport

open SparseOscillatorFluctuationTheorem SparseUniformization DyadicClockedOscillatorBinding
  ClockedOscillatorIncrementBound

/-- **THE DYADIC PROCESS ESTIMATES ARE ABOUT THE SPINE NOISE LAW** (the transport, shown on one theorem). Under any
uniformization clock, the Poisson-clocked expected squared-jump variation of the spine diffusive noise law (unit
amplitude) on the dyadic grid of level `ℓ` is at most `frequency · duration · mesh_ℓ²`. A rooted consequence of
`dyadicKuramoto_poissonClockedExpectedSquaredJumpVariation_le` through `cyclicNoiseRates_unit_eq`; every theorem
stated over `cyclicGridSparseKuramotoRates μ β K` transports the same way for `K ≥ 0`, `β = 1/T > 0`. -/
theorem cyclicNoise_poissonClockedIncrement_le [Nonempty (Fin n)] (level : ℕ) (T μ : ℝ) (K : Coupling (Fin n))
    (hμ : 0 < μ) (hT : 0 < T)
    (clock : letI : NeZero (dyadicResolution level) := ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
      Clock (cyclicNoiseRates (m := dyadicResolution level) T μ K 1 hμ hT))
    (duration : NNReal)
    (initial : StrictProbabilityDistribution (CyclicPhaseConfiguration n (dyadicResolution level))) :
    letI : NeZero (dyadicResolution level) := ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    poissonClockedExpectedSquaredJumpVariation (cyclicNoiseRates (m := dyadicResolution level) T μ K 1 hμ hT)
        clock duration initial configurationPhasorEmbedding ≤
      clock.frequency * duration * dyadicPhaseMesh level ^ 2 := by
  letI : NeZero (dyadicResolution level) := ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  revert clock
  rw [cyclicNoiseRates_unit_eq]
  intro clock
  exact dyadicKuramoto_poissonClockedExpectedSquaredJumpVariation_le level μ (1 / T) (Kr K) hμ (one_div_pos.mpr hT)
    clock duration initial

end DyadicTransport

/-! ## Registered nodes -/

open Foundation.Meta in
def node_jumpRate_detailedBalance : NodeMeta :=
  { decl := ``jumpRate_detailedBalance, rung := 0, kind := .proven, root := .spine,
    title := "THE NOISE LAW IS REVERSIBLE: symmetric attempts × the destination's exp(−A_H/T) obey detailed balance with the spine Boltzmann weights, at any frozen amplitudes",
    paper := "SpineNoise.lean; COHERENCE_FIRST_FOUNDATION.md §3 A_φ (ξ_i)" }

open Foundation.Meta in
def node_eq_jumpRate_of_detailedBalance : NodeMeta :=
  { decl := ``eq_jumpRate_of_detailedBalance, rung := 0, kind := .proven, root := .spine,
    title := "THE JUMP FORM IS GENERAL: every zero-diagonal rate family in detailed balance with exp(−A_H/T) is a spine jump rate with symmetric attempt clock r(x,y)·exp(A_H(y)/T)",
    paper := "SpineNoise.lean" }

open Foundation.Meta in
def node_gibbsLaw_unit_eq_gibbsEquilibrium : NodeMeta :=
  { decl := ``gibbsLaw_unit_eq_gibbsEquilibrium, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude (the rooted tree objects are a ≡ 1); β = 1/T; K ≥ 0 through Kr"],
    title := "ROOTING THE GIBBS LAW: the spine Gibbs law exp(−A_H/T)/Z on a finite phase grid IS gibbsEquilibrium (1/T) (finiteKuramotoEnergy)",
    paper := "SpineNoise.lean; FiniteNonequilibriumFreeEnergy; FiniteNoisyOscillatorThermodynamics" }

open Foundation.Meta in
def node_epEnsemble_eq_gibbsLaw_mean : NodeMeta :=
  { decl := ``epEnsemble_eq_gibbsLaw_mean, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude; cyclic phase grid; κ ≥ 0"],
    title := "THE EP ENSEMBLE IS THE NOISE LAW'S STATIONARY LAW: SpineEP's thermal average gibbsMeanOf β (−κ·A_H) IS the average under the spine Gibbs law at temperature 1/β of κK₀",
    paper := "SpineNoise.lean; SpineEP.ep_on_spine_grid; FiniteTempEP" }

open Foundation.Meta in
def node_jumpRates_unit_eq_finiteNoisyKuramotoRates : NodeMeta :=
  { decl := ``jumpRates_unit_eq_finiteNoisyKuramotoRates, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude (the rooted tree objects are a ≡ 1); β = 1/T; K ≥ 0 through Kr"],
    title := "ROOTING THE NOISY KURAMOTO RATES: the spine noise law with a full-support symmetric attempt clock IS finiteNoisyKuramotoRates at β = 1/T",
    paper := "SpineNoise.lean; FiniteNoisyOscillatorThermodynamics" }

open Foundation.Meta in
def node_singleSiteRates_unit_eq_sparseNoisyKuramotoRates : NodeMeta :=
  { decl := ``singleSiteRates_unit_eq_sparseNoisyKuramotoRates, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude (the rooted tree objects are a ≡ 1); β = 1/T; K ≥ 0 through Kr"],
    title := "ROOTING THE LOCAL NOISY KURAMOTO RATES: the spine single-site noise law IS sparseNoisyKuramotoRates at β = 1/T",
    paper := "SpineNoise.lean; SparseNoisyOscillatorThermodynamics" }

open Foundation.Meta in
def node_gridEdgeRate_cyclic_eq_finiteGridKuramotoEdgeRate : NodeMeta :=
  { decl := ``gridEdgeRate_cyclic_eq_finiteGridKuramotoEdgeRate, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude (the rooted tree objects are a ≡ 1); β = 1/T; K ≥ 0 through Kr"],
    title := "ROOTING THE DIFFUSIVE EDGE RATE: the spine hop rate μT/h²·exp(−ΔA_H/(2T)) on the cyclic grid IS finiteGridKuramotoEdgeRate μ (1/T)",
    paper := "SpineNoise.lean; FinitePhaseGridGeneratorConsistency" }

open Foundation.Meta in
def node_cyclicNoiseRates_unit_eq : NodeMeta :=
  { decl := ``cyclicNoiseRates_unit_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude (the rooted tree objects are a ≡ 1); β = 1/T; K ≥ 0 through Kr"],
    title := "ROOTING THE DYADIC/CYCLIC KURAMOTO CHAIN: the spine diffusive noise law on the cyclic grid IS cyclicGridSparseKuramotoRates μ (1/T), the chain of the Dynkin, clocked-increment, generator and continuum-transfer modules",
    paper := "SpineNoise.lean; FinitePhaseGridGeneratorConsistency; DyadicKuramotoGeneratorDynkinBinding; DyadicClockedOscillatorBinding; ContinuumThermodynamicLimitTransfer" }

open Foundation.Meta in
def node_hasDerivAt_energy_update : NodeMeta :=
  { decl := ``hasDerivAt_energy_update, rung := 0, kind := .proven, root := .spine,
    title := "A_φ IS MINUS THE COORDINATE DERIVATIVE OF A_H AT ANY FROZEN AMPLITUDES: d/dφ_i A_H = −phaseDrift_i (a_i a_j product form)",
    paper := "SpineNoise.lean; Spine.phaseDrift; COHERENCE_FIRST_FOUNDATION.md §3 A_φ erratum 2026-07-03" }

open Foundation.Meta in
def node_langevinGenerator_unit_eq : NodeMeta :=
  { decl := ``langevinGenerator_unit_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude (the rooted tree objects are a ≡ 1); β = 1/T; K ≥ 0 through Kr"],
    title := "ROOTING THE LANGEVIN GENERATOR: the spine noise law's generator Σ_i(A_φ,i ∂_i f + T ∂_i² f) IS multivariatePeriodicLangevinGenerator 1 (1/T) of the periodic Kuramoto energy",
    paper := "SpineNoise.lean; FinitePeriodicGeneratorConvergence; DyadicKuramotoGeneratorDynkinBinding.periodicKuramotoEnergy" }

open Foundation.Meta in
def node_canonLangevinGenerator_symm_eq : NodeMeta :=
  { decl := ``canonLangevinGenerator_symm_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude; symmetric K ≥ 0; no ω, no d"],
    title := "THE CANON-FORM NOISE LAW ROOTS WITH THE FACTOR 2: for symmetric K it IS multivariatePeriodicLangevinGenerator at mobility 1/2 and β = 1/(2T)",
    paper := "SpineNoise.lean; Spine.canonPhaseFlow_symm_eq_half_phaseDrift; FinitePeriodicGeneratorConvergence" }

open Foundation.Meta in
def node_gridGenerator_unit_eq : NodeMeta :=
  { decl := ``gridGenerator_unit_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude (the rooted tree objects are a ≡ 1); β = 1/T; K ≥ 0 through Kr"],
    title := "ROOTING THE GRID GENERATOR: the jump generator of the spine diffusive noise law on real phases IS multivariateThermalGridGenerator μ (1/T) of the periodic Kuramoto energy",
    paper := "SpineNoise.lean; FinitePeriodicGeneratorConvergence" }

open Foundation.Meta in
def node_probabilityCurrent_gibbs_eq_zero : NodeMeta :=
  { decl := ``probabilityCurrent_gibbs_eq_zero, rung := 0, kind := .proven, root := .spine,
    title := "CONTINUUM DETAILED BALANCE: the spine noise law's probability current A_φ,i ρ − T ∂_i ρ vanishes for ρ = exp(−A_H/T), at any frozen amplitudes",
    paper := "SpineNoise.lean" }

open Foundation.Meta in
def node_canonLangevinGenerator_symm_eq_half : NodeMeta :=
  { decl := ``canonLangevinGenerator_symm_eq_half, rung := 0, kind := .proven, root := .spine,
    title := "THE CANON-FORM NOISE LAW IS THE GRADIENT-FORM LAW OF K/2 (symmetric K, no ω, no d, any frozen amplitudes)",
    paper := "SpineNoise.lean; Spine.canonPhaseFlow_symm_eq_half_phaseDrift; EngineRuntimeBridge factor-2 convention" }

open Foundation.Meta in
def node_energy_torusState_eq_torusKuramotoEnergy : NodeMeta :=
  { decl := ``energy_torusState_eq_torusKuramotoEnergy, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude; K ≥ 0 through Kr"],
    title := "ROOTING THE TORUS ENERGY: spine A_H on the phase torus ℝ/2πℤ (unit amplitude) IS torusKuramotoEnergy",
    paper := "SpineNoise.lean; SparseKuramotoGibbsLimitBinding" }

open Foundation.Meta in
def node_torusGibbsLaw_eq_torusHaarKuramotoGibbsLaw : NodeMeta :=
  { decl := ``torusGibbsLaw_eq_torusHaarKuramotoGibbsLaw, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude (the rooted tree objects are a ≡ 1); β = 1/T; K ≥ 0 through Kr"],
    title := "ROOTING THE CONTINUUM GIBBS LAW: Haar measure tilted by the spine weight exp(−A_H/T) IS torusHaarKuramotoGibbsLaw at β = 1/T",
    paper := "SpineNoise.lean; SparseKuramotoGibbsLimitBinding; TorusHaarGibbsLimit" }

open Foundation.Meta in
def node_pushedGibbsLaw_eq : NodeMeta :=
  { decl := ``pushedGibbsLaw_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude (the rooted tree objects are a ≡ 1); β = 1/T; K ≥ 0 through Kr"],
    title := "ROOTING THE EMBEDDED GRID GIBBS LAW: the spine grid Gibbs law pushed to the torus IS pushedFiniteKuramotoGibbsLaw at β = 1/T",
    paper := "SpineNoise.lean; SparseKuramotoGibbsLimitBinding" }

open Foundation.Meta in
def node_alignment_eq_neg_energy : NodeMeta :=
  { decl := ``alignment_eq_neg_energy, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude; nonnegative bond strengths"],
    title := "ROOTING THE THERMAL ALIGNMENT: ThermalJointCoherenceAscent.alignment on the grid bond alignments cos Δφ_e IS −A_H of the bond-induced coupling",
    paper := "SpineNoise.lean; ThermalJointCoherenceAscent; SpineCoherenceAscent.bondCoupling" }

open Foundation.Meta in
def node_thermalGibbs_eq_gibbsLaw : NodeMeta :=
  { decl := ``thermalGibbs_eq_gibbsLaw, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude; nonnegative bond strengths"],
    title := "ROOTING THE THERMAL GIBBS LAW: ThermalJointCoherenceAscent.gibbs on the grid bond alignments IS the spine Gibbs law of the bond-induced coupling",
    paper := "SpineNoise.lean; ThermalJointCoherenceAscent; SpineCoherenceAscent.bondCoupling" }

open Foundation.Meta in
def node_thermalCapital_eq_spine : NodeMeta :=
  { decl := ``thermalCapital_eq_spine, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitude; nonnegative bond strengths"],
    title := "ROOTING THE THERMAL CAPITAL: ThermalJointCoherenceAscent.thermalCapital on the grid bond alignments IS −⟨A_H⟩ + T·S − ΣU on the spine",
    paper := "SpineNoise.lean; ThermalJointCoherenceAscent" }

open Foundation.Meta in
def node_meanClr_eq_clrDrift : NodeMeta :=
  { decl := ``meanClr_eq_clrDrift, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING THE THERMAL CLR: the phase-averaged spine A_K Σ_ω q_ω clr η λ Δφ_e(ω) k IS clrDrift η (1/λ) on the ensemble alignment ⟨cos Δφ_e⟩_q",
    paper := "SpineNoise.lean; ThermalJointCoherenceAscent; Spine.clr_eq_clrDrift" }

open Foundation.Meta in
def node_energy_complexState : NodeMeta :=
  { decl := ``energy_complexState, rung := 0, kind := .proven, root := .spine,
    title := "SPINE A_H IN THE ORGANISM'S COORDINATES: at the complex state w = a e^{iφ}, A_H = −Σ_ij K_ij Re(w̄_i w_j), at any amplitudes",
    paper := "SpineNoise.lean; experiments/lm_core/nursery_gate_v0/w1/organism_w1.py fast_drift" }

open Foundation.Meta in
def node_organism_couplingDrift_eq_neg_cartesianGradient : NodeMeta :=
  { decl := ``organism_couplingDrift_eq_neg_cartesianGradient, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real symmetric organism coupling C = K + Kᵀ with K ≥ 0; Hermitian twists and negative entries not covered"],
    title := "THE ORGANISM'S COUPLING DRIFT IS THE CARTESIAN GRADIENT FLOW OF SPINE A_H: w @ C.T with C = K + Kᵀ (= 2K) IS −∇_cart A_H(K), at any amplitudes",
    paper := "SpineNoise.lean; organism_w1.py fast_drift" }

open Foundation.Meta in
def node_organism_phaseComponent_eq_phaseDrift : NodeMeta :=
  { decl := ``organism_phaseComponent_eq_phaseDrift, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real symmetric organism coupling C = K + Kᵀ with K ≥ 0"],
    title := "THE ORGANISM'S PHASE FLOW IS SPINE A_φ: Im(w̄_k (Cw)_k) IS phaseDrift (exact a_k a_j product); the organism's phase velocity is A_φ,k/a_k²",
    paper := "SpineNoise.lean; organism_w1.py fast_drift; COHERENCE_FIRST_FOUNDATION.md §3 A_φ erratum 2026-07-03" }

open Foundation.Meta in
def node_cartesianDrift_clamp : NodeMeta :=
  { decl := ``cartesianDrift_clamp, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: h ≥ 0; reference phasors held by the controller"],
    title := "THE ORGANISM'S CLAMP DRIVE IS COUPLING TO HELD OSCILLATORS, IN CARTESIAN FORM: (Cw)_k + h_k e^{iψ_k} IS the Cartesian drift of spine A_H on free + held unit phasors",
    paper := "SpineNoise.lean; SpineDrive.clampCoupling; organism_w1.py langevin drive" }

open Foundation.Meta in
def node_thermal_coherence_ascent_on_spine : NodeMeta :=
  { decl := ``thermal_coherence_ascent_on_spine, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: finite phase grid; full-support rates; unit amplitude; positive couplings; fixed T > 0"],
    title := "THERMAL COHERENCE ASCENT ON THE SPINE: noisy phases (detailed balance with the spine Gibbs law) + phase-averaged spine A_K ⇒ −⟨A_H⟩ + T·S − ΣU rises at rate T·σ + Σ η R₀(U′ − ⟨cos⟩)² ≥ 0",
    paper := "SpineNoise.lean; ThermalJointCoherenceAscent.thermal_joint_coherence_ascent (LMHYP-0045)" }

open Foundation.Meta in
def node_thermalCapital_eq_equilibrium_sub_negentropy_spine : NodeMeta :=
  { decl := ``thermalCapital_eq_equilibrium_sub_negentropy_spine, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: finite phase grid; unit amplitude"],
    title := "THE THERMAL CAPITAL BRIDGE ON THE SPINE: −⟨A_H⟩ + T·S − ΣU = T log Z_T − ΣU − T·D(q ‖ spine Gibbs law)",
    paper := "SpineNoise.lean; ThermalJointCoherenceAscent.thermalCapital_eq_equilibrium_sub_negentropy" }

open Foundation.Meta in
def node_gibbsLaw_stationary : NodeMeta :=
  { decl := ``gibbsLaw_stationary, rung := 0, kind := .proven, root := .rooted,
    title := "THE SPINE GIBBS LAW IS STATIONARY under every grid form of the noise law (full-support jumps, single-site jumps, diffusive cyclic hops), at any frozen amplitudes",
    paper := "SpineNoise.lean; FiniteMarkovThermodynamics; SparseNoisyOscillatorThermodynamics" }

open Foundation.Meta in
def node_noise_hTheorem : NodeMeta :=
  { decl := ``noise_hTheorem, rung := 0, kind := .proven, root := .rooted,
    title := "H-THEOREM OF THE SPINE NOISE LAW: relative entropy to the spine Gibbs law decays at exactly the entropy-production rate, at any frozen amplitudes",
    paper := "SpineNoise.lean; FiniteMarkovThermodynamics" }

open Foundation.Meta in
def node_noise_fluctuation_law : NodeMeta :=
  { decl := ``noise_fluctuation_law, rung := 0, kind := .proven, root := .rooted,
    title := "FLUCTUATION LAW OF THE SPINE NOISE: every uniformized path delivers medium entropy −ΔA_H/T, and E[exp(−Σ)] = 1, at any frozen amplitudes",
    paper := "SpineNoise.lean; FiniteOscillatorFluctuationTheorem" }

open Foundation.Meta in
def node_cyclicNoise_secondLaw : NodeMeta :=
  { decl := ``cyclicNoise_secondLaw, rung := 0, kind := .proven, root := .rooted,
    title := "SECOND LAW OF THE DIFFUSIVE SPINE NOISE: along any master-equation trajectory of the cyclic-grid law, D(q ‖ spine Gibbs) has derivative −σ ≤ 0",
    paper := "SpineNoise.lean; SparseNoisyOscillatorThermodynamics" }

open Foundation.Meta in
def node_gibbsLaw_minimizes_freeEnergy : NodeMeta :=
  { decl := ``gibbsLaw_minimizes_freeEnergy, rung := 0, kind := .proven, root := .rooted,
    title := "GIBBS VARIATIONAL PRINCIPLE ON THE SPINE: at T > 0 the spine Gibbs law minimizes ⟨A_H⟩ − T·S over full-support phase laws",
    paper := "SpineNoise.lean; FiniteNonequilibriumFreeEnergy" }

open Foundation.Meta in
def node_gridGenerator_dyadic_tendsto : NodeMeta :=
  { decl := ``gridGenerator_dyadic_tendsto, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: unit amplitude; fixed configuration; periodic C⁴ observable; generator level only (no process convergence)"],
    title := "THE GRID NOISE LAW CONVERGES TO THE CONTINUUM NOISE LAW (generator, pointwise, dyadic meshes): μ × Σ_i(A_φ,i ∂_i f + T ∂_i² f)",
    paper := "SpineNoise.lean; FinitePeriodicGeneratorConvergence.multivariateThermalGridGenerator_dyadic_tendsto_at_configuration" }

open Foundation.Meta in
def node_pushedGibbsLaw_dyadic_tendsto : NodeMeta :=
  { decl := ``pushedGibbsLaw_dyadic_tendsto, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: unit amplitude; weak convergence of equilibrium laws only"],
    title := "THE GRID GIBBS LAWS OF SPINE A_H CONVERGE WEAKLY TO THE CONTINUUM GIBBS LAW on the phase torus along the dyadic grids",
    paper := "SpineNoise.lean; SparseKuramotoGibbsLimitBinding.dyadicPushedFiniteKuramotoGibbsLaw_tendsto_torusHaarKuramotoGibbsLaw" }

open Foundation.Meta in
def node_fokkerPlanck_gibbs_stationary : NodeMeta :=
  { decl := ``fokkerPlanck_gibbs_stationary, rung := 0, kind := .proven, root := .rooted,
    title := "exp(−A_H/T) IS A STATIONARY SOLUTION OF THE SPINE NOISE LAW'S FOKKER–PLANCK EQUATION: every current vanishes, so Σ_i ∂_i J_i = 0, at any frozen amplitudes",
    paper := "SpineNoise.lean" }

open Foundation.Meta in
def node_canon_probabilityCurrent_eq_zero : NodeMeta :=
  { decl := ``canon_probabilityCurrent_eq_zero, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: symmetric K; no ω, no d"],
    title := "THE CANON-FORM NOISE LAW AT TEMPERATURE T HAS GIBBS DENSITY exp(−A_H/(2T)) (symmetric K, double-sum A_H): zero probability current",
    paper := "SpineNoise.lean; Spine.canonPhaseFlow_symm_eq_half_phaseDrift" }

open Foundation.Meta in
def node_organism_zeroCurrent : NodeMeta :=
  { decl := ``organism_zeroCurrent, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: coupling drift only (real symmetric C ≥ 0); zero current, not normalizability (needs the Stuart–Landau confinement or amp_max)"],
    title := "THE ORGANISM'S NOISE TEMPERATURE IS THE SPINE TEMPERATURE: under drift (K + Kᵀ)w and noise √(2T dt) per real coordinate, exp(−A_H(K)/T) carries zero Cartesian current",
    paper := "SpineNoise.lean; organism_w1.py langevin" }

open Foundation.Meta in
def node_organism_clamped_zeroCurrent : NodeMeta :=
  { decl := ``organism_clamped_zeroCurrent, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: coupling + clamp drift only; h ≥ 0; zero current, not normalizability"],
    title := "THE CLAMPED ORGANISM'S NOISE TEMPERATURE IS THE SPINE TEMPERATURE: under drift (Cw)_k + h_k e^{iψ_k} and noise √(2T dt), exp(−A_H(free + held)/T) carries zero Cartesian current",
    paper := "SpineNoise.lean; SpineDrive.clampCoupling; organism_w1.py langevin" }

open Foundation.Meta in
def node_cyclicNoise_poissonClockedIncrement_le : NodeMeta :=
  { decl := ``cyclicNoise_poissonClockedIncrement_le, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: unit amplitude; β = 1/T > 0; K ≥ 0; no uniform clock-scale bound (the tree's open obligation)"],
    title := "THE DYADIC PROCESS ESTIMATES ARE ABOUT THE SPINE NOISE LAW: Poisson-clocked expected squared-jump variation of the spine diffusive law ≤ frequency·duration·mesh² (transport of DyadicClockedOscillatorBinding)",
    paper := "SpineNoise.lean; DyadicClockedOscillatorBinding.dyadicKuramoto_poissonClockedExpectedSquaredJumpVariation_le" }

end Foundation.Rung0.SpineNoise
