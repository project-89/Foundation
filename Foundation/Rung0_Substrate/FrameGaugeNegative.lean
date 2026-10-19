/-
Rung 0 (substrate) — WHY THE FRAME SECTOR AND GAUGE STRUCTURE DO NOT ADD ASSOCIATIVE CAPACITY OR NEAR-COPY SEPARATION.

Research question (Michael, 2026-10-18: "look into the frame sector with gauge work to see if we can add more capacity";
research_night/frame, v15/DESIGN.md 9.5). The verdict was negative at matched parameters: SU(2) units hold fewer
patterns than U(1) (43 vs 25), near-copy retention ties or loses, and gauge structure is not a separate memory
resource. This file kernel-checks the algebra behind that verdict (statements by the frame research agent,
LEAN_STATEMENTS.md, checked numerically to 3.6e-15 before formalization).

WHAT IS PROVEN (Mathlib + Spine + SpineSU2 + SpineGauge + MotherPrimitive):
* L1 `lift_preserves_overlap`, `lift_preserves_overlap_left`, `lift_preserves_gram`: lifting U(1) cues into SU(2)
  frames by a fixed unit quaternion per site keeps every real overlap cos(θ − θ'). A near-copy stays a near-copy:
  no isometric frame lift can separate cues that the U(1) phases do not separate.
* L2 `crosstalk_gain_complex`, `crosstalk_gain_quaternion`, `mixture_fixed_point`: averaged over a basis with
  isotropic second moment, normalizing a unit passes on the fraction 1 − 1/D of its crosstalk (1/2 for ℂ, 3/4 for
  ℍ), so a second stored pattern's overlap settles at D·O₀ (`mixture_fixed_point` with γ = 1 − 1/D): frames MIX
  memories more (measured: 2.000 and 3.995; Hebbian capacity ~4× lower).
* L3 `complexTwist_singlePattern`: the bond connection of ONE stored phase pattern (a Hebbian or single-target EP
  coupling) is pure gauge, so it has zero holonomy on every closed walk (`singlePattern_holonomy_zero`): a single
  memory carries no curvature; curvature appears only when patterns are superposed, and it is their crosstalk.
* L5 `vmLogLik_eq_key`, `vmLogLik_sub`: the W1 world's Bayes statistic between an old cue and its near-copy (von
  Mises noise) is the real part of a first-order U(1) key product, i.e. what a register's key computes: no frame or
  gauge recoding can beat it per presentation (the measured limit 0.960).

SCOPE: algebraic identities; the capacity counts and the 0.960 limit are numerical receipts (research_night/frame).
The isotropic-family and Haar forms of L2 are not stated (they need sphere integration).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.SpineGauge

namespace Foundation.Rung0.FrameGaugeNegative

open Foundation.Rung0 Foundation.Rung0.Spine Foundation.Rung0.SpineSU2 Foundation.Rung0.SpineGauge Foundation.Meta
open scoped Quaternion RealInnerProductSpace ComplexConjugate

/-! ## L1: frame lifts keep every overlap -/

/-- Right multiplication by a unit quaternion is an isometry of the real inner product. -/
theorem inner_mul_right_unit (x y h : ℍ) (hh : Quaternion.normSq h = 1) : ⟪x * h, y * h⟫ = ⟪x, y⟫ := by
  rw [Quaternion.inner_def, Quaternion.inner_def, star_mul,
    show x * h * (star h * star y) = x * (h * star h) * star y by noncomm_ring,
    Quaternion.self_mul_star, hh]
  simp

/-- **L1.** Lifting two U(1) cue values into SU(2) by the same unit frame `h` keeps their overlap `cos(a − b)`. -/
theorem lift_preserves_overlap (h : ℍ) (hh : Quaternion.normSq h = 1) (a b : Real.Angle) :
    ⟪u1Quat a * h, u1Quat b * h⟫ = Real.Angle.cos (a - b) := by
  rw [inner_mul_right_unit _ _ _ hh, inner_u1Quat]

/-- **L1 (patterns).** The real Gram entry of two lifted patterns is the U(1) one. -/
theorem lift_preserves_gram {n : ℕ} (h : Fin n → ℍ) (hh : ∀ i, Quaternion.normSq (h i) = 1)
    (θ θ' : Fin n → Real.Angle) :
    ∑ i, ⟪u1Quat (θ i) * h i, u1Quat (θ' i) * h i⟫ = ∑ i, Real.Angle.cos (θ i - θ' i) :=
  Finset.sum_congr rfl (fun i _ => lift_preserves_overlap (h i) (hh i) (θ i) (θ' i))

/-! ## L2: normalization passes on 1 − 1/D of the crosstalk -/

/-- **L2 (D = 2).** Over the basis {1, i} of ℂ the tangent parts of `m` average to `m/2`. -/
theorem crosstalk_gain_complex (m : ℂ) :
    (1 / 2 : ℂ) * (conj 1 * (1 * m - ((1 * m).re : ℂ)) + conj Complex.I * (Complex.I * m - ((Complex.I * m).re : ℂ)))
      = (1 / 2 : ℂ) * m := by
  apply Complex.ext <;> simp [Complex.mul_re, Complex.mul_im]

/-- **L2 (fixed point).** If the overlap obeys `M = O + γ M` with `γ ≠ 1`, then `M = (1 − γ)⁻¹ O`: γ = 1/2 gives
`2 O` (U(1)), γ = 3/4 gives `4 O` (SU(2)). -/
theorem mixture_fixed_point {E : Type*} [AddCommGroup E] [Module ℝ E] {γ : ℝ} (hγ : γ ≠ 1) {O M : E}
    (h : M = O + γ • M) : M = (1 - γ)⁻¹ • O := by
  have h1 : (1 - γ) • M = O := by
    rw [sub_smul, one_smul, sub_eq_iff_eq_add]
    exact h
  have hne : (1 - γ) ≠ 0 := sub_ne_zero.mpr hγ.symm
  rw [← h1, smul_smul, inv_mul_cancel₀ hne, one_smul]

/-! ## L3: one stored pattern is a flat connection -/

/-- One stored phase pattern θ with positive bond strengths: `C_ij = c_ij e^{iθ_i} conj(e^{iθ_j})`, zero diagonal (a
Hebbian coupling, or EP writes toward one pattern). -/
noncomputable def singlePatternCoupling {n : ℕ} (c : Fin n → Fin n → ℝ) (θ : Fin n → ℝ) : Fin n → Fin n → ℂ :=
  fun i j => if i = j then 0 else (c i j : ℂ) * Complex.exp (θ i * Complex.I) * conj (Complex.exp (θ j * Complex.I))

theorem arg_exp_coe (t : ℝ) : ((Complex.exp (t * Complex.I)).arg : Real.Angle) = (t : Real.Angle) := by
  rw [Complex.arg_exp_mul_I, Real.Angle.coe_toIocMod]

/-- **L3.** The bond connection of a single stored pattern is pure gauge. -/
theorem complexTwist_singlePattern {n : ℕ} (c : Fin n → Fin n → ℝ) (hc : ∀ i j, i ≠ j → 0 < c i j)
    (θ : Fin n → ℝ) :
    complexTwist (singlePatternCoupling c θ) = pureGauge (fun i => (θ i : Real.Angle)) := by
  funext i j
  unfold complexTwist singlePatternCoupling pureGauge
  by_cases hij : i = j
  · subst hij; simp
  · rw [if_neg hij]
    have he : (c i j : ℂ) * Complex.exp (θ i * Complex.I) * conj (Complex.exp (θ j * Complex.I))
        = (c i j : ℂ) * Complex.exp (((θ i - θ j : ℝ) : ℂ) * Complex.I) := by
      rw [← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I, mul_assoc, ← Complex.exp_add]
      congr 2; push_cast; ring
    rw [he, Complex.arg_real_mul _ (hc i j hij), arg_exp_coe, Real.Angle.coe_sub]

/-- A single stored pattern has zero holonomy on every closed walk. -/
theorem singlePattern_holonomy_zero {n : ℕ} (c : Fin n → Fin n → ℝ) (hc : ∀ i j, i ≠ j → 0 < c i j)
    (θ : Fin n → ℝ) (v : ℕ → Fin n) (m : ℕ) (hclosed : v m = v 0) :
    holonomy (complexTwist (singlePatternCoupling c θ)) v m = 0 := by
  rw [complexTwist_singlePattern c hc θ]
  exact holonomy_pureGauge _ v m hclosed

/-! ## L5: the W1 Bayes statistic is a first-order U(1) key -/

/-- The von Mises log-likelihood of template `c` for presented phases `x` on the visible sites `V` (concentration κ),
without the template-independent normalizer. -/
noncomputable def vmLogLik {n : ℕ} (κ : ℝ) (V : Finset (Fin n)) (x c : Fin n → ℝ) : ℝ :=
  κ * ∑ k ∈ V, Real.cos (x k - c k)

/-- **L5.** It is the real part of a key product, first order in the presented phasors. -/
theorem vmLogLik_eq_key {n : ℕ} (κ : ℝ) (V : Finset (Fin n)) (x c : Fin n → ℝ) :
    vmLogLik κ V x c
      = κ * (∑ k ∈ V, Complex.exp (x k * Complex.I) * conj (Complex.exp (c k * Complex.I))).re := by
  unfold vmLogLik
  congr 1
  rw [Complex.re_sum]
  refine Finset.sum_congr rfl (fun k _ => ?_)
  rw [← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I, ← Complex.exp_add,
    show (x k : ℂ) * Complex.I + (c k : ℂ) * -Complex.I = ((x k - c k : ℝ) : ℂ) * Complex.I by push_cast; ring,
    Complex.exp_ofReal_mul_I_re]

/-- **L5 (the decision).** The log-likelihood ratio of two templates is one key with weights
`conj(e^{ia} − e^{is})`. -/
theorem vmLogLik_sub {n : ℕ} (κ : ℝ) (V : Finset (Fin n)) (x a s : Fin n → ℝ) :
    vmLogLik κ V x a - vmLogLik κ V x s
      = κ * (∑ k ∈ V, Complex.exp (x k * Complex.I)
              * conj (Complex.exp (a k * Complex.I) - Complex.exp (s k * Complex.I))).re := by
  rw [vmLogLik_eq_key, vmLogLik_eq_key, ← mul_sub, ← Complex.sub_re, ← Finset.sum_sub_distrib]
  congr 3
  funext k
  rw [map_sub, mul_sub]

/-! ## Registered nodes -/

def node_lift_preserves_overlap : NodeMeta :=
  { decl := ``lift_preserves_overlap, rung := 0, kind := .proven, root := .mathematics,
    title := "FRAME LIFTS KEEP OVERLAPS: lifting U(1) cues into SU(2) frames by a unit quaternion keeps every real overlap cos(a - b); a near-copy stays a near-copy",
    paper := "FrameGaugeNegative.lean; SpineSU2.inner_u1Quat; research_night/frame; v15/DESIGN.md 9.5" }

def node_lift_preserves_gram : NodeMeta :=
  { decl := ``lift_preserves_gram, rung := 0, kind := .proven, root := .mathematics,
    title := "The real Gram entry of two frame-lifted patterns equals the U(1) one",
    paper := "FrameGaugeNegative.lean" }

def node_crosstalk_gain_complex : NodeMeta :=
  { decl := ``crosstalk_gain_complex, rung := 0, kind := .proven, root := .mathematics,
    title := "Normalizing a U(1) unit passes on 1/2 of its crosstalk (basis average of tangent parts)",
    paper := "FrameGaugeNegative.lean; research_night/frame check_mixture_gain.py" }

def node_mixture_fixed_point : NodeMeta :=
  { decl := ``mixture_fixed_point, rung := 0, kind := .proven, root := .mathematics,
    title := "A second pattern's overlap obeying M = O + gamma M settles at O/(1 - gamma): D O for units on S^(D-1) (2 for U(1), 4 for SU(2))",
    paper := "FrameGaugeNegative.lean; research_night/frame (measured 2.000 / 3.995)" }

def node_complexTwist_singlePattern : NodeMeta :=
  { decl := ``complexTwist_singlePattern, rung := 0, kind := .proven, root := .rooted,
    title := "ONE STORED MEMORY IS PURE GAUGE: the bond connection of a single stored phase pattern is pureGauge(theta)",
    paper := "FrameGaugeNegative.lean; SpineGauge.pureGauge; research_night/frame" }

def node_singlePattern_holonomy_zero : NodeMeta :=
  { decl := ``singlePattern_holonomy_zero, rung := 0, kind := .proven, root := .rooted,
    title := "A single stored pattern has zero holonomy on every closed walk: curvature (frustration) appears only when memories are superposed",
    paper := "FrameGaugeNegative.lean; SpineGauge.holonomy_pureGauge" }

def node_vmLogLik_eq_key : NodeMeta :=
  { decl := ``vmLogLik_eq_key, rung := 0, kind := .proven, root := .mathematics,
    title := "THE W1 BAYES STATISTIC IS A U(1) KEY: the von Mises log-likelihood of a template is the real part of a first-order key product",
    paper := "FrameGaugeNegative.lean; research_night/frame bayes_limit.py (0.960)" }

def node_vmLogLik_sub : NodeMeta :=
  { decl := ``vmLogLik_sub, rung := 0, kind := .proven, root := .mathematics,
    title := "The old-cue vs near-copy log-likelihood ratio is one key with weights conj(e^{ia} - e^{is})",
    paper := "FrameGaugeNegative.lean" }

end Foundation.Rung0.FrameGaugeNegative
