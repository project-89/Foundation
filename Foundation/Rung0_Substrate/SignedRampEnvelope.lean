/-
# A signed BC4/5 interpolation envelope for post-decode bounds

PROVEN (Lean 4) for the integer model below. The starting point is the NVIDIA
BC4 interpolation model in Fabian Giesen, "GPU BCn decoding" (2021),
https://fgiesen.wordpress.com/2021/10/04/gpu-bcn-decoding/ . The signed
endpoint expansion is sign(x) * floor(16513 * |x| / 64). The interpolation
increment is 36 times a power-of-two multiple of the endpoint difference.

Choose the anchor x, other endpoint y and step r by code in eight-value mode
(e₀ > e₁). In code order 0..7 the anchors are 0,1,0,0,1,0,1,1 and steps are
0,0,6,12,24,24,12,6. Thus (43-r)*x + r*y uses e₁ weights
0,43,6,12,19,24,31,37. The /43 surrogate has a small, nonzero residual.

HARD BOUNDARY (do not round up)
The model is an explicit premise for applications. This file cannot establish
which arithmetic a device uses. The endpoint range excludes -128. Neither
the six-value mode nor off-centre filtering is modeled. Conversion error is
a separate hypothesis. The source witness uses rational rounding. No
claim of equivalence to a particular encoder, floating-point pipeline or device.
-/
import Foundation.Rung0_Substrate.PostDecodeAttention

namespace Foundation.Rung0.SignedRampEnvelope

open Foundation.Meta
open scoped InnerProductSpace

/-- Signed 8-to-16 bit expansion, with integer division on the magnitude. -/
def expand (x : ℤ) : ℤ :=
  if x < 0 then -((16513 * -x) / 64) else 16513 * x / 64

/-- Signed fixed-point model before division by 32767. -/
def fixed (x y r : ℤ) : ℤ := expand x + 6 * r * (y - x)

/-- Integer numerator of the /43 surrogate, with divisor 43 * 127 = 5461. -/
def ramp (x y r : ℤ) : ℤ := (43 - r) * x + r * y

private theorem residual_num (x y r : ℤ) (hx : |x| ≤ 127) (hy : |y| ≤ 127)
    (hr : 0 ≤ r ∧ r ≤ 24) :
    |5461 * fixed x y r - 32767 * ramp x y r| ≤ 7293 := by
  rw [abs_le] at hx hy
  let c := if x ≤ -64 then (-1 : ℤ) else if 64 ≤ x then 1 else 0
  have hex : expand x = 258 * x + c := by
    unfold expand c
    split_ifs <;> omega
  have id : 5461 * fixed x y r - 32767 * ramp x y r = 5461 * c - ramp x y r := by
    rw [fixed, hex, ramp]
    ring
  have bounds (l u : ℤ) (hl : l ≤ x) (hu : x ≤ u) :
      (43 - r) * l - r * 127 ≤ ramp x y r ∧ ramp x y r ≤ (43 - r) * u + r * 127 := by
    have hn : 0 ≤ 43 - r := by omega
    unfold ramp
    constructor
    · linarith [mul_le_mul_of_nonneg_left hl hn, mul_le_mul_of_nonneg_left hy.1 hr.1]
    · exact add_le_add (mul_le_mul_of_nonneg_left hu hn) (mul_le_mul_of_nonneg_left hy.2 hr.1)
  rw [id, abs_le]
  unfold c
  split_ifs with hn hp
  · have := bounds (-127) (-64) hx.1 hn
    omega
  · have := bounds 64 127 hp hx.2
    omega
  · have := bounds (-63) 63 (by omega) (by omega)
    omega

/-- Sharp absolute residual over all anchors and all integer steps 0 through 24.
The extremizer also occurs in the actual eight-value code table (code 5). -/
theorem sharp_ramp_residual (x y r : ℤ) (hx : |x| ≤ 127) (hy : |y| ≤ 127)
    (hr : 0 ≤ r ∧ r ≤ 24) :
    |(fixed x y r : ℝ) / 32767 - (ramp x y r : ℝ) / 5461| ≤ 7293 / (32767 * 5461) := by
  have h : |5461 * (fixed x y r : ℝ) - 32767 * (ramp x y r : ℝ)| ≤ 7293 := by
    exact_mod_cast residual_num x y r hx hy hr
  rw [abs_le] at h ⊢
  constructor <;> linarith

theorem sharp_ramp_witness :
    |(fixed 64 (-127) 24 : ℝ) / 32767 - (ramp 64 (-127) 24 : ℝ) / 5461| =
      7293 / (32767 * 5461) := by
  norm_num [fixed, expand, ramp, abs_of_pos, abs_of_neg]

/-- A separate absolute conversion allowance of 2⁻²⁵ still fits inside 4.08e-5. -/
theorem converted_ramp_bound (x y r : ℤ) (hx : |x| ≤ 127) (hy : |y| ≤ 127)
    (hr : 0 ≤ r ∧ r ≤ 24) (z : ℝ)
    (hz : |z - (fixed x y r : ℝ) / 32767| ≤ 1 / 2^25) :
    |z - (ramp x y r : ℝ) / 5461| ≤ 408 / 10000000 := by
  have h := sharp_ramp_residual x y r hx hy hr
  rw [abs_le] at hz h ⊢
  constructor <;> linarith

/-- Lift independent coordinate envelopes to the Euclidean norm used in a
post-decode score bound. The minimum uses an explicit component range premise. -/
theorem row_norm_le {D : ℕ} (v : EuclideanSpace ℝ (Fin D)) (a : Fin D → ℝ) (δ : ℝ)
    (hrange : ∀ i, |v i| ≤ 1) (herr : ∀ i, |v i - a i| ≤ δ) :
    ‖v‖ ≤ Real.sqrt (∑ i, min 1 (|a i| + δ) ^ 2) := by
  rw [EuclideanSpace.norm_eq]
  apply Real.sqrt_le_sqrt
  apply Finset.sum_le_sum
  intro i _
  apply pow_le_pow_left₀ (norm_nonneg _) _ 2
  rw [Real.norm_eq_abs]
  exact le_min (hrange i) (by linarith [abs_sub_abs_le_abs_sub (v i) (a i), herr i])

/-- Coordinatewise application of the model to one decoded key or value.
Within a row, anchors and steps may vary arbitrarily across components. -/
theorem signed_row_norm_le {D : ℕ} (v : EuclideanSpace ℝ (Fin D)) (x y r : Fin D → ℤ)
    (hx : ∀ i, |x i| ≤ 127) (hy : ∀ i, |y i| ≤ 127) (hr : ∀ i, 0 ≤ r i ∧ r i ≤ 24)
    (hrange : ∀ i, |v i| ≤ 1)
    (hz : ∀ i, |v i - (fixed (x i) (y i) (r i) : ℝ) / 32767| ≤ 1 / 2^25) :
    ‖v‖ ≤ Real.sqrt (∑ i, min 1 (|(ramp (x i) (y i) (r i) : ℝ) / 5461| + 408 / 10000000) ^ 2) :=
  row_norm_le v _ _ hrange fun i =>
    converted_ramp_bound _ _ _ (hx i) (hy i) (hr i) _ (hz i)

/-- A reference selector for distinct rounded endpoints. Round half up and
saturate the step to 0..7. No half ties occur in the witness. -/
def referenceSelector (a b : ℤ) (u : ℚ) : ℤ :=
  let step := min 7 (max 0 ⌊7 * ((a : ℚ) - 127 * u) / (a - b) + 1/2⌋)
  if step = 0 then 0 else if step = 7 then 1 else step + 1

/-- A rational min-max encoder can reach the cutoff example from unit rows.
Concatenate sixteen copies of each length-four row. The first conjunct gives
the squared norm of each resulting 64-component row. The next two identify
the exact tile extrema and the next two round them to signed endpoints.
The last gives all sixteen selectors, including 3 in the first and last rows. -/
theorem unit_source_tile :
    let t : Fin 4 → Fin 4 → ℚ :=
      ![fun _ => 1/8, fun _ => -1/8, fun j => if j = 0 then 1/4 else 0, fun _ => 1/8]
    let values := Set.range (fun p : Fin 4 × Fin 4 => t p.1 p.2)
    let codes : Fin 4 → Fin 4 → ℤ :=
      ![fun _ => 3, fun _ => 1, fun j => if j = 0 then 0 else 6, fun _ => 3]
    (∀ i, 16 * ∑ j, (t i j)^2 = 1) ∧
      IsGreatest values (1/4) ∧ IsLeast values (-1/8) ∧
      ⌊(127 : ℚ) * (1/4) + 1/2⌋ = 32 ∧ ⌊(127 : ℚ) * (-1/8) + 1/2⌋ = -16 ∧
      ∀ i j, referenceSelector 32 (-16) (t i j) = codes i j := by
  intro t values codes
  refine ⟨?_, ⟨⟨(2, 0), rfl⟩, ?_⟩, ⟨⟨(1, 0), rfl⟩, ?_⟩, by norm_num, by norm_num, ?_⟩
  · intro i
    fin_cases i <;> norm_num [t, Fin.sum_univ_four]
  · rintro _ ⟨⟨i, j⟩, rfl⟩
    fin_cases i <;> fin_cases j <;> norm_num [t]
  · rintro _ ⟨⟨i, j⟩, rfl⟩
    fin_cases i <;> fin_cases j <;> norm_num [t]
  · intro i j
    fin_cases i <;> fin_cases j <;> norm_num [t, codes, referenceSelector]

open PostDecodeAttention in
/-- Endpoints 32 and -16, code 3. Even with a unit query the 1.10 score cap
can trigger a cutoff below -18 when the actual modeled score is positive.
The packed input is specified directly. See `unit_source_tile` for an
explicit source under rational min-max rounding.
Skipping this second row loses more than half a unit. At that tolerance
any valid pair of mass bounds forces the guard to take the dense branch. -/
theorem cutoff_counterexample (z : ℝ)
    (hz : |z - (fixed 32 (-16) 12 : ℝ) / 32767| ≤ 1 / 2^25) :
    let q : EuclideanSpace ℝ (Fin 64) := WithLp.toLp 2 (fun _ => 1 / 8)
    let k : EuclideanSpace ℝ (Fin 64) := WithLp.toLp 2 (fun _ => z)
    let s : Fin 2 → ℝ := ![0, 300 * ⟪q, k⟫_ℝ - 349]
    let v : Fin 2 → ℝ := ![0, 1]
    let K : Finset (Fin 2) := {0}
    ‖q‖ = 1 ∧ 300 * (11/10 : ℝ) - 349 < -18 ∧ 0 < s 1 ∧
      1/2 < ‖readout s v K - readout s v Finset.univ‖ ∧
      ∀ Z W : ℝ, 0 < Z → Z ≤ mass s K → mass s Kᶜ ≤ W →
        guarded s v K Z W 1 (1/2) = readout s v Finset.univ := by
  intro q k s v K
  have hdot : ⟪q, k⟫_ℝ = 8 * z := by
    norm_num [q, k, PiLp.inner_apply, Real.inner_apply]
    ring
  norm_num [fixed, expand, abs_le] at hz
  have hp : 0 < s 1 := by
    change 0 < 300 * ⟪q, k⟫_ℝ - 349
    rw [hdot]
    linarith
  have hbad : 1/2 < ‖readout s v K - readout s v Finset.univ‖ := by
    have ha : 1 < Real.exp (s 1) := Real.one_lt_exp_iff.mpr hp
    have h₀ : s 0 = 0 := rfl
    norm_num [K, v, readout, mass, Fin.sum_univ_two, h₀, Real.norm_eq_abs]
    have hden : 0 < 1 + Real.exp (s 1) := by positivity
    rw [abs_of_pos hden, ← div_eq_inv_mul, lt_div_iff₀ hden]
    linarith
  refine ⟨by norm_num [q, EuclideanSpace.norm_eq], by norm_num, hp, hbad, ?_⟩
  intro Z W hz hk hw
  have hv : ∀ i, ‖v i‖ ≤ 1 := by intro i; fin_cases i <;> norm_num [v]
  have h := guarded_bound s v K (by norm_num : (0 : ℝ) ≤ 1/2) hv hz hk hw
  unfold guarded at h ⊢
  split_ifs at h ⊢
  · exact (hbad.not_ge h).elim
  · rfl

/-! ## Registry -/

def node_sharp_ramp_residual : NodeMeta :=
  { decl := ``sharp_ramp_residual, rung := 0, kind := .proven, root := .mathematics,
    title := "Sharp signed interpolation residual between a fixed-point model and a denominator-43 ramp for endpoints in [-127,127] and anchor steps 0 through 24",
    paper := "Foundation/Rung0_Substrate/SignedRampEnvelope.lean" }

def node_signed_row_norm_le : NodeMeta :=
  { decl := ``signed_row_norm_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A bounded conversion error and a component range give a post-decode Euclidean row bound from the signed ramp",
    imports := ["SCOPE: per-coordinate model and conversion premises, no hardware identification"],
    paper := "Foundation/Rung0_Substrate/SignedRampEnvelope.lean" }

def node_cutoff_counterexample : NodeMeta :=
  { decl := ``cutoff_counterexample, rung := 0, kind := .proven, root := .mathematics,
    title := "With a unit query and a specified decoded row a 1.10 cutoff can lose more than half a unit of readout while valid mass bounds force dense fallback",
    paper := "Foundation/Rung0_Substrate/SignedRampEnvelope.lean" }

#print axioms sharp_ramp_residual
#print axioms sharp_ramp_witness
#print axioms converted_ramp_bound
#print axioms row_norm_le
#print axioms signed_row_norm_le
#print axioms unit_source_tile
#print axioms cutoff_counterexample

end Foundation.Rung0.SignedRampEnvelope
