/-
Rung 0 (substrate) — THE HOPF-FIBRATION BELL OBSTRUCTION ON S³: algebraic symmetry-forced mute sets,
topological no-go theorem for continuous phase-equivariant bell targets on S³(r) and the lit region,
and characterization of the three bell target laws (`monopole`, `unit0_phasor`, `power_ceiling`).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib + `SpineOrganismBridge`):
1. ALGEBRAIC SYMMETRY-FORCED MUTE SET (ZERO CONTINUITY NEEDED):
   * `phaseEquivariant_neg` / `phaseEquivariantOn_neg`: full `U(1)` global-phase equivariance implies
     `π`-phase oddness `f (-w0) (-w1) = -f w0 w1`.
   * `symmetric_odd_vanishes_antiphase`: ANY map `f : ℂ → ℂ → ℂ` satisfying unit-symmetry
     (`f w1 w0 = f w0 w1`) and `π`-phase oddness (`f (-w0) (-w1) = -f w0 w1`) vanishes identically on
     the anti-phase diagonal: `∀ w : ℂ, f w (-w) = 0`.
   * `symmetric_phaseEquivariant_vanishes_antiphase`: immediate corollary for unit-symmetric,
     `U(1)`-equivariant maps.
   * `symmetric_phaseEquivariant_vanishes_antiphase_circle_on_S3`: on every lit sphere
     `S³(r) = {(w0, w1) ∈ ℂ² | ‖w0‖² + ‖w1‖² = r²}` (`r > 0`), every symmetric phase-equivariant
     bell target vanishes on the entire anti-phase circle `{(r/√2 · e^{iθ}, -r/√2 · e^{iθ})}`.
2. TOPOLOGICAL HOPF-FIBRATION BELL OBSTRUCTION ON S³ (NO UNIT-SYMMETRY ASSUMED):
   * `no_continuous_nonvanishing_phase_equivariant_on_S3`: for EVERY `r > 0` and EVERY map
     `f : ℂ → ℂ → ℂ` continuous on `S³(r)` and `U(1)` global-phase equivariant on `S³(r)`,
     there EXISTS `(w0, w1) ∈ S³(r)` with `f w0 w1 = 0`.
     (Self-contained discrete-mesh angle-sum proof on the Hopf disk homotopy
     `H(t, θ) = g(r t e^{iθ}, r √(1 - t²))` via uniform continuity on `[0, 1] × [0, 2π]`,
     slit-plane continuity of `Complex.arg`, exact product telescoping, and IVT constancy of
     continuous `ℤ`-valued functions on `[0, 1]`: angle sum `0` at `t = 0` vs `2π` at `t = 1`,
     i.e., winding number `0` vs `1`.)
   * `no_continuous_nonvanishing_phase_equivariant`: global-continuity corollary on `S³(r)`.
   * `no_continuous_nonvanishing_phase_equivariant_on_lit_region`: for EVERY threshold `θ : ℝ`,
     every continuous phase-equivariant bell target on the lit region
     `{(w0, w1) ∈ ℂ² | θ < ‖w0‖² + ‖w1‖²}` vanishes at some state with `max θ 0 < ‖w0‖² + ‖w1‖²`
     (strictly ruling out the unlit origin `(0, 0)` when `θ < 0`).
   * `discontinuousPhaseEquivariantTarget`: explicit piecewise witness (`w0 / ‖w0‖` if `w0 ≠ 0`,
     else `w1 / ‖w1‖`) proving continuity cannot be dropped
     (`discontinuousPhaseEquivariantTarget_phaseEquivariant`,
     `discontinuousPhaseEquivariantTarget_ne_zero_on_S3`).
3. CONCRETE THREE-LAW CHARACTERIZATION (BRIDGING TO `d397` & `SpineOrganismBridge`):
   * `monopoleTarget w0 w1 = w0 + w1`: continuous, unit-symmetric, phase-equivariant, vanishes iff
     `w1 = -w0`, nonvanishing away from `w1 = -w0`, and `monopoleTarget_mute_iff_bond_max` connects
     its zero locus directly to `SpineOrganismBridge.mute_home_iff_bond_max`
     (`cartesianEnergy (pairBond 1) w = registerPower w / 2`, fixed unit coupling `K = 1`).
   * `unit0PhasorTarget w0 w1 = w0`: continuous, phase-equivariant, NOT unit-symmetric, vanishes iff
     `w0 = 0`, nonvanishing under the explicit hypothesis `r₀ = ‖w0‖² / (‖w0‖² + ‖w1‖²) > 0`,
     and carries exact phase alignment `cos(δ / 2)` relative to `monopoleTarget` when
     `w1 = e^{iδ} w0` (`w0 ≠ 0`, `δ ∈ (-π, π)`), equaling `sin(|δ - π| / 2)` on `δ ∈ [0, π)`
     (`unit0_monopole_phase_alignment_cos`, `unit0_monopole_phase_alignment_sin`).
   * `powerCeilingTarget w0 w1 = √(‖w0‖² + ‖w1‖²)`: continuous, unit-symmetric, strictly nonvanishing
     everywhere on `S³(r)` (`r > 0`), global-phase INVARIANT, and NOT global-phase equivariant on `S³(r)`.

SCOPE (honest; do not round up):
- Pure algebraic and topological results on 2-unit complex register states `(w0, w1) ∈ ℂ²` and the
  three concrete target formulas (`w0 + w1`, `w0`, `√(‖w0‖² + ‖w1‖²)`), plus the alias bridge of
  `monopoleTarget` to `SpineOrganismBridge.mute_home_iff_bond_max` (at fixed unit coupling `K = 1`
  in `pairBond 1`).
- No Hopf projection map, fiber-bundle API, or `π₁(S³)` algebraic-topology API is formalized here;
  "Hopf" refers specifically to the `U(1)` global-phase orbit structure on `S³`.
- Does NOT claim which singular set (`{w1 = -w0}` vs `{w0 = 0}`) real organism dynamics populate,
  whether downstream consumers read bell phase or only amplitude, or how discrete-time low-pass
  bells behave under live `write_keys` / time-varying `δ(t)`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineOrganismBridge

namespace Foundation.Rung0.HopfBellObstruction

open Foundation.Meta
open Foundation.Rung0.SpineGauge (cartesianEnergy)
open Foundation.Rung0.SpineOrganismBridge (registerPower pairBond mute_home_iff_bond_max)

/-! ## Part 0: Core geometric and symmetry predicates on `ℂ × ℂ` -/

/-- The lit 3-sphere of radius `r`: `S³(r) = {(w0, w1) ∈ ℂ² | ‖w0‖² + ‖w1‖² = r²}`. -/
def litSphere (r : ℝ) : Set (ℂ × ℂ) :=
  {p : ℂ × ℂ | ‖p.1‖ ^ 2 + ‖p.2‖ ^ 2 = r ^ 2}

/-- The lit region above power threshold `θ`: `{(w0, w1) ∈ ℂ² | θ < ‖w0‖² + ‖w1‖²}`. -/
def litRegion (θ : ℝ) : Set (ℂ × ℂ) :=
  {p : ℂ × ℂ | θ < ‖p.1‖ ^ 2 + ‖p.2‖ ^ 2}

/-- Unit-exchange symmetry between the two units of a 2-unit home. -/
def UnitSymmetric (f : ℂ → ℂ → ℂ) : Prop :=
  ∀ w0 w1 : ℂ, f w1 w0 = f w0 w1

/-- Global `U(1)` phase-equivariance on a subset `S ⊆ ℂ²`:
`f (e^{iφ} w0) (e^{iφ} w1) = e^{iφ} f w0 w1` for all `φ ∈ ℝ` and `(w0, w1) ∈ S`. -/
def PhaseEquivariantOn (S : Set (ℂ × ℂ)) (f : ℂ → ℂ → ℂ) : Prop :=
  ∀ (φ : ℝ) (w0 w1 : ℂ), (w0, w1) ∈ S →
    f (Complex.exp ((φ : ℂ) * Complex.I) * w0) (Complex.exp ((φ : ℂ) * Complex.I) * w1)
      = Complex.exp ((φ : ℂ) * Complex.I) * f w0 w1

/-- Global `U(1)` phase-equivariance on all of `ℂ²`. -/
def PhaseEquivariant (f : ℂ → ℂ → ℂ) : Prop :=
  ∀ (φ : ℝ) (w0 w1 : ℂ),
    f (Complex.exp ((φ : ℂ) * Complex.I) * w0) (Complex.exp ((φ : ℂ) * Complex.I) * w1)
      = Complex.exp ((φ : ℂ) * Complex.I) * f w0 w1

/-- Global `U(1)` phase-invariance on all of `ℂ²`:
`f (e^{iφ} w0) (e^{iφ} w1) = f w0 w1` for all `φ ∈ ℝ` and `w0, w1 ∈ ℂ`. -/
def PhaseInvariant (f : ℂ → ℂ → ℂ) : Prop :=
  ∀ (φ : ℝ) (w0 w1 : ℂ),
    f (Complex.exp ((φ : ℂ) * Complex.I) * w0) (Complex.exp ((φ : ℂ) * Complex.I) * w1)
      = f w0 w1

/-! ## Part 1: Algebraic Symmetry-Forced Mute Set (Zero Continuity Needed) -/

/-- `U(1)` phase-equivariance on `S` implies `π`-phase oddness at every `(w0, w1) ∈ S`. -/
theorem phaseEquivariantOn_neg {S : Set (ℂ × ℂ)} {f : ℂ → ℂ → ℂ}
    (heq : PhaseEquivariantOn S f) {w0 w1 : ℂ} (hmem : (w0, w1) ∈ S) :
    f (-w0) (-w1) = -f w0 w1 := by
  have hpi := heq Real.pi w0 w1 hmem
  simpa [Complex.exp_pi_mul_I] using hpi

/-- Global `U(1)` phase-equivariance implies `π`-phase oddness everywhere. -/
theorem phaseEquivariant_neg {f : ℂ → ℂ → ℂ} (heq : PhaseEquivariant f) (w0 w1 : ℂ) :
    f (-w0) (-w1) = -f w0 w1 := by
  have hpi := heq Real.pi w0 w1
  simpa [Complex.exp_pi_mul_I] using hpi

/-- **ALGEBRAIC SYMMETRY-FORCED MUTE SET (ZERO CONTINUITY NEEDED).**
Any map `f : ℂ → ℂ → ℂ` satisfying unit-symmetry (`f w1 w0 = f w0 w1`) and `π`-phase oddness
(`f (-w0) (-w1) = -f w0 w1`) vanishes identically at every anti-phase pair `(w, -w)`. -/
theorem symmetric_odd_vanishes_antiphase {f : ℂ → ℂ → ℂ}
    (hsym : UnitSymmetric f) (hodd : ∀ w0 w1 : ℂ, f (-w0) (-w1) = -f w0 w1) (w : ℂ) :
    f w (-w) = 0 := by
  have h1 : f (-w) w = f w (-w) := hsym w (-w)
  have h2 : f (-w) w = -f w (-w) := by
    have ho := hodd w (-w)
    simpa only [neg_neg] using ho
  have h3 : f w (-w) = -f w (-w) := h1.symm.trans h2
  have h4 : f w (-w) + f w (-w) = 0 := by
    calc
      f w (-w) + f w (-w) = f w (-w) + -f w (-w) := by nth_rw 2 [h3]
      _ = 0 := add_neg_cancel _
  have h2ne : (2 : ℂ) ≠ 0 := by norm_num
  have hmul : (2 : ℂ) * f w (-w) = 0 := by
    calc
      (2 : ℂ) * f w (-w) = f w (-w) + f w (-w) := by ring
      _ = 0 := h4
  exact (mul_eq_zero.mp hmul).resolve_left h2ne

/-- Corollary: any unit-symmetric, `U(1)` phase-equivariant map vanishes identically on `{(w, -w)}`. -/
theorem symmetric_phaseEquivariant_vanishes_antiphase {f : ℂ → ℂ → ℂ}
    (hsym : UnitSymmetric f) (heq : PhaseEquivariant f) (w : ℂ) :
    f w (-w) = 0 :=
  symmetric_odd_vanishes_antiphase hsym (phaseEquivariant_neg heq) w

/-- **SYMMETRY-FORCED MUTE CIRCLE ON `S³(r)`.**
On every lit sphere `S³(r)` (`r > 0`), every map `f` that is unit-symmetric on `S³(r)` and
`U(1)` phase-equivariant on `S³(r)` vanishes on the entire anti-phase circle
`{(r / √2 · e^{iθ}, -r / √2 · e^{iθ}) | θ ∈ ℝ}`. -/
theorem symmetric_phaseEquivariant_vanishes_antiphase_circle_on_S3
    {r : ℝ} (hr : 0 < r) {f : ℂ → ℂ → ℂ}
    (hsym : ∀ w0 w1 : ℂ, (w0, w1) ∈ litSphere r → f w1 w0 = f w0 w1)
    (heq : PhaseEquivariantOn (litSphere r) f) (θ : ℝ) :
    (((r / Real.sqrt 2 : ℝ) : ℂ) * Complex.exp ((θ : ℂ) * Complex.I),
      -(((r / Real.sqrt 2 : ℝ) : ℂ) * Complex.exp ((θ : ℂ) * Complex.I))) ∈ litSphere r ∧
    f (((r / Real.sqrt 2 : ℝ) : ℂ) * Complex.exp ((θ : ℂ) * Complex.I))
      (-(((r / Real.sqrt 2 : ℝ) : ℂ) * Complex.exp ((θ : ℂ) * Complex.I))) = 0 := by
  set w : ℂ := ((r / Real.sqrt 2 : ℝ) : ℂ) * Complex.exp ((θ : ℂ) * Complex.I)
  have hw_norm : ‖w‖ = r / Real.sqrt 2 := by
    simp only [w, norm_mul, Complex.norm_real, Real.norm_eq_abs,
      Complex.norm_exp_ofReal_mul_I, mul_one]
    exact abs_of_nonneg (div_nonneg hr.le (Real.sqrt_nonneg 2))
  have hmem : (w, -w) ∈ litSphere r := by
    show ‖w‖ ^ 2 + ‖-w‖ ^ 2 = r ^ 2
    rw [norm_neg, hw_norm, div_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    ring
  refine ⟨hmem, ?_⟩
  have h1 : f (-w) w = f w (-w) := hsym w (-w) hmem
  have h2 : f (-w) w = -f w (-w) := by
    have ho := phaseEquivariantOn_neg heq hmem
    simpa only [neg_neg] using ho
  have h3 : f w (-w) = -f w (-w) := h1.symm.trans h2
  have hmul : (2 : ℂ) * f w (-w) = 0 := by
    calc
      (2 : ℂ) * f w (-w) = f w (-w) + f w (-w) := by ring
      _ = f w (-w) + -f w (-w) := by nth_rw 2 [h3]
      _ = 0 := add_neg_cancel _
  exact (mul_eq_zero.mp hmul).resolve_left (by norm_num)

/-! ## Part 2: Full Topological Hopf-Fibration Bell Obstruction on `S³` (No Symmetry Assumed) -/

private theorem continuousOn_int_range_const {F : ℝ → ℝ}
    (hcont : ContinuousOn F (Set.Icc 0 1))
    (hint : ∀ t ∈ Set.Icc (0 : ℝ) 1, ∃ n : ℤ, F t = (n : ℝ)) :
    F 0 = F 1 := by
  by_contra hne
  obtain ⟨n0, hn0⟩ := hint 0 ⟨le_refl 0, zero_le_one⟩
  obtain ⟨n1, hn1⟩ := hint 1 ⟨zero_le_one, le_refl 1⟩
  have hlt_or_gt : F 0 < F 1 ∨ F 1 < F 0 := lt_or_gt_of_ne hne
  rcases hlt_or_gt with hlt | hgt
  · have hnlt : n0 < n1 := by
      have : (n0 : ℝ) < (n1 : ℝ) := by linarith
      exact_mod_cast this
    have hmid_mem : (n0 : ℝ) + (1 / 2 : ℝ) ∈ Set.Icc (F 0) (F 1) := by
      have hle : (n0 : ℝ) + 1 ≤ (n1 : ℝ) := by
        have : n0 + 1 ≤ n1 := hnlt
        exact_mod_cast this
      constructor <;> linarith
    obtain ⟨c, hcIcc, hFc⟩ := intermediate_value_Icc zero_le_one hcont hmid_mem
    obtain ⟨m, hm⟩ := hint c hcIcc
    have h2 : (2 * m : ℤ) = 2 * n0 + 1 := by
      have : ((2 * m : ℤ) : ℝ) = ((2 * n0 + 1 : ℤ) : ℝ) := by
        push_cast
        linarith
      exact_mod_cast this
    omega
  · have hngt : n1 < n0 := by
      have : (n1 : ℝ) < (n0 : ℝ) := by linarith
      exact_mod_cast this
    have hmid_mem : (n1 : ℝ) + (1 / 2 : ℝ) ∈ Set.Icc (F 1) (F 0) := by
      have hle : (n1 : ℝ) + 1 ≤ (n0 : ℝ) := by
        have : n1 + 1 ≤ n0 := hngt
        exact_mod_cast this
      constructor <;> linarith
    obtain ⟨c, hcIcc, hFc⟩ := intermediate_value_Icc' zero_le_one hcont hmid_mem
    obtain ⟨m, hm⟩ := hint c hcIcc
    have h2 : (2 * m : ℤ) = 2 * n1 + 1 := by
      have : ((2 * m : ℤ) : ℝ) = ((2 * n1 + 1 : ℤ) : ℝ) := by
        push_cast
        linarith
      exact_mod_cast this
    omega

private theorem complex_mul_conj_eq_one_of_norm_eq_one {z : ℂ} (hz : ‖z‖ = 1) :
    z * (starRingEnd ℂ) z = 1 := by
  rw [Complex.mul_conj', hz]
  norm_num

private theorem complex_exp_arg_eq_of_norm_eq_one {z : ℂ} (hz : ‖z‖ = 1) :
    Complex.exp ((Complex.arg z : ℂ) * Complex.I) = z := by
  have h := Complex.norm_mul_exp_arg_mul_I z
  rw [hz] at h
  simpa using h

private theorem complex_mem_slitPlane_of_norm_sub_one_lt_one {z : ℂ} (hz : ‖z - 1‖ < 1) :
    z ∈ Complex.slitPlane := by
  rw [Complex.mem_slitPlane_iff]
  left
  have hre : 1 - z.re ≤ ‖z - 1‖ := by
    calc
      1 - z.re = (1 - z).re := by simp
      _ ≤ |(1 - z).re| := le_abs_self _
      _ ≤ ‖1 - z‖ := Complex.abs_re_le_norm (1 - z)
      _ = ‖z - 1‖ := norm_sub_rev 1 z
  linarith

private theorem prod_ratio_telescope (c : ℕ → ℂ) (hunit : ∀ k, ‖c k‖ = 1) :
    ∀ m : ℕ, (∏ k ∈ Finset.range m, c (k + 1) * (starRingEnd ℂ) (c k))
      = c m * (starRingEnd ℂ) (c 0)
  | 0 => by
    simp [complex_mul_conj_eq_one_of_norm_eq_one (hunit 0)]
  | m + 1 => by
    rw [Finset.prod_range_succ, prod_ratio_telescope c hunit m]
    have hmid : c m * (starRingEnd ℂ) (c m) = 1 := complex_mul_conj_eq_one_of_norm_eq_one (hunit m)
    calc
      c m * (starRingEnd ℂ) (c 0) * (c (m + 1) * (starRingEnd ℂ) (c m))
          = c (m + 1) * (starRingEnd ℂ) (c 0) * (c m * (starRingEnd ℂ) (c m)) := by ring
      _ = c (m + 1) * (starRingEnd ℂ) (c 0) := by rw [hmid, mul_one]

/-- **TOPOLOGICAL HOPF-FIBRATION BELL OBSTRUCTION ON `S³(r)` (NO SYMMETRY ASSUMED).**
For EVERY `r > 0` and EVERY map `f : ℂ → ℂ → ℂ` that is continuous on the lit 3-sphere
`S³(r) = {(w0, w1) ∈ ℂ² | ‖w0‖² + ‖w1‖² = r²}` and global-phase equivariant on `S³(r)`
(`f (e^{iφ} w0) (e^{iφ} w1) = e^{iφ} f w0 w1`), there EXISTS a state `(w0, w1) ∈ S³(r)`
where `f w0 w1 = 0`. -/
theorem no_continuous_nonvanishing_phase_equivariant_on_S3
    {r : ℝ} (hr : 0 < r) (f : ℂ → ℂ → ℂ)
    (hcont : ContinuousOn (fun p : ℂ × ℂ => f p.1 p.2) (litSphere r))
    (heq : PhaseEquivariantOn (litSphere r) f) :
    ∃ w0 w1 : ℂ, (w0, w1) ∈ litSphere r ∧ f w0 w1 = 0 := by
  by_contra hno
  push Not at hno
  -- Normalized unit-circle map `g = f / ‖f‖` on `S³(r)`
  let g : ℂ → ℂ → ℂ := fun w0 w1 => f w0 w1 / (‖f w0 w1‖ : ℂ)
  have hg_norm : ∀ p ∈ litSphere r, ‖g p.1 p.2‖ = 1 := by
    intro p hp
    have hne : f p.1 p.2 ≠ 0 := hno p.1 p.2 hp
    have hpos : ‖f p.1 p.2‖ ≠ 0 := norm_ne_zero_iff.mpr hne
    simp only [g, norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _)]
    exact div_self hpos
  have hg_eq : PhaseEquivariantOn (litSphere r) g := by
    intro φ w0 w1 hmem
    have hf := heq φ w0 w1 hmem
    simp only [g, hf, norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul]
    ring
  have hg_cont : ContinuousOn (fun p : ℂ × ℂ => g p.1 p.2) (litSphere r) := by
    refine hcont.div ?_ ?_
    · exact Complex.continuous_ofReal.comp_continuousOn (continuous_norm.comp_continuousOn hcont)
    · intro p hp
      exact Complex.ofReal_ne_zero.mpr (norm_ne_zero_iff.mpr (hno p.1 p.2 hp))
  -- Hopf disk homotopy `γ(t, θ) = (r t e^{iθ}, r √(1 - t²))` mapping `[0, 1] × ℝ` into `S³(r)`
  let γ : ℝ × ℝ → ℂ × ℂ := fun p =>
    (((r * p.1 : ℝ) : ℂ) * Complex.exp ((p.2 : ℂ) * Complex.I),
     ((r * Real.sqrt (1 - p.1 ^ 2) : ℝ) : ℂ))
  have hγ_cont : Continuous γ := by
    refine Continuous.prodMk ?_ ?_
    · exact (Complex.continuous_ofReal.comp (continuous_const.mul continuous_fst)).mul
        (Complex.continuous_exp.comp ((Complex.continuous_ofReal.comp continuous_snd).mul continuous_const))
    · exact Complex.continuous_ofReal.comp
        (continuous_const.mul (Real.continuous_sqrt.comp (continuous_const.sub (continuous_fst.pow 2))))
  have hγ_mem : ∀ p : ℝ × ℝ, p.1 ∈ Set.Icc (0 : ℝ) 1 → γ p ∈ litSphere r := by
    intro p hp
    show ‖((r * p.1 : ℝ) : ℂ) * Complex.exp ((p.2 : ℂ) * Complex.I)‖ ^ 2
        + ‖((r * Real.sqrt (1 - p.1 ^ 2) : ℝ) : ℂ)‖ ^ 2 = r ^ 2
    have h1sub : 0 ≤ 1 - p.1 ^ 2 := by nlinarith [hp.1, hp.2]
    simp only [norm_mul, Complex.norm_real, Real.norm_eq_abs, Complex.norm_exp_ofReal_mul_I, mul_one,
      sq_abs, mul_pow, Real.sq_sqrt h1sub]
    ring
  let H : ℝ × ℝ → ℂ := fun p => g (γ p).1 (γ p).2
  let K : Set (ℝ × ℝ) := Set.Icc (0 : ℝ) 1 ×ˢ Set.Icc (0 : ℝ) (2 * Real.pi)
  have hH_cont : ContinuousOn H K := by
    refine hg_cont.comp hγ_cont.continuousOn ?_
    intro p hp
    exact hγ_mem p hp.1
  have hK_compact : IsCompact K := isCompact_Icc.prod isCompact_Icc
  have hH_uc : UniformContinuousOn H K := hK_compact.uniformContinuousOn_of_continuous hH_cont
  obtain ⟨δ, hδ_pos, hδ⟩ := Metric.uniformContinuousOn_iff.mp hH_uc 1 one_pos
  -- Choose integer mesh size `N ≥ 4` with step `h = 2π / N < δ`
  let N : ℕ := max 4 (Nat.floor (2 * Real.pi / δ) + 1)
  have hN_ge4 : 4 ≤ N := le_max_left 4 _
  have hN_pos : (0 : ℝ) < (N : ℝ) := by
    have : 0 < N := lt_of_lt_of_le (by norm_num) hN_ge4
    exact_mod_cast this
  have hN_ne : (N : ℝ) ≠ 0 := hN_pos.ne'
  let h : ℝ := 2 * Real.pi / (N : ℝ)
  have hh_pos : 0 < h := div_pos Real.two_pi_pos hN_pos
  have hh_lt_δ : h < δ := by
    have hgt : 2 * Real.pi / δ < (N : ℝ) := by
      have h1 : 2 * Real.pi / δ < (Nat.floor (2 * Real.pi / δ) + 1 : ℝ) :=
        Nat.lt_floor_add_one (2 * Real.pi / δ)
      have h2 : (Nat.floor (2 * Real.pi / δ) + 1 : ℝ) ≤ (N : ℝ) := by
        exact_mod_cast le_max_right 4 (Nat.floor (2 * Real.pi / δ) + 1)
      linarith
    rw [div_lt_iff₀ hN_pos]
    have hmul := (div_lt_iff₀ hδ_pos).mp hgt
    linarith
  have hh_le_pi : h ≤ Real.pi := by
    have h4 : (4 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN_ge4
    rw [div_le_iff₀ hN_pos]
    nlinarith [Real.pi_pos]
  -- Discrete ratio `u k t = H(t, (k+1)h) * conj(H(t, kh))`
  let u : ℕ → ℝ → ℂ := fun k t =>
    H (t, ((k + 1 : ℕ) : ℝ) * h) * (starRingEnd ℂ) (H (t, (k : ℝ) * h))
  have hH_unit : ∀ t ∈ Set.Icc (0 : ℝ) 1, ∀ θ : ℝ, ‖H (t, θ)‖ = 1 :=
    fun t ht θ => hg_norm (γ (t, θ)) (hγ_mem (t, θ) ht)
  have hu_unit : ∀ k : ℕ, ∀ t ∈ Set.Icc (0 : ℝ) 1, ‖u k t‖ = 1 := by
    intro k t ht
    simp only [u, norm_mul, Complex.norm_conj, hH_unit t ht, mul_one]
  have hpt_mem : ∀ k : ℕ, k ≤ N → ∀ t ∈ Set.Icc (0 : ℝ) 1, (t, (k : ℝ) * h) ∈ K := by
    intro k hk t ht
    refine ⟨ht, mul_nonneg (Nat.cast_nonneg k) hh_pos.le, ?_⟩
    calc
      (k : ℝ) * h ≤ (N : ℝ) * h :=
        mul_le_mul_of_nonneg_right (by exact_mod_cast hk) hh_pos.le
      _ = 2 * Real.pi := mul_div_cancel₀ (2 * Real.pi) hN_ne
  have hu_slit : ∀ k < N, ∀ t ∈ Set.Icc (0 : ℝ) 1, u k t ∈ Complex.slitPlane := by
    intro k hk t ht
    have hm1 : (t, ((k + 1 : ℕ) : ℝ) * h) ∈ K := hpt_mem (k + 1) hk t ht
    have hm0 : (t, (k : ℝ) * h) ∈ K := hpt_mem k (le_of_lt hk) t ht
    have hdist : dist (t, ((k + 1 : ℕ) : ℝ) * h) (t, (k : ℝ) * h) < δ := by
      rw [Prod.dist_eq, dist_self, Real.dist_eq]
      have hsub : ((k + 1 : ℕ) : ℝ) * h - (k : ℝ) * h = h := by push_cast; ring
      rw [hsub, abs_of_pos hh_pos, max_eq_right hh_pos.le]
      exact hh_lt_δ
    have hHdist : ‖H (t, ((k + 1 : ℕ) : ℝ) * h) - H (t, (k : ℝ) * h)‖ < 1 := by
      simpa [dist_eq_norm] using hδ _ hm1 _ hm0 hdist
    have hsub1 : u k t - 1
        = (H (t, ((k + 1 : ℕ) : ℝ) * h) - H (t, (k : ℝ) * h)) * (starRingEnd ℂ) (H (t, (k : ℝ) * h)) := by
      have h1 : H (t, (k : ℝ) * h) * (starRingEnd ℂ) (H (t, (k : ℝ) * h)) = 1 :=
        complex_mul_conj_eq_one_of_norm_eq_one (hH_unit t ht ((k : ℝ) * h))
      dsimp only [u]
      rw [sub_mul, h1]
    have hnorm_sub : ‖u k t - 1‖ < 1 := by
      rw [hsub1, norm_mul, Complex.norm_conj, hH_unit t ht ((k : ℝ) * h), mul_one]
      exact hHdist
    exact complex_mem_slitPlane_of_norm_sub_one_lt_one hnorm_sub
  -- Discrete winding sum `W(t) = ∑_{k=0}^{N-1} arg(u k t)`
  let W : ℝ → ℝ := fun t => ∑ k ∈ Finset.range N, Complex.arg (u k t)
  have hW_cont : ContinuousOn W (Set.Icc 0 1) := by
    refine continuousOn_finsetSum _ fun k hk => ?_
    have hkN : k < N := Finset.mem_range.mp hk
    have hu_cont : ContinuousOn (u k) (Set.Icc 0 1) := by
      have h1 : ContinuousOn (fun t : ℝ => H (t, ((k + 1 : ℕ) : ℝ) * h)) (Set.Icc 0 1) :=
        hH_cont.comp (continuous_id.prodMk continuous_const).continuousOn
          (fun t ht => hpt_mem (k + 1) hkN t ht)
      have h0 : ContinuousOn (fun t : ℝ => H (t, (k : ℝ) * h)) (Set.Icc 0 1) :=
        hH_cont.comp (continuous_id.prodMk continuous_const).continuousOn
          (fun t ht => hpt_mem k (le_of_lt hkN) t ht)
      exact h1.mul (Complex.continuous_conj.comp_continuousOn h0)
    intro t ht
    exact (Complex.continuousAt_arg (hu_slit k hkN t ht)).comp_continuousWithinAt (hu_cont t ht)
  -- Periodicity gives `exp (W(t) * I) = 1`, hence `W(t) / (2π) ∈ ℤ` for every `t ∈ [0, 1]`
  have hW_int : ∀ t ∈ Set.Icc (0 : ℝ) 1, ∃ m : ℤ, W t / (2 * Real.pi) = (m : ℝ) := by
    intro t ht
    have hexp : Complex.exp ((W t : ℂ) * Complex.I) = 1 := by
      calc
        Complex.exp ((W t : ℂ) * Complex.I)
            = Complex.exp (∑ k ∈ Finset.range N, ((Complex.arg (u k t) : ℂ) * Complex.I)) := by
              dsimp only [W]
              rw [Complex.ofReal_sum, Finset.sum_mul]
        _ = ∏ k ∈ Finset.range N, Complex.exp ((Complex.arg (u k t) : ℂ) * Complex.I) :=
              Complex.exp_sum _ _
        _ = ∏ k ∈ Finset.range N, u k t := by
              refine Finset.prod_congr rfl fun k _ => complex_exp_arg_eq_of_norm_eq_one (hu_unit k t ht)
        _ = H (t, (N : ℝ) * h) * (starRingEnd ℂ) (H (t, (0 : ℕ) * h)) :=
              prod_ratio_telescope (fun k => H (t, (k : ℝ) * h)) (fun k => hH_unit t ht ((k : ℝ) * h)) N
        _ = H (t, 2 * Real.pi) * (starRingEnd ℂ) (H (t, 0)) := by
              rw [mul_div_cancel₀ (2 * Real.pi) hN_ne, Nat.cast_zero, zero_mul]
        _ = H (t, 0) * (starRingEnd ℂ) (H (t, 0)) := by
              have hper : H (t, 2 * Real.pi) = H (t, 0) := by
                simp only [H, γ]
                have hexp2pi : Complex.exp (((2 * Real.pi : ℝ) : ℂ) * Complex.I) = 1 := by
                  push_cast
                  exact Complex.exp_two_pi_mul_I
                rw [hexp2pi]
                simp
              rw [hper]
        _ = 1 := complex_mul_conj_eq_one_of_norm_eq_one (hH_unit t ht 0)
    obtain ⟨m, hm⟩ := Complex.exp_eq_one_iff.mp hexp
    refine ⟨m, ?_⟩
    have hm_real : W t = (m : ℝ) * (2 * Real.pi) := by
      have him := congrArg Complex.im hm
      simp [Complex.mul_re, Complex.mul_im] at him
      linarith
    rw [hm_real, mul_div_cancel_right₀ _ Real.two_pi_pos.ne']
  -- By IVT constancy of `t ↦ W(t) / (2π)` on `[0, 1]`, `W 0 = W 1`
  have hW0_eq_W1 : W 0 = W 1 := by
    have hF_eq : W 0 / (2 * Real.pi) = W 1 / (2 * Real.pi) :=
      continuousOn_int_range_const (hW_cont.div_const (2 * Real.pi)) hW_int
    exact (div_left_inj' Real.two_pi_pos.ne').mp hF_eq
  -- Endpoint `t = 0`: `H(0, θ) = g(0, r)` is constant in `θ`, so `W 0 = 0`
  have hW0 : W 0 = 0 := by
    have hconst : ∀ θ : ℝ, H (0, θ) = g 0 (r : ℂ) := by
      intro θ
      simp [H, γ]
    have hu0 : ∀ k : ℕ, u k 0 = 1 := by
      intro k
      dsimp only [u]
      rw [hconst, hconst]
      have h0mem : ((0 : ℂ), (r : ℂ)) ∈ litSphere r := by
        show ‖(0 : ℂ)‖ ^ 2 + ‖(r : ℂ)‖ ^ 2 = r ^ 2
        simp [abs_of_pos hr]
      exact complex_mul_conj_eq_one_of_norm_eq_one (hg_norm (0, (r : ℂ)) h0mem)
    dsimp only [W]
    refine Finset.sum_eq_zero fun k _ => ?_
    rw [hu0 k, Complex.arg_one]
  -- Endpoint `t = 1`: `H(1, θ) = e^{iθ} g(r, 0)`, so `u k 1 = e^{ih}` and `W 1 = 2π`
  have hW1 : W 1 = 2 * Real.pi := by
    have hr0_mem : ((r : ℂ), (0 : ℂ)) ∈ litSphere r := by
      show ‖(r : ℂ)‖ ^ 2 + ‖(0 : ℂ)‖ ^ 2 = r ^ 2
      simp [abs_of_pos hr]
    have hH1 : ∀ θ : ℝ, H (1, θ) = Complex.exp ((θ : ℂ) * Complex.I) * g (r : ℂ) 0 := by
      intro θ
      have hγ1 : γ (1, θ) = (Complex.exp ((θ : ℂ) * Complex.I) * (r : ℂ),
          Complex.exp ((θ : ℂ) * Complex.I) * (0 : ℂ)) := by
        simp only [γ, mul_one, one_pow, sub_self, Real.sqrt_zero, mul_zero, Complex.ofReal_zero]
        exact Prod.ext (mul_comm _ _) rfl
      show g (γ (1, θ)).1 (γ (1, θ)).2 = Complex.exp ((θ : ℂ) * Complex.I) * g (r : ℂ) 0
      rw [hγ1]
      exact hg_eq θ (r : ℂ) 0 hr0_mem
    have hu1 : ∀ k : ℕ, u k 1 = Complex.exp ((h : ℂ) * Complex.I) := by
      intro k
      dsimp only [u]
      rw [hH1, hH1, map_mul]
      have hconj_exp : (starRingEnd ℂ) (Complex.exp (((k : ℝ) * h : ℝ) * Complex.I))
          = Complex.exp (-(((k : ℝ) * h : ℝ) * Complex.I)) := by
        rw [← Complex.exp_conj]
        simp
      rw [hconj_exp]
      have hg1 : g (r : ℂ) 0 * (starRingEnd ℂ) (g (r : ℂ) 0) = 1 :=
        complex_mul_conj_eq_one_of_norm_eq_one (hg_norm ((r : ℂ), 0) hr0_mem)
      calc
        Complex.exp ((((k + 1 : ℕ) : ℝ) * h : ℝ) * Complex.I) * g (r : ℂ) 0
            * (Complex.exp (-(((k : ℝ) * h : ℝ) * Complex.I)) * (starRingEnd ℂ) (g (r : ℂ) 0))
            = (Complex.exp ((((k + 1 : ℕ) : ℝ) * h : ℝ) * Complex.I)
                * Complex.exp (-(((k : ℝ) * h : ℝ) * Complex.I)))
              * (g (r : ℂ) 0 * (starRingEnd ℂ) (g (r : ℂ) 0)) := by ring
        _ = Complex.exp ((((k + 1 : ℕ) : ℝ) * h : ℝ) * Complex.I + -(((k : ℝ) * h : ℝ) * Complex.I)) * 1 := by
              rw [← Complex.exp_add, hg1]
        _ = Complex.exp ((h : ℂ) * Complex.I) := by
              rw [mul_one]
              congr 1
              push_cast
              ring
    have harg_h : Complex.arg (Complex.exp ((h : ℂ) * Complex.I)) = h := by
      rw [Complex.exp_mul_I]
      exact Complex.arg_cos_add_sin_mul_I ⟨by linarith [Real.pi_pos], hh_le_pi⟩
    dsimp only [W]
    have hsum : (∑ k ∈ Finset.range N, Complex.arg (u k 1)) = ∑ _k ∈ Finset.range N, h :=
      Finset.sum_congr rfl fun k _ => by rw [hu1 k, harg_h]
    rw [hsum, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_div_cancel₀ (2 * Real.pi) hN_ne]
  linarith [Real.two_pi_pos]

/-- Global-continuity corollary of `no_continuous_nonvanishing_phase_equivariant_on_S3`. -/
theorem no_continuous_nonvanishing_phase_equivariant
    {r : ℝ} (hr : 0 < r) (f : ℂ → ℂ → ℂ)
    (hcont : Continuous (fun p : ℂ × ℂ => f p.1 p.2))
    (heq : PhaseEquivariant f) :
    ∃ w0 w1 : ℂ, (w0, w1) ∈ litSphere r ∧ f w0 w1 = 0 :=
  no_continuous_nonvanishing_phase_equivariant_on_S3 hr f hcont.continuousOn
    (fun φ w0 w1 _ => heq φ w0 w1)

/-- **LIT-REGION HOPF BELL OBSTRUCTION COROLLARY.**
For EVERY power threshold `θ : ℝ`, EVERY continuous, global-phase equivariant bell target on the
lit region `{(w0, w1) ∈ ℂ² | θ < ‖w0‖² + ‖w1‖²}` vanishes at some state `(w0, w1)` with strictly
positive power exceeding `max θ 0` (ruling out the trivial unlit origin `(0, 0)` when `θ < 0`). -/
theorem no_continuous_nonvanishing_phase_equivariant_on_lit_region
    (θ : ℝ) (f : ℂ → ℂ → ℂ)
    (hcont : ContinuousOn (fun p : ℂ × ℂ => f p.1 p.2) (litRegion θ))
    (heq : PhaseEquivariantOn (litRegion θ) f) :
    ∃ w0 w1 : ℂ, (w0, w1) ∈ litRegion θ ∧ max θ 0 < ‖w0‖ ^ 2 + ‖w1‖ ^ 2 ∧ f w0 w1 = 0 := by
  let r : ℝ := Real.sqrt (max θ 0 + 1)
  have hpos_inside : 0 < max θ 0 + 1 := by linarith [le_max_right θ 0]
  have hr : 0 < r := Real.sqrt_pos.mpr hpos_inside
  have hr2 : r ^ 2 = max θ 0 + 1 := Real.sq_sqrt hpos_inside.le
  have hsub : litSphere r ⊆ litRegion θ := by
    intro p hp
    show θ < ‖p.1‖ ^ 2 + ‖p.2‖ ^ 2
    have hEq : ‖p.1‖ ^ 2 + ‖p.2‖ ^ 2 = r ^ 2 := hp
    linarith [le_max_left θ 0]
  obtain ⟨w0, w1, hmem, hz⟩ :=
    no_continuous_nonvanishing_phase_equivariant_on_S3 hr f (hcont.mono hsub)
      (fun φ a b h => heq φ a b (hsub h))
  have hpow : max θ 0 < ‖w0‖ ^ 2 + ‖w1‖ ^ 2 := by
    have hEq : ‖w0‖ ^ 2 + ‖w1‖ ^ 2 = r ^ 2 := hmem
    linarith
  exact ⟨w0, w1, hsub hmem, hpow, hz⟩

/-- Discontinuous piecewise `U(1)`-equivariant target showing that continuity cannot be dropped
from `no_continuous_nonvanishing_phase_equivariant_on_S3`: `w0 / ‖w0‖` when `w0 ≠ 0`, else `w1 / ‖w1‖`. -/
noncomputable def discontinuousPhaseEquivariantTarget (w0 w1 : ℂ) : ℂ :=
  letI := Classical.propDecidable (w0 = 0)
  if w0 = 0 then w1 / (‖w1‖ : ℂ) else w0 / (‖w0‖ : ℂ)

/-- `discontinuousPhaseEquivariantTarget` is globally `U(1)` phase-equivariant on `ℂ²` (hence on `S³(r)`). -/
theorem discontinuousPhaseEquivariantTarget_phaseEquivariant :
    PhaseEquivariant discontinuousPhaseEquivariantTarget := by
  intro φ w0 w1
  unfold discontinuousPhaseEquivariantTarget
  have hexp_ne : Complex.exp ((φ : ℂ) * Complex.I) ≠ 0 := Complex.exp_ne_zero _
  by_cases h0 : w0 = 0
  · have h0' : Complex.exp ((φ : ℂ) * Complex.I) * w0 = 0 := by rw [h0, mul_zero]
    simp only [if_pos h0, if_pos h0', norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul]
    ring
  · have h0' : Complex.exp ((φ : ℂ) * Complex.I) * w0 ≠ 0 := mul_ne_zero hexp_ne h0
    simp only [if_neg h0, if_neg h0', norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul]
    ring

/-- `discontinuousPhaseEquivariantTarget` has unit norm and never vanishes on `S³(r)` (`r > 0`),
confirming that the continuity hypothesis of `no_continuous_nonvanishing_phase_equivariant_on_S3`
is essential. -/
theorem discontinuousPhaseEquivariantTarget_ne_zero_on_S3 {r : ℝ} (hr : 0 < r) {w0 w1 : ℂ}
    (hmem : (w0, w1) ∈ litSphere r) :
    ‖discontinuousPhaseEquivariantTarget w0 w1‖ = 1 ∧
      discontinuousPhaseEquivariantTarget w0 w1 ≠ 0 := by
  unfold discontinuousPhaseEquivariantTarget
  have hnorm_unit : ∀ z : ℂ, z ≠ 0 → ‖z / (‖z‖ : ℂ)‖ = 1 := by
    intro z hz
    have hnz : ‖z‖ ≠ 0 := norm_ne_zero_iff.mpr hz
    rw [norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _), div_self hnz]
  by_cases h0 : w0 = 0
  · simp only [if_pos h0]
    have h1 : w1 ≠ 0 := by
      intro h1z
      have hEq : ‖w0‖ ^ 2 + ‖w1‖ ^ 2 = r ^ 2 := hmem
      rw [h0, h1z] at hEq
      simp at hEq
      linarith [sq_pos_of_pos hr]
    have hu := hnorm_unit w1 h1
    exact ⟨hu, norm_ne_zero_iff.mp (by rw [hu]; exact one_ne_zero)⟩
  · simp only [if_neg h0]
    have hu := hnorm_unit w0 h0
    exact ⟨hu, norm_ne_zero_iff.mp (by rw [hu]; exact one_ne_zero)⟩

/-! ## Part 3: Concrete Three-Law Characterization (`monopole`, `unit0_phasor`, `power_ceiling`) -/

/-! ### 3A. `monopole`: `w0 + w1` -/

/-- Monopole bell target: `w0 + w1`. -/
def monopoleTarget (w0 w1 : ℂ) : ℂ := w0 + w1

theorem monopoleTarget_continuous : Continuous (fun p : ℂ × ℂ => monopoleTarget p.1 p.2) :=
  continuous_fst.add continuous_snd

theorem monopoleTarget_unitSymmetric : UnitSymmetric monopoleTarget :=
  fun w0 w1 => add_comm w1 w0

theorem monopoleTarget_phaseEquivariant : PhaseEquivariant monopoleTarget := by
  intro φ w0 w1
  simp only [monopoleTarget, mul_add]

theorem monopoleTarget_eq_zero_iff (w0 w1 : ℂ) : monopoleTarget w0 w1 = 0 ↔ w1 = -w0 := by
  unfold monopoleTarget
  constructor
  · intro h
    calc
      w1 = (w0 + w1) - w0 := by ring
      _ = 0 - w0 := by rw [h]
      _ = -w0 := by ring
  · intro h
    rw [h, add_neg_cancel]

theorem monopoleTarget_ne_zero_of_ne_neg {w0 w1 : ℂ} (h : w1 ≠ -w0) : monopoleTarget w0 w1 ≠ 0 :=
  mt (monopoleTarget_eq_zero_iff w0 w1).mp h

/-- Definitional bridge to `SpineOrganismBridge.mute_home_iff_bond_max` (already registered as a
`.rooted` node in `SpineOrganismBridge.lean`; intentionally not double-registered here):
`monopoleTarget (w 0) (w 1) = 0` iff the internal bond energy at fixed unit coupling `K = 1`
(`pairBond 1`) equals `registerPower w / 2` (bounded above by `registerPower w / 2` via
`SpineOrganismBridge.monopole_normSq_eq_spine`). -/
theorem monopoleTarget_mute_iff_bond_max (w : Fin 2 → ℂ) :
    monopoleTarget (w 0) (w 1) = 0 ↔ cartesianEnergy (pairBond 1) w = registerPower w / 2 :=
  mute_home_iff_bond_max w

/-! ### 3B. `unit0_phasor`: `w0` -/

/-- Unit-0 phasor bell target: `w0`. -/
def unit0PhasorTarget (w0 _w1 : ℂ) : ℂ := w0

theorem unit0PhasorTarget_continuous : Continuous (fun p : ℂ × ℂ => unit0PhasorTarget p.1 p.2) :=
  continuous_fst

theorem unit0PhasorTarget_phaseEquivariant : PhaseEquivariant unit0PhasorTarget := by
  intro φ w0 w1
  rfl

theorem unit0PhasorTarget_not_unitSymmetric : ¬ UnitSymmetric unit0PhasorTarget := by
  intro hsym
  have h := hsym 1 0
  simp [unit0PhasorTarget] at h

theorem unit0PhasorTarget_eq_zero_iff (w0 w1 : ℂ) : unit0PhasorTarget w0 w1 = 0 ↔ w0 = 0 :=
  Iff.rfl

/-- Under the explicit assumption of positive unit-0 power share `r₀ = ‖w0‖² / (‖w0‖² + ‖w1‖²) > 0`
(taken as a hypothesis here, not proved empirically in Lean), `unit0PhasorTarget` is nonvanishing. -/
theorem unit0PhasorTarget_ne_zero_of_pos_share {w0 w1 : ℂ}
    (hr0 : 0 < ‖w0‖ ^ 2 / (‖w0‖ ^ 2 + ‖w1‖ ^ 2)) :
    unit0PhasorTarget w0 w1 ≠ 0 := by
  intro hz
  have h0 : w0 = 0 := hz
  simp [h0] at hr0

/-- Exact norm of the equal-amplitude monopole sum `w0 + e^{iδ} w0` for `δ ∈ (-π, π)`:
`‖w0 + e^{iδ} w0‖ = 2 * ‖w0‖ * cos(δ / 2)`. -/
theorem norm_monopole_of_phase_offset {w0 w1 : ℂ} {δ : ℝ}
    (hw1 : w1 = Complex.exp ((δ : ℂ) * Complex.I) * w0)
    (hδ : δ ∈ Set.Ioo (-Real.pi) Real.pi) :
    ‖w0 + w1‖ = 2 * ‖w0‖ * Real.cos (δ / 2) := by
  have hcos_pos : 0 < Real.cos (δ / 2) :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [hδ.1], by linarith [hδ.2]⟩
  have hfactor : w0 + w1 = (1 + Complex.exp ((δ : ℂ) * Complex.I)) * w0 := by
    rw [hw1]; ring
  have h1exp : 1 + Complex.exp ((δ : ℂ) * Complex.I)
      = ((2 * Real.cos (δ / 2) : ℝ) : ℂ) * Complex.exp (((δ / 2 : ℝ) : ℂ) * Complex.I) := by
    apply Complex.ext
    · simp only [Complex.add_re, Complex.one_re, Complex.exp_ofReal_mul_I_re, Complex.mul_re,
        Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
      have hdouble : Real.cos δ = 2 * Real.cos (δ / 2) ^ 2 - 1 := by
        have h := Real.cos_two_mul (δ / 2)
        have h2 : 2 * (δ / 2) = δ := by ring
        rw [h2] at h
        exact h
      rw [hdouble]
      ring
    · simp only [Complex.add_im, Complex.one_im, Complex.exp_ofReal_mul_I_im, zero_add,
        Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, zero_mul, add_zero]
      have hdouble : Real.sin δ = 2 * Real.sin (δ / 2) * Real.cos (δ / 2) := by
        have h := Real.sin_two_mul (δ / 2)
        have h2 : 2 * (δ / 2) = δ := by ring
        rw [h2] at h
        exact h
      rw [hdouble]
      ring
  rw [hfactor, h1exp, norm_mul, norm_mul, Complex.norm_real, Real.norm_eq_abs,
    abs_of_pos (by linarith), Complex.norm_exp_ofReal_mul_I, mul_one]
  ring

theorem monopole_ne_zero_of_phase_offset {w0 w1 : ℂ} {δ : ℝ} (hw0 : w0 ≠ 0)
    (hw1 : w1 = Complex.exp ((δ : ℂ) * Complex.I) * w0)
    (hδ : δ ∈ Set.Ioo (-Real.pi) Real.pi) :
    w0 + w1 ≠ 0 := by
  have hcos_pos : 0 < Real.cos (δ / 2) :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [hδ.1], by linarith [hδ.2]⟩
  have hn := norm_monopole_of_phase_offset hw1 hδ
  have hpos : 0 < ‖w0 + w1‖ := by
    rw [hn]
    exact mul_pos (mul_pos two_pos (norm_pos_iff.mpr hw0)) hcos_pos
  exact norm_ne_zero_iff.mp hpos.ne'

/-- **EXACT `δ/2` PHASE OFFSET BETWEEN `unit0_phasor` AND `monopole` (`d397`).**
For equal-amplitude states `w1 = e^{iδ} w0` (`w0 ≠ 0`, `δ ∈ (-π, π)`), the real inner product of
the unit-normalized `unit0_phasor` direction `w0 / ‖w0‖` with the unit-normalized `monopole`
direction `(w0 + w1) / ‖w0 + w1‖` equals `cos(δ / 2)` identically. -/
theorem unit0_monopole_phase_alignment_cos {w0 w1 : ℂ} {δ : ℝ} (hw0 : w0 ≠ 0)
    (hw1 : w1 = Complex.exp ((δ : ℂ) * Complex.I) * w0)
    (hδ : δ ∈ Set.Ioo (-Real.pi) Real.pi) :
    ((w0 / (‖w0‖ : ℂ)) * (starRingEnd ℂ) ((w0 + w1) / (‖w0 + w1‖ : ℂ))).re = Real.cos (δ / 2) := by
  have hcos_pos : 0 < Real.cos (δ / 2) :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [hδ.1], by linarith [hδ.2]⟩
  have hn0 : ‖w0‖ ≠ 0 := norm_ne_zero_iff.mpr hw0
  have hn0C : (‖w0‖ : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hn0
  have hcosC : (Real.cos (δ / 2) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hcos_pos.ne'
  have hsum_norm : ‖w0 + w1‖ = 2 * ‖w0‖ * Real.cos (δ / 2) := norm_monopole_of_phase_offset hw1 hδ
  have h1exp : 1 + Complex.exp ((δ : ℂ) * Complex.I)
      = ((2 * Real.cos (δ / 2) : ℝ) : ℂ) * Complex.exp (((δ / 2 : ℝ) : ℂ) * Complex.I) := by
    apply Complex.ext
    · simp only [Complex.add_re, Complex.one_re, Complex.exp_ofReal_mul_I_re, Complex.mul_re,
        Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
      have hdouble : Real.cos δ = 2 * Real.cos (δ / 2) ^ 2 - 1 := by
        have h := Real.cos_two_mul (δ / 2)
        have h2 : 2 * (δ / 2) = δ := by ring
        rw [h2] at h; exact h
      rw [hdouble]; ring
    · simp only [Complex.add_im, Complex.one_im, Complex.exp_ofReal_mul_I_im, zero_add,
        Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, zero_mul, add_zero]
      have hdouble : Real.sin δ = 2 * Real.sin (δ / 2) * Real.cos (δ / 2) := by
        have h := Real.sin_two_mul (δ / 2)
        have h2 : 2 * (δ / 2) = δ := by ring
        rw [h2] at h; exact h
      rw [hdouble]; ring
  have hmon : (w0 + w1) / (‖w0 + w1‖ : ℂ)
      = Complex.exp (((δ / 2 : ℝ) : ℂ) * Complex.I) * (w0 / (‖w0‖ : ℂ)) := by
    have hfactor : w0 + w1 = (1 + Complex.exp ((δ : ℂ) * Complex.I)) * w0 := by rw [hw1]; ring
    rw [hsum_norm, hfactor, h1exp, Complex.ofReal_mul, Complex.ofReal_mul, Complex.ofReal_mul]
    field_simp [hn0C, hcosC]
  rw [hmon, map_mul]
  have hconj_exp : (starRingEnd ℂ) (Complex.exp (((δ / 2 : ℝ) : ℂ) * Complex.I))
      = Complex.exp (-(((δ / 2 : ℝ) : ℂ) * Complex.I)) := by
    rw [← Complex.exp_conj]
    simp only [map_mul, Complex.conj_ofReal, Complex.conj_I, mul_neg]
  have hunit : (w0 / (‖w0‖ : ℂ)) * (starRingEnd ℂ) (w0 / (‖w0‖ : ℂ)) = 1 := by
    have hnw : ‖w0 / (‖w0‖ : ℂ)‖ = 1 := by
      rw [norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _), div_self hn0]
    exact complex_mul_conj_eq_one_of_norm_eq_one hnw
  have hprod : (w0 / (‖w0‖ : ℂ))
      * ((starRingEnd ℂ) (Complex.exp (((δ / 2 : ℝ) : ℂ) * Complex.I)) * (starRingEnd ℂ) (w0 / (‖w0‖ : ℂ)))
      = Complex.exp (-(((δ / 2 : ℝ) : ℂ) * Complex.I)) := by
    calc
      (w0 / (‖w0‖ : ℂ))
          * ((starRingEnd ℂ) (Complex.exp (((δ / 2 : ℝ) : ℂ) * Complex.I)) * (starRingEnd ℂ) (w0 / (‖w0‖ : ℂ)))
          = (starRingEnd ℂ) (Complex.exp (((δ / 2 : ℝ) : ℂ) * Complex.I))
            * ((w0 / (‖w0‖ : ℂ)) * (starRingEnd ℂ) (w0 / (‖w0‖ : ℂ))) := by ring
      _ = Complex.exp (-(((δ / 2 : ℝ) : ℂ) * Complex.I)) := by rw [hunit, mul_one, hconj_exp]
  rw [hprod]
  have hneg : -(((δ / 2 : ℝ) : ℂ) * Complex.I) = (((-(δ / 2) : ℝ) : ℂ) * Complex.I) := by
    push_cast; ring
  rw [hneg, Complex.exp_ofReal_mul_I_re, Real.cos_neg]

/-- Equivalent `sin(|δ - π| / 2)` form for `δ ∈ [0, π)` (matching `d397` mute-band distance `|δ - π|`). -/
theorem unit0_monopole_phase_alignment_sin {w0 w1 : ℂ} {δ : ℝ} (hw0 : w0 ≠ 0)
    (hw1 : w1 = Complex.exp ((δ : ℂ) * Complex.I) * w0)
    (hδ : δ ∈ Set.Ico (0 : ℝ) Real.pi) :
    ((w0 / (‖w0‖ : ℂ)) * (starRingEnd ℂ) ((w0 + w1) / (‖w0 + w1‖ : ℂ))).re
      = Real.sin (|δ - Real.pi| / 2) := by
  have hIoo : δ ∈ Set.Ioo (-Real.pi) Real.pi := ⟨by linarith [Real.pi_pos, hδ.1], hδ.2⟩
  rw [unit0_monopole_phase_alignment_cos hw0 hw1 hIoo]
  have habs : |δ - Real.pi| = Real.pi - δ := by
    rw [abs_of_neg (by linarith [hδ.2])]
    ring
  rw [habs]
  have harg : (Real.pi - δ) / 2 = Real.pi / 2 - δ / 2 := by ring
  rw [harg, Real.sin_pi_div_two_sub]

/-! ### 3C. `power_ceiling`: `√(‖w0‖² + ‖w1‖²)` -/

/-- Power-ceiling bell target: `((√(‖w0‖² + ‖w1‖²) : ℝ) : ℂ)` (real, nonnegative, phase-free). -/
noncomputable def powerCeilingTarget (w0 w1 : ℂ) : ℂ :=
  ((Real.sqrt (‖w0‖ ^ 2 + ‖w1‖ ^ 2) : ℝ) : ℂ)

theorem powerCeilingTarget_continuous :
    Continuous (fun p : ℂ × ℂ => powerCeilingTarget p.1 p.2) :=
  Complex.continuous_ofReal.comp
    (Real.continuous_sqrt.comp ((continuous_norm.comp continuous_fst).pow 2 |>.add
      ((continuous_norm.comp continuous_snd).pow 2)))

theorem powerCeilingTarget_unitSymmetric : UnitSymmetric powerCeilingTarget := by
  intro w0 w1
  unfold powerCeilingTarget
  rw [add_comm]

theorem powerCeilingTarget_phaseInvariant : PhaseInvariant powerCeilingTarget := by
  intro φ w0 w1
  simp only [powerCeilingTarget, norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul]

/-- `powerCeilingTarget` equals `(r : ℂ)` and is strictly nonvanishing everywhere on `S³(r)` (`r > 0`). -/
theorem powerCeilingTarget_ne_zero_on_S3 {r : ℝ} (hr : 0 < r) {w0 w1 : ℂ}
    (hmem : (w0, w1) ∈ litSphere r) :
    powerCeilingTarget w0 w1 = (r : ℂ) ∧ powerCeilingTarget w0 w1 ≠ 0 := by
  have hval : powerCeilingTarget w0 w1 = (r : ℂ) := by
    unfold powerCeilingTarget
    have hEq : ‖w0‖ ^ 2 + ‖w1‖ ^ 2 = r ^ 2 := hmem
    rw [hEq, Real.sqrt_sq hr.le]
  exact ⟨hval, by rw [hval]; exact Complex.ofReal_ne_zero.mpr hr.ne'⟩

/-- `powerCeilingTarget` is NOT global-phase equivariant on `S³(r)` for any `r > 0`. -/
theorem powerCeilingTarget_not_phaseEquivariant_on_S3 {r : ℝ} (hr : 0 < r) :
    ¬ PhaseEquivariantOn (litSphere r) powerCeilingTarget := by
  intro heq
  have hmem : ((r : ℂ), (0 : ℂ)) ∈ litSphere r := by
    show ‖(r : ℂ)‖ ^ 2 + ‖(0 : ℂ)‖ ^ 2 = r ^ 2
    simp [abs_of_pos hr]
  have hneg := phaseEquivariantOn_neg heq hmem
  have hinv : powerCeilingTarget (-(r : ℂ)) (-(0 : ℂ)) = powerCeilingTarget (r : ℂ) 0 := by
    have hpi := powerCeilingTarget_phaseInvariant Real.pi (r : ℂ) 0
    simpa [Complex.exp_pi_mul_I] using hpi
  have hval := (powerCeilingTarget_ne_zero_on_S3 hr hmem).1
  rw [hinv, hval] at hneg
  have h2r : (2 * r : ℝ) = 0 := by
    have hre := congrArg Complex.re hneg
    simp at hre
    linarith
  linarith

theorem powerCeilingTarget_not_phaseEquivariant : ¬ PhaseEquivariant powerCeilingTarget := by
  intro heq
  exact powerCeilingTarget_not_phaseEquivariant_on_S3 one_pos (fun φ w0 w1 _ => heq φ w0 w1)

/-! ## Registered nodes -/

def node_symmetric_odd_vanishes_antiphase : NodeMeta :=
  { decl := ``symmetric_odd_vanishes_antiphase, rung := 0, kind := .proven, root := .mathematics,
    title := "ALGEBRAIC SYMMETRY-FORCED MUTE SET: every unit-symmetric, π-phase-odd bell target f : ℂ × ℂ → ℂ vanishes identically on the anti-phase diagonal f(w, −w) = 0 (zero continuity needed)",
    paper := "HopfBellObstruction.lean; d397 mute-home audit §4" }

def node_no_continuous_nonvanishing_phase_equivariant_on_S3 : NodeMeta :=
  { decl := ``no_continuous_nonvanishing_phase_equivariant_on_S3, rung := 0, kind := .proven, root := .mathematics,
    title := "HOPF-FIBRATION BELL OBSTRUCTION ON S³(r): for every r > 0, every continuous U(1) global-phase equivariant map f : S³(r) → ℂ vanishes at some point on S³(r) (no unit-symmetry assumed)",
    paper := "HopfBellObstruction.lean; d397 mute-home audit §4" }

def node_no_continuous_nonvanishing_phase_equivariant_on_lit_region : NodeMeta :=
  { decl := ``no_continuous_nonvanishing_phase_equivariant_on_lit_region, rung := 0, kind := .proven, root := .mathematics,
    title := "LIT-REGION HOPF BELL OBSTRUCTION: for every threshold θ, every continuous U(1) phase-equivariant bell target on {‖w0‖² + ‖w1‖² > θ} vanishes at some state with ‖w0‖² + ‖w1‖² > max θ 0 (ruling out the unlit origin when θ < 0)",
    paper := "HopfBellObstruction.lean; d397 mute-home audit §4" }

def node_unit0_monopole_phase_alignment_cos : NodeMeta :=
  { decl := ``unit0_monopole_phase_alignment_cos, rung := 0, kind := .proven, root := .mathematics,
    title := "UNIT0–MONOPOLE δ/2 PHASE OFFSET (COS FORM): for equal-amplitude w1 = e^{iδ} w0 (w0 ≠ 0, δ ∈ (−π, π)), Re((w0/‖w0‖) · conj((w0+w1)/‖w0+w1‖)) = cos(δ/2)",
    paper := "HopfBellObstruction.lean; d397 mute-home audit §4" }

def node_unit0_monopole_phase_alignment_sin : NodeMeta :=
  { decl := ``unit0_monopole_phase_alignment_sin, rung := 0, kind := .proven, root := .mathematics,
    title := "UNIT0–MONOPOLE δ/2 PHASE OFFSET (SIN FORM): for equal-amplitude w1 = e^{iδ} w0 (w0 ≠ 0, δ ∈ [0, π)), Re((w0/‖w0‖) · conj((w0+w1)/‖w0+w1‖)) = sin(|δ − π|/2)",
    paper := "HopfBellObstruction.lean; d397 mute-home audit §4" }

def node_powerCeilingTarget_ne_zero_on_S3 : NodeMeta :=
  { decl := ``powerCeilingTarget_ne_zero_on_S3, rung := 0, kind := .proven, root := .mathematics,
    title := "POWER-CEILING NONVANISHING ON S³(r): for every r > 0 and (w0, w1) ∈ S³(r), powerCeilingTarget w0 w1 = (r : ℂ) and is nonzero",
    paper := "HopfBellObstruction.lean; d397 mute-home audit §4" }

def node_powerCeilingTarget_not_phaseEquivariant_on_S3 : NodeMeta :=
  { decl := ``powerCeilingTarget_not_phaseEquivariant_on_S3, rung := 0, kind := .proven, root := .mathematics,
    title := "POWER-CEILING NON-EQUIVARIANCE ON S³(r): for every r > 0, powerCeilingTarget √(‖w0‖² + ‖w1‖²) is NOT U(1) global-phase equivariant on S³(r)",
    paper := "HopfBellObstruction.lean; d397 mute-home audit §4" }

end Foundation.Rung0.HopfBellObstruction
