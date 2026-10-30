/-
Rung 0 (a substrate design, stated over its own representation) — THE RECENCY WINDOW IN THE CUE'S OWN TIME: A WINDOW
MEASURED IN A SLOT'S OWN USUAL GAP HAS NO TIME SCALE OF ITS OWN, YET STILL SEES A BREAK.

A memory slot's reward trace asks whether the slot still works NOW: a failure while the last reward is recent counts
as the context's (the slot is right elsewhere), an older one as the slot's own (its rule changed). As built the trace
leaks with a fixed time constant `W`, so the number of the cue's own presentations inside the window, `W / g` for a cue
recurring every `g`, falls as the world's trials lengthen (DESIGN 11.144: 24 presentations are 12 trials at DEPTH 1 of
the history world and 3.4 at DEPTH 6). THE MODEL (organism.py `recency_period`, DESIGN 11.146): the slot keeps its
USUAL GAP `p`, averaged at rate `r = 1/N` over the gaps `g` between its cue's presentations, `p ↦ p + r (g - p)`; the
trace of a reward of age `a` is `e^{-a/(N p)}`, recent while above `e^{-1}`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `trace_recent_iff`: the trace is above `e^{-1}` exactly when the age is below `N p`.
* `est_const_sub`, `est_const_tendsto`: under a constant gap `g` the usual gap's distance to `g` shrinks by `1 - r`
  per presentation, and the estimate converges to `g` from any start.
* `est_scale`: STRETCHING TIME. If every gap and the starting estimate are multiplied by `c`, so is every estimate.
  `recent_scale`: the recency decision at age `c a` against `c p` is the decision at `a` against `p`. Together
  (`recent_stretch`): stretching the world's time by any `c > 0` leaves every recency decision of the slot unchanged.
* `window_own_presentations`: at a steady gap the window holds exactly `N` of the cue's own presentations, whatever
  the gap; `fixed_window_presentations_strictAnti`: a fixed window holds `W / g`, strictly fewer as the gap grows.
* `est_le_of_le`, `est_ge_of_ge`, `est_pos`: the estimate stays between the smallest and the largest of its start and
  the gaps it has seen (a convex average), so it is positive.
* `break_stale`: A BREAK IS STILL SEEN. If the start and every gap are at most `M`, a reward of age at least `N M` is
  stale, whatever the gaps were. (The Gate's R5: B's learning, about 576 presentations, against a window of at most
  `N M` = 36 presentations for a cue that came every 6.)

SCOPE (what is NOT shown): one slot; the estimate's update at the cue's presentations only, as in the organism; which
presentations the slot hears as its own (its key match against its acceptance bar) is taken as given; nothing about
what a recent or stale decision does to learning, or that it extends the history world's range (that is d376).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.CueTimeWindow

open Foundation.Meta
open Filter
open scoped Topology

/-- One update of the slot's usual gap at a presentation of its cue: `p ↦ p + r (g - p)`, `g` the newest gap. -/
def update (r p g : ℝ) : ℝ := p + r * (g - p)

/-- The usual gap after the gaps `gs 0, ..., gs (n - 1)`, from the start `p₀`. -/
def est (r p₀ : ℝ) (gs : ℕ → ℝ) : ℕ → ℝ
  | 0 => p₀
  | n + 1 => update r (est r p₀ gs n) (gs n)

/-- A reward of age `a` is recent for a slot of usual gap `p` while `a < N p`. -/
def Recent (N p a : ℝ) : Prop := a < N * p

theorem update_eq (r p g : ℝ) : update r p g = (1 - r) * p + r * g := by
  unfold update; ring

/-- The trace `e^{-a/(N p)}` is above `e^{-1}` exactly when the reward is recent (`a < N p`). -/
theorem trace_recent_iff {N p a : ℝ} (hN : 0 < N) (hp : 0 < p) :
    Real.exp (-1) < Real.exp (-(a / (N * p))) ↔ Recent N p a := by
  unfold Recent
  have hNp : 0 < N * p := mul_pos hN hp
  rw [Real.exp_lt_exp, neg_lt_neg_iff, div_lt_one hNp]

/-- Under a constant gap `g`: `est n - g = (1 - r)^n (p₀ - g)`. -/
theorem est_const_sub (r p₀ g : ℝ) (n : ℕ) : est r p₀ (fun _ => g) n - g = (1 - r) ^ n * (p₀ - g) := by
  induction n with
  | zero => simp [est]
  | succ n ih =>
    have h : est r p₀ (fun _ => g) (n + 1) - g = (1 - r) * (est r p₀ (fun _ => g) n - g) := by
      simp only [est, update]; ring
    rw [h, ih]; ring

/-- Under a constant gap `g` and a rate `0 < r ≤ 1` the usual gap converges to `g` from any start. -/
theorem est_const_tendsto {r : ℝ} (hr0 : 0 < r) (hr1 : r ≤ 1) (p₀ g : ℝ) :
    Tendsto (est r p₀ (fun _ => g)) atTop (𝓝 g) := by
  have hpow : Tendsto (fun n : ℕ => (1 - r) ^ n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
  have h : Tendsto (fun n : ℕ => g + (1 - r) ^ n * (p₀ - g)) atTop (𝓝 (g + 0 * (p₀ - g))) :=
    (hpow.mul_const (p₀ - g)).const_add g
  rw [zero_mul, add_zero] at h
  refine h.congr (fun n => ?_)
  have := est_const_sub r p₀ g n
  linarith

/-- STRETCHING TIME: multiplying the start and every gap by `c` multiplies every estimate by `c`. -/
theorem est_scale (r p₀ c : ℝ) (gs : ℕ → ℝ) (n : ℕ) :
    est r (c * p₀) (fun k => c * gs k) n = c * est r p₀ gs n := by
  induction n with
  | zero => simp [est]
  | succ n ih => simp only [est, update, ih]; ring

/-- The recency decision does not see a common stretch of ages and gaps. -/
theorem recent_scale {N p a c : ℝ} (hc : 0 < c) : Recent N (c * p) (c * a) ↔ Recent N p a := by
  unfold Recent
  constructor
  · intro h; nlinarith
  · intro h; nlinarith

/-- STRETCHING THE WORLD'S TIME by any `c > 0` (every gap, the start and the reward's age) leaves every recency
decision of the slot unchanged: the window has no time scale of its own. -/
theorem recent_stretch {N r p₀ a c : ℝ} (hc : 0 < c) (gs : ℕ → ℝ) (n : ℕ) :
    Recent N (est r (c * p₀) (fun k => c * gs k) n) (c * a) ↔ Recent N (est r p₀ gs n) a := by
  rw [est_scale]; exact recent_scale hc

/-- At a steady gap `g` the window `N g` holds exactly `N` of the cue's own presentations, whatever the gap. -/
theorem window_own_presentations {N g : ℝ} (hg : 0 < g) : N * g / g = N := by
  field_simp

/-- A FIXED window `W` holds `W / g` of the cue's own presentations: strictly fewer as the gap grows. -/
theorem fixed_window_presentations_strictAnti {W : ℝ} (hW : 0 < W) :
    StrictAntiOn (fun g : ℝ => W / g) (Set.Ioi 0) := by
  intro g₁ hg₁ g₂ _ h
  exact div_lt_div_of_pos_left hW hg₁ h

/-- A convex average stays below any bound on its start and its gaps. -/
theorem est_le_of_le {r p₀ M : ℝ} {gs : ℕ → ℝ} (hr0 : 0 ≤ r) (hr1 : r ≤ 1) (hp : p₀ ≤ M) (hg : ∀ k, gs k ≤ M)
    (n : ℕ) : est r p₀ gs n ≤ M := by
  induction n with
  | zero => simpa [est] using hp
  | succ n ih =>
    simp only [est]; rw [update_eq]
    nlinarith [mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr hr1), mul_le_mul_of_nonneg_left (hg n) hr0]

/-- ... and above any lower bound on its start and its gaps. -/
theorem est_ge_of_ge {r p₀ m : ℝ} {gs : ℕ → ℝ} (hr0 : 0 ≤ r) (hr1 : r ≤ 1) (hp : m ≤ p₀) (hg : ∀ k, m ≤ gs k)
    (n : ℕ) : m ≤ est r p₀ gs n := by
  induction n with
  | zero => simpa [est] using hp
  | succ n ih =>
    simp only [est]; rw [update_eq]
    nlinarith [mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr hr1), mul_le_mul_of_nonneg_left (hg n) hr0]

/-- With a positive start and positive gaps the usual gap stays positive. -/
theorem est_pos {r p₀ m : ℝ} {gs : ℕ → ℝ} (hr0 : 0 ≤ r) (hr1 : r ≤ 1) (hm : 0 < m) (hp : m ≤ p₀)
    (hg : ∀ k, m ≤ gs k) (n : ℕ) : 0 < est r p₀ gs n :=
  lt_of_lt_of_le hm (est_ge_of_ge hr0 hr1 hp hg n)

/-- A BREAK IS STILL SEEN: if the start and every gap are at most `M`, a reward of age at least `N M` is stale. -/
theorem break_stale {N r p₀ M a : ℝ} {gs : ℕ → ℝ} (hN : 0 ≤ N) (hr0 : 0 ≤ r) (hr1 : r ≤ 1) (hp : p₀ ≤ M)
    (hg : ∀ k, gs k ≤ M) (ha : N * M ≤ a) (n : ℕ) : ¬ Recent N (est r p₀ gs n) a := by
  unfold Recent
  have h := mul_le_mul_of_nonneg_left (est_le_of_le hr0 hr1 hp hg n) hN
  linarith

/-! ## Bounded theorem-graph surface -/

def node_recent_stretch : NodeMeta :=
  { decl := ``recent_stretch, rung := 0, kind := .proven, root := .mathematics,
    title := "THE RECENCY WINDOW IN THE CUE'S OWN TIME HAS NO TIME SCALE: stretching every gap, the start and the reward's age by any c > 0 leaves every recency decision unchanged",
    paper := "CueTimeWindow.lean; DESIGN 11.144-11.146 (d374-d376)" }

def node_est_const_tendsto : NodeMeta :=
  { decl := ``est_const_tendsto, rung := 0, kind := .proven, root := .mathematics,
    title := "A slot's usual gap, averaged at rate r over the gaps between its cue's presentations, converges to a steady gap from any start",
    paper := "CueTimeWindow.lean; DESIGN 11.146 (d376)" }

def node_fixed_window_presentations_strictAnti : NodeMeta :=
  { decl := ``fixed_window_presentations_strictAnti, rung := 0, kind := .proven, root := .mathematics,
    title := "A FIXED recency window holds W/g of a cue's own presentations, strictly fewer as the gap g grows (why the as-built window shrinks with depth)",
    paper := "CueTimeWindow.lean; DESIGN 11.144 (d374)" }

def node_break_stale : NodeMeta :=
  { decl := ``break_stale, rung := 0, kind := .proven, root := .mathematics,
    title := "A BREAK IS STILL SEEN: with the start and every gap at most M, a reward of age at least N M is stale (the Gate's revision guard survives)",
    paper := "CueTimeWindow.lean; DESIGN 11.146 (d376)" }

end Foundation.Rung0.CueTimeWindow
