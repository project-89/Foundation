/-
CB-003K supplementary accounting. For one matched pair of preparations
let a,b be two signed midpoint outcomes of one state and c,d those of
the other. All statements are deterministic. Interpreting the terms in
expectation requires assumptions about how the starts and releases
were sampled, and the cross products may have either sign.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CoherenceBridge.DriftPartition
noncomputable section

def energy (a b c d : ℝ) := (a^2+b^2+c^2+d^2)/4

def withinState (a b c d : ℝ) := ((a-b)^2+(c-d)^2)/4

def matched (a b c d : ℝ) := (a-c)*(b-d)/2

def shared (a b c d : ℝ) := (a*d+c*b)/2

theorem partition (a b c d : ℝ) :
    energy a b c d = withinState a b c d + matched a b c d + shared a b c d := by
  unfold energy withinState matched shared
  ring

/-- The same-state predictor may reduce squared error relative to
swapping identities. This gain equals twice the matched term. -/
theorem swap_gain (a b c d : ℝ) :
    ((a-d)^2+(c-b)^2)/2 - ((a-b)^2+(c-d)^2)/2 = 2*matched a b c d := by
  unfold matched
  ring

/-- Adding a common offset leaves the release and matched terms alone. -/
theorem offset (a b c d k : ℝ) :
    withinState (a+k) (b+k) (c+k) (d+k) = withinState a b c d ∧
    matched (a+k) (b+k) (c+k) (d+k) = matched a b c d := by
  unfold withinState matched
  constructor <;> ring

#print axioms partition
#print axioms swap_gain
#print axioms offset

/-- For a nonempty collection of observed errors with attained extremes,
a common subtraction can place them all strictly inside the target
exactly when their spread is smaller than the full interval. The choice
in the reverse direction uses outcomes and is not a prediction. -/
theorem common_correction {ι : Type*} (e : ι → ℝ) (lo hi : ι) (h : ℝ)
    (lower : ∀ i, e lo ≤ e i) (upper : ∀ i, e i ≤ e hi) :
    (∃ k : ℝ, ∀ i, |e i - k| < h) ↔ e hi - e lo < 2*h := by
  constructor
  · rintro ⟨k, hk⟩
    linarith only [(abs_lt.mp (hk hi)).2, (abs_lt.mp (hk lo)).1]
  · intro width
    refine ⟨(e hi + e lo)/2, fun i => abs_lt.mpr ⟨?_, ?_⟩⟩
    · linarith only [width, lower i]
    · linarith only [width, upper i]

#print axioms common_correction

end
end CoherenceBridge.DriftPartition
