/-
Rung 0 (a substrate design, stated over its own representation) — HOW MANY CONTEXTS A BANK OF BELLS CAN TELL APART, AND
WHEN A SPLIT ON A CONTEXT MISMATCH FIRES EXACTLY ON THE FOREIGN CONTEXTS.

DESIGN 11.106 (stage 2 at scale). A context is the pattern of the bells (D of them) at a cue's onset, read relative to
their slow averages. A memory's context row, learned where its answer works, points along its own context. Two facts
decide whether splitting on a context MISMATCH (not on confidence; CrossingScaling.lean) scales to many contexts:

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `mismatch_separates` (THE MARGIN): if the contexts are unit vectors whose pairwise overlaps are at most `μ`, a row
  within `ε` of its own context reads at least `1 - ε` there and at most `μ + ε` in any other. So a bar strictly between
  (possible when `μ + 2ε < 1`) fires on exactly the failures in foreign contexts and never in the memory's own: at most
  K - 1 splits for K contexts, each at its context's first failure.
* `frame_identity`: the sum of the squared overlaps of K vectors equals the sum of the squared entries of their D x D
  frame operator.
* `welch` (THE CEILING): for K unit vectors in D dimensions the squared overlaps sum to at least K²/D, so
  `welch_max`: some pair overlaps by at least `(K - D) / (D (K - 1))` (squared). Exactly orthogonal contexts number at
  most D (the canon's AddressedBank: `orthonormal_address_capacity_le_finrank`); beyond D the overlaps must grow, slowly:
  at a fixed margin μ the ceiling allows contexts far beyond D (random codes reach overlaps about √(log K / D), the
  Johnson-Lindenstrauss regime; not proven here).

* `leaky_closed`, `contrastive_target`, `contrastive_shorter` (THE ROWS' FIXED POINTS, DESIGN 11.110): a leaky row
  written with `v` closes on `v` as `k ^ n`; with contexts averaging to zero, a contrastive row's target is `2 p μS`, so
  it is strictly shorter than the rewarded row's `μS` whenever the success rate `p` is below 1/2.
* `group_margin`, `group_separates` (A ROW FOR A GROUP, DESIGN 11.112): when contexts share answers, one memory serves a
  group of `m` of them and its row is the group's sum. It reads at least `1 - (m - 1) μ` in each member and at most
  `m μ` elsewhere, so the group is told from the rest whenever `(2m - 1) μ < 1`. With A actions and K contexts in
  groups of K/A, that is `K < A (1 + μ) / (2 μ)`: grouping trades memories for margin, while one memory per context
  (m = 1) needs only `μ < 1`.

SCOPE: real vectors; a context is identified with its bell pattern (the bells' noise is the `ε`); the race that turns a
row's reading into a win is left to ContextGain.lean and the experiments.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ContextCapacity

open Finset Foundation.Meta

variable {K D : ℕ}

/-- The overlap of two contexts (the real inner product of their bell patterns). -/
def ov (x y : Fin D → ℝ) : ℝ := ∑ a, x a * y a

/-- **THE MARGIN.** A row `r` within `ε` of its own unit context `x j` (in the sense that its overlap with every unit
context differs from that context's by at most `ε`) reads at least `1 - ε` in its own context and at most `μ + ε` in any
other whose overlap with `x j` is at most `μ`. -/
theorem mismatch_separates (x : Fin K → Fin D → ℝ) (r : Fin D → ℝ) (j : Fin K) (μ ε : ℝ)
    (hunit : ov (x j) (x j) = 1) (hμ : ∀ i, i ≠ j → |ov (x i) (x j)| ≤ μ)
    (hr : ∀ i, |ov r (x i) - ov (x j) (x i)| ≤ ε) :
    1 - ε ≤ ov r (x j) ∧ ∀ i, i ≠ j → ov r (x i) ≤ μ + ε := by
  refine ⟨?_, fun i hi => ?_⟩
  · have h := hr j
    rw [hunit] at h
    linarith [neg_abs_le (ov r (x j) - 1)]
  · have h := hr i
    have hs : ov (x j) (x i) = ov (x i) (x j) := by unfold ov; exact Finset.sum_congr rfl (fun a _ => mul_comm _ _)
    have h2 := hμ i hi
    rw [hs] at h
    have := le_abs_self (ov r (x i) - ov (x i) (x j))
    have := le_abs_self (ov (x i) (x j))
    linarith

/-- With the bar strictly inside the margin the split fires exactly on foreign contexts. -/
theorem bar_exact (x : Fin K → Fin D → ℝ) (r : Fin D → ℝ) (j : Fin K) (μ ε θ : ℝ)
    (hunit : ov (x j) (x j) = 1) (hμ : ∀ i, i ≠ j → |ov (x i) (x j)| ≤ μ)
    (hr : ∀ i, |ov r (x i) - ov (x j) (x i)| ≤ ε) (hlo : μ + ε < θ) (hhi : θ < 1 - ε) :
    ¬ ov r (x j) < θ ∧ ∀ i, i ≠ j → ov r (x i) < θ := by
  obtain ⟨h1, h2⟩ := mismatch_separates x r j μ ε hunit hμ hr
  exact ⟨by linarith, fun i hi => by linarith [h2 i hi]⟩

/-- Exchanging the order of a four-fold finite sum. -/
theorem sum_swap4 (F : Fin K → Fin K → Fin D → Fin D → ℝ) :
    ∑ i, ∑ j, ∑ a, ∑ b, F i j a b = ∑ a, ∑ b, ∑ i, ∑ j, F i j a b := by
  calc ∑ i, ∑ j, ∑ a, ∑ b, F i j a b = ∑ i, ∑ a, ∑ j, ∑ b, F i j a b := by
        apply Finset.sum_congr rfl; intro i _; exact Finset.sum_comm
    _ = ∑ a, ∑ i, ∑ j, ∑ b, F i j a b := Finset.sum_comm
    _ = ∑ a, ∑ i, ∑ b, ∑ j, F i j a b := by
        apply Finset.sum_congr rfl; intro a _; apply Finset.sum_congr rfl; intro i _; exact Finset.sum_comm
    _ = ∑ a, ∑ b, ∑ i, ∑ j, F i j a b := by
        apply Finset.sum_congr rfl; intro a _; exact Finset.sum_comm

/-- **THE FRAME IDENTITY.** -/
theorem frame_identity (x : Fin K → Fin D → ℝ) :
    ∑ i, ∑ j, (∑ a, x i a * x j a) ^ 2 = ∑ a, ∑ b, (∑ i, x i a * x i b) ^ 2 := by
  have lhs : ∀ i j, (∑ a, x i a * x j a) ^ 2 = ∑ a, ∑ b, x i a * x j a * (x i b * x j b) := by
    intro i j; rw [sq, Finset.sum_mul_sum]
  have rhs : ∀ a b, (∑ i, x i a * x i b) ^ 2 = ∑ i, ∑ j, x i a * x i b * (x j a * x j b) := by
    intro a b; rw [sq, Finset.sum_mul_sum]
  simp_rw [lhs, rhs]
  rw [sum_swap4 (fun i j a b => x i a * x j a * (x i b * x j b))]
  apply Finset.sum_congr rfl; intro a _; apply Finset.sum_congr rfl; intro b _
  apply Finset.sum_congr rfl; intro i _; apply Finset.sum_congr rfl; intro j _
  ring

/-- **THE CEILING (Welch).** K unit vectors in D dimensions: their squared overlaps sum to at least K²/D. -/
theorem welch (x : Fin K → Fin D → ℝ) (hunit : ∀ i, ∑ a, x i a ^ 2 = 1) (hD : 0 < D) :
    (K : ℝ) ^ 2 / D ≤ ∑ i, ∑ j, (∑ a, x i a * x j a) ^ 2 := by
  rw [frame_identity]
  have h1 : ∑ a, (∑ i, x i a * x i a) ^ 2 ≤ ∑ a, ∑ b, (∑ i, x i a * x i b) ^ 2 := by
    apply Finset.sum_le_sum; intro a _
    exact Finset.single_le_sum (f := fun b => (∑ i, x i a * x i b) ^ 2) (fun b _ => sq_nonneg _)
      (Finset.mem_univ a)
  have h2 : (∑ a, ∑ i, x i a * x i a) ^ 2 ≤ (D : ℝ) * ∑ a, (∑ i, x i a * x i a) ^ 2 := by
    have := sq_sum_le_card_mul_sum_sq (s := (Finset.univ : Finset (Fin D))) (f := fun a => ∑ i, x i a * x i a)
    simpa using this
  have h3 : ∑ a, ∑ i, x i a * x i a = K := by
    rw [Finset.sum_comm]
    simp [← sq, hunit]
  rw [h3] at h2
  have hDpos : (0 : ℝ) < D := by exact_mod_cast hD
  rw [div_le_iff₀ hDpos]
  nlinarith

/-- Some pair of K > D unit contexts overlaps by at least `(K - D) / (D (K - 1))` (squared). -/
theorem welch_max (x : Fin K → Fin D → ℝ) (hunit : ∀ i, ∑ a, x i a ^ 2 = 1) (hD : 0 < D) (hK : 1 < K)
    (μ : ℝ) (hμ : ∀ i j, i ≠ j → (∑ a, x i a * x j a) ^ 2 ≤ μ) :
    ((K : ℝ) - D) / (D * (K - 1)) ≤ μ := by
  have hw := welch x hunit hD
  have hdiag : ∀ i, (∑ a, x i a * x i a) ^ 2 = 1 := by intro i; simp [← sq, hunit]
  have hsplit : ∑ i, ∑ j, (∑ a, x i a * x j a) ^ 2 ≤ K + K * (K - 1) * μ := by
    have hrow : ∀ i, ∑ j, (∑ a, x i a * x j a) ^ 2 ≤ 1 + (K - 1) * μ := by
      intro i
      rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i), hdiag i]
      have hcard : ((Finset.univ.erase i).card : ℝ) = K - 1 := by
        rw [Finset.card_erase_of_mem (Finset.mem_univ i)]; simp [Nat.cast_sub (by omega : 1 ≤ K)]
      have : ∑ j ∈ Finset.univ.erase i, (∑ a, x i a * x j a) ^ 2 ≤ ∑ j ∈ Finset.univ.erase i, μ := by
        apply Finset.sum_le_sum; intro j hj
        exact hμ i j (Finset.ne_of_mem_erase hj).symm
      rw [Finset.sum_const, nsmul_eq_mul, hcard] at this
      linarith
    calc ∑ i, ∑ j, (∑ a, x i a * x j a) ^ 2 ≤ ∑ _i : Fin K, (1 + (K - 1) * μ) := Finset.sum_le_sum (fun i _ => hrow i)
      _ = K + K * (K - 1) * μ := by simp; ring
  have hDpos : (0 : ℝ) < D := by exact_mod_cast hD
  have hK1 : (0 : ℝ) < K - 1 := by
    have : (1 : ℝ) < K := by exact_mod_cast hK
    linarith
  rw [div_le_iff₀ (by positivity)]
  have hKD : (K : ℝ) ^ 2 ≤ D * (K + K * (K - 1) * μ) := by
    have := le_trans hw hsplit
    rw [div_le_iff₀ hDpos] at this
    linarith
  have hKpos : (0 : ℝ) < K := by linarith
  nlinarith

/-! ## The rows' fixed points (DESIGN 11.110)

A row is a leaky trace: each write keeps `k` of it and adds `1 - k` of what is written. Written with a constant `v`, it
closes on `v` geometrically. Averaged over trials, the "rewarded" row is written with the mean of the success contexts
`μS`; a "contrastive" row with `p μS - (1 - p) μF` (`p` the success rate, `μF` the mean failure context). Read relative
to the bells' slow averages, the contexts average to zero, `p μS + (1 - p) μF = 0`, so the contrastive row closes on
`2 p μS`: the same direction, `2p` of the length. -/

/-- The leaky trace's closed form: after `n` writes of `v`, the distance to `v` has shrunk by `k ^ n`. -/
theorem leaky_closed (k v w0 : ℝ) : ∀ n : ℕ,
    (Nat.rec w0 (fun _ w => k * w + (1 - k) * v) n : ℝ) - v = k ^ n * (w0 - v) := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [pow_succ] at *
    linear_combination k * ih

/-- **THE CONTRASTIVE ROW'S TARGET.** With contexts averaging to zero, `p μS - (1 - p) μF = 2 p μS`, componentwise. -/
theorem contrastive_target (p : ℝ) (μS μF : Fin D → ℝ) (hzero : ∀ a, p * μS a + (1 - p) * μF a = 0) (a : Fin D) :
    p * μS a - (1 - p) * μF a = 2 * p * μS a := by
  have := hzero a
  linarith

/-- **SHORTER BELOW ONE HALF.** If `0 ≤ p < 1/2` and the success mean is not zero, the contrastive target `2 p μS` is
strictly shorter than the rewarded row's target `μS`. -/
theorem contrastive_shorter (p : ℝ) (μS : Fin D → ℝ) (hp0 : 0 ≤ p) (hp : p < 1 / 2) (hS : 0 < ov μS μS) :
    ov (fun a => 2 * p * μS a) (fun a => 2 * p * μS a) < ov μS μS := by
  have h : ov (fun a => 2 * p * μS a) (fun a => 2 * p * μS a) = (2 * p) ^ 2 * ov μS μS := by
    unfold ov
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl (fun a _ => by ring)
  rw [h]
  have h4 : (2 * p) ^ 2 < 1 := by nlinarith
  nlinarith

/-! ## A row that serves a group of contexts (DESIGN 11.112)

With A actions and K > A contexts, contexts share answers, and one memory per answer serves a group of m = K/A
contexts. Its row, written where its answer works, closes on the sum of its group's contexts (up to scale). The margin
between the group and the rest shrinks with m: the group bar exists only while `(2m - 1) μ < 1`. -/

/-- The sum of a group's contexts. -/
def groupRow (x : Fin K → Fin D → ℝ) (G : Finset (Fin K)) : Fin D → ℝ := fun a => ∑ j ∈ G, x j a

theorem ov_groupRow (x : Fin K → Fin D → ℝ) (G : Finset (Fin K)) (i : Fin K) :
    ov (groupRow x G) (x i) = ∑ j ∈ G, ov (x j) (x i) := by
  unfold ov groupRow
  simp_rw [Finset.sum_mul]
  exact Finset.sum_comm

/-- **THE GROUP MARGIN.** Unit contexts whose pairwise overlaps are at most `μ` in size: the sum of a group `G` of `m`
contexts reads at least `1 - (m - 1) μ` in each member and at most `m μ` in each non-member. -/
theorem group_margin (x : Fin K → Fin D → ℝ) (G : Finset (Fin K)) (μ : ℝ)
    (hunit : ∀ i, ov (x i) (x i) = 1) (hμ : ∀ i j, i ≠ j → |ov (x i) (x j)| ≤ μ) :
    (∀ i ∈ G, 1 - ((G.card : ℝ) - 1) * μ ≤ ov (groupRow x G) (x i)) ∧
    (∀ i, i ∉ G → ov (groupRow x G) (x i) ≤ (G.card : ℝ) * μ) := by
  constructor
  · intro i hi
    rw [ov_groupRow, ← Finset.add_sum_erase _ _ hi, hunit i]
    have hlow : ∀ j ∈ G.erase i, -μ ≤ ov (x j) (x i) := fun j hj => by
      have h := hμ j i (Finset.ne_of_mem_erase hj)
      linarith [neg_abs_le (ov (x j) (x i))]
    have hs := Finset.sum_le_sum hlow
    rw [Finset.sum_const, Finset.card_erase_of_mem hi, nsmul_eq_mul] at hs
    have hc : (((G.card - 1 : ℕ)) : ℝ) = (G.card : ℝ) - 1 := by
      rw [Nat.cast_sub (Finset.card_pos.mpr ⟨i, hi⟩)]
      simp
    rw [hc] at hs
    linarith
  · intro i hi
    rw [ov_groupRow]
    have hup : ∀ j ∈ G, ov (x j) (x i) ≤ μ := fun j hj => by
      have h := hμ j i (fun h => hi (h ▸ hj))
      linarith [le_abs_self (ov (x j) (x i))]
    have hs := Finset.sum_le_sum hup
    rw [Finset.sum_const, nsmul_eq_mul] at hs
    linarith

/-- **THE GROUP BAR.** If `(2m - 1) μ < 1`, the group's row reads more in every member than in any non-member, so a bar
between `m μ` and `1 - (m - 1) μ` tells the group from the rest exactly. -/
theorem group_separates (x : Fin K → Fin D → ℝ) (G : Finset (Fin K)) (μ : ℝ)
    (hunit : ∀ i, ov (x i) (x i) = 1) (hμ : ∀ i j, i ≠ j → |ov (x i) (x j)| ≤ μ)
    (hsep : (2 * (G.card : ℝ) - 1) * μ < 1) :
    ∀ i ∈ G, ∀ k, k ∉ G → ov (groupRow x G) (x k) < ov (groupRow x G) (x i) := by
  intro i hi k hk
  obtain ⟨h1, h2⟩ := group_margin x G μ hunit hμ
  have := h1 i hi
  have := h2 k hk
  nlinarith

/-! ## Bounded theorem-graph surface -/

def node_bar_exact : NodeMeta :=
  { decl := ``bar_exact, rung := 0, kind := .proven, root := .mathematics,
    title := "With contexts overlapping by at most mu and rows within eps of their own context, a mismatch bar between mu + eps and 1 - eps fires on exactly the foreign contexts",
    paper := "ContextCapacity.lean" }

def node_welch : NodeMeta :=
  { decl := ``welch, rung := 0, kind := .proven, root := .mathematics,
    title := "The squared overlaps of K unit vectors in D dimensions sum to at least K^2/D (Welch)",
    paper := "ContextCapacity.lean" }

def node_welch_max : NodeMeta :=
  { decl := ``welch_max, rung := 0, kind := .proven, root := .mathematics,
    title := "Among K unit contexts in D bells some pair overlaps by at least (K - D)/(D(K - 1)), squared",
    paper := "ContextCapacity.lean" }

def node_group_separates : NodeMeta :=
  { decl := ``group_separates, rung := 0, kind := .proven, root := .mathematics,
    title := "A row summing a group of m unit contexts (overlaps at most mu) reads more in every member than in any other context whenever (2m - 1) mu < 1",
    paper := "ContextCapacity.lean" }

def node_contrastive_shorter : NodeMeta :=
  { decl := ``contrastive_shorter, rung := 0, kind := .proven, root := .mathematics,
    title := "With contexts averaging to zero, a contrastive row settles at 2p of the rewarded row's length: shorter whenever the success rate p is below 1/2",
    paper := "ContextCapacity.lean" }

end Foundation.Rung0.ContextCapacity
