/-
Rung 0 (a substrate design, stated over its own representation) — THE PROTECTED SHARE: A READING'S CONTEXT SHARE CAN
GROW ONLY BY SPENDING THE OVERLAP THAT PROTECTS SURE ANSWERS; THE PROTECTION BOUNDS THE SHARE; A BIAS LINE CAN CARRY THE
PROTECTION, SO THE MARKS STAY LOCAL.

DESIGN 11.202. At 64 back the organism's onset reading (a unit vector) is about 66-80% a part shared by every context
(the fixed fillers' echo), 5-8% context, and the rest within-context noise (DESIGN 11.200-11.201). ReadingBudget: a
delta row needs about 1/(η s²) consistent writes, `s²` the context share. MarkingSpread: the shared part makes the
readings of different contexts overlap, so one failure write marks a memory in every context (the families grow past the
sibling search's bound); but the same spread protects a sure answer: `as_built_protects` needs the overlap at least
53/100 with η = 1/2, θ = 3/20, M = 9/20. ReadingBudget Part D (`bandShare`, `share_two_mono`, `bandShare_reweight_ge`)
shows that reweighting the bands toward those that carry the context raises the share. Nothing yet said what that does
to the overlap, i.e. to the protection. This file does, and derives a design that keeps the protection without spreading
the marks: a designed constant input (the bias line) carries the overlap, and marks are judged on the rest of the
reading.

THE MODEL. `n ≥ 2` contexts. The reading of context `c` is `x_c = √Γ u + y_c` plus within-context noise: `u` a unit
direction shared by every context and orthogonal to every context part `y_c`, the context parts centered
(`∑_c y_c = 0`). The reading's power splits into the shares Γ (shared), B (context: the mean of `‖y_c‖²`) and Ω
(within), `Γ + B + Ω = 1`, all ≥ 0. A row learns by the delta rule (`deltaStep`, MarkingSpread). A failure write on the
reading `a` COUNTS against a sure answer when the row's match there is at least the bar θ; it PROTECTS the answer on
another context's reading `b` when it leaves the match there under θ. The protection threshold (DESIGN's ρ⋆) is an
overlap level, written `ρ` in the statements (`ρf`, `ρs` are the fast and slow band groups' overlaps).

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
Part A — the three parts of a reading and its overlap.
* `centered_pair_sum` (THE MEAN OVERLAP OF ANY CENTERED FAMILY): for context parts summing to zero, the overlaps over
  the ordered pairs of different contexts sum to `−∑_c ‖y_c‖²`; `pair_count`: there are `n (n − 1)` such pairs;
  `centered_pair_mean`: their mean is `−B/(n − 1)`, `B` the mean of the `‖y_c‖²`. This holds for ANY centered context
  parts, not only a regular simplex: it is why a measured mean overlap can be compared with `overlapOf` (11.202's
  screen: on all 10 runs the measured mean overlap equals the shared share minus s²/7 to three decimals, 8 contexts).
* `shared_plus_centered_inner`: `⟪√Γ u + y_c, √Γ u + y_d⟫ = Γ + ⟪y_c, y_d⟫` (`u` a unit orthogonal to both, `Γ ≥ 0`);
  `mean_reading_overlap`: the mean overlap of different contexts' noiseless readings is
  `overlapOf Γ B n = Γ − B/(n − 1)`.
Part B — the protection threshold and the protected share.
* `deltaStep_inner`, `counted_failure_lowers`: MarkingSpread's spread law and counted-failure bound, restated.
* `protects_of_overlap`: a counted failure on `a` leaves the match on `b` (at most `M` before) under θ when the readings
  overlap by more than `protectStar η θ M = (M − θ)/(η (1 + θ))`; `as_built_star`: as built it is 12/23 < 0.53.
* `protected_share_iff`, `protected_share_bound` (THE PROTECTION BOUNDS THE SHARE): with `Γ + B + Ω = 1`, the mean
  overlap is at least `ρ` iff `B ≤ (n − 1)/n (1 − ρ − Ω)`.
* `share_headroom` (THE EXCESS OVERLAP IS LOST SHARE): `Bmax − B = (n − 1)/n (overlapOf Γ B n − ρ)`, an identity: at
  fixed within noise the context share a reading could still gain under the protection is (n − 1)/n times its overlap in
  excess of the threshold, and the share grows only by spending overlap.
* `as_built_bound`: 8 contexts and `ρ = 12/23`: `B ≤ 7/8 (11/23 − Ω)`; with `Ω ≥ 3/25`, `B ≤ 721/2300` (about 0.31).
Part C — band reweighting moves the share and the overlap along the same mediant.
* `bandShare_sub_smul`, `overlap_bandShare`: the reading's overlap is the band-power-weighted mean of the bands'
  overlaps `γ_b − β_b/(n − 1)` with the same weights as its share is of the bands' shares: any band reweighting moves
  both.
* Two groups, fast and slow, the slow group's power scaled by the gain κ: `twoMix` (ReadingBudget's `twoShare`, for any
  per-group value; `twoMix_eq_bandShare`, `twoMix_overlap`, `twoMix_eq_lerp`). `twoMix_mono`, `twoMix_mono_lt`: raising
  κ raises the mix iff the slow group's value is the larger.
* `kappaStar_spec`: for `ρs < ρ < ρf` the gain `kappaStar = Af (ρf − ρ)/(As (ρ − ρs))` is positive and puts the overlap
  exactly at `ρ` (`kappaStar_weight`: the slow group then weighs `(ρf − ρ)/(ρf − ρs)`); `protected_two_iff`: the overlap
  stays at least `ρ` iff `κ ≤ kappaStar`.
* `protected_two_share` (THE SHARE AT THE PROTECTION BOUNDARY): there the share is `βf + (βs − βf)(ρf − ρ)/(ρf − ρs)`,
  the groups' shares interpolated along their overlaps, whatever their powers. `protected_two_max`: when the slow group
  carries the larger share, no slow gain that keeps the protection gives more.
Part D — the bias line: the protection carried by a designed constant input.
* The model: the reading centered (shared part removed; shares `Bc + Ωc = 1`), scaled by `√(1 − c)`, plus a constant
  unit line `e` of power `c ∈ [0, 1)` orthogonal to it (`biasReading`): shares `c`, `(1 − c) Bc`, `(1 − c) Ωc`.
* `biasOverlap c Bc n = c − (1 − c) Bc/(n − 1)` (`biasOverlap_eq`: `overlapOf` at those shares); `cStar`;
  `bias_protects_iff`, `bias_protects_lt_iff`: the bias reading's mean overlap is at least (above) `ρ` iff `c` is at
  least (above) `cStar ρ Bc n`; `cStar_mem`: for `0 ≤ ρ < 1`, `ρ ≤ cStar < 1`, a legal power.
* `bias_attains` (THE BIAS LINE REACHES THE BOUND): at `c = cStar` the mean overlap is `ρ` and the context share
  `(1 − c) Bc` is `protected_share_bound`'s maximum at the reading's own within share: no reading with that within share
  whose mean overlap is at least `ρ` has a larger context share. `bias_share_eq`, `bias_share_mono`: that share is
  `(1 − ρ) Bc/(1 + Bc/(n − 1))` and rises with `Bc`: the line pays for the protection, and raising the centered
  reading's own share no longer spends it.
* `bias_gain`: on an as-built reading (`Bc = B/(B + Ω)`) the bias line multiplies the share by `(1 − c)/(1 − Γ)`, more
  than 1 iff `c < Γ`. `bias_dominates`: the as-built reading is itself the bias reading at `c = Γ`, so a protected one
  has `Γ ≥ cStar`, and the bias line at `cStar` keeps the protection with at least its share.
* `bias_separates` (THE MARK STAYS LOCAL, THE PROTECTION STAYS), from `biasReading_inner`, `bias_context_step` and
  `bias_full_step`: one counted failure write on the bias reading never lowers the match of another context's context
  part `√(1 − c) z'` (centered parts overlapping `⟪z, z'⟫ ≤ 0`): it rises by `η (1 + m)(1 − c)(−⟪z, z'⟫) ≥ 0`, so marks
  judged on the context part alone stay where they were made (MarkingSpread's `centered_spread_pos` in this model); the
  full match there falls by at least `η (1 + θ) biasOverlap c Bc n` (for a pair overlapping at least the mean,
  `⟪z, z'⟫ ≥ −Bc/(n − 1)`), so from at most `M ≥ θ` it ends under the bar when `c > cStar (protectStar η θ M) Bc n`, as
  in `protects_of_overlap` (strictly above: at `c = cStar` it can end exactly at the bar, and a failure there counts).

SCOPE: the overlaps are the expected overlaps of the noiseless parts. Within-context noise independent across trials
(and of the parts) adds nothing to them in expectation (not a theorem here); per-trial overlaps scatter around them. The
shares are measurements entering as hypotheses. `bandShare` treats the bands as disjoint blocks with additive powers
(the organism normalizes per trial and per row: not modelled). The match is a real inner product (a complex reading
enters through the real part of its inner product, as the rows match). One failure write from given matches, not the
whole learning dynamics. `bias_separates`' fall bound is for a pair of contexts whose centered parts overlap at least
their mean `−Bc/(n − 1)` (a regular simplex has every pair at the mean); a pair below it falls less. Whether the
organism's families stay at the sibling-search bound with marks judged on the context part, and whether it learns
faster, are experiments (DESIGN 11.202 and after), not theorems here. The organism today judges marks and the gate on
one match (as built: the full reading; with `row_center`: the centered one); judging marks on the context part while
failures count on the full match is the design proposed here, not what is built.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ProtectedShare

open Foundation.Meta

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

local notation "⟪" x ", " y "⟫" => @inner ℝ _ _ x y

/-! ## Part A — the three parts of a reading and its overlap -/

/-- The mean overlap between different contexts' readings with shared share `Γ` and context share `B`, among `n`
contexts: `Γ − B/(n − 1)` (`mean_reading_overlap`). -/
noncomputable def overlapOf (Γ B n : ℝ) : ℝ := Γ - B / (n - 1)

/-- **THE MEAN OVERLAP OF ANY CENTERED FAMILY.** If the context parts `y c` sum to zero, their overlaps over the ordered
pairs of different contexts sum to `−∑ ‖y c‖²`: each context's overlaps with the others cancel its own power. -/
theorem centered_pair_sum {n : ℕ} (y : Fin n → E) (hsum : ∑ c, y c = 0) :
    ∑ c, ∑ d with d ≠ c, ⟪y c, y d⟫ = -∑ c, ‖y c‖ ^ 2 := by
  have hrow : ∀ c, ∑ d with d ≠ c, ⟪y c, y d⟫ = ⟪y c, ∑ d, y d⟫ - ‖y c‖ ^ 2 := by
    intro c
    rw [Finset.filter_ne', inner_sum, ← Finset.add_sum_erase _ _ (Finset.mem_univ c), real_inner_self_eq_norm_sq]
    ring
  simp_rw [hrow, hsum, inner_zero_right, zero_sub, Finset.sum_neg_distrib]

/-- There are `n (n − 1)` ordered pairs of different contexts. -/
theorem pair_count (n : ℕ) : ∑ c : Fin n, ∑ d with d ≠ c, (1 : ℝ) = (n : ℝ) * ((n : ℝ) - 1) := by
  have h : ∀ c : Fin n, ∑ d with d ≠ c, (1 : ℝ) = (n : ℝ) - 1 := by
    intro c
    rw [Finset.sum_const, Finset.filter_ne', Finset.card_erase_of_mem (Finset.mem_univ c), Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul, mul_one, Nat.cast_sub (Fin.pos c), Nat.cast_one]
  rw [Finset.sum_congr rfl fun c _ => h c, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]

/-- **THE MEAN IS `−B/(n − 1)`.** If the context parts sum to zero and their powers average `B` (`∑ ‖y c‖² = n B`; in
particular if every `‖y c‖² = B`), their mean overlap over the `n (n − 1)` ordered pairs of different contexts is
`−B/(n − 1)`. -/
theorem centered_pair_mean {n : ℕ} (hn : 2 ≤ n) (y : Fin n → E) (hsum : ∑ c, y c = 0) {B : ℝ}
    (hB : ∑ c, ‖y c‖ ^ 2 = n * B) :
    (∑ c, ∑ d with d ≠ c, ⟪y c, y d⟫) / ((n : ℝ) * ((n : ℝ) - 1)) = -(B / ((n : ℝ) - 1)) := by
  have hn' : (2 : ℝ) ≤ n := by exact_mod_cast hn
  have h0 : (n : ℝ) ≠ 0 := (by linarith : (0 : ℝ) < n).ne'
  have h1 : (n : ℝ) - 1 ≠ 0 := (by linarith : (0 : ℝ) < n - 1).ne'
  rw [centered_pair_sum y hsum, hB]
  field_simp

/-- The shared part adds its power to every overlap: `⟪√Γ u + a, √Γ u + b⟫ = Γ + ⟪a, b⟫` for a unit `u` orthogonal to
`a` and to `b`, and `Γ ≥ 0`. -/
theorem shared_plus_centered_inner (u a b : E) {Γ : ℝ} (hΓ : 0 ≤ Γ) (hu : ‖u‖ = 1) (ha : ⟪u, a⟫ = 0)
    (hb : ⟪u, b⟫ = 0) : ⟪√Γ • u + a, √Γ • u + b⟫ = Γ + ⟪a, b⟫ := by
  have huu : ⟪u, u⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hu, one_pow]
  have ha' : ⟪a, u⟫ = 0 := by rw [real_inner_comm]; exact ha
  simp only [inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right, huu, ha', hb, mul_zero,
    add_zero, zero_add, mul_one]
  rw [Real.mul_self_sqrt hΓ]

/-- **THE MEAN OVERLAP OF THE READINGS.** With the shared part `√Γ u` (`u` a unit orthogonal to every context part,
`Γ ≥ 0`) and centered context parts of mean power `B`, the mean overlap between different contexts' noiseless readings,
over the `n (n − 1)` ordered pairs, is `overlapOf Γ B n = Γ − B/(n − 1)`. -/
theorem mean_reading_overlap {n : ℕ} (hn : 2 ≤ n) (u : E) (y : Fin n → E) {Γ B : ℝ} (hΓ : 0 ≤ Γ)
    (hu : ‖u‖ = 1) (huy : ∀ c, ⟪u, y c⟫ = 0) (hsum : ∑ c, y c = 0) (hB : ∑ c, ‖y c‖ ^ 2 = n * B) :
    (∑ c, ∑ d with d ≠ c, ⟪√Γ • u + y c, √Γ • u + y d⟫) / ((n : ℝ) * ((n : ℝ) - 1)) = overlapOf Γ B n := by
  have hn' : (2 : ℝ) ≤ n := by exact_mod_cast hn
  have h0 : (n : ℝ) ≠ 0 := (by linarith : (0 : ℝ) < n).ne'
  have h1 : (n : ℝ) - 1 ≠ 0 := (by linarith : (0 : ℝ) < n - 1).ne'
  have hsplit : ∑ c, ∑ d with d ≠ c, ⟪√Γ • u + y c, √Γ • u + y d⟫ =
      Γ * ∑ c : Fin n, ∑ d with d ≠ c, (1 : ℝ) + ∑ c, ∑ d with d ≠ c, ⟪y c, y d⟫ := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun d _ => ?_
    rw [shared_plus_centered_inner u (y c) (y d) hΓ hu (huy c) (huy d), mul_one]
  rw [hsplit, pair_count, centered_pair_sum y hsum, hB, overlapOf]
  field_simp
  ring

/-! ## Part B — the protection threshold and the protected share -/

/-- One write of the delta row on reading `a` toward target `y` at step `η` (MarkingSpread's `deltaStep`, restated). -/
def deltaStep (W a : E) (η y : ℝ) : E := W + (η * (y - ⟪W, a⟫)) • a

/-- **THE SPREAD** (MarkingSpread, restated). One write on `a` moves the match on any reading `b` by the write's error
times the readings' overlap. -/
theorem deltaStep_inner (W a b : E) (η y : ℝ) :
    ⟪deltaStep W a η y, b⟫ = ⟪W, b⟫ + η * (y - ⟪W, a⟫) * ⟪a, b⟫ := by
  unfold deltaStep
  rw [inner_add_left, real_inner_smul_left]

/-- **THE COUNTED FAILURE LOWERS EVERY OVERLAPPING CONTEXT** (MarkingSpread, restated). If the failure counted (its
match at least `θ`) and the readings overlap by `ρ ≥ 0`, the match on `b`, at most `M` before, is at most
`M − η (1 + θ) ρ`. -/
theorem counted_failure_lowers (W a b : E) {η θ M : ℝ} (hη : 0 ≤ η) (hρ : 0 ≤ ⟪a, b⟫) (ha : θ ≤ ⟪W, a⟫)
    (hb : ⟪W, b⟫ ≤ M) : ⟪deltaStep W a η (-1), b⟫ ≤ M - η * (1 + θ) * ⟪a, b⟫ := by
  rw [deltaStep_inner]
  have h1 : η * (-1 - ⟪W, a⟫) * ⟪a, b⟫ ≤ η * (-1 - θ) * ⟪a, b⟫ := by
    have : η * ⟪a, b⟫ * (-1 - ⟪W, a⟫) ≤ η * ⟪a, b⟫ * (-1 - θ) :=
      mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg hη hρ)
    nlinarith
  nlinarith

/-- The protection threshold: above this overlap one counted failure (match at least `θ`) takes the match on another
context from at most `M` to under `θ`: `(M − θ)/(η (1 + θ))`. -/
noncomputable def protectStar (η θ M : ℝ) : ℝ := (M - θ) / (η * (1 + θ))

/-- **THE PROTECTION THRESHOLD.** For `η > 0` and `θ > −1`: if the readings overlap non-negatively and by more than
`protectStar η θ M`, a counted failure on `a` leaves the match on `b`, at most `M` before, under the bar `θ`. -/
theorem protects_of_overlap (W a b : E) {η θ M : ℝ} (hη : 0 < η) (hθ : -1 < θ) (hρ : 0 ≤ ⟪a, b⟫)
    (ha : θ ≤ ⟪W, a⟫) (hb : ⟪W, b⟫ ≤ M) (hstar : protectStar η θ M < ⟪a, b⟫) :
    ⟪deltaStep W a η (-1), b⟫ < θ := by
  have h := counted_failure_lowers W a b hη.le hρ ha hb
  have hk : 0 < η * (1 + θ) := mul_pos hη (by linarith)
  rw [protectStar, div_lt_iff₀ hk] at hstar
  linarith

/-- The threshold is non-negative when the lift `M` is at least the bar. -/
theorem protectStar_nonneg {η θ M : ℝ} (hη : 0 < η) (hθ : -1 < θ) (hθM : θ ≤ M) : 0 ≤ protectStar η θ M :=
  div_nonneg (sub_nonneg.2 hθM) (mul_pos hη (by linarith)).le

/-- `η (1 + θ) protectStar η θ M = M − θ`. -/
theorem mul_protectStar {η θ M : ℝ} (hη : 0 < η) (hθ : -1 < θ) : η * (1 + θ) * protectStar η θ M = M - θ := by
  rw [protectStar]
  exact mul_div_cancel₀ _ (mul_pos hη (by linarith)).ne'

/-- **AS BUILT.** With the row step `1/2`, the bar `3/20` and the lift `9/20` the threshold is `12/23` (about 0.522):
MarkingSpread's measured 0.53 sits just above it. -/
theorem as_built_star : protectStar (1 / 2) (3 / 20) (9 / 20) = 12 / 23 ∧ (12 / 23 : ℝ) < 53 / 100 := by
  refine ⟨?_, by norm_num⟩
  rw [protectStar]
  norm_num

/-- The largest context share the protection at threshold `ρ` allows a reading with within share `Ω` among `n`
contexts: `(n − 1)/n (1 − ρ − Ω)` (`protected_share_bound`). -/
noncomputable def Bmax (ρ Ω n : ℝ) : ℝ := (n - 1) / n * (1 - ρ - Ω)

/-- **THE EXCESS OVERLAP IS LOST SHARE.** For shares `Γ + B + Ω = 1` among `n ≥ 2` contexts,
`Bmax ρ Ω n − B = (n − 1)/n (overlapOf Γ B n − ρ)`: at fixed within noise the context share a reading could still gain
under the protection is `(n − 1)/n` times its overlap in excess of the threshold. -/
theorem share_headroom {Γ B Ω ρ n : ℝ} (hn : 2 ≤ n) (hsum : Γ + B + Ω = 1) :
    Bmax ρ Ω n - B = (n - 1) / n * (overlapOf Γ B n - ρ) := by
  have h0 : n ≠ 0 := (by linarith : (0 : ℝ) < n).ne'
  have h1 : n - 1 ≠ 0 := (by linarith : (0 : ℝ) < n - 1).ne'
  have hΓ : Γ = 1 - B - Ω := by linarith
  rw [Bmax, overlapOf, hΓ]
  field_simp
  ring

/-- **THE PROTECTION BOUNDS THE SHARE, EXACTLY.** For shares `Γ + B + Ω = 1` among `n ≥ 2` contexts, the mean overlap is
at least `ρ` iff the context share is at most `(n − 1)/n (1 − ρ − Ω)`. -/
theorem protected_share_iff {Γ B Ω ρ n : ℝ} (hn : 2 ≤ n) (hsum : Γ + B + Ω = 1) :
    ρ ≤ overlapOf Γ B n ↔ B ≤ (n - 1) / n * (1 - ρ - Ω) := by
  have hk : 0 < (n - 1) / n := div_pos (by linarith) (by linarith)
  have h := share_headroom (ρ := ρ) hn hsum
  rw [Bmax] at h
  constructor
  · intro hρ
    linarith [mul_nonneg hk.le (sub_nonneg.2 hρ)]
  · intro hB
    by_contra hc
    linarith [mul_pos hk (sub_pos.2 (not_le.1 hc))]

/-- **THE PROTECTION BOUNDS THE SHARE.** A reading with shares `Γ + B + Ω = 1` among `n ≥ 2` contexts whose mean overlap
is at least the threshold `ρ` has context share `B ≤ (n − 1)/n (1 − ρ − Ω)`. -/
theorem protected_share_bound {Γ B Ω ρ n : ℝ} (hn : 2 ≤ n) (hsum : Γ + B + Ω = 1) (h : ρ ≤ overlapOf Γ B n) :
    B ≤ (n - 1) / n * (1 - ρ - Ω) :=
  (protected_share_iff hn hsum).1 h

/-- **AS BUILT, THE BOUND IN NUMBERS.** With 8 contexts and the as-built threshold `12/23`, a protected reading has
`B ≤ 7/8 (11/23 − Ω)`; with the within share at least `3/25` (DESIGN 11.200-11.201: shared at most 0.80, context at
most 0.08), `B ≤ 721/2300 = 7/8 (11/23 − 3/25)`, about 0.31. -/
theorem as_built_bound {Γ B Ω : ℝ} (hsum : Γ + B + Ω = 1) (hprot : 12 / 23 ≤ overlapOf Γ B 8) :
    B ≤ 7 / 8 * (11 / 23 - Ω) ∧ (3 / 25 ≤ Ω → B ≤ 721 / 2300) := by
  have h := protected_share_bound (by norm_num) hsum hprot
  have e : ((8 : ℝ) - 1) / 8 * (1 - 12 / 23 - Ω) = 7 / 8 * (11 / 23 - Ω) := by ring
  have h' := h.trans_eq e
  exact ⟨h', fun hΩ => by linarith⟩

/-! ## Part C — band reweighting moves the share and the overlap along the same mediant -/

/-- The reading's share of a quantity when band `b` carries pooled power `w b`, of which the quantity holds the share
`β b`: `∑ w β/∑ w` (ReadingBudget's `bandShare`, restated). -/
noncomputable def bandShare {ι : Type*} (s : Finset ι) (w β : ι → ℝ) : ℝ := (∑ b ∈ s, w b * β b) / ∑ b ∈ s, w b

/-- The band mean is linear: `bandShare (γ − k β) = bandShare γ − k bandShare β` (any weights). -/
theorem bandShare_sub_smul {ι : Type*} (s : Finset ι) (w γ β : ι → ℝ) (k : ℝ) :
    bandShare s w (fun b => γ b - k * β b) = bandShare s w γ - k * bandShare s w β := by
  unfold bandShare
  have h : ∑ b ∈ s, w b * (γ b - k * β b) = ∑ b ∈ s, w b * γ b - k * ∑ b ∈ s, w b * β b := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun b _ => by ring
  rw [h]
  ring

/-- **THE OVERLAP IS THE SAME MEDIANT.** With band `b` holding the shared share `γ b` and the context share `β b`, the
band mean of the bands' overlaps `γ b − β b/(n − 1)` is `overlapOf` of the band means of `γ` and `β`, with the same
weights: the reading's overlap moves with any band reweighting exactly as its share does. -/
theorem overlap_bandShare {ι : Type*} (s : Finset ι) (w γ β : ι → ℝ) (n : ℝ) :
    bandShare s w (fun b => overlapOf (γ b) (β b) n) = overlapOf (bandShare s w γ) (bandShare s w β) n := by
  have e : (fun b => overlapOf (γ b) (β b) n) = fun b => γ b - (n - 1)⁻¹ * β b := by
    funext b
    rw [overlapOf]
    ring
  rw [e, bandShare_sub_smul, overlapOf]
  ring

/-- Two groups, fast (pooled power `Af`) and slow (`As`, scaled by the gain `κ`), holding the values `vf`, `vs` (a
share, an overlap, ...): their power-weighted mean `(Af vf + κ As vs)/(Af + κ As)` (ReadingBudget's `twoShare`, for any
per-group value). -/
noncomputable def twoMix (Af As vf vs κ : ℝ) : ℝ := (Af * vf + κ * As * vs) / (Af + κ * As)

/-- `twoMix` is `bandShare` over two bands of powers `Af` and `κ As`. -/
theorem twoMix_eq_bandShare (Af As vf vs κ : ℝ) :
    twoMix Af As vf vs κ = bandShare Finset.univ ![Af, κ * As] ![vf, vs] := by
  simp [twoMix, bandShare, Fin.sum_univ_two]

/-- The two groups' mean overlap is the mix of their overlaps: `overlapOf` of the mixed shares. -/
theorem twoMix_overlap (Af As γf γs βf βs κ n : ℝ) :
    twoMix Af As (overlapOf γf βf n) (overlapOf γs βs n) κ =
      overlapOf (twoMix Af As γf γs κ) (twoMix Af As βf βs κ) n := by
  unfold twoMix overlapOf
  ring

/-- The mix as an interpolation: `vf + (vs − vf) λ`, with `λ = κ As/(Af + κ As)` the slow group's weight. -/
theorem twoMix_eq_lerp {Af As κ : ℝ} (vf vs : ℝ) (hD : Af + κ * As ≠ 0) :
    twoMix Af As vf vs κ = vf + (vs - vf) * (κ * As / (Af + κ * As)) := by
  unfold twoMix
  field_simp
  ring

/-- **A LOUDER SLOW GROUP RAISES THE MIX EXACTLY WHEN ITS VALUE IS THE LARGER.** For `Af, As > 0` and `0 < κ₁ < κ₂`. -/
theorem twoMix_mono {Af As vf vs κ₁ κ₂ : ℝ} (hAf : 0 < Af) (hAs : 0 < As) (hκ₁ : 0 < κ₁) (hκ : κ₁ < κ₂) :
    twoMix Af As vf vs κ₁ ≤ twoMix Af As vf vs κ₂ ↔ vf ≤ vs := by
  have hκ₂ : 0 < κ₂ := hκ₁.trans hκ
  have hpos : 0 < Af * As * (κ₂ - κ₁) := mul_pos (mul_pos hAf hAs) (sub_pos.2 hκ)
  have key : (Af * vf + κ₂ * As * vs) * (Af + κ₁ * As) - (Af * vf + κ₁ * As * vs) * (Af + κ₂ * As) =
      Af * As * (κ₂ - κ₁) * (vs - vf) := by ring
  unfold twoMix
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  constructor
  · intro h
    by_contra hc
    linarith [mul_pos hpos (sub_pos.2 (not_le.1 hc))]
  · intro h
    linarith [mul_nonneg hpos.le (sub_nonneg.2 h)]

/-- The strict version: for `Af, As > 0` and `0 < κ₁ < κ₂`, the mix strictly rises iff `vf < vs`. -/
theorem twoMix_mono_lt {Af As vf vs κ₁ κ₂ : ℝ} (hAf : 0 < Af) (hAs : 0 < As) (hκ₁ : 0 < κ₁) (hκ : κ₁ < κ₂) :
    twoMix Af As vf vs κ₁ < twoMix Af As vf vs κ₂ ↔ vf < vs := by
  have hκ₂ : 0 < κ₂ := hκ₁.trans hκ
  have hpos : 0 < Af * As * (κ₂ - κ₁) := mul_pos (mul_pos hAf hAs) (sub_pos.2 hκ)
  have key : (Af * vf + κ₂ * As * vs) * (Af + κ₁ * As) - (Af * vf + κ₁ * As * vs) * (Af + κ₂ * As) =
      Af * As * (κ₂ - κ₁) * (vs - vf) := by ring
  unfold twoMix
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  constructor
  · intro h
    by_contra hc
    linarith [mul_nonneg hpos.le (sub_nonneg.2 (not_lt.1 hc))]
  · intro h
    linarith [mul_pos hpos (sub_pos.2 h)]

/-- The slow gain at which the two groups' mean overlap reaches the threshold `ρ`: `Af (ρf − ρ)/(As (ρ − ρs))`. -/
noncomputable def kappaStar (Af As ρf ρs ρ : ℝ) : ℝ := Af * (ρf - ρ) / (As * (ρ - ρs))

/-- At `kappaStar` the slow group's weight is `(ρf − ρ)/(ρf − ρs)` (for `Af, As > 0`, `ρs < ρ < ρf`). -/
theorem kappaStar_weight {Af As ρf ρs ρ : ℝ} (hAf : 0 < Af) (hAs : 0 < As) (hs : ρs < ρ) (hf : ρ < ρf) :
    kappaStar Af As ρf ρs ρ * As / (Af + kappaStar Af As ρf ρs ρ * As) = (ρf - ρ) / (ρf - ρs) := by
  have h2 : 0 < ρ - ρs := sub_pos.2 hs
  have hK0 : 0 < kappaStar Af As ρf ρs ρ := div_pos (mul_pos hAf (sub_pos.2 hf)) (mul_pos hAs h2)
  have hK : kappaStar Af As ρf ρs ρ * As * (ρ - ρs) = Af * (ρf - ρ) := by
    rw [kappaStar, div_mul_eq_mul_div, div_mul_eq_mul_div, div_eq_iff (mul_pos hAs h2).ne']
    ring
  rw [div_eq_div_iff (add_pos hAf (mul_pos hK0 hAs)).ne' (by linarith : (0 : ℝ) < ρf - ρs).ne']
  linear_combination hK

/-- **THE SLOW GAIN AT THE THRESHOLD.** For `Af, As > 0` and `ρs < ρ < ρf`, `kappaStar` is positive and puts the two
groups' mean overlap exactly at `ρ`. -/
theorem kappaStar_spec {Af As ρf ρs ρ : ℝ} (hAf : 0 < Af) (hAs : 0 < As) (hs : ρs < ρ) (hf : ρ < ρf) :
    0 < kappaStar Af As ρf ρs ρ ∧ twoMix Af As ρf ρs (kappaStar Af As ρf ρs ρ) = ρ := by
  have hK0 : 0 < kappaStar Af As ρf ρs ρ := div_pos (mul_pos hAf (sub_pos.2 hf)) (mul_pos hAs (sub_pos.2 hs))
  refine ⟨hK0, ?_⟩
  have hd : ρf - ρs ≠ 0 := (by linarith : (0 : ℝ) < ρf - ρs).ne'
  rw [twoMix_eq_lerp _ _ (add_pos hAf (mul_pos hK0 hAs)).ne', kappaStar_weight hAf hAs hs hf]
  field_simp
  ring

/-- **THE PROTECTED RANGE OF THE SLOW GAIN.** For `Af, As, κ > 0` and `ρs < ρ`, the two groups' mean overlap is at least
`ρ` iff `κ ≤ kappaStar`. -/
theorem protected_two_iff {Af As ρf ρs ρ κ : ℝ} (hAf : 0 < Af) (hAs : 0 < As) (hs : ρs < ρ) (hκ : 0 < κ) :
    ρ ≤ twoMix Af As ρf ρs κ ↔ κ ≤ kappaStar Af As ρf ρs ρ := by
  have hD : 0 < Af + κ * As := add_pos hAf (mul_pos hκ hAs)
  have hE : 0 < As * (ρ - ρs) := mul_pos hAs (sub_pos.2 hs)
  unfold twoMix kappaStar
  rw [le_div_iff₀ hD, le_div_iff₀ hE]
  constructor <;> intro h <;> linarith

/-- **THE SHARE AT THE PROTECTION BOUNDARY.** For `Af, As > 0` and `ρs < ρ < ρf`, at the slow gain `kappaStar` that puts
the mean overlap at `ρ` the share is `βf + (βs − βf)(ρf − ρ)/(ρf − ρs)`: the groups' shares interpolated along their
overlaps, whatever their powers. -/
theorem protected_two_share {Af As ρf ρs ρ : ℝ} (βf βs : ℝ) (hAf : 0 < Af) (hAs : 0 < As) (hs : ρs < ρ)
    (hf : ρ < ρf) :
    twoMix Af As βf βs (kappaStar Af As ρf ρs ρ) = βf + (βs - βf) * (ρf - ρ) / (ρf - ρs) := by
  have hK0 := (kappaStar_spec hAf hAs hs hf).1
  rw [twoMix_eq_lerp _ _ (add_pos hAf (mul_pos hK0 hAs)).ne', kappaStar_weight hAf hAs hs hf,
    mul_div_assoc (βs - βf) (ρf - ρ) (ρf - ρs)]

/-- **ALONG THE SLOW-GAIN LEVER THE BOUNDARY IS THE PROTECTED MAXIMUM.** For `Af, As, κ > 0`, `ρs < ρf` and a slow group
carrying the larger share (`βf ≤ βs`): every slow gain that keeps the mean overlap at least `ρ` gives a share at most
`βf + (βs − βf)(ρf − ρ)/(ρf − ρs)` (attained at `kappaStar`: `protected_two_share`). -/
theorem protected_two_max {Af As ρf ρs ρ βf βs κ : ℝ} (hAf : 0 < Af) (hAs : 0 < As) (hβ : βf ≤ βs) (hρ : ρs < ρf)
    (hκ : 0 < κ) (hprot : ρ ≤ twoMix Af As ρf ρs κ) :
    twoMix Af As βf βs κ ≤ βf + (βs - βf) * (ρf - ρ) / (ρf - ρs) := by
  have hD : Af + κ * As ≠ 0 := (add_pos hAf (mul_pos hκ hAs)).ne'
  rw [twoMix_eq_lerp _ _ hD] at hprot ⊢
  have hl : κ * As / (Af + κ * As) ≤ (ρf - ρ) / (ρf - ρs) := by
    rw [le_div_iff₀ (sub_pos.2 hρ)]
    linarith
  rw [mul_div_assoc (βs - βf) (ρf - ρ) (ρf - ρs)]
  linarith [mul_le_mul_of_nonneg_left hl (sub_nonneg.2 hβ)]

/-! ## Part D — the bias line: the protection carried by a designed constant input -/

/-- The bias reading's mean overlap: the centered reading (context share `Bc`) at power `1 − c` plus a constant line of
power `c`, among `n` contexts: `c − (1 − c) Bc/(n − 1)`. -/
noncomputable def biasOverlap (c Bc n : ℝ) : ℝ := c - (1 - c) * Bc / (n - 1)

/-- It is `overlapOf` at the bias reading's shares: shared `c`, context `(1 − c) Bc`. -/
theorem biasOverlap_eq (c Bc n : ℝ) : biasOverlap c Bc n = overlapOf c ((1 - c) * Bc) n := rfl

/-- `biasOverlap` is affine in `c`: `c (1 + Bc/(n − 1)) − Bc/(n − 1)`. -/
theorem biasOverlap_lin (c Bc n : ℝ) : biasOverlap c Bc n = c * (1 + Bc / (n - 1)) - Bc / (n - 1) := by
  rw [biasOverlap]
  ring

/-- The least bias power that keeps the mean overlap at the threshold `ρ`: `(ρ + Bc/(n − 1))/(1 + Bc/(n − 1))`. -/
noncomputable def cStar (ρ Bc n : ℝ) : ℝ := (ρ + Bc / (n - 1)) / (1 + Bc / (n - 1))

/-- **THE BIAS LINE PROTECTS EXACTLY WHEN IT IS LOUD ENOUGH.** For `Bc ≥ 0` and `n ≥ 2`, the bias reading's mean overlap
is at least `ρ` iff `c ≥ cStar ρ Bc n`. -/
theorem bias_protects_iff {ρ c Bc n : ℝ} (hBc : 0 ≤ Bc) (hn : 2 ≤ n) :
    ρ ≤ biasOverlap c Bc n ↔ cStar ρ Bc n ≤ c := by
  have hk : 0 ≤ Bc / (n - 1) := div_nonneg hBc (by linarith)
  have hd : 0 < 1 + Bc / (n - 1) := by linarith
  rw [biasOverlap_lin, cStar, div_le_iff₀ hd]
  constructor <;> intro h <;> linarith

/-- The strict version: the mean overlap exceeds `ρ` iff `c > cStar ρ Bc n`. -/
theorem bias_protects_lt_iff {ρ c Bc n : ℝ} (hBc : 0 ≤ Bc) (hn : 2 ≤ n) :
    ρ < biasOverlap c Bc n ↔ cStar ρ Bc n < c := by
  have hk : 0 ≤ Bc / (n - 1) := div_nonneg hBc (by linarith)
  have hd : 0 < 1 + Bc / (n - 1) := by linarith
  rw [biasOverlap_lin, cStar, div_lt_iff₀ hd]
  constructor <;> intro h <;> linarith

/-- The threshold power is a legal power: for `0 ≤ ρ < 1`, `Bc ≥ 0`, `n ≥ 2`: `0 ≤ ρ ≤ cStar ρ Bc n < 1`. -/
theorem cStar_mem {ρ Bc n : ℝ} (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1) (hBc : 0 ≤ Bc) (hn : 2 ≤ n) :
    0 ≤ cStar ρ Bc n ∧ ρ ≤ cStar ρ Bc n ∧ cStar ρ Bc n < 1 := by
  have hk : 0 ≤ Bc / (n - 1) := div_nonneg hBc (by linarith)
  have hd : 0 < 1 + Bc / (n - 1) := by linarith
  have hle : ρ ≤ cStar ρ Bc n := by
    rw [cStar, le_div_iff₀ hd]
    nlinarith [mul_nonneg hk (by linarith : (0 : ℝ) ≤ 1 - ρ)]
  refine ⟨hρ0.trans hle, hle, ?_⟩
  rw [cStar, div_lt_one hd]
  linarith

/-- **THE BIAS LINE REACHES THE BOUND.** For the centered reading's shares `Bc + Ωc = 1`, `Bc ≥ 0`, among `n ≥ 2`
contexts: at `c = cStar ρ Bc n` the bias reading's mean overlap is exactly `ρ`, and its context share `(1 − c) Bc` is
`protected_share_bound`'s maximum `Bmax` at its own within share `(1 − c) Ωc`: no reading with that within share whose
mean overlap is at least `ρ` has a larger context share. -/
theorem bias_attains {ρ Bc Ωc n : ℝ} (hBc : 0 ≤ Bc) (hsum : Bc + Ωc = 1) (hn : 2 ≤ n) :
    biasOverlap (cStar ρ Bc n) Bc n = ρ ∧
      (1 - cStar ρ Bc n) * Bc = Bmax ρ ((1 - cStar ρ Bc n) * Ωc) n ∧
      ∀ Γ B : ℝ, Γ + B + (1 - cStar ρ Bc n) * Ωc = 1 → ρ ≤ overlapOf Γ B n →
        B ≤ (1 - cStar ρ Bc n) * Bc := by
  have hk : 0 ≤ Bc / (n - 1) := div_nonneg hBc (by linarith)
  have hd : 0 < 1 + Bc / (n - 1) := by linarith
  have h1 : biasOverlap (cStar ρ Bc n) Bc n = ρ := by
    rw [biasOverlap_lin, cStar, div_mul_cancel₀ _ hd.ne']
    ring
  set c := cStar ρ Bc n with hc
  have hsum' : c + (1 - c) * Bc + (1 - c) * Ωc = 1 := by linear_combination (1 - c) * hsum
  have h2 : (1 - c) * Bc = Bmax ρ ((1 - c) * Ωc) n := by
    have h := share_headroom (ρ := ρ) hn hsum'
    rw [← biasOverlap_eq, h1, sub_self, mul_zero, sub_eq_zero] at h
    exact h.symm
  refine ⟨h1, h2, fun Γ B hΓ hρ => ?_⟩
  rw [h2]
  exact protected_share_bound hn hΓ hρ

/-- **THE LINE PAYS FOR THE PROTECTION.** At `c = cStar ρ Bc n` (`Bc ≥ 0`, `n ≥ 2`) the bias reading's context share is
`(1 − ρ) Bc/(1 + Bc/(n − 1))`: it depends on the centered reading only through its own share `Bc`. -/
theorem bias_share_eq {ρ Bc n : ℝ} (hBc : 0 ≤ Bc) (hn : 2 ≤ n) :
    (1 - cStar ρ Bc n) * Bc = (1 - ρ) * Bc / (1 + Bc / (n - 1)) := by
  have hk : 0 ≤ Bc / (n - 1) := div_nonneg hBc (by linarith)
  have hd : 0 < 1 + Bc / (n - 1) := by linarith
  have hc : cStar ρ Bc n * (1 + Bc / (n - 1)) = ρ + Bc / (n - 1) := by
    rw [cStar, div_mul_cancel₀ _ hd.ne']
  rw [eq_div_iff hd.ne']
  linear_combination (-Bc) * hc

/-- **RAISING THE CENTERED SHARE NO LONGER SPENDS THE PROTECTION.** For `ρ ≤ 1`, centered context shares
`0 ≤ B₁ ≤ B₂` and `n ≥ 2`, the protected bias reading's context share at `B₂` is at least its share at `B₁`. -/
theorem bias_share_mono {ρ B₁ B₂ n : ℝ} (hρ : ρ ≤ 1) (h0 : 0 ≤ B₁) (h12 : B₁ ≤ B₂) (hn : 2 ≤ n) :
    (1 - cStar ρ B₁ n) * B₁ ≤ (1 - cStar ρ B₂ n) * B₂ := by
  have hd1 : 0 < 1 + B₁ / (n - 1) := by have := div_nonneg h0 (by linarith : (0 : ℝ) ≤ n - 1); linarith
  have hd2 : 0 < 1 + B₂ / (n - 1) := by have := div_nonneg (h0.trans h12) (by linarith : (0 : ℝ) ≤ n - 1); linarith
  rw [bias_share_eq h0 hn, bias_share_eq (h0.trans h12) hn, div_le_div_iff₀ hd1 hd2]
  simp only [div_eq_mul_inv]
  linarith [mul_nonneg (sub_nonneg.2 hρ) (sub_nonneg.2 h12)]

/-- **THE BIAS LINE'S GAIN.** An as-built reading with shares `Γ + B + Ω = 1` (`B + Ω > 0`), centered and put under a
bias line of power `c` (`Bc = B/(B + Ω)`), carries the context share `B (1 − c)/(1 − Γ)`: the line multiplies the share
by `(1 − c)/(1 − Γ)`, which is more than 1 iff `c < Γ`. -/
theorem bias_gain {Γ B Ω c : ℝ} (hsum : Γ + B + Ω = 1) (hpos : 0 < B + Ω) :
    (1 - c) * (B / (B + Ω)) = B * ((1 - c) / (1 - Γ)) ∧ (1 < (1 - c) / (1 - Γ) ↔ c < Γ) := by
  have hΓ : 1 - Γ = B + Ω := by linarith
  rw [hΓ, one_lt_div hpos]
  exact ⟨by ring, by constructor <;> intro h <;> linarith⟩

/-- **THE BIAS LINE NEVER CARRIES LESS.** An as-built reading (shares `Γ + B + Ω = 1`, `B ≥ 0`, `B + Ω > 0`, `n ≥ 2`) is
itself the bias reading at `c = Γ` over its centered part `Bc = B/(B + Ω)`: its mean overlap is `biasOverlap Γ Bc n`.
So if it is protected (mean overlap at least `ρ`), `Γ ≥ cStar ρ Bc n`, and the bias line at `cStar`, which keeps the
protection (`bias_attains`), carries a context share at least `B`. -/
theorem bias_dominates {Γ B Ω ρ n : ℝ} (hsum : Γ + B + Ω = 1) (hB : 0 ≤ B) (hpos : 0 < B + Ω) (hn : 2 ≤ n)
    (hprot : ρ ≤ overlapOf Γ B n) :
    overlapOf Γ B n = biasOverlap Γ (B / (B + Ω)) n ∧ cStar ρ (B / (B + Ω)) n ≤ Γ ∧
      B ≤ (1 - cStar ρ (B / (B + Ω)) n) * (B / (B + Ω)) := by
  have hBc : 0 ≤ B / (B + Ω) := div_nonneg hB hpos.le
  have hne : B + Ω ≠ 0 := hpos.ne'
  have hBB : (1 - Γ) * (B / (B + Ω)) = B := by
    rw [show 1 - Γ = B + Ω by linarith]
    field_simp
  have heq : overlapOf Γ B n = biasOverlap Γ (B / (B + Ω)) n := by
    rw [biasOverlap_eq, hBB]
  have hc : cStar ρ (B / (B + Ω)) n ≤ Γ := (bias_protects_iff hBc hn).1 (heq ▸ hprot)
  refine ⟨heq, hc, ?_⟩
  linarith [mul_le_mul_of_nonneg_right (by linarith : 1 - Γ ≤ 1 - cStar ρ (B / (B + Ω)) n) hBc]

/-- The bias reading: the centered reading `z` at power `1 − c` plus the constant unit line `e` at power `c`. -/
noncomputable def biasReading (c : ℝ) (z e : E) : E := √(1 - c) • z + √c • e

/-- The bias readings' overlaps (`0 ≤ c ≤ 1`, `e` a unit orthogonal to `z` and `z'`): two of them overlap by
`c + (1 − c) ⟪z, z'⟫`, and one meets the other's context part `√(1 − c) z'` by `(1 − c) ⟪z, z'⟫`. -/
theorem biasReading_inner {c : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) {z z' e : E} (he : ⟪e, e⟫ = 1) (hez : ⟪e, z⟫ = 0)
    (hez' : ⟪e, z'⟫ = 0) :
    ⟪biasReading c z e, biasReading c z' e⟫ = c + (1 - c) * ⟪z, z'⟫ ∧
      ⟪biasReading c z e, √(1 - c) • z'⟫ = (1 - c) * ⟪z, z'⟫ := by
  have hze : ⟪z, e⟫ = 0 := by rw [real_inner_comm]; exact hez
  have h1 := Real.mul_self_sqrt (sub_nonneg.2 hc1)
  have h2 := Real.mul_self_sqrt hc0
  unfold biasReading
  simp only [inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right, he, hze, hez', mul_zero,
    add_zero, zero_add, mul_one]
  constructor
  · linear_combination ⟪z, z'⟫ * h1 + h2
  · linear_combination ⟪z, z'⟫ * h1

/-- (i) of `bias_separates`: one failure write on the bias reading moves the match of another context's context part
`√(1 − c) z'` by `η (1 + m)(1 − c)(−⟪z, z'⟫)`, `m` the write's match. -/
theorem bias_context_step (W z z' e : E) {c η : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (he : ⟪e, e⟫ = 1)
    (hez : ⟪e, z⟫ = 0) (hez' : ⟪e, z'⟫ = 0) :
    ⟪deltaStep W (biasReading c z e) η (-1), √(1 - c) • z'⟫ =
      ⟪W, √(1 - c) • z'⟫ + η * (1 + ⟪W, biasReading c z e⟫) * (1 - c) * -⟪z, z'⟫ := by
  rw [deltaStep_inner, (biasReading_inner hc0 hc1 he hez hez').2]
  ring

/-- (ii) of `bias_separates`: a counted failure write (match at least `θ > −1`, step `η > 0`) on the bias reading lowers
the full match on another context's bias reading by at least `η (1 + θ) biasOverlap c Bc n`, when the pair's centered
parts overlap at least the mean (`⟪z, z'⟫ ≥ −Bc/(n − 1)`) and `biasOverlap c Bc n ≥ 0`. -/
theorem bias_full_step (W z z' e : E) {c η θ Bc n : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (he : ⟪e, e⟫ = 1)
    (hez : ⟪e, z⟫ = 0) (hez' : ⟪e, z'⟫ = 0) (hη : 0 < η) (hθ : -1 < θ) (hm : θ ≤ ⟪W, biasReading c z e⟫)
    (hmean : -(Bc / (n - 1)) ≤ ⟪z, z'⟫) (hb0 : 0 ≤ biasOverlap c Bc n) :
    ⟪deltaStep W (biasReading c z e) η (-1), biasReading c z' e⟫ ≤
      ⟪W, biasReading c z' e⟫ - η * (1 + θ) * biasOverlap c Bc n := by
  have hge : biasOverlap c Bc n ≤ ⟪biasReading c z e, biasReading c z' e⟫ := by
    rw [(biasReading_inner hc0 hc1 he hez hez').1, biasOverlap, mul_div_assoc]
    linarith [mul_nonneg (sub_nonneg.2 hc1) (by linarith : (0 : ℝ) ≤ ⟪z, z'⟫ + Bc / (n - 1))]
  have h := counted_failure_lowers W (biasReading c z e) (biasReading c z' e) hη.le (hb0.trans hge) hm le_rfl
  have hk : 0 ≤ η * (1 + θ) := mul_nonneg hη.le (by linarith)
  linarith [mul_le_mul_of_nonneg_left hge hk]

/-- **THE MARK STAYS LOCAL, THE PROTECTION STAYS.** A row `W` takes one failure write (step `η > 0`) on the bias reading
`x = √(1 − c) z + √c e` of a context where its match `m = ⟪W, x⟫` is at least the bar `θ > −1` (a counted failure). The
line `e` is a unit orthogonal to the centered parts `z` of this context and `z'` of another, `0 ≤ c ≤ 1`, `Bc ≥ 0`,
`n ≥ 2`; the centered parts overlap by `−Bc/(n − 1) ≤ ⟪z, z'⟫ ≤ 0` (both hold at the mean `−Bc/(n − 1)`, where every
pair of a regular simplex sits), the lift is `M ≥ θ`, the other context's full match is at most `M`, and the line is
louder than the threshold power: `c > cStar (protectStar η θ M) Bc n`. Then
(i) the match of the other context's context part `√(1 − c) z'` does not fall: it rises by
  `η (1 + m)(1 − c)(−⟪z, z'⟫) ≥ 0`, so a mark judged on the context part alone stays where it was made;
(ii) the full match on the other context falls by at least `η (1 + θ) biasOverlap c Bc n` and ends under the bar `θ`.
-/
theorem bias_separates (W z z' e : E) {c η θ M Bc n : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (he : ⟪e, e⟫ = 1)
    (hez : ⟪e, z⟫ = 0) (hez' : ⟪e, z'⟫ = 0) (hη : 0 < η) (hθ : -1 < θ) (hm : θ ≤ ⟪W, biasReading c z e⟫)
    (hzz : ⟪z, z'⟫ ≤ 0) (hmean : -(Bc / (n - 1)) ≤ ⟪z, z'⟫) (hBc : 0 ≤ Bc) (hn : 2 ≤ n) (hθM : θ ≤ M)
    (hM : ⟪W, biasReading c z' e⟫ ≤ M) (hcs : cStar (protectStar η θ M) Bc n < c) :
    ⟪deltaStep W (biasReading c z e) η (-1), √(1 - c) • z'⟫ =
        ⟪W, √(1 - c) • z'⟫ + η * (1 + ⟪W, biasReading c z e⟫) * (1 - c) * -⟪z, z'⟫ ∧
      ⟪W, √(1 - c) • z'⟫ ≤ ⟪deltaStep W (biasReading c z e) η (-1), √(1 - c) • z'⟫ ∧
      ⟪deltaStep W (biasReading c z e) η (-1), biasReading c z' e⟫ ≤
        ⟪W, biasReading c z' e⟫ - η * (1 + θ) * biasOverlap c Bc n ∧
      ⟪deltaStep W (biasReading c z e) η (-1), biasReading c z' e⟫ < θ := by
  have hi := bias_context_step W z z' e (η := η) hc0 hc1 he hez hez'
  have hrise : 0 ≤ η * (1 + ⟪W, biasReading c z e⟫) * (1 - c) * -⟪z, z'⟫ :=
    mul_nonneg (mul_nonneg (mul_nonneg hη.le (by linarith)) (sub_nonneg.2 hc1)) (neg_nonneg.2 hzz)
  have hlt : protectStar η θ M < biasOverlap c Bc n := (bias_protects_lt_iff hBc hn).2 hcs
  have hb0 : 0 ≤ biasOverlap c Bc n := (protectStar_nonneg hη hθ hθM).trans hlt.le
  have hii := bias_full_step W z z' e hc0 hc1 he hez hez' hη hθ hm hmean hb0
  have hk : 0 < η * (1 + θ) := mul_pos hη (by linarith)
  have hps := mul_protectStar (M := M) hη hθ
  refine ⟨hi, by linarith, hii, ?_⟩
  linarith [mul_lt_mul_of_pos_left hlt hk]

/-! ## Bounded theorem-graph surface -/

def node_mean_reading_overlap : NodeMeta :=
  { decl := ``mean_reading_overlap, rung := 0, kind := .proven, root := .mathematics,
    title := "For ANY centered context parts (summing to zero) of mean power B and a unit shared part of power Gamma orthogonal to them, the mean overlap of different contexts' noiseless readings over the n(n-1) ordered pairs is Gamma - B/(n-1)",
    paper := "ProtectedShare.lean; MarkingSpread.lean; DESIGN 11.200-11.202",
    imports := ["the reading as a shared unit part plus centered context parts, within-context noise left out (model)"] }

def node_protects_of_overlap : NodeMeta :=
  { decl := ``protects_of_overlap, rung := 0, kind := .proven, root := .mathematics,
    title := "THE PROTECTION THRESHOLD: a counted delta-rule failure (match >= theta) leaves another context's match, at most M before, under the bar theta whenever the readings overlap by more than protectStar = (M - theta)/(eta (1 + theta)); 12/23 as built",
    paper := "ProtectedShare.lean; MarkingSpread.lean; DESIGN 11.181, 11.202" }

def node_protected_share_bound : NodeMeta :=
  { decl := ``protected_share_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "THE PROTECTION BOUNDS THE SHARE: a reading with shares Gamma + B + Omega = 1 among n >= 2 contexts whose mean overlap Gamma - B/(n-1) is at least the protection threshold rho has context share B <= (n-1)/n (1 - rho - Omega)",
    paper := "ProtectedShare.lean; MarkingSpread.lean, ReadingBudget.lean; DESIGN 11.202",
    imports := ["the reading's power split into shared, context and within shares (measurements entering as hypotheses)"] }

def node_share_headroom : NodeMeta :=
  { decl := ``share_headroom, rung := 0, kind := .proven, root := .mathematics,
    title := "THE EXCESS OVERLAP IS LOST SHARE: at fixed within share the context share a reading could still gain under the protection equals (n-1)/n times its mean overlap in excess of the threshold (an identity): the share grows only by spending overlap",
    paper := "ProtectedShare.lean; MarkingSpread.lean, ReadingBudget.lean; DESIGN 11.202" }

def node_as_built_bound : NodeMeta :=
  { decl := ``as_built_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "As built (8 contexts, threshold 12/23 from step 1/2, bar 3/20, lift 9/20) a protected reading has context share B <= 7/8 (11/23 - Omega); with within share >= 3/25, B <= 721/2300 (about 0.31)",
    paper := "ProtectedShare.lean; MarkingSpread.lean; DESIGN 11.200-11.202",
    imports := ["receipt: DESIGN 11.200-11.201, the 64-back onset reading about 66-80% shared, 5-8% context, the rest within-context noise (within share >= 0.12)",
      "the row step eta = 1/2, the bar theta = 3/20 and the lift M = 9/20 (MarkingSpread's as-built values)",
      "8 contexts (11.202's model check: shared share minus s^2/7)"] }

def node_overlap_bandShare : NodeMeta :=
  { decl := ``overlap_bandShare, rung := 0, kind := .proven, root := .mathematics,
    title := "THE OVERLAP IS THE SAME MEDIANT: the reading's mean overlap is the band-power-weighted mean of the bands' overlaps gamma_b - beta_b/(n-1), with the same weights as its context share, so any band reweighting moves share and overlap together",
    paper := "ProtectedShare.lean; ReadingBudget.lean; DESIGN 11.202",
    imports := ["the bands as disjoint blocks of the reading with additive powers (model; the organism's per-trial and per-row normalization not modelled)"] }

def node_protected_two_max : NodeMeta :=
  { decl := ``protected_two_max, rung := 0, kind := .proven, root := .mathematics,
    title := "Along the slow-gain lever of two band groups (fast, slow), every gain that keeps the mean overlap at least the threshold rho gives a context share at most the boundary value beta_f + (beta_s - beta_f)(rho_f - rho)/(rho_f - rho_s), whatever the powers (attained at kappaStar)",
    paper := "ProtectedShare.lean; ReadingBudget.lean; DESIGN 11.202",
    imports := ["the bands as disjoint blocks of the reading with additive powers (model)",
      "the groups' shares and overlaps (measurements entering as hypotheses)"] }

def node_bias_attains : NodeMeta :=
  { decl := ``bias_attains, rung := 0, kind := .proven, root := .mathematics,
    title := "THE BIAS LINE REACHES THE BOUND: a centered reading at power 1 - c plus a constant unit line at the threshold power c = cStar has mean overlap exactly rho and the largest context share any reading with its within share and mean overlap >= rho can have",
    paper := "ProtectedShare.lean; MarkingSpread.lean, ReadingBudget.lean; DESIGN 11.202",
    imports := ["the bias line as a constant unit input orthogonal to the centered reading (design, not built)"] }

def node_bias_dominates : NodeMeta :=
  { decl := ``bias_dominates, rung := 0, kind := .proven, root := .mathematics,
    title := "The as-built reading is the bias reading at c = Gamma over its centered part, so a protected one has Gamma >= cStar, and the bias line at cStar keeps the protection with a context share at least the as-built one (the share times (1 - cStar)/(1 - Gamma))",
    paper := "ProtectedShare.lean; MarkingSpread.lean, ReadingBudget.lean; DESIGN 11.202",
    imports := ["the bias line as a constant unit input orthogonal to the centered reading (design, not built)",
      "the reading's shares (measurements entering as hypotheses)"] }

def node_bias_separates : NodeMeta :=
  { decl := ``bias_separates, rung := 0, kind := .proven, root := .mathematics,
    title := "THE MARK STAYS LOCAL, THE PROTECTION STAYS: one counted failure write on a bias reading never lowers another context's context-part match (marks judged on the context part stay where they were made) while its full match falls by at least eta (1 + theta) biasOverlap and ends under the bar when the line's power exceeds cStar(protectStar)",
    paper := "ProtectedShare.lean; MarkingSpread.lean; SiblingSearch.lean; DESIGN 11.143, 11.181, 11.202",
    imports := ["the bias line as a constant unit input orthogonal to the centered reading (design, not built)",
      "marks judged on the context part while failures count on the full match (design, not built)",
      "the pair's centered overlap at least the mean -Bc/(n-1) (hypothesis; the mean by centered_pair_mean)"] }

end Foundation.Rung0.ProtectedShare
