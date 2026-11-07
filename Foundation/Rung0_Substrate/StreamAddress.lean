/-
Rung 0 (a substrate design, stated over its own representation; DESIGN 11.205 step 5) — THE STREAM'S ADDRESS: IN
CONTINUOUS OPERATION A REWARD PULSE FINDS ITS SLOT BY AN ELIGIBILITY TRACE ABOVE A THRESHOLD. THE ADDRESS IS EXACT FOR
EVERY DELAY IN [d₀, d₁] IFF THE TRACE'S HORIZON SITS IN [d₁, d₀ + T), AND A THRESHOLD THAT DOES IT EXISTS IFF THE
DELAY'S JITTER d₁ − d₀ IS BELOW ONE CYCLE T. A GRADED ADDRESS (CREDIT IN PROPORTION TO THE TRACES) GIVES THE ITEM AT
LEAST 1 − e^{−T/τ} OF THE CREDIT, WHATEVER THE DELAY AND HOWEVER MANY ITEMS CAME BEFORE.

WHY. DESIGN 11.205 (continuous operation), step 5: inputs come as a stream sampled at the pacemaker's onsets, and reward
comes as a pulse when the world gives it. Eligibility traces that decay in cycles replace the episode's once-consumed
tags, and the outcome's address becomes the slots whose lit trace is above threshold when the pulse arrives. The SH-04b
toy learners (DelayedSuccessorEligibility, RewardGatedSuccessorCredit) prove the discrete version: a tag with a lifetime
in ticks, consumed once. This file states the continuous version and the design rule it gives, before step 5 is built.

THE MODEL. Items come at the pacemaker's onsets, one every `T > 0`. The slot lit by an item carries the eligibility
`elig τ a = e^{−a/τ}` at age `a` (the time since that item's onset), `τ > 0`. A pulse for an item comes `d` after that
item's onset; the slot lit `j` items earlier is then at age `d + jT`. With a threshold `θ` (`0 < θ < 1`) the pulse
addresses every slot whose eligibility is at least `θ`. The trace's horizon is `horizon τ θ = τ log(1/θ)`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `elig_ge_iff` (THE HORIZON): `θ ≤ e^{−a/τ}` iff `a ≤ τ log(1/θ)`.
* `addressed_iff`: the slot lit `j` items before the pulse's item is addressed iff `d + jT ≤ horizon`.
* `exact_iff` (THE EXACT ADDRESS): the pulse addresses its own item's slot and no earlier one iff
  `d ≤ horizon < d + T`.
* `jitter_exact_iff`: the address is exact for every delay `d ∈ [d₀, d₁]` iff `d₁ ≤ horizon < d₀ + T`.
* `exists_exact_iff` (THE JITTER LAW): for `0 ≤ d₀ ≤ d₁` a threshold `θ ∈ (0, 1)` exact for every delay in `[d₀, d₁]`
  exists iff `d₁ − d₀ < T`: the delay's jitter must stay below one cycle. `horizon_threshold`: any horizon `H > 0` is
  reached by `θ = e^{−H/τ}`.
* `share_eq`, `share_ge`, `misattributed_le` (THE GRADED ADDRESS): with credit in proportion to the traces of the item
  and its `n` predecessors, the item's share is `(1 − q)/(1 − q^{n+1})`, `q = e^{−T/τ}`, so at least `1 − q`; the share
  misattributed to earlier items is at most `q`, whatever `d` and `n`.
* `misattributed_le_iff`: for `0 < ε < 1`, `q ≤ ε` iff `τ ≤ T / log(1/ε)`.
* `organism_exact`, `organism_graded` (THE UNIFORM CYCLE'S NUMBERS): with 11.205 step 1's cycle, `T = 35` time units (gap
  1, race 8, tune 2, recall 8, the two learning runs 16) and the onset at the cycle's start, the pulse comes at the
  recall's end, `d = 19`.
  A trace with `τ = 20` and `θ = e^{−3/2}` (horizon 30) is exact for every delay in `[0, 30]`, so a world that answers
  up to 11 time units late keeps an exact address. A graded address with `τ = 10` misattributes less than `1/30` of
  the credit.

SCOPE (what is NOT shown): one slot per item (a race lights one home; slots lit by the same item share its trace); the
trace is the model's exponential from the onset, not the organism's lit trace (that one decays from the strike's end
and depends on the lit power); the pulse's sign (reward or failure) and what the addressed slots then write are outside
the model; an absent pulse writes nothing here, and the organism's rule for an absent pulse is 11.205's open question;
slots relit before the pulse (a cue recurring within the horizon) are not modelled; noise in the traces is not modelled.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.StreamAddress

open Foundation.Meta Finset

/-- The eligibility of a slot at age `a`: `e^{−a/τ}`. -/
noncomputable def elig (τ a : ℝ) : ℝ := Real.exp (-a / τ)

/-- The trace's horizon at threshold `θ`: `τ log(1/θ)`. -/
noncomputable def horizon (τ θ : ℝ) : ℝ := τ * Real.log θ⁻¹

/-- THE HORIZON: the eligibility is at least `θ` exactly up to the horizon. -/
theorem elig_ge_iff {τ θ : ℝ} (hτ : 0 < τ) (hθ : 0 < θ) (a : ℝ) :
    θ ≤ elig τ a ↔ a ≤ horizon τ θ := by
  unfold elig horizon
  rw [← Real.log_le_iff_le_exp hθ, le_div_iff₀ hτ, Real.log_inv]
  constructor <;> intro h <;> nlinarith

/-- The slot lit `j` items before the pulse's item is addressed iff its age at the pulse is within the horizon. -/
theorem addressed_iff {τ θ T d : ℝ} (hτ : 0 < τ) (hθ : 0 < θ) (j : ℕ) :
    θ ≤ elig τ (d + j * T) ↔ d + j * T ≤ horizon τ θ :=
  elig_ge_iff hτ hθ _

/-- THE EXACT ADDRESS: the pulse addresses its own item's slot (`j = 0`) and no earlier one iff
`d ≤ horizon < d + T`. -/
theorem exact_iff {τ θ T d : ℝ} (hτ : 0 < τ) (hθ : 0 < θ) (hT : 0 < T) :
    (∀ j : ℕ, (θ ≤ elig τ (d + j * T) ↔ j = 0)) ↔ (d ≤ horizon τ θ ∧ horizon τ θ < d + T) := by
  constructor
  · intro h
    have h0 := (h 0).2 rfl
    have h1 : ¬ θ ≤ elig τ (d + (1 : ℕ) * T) := fun hle => one_ne_zero ((h 1).1 hle)
    rw [addressed_iff hτ hθ] at h0 h1
    push_cast at h0 h1
    constructor <;> linarith
  · rintro ⟨hd, hH⟩ j
    rw [addressed_iff hτ hθ]
    constructor
    · intro hj
      by_contra hne
      have hj1 : (1 : ℝ) ≤ j := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr hne
      nlinarith
    · rintro rfl
      simpa using hd

/-- The address is exact for every delay in `[d₀, d₁]` iff the horizon sits in `[d₁, d₀ + T)`. -/
theorem jitter_exact_iff {d₀ d₁ T H : ℝ} (h01 : d₀ ≤ d₁) :
    (∀ d ∈ Set.Icc d₀ d₁, d ≤ H ∧ H < d + T) ↔ (d₁ ≤ H ∧ H < d₀ + T) := by
  constructor
  · intro h
    exact ⟨(h d₁ ⟨h01, le_rfl⟩).1, (h d₀ ⟨le_rfl, h01⟩).2⟩
  · rintro ⟨h1, h0⟩ d ⟨hd0, hd1⟩
    exact ⟨hd1.trans h1, by linarith⟩

/-- Any horizon `H > 0` is reached by the threshold `θ = e^{−H/τ}`, which lies in `(0, 1)`. -/
theorem horizon_threshold {τ H : ℝ} (hτ : 0 < τ) (hH : 0 < H) :
    0 < Real.exp (-H / τ) ∧ Real.exp (-H / τ) < 1 ∧ horizon τ (Real.exp (-H / τ)) = H := by
  refine ⟨Real.exp_pos _, ?_, ?_⟩
  · rw [← Real.exp_zero]
    exact Real.exp_lt_exp.mpr (div_neg_of_neg_of_pos (neg_lt_zero.mpr hH) hτ)
  · unfold horizon
    rw [Real.log_inv, Real.log_exp]
    field_simp

/-- THE JITTER LAW: for `0 ≤ d₀ ≤ d₁`, some threshold in `(0, 1)` gives an exact address for every delay in
`[d₀, d₁]` iff the jitter `d₁ − d₀` is below one cycle. -/
theorem exists_exact_iff {τ T d₀ d₁ : ℝ} (hτ : 0 < τ) (hT : 0 < T) (h0 : 0 ≤ d₀) (h01 : d₀ ≤ d₁) :
    (∃ θ, 0 < θ ∧ θ < 1 ∧ ∀ d ∈ Set.Icc d₀ d₁, d ≤ horizon τ θ ∧ horizon τ θ < d + T) ↔ d₁ - d₀ < T := by
  constructor
  · rintro ⟨θ, -, -, h⟩
    have := (jitter_exact_iff h01).1 h
    linarith
  · intro hj
    set H := (d₁ + d₀ + T) / 2 with hHdef
    have hH : 0 < H := by rw [hHdef]; linarith
    obtain ⟨hpos, hlt, hhor⟩ := horizon_threshold hτ hH
    refine ⟨Real.exp (-H / τ), hpos, hlt, ?_⟩
    rw [hhor, jitter_exact_iff h01]
    constructor <;> rw [hHdef] <;> linarith

/-- The decay ratio between consecutive items: `q = e^{−T/τ}`. -/
noncomputable def ratio (τ T : ℝ) : ℝ := Real.exp (-T / τ)

theorem ratio_pos (τ T : ℝ) : 0 < ratio τ T := Real.exp_pos _

theorem ratio_lt_one {τ T : ℝ} (hτ : 0 < τ) (hT : 0 < T) : ratio τ T < 1 := by
  unfold ratio
  rw [← Real.exp_zero]
  exact Real.exp_lt_exp.mpr (div_neg_of_neg_of_pos (neg_lt_zero.mpr hT) hτ)

/-- The item's share of a graded address over the item and its `n` predecessors. -/
noncomputable def share (τ T d : ℝ) (n : ℕ) : ℝ :=
  elig τ d / ∑ j ∈ range (n + 1), elig τ (d + j * T)

theorem elig_step (τ T d : ℝ) (j : ℕ) : elig τ (d + j * T) = elig τ d * ratio τ T ^ j := by
  unfold elig ratio
  rw [← Real.exp_nat_mul, ← Real.exp_add]
  congr 1
  ring

/-- THE GRADED ADDRESS, exactly: the item's share is `(1 − q)/(1 − q^{n+1})`, whatever the delay. -/
theorem share_eq {τ T : ℝ} (hτ : 0 < τ) (hT : 0 < T) (d : ℝ) (n : ℕ) :
    share τ T d n = (1 - ratio τ T) / (1 - ratio τ T ^ (n + 1)) := by
  have hq1 := ratio_lt_one hτ hT
  have hq0 := ratio_pos τ T
  have hne : ratio τ T ≠ 1 := ne_of_lt hq1
  have hpow : ratio τ T ^ (n + 1) < 1 := pow_lt_one₀ hq0.le hq1 (Nat.succ_ne_zero n)
  have he : 0 < elig τ d := Real.exp_pos _
  have h1 : (ratio τ T - 1) ≠ 0 := sub_ne_zero.mpr hne
  have h2 : (1 - ratio τ T ^ (n + 1)) ≠ 0 := by linarith
  have h3 : (1 - ratio τ T) ≠ 0 := by linarith
  have hsum : ∑ j ∈ range (n + 1), elig τ (d + j * T)
      = elig τ d * ((1 - ratio τ T ^ (n + 1)) / (1 - ratio τ T)) := by
    simp_rw [elig_step τ T d, ← mul_sum, geom_sum_eq hne]
    congr 1
    rw [div_eq_div_iff h1 h3]
    ring
  unfold share
  rw [hsum]
  field_simp

/-- The item keeps at least `1 − q` of the credit. -/
theorem share_ge {τ T : ℝ} (hτ : 0 < τ) (hT : 0 < T) (d : ℝ) (n : ℕ) :
    1 - ratio τ T ≤ share τ T d n := by
  rw [share_eq hτ hT]
  have hq1 := ratio_lt_one hτ hT
  have hq0 := ratio_pos τ T
  have hpow0 : 0 < ratio τ T ^ (n + 1) := pow_pos hq0 _
  have hpow1 : ratio τ T ^ (n + 1) < 1 := pow_lt_one₀ hq0.le hq1 (Nat.succ_ne_zero n)
  rw [le_div_iff₀ (by linarith)]
  nlinarith

/-- At most `q` of the credit goes to earlier items. -/
theorem misattributed_le {τ T : ℝ} (hτ : 0 < τ) (hT : 0 < T) (d : ℝ) (n : ℕ) :
    1 - share τ T d n ≤ ratio τ T := by
  have := share_ge hτ hT d n
  linarith

/-- The lever: misattribution at most `ε` iff `τ ≤ T / log(1/ε)`. -/
theorem misattributed_le_iff {τ T ε : ℝ} (hτ : 0 < τ) (hε0 : 0 < ε) (hε1 : ε < 1) :
    ratio τ T ≤ ε ↔ τ ≤ T / Real.log ε⁻¹ := by
  have hL : 0 < Real.log ε⁻¹ := Real.log_pos (one_lt_inv₀ hε0 |>.mpr hε1)
  unfold ratio
  rw [← Real.le_log_iff_exp_le hε0, le_div_iff₀ hL, div_le_iff₀ hτ, Real.log_inv] at *
  constructor <;> intro h <;> nlinarith

/-- THE UNIFORM CYCLE'S EXACT ADDRESS: at `T = 35` and the pulse 19 after the cycle's start, `τ = 20` with `θ = e^{−3/2}`
(horizon 30) addresses only the item's own slot, for every delay in `[0, 30]`. -/
theorem organism_exact :
    horizon 20 (Real.exp (-(3 / 2))) = 30 ∧
    (∀ d ∈ Set.Icc (0 : ℝ) 30, ∀ j : ℕ, (Real.exp (-(3 / 2)) ≤ elig 20 (d + j * 35) ↔ j = 0)) ∧
    (19 : ℝ) ∈ Set.Icc (0 : ℝ) 30 := by
  have hH : horizon 20 (Real.exp (-(3 / 2))) = 30 := by
    unfold horizon
    rw [Real.log_inv, Real.log_exp]
    norm_num
  refine ⟨hH, ?_, ⟨by norm_num, by norm_num⟩⟩
  rintro d ⟨hd0, hd1⟩
  rw [exact_iff (by norm_num) (Real.exp_pos _) (by norm_num), hH]
  constructor <;> linarith

/-- THE UNIFORM CYCLE'S GRADED ADDRESS: at `T = 35` with `τ = 10`, less than `1/30` of the credit goes to earlier
items, whatever the delay and the number of earlier items. -/
theorem organism_graded (d : ℝ) (n : ℕ) : 1 - share 10 35 d n < 1 / 30 := by
  refine lt_of_le_of_lt (misattributed_le (by norm_num) (by norm_num) d n) ?_
  unfold ratio
  have he : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have hhalf : (1.5 : ℝ) ≤ Real.exp (1 / 2) := by
    have := Real.add_one_le_exp (1 / 2 : ℝ)
    linarith
  have h35 : Real.exp (35 / 10) = Real.exp 1 ^ 3 * Real.exp (1 / 2) := by
    rw [← Real.exp_nat_mul, ← Real.exp_add]
    norm_num
  have hcube : (2.7182818283 : ℝ) ^ 3 < Real.exp 1 ^ 3 := by
    exact pow_lt_pow_left₀ he (by norm_num) (by norm_num)
  have hbig : (30 : ℝ) < Real.exp (35 / 10) := by
    rw [h35]
    nlinarith [Real.exp_pos 1, Real.exp_pos (1 / 2 : ℝ)]
  have : Real.exp (-35 / 10) = (Real.exp (35 / 10))⁻¹ := by
    rw [← Real.exp_neg]
    norm_num
  rw [this, inv_lt_comm₀ (Real.exp_pos _) (by norm_num)]
  norm_num
  linarith

def node_elig_ge_iff : NodeMeta :=
  { decl := ``elig_ge_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "THE HORIZON: an eligibility trace e^(-a/tau) is at least theta (0 < theta) exactly while the age a is at most tau log(1/theta)",
    paper := "StreamAddress.lean; v15/DESIGN.md 11.205 step 5" }

def node_exact_iff : NodeMeta :=
  { decl := ``exact_iff, rung := 0, kind := .proven, root := .unrooted,
    title := "THE EXACT ADDRESS: items every T > 0, a pulse d after its item's onset, slots addressed while their trace is at least theta: the pulse addresses its own item's slot and no earlier one iff d <= tau log(1/theta) < d + T",
    paper := "StreamAddress.lean; v15/DESIGN.md 11.205 step 5" }

def node_jitter_exact_iff : NodeMeta :=
  { decl := ``jitter_exact_iff, rung := 0, kind := .proven, root := .unrooted,
    title := "The address is exact for every delay d in [d0, d1] iff the horizon sits in [d1, d0 + T)",
    paper := "StreamAddress.lean" }

def node_exists_exact_iff : NodeMeta :=
  { decl := ``exists_exact_iff, rung := 0, kind := .proven, root := .unrooted,
    title := "THE JITTER LAW: for 0 <= d0 <= d1 a threshold in (0, 1) exact for every delay in [d0, d1] exists iff d1 - d0 < T: the reward's jitter must stay below one cycle",
    paper := "StreamAddress.lean; v15/DESIGN.md 11.205 step 5" }

def node_share_eq : NodeMeta :=
  { decl := ``share_eq, rung := 0, kind := .proven, root := .unrooted,
    title := "THE GRADED ADDRESS: with credit in proportion to the traces of the item and its n predecessors, the item's share is (1 - q)/(1 - q^(n+1)), q = e^(-T/tau), whatever the delay",
    paper := "StreamAddress.lean" }

def node_misattributed_le : NodeMeta :=
  { decl := ``misattributed_le, rung := 0, kind := .proven, root := .unrooted,
    title := "A graded address misattributes at most q = e^(-T/tau) of the credit to earlier items, whatever the delay and their number",
    paper := "StreamAddress.lean" }

def node_misattributed_le_iff : NodeMeta :=
  { decl := ``misattributed_le_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The lever: for 0 < eps < 1, e^(-T/tau) <= eps iff tau <= T/log(1/eps)",
    paper := "StreamAddress.lean" }

def node_organism_exact : NodeMeta :=
  { decl := ``organism_exact, rung := 0, kind := .proven, root := .unrooted,
    title := "THE UNIFORM CYCLE'S EXACT ADDRESS: at T = 35 time units with the pulse at the recall's end (19 after the cycle's start), tau = 20 and theta = e^(-3/2) (horizon 30) address only the item's own slot for every delay in [0, 30]",
    paper := "StreamAddress.lean; v15/DESIGN.md 11.205" }

def node_organism_graded : NodeMeta :=
  { decl := ``organism_graded, rung := 0, kind := .proven, root := .unrooted,
    title := "THE UNIFORM CYCLE'S GRADED ADDRESS: at T = 35 and tau = 10 less than 1/30 of the credit goes to earlier items, whatever the delay and their number",
    paper := "StreamAddress.lean; v15/DESIGN.md 11.205" }

end Foundation.Rung0.StreamAddress
