/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Clock`
- Milestone: `CB-002` (Material-clock scaling and common-shift invariance)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/Clock.lean`, sha256 `1b707516e4b55477d6273bafa7163f239af6bf6d136fcefc28eb4b92e7e71458`)
- Declarations: `10` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-002 exploratory clock comparison at homogeneous snapshots of the living lattice.
u is the log change in K. All rates are relative to fixed background units, with
the length of the cell held fixed. The constitutive exponents are hypotheses.
These identities concern instantaneous spectra, with no assumption about how
an oscillator follows a time-dependent K or how a physical cutoff is selected.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.Clock
noncomputable section

/-- Frequency relative to its value at u = 0 for a spring and inertia with
log responses r and s. -/
def frequency (r s u : ℝ) : ℝ := Real.sqrt (Real.exp (r * u) / Real.exp (s * u))

theorem frequency_eq (r s u : ℝ) :
    frequency r s u = Real.exp (((r - s) / 2) * u) := by
  rw [frequency, ← Real.exp_sub, ← Real.exp_half]
  congr 1
  ring

/-- With a fixed cell length the wave frequency scale is proportional to speed. -/
def speed (p u : ℝ) : ℝ := Real.sqrt (Real.exp u / Real.exp (p * u))

def a (p : ℝ) : ℝ := (1 - p) / 2

theorem speed_eq (p u : ℝ) : speed p u = Real.exp (a p * u) := by
  simpa only [frequency, one_mul, speed, a] using frequency_eq 1 p u

/-- Normalized lab clock divided by the normalized wave frequency. -/
def ratio (p w u : ℝ) : ℝ := Real.exp (w * u) / speed p u

theorem ratio_eq (p w u : ℝ) : ratio p w u = Real.exp ((w - a p) * u) := by
  rw [ratio, speed_eq, ← Real.exp_sub, sub_mul]

/-- The log slope is exact for finite changes, including one-sided probes. -/
theorem ratio_log_secant (p w : ℝ) {u v : ℝ} (h : u ≠ v) :
    (Real.log (ratio p w u) - Real.log (ratio p w v)) / (u - v) = w - a p := by
  rw [ratio_eq, ratio_eq, Real.log_exp, Real.log_exp, ← mul_sub,
    mul_div_cancel_right₀ _ (sub_ne_zero.mpr h)]

/-- Adding d to both rate exponents corresponds to lowering the inertia
exponent by 2d at fixed stiffness law. This also holds at the background. -/
theorem common_shift (p w d u : ℝ) : ratio (p - 2 * d) (w + d) u = ratio p w u := by
  rw [ratio_eq, ratio_eq]
  unfold a
  congr 1
  ring

/-- Conversely, at any nonzero disturbance the entire ambiguity in these
two parameters is exactly a common shift. -/
theorem same_ratio_iff (p w p' w' : ℝ) {u : ℝ} (h : u ≠ 0) :
    ratio p' w' u = ratio p w u ↔ ∃ d, p' = p - 2 * d ∧ w' = w + d := by
  constructor
  · intro he
    rw [ratio_eq, ratio_eq] at he
    have hd := mul_right_cancel₀ h (Real.exp_injective he)
    unfold a at hd
    exact ⟨w' - w, by linarith, by ring⟩
  · rintro ⟨d, rfl, rfl⟩
    exact common_shift p w d u

/-! ## Optical mode of the two sublattices -/

/-- At zero momentum the four inter-sublattice bonds of weight K/4 give
K times the relative displacement. Same-sublattice differences vanish.
The two rows below are the generalized eigenvalue equations at frequency ω. -/
def mode (K I ω : ℝ) : Prop :=
  ∃ x y : ℝ, (x ≠ 0 ∨ y ≠ 0) ∧
    K * (x - y) = I * ω ^ 2 * x ∧ K * (y - x) = I * ω ^ 2 * y

/-- Every positive mode has squared gap 2K/I and the opposite-displacement
pair realizes that gap. The uniform translation at zero frequency is excluded. -/
theorem positive_mode_iff {K I ω : ℝ} (hI : 0 < I) (hω : 0 < ω) :
    mode K I ω ↔ ω ^ 2 = 2 * K / I := by
  rw [eq_div_iff hI.ne']
  constructor
  · rintro ⟨x, y, hn, hx, hy⟩
    have hsum : x + y = 0 := by
      apply mul_left_cancel₀ (mul_pos hI (sq_pos_of_pos hω)).ne'
      linear_combination -hx - hy
    have hne : x ≠ 0 := by
      rcases hn with h | h
      · exact h
      · exact fun hz => h (by linarith)
    apply mul_right_cancel₀ hne
    linear_combination -hx - K * hsum
  · intro h
    refine ⟨1, -1, Or.inl one_ne_zero, ?_, ?_⟩
    · linear_combination -h
    · linear_combination h

/-- In each homogeneous snapshot the unique positive optical frequency
equals √2 times the wave scale. Thus its normalized response supplies no
independent clock even when the stiffness changes. -/
theorem optical_tracks_speed (p u : ℝ) {ω : ℝ} (hω : 0 < ω) :
    mode (Real.exp u) (Real.exp (p * u)) ω ↔ ω = Real.sqrt 2 * speed p u := by
  rw [positive_mode_iff (Real.exp_pos _) hω, mul_div_assoc, speed,
    ← Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 2), eq_comm (a := ω),
    Real.sqrt_eq_iff_eq_sq (mul_nonneg (by norm_num)
      (div_pos (Real.exp_pos _) (Real.exp_pos _)).le) hω.le, eq_comm]

/-! ## An additional gapped oscillator -/

/-- A distinct oscillator of background gap Ω, with spring and inertia
exponents r and s, compared with the wave scale. -/
def gapRatio (Ω p r s u : ℝ) : ℝ := Ω * frequency r s u / speed p u

theorem gap_ratio_eq (Ω p r s u : ℝ) :
    gapRatio Ω p r s u = Ω * Real.exp (((r - s) / 2 - a p) * u) := by
  rw [gapRatio, frequency_eq, mul_div_assoc, ← ratio, ratio_eq]

/-- A positive gap alone does not distinguish a clock. At any two distinct
snapshots the ratio changes exactly when the two squared-frequency responses
differ. Observing that difference alone still leaves the common shift free. -/
theorem gap_changes_iff {Ω u v : ℝ} (hΩ : 0 < Ω) (h : u ≠ v) (p r s : ℝ) :
    gapRatio Ω p r s u ≠ gapRatio Ω p r s v ↔ r - s ≠ 1 - p := by
  rw [gap_ratio_eq, gap_ratio_eq]
  apply not_congr
  constructor
  · intro he
    have hd := Real.exp_injective (mul_left_cancel₀ hΩ.ne' he)
    have hz := mul_eq_zero.mp (show ((r - s) / 2 - a p) * (u - v) = 0 by
      rw [mul_sub, hd, sub_self])
    have heq := hz.resolve_right (sub_ne_zero.mpr h)
    unfold a at heq
    linarith
  · intro he
    simp only [a, he, sub_self, zero_mul]

#print axioms frequency_eq
#print axioms speed_eq
#print axioms ratio_eq
#print axioms ratio_log_secant
#print axioms common_shift
#print axioms same_ratio_iff
#print axioms positive_mode_iff
#print axioms optical_tracks_speed
#print axioms gap_ratio_eq
#print axioms gap_changes_iff

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_common_shift : NodeMeta :=
  { decl := ``common_shift,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: homogeneous snapshot wave/clock scaling; SCOPE: common shift cancels in ratio", "PROVENANCE: lock-introduced (CB-002, sha256=1b707516e4b55477)"],
    title := "CB-002 [lock-introduced] — Common-shift invariance of homogeneous clock ratio",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Clock.lean" }

def node_optical_tracks_speed : NodeMeta :=
  { decl := ``optical_tracks_speed,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: internal optical clock w=a=1/2; SCOPE: yields zero uniform slope", "PROVENANCE: lock-introduced (CB-002, sha256=1b707516e4b55477)"],
    title := "CB-002 [lock-introduced] — Optical diamond-spring clock tracks wave speed",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Clock.lean" }

def node_gap_changes_iff : NodeMeta :=
  { decl := ``gap_changes_iff,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: material clock scaling exponent w vs wave exponent a; SCOPE: algebraic origin of CB-001/002 slope split", "PROVENANCE: lock-introduced (CB-002, sha256=1b707516e4b55477)"],
    title := "CB-002 [lock-introduced] — Slope ambiguity 2(w-a) vanishes iff clock tracks speed",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Clock.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.Clock
