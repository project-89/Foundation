/-
Rung 0 (the physics of avoiding the action that just failed) — A SHORT-LIVED ANTI-HEBBIAN COUPLING C' = C − g v vᴴ,
LAID DOWN IN THE MOUTH AFTER A FAILED TRIAL (v = THE FAILED ACTION'S UNIT PHASE PATTERN, g > 0), LOWERS THE COUPLING
ENERGY OF EVERY PATTERN x BY EXACTLY g |⟨v, x⟩|², LEAVES EVERY MODE ORTHOGONAL TO v UNTOUCHED, TAKES EXACTLY g FROM THE
FAILED MODE ITSELF (THE MOST DAMPED OF ALL UNIT PATTERNS), AND KEEPS A HERMITIAN COUPLING HERMITIAN. AND WHY IT IS WORTH
DOING: TRYING m ALTERNATIVES WITHOUT REPETITION FINDS THE ONE THAT WORKS IN (m + 1)/2 TRIES ON AVERAGE AND AT MOST m;
TRYING THEM AT RANDOM TAKES m ON AVERAGE AND, FOR m ≥ 2, STILL MISSES AFTER ANY NUMBER OF TRIES WITH POSITIVE PROBABILITY.

In the organism the mouth's units are phase oscillators coupled by C; an action is a collective phase pattern, and the
mouth reads out the pattern its couplings favour. After the evidence gate opens on a register whose answer has stopped
paying, nothing pushes the mouth AWAY from the action that just failed: d304 seed 316 (v15/DESIGN.md 11.83, the receipt
below) read the old action 10 times, action 1 six times, action 0 four times and the new (correct) action never, over
trials 3-23. An anti-Hebbian trace −g v vᴴ on the failed pattern v is the minimal physical fix: it damps exactly that
collective mode and nothing orthogonal to it.

WHAT IS PROVEN (kernel-checked; Mathlib only), over any complex inner product space E (the mouth's phase patterns):
* `rankOne_form`: re ⟨x, ⟨v, x⟩ v⟩ = |⟨v, x⟩|²: the rank-one term's energy is the squared overlap.
* `damp_form`: re ⟨x, C' x⟩ = re ⟨x, C x⟩ − g |⟨v, x⟩|², for any coupling C (linear or not).
* `damp_form_le`: for g ≥ 0 the damping never raises any pattern's coupling energy.
* `damp_orthogonal`: a pattern orthogonal to v sees exactly the old coupling: C' x = C x.
* `damp_mode`: for a unit-norm v, the failed mode loses exactly g: re ⟨v, C' v⟩ = re ⟨v, C v⟩ − g.
* `damp_drop_le`: every unit pattern loses at most g: the failed action is the most damped of all.
* `damp_selfAdjoint`: if C is Hermitian (⟨C x, y⟩ = ⟨x, C y⟩) so is C' (g real).
* `dampL`, `dampL_apply`: for a linear coupling C, C' is the linear map C − g (⟨v, ·⟩ v).
* `expected_without_repetition`: with one correct alternative among m, uniformly placed, trying them in order without
  repetition takes (1/m) Σ_{j<m} (j + 1) = (m + 1)/2 tries on average; `without_repetition_at_most`: at most m.
* `expected_with_repetition`: uniform random tries with repetition succeed at try n + 1 with probability
  (1/m) ((m − 1)/m)^n, and the expected number of tries is m.
* `miss_prob_pos`: for m ≥ 2, random tries still miss after k tries with probability ((m − 1)/m)^k > 0, for every k.
* `systematic_beats_random`: (m + 1)/2 < m for m ≥ 2.
* `systematic_miss_le_random`: at every k the systematic miss probability (m − k)/m is at most the random one
  ((m − 1)/m)^k (Bernoulli's inequality); the systematic one reaches 0 at k = m.

SCOPE: the quadratic coupling energy of a fixed coupling, with the trace treated as instantaneous and exact. How strong g
must be against the thermal noise, how fast the trace should fade, how the 64-unit mouth's nonlinear dynamics settle
under C', and whether it walks the alternatives in order rather than just away from the last failure are questions for
the experiment. The combinatorics assumes the correct alternative is uniformly placed among the untried ones.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ModeDamping

open Foundation.Meta
open scoped InnerProductSpace ComplexConjugate

/-! ## Part 1: the anti-Hebbian trace damps exactly the failed mode -/

section Damping

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- The rank-one term `x ↦ ⟨v, x⟩ v` (the outer product `v vᴴ` applied to `x`). -/
noncomputable def rankOne (v x : E) : E := ⟪v, x⟫_ℂ • v

/-- The damped coupling `C' x = C x − g ⟨v, x⟩ v`: the old coupling minus an anti-Hebbian trace of strength `g` on the
failed pattern `v`. -/
noncomputable def damp (C : E → E) (g : ℝ) (v x : E) : E := C x - (g : ℂ) • rankOne v x

/-- **THE TRACE'S ENERGY IS THE SQUARED OVERLAP.** -/
theorem rankOne_form (v x : E) : (⟪x, rankOne v x⟫_ℂ).re = ‖⟪v, x⟫_ℂ‖ ^ 2 := by
  unfold rankOne
  rw [inner_smul_right, ← inner_conj_symm x v, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  norm_cast

/-- **THE DAMPING LOWERS EVERY PATTERN'S ENERGY BY EXACTLY g |⟨v, x⟩|².** -/
theorem damp_form (C : E → E) (g : ℝ) (v x : E) :
    (⟪x, damp C g v x⟫_ℂ).re = (⟪x, C x⟫_ℂ).re - g * ‖⟪v, x⟫_ℂ‖ ^ 2 := by
  unfold damp
  rw [inner_sub_right, inner_smul_right, Complex.sub_re, Complex.re_ofReal_mul, rankOne_form]

/-- For `g ≥ 0` the damping never raises a pattern's coupling energy. -/
theorem damp_form_le (C : E → E) {g : ℝ} (hg : 0 ≤ g) (v x : E) :
    (⟪x, damp C g v x⟫_ℂ).re ≤ (⟪x, C x⟫_ℂ).re := by
  rw [damp_form]
  have : 0 ≤ g * ‖⟪v, x⟫_ℂ‖ ^ 2 := by positivity
  linarith

/-- **MODES ORTHOGONAL TO THE FAILED ACTION ARE UNTOUCHED.** -/
theorem damp_orthogonal (C : E → E) (g : ℝ) {v x : E} (h : ⟪v, x⟫_ℂ = 0) : damp C g v x = C x := by
  simp [damp, rankOne, h]

/-- **THE FAILED MODE LOSES EXACTLY g.** -/
theorem damp_mode (C : E → E) (g : ℝ) {v : E} (hv : ‖v‖ = 1) :
    (⟪v, damp C g v v⟫_ℂ).re = (⟪v, C v⟫_ℂ).re - g := by
  rw [damp_form, inner_self_eq_norm_sq_to_K, hv]
  simp

/-- **THE FAILED ACTION IS THE MOST DAMPED.** Every unit pattern loses at most `g`, which `v` itself loses. -/
theorem damp_drop_le (C : E → E) {g : ℝ} (hg : 0 ≤ g) {v x : E} (hv : ‖v‖ = 1) (hx : ‖x‖ = 1) :
    (⟪x, C x⟫_ℂ).re - (⟪x, damp C g v x⟫_ℂ).re ≤ g := by
  rw [damp_form]
  have hcs : ‖⟪v, x⟫_ℂ‖ ≤ 1 := by
    calc ‖⟪v, x⟫_ℂ‖ ≤ ‖v‖ * ‖x‖ := norm_inner_le_norm v x
      _ = 1 := by rw [hv, hx, one_mul]
  have h0 : 0 ≤ ‖⟪v, x⟫_ℂ‖ := norm_nonneg _
  have hsq : ‖⟪v, x⟫_ℂ‖ ^ 2 ≤ 1 := by nlinarith
  nlinarith

/-- **A HERMITIAN COUPLING STAYS HERMITIAN.** -/
theorem damp_selfAdjoint {C : E → E} (hC : ∀ x y, ⟪C x, y⟫_ℂ = ⟪x, C y⟫_ℂ) (g : ℝ) (v : E) (x y : E) :
    ⟪damp C g v x, y⟫_ℂ = ⟪x, damp C g v y⟫_ℂ := by
  unfold damp rankOne
  rw [inner_sub_left, inner_sub_right, inner_smul_left, inner_smul_right, inner_smul_left, inner_smul_right, hC,
    Complex.conj_ofReal, inner_conj_symm]
  ring

/-- For a linear coupling `C`, the damped coupling as a linear map: `C − g (⟨v, ·⟩ v)`. -/
noncomputable def dampL (C : E →ₗ[ℂ] E) (g : ℝ) (v : E) : E →ₗ[ℂ] E :=
  C - (g : ℂ) • (innerₛₗ ℂ v).smulRight v

theorem dampL_apply (C : E →ₗ[ℂ] E) (g : ℝ) (v x : E) : dampL C g v x = damp C g v x := by
  simp [dampL, damp, rankOne]

end Damping

/-! ## Part 2: why avoiding the last failure pays — systematic against random exploration -/

/-- `Σ_{j<m} (j + 1) = m (m + 1)/2`. -/
theorem sum_range_succ_cast (m : ℕ) : ∑ j ∈ Finset.range m, ((j : ℝ) + 1) = (m : ℝ) * ((m : ℝ) + 1) / 2 := by
  induction m with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    push_cast
    ring

/-- **SYSTEMATIC EXPLORATION TAKES (m + 1)/2 TRIES ON AVERAGE.** With the correct alternative uniformly placed among
`m`, trying them without repetition finds it at try `j + 1` with probability `1/m`. -/
theorem expected_without_repetition {m : ℕ} (hm : 1 ≤ m) :
    (∑ j ∈ Finset.range m, ((j : ℝ) + 1)) / m = ((m : ℝ) + 1) / 2 := by
  have hm' : (m : ℝ) ≠ 0 := by
    have : (1 : ℝ) ≤ m := by exact_mod_cast hm
    linarith
  rw [sum_range_succ_cast]
  field_simp

/-- Systematic exploration never needs more than `m` tries. -/
theorem without_repetition_at_most {m : ℕ} : ∀ j ∈ Finset.range m, (j : ℝ) + 1 ≤ m := by
  intro j hj
  have : j + 1 ≤ m := Finset.mem_range.mp hj
  exact_mod_cast this

/-- **RANDOM EXPLORATION TAKES m TRIES ON AVERAGE.** Uniform random tries with repetition first succeed at try `n + 1`
with probability `(1/m) ((m − 1)/m)^n`; the expected number of tries is `m`. -/
theorem expected_with_repetition {m : ℝ} (hm : 1 ≤ m) :
    HasSum (fun n : ℕ => ((n : ℝ) + 1) * ((1 / m) * ((m - 1) / m) ^ n)) m := by
  have hm0 : 0 < m := by linarith
  have hr0 : 0 ≤ (m - 1) / m := div_nonneg (by linarith) hm0.le
  have hr1 : (m - 1) / m < 1 := by rw [div_lt_one hm0]; linarith
  have h1 := hasSum_coe_mul_geometric_of_norm_lt_one (𝕜 := ℝ) (r := (m - 1) / m)
    (by rw [Real.norm_eq_abs, abs_of_nonneg hr0]; exact hr1)
  have h2 := hasSum_geometric_of_lt_one hr0 hr1
  have h3 := (h1.add h2).mul_left (1 / m)
  convert h3 using 1
  · ext n
    ring
  · have e : 1 - (m - 1) / m = 1 / m := by field_simp; ring
    rw [e]
    field_simp
    ring

/-- **RANDOM EXPLORATION CAN ALWAYS STILL MISS.** For `m ≥ 2`, after `k` random tries the correct alternative is still
untried with probability `((m − 1)/m)^k > 0`. -/
theorem miss_prob_pos {m : ℝ} (hm : 2 ≤ m) (k : ℕ) : 0 < ((m - 1) / m) ^ k :=
  pow_pos (div_pos (by linarith) (by linarith)) k

/-- **SYSTEMATIC BEATS RANDOM.** `(m + 1)/2 < m` for `m ≥ 2`. -/
theorem systematic_beats_random {m : ℝ} (hm : 2 ≤ m) : (m + 1) / 2 < m := by
  linarith

/-- At every number of tries `k` the systematic miss probability `(m − k)/m` is at most the random one
`((m − 1)/m)^k`. -/
theorem systematic_miss_le_random {m : ℝ} (hm : 1 ≤ m) (k : ℕ) : (m - k) / m ≤ ((m - 1) / m) ^ k := by
  have hm0 : 0 < m := by linarith
  have ha : -2 ≤ -(1 / m) := by
    have : 1 / m ≤ 1 := by rw [div_le_one hm0]; exact hm
    linarith
  have hb := one_add_mul_le_pow ha k
  have e1 : (m - k) / m = 1 + (k : ℝ) * -(1 / m) := by field_simp; ring
  have e2 : (m - 1) / m = 1 + -(1 / m) := by field_simp; ring
  rw [e1, e2]
  exact hb

/-! ## Bounded theorem-graph surface -/

def node_damp_form : NodeMeta :=
  { decl := ``damp_form, rung := 0, kind := .proven, root := .mathematics,
    title := "The anti-Hebbian trace C' = C - g v v^H lowers every pattern's coupling energy by exactly g |<v, x>|^2",
    paper := "ModeDamping.lean; v15/DESIGN.md 11.83" }

def node_damp_orthogonal : NodeMeta :=
  { decl := ``damp_orthogonal, rung := 0, kind := .proven, root := .mathematics,
    title := "Modes orthogonal to the failed action see exactly the old coupling",
    paper := "ModeDamping.lean; v15/DESIGN.md 11.83" }

def node_damp_mode : NodeMeta :=
  { decl := ``damp_mode, rung := 0, kind := .proven, root := .mathematics,
    title := "The failed action's unit mode loses exactly g of coupling energy",
    paper := "ModeDamping.lean; v15/DESIGN.md 11.83" }

def node_damp_drop_le : NodeMeta :=
  { decl := ``damp_drop_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Every unit pattern loses at most g: the failed action is the most damped of all",
    paper := "ModeDamping.lean; v15/DESIGN.md 11.83" }

def node_damp_selfAdjoint : NodeMeta :=
  { decl := ``damp_selfAdjoint, rung := 0, kind := .proven, root := .mathematics,
    title := "A Hermitian coupling stays Hermitian under a real anti-Hebbian rank-one trace",
    paper := "ModeDamping.lean" }

def node_expected_without_repetition : NodeMeta :=
  { decl := ``expected_without_repetition, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.83, seed 316 (d304): after the gate opened, reads over trials 3-23 were the old action 10 times, action 1 six times, action 0 four times, the new action never"],
    title := "Trying m alternatives without repetition finds the correct one in (m + 1)/2 tries on average",
    paper := "ModeDamping.lean; v15/DESIGN.md 11.83" }

def node_expected_with_repetition : NodeMeta :=
  { decl := ``expected_with_repetition, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.83, seed 316 (d304): after the gate opened, reads over trials 3-23 were the old action 10 times, action 1 six times, action 0 four times, the new action never"],
    title := "Uniform random tries with repetition take m tries on average to find the correct alternative among m",
    paper := "ModeDamping.lean; v15/DESIGN.md 11.83" }

def node_miss_prob_pos : NodeMeta :=
  { decl := ``miss_prob_pos, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.83, seed 316 (d304): after the gate opened, reads over trials 3-23 were the old action 10 times, action 1 six times, action 0 four times, the new action never"],
    title := "For m >= 2, random tries still miss after k tries with probability ((m - 1)/m)^k > 0, for every k",
    paper := "ModeDamping.lean; v15/DESIGN.md 11.83" }

def node_systematic_beats_random : NodeMeta :=
  { decl := ``systematic_beats_random, rung := 0, kind := .proven, root := .mathematics,
    title := "Systematic exploration's mean (m + 1)/2 beats random exploration's mean m for m >= 2",
    paper := "ModeDamping.lean; v15/DESIGN.md 11.83" }

def node_systematic_miss_le_random : NodeMeta :=
  { decl := ``systematic_miss_le_random, rung := 0, kind := .proven, root := .mathematics,
    title := "At every number of tries the systematic miss probability (m - k)/m is at most the random one ((m - 1)/m)^k",
    paper := "ModeDamping.lean" }

end Foundation.Rung0.ModeDamping
