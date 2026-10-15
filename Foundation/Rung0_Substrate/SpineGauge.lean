/-
Rung 0 (substrate) — BOND TWISTS ON THE SPINE: a U(1) gauge connection on the bonds of spine A_H and A_φ.

Decision 2026-10-15 (Michael): the spine gains a bond connection. A TWIST `A : Fin n → Fin n → Real.Angle` puts a
U(1) angle on every ordered pair of sites. Spine A_H becomes
    `twistedEnergy K A s = −Σ_ij K_ij a_i a_j cos(φ_i − φ_j − A_ij)`,
and spine A_φ becomes its gradient flow `twistedPhaseDrift`. Like the rest of the spine these are DEFINITIONS over the
Primitives (`Oscillator`, `Coupling`), not axioms. The claim that a physical substrate obeys them is empirical.
The twist is U(1)-valued (`Real.Angle`), not ℝ-valued: the energy can only see a twist modulo 2π, and this file
keeps that distinction explicit (see `realLift_criterion_strict`).

THE ORGANISM PIECE THIS EXPRESSES (experiments/lm_core/nursery_gate_v0/w1/organism_w1.py `fast_drift`, inherited from
v05/organism.py `drift` and `energy`). The body's complex amplitudes are `w_i = a_i e^{iφ_i}`, its coupling energy is
`−½ Re(w†Cw)`, and its drift contains `f += C w` (`w @ C.T`). Write `C_ij = |C_ij| e^{iθ_ij}`. Then:
* `organism_energy_eq_twistedEnergy`: `−½ Re(w†Cw) = twistedEnergy (|C|/2) (arg C) s` EXACTLY, for EVERY complex C.
  So K = |C|/2 (the factor-2 convention K_Lean = K_runtime/2 of EngineRuntimeBridge) and A = arg C (as a U(1) angle).
* `organism_drift_eq_neg_gradient`: for Hermitian C (`C_ji = conj C_ij`, which v05 `project` enforces), the drift
  `C w` is MINUS the real gradient of that energy in the organism's own Cartesian coordinates: along every direction v,
  `d/dt|₀ H(w + t v) = −Re Σ_k conj(v_k) (Cw)_k`. This kernel-checks the convention `f += C w = −∇H`.
* `organism_drift_polar`: for Hermitian C, `conj(w_k) (Cw)_k = a_k · twistedAmpForce_k + i · twistedPhaseDrift_k`.
  The drift's phase component IS spine twisted A_φ (gradient form). The organism's phase VELOCITY is that divided by
  a_k² (the polar metric of Cartesian descent; standard calculus, not stated as a theorem here), which is the
  Stuart–Landau `a_j/a_k` form that the rooting status notes.
* `organism_angular_drive`: for ANY complex C (Hermitian or not), `Im(conj(w_k) (Cw)_k)` IS the canon-form twisted flow
  `canonTwistedFlow (|C|) (arg C) 0 0 s k`.
The other body terms (the Landau potential `(μ + g|w|² − s|w|⁴)w`, the between-module inhibition `−2λ(·)w`, the
triadic organ, the clamp drive `h e^{iψ}`, the Euler–Maruyama noise and the `amp_max` clipping) are NOT covered here.

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + the GAUGE family; no axioms beyond propext/Classical.choice/
Quot.sound):
* Reductions. `twistedEnergy_zero`, `twistedPhaseDrift_zero`, `canonTwistedFlow_zero`: at A = 0 the twisted laws ARE
  `Spine.energy`, `Spine.phaseDrift`, `Spine.canonPhaseFlow`.
* Gauge. `gauge_invariance`: under `s_i ↦ s_i + χ_i`, `A ↦ A + dχ` the energy, the flow and every closed holonomy are
  unchanged. `twistedEnergy_pureGauge` / `twistedPhaseDrift_pureGauge`: for the pure-gauge twist `A_ij = χ_i − χ_j`
  the twisted law equals the untwisted spine law of the state rotated sitewise by −χ.
* Flow. `twistedPhaseDrift_is_neg_gradient`: at any fixed amplitudes, the Fréchet gradient (in the real phases) of the
  twisted energy is `−twistedPhaseDrift`, for any K ≥ 0 (not necessarily symmetric) and any twist.
  `canonTwistedFlow_symm_eq_half`: for symmetric K and antisymmetric A the canon form is half of it.
* Rooting (unit amplitude). `twistedEnergy_unit_eq_twistedBondEnergy` (BondTwistAlgebra), `twistedEnergy_oneBond_eq_bondH`
  (BondQuadrature, through `SpineCoherenceAscent.bondCoupling` on a one-bond graph), `bondPhase_unit_eq_bondArg`,
  `spineBondPhasor_unit_eq_bondPhasor`, and on the holonomy side `holonomy_coe_eq_finitePathTwistSum`
  (GaugeCycleExactness) and `holonomy_coe_eq_flatHolonomy` (PlaquetteCurvature, abelian part).
* Consequences on rooted objects. `twistedBondEnergy_hasGradientAt` (new: the full gradient of `twistedBondEnergy`
  for a general twist; the tree had a full gradient only for exact twists (GaugeRooting) and single-bond partials
  (BondQuadrature)), `exactTwist_shifted_kuramoto_of_spine` (GaugeRooting's
  pure-gauge theorem re-derived from the spine), `bondH_twist_periodic_of_spine` (GaugeRooting's 2π-periodicity
  re-derived as a consequence of the U(1)-valued spine twist).
* Curvature. `removable_iff_flat`: the twisted energy is gauge-removable (equal, for every coupling and state, to the
  untwisted energy of a sitewise rotated state) IFF the twist has zero diagonal, is antisymmetric, and has zero U(1)
  holonomy on every triangle of distinct sites. `twistedEnergy_flat_realLift` reuses GaugeCycleExactness's explicit
  rooted potential: a flat real lift is removed by it. `realLift_criterion_strict`: the real-lift criterion is
  strictly stronger than spine removability (a real lift with triangle sum 2π is not exact, yet is invisible to the
  spine). `curvatureWitness_not_removable`: GaugeCycleExactness's witness carries spine curvature.

SCOPE (do not round up):
- Finite complete site sets `Fin n`; a twist on every ordered pair. Removability is characterized for the family of
  ALL couplings (`∀ K`), not for a fixed sparse K (where only the twist on the support of K matters).
- Rooting lemmas cover the K ≥ 0 domain only (`Coupling` is NNReal). `twistedBondEnergy` and `bondH` accept signed
  weights; their signed-weight statements (e.g. `twistedWeight_inert`, an antisymmetric weight) are NOT rooted here.
- The spine sees the twist only in U(1). The holonomy rooting lemmas identify only the U(1) image of the tree's real
  path sums; the real lift's winding is not a spine quantity.
- The organism correspondence is for the coupling term `C w` and its energy only, at a fixed configuration.
  `organism_drift_polar` and `organism_drift_eq_neg_gradient` need Hermitian C; `organism_energy_eq_twistedEnergy`
  and `organism_angular_drive` hold for every complex C. Nothing here is about the organism's learning rule for C.

NOT COVERED:
- The noise law, the Stuart–Landau amplitude law and the SU(2) primitive (separate spine extensions, other files).
- Learning the twist (a CLR-type law for A). The amplitude derivative of the twisted energy is identified only through
  the organism's Hermitian Cartesian form (`organism_drift_eq_neg_gradient` + `organism_drift_polar`), not stated
  directly over `State` for non-symmetric K.
- Non-abelian connections (PlaquetteCurvature's so(3) generators, MatrixBond beyond 1×1), the triadic organ (a
  3-body term, not a bond twist), and global flows (existence, convergence) for the twisted dynamics.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.BondTwistAlgebra
import Foundation.Rung0_Substrate.BondQuadrature
import Foundation.Rung0_Substrate.GaugeRooting
import Foundation.Rung0_Substrate.GaugeCycleExactness
import Foundation.Rung0_Substrate.PlaquetteCurvature

namespace Foundation.Rung0.SpineGauge

open Foundation.Rung0 Foundation.Rung0.Spine

variable {n : ℕ}

/-! ## The connection and the twisted laws -/

/-- A U(1) BOND CONNECTION on `n` sites: a twist angle `A_ij ∈ S¹` on every ordered pair `(i, j)`. -/
abbrev Twist (n : ℕ) := Fin n → Fin n → Real.Angle

/-- The gauge-covariant bond phase `φ_i − φ_j − A_ij` (a U(1) angle). -/
noncomputable def bondPhase (A : Twist n) (s : State n) (i j : Fin n) : Real.Angle :=
  (s i).phase - (s j).phase - A i j

/-- **A_H WITH A BOND CONNECTION.** `H_A(θ) = −Σ_ij K_ij a_i a_j cos(φ_i − φ_j − A_ij)`. -/
noncomputable def twistedEnergy (K : Coupling (Fin n)) (A : Twist n) (s : State n) : ℝ :=
  - ∑ i, ∑ j, Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.cos (bondPhase A s i j)

/-- **A_φ WITH A BOND CONNECTION** (gradient form, `−∂H_A/∂φ_k`; see `twistedPhaseDrift_is_neg_gradient`):
`−Σ_j [K_kj a_k a_j sin(φ_k − φ_j − A_kj) − K_jk a_j a_k sin(φ_j − φ_k − A_jk)]`. K need not be symmetric and A need
not be antisymmetric. -/
noncomputable def twistedPhaseDrift (K : Coupling (Fin n)) (A : Twist n) (s : State n) (k : Fin n) : ℝ :=
  - ∑ j, (Kr K k j * ((s k).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.sin (bondPhase A s k j)
        - Kr K j k * ((s j).amp : ℝ) * ((s k).amp : ℝ) * Real.Angle.sin (bondPhase A s j k))

/-- **A_φ WITH A BOND CONNECTION, AS THE CANON WRITES A_φ** (`Spine.canonPhaseFlow` with the twist inside the sine):
`ω_i + Σ_j K_ij a_i a_j sin(φ_j − φ_i + A_ij) + d_i`. Noise is not included. -/
noncomputable def canonTwistedFlow (K : Coupling (Fin n)) (A : Twist n) (ω d : Fin n → ℝ) (s : State n)
    (i : Fin n) : ℝ :=
  ω i + ∑ j, Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.sin ((s j).phase - (s i).phase + A i j)
    + d i

/-- The coupling's force on amplitude k (`−∂H_A/∂a_k` written out; identified with the organism's radial drift in
`organism_drift_polar`). This is a force from the coupling energy, not an amplitude law: the amplitude law is A_a. -/
noncomputable def twistedAmpForce (K : Coupling (Fin n)) (A : Twist n) (s : State n) (k : Fin n) : ℝ :=
  ∑ j, (Kr K k j * ((s j).amp : ℝ) * Real.Angle.cos (bondPhase A s k j)
        + Kr K j k * ((s j).amp : ℝ) * Real.Angle.cos (bondPhase A s j k))

/-! ## Reductions: the untwisted spine -/

/-- **REDUCTION (A_H).** At zero twist the twisted energy IS spine A_H. -/
theorem twistedEnergy_zero (K : Coupling (Fin n)) (s : State n) :
    twistedEnergy K (fun _ _ => 0) s = energy K s := by
  unfold twistedEnergy energy bondPhase
  simp only [sub_zero]

/-- **REDUCTION (A_φ).** At zero twist the twisted flow IS spine A_φ (`phaseDrift`). -/
theorem twistedPhaseDrift_zero (K : Coupling (Fin n)) (s : State n) (k : Fin n) :
    twistedPhaseDrift K (fun _ _ => 0) s k = phaseDrift K s k := by
  unfold twistedPhaseDrift phaseDrift bondPhase
  simp only [sub_zero]
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← neg_sub (s k).phase (s j).phase, Real.Angle.sin_neg]
  ring

/-- **REDUCTION (canon A_φ).** At zero twist the canon-form twisted flow IS `Spine.canonPhaseFlow`. -/
theorem canonTwistedFlow_zero (K : Coupling (Fin n)) (ω d : Fin n → ℝ) (s : State n) (i : Fin n) :
    canonTwistedFlow K (fun _ _ => 0) ω d s i = canonPhaseFlow K ω d s i := by
  simp only [canonTwistedFlow, canonPhaseFlow, add_zero]

/-- The twisted energy is bounded below by `−Σ K_ij a_i a_j` (uses K ≥ 0 and a ≥ 0 from the Primitives). -/
theorem twistedEnergy_ge (K : Coupling (Fin n)) (A : Twist n) (s : State n) :
    -(∑ i, ∑ j, Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ)) ≤ twistedEnergy K A s := by
  unfold twistedEnergy
  rw [neg_le_neg_iff]
  refine Finset.sum_le_sum (fun i _ => Finset.sum_le_sum (fun j _ => ?_))
  have hc : 0 ≤ Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) := by unfold Kr; positivity
  have hcos : Real.Angle.cos (bondPhase A s i j) ≤ 1 := by
    rw [← Real.Angle.cos_toReal]; exact Real.cos_le_one _
  calc Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.cos (bondPhase A s i j)
      ≤ Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * 1 := mul_le_mul_of_nonneg_left hcos hc
    _ = Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) := mul_one _

/-! ## Gauge transformations -/

/-- A local U(1) gauge transformation of the state: rotate oscillator i by `χ_i` (amplitudes unchanged). -/
noncomputable def gaugeRotate (χ : Fin n → Real.Angle) (s : State n) : State n :=
  fun i => ⟨(s i).phase + χ i, (s i).amp⟩

@[simp] theorem gaugeRotate_amp (χ : Fin n → Real.Angle) (s : State n) (i : Fin n) :
    (gaugeRotate χ s i).amp = (s i).amp := rfl

@[simp] theorem gaugeRotate_phase (χ : Fin n → Real.Angle) (s : State n) (i : Fin n) :
    (gaugeRotate χ s i).phase = (s i).phase + χ i := rfl

/-- The pure-gauge (exact) twist `(dχ)_ij = χ_i − χ_j`. -/
noncomputable def pureGauge (χ : Fin n → Real.Angle) : Twist n := fun i j => χ i - χ j

/-- The gauge transformation of a twist: `A ↦ A + dχ`. -/
noncomputable def gaugeTwist (χ : Fin n → Real.Angle) (A : Twist n) : Twist n := fun i j => A i j + pureGauge χ i j

theorem bondPhase_gauge (χ : Fin n → Real.Angle) (A : Twist n) (s : State n) (i j : Fin n) :
    bondPhase (gaugeTwist χ A) (gaugeRotate χ s) i j = bondPhase A s i j := by
  simp only [bondPhase, gaugeTwist, pureGauge, gaugeRotate_phase]
  abel

theorem bondPhase_pureGauge (χ : Fin n → Real.Angle) (s : State n) (i j : Fin n) :
    bondPhase (pureGauge χ) s i j = bondPhase (fun _ _ => 0) (gaugeRotate (-χ) s) i j := by
  simp only [bondPhase, pureGauge, gaugeRotate_phase, Pi.neg_apply]
  abel

theorem twistedEnergy_gauge (K : Coupling (Fin n)) (χ : Fin n → Real.Angle) (A : Twist n) (s : State n) :
    twistedEnergy K (gaugeTwist χ A) (gaugeRotate χ s) = twistedEnergy K A s := by
  simp only [twistedEnergy, bondPhase_gauge, gaugeRotate_amp]

theorem twistedPhaseDrift_gauge (K : Coupling (Fin n)) (χ : Fin n → Real.Angle) (A : Twist n) (s : State n)
    (k : Fin n) :
    twistedPhaseDrift K (gaugeTwist χ A) (gaugeRotate χ s) k = twistedPhaseDrift K A s k := by
  simp only [twistedPhaseDrift, bondPhase_gauge, gaugeRotate_amp]

/-- **PURE GAUGE IS REMOVABLE (A_H).** For `A_ij = χ_i − χ_j` the twisted energy equals spine A_H of the state rotated
sitewise by `−χ`. -/
theorem twistedEnergy_pureGauge (K : Coupling (Fin n)) (χ : Fin n → Real.Angle) (s : State n) :
    twistedEnergy K (pureGauge χ) s = energy K (gaugeRotate (-χ) s) := by
  rw [← twistedEnergy_zero]
  simp only [twistedEnergy, bondPhase_pureGauge, gaugeRotate_amp]

/-- **PURE GAUGE IS REMOVABLE (A_φ).** For `A_ij = χ_i − χ_j` the twisted flow equals spine A_φ of the state rotated
sitewise by `−χ`. -/
theorem twistedPhaseDrift_pureGauge (K : Coupling (Fin n)) (χ : Fin n → Real.Angle) (s : State n) (k : Fin n) :
    twistedPhaseDrift K (pureGauge χ) s k = phaseDrift K (gaugeRotate (-χ) s) k := by
  rw [← twistedPhaseDrift_zero]
  simp only [twistedPhaseDrift, bondPhase_pureGauge, gaugeRotate_amp]

/-! ## The twisted flow is the gradient flow of the twisted energy -/

/-- A state from real phases and amplitudes. -/
noncomputable def polarState (φ : Fin n → ℝ) (a : Fin n → NNReal) : State n :=
  fun i => ⟨(φ i : Real.Angle), a i⟩

theorem polarState_one (φ : Fin n → ℝ) : polarState φ 1 = unitState φ := rfl

/-- The Euclidean gradient field (in the phases, at fixed amplitudes `a`) of the twisted energy. -/
noncomputable def twistedGrad (K : Coupling (Fin n)) (A : Twist n) (a : Fin n → NNReal)
    (φ : EuclideanSpace ℝ (Fin n)) : EuclideanSpace ℝ (Fin n) :=
  ∑ i, ∑ j, (Kr K i j * (a i : ℝ) * (a j : ℝ) * Real.Angle.sin (bondPhase A (polarState (fun l => φ l) a) i j)) •
    (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ))

theorem bondPhase_polar (A : Twist n) (φ : Fin n → ℝ) (a : Fin n → NNReal) (i j : Fin n) :
    bondPhase A (polarState φ a) i j = ((φ i - φ j - (A i j).toReal : ℝ) : Real.Angle) := by
  rw [bondPhase, polarState, polarState, Real.Angle.coe_sub, Real.Angle.coe_sub, Real.Angle.coe_toReal]

open InnerProductSpace in
/-- The twisted energy, as a function of the real phases at fixed amplitudes, has gradient `twistedGrad`. -/
theorem twistedEnergy_hasGradientAt (K : Coupling (Fin n)) (A : Twist n) (a : Fin n → NNReal)
    (φ : EuclideanSpace ℝ (Fin n)) :
    HasGradientAt (fun ψ : EuclideanSpace ℝ (Fin n) => twistedEnergy K A (polarState (fun l => ψ l) a))
      (twistedGrad K A a φ) φ := by
  have hfun : (fun ψ : EuclideanSpace ℝ (Fin n) => twistedEnergy K A (polarState (fun l => ψ l) a))
      = fun ψ => - ∑ i, ∑ j, (Kr K i j * (a i : ℝ) * (a j : ℝ)) * Real.cos (ψ i - ψ j - (A i j).toReal) := by
    funext ψ
    unfold twistedEnergy
    simp only [bondPhase_polar, Real.Angle.cos_coe]
    rfl
  rw [hfun, hasGradientAt_iff_hasFDerivAt]
  have hbuild : HasFDerivAt
      (fun ψ : EuclideanSpace ℝ (Fin n) =>
        - ∑ i, ∑ j, (Kr K i j * (a i : ℝ) * (a j : ℝ)) * Real.cos (ψ i - ψ j - (A i j).toReal))
      (-(∑ i : Fin n, ∑ j : Fin n,
          (Kr K i j * (a i : ℝ) * (a j : ℝ)) • ((-Real.sin (φ i - φ j - (A i j).toReal)) •
            ((EuclideanSpace.proj i : StrongDual ℝ (EuclideanSpace ℝ (Fin n))) - EuclideanSpace.proj j)))) φ := by
    apply HasFDerivAt.neg
    refine HasFDerivAt.fun_sum (fun i _ => HasFDerivAt.fun_sum (fun j _ => ?_))
    exact (((((PiLp.hasFDerivAt_apply (𝕜 := ℝ) (f := φ) (i := i))).sub
      (PiLp.hasFDerivAt_apply (𝕜 := ℝ) (f := φ) (i := j))).sub_const ((A i j).toReal)).cos).const_smul
        (Kr K i j * (a i : ℝ) * (a j : ℝ))
  have heq : (toDual ℝ (EuclideanSpace ℝ (Fin n))) (twistedGrad K A a φ)
      = -(∑ i : Fin n, ∑ j : Fin n,
          (Kr K i j * (a i : ℝ) * (a j : ℝ)) • ((-Real.sin (φ i - φ j - (A i j).toReal)) •
            ((EuclideanSpace.proj i : StrongDual ℝ (EuclideanSpace ℝ (Fin n))) - EuclideanSpace.proj j))) := by
    ext w
    simp only [twistedGrad, bondPhase_polar, Real.Angle.sin_coe, toDual_apply_apply, sum_inner,
      real_inner_smul_left, inner_sub_left,
      EuclideanSpace.inner_single_left, map_one, one_mul, ContinuousLinearMap.neg_apply,
      ContinuousLinearMap.coe_sum', Finset.sum_apply, ContinuousLinearMap.smul_apply,
      ContinuousLinearMap.sub_apply, EuclideanSpace.coe_proj, smul_eq_mul]
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    ring
  rw [heq]; exact hbuild

/-- The k-th component of the gradient is `−twistedPhaseDrift_k`. -/
theorem twistedGrad_apply (K : Coupling (Fin n)) (A : Twist n) (a : Fin n → NNReal)
    (φ : EuclideanSpace ℝ (Fin n)) (k : Fin n) :
    twistedGrad K A a φ k = -(twistedPhaseDrift K A (polarState (fun l => φ l) a) k) := by
  classical
  simp [twistedGrad, twistedPhaseDrift, polarState]
  simp_rw [mul_sub, Finset.sum_sub_distrib]
  simp only [Pi.single_apply]
  simp

/-- **TWISTED A_φ IS THE GRADIENT FLOW OF TWISTED A_H.** At any fixed amplitudes, the gradient of the twisted energy
in the real phases is the vector `−twistedPhaseDrift`. Holds for any K ≥ 0 (not necessarily symmetric) and any
twist. -/
theorem twistedPhaseDrift_is_neg_gradient (K : Coupling (Fin n)) (A : Twist n) (a : Fin n → NNReal)
    (φ : EuclideanSpace ℝ (Fin n)) :
    HasGradientAt (fun ψ : EuclideanSpace ℝ (Fin n) => twistedEnergy K A (polarState (fun l => ψ l) a))
      (WithLp.toLp 2 (fun k => -(twistedPhaseDrift K A (polarState (fun l => φ l) a) k))) φ := by
  have h := twistedEnergy_hasGradientAt K A a φ
  convert h using 1
  ext k
  rw [twistedGrad_apply]

theorem bondPhase_antisymm (A : Twist n) (hA : ∀ i j, A j i = -A i j) (s : State n) (i j : Fin n) :
    bondPhase A s j i = -bondPhase A s i j := by
  simp only [bondPhase, hA i j]
  abel

/-- **RECIPROCITY.** For symmetric K and antisymmetric A each bond term is symmetric under i ↔ j (spine form of
`twistedBondEnergy_summand_symm`). -/
theorem twistedEnergy_summand_symm (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i) (A : Twist n)
    (hA : ∀ i j, A j i = -A i j) (s : State n) (i j : Fin n) :
    Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.cos (bondPhase A s i j)
      = Kr K j i * ((s j).amp : ℝ) * ((s i).amp : ℝ) * Real.Angle.cos (bondPhase A s j i) := by
  rw [bondPhase_antisymm A hA s i j, Real.Angle.cos_neg, Kr, Kr, hK i j]
  ring

/-- **THE FACTOR 2.** For symmetric K and antisymmetric A, the canon-form twisted flow (no ω, no d) is half the
gradient flow (the twisted form of `Spine.canonPhaseFlow_symm_eq_half_phaseDrift`). -/
theorem canonTwistedFlow_symm_eq_half (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i) (A : Twist n)
    (hA : ∀ i j, A j i = -A i j) (s : State n) (i : Fin n) :
    canonTwistedFlow K A 0 0 s i = twistedPhaseDrift K A s i / 2 := by
  unfold canonTwistedFlow twistedPhaseDrift
  simp only [Pi.zero_apply, zero_add, add_zero]
  rw [neg_div, Finset.sum_div, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [bondPhase_antisymm A hA s i j, Real.Angle.sin_neg,
    show (s j).phase - (s i).phase + A i j = -bondPhase A s i j by simp only [bondPhase]; abel,
    Real.Angle.sin_neg, Kr, Kr, hK j i]
  ring

/-! ## Rooting the GAUGE family -/

/-- **ROOTING `twistedBondEnergy` (BondTwistAlgebra).** At unit amplitude, with a real-lift twist `Δ` read in U(1),
the twisted spine energy IS `twistedBondEnergy (Kr K) Δ φ`. -/
theorem twistedEnergy_unit_eq_twistedBondEnergy (K : Coupling (Fin n)) (Δ : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) :
    twistedEnergy K (fun i j => (Δ i j : Real.Angle)) (unitState (fun i => φ i)) = twistedBondEnergy (Kr K) Δ φ := by
  unfold twistedEnergy twistedBondEnergy bondPhase unitState
  congr 1
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
  rw [← Real.Angle.coe_sub, ← Real.Angle.coe_sub, Real.Angle.cos_coe]
  simp

/-- The one-bond graph on two sites: bond 0 joins site 0 to site 1. -/
def oneBond : JointCoherenceAscent.BondGraph 2 1 := ⟨fun _ => 0, fun _ => 1⟩

/-- **ROOTING `bondH` (BondQuadrature).** On the one-bond graph (`SpineCoherenceAscent.bondCoupling`, strength k ≥ 0)
at unit amplitude, the twisted spine energy IS `bondH k δ θi θj = −k cos(θi − θj − δ)`, for any twist with
`A 0 1 = δ` (the twist off the bond is irrelevant). -/
theorem twistedEnergy_oneBond_eq_bondH (k : NNReal) (A : Twist 2) (δ : ℝ) (hA : A 0 1 = δ) (θi θj : ℝ) :
    twistedEnergy (SpineCoherenceAscent.bondCoupling oneBond (fun _ => k)) A (unitState ![θi, θj])
      = bondH k δ θi θj := by
  simp only [twistedEnergy, bondH, Kr, SpineCoherenceAscent.bondCoupling, oneBond, bondPhase, unitState,
    Fin.sum_univ_two, Fin.sum_univ_one, hA]
  simp only [← Real.Angle.coe_sub, Real.Angle.cos_coe]
  simp

/-- **ROOTING `bondArg` (BondQuadrature).** At unit amplitude the spine bond phase IS `bondArg`, read in U(1). -/
theorem bondPhase_unit_eq_bondArg (Δ : Fin n → Fin n → ℝ) (φ : Fin n → ℝ) (i j : Fin n) :
    bondPhase (fun i j => (Δ i j : Real.Angle)) (unitState φ) i j = (bondArg (Δ i j) (φ i) (φ j) : Real.Angle) := by
  simp only [bondPhase, unitState, bondArg, Real.Angle.coe_sub]

/-- The spine's unit bond phasor `e^{i(φ_i − φ_j − A_ij)}`. -/
noncomputable def spineBondPhasor (A : Twist n) (s : State n) (i j : Fin n) : ℂ :=
  ((bondPhase A s i j).toCircle : ℂ)

theorem re_toCircle (θ : Real.Angle) : ((θ.toCircle : ℂ)).re = Real.Angle.cos θ := by
  rw [Real.Angle.coe_toCircle]; simp

theorem im_toCircle (θ : Real.Angle) : ((θ.toCircle : ℂ)).im = Real.Angle.sin θ := by
  rw [Real.Angle.coe_toCircle]; simp

/-- **ROOTING `bondPhasor` (BondQuadrature).** At unit amplitude the spine's bond phasor IS `bondPhasor`. -/
theorem spineBondPhasor_unit_eq_bondPhasor (Δ : Fin n → Fin n → ℝ) (φ : Fin n → ℝ) (i j : Fin n) :
    spineBondPhasor (fun i j => (Δ i j : Real.Angle)) (unitState φ) i j = bondPhasor (Δ i j) (φ i) (φ j) := by
  rw [spineBondPhasor, bondPhase_unit_eq_bondArg, Real.Angle.toCircle_coe, bondPhasor_eq_circle_exp]

/-- The twisted energy in phasor form: each bond reads the real part of its unit phasor. -/
theorem twistedEnergy_eq_phasor (K : Coupling (Fin n)) (A : Twist n) (s : State n) :
    twistedEnergy K A s
      = - ∑ i, ∑ j, Kr K i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) * (spineBondPhasor A s i j).re := by
  simp only [twistedEnergy, spineBondPhasor, re_toCircle]

/-- **NEW ON A ROOTED OBJECT: the general-twist gradient of `twistedBondEnergy`.** For any real-lift twist (not only
exact ones, which GaugeRooting covers), `twistedBondEnergy (Kr K) Δ` has gradient `twistedGrad K Δ 1 φ`, whose
components are `−twistedPhaseDrift` at unit amplitude. -/
theorem twistedBondEnergy_hasGradientAt (K : Coupling (Fin n)) (Δ : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) :
    HasGradientAt (twistedBondEnergy (Kr K) Δ) (twistedGrad K (fun i j => (Δ i j : Real.Angle)) 1 φ) φ := by
  have h := twistedEnergy_hasGradientAt K (fun i j => (Δ i j : Real.Angle)) 1 φ
  have hfun : (fun ψ : EuclideanSpace ℝ (Fin n) =>
      twistedEnergy K (fun i j => (Δ i j : Real.Angle)) (polarState (fun l => ψ l) 1))
        = twistedBondEnergy (Kr K) Δ := by
    funext ψ
    rw [polarState_one, twistedEnergy_unit_eq_twistedBondEnergy]
  rwa [hfun] at h

/-- At unit amplitude, twisted spine A_φ IS minus the gradient of `twistedBondEnergy`. -/
theorem twistedPhaseDrift_unit_eq_neg_grad (K : Coupling (Fin n)) (Δ : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) (k : Fin n) :
    twistedPhaseDrift K (fun i j => (Δ i j : Real.Angle)) (unitState (fun l => φ l)) k
      = -(twistedGrad K (fun i j => (Δ i j : Real.Angle)) 1 φ k) := by
  rw [twistedGrad_apply, polarState_one, neg_neg]

/-- At zero twist and unit amplitude, the twisted gradient IS `kuramotoGrad`. -/
theorem twistedGrad_zero_unit (K : Coupling (Fin n)) (φ : EuclideanSpace ℝ (Fin n)) :
    twistedGrad K (fun _ _ => 0) 1 φ = kuramotoGrad (Kr K) φ := by
  unfold twistedGrad kuramotoGrad
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
  congr 1
  simp only [bondPhase_polar, Real.Angle.toReal_zero, sub_zero, Real.Angle.sin_coe, Pi.one_apply,
    NNReal.coe_one, mul_one]

/-- **GaugeRooting's pure-gauge theorem, re-derived from the spine** (on the K ≥ 0 domain): the exact-twist
`twistedBondEnergy` is `kuramotoEnergy` at the translated phases. Proof: rooting lemma + `twistedEnergy_pureGauge` +
`Spine.energy_unit_eq_kuramoto`, without using GaugeRooting. -/
theorem exactTwist_shifted_kuramoto_of_spine (K : Coupling (Fin n)) (χ φ : EuclideanSpace ℝ (Fin n)) :
    twistedBondEnergy (Kr K) (fun i j => χ i - χ j) φ = kuramotoEnergy (Kr K) (φ - χ) := by
  rw [← twistedEnergy_unit_eq_twistedBondEnergy, ← energy_unit_eq_kuramoto]
  have hA : (fun i j => (((χ i - χ j : ℝ)) : Real.Angle)) = pureGauge (fun i => ((χ i : ℝ) : Real.Angle)) := by
    funext i j
    simp only [pureGauge, Real.Angle.coe_sub]
  rw [hA, twistedEnergy_pureGauge]
  congr 1

/-- **GaugeRooting's 2π-periodicity of `bondH`, re-derived from the spine** (k ≥ 0): the spine twist lives in U(1),
so `δ` and `δ + 2π` are the same twist and the rooted one-bond energy cannot tell them apart. -/
theorem bondH_twist_periodic_of_spine (k : NNReal) (δ θi θj : ℝ) :
    bondH k (δ + 2 * Real.pi) θi θj = bondH k δ θi θj := by
  rw [← twistedEnergy_oneBond_eq_bondH k (fun _ _ => ((δ + 2 * Real.pi : ℝ) : Real.Angle)) (δ + 2 * Real.pi) rfl θi θj,
    ← twistedEnergy_oneBond_eq_bondH k (fun _ _ => (δ : Real.Angle)) δ rfl θi θj]
  congr 1
  funext i j
  rw [Real.Angle.coe_add, Real.Angle.coe_two_pi, add_zero]

/-! ## The organism's complex coupling -/

/-- The organism's complex amplitude of an oscillator: `w = a e^{iφ}`. -/
noncomputable def toComplex (o : Oscillator) : ℂ := ((o.amp : ℝ) : ℂ) * (o.phase.toCircle : ℂ)

theorem toComplex_polar (φ : ℝ) (a : NNReal) :
    toComplex ⟨(φ : Real.Angle), a⟩ = ((a : ℝ) : ℂ) * Complex.exp (φ * Complex.I) := by
  simp [toComplex, Real.Angle.toCircle_coe, Circle.coe_exp]

/-- The oscillator of a complex amplitude: phase `arg w`, amplitude `|w|`. -/
noncomputable def ofComplex (w : ℂ) : Oscillator := ⟨(w.arg : Real.Angle), ‖w‖₊⟩

theorem toComplex_ofComplex (w : ℂ) : toComplex (ofComplex w) = w := by
  simp only [toComplex, ofComplex, Real.Angle.toCircle_coe, Circle.coe_exp, coe_nnnorm]
  exact Complex.norm_mul_exp_arg_mul_I w

/-- The spine coupling of a complex coupling matrix: `K_ij = |C_ij|/2`. -/
noncomputable def complexCoupling (C : Fin n → Fin n → ℂ) : Coupling (Fin n) := fun i j => ‖C i j‖₊ / 2

/-- The spine connection of a complex coupling matrix: `A_ij = arg C_ij` (in U(1)). -/
noncomputable def complexTwist (C : Fin n → Fin n → ℂ) : Twist n := fun i j => ((C i j).arg : Real.Angle)

/-- One organism bond term: `conj(w_i) c w_j = |c| a_i a_j e^{−i(φ_i − φ_j − arg c)}`. -/
theorem bond_term (c : ℂ) (oi oj : Oscillator) :
    (starRingEnd ℂ) (toComplex oi) * c * toComplex oj
      = ((‖c‖ * (oi.amp : ℝ) * (oj.amp : ℝ) : ℝ) : ℂ)
          * ((-(oi.phase - oj.phase - (c.arg : Real.Angle))).toCircle : ℂ) := by
  have h1 : (starRingEnd ℂ) ((oi.phase.toCircle : ℂ)) = ((-oi.phase).toCircle : ℂ) := by
    rw [Real.Angle.toCircle_neg, Circle.coe_inv_eq_conj]
  have h2 : c = (‖c‖ : ℂ) * (((c.arg : Real.Angle)).toCircle : ℂ) := by
    rw [Real.Angle.toCircle_coe, Circle.coe_exp, Complex.norm_mul_exp_arg_mul_I]
  have h3 : ((-(oi.phase - oj.phase - (c.arg : Real.Angle))).toCircle : ℂ)
      = ((-oi.phase).toCircle : ℂ) * ((c.arg : Real.Angle).toCircle : ℂ) * (oj.phase.toCircle : ℂ) := by
    rw [show -(oi.phase - oj.phase - (c.arg : Real.Angle)) = -oi.phase + (c.arg : Real.Angle) + oj.phase by abel]
    simp only [Real.Angle.toCircle_add, Circle.coe_mul]
  rw [h3]
  unfold toComplex
  rw [map_mul, Complex.conj_ofReal, h1]
  conv_lhs => rw [h2]
  push_cast
  ring

theorem bond_term_state (C : Fin n → Fin n → ℂ) (s : State n) (i j : Fin n) :
    (starRingEnd ℂ) (toComplex (s i)) * C i j * toComplex (s j)
      = ((‖C i j‖ * ((s i).amp : ℝ) * ((s j).amp : ℝ) : ℝ) : ℂ)
          * ((-(bondPhase (complexTwist C) s i j)).toCircle : ℂ) :=
  bond_term (C i j) (s i) (s j)

/-- **THE ORGANISM'S COUPLING ENERGY IS TWISTED SPINE A_H.** For EVERY complex coupling matrix C and every state
(`w_i = a_i e^{iφ_i}`): `−½ Re(w†Cw) = twistedEnergy (|C|/2) (arg C) s`. -/
theorem organism_energy_eq_twistedEnergy (C : Fin n → Fin n → ℂ) (s : State n) :
    -(1 / 2 : ℝ) * (∑ i, ∑ j, (starRingEnd ℂ) (toComplex (s i)) * C i j * toComplex (s j)).re
      = twistedEnergy (complexCoupling C) (complexTwist C) s := by
  simp only [bond_term_state, Complex.re_sum, Complex.re_ofReal_mul, re_toCircle, Real.Angle.cos_neg]
  unfold twistedEnergy
  rw [neg_mul, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp only [Kr, complexCoupling, NNReal.coe_div, coe_nnnorm]
  push_cast
  ring

/-- A Hermitian coupling gives an antisymmetric connection (in U(1); `arg (conj z) = −arg z` mod 2π). -/
theorem complexTwist_herm (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j)) (i j : Fin n) :
    complexTwist C j i = -complexTwist C i j := by
  simp only [complexTwist, hC i j, Complex.arg_conj_coe_angle]

/-- A Hermitian coupling gives a symmetric spine coupling. -/
theorem complexCoupling_herm (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j)) (i j : Fin n) :
    complexCoupling C j i = complexCoupling C i j := by
  simp only [complexCoupling, hC i j, RCLike.nnnorm_conj]

theorem organism_drift_im (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (s : State n) (k : Fin n) :
    ((starRingEnd ℂ) (toComplex (s k)) * ∑ j, C k j * toComplex (s j)).im
      = twistedPhaseDrift (complexCoupling C) (complexTwist C) s k := by
  rw [Finset.mul_sum, Complex.im_sum]
  unfold twistedPhaseDrift
  rw [← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← mul_assoc, bond_term_state, Complex.im_ofReal_mul, im_toCircle, Real.Angle.sin_neg,
    bondPhase_antisymm _ (complexTwist_herm C hC) s k j, Real.Angle.sin_neg]
  have hn : ‖C j k‖ = ‖C k j‖ := by rw [hC k j, Complex.norm_conj]
  simp only [Kr, complexCoupling, NNReal.coe_div, coe_nnnorm, hn]
  push_cast
  ring

theorem organism_drift_re (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (s : State n) (k : Fin n) :
    ((starRingEnd ℂ) (toComplex (s k)) * ∑ j, C k j * toComplex (s j)).re
      = ((s k).amp : ℝ) * twistedAmpForce (complexCoupling C) (complexTwist C) s k := by
  rw [Finset.mul_sum, Complex.re_sum]
  unfold twistedAmpForce
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← mul_assoc, bond_term_state, Complex.re_ofReal_mul, re_toCircle, Real.Angle.cos_neg,
    bondPhase_antisymm _ (complexTwist_herm C hC) s k j, Real.Angle.cos_neg]
  have hn : ‖C j k‖ = ‖C k j‖ := by rw [hC k j, Complex.norm_conj]
  simp only [Kr, complexCoupling, NNReal.coe_div, coe_nnnorm, hn]
  push_cast
  ring

/-- **THE ORGANISM'S COUPLING DRIFT IN SPINE TERMS.** For Hermitian C, the coupling drift `(Cw)_k`, read against
`w_k`, splits EXACTLY into the twisted spine laws: `conj(w_k) (Cw)_k = a_k · twistedAmpForce_k + i · twistedPhaseDrift_k`
with K = |C|/2, A = arg C. Its imaginary part `a_k² φ̇_k` is twisted A_φ in gradient form. -/
theorem organism_drift_polar (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (s : State n) (k : Fin n) :
    (starRingEnd ℂ) (toComplex (s k)) * ∑ j, C k j * toComplex (s j)
      = ((((s k).amp : ℝ) * twistedAmpForce (complexCoupling C) (complexTwist C) s k : ℝ) : ℂ)
        + ((twistedPhaseDrift (complexCoupling C) (complexTwist C) s k : ℝ) : ℂ) * Complex.I := by
  apply Complex.ext
  · rw [organism_drift_re C hC]; simp
  · rw [organism_drift_im C hC]; simp

/-- **THE ORGANISM'S ANGULAR DRIVE IS CANON TWISTED A_φ.** For ANY complex C (Hermitian or not, so directed couplings
included), `Im(conj(w_k) (Cw)_k) = canonTwistedFlow (|C|) (arg C) 0 0 s k`. -/
theorem organism_angular_drive (C : Fin n → Fin n → ℂ) (s : State n) (k : Fin n) :
    ((starRingEnd ℂ) (toComplex (s k)) * ∑ j, C k j * toComplex (s j)).im
      = canonTwistedFlow (fun i j => ‖C i j‖₊) (complexTwist C) 0 0 s k := by
  rw [Finset.mul_sum, Complex.im_sum]
  unfold canonTwistedFlow
  simp only [Pi.zero_apply, zero_add, add_zero]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← mul_assoc, bond_term_state, Complex.im_ofReal_mul, im_toCircle,
    show (s j).phase - (s k).phase + complexTwist C k j = -bondPhase (complexTwist C) s k j by
      simp only [bondPhase]; abel]
  simp only [Kr, coe_nnnorm]

/-! ## The organism's drift is minus the real gradient of the twisted energy -/

/-- The organism's coupling energy in its own Cartesian coordinates: `−½ Re(w†Cw)` (v05 `energy`, coupling term). -/
noncomputable def cartesianEnergy (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) : ℝ :=
  -(1 / 2 : ℝ) * (∑ i, ∑ j, (starRingEnd ℂ) (w i) * C i j * w j).re

/-- **ROOTING THE ORGANISM'S ENERGY.** At every Cartesian configuration, `cartesianEnergy C w` IS the twisted spine
energy (K = |C|/2, A = arg C) of the oscillators `(arg w_i, |w_i|)`. -/
theorem cartesianEnergy_eq_twistedEnergy (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) :
    cartesianEnergy C w = twistedEnergy (complexCoupling C) (complexTwist C) (fun i => ofComplex (w i)) := by
  rw [← organism_energy_eq_twistedEnergy]
  simp only [toComplex_ofComplex]
  rfl

theorem cartesianEnergy_line (C : Fin n → Fin n → ℂ) (w v : Fin n → ℂ) (t : ℝ) :
    cartesianEnergy C (fun i => w i + (t : ℂ) * v i)
      = cartesianEnergy C w
        + t * (-(1 / 2 : ℝ) * (∑ i, ∑ j, ((starRingEnd ℂ) (v i) * C i j * w j
            + (starRingEnd ℂ) (w i) * C i j * v j)).re)
        + t ^ 2 * cartesianEnergy C v := by
  have hsum : (∑ i, ∑ j, (starRingEnd ℂ) (w i + (t : ℂ) * v i) * C i j * (w j + (t : ℂ) * v j))
      = (∑ i, ∑ j, (starRingEnd ℂ) (w i) * C i j * w j)
        + (t : ℂ) * (∑ i, ∑ j, ((starRingEnd ℂ) (v i) * C i j * w j + (starRingEnd ℂ) (w i) * C i j * v j))
        + ((t ^ 2 : ℝ) : ℂ) * (∑ i, ∑ j, (starRingEnd ℂ) (v i) * C i j * v j) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    simp only [map_add, map_mul, Complex.conj_ofReal]
    push_cast
    ring
  unfold cartesianEnergy
  beta_reduce
  rw [hsum, Complex.add_re, Complex.add_re, Complex.re_ofReal_mul, Complex.re_ofReal_mul]
  ring

/-- For Hermitian C the real directional derivative of `−½ Re(w†Cw)` along v is `−Re ⟨v, Cw⟩`. -/
theorem cartesianEnergy_hasDerivAt_line (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (w v : Fin n → ℂ) :
    HasDerivAt (fun t : ℝ => cartesianEnergy C (fun i => w i + (t : ℂ) * v i))
      (-(∑ k, (starRingEnd ℂ) (v k) * ∑ j, C k j * w j).re) 0 := by
  set Q : ℝ := -(1 / 2 : ℝ) * (∑ i, ∑ j, ((starRingEnd ℂ) (v i) * C i j * w j
      + (starRingEnd ℂ) (w i) * C i j * v j)).re with hQ
  have hpoly : (fun t : ℝ => cartesianEnergy C (fun i => w i + (t : ℂ) * v i))
      = fun t : ℝ => cartesianEnergy C w + t * Q + t ^ 2 * cartesianEnergy C v := by
    funext t; exact cartesianEnergy_line C w v t
  have hd : HasDerivAt (fun t : ℝ => cartesianEnergy C w + t * Q + t ^ 2 * cartesianEnergy C v) Q 0 := by
    have h1 := (((hasDerivAt_id (0 : ℝ)).mul_const Q).const_add (cartesianEnergy C w)).add
      ((hasDerivAt_pow 2 (0 : ℝ)).mul_const (cartesianEnergy C v))
    convert h1 using 1
    simp
  rw [hpoly]
  convert hd using 1
  have hconj : (∑ i, ∑ j, (starRingEnd ℂ) (w i) * C i j * v j)
      = (starRingEnd ℂ) (∑ i, ∑ j, (starRingEnd ℂ) (v i) * C i j * w j) := by
    simp_rw [map_sum, map_mul, Complex.conj_conj, ← hC]
    conv_rhs => rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
    ring
  have hfirst : (∑ k, (starRingEnd ℂ) (v k) * ∑ j, C k j * w j)
      = ∑ i, ∑ j, (starRingEnd ℂ) (v i) * C i j * w j := by
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    ring
  rw [hQ, hfirst]
  simp only [Finset.sum_add_distrib, Complex.add_re]
  rw [hconj, Complex.conj_re]
  ring

/-- **THE ORGANISM'S DRIFT `C w` IS MINUS THE REAL GRADIENT OF TWISTED SPINE A_H.** For Hermitian C, along every
Cartesian direction v, the derivative of the twisted spine energy (K = |C|/2, A = arg C) of the oscillators of
`w + t v` is `−Re Σ_k conj(v_k) (Cw)_k = −⟨v, Cw⟩_ℝ`. So `f = C w = −∇_ℝ H`, the convention of v05 `drift`. -/
theorem organism_drift_eq_neg_gradient (C : Fin n → Fin n → ℂ) (hC : ∀ i j, C j i = (starRingEnd ℂ) (C i j))
    (w v : Fin n → ℂ) :
    HasDerivAt
      (fun t : ℝ => twistedEnergy (complexCoupling C) (complexTwist C) (fun i => ofComplex (w i + (t : ℂ) * v i)))
      (-(∑ k, (starRingEnd ℂ) (v k) * ∑ j, C k j * w j).re) 0 := by
  have hfun : (fun t : ℝ =>
      twistedEnergy (complexCoupling C) (complexTwist C) (fun i => ofComplex (w i + (t : ℂ) * v i)))
        = fun t : ℝ => cartesianEnergy C (fun i => w i + (t : ℂ) * v i) := by
    funext t; rw [cartesianEnergy_eq_twistedEnergy]
  rw [hfun]
  exact cartesianEnergy_hasDerivAt_line C hC w v

/-! ## Holonomy and curvature -/

/-- The holonomy of a twist along the first `m` steps of a vertex walk `v`: `Σ_{k<m} A(v_k, v_{k+1}) ∈ U(1)`. -/
noncomputable def holonomy (A : Twist n) (v : ℕ → Fin n) (m : ℕ) : Real.Angle :=
  ∑ k ∈ Finset.range m, A (v k) (v (k + 1))

theorem holonomy_gaugeTwist (χ : Fin n → Real.Angle) (A : Twist n) (v : ℕ → Fin n) (m : ℕ) :
    holonomy (gaugeTwist χ A) v m = holonomy A v m + (χ (v 0) - χ (v m)) := by
  simp only [holonomy, gaugeTwist, pureGauge, Finset.sum_add_distrib, Finset.sum_range_sub']

/-- **GAUGE INVARIANCE.** A gauge transformation (`s_i ↦ s_i + χ_i`, `A ↦ A + dχ`) leaves the twisted energy, the
twisted flow at every site, and the holonomy of every closed walk unchanged. -/
theorem gauge_invariance (K : Coupling (Fin n)) (χ : Fin n → Real.Angle) (A : Twist n) (s : State n)
    (v : ℕ → Fin n) (m : ℕ) (hclosed : v m = v 0) :
    twistedEnergy K (gaugeTwist χ A) (gaugeRotate χ s) = twistedEnergy K A s ∧
    (∀ k, twistedPhaseDrift K (gaugeTwist χ A) (gaugeRotate χ s) k = twistedPhaseDrift K A s k) ∧
    holonomy (gaugeTwist χ A) v m = holonomy A v m := by
  refine ⟨twistedEnergy_gauge K χ A s, fun k => twistedPhaseDrift_gauge K χ A s k, ?_⟩
  rw [holonomy_gaugeTwist, hclosed, sub_self, add_zero]

/-- A pure-gauge twist has zero holonomy on every closed walk. -/
theorem holonomy_pureGauge (χ : Fin n → Real.Angle) (v : ℕ → Fin n) (m : ℕ) (hclosed : v m = v 0) :
    holonomy (pureGauge χ) v m = 0 := by
  simp only [holonomy, pureGauge, Finset.sum_range_sub', hclosed, sub_self]

/-- Holonomy is additive under concatenation of walks (the U(1) form of `flatHolonomy_append`). -/
theorem holonomy_append (A : Twist n) (v : ℕ → Fin n) (m₁ m₂ : ℕ) :
    holonomy A v (m₁ + m₂) = holonomy A v m₁ + holonomy A (fun k => v (m₁ + k)) m₂ := by
  simp only [holonomy, Finset.sum_range_add]
  rfl

/-- **ROOTING `finitePathTwistSum` (GaugeCycleExactness).** The spine holonomy of a real-lift twist read in U(1) IS the
U(1) image of the real path sum. -/
theorem holonomy_coe_eq_finitePathTwistSum (Δ : Fin n → Fin n → ℝ) (v : ℕ → Fin n) (m : ℕ) :
    holonomy (fun i j => (Δ i j : Real.Angle)) v m = (finitePathTwistSum Δ v m : Real.Angle) := by
  unfold holonomy finitePathTwistSum
  rw [← Real.Angle.coe_coeHom, map_sum]

theorem finitePathTwistSum_eq_flatHolonomy (Δ : Fin n → Fin n → ℝ) (v : ℕ → Fin n) (m : ℕ) :
    finitePathTwistSum Δ v m = flatHolonomy ((List.range m).map (fun k => Δ (v k) (v (k + 1)))) := by
  unfold flatHolonomy finitePathTwistSum
  induction m with
  | zero => simp
  | succ m ih => rw [Finset.sum_range_succ, List.range_succ, List.map_append, List.sum_append, ih]; simp

/-- **ROOTING `flatHolonomy` (PlaquetteCurvature, abelian part).** The spine holonomy along a walk IS the U(1) image of
`flatHolonomy` of the walk's edge-twist list. -/
theorem holonomy_coe_eq_flatHolonomy (Δ : Fin n → Fin n → ℝ) (v : ℕ → Fin n) (m : ℕ) :
    holonomy (fun i j => (Δ i j : Real.Angle)) v m
      = (flatHolonomy ((List.range m).map (fun k => Δ (v k) (v (k + 1)))) : Real.Angle) := by
  rw [holonomy_coe_eq_finitePathTwistSum, finitePathTwistSum_eq_flatHolonomy]

/-- A U(1) twist is PURE GAUGE when it is the coboundary of a U(1) site potential. -/
def IsPureGauge (A : Twist n) : Prop := ∃ χ : Fin n → Real.Angle, ∀ i j, A i j = χ i - χ j

/-- **U(1) CYCLE CRITERION.** A U(1) twist is pure gauge iff it has zero diagonal, is antisymmetric, and has zero
holonomy on every triangle of distinct sites. (Unlike the real-lift criterion of GaugeCycleExactness, zero diagonal is
an extra condition here: in U(1) antisymmetry allows `A_ii = π`, see `antisymmetric_not_pureGauge`.) -/
theorem isPureGauge_iff [NeZero n] (A : Twist n) :
    IsPureGauge A ↔ (∀ i, A i i = 0) ∧ (∀ i j, A i j = -A j i) ∧
      (∀ i j k, i ≠ j → j ≠ k → k ≠ i → A i j + A j k + A k i = 0) := by
  constructor
  · rintro ⟨χ, hχ⟩
    refine ⟨fun i => by rw [hχ, sub_self], fun i j => by rw [hχ, hχ, neg_sub],
      fun i j k _ _ _ => by rw [hχ, hχ, hχ]; abel⟩
  · rintro ⟨hdiag, hanti, htri⟩
    refine ⟨fun i => A i 0, fun i j => ?_⟩
    show A i j = A i 0 - A j 0
    by_cases hi : i = 0
    · subst hi; rw [hdiag, zero_sub, hanti]
    by_cases hj : j = 0
    · subst hj; rw [hdiag, sub_zero]
    by_cases hij : i = j
    · subst hij; rw [hdiag, sub_self]
    · have h := htri i j 0 hij hj (Ne.symm hi)
      rw [hanti 0 i] at h
      calc A i j = (A i j + A j 0 + -A i 0) + A i 0 - A j 0 := by abel
        _ = A i 0 - A j 0 := by rw [h]; abel

/-- In U(1), antisymmetry does not force a zero diagonal: the one-site twist `A_00 = π` is antisymmetric but not pure
gauge. -/
theorem antisymmetric_not_pureGauge :
    ∃ A : Twist 1, (∀ i j, A i j = -A j i) ∧ ¬ IsPureGauge A := by
  refine ⟨fun _ _ => (Real.pi : Real.Angle), fun _ _ => (Real.Angle.neg_coe_pi).symm, ?_⟩
  rintro ⟨χ, hχ⟩
  have h := hχ 0 0
  rw [sub_self] at h
  exact Real.Angle.pi_ne_zero h

/-- The coupling with a single unit bond from i to j. -/
noncomputable def bondIndicator (i j : Fin n) : Coupling (Fin n) := fun i' j' => if i' = i ∧ j' = j then 1 else 0

theorem twistedEnergy_bondIndicator (i j : Fin n) (A : Twist n) (s : State n) :
    twistedEnergy (bondIndicator i j) A s
      = -(((s i).amp : ℝ) * ((s j).amp : ℝ) * Real.Angle.cos (bondPhase A s i j)) := by
  classical
  unfold twistedEnergy Kr bondIndicator
  congr 1
  rw [Finset.sum_eq_single i]
  · rw [Finset.sum_eq_single j]
    · simp
    · intro j' _ hj'; simp [hj']
    · simp
  · intro i' _ hi'; simp [hi']
  · simp

/-- A probe state: unit amplitudes, phase θ at site i, phase 0 elsewhere. -/
noncomputable def probeState (i : Fin n) (θ : Real.Angle) : State n :=
  fun l => ⟨if l = i then θ else 0, 1⟩

theorem angle_eq_of_cos_sub_eq_one {a b : Real.Angle} (h : Real.Angle.cos (a - b) = 1) : a = b := by
  have h' : Real.Angle.cos (a - b) = Real.Angle.cos 0 := by rw [h, Real.Angle.cos_zero]
  rcases Real.Angle.cos_eq_iff_eq_or_eq_neg.mp h' with h0 | h0
  · exact sub_eq_zero.mp h0
  · rw [neg_zero] at h0; exact sub_eq_zero.mp h0

/-- A twist is gauge-removable (for every coupling and state) iff it is pure gauge. -/
theorem removable_iff_isPureGauge (A : Twist n) :
    (∃ χ : Fin n → Real.Angle, ∀ (K : Coupling (Fin n)) (s : State n),
        twistedEnergy K A s = energy K (gaugeRotate (-χ) s)) ↔ IsPureGauge A := by
  constructor
  · rintro ⟨χ, hχ⟩
    refine ⟨χ, fun i j => ?_⟩
    by_cases hij : i = j
    · subst hij
      have h := hχ (bondIndicator i i) (probeState i 0)
      rw [← twistedEnergy_zero, twistedEnergy_bondIndicator, twistedEnergy_bondIndicator] at h
      have hL : bondPhase A (probeState i 0) i i = -A i i := by
        simp only [bondPhase, probeState, if_true]; abel
      have hR : bondPhase (fun _ _ => 0) (gaugeRotate (-χ) (probeState i 0)) i i = 0 := by
        simp only [bondPhase, gaugeRotate_phase]; abel
      rw [hL, hR, Real.Angle.cos_neg, Real.Angle.cos_zero] at h
      simp only [gaugeRotate_amp, probeState, NNReal.coe_one, one_mul, neg_inj] at h
      rw [sub_self]
      exact angle_eq_of_cos_sub_eq_one (by rw [sub_zero]; exact h)
    · have h := hχ (bondIndicator i j) (probeState i (A i j))
      rw [← twistedEnergy_zero, twistedEnergy_bondIndicator, twistedEnergy_bondIndicator] at h
      have hpj : (probeState i (A i j) j).phase = 0 := if_neg (Ne.symm hij)
      have hpi : (probeState i (A i j) i).phase = A i j := if_pos rfl
      have hL : bondPhase A (probeState i (A i j)) i j = 0 := by
        simp only [bondPhase, hpi, hpj]; abel
      have hR : bondPhase (fun _ _ => 0) (gaugeRotate (-χ) (probeState i (A i j))) i j
          = A i j - (χ i - χ j) := by
        simp only [bondPhase, gaugeRotate_phase, hpi, hpj, Pi.neg_apply]; abel
      rw [hL, hR, Real.Angle.cos_zero] at h
      simp only [gaugeRotate_amp, probeState, NNReal.coe_one, one_mul, neg_inj] at h
      exact angle_eq_of_cos_sub_eq_one h.symm
  · rintro ⟨χ, hχ⟩
    refine ⟨χ, fun K s => ?_⟩
    have hA : A = pureGauge χ := by funext i j; exact hχ i j
    rw [hA, twistedEnergy_pureGauge]

/-- **CURVATURE IS THE PHYSICAL CONTENT OF THE TWIST.** The twisted spine energy is gauge-removable (equal, for every
coupling and state, to spine A_H of a sitewise rotated state) IFF the twist has zero diagonal, is antisymmetric, and
has zero U(1) holonomy on every triangle of distinct sites. -/
theorem removable_iff_flat [NeZero n] (A : Twist n) :
    (∃ χ : Fin n → Real.Angle, ∀ (K : Coupling (Fin n)) (s : State n),
        twistedEnergy K A s = energy K (gaugeRotate (-χ) s)) ↔
      (∀ i, A i i = 0) ∧ (∀ i j, A i j = -A j i) ∧
        (∀ i j k, i ≠ j → j ≠ k → k ≠ i → A i j + A j k + A k i = 0) := by
  rw [removable_iff_isPureGauge, isPureGauge_iff]

/-! ## GaugeCycleExactness on the spine -/

/-- An exact real lift is pure gauge in U(1). -/
theorem isPureGauge_coe_of_exact {Δ : Fin n → Fin n → ℝ} (h : IsExactRealTwist Δ) :
    IsPureGauge (fun i j => (Δ i j : Real.Angle)) := by
  obtain ⟨χ, hχ⟩ := h
  refine ⟨fun i => (χ i : Real.Angle), fun i j => ?_⟩
  show ((Δ i j : ℝ) : Real.Angle) = ((χ i : ℝ) : Real.Angle) - ((χ j : ℝ) : Real.Angle)
  rw [hχ i j, Real.Angle.coe_sub]

/-- **FLAT REAL LIFTS ARE REMOVABLE ON THE SPINE.** An antisymmetric real-lift twist with zero sum on every triangle
of distinct sites is removed by GaugeCycleExactness's explicit rooted potential `χ_i = Δ_i0`: the twisted spine energy
equals spine A_H of the state rotated by `−χ`. -/
theorem twistedEnergy_flat_realLift [NeZero n] (K : Coupling (Fin n)) (Δ : Fin n → Fin n → ℝ)
    (hanti : IsAntisymmetricRealTwist Δ) (htri : HasZeroDistinctTriangleSums Δ) (s : State n) :
    twistedEnergy K (fun i j => (Δ i j : Real.Angle)) s
      = energy K (gaugeRotate (fun i => -((rootedTwistPotential Δ 0 i : ℝ) : Real.Angle)) s) := by
  have hco := rootedTwistPotential_coboundary 0 hanti htri
  have hA : (fun i j => (Δ i j : Real.Angle))
      = pureGauge (fun i => ((rootedTwistPotential Δ 0 i : ℝ) : Real.Angle)) := by
    funext i j
    rw [pureGauge, hco i j, Real.Angle.coe_sub]
  rw [hA, twistedEnergy_pureGauge]
  rfl

/-- **THE REAL-LIFT CRITERION IS STRICTLY STRONGER THAN SPINE REMOVABILITY.** `2π ×` GaugeCycleExactness's witness
has triangle sum 2π, so it is not an exact real lift, yet in U(1) it is the zero twist and the spine cannot see it. -/
theorem realLift_criterion_strict :
    ∃ Δ : Fin 3 → Fin 3 → ℝ, ¬ IsExactRealTwist Δ ∧
      ∀ (K : Coupling (Fin 3)) (s : State 3),
        twistedEnergy K (fun i j => (Δ i j : Real.Angle)) s = energy K s := by
  refine ⟨fun i j => 2 * Real.pi * triangleCurvatureWitness i j, ?_, fun K s => ?_⟩
  · apply not_exactRealTwist_of_triangle_sum_ne_zero _ 0 1 2
    simp [triangleCurvatureWitness, Real.pi_ne_zero]
  · have hA : (fun i j : Fin 3 => ((2 * Real.pi * triangleCurvatureWitness i j : ℝ) : Real.Angle))
        = fun _ _ => 0 := by
      funext i j
      unfold triangleCurvatureWitness
      split_ifs
      · rw [mul_one, Real.Angle.coe_two_pi]
      · rw [mul_neg_one, Real.Angle.coe_neg, Real.Angle.coe_two_pi, neg_zero]
      · rw [mul_zero, Real.Angle.coe_zero]
    rw [hA, twistedEnergy_zero]

/-- **THE CURVATURE WITNESS IS PHYSICAL ON THE SPINE.** GaugeCycleExactness's `triangleCurvatureWitness` (triangle sum
1, which is nonzero in U(1)) cannot be gauged away: no sitewise rotation turns its twisted spine energy into the
untwisted one for all couplings and states. -/
theorem curvatureWitness_not_removable :
    ¬ ∃ χ : Fin 3 → Real.Angle, ∀ (K : Coupling (Fin 3)) (s : State 3),
        twistedEnergy K (fun i j => (triangleCurvatureWitness i j : Real.Angle)) s
          = energy K (gaugeRotate (-χ) s) := by
  rw [removable_iff_flat]
  rintro ⟨_, _, htri⟩
  have h := htri 0 1 2 (by decide) (by decide) (by decide)
  simp [triangleCurvatureWitness] at h
  have h1 := congrArg Real.Angle.toReal h
  rw [Real.Angle.toReal_zero, Real.Angle.toReal_coe_eq_self_iff.2
    ⟨by linarith [Real.pi_pos], by linarith [Real.pi_gt_three]⟩] at h1
  norm_num at h1

/-! ## Registered nodes -/

open Foundation.Meta in
def node_twistedEnergy_zero : NodeMeta :=
  { decl := ``twistedEnergy_zero, rung := 0, kind := .proven, root := .spine,
    title := "TWISTED A_H REDUCES TO A_H: at zero bond twist the twisted spine energy −Σ K a a cos(φ_i − φ_j − A_ij) IS spine A_H",
    paper := "SpineGauge.lean; Spine.lean (decision 2026-10-15: bond twist added to the spine)" }

open Foundation.Meta in
def node_twistedPhaseDrift_zero : NodeMeta :=
  { decl := ``twistedPhaseDrift_zero, rung := 0, kind := .proven, root := .spine,
    title := "TWISTED A_φ REDUCES TO A_φ: at zero bond twist the twisted gradient flow IS spine phaseDrift",
    paper := "SpineGauge.lean; Spine.lean" }

open Foundation.Meta in
def node_canonTwistedFlow_zero : NodeMeta :=
  { decl := ``canonTwistedFlow_zero, rung := 0, kind := .proven, root := .spine,
    title := "CANON TWISTED A_φ REDUCES TO CANON A_φ: ω_i + Σ_j K_ij a_i a_j sin(φ_j − φ_i + A_ij) + d_i at A = 0 IS Spine.canonPhaseFlow",
    paper := "SpineGauge.lean; COHERENCE_FIRST_FOUNDATION.md §3 A_φ" }

open Foundation.Meta in
def node_twistedEnergy_pureGauge : NodeMeta :=
  { decl := ``twistedEnergy_pureGauge, rung := 0, kind := .proven, root := .spine,
    title := "PURE GAUGE IS REMOVABLE (A_H): for A_ij = χ_i − χ_j the twisted spine energy IS spine A_H of the state rotated sitewise by −χ",
    paper := "SpineGauge.lean; spine form of GaugeRooting.twistedBondEnergy_exactTwist_eq_shifted_kuramoto" }

open Foundation.Meta in
def node_twistedPhaseDrift_pureGauge : NodeMeta :=
  { decl := ``twistedPhaseDrift_pureGauge, rung := 0, kind := .proven, root := .spine,
    title := "PURE GAUGE IS REMOVABLE (A_φ): for A_ij = χ_i − χ_j the twisted spine flow IS spine phaseDrift of the state rotated sitewise by −χ",
    paper := "SpineGauge.lean; spine form of GaugeRooting's flow conjugacy" }

open Foundation.Meta in
def node_gauge_invariance : NodeMeta :=
  { decl := ``gauge_invariance, rung := 0, kind := .proven, root := .spine,
    title := "GAUGE INVARIANCE: s_i ↦ s_i + χ_i, A ↦ A + dχ leaves the twisted energy, the twisted flow at every site and every closed-walk holonomy unchanged",
    paper := "SpineGauge.lean" }

open Foundation.Meta in
def node_twistedPhaseDrift_is_neg_gradient : NodeMeta :=
  { decl := ``twistedPhaseDrift_is_neg_gradient, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: gradient in the real phases at fixed amplitudes"],
    title := "TWISTED A_φ IS THE GRADIENT FLOW OF TWISTED A_H: at any fixed amplitudes the phase gradient of the twisted energy is −twistedPhaseDrift (any K ≥ 0, any twist)",
    paper := "SpineGauge.lean; generalizes Kuramoto.kuramoto_hasGradientAt" }

open Foundation.Meta in
def node_canonTwistedFlow_symm_eq_half : NodeMeta :=
  { decl := ``canonTwistedFlow_symm_eq_half, rung := 0, kind := .proven, root := .spine,
    title := "THE FACTOR 2 WITH A TWIST: for symmetric K and antisymmetric A, canon twisted A_φ is half the twisted gradient flow",
    paper := "SpineGauge.lean; twisted form of Spine.canonPhaseFlow_symm_eq_half_phaseDrift" }

open Foundation.Meta in
def node_twistedEnergy_unit_eq_twistedBondEnergy : NodeMeta :=
  { decl := ``twistedEnergy_unit_eq_twistedBondEnergy, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitudes; weights K ≥ 0 (twistedBondEnergy also accepts signed weights, not rooted)"],
    title := "ROOTING twistedBondEnergy: at unit amplitude, with a real-lift twist read in U(1), the twisted spine energy IS BondTwistAlgebra.twistedBondEnergy (Kr K) Δ",
    paper := "SpineGauge.lean; BondTwistAlgebra.lean" }

open Foundation.Meta in
def node_twistedEnergy_oneBond_eq_bondH : NodeMeta :=
  { decl := ``twistedEnergy_oneBond_eq_bondH, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitudes; bond strength k ≥ 0"],
    title := "ROOTING bondH: on the one-bond graph (SpineCoherenceAscent.bondCoupling), the twisted spine energy IS BondQuadrature.bondH k δ θi θj",
    paper := "SpineGauge.lean; BondQuadrature.lean; SpineCoherenceAscent.lean" }

open Foundation.Meta in
def node_bondPhase_unit_eq_bondArg : NodeMeta :=
  { decl := ``bondPhase_unit_eq_bondArg, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitudes; bondArg is identified as a U(1) angle (its real value is not a spine quantity)"],
    title := "ROOTING bondArg: at unit amplitude the spine's gauge-covariant bond phase φ_i − φ_j − A_ij IS BondQuadrature.bondArg read in U(1)",
    paper := "SpineGauge.lean; BondQuadrature.lean" }

open Foundation.Meta in
def node_spineBondPhasor_unit_eq_bondPhasor : NodeMeta :=
  { decl := ``spineBondPhasor_unit_eq_bondPhasor, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitudes"],
    title := "ROOTING bondPhasor: at unit amplitude the spine's unit bond phasor e^{i(φ_i − φ_j − A_ij)} IS BondQuadrature.bondPhasor",
    paper := "SpineGauge.lean; BondQuadrature.lean; GaugeRooting.bondPhasor_eq_circle_exp" }

open Foundation.Meta in
def node_holonomy_coe_eq_finitePathTwistSum : NodeMeta :=
  { decl := ``holonomy_coe_eq_finitePathTwistSum, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: the U(1) image only; the real lift's winding (multiples of 2π) is not a spine quantity"],
    title := "ROOTING finitePathTwistSum: the spine holonomy of a real-lift twist along a walk IS the U(1) image of GaugeCycleExactness.finitePathTwistSum",
    paper := "SpineGauge.lean; GaugeCycleExactness.lean" }

open Foundation.Meta in
def node_holonomy_coe_eq_flatHolonomy : NodeMeta :=
  { decl := ``holonomy_coe_eq_flatHolonomy, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: the U(1) image only; abelian sector of PlaquetteCurvature (the so(3) generators are not covered)"],
    title := "ROOTING flatHolonomy: the spine holonomy along a walk IS the U(1) image of PlaquetteCurvature.flatHolonomy of the walk's edge-twist list",
    paper := "SpineGauge.lean; PlaquetteCurvature.lean" }

open Foundation.Meta in
def node_organism_energy_eq_twistedEnergy : NodeMeta :=
  { decl := ``organism_energy_eq_twistedEnergy, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: the organism's coupling term only; Landau potential, inhibition, triadic organ, clamp drive, noise and amp_max clipping not covered"],
    title := "THE ORGANISM'S COUPLING ENERGY IS TWISTED SPINE A_H: for every complex C, −½ Re(w†Cw) with w_i = a_i e^{iφ_i} IS twistedEnergy with K = |C|/2 and A = arg C",
    paper := "SpineGauge.lean; experiments/lm_core/nursery_gate_v0/v05/organism.py energy; w1/organism_w1.py fast_drift" }

open Foundation.Meta in
def node_organism_drift_polar : NodeMeta :=
  { decl := ``organism_drift_polar, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: Hermitian C; the coupling drift C w only"],
    title := "THE ORGANISM'S COUPLING DRIFT IN SPINE TERMS: for Hermitian C, conj(w_k)(Cw)_k = a_k·twistedAmpForce_k + i·twistedPhaseDrift_k (K = |C|/2, A = arg C)",
    paper := "SpineGauge.lean; w1/organism_w1.py fast_drift (f += C w)" }

open Foundation.Meta in
def node_organism_angular_drive : NodeMeta :=
  { decl := ``organism_angular_drive, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: the coupling drift C w only"],
    title := "THE ORGANISM'S ANGULAR DRIVE IS CANON TWISTED A_φ: for any complex C, Im(conj(w_k)(Cw)_k) = canonTwistedFlow (|C|) (arg C) 0 0 s k",
    paper := "SpineGauge.lean; w1/organism_w1.py fast_drift" }

open Foundation.Meta in
def node_organism_drift_eq_neg_gradient : NodeMeta :=
  { decl := ``organism_drift_eq_neg_gradient, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: Hermitian C; the coupling drift C w only; directional (line) derivatives in Cartesian coordinates"],
    title := "THE ORGANISM'S DRIFT C w IS −∇ OF TWISTED SPINE A_H: for Hermitian C, along every Cartesian direction v the twisted energy (K = |C|/2, A = arg C) has derivative −Re⟨v, Cw⟩",
    paper := "SpineGauge.lean; v05/organism.py drift (−2 ∂H/∂conj w)" }

open Foundation.Meta in
def node_removable_iff_flat : NodeMeta :=
  { decl := ``removable_iff_flat, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: removability for every coupling and state (∀ K); complete site set Fin n, n ≥ 1"],
    title := "CURVATURE IS THE PHYSICAL CONTENT OF THE TWIST: the twisted spine energy is gauge-removable iff the twist has zero diagonal, is antisymmetric and has zero U(1) holonomy on every triangle",
    paper := "SpineGauge.lean; U(1) form of GaugeCycleExactness's cycle criterion" }

open Foundation.Meta in
def node_twistedEnergy_flat_realLift : NodeMeta :=
  { decl := ``twistedEnergy_flat_realLift, rung := 0, kind := .proven, root := .spine,
    title := "FLAT REAL LIFTS ARE REMOVABLE ON THE SPINE: an antisymmetric real-lift twist with zero distinct-triangle sums is removed by GaugeCycleExactness's rooted potential χ_i = Δ_i0",
    paper := "SpineGauge.lean; GaugeCycleExactness.rootedTwistPotential_coboundary" }

open Foundation.Meta in
def node_realLift_criterion_strict : NodeMeta :=
  { decl := ``realLift_criterion_strict, rung := 0, kind := .proven, root := .spine,
    title := "THE REAL-LIFT CRITERION IS STRICTER THAN THE SPINE: a real-lift twist with triangle sum 2π is not exact (GaugeCycleExactness) yet the spine energy cannot see it",
    paper := "SpineGauge.lean; GaugeCycleExactness.not_exactRealTwist_of_triangle_sum_ne_zero" }

open Foundation.Meta in
def node_curvatureWitness_not_removable : NodeMeta :=
  { decl := ``curvatureWitness_not_removable, rung := 0, kind := .proven, root := .spine,
    title := "THE CURVATURE WITNESS IS PHYSICAL: GaugeCycleExactness's triangleCurvatureWitness (U(1) triangle holonomy 1 ≠ 0) cannot be gauged out of the twisted spine energy",
    paper := "SpineGauge.lean; GaugeCycleExactness.triangleCurvatureWitness" }

open Foundation.Meta in
def node_twistedBondEnergy_hasGradientAt : NodeMeta :=
  { decl := ``twistedBondEnergy_hasGradientAt, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: weights K ≥ 0"],
    title := "THE GENERAL-TWIST GRADIENT OF twistedBondEnergy: for any real-lift twist (not only exact ones) twistedBondEnergy (Kr K) Δ has gradient twistedGrad, whose components are −(twisted spine A_φ) at unit amplitude",
    paper := "SpineGauge.lean; BondTwistAlgebra.lean; extends GaugeRooting.twistedBondEnergy_exactTwist_hasGradientAt" }

open Foundation.Meta in
def node_exactTwist_shifted_kuramoto_of_spine : NodeMeta :=
  { decl := ``exactTwist_shifted_kuramoto_of_spine, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: weights K ≥ 0"],
    title := "GaugeRooting's pure-gauge removability re-derived from the spine: twistedBondEnergy with Δ_ij = χ_i − χ_j IS kuramotoEnergy at φ − χ (via the spine gauge theorem, not GaugeRooting)",
    paper := "SpineGauge.lean; GaugeRooting.twistedBondEnergy_exactTwist_eq_shifted_kuramoto" }

open Foundation.Meta in
def node_bondH_twist_periodic_of_spine : NodeMeta :=
  { decl := ``bondH_twist_periodic_of_spine, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: bond strength k ≥ 0"],
    title := "GaugeRooting's 2π-periodicity of bondH, re-derived as a consequence of the U(1)-valued spine twist (the rooted one-bond energy cannot tell δ from δ + 2π)",
    paper := "SpineGauge.lean; GaugeRooting.bondH_twist_periodic" }

end Foundation.Rung0.SpineGauge
