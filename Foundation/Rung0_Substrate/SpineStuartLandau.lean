import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.SpineDrive
import Foundation.Rung0_Substrate.AmplitudeJointCoherenceAscent
import Foundation.Rung0_Substrate.StuartLandauReciprocalCLR
import Foundation.Rung0_Substrate.StuartLandauEnergyRate
import Foundation.Rung0_Substrate.StuartLandauNoPotential

/-!
# Rung 0 (substrate) — STUART–LANDAU ON THE SPINE: the second licensed amplitude law

Decision (Michael, 2026-10-15): Stuart–Landau joins the spine as a second accepted amplitude law, beside the Fisher form
`Spine.ampDrift` (`ȧ = γ(r − a)`). As with every spine law (decision 2026-10-14), the law is a DEFINITION over the
Primitives, not a Lean axiom. The claim that a physical substrate, or the nursery organism, obeys it is empirical.

## The law (definitions over `Oscillator`, `Coupling`, `Spine.State`; `w_i = a_i e^{iφ_i}` is `cart (st i)`)
* `landau μ g s ρ = −(μ/2)ρ − (g/4)ρ² + (s/6)ρ³`: the local Landau potential in `ρ = a²`, the organism's quintic form
  (`V(a²) = −(μ/2)a² − (g/4)a⁴ + (s/6)a⁶`). `landauGain μ g s ρ = μ + gρ − sρ² = −2V′(ρ)`.
* `slSpineEnergy K μ g s θ = A_H(θ) + Σ_i V_i(a_i²)`: spine A_H (`Spine.energy`) plus the local potential, per-site
  parameters.
* `slLaw K μ g s θ i = (μ_i + g_i a_i² − s_i a_i⁴) w_i + Σ_j (K_ij + K_ji) w_j`: the gradient form, A_a^SL.
* `slCanonFlow K ω c μ g s θ i = (μ_i + g_i a_i² − s_i a_i⁴) w_i + i(ω_i − c_i a_i²) w_i + Σ_j K_ij w_j`: the law as
  the canon writes A_φ, with directed `K` (oriented `j → i`), intrinsic frequency and nonisochronicity.
  `slLaw_eq_slCanonFlow_symC`: `slLaw K = slCanonFlow (K + Kᵀ) 0 0`.

## What is proven (kernel-checked; Mathlib + the existing tree; no `axiom`, no `sorry`)
1. THE LAW IS THE CARTESIAN-METRIC GRADIENT FLOW OF A_H + LANDAU.
   * `energy_eq_cart`: at genuine amplitudes, `A_H = −Σ_ij K_ij ⟪w_i, w_j⟫_ℝ`.
   * `cartEnergy_hasFDerivAt`: on coordinates `w ∈ ℂⁿ`, `A_H + V` has derivative `v ↦ −Σ_k ⟪slLaw_k, v_k⟫_ℝ`.
   * `slLaw_is_gradient`: per site, `slLaw_k = −∇_{w_k}(A_H + V)`, with every other site at its genuine amplitude.
   * `slLaw_descent`: along the law, `d/dt (A_H + V) = −Σ_k |ẇ_k|² ≤ 0`.
2. THE ORGANISM'S LOCAL DRIFT IS −∇V (`organism_local_drift_eq_neg_grad`, `landau_hasGradientAt`,
   `landau_partial_x/y`): `(μ + g|w|² − s|w|⁴) w` is minus the real `(x, y)` gradient of `V(|w|²)`.
3. ROOTING `AmplitudeJointCoherenceAscent` (genuine amplitudes; bond strengths `k ≥ 0`; `V` = Landau):
   * `energy_bond_eq_neg_ampAlign`: `−Σ_e k_e (x_s x_d + y_s y_d)` IS spine A_H of `bondCoupling` at `(|w|, arg w)`.
   * `ampAlign_eq_neg_energy_unitBond`: `ampAlign e` IS `−A_H` of the unit bond `e` (polar form `ampAlign_eq_polar`).
   * `slEnergy_undriven_eq_spine`, `slEnergy_eq_spine_clamp`: `slEnergy` IS `slSpineEnergy`. In the driven case the drive
     `u` is a unit bond to a held reference oscillator `(|u|, arg u)` (the `SpineDrive` clamp at genuine amplitudes,
     `energy_clamp_append`).
   * `slFreeCapital_eq_spine`, `slDrivenCapital_eq_spine`, `bondPull_eq`, `sitePlane_eq_toPlane`,
     `slGradX/Y_eq_neg_slLaw_re/im`, `slGradX/Y_driven_eq`: the capitals, the pull and the state flow are spine objects.
   * `amplitude_coherence_ascent_on_spine`, `driven_capital_balance_on_spine`: `sl_joint_coherence_ascent` and
     `sl_driven_capital_balance` restated in spine objects.
4. ROOTING `StuartLandauReciprocalCLR` / `StuartLandauEnergyRate` / `StuartLandauNoPotential` (couplings `K ≥ 0`):
   * `slFlow_symm_eq_slLaw`: symmetric `K`, `ω = c = 0`: `slFlow` IS `slLaw (K/2)` with Landau `(μ_i − Σ_j K_ij, −1, 0)`.
   * `slFlow_eq_slCanonFlow`: every `K ≥ 0` (directed), every `ω`, `c`: `slFlow` IS `slCanonFlow K ω c` with Landau
     `(μ_i − Σ_j K_ij, −1, 0)`.
   * `slPotential_eq_spine`, `slPotentialGrad_eq_neg_slLaw`: the exact `1/4` potential and its gradient are
     `slSpineEnergy (K/2)` and `−slLaw (K/2)` with Landau `(μ_i − d_i, −1, 0)`, `d_i = Σ_j (K_ij + K_ji)/2` (no symmetry
     needed). Their pieces: `slRadialPotential_eq_landauEnergy`, `slRadialGradient_eq_neg_slLaw` (uncoupled, Landau
     `(μ, −1, 0)`) and `slCouplingPotential_eq_spine`, `slCouplingGradient_eq_neg_slLaw` (`K/2` with the degree term
     `(−d_i, 0, 0)`).
   * `slNormSq_eq_amp_sq`, `slJ_eq`, `rotationResidual_eq`, `directedDiffusiveResidual_eq`, `slResidual_eq`,
     `slResidualPower_eq`, `slDirectedDiffusiveComponent_eq`, `amplitudeWeightedCoherence_toPlane` (and on all of
     `SLPlane`, `amplitudeWeightedCoherence_eq_polar`), `normalizedAlignment_toPlane`, `amplitudeCarrier_eq_toPlane`,
     `unitVec_eq_toPlane`, `slQuarterTurn_toPlane`.
   * `clrDrift_normalizedAlignment_eq_clr`: on positive-amplitude oscillator planes the normalized-alignment CLR IS spine
     A_K (`Spine.clr`).
5. THE POLAR FORM: SL AND CANON A_φ ARE THE SAME A_H DESCENT UNDER DIFFERENT METRICS.
   * `slLaw_polar`: for `a_i > 0`, `φ̇_i = phaseDrift K θ i / a_i² = canonPhaseFlow (K + Kᵀ) 0 0 θ i / a_i²` and
     `ȧ_i = (μ_i + g_i a_i² − s_i a_i⁴) a_i + Σ_j (K_ij + K_ji) a_j cos(φ_i − φ_j)`.
   * `energy_rotate_hasDerivAt`: `phaseDrift = −∂_φ A_H` at every amplitude, not only `a ≡ 1`.
   * `slSpineEnergy_radial_hasDerivAt`: the SL amplitude velocity is `−∂_a (A_H + V)`.
   So the canon law is `φ̇ = −∂_φ H` at frozen amplitude, and SL is `φ̇ = −a⁻² ∂_φ H`, `ȧ = −∂_a (H + V)`: the Cartesian
   metric `da² + a² dφ²`.
   * `slCanonFlow_polar_phase`, `slCanonFlow_unit_phase`: for the canon form, `φ̇_i = ω_i − c_i a_i² + canon/a_i²`. At
     `a_i = 1` and `c_i = 0` this IS `canonPhaseFlow K ω 0`.
6. TWO LICENSED AMPLITUDE LAWS (`slRadial_eq_ampDrift`, …). For a fixed point `a*` of the SL radial law with local field
   `h`, `(μ + g a² − s a⁴) a + h = ampDrift (slRate a a*) a* a` exactly.
   * Fixed points agree where the rate is nonzero, and flow directions agree where it is positive.
   * At `a*` the slope is `−slRate a* a*` (first-order agreement at a stable fixed point).
   * Organism P/L units, `(μ − a²) a = ampDrift (a (a + √μ)) √μ a` on all of `a > 0`.
   * Organism hidden units (`μ = −0.2`, `g = s = 1`): positive rate on the engaged basin.
   * Where they differ: the uncoupled SL law also vanishes at `a = 0` (`slRadial_uncoupled_zero_fixed`), while `ampDrift`
     with `γ ≠ 0` has the single fixed point `a = r`.
7. THE ORGANISM'S BODY, WHERE COVERED, EXACTLY.
   * `organism_drift_eq_slLaw`: for a real, symmetric, nonnegative coupling matrix `C`, the organism's drift
     `(μ_i + g_i|w_i|² − s_i|w_i|⁴) w_i + Σ_j C_ij w_j + h_i e^{iψ_i}` IS `slLaw` of the clamp coupling of `C/2`, at free
     site `i`, with unit references at the cue phases.
   * `cart_capOsc`, `capState_withinCapacity`: the `amp_max` clip IS an amplitude cap, and a capped state satisfies
     A_bound (`withinCapacity (n·A²)`).

## Scope (do not round up)
* Couplings are spine `Coupling`s: real and `≥ 0`. Tree objects that accept any real `K` or `k` are rooted only on the
  `≥ 0` domain, through `Kr` or the casts. The tree's `slEnergy`/`slGradX`/`slFreeCapital` take one potential `V`; they are
  rooted for `V = landau μ g s` with uniform parameters.
* The organism's coupling is complex Hermitian with signed entries (`v05` Body: `hermitian = True`). `organism_drift_eq_slLaw`
  covers only the real, symmetric, nonnegative case. The phases of `C` are bond twists, the parallel gauge-connection
  spine law, and negative entries are twists by `π`. Neither is expressible with `Coupling ≥ 0` in this file.
* The amplitude-weighted CLR of the two ascent restatements (`clrDrift` with `c = a_s a_d cos Δφ = −A_H(unit bond)`) is NOT
  canon A_K. It equals `Spine.clr` only at unit amplitudes. The nursery organisms do not learn by it (they learn by EP).
* Polar statements assume `a_i > 0` and a differentiable polar lift `(a, φ)`. Gradient statements are pointwise in time;
  global existence of solutions is not addressed. Identities are exact; no convergence or stability theorem is claimed.
* `slLaw_polar` relates the SL law to canon A_φ through its coupling term only. The two laws are different licensed laws.
  SL's amplitude target is set by `(μ, g, s)` and the local field, not by a local coherence `r`.

## Not covered
* Between-module inhibition `−2λ(Σ_{m'≠m} A_{m'}) w` (a non-local amplitude–amplitude potential), and the triadic binding
  organ (a three-body term).
* Noise: the Euler–Maruyama term `√(2T dt) ξ`, the Langevin/Gibbs law, and the clip inside the stochastic dynamics (only the
  clip map and its A_bound consequence are covered).
* Complex Hermitian and signed couplings, the EP learning rule, and any relation to the original A_a (`originalAmpDrift`).
* The abstract `driven_joint_balance` family (pure mathematics; nothing to root).
* For the general potential `V` of the tree's `slEnergy`, only its coupling and drive terms are rooted.
-/

namespace Foundation.Rung0.SpineStuartLandau

open Foundation.Rung0 Foundation.Rung0.Spine Complex

variable {n : ℕ}

/-! ## 0. The Cartesian chart of an oscillator -/

/-- Cartesian coordinate of an oscillator: `w = a e^{iφ} = a cos φ + i a sin φ`. -/
noncomputable def cart (o : Oscillator) : ℂ :=
  ⟨(o.amp : ℝ) * Real.Angle.cos o.phase, (o.amp : ℝ) * Real.Angle.sin o.phase⟩

/-- The oscillator with amplitude `|w|` and phase `arg w` (the polar chart; `w = 0` gets amplitude 0, phase 0). -/
noncomputable def ofCart (w : ℂ) : Oscillator := ⟨(Complex.arg w : Real.Angle), ⟨‖w‖, norm_nonneg w⟩⟩

@[simp] theorem cart_re (o : Oscillator) : (cart o).re = (o.amp : ℝ) * Real.Angle.cos o.phase := rfl

@[simp] theorem cart_im (o : Oscillator) : (cart o).im = (o.amp : ℝ) * Real.Angle.sin o.phase := rfl

theorem ofCart_amp (w : ℂ) : ((ofCart w).amp : ℝ) = ‖w‖ := rfl

/-- The chart round trip: the oscillator `(|w|, arg w)` has Cartesian coordinate `w`. -/
@[simp] theorem cart_ofCart (w : ℂ) : cart (ofCart w) = w := by
  apply Complex.ext
  · show ‖w‖ * Real.Angle.cos (Complex.arg w : Real.Angle) = w.re
    rw [Real.Angle.cos_coe, Complex.norm_mul_cos_arg]
  · show ‖w‖ * Real.Angle.sin (Complex.arg w : Real.Angle) = w.im
    rw [Real.Angle.sin_coe, Complex.norm_mul_sin_arg]

theorem norm_cart_sq (o : Oscillator) : ‖cart o‖ ^ 2 = (o.amp : ℝ) ^ 2 := by
  rw [Complex.sq_norm, Complex.normSq_apply, cart_re, cart_im]
  have h := Real.Angle.cos_sq_add_sin_sq o.phase
  calc (o.amp : ℝ) * Real.Angle.cos o.phase * ((o.amp : ℝ) * Real.Angle.cos o.phase)
        + (o.amp : ℝ) * Real.Angle.sin o.phase * ((o.amp : ℝ) * Real.Angle.sin o.phase)
        = (o.amp : ℝ) ^ 2 * (Real.Angle.cos o.phase ^ 2 + Real.Angle.sin o.phase ^ 2) := by ring
    _ = (o.amp : ℝ) ^ 2 := by rw [h, mul_one]

theorem norm_cart (o : Oscillator) : ‖cart o‖ = (o.amp : ℝ) :=
  (pow_left_inj₀ (norm_nonneg _) o.amp.2 two_ne_zero).1 (norm_cart_sq o)

theorem angle_cos_sub (A B : Real.Angle) :
    Real.Angle.cos (A - B) = Real.Angle.cos A * Real.Angle.cos B + Real.Angle.sin A * Real.Angle.sin B := by
  rw [sub_eq_add_neg, Real.Angle.cos_add, Real.Angle.cos_neg, Real.Angle.sin_neg]; ring

theorem angle_sin_sub (A B : Real.Angle) :
    Real.Angle.sin (A - B) = Real.Angle.sin A * Real.Angle.cos B - Real.Angle.cos A * Real.Angle.sin B := by
  rw [sub_eq_add_neg, Real.Angle.sin_add, Real.Angle.cos_neg, Real.Angle.sin_neg]; ring

/-- The A_H bond integrand at genuine amplitudes is the Cartesian dot product:
`a_i a_j cos(φ_i − φ_j) = x_i x_j + y_i y_j = ⟪w_i, w_j⟫_ℝ`. -/
theorem amp_amp_cos (o p : Oscillator) :
    (o.amp : ℝ) * (p.amp : ℝ) * Real.Angle.cos (o.phase - p.phase) = inner ℝ (cart o) (cart p) := by
  rw [angle_cos_sub, Complex.inner]
  simp only [Complex.mul_re, Complex.conj_re, Complex.conj_im, cart_re, cart_im]
  ring

/-- `a_i a_j sin(φ_j − φ_i) = Im(w_j · conj w_i)`. -/
theorem amp_amp_sin (o p : Oscillator) :
    (o.amp : ℝ) * (p.amp : ℝ) * Real.Angle.sin (p.phase - o.phase) = (cart p * (starRingEnd ℂ) (cart o)).im := by
  rw [angle_sin_sub]
  simp only [Complex.mul_im, Complex.conj_re, Complex.conj_im, cart_re, cart_im]
  ring

/-- **A_H IN CARTESIAN COORDINATES, GENUINE AMPLITUDES.** `H(θ) = −Σ_ij K_ij ⟪w_i, w_j⟫_ℝ`, `w_i = a_i e^{iφ_i}`. -/
theorem energy_eq_cart (K : Coupling (Fin n)) (st : State n) :
    energy K st = -∑ i, ∑ j, Kr K i j * inner ℝ (cart (st i)) (cart (st j)) := by
  unfold energy
  congr 1
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
  rw [← amp_amp_cos]
  ring

/-! ## 1. The Landau potential and the organism's local drift -/

/-- **The Landau potential** in `ρ = a²`: `V(ρ) = −(μ/2)ρ − (g/4)ρ² + (s/6)ρ³` (the organism's quintic form). -/
noncomputable def landau (μ g s ρ : ℝ) : ℝ := -(μ / 2) * ρ - g / 4 * ρ ^ 2 + s / 6 * ρ ^ 3

/-- The Landau gain `μ + gρ − sρ²` (`= −2 V′(ρ)`): the factor multiplying `w` in the organism's local drift. -/
noncomputable def landauGain (μ g s ρ : ℝ) : ℝ := μ + g * ρ - s * ρ ^ 2

/-- `V′(ρ) = −(μ + gρ − sρ²)/2`. -/
theorem landau_hasDerivAt (μ g s ρ : ℝ) : HasDerivAt (landau μ g s) (-(landauGain μ g s ρ) / 2) ρ := by
  have h1 := (hasDerivAt_id ρ).const_mul (-(μ / 2))
  have h2 := (hasDerivAt_pow 2 ρ).const_mul (g / 4)
  have h3 := (hasDerivAt_pow 3 ρ).const_mul (s / 6)
  have h := (h1.sub h2).add h3
  convert h using 1
  simp [landauGain]; ring

/-- **THE ORGANISM'S LOCAL DRIFT IS −∇V.** On `ℂ ≅ ℝ²` with the Cartesian (real) inner product
`⟪u, v⟫ = Re(v ū)`, the function `z ↦ V(|z|²)` has gradient `−(μ + g|z|² − s|z|⁴) z`. So the organism's term
`(μ + g|w|² − s|w|⁴) w` (`fast_drift`) is minus the real gradient of the Landau potential in `(x, y)`. -/
theorem landau_hasGradientAt (μ g s : ℝ) (z : ℂ) :
    HasGradientAt (fun w : ℂ => landau μ g s (‖w‖ ^ 2)) (-(landauGain μ g s (‖z‖ ^ 2) • z)) z := by
  rw [hasGradientAt_iff_hasFDerivAt]
  have h1 : HasFDerivAt (fun w : ℂ => ‖w‖ ^ 2) (2 • innerSL ℝ z) z := (hasStrictFDerivAt_norm_sq z).hasFDerivAt
  have h2 := (landau_hasDerivAt μ g s (‖z‖ ^ 2)).comp_hasFDerivAt z h1
  convert h2 using 1
  ext v
  simp only [InnerProductSpace.toDual_apply_apply, inner_neg_left, real_inner_smul_left,
    ContinuousLinearMap.smul_apply, innerSL_apply_apply, smul_eq_mul]
  ring

/-- **ITEM 5 — THE ORGANISM'S LOCAL DRIFT IS −∇V, AT EVERY OSCILLATOR.** At the Cartesian point `w = a e^{iφ}` of an
oscillator, `z ↦ V(|z|²)` has real gradient `−(μ + g a² − s a⁴) w`. So the organism's local term
`(μ + g|w|² − s|w|⁴) w` (`fast_drift`) is minus the real `(x, y)` gradient of the Landau potential. -/
theorem organism_local_drift_eq_neg_grad (μ g s : ℝ) (o : Oscillator) :
    HasGradientAt (fun w : ℂ => landau μ g s (‖w‖ ^ 2))
      (-(landauGain μ g s ((o.amp : ℝ) ^ 2) • cart o)) (cart o) := by
  have h := landau_hasGradientAt μ g s (cart o)
  rwa [norm_cart_sq] at h

/-- The same in coordinates: `∂/∂x V(x² + y²) = −(μ + gρ − sρ²) x`. -/
theorem landau_partial_x (μ g s x y : ℝ) :
    HasDerivAt (fun x' => landau μ g s (x' ^ 2 + y ^ 2)) (-(landauGain μ g s (x ^ 2 + y ^ 2) * x)) x := by
  have h := (landau_hasDerivAt μ g s (x ^ 2 + y ^ 2)).comp x ((hasDerivAt_pow 2 x).add_const (y ^ 2))
  convert h using 1
  push_cast
  ring

/-- `∂/∂y V(x² + y²) = −(μ + gρ − sρ²) y`. -/
theorem landau_partial_y (μ g s x y : ℝ) :
    HasDerivAt (fun y' => landau μ g s (x ^ 2 + y' ^ 2)) (-(landauGain μ g s (x ^ 2 + y ^ 2) * y)) y := by
  have h := (landau_hasDerivAt μ g s (x ^ 2 + y ^ 2)).comp y ((hasDerivAt_pow 2 y).const_add (x ^ 2))
  convert h using 1
  push_cast
  ring

/-! ## 2. The Stuart–Landau law on the spine: the Cartesian gradient flow of A_H + Landau -/

/-- Landau energy of a spine state with per-site parameters: `Σ_i V_i(a_i²)`. -/
noncomputable def landauEnergy (μ g s : Fin n → ℝ) (st : State n) : ℝ :=
  ∑ i, landau (μ i) (g i) (s i) (((st i).amp : ℝ) ^ 2)

/-- **The Stuart–Landau energy**: spine A_H plus the local Landau potential, `H + Σ_i V_i(a_i²)`. -/
noncomputable def slSpineEnergy (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) : ℝ :=
  energy K st + landauEnergy μ g s st

/-- **A_a^SL — THE STUART–LANDAU LAW** (Cartesian, gradient form; `w_i = a_i e^{iφ_i}`):
`ẇ_i = (μ_i + g_i a_i² − s_i a_i⁴) w_i + Σ_j (K_ij + K_ji) w_j`. -/
noncomputable def slLaw (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) (i : Fin n) : ℂ :=
  landauGain (μ i) (g i) (s i) (((st i).amp : ℝ) ^ 2) • cart (st i) + ∑ j, (Kr K i j + Kr K j i) • cart (st j)

/-- The Cartesian expression of the SL energy (an auxiliary function of the coordinates `w : Fin n → ℂ`). -/
noncomputable def cartEnergy (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (w : Fin n → ℂ) : ℝ :=
  -∑ i, ∑ j, Kr K i j * inner ℝ (w i) (w j) + ∑ i, landau (μ i) (g i) (s i) (‖w i‖ ^ 2)

/-- The Cartesian expression of the SL vector field (auxiliary). -/
noncomputable def cartLaw (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (w : Fin n → ℂ) (i : Fin n) : ℂ :=
  landauGain (μ i) (g i) (s i) (‖w i‖ ^ 2) • w i + ∑ j, (Kr K i j + Kr K j i) • w j

/-- The SL energy of a spine state is its Cartesian expression at `w_i = a_i e^{iφ_i}` (genuine amplitudes). -/
theorem slSpineEnergy_eq_cartEnergy (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) :
    slSpineEnergy K μ g s st = cartEnergy K μ g s (fun i => cart (st i)) := by
  unfold slSpineEnergy cartEnergy landauEnergy
  rw [energy_eq_cart]
  congr 1
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [norm_cart_sq]

/-- The SL law of a spine state is the Cartesian field at `w_i = a_i e^{iφ_i}`. -/
theorem slLaw_eq_cartLaw (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) (i : Fin n) :
    slLaw K μ g s st i = cartLaw K μ g s (fun i => cart (st i)) i := by
  unfold slLaw cartLaw
  rw [norm_cart_sq]

/-- In the polar chart the SL energy is a function of the Cartesian coordinates. -/
theorem slSpineEnergy_ofCart (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (w : Fin n → ℂ) :
    slSpineEnergy K μ g s (fun i => ofCart (w i)) = cartEnergy K μ g s w := by
  rw [slSpineEnergy_eq_cartEnergy]
  simp only [cart_ofCart]

/-- The SL law in the polar chart is the Cartesian field. -/
theorem slLaw_ofCart (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (w : Fin n → ℂ) (i : Fin n) :
    slLaw K μ g s (fun i => ofCart (w i)) i = cartLaw K μ g s w i := by
  rw [slLaw_eq_cartLaw]
  simp only [cart_ofCart]

/-- **THE FULL CARTESIAN GRADIENT.** On the coordinates `w : Fin n → ℂ` with the Cartesian metric
`⟪u, v⟫ = Σ_k Re(v_k ū_k)`, the SL energy has derivative `v ↦ −Σ_k ⟪F_k, v_k⟫` with `F = cartLaw`: the SL vector field
is minus the Cartesian gradient of A_H + Landau. -/
theorem cartEnergy_hasFDerivAt (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (w : Fin n → ℂ) :
    HasFDerivAt (cartEnergy K μ g s)
      (-∑ k, (innerSL ℝ (cartLaw K μ g s w k)).comp (ContinuousLinearMap.proj k : (Fin n → ℂ) →L[ℝ] ℂ)) w := by
  have hp : ∀ i, HasFDerivAt (fun u : Fin n → ℂ => u i) (ContinuousLinearMap.proj i : (Fin n → ℂ) →L[ℝ] ℂ) w :=
    fun i => hasFDerivAt_apply i w
  have hin : ∀ i j, HasFDerivAt (fun u : Fin n → ℂ => Kr K i j * inner ℝ (u i) (u j))
      (Kr K i j • ((fderivInnerCLM ℝ (w i, w j)).comp
        ((ContinuousLinearMap.proj i : (Fin n → ℂ) →L[ℝ] ℂ).prod (ContinuousLinearMap.proj j)))) w :=
    fun i j => ((hp i).inner ℝ (hp j)).const_mul (Kr K i j)
  have hV : ∀ i, HasFDerivAt (fun u : Fin n → ℂ => landau (μ i) (g i) (s i) (‖u i‖ ^ 2))
      ((-(landauGain (μ i) (g i) (s i) (‖w i‖ ^ 2)) / 2) •
        (2 • (innerSL ℝ (w i)).comp (ContinuousLinearMap.proj i : (Fin n → ℂ) →L[ℝ] ℂ))) w :=
    fun i => (landau_hasDerivAt _ _ _ _).comp_hasFDerivAt w (hp i).norm_sq
  have hsum := (HasFDerivAt.sum (u := Finset.univ) (fun i _ =>
      HasFDerivAt.sum (u := Finset.univ) (fun j _ => hin i j))).neg.add
    (HasFDerivAt.sum (u := Finset.univ) (fun i _ => hV i))
  convert hsum using 1
  · funext u
    simp [cartEnergy]
  · ext v
    simp only [ContinuousLinearMap.neg_apply, ContinuousLinearMap.add_apply, ContinuousLinearMap.sum_apply,
      ContinuousLinearMap.coe_comp', Function.comp_apply, innerSL_apply_apply, ContinuousLinearMap.proj_apply,
      ContinuousLinearMap.smul_apply, ContinuousLinearMap.prod_apply, fderivInnerCLM_apply, smul_eq_mul,
      cartLaw, inner_add_left, real_inner_smul_left, sum_inner]
    have hswap : ∑ k, ∑ j, Kr K j k * inner ℝ (w j) (v k) = ∑ i, ∑ j, Kr K i j * inner ℝ (w i) (v j) :=
      Finset.sum_comm
    have hsplit : ∑ k, ∑ j, (Kr K k j + Kr K j k) * inner ℝ (w j) (v k)
        = ∑ i, ∑ j, Kr K i j * inner ℝ (w j) (v i) + ∑ i, ∑ j, Kr K i j * inner ℝ (w i) (v j) := by
      rw [← hswap, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl (fun k _ => ?_)
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl (fun j _ => ?_)
      ring
    have hcomm : ∀ i j, inner ℝ (v i) (w j) = inner ℝ (w j) (v i) := fun i j => real_inner_comm _ _
    simp only [hcomm, nsmul_eq_mul, Nat.cast_ofNat]
    rw [Finset.sum_add_distrib, hsplit]
    simp only [mul_add, Finset.sum_add_distrib]
    have hV2 : ∑ i, -landauGain (μ i) (g i) (s i) (‖w i‖ ^ 2) / 2 * (2 * inner ℝ (w i) (v i))
        = -∑ i, landauGain (μ i) (g i) (s i) (‖w i‖ ^ 2) * inner ℝ (w i) (v i) := by
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      ring
    rw [hV2]
    ring

/-- **ITEM 1 — THE STUART–LANDAU LAW IS THE CARTESIAN GRADIENT FLOW OF A_H + LANDAU.** Move site `k` to the oscillator
`(|z|, arg z)` with Cartesian coordinate `z`. The SL energy, as a function of `z ∈ ℂ ≅ ℝ²`, has real gradient
`−slLaw_k` at the current point `z = w_k`. Every other site keeps its genuine amplitude and phase. -/
theorem slLaw_is_gradient (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) (k : Fin n) :
    HasGradientAt (fun z : ℂ => slSpineEnergy K μ g s (Function.update st k (ofCart z)))
      (-(slLaw K μ g s st k)) (cart (st k)) := by
  set W : Fin n → ℂ := fun i => cart (st i) with hW
  have hfun : (fun z : ℂ => slSpineEnergy K μ g s (Function.update st k (ofCart z)))
      = fun z => cartEnergy K μ g s (Function.update W k z) := by
    funext z
    rw [slSpineEnergy_eq_cartEnergy]
    congr 1
    funext i
    by_cases h : i = k
    · subst h; simp
    · simp [Function.update_of_ne h, hW]
  rw [hfun, hasGradientAt_iff_hasFDerivAt]
  have hupd := hasFDerivAt_update (𝕜 := ℝ) W (i := k) (W k)
  have hE : HasFDerivAt (cartEnergy K μ g s)
      (-∑ j, (innerSL ℝ (cartLaw K μ g s W j)).comp (ContinuousLinearMap.proj j : (Fin n → ℂ) →L[ℝ] ℂ))
      (Function.update W k (W k)) := by
    rw [Function.update_eq_self]; exact cartEnergy_hasFDerivAt K μ g s W
  have hc := hE.comp (W k) hupd
  convert hc using 1
  ext v
  rw [slLaw_eq_cartLaw]
  simp only [InnerProductSpace.toDual_apply_apply, inner_neg_left, ContinuousLinearMap.coe_comp',
    Function.comp_apply, ContinuousLinearMap.neg_apply, ContinuousLinearMap.sum_apply,
    innerSL_apply_apply, ContinuousLinearMap.proj_apply, ContinuousLinearMap.pi_apply]
  congr 1
  rw [Finset.sum_eq_single k]
  · simp [hW]
  · intro j _ hj
    simp [hj]
  · simp

/-- **THE SL LAW DESCENDS A_H + LANDAU.** Along a Cartesian trajectory `w(t)` that follows the SL law of its own
spine state `(|w_i|, arg w_i)`, the SL energy has derivative `−Σ_i |ẇ_i|² ≤ 0`. -/
theorem slLaw_descent (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (w : ℝ → Fin n → ℂ) (t : ℝ)
    (hw : ∀ i, HasDerivAt (fun τ => w τ i) (slLaw K μ g s (fun j => ofCart (w t j)) i) t) :
    HasDerivAt (fun τ => slSpineEnergy K μ g s (fun j => ofCart (w τ j)))
      (-∑ i, ‖slLaw K μ g s (fun j => ofCart (w t j)) i‖ ^ 2) t := by
  simp only [slSpineEnergy_ofCart, slLaw_ofCart] at hw ⊢
  have hv : HasDerivAt w (fun i => cartLaw K μ g s (w t) i) t := hasDerivAt_pi.2 hw
  have h := (cartEnergy_hasFDerivAt K μ g s (w t)).comp_hasDerivAt t hv
  convert h using 1
  simp only [ContinuousLinearMap.neg_apply, ContinuousLinearMap.sum_apply, ContinuousLinearMap.coe_comp',
    Function.comp_apply, innerSL_apply_apply, ContinuousLinearMap.proj_apply, real_inner_self_eq_norm_sq]

/-- Corollary: the SL energy is non-increasing along the SL law. -/
theorem slLaw_energy_nonincreasing (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (w : ℝ → Fin n → ℂ) (t : ℝ)
    (hw : ∀ i, HasDerivAt (fun τ => w τ i) (slLaw K μ g s (fun j => ofCart (w t j)) i) t) :
    deriv (fun τ => slSpineEnergy K μ g s (fun j => ofCart (w τ j))) t ≤ 0 := by
  rw [(slLaw_descent K μ g s w t hw).deriv]
  exact neg_nonpos.mpr (Finset.sum_nonneg (fun i _ => sq_nonneg _))

/-! ## 3. The polar form: Stuart–Landau and canon A_φ are the same A_H descent under different metrics -/

/-- The symmetrized coupling `K + Kᵀ` (still `≥ 0`). -/
def symC (K : Coupling (Fin n)) : Coupling (Fin n) := fun i j => K i j + K j i

theorem Kr_symC (K : Coupling (Fin n)) (i j : Fin n) : Kr (symC K) i j = Kr K i j + Kr K j i := by
  simp [Kr, symC]

/-- The half coupling `K/2` (the factor-2 convention `K_Lean = K_runtime/2`: the gradient of the double-sum A_H counts
each bond twice). -/
noncomputable def halfC (K : Coupling (Fin n)) : Coupling (Fin n) := fun i j => K i j / 2

/-- Spine A_φ in gradient form IS canon A_φ of the symmetrized coupling, at genuine amplitudes (no symmetry needed). -/
theorem phaseDrift_eq_canon_symC (K : Coupling (Fin n)) (st : State n) (i : Fin n) :
    phaseDrift K st i = canonPhaseFlow (symC K) 0 0 st i := by
  unfold phaseDrift canonPhaseFlow
  simp only [Pi.zero_apply, zero_add, add_zero, Kr_symC]
  rw [← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [show (st j).phase - (st i).phase = -((st i).phase - (st j).phase) by abel, Real.Angle.sin_neg]
  ring

/-- The angular part of the SL law: `Im(ẇ_i · w̄_i) = Σ_j (K_ij + K_ji) a_i a_j sin(φ_j − φ_i)`, the canon A_φ coupling
term of `K + Kᵀ`. The Landau term is purely radial. -/
theorem slLaw_mul_conj_im (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) (i : Fin n) :
    (slLaw K μ g s st i * (starRingEnd ℂ) (cart (st i))).im = canonPhaseFlow (symC K) 0 0 st i := by
  unfold slLaw canonPhaseFlow
  rw [add_mul, Finset.sum_mul, Complex.add_im, Complex.im_sum]
  simp only [Pi.zero_apply, zero_add, add_zero, Kr_symC]
  have h0 : (landauGain (μ i) (g i) (s i) (((st i).amp : ℝ) ^ 2) • cart (st i) *
      (starRingEnd ℂ) (cart (st i))).im = 0 := by
    rw [smul_mul_assoc, Complex.smul_im, Complex.mul_conj, Complex.ofReal_im, smul_zero]
  rw [h0, zero_add]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [smul_mul_assoc, Complex.smul_im, smul_eq_mul, ← amp_amp_sin]
  ring

/-- Projection of the SL law on any direction `cart o`: `Re(ẇ_i · conj(cart o)) = G_i ⟪cart o, w_i⟫ + Σ_j (K_ij + K_ji) ⟪cart o, w_j⟫`. -/
theorem slLaw_mul_conj_re (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) (i : Fin n) (o : Oscillator) :
    (slLaw K μ g s st i * (starRingEnd ℂ) (cart o)).re =
      landauGain (μ i) (g i) (s i) (((st i).amp : ℝ) ^ 2) * inner ℝ (cart o) (cart (st i))
        + ∑ j, (Kr K i j + Kr K j i) * inner ℝ (cart o) (cart (st j)) := by
  unfold slLaw
  rw [add_mul, Finset.sum_mul, Complex.add_re, Complex.re_sum]
  congr 1
  · rw [smul_mul_assoc, Complex.smul_re, smul_eq_mul, Complex.inner]
  · refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [smul_mul_assoc, Complex.smul_re, smul_eq_mul, Complex.inner]

/-- **POLAR VELOCITIES.** If `a(t) > 0` and `φ(t)` are differentiable at `t` and the Cartesian point
`(a cos φ, a sin φ)` has velocity `v`, then `ȧ = Re(v w̄)/a` and `φ̇ = Im(v w̄)/a²`, where `w = a e^{iφ}`. -/
theorem polar_velocity (a φ : ℝ → ℝ) (a' φ' : ℝ) (v : ℂ) (t : ℝ) (ha : 0 < a t)
    (hda : HasDerivAt a a' t) (hdφ : HasDerivAt φ φ' t)
    (hx : HasDerivAt (fun τ => a τ * Real.cos (φ τ)) v.re t)
    (hy : HasDerivAt (fun τ => a τ * Real.sin (φ τ)) v.im t) :
    a' = (v * (starRingEnd ℂ) ⟨a t * Real.cos (φ t), a t * Real.sin (φ t)⟩).re / a t ∧
      φ' = (v * (starRingEnd ℂ) ⟨a t * Real.cos (φ t), a t * Real.sin (φ t)⟩).im / a t ^ 2 := by
  have ex := hx.unique (hda.mul hdφ.cos)
  have ey := hy.unique (hda.mul hdφ.sin)
  have hc := Real.cos_sq_add_sin_sq (φ t)
  simp only [Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im]
  rw [ex, ey]
  constructor
  · rw [eq_div_iff ha.ne']
    linear_combination (-(a' * a t)) * hc
  · rw [eq_div_iff (pow_ne_zero 2 ha.ne')]
    linear_combination (-(φ' * a t ^ 2)) * hc

/-- The spine state with real amplitudes `a` (used where `a ≥ 0`) and real phases `φ`. -/
noncomputable def polarState (a φ : Fin n → ℝ) : State n := fun i => ⟨(φ i : Real.Angle), Real.toNNReal (a i)⟩

theorem polarState_amp (a φ : Fin n → ℝ) (i : Fin n) (ha : 0 ≤ a i) : ((polarState a φ i).amp : ℝ) = a i :=
  Real.coe_toNNReal _ ha

theorem cart_polarState (a φ : Fin n → ℝ) (i : Fin n) (ha : 0 ≤ a i) :
    cart (polarState a φ i) = ⟨a i * Real.cos (φ i), a i * Real.sin (φ i)⟩ := by
  apply Complex.ext
  · simp [cart, polarState, Real.coe_toNNReal _ ha, Real.Angle.cos_coe]
  · simp [cart, polarState, Real.coe_toNNReal _ ha, Real.Angle.sin_coe]

/-- **ITEM 4 — THE POLAR FORM OF THE STUART–LANDAU LAW.** Let the amplitudes `a_j(t) ≥ 0` (with `a_i(t) > 0`) and the
phases `φ_i(t)` be differentiable at `t`, and let the Cartesian coordinates `x_i = a_i cos φ_i`, `y_i = a_i sin φ_i`
follow the SL law. Then
* `φ̇_i = phaseDrift K θ i / a_i² = canonPhaseFlow (K + Kᵀ) 0 0 θ i / a_i²` — the SL phase velocity is `1/a_i²` times the
  canon A_φ coupling term;
* `ȧ_i = (μ_i + g_i a_i² − s_i a_i⁴) a_i + Σ_j (K_ij + K_ji) a_j cos(φ_i − φ_j)`. -/
theorem slLaw_polar (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (a φ : ℝ → Fin n → ℝ) (a' φ' : ℝ) (t : ℝ)
    (i : Fin n) (hnn : ∀ j, 0 ≤ a t j) (hai : 0 < a t i)
    (hda : HasDerivAt (fun τ => a τ i) a' t) (hdφ : HasDerivAt (fun τ => φ τ i) φ' t)
    (hx : HasDerivAt (fun τ => a τ i * Real.cos (φ τ i)) (slLaw K μ g s (polarState (a t) (φ t)) i).re t)
    (hy : HasDerivAt (fun τ => a τ i * Real.sin (φ τ i)) (slLaw K μ g s (polarState (a t) (φ t)) i).im t) :
    φ' = phaseDrift K (polarState (a t) (φ t)) i / a t i ^ 2 ∧
      φ' = canonPhaseFlow (symC K) 0 0 (polarState (a t) (φ t)) i / a t i ^ 2 ∧
      a' = landauGain (μ i) (g i) (s i) (a t i ^ 2) * a t i
        + ∑ j, (Kr K i j + Kr K j i) * a t j * Real.cos (φ t i - φ t j) := by
  obtain ⟨h1, h2⟩ := polar_velocity (fun τ => a τ i) (fun τ => φ τ i) a' φ' _ t hai hda hdφ hx hy
  have hw : (⟨a t i * Real.cos (φ t i), a t i * Real.sin (φ t i)⟩ : ℂ) = cart (polarState (a t) (φ t) i) :=
    (cart_polarState _ _ _ (hnn i)).symm
  rw [hw] at h1 h2
  rw [slLaw_mul_conj_im] at h2
  rw [slLaw_mul_conj_re] at h1
  refine ⟨by rw [phaseDrift_eq_canon_symC]; exact h2, h2, ?_⟩
  rw [h1, div_eq_iff hai.ne', add_mul, Finset.sum_mul]
  congr 1
  · rw [← amp_amp_cos, polarState_amp _ _ _ (hnn i), sub_self, Real.Angle.cos_zero]; ring
  · refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [← amp_amp_cos, polarState_amp _ _ _ (hnn i), polarState_amp _ _ _ (hnn j)]
    simp only [polarState, ← Real.Angle.coe_sub, Real.Angle.cos_coe]
    ring

/-- The SL energy depends on a state only through its Cartesian coordinates. -/
theorem slSpineEnergy_congr_cart (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) {st st' : State n}
    (h : ∀ i, cart (st i) = cart (st' i)) : slSpineEnergy K μ g s st = slSpineEnergy K μ g s st' := by
  rw [slSpineEnergy_eq_cartEnergy, slSpineEnergy_eq_cartEnergy]
  congr 1
  funext i
  exact h i

/-- Directional form of `slLaw_is_gradient`: moving site `k` along a differentiable curve `c` through `w_k`, the SL
energy changes at rate `−⟪slLaw_k, ċ⟫`. -/
theorem slSpineEnergy_site_hasDerivAt (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) (k : Fin n)
    (c : ℝ → ℂ) (v : ℂ) (τ : ℝ) (hc : HasDerivAt c v τ) (hcτ : c τ = cart (st k)) :
    HasDerivAt (fun σ => slSpineEnergy K μ g s (Function.update st k (ofCart (c σ))))
      (-(inner ℝ (slLaw K μ g s st k) v)) τ := by
  have hg := (slLaw_is_gradient K μ g s st k).hasFDerivAt
  rw [← hcτ] at hg
  have h := hg.comp_hasDerivAt τ hc
  convert h using 1
  simp [InnerProductSpace.toDual_apply_apply]

theorem slSpineEnergy_zero (K : Coupling (Fin n)) (st : State n) : slSpineEnergy K 0 0 0 st = energy K st := by
  simp [slSpineEnergy, landauEnergy, landau]

/-- **CANON A_φ IS −∂_φ A_H AT GENUINE AMPLITUDES.** Rotating site `k`'s phase by `θ` at fixed amplitude changes A_H at
rate `−phaseDrift K st k` (at `θ = 0`). The existing rooting (`phaseDrift_unit_eq_neg_kuramotoGrad`) is unit-amplitude;
this holds for every amplitude. -/
theorem energy_rotate_hasDerivAt (K : Coupling (Fin n)) (st : State n) (k : Fin n) :
    HasDerivAt (fun θ : ℝ => energy K (Function.update st k ⟨(st k).phase + (θ : Real.Angle), (st k).amp⟩))
      (-(phaseDrift K st k)) 0 := by
  have hang : ∀ θ : ℝ, (st k).phase + (θ : Real.Angle) = (((st k).phase.toReal + θ : ℝ) : Real.Angle) := by
    intro θ; rw [Real.Angle.coe_add, Real.Angle.coe_toReal]
  let c : ℝ → ℂ := fun θ => cart ⟨(st k).phase + (θ : Real.Angle), (st k).amp⟩
  have hc_eq : c = fun θ => ((((st k).amp : ℝ) * Real.cos ((st k).phase.toReal + θ) : ℝ) : ℂ)
      + ((((st k).amp : ℝ) * Real.sin ((st k).phase.toReal + θ) : ℝ) : ℂ) * I := by
    funext θ
    apply Complex.ext
    · simp only [c, cart_re, hang, Real.Angle.cos_coe, Complex.add_re, Complex.ofReal_re, Complex.mul_re,
        Complex.ofReal_im, Complex.I_re, Complex.I_im]
      ring
    · simp only [c, cart_im, hang, Real.Angle.sin_coe, Complex.add_im, Complex.ofReal_im, Complex.mul_im,
        Complex.ofReal_re, Complex.I_re, Complex.I_im]
      ring
  have h1 : HasDerivAt (fun θ : ℝ => ((st k).amp : ℝ) * Real.cos ((st k).phase.toReal + θ))
      (((st k).amp : ℝ) * (-Real.sin ((st k).phase.toReal + 0) * 1)) 0 :=
    (((hasDerivAt_id' (0 : ℝ)).const_add (st k).phase.toReal).cos).const_mul _
  have h2 : HasDerivAt (fun θ : ℝ => ((st k).amp : ℝ) * Real.sin ((st k).phase.toReal + θ))
      (((st k).amp : ℝ) * (Real.cos ((st k).phase.toReal + 0) * 1)) 0 :=
    (((hasDerivAt_id' (0 : ℝ)).const_add (st k).phase.toReal).sin).const_mul _
  have hcd : HasDerivAt c (I * cart (st k)) 0 := by
    rw [hc_eq]
    convert (h1.ofReal_comp).add ((h2.ofReal_comp).mul_const I) using 1
    apply Complex.ext
    · simp only [Complex.mul_re, Complex.I_re, Complex.I_im, cart_re, cart_im, Complex.add_re,
        Complex.ofReal_re, Complex.ofReal_im, add_zero, mul_one, Real.Angle.sin_toReal]
      ring
    · simp only [Complex.mul_im, Complex.I_re, Complex.I_im, cart_re, cart_im, Complex.add_im,
        Complex.ofReal_re, Complex.ofReal_im, add_zero, mul_one, Real.Angle.cos_toReal]
      ring
  have hc0 : c 0 = cart (st k) := by simp [c]
  have hE := slSpineEnergy_site_hasDerivAt K 0 0 0 st k c (I * cart (st k)) 0 hcd hc0
  have hfun : (fun θ : ℝ => energy K (Function.update st k ⟨(st k).phase + (θ : Real.Angle), (st k).amp⟩)) =
      fun θ => slSpineEnergy K 0 0 0 (Function.update st k (ofCart (c θ))) := by
    funext θ
    rw [← slSpineEnergy_zero]
    apply slSpineEnergy_congr_cart
    intro i
    by_cases h : i = k
    · subst h; simp [c]
    · simp [Function.update_of_ne h]
  rw [hfun]
  convert hE using 1
  rw [phaseDrift_eq_canon_symC, ← slLaw_mul_conj_im K 0 0 0 st k, Complex.inner]
  simp only [Complex.mul_re, Complex.mul_im, Complex.I_re, Complex.I_im, Complex.conj_re, Complex.conj_im]
  ring

/-- **SL RADIAL VELOCITY IS −∂_a (A_H + V).** Moving site `k` radially, `w_k ↦ w_k + τ e^{iφ_k}`, changes the SL energy at
rate `−[(μ_k + g_k a_k² − s_k a_k⁴) a_k + Σ_j (K_kj + K_jk) a_j cos(φ_k − φ_j)]`, minus the SL amplitude velocity of
`slLaw_polar`. -/
theorem slSpineEnergy_radial_hasDerivAt (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) (k : Fin n) :
    HasDerivAt (fun τ : ℝ =>
        slSpineEnergy K μ g s (Function.update st k (ofCart (cart (st k) + τ • cart ⟨(st k).phase, 1⟩))))
      (-(landauGain (μ k) (g k) (s k) (((st k).amp : ℝ) ^ 2) * ((st k).amp : ℝ)
        + ∑ j, (Kr K k j + Kr K j k) * ((st j).amp : ℝ) * Real.Angle.cos ((st k).phase - (st j).phase))) 0 := by
  have hc : HasDerivAt (fun τ : ℝ => cart (st k) + τ • cart ⟨(st k).phase, 1⟩) (cart ⟨(st k).phase, 1⟩) 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).smul_const (cart ⟨(st k).phase, 1⟩)).const_add (cart (st k))
  have hE := slSpineEnergy_site_hasDerivAt K μ g s st k _ _ 0 hc (by simp)
  convert hE using 2
  rw [real_inner_comm, Complex.inner, slLaw_mul_conj_re]
  congr 1
  · rw [← amp_amp_cos, sub_self, Real.Angle.cos_zero]; simp
  · refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [← amp_amp_cos]; simp only [NNReal.coe_one]; ring

/-! ## 4. Two licensed amplitude laws: Stuart–Landau and the Fisher form `ampDrift` -/

/-- The SL relaxation rate toward a fixed amplitude `a*`: minus the divided difference of
`F(a) = (μ + g a² − s a⁴) a` between `a` and `a*`. -/
noncomputable def slRate (μ g s a astar : ℝ) : ℝ :=
  -(μ + g * (a ^ 2 + a * astar + astar ^ 2)
    - s * (a ^ 4 + a ^ 3 * astar + a ^ 2 * astar ^ 2 + a * astar ^ 3 + astar ^ 4))

/-- **SL AMPLITUDE LAW = FISHER LAW WITH A STATE-DEPENDENT RATE (exact).** If `a*` is a fixed point of the SL radial law
with local field `h` (`(μ + g a*² − s a*⁴) a* + h = 0`), then for every amplitude `a`
`(μ + g a² − s a⁴) a + h = ampDrift (slRate μ g s a a*) a* a`, i.e. `= slRate · (a* − a)`. -/
theorem slRadial_eq_ampDrift (μ g s h a astar : ℝ) (hfix : landauGain μ g s (astar ^ 2) * astar + h = 0) :
    landauGain μ g s (a ^ 2) * a + h = ampDrift (slRate μ g s a astar) astar a := by
  have hh : h = -(landauGain μ g s (astar ^ 2) * astar) := by linarith
  rw [hh]
  unfold landauGain ampDrift slRate
  ring

/-- **Fixed points agree.** Where the SL rate is nonzero, the SL radial law and the Fisher law `ampDrift (slRate) a* a`
both vanish exactly at `a = a*` (`Spine.ampDrift_fixed_point`). -/
theorem slRadial_fixed_point_iff (μ g s h a astar : ℝ) (hfix : landauGain μ g s (astar ^ 2) * astar + h = 0)
    (hrate : slRate μ g s a astar ≠ 0) :
    (landauGain μ g s (a ^ 2) * a + h = 0 ↔ a = astar) ∧ (ampDrift (slRate μ g s a astar) astar a = 0 ↔ a = astar) := by
  refine ⟨?_, ampDrift_fixed_point hrate⟩
  rw [slRadial_eq_ampDrift μ g s h a astar hfix]
  exact ampDrift_fixed_point hrate

/-- **Flow directions agree.** Where the SL rate is positive, the SL radial law has the sign of `a* − a`, as the
Fisher law does. -/
theorem slRadial_pos_iff (μ g s h a astar : ℝ) (hfix : landauGain μ g s (astar ^ 2) * astar + h = 0)
    (hrate : 0 < slRate μ g s a astar) : 0 < landauGain μ g s (a ^ 2) * a + h ↔ a < astar := by
  rw [slRadial_eq_ampDrift μ g s h a astar hfix]
  unfold ampDrift
  constructor
  · intro hp
    by_contra hc
    have hc' : astar ≤ a := not_lt.mp hc
    have : slRate μ g s a astar * (astar - a) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hrate.le (by linarith)
    linarith
  · intro hl; exact mul_pos hrate (by linarith)

/-- **First-order agreement.** At the fixed point the SL radial law has slope `−slRate a* a*`, so near a linearly
stable fixed point (`slRate a* a* > 0`) it is the Fisher law with rate `slRate a* a*` and target `a*` to first order. -/
theorem slRadial_hasDerivAt_fixed (μ g s h astar : ℝ) :
    HasDerivAt (fun a => landauGain μ g s (a ^ 2) * a + h) (-(slRate μ g s astar astar)) astar := by
  have hpoly : (fun a => landauGain μ g s (a ^ 2) * a + h) = fun a => μ * a + g * a ^ 3 - s * a ^ 5 + h := by
    funext a; unfold landauGain; ring
  rw [hpoly]
  have h := ((((hasDerivAt_id' astar).const_mul μ).add ((hasDerivAt_pow 3 astar).const_mul g)).sub
    ((hasDerivAt_pow 5 astar).const_mul s)).add_const h
  convert h using 1
  unfold slRate
  push_cast
  ring

/-- Uncoupled case (`h = 0`) with a nonzero fixed amplitude `a*` (`μ + g a*² − s a*⁴ = 0`): the rate is
`a (a + a*)(s (a² + a*²) − g)`. -/
theorem slRate_uncoupled (μ g s a astar : ℝ) (hfix : landauGain μ g s (astar ^ 2) = 0) :
    slRate μ g s a astar = a * (a + astar) * (s * (a ^ 2 + astar ^ 2) - g) := by
  have hμ : μ = -(g * astar ^ 2) + s * (astar ^ 2) ^ 2 := by unfold landauGain at hfix; linarith
  rw [hμ]
  unfold slRate
  ring

/-- Uncoupled positivity: for `a > 0`, `a* ≥ 0` and `s (a² + a*²) > g`, the SL rate is positive. In particular for every
`a > 0` when `g < 0 ≤ s` (the supercritical units). -/
theorem slRate_uncoupled_pos (μ g s a astar : ℝ) (hfix : landauGain μ g s (astar ^ 2) = 0) (ha : 0 < a)
    (hs : 0 ≤ astar) (hgs : g < s * (a ^ 2 + astar ^ 2)) : 0 < slRate μ g s a astar := by
  rw [slRate_uncoupled μ g s a astar hfix]
  exact mul_pos (mul_pos ha (by linarith)) (by linarith)

/-- **THE ORGANISM'S P/L UNITS.** For the supercritical cubic (`g = −1`, `s = 0`, `μ ≥ 0`, uncoupled), on the whole
half-line the SL amplitude law IS the Fisher law with target `√μ` and rate `a (a + √μ)`, which is positive for `a > 0`:
`(μ − a²) a = ampDrift (a (a + √μ)) √μ a`. -/
theorem slRadial_cubic_eq_ampDrift (μ a : ℝ) (hμ : 0 ≤ μ) :
    landauGain μ (-1) 0 (a ^ 2) * a = ampDrift (a * (a + Real.sqrt μ)) (Real.sqrt μ) a := by
  have hs := Real.sq_sqrt hμ
  unfold landauGain ampDrift
  linear_combination (-a) * hs

/-- **Where the two laws differ.** With a nonzero fixed amplitude `a*` (uncoupled), the SL radial law also vanishes at
`a = 0` (its rate `slRate μ g s 0 a*` is 0 there), whereas the Fisher law `ampDrift γ r a` with `γ ≠ 0` has the single
fixed point `a = r` (`Spine.ampDrift_fixed_point`). -/
theorem slRadial_uncoupled_zero_fixed (μ g s astar : ℝ) (hfix : landauGain μ g s (astar ^ 2) = 0) :
    landauGain μ g s (0 ^ 2) * 0 = 0 ∧ landauGain μ g s (astar ^ 2) * astar = 0 ∧ slRate μ g s 0 astar = 0 := by
  refine ⟨by ring, by rw [hfix, zero_mul], ?_⟩
  rw [slRate_uncoupled μ g s 0 astar hfix]
  ring

/-- **THE ORGANISM'S HIDDEN UNITS (w1 gate body: `mu_h = −0.2`, `g_h = 1`, `s6_h = 1`).** The engaged amplitude
`a* = √ρ₊`, `ρ₊ = (1 + √(1/5))/2`, is a fixed point; the SL amplitude law IS the Fisher law toward `a*` with rate
`slRate`, and that rate is positive on the engaged basin `a² > ρ₋ = (1 − √(1/5))/2`. -/
theorem organism_hidden_unit_fisher (a : ℝ) :
    landauGain (-1 / 5) 1 1 (a ^ 2) * a
        = ampDrift (slRate (-1 / 5) 1 1 a (Real.sqrt ((1 + Real.sqrt (1 / 5)) / 2)))
            (Real.sqrt ((1 + Real.sqrt (1 / 5)) / 2)) a ∧
      (0 < a → (1 - Real.sqrt (1 / 5)) / 2 < a ^ 2 →
        0 < slRate (-1 / 5) 1 1 a (Real.sqrt ((1 + Real.sqrt (1 / 5)) / 2))) := by
  have h5 : Real.sqrt (1 / 5) ^ 2 = 1 / 5 := Real.sq_sqrt (by norm_num)
  have h5nn : 0 ≤ Real.sqrt (1 / 5) := Real.sqrt_nonneg _
  have hρ : 0 ≤ (1 + Real.sqrt (1 / 5)) / 2 := by positivity
  have hs2 : Real.sqrt ((1 + Real.sqrt (1 / 5)) / 2) ^ 2 = (1 + Real.sqrt (1 / 5)) / 2 := Real.sq_sqrt hρ
  have hfix : landauGain (-1 / 5) 1 1 (Real.sqrt ((1 + Real.sqrt (1 / 5)) / 2) ^ 2) = 0 := by
    rw [hs2]; unfold landauGain; linear_combination (-1 / 4) * h5
  refine ⟨?_, ?_⟩
  · have h := slRadial_eq_ampDrift (-1 / 5) 1 1 0 a (Real.sqrt ((1 + Real.sqrt (1 / 5)) / 2))
      (by rw [hfix, zero_mul, add_zero])
    rwa [add_zero] at h
  intro ha hbasin
  apply slRate_uncoupled_pos _ _ _ _ _ hfix ha (Real.sqrt_nonneg _)
  rw [hs2]
  linarith

/-! ## 5. ROOTING the amplitude joint-ascent objects (`AmplitudeJointCoherenceAscent`) -/

section AmplitudeJointRooting

open JointCoherenceAscent SpineCoherenceAscent

variable {m : ℕ}

/-- The spine state with real Cartesian coordinates `(x_i, y_i)`: amplitude `√(x_i² + y_i²)`, phase `arg(x_i + i y_i)`. -/
noncomputable def ofXY (x y : Fin n → ℝ) : State n := fun i => ofCart ⟨x i, y i⟩

@[simp] theorem cart_ofXY (x y : Fin n → ℝ) (i : Fin n) : cart (ofXY x y i) = ⟨x i, y i⟩ := cart_ofCart _

theorem ofXY_amp_sq (x y : Fin n → ℝ) (i : Fin n) : ((ofXY x y i).amp : ℝ) ^ 2 = x i ^ 2 + y i ^ 2 := by
  rw [← norm_cart_sq, cart_ofXY, Complex.sq_norm, Complex.normSq_apply]
  ring

/-- Bond sums: for the bond-induced coupling, `Σ_ij K_ij f(i, j) = Σ_e k_e f(src e, dst e)`. -/
theorem bond_sum (gr : BondGraph n m) (k : Fin m → NNReal) (f : Fin n → Fin n → ℝ) :
    ∑ i, ∑ j, Kr (bondCoupling gr k) i j * f i j = ∑ e, (k e : ℝ) * f (gr.src e) (gr.dst e) := by
  unfold Kr bondCoupling
  simp only [NNReal.coe_sum, Finset.sum_mul]
  have hterm : ∀ (e : Fin m) (i j : Fin n),
      ((if gr.src e = i ∧ gr.dst e = j then k e else 0 : NNReal) : ℝ) * f i j
        = if gr.dst e = j then (if gr.src e = i then (k e : ℝ) * f i j else 0) else 0 := by
    intro e i j
    by_cases h1 : gr.src e = i <;> by_cases h2 : gr.dst e = j <;> simp [h1, h2]
  simp_rw [hterm]
  have hswap : (∑ i : Fin n, ∑ j : Fin n, ∑ e : Fin m,
        (if gr.dst e = j then (if gr.src e = i then (k e : ℝ) * f i j else 0) else 0))
      = ∑ e : Fin m, ∑ i : Fin n, ∑ j : Fin n,
        (if gr.dst e = j then (if gr.src e = i then (k e : ℝ) * f i j else 0) else 0) := by
    calc _ = ∑ i : Fin n, ∑ e : Fin m, ∑ j : Fin n,
          (if gr.dst e = j then (if gr.src e = i then (k e : ℝ) * f i j else 0) else 0) :=
          Finset.sum_congr rfl (fun i _ => Finset.sum_comm)
      _ = _ := Finset.sum_comm
  rw [hswap]
  refine Finset.sum_congr rfl (fun e _ => ?_)
  simp [Finset.sum_ite_eq]

/-- The bond pull is the SL coupling force of the bond-induced coupling: `pull_i(z) = Σ_j (K_ij + K_ji) z_j`. -/
theorem bondPull_eq (gr : BondGraph n m) (k : Fin m → NNReal) (z : Fin n → ℝ) (i : Fin n) :
    AmplitudeJointCoherenceAscent.bondPull gr (fun e => (k e : ℝ)) z i
      = ∑ j, (Kr (bondCoupling gr k) i j + Kr (bondCoupling gr k) j i) * z j := by
  have hA : ∑ j, Kr (bondCoupling gr k) i j * z j = ∑ e, (k e : ℝ) * (if i = gr.src e then z (gr.dst e) else 0) := by
    have h := bond_sum gr k (fun i' j => if i' = i then z j else 0)
    have hl : ∑ i', ∑ j, Kr (bondCoupling gr k) i' j * (if i' = i then z j else 0)
        = ∑ j, Kr (bondCoupling gr k) i j * z j := by
      rw [Finset.sum_eq_single i]
      · simp
      · intro b _ hb; simp [hb]
      · simp
    rw [hl] at h
    rw [h]
    refine Finset.sum_congr rfl (fun e _ => ?_)
    by_cases he : gr.src e = i
    · simp [he]
    · simp [he, Ne.symm he]
  have hB : ∑ j, Kr (bondCoupling gr k) j i * z j = ∑ e, (k e : ℝ) * (if i = gr.dst e then z (gr.src e) else 0) := by
    have h := bond_sum gr k (fun i' j => if j = i then z i' else 0)
    have hl : ∑ i', ∑ j, Kr (bondCoupling gr k) i' j * (if j = i then z i' else 0)
        = ∑ j, Kr (bondCoupling gr k) j i * z j := by
      refine Finset.sum_congr rfl (fun i' _ => ?_)
      rw [Finset.sum_eq_single i]
      · simp
      · intro b _ hb; simp [hb]
      · simp
    rw [hl] at h
    rw [h]
    refine Finset.sum_congr rfl (fun e _ => ?_)
    by_cases he : gr.dst e = i
    · simp [he]
    · simp [he, Ne.symm he]
  unfold AmplitudeJointCoherenceAscent.bondPull
  simp only [add_mul, Finset.sum_add_distrib, hA, hB, mul_add]

/-- **ITEM 2 — ROOTING THE AMPLITUDE-WEIGHTED A_H.** The coupling part of `AmplitudeJointCoherenceAscent.slEnergy`,
`−Σ_e k_e (x_s x_d + y_s y_d)`, IS spine A_H of the bond-induced coupling at the state with amplitude `|w|` and phase
`arg w`. Genuine amplitudes; nonnegative bond strengths. -/
theorem energy_bond_eq_neg_ampAlign (gr : BondGraph n m) (k : Fin m → NNReal) (x y : Fin n → ℝ) :
    energy (bondCoupling gr k) (ofXY x y)
      = -∑ e, (k e : ℝ) * AmplitudeJointCoherenceAscent.ampAlign gr x y e := by
  rw [energy_eq_cart, bond_sum]
  congr 1
  refine Finset.sum_congr rfl (fun e _ => ?_)
  simp only [cart_ofXY, Complex.inner, Complex.mul_re, Complex.conj_re, Complex.conj_im,
    AmplitudeJointCoherenceAscent.ampAlign]
  ring

/-- **ROOTING ampAlign.** The amplitude-weighted alignment of bond `e` IS minus spine A_H of the single unit bond `e`. -/
theorem ampAlign_eq_neg_energy_unitBond (gr : BondGraph n m) (x y : Fin n → ℝ) (e : Fin m) :
    AmplitudeJointCoherenceAscent.ampAlign gr x y e = -energy (bondCoupling gr (Pi.single e 1)) (ofXY x y) := by
  rw [energy_bond_eq_neg_ampAlign, neg_neg, Finset.sum_eq_single e]
  · simp
  · intro b _ hb; simp [hb]
  · simp

/-- `ampAlign` in polar form: `a_s a_d cos(φ_s − φ_d)` at the spine state `(|w|, arg w)`. -/
theorem ampAlign_eq_polar (gr : BondGraph n m) (x y : Fin n → ℝ) (e : Fin m) :
    AmplitudeJointCoherenceAscent.ampAlign gr x y e
      = ((ofXY x y (gr.src e)).amp : ℝ) * ((ofXY x y (gr.dst e)).amp : ℝ)
        * Real.Angle.cos ((ofXY x y (gr.src e)).phase - (ofXY x y (gr.dst e)).phase) := by
  rw [amp_amp_cos]
  simp only [cart_ofXY, Complex.inner, Complex.mul_re, Complex.conj_re, Complex.conj_im,
    AmplitudeJointCoherenceAscent.ampAlign]
  ring

/-- **ITEM 2 — ROOTING slEnergy (undriven).** With the Landau potential, the undriven `slEnergy` IS the spine SL energy
(A_H of the bond-induced coupling + Landau) at the state `(|w|, arg w)`. -/
theorem slEnergy_undriven_eq_spine (μ g s : ℝ) (gr : BondGraph n m) (k : Fin m → NNReal) (x y : Fin n → ℝ) :
    AmplitudeJointCoherenceAscent.slEnergy (landau μ g s) gr 0 0 x y (fun e => (k e : ℝ))
      = slSpineEnergy (bondCoupling gr k) (fun _ => μ) (fun _ => g) (fun _ => s) (ofXY x y) := by
  unfold AmplitudeJointCoherenceAscent.slEnergy slSpineEnergy landauEnergy
  rw [energy_bond_eq_neg_ampAlign]
  simp only [ofXY_amp_sq, Pi.zero_apply, mul_zero, add_zero, Finset.sum_const_zero, sub_zero]
  ring

/-- **ITEM 2 — ROOTING slFreeCapital.** The amplitude free capital IS `−(A_H + Landau) − Σ_e U(k_e)` on the spine. -/
theorem slFreeCapital_eq_spine (μ g s r : ℝ) (gr : BondGraph n m) (k : Fin m → NNReal) (x y : Fin n → ℝ) :
    AmplitudeJointCoherenceAscent.slFreeCapital (landau μ g s) gr r x y (fun e => (k e : ℝ))
      = -slSpineEnergy (bondCoupling gr k) (fun _ => μ) (fun _ => g) (fun _ => s) (ofXY x y)
        - ∑ e, clrCost r (k e) := by
  unfold AmplitudeJointCoherenceAscent.slFreeCapital slSpineEnergy landauEnergy
  rw [energy_bond_eq_neg_ampAlign]
  simp only [ofXY_amp_sq]
  ring

/-- **ROOTING THE STATE FLOW (x).** The undriven Landau `slGradX` is minus the real part of the spine SL law. -/
theorem slGradX_eq_neg_slLaw_re (μ g s : ℝ) (gr : BondGraph n m) (k : Fin m → NNReal) (x y : Fin n → ℝ)
    (i : Fin n) :
    AmplitudeJointCoherenceAscent.slGradX (fun ρ => -(landauGain μ g s ρ) / 2) gr 0 x y (fun e => (k e : ℝ)) i
      = -(slLaw (bondCoupling gr k) (fun _ => μ) (fun _ => g) (fun _ => s) (ofXY x y) i).re := by
  unfold AmplitudeJointCoherenceAscent.slGradX slLaw
  rw [bondPull_eq]
  simp only [Complex.add_re, Complex.re_sum, Complex.smul_re, smul_eq_mul, cart_ofXY, ofXY_amp_sq,
    Pi.zero_apply, sub_zero]
  ring

/-- **ROOTING THE STATE FLOW (y).** -/
theorem slGradY_eq_neg_slLaw_im (μ g s : ℝ) (gr : BondGraph n m) (k : Fin m → NNReal) (x y : Fin n → ℝ)
    (i : Fin n) :
    AmplitudeJointCoherenceAscent.slGradY (fun ρ => -(landauGain μ g s ρ) / 2) gr 0 x y (fun e => (k e : ℝ)) i
      = -(slLaw (bondCoupling gr k) (fun _ => μ) (fun _ => g) (fun _ => s) (ofXY x y) i).im := by
  unfold AmplitudeJointCoherenceAscent.slGradY slLaw
  rw [bondPull_eq]
  simp only [Complex.add_im, Complex.im_sum, Complex.smul_im, smul_eq_mul, cart_ofXY, ofXY_amp_sq,
    Pi.zero_apply, sub_zero]
  ring

end AmplitudeJointRooting

/-! ## 6. The clamp drive at genuine amplitudes (the organism's `h e^{iψ}` term) -/

@[simp] theorem landau_zero (ρ : ℝ) : landau 0 0 0 ρ = 0 := by simp [landau]

/-- **THE CLAMP AT GENUINE AMPLITUDES.** Spine A_H of the clamp coupling (`SpineDrive.clampCoupling`: free block `K`, each
free site bonded with `h_i/2` each way to a held reference site) on free sites `st` and references `r`, with genuine
amplitudes on both, is the free A_H minus `Σ_i h_i ⟪w_i, u_i⟫ = Σ_i h_i a_i b_i cos(φ_i − ψ_i)`. This extends
`SpineDrive.energy_clamp_eq_driven` (unit amplitudes) to every amplitude. -/
theorem energy_clamp_append (K : Coupling (Fin n)) (h : Fin n → NNReal) (st r : State n) :
    energy (SpineDrive.clampCoupling K h) (Fin.append st r)
      = energy K st - ∑ i, (h i : ℝ) * inner ℝ (cart (st i)) (cart (r i)) := by
  rw [energy_eq_cart, energy_eq_cart]
  unfold SpineDrive.clampCoupling Kr
  simp only [Fin.sum_univ_add, Fin.addCases_left, Fin.addCases_right, Fin.append_left, Fin.append_right]
  have h1 : ∀ x : Fin n, ∑ y, ((if x = y then h x / 2 else 0 : NNReal) : ℝ) * inner ℝ (cart (st x)) (cart (r y))
      = (h x : ℝ) / 2 * inner ℝ (cart (st x)) (cart (r x)) := by
    intro x
    rw [Finset.sum_eq_single x (fun y _ hy => by simp [Ne.symm hy]) (by simp)]
    simp
  have h2 : ∀ x : Fin n, ∑ y, ((if x = y then h x / 2 else 0 : NNReal) : ℝ) * inner ℝ (cart (r x)) (cart (st y))
      = (h x : ℝ) / 2 * inner ℝ (cart (st x)) (cart (r x)) := by
    intro x
    rw [Finset.sum_eq_single x (fun y _ hy => by simp [Ne.symm hy]) (by simp)]
    simp [real_inner_comm]
  simp only [h1, h2, NNReal.coe_zero, zero_mul, Finset.sum_const_zero, add_zero, Finset.sum_add_distrib]
  have hsplit : ∑ x, (h x : ℝ) * inner ℝ (cart (st x)) (cart (r x))
      = ∑ x, (h x : ℝ) / 2 * inner ℝ (cart (st x)) (cart (r x))
        + ∑ x, (h x : ℝ) / 2 * inner ℝ (cart (st x)) (cart (r x)) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun x _ => by ring)
  rw [hsplit]
  ring

/-- **THE CLAMP DRIVE IS THE SL LAW OF THE CLAMP COUPLING.** At a free site, the SL law of the clamp coupling is the free
SL law plus `h_i · u_i`, `u_i` the reference's Cartesian coordinate. With unit-amplitude references at phase `ψ_i` the
added term is the organism's drive `h_i e^{iψ_i}` (`langevin`: `clamp_strength · exp(i·cue)` on masked sites). -/
theorem slLaw_clamp_free (K : Coupling (Fin n)) (h : Fin n → NNReal) (μ g s μr gr sr : Fin n → ℝ) (st r : State n)
    (i : Fin n) :
    slLaw (SpineDrive.clampCoupling K h) (Fin.append μ μr) (Fin.append g gr) (Fin.append s sr) (Fin.append st r)
        (Fin.castAdd n i)
      = slLaw K μ g s st i + (h i : ℝ) • cart (r i) := by
  unfold slLaw SpineDrive.clampCoupling Kr
  simp only [Fin.sum_univ_add, Fin.addCases_left, Fin.addCases_right, Fin.append_left, Fin.append_right]
  rw [add_assoc]
  congr 2
  rw [Finset.sum_eq_single i]
  · simp only [if_true, NNReal.coe_div, NNReal.coe_ofNat]
    congr 1
    ring
  · intro b _ hb
    simp [Ne.symm hb, hb]
  · simp

/-- The organism's clamp: reference oscillators of unit amplitude at the cue phases `ψ`. -/
noncomputable def cueState (ψ : Fin n → ℝ) : State n := fun i => ⟨(ψ i : Real.Angle), 1⟩

theorem cart_cueState (ψ : Fin n → ℝ) (i : Fin n) :
    cart (cueState ψ i) = ⟨Real.cos (ψ i), Real.sin (ψ i)⟩ := by
  apply Complex.ext <;> simp [cart, cueState, Real.Angle.cos_coe, Real.Angle.sin_coe]

/-- **THE ORGANISM'S CLAMP DRIVE, EXACTLY.** With clamp strengths `h_i ≥ 0` (the organism's `clamp_strength` on masked
sites, 0 elsewhere) and unit references at the cue phases, the free-site SL law is the free law plus
`h_i (cos ψ_i + i sin ψ_i) = h_i e^{iψ_i}`. -/
theorem slLaw_clamp_cue (K : Coupling (Fin n)) (h : Fin n → NNReal) (μ g s μr gr sr : Fin n → ℝ) (st : State n)
    (ψ : Fin n → ℝ) (i : Fin n) :
    slLaw (SpineDrive.clampCoupling K h) (Fin.append μ μr) (Fin.append g gr) (Fin.append s sr)
        (Fin.append st (cueState ψ)) (Fin.castAdd n i)
      = slLaw K μ g s st i + (h i : ℝ) • (⟨Real.cos (ψ i), Real.sin (ψ i)⟩ : ℂ) := by
  rw [slLaw_clamp_free, cart_cueState]

/-- **THE ORGANISM'S DRIFT (its covered pieces), EXACTLY.** Take a real, symmetric, nonnegative coupling matrix `C`
(organism: `w @ C.T`), per-unit Landau parameters `(μ, g, s)` (organism: `mu_g_vectors`) and clamp strengths `h ≥ 0` at
cue phases `ψ` (organism: `drive[:, P] = clamp_strength · exp(i·cue)` on masked sites, `h = 0` elsewhere). Then the
organism's drift `(μ_i + g_i|w_i|² − s_i|w_i|⁴) w_i + Σ_j C_ij w_j + h_i e^{iψ_i}` IS the spine SL law of the clamp
coupling of `C/2` at free site `i`, with free sites `(|w|, arg w)` and unit references at the cue phases. -/
theorem organism_drift_eq_slLaw (C : Coupling (Fin n)) (hC : ∀ i j, C i j = C j i) (h : Fin n → NNReal)
    (μ g s ψ : Fin n → ℝ) (w : Fin n → ℂ) (i : Fin n) :
    (landauGain (μ i) (g i) (s i) (‖w i‖ ^ 2) : ℂ) * w i + ∑ j, ((C i j : ℝ) : ℂ) * w j
        + ((h i : ℝ) : ℂ) * Complex.exp ((ψ i : ℂ) * I)
      = slLaw (SpineDrive.clampCoupling (halfC C) h) (Fin.append μ 0) (Fin.append g 0) (Fin.append s 0)
          (Fin.append (fun j => ofCart (w j)) (cueState ψ)) (Fin.castAdd n i) := by
  rw [slLaw_clamp_cue, slLaw_ofCart]
  unfold cartLaw
  have hC2 : ∀ j, Kr (halfC C) i j + Kr (halfC C) j i = (C i j : ℝ) := by
    intro j
    simp only [Kr, halfC, NNReal.coe_div, NNReal.coe_ofNat, hC j i]
    ring
  simp only [hC2, Complex.real_smul]
  have hexp : Complex.exp ((ψ i : ℂ) * I) = (⟨Real.cos (ψ i), Real.sin (ψ i)⟩ : ℂ) := by
    apply Complex.ext
    · rw [Complex.exp_ofReal_mul_I_re]
    · rw [Complex.exp_ofReal_mul_I_im]
  rw [hexp]

section AmplitudeJointDrive

open JointCoherenceAscent SpineCoherenceAscent

variable {m : ℕ}

/-- **ITEM 2 — ROOTING slEnergy WITH THE DRIVE.** The full driven `slEnergy` (Landau potential, bond couplings, sensory
drive `u = ux + i uy`) IS the spine SL energy of the clamp coupling (`h = 1`) on the free sites `(|w|, arg w)` plus held
references `(|u|, arg u)`, with the Landau potential on the free sites only. -/
theorem slEnergy_eq_spine_clamp (μ g s : ℝ) (gr : BondGraph n m) (k : Fin m → NNReal) (ux uy x y : Fin n → ℝ) :
    AmplitudeJointCoherenceAscent.slEnergy (landau μ g s) gr ux uy x y (fun e => (k e : ℝ))
      = slSpineEnergy (SpineDrive.clampCoupling (bondCoupling gr k) 1)
          (Fin.append (fun _ => μ) 0) (Fin.append (fun _ => g) 0) (Fin.append (fun _ => s) 0)
          (Fin.append (ofXY x y) (ofXY ux uy)) := by
  unfold slSpineEnergy
  rw [energy_clamp_append, energy_bond_eq_neg_ampAlign]
  unfold AmplitudeJointCoherenceAscent.slEnergy landauEnergy
  simp only [Fin.sum_univ_add, Fin.append_left, Fin.append_right, Pi.zero_apply, landau_zero,
    Finset.sum_const_zero, add_zero, ofXY_amp_sq, cart_ofXY, Pi.one_apply, NNReal.coe_one, one_mul,
    Complex.inner, Complex.mul_re, Complex.conj_re, Complex.conj_im]
  have hd : ∑ i, (ux i * x i - uy i * -y i) = ∑ i, (x i * ux i + y i * uy i) :=
    Finset.sum_congr rfl (fun i _ => by ring)
  rw [hd]
  ring

/-- **ROOTING slDrivenCapital.** -/
theorem slDrivenCapital_eq_spine (μ g s r : ℝ) (gr : BondGraph n m) (k : Fin m → NNReal) (ux uy x y : Fin n → ℝ) :
    AmplitudeJointCoherenceAscent.slDrivenCapital (landau μ g s) gr r ux uy x y (fun e => (k e : ℝ))
      = -(slSpineEnergy (SpineDrive.clampCoupling (bondCoupling gr k) 1)
          (Fin.append (fun _ => μ) 0) (Fin.append (fun _ => g) 0) (Fin.append (fun _ => s) 0)
          (Fin.append (ofXY x y) (ofXY ux uy)) + ∑ e, clrCost r (k e)) := by
  unfold AmplitudeJointCoherenceAscent.slDrivenCapital
  rw [slEnergy_eq_spine_clamp]

/-- **ROOTING THE DRIVEN STATE FLOW (x).** The driven Landau `slGradX` is minus the real part of the spine SL law of the
clamp coupling at the free site. -/
theorem slGradX_driven_eq (μ g s : ℝ) (gr : BondGraph n m) (k : Fin m → NNReal) (ux uy x y : Fin n → ℝ)
    (i : Fin n) :
    AmplitudeJointCoherenceAscent.slGradX (fun ρ => -(landauGain μ g s ρ) / 2) gr ux x y (fun e => (k e : ℝ)) i
      = -(slLaw (SpineDrive.clampCoupling (bondCoupling gr k) 1)
          (Fin.append (fun _ => μ) 0) (Fin.append (fun _ => g) 0) (Fin.append (fun _ => s) 0)
          (Fin.append (ofXY x y) (ofXY ux uy)) (Fin.castAdd n i)).re := by
  rw [slLaw_clamp_free]
  have h0 := slGradX_eq_neg_slLaw_re μ g s gr k x y i
  unfold AmplitudeJointCoherenceAscent.slGradX at h0 ⊢
  simp only [Complex.add_re, Complex.smul_re, cart_ofXY, Pi.one_apply, NNReal.coe_one, smul_eq_mul, one_mul,
    Pi.zero_apply] at h0 ⊢
  linarith

/-- **ROOTING THE DRIVEN STATE FLOW (y).** -/
theorem slGradY_driven_eq (μ g s : ℝ) (gr : BondGraph n m) (k : Fin m → NNReal) (ux uy x y : Fin n → ℝ)
    (i : Fin n) :
    AmplitudeJointCoherenceAscent.slGradY (fun ρ => -(landauGain μ g s ρ) / 2) gr uy x y (fun e => (k e : ℝ)) i
      = -(slLaw (SpineDrive.clampCoupling (bondCoupling gr k) 1)
          (Fin.append (fun _ => μ) 0) (Fin.append (fun _ => g) 0) (Fin.append (fun _ => s) 0)
          (Fin.append (ofXY x y) (ofXY ux uy)) (Fin.castAdd n i)).im := by
  rw [slLaw_clamp_free]
  have h0 := slGradY_eq_neg_slLaw_im μ g s gr k x y i
  unfold AmplitudeJointCoherenceAscent.slGradY at h0 ⊢
  simp only [Complex.add_im, Complex.smul_im, cart_ofXY, Pi.one_apply, NNReal.coe_one, smul_eq_mul, one_mul,
    Pi.zero_apply] at h0 ⊢
  linarith

/-- **AMPLITUDE COHERENCE ASCENT ON THE SPINE.** If the Cartesian coordinates follow the spine SL law of the
bond-induced coupling and the positive couplings follow the amplitude-weighted CLR
`k̇_e = clrDrift η r (−A_H(unit bond e)) k_e` (alignment `−A_H(unit bond e) = a_s a_d cos Δφ_e`), then the free capital
`−(A_H + Landau) − Σ_e U(k_e)` never decreases. This is `sl_joint_coherence_ascent` restated in spine objects. -/
theorem amplitude_coherence_ascent_on_spine (gr : BondGraph n m) (μ g s η r : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (x y : ℝ → Fin n → ℝ) (k : ℝ → Fin m → NNReal) (t : ℝ) (hpos : ∀ e, 0 < k t e)
    (hx : ∀ i, HasDerivAt (fun τ => x τ i)
      (slLaw (bondCoupling gr (k t)) (fun _ => μ) (fun _ => g) (fun _ => s) (ofXY (x t) (y t)) i).re t)
    (hy : ∀ i, HasDerivAt (fun τ => y τ i)
      (slLaw (bondCoupling gr (k t)) (fun _ => μ) (fun _ => g) (fun _ => s) (ofXY (x t) (y t)) i).im t)
    (hk : ∀ e, HasDerivAt (fun τ => (k τ e : ℝ))
      (clrDrift η r (-energy (bondCoupling gr (Pi.single e 1)) (ofXY (x t) (y t))) (k t e)) t) :
    0 ≤ deriv (fun τ => -slSpineEnergy (bondCoupling gr (k τ)) (fun _ => μ) (fun _ => g) (fun _ => s)
      (ofXY (x τ) (y τ)) - ∑ e, clrCost r (k τ e)) t := by
  have hV : ∀ i, HasDerivAt (landau μ g s) ((fun ρ => -(landauGain μ g s ρ) / 2) (x t i ^ 2 + y t i ^ 2))
      (x t i ^ 2 + y t i ^ 2) := fun i => landau_hasDerivAt μ g s _
  have hx' : ∀ i, HasDerivAt (fun τ => x τ i)
      (-AmplitudeJointCoherenceAscent.slGradX (fun ρ => -(landauGain μ g s ρ) / 2) gr 0 (x t) (y t)
        (fun e => (k t e : ℝ)) i) t := by
    intro i; rw [slGradX_eq_neg_slLaw_re, neg_neg]; exact hx i
  have hy' : ∀ i, HasDerivAt (fun τ => y τ i)
      (-AmplitudeJointCoherenceAscent.slGradY (fun ρ => -(landauGain μ g s ρ) / 2) gr 0 (x t) (y t)
        (fun e => (k t e : ℝ)) i) t := by
    intro i; rw [slGradY_eq_neg_slLaw_im, neg_neg]; exact hy i
  have hk' : ∀ e, HasDerivAt (fun τ => (k τ e : ℝ))
      (clrDrift η r (AmplitudeJointCoherenceAscent.ampAlign gr (x t) (y t) e) (k t e)) t := by
    intro e; rw [ampAlign_eq_neg_energy_unitBond]; exact hk e
  have h := (AmplitudeJointCoherenceAscent.sl_joint_coherence_ascent gr (landau μ g s)
    (fun ρ => -(landauGain μ g s ρ) / 2) η r hη hr x y (fun τ e => (k τ e : ℝ)) t
    (fun e => NNReal.coe_pos.mpr (hpos e)) hV hx' hy' hk').2
  have hfun : (fun τ => -slSpineEnergy (bondCoupling gr (k τ)) (fun _ => μ) (fun _ => g) (fun _ => s)
      (ofXY (x τ) (y τ)) - ∑ e, clrCost r (k τ e))
      = fun τ => AmplitudeJointCoherenceAscent.slFreeCapital (landau μ g s) gr r (x τ) (y τ)
          (fun e => (k τ e : ℝ)) := by
    funext τ; rw [slFreeCapital_eq_spine]
  rw [hfun]
  exact h

end AmplitudeJointDrive

/-! ## 7. ROOTING the Cartesian Stuart–Landau seam (`StuartLandauReciprocalCLR`, `…EnergyRate`, `…NoPotential`) -/

/-- Site `i` of a Cartesian SL state as a complex number `z_(i,0) + i z_(i,1)`. -/
noncomputable def slSite (z : SLState n) (i : Fin n) : ℂ := ⟨z (i, 0), z (i, 1)⟩

/-- The spine state of a Cartesian SL state: amplitude `|z_i|`, phase `arg z_i`. -/
noncomputable def ofSL (z : SLState n) : State n := fun i => ofCart (slSite z i)

@[simp] theorem cart_ofSL (z : SLState n) (i : Fin n) : cart (ofSL z i) = slSite z i := cart_ofCart _

/-- A complex site field written as a Cartesian SL vector (component 0 = Re, component 1 = Im). -/
noncomputable def toSLField (F : Fin n → ℂ) : SLState n :=
  (WithLp.equiv 2 (Fin n × Fin 2 → ℝ)).symm fun p => if p.2 = 0 then (F p.1).re else (F p.1).im

theorem toSLField_apply (F : Fin n → ℂ) (p : Fin n × Fin 2) :
    toSLField F p = if p.2 = 0 then (F p.1).re else (F p.1).im := rfl

theorem toSLField_sub (F G : Fin n → ℂ) : toSLField (F - G) = toSLField F - toSLField G := by
  ext p
  rw [PiLp.sub_apply, toSLField_apply, toSLField_apply, toSLField_apply]
  split_ifs <;> simp

theorem slSite_re (z : SLState n) (i : Fin n) : (slSite z i).re = z (i, 0) := rfl

theorem slSite_im (z : SLState n) (i : Fin n) : (slSite z i).im = z (i, 1) := rfl

theorem slNormSq_eq_amp_sq (z : SLState n) (i : Fin n) : slNormSq z i = ((ofSL z i).amp : ℝ) ^ 2 := by
  rw [← norm_cart_sq, cart_ofSL, Complex.sq_norm, Complex.normSq_apply, slSite_re, slSite_im]
  simp [slNormSq, Fin.sum_univ_two]
  ring

theorem slJ_apply_zero (z : SLState n) (i : Fin n) : slJ z (i, 0) = -z (i, 1) := rfl

theorem slJ_apply_one (z : SLState n) (i : Fin n) : slJ z (i, 1) = z (i, 0) := rfl

/-- **ROOTING slRadialPotential.** The uncoupled quartic SL potential IS the spine Landau energy with `g = −1`,
`s = 0`. -/
theorem slRadialPotential_eq_landauEnergy (μ : Fin n → ℝ) (z : SLState n) :
    slRadialPotential μ z = landauEnergy μ (fun _ => -1) (fun _ => 0) (ofSL z) := by
  unfold slRadialPotential landauEnergy landau
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [slNormSq_eq_amp_sq]
  ring

theorem Kr_halfC_add (K : Coupling (Fin n)) (i j : Fin n) :
    Kr (halfC K) i j + Kr (halfC K) j i = symPart (Kr K) i j := by
  simp only [Kr, halfC, symPart, NNReal.coe_div, NNReal.coe_ofNat]
  ring

/-- The symmetrized degree `d_i = Σ_j (K_ij + K_ji)/2`. -/
noncomputable def symDeg (K : Coupling (Fin n)) (i : Fin n) : ℝ := ∑ j, symPart (Kr K) i j

/-- **ROOTING slPotential.** For every coupling `K ≥ 0` (no symmetry needed), the exact ordered-pair `1/4` SL potential
IS the spine SL energy of `K/2` with Landau parameters `(μ_i − d_i, −1, 0)`. -/
theorem slPotential_eq_spine (μ : Fin n → ℝ) (K : Coupling (Fin n)) (z : SLState n) :
    slPotential μ (Kr K) z
      = slSpineEnergy (halfC K) (fun i => μ i - symDeg K i) (fun _ => -1) (fun _ => 0) (ofSL z) := by
  have hsq : ∀ i j, ∑ a : Fin 2, (z (i, a) - z (j, a)) ^ 2
      = slNormSq z i + slNormSq z j - 2 * inner ℝ (slSite z i) (slSite z j) := by
    intro i j
    simp only [slNormSq, Fin.sum_univ_two, Complex.inner, Complex.mul_re, Complex.conj_re, Complex.conj_im,
      slSite_re, slSite_im]
    ring
  have hdeg : ∑ i, symDeg K i * slNormSq z i
      = (1 / 2) * (∑ i, ∑ j, Kr K i j * slNormSq z i + ∑ i, ∑ j, Kr K i j * slNormSq z j) := by
    have hswap : ∑ i, ∑ j, Kr K j i * slNormSq z i = ∑ i, ∑ j, Kr K i j * slNormSq z j := Finset.sum_comm
    rw [← hswap, ← Finset.sum_add_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    unfold symDeg symPart
    rw [← Finset.sum_add_distrib, Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    ring
  unfold slPotential slSpineEnergy slRadialPotential slCouplingPotential landauEnergy
  rw [energy_eq_cart]
  simp only [hsq, cart_ofSL, ← slNormSq_eq_amp_sq, landau]
  have hhalf : ∀ i j, Kr (halfC K) i j = Kr K i j / 2 := by
    intro i j; simp [Kr, halfC]
  simp only [hhalf]
  have e1 : ∑ i, ∑ j, Kr K i j * (slNormSq z i + slNormSq z j - 2 * inner ℝ (slSite z i) (slSite z j))
      = (∑ i, ∑ j, Kr K i j * slNormSq z i + ∑ i, ∑ j, Kr K i j * slNormSq z j)
        - 2 * ∑ i, ∑ j, Kr K i j * inner ℝ (slSite z i) (slSite z j) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    ring
  have e2 : ∑ i, ∑ j, Kr K i j / 2 * inner ℝ (slSite z i) (slSite z j)
      = (1 / 2) * ∑ i, ∑ j, Kr K i j * inner ℝ (slSite z i) (slSite z j) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    ring
  have e3 : ∑ i, (-((μ i - symDeg K i) / 2) * slNormSq z i - -1 / 4 * slNormSq z i ^ 2
        + 0 / 6 * slNormSq z i ^ 3)
      = ∑ i, (slNormSq z i ^ 2 / 4 - μ i * slNormSq z i / 2) + (1 / 2) * ∑ i, symDeg K i * slNormSq z i := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    ring
  rw [e1, e2, e3, hdeg]
  ring

/-- **ROOTING slPotentialGrad.** For every coupling `K ≥ 0` (no symmetry needed), the exact SL gradient IS minus the spine
SL law of `K/2` with Landau parameters `(μ_i − d_i, −1, 0)`, as a Cartesian field. -/
theorem slPotentialGrad_eq_neg_slLaw (μ : Fin n → ℝ) (K : Coupling (Fin n)) (z : SLState n) :
    slPotentialGrad μ (Kr K) z
      = -toSLField (slLaw (halfC K) (fun i => μ i - symDeg K i) (fun _ => -1) (fun _ => 0) (ofSL z)) := by
  have key : ∀ (i : Fin n) (u : Fin n → ℝ),
      (slNormSq z i - μ i) * u i + ∑ j, symPart (Kr K) i j * (u i - u j)
        = -((μ i - symDeg K i + -1 * slNormSq z i - 0 * slNormSq z i ^ 2) * u i
          + ∑ j, symPart (Kr K) i j * u j) := by
    intro i u
    have hs : ∑ j, symPart (Kr K) i j * (u i - u j)
        = symDeg K i * u i - ∑ j, symPart (Kr K) i j * u j := by
      unfold symDeg
      rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl (fun j _ => by ring)
    rw [hs]
    ring
  ext ⟨i, a⟩
  rw [slPotentialGrad_apply, PiLp.neg_apply, toSLField_apply]
  unfold slLaw
  simp only [Kr_halfC_add, cart_ofSL, ← slNormSq_eq_amp_sq, landauGain]
  fin_cases a
  · simp only [Fin.zero_eta, Fin.isValue, if_true, Complex.add_re, Complex.re_sum, Complex.smul_re, smul_eq_mul,
      slSite_re]
    exact key i (fun j => z (j, 0))
  · simp only [Fin.mk_one, Fin.isValue, one_ne_zero, if_false, Complex.add_im, Complex.im_sum, Complex.smul_im,
      smul_eq_mul, slSite_im]
    exact key i (fun j => z (j, 1))

/-- **A_a^SL AS THE CANON WRITES A_φ** (the companion of `Spine.canonPhaseFlow`): directed coupling `K_ij` oriented
`j → i`, intrinsic frequency `ω_i`, nonisochronicity `c_i`:
`ẇ_i = (μ_i + g_i a_i² − s_i a_i⁴) w_i + i(ω_i − c_i a_i²) w_i + Σ_j K_ij w_j`. -/
noncomputable def slCanonFlow (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (st : State n) (i : Fin n) : ℂ :=
  landauGain (μ i) (g i) (s i) (((st i).amp : ℝ) ^ 2) • cart (st i)
    + (ω i - c i * ((st i).amp : ℝ) ^ 2) • (I * cart (st i)) + ∑ j, Kr K i j • cart (st j)

/-- The gradient-form SL law IS the canon-form SL flow of the symmetrized coupling, with no rotation. -/
theorem slLaw_eq_slCanonFlow_symC (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (st : State n) (i : Fin n) :
    slLaw K μ g s st i = slCanonFlow (symC K) 0 0 μ g s st i := by
  unfold slLaw slCanonFlow
  simp [Kr_symC]

/-- For symmetric `K`, the canon SL flow without rotation is the gradient law of `K/2` (the factor-2 convention, as
`canonPhaseFlow_symm_eq_half_phaseDrift`). -/
theorem slCanonFlow_symm_eq_half (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i) (μ g s : Fin n → ℝ)
    (st : State n) (i : Fin n) : slCanonFlow K 0 0 μ g s st i = slLaw (halfC K) μ g s st i := by
  unfold slLaw slCanonFlow
  simp only [Pi.zero_apply, zero_mul, sub_zero, zero_smul, add_zero]
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  congr 1
  simp only [Kr, halfC, NNReal.coe_div, NNReal.coe_ofNat, hK j i]
  ring

/-- The angular part of the canon SL flow: `Im(ẇ_i w̄_i) = (ω_i − c_i a_i²) a_i² + canonPhaseFlow K 0 0 θ i`. -/
theorem slCanonFlow_mul_conj_im (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (st : State n) (i : Fin n) :
    (slCanonFlow K ω c μ g s st i * (starRingEnd ℂ) (cart (st i))).im
      = (ω i - c i * ((st i).amp : ℝ) ^ 2) * ((st i).amp : ℝ) ^ 2 + canonPhaseFlow K 0 0 st i := by
  unfold slCanonFlow canonPhaseFlow
  rw [add_mul, add_mul, Finset.sum_mul, Complex.add_im, Complex.add_im, Complex.im_sum]
  simp only [Pi.zero_apply, zero_add, add_zero]
  have h0 : (landauGain (μ i) (g i) (s i) (((st i).amp : ℝ) ^ 2) • cart (st i) *
      (starRingEnd ℂ) (cart (st i))).im = 0 := by
    rw [smul_mul_assoc, Complex.smul_im, Complex.mul_conj, Complex.ofReal_im, smul_zero]
  have h1 : ((ω i - c i * ((st i).amp : ℝ) ^ 2) • (I * cart (st i)) * (starRingEnd ℂ) (cart (st i))).im
      = (ω i - c i * ((st i).amp : ℝ) ^ 2) * ((st i).amp : ℝ) ^ 2 := by
    rw [smul_mul_assoc, Complex.smul_im, smul_eq_mul, mul_assoc, Complex.mul_conj, Complex.I_mul_im,
      Complex.ofReal_re, Complex.normSq_eq_norm_sq, norm_cart_sq]
  rw [h0, h1, zero_add]
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [smul_mul_assoc, Complex.smul_im, smul_eq_mul, ← amp_amp_sin]
  ring

/-- **Polar form of the canon SL flow.** Under the hypotheses of `slLaw_polar`, a curve following the canon SL flow has
phase velocity `φ̇_i = ω_i − c_i a_i² + canonPhaseFlow K 0 0 θ i / a_i²`. -/
theorem slCanonFlow_polar_phase (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (a φ : ℝ → Fin n → ℝ) (a' φ' : ℝ)
    (t : ℝ) (i : Fin n) (hnn : ∀ j, 0 ≤ a t j) (hai : 0 < a t i)
    (hda : HasDerivAt (fun τ => a τ i) a' t) (hdφ : HasDerivAt (fun τ => φ τ i) φ' t)
    (hx : HasDerivAt (fun τ => a τ i * Real.cos (φ τ i)) (slCanonFlow K ω c μ g s (polarState (a t) (φ t)) i).re t)
    (hy : HasDerivAt (fun τ => a τ i * Real.sin (φ τ i)) (slCanonFlow K ω c μ g s (polarState (a t) (φ t)) i).im t) :
    φ' = ω i - c i * a t i ^ 2 + canonPhaseFlow K 0 0 (polarState (a t) (φ t)) i / a t i ^ 2 := by
  obtain ⟨_, h2⟩ := polar_velocity (fun τ => a τ i) (fun τ => φ τ i) a' φ' _ t hai hda hdφ hx hy
  have hw : (⟨a t i * Real.cos (φ t i), a t i * Real.sin (φ t i)⟩ : ℂ) = cart (polarState (a t) (φ t) i) :=
    (cart_polarState _ _ _ (hnn i)).symm
  rw [hw, slCanonFlow_mul_conj_im, polarState_amp _ _ _ (hnn i)] at h2
  rw [h2]
  have ha2 : a t i ^ 2 ≠ 0 := pow_ne_zero 2 hai.ne'
  field_simp

/-- **AT UNIT AMPLITUDE THE CANON SL PHASE VELOCITY IS CANON A_φ.** With `a_i = 1` and `c_i = 0` the phase velocity is
exactly `canonPhaseFlow K ω 0 θ i = ω_i + Σ_j K_ij a_i a_j sin(φ_j − φ_i)`. -/
theorem slCanonFlow_unit_phase (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (a φ : ℝ → Fin n → ℝ) (a' φ' : ℝ)
    (t : ℝ) (i : Fin n) (hnn : ∀ j, 0 ≤ a t j) (hunit : a t i = 1) (hc : c i = 0)
    (hda : HasDerivAt (fun τ => a τ i) a' t) (hdφ : HasDerivAt (fun τ => φ τ i) φ' t)
    (hx : HasDerivAt (fun τ => a τ i * Real.cos (φ τ i)) (slCanonFlow K ω c μ g s (polarState (a t) (φ t)) i).re t)
    (hy : HasDerivAt (fun τ => a τ i * Real.sin (φ τ i)) (slCanonFlow K ω c μ g s (polarState (a t) (φ t)) i).im t) :
    φ' = canonPhaseFlow K ω 0 (polarState (a t) (φ t)) i := by
  rw [slCanonFlow_polar_phase K ω c μ g s a φ a' φ' t i hnn (by rw [hunit]; norm_num) hda hdφ hx hy, hunit, hc]
  unfold canonPhaseFlow
  simp

/-- **ITEM 3 (in full) — ROOTING slFlow.** For every coupling `K ≥ 0` (directed allowed), every intrinsic frequency `ω`
and nonisochronicity `c`, the tree's Cartesian Stuart–Landau field `slFlow` IS the canon-form spine SL flow with Landau
parameters `(μ_i − Σ_j K_ij, −1, 0)`, at the state `(|z_i|, arg z_i)`. -/
theorem slFlow_eq_slCanonFlow (μ ω c : Fin n → ℝ) (K : Coupling (Fin n)) (z : SLState n) :
    slFlow μ ω c (Kr K) z
      = toSLField (slCanonFlow K ω c (fun i => μ i - ∑ j, Kr K i j) (fun _ => -1) (fun _ => 0) (ofSL z)) := by
  have key : ∀ (i : Fin n) (u : Fin n → ℝ) (Jv : ℝ),
      (μ i - slNormSq z i) * u i + (ω i - c i * slNormSq z i) * Jv + ∑ j, Kr K i j * (u j - u i)
        = (μ i - ∑ j, Kr K i j + -1 * slNormSq z i - 0 * slNormSq z i ^ 2) * u i
          + (ω i - c i * slNormSq z i) * Jv + ∑ j, Kr K i j * u j := by
    intro i u Jv
    have hs : ∑ j, Kr K i j * (u j - u i) = ∑ j, Kr K i j * u j - (∑ j, Kr K i j) * u i := by
      rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl (fun j _ => by ring)
    rw [hs]
    ring
  ext ⟨i, a⟩
  change (μ i - slNormSq z i) * z (i, a) + (ω i - c i * slNormSq z i) * slJ z (i, a)
      + ∑ j, Kr K i j * (z (j, a) - z (i, a)) = toSLField _ (i, a)
  rw [toSLField_apply]
  unfold slCanonFlow
  simp only [cart_ofSL, ← slNormSq_eq_amp_sq, landauGain]
  fin_cases a
  · simp only [Fin.zero_eta, Fin.isValue, if_true, Complex.add_re, Complex.re_sum, Complex.smul_re, smul_eq_mul,
      Complex.I_mul_re, slSite_re, slSite_im, slJ_apply_zero]
    exact key i (fun j => z (j, 0)) (-z (i, 1))
  · simp only [Fin.mk_one, Fin.isValue, one_ne_zero, if_false, Complex.add_im, Complex.im_sum, Complex.smul_im,
      smul_eq_mul, Complex.I_mul_im, slSite_re, slSite_im, slJ_apply_one]
    exact key i (fun j => z (j, 1)) (z (i, 0))

/-- **ITEM 3 — THE RECIPROCAL CASE.** For symmetric `K ≥ 0` and `ω = c = 0`, `slFlow` IS the gradient-form spine SL law
of `K/2` with Landau parameters `(μ_i − Σ_j K_ij, −1, 0)`: the Cartesian gradient flow of A_H(K/2) + Landau. -/
theorem slFlow_symm_eq_slLaw (μ : Fin n → ℝ) (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i) (z : SLState n) :
    slFlow μ (fun _ => 0) (fun _ => 0) (Kr K) z
      = toSLField (slLaw (halfC K) (fun i => μ i - ∑ j, Kr K i j) (fun _ => -1) (fun _ => 0) (ofSL z)) := by
  rw [slFlow_eq_slCanonFlow]
  congr 1
  funext i
  exact slCanonFlow_symm_eq_half K hK _ _ _ _ i

/-- **ROOTING slJ.** The quarter turn IS multiplication by `i` of each oscillator's Cartesian coordinate. -/
theorem slJ_eq (z : SLState n) : slJ z = toSLField (fun i => I * cart (ofSL z i)) := by
  ext ⟨i, a⟩
  rw [toSLField_apply]
  simp only [cart_ofSL]
  fin_cases a
  · simp only [Fin.zero_eta, Fin.isValue, if_true, Complex.I_mul_re, slSite_im]
    exact slJ_apply_zero z i
  · simp only [Fin.mk_one, Fin.isValue, one_ne_zero, if_false, Complex.I_mul_im, slSite_re]
    exact slJ_apply_one z i

/-- The zero coupling. -/
def zeroC : Coupling (Fin n) := fun _ _ => 0

/-- Components of the canon SL flow at the state `(|z_i|, arg z_i)`. -/
theorem toSLField_slCanonFlow_apply (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (z : SLState n) (i : Fin n)
    (a : Fin 2) :
    toSLField (slCanonFlow K ω c μ g s (ofSL z)) (i, a)
      = landauGain (μ i) (g i) (s i) (slNormSq z i) * z (i, a) + (ω i - c i * slNormSq z i) * slJ z (i, a)
        + ∑ j, Kr K i j * z (j, a) := by
  rw [toSLField_apply]
  unfold slCanonFlow
  simp only [cart_ofSL, ← slNormSq_eq_amp_sq]
  fin_cases a
  · simp only [Fin.zero_eta, Fin.isValue, if_true, Complex.add_re, Complex.re_sum, Complex.smul_re, smul_eq_mul,
      Complex.I_mul_re, slSite_re, slSite_im, slJ_apply_zero]
  · simp only [Fin.mk_one, Fin.isValue, one_ne_zero, if_false, Complex.add_im, Complex.im_sum, Complex.smul_im,
      smul_eq_mul, Complex.I_mul_im, slSite_re, slSite_im, slJ_apply_one]

/-- Components of the gradient-form SL law at the state `(|z_i|, arg z_i)`. -/
theorem toSLField_slLaw_apply (K : Coupling (Fin n)) (μ g s : Fin n → ℝ) (z : SLState n) (i : Fin n) (a : Fin 2) :
    toSLField (slLaw K μ g s (ofSL z)) (i, a)
      = landauGain (μ i) (g i) (s i) (slNormSq z i) * z (i, a) + ∑ j, (Kr K i j + Kr K j i) * z (j, a) := by
  have hfun : slLaw K μ g s (ofSL z) = slCanonFlow (symC K) 0 0 μ g s (ofSL z) :=
    funext (slLaw_eq_slCanonFlow_symC K μ g s (ofSL z))
  rw [hfun, toSLField_slCanonFlow_apply]
  simp [Kr_symC]

/-- Evaluation of a Cartesian field written in the coordinate basis. -/
theorem sl_basis_sum_apply' (f : Fin n → Fin 2 → ℝ) (p : Fin n × Fin 2) :
    (∑ i : Fin n, ∑ a : Fin 2, f i a • EuclideanSpace.single (i, a) (1 : ℝ) : SLState n) p = f p.1 p.2 := by
  classical
  rcases p with ⟨k, b⟩
  simp only [WithLp.ofLp_sum, WithLp.ofLp_smul, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
    PiLp.single_apply]
  rw [Finset.sum_eq_single k]
  · rw [Finset.sum_eq_single b]
    · simp
    · intro a _ ha; simp [Ne.symm ha]
    · simp
  · intro i _ hi
    apply Finset.sum_eq_zero
    intro a _
    simp [Ne.symm hi]
  · simp

/-- **ROOTING slRadialGradient.** The quartic radial gradient IS minus the uncoupled spine SL law (Landau `(μ, −1, 0)`). -/
theorem slRadialGradient_eq_neg_slLaw (μ : Fin n → ℝ) (z : SLState n) :
    slRadialGradient μ z = -toSLField (slLaw zeroC μ (fun _ => -1) (fun _ => 0) (ofSL z)) := by
  ext ⟨i, a⟩
  rw [PiLp.neg_apply, toSLField_slLaw_apply]
  unfold slRadialGradient
  rw [sl_basis_sum_apply']
  simp only [zeroC, Kr, NNReal.coe_zero, add_zero, zero_mul, Finset.sum_const_zero, landauGain]
  ring

/-- **ROOTING slCouplingGradient.** The symmetric diffusive gradient IS minus the spine SL law of `K/2` with the degree
term `(−d_i, 0, 0)`, for every `K ≥ 0`. -/
theorem slCouplingGradient_eq_neg_slLaw (K : Coupling (Fin n)) (z : SLState n) :
    slCouplingGradient (Kr K) z = -toSLField (slLaw (halfC K) (fun i => -symDeg K i) 0 0 (ofSL z)) := by
  ext ⟨i, a⟩
  rw [PiLp.neg_apply, toSLField_slLaw_apply]
  unfold slCouplingGradient
  rw [sl_basis_sum_apply']
  simp only [Kr_halfC_add, landauGain, Pi.zero_apply, zero_mul, sub_zero, add_zero]
  unfold symDeg
  have h : ∑ j, symPart (Kr K) i j * (z (i, a) - z (j, a))
      = (∑ j, symPart (Kr K) i j) * z (i, a) - ∑ j, symPart (Kr K) i j * z (j, a) := by
    rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl (fun j _ => by ring)
  rw [h]
  ring

/-- **ROOTING slCouplingPotential.** The ordered-pair `1/4` diffusive potential IS the spine SL energy of `K/2` with the
degree term `(−d_i, 0, 0)`: `A_H(K/2) + Σ_i d_i a_i²/2`, for every `K ≥ 0`. -/
theorem slCouplingPotential_eq_spine (K : Coupling (Fin n)) (z : SLState n) :
    slCouplingPotential (Kr K) z = slSpineEnergy (halfC K) (fun i => -symDeg K i) 0 0 (ofSL z) := by
  have h1 := slPotential_eq_spine (0 : Fin n → ℝ) K z
  have h2 := slRadialPotential_eq_landauEnergy (0 : Fin n → ℝ) z
  unfold slPotential at h1
  have hc : slCouplingPotential (Kr K) z
      = slSpineEnergy (halfC K) (fun i => (0 : Fin n → ℝ) i - symDeg K i) (fun _ => -1) (fun _ => 0) (ofSL z)
        - landauEnergy (0 : Fin n → ℝ) (fun _ => -1) (fun _ => 0) (ofSL z) := by
    rw [← h1, ← h2]; ring
  rw [hc]
  unfold slSpineEnergy landauEnergy landau
  simp only [Pi.zero_apply, zero_sub]
  rw [add_sub_assoc, ← Finset.sum_sub_distrib]
  congr 1
  refine Finset.sum_congr rfl (fun i _ => ?_)
  ring

/-- **ROOTING rotationResidual.** The rotational residual IS the canon SL flow with zero coupling and zero Landau
term. -/
theorem rotationResidual_eq (ω c : Fin n → ℝ) (z : SLState n) :
    rotationResidual ω c z = toSLField (slCanonFlow zeroC ω c 0 0 0 (ofSL z)) := by
  ext ⟨i, a⟩
  change (ω i - c i * slNormSq z i) * slJ z (i, a) = _
  rw [toSLField_slCanonFlow_apply]
  simp [zeroC, Kr, landauGain]

/-- **ROOTING slDirectedDiffusiveComponent.** The directed diffusive field IS the coupling part of the canon SL flow:
Landau parameters `(−Σ_j K_ij, 0, 0)`, no rotation. -/
theorem slDirectedDiffusiveComponent_eq (K : Coupling (Fin n)) (i : Fin n) (a : Fin 2) (z : SLState n) :
    slDirectedDiffusiveComponent (Kr K) i a z
      = toSLField (slCanonFlow K 0 0 (fun i => -∑ j, Kr K i j) 0 0 (ofSL z)) (i, a) := by
  rw [toSLField_slCanonFlow_apply]
  unfold slDirectedDiffusiveComponent landauGain
  simp only [Pi.zero_apply, zero_mul, sub_zero, add_zero]
  have h : ∑ x, Kr K i x * (z (x, a) - z (i, a)) = ∑ x, Kr K i x * z (x, a) - (∑ j, Kr K i j) * z (i, a) := by
    rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl (fun j _ => by ring)
  rw [h]
  ring

/-- **ROOTING directedDiffusiveResidual.** The antisymmetric diffusive current IS the canon SL coupling flow minus its
gradient (reciprocal) part: `canon(K; −Σ_j K_ij) − slLaw(K/2; −d_i)`. -/
theorem directedDiffusiveResidual_eq (K : Coupling (Fin n)) (z : SLState n) :
    directedDiffusiveResidual (Kr K) z
      = toSLField (slCanonFlow K 0 0 (fun i => -∑ j, Kr K i j) 0 0 (ofSL z)
          - slLaw (halfC K) (fun i => -symDeg K i) 0 0 (ofSL z)) := by
  ext ⟨i, a⟩
  rw [toSLField_sub, PiLp.sub_apply, toSLField_slCanonFlow_apply, toSLField_slLaw_apply]
  change ∑ j, antisymPart (Kr K) i j * (z (j, a) - z (i, a)) = _
  simp only [Kr_halfC_add, landauGain, Pi.zero_apply, zero_mul, sub_zero, add_zero]
  unfold symDeg
  have hA : ∀ j, antisymPart (Kr K) i j = Kr K i j - symPart (Kr K) i j := fun j => by
    unfold antisymPart symPart; ring
  simp only [hA]
  have h : ∑ x, (Kr K i x - symPart (Kr K) i x) * (z (x, a) - z (i, a))
      = (∑ x, Kr K i x * z (x, a) - ∑ x, symPart (Kr K) i x * z (x, a))
        - (∑ x, Kr K i x - ∑ x, symPart (Kr K) i x) * z (i, a) := by
    rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib, Finset.sum_mul, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl (fun j _ => by ring)
  rw [h]
  ring

/-- **ROOTING slResidual.** The non-gradient remainder of the SL field IS the canon SL flow minus the gradient SL law. -/
theorem slResidual_eq (μ ω c : Fin n → ℝ) (K : Coupling (Fin n)) (z : SLState n) :
    slResidual ω c (Kr K) z
      = toSLField (slCanonFlow K ω c (fun i => μ i - ∑ j, Kr K i j) (fun _ => -1) (fun _ => 0) (ofSL z)
          - slLaw (halfC K) (fun i => μ i - symDeg K i) (fun _ => -1) (fun _ => 0) (ofSL z)) := by
  have h := slFlow_eq_neg_grad_add_residuals μ ω c (Kr K) z
  rw [slFlow_eq_slCanonFlow, slPotentialGrad_eq_neg_slLaw] at h
  rw [toSLField_sub, slResidual, h]
  abel

/-- **ROOTING slResidualPower.** The residual work is the Cartesian pairing of the two spine fields. -/
theorem slResidualPower_eq (μ ω c : Fin n → ℝ) (K : Coupling (Fin n)) (z : SLState n) :
    slResidualPower μ ω c (Kr K) z
      = inner ℝ (-toSLField (slLaw (halfC K) (fun i => μ i - symDeg K i) (fun _ => -1) (fun _ => 0) (ofSL z)))
          (toSLField (slCanonFlow K ω c (fun i => μ i - ∑ j, Kr K i j) (fun _ => -1) (fun _ => 0) (ofSL z)
            - slLaw (halfC K) (fun i => μ i - symDeg K i) (fun _ => -1) (fun _ => 0) (ofSL z))) := by
  unfold slResidualPower
  rw [slPotentialGrad_eq_neg_slLaw, slResidual_eq μ ω c K z]

/-- The planar vector of an oscillator in the canon's `SLPlane`. -/
noncomputable def toPlane (o : Oscillator) : SLPlane := WithLp.toLp 2 ![(cart o).re, (cart o).im]

/-- **ROOTING sitePlane.** The joint-ascent file's planar carrier IS the oscillator's planar vector. -/
theorem sitePlane_eq_toPlane (x y : Fin n → ℝ) (i : Fin n) :
    AmplitudeJointCoherenceAscent.sitePlane x y i = toPlane (ofXY x y i) := by
  simp [AmplitudeJointCoherenceAscent.sitePlane, toPlane]

/-- **ROOTING amplitudeWeightedCoherence.** On oscillator planes it IS the A_H bond integrand
`a_o a_p cos(φ_o − φ_p)`. -/
theorem amplitudeWeightedCoherence_toPlane (o p : Oscillator) :
    amplitudeWeightedCoherence (toPlane o) (toPlane p)
      = (o.amp : ℝ) * (p.amp : ℝ) * Real.Angle.cos (o.phase - p.phase) := by
  rw [amp_amp_cos]
  simp only [amplitudeWeightedCoherence, toPlane, PiLp.inner_apply, Fin.sum_univ_two, Complex.inner,
    Complex.mul_re, Complex.conj_re, Complex.conj_im]
  simp

/-- The oscillator of a planar vector: amplitude `|v|`, phase `arg(v₀ + i v₁)`. -/
noncomputable def ofPlane (v : SLPlane) : Oscillator := ofCart ⟨v 0, v 1⟩

/-- Every planar vector is an oscillator's planar vector: `toPlane ∘ ofPlane = id`. -/
theorem toPlane_ofPlane (v : SLPlane) : toPlane (ofPlane v) = v := by
  ext k
  fin_cases k <;> simp [toPlane, ofPlane]

/-- **ROOTING amplitudeWeightedCoherence ON ALL OF `SLPlane`.** For any planar vectors `u v`, the amplitude-weighted
coherence IS the A_H bond integrand of their oscillators. -/
theorem amplitudeWeightedCoherence_eq_polar (u v : SLPlane) :
    amplitudeWeightedCoherence u v
      = ((ofPlane u).amp : ℝ) * ((ofPlane v).amp : ℝ) * Real.Angle.cos ((ofPlane u).phase - (ofPlane v).phase) := by
  rw [← amplitudeWeightedCoherence_toPlane, toPlane_ofPlane, toPlane_ofPlane]

/-- On oscillator planes the Euclidean norm is the amplitude. -/
theorem norm_toPlane (o : Oscillator) : ‖toPlane o‖ = (o.amp : ℝ) := by
  have h := amplitudeWeightedCoherence_toPlane o o
  rw [sub_self, Real.Angle.cos_zero, mul_one] at h
  have h2 : ‖toPlane o‖ ^ 2 = (o.amp : ℝ) ^ 2 := by
    rw [← real_inner_self_eq_norm_sq]
    unfold amplitudeWeightedCoherence at h
    rw [h]; ring
  exact (pow_left_inj₀ (norm_nonneg _) o.amp.2 two_ne_zero).1 h2

/-- **ROOTING normalizedAlignment.** On oscillator planes with positive amplitudes, the normalized Cartesian alignment
IS the unit-amplitude A_H bond integrand `cos(φ_o − φ_p)`. -/
theorem normalizedAlignment_toPlane (o p : Oscillator) (ho : 0 < (o.amp : ℝ)) (hp : 0 < (p.amp : ℝ)) :
    normalizedAlignment (toPlane o) (toPlane p) = Real.Angle.cos (o.phase - p.phase) := by
  unfold normalizedAlignment
  have h := amplitudeWeightedCoherence_toPlane o p
  unfold amplitudeWeightedCoherence at h
  rw [h, norm_toPlane, norm_toPlane]
  field_simp

/-- **THE NORMALIZED-ALIGNMENT CLR IS SPINE A_K.** On positive-amplitude oscillator planes, the tree's CLR with the
normalized Cartesian alignment as its scalar (`clrDrift_normalizedAlignment_eq_neg_grad_vonMisesPotential`) IS the spine
CLR `Spine.clr η r⁻¹ Δφ K` with `Δφ` the phase difference. -/
theorem clrDrift_normalizedAlignment_eq_clr (η r K : ℝ) (o p : Oscillator) (ho : 0 < (o.amp : ℝ))
    (hp : 0 < (p.amp : ℝ)) :
    clrDrift η r (normalizedAlignment (toPlane o) (toPlane p)) K = clr η r⁻¹ (o.phase - p.phase).toReal K := by
  rw [normalizedAlignment_toPlane o p ho hp, clr_eq_clrDrift, one_div, inv_inv, Real.Angle.cos_toReal]

/-- **ROOTING amplitudeCarrier.** The tree's planar carrier with amplitude `a ≥ 0` and phase `φ` IS the planar vector
of the oscillator `(φ, a)`. -/
theorem amplitudeCarrier_eq_toPlane (a : NNReal) (φ : ℝ) :
    amplitudeCarrier (a : ℝ) φ = toPlane ⟨(φ : Real.Angle), a⟩ := by
  ext k
  fin_cases k <;> simp [amplitudeCarrier, unitVec, toPlane, cart, Real.Angle.cos_coe, Real.Angle.sin_coe]

/-- **ROOTING unitVec.** The tree's unit planar carrier IS the planar vector of the unit oscillator at phase `φ`. -/
theorem unitVec_eq_toPlane (φ : ℝ) : unitVec φ = toPlane ⟨(φ : Real.Angle), 1⟩ := by
  have h := amplitudeCarrier_eq_toPlane 1 φ
  simpa [amplitudeCarrier] using h

/-- **ROOTING slQuarterTurn.** The planar quarter turn IS the phase shift `φ ↦ φ + π/2` of the oscillator. -/
theorem slQuarterTurn_toPlane (o : Oscillator) :
    slQuarterTurn (toPlane o) = toPlane ⟨o.phase + ((Real.pi / 2 : ℝ) : Real.Angle), o.amp⟩ := by
  ext k
  fin_cases k <;>
    simp [slQuarterTurn, toPlane, cart, Real.Angle.cos_add_pi_div_two, Real.Angle.sin_add_pi_div_two]

/-! ## 8. The organism's amplitude guard is a hard A_bound -/

/-- Cap the amplitude at `A`, keep the phase. -/
noncomputable def capOsc (A : NNReal) (o : Oscillator) : Oscillator := ⟨o.phase, min o.amp A⟩

/-- In Cartesian coordinates the cap IS the organism's clip (`langevin`: where `|w| > amp_max`,
`w ← w · amp_max/|w|`; elsewhere `w` is unchanged). -/
theorem cart_capOsc (A : NNReal) (o : Oscillator) :
    cart (capOsc A o) = if (A : ℝ) < ‖cart o‖ then ((A : ℝ) / ‖cart o‖) • cart o else cart o := by
  rw [norm_cart]
  split_ifs with h
  · have hpos : (0 : ℝ) < o.amp := lt_of_le_of_lt A.2 h
    have hmin : min o.amp A = A := min_eq_right (le_of_lt (by exact_mod_cast h))
    apply Complex.ext
    · simp only [cart, capOsc, hmin, Complex.smul_re, smul_eq_mul]
      field_simp
    · simp only [cart, capOsc, hmin, Complex.smul_im, smul_eq_mul]
      field_simp
  · have hmin : min o.amp A = o.amp := min_eq_left (by exact_mod_cast not_lt.mp h)
    simp [cart, capOsc, hmin]

/-- **A_bound FOR THE CAPPED STATE.** After the guard every amplitude is at most `A`, so the state is within capacity
`n A²` (`Spine.withinCapacity`). -/
theorem capState_withinCapacity (A : NNReal) (st : State n) :
    withinCapacity (n * (A : ℝ) ^ 2) (fun i => capOsc A (st i)) := by
  unfold withinCapacity capOsc
  calc ∑ i, ((min (st i).amp A : NNReal) : ℝ) ^ 2 ≤ ∑ _i : Fin n, (A : ℝ) ^ 2 := by
        apply Finset.sum_le_sum
        intro i _
        have h1 : ((min (st i).amp A : NNReal) : ℝ) ≤ A := by exact_mod_cast min_le_right _ _
        exact pow_le_pow_left₀ (NNReal.coe_nonneg _) h1 2
    _ = n * (A : ℝ) ^ 2 := by simp

section AmplitudeJointDriveCapital

open JointCoherenceAscent SpineCoherenceAscent

variable {m : ℕ}

/-- **THE DRIVEN CAPITAL BALANCE ON THE SPINE.** Free Cartesian coordinates follow the spine SL law of the clamp coupling
(bond couplings + unit bonds to held references carrying the drive `u = ux + i uy`), the references move with rates
`(u̇x, u̇y)`, and the positive couplings follow the amplitude-weighted CLR. Then the driven free capital
`−(A_H(clamp) + Landau) − Σ_e U(k_e)` rises at least at the drive power `Σ_i (x_i u̇x_i + y_i u̇y_i)`. This is
`sl_driven_capital_balance` restated in spine objects. -/
theorem driven_capital_balance_on_spine (gr : BondGraph n m) (μ g s η r : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (ux uy : ℝ → Fin n → ℝ) (uxd uyd : Fin n → ℝ) (x y : ℝ → Fin n → ℝ) (k : ℝ → Fin m → NNReal) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hux : ∀ i, HasDerivAt (fun τ => ux τ i) (uxd i) t) (huy : ∀ i, HasDerivAt (fun τ => uy τ i) (uyd i) t)
    (hx : ∀ i, HasDerivAt (fun τ => x τ i)
      (slLaw (SpineDrive.clampCoupling (bondCoupling gr (k t)) 1) (Fin.append (fun _ => μ) 0)
        (Fin.append (fun _ => g) 0) (Fin.append (fun _ => s) 0)
        (Fin.append (ofXY (x t) (y t)) (ofXY (ux t) (uy t))) (Fin.castAdd n i)).re t)
    (hy : ∀ i, HasDerivAt (fun τ => y τ i)
      (slLaw (SpineDrive.clampCoupling (bondCoupling gr (k t)) 1) (Fin.append (fun _ => μ) 0)
        (Fin.append (fun _ => g) 0) (Fin.append (fun _ => s) 0)
        (Fin.append (ofXY (x t) (y t)) (ofXY (ux t) (uy t))) (Fin.castAdd n i)).im t)
    (hk : ∀ e, HasDerivAt (fun τ => (k τ e : ℝ))
      (clrDrift η r (-energy (bondCoupling gr (Pi.single e 1)) (ofXY (x t) (y t))) (k t e)) t) :
    ∑ i, (x t i * uxd i + y t i * uyd i)
      ≤ deriv (fun τ => -(slSpineEnergy (SpineDrive.clampCoupling (bondCoupling gr (k τ)) 1)
          (Fin.append (fun _ => μ) 0) (Fin.append (fun _ => g) 0) (Fin.append (fun _ => s) 0)
          (Fin.append (ofXY (x τ) (y τ)) (ofXY (ux τ) (uy τ))) + ∑ e, clrCost r (k τ e))) t := by
  have hV : ∀ i, HasDerivAt (landau μ g s) ((fun ρ => -(landauGain μ g s ρ) / 2) (x t i ^ 2 + y t i ^ 2))
      (x t i ^ 2 + y t i ^ 2) := fun i => landau_hasDerivAt μ g s _
  have hx' : ∀ i, HasDerivAt (fun τ => x τ i)
      (-AmplitudeJointCoherenceAscent.slGradX (fun ρ => -(landauGain μ g s ρ) / 2) gr (ux t) (x t) (y t)
        (fun e => (k t e : ℝ)) i) t := by
    intro i; rw [slGradX_driven_eq μ g s gr (k t) (ux t) (uy t) (x t) (y t) i, neg_neg]; exact hx i
  have hy' : ∀ i, HasDerivAt (fun τ => y τ i)
      (-AmplitudeJointCoherenceAscent.slGradY (fun ρ => -(landauGain μ g s ρ) / 2) gr (uy t) (x t) (y t)
        (fun e => (k t e : ℝ)) i) t := by
    intro i; rw [slGradY_driven_eq μ g s gr (k t) (ux t) (uy t) (x t) (y t) i, neg_neg]; exact hy i
  have hk' : ∀ e, HasDerivAt (fun τ => (k τ e : ℝ))
      (clrDrift η r (AmplitudeJointCoherenceAscent.ampAlign gr (x t) (y t) e) (k t e)) t := by
    intro e; rw [ampAlign_eq_neg_energy_unitBond]; exact hk e
  have h := (AmplitudeJointCoherenceAscent.sl_driven_capital_balance gr (landau μ g s)
    (fun ρ => -(landauGain μ g s ρ) / 2) η r hη hr ux uy uxd uyd x y (fun τ e => (k τ e : ℝ)) t
    (fun e => NNReal.coe_pos.mpr (hpos e)) hV hux huy hx' hy' hk').2
  have hfun : (fun τ => -(slSpineEnergy (SpineDrive.clampCoupling (bondCoupling gr (k τ)) 1)
          (Fin.append (fun _ => μ) 0) (Fin.append (fun _ => g) 0) (Fin.append (fun _ => s) 0)
          (Fin.append (ofXY (x τ) (y τ)) (ofXY (ux τ) (uy τ))) + ∑ e, clrCost r (k τ e)))
      = fun τ => AmplitudeJointCoherenceAscent.slDrivenCapital (landau μ g s) gr r (ux τ) (uy τ) (x τ) (y τ)
          (fun e => (k τ e : ℝ)) := by
    funext τ; rw [slDrivenCapital_eq_spine]
  rw [hfun]
  exact h

end AmplitudeJointDriveCapital


/-! ## Registered nodes -/

open Foundation.Meta in
def node_organism_local_drift_eq_neg_grad : NodeMeta :=
  { decl := ``organism_local_drift_eq_neg_grad, rung := 0, kind := .proven, root := .spine,
    title := "ITEM 5 — THE ORGANISM'S LOCAL DRIFT IS −∇V: at every oscillator w = a e^{iφ}, (μ + g|w|² − s|w|⁴) w is minus the real (x, y) gradient of the Landau potential V(a²) = −(μ/2)a² − (g/4)a⁴ + (s/6)a⁶",
    paper := "SpineStuartLandau.lean; nursery_gate_v0/w1/organism_w1.py (fast_drift, langevin); v05/organism.py" }

open Foundation.Meta in
def node_energy_eq_cart : NodeMeta :=
  { decl := ``energy_eq_cart, rung := 0, kind := .proven, root := .spine,
    title := "A_H AT GENUINE AMPLITUDES: spine A_H is the Cartesian bilinear form −Σ_ij K_ij ⟪w_i, w_j⟫_ℝ, w_i = a_i e^{iφ_i}",
    paper := "SpineStuartLandau.lean; Spine.lean" }

open Foundation.Meta in
def node_cartEnergy_hasFDerivAt : NodeMeta :=
  { decl := ``cartEnergy_hasFDerivAt, rung := 0, kind := .proven, root := .spine,
    title := "FULL CARTESIAN GRADIENT: A_H + Landau on ℂⁿ has derivative v ↦ −Σ_k ⟪F_k, v_k⟫_ℝ with F the Stuart–Landau field (Cartesian metric)",
    paper := "SpineStuartLandau.lean" }

open Foundation.Meta in
def node_slLaw_is_gradient : NodeMeta :=
  { decl := ``slLaw_is_gradient, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ITEM 1 — THE STUART–LANDAU LAW IS THE CARTESIAN-METRIC GRADIENT FLOW OF A_H + LANDAU: slLaw_k = −∇_{w_k}(A_H + Σ V(a²)), genuine amplitudes",
    paper := "SpineStuartLandau.lean; COHERENCE_FIRST_FOUNDATION.md §3 A_H; decision 2026-10-15" }

open Foundation.Meta in
def node_slLaw_descent : NodeMeta :=
  { decl := ``slLaw_descent, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "THE STUART–LANDAU LAW DESCENDS A_H + LANDAU: along the law d/dt(A_H + V) = −Σ_k |ẇ_k|² ≤ 0",
    paper := "SpineStuartLandau.lean" }

open Foundation.Meta in
def node_slLaw_polar : NodeMeta :=
  { decl := ``slLaw_polar, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: a_i > 0; differentiable polar lift (a, φ) assumed"],
    title := "ITEM 4 — POLAR FORM: for a_i > 0 the SL phase velocity is phaseDrift/a_i² = canonPhaseFlow(K + Kᵀ)/a_i², and ȧ_i = (μ + g a² − s a⁴) a_i + Σ_j (K_ij + K_ji) a_j cos(φ_i − φ_j)",
    paper := "SpineStuartLandau.lean; Spine.lean (phaseDrift, canonPhaseFlow)" }

open Foundation.Meta in
def node_energy_rotate_hasDerivAt : NodeMeta :=
  { decl := ``energy_rotate_hasDerivAt, rung := 0, kind := .proven, root := .spine,
    title := "CANON A_φ IS −∂_φ A_H AT EVERY AMPLITUDE: rotating site k's phase changes spine A_H at rate −phaseDrift (extends the unit-amplitude rooting)",
    paper := "SpineStuartLandau.lean; Spine.phaseDrift_unit_eq_neg_kuramotoGrad" }

open Foundation.Meta in
def node_slSpineEnergy_radial_hasDerivAt : NodeMeta :=
  { decl := ``slSpineEnergy_radial_hasDerivAt, rung := 0, kind := .proven, root := .spine,
    title := "SL AMPLITUDE VELOCITY IS −∂_a (A_H + V): with energy_rotate_hasDerivAt, SL is the A_H descent in the Cartesian metric da² + a²dφ², canon A_φ the descent in dφ² at frozen amplitude",
    paper := "SpineStuartLandau.lean" }

open Foundation.Meta in
def node_slRadial_eq_ampDrift : NodeMeta :=
  { decl := ``slRadial_eq_ampDrift, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: identity up to a state-dependent rate; SL target a* is set by (μ, g, s) and the local field, not by the local coherence r"],
    title := "TWO LICENSED AMPLITUDE LAWS: around any fixed point a* (local field h), the SL radial law (μ + g a² − s a⁴) a + h IS ampDrift (slRate a a*) a* a, a Fisher law with state-dependent rate",
    paper := "SpineStuartLandau.lean; Spine.ampDrift (licensed A_a)" }

open Foundation.Meta in
def node_slRadial_fixed_point_iff : NodeMeta :=
  { decl := ``slRadial_fixed_point_iff, rung := 0, kind := .proven, root := .spine,
    title := "FIXED POINTS AGREE: where the SL rate is nonzero, the SL radial law vanishes exactly at a = a*, as ampDrift does",
    paper := "SpineStuartLandau.lean" }

open Foundation.Meta in
def node_slRadial_cubic_eq_ampDrift : NodeMeta :=
  { decl := ``slRadial_cubic_eq_ampDrift, rung := 0, kind := .proven, root := .spine,
    title := "ORGANISM P/L UNITS (g = −1, s = 0): (μ − a²) a = ampDrift (a (a + √μ)) √μ a, the Fisher law with target √μ and positive rate on a > 0",
    paper := "SpineStuartLandau.lean; nursery_gate_v0/w1/organism_w1.py (fast_drift, langevin); v05/organism.py" }

open Foundation.Meta in
def node_organism_hidden_unit_fisher : NodeMeta :=
  { decl := ``organism_hidden_unit_fisher, rung := 0, kind := .proven, root := .spine,
    title := "ORGANISM HIDDEN UNITS (w1 gate: μ = −0.2, g = s = 1): the SL amplitude law IS the Fisher law toward the engaged a* = √((1 + √(1/5))/2), with positive rate on the engaged basin a² > (1 − √(1/5))/2",
    paper := "SpineStuartLandau.lean; nursery_gate_v0/w1/gate_w1.py BODY" }

open Foundation.Meta in
def node_energy_bond_eq_neg_ampAlign : NodeMeta :=
  { decl := ``energy_bond_eq_neg_ampAlign, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: bond strengths k ≥ 0"],
    title := "ITEM 2 — ROOTING THE AMPLITUDE-WEIGHTED A_H: −Σ_e k_e (x_s x_d + y_s y_d) IS spine A_H of the bond-induced coupling at the state (|w|, arg w), genuine amplitudes",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_ampAlign_eq_neg_energy_unitBond : NodeMeta :=
  { decl := ``ampAlign_eq_neg_energy_unitBond, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING ampAlign: the amplitude-weighted alignment a_s a_d cos Δφ_e IS −A_H of the single unit bond e",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_bondPull_eq : NodeMeta :=
  { decl := ``bondPull_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: bond strengths k ≥ 0"],
    title := "ROOTING bondPull: the bond pull is the SL coupling force Σ_j (K_ij + K_ji) z_j of the bond-induced coupling",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_slEnergy_undriven_eq_spine : NodeMeta :=
  { decl := ``slEnergy_undriven_eq_spine, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: potential V = landau μ g s (uniform parameters); bond strengths k ≥ 0"],
    title := "ITEM 2 — ROOTING slEnergy (undriven): the Landau slEnergy IS the spine SL energy A_H(bondCoupling) + Σ V(a²) at (|w|, arg w)",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_slEnergy_eq_spine_clamp : NodeMeta :=
  { decl := ``slEnergy_eq_spine_clamp, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: potential V = landau μ g s (uniform parameters); bond strengths k ≥ 0", "SCOPE: reference sites held by the controller"],
    title := "ROOTING slEnergy WITH THE DRIVE: the driven Landau slEnergy IS the spine SL energy of the clamp coupling; the drive u is a unit bond to a held reference oscillator (|u|, arg u)",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean; SpineDrive.lean" }

open Foundation.Meta in
def node_slFreeCapital_eq_spine : NodeMeta :=
  { decl := ``slFreeCapital_eq_spine, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: potential V = landau μ g s (uniform parameters); bond strengths k ≥ 0"],
    title := "ROOTING slFreeCapital: the amplitude free capital IS −(A_H + Landau) − Σ_e U(k_e) on the spine",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_slDrivenCapital_eq_spine : NodeMeta :=
  { decl := ``slDrivenCapital_eq_spine, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: potential V = landau μ g s (uniform parameters); bond strengths k ≥ 0", "SCOPE: reference sites held by the controller"],
    title := "ROOTING slDrivenCapital: the driven capital IS −(A_H(clamp) + Landau + Σ_e U(k_e)) on the spine",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_slGradX_eq_neg_slLaw_re : NodeMeta :=
  { decl := ``slGradX_eq_neg_slLaw_re, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: potential V = landau μ g s (uniform parameters); bond strengths k ≥ 0"],
    title := "ROOTING THE STATE FLOW (x, undriven): slGradX with the Landau slope IS minus the real part of the spine SL law",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_slGradY_eq_neg_slLaw_im : NodeMeta :=
  { decl := ``slGradY_eq_neg_slLaw_im, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: potential V = landau μ g s (uniform parameters); bond strengths k ≥ 0"],
    title := "ROOTING THE STATE FLOW (y, undriven): slGradY with the Landau slope IS minus the imaginary part of the spine SL law",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_slGradX_driven_eq : NodeMeta :=
  { decl := ``slGradX_driven_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: potential V = landau μ g s (uniform parameters); bond strengths k ≥ 0"],
    title := "ROOTING THE DRIVEN STATE FLOW (x): driven slGradX IS minus the real part of the spine SL law of the clamp coupling at the free site",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_slGradY_driven_eq : NodeMeta :=
  { decl := ``slGradY_driven_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: potential V = landau μ g s (uniform parameters); bond strengths k ≥ 0"],
    title := "ROOTING THE DRIVEN STATE FLOW (y): driven slGradY IS minus the imaginary part of the spine SL law of the clamp coupling at the free site",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_sitePlane_eq_toPlane : NodeMeta :=
  { decl := ``sitePlane_eq_toPlane, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING sitePlane: the joint-ascent planar carrier IS the planar vector of the oscillator (|w|, arg w)",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean" }

open Foundation.Meta in
def node_energy_clamp_append : NodeMeta :=
  { decl := ``energy_clamp_append, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: h ≥ 0; reference sites held by the controller"],
    title := "THE CLAMP AT GENUINE AMPLITUDES: spine A_H of the clamp coupling on free + held sites IS free A_H − Σ_i h_i a_i b_i cos(φ_i − ψ_i) (extends SpineDrive.energy_clamp_eq_driven beyond unit amplitude)",
    paper := "SpineStuartLandau.lean; SpineDrive.lean" }

open Foundation.Meta in
def node_slLaw_clamp_free : NodeMeta :=
  { decl := ``slLaw_clamp_free, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: h ≥ 0; reference sites held by the controller"],
    title := "THE CLAMP DRIVE IS THE SL LAW OF THE CLAMP COUPLING: at a free site it adds h_i u_i; with unit references at the cue phases this is the organism's drive h e^{iψ}",
    paper := "SpineStuartLandau.lean; nursery_gate_v0/w1/organism_w1.py (fast_drift, langevin); v05/organism.py" }

open Foundation.Meta in
def node_organism_drift_eq_slLaw : NodeMeta :=
  { decl := ``organism_drift_eq_slLaw, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real symmetric nonnegative C only (the organism's C is complex Hermitian with signed entries); no inhibition, triad, noise or amp_max clip"],
    title := "THE ORGANISM'S DRIFT, EXACTLY (covered pieces): for real symmetric C ≥ 0, (μ + g|w|² − s|w|⁴) w + C w + h e^{iψ} IS the spine SL law of the clamp coupling of C/2 at the free site",
    paper := "SpineStuartLandau.lean; nursery_gate_v0/w1/organism_w1.py (fast_drift, langevin); v05/organism.py" }

open Foundation.Meta in
def node_slFlow_symm_eq_slLaw : NodeMeta :=
  { decl := ``slFlow_symm_eq_slLaw, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ITEM 3 — ROOTING THE RECIPROCAL SL FLOW: for symmetric K ≥ 0 and ω = c = 0, slFlow IS the spine SL law of K/2 with Landau (μ_i − Σ_j K_ij, −1, 0)",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slFlow_eq_slCanonFlow : NodeMeta :=
  { decl := ``slFlow_eq_slCanonFlow, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ROOTING slFlow IN FULL: for every directed K ≥ 0 and every ω, c, slFlow IS the canon-form spine SL flow with Landau (μ_i − Σ_j K_ij, −1, 0)",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slCanonFlow_symm_eq_half : NodeMeta :=
  { decl := ``slCanonFlow_symm_eq_half, rung := 0, kind := .proven, root := .spine,
    title := "FACTOR-2 CONVENTION FOR SL: for symmetric K the canon-form SL flow (no rotation) is the gradient-form SL law of K/2",
    paper := "SpineStuartLandau.lean; Spine.canonPhaseFlow_symm_eq_half_phaseDrift" }

open Foundation.Meta in
def node_slCanonFlow_unit_phase : NodeMeta :=
  { decl := ``slCanonFlow_unit_phase, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: differentiable polar lift assumed"],
    title := "AT UNIT AMPLITUDE THE CANON SL PHASE VELOCITY IS CANON A_φ: with a_i = 1 and c_i = 0, φ̇_i = canonPhaseFlow K ω 0 θ i",
    paper := "SpineStuartLandau.lean; Spine.lean (canonPhaseFlow)" }

open Foundation.Meta in
def node_slPotential_eq_spine : NodeMeta :=
  { decl := ``slPotential_eq_spine, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ROOTING slPotential: the exact ordered-pair 1/4 SL potential IS the spine SL energy of K/2 with Landau (μ_i − d_i, −1, 0), d_i = Σ_j (K_ij + K_ji)/2",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean (LMFORMAL-0020)" }

open Foundation.Meta in
def node_slPotentialGrad_eq_neg_slLaw : NodeMeta :=
  { decl := ``slPotentialGrad_eq_neg_slLaw, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ROOTING slPotentialGrad: the exact SL gradient IS minus the spine SL law of K/2 with Landau (μ_i − d_i, −1, 0)",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slRadialPotential_eq_landauEnergy : NodeMeta :=
  { decl := ``slRadialPotential_eq_landauEnergy, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING slRadialPotential: the quartic radial SL potential IS the spine Landau energy with g = −1, s = 0",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slRadialGradient_eq_neg_slLaw : NodeMeta :=
  { decl := ``slRadialGradient_eq_neg_slLaw, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING slRadialGradient: the radial gradient IS minus the uncoupled spine SL law (Landau (μ, −1, 0))",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slCouplingPotential_eq_spine : NodeMeta :=
  { decl := ``slCouplingPotential_eq_spine, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ROOTING slCouplingPotential: the ordered-pair 1/4 diffusive potential IS A_H(K/2) + Σ_i d_i a_i²/2 on the spine",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slCouplingGradient_eq_neg_slLaw : NodeMeta :=
  { decl := ``slCouplingGradient_eq_neg_slLaw, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ROOTING slCouplingGradient: the symmetric diffusive gradient IS minus the spine SL law of K/2 with the degree term (−d_i, 0, 0)",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slNormSq_eq_amp_sq : NodeMeta :=
  { decl := ``slNormSq_eq_amp_sq, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING slNormSq: the Cartesian squared amplitude IS the oscillator amplitude squared at (|z|, arg z)",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slJ_eq : NodeMeta :=
  { decl := ``slJ_eq, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING slJ: the Cartesian quarter turn IS multiplication by i of each oscillator's coordinate",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_rotationResidual_eq : NodeMeta :=
  { decl := ``rotationResidual_eq, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING rotationResidual: the rotational/nonisochronous residual IS the canon SL flow with zero coupling and zero Landau term",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_directedDiffusiveResidual_eq : NodeMeta :=
  { decl := ``directedDiffusiveResidual_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ROOTING directedDiffusiveResidual: the antisymmetric diffusive current IS canon SL coupling flow minus its gradient part",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slResidual_eq : NodeMeta :=
  { decl := ``slResidual_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ROOTING slResidual: the non-gradient SL remainder IS the canon SL flow minus the gradient SL law",
    paper := "SpineStuartLandau.lean; StuartLandauEnergyRate.lean (LMFORMAL-0021)" }

open Foundation.Meta in
def node_slResidualPower_eq : NodeMeta :=
  { decl := ``slResidualPower_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ROOTING slResidualPower: the residual work IS the Cartesian pairing of −slLaw(K/2) with the canon-minus-gradient SL field",
    paper := "SpineStuartLandau.lean; StuartLandauEnergyRate.lean" }

open Foundation.Meta in
def node_slDirectedDiffusiveComponent_eq : NodeMeta :=
  { decl := ``slDirectedDiffusiveComponent_eq, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: real couplings K ≥ 0 (spine Coupling); tree objects with real K are rooted on the K ≥ 0 domain"],
    title := "ROOTING slDirectedDiffusiveComponent: the directed diffusive field IS the coupling part of the canon SL flow (Landau (−Σ_j K_ij, 0, 0))",
    paper := "SpineStuartLandau.lean; StuartLandauNoPotential.lean (LMFORMAL-0022)" }

open Foundation.Meta in
def node_amplitudeWeightedCoherence_toPlane : NodeMeta :=
  { decl := ``amplitudeWeightedCoherence_toPlane, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: on SLPlane (oscillator planes); the general inner-product-space definition is not rooted"],
    title := "ROOTING amplitudeWeightedCoherence: on oscillator planes it IS the A_H bond integrand a_o a_p cos(φ_o − φ_p)",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_amplitudeWeightedCoherence_eq_polar : NodeMeta :=
  { decl := ``amplitudeWeightedCoherence_eq_polar, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: SLPlane only; the general inner-product-space definition is not rooted"],
    title := "ROOTING amplitudeWeightedCoherence ON ALL OF SLPlane: for any planar u, v it IS a_u a_v cos(φ_u − φ_v) of their oscillators (|v|, arg v)",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_normalizedAlignment_toPlane : NodeMeta :=
  { decl := ``normalizedAlignment_toPlane, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: positive amplitudes; SLPlane only"],
    title := "ROOTING normalizedAlignment: on positive-amplitude oscillator planes it IS cos(φ_o − φ_p), the unit-amplitude A_H bond integrand",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_clrDrift_normalizedAlignment_eq_clr : NodeMeta :=
  { decl := ``clrDrift_normalizedAlignment_eq_clr, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: positive amplitudes; SLPlane only"],
    title := "THE NORMALIZED-ALIGNMENT CLR IS SPINE A_K: on positive-amplitude oscillator planes, clrDrift η r (normalizedAlignment) K = Spine.clr η r⁻¹ Δφ K",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean; Spine.clr_eq_clrDrift" }

open Foundation.Meta in
def node_amplitudeCarrier_eq_toPlane : NodeMeta :=
  { decl := ``amplitudeCarrier_eq_toPlane, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: amplitude a ≥ 0"],
    title := "ROOTING amplitudeCarrier: the planar carrier with amplitude a ≥ 0 and phase φ IS the planar vector of the oscillator (φ, a)",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_unitVec_eq_toPlane : NodeMeta :=
  { decl := ``unitVec_eq_toPlane, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING unitVec: the unit planar carrier IS the planar vector of the unit oscillator at phase φ",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_slQuarterTurn_toPlane : NodeMeta :=
  { decl := ``slQuarterTurn_toPlane, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING slQuarterTurn: the planar quarter turn IS the oscillator phase shift φ ↦ φ + π/2",
    paper := "SpineStuartLandau.lean; StuartLandauReciprocalCLR.lean" }

open Foundation.Meta in
def node_cart_capOsc : NodeMeta :=
  { decl := ``cart_capOsc, rung := 0, kind := .proven, root := .spine,
    title := "THE ORGANISM'S amp_max CLIP IS AN AMPLITUDE CAP: in Cartesian coordinates capping the amplitude at A is w ↦ w·A/|w| where |w| > A, else w",
    paper := "SpineStuartLandau.lean; nursery_gate_v0/w1/organism_w1.py (fast_drift, langevin); v05/organism.py" }

open Foundation.Meta in
def node_capState_withinCapacity : NodeMeta :=
  { decl := ``capState_withinCapacity, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: the clip map only; the clipped stochastic dynamics is not covered"],
    title := "A_bound FOR THE CLIPPED STATE: after the amp_max guard every amplitude is ≤ A, so the state is withinCapacity (n·A²)",
    paper := "SpineStuartLandau.lean; nursery_gate_v0/w1/organism_w1.py (fast_drift, langevin); v05/organism.py" }

open Foundation.Meta in
def node_amplitude_coherence_ascent_on_spine : NodeMeta :=
  { decl := ``amplitude_coherence_ascent_on_spine, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: coupling dynamics = amplitude-weighted CLR (clrDrift with c = a_s a_d cos Δφ = −A_H(unit bond)), NOT canon A_K; positive couplings; deterministic", "SCOPE: uniform Landau parameters"],
    title := "AMPLITUDE COHERENCE ASCENT ON THE SPINE: states on the spine SL law (bond coupling) + couplings on the amplitude-weighted CLR ⇒ −(A_H + Landau) − ΣU(k) never decreases",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean (sl_joint_coherence_ascent)" }

open Foundation.Meta in
def node_driven_capital_balance_on_spine : NodeMeta :=
  { decl := ``driven_capital_balance_on_spine, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: coupling dynamics = amplitude-weighted CLR (clrDrift with c = a_s a_d cos Δφ = −A_H(unit bond)), NOT canon A_K; positive couplings; deterministic", "SCOPE: uniform Landau parameters; reference sites moved by the controller"],
    title := "DRIVEN CAPITAL BALANCE ON THE SPINE: with the drive as held references, the driven capital −(A_H(clamp) + Landau) − ΣU(k) rises at least at the drive power Σ(x u̇x + y u̇y)",
    paper := "SpineStuartLandau.lean; AmplitudeJointCoherenceAscent.lean (sl_driven_capital_balance)" }

end Foundation.Rung0.SpineStuartLandau
