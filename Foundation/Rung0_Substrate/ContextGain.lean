/-
Rung 0 (a substrate design, stated over its own representation) — CONTEXT AS A SLOT'S EXCITABILITY: A BOUNDED CONTEXT
OFFSET CAN LOWER OR RAISE A MEMORY'S LIGHTING THRESHOLD, OR VETO ITS LIT STATE, BUT CAN NEVER LIGHT A QUIET MEMORY BY
ITSELF. THE CUE MUST STILL DRIVE IT; THE CONTEXT ONLY CHOOSES AMONG THE MEMORIES THE CUE REACHES.

DESIGN 11.106 (stage 2 at scale). A hidden unit's radial drift with no input is `f e r = (e + r² - r⁴) r` (body.py:
excitability `e`, cubic and quintic coefficients 1; the organism's `e = -1/5`). Stage 2's context so far ADDS a drive to
the slot's units, and an added drive can push a quiet unit past its threshold: on fresh seed 370 (d325) the context
cue Q was answered by X's and Y's memories. This module states what a context acting on the slot's EXCITABILITY (an
offset `δ`) can and cannot do for an input-free unit. Its limit, found in the smoke test of DESIGN 11.106: a unit the
cue drives hard has a driven lit state below the fold, so the veto does not stop a strongly driven memory. The organism
therefore applies its context as a GAIN on the cue's input (organism.py, CONTEXT AS A GAIN), where "no cue input, no
drive" holds by construction; the threshold facts below still describe what a context-supported memory gains.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `quiet_rate`: the drift's slope at the quiet state is the excitability: `f' (0) = e`.
* `quiet_retreats` (BELLS ALONE CANNOT LIGHT A MEMORY): if `e + δ < 0`, every amplitude below the threshold of the
  offset unit shrinks (`f (e + δ) r < 0`): a context offset that keeps the excitability negative leaves the quiet state
  attracting, whatever the bells say. With `e = -1/5` any offset below `1/5` qualifies.
* `veto` (CONTEXT CAN FORBID): if `e + δ < -1/4` there is no lit state at all: `f (e + δ) r < 0` for every `r > 0`.
* `threshold_anti`, `lit_mono` (CONTEXT FACILITATES): between the fold and zero the lit branch and the threshold are
  `u = (1 ± √(1 + 4e)) / 2` (squared amplitudes); a larger offset gives a strictly LOWER threshold and a strictly HIGHER
  lit amplitude, so the cue lights a context-supported memory more easily and it rings louder once lit.
* `organism_threshold`: at `e = -1/5` the squared threshold and lit amplitudes are `(1 ∓ √(1/5)) / 2`
  (amplitudes about 0.526 and 0.851, body.py's switching threshold and lit amplitude).

* `floor_keeps_owner`, `floor_iff`, `organism_floor` (THE GAIN'S FLOOR, DESIGN 11.109) and `floor_two_sided`,
  `organism_two_sided` (11.111): with gains held in `[lo, hi]`, a memory whose cue match exceeds another's by more than
  `hi / lo` always hears the cue more, so a context gain can reorder siblings but never hand a cue to a memory that
  does not recognize it.

SCOPE: the radial drift of one unit with no input and no noise. The race between memories (lateral inhibition, the cue's
drive) and thermal escape over the barrier (whose height falls as the offset rises) are left to the experiments; the
offset's bound keeps the deterministic quiet state attracting, not the noisy escape rate fixed.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ContextGain

open Real Foundation.Meta

/-- A hidden unit's radial drift with no input: excitability `e`, cubic and quintic coefficients 1. -/
def f (e r : ℝ) : ℝ := (e + r ^ 2 - r ^ 4) * r

/-- The drift's slope at the quiet state is the excitability. -/
theorem quiet_rate (e : ℝ) : HasDerivAt (f e) e 0 := by
  have h := (((hasDerivAt_id' (0 : ℝ)).const_mul e).add (hasDerivAt_pow 3 (0 : ℝ))).sub (hasDerivAt_pow 5 (0 : ℝ))
  have hf : f e = fun r : ℝ => e * r + r ^ 3 - r ^ 5 := by funext r; unfold f; ring
  rw [hf]
  exact h.congr_deriv (by norm_num)

/-- The squared threshold amplitude between the fold and zero. -/
noncomputable def uThreshold (e : ℝ) : ℝ := (1 - √(1 + 4 * e)) / 2

/-- The squared lit amplitude between the fold and zero. -/
noncomputable def uLit (e : ℝ) : ℝ := (1 + √(1 + 4 * e)) / 2

/-- The drift factor `e + u - u²` (with `u = r²`) is the product `-(u - uThreshold e)(u - uLit e)`. -/
theorem factor_eq (e u : ℝ) (he : -1 / 4 ≤ e) : e + u - u ^ 2 = -((u - uThreshold e) * (u - uLit e)) := by
  have hs : √(1 + 4 * e) ^ 2 = 1 + 4 * e := Real.sq_sqrt (by linarith)
  unfold uThreshold uLit
  nlinarith [hs]

/-- **BELLS ALONE CANNOT LIGHT A MEMORY.** If the offset keeps the excitability negative, every amplitude below the
threshold shrinks. -/
theorem quiet_retreats (e r : ℝ) (_he : e < 0) (hfold : -1 / 4 ≤ e) (hr : 0 < r) (hth : r ^ 2 < uThreshold e) :
    f e r < 0 := by
  unfold f
  have hs0 : 0 ≤ √(1 + 4 * e) := Real.sqrt_nonneg _
  have hlit : uThreshold e ≤ uLit e := by unfold uThreshold uLit; linarith
  have hneg : e + r ^ 2 - r ^ 4 < 0 := by
    have hfac := factor_eq e (r ^ 2) hfold
    rw [show (r ^ 2) ^ 2 = r ^ 4 by ring] at hfac
    rw [hfac]
    have h1 : r ^ 2 - uThreshold e < 0 := by linarith
    have h2 : r ^ 2 - uLit e < 0 := by linarith
    have := mul_pos_of_neg_of_neg h1 h2
    linarith
  exact mul_neg_of_neg_of_pos hneg hr

/-- Below the fold every amplitude shrinks: `r² - r⁴ ≤ 1/4`. -/
theorem veto (e r : ℝ) (he : e < -1 / 4) (hr : 0 < r) : f e r < 0 := by
  unfold f
  have h : e + r ^ 2 - r ^ 4 < 0 := by nlinarith [sq_nonneg (r ^ 2 - 1 / 2)]
  exact mul_neg_of_neg_of_pos h hr

/-- **CONTEXT FACILITATES.** A larger excitability gives a strictly lower threshold. -/
theorem threshold_anti {e₁ e₂ : ℝ} (h₁ : -1 / 4 ≤ e₁) (h : e₁ < e₂) : uThreshold e₂ < uThreshold e₁ := by
  unfold uThreshold
  have : √(1 + 4 * e₁) < √(1 + 4 * e₂) := Real.sqrt_lt_sqrt (by linarith) (by linarith)
  linarith

/-- A larger excitability gives a strictly higher lit amplitude. -/
theorem lit_mono {e₁ e₂ : ℝ} (h₁ : -1 / 4 ≤ e₁) (h : e₁ < e₂) : uLit e₁ < uLit e₂ := by
  unfold uLit
  have : √(1 + 4 * e₁) < √(1 + 4 * e₂) := Real.sqrt_lt_sqrt (by linarith) (by linarith)
  linarith

/-- The organism's unit (`e = -1/5`): squared threshold and lit amplitudes `(1 ∓ √(1/5)) / 2`. -/
theorem organism_threshold :
    uThreshold (-1 / 5) = (1 - √(1 / 5)) / 2 ∧ uLit (-1 / 5) = (1 + √(1 / 5)) / 2 := by
  unfold uThreshold uLit
  constructor <;> norm_num

/-- Any context offset below `1/5` keeps the organism's quiet state attracting. -/
theorem organism_quiet_safe (δ r : ℝ) (hδ : δ < 1 / 5) (hfold : -1 / 4 ≤ -1 / 5 + δ) (hr : 0 < r)
    (hth : r ^ 2 < uThreshold (-1 / 5 + δ)) : f (-1 / 5 + δ) r < 0 :=
  quiet_retreats _ r (by linarith) hfold hr hth

/-! ## The gain's floor (DESIGN 11.109)

The organism applies its context as a gain held in `[1 - g, 1]` on each memory's cue input. The gain must separate two
memories that recognize the cue about equally (a split's parent and child), but it must never hand a cue to a memory
that does not recognize it. The second condition is a floor: a memory that recognizes its cue, at the lowest gain,
must still hear it more than any other memory at the highest. -/

/-- **THE FLOOR KEEPS THE OWNER.** If another memory's cue match `k'` is below `(1 - g)` times the owner's `k`, then
whatever the gains in `[1 - g, 1]`, the owner hears the cue more. -/
theorem floor_keeps_owner (g k k' a a' : ℝ) (hg : g < 1) (ha : 1 - g ≤ a) (ha' : a' ≤ 1)
    (hk' : 0 ≤ k') (hfloor : k' < (1 - g) * k) : a' * k' < a * k := by
  have hk : 0 < k := by
    rcases le_or_gt k 0 with h | h
    · nlinarith
    · exact h
  have h1 : a' * k' ≤ k' := by nlinarith
  have h2 : (1 - g) * k ≤ a * k := by nlinarith
  linarith

/-- The floor as a bound on the gain's depth: with the owner's match `k > 0`, it holds exactly when
`g < 1 - k'/k`. -/
theorem floor_iff (g k k' : ℝ) (hk : 0 < k) : k' < (1 - g) * k ↔ g < 1 - k' / k := by
  constructor
  · intro h
    have : k' / k < 1 - g := by rw [div_lt_iff₀ hk]; linarith
    linarith
  · intro h
    have : k' / k < 1 - g := by linarith
    rw [div_lt_iff₀ hk] at this
    linarith

/-- The organism's numbers (d329 smoke trace, seed 105): owners match their cue at 0.65 or more, the best spare at
0.25 or less. A gain of depth 1/2 keeps the owner (0.25 < 0.325); a depth of 0.95 does not (0.05 x 0.65 < 0.18, a
spare's typical match), which is what the trace showed: the context cue's own memory, held at its floor, lost to spares. -/
theorem organism_floor : (0.25 : ℝ) < (1 - 1 / 2) * 0.65 ∧ (1 - 0.95 : ℝ) * 0.65 < 0.18 := by
  constructor <;> norm_num

/-- **THE FLOOR, TWO-SIDED (DESIGN 11.111).** With every gain in `[lo, hi]` (`0 < lo`), a memory whose cue match `k`
exceeds another's `k'` by more than the factor `hi / lo` always hears the cue more. Facilitation (`hi > 1`) is safe
exactly as far as this ratio allows. -/
theorem floor_two_sided (lo hi k k' a a' : ℝ) (hlo : 0 < lo) (ha : lo ≤ a) (ha' : a' ≤ hi) (ha'0 : 0 ≤ a')
    (hk' : 0 ≤ k') (hfloor : hi * k' < lo * k) : a' * k' < a * k := by
  have hk : 0 < k := by
    rcases le_or_gt k 0 with h | h
    · nlinarith [mul_nonneg (le_trans ha'0 ha') hk']
    · exact h
  have h1 : a' * k' ≤ hi * k' := by nlinarith
  have h2 : lo * k ≤ a * k := by nlinarith
  linarith

/-- The organism's arms (d332): owners match at 0.65 or more, others at 0.25 or less; F1 (lo 1/2, hi 5/4) and F2
(lo 3/5, hi 7/5) both keep the owner. -/
theorem organism_two_sided : (5 / 4 : ℝ) * 0.25 < 1 / 2 * 0.65 ∧ (7 / 5 : ℝ) * 0.25 < 3 / 5 * 0.65 := by
  constructor <;> norm_num

/-! ## Bounded theorem-graph surface -/

def node_quiet_retreats : NodeMeta :=
  { decl := ``quiet_retreats, rung := 0, kind := .proven, root := .mathematics,
    title := "A bistable unit with negative excitability returns to rest from below its threshold: an excitability offset that keeps it negative cannot light it",
    paper := "ContextGain.lean" }

def node_threshold_anti : NodeMeta :=
  { decl := ``threshold_anti, rung := 0, kind := .proven, root := .mathematics,
    title := "Raising a bistable unit's excitability strictly lowers its lighting threshold",
    paper := "ContextGain.lean" }

def node_organism_quiet_safe : NodeMeta :=
  { decl := ``organism_quiet_safe, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.106, context as excitability; d325 seed 370 cross-talk"],
    title := "With the organism's hidden units any context offset below 1/5 leaves a memory unlit unless the cue drives it",
    paper := "ContextGain.lean" }

def node_floor_keeps_owner : NodeMeta :=
  { decl := ``floor_keeps_owner, rung := 0, kind := .proven, root := .mathematics,
    title := "With gains held in [1 - g, 1], a memory whose cue match exceeds another's by more than 1/(1 - g) always hears the cue more",
    paper := "ContextGain.lean" }

def node_floor_two_sided : NodeMeta :=
  { decl := ``floor_two_sided, rung := 0, kind := .proven, root := .mathematics,
    title := "With gains held in [lo, hi], a memory whose cue match exceeds another's by more than hi/lo always hears the cue more",
    paper := "ContextGain.lean" }

end Foundation.Rung0.ContextGain
