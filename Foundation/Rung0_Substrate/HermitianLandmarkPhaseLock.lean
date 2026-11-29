/-
Rung 0 (substrate) — HERMITIAN LANDMARK PHASE-LOCKING & ZERO-GPS OSCILLATOR SLAM PHYSICS
(rooting the `d420` Hermitian associative landmark coupling `C_hd_lm`, `C_grid_lm`, Stuart–Landau
phase-locking ODE/Euler updates, ISS bounded-noise capture tube, and dual-scale Vernier decoding
onto `MotherSpine`, `SpineGauge`, `SpineStuartLandau`, and `Spine`).

THE PHYSICS:
In `d420_engine.py`, an egocentric organism tracks heading `z_hd ∈ ℂ` and multi-scale grid phases
`z_grid ∈ ℂ⁴` without GPS or lookup tables by storing associative Hermitian landmark bonds
`C = ∑_m z*_m u_m†` and running supercritical Stuart–Landau phase locking
  `ż = (1 − |z|²) z + γ (C u_k)`   (`γ > 0`, `z* = e^{i φ*}`).

WHAT THIS MODULE PROVES (kernel-checked; zero `sorry`, zero custom axioms; Mathlib +
`MotherSpine` + `SpineGauge` + `SpineStuartLandau` + `Spine`):
1. `associative_hermitian_recall_exact_and_crosstalk_bound` (`.rooted` via `SpineGauge.cartesianEnergy`):
   Associative Hermitian coupling embeds as a bipartite Hermitian coupling on `Fin (d + 1)` whose
   `SpineGauge.cartesianEnergy` is `−Re(z̄ · (C q))`; orthonormal landmark signatures give exact
   recall `C u_k = z*_k`, and near-orthogonal signatures obey `‖C u_k − z*_k‖ ≤ ∑_{m ≠ k} |⟨u_m, u_k⟩|`.
2. `landmark_sl_flow_is_mother_spine_gradient` (`.rooted` via `MotherSpine` & `SpineStuartLandau`):
   `ż = (1 − |z|²) z + γ z*` IS identically `−∇_z` (Euclidean directional derivative) of the 2-site
   `MotherSpine.complexSLBodyEnergy` (= `d = 1` `MotherPrimitive.motherEnergy` + `SpineStuartLandau.landau`)
   with site 1 clamped at landmark unit `z*` and real Hermitian bond `γ`.
3. `polar_kuramoto_phase_error_law` (`.rooted` via `SpineStuartLandau.polar_velocity` & `Spine.phaseDrift`):
   For `z(t) = r(t) e^{i φ(t)}` (`r > 0`), `z* = e^{i φ*}`, `δφ = φ − φ*`, proves
   `ṙ = (1 − r²) r + γ cos(δφ)` and `δφ̇ = −(γ / r) sin(δφ) = Spine.phaseDrift / r²`.
4. `phase_lock_lyapunov_exponential_contraction` (`.rooted` via `Spine.energy`):
   For the shifted 2-site Spine energy `V(φ, φ*) = 1 + Spine.energy = 1 − cos(φ − φ*)` under
   time-varying phase-locking gain `α_fn(s) ≥ α_min > 0` (covering Theorem 3's `γ / r(s)` from
   `Spine.phaseDrift` whenever `0 < r(s) ≤ r_max`): `d/dt V = −α_fn(s) sin²(δφ) ≤ 0`, basin
   invariance `cos θ₀ ≤ cos(δφ(s))` is proved from `|δφ(0)| ≤ θ₀ < π`, and
   `V(t) ≤ V(0) exp(−2 α_min c₀ t)` with `c₀ = (1 + cos θ₀) / 2 > 0`.
5. `bounded_odometry_noise_iss_capture_tube` (`.rooted` via `Spine.energy`):
   Under `δφ̇ = −α_fn(s) sin(δφ) + η(s)` with `α_fn(s) ≥ α_min > 0`, `|η(s)| ≤ ε < α_min`, and
   `θ_ε = arcsin(ε / α_min) ∈ [0, π / 2)`:
   - `d/dt V < 0` strictly on `θ_ε < |δφ| < π − θ_ε`;
   - every sublevel tube `|δφ| ≤ θ₁` (`θ_ε < θ₁ < π − θ_ε`) and the tight tube `|δφ| ≤ θ_ε`
     are forward-invariant;
   - finite-time capture: starting from ANY `|δφ(0)| ≤ θ₁ < π − θ_ε`, for every `θ₂ ∈ (θ_ε, θ₁]`
     and `T > (θ₁ − θ₂) / (α_min * min(sin θ₂, sin θ₁) − ε)`, `|δφ(T)| ≤ θ₂`.
6. `discrete_euler_phase_lock_contraction` (`.rooted` via live `SpineStuartLandau.landauGain` &
   `Spine.energy`):
   General non-unit finite-step Euler + radial normalization matching `d420_engine.py:1452`:
   for ANY `r > 0`, `dt > 0`, `γ > 0`, `1 + dt (1 − r²) > 0` (live Landau term, covering the
   `r ≤ 1.5` clip regime for `dt < 0.8`), and ANY `φ_t, φ*` with `sin(φ_t − φ*) ≠ 0`,
   `z_next = z_t + dt * landmarkSLDrift γ z* z_t` is nonzero and its radial projection satisfies
   `cos(φ_t − φ*) < Re(conj z* · z_norm)` strictly (and strictly lowers `phaseLockLyapunov`).
7. `vernier_dual_scale_precision_sharpening` (`.mathematics`):
   For dual-scale wavevectors `0 < k₀ < k₁` (assuming unwrapped coarse phase `|k₀ x + ε₀| < π`),
   coarse lock `|k₀ δx₀| < π / (2 (k₁ / k₀))` and fine noise `|ε₁| < π / 2` uniquely pin the
   fine winding branch `m ∈ ℤ`, give pure-fine error `|x_fine − x| = |ε₁| / k₁ = (k₀ / k₁)(|ε₁| / k₀)`,
   and certify `d420`'s weighted least-squares Vernier fusion achieves both strictly lower
   worst-case error than coarse-only and strictly lower equal-variance MSE `(k₀² + k₁²)⁻¹ < k₁⁻² < k₀⁻²`.

SCOPE (honest; do not round up):
- Continuous-time ODE theorems assume differentiable trajectories solving the stated ODE on `[0, T]`;
  global ODE existence is standard Picard–Lindelöf and not re-proved here.
- Theorems 2–6 take a fixed landmark anchor `z*`; propagation of Theorem 1's finite-landmark
  crosstalk bound into a perturbed steady-state lock error, `d420`'s adaptive dead-zone weight
  `w_lock`, and Oja/Hebbian plasticity of `C` are not formalized here.
- Theorem 7 assumes the coarse phase `k₀ x + ε₀` lies in the principal unwrapped branch `(-π, π)`
  so `atan2(z₀) / k₀ = x + ε₀ / k₀` without coarse wrap-around.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung0_Substrate.SpineStuartLandau
import Foundation.Rung0_Substrate.MotherSpine

namespace Foundation.Rung0.HermitianLandmarkPhaseLock

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.Spine
open Foundation.Rung0.SpineGauge
open Foundation.Rung0.SpineStuartLandau
open Foundation.Rung0.MotherSpine
open scoped BigOperators

/-! ## Core Definitions -/

/-- Hermitian inner product `⟨x, y⟩ = ∑_j conj(x_j) * y_j` on `ℂᵈ`. -/
noncomputable def hermInner {d : ℕ} (x y : Fin d → ℂ) : ℂ :=
  ∑ j : Fin d, (starRingEnd ℂ) (x j) * y j

/-- Associative outer-product landmark row `C_j = ∑_m z*_m conj(u_{m,j})`. -/
noncomputable def assocCoupling {M d : ℕ} (z_star : Fin M → ℂ) (u : Fin M → (Fin d → ℂ))
    (j : Fin d) : ℂ :=
  ∑ m : Fin M, z_star m * (starRingEnd ℂ) (u m j)

/-- Associative Hermitian recall current `C q = ∑_j C_j q_j = ∑_m z*_m ⟨u_m, q⟩`. -/
noncomputable def assocRecall {M d : ℕ} (z_star : Fin M → ℂ) (u : Fin M → (Fin d → ℂ))
    (q : Fin d → ℂ) : ℂ :=
  ∑ j : Fin d, assocCoupling z_star u j * q j

/-- Bipartite `(d + 1) × (d + 1)` Hermitian coupling matrix embedding `assocCoupling` between
oscillator site `0` and landmark sensory sites `1..d` on the Spine. -/
noncomputable def landmarkBipartiteCoupling {M d : ℕ}
    (z_star : Fin M → ℂ) (u : Fin M → (Fin d → ℂ)) :
    Fin (d + 1) → Fin (d + 1) → ℂ :=
  Fin.cases
    (Fin.cases 0 (fun j => assocCoupling z_star u j))
    (fun i => Fin.cases ((starRingEnd ℂ) (assocCoupling z_star u i)) (fun _ => 0))

/-- Supercritical Stuart–Landau landmark phase-locking drift, expressed directly via
`SpineStuartLandau.landauGain 1 (-1) 0`:
`landmarkSLDrift γ z* z = (1 − ‖z‖²) z + γ z*`. -/
noncomputable def landmarkSLDrift (γ : ℝ) (z_star z : ℂ) : ℂ :=
  SpineStuartLandau.landauGain 1 (-1) 0 (‖z‖ ^ 2) • z + (γ : ℂ) * z_star

/-- The 2-site Hermitian coupling matrix linking free oscillator site `0` to clamped landmark
site `1` with real strength `γ`. -/
def twoSiteLandmarkCoupling (γ : ℝ) : Fin 2 → Fin 2 → ℂ :=
  ![![0, (γ : ℂ)], ![(γ : ℂ), 0]]

/-- The 2-site `MotherSpine.complexSLBodyEnergy` for a supercritical oscillator (`μ = 1, g = −1, s = 0`)
coupled to a clamped landmark unit `z*` with coupling `γ` and zero inhibition. -/
noncomputable def twoSiteLandmarkEnergy (γ : ℝ) (z_star z : ℂ) : ℝ :=
  MotherSpine.complexSLBodyEnergy (twoSiteLandmarkCoupling γ) ![1, 0] ![-1, 0] ![0, 0]
    0 Fin.elim0 ![z, z_star]

/-- Unit phasor `e^{i φ} = cos φ + i sin φ` in `ℂ`. -/
noncomputable def unitPhasor (φ : ℝ) : ℂ :=
  ⟨Real.cos φ, Real.sin φ⟩

/-- Unit-bond 2-site symmetric Spine coupling (`K 0 1 = K 1 0 = 1/2`). -/
noncomputable def unitLandmarkCoupling : Coupling (Fin 2) :=
  ![![0, (1 / 2 : NNReal)], ![(1 / 2 : NNReal), 0]]

/-- Shifted 2-site Spine phase-locking Lyapunov potential:
`phaseLockLyapunov φ φ* = 1 + Spine.energy unitLandmarkCoupling (unitState ![φ, φ*]) = 1 − cos(φ − φ*)`. -/
noncomputable def phaseLockLyapunov (φ φ_star : ℝ) : ℝ :=
  1 + Spine.energy unitLandmarkCoupling (Spine.unitState ![φ, φ_star])

/-! ## Helper Lemmas -/

theorem unitPhasor_eq_exp (φ : ℝ) : unitPhasor φ = Complex.exp ((φ : ℂ) * Complex.I) := by
  apply Complex.ext
  · simp [unitPhasor, Complex.exp_ofReal_mul_I_re]
  · simp [unitPhasor, Complex.exp_ofReal_mul_I_im]

theorem norm_unitPhasor (φ : ℝ) : ‖unitPhasor φ‖ = 1 := by
  rw [unitPhasor_eq_exp]
  exact Complex.norm_exp_ofReal_mul_I φ

theorem landmarkSLDrift_eq (γ : ℝ) (z_star z : ℂ) :
    landmarkSLDrift γ z_star z = (1 - ‖z‖ ^ 2) • z + (γ : ℂ) * z_star := by
  unfold landmarkSLDrift SpineStuartLandau.landauGain
  congr 1
  congr 1
  ring

theorem phaseLockLyapunov_eq (φ φ_star : ℝ) :
    phaseLockLyapunov φ φ_star = 1 - Real.cos (φ - φ_star) := by
  unfold phaseLockLyapunov Spine.energy unitLandmarkCoupling Spine.unitState Kr
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
    NNReal.coe_zero, NNReal.coe_one, NNReal.coe_div, NNReal.coe_ofNat, zero_mul, mul_one,
    zero_add, add_zero, ← Real.Angle.coe_sub, Real.Angle.cos_coe]
  rw [show φ_star - φ = -(φ - φ_star) by ring, Real.cos_neg]
  ring

theorem phaseLockLyapunov_nonneg (φ φ_star : ℝ) : 0 ≤ phaseLockLyapunov φ φ_star := by
  rw [phaseLockLyapunov_eq]
  linarith [Real.cos_le_one (φ - φ_star)]

/-! ## Theorem 1: Associative Hermitian Recall & Near-Orthogonal Crosstalk Bound -/

theorem assocRecall_eq_sum_inner {M d : ℕ} (z_star : Fin M → ℂ) (u : Fin M → (Fin d → ℂ))
    (q : Fin d → ℂ) :
    assocRecall z_star u q = ∑ m : Fin M, z_star m * hermInner (u m) q := by
  unfold assocRecall assocCoupling hermInner
  calc ∑ j : Fin d, (∑ m : Fin M, z_star m * (starRingEnd ℂ) (u m j)) * q j
      = ∑ j : Fin d, ∑ m : Fin M, z_star m * ((starRingEnd ℂ) (u m j) * q j) := by
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [Finset.sum_mul]
          exact Finset.sum_congr rfl fun m _ => by ring
    _ = ∑ m : Fin M, ∑ j : Fin d, z_star m * ((starRingEnd ℂ) (u m j) * q j) :=
          Finset.sum_comm
    _ = ∑ m : Fin M, z_star m * ∑ j : Fin d, (starRingEnd ℂ) (u m j) * q j := by
          refine Finset.sum_congr rfl fun m _ => (Finset.mul_sum _ _ _).symm

/-- **THEOREM 1 (ASSOCIATIVE HERMITIAN RECALL, SPINE COUPLING & CROSSTALK BOUND).**
For `M` stored landmarks `(z*_m, u_m)` with `C = ∑_m z*_m u_m†`:
1. `landmarkBipartiteCoupling z* u` is Hermitian on `Fin (d + 1)`, and its `SpineGauge.cartesianEnergy`
   on `(z, q)` equals `−Re(z̄ · (C q))` identically (embedding associative recall into the Spine);
2. Exact recall: if `⟨u_m, u_k⟩ = δ_{mk}`, then `C u_k = z*_k`;
3. Near-orthogonal crosstalk bound: if `⟨u_k, u_k⟩ = 1` and `∀ m, ‖z*_m‖ ≤ 1`, then
   `‖C u_k − z*_k‖ ≤ ∑_{m ≠ k} ‖⟨u_m, u_k⟩‖`. -/
theorem associative_hermitian_recall_exact_and_crosstalk_bound {M d : ℕ}
    (z_star : Fin M → ℂ) (u : Fin M → (Fin d → ℂ)) (z : ℂ) (q : Fin d → ℂ) (k : Fin M) :
    (∀ a b : Fin (d + 1),
      landmarkBipartiteCoupling z_star u b a =
        (starRingEnd ℂ) (landmarkBipartiteCoupling z_star u a b)) ∧
    SpineGauge.cartesianEnergy (landmarkBipartiteCoupling z_star u) (Fin.cons z q)
      = -((starRingEnd ℂ) z * assocRecall z_star u q).re ∧
    ((∀ m : Fin M, hermInner (u m) (u k) = if m = k then 1 else 0) →
      assocRecall z_star u (u k) = z_star k) ∧
    (hermInner (u k) (u k) = 1 → (∀ m : Fin M, ‖z_star m‖ ≤ 1) →
      ‖assocRecall z_star u (u k) - z_star k‖
        ≤ ∑ m ∈ Finset.univ.erase k, ‖hermInner (u m) (u k)‖) := by
  have hherm : ∀ a b : Fin (d + 1),
      landmarkBipartiteCoupling z_star u b a =
        (starRingEnd ℂ) (landmarkBipartiteCoupling z_star u a b) := by
    intro a b
    refine Fin.cases ?_ (fun i => ?_) a <;> refine Fin.cases ?_ (fun j => ?_) b
    · simp [landmarkBipartiteCoupling]
    · simp [landmarkBipartiteCoupling]
    · simp [landmarkBipartiteCoupling]
    · simp [landmarkBipartiteCoupling]
  have hcart : SpineGauge.cartesianEnergy (landmarkBipartiteCoupling z_star u) (Fin.cons z q)
      = -((starRingEnd ℂ) z * assocRecall z_star u q).re := by
    let w : Fin (d + 1) → ℂ := Fin.cons z q
    change SpineGauge.cartesianEnergy (landmarkBipartiteCoupling z_star u) w
      = -((starRingEnd ℂ) z * assocRecall z_star u q).re
    unfold SpineGauge.cartesianEnergy assocRecall
    have hsum : (∑ a : Fin (d + 1), ∑ b : Fin (d + 1),
          (starRingEnd ℂ) (w a) * landmarkBipartiteCoupling z_star u a b * w b)
        = (∑ j : Fin d, (starRingEnd ℂ) z * assocCoupling z_star u j * q j)
          + (starRingEnd ℂ) (∑ j : Fin d, (starRingEnd ℂ) z * assocCoupling z_star u j * q j) := by
      rw [Fin.sum_univ_succ]
      have h0 : ∑ b : Fin (d + 1),
          (starRingEnd ℂ) (w 0) * landmarkBipartiteCoupling z_star u 0 b * w b
          = ∑ j : Fin d, (starRingEnd ℂ) z * assocCoupling z_star u j * q j := by
        rw [Fin.sum_univ_succ]
        simp [w, landmarkBipartiteCoupling]
      have hsucc : ∑ i : Fin d, ∑ b : Fin (d + 1),
          (starRingEnd ℂ) (w i.succ) * landmarkBipartiteCoupling z_star u i.succ b * w b
          = (starRingEnd ℂ) (∑ j : Fin d, (starRingEnd ℂ) z * assocCoupling z_star u j * q j) := by
        rw [map_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Fin.sum_univ_succ]
        simp only [w, Fin.cons_zero, Fin.cons_succ, landmarkBipartiteCoupling, Fin.cases_succ,
          Fin.cases_zero, mul_zero, zero_mul, Finset.sum_const_zero, add_zero,
          map_mul, Complex.conj_conj]
        ring
      rw [h0, hsucc]
    rw [hsum, Complex.add_re, Complex.conj_re]
    have hmul : (starRingEnd ℂ) z * ∑ j : Fin d, assocCoupling z_star u j * q j
        = ∑ j : Fin d, (starRingEnd ℂ) z * assocCoupling z_star u j * q j := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => by ring
    rw [hmul]
    ring
  refine ⟨hherm, hcart, fun horth => ?_, fun hunit hz => ?_⟩
  · rw [assocRecall_eq_sum_inner]
    rw [Finset.sum_eq_single k]
    · rw [horth k, if_pos rfl, mul_one]
    · intro m _ hmk
      rw [horth m, if_neg hmk, mul_zero]
    · intro hmem; exact absurd (Finset.mem_univ k) hmem
  · rw [assocRecall_eq_sum_inner]
    have hsplit : (∑ m : Fin M, z_star m * hermInner (u m) (u k)) - z_star k
        = ∑ m ∈ Finset.univ.erase k, z_star m * hermInner (u m) (u k) := by
      rw [← Finset.add_sum_erase Finset.univ (fun m => z_star m * hermInner (u m) (u k))
        (Finset.mem_univ k), hunit, mul_one, add_sub_cancel_left]
    rw [hsplit]
    calc ‖∑ m ∈ Finset.univ.erase k, z_star m * hermInner (u m) (u k)‖
        ≤ ∑ m ∈ Finset.univ.erase k, ‖z_star m * hermInner (u m) (u k)‖ :=
          norm_sum_le _ _
      _ = ∑ m ∈ Finset.univ.erase k, ‖z_star m‖ * ‖hermInner (u m) (u k)‖ := by
          refine Finset.sum_congr rfl fun m _ => norm_mul _ _
      _ ≤ ∑ m ∈ Finset.univ.erase k, 1 * ‖hermInner (u m) (u k)‖ := by
          refine Finset.sum_le_sum fun m _ =>
            mul_le_mul_of_nonneg_right (hz m) (norm_nonneg _)
      _ = ∑ m ∈ Finset.univ.erase k, ‖hermInner (u m) (u k)‖ := by
          refine Finset.sum_congr rfl fun m _ => one_mul _

/-! ## Theorem 2: Landmark Stuart–Landau Flow IS −∇_z of MotherSpine Energy -/

theorem twoSiteLandmarkCoupling_herm (γ : ℝ) (i j : Fin 2) :
    twoSiteLandmarkCoupling γ j i = (starRingEnd ℂ) (twoSiteLandmarkCoupling γ i j) := by
  fin_cases i <;> fin_cases j <;> simp [twoSiteLandmarkCoupling]

/-- **THEOREM 2 (LANDMARK STUART–LANDAU FLOW IS MOTHER SPINE GRADIENT).**
For any real coupling `γ` and clamped landmark target `z* : ℂ`:
1. `twoSiteLandmarkCoupling γ` is Hermitian;
2. `twoSiteLandmarkEnergy γ z* z` equals `d = 1` `MotherPrimitive.motherEnergy` +
   `SpineStuartLandau.landau 1 (-1) 0 (‖z‖²)`, and explicitly
   `−γ Re(z̄ z*) − (1 / 2) ‖z‖² + (1 / 4) ‖z‖⁴`;
3. For every Cartesian perturbation `v : ℂ` on site `0` (site `1` clamped at `z*`),
   the directional derivative of `twoSiteLandmarkEnergy γ z*` along `v` is
   `−Re(v̄ · landmarkSLDrift γ z* z)` (directly via `MotherSpine.complexSLBody_hasDerivAt_line`). -/
theorem landmark_sl_flow_is_mother_spine_gradient (γ : ℝ) (z_star z v : ℂ) :
    (∀ i j : Fin 2, twoSiteLandmarkCoupling γ j i =
      (starRingEnd ℂ) (twoSiteLandmarkCoupling γ i j)) ∧
    twoSiteLandmarkEnergy γ z_star z
      = motherEnergy (Kr (complexCoupling (twoSiteLandmarkCoupling γ)))
          (u1Connection (complexTwist (twoSiteLandmarkCoupling γ)))
          (fun i => !![![z, z_star] i])
        + landau 1 (-1) 0 (‖z‖ ^ 2) ∧
    twoSiteLandmarkEnergy γ z_star z
      = -γ * ((starRingEnd ℂ) z * z_star).re - (1 / 2 : ℝ) * ‖z‖ ^ 2 + (1 / 4 : ℝ) * ‖z‖ ^ 4 ∧
    HasDerivAt (fun t : ℝ => twoSiteLandmarkEnergy γ z_star (z + (t : ℂ) * v))
      (-((starRingEnd ℂ) v * landmarkSLDrift γ z_star z).re) 0 := by
  have hherm := twoSiteLandmarkCoupling_herm γ
  have hmother : twoSiteLandmarkEnergy γ z_star z
      = motherEnergy (Kr (complexCoupling (twoSiteLandmarkCoupling γ)))
          (u1Connection (complexTwist (twoSiteLandmarkCoupling γ)))
          (fun i => !![![z, z_star] i])
        + landau 1 (-1) 0 (‖z‖ ^ 2) := by
    unfold twoSiteLandmarkEnergy
    rw [MotherSpine.complexSLBodyEnergy_eq_mother]
    have hinh0 : SpineInhibition.inhEnergy 0 (Fin.elim0 : Fin 0 → Finset (Fin 2)) ![z, z_star] = 0 := by
      simp [SpineInhibition.inhEnergy]
    rw [hinh0, add_zero]
    congr 1
    simp [Fin.sum_univ_two, landau]
  have hexplicit : twoSiteLandmarkEnergy γ z_star z
      = -γ * ((starRingEnd ℂ) z * z_star).re - (1 / 2 : ℝ) * ‖z‖ ^ 2 + (1 / 4 : ℝ) * ‖z‖ ^ 4 := by
    unfold twoSiteLandmarkEnergy MotherSpine.complexSLBodyEnergy SpineGauge.cartesianEnergy
      twoSiteLandmarkCoupling SpineStuartLandau.landau SpineInhibition.inhEnergy
    simp only [Fin.sum_univ_two, Fin.sum_univ_zero, Matrix.cons_val_zero, Matrix.cons_val_one,
      mul_zero, zero_mul, zero_add, add_zero, Complex.add_re]
    have hconj_re : ((starRingEnd ℂ) z_star * (γ : ℂ) * z).re = ((starRingEnd ℂ) z * (γ : ℂ) * z_star).re := by
      have h1 : (starRingEnd ℂ) ((starRingEnd ℂ) z_star * (γ : ℂ) * z) = (starRingEnd ℂ) z * (γ : ℂ) * z_star := by
        simp [map_mul, Complex.conj_ofReal]
        ring
      rw [← Complex.conj_re, h1]
    have hmul_re : ((starRingEnd ℂ) z * (γ : ℂ) * z_star).re = γ * ((starRingEnd ℂ) z * z_star).re := by
      rw [show (starRingEnd ℂ) z * (γ : ℂ) * z_star = (γ : ℂ) * ((starRingEnd ℂ) z * z_star) by ring,
        Complex.re_ofReal_mul]
    rw [hconj_re, hmul_re]
    ring
  have hderiv : HasDerivAt (fun t : ℝ => twoSiteLandmarkEnergy γ z_star (z + (t : ℂ) * v))
      (-((starRingEnd ℂ) v * landmarkSLDrift γ z_star z).re) 0 := by
    have hbody := MotherSpine.complexSLBody_hasDerivAt_line (twoSiteLandmarkCoupling γ) hherm
      ![1, 0] ![-1, 0] ![0, 0] 0 (Fin.elim0 : Fin 0 → Finset (Fin 2)) ![z, z_star] ![v, 0]
    have hfun : (fun t : ℝ =>
        MotherSpine.complexSLBodyEnergy (twoSiteLandmarkCoupling γ) ![1, 0] ![-1, 0] ![0, 0]
          0 (Fin.elim0 : Fin 0 → Finset (Fin 2)) (fun i => ![z, z_star] i + (t : ℂ) * ![v, 0] i))
        = fun t : ℝ => twoSiteLandmarkEnergy γ z_star (z + (t : ℂ) * v) := by
      funext t
      unfold twoSiteLandmarkEnergy
      congr 1
      ext i
      fin_cases i <;> simp
    rw [hfun] at hbody
    convert hbody using 1
    simp only [Fin.sum_univ_two, Fin.sum_univ_zero, Matrix.cons_val_zero, Matrix.cons_val_one,
      twoSiteLandmarkCoupling, map_zero, zero_mul, Complex.zero_re,
      mul_zero, zero_add, add_zero, sub_zero, landmarkSLDrift]
  exact ⟨hherm, hmother, hexplicit, hderiv⟩

/-! ## Theorem 3: Polar Kuramoto Phase-Error Law -/

/-- **THEOREM 3 (POLAR KURAMOTO PHASE-ERROR LAW).**
If `z(t) = r(t) e^{i φ(t)}` (`r(t) > 0`) evolves under `landmarkSLDrift γ (unitPhasor φ*) (z t)`,
then (directly via `SpineStuartLandau.polar_velocity`):
1. Radial ODE: `ṙ(t) = (1 − r(t)²) r(t) + γ cos(φ(t) − φ*)`;
2. Phase-error ODE: `δφ̇(t) = −(γ / r(t)) sin(φ(t) − φ*)` where `δφ(t) = φ(t) − φ*`;
3. Spine phase-drift rooting: when `γ ≥ 0`, `δφ̇(t) = Spine.phaseDrift K_γ s 0 / r(t)²` for the
   2-site Spine coupling `K_γ` with off-diagonal `γ / 2`. -/
theorem polar_kuramoto_phase_error_law (r φ : ℝ → ℝ) (r' φ' γ φ_star t : ℝ)
    (hr : 0 < r t) (hdr : HasDerivAt r r' t) (hdφ : HasDerivAt φ φ' t)
    (hx : HasDerivAt (fun τ => r τ * Real.cos (φ τ))
      (landmarkSLDrift γ (unitPhasor φ_star) ⟨r t * Real.cos (φ t), r t * Real.sin (φ t)⟩).re t)
    (hy : HasDerivAt (fun τ => r τ * Real.sin (φ τ))
      (landmarkSLDrift γ (unitPhasor φ_star) ⟨r t * Real.cos (φ t), r t * Real.sin (φ t)⟩).im t) :
    r' = (1 - (r t) ^ 2) * r t + γ * Real.cos (φ t - φ_star) ∧
    φ' = -(γ / r t) * Real.sin (φ t - φ_star) ∧
    HasDerivAt (fun τ => φ τ - φ_star) (-(γ / r t) * Real.sin (φ t - φ_star)) t ∧
    (∀ hγ : 0 ≤ γ,
      let K_γ : Coupling (Fin 2) := ![![0, ⟨γ / 2, by linarith⟩], ![⟨γ / 2, by linarith⟩, 0]]
      φ' = Spine.phaseDrift K_γ (SpineStuartLandau.polarState ![r t, 1] ![φ t, φ_star]) 0 / (r t) ^ 2) := by
  obtain ⟨hr_eq, hφ_eq⟩ := SpineStuartLandau.polar_velocity r φ r' φ' _ t hr hdr hdφ hx hy
  set w : ℂ := ⟨r t * Real.cos (φ t), r t * Real.sin (φ t)⟩ with hw_def
  have hnorm_sq : ‖w‖ ^ 2 = (r t) ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply, hw_def]
    dsimp only
    have hc := Real.cos_sq_add_sin_sq (φ t)
    linear_combination ((r t) ^ 2) * hc
  have hre_num : (landmarkSLDrift γ (unitPhasor φ_star) w * (starRingEnd ℂ) w).re
      = r t * ((1 - (r t) ^ 2) * r t + γ * Real.cos (φ t - φ_star)) := by
    rw [landmarkSLDrift_eq, hnorm_sq, hw_def, add_mul, Complex.add_re, smul_mul_assoc,
      Complex.smul_re, smul_eq_mul]
    simp only [unitPhasor, Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im,
      Complex.ofReal_re, Complex.ofReal_im, Real.cos_sub]
    have hc := Real.cos_sq_add_sin_sq (φ t)
    linear_combination ((1 - (r t) ^ 2) * (r t) ^ 2) * hc
  have him_num : (landmarkSLDrift γ (unitPhasor φ_star) w * (starRingEnd ℂ) w).im
      = -(γ * r t * Real.sin (φ t - φ_star)) := by
    rw [landmarkSLDrift_eq, hnorm_sq, hw_def, add_mul, Complex.add_im, smul_mul_assoc,
      Complex.smul_im, smul_eq_mul]
    simp only [unitPhasor, Complex.mul_im, Complex.mul_re, Complex.conj_re, Complex.conj_im,
      Complex.ofReal_re, Complex.ofReal_im, Real.sin_sub]
    ring
  have hr_final : r' = (1 - (r t) ^ 2) * r t + γ * Real.cos (φ t - φ_star) := by
    rw [hr_eq, hre_num]
    field_simp [hr.ne']
  have hφ_final : φ' = -(γ / r t) * Real.sin (φ t - φ_star) := by
    rw [hφ_eq, him_num]
    field_simp [hr.ne']
  have hdδφ : HasDerivAt (fun τ => φ τ - φ_star) (-(γ / r t) * Real.sin (φ t - φ_star)) t := by
    have := hdφ.sub_const φ_star
    rwa [hφ_final] at this
  refine ⟨hr_final, hφ_final, hdδφ, fun hγ => ?_⟩
  dsimp only
  unfold Spine.phaseDrift SpineStuartLandau.polarState Kr
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
    NNReal.coe_zero, zero_add, add_zero, zero_mul,
    Real.coe_toNNReal _ hr.le, Real.coe_toNNReal _ zero_le_one,
    ← Real.Angle.coe_sub, Real.Angle.sin_coe]
  rw [hφ_final]
  field_simp [hr.ne']
  change -(γ * Real.sin (φ t - φ_star)) = -(Real.sin (φ t - φ_star) * (γ / 2) * (1 + 1))
  ring

/-! ## Theorem 4: Phase-Lock Lyapunov Exponential Contraction (Time-Varying Gain & Spine Drift Link) -/

/-- **THEOREM 4 (PHASE-LOCK LYAPUNOV EXPONENTIAL CONTRACTION).**
Under the Kuramoto phase-locking ODE `φ̇(s) = −α_fn(s) sin(φ(s) − φ*)` with time-varying gain
`α_fn(s) ≥ α_min > 0` on `[0, t]` (`t ≥ 0`) — directly covering Theorem 3's polar Spine phase
velocity `α_fn(s) = γ / r(s) = −Spine.phaseDrift / (r(s)² sin δφ)` whenever `0 < r(s) ≤ r_max` —
starting inside the capture basin `|φ(0) − φ*| ≤ θ₀ < π` (`0 ≤ θ₀`):
1. `c₀ := (1 + cos θ₀) / 2 > 0`;
2. The shifted 2-site Spine energy `V(s) = phaseLockLyapunov (φ s) φ*` satisfies
   `V'(s) = −α_fn(s) sin²(φ(s) − φ*) ≤ 0` everywhere on `[0, t]`;
3. Basin invariance holds automatically: `cos θ₀ ≤ cos(φ(s) − φ*)` for all `s ∈ [0, t]`;
4. Exponential contraction bound: `V(t) ≤ V(0) * exp(−2 α_min c₀ t)`. -/
theorem phase_lock_lyapunov_exponential_contraction (φ α_fn : ℝ → ℝ) (φ_star α_min θ₀ t : ℝ)
    (hα : 0 < α_min) (hα_ge : ∀ s ∈ Set.Icc 0 t, α_min ≤ α_fn s)
    (hθ₀_nn : 0 ≤ θ₀) (hθ₀_lt : θ₀ < Real.pi) (ht : 0 ≤ t)
    (hode : ∀ s ∈ Set.Icc 0 t, HasDerivAt φ (-(α_fn s) * Real.sin (φ s - φ_star)) s)
    (hinit : |φ 0 - φ_star| ≤ θ₀) :
    let c₀ := (1 + Real.cos θ₀) / 2
    0 < c₀ ∧
    (∀ s ∈ Set.Icc 0 t,
      HasDerivAt (fun τ => phaseLockLyapunov (φ τ) φ_star)
        (-(α_fn s) * (Real.sin (φ s - φ_star)) ^ 2) s) ∧
    (∀ s ∈ Set.Icc 0 t, Real.cos θ₀ ≤ Real.cos (φ s - φ_star)) ∧
    phaseLockLyapunov (φ t) φ_star
      ≤ phaseLockLyapunov (φ 0) φ_star * Real.exp (-(2 * α_min * c₀ * t)) := by
  dsimp only
  set c₀ := (1 + Real.cos θ₀) / 2 with hc₀_def
  have hcos_gt : -1 < Real.cos θ₀ := by
    have hlt := Real.strictAntiOn_cos (Set.mem_Icc.mpr ⟨hθ₀_nn, le_of_lt hθ₀_lt⟩)
      (Set.mem_Icc.mpr ⟨le_of_lt Real.pi_pos, le_rfl⟩) hθ₀_lt
    rwa [Real.cos_pi] at hlt
  have hc₀_pos : 0 < c₀ := by rw [hc₀_def]; linarith
  have hV_eq : (fun τ => phaseLockLyapunov (φ τ) φ_star) = fun τ => 1 - Real.cos (φ τ - φ_star) :=
    funext fun τ => phaseLockLyapunov_eq (φ τ) φ_star
  have hV_deriv : ∀ s ∈ Set.Icc 0 t,
      HasDerivAt (fun τ => phaseLockLyapunov (φ τ) φ_star)
        (-(α_fn s) * (Real.sin (φ s - φ_star)) ^ 2) s := by
    intro s hs
    rw [hV_eq]
    have hsub : HasDerivAt (fun τ => φ τ - φ_star) (-(α_fn s) * Real.sin (φ s - φ_star)) s :=
      (hode s hs).sub_const φ_star
    have hcos_d := (hsub.cos).const_sub 1
    convert hcos_d using 1
    ring
  have hV_anti : AntitoneOn (fun τ => phaseLockLyapunov (φ τ) φ_star) (Set.Icc 0 t) := by
    refine antitoneOn_of_deriv_nonpos (convex_Icc 0 t) ?_ ?_ ?_
    · exact fun s hs => (hV_deriv s hs).continuousAt.continuousWithinAt
    · exact fun s hs => (hV_deriv s (interior_subset hs)).differentiableAt.differentiableWithinAt
    · intro s hs
      rw [(hV_deriv s (interior_subset hs)).deriv]
      have hαs : 0 ≤ α_fn s := le_trans (le_of_lt hα) (hα_ge s (interior_subset hs))
      have : 0 ≤ α_fn s * (Real.sin (φ s - φ_star)) ^ 2 := mul_nonneg hαs (sq_nonneg _)
      linarith
  have hcos_init : Real.cos θ₀ ≤ Real.cos (φ 0 - φ_star) := by
    rw [← Real.cos_abs (φ 0 - φ_star)]
    exact Real.strictAntiOn_cos.antitoneOn
      (Set.mem_Icc.mpr ⟨abs_nonneg _, le_trans hinit (le_of_lt hθ₀_lt)⟩)
      (Set.mem_Icc.mpr ⟨hθ₀_nn, le_of_lt hθ₀_lt⟩) hinit
  have hbasin : ∀ s ∈ Set.Icc 0 t, Real.cos θ₀ ≤ Real.cos (φ s - φ_star) := by
    intro s hs
    have hVs_le : phaseLockLyapunov (φ s) φ_star ≤ phaseLockLyapunov (φ 0) φ_star :=
      hV_anti (Set.left_mem_Icc.mpr ht) hs hs.1
    rw [phaseLockLyapunov_eq, phaseLockLyapunov_eq] at hVs_le
    linarith
  let G : ℝ → ℝ := fun τ => phaseLockLyapunov (φ τ) φ_star * Real.exp (2 * α_min * c₀ * τ)
  have hG_deriv : ∀ s ∈ Set.Icc 0 t,
      HasDerivAt G
        ((-(α_fn s) * (Real.sin (φ s - φ_star)) ^ 2 + 2 * α_min * c₀ * phaseLockLyapunov (φ s) φ_star) *
          Real.exp (2 * α_min * c₀ * s)) s := by
    intro s hs
    have hexp : HasDerivAt (fun τ => Real.exp (2 * α_min * c₀ * τ))
        (Real.exp (2 * α_min * c₀ * s) * (2 * α_min * c₀)) s := by
      have hlin : HasDerivAt (fun τ => 2 * α_min * c₀ * τ) (2 * α_min * c₀) s := by
        simpa using (hasDerivAt_id s).const_mul (2 * α_min * c₀)
      simpa using hlin.exp
    have hprod := (hV_deriv s hs).mul hexp
    convert hprod using 1
    ring
  have hG_deriv_nonpos : ∀ s ∈ Set.Icc 0 t,
      (-(α_fn s) * (Real.sin (φ s - φ_star)) ^ 2 + 2 * α_min * c₀ * phaseLockLyapunov (φ s) φ_star) *
        Real.exp (2 * α_min * c₀ * s) ≤ 0 := by
    intro s hs
    have hα_step : -(α_fn s) * (Real.sin (φ s - φ_star)) ^ 2 ≤ -α_min * (Real.sin (φ s - φ_star)) ^ 2 := by
      have hle := mul_le_mul_of_nonneg_right (hα_ge s hs) (sq_nonneg (Real.sin (φ s - φ_star)))
      linarith
    have hsin_sq : (Real.sin (φ s - φ_star)) ^ 2
        = (1 + Real.cos (φ s - φ_star)) * (1 - Real.cos (φ s - φ_star)) := by
      have hc := Real.sin_sq_add_cos_sq (φ s - φ_star)
      nlinarith
    have hfactor : -α_min * (Real.sin (φ s - φ_star)) ^ 2 + 2 * α_min * c₀ * phaseLockLyapunov (φ s) φ_star
        = -α_min * (Real.cos (φ s - φ_star) - Real.cos θ₀) * (1 - Real.cos (φ s - φ_star)) := by
      rw [hsin_sq, phaseLockLyapunov_eq, hc₀_def]
      ring
    have hdiff_nn : 0 ≤ Real.cos (φ s - φ_star) - Real.cos θ₀ := sub_nonneg.mpr (hbasin s hs)
    have h1m_nn : 0 ≤ 1 - Real.cos (φ s - φ_star) := by linarith [Real.cos_le_one (φ s - φ_star)]
    have hpre_min : -α_min * (Real.sin (φ s - φ_star)) ^ 2 + 2 * α_min * c₀ * phaseLockLyapunov (φ s) φ_star ≤ 0 := by
      rw [hfactor]
      have : 0 ≤ α_min * (Real.cos (φ s - φ_star) - Real.cos θ₀) * (1 - Real.cos (φ s - φ_star)) :=
        mul_nonneg (mul_nonneg (le_of_lt hα) hdiff_nn) h1m_nn
      linarith
    have hpre : -(α_fn s) * (Real.sin (φ s - φ_star)) ^ 2 + 2 * α_min * c₀ * phaseLockLyapunov (φ s) φ_star ≤ 0 := by
      linarith
    exact mul_nonpos_of_nonpos_of_nonneg hpre (le_of_lt (Real.exp_pos _))
  have hG_anti : AntitoneOn G (Set.Icc 0 t) := by
    refine antitoneOn_of_deriv_nonpos (convex_Icc 0 t) ?_ ?_ ?_
    · exact fun s hs => (hG_deriv s hs).continuousAt.continuousWithinAt
    · exact fun s hs => (hG_deriv s (interior_subset hs)).differentiableAt.differentiableWithinAt
    · intro s hs
      rw [(hG_deriv s (interior_subset hs)).deriv]
      exact hG_deriv_nonpos s (interior_subset hs)
  have hGt_le : G t ≤ G 0 := hG_anti (Set.left_mem_Icc.mpr ht) (Set.right_mem_Icc.mpr ht) ht
  have hcontract : phaseLockLyapunov (φ t) φ_star
      ≤ phaseLockLyapunov (φ 0) φ_star * Real.exp (-(2 * α_min * c₀ * t)) := by
    simp only [G, mul_zero, Real.exp_zero, mul_one] at hGt_le
    have hexp_pos : 0 < Real.exp (-(2 * α_min * c₀ * t)) := Real.exp_pos _
    have hmul := mul_le_mul_of_nonneg_right hGt_le (le_of_lt hexp_pos)
    have hcancel : Real.exp (2 * α_min * c₀ * t) * Real.exp (-(2 * α_min * c₀ * t)) = 1 := by
      rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
    rw [mul_assoc, hcancel, mul_one] at hmul
    exact hmul
  exact ⟨hc₀_pos, hV_deriv, hbasin, hcontract⟩

/-- Direct bridge from Theorem 3 (`Spine.phaseDrift` polar ODE with `0 < r(s) ≤ r_max`) to
Theorem 4 (`phase_lock_lyapunov_exponential_contraction` with `α_min = γ / r_max`). -/
theorem phase_lock_contraction_of_spine_polar_drift (r φ : ℝ → ℝ) (φ_star γ r_max θ₀ t : ℝ)
    (hγ : 0 < γ) (hr_max : 0 < r_max) (hθ₀_nn : 0 ≤ θ₀) (hθ₀_lt : θ₀ < Real.pi) (ht : 0 ≤ t)
    (hr_pos : ∀ s ∈ Set.Icc 0 t, 0 < r s) (hr_le : ∀ s ∈ Set.Icc 0 t, r s ≤ r_max)
    (hode : ∀ s ∈ Set.Icc 0 t,
      let K_γ : Coupling (Fin 2) := ![![0, ⟨γ / 2, by linarith⟩], ![⟨γ / 2, by linarith⟩, 0]]
      HasDerivAt φ (Spine.phaseDrift K_γ (SpineStuartLandau.polarState ![r s, 1] ![φ s, φ_star]) 0 / (r s) ^ 2) s)
    (hinit : |φ 0 - φ_star| ≤ θ₀) :
    phaseLockLyapunov (φ t) φ_star
      ≤ phaseLockLyapunov (φ 0) φ_star * Real.exp (-(2 * (γ / r_max) * ((1 + Real.cos θ₀) / 2) * t)) := by
  have hode' : ∀ s ∈ Set.Icc 0 t, HasDerivAt φ (-(γ / r s) * Real.sin (φ s - φ_star)) s := by
    intro s hs
    have hd := hode s hs
    dsimp only at hd
    have heq : Spine.phaseDrift ![![0, ⟨γ / 2, by linarith⟩], ![⟨γ / 2, by linarith⟩, 0]]
        (SpineStuartLandau.polarState ![r s, 1] ![φ s, φ_star]) 0 / (r s) ^ 2
        = -(γ / r s) * Real.sin (φ s - φ_star) := by
      unfold Spine.phaseDrift SpineStuartLandau.polarState Kr
      simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
        NNReal.coe_zero, zero_add, add_zero, zero_mul,
        Real.coe_toNNReal _ (hr_pos s hs).le, Real.coe_toNNReal _ zero_le_one,
        ← Real.Angle.coe_sub, Real.Angle.sin_coe]
      field_simp [(hr_pos s hs).ne']
      change -((γ / 2) * (1 + 1) * Real.sin (φ s - φ_star)) = -(γ * Real.sin (φ s - φ_star))
      ring
    rwa [heq] at hd
  have hα_ge : ∀ s ∈ Set.Icc 0 t, γ / r_max ≤ γ / r s := fun s hs =>
    div_le_div_of_nonneg_left (le_of_lt hγ) (hr_pos s hs) (hr_le s hs)
  exact (phase_lock_lyapunov_exponential_contraction φ (fun s => γ / r s) φ_star (γ / r_max)
    θ₀ t (div_pos hγ hr_max) hα_ge hθ₀_nn hθ₀_lt ht hode' hinit).2.2.2

/-! ## Theorem 5: Bounded Odometry Noise ISS Capture Tube (Invariance + Finite-Time Capture) -/

private lemma sin_gt_sin_arcsin_on_band {θ_ε u : ℝ} (hθ0 : 0 ≤ θ_ε) (hθlt : θ_ε < Real.pi / 2)
    (hlo : θ_ε < u) (hhi : u < Real.pi - θ_ε) :
    Real.sin θ_ε < Real.sin u := by
  by_cases hmid : u ≤ Real.pi / 2
  · exact Real.strictMonoOn_sin
      (Set.mem_Icc.mpr ⟨by linarith [Real.pi_pos], le_of_lt hθlt⟩)
      (Set.mem_Icc.mpr ⟨by linarith [Real.pi_pos], hmid⟩) hlo
  · push Not at hmid
    rw [← Real.sin_pi_sub u]
    exact Real.strictMonoOn_sin
      (Set.mem_Icc.mpr ⟨by linarith [Real.pi_pos], le_of_lt hθlt⟩)
      (Set.mem_Icc.mpr ⟨by linarith [Real.pi_pos], by linarith⟩)
      (by linarith)

private lemma min_sin_le_sin_on_Icc {a b u : ℝ} (ha : 0 ≤ a) (hb : b ≤ Real.pi)
    (hlo : a ≤ u) (hhi : u ≤ b) :
    min (Real.sin a) (Real.sin b) ≤ Real.sin u := by
  by_cases hmid : u ≤ Real.pi / 2
  · have h1 : Real.sin a ≤ Real.sin u :=
      Real.strictMonoOn_sin.monotoneOn
        (Set.mem_Icc.mpr ⟨by linarith [Real.pi_pos], by linarith⟩)
        (Set.mem_Icc.mpr ⟨by linarith [Real.pi_pos], hmid⟩) hlo
    exact le_trans (min_le_left _ _) h1
  · push Not at hmid
    have h1 : Real.sin b ≤ Real.sin u := by
      rw [← Real.sin_pi_sub b, ← Real.sin_pi_sub u]
      exact Real.strictMonoOn_sin.monotoneOn
        (Set.mem_Icc.mpr ⟨by linarith [Real.pi_pos], by linarith⟩)
        (Set.mem_Icc.mpr ⟨by linarith [Real.pi_pos], by linarith⟩) (by linarith)
    exact le_trans (min_le_right _ _) h1

private lemma upper_tube_invariant (δφ α_fn η : ℝ → ℝ) {α_min ε θ₁ T : ℝ}
    (hα : 0 < α_min) (hε_nn : 0 ≤ ε) (hε_lt : ε < α_min) (hT : 0 ≤ T)
    (hθ1_lo : Real.arcsin (ε / α_min) < θ₁) (hθ1_hi : θ₁ < Real.pi - Real.arcsin (ε / α_min))
    (hα_ge : ∀ s ∈ Set.Icc 0 T, α_min ≤ α_fn s)
    (hode : ∀ s ∈ Set.Icc 0 T, HasDerivAt δφ (-(α_fn s) * Real.sin (δφ s) + η s) s)
    (hη : ∀ s ∈ Set.Icc 0 T, |η s| ≤ ε) (h0 : δφ 0 ≤ θ₁) :
    δφ T ≤ θ₁ := by
  set θ_ε := Real.arcsin (ε / α_min) with hθε_def
  have hθ0 : 0 ≤ θ_ε := Real.arcsin_nonneg.mpr (div_nonneg hε_nn (le_of_lt hα))
  have hθlt : θ_ε < Real.pi / 2 := by
    rw [hθε_def, Real.arcsin_lt_pi_div_two]
    exact (div_lt_one hα).mpr hε_lt
  have hsin_θε : Real.sin θ_ε = ε / α_min :=
    Real.sin_arcsin (by linarith [div_nonneg hε_nn (le_of_lt hα)])
      (le_of_lt ((div_lt_one hα).mpr hε_lt))
  by_contra hbad
  push Not at hbad
  let S : Set ℝ := {s ∈ Set.Icc 0 T | δφ s ≤ θ₁}
  have hS_ne : S.Nonempty := ⟨0, ⟨Set.left_mem_Icc.mpr hT, h0⟩⟩
  have hS_bdd : BddAbove S := ⟨T, fun s hs => hs.1.2⟩
  let s₁ := sSup S
  have hs₁_0 : 0 ≤ s₁ := le_csSup hS_bdd ⟨Set.left_mem_Icc.mpr hT, h0⟩
  have hs₁_T : s₁ ≤ T := csSup_le hS_ne fun s hs => hs.1.2
  have hs₁_mem : s₁ ∈ Set.Icc 0 T := ⟨hs₁_0, hs₁_T⟩
  have hcont : ContinuousOn δφ (Set.Icc 0 T) := fun s hs => (hode s hs).continuousAt.continuousWithinAt
  have hS_closed : IsClosed S := by
    have hcl : IsClosed {s ∈ Set.Icc 0 T | δφ s ∈ Set.Iic θ₁} :=
      hcont.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Iic
    exact hcl
  have hs₁_in : s₁ ∈ S := hS_closed.csSup_mem hS_ne hS_bdd
  have hs₁_lt_T : s₁ < T := by
    rcases hs₁_T.lt_or_eq with h | h
    · exact h
    · exfalso; rw [h] at hs₁_in; linarith [hs₁_in.2]
  have hs₁_eq : δφ s₁ = θ₁ := by
    rcases hs₁_in.2.lt_or_eq with hlt | heq
    · exfalso
      have hopen : ∀ᶠ s in nhds s₁, δφ s < θ₁ :=
        (hode s₁ hs₁_mem).continuousAt.eventually (gt_mem_nhds hlt)
      rw [Metric.eventually_nhds_iff] at hopen
      obtain ⟨r, hr_pos, hr⟩ := hopen
      let s_try := min T (s₁ + r / 2)
      have hs_try_gt : s₁ < s_try := lt_min hs₁_lt_T (by linarith)
      have hs_try_dist : dist s_try s₁ < r := by
        rw [Real.dist_eq, abs_of_pos (sub_pos.mpr hs_try_gt)]
        have : s_try ≤ s₁ + r / 2 := min_le_right _ _
        linarith
      have hs_try_in : s_try ∈ S :=
        ⟨⟨le_trans hs₁_0 (le_of_lt hs_try_gt), min_le_left _ _⟩, le_of_lt (hr hs_try_dist)⟩
      have hle := le_csSup hS_bdd hs_try_in
      linarith
    · exact heq
  have hlt_top : ∀ᶠ s in nhds s₁, δφ s < Real.pi - θ_ε :=
    (hode s₁ hs₁_mem).continuousAt.eventually (gt_mem_nhds (by rw [hs₁_eq]; exact hθ1_hi))
  rw [Metric.eventually_nhds_iff] at hlt_top
  obtain ⟨r, hr_pos, hr⟩ := hlt_top
  let s₂ := min T (s₁ + r / 2)
  have hs₁_lt_s₂ : s₁ < s₂ := lt_min hs₁_lt_T (by linarith)
  have hs₂_le_T : s₂ ≤ T := min_le_left _ _
  have hgt_θ₁ : ∀ s ∈ Set.Ioc s₁ s₂, θ₁ < δφ s := by
    intro s hs
    by_contra hle
    push Not at hle
    have hs_in : s ∈ S := ⟨⟨le_trans hs₁_0 (le_of_lt hs.1), le_trans hs.2 hs₂_le_T⟩, hle⟩
    have := le_csSup hS_bdd hs_in
    linarith [hs.1]
  have hderiv_neg : ∀ s ∈ Set.Icc s₁ s₂, -(α_fn s) * Real.sin (δφ s) + η s ≤ 0 := by
    intro s hs
    have hs_T : s ∈ Set.Icc 0 T := ⟨le_trans hs₁_0 hs.1, le_trans hs.2 hs₂_le_T⟩
    have hdist : dist s s₁ < r := by
      rw [Real.dist_eq, abs_of_nonneg (sub_nonneg.mpr hs.1)]
      have : s₂ ≤ s₁ + r / 2 := min_le_right _ _
      linarith [hs.2]
    have hhi_s : δφ s < Real.pi - θ_ε := hr hdist
    have hlo_s : θ_ε < δφ s := by
      rcases hs.1.lt_or_eq with hgt | heq
      · exact lt_trans hθ1_lo (hgt_θ₁ s ⟨hgt, hs.2⟩)
      · rw [← heq, hs₁_eq]; exact hθ1_lo
    have hsin_gt : Real.sin θ_ε < Real.sin (δφ s) :=
      sin_gt_sin_arcsin_on_band hθ0 hθlt hlo_s hhi_s
    have hsin_pos : 0 < Real.sin (δφ s) :=
      Real.sin_pos_of_pos_of_lt_pi (lt_of_le_of_lt hθ0 hlo_s) (by linarith)
    rw [hsin_θε, div_lt_iff₀ hα] at hsin_gt
    have hα_mul : α_min * Real.sin (δφ s) ≤ α_fn s * Real.sin (δφ s) :=
      mul_le_mul_of_nonneg_right (hα_ge s hs_T) (le_of_lt hsin_pos)
    have hηs : η s ≤ ε := (abs_le.mp (hη s hs_T)).2
    linarith
  have hanti : AntitoneOn δφ (Set.Icc s₁ s₂) := by
    refine antitoneOn_of_deriv_nonpos (convex_Icc s₁ s₂) ?_ ?_ ?_
    · exact fun s hs => (hode s ⟨le_trans hs₁_0 hs.1, le_trans hs.2 hs₂_le_T⟩).continuousAt.continuousWithinAt
    · exact fun s hs => (hode s ⟨le_trans hs₁_0 (interior_subset hs).1, le_trans (interior_subset hs).2 hs₂_le_T⟩).differentiableAt.differentiableWithinAt
    · intro s hs
      rw [(hode s ⟨le_trans hs₁_0 (interior_subset hs).1, le_trans (interior_subset hs).2 hs₂_le_T⟩).deriv]
      exact hderiv_neg s (interior_subset hs)
  have hs₂_le : δφ s₂ ≤ δφ s₁ := hanti (Set.left_mem_Icc.mpr (le_of_lt hs₁_lt_s₂))
    (Set.right_mem_Icc.mpr (le_of_lt hs₁_lt_s₂)) (le_of_lt hs₁_lt_s₂)
  have hs₂_gt := hgt_θ₁ s₂ ⟨hs₁_lt_s₂, le_rfl⟩
  linarith

/-- **THEOREM 5 (BOUNDED ODOMETRY NOISE ISS CAPTURE TUBE & FINITE-TIME ENTRY).**
Under the noisy phase-error ODE `φ̇(s) = −α_fn(s) sin(φ(s) − φ*) + η(s)` with time-varying gain
`α_fn(s) ≥ α_min > 0` (covering Theorem 3's `γ / r(s)` from `Spine.phaseDrift`), `0 ≤ ε < α_min`,
and bounded odometry/gyro noise `|η(s)| ≤ ε`, let `θ_ε = arcsin(ε / α_min)`:
1. `0 ≤ θ_ε < π / 2`, `0 < ε → 0 < θ_ε`, and `sin θ_ε = ε / α_min`;
2. Strict Spine Lyapunov dissipation outside the capture tube: whenever `α_min ≤ α_fn t`,
   `|η t| ≤ ε`, and `θ_ε < |φ(t) − φ*| < π − θ_ε`, `d/dt phaseLockLyapunov (φ t) φ* < 0` strictly;
3. Forward invariance of EVERY sublevel tube `|φ(t) − φ*| ≤ θ₁` (`θ_ε < θ₁ < π − θ_ε`) AND of
   the tight capture tube `|φ(t) − φ*| ≤ θ_ε`;
4. Genuine finite-time capture from outside the tube: for any `θ_ε < θ₂ ≤ θ₁ < π − θ_ε`,
   `δ_rate := α_min * min(sin θ₂, sin θ₁) − ε > 0`, and any `T > (θ₁ − θ₂) / δ_rate`, starting
   anywhere in `|φ(0) − φ*| ≤ θ₁` guarantees `|φ(T) − φ*| ≤ θ₂`. -/
theorem bounded_odometry_noise_iss_capture_tube (φ α_fn η : ℝ → ℝ) (φ_star α_min ε : ℝ)
    (hα : 0 < α_min) (hε_nn : 0 ≤ ε) (hε_lt : ε < α_min) :
    let θ_ε := Real.arcsin (ε / α_min)
    (0 ≤ θ_ε ∧ θ_ε < Real.pi / 2 ∧ (0 < ε → 0 < θ_ε) ∧ Real.sin θ_ε = ε / α_min) ∧
    (∀ t : ℝ,
      α_min ≤ α_fn t →
      HasDerivAt φ (-(α_fn t) * Real.sin (φ t - φ_star) + η t) t →
      |η t| ≤ ε → θ_ε < |φ t - φ_star| → |φ t - φ_star| < Real.pi - θ_ε →
      HasDerivAt (fun τ => phaseLockLyapunov (φ τ) φ_star)
        (Real.sin (φ t - φ_star) * (-(α_fn t) * Real.sin (φ t - φ_star) + η t)) t ∧
      Real.sin (φ t - φ_star) * (-(α_fn t) * Real.sin (φ t - φ_star) + η t) < 0) ∧
    (∀ T : ℝ, 0 ≤ T →
      (∀ s ∈ Set.Icc 0 T, α_min ≤ α_fn s) →
      (∀ s ∈ Set.Icc 0 T, HasDerivAt φ (-(α_fn s) * Real.sin (φ s - φ_star) + η s) s) →
      (∀ s ∈ Set.Icc 0 T, |η s| ≤ ε) →
      (∀ θ₁ : ℝ, θ_ε < θ₁ → θ₁ < Real.pi - θ_ε → |φ 0 - φ_star| ≤ θ₁ → |φ T - φ_star| ≤ θ₁) ∧
      (|φ 0 - φ_star| ≤ θ_ε → |φ T - φ_star| ≤ θ_ε) ∧
      (∀ θ₁ θ₂ : ℝ, θ_ε < θ₂ → θ₂ ≤ θ₁ → θ₁ < Real.pi - θ_ε →
        let δ_rate := α_min * min (Real.sin θ₂) (Real.sin θ₁) - ε
        0 < δ_rate ∧
        (θ₁ - θ₂ < δ_rate * T → |φ 0 - φ_star| ≤ θ₁ → |φ T - φ_star| ≤ θ₂))) := by
  dsimp only
  set θ_ε := Real.arcsin (ε / α_min) with hθε_def
  have hθ0 : 0 ≤ θ_ε := Real.arcsin_nonneg.mpr (div_nonneg hε_nn (le_of_lt hα))
  have hθlt : θ_ε < Real.pi / 2 := by
    rw [hθε_def, Real.arcsin_lt_pi_div_two]
    exact (div_lt_one hα).mpr hε_lt
  have hθpos : 0 < ε → 0 < θ_ε := fun hεp => by
    rw [hθε_def, Real.arcsin_pos]
    exact div_pos hεp hα
  have hsin_θε : Real.sin θ_ε = ε / α_min :=
    Real.sin_arcsin (by linarith [div_nonneg hε_nn (le_of_lt hα)])
      (le_of_lt ((div_lt_one hα).mpr hε_lt))
  refine ⟨⟨hθ0, hθlt, hθpos, hsin_θε⟩, fun t hαt hode hηt hlo hhi => ?_, fun T hT hα_ge hode hη => ?_⟩
  · have hV_eq : (fun τ => phaseLockLyapunov (φ τ) φ_star) = fun τ => 1 - Real.cos (φ τ - φ_star) :=
      funext fun τ => phaseLockLyapunov_eq (φ τ) φ_star
    have hV_d : HasDerivAt (fun τ => phaseLockLyapunov (φ τ) φ_star)
        (Real.sin (φ t - φ_star) * (-(α_fn t) * Real.sin (φ t - φ_star) + η t)) t := by
      rw [hV_eq]
      have hsub : HasDerivAt (fun τ => φ τ - φ_star) (-(α_fn t) * Real.sin (φ t - φ_star) + η t) t :=
        hode.sub_const φ_star
      have hcos_d := (hsub.cos).const_sub 1
      convert hcos_d using 1
      ring
    have hsin_abs : |Real.sin (φ t - φ_star)| = Real.sin |φ t - φ_star| := by
      have hu_pos : 0 < |φ t - φ_star| := lt_of_le_of_lt hθ0 hlo
      have hu_lt_pi : |φ t - φ_star| < Real.pi := by linarith
      have hsin_pos : 0 < Real.sin |φ t - φ_star| := Real.sin_pos_of_pos_of_lt_pi hu_pos hu_lt_pi
      rcases le_or_gt 0 (φ t - φ_star) with hnn | hneg
      · rw [abs_of_nonneg hnn] at hsin_pos ⊢
        exact abs_of_pos hsin_pos
      · rw [abs_of_neg hneg] at hsin_pos ⊢
        rw [Real.sin_neg] at hsin_pos
        rw [abs_of_neg (by linarith : Real.sin (φ t - φ_star) < 0)]
        rw [Real.sin_neg]
    have hsin_gt : ε / α_min < |Real.sin (φ t - φ_star)| := by
      rw [hsin_abs, ← hsin_θε]
      exact sin_gt_sin_arcsin_on_band hθ0 hθlt hlo hhi
    have hαsin_gt : ε < α_min * |Real.sin (φ t - φ_star)| := by
      have h := (div_lt_iff₀ hα).mp hsin_gt
      linarith
    have habs_sin_pos : 0 < |Real.sin (φ t - φ_star)| := by
      have : 0 ≤ ε / α_min := div_nonneg hε_nn (le_of_lt hα)
      linarith
    have hαt_sin_gt : ε < α_fn t * |Real.sin (φ t - φ_star)| := by
      have hle := mul_le_mul_of_nonneg_right hαt (le_of_lt habs_sin_pos)
      linarith
    have hη_bound : Real.sin (φ t - φ_star) * η t ≤ |Real.sin (φ t - φ_star)| * ε := by
      calc Real.sin (φ t - φ_star) * η t
          ≤ |Real.sin (φ t - φ_star) * η t| := le_abs_self _
        _ = |Real.sin (φ t - φ_star)| * |η t| := abs_mul _ _
        _ ≤ |Real.sin (φ t - φ_star)| * ε :=
            mul_le_mul_of_nonneg_left hηt (abs_nonneg _)
    have hsq_eq : (Real.sin (φ t - φ_star)) ^ 2 = |Real.sin (φ t - φ_star)| ^ 2 :=
      (sq_abs _).symm
    have hdV_neg : Real.sin (φ t - φ_star) * (-(α_fn t) * Real.sin (φ t - φ_star) + η t) < 0 := by
      have h1 : Real.sin (φ t - φ_star) * (-(α_fn t) * Real.sin (φ t - φ_star) + η t)
          = -(α_fn t) * |Real.sin (φ t - φ_star)| ^ 2 + Real.sin (φ t - φ_star) * η t := by
        rw [← hsq_eq]; ring
      rw [h1]
      have h2 : |Real.sin (φ t - φ_star)| * (α_fn t * |Real.sin (φ t - φ_star)| - ε) > 0 :=
        mul_pos habs_sin_pos (by linarith)
      nlinarith
    exact ⟨hV_d, hdV_neg⟩
  · -- Sublevel invariance on any subinterval [t₀, t₁] ⊆ [0, T]
    have hsub_inv : ∀ (t₀ t₁ θ₁ : ℝ), 0 ≤ t₀ → t₀ ≤ t₁ → t₁ ≤ T →
        θ_ε < θ₁ → θ₁ < Real.pi - θ_ε → |φ t₀ - φ_star| ≤ θ₁ → |φ t₁ - φ_star| ≤ θ₁ := by
      intro t₀ t₁ θ₁ ht₀ ht₀₁ ht₁ h1lo h1hi hinit
      let L := t₁ - t₀
      have hL : 0 ≤ L := sub_nonneg.mpr ht₀₁
      let δ_sh : ℝ → ℝ := fun τ => φ (t₀ + τ) - φ_star
      let α_sh : ℝ → ℝ := fun τ => α_fn (t₀ + τ)
      let η_sh : ℝ → ℝ := fun τ => η (t₀ + τ)
      have hmem : ∀ s ∈ Set.Icc 0 L, t₀ + s ∈ Set.Icc 0 T := fun s hs =>
        ⟨by linarith [hs.1], by linarith [hs.2]⟩
      have hode_sh : ∀ s ∈ Set.Icc 0 L,
          HasDerivAt δ_sh (-(α_sh s) * Real.sin (δ_sh s) + η_sh s) s := by
        intro s hs
        have hlin : HasDerivAt (fun τ => t₀ + τ) 1 s := by
          simpa using (hasDerivAt_id s).const_add t₀
        have hcomp := (hode (t₀ + s) (hmem s hs)).comp s hlin
        have hsub := hcomp.sub_const φ_star
        simpa [δ_sh, α_sh, η_sh] using hsub
      have hneg_sh : ∀ s ∈ Set.Icc 0 L,
          HasDerivAt (fun τ => -(δ_sh τ)) (-(α_sh s) * Real.sin (-(δ_sh s)) + (-(η_sh s))) s := by
        intro s hs
        have h := (hode_sh s hs).neg
        convert h using 1
        rw [Real.sin_neg]
        ring
      have hpair := abs_le.mp hinit
      have hpos_le : δ_sh L ≤ θ₁ :=
        upper_tube_invariant δ_sh α_sh η_sh hα hε_nn hε_lt hL h1lo h1hi
          (fun s hs => hα_ge (t₀ + s) (hmem s hs)) hode_sh
          (fun s hs => hη (t₀ + s) (hmem s hs)) (by simpa [δ_sh] using hpair.2)
      have hneg_le : -(δ_sh L) ≤ θ₁ :=
        upper_tube_invariant (fun τ => -(δ_sh τ)) α_sh (fun τ => -(η_sh τ)) hα hε_nn hε_lt hL h1lo h1hi
          (fun s hs => hα_ge (t₀ + s) (hmem s hs)) hneg_sh
          (fun s hs => by rw [abs_neg]; exact hη (t₀ + s) (hmem s hs))
          (by simpa [δ_sh] using (by linarith [hpair.1] : -(φ t₀ - φ_star) ≤ θ₁))
      have hEq : δ_sh L = φ t₁ - φ_star := by simp [δ_sh, L]
      rw [hEq] at hpos_le hneg_le
      exact abs_le.mpr ⟨by linarith, hpos_le⟩
    have hsublevel : ∀ θ₁ : ℝ, θ_ε < θ₁ → θ₁ < Real.pi - θ_ε →
        |φ 0 - φ_star| ≤ θ₁ → |φ T - φ_star| ≤ θ₁ :=
      fun θ₁ h1lo h1hi h0 => hsub_inv 0 T θ₁ le_rfl hT le_rfl h1lo h1hi h0
    have htight : |φ 0 - φ_star| ≤ θ_ε → |φ T - φ_star| ≤ θ_ε := by
      intro h0
      by_contra hgt
      push Not at hgt
      let θ₁ := min ((θ_ε + |φ T - φ_star|) / 2) ((θ_ε + (Real.pi - θ_ε)) / 2)
      have h1lo : θ_ε < θ₁ := lt_min (by linarith) (by linarith)
      have h1hi : θ₁ < Real.pi - θ_ε := lt_of_le_of_lt (min_le_right _ _) (by linarith)
      have hle := hsublevel θ₁ h1lo h1hi (le_trans h0 (le_of_lt h1lo))
      have hlt_abs : θ₁ < |φ T - φ_star| := lt_of_le_of_lt (min_le_left _ _) (by linarith)
      linarith
    refine ⟨hsublevel, htight, fun θ₁ θ₂ h2lo h21 h1hi => ?_⟩
    set δ_rate := α_min * min (Real.sin θ₂) (Real.sin θ₁) - ε with hδr_def
    have hsin2_gt : Real.sin θ_ε < Real.sin θ₂ :=
      sin_gt_sin_arcsin_on_band hθ0 hθlt h2lo (lt_of_le_of_lt h21 h1hi)
    have hsin1_gt : Real.sin θ_ε < Real.sin θ₁ :=
      sin_gt_sin_arcsin_on_band hθ0 hθlt (lt_of_lt_of_le h2lo h21) h1hi
    have hmin_gt : ε / α_min < min (Real.sin θ₂) (Real.sin θ₁) := by
      rw [← hsin_θε]
      exact lt_min hsin2_gt hsin1_gt
    have hδr_pos : 0 < δ_rate := by
      have h := (div_lt_iff₀ hα).mp hmin_gt
      rw [hδr_def]
      linarith
    refine ⟨hδr_pos, fun htime h0 => ?_⟩
    by_contra hnot_cap
    push Not at hnot_cap
    have hstay_out : ∀ s ∈ Set.Icc 0 T, θ₂ < |φ s - φ_star| := by
      intro s hs
      by_contra hle
      push Not at hle
      have hcap := hsub_inv s T θ₂ hs.1 hs.2 le_rfl h2lo (lt_of_le_of_lt h21 h1hi) hle
      linarith
    have hstay_in : ∀ s ∈ Set.Icc 0 T, |φ s - φ_star| ≤ θ₁ := fun s hs =>
      hsub_inv 0 s θ₁ le_rfl hs.1 hs.2 (lt_of_lt_of_le h2lo h21) h1hi h0
    have hδode : ∀ s ∈ Set.Icc 0 T,
        HasDerivAt (fun τ => φ τ - φ_star) (-(α_fn s) * Real.sin (φ s - φ_star) + η s) s :=
      fun s hs => (hode s hs).sub_const φ_star
    have hδcont : ContinuousOn (fun τ => φ τ - φ_star) (Set.Icc 0 T) :=
      fun s hs => (hδode s hs).continuousAt.continuousWithinAt
    have hθ₂_pos : 0 < θ₂ := lt_of_le_of_lt hθ0 h2lo
    have hzero_avoid : ∀ s ∈ Set.Icc 0 T, φ s - φ_star ≠ 0 := by
      intro s hs h0s
      have hlt := hstay_out s hs
      rw [h0s, abs_zero] at hlt
      linarith
    rcases lt_or_gt_of_ne (hzero_avoid 0 (Set.left_mem_Icc.mpr hT)) with hneg0 | hpos0
    · -- Always negative: -θ₁ ≤ δφ(s) < -θ₂ on [0, T]
      have hall_neg : ∀ s ∈ Set.Icc 0 T, φ s - φ_star < 0 := by
        intro s hs
        by_contra hge
        push Not at hge
        have hmem0 : (0 : ℝ) ∈ Set.Icc (φ 0 - φ_star) (φ s - φ_star) := ⟨le_of_lt hneg0, hge⟩
        have hsub : Set.Icc 0 s ⊆ Set.Icc 0 T := fun x hx => ⟨hx.1, le_trans hx.2 hs.2⟩
        obtain ⟨c, hc, hc0⟩ := intermediate_value_Icc hs.1 (hδcont.mono hsub) hmem0
        exact hzero_avoid c (hsub hc) hc0
      let H : ℝ → ℝ := fun τ => -(φ τ - φ_star) + δ_rate * τ
      have hH_d : ∀ s ∈ Set.Icc 0 T,
          HasDerivAt H (α_fn s * Real.sin (φ s - φ_star) - η s + δ_rate) s := by
        intro s hs
        have h1 := (hδode s hs).neg
        have h2 : HasDerivAt (fun τ => δ_rate * τ) δ_rate s := by
          simpa using (hasDerivAt_id s).const_mul δ_rate
        convert h1.add h2 using 1
        ring
      have hH_anti : AntitoneOn H (Set.Icc 0 T) := by
        refine antitoneOn_of_deriv_nonpos (convex_Icc 0 T) ?_ ?_ ?_
        · exact fun s hs => (hH_d s hs).continuousAt.continuousWithinAt
        · exact fun s hs => (hH_d s (interior_subset hs)).differentiableAt.differentiableWithinAt
        · intro s hs
          have hsT := interior_subset hs
          rw [(hH_d s hsT).deriv]
          set u := -(φ s - φ_star)
          have hu_eq : φ s - φ_star = -u := by simp [u]
          have hu_lo : θ₂ ≤ u := by
            have := hstay_out s hsT
            rw [abs_of_neg (hall_neg s hsT)] at this
            linarith
          have hu_hi : u ≤ θ₁ := by
            have := hstay_in s hsT
            rw [abs_of_neg (hall_neg s hsT)] at this
            exact this
          have hsin_ge : min (Real.sin θ₂) (Real.sin θ₁) ≤ Real.sin u :=
            min_sin_le_sin_on_Icc (le_of_lt hθ₂_pos) (by linarith) hu_lo hu_hi
          have hsin_pos : 0 < Real.sin u :=
            Real.sin_pos_of_pos_of_lt_pi (lt_of_lt_of_le hθ₂_pos hu_lo) (by linarith)
          have hα_mul : α_min * min (Real.sin θ₂) (Real.sin θ₁) ≤ α_fn s * Real.sin u := by
            calc α_min * min (Real.sin θ₂) (Real.sin θ₁)
                ≤ α_min * Real.sin u := mul_le_mul_of_nonneg_left hsin_ge (le_of_lt hα)
              _ ≤ α_fn s * Real.sin u := mul_le_mul_of_nonneg_right (hα_ge s hsT) (le_of_lt hsin_pos)
          have hsin_neg : Real.sin (φ s - φ_star) = -Real.sin u := by rw [hu_eq, Real.sin_neg]
          have hη_ge : -ε ≤ η s := (abs_le.mp (hη s hsT)).1
          rw [hsin_neg, hδr_def]
          linarith
      have hHT_le := hH_anti (Set.left_mem_Icc.mpr hT) (Set.right_mem_Icc.mpr hT) hT
      simp only [H, mul_zero, add_zero] at hHT_le
      have h0_le : -(φ 0 - φ_star) ≤ θ₁ := by
        have := h0; rw [abs_of_neg hneg0] at this; exact this
      have hT_gt : θ₂ < -(φ T - φ_star) := by
        have := hnot_cap; rw [abs_of_neg (hall_neg T (Set.right_mem_Icc.mpr hT))] at this; exact this
      linarith
    · -- Always positive: θ₂ < δφ(s) ≤ θ₁ on [0, T]
      have hall_pos : ∀ s ∈ Set.Icc 0 T, 0 < φ s - φ_star := by
        intro s hs
        by_contra hle
        push Not at hle
        have hmem0 : (0 : ℝ) ∈ Set.Icc (φ s - φ_star) (φ 0 - φ_star) := ⟨hle, le_of_lt hpos0⟩
        have hsub : Set.Icc 0 s ⊆ Set.Icc 0 T := fun x hx => ⟨hx.1, le_trans hx.2 hs.2⟩
        obtain ⟨c, hc, hc0⟩ := intermediate_value_Icc' hs.1 (hδcont.mono hsub) hmem0
        exact hzero_avoid c (hsub hc) hc0
      let H : ℝ → ℝ := fun τ => (φ τ - φ_star) + δ_rate * τ
      have hH_d : ∀ s ∈ Set.Icc 0 T,
          HasDerivAt H (-(α_fn s) * Real.sin (φ s - φ_star) + η s + δ_rate) s := by
        intro s hs
        have h2 : HasDerivAt (fun τ => δ_rate * τ) δ_rate s := by
          simpa using (hasDerivAt_id s).const_mul δ_rate
        exact (hδode s hs).add h2
      have hH_anti : AntitoneOn H (Set.Icc 0 T) := by
        refine antitoneOn_of_deriv_nonpos (convex_Icc 0 T) ?_ ?_ ?_
        · exact fun s hs => (hH_d s hs).continuousAt.continuousWithinAt
        · exact fun s hs => (hH_d s (interior_subset hs)).differentiableAt.differentiableWithinAt
        · intro s hs
          have hsT := interior_subset hs
          rw [(hH_d s hsT).deriv]
          have hu_lo : θ₂ ≤ φ s - φ_star := by
            have := hstay_out s hsT
            rw [abs_of_pos (hall_pos s hsT)] at this
            linarith
          have hu_hi : φ s - φ_star ≤ θ₁ := by
            have := hstay_in s hsT
            rw [abs_of_pos (hall_pos s hsT)] at this
            exact this
          have hsin_ge : min (Real.sin θ₂) (Real.sin θ₁) ≤ Real.sin (φ s - φ_star) :=
            min_sin_le_sin_on_Icc (le_of_lt hθ₂_pos) (by linarith) hu_lo hu_hi
          have hsin_pos : 0 < Real.sin (φ s - φ_star) :=
            Real.sin_pos_of_pos_of_lt_pi (lt_of_lt_of_le hθ₂_pos hu_lo) (by linarith)
          have hα_mul : α_min * min (Real.sin θ₂) (Real.sin θ₁) ≤ α_fn s * Real.sin (φ s - φ_star) := by
            calc α_min * min (Real.sin θ₂) (Real.sin θ₁)
                ≤ α_min * Real.sin (φ s - φ_star) := mul_le_mul_of_nonneg_left hsin_ge (le_of_lt hα)
              _ ≤ α_fn s * Real.sin (φ s - φ_star) := mul_le_mul_of_nonneg_right (hα_ge s hsT) (le_of_lt hsin_pos)
          have hη_le : η s ≤ ε := (abs_le.mp (hη s hsT)).2
          rw [hδr_def]
          linarith
      have hHT_le := hH_anti (Set.left_mem_Icc.mpr hT) (Set.right_mem_Icc.mpr hT) hT
      simp only [H, mul_zero, add_zero] at hHT_le
      have h0_le : φ 0 - φ_star ≤ θ₁ := by
        have := h0; rw [abs_of_pos hpos0] at this; exact this
      have hT_gt : θ₂ < φ T - φ_star := by
        have := hnot_cap; rw [abs_of_pos (hall_pos T (Set.right_mem_Icc.mpr hT))] at this; exact this
      linarith

/-! ## Theorem 6: General Non-Unit Discrete Euler + Radial Projection Phase-Lock Contraction -/

/-- **THEOREM 6 (DISCRETE EULER PHASE-LOCK CONTRACTION — GENERAL RADIUS `r > 0`, LIVE LANDAU TERM).**
Starting from ANY non-zero oscillator `z_t = r * unitPhasor φ_t` (`r > 0`) and landmark anchor
`z* = unitPhasor φ*`, with `dt > 0`, `γ > 0`, live Landau step-stability `1 + dt * (1 − r²) > 0`
(covering `d420`'s clip-at-`1.5` regime for every `dt < 0.8`), and ANY non-collinear phase
`sin(φ_t − φ*) ≠ 0` (no `|δφ| < π / 2` restriction):
the explicit Euler step `z_next = z_t + dt * landmarkSLDrift γ z* z_t` (with live
`SpineStuartLandau.landauGain 1 (-1) 0 (r²) = 1 − r²`) is nonzero, and its radial projection
`z_norm = z_next / ‖z_next‖` strictly increases phase alignment:
`cos(φ_t − φ*) < Re(conj z* · z_norm)` and `1 − Re(conj z* · z_norm) < phaseLockLyapunov φ_t φ*`. -/
theorem discrete_euler_phase_lock_contraction (r φ_t φ_star dt γ : ℝ)
    (hr : 0 < r) (hdt : 0 < dt) (hγ : 0 < γ) (hstab : 0 < 1 + dt * (1 - r ^ 2))
    (hsin : Real.sin (φ_t - φ_star) ≠ 0) :
    let z_t := (r : ℂ) * unitPhasor φ_t
    let z_star := unitPhasor φ_star
    let z_next := z_t + (dt : ℂ) * landmarkSLDrift γ z_star z_t
    0 < ‖z_next‖ ∧
    ‖z_next / (‖z_next‖ : ℂ)‖ = 1 ∧
    Real.cos (φ_t - φ_star) < ((starRingEnd ℂ) z_star * (z_next / (‖z_next‖ : ℂ))).re ∧
    1 - ((starRingEnd ℂ) z_star * (z_next / (‖z_next‖ : ℂ))).re < phaseLockLyapunov φ_t φ_star := by
  dsimp only
  set z_t := (r : ℂ) * unitPhasor φ_t
  set z_star := unitPhasor φ_star
  set A := (1 + dt * (1 - r ^ 2)) * r
  set μ := dt * γ
  have hA : 0 < A := mul_pos hstab hr
  have hμ : 0 < μ := mul_pos hdt hγ
  have hnorm_zt : ‖z_t‖ = r := by
    simp only [z_t, norm_mul, Complex.norm_real, Real.norm_of_nonneg hr.le, norm_unitPhasor, mul_one]
  have hz_next_eq : z_t + (dt : ℂ) * landmarkSLDrift γ z_star z_t
      = (A : ℂ) * unitPhasor φ_t + (μ : ℂ) * z_star := by
    rw [landmarkSLDrift_eq, hnorm_zt]
    simp only [Complex.real_smul]
    push_cast [A, μ, z_t]
    ring
  set z_next := z_t + (dt : ℂ) * landmarkSLDrift γ z_star z_t
  set w : ℂ := (starRingEnd ℂ) z_star * z_next
  have hw_eq : w = ⟨A * Real.cos (φ_t - φ_star) + μ, A * Real.sin (φ_t - φ_star)⟩ := by
    have hprod : (starRingEnd ℂ) z_star * unitPhasor φ_t
        = ⟨Real.cos (φ_t - φ_star), Real.sin (φ_t - φ_star)⟩ := by
      apply Complex.ext
      · simp only [z_star, unitPhasor, Complex.mul_re, Complex.conj_re, Complex.conj_im, Real.cos_sub]
        ring
      · simp only [z_star, unitPhasor, Complex.mul_im, Complex.conj_re, Complex.conj_im, Real.sin_sub]
        ring
    have hself : (starRingEnd ℂ) z_star * z_star = 1 := by
      apply Complex.ext
      · simp only [z_star, unitPhasor, Complex.mul_re, Complex.conj_re, Complex.conj_im, Complex.one_re]
        linarith [Real.cos_sq_add_sin_sq φ_star]
      · simp only [z_star, unitPhasor, Complex.mul_im, Complex.conj_re, Complex.conj_im, Complex.one_im]
        ring
    have hw_split : w = (A : ℂ) * ((starRingEnd ℂ) z_star * unitPhasor φ_t)
        + (μ : ℂ) * ((starRingEnd ℂ) z_star * z_star) := by
      simp only [w, z_next, hz_next_eq]
      ring
    rw [hw_split, hprod, hself, mul_one]
    apply Complex.ext <;> simp
  have hnorm_w : ‖w‖ = ‖z_next‖ := by
    simp only [w, z_star, norm_mul, Complex.norm_conj, norm_unitPhasor, one_mul]
  have hw_im_ne : w.im ≠ 0 := by
    rw [hw_eq]; dsimp only
    exact mul_ne_zero hA.ne' hsin
  have hw_pos : 0 < ‖w‖ := by
    have habs : 0 < |w.im| := abs_pos.mpr hw_im_ne
    have hle : |w.im| ≤ ‖w‖ := Complex.abs_im_le_norm w
    linarith
  have hz_pos : 0 < ‖z_next‖ := by rwa [← hnorm_w]
  have hnorm_unit : ‖z_next / (‖z_next‖ : ℂ)‖ = 1 := by
    rw [norm_div, Complex.norm_real, Real.norm_of_nonneg (norm_nonneg _), div_self hz_pos.ne']
  have hre_norm : ((starRingEnd ℂ) z_star * (z_next / (‖z_next‖ : ℂ))).re = w.re / ‖w‖ := by
    have hmul : (starRingEnd ℂ) z_star * (z_next / (‖z_next‖ : ℂ)) = w * ((‖w‖⁻¹ : ℝ) : ℂ) := by
      rw [hnorm_w]
      simp only [w, div_eq_mul_inv, Complex.ofReal_inv]
      ring
    rw [hmul, mul_comm, Complex.re_ofReal_mul, div_eq_inv_mul]
  have hsq_w : ‖w‖ ^ 2 = (A * Real.cos (φ_t - φ_star) + μ) ^ 2 + (A * Real.sin (φ_t - φ_star)) ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply, hw_eq]
    dsimp only
    ring
  have hsq_id : (w.re) ^ 2 - (Real.cos (φ_t - φ_star) * ‖w‖) ^ 2
      = μ * (Real.sin (φ_t - φ_star)) ^ 2 * (2 * A * Real.cos (φ_t - φ_star) + μ) := by
    rw [mul_pow, hsq_w, hw_eq]
    dsimp only
    have hc := Real.sin_sq_add_cos_sq (φ_t - φ_star)
    nlinarith
  have hstrict : Real.cos (φ_t - φ_star) < w.re / ‖w‖ := by
    rw [lt_div_iff₀ hw_pos]
    rcases le_or_gt w.re 0 with hw_le | hw_gt
    · -- w.re = A cos δφ + μ ≤ 0 ⇒ A cos δφ ≤ -μ < 0 ⇒ cos δφ < 0 and 2 A cos δφ + μ ≤ -μ < 0
      have hw_re_val : w.re = A * Real.cos (φ_t - φ_star) + μ := by rw [hw_eq]
      have hAc_le : A * Real.cos (φ_t - φ_star) ≤ -μ := by linarith
      have hcos_neg : Real.cos (φ_t - φ_star) < 0 := by nlinarith
      have h2Ac_neg : 2 * A * Real.cos (φ_t - φ_star) + μ < 0 := by linarith
      have hgap_neg : (w.re) ^ 2 - (Real.cos (φ_t - φ_star) * ‖w‖) ^ 2 < 0 := by
        rw [hsq_id]
        exact mul_neg_of_pos_of_neg (mul_pos hμ (sq_pos_of_ne_zero hsin)) h2Ac_neg
      have hc_norm_neg : Real.cos (φ_t - φ_star) * ‖w‖ < 0 := mul_neg_of_neg_of_pos hcos_neg hw_pos
      nlinarith
    · rcases le_or_gt (Real.cos (φ_t - φ_star)) 0 with hcos_le | hcos_pos
      · have hprod_le : Real.cos (φ_t - φ_star) * ‖w‖ ≤ 0 :=
          mul_nonpos_of_nonpos_of_nonneg hcos_le hw_pos.le
        linarith
      · have h2Ac_pos : 0 < 2 * A * Real.cos (φ_t - φ_star) + μ := by nlinarith
        have hgap_pos : 0 < (w.re) ^ 2 - (Real.cos (φ_t - φ_star) * ‖w‖) ^ 2 := by
          rw [hsq_id]
          exact mul_pos (mul_pos hμ (sq_pos_of_ne_zero hsin)) h2Ac_pos
        nlinarith [mul_pos hcos_pos hw_pos]
  rw [← hre_norm] at hstrict
  refine ⟨hz_pos, hnorm_unit, hstrict, ?_⟩
  rw [phaseLockLyapunov_eq]
  linarith

/-! ## Theorem 7: Dual-Scale Vernier Precision Sharpening -/

/-- **THEOREM 7 (DUAL-SCALE VERNIER PRECISION SHARPENING).**
For dual-scale entorhinal grid wavevectors `0 < k₀ < k₁`, true position `x`, coarse phase error
`ε₀` (assuming unwrapped coarse phase `|k₀ x + ε₀| < π`), fine phase error `ε₁`, and integer
fine winding branch `m : ℤ`:
let `x₀ = (k₀ x + ε₀) / k₀` (`δx₀ = x₀ − x = ε₀ / k₀`) and `φ₁_meas = k₁ x + ε₁ − 2π m`.
Whenever coarse lock satisfies `|k₀ δx₀| < π / (2 (k₁ / k₀))` and fine phase error satisfies
`|ε₁| < π / 2`:
1. Exact winding-branch pinning: `|(φ₁_meas + 2π m') − k₁ x₀| < π ↔ m' = m`;
2. Pure fine Vernier decoder `x_fine = x₀ + ((φ₁_meas + 2π m) − k₁ x₀) / k₁` satisfies
   `x_fine − x = ε₁ / k₁` and `|x_fine − x| = (k₀ / k₁) * (|ε₁| / k₀)`;
3. `d420`'s weighted least-squares Vernier fusion
   `x_hat = x₀ + (k₁ / (k₀² + k₁²)) * ((φ₁_meas + 2π m) − k₁ x₀)` satisfies
   `x_hat − x = (k₀ ε₀ + k₁ ε₁) / (k₀² + k₁²)`, strictly beats coarse worst-case error
   `|x_hat − x| < ε / k₀` whenever `0 < ε, |ε₀| ≤ ε, |ε₁| ≤ ε`, and strictly beats BOTH
   coarse-only and fine-only in equal-variance MSE: `(k₀² + k₁²)⁻¹ < (k₁²)⁻¹ < (k₀²)⁻¹`. -/
theorem vernier_dual_scale_precision_sharpening {k₀ k₁ x ε₀ ε₁ : ℝ} (hk₀ : 0 < k₀) (hk : k₀ < k₁)
    (m : ℤ)
    (hcoarse : |k₀ * ((k₀ * x + ε₀) / k₀ - x)| < Real.pi / (2 * (k₁ / k₀)))
    (hfine : |ε₁| < Real.pi / 2) :
    let x₀ := (k₀ * x + ε₀) / k₀
    let φ₁_meas := k₁ * x + ε₁ - 2 * Real.pi * (m : ℝ)
    let Δφ_v := (φ₁_meas + 2 * Real.pi * (m : ℝ)) - k₁ * x₀
    let x_fine := x₀ + Δφ_v / k₁
    let x_hat := x₀ + (k₁ / (k₀ ^ 2 + k₁ ^ 2)) * Δφ_v
    (∀ m' : ℤ, |(φ₁_meas + 2 * Real.pi * (m' : ℝ)) - k₁ * x₀| < Real.pi ↔ m' = m) ∧
    (x_fine - x = ε₁ / k₁ ∧ |x_fine - x| = (k₀ / k₁) * (|ε₁| / k₀)) ∧
    (x_hat - x = (k₀ * ε₀ + k₁ * ε₁) / (k₀ ^ 2 + k₁ ^ 2) ∧
      (∀ ε : ℝ, 0 < ε → |ε₀| ≤ ε → |ε₁| ≤ ε → |x_hat - x| < ε / k₀) ∧
      (k₀ ^ 2 + k₁ ^ 2)⁻¹ < (k₁ ^ 2)⁻¹ ∧ (k₁ ^ 2)⁻¹ < (k₀ ^ 2)⁻¹) := by
  dsimp only
  have hk₁ : 0 < k₁ := lt_trans hk₀ hk
  set x₀ := (k₀ * x + ε₀) / k₀
  have hx₀ : x₀ - x = ε₀ / k₀ := by
    dsimp only [x₀]
    field_simp [hk₀.ne']
    ring
  have hε₀_lt : |k₁ * (x₀ - x)| < Real.pi / 2 := by
    have h1 : k₀ * (x₀ - x) = ε₀ := by rw [hx₀]; field_simp [hk₀.ne']
    have h2 : |k₁ * (x₀ - x)| = (k₁ / k₀) * |k₀ * (x₀ - x)| := by
      rw [abs_mul, abs_mul, abs_of_pos hk₁, abs_of_pos hk₀]
      field_simp [hk₀.ne']
    rw [h2]
    have hratio : 0 < k₁ / k₀ := div_pos hk₁ hk₀
    have hbound : (k₁ / k₀) * |k₀ * (x₀ - x)| < (k₁ / k₀) * (Real.pi / (2 * (k₁ / k₀))) :=
      mul_lt_mul_of_pos_left hcoarse hratio
    have hsimp : (k₁ / k₀) * (Real.pi / (2 * (k₁ / k₀))) = Real.pi / 2 := by
      field_simp [hratio.ne']
    linarith
  set φ₁_meas := k₁ * x + ε₁ - 2 * Real.pi * (m : ℝ)
  set Δφ_v := (φ₁_meas + 2 * Real.pi * (m : ℝ)) - k₁ * x₀
  have hΔφ_eq : Δφ_v = ε₁ - k₁ * (x₀ - x) := by
    simp only [Δφ_v, φ₁_meas]
    ring
  have hΔφ_lt : |Δφ_v| < Real.pi := by
    rw [hΔφ_eq]
    calc |ε₁ - k₁ * (x₀ - x)|
        ≤ |ε₁| + |k₁ * (x₀ - x)| := abs_sub _ _
      _ < Real.pi / 2 + Real.pi / 2 := add_lt_add hfine hε₀_lt
      _ = Real.pi := by ring
  have hbranch : ∀ m' : ℤ,
      |(φ₁_meas + 2 * Real.pi * (m' : ℝ)) - k₁ * x₀| < Real.pi ↔ m' = m := by
    intro m'
    constructor
    · intro hlt
      have hdiff_eq : (φ₁_meas + 2 * Real.pi * (m' : ℝ)) - k₁ * x₀ - Δφ_v
          = 2 * Real.pi * ((m' - m : ℤ) : ℝ) := by
        simp only [Δφ_v, φ₁_meas, Int.cast_sub]
        ring
      have h2pi_lt : |2 * Real.pi * ((m' - m : ℤ) : ℝ)| < 2 * Real.pi := by
        rw [← hdiff_eq]
        calc |(φ₁_meas + 2 * Real.pi * (m' : ℝ)) - k₁ * x₀ - Δφ_v|
            ≤ |(φ₁_meas + 2 * Real.pi * (m' : ℝ)) - k₁ * x₀| + |Δφ_v| := abs_sub _ _
          _ < Real.pi + Real.pi := add_lt_add hlt hΔφ_lt
          _ = 2 * Real.pi := by ring
      rw [abs_mul, abs_of_pos (by positivity : 0 < 2 * Real.pi)] at h2pi_lt
      have hcast_lt : |((m' - m : ℤ) : ℝ)| < 1 := by
        have h2p : (0 : ℝ) < 2 * Real.pi := by positivity
        nlinarith
      have hint_lt : |m' - m| < 1 := by exact_mod_cast hcast_lt
      have hzero : m' - m = 0 := abs_lt.mp hint_lt |> fun ⟨h1, h2⟩ => by omega
      omega
    · intro heq
      subst heq
      exact hΔφ_lt
  have hfine_err : x₀ + Δφ_v / k₁ - x = ε₁ / k₁ := by
    rw [hΔφ_eq]
    field_simp [hk₁.ne']
    ring
  have hfine_sharp : |x₀ + Δφ_v / k₁ - x| = (k₀ / k₁) * (|ε₁| / k₀) := by
    rw [hfine_err, abs_div, abs_of_pos hk₁]
    field_simp [hk₀.ne', hk₁.ne']
  have hden_pos : 0 < k₀ ^ 2 + k₁ ^ 2 := by positivity
  have hhat_err : x₀ + (k₁ / (k₀ ^ 2 + k₁ ^ 2)) * Δφ_v - x
      = (k₀ * ε₀ + k₁ * ε₁) / (k₀ ^ 2 + k₁ ^ 2) := by
    rw [hΔφ_eq]
    have h1 : x₀ - x = ε₀ / k₀ := hx₀
    calc x₀ + (k₁ / (k₀ ^ 2 + k₁ ^ 2)) * (ε₁ - k₁ * (x₀ - x)) - x
        = (x₀ - x) + (k₁ / (k₀ ^ 2 + k₁ ^ 2)) * (ε₁ - k₁ * (x₀ - x)) := by ring
      _ = (ε₀ / k₀) + (k₁ / (k₀ ^ 2 + k₁ ^ 2)) * (ε₁ - k₁ * (ε₀ / k₀)) := by rw [h1]
      _ = (k₀ * ε₀ + k₁ * ε₁) / (k₀ ^ 2 + k₁ ^ 2) := by
          field_simp [hk₀.ne', hden_pos.ne']
          ring
  have hmse1 : (k₀ ^ 2 + k₁ ^ 2)⁻¹ < (k₁ ^ 2)⁻¹ :=
    inv_strictAnti₀ (by positivity) (by nlinarith)
  have hmse2 : (k₁ ^ 2)⁻¹ < (k₀ ^ 2)⁻¹ :=
    inv_strictAnti₀ (by positivity) (by nlinarith)
  refine ⟨hbranch, ⟨hfine_err, hfine_sharp⟩, ⟨hhat_err, fun ε hε h0 h1 => ?_, hmse1, hmse2⟩⟩
  rw [hhat_err, abs_div, abs_of_pos hden_pos]
  have hnum : |k₀ * ε₀ + k₁ * ε₁| ≤ (k₀ + k₁) * ε := by
    calc |k₀ * ε₀ + k₁ * ε₁|
        ≤ |k₀ * ε₀| + |k₁ * ε₁| := abs_add_le _ _
      _ = k₀ * |ε₀| + k₁ * |ε₁| := by
          rw [abs_mul, abs_mul, abs_of_pos hk₀, abs_of_pos hk₁]
      _ ≤ k₀ * ε + k₁ * ε := add_le_add
          (mul_le_mul_of_nonneg_left h0 (le_of_lt hk₀))
          (mul_le_mul_of_nonneg_left h1 (le_of_lt hk₁))
      _ = (k₀ + k₁) * ε := by ring
  have hstrict_ratio : (k₀ + k₁) / (k₀ ^ 2 + k₁ ^ 2) < 1 / k₀ := by
    rw [div_lt_div_iff₀ hden_pos hk₀]
    nlinarith
  calc |k₀ * ε₀ + k₁ * ε₁| / (k₀ ^ 2 + k₁ ^ 2)
      ≤ ((k₀ + k₁) * ε) / (k₀ ^ 2 + k₁ ^ 2) :=
        div_le_div_of_nonneg_right hnum (le_of_lt hden_pos)
    _ = ((k₀ + k₁) / (k₀ ^ 2 + k₁ ^ 2)) * ε := by ring
    _ < (1 / k₀) * ε := mul_lt_mul_of_pos_right hstrict_ratio hε
    _ = ε / k₀ := by ring

/-! ## Registered Rung-0 Nodes -/

def node_associative_hermitian_recall_exact_and_crosstalk_bound : NodeMeta :=
  { decl := ``associative_hermitian_recall_exact_and_crosstalk_bound, rung := 0, kind := .proven,
    root := .rooted,
    title := "ASSOCIATIVE HERMITIAN LANDMARK RECALL ON THE SPINE: outer-product C = sum z*_m u_m^dagger embeds as a Hermitian bipartite SpineGauge.cartesianEnergy coupling, gives exact recall C u_k = z*_k for orthonormal signatures, and satisfies crosstalk bound ||C u_k - z*_k|| <= sum_{m!=k} ||<u_m, u_k>||",
    paper := "HermitianLandmarkPhaseLock.lean; SpineGauge.lean; d420_engine.py" }

def node_landmark_sl_flow_is_mother_spine_gradient : NodeMeta :=
  { decl := ``landmark_sl_flow_is_mother_spine_gradient, rung := 0, kind := .proven,
    root := .rooted,
    title := "LANDMARK STUART-LANDAU FLOW IS MOTHER SPINE GRADIENT: z_dot = (1 - |z|^2) z + gamma z* equals -grad_z of the 2-site MotherSpine.complexSLBodyEnergy (= d=1 motherEnergy + Landau) with landmark site clamped at z*",
    paper := "HermitianLandmarkPhaseLock.lean; MotherSpine.lean; SpineStuartLandau.lean" }

def node_polar_kuramoto_phase_error_law : NodeMeta :=
  { decl := ``polar_kuramoto_phase_error_law, rung := 0, kind := .proven, root := .rooted,
    title := "POLAR KURAMOTO PHASE-ERROR LAW: under landmark Stuart-Landau drift at r > 0, r_dot = (1 - r^2) r + gamma cos(delta_phi) and delta_phi_dot = -(gamma / r) sin(delta_phi) = Spine.phaseDrift / r^2",
    paper := "HermitianLandmarkPhaseLock.lean; SpineStuartLandau.lean; Spine.lean" }

def node_phase_lock_lyapunov_exponential_contraction : NodeMeta :=
  { decl := ``phase_lock_lyapunov_exponential_contraction, rung := 0, kind := .proven,
    root := .rooted,
    title := "PHASE-LOCK LYAPUNOV EXPONENTIAL CONTRACTION: shifted 2-site Spine energy V = 1 - cos(delta_phi) under time-varying gain alpha_fn(s) >= alpha_min > 0 (covering Spine.phaseDrift / r^2) satisfies V_dot = -alpha_fn sin^2 <= 0, automatic basin invariance, and V(t) <= V(0) exp(-2 alpha_min c_0 t)",
    paper := "HermitianLandmarkPhaseLock.lean; Spine.lean; d420_engine.py" }

def node_bounded_odometry_noise_iss_capture_tube : NodeMeta :=
  { decl := ``bounded_odometry_noise_iss_capture_tube, rung := 0, kind := .proven,
    root := .rooted,
    title := "BOUNDED ODOMETRY NOISE ISS CAPTURE TUBE & FINITE-TIME ENTRY: under delta_phi_dot = -alpha_fn(s) sin(delta_phi) + eta(s) with alpha_fn >= alpha_min > eps >= |eta|, Spine energy strictly dissipates outside theta_eps = arcsin(eps/alpha_min), every sublevel tube and |delta_phi| <= theta_eps are forward-invariant, and trajectories in |delta_phi(0)| <= theta_1 enter |delta_phi| <= theta_2 in finite time",
    paper := "HermitianLandmarkPhaseLock.lean; Spine.lean; d420_engine.py" }

def node_discrete_euler_phase_lock_contraction : NodeMeta :=
  { decl := ``discrete_euler_phase_lock_contraction, rung := 0, kind := .proven, root := .rooted,
    title := "DISCRETE EULER PHASE-LOCK CONTRACTION (GENERAL r > 0): one normalized Euler step of landmarkSLDrift with live Landau term 1 + dt(1 - r^2) > 0, dt > 0, gamma > 0, and sin(delta_phi) != 0 strictly increases cos(delta_phi) and strictly lowers the 2-site Spine Lyapunov energy",
    paper := "HermitianLandmarkPhaseLock.lean; SpineStuartLandau.lean; d420_engine.py:1452" }

def node_vernier_dual_scale_precision_sharpening : NodeMeta :=
  { decl := ``vernier_dual_scale_precision_sharpening, rung := 0, kind := .proven,
    root := .mathematics,
    title := "DUAL-SCALE VERNIER PRECISION SHARPENING: for 0 < k_0 < k_1 (unwrapped coarse phase), coarse lock |k_0 delta_x| < pi/(2(k_1/k_0)) with |eps_1| < pi/2 uniquely pins the fine branch, gives pure-fine error |eps_1|/k_1 = (k_0/k_1)(|eps_1|/k_0), and certifies d420 weighted fusion beats coarse worst-case error and both coarse and fine in equal-variance MSE",
    paper := "HermitianLandmarkPhaseLock.lean; d420_engine.py:1128-1137" }

end Foundation.Rung0.HermitianLandmarkPhaseLock
