/-
Rung 0 (a substrate design, stated over its own representation) — WHY A SPLIT THAT WAITS FOR CONFIDENCE CANNOT SCALE TO
MANY CONTEXTS: CONFIDENCE IS BOUNDED BY THE REWARDS OF ITS RECENT WINDOW, SO A MEMORY RIGHT ABOUT 1/K OF THE TIME
REACHES THE CROSSING LINE ONLY ON RARE STREAKS.

ConfidenceGate's confidence is a leaky average of rewards: `c ← (1 - η) c + η r`, `r ∈ {0, 1}`. ConfidenceSurpriseGate
proves that a failure run from confidence below about 0.708 never crosses (`org_never_opens_tight`), and stage 2 splits
a memory only at a crossing (DESIGN 11.98-11.103). A memory whose cue appears in K contexts that want different answers
is rewarded about 1/K of the time. This module bounds its confidence by the rewards of its recent window.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `conf_window_le` (THE WINDOW BOUND): after any outcomes `os` from confidence `c₀ ≤ 1`, with `k` rewards among them,
  `c ≤ (1 - η)^|os| c₀ + 1 - (1 - η)^k`: wherever the rewards fell, the window's `k` rewards can do no more than `k`
  rewards in a row at its end.
* `organism_needs_three` (THE ORGANISM'S LINE): with `η = 3/10`, confidence `≥ 177/250` (the crossing line 0.708) after
  a window of six outcomes needs at least three rewards among them.

THE CONSEQUENCE (standard, not kernel-checked here): with rewards independent at rate `p = 1/K`, the chance that six
given outcomes hold three rewards is at most `C(6,3) p³ = 20 p³`, so a crossing is possible on at most a `20/K³` share of
trials (a union bound over the window's 3-subsets): K = 4 gives 0.31, K = 8 gives 0.039, K = 16 gives 0.005. And the
K - 1 splits needed come one at a time. A split must not wait for confidence (DESIGN 11.106: split on a context
mismatch).

SCOPE: trial-indexed; outcomes given, not drawn; the bound uses only the window, not the start (`c₀ ≤ 1`).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.CrossingScaling

open Foundation.Meta

/-- The confidence after a list of outcomes (`true` = rewarded), oldest first. -/
def conf (η : ℝ) : ℝ → List Bool → ℝ
  | c, [] => c
  | c, o :: os => conf η ((1 - η) * c + η * (if o then 1 else 0)) os

/-- The number of rewards in a list of outcomes. -/
def rewards (os : List Bool) : ℕ := os.count true

/-- **THE WINDOW BOUND.** -/
theorem conf_window_le (η : ℝ) (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    ∀ (os : List Bool) (c₀ : ℝ), c₀ ≤ 1 → 0 ≤ c₀ →
      conf η c₀ os ≤ (1 - η) ^ os.length * c₀ + 1 - (1 - η) ^ rewards os := by
  intro os
  induction os with
  | nil => intro c₀ h1 _; simp [conf, rewards]
  | cons o os ih =>
    intro c₀ h1 h0
    have ha0 : 0 ≤ 1 - η := by linarith
    have ha1 : 1 - η ≤ 1 := by linarith
    cases o with
    | true =>
      have hc1 : (1 - η) * c₀ + η * 1 ≤ 1 := by nlinarith
      have hc0 : 0 ≤ (1 - η) * c₀ + η * 1 := by nlinarith
      have := ih _ hc1 hc0
      simp only [conf, if_true, rewards, List.count_cons_self, List.length_cons] at this ⊢
      have hpow : (1 - η) ^ os.length * ((1 - η) * c₀ + η * 1) + 1 - (1 - η) ^ List.count true os
          ≤ (1 - η) ^ (os.length + 1) * c₀ + 1 - (1 - η) ^ (List.count true os + 1) := by
        have hk : (1 - η) ^ List.count true os ≥ (1 - η) ^ os.length := by
          apply pow_le_pow_of_le_one ha0 ha1
          exact List.count_le_length
        rw [pow_succ, pow_succ]
        nlinarith [pow_nonneg ha0 os.length, pow_nonneg ha0 (List.count true os), mul_le_mul_of_nonneg_right hk hη0]
      linarith
    | false =>
      have hc1 : (1 - η) * c₀ + η * 0 ≤ 1 := by nlinarith
      have hc0 : 0 ≤ (1 - η) * c₀ + η * 0 := by nlinarith
      have := ih _ hc1 hc0
      simp only [conf, Bool.false_eq_true, if_false, rewards, List.count_cons, List.length_cons, mul_zero,
        add_zero] at this ⊢
      have e1 : (1 - η) ^ os.length * ((1 - η) * c₀) = (1 - η) ^ (os.length + 1) * c₀ := by ring
      have e2 : (List.count true os + if (false == true) = true then 1 else 0) = List.count true os := by simp
      rw [e2]
      linarith

/-- **THE ORGANISM'S LINE.** With `η = 3/10`, a window of six outcomes that ends at confidence `≥ 177/250` (0.708) holds
at least three rewards. -/
theorem organism_needs_three (os : List Bool) (hlen : os.length = 6) (c₀ : ℝ) (h1 : c₀ ≤ 1) (h0 : 0 ≤ c₀)
    (hc : 177 / 250 ≤ conf (3 / 10) c₀ os) : 3 ≤ rewards os := by
  by_contra hlt
  push Not at hlt
  have hb := conf_window_le (3 / 10) (by norm_num) (by norm_num) os c₀ h1 h0
  rw [hlen] at hb
  have hk : (1 - 3 / 10 : ℝ) ^ 2 ≤ (1 - 3 / 10 : ℝ) ^ rewards os := by
    apply pow_le_pow_of_le_one (by norm_num) (by norm_num)
    omega
  norm_num at hb hk
  nlinarith

/-! ## Bounded theorem-graph surface -/

def node_conf_window_le : NodeMeta :=
  { decl := ``conf_window_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A leaky reward average after a window is at most the window's reward count placed at its end",
    paper := "CrossingScaling.lean" }

def node_organism_needs_three : NodeMeta :=
  { decl := ``organism_needs_three, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.106, why a split that waits for confidence cannot scale to many contexts per cue"],
    title := "With the organism's confidence rate a memory reaches the crossing line 0.708 only after three rewards in its last six trials",
    paper := "CrossingScaling.lean" }

end Foundation.Rung0.CrossingScaling
