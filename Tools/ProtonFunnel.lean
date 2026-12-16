/-
Single-contact geometry at a given instant of a living lattice. Optimizing a
proton direction separately for each contact gives an upper bound for each
alignment. Different contacts need not share a maximizing direction.
The final ordering test is conditional on an energy model and error bounds.
It makes no assertion about measured scores or the trajectory of CLR.
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Arg
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

set_option autoImplicit false
noncomputable section
namespace ProtonFunnel
open Real Set Filter

/-- The azimuth is represented by its unit pair (cos θ, sin θ). -/
def alignment (a b c x y : ℝ) : ℝ := a + b * x + c * y

def envelope (a b c : ℝ) : ℝ := a + √(b ^ 2 + c ^ 2)

section Cone
variable {x y : ℝ}

theorem pinned_le (a b c : ℝ) (h : x ^ 2 + y ^ 2 = 1) :
    alignment a b c x y ≤ envelope a b c := by
  have hs : (b * x + c * y) ^ 2 ≤ b ^ 2 + c ^ 2 := by
    nlinarith only [congrArg (fun z => (b ^ 2 + c ^ 2) * z) h, sq_nonneg (b * y - c * x)]
  unfold alignment envelope
  rw [add_assoc]
  exact add_le_add_right (le_sqrt_of_sq_le hs) _

/-- Equality includes the zero transverse component, where every azimuth ties. -/
theorem pinned_eq_iff (a b c : ℝ) (h : x ^ 2 + y ^ 2 = 1) :
    alignment a b c x y = envelope a b c ↔
      √(b ^ 2 + c ^ 2) * x = b ∧ √(b ^ 2 + c ^ 2) * y = c := by
  let r := √(b ^ 2 + c ^ 2)
  have hr : r ^ 2 = b ^ 2 + c ^ 2 := sq_sqrt (by positivity)
  unfold alignment envelope
  constructor
  · intro he
    have hd : b * x + c * y = r := by unfold r; linarith only [he]
    have hz : (r * x - b) ^ 2 + (r * y - c) ^ 2 = 0 := by
      nlinarith only [hr, congrArg (fun z => r ^ 2 * z) h, congrArg (fun z => r * z) hd]
    rw [add_eq_zero_iff_of_nonneg (sq_nonneg _) (sq_nonneg _),
      sq_eq_zero_iff, sq_eq_zero_iff, sub_eq_zero, sub_eq_zero] at hz
    exact hz
  · rintro ⟨hx, hy⟩
    nlinarith only [congrArg (fun z => √(b ^ 2 + c ^ 2) * z) h, congrArg (fun z => z * x) hx,
      congrArg (fun z => z * y) hy]

theorem pinned_lt (a b c : ℝ) (h : x ^ 2 + y ^ 2 = 1)
    (miss : ¬ (√(b ^ 2 + c ^ 2) * x = b ∧ √(b ^ 2 + c ^ 2) * y = c)) :
    alignment a b c x y < envelope a b c :=
  lt_of_le_of_ne (pinned_le a b c h) (mt (pinned_eq_iff a b c h).mp miss)

/-- The upper bound is attained by an actual angle, including at b = c = 0. -/
theorem cone_maximum (a b c : ℝ) :
    IsGreatest (range fun θ => alignment a b c (cos θ) (sin θ)) (envelope a b c) := by
  let z : ℂ := ⟨b, c⟩
  have hn : √(b ^ 2 + c ^ 2) = ‖z‖ := by
    simp [Complex.norm_def, Complex.normSq_apply, z, sq]
  constructor
  · refine ⟨z.arg, (pinned_eq_iff a b c (cos_sq_add_sin_sq z.arg)).mpr ?_⟩
    rw [hn]
    exact ⟨Complex.norm_mul_cos_arg z, Complex.norm_mul_sin_arg z⟩
  · rintro _ ⟨θ, rfl⟩
    exact pinned_le a b c (cos_sq_add_sin_sq θ)

theorem continuous_envelope : Continuous (fun p : ℝ × ℝ × ℝ => envelope p.1 p.2.1 p.2.2) := by
  unfold envelope
  fun_prop

end Cone

def clip (x : ℝ) : ℝ := max 0 (min x 1)
def cubic (x : ℝ) : ℝ := 3 * x ^ 2 - 2 * x ^ 3
def smoothstep (x : ℝ) : ℝ := cubic (clip x)

section Gate
variable {x y : ℝ}

theorem smoothstep_low (h : x ≤ 0) : smoothstep x = 0 := by
  simp [smoothstep, cubic, clip, max_eq_left ((min_le_left x 1).trans h)]

theorem smoothstep_high (h : 1 ≤ x) : smoothstep x = 1 := by
  norm_num [smoothstep, cubic, clip, min_eq_right h]

private theorem clip_eq (h : x ∈ Icc (0 : ℝ) 1) : clip x = x := by
  rw [clip, min_eq_left h.2, max_eq_right h.1]

theorem smoothstep_mid (h : x ∈ Icc (0 : ℝ) 1) :
    smoothstep x = 3 * x ^ 2 - 2 * x ^ 3 := by
  rw [smoothstep, clip_eq h, cubic]

private theorem cubic_deriv (x : ℝ) : HasDerivAt cubic (6 * x * (1 - x)) x := by
  have d := hasDerivAt_id' x
  convert ((d.pow 2).const_mul 3).sub ((d.pow 3).const_mul 2) using 1
  norm_num
  ring

/-- Both joins have derivative zero. -/
theorem smoothstep_deriv (x : ℝ) :
    HasDerivAt smoothstep (6 * clip x * (1 - clip x)) x := by
  have low (h : x ≤ 0) :
      HasDerivWithinAt smoothstep (6 * clip x * (1 - clip x)) (Iic 0) x := by
    rw [clip, max_eq_left ((min_le_left x 1).trans h), mul_zero, zero_mul]
    exact (hasDerivWithinAt_const x (Iic 0) (0 : ℝ)).congr_of_mem
      (fun _ hy => smoothstep_low hy) h
  have high (h : 1 ≤ x) :
      HasDerivWithinAt smoothstep (6 * clip x * (1 - clip x)) (Ici 1) x := by
    rw [clip, min_eq_right h, max_eq_right zero_le_one, sub_self, mul_zero]
    exact (hasDerivWithinAt_const x (Ici 1) (1 : ℝ)).congr_of_mem
      (fun _ hy => smoothstep_high hy) h
  have mid (h : x ∈ Icc (0 : ℝ) 1) :
      HasDerivWithinAt smoothstep (6 * clip x * (1 - clip x)) (Icc 0 1) x := by
    rw [clip_eq h]
    exact (cubic_deriv x).hasDerivWithinAt.congr_of_mem (fun _ hy => smoothstep_mid hy) h
  rcases lt_trichotomy x 0 with hl | hl | hl
  · exact (low hl.le).hasDerivAt (Iic_mem_nhds hl)
  · subst x
    apply ((low le_rfl).union (mid ⟨le_rfl, zero_le_one⟩)).hasDerivAt
    rw [Iic_union_Icc_eq_Iic zero_le_one]
    exact Iic_mem_nhds zero_lt_one
  rcases lt_trichotomy x 1 with hu | hu | hu
  · exact (mid ⟨hl.le, hu.le⟩).hasDerivAt (Icc_mem_nhds hl hu)
  · subst x
    apply ((mid ⟨zero_le_one, le_rfl⟩).union (high le_rfl)).hasDerivAt
    rw [Icc_union_Ici_eq_Ici zero_le_one]
    exact Ici_mem_nhds zero_lt_one
  · exact (high hu.le).hasDerivAt (Ici_mem_nhds hu)

theorem smoothstep_c1 : ContDiff ℝ 1 smoothstep := by
  refine contDiff_one_iff_deriv.mpr ⟨fun x => (smoothstep_deriv x).differentiableAt, ?_⟩
  rw [show deriv smoothstep = fun x => 6 * clip x * (1 - clip x) from
    funext fun x => (smoothstep_deriv x).deriv]
  unfold clip
  fun_prop

private theorem cubic_strict : StrictMonoOn cubic (Icc (0 : ℝ) 1) := by
  refine strictMonoOn_of_deriv_pos (convex_Icc _ _) (fun x _ =>
    (cubic_deriv x).continuousAt.continuousWithinAt) ?_
  intro x hx
  rw [interior_Icc] at hx
  rw [(cubic_deriv x).deriv]
  exact mul_pos (mul_pos (by norm_num) hx.1) (sub_pos.mpr hx.2)

private theorem clip_mem (x : ℝ) : clip x ∈ Icc (0 : ℝ) 1 :=
  ⟨le_max_left _ _, max_le zero_le_one (min_le_right _ _)⟩

theorem smoothstep_mono : Monotone smoothstep := fun x y h =>
  cubic_strict.monotoneOn (clip_mem x) (clip_mem y) (max_le_max le_rfl (min_le_min h le_rfl))

theorem smoothstep_lt_iff : smoothstep x < smoothstep y ↔ x < y ∧ x < 1 ∧ 0 < y := by
  unfold smoothstep
  rw [cubic_strict.lt_iff_lt (clip_mem x) (clip_mem y)]
  simp only [clip, max_lt_iff, lt_max_iff, lt_min_iff, min_lt_iff]
  grind

/-- Normalized cosine with an upper saturation threshold above 0.35. -/
def gate (top x : ℝ) : ℝ := smoothstep ((x - 0.35) / (top - 0.35))

variable {top : ℝ}

theorem gate_mono (ht : 0.35 < top) : Monotone (gate top) := fun _ _ h =>
  smoothstep_mono (div_le_div_of_nonneg_right (sub_le_sub h le_rfl) (sub_nonneg.mpr ht.le))

theorem gate_lt_iff (ht : 0.35 < top) :
    gate top x < gate top y ↔ x < y ∧ x < top ∧ 0.35 < y := by
  have d := sub_pos.mpr ht
  unfold gate
  rw [smoothstep_lt_iff, div_lt_div_iff_of_pos_right d, div_lt_one d, div_pos_iff_of_pos_right d]
  constructor <;> rintro ⟨h, h', h''⟩ <;> exact ⟨by linarith, by linarith, by linarith⟩

theorem gate_c1 (top : ℝ) : ContDiff ℝ 1 (gate top) :=
  smoothstep_c1.comp ((contDiff_id.sub contDiff_const).div_const _)

theorem pinned_gate_le (a b c : ℝ) (h : x ^ 2 + y ^ 2 = 1) (ht : 0.35 < top) :
    gate top (alignment a b c x y) ≤ gate top (envelope a b c) :=
  gate_mono ht (pinned_le a b c h)

/-- A misaligned pin gives a strictly worse gated score exactly when neither
the low plateau nor the high plateau covers both scores. -/
theorem pinned_gate_lt_iff (a b c : ℝ) (h : x ^ 2 + y ^ 2 = 1) (ht : 0.35 < top) :
    gate top (alignment a b c x y) < gate top (envelope a b c) ↔
      ¬ (√(b ^ 2 + c ^ 2) * x = b ∧ √(b ^ 2 + c ^ 2) * y = c) ∧
        alignment a b c x y < top ∧ 0.35 < envelope a b c := by
  rw [gate_lt_iff ht, ← pinned_eq_iff a b c h]
  exact and_congr_left' (lt_iff_le_and_ne.trans (and_iff_right (pinned_le a b c h)))

end Gate

/-- t is the axial projection of a unit target in an orthonormal cone frame. -/
def rotor (t : ℝ) : ℝ := t / 3 + √8 / 3 * √(1 - t ^ 2)

theorem rotor_maximum {t u v : ℝ} (unit : t ^ 2 + u ^ 2 + v ^ 2 = 1) :
    IsGreatest (range fun θ =>
      alignment (t / 3) (√8 / 3 * u) (√8 / 3 * v) (cos θ) (sin θ)) (rotor t) := by
  have h : (√8 / 3 * u) ^ 2 + (√8 / 3 * v) ^ 2 = (√8 / 3) ^ 2 * (1 - t ^ 2) := by
    rw [mul_pow, mul_pow, ← mul_add, show u ^ 2 + v ^ 2 = 1 - t ^ 2 by linarith]
  have hm := cone_maximum (t / 3) (√8 / 3 * u) (√8 / 3 * v)
  rw [envelope, h, sqrt_mul (sq_nonneg _), sqrt_sq (by positivity)] at hm
  exact hm

theorem rotor_continuous : Continuous rotor := by
  unfold rotor
  fun_prop

private theorem axis_low {t : ℝ} (axis : t ^ 2 = 1) : rotor t < 0.35 := by
  rw [rotor, axis, sub_self, sqrt_zero, mul_zero, add_zero]
  nlinarith [sq_nonneg (t - 1)]

private theorem gate_zero {top x : ℝ} (ht : 0.35 < top) (h : x < 0.35) : gate top x = 0 :=
  smoothstep_low (div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h.le) (sub_nonneg.mpr ht.le))

theorem axis_gate {top t : ℝ} (ht : 0.35 < top) (axis : t ^ 2 = 1) :
    gate top (rotor t) = 0 :=
  gate_zero ht (axis_low axis)

/-- The raw square root may have a singular derivative at the axis. The
composite gate is locally zero there, so the full gated score is C¹. -/
theorem rotor_gate_c1 {top : ℝ} (ht : 0.35 < top) :
    ContDiff ℝ 1 (fun t => gate top (rotor t)) := by
  apply contDiff_iff_contDiffAt.mpr
  intro t
  by_cases h : t ^ 2 = 1
  · apply (contDiffAt_const (c := (0 : ℝ))).congr_of_eventuallyEq
    exact (rotor_continuous.continuousAt.eventually_lt continuousAt_const (axis_low h)).mono
      fun _ hu => gate_zero ht hu
  · have hs : ContDiffAt ℝ 1 (fun s : ℝ => √(1 - s ^ 2)) t := by
      apply ContDiffAt.sqrt
      · fun_prop
      · exact sub_ne_zero.mpr (Ne.symm h)
    have hr : ContDiffAt ℝ 1 rotor t := by
      unfold rotor
      exact (contDiffAt_id.div_const _).add (contDiffAt_const.mul hs)
    exact (gate_c1 top).contDiffAt.comp t hr

/-- If each score is within its own error bound of the same rising line,
a sufficiently wide distance gap strictly orders every such near/far pair.
The slope, bands and deviations must be justified independently. -/
theorem funnel_separation {slope offset near far d₁ d₂ E₁ E₂ ε₁ ε₂ : ℝ}
    (rising : 0 < slope) (h₁ : d₁ ≤ near) (h₂ : far ≤ d₂)
    (err₁ : |E₁ - (slope * d₁ + offset)| ≤ ε₁)
    (err₂ : |E₂ - (slope * d₂ + offset)| ≤ ε₂)
    (gap : ε₁ + ε₂ < slope * (far - near)) : E₁ < E₂ := by
  linarith only [(abs_le.mp err₁).2, (abs_le.mp err₂).1, gap,
    mul_le_mul_of_nonneg_left h₁ rising.le, mul_le_mul_of_nonneg_left h₂ rising.le]

#print axioms pinned_le
#print axioms pinned_eq_iff
#print axioms pinned_lt
#print axioms cone_maximum
#print axioms continuous_envelope
#print axioms smoothstep_low
#print axioms smoothstep_high
#print axioms smoothstep_mid
#print axioms smoothstep_deriv
#print axioms smoothstep_c1
#print axioms smoothstep_mono
#print axioms smoothstep_lt_iff
#print axioms gate_mono
#print axioms gate_lt_iff
#print axioms gate_c1
#print axioms pinned_gate_le
#print axioms pinned_gate_lt_iff
#print axioms rotor_maximum
#print axioms rotor_continuous
#print axioms axis_gate
#print axioms rotor_gate_c1
#print axioms funnel_separation
end ProtonFunnel
