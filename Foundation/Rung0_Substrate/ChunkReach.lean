/-
Rung 0 (a substrate design, stated over its own representation) — A HIERARCHY OF BANKS REACHES EXPONENTIALLY FAR AT
LINEAR COST, WHERE ONE FLAT BANK REACHES ONLY LINEARLY.

OscillatorReach.lean (`reach_le_count`): a medium of N oscillators reads a cue at most about kappa N steps back, whatever
its spectrum. The proposed route to context far past the long-range push's 32 back (DESIGN 11.180-11.186) is chunking: a
home that recognizes a whole episode strikes its own bells, so a second bank counts in episodes rather than
presentations, and each level multiplies the reach. This file does the count.

THE MODEL. Levels l = 0..L. Level-0 events are presentations; a level-(l+1) event happens once every c level-l events
(chunk factor c >= 2), so a level-l event spans c^l presentations. Each level's bank holds its newest event and R before
it (level 0 reads R back). Counting chunks back from the present, the item k presentations back lies in level-l chunk
k / c^l (Nat division); level l CARRIES it when k / c^l <= R, the hierarchy when some level does. This count treats the
current, unfinished chunk as struck; the last section fixes the boundaries by the clock (each bank holds its newest
R + 1 COMPLETED chunks) and shows exactly when the reach survives.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `carries_iff`, `carries_mono`: level l carries exactly the items less than (R + 1) c^l back; higher levels carry more.
* `hierarchy_reach` (THE REACH MULTIPLIES): levels 0..L carry an item iff the top level does, iff it is less than
  (R + 1) c^L back. `reach_ge`: so every item up to R c^L back.
* `levels_needed`: with top level Nat.log c (H / R) + 1 the reach passes H: every item up to H back is carried.
* `levels_needed_iff` (THE FEWEST LEVELS): for H >= R + 1, top level L carries every item up to H back iff
  Nat.log c (H / (R + 1)) < L: the levels needed grow as the logarithm of the reach.
* `cost_log` (LOGARITHMIC BOTH WAYS): with N oscillators per level, some hierarchy reaching H uses at most
  N (Nat.log c (H / R) + 2) of them, and for H >= R + 1 every one uses at least N (Nat.log c (H / (R + 1)) + 2).
* `flat_needs`: a flat bank whose reach is at most kappa times its oscillators (OscillatorReach's law, a hypothesis
  here) needs at least H / kappa of them to read H back. `succ_lt_pow`: L + 1 < c^L for c >= 2, L >= 2.
* `hierarchy_outreaches_flat`: at equal efficiency (levels of N oscillators reading R = kappa N of their own events)
  the hierarchy carries the item R c^L back, past the reach kappa (L + 1) N of one flat bank of all its oscillators.
* `flat_cost_exponential` (EXPONENTIALLY CHEAPER IN OSCILLATORS): a flat bank reading as far back as the top level
  (R c^L) needs at least N c^L oscillators, against the hierarchy's (L + 1) N (fewer once c, L >= 2).
* `resolution` (A LEVEL SEES ONE CHUNK): items at least c^l apart lie in different level-l chunks; each chunk holds c^l
  ages the level cannot tell apart; the chunk pins the age to an interval c^l wide.
* `weber` (WEBER-LIKE): if level l does not carry k, level l + 1's chunk is at most c k / (R + 1) wide: read at the
  finest level that carries it, an age is known to within the fixed fraction c / (R + 1) of itself.
* `clockedCarries_iff_chunk`: the clocked window is the chunk count (the item's chunk has completed and is among the
  newest R + 1 completed). `clocked_reach`, `clocked_gap`, `clocked_reach_iff` (NO GAP IFF c <= R + 2): with clocked
  chunks, levels 0..L (any L >= 1) hold every item less than (R + 1) c^L back at every phase iff c <= R + 2; for
  c >= R + 3, after c - 1 presentations the item R + 1 back is held by no level.
* `as_built_reach`, `as_built_flat` (AS BUILT, no physics claim): R = 32 (the bank reads about 32 back), c = 8 (an
  episode of 8 items), 3 levels above: exactly the items less than 16896 back are carried, so every item up to
  32 * 8^3 = 16384 back, at every clock phase (8 <= 34), ages known to within 8/33; a flat bank of the level-0 bank's
  efficiency needs at least 512 N oscillators to read that far, against the hierarchy's 4 N (oscillators only: the
  levels' stronger strikes are SCOPE's premise).

SCOPE (what is NOT shown): chunk detection is assumed reliable (each level's events are recognized and strike its
bank); what level l carries is the chunk's gist, not item-level detail (`resolution`); no learning of the chunk
detectors is modeled. The file counts events, not information: OscillatorReach's 1/t law (`reach_le_power`) bounds the
information a write of power P and length tau leaves at absolute delay t by P tau^2/(2 e T t), whatever the spectrum,
so a level-l bank reads R of its own events (R c^l presentations) only if its strike's P tau^2 is at least c^l times
what reading R presentations back needs (e.g. a strike about c^(l/2) times as long, within the chunk's c^l
presentations); that each level reads R of its own events is assumed. The flat comparison takes OscillatorReach's
linear law as a hypothesis (not imported) and assumes equal efficiency (R = kappa N). The as-built numbers are
arithmetic; whether the organism recognizes episodes and strikes their bells is DESIGN's experiment, not a theorem here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ChunkReach

open Foundation.Meta

/-! ## Chunks counted from the present -/

/-- Level `l` CARRIES the item `k` presentations back when its level-`l` chunk, counted back from the present
(`k / c^l`), is at most `R` chunks back: the level's bank still holds that chunk's strike. -/
def carries (c R l k : ℕ) : Prop := k / c ^ l ≤ R

/-- The hierarchy of levels `0, ..., L` carries the item when some level does. -/
def hierCarries (c R L k : ℕ) : Prop := ∃ l ≤ L, carries c R l k

/-- Level `l` carries exactly the items less than `(R + 1) c^l` presentations back. -/
theorem carries_iff {c : ℕ} (hc : 0 < c) (R l k : ℕ) : carries c R l k ↔ k < (R + 1) * c ^ l := by
  unfold carries
  rw [← Nat.lt_add_one_iff, Nat.div_lt_iff_lt_mul (pow_pos hc l)]

/-- A higher level carries every item a lower level carries. -/
theorem carries_mono {c : ℕ} (hc : 0 < c) {R l l' k : ℕ} (hl : l ≤ l') (h : carries c R l k) : carries c R l' k :=
  le_trans (Nat.div_le_div_left (Nat.pow_le_pow_right hc hl) (pow_pos hc l)) h

/-- **THE REACH MULTIPLIES.** The hierarchy of levels `0..L` carries an item iff its top level does, iff the item is
less than `(R + 1) c^L` presentations back. (The lower levels add detail, not reach: `resolution`, `weber`.) -/
theorem hierarchy_reach {c : ℕ} (hc : 0 < c) (R L k : ℕ) :
    (hierCarries c R L k ↔ carries c R L k) ∧ (hierCarries c R L k ↔ k < (R + 1) * c ^ L) := by
  have h : hierCarries c R L k ↔ carries c R L k :=
    ⟨fun ⟨_, hl, hk⟩ => carries_mono hc hl hk, fun hk => ⟨L, le_rfl, hk⟩⟩
  exact ⟨h, h.trans (carries_iff hc R L k)⟩

/-- The hierarchy (through its top level) carries every item up to `R c^L` presentations back. -/
theorem reach_ge {c : ℕ} (hc : 0 < c) {R L k : ℕ} (hk : k ≤ R * c ^ L) : hierCarries c R L k := by
  rw [(hierarchy_reach hc R L k).2, add_mul, one_mul]
  have := pow_pos hc L
  omega

/-- **LEVELS NEEDED.** With top level `Nat.log c (H / R) + 1` the reach passes `H`, so the hierarchy carries every item
up to `H` presentations back. -/
theorem levels_needed {c R : ℕ} (hc : 2 ≤ c) (hR : 1 ≤ R) (H : ℕ) :
    H < R * c ^ (Nat.log c (H / R) + 1) ∧ ∀ k ≤ H, hierCarries c R (Nat.log c (H / R) + 1) k := by
  have h1 : H / R < c ^ (Nat.log c (H / R) + 1) := Nat.lt_pow_succ_log_self (by omega) _
  have h2 : H < c ^ (Nat.log c (H / R) + 1) * R := (Nat.div_lt_iff_lt_mul (by omega)).1 h1
  rw [Nat.mul_comm] at h2
  exact ⟨h2, fun k hk => reach_ge (by omega) (by omega)⟩

/-- **THE FEWEST LEVELS.** For `H ≥ R + 1`, the top level `L` carries every item up to `H` back iff
`Nat.log c (H / (R + 1)) < L`: the fewest is `Nat.log c (H / (R + 1)) + 1` levels above the presentations. -/
theorem levels_needed_iff {c R H : ℕ} (hc : 2 ≤ c) (hH : R + 1 ≤ H) (L : ℕ) :
    (∀ k ≤ H, hierCarries c R L k) ↔ Nat.log c (H / (R + 1)) < L := by
  rw [Nat.log_lt_iff_lt_pow (b := c) (by omega) (Nat.div_pos hH (by omega)).ne',
    Nat.div_lt_iff_lt_mul (k := R + 1) (by omega), Nat.mul_comm]
  exact ⟨fun h => ((hierarchy_reach (by omega) R L H).2).1 (h H le_rfl),
    fun h k hk => ((hierarchy_reach (by omega) R L k).2).2 (by omega)⟩

/-- **THE COST IS LOGARITHMIC, BOTH WAYS.** With `N` oscillators per level, some hierarchy carries every item up to
`H` back with at most `N (Nat.log c (H / R) + 2)` oscillators in all; for `H ≥ R + 1`, every hierarchy that does has at
least `N (Nat.log c (H / (R + 1)) + 2)`. -/
theorem cost_log {c R : ℕ} (hc : 2 ≤ c) (hR : 1 ≤ R) (N H : ℕ) :
    (∃ L, (∀ k ≤ H, hierCarries c R L k) ∧ (L + 1) * N ≤ N * (Nat.log c (H / R) + 2)) ∧
      (R + 1 ≤ H → ∀ L, (∀ k ≤ H, hierCarries c R L k) → N * (Nat.log c (H / (R + 1)) + 2) ≤ (L + 1) * N) :=
  ⟨⟨Nat.log c (H / R) + 1, (levels_needed hc hR H).2, le_of_eq (by ring)⟩, fun hH L h =>
    (Nat.mul_comm N _).trans_le (Nat.mul_le_mul (by have := (levels_needed_iff hc hH L).1 h; omega) le_rfl)⟩

/-! ## Against one flat bank -/

/-- **A FLAT BANK NEEDS LINEARLY MANY.** If a flat bank of `M` oscillators reads at most `κ M` back (OscillatorReach's
`reach_le_count`, taken as a hypothesis) and reads `H` back, it has at least `H / κ` oscillators. -/
theorem flat_needs {κ ρ H M : ℝ} (hκ : 0 < κ) (hρ : ρ ≤ κ * M) (hH : H ≤ ρ) : H / κ ≤ M := by
  rw [div_le_iff₀ hκ, mul_comm]
  linarith

/-- `L + 1 < c^L` once `c ≥ 2` and `L ≥ 2`. -/
theorem succ_lt_pow {c L : ℕ} (hc : 2 ≤ c) (hL : 2 ≤ L) : L + 1 < c ^ L := by
  induction L, hL using Nat.le_induction with
  | base => have : 2 * 2 ≤ c * c := Nat.mul_le_mul hc hc; rw [pow_two]; omega
  | succ n _ ih => have : c ^ n * 2 ≤ c ^ n * c := Nat.mul_le_mul_left _ hc; rw [pow_succ]; omega

/-- **THE HIERARCHY OUTREACHES A FLAT BANK OF ITS SIZE.** Let each level be a bank of `N` oscillators reading `R = κ N`
of its own events back. A flat bank of all `(L + 1) N` oscillators reads at most `κ (L + 1) N` back; the hierarchy
carries the item `R c^L` back, which lies past that once `c ≥ 2` and `L ≥ 2`. -/
theorem hierarchy_outreaches_flat {κ ρ : ℝ} {c R N L : ℕ} (hc : 2 ≤ c) (hL : 2 ≤ L) (hR : 0 < R)
    (hRN : (R : ℝ) = κ * N) (hρ : ρ ≤ κ * ((L + 1) * N)) :
    hierCarries c R L (R * c ^ L) ∧ ρ < ((R * c ^ L : ℕ) : ℝ) := by
  refine ⟨reach_ge (by omega) le_rfl, ?_⟩
  have h1 : ((L + 1 : ℕ) : ℝ) < ((c ^ L : ℕ) : ℝ) := by exact_mod_cast succ_lt_pow hc hL
  have h2 : (0 : ℝ) < R := by exact_mod_cast hR
  push_cast at h1 ⊢
  calc ρ ≤ κ * ((L + 1) * N) := hρ
    _ = R * (L + 1) := by rw [hRN]; ring
    _ < R * c ^ L := mul_lt_mul_of_pos_left h1 h2

/-- **EXPONENTIALLY CHEAPER IN OSCILLATORS.** At the same efficiency (each level's `N` oscillators read `R = κ N` of its
own events, assumed: SCOPE), a flat bank of `M` oscillators (reach at most `κ M`) that reads as far back as the
hierarchy's top level (`R c^L`) has at least `N c^L` oscillators, more than the hierarchy's `(L + 1) N` once `c ≥ 2`
and `L ≥ 2`. -/
theorem flat_cost_exponential {κ ρ M : ℝ} {c R N L : ℕ} (hκ : 0 < κ) (hc : 2 ≤ c) (hL : 2 ≤ L) (hN : 0 < N)
    (hRN : (R : ℝ) = κ * N) (hρ : ρ ≤ κ * M) (hH : ((R * c ^ L : ℕ) : ℝ) ≤ ρ) :
    (N : ℝ) * c ^ L ≤ M ∧ (((L + 1) * N : ℕ) : ℝ) < M := by
  have h1 : (N : ℝ) * c ^ L ≤ M := by
    push_cast [hRN] at hH  -- hH : κ N c^L ≤ ρ
    exact le_of_mul_le_mul_left (by linarith) hκ
  refine ⟨h1, lt_of_lt_of_le ?_ h1⟩
  have h2 : (L + 1) * N < N * c ^ L := by
    rw [Nat.mul_comm N]
    exact mul_lt_mul_of_pos_right (succ_lt_pow hc hL) hN
  exact_mod_cast h2

/-! ## What a level knows of an item's age -/

/-- **A LEVEL SEES ONE CHUNK.** Level `l` reads an item's age as its chunk `k / c^l`. Items at least `c^l` apart always
lie in different chunks (told apart); every chunk holds the `c^l` ages `c^l j + d`, `d < c^l`, which it cannot tell
apart; and the chunk pins the age to an interval `c^l` wide. -/
theorem resolution {c : ℕ} (hc : 0 < c) (l : ℕ) :
    (∀ k k', k + c ^ l ≤ k' → k / c ^ l < k' / c ^ l) ∧
      (∀ j d, d < c ^ l → (c ^ l * j + d) / c ^ l = j) ∧
      (∀ k, c ^ l * (k / c ^ l) ≤ k ∧ k < c ^ l * (k / c ^ l + 1)) := by
  have hp : 0 < c ^ l := pow_pos hc l
  refine ⟨fun k k' h => ?_, fun j d hd => ?_, fun k => ⟨Nat.mul_div_le k _, Nat.lt_mul_div_succ k hp⟩⟩
  · have h1 := Nat.add_div_right k hp
    have h2 : (k + c ^ l) / c ^ l ≤ k' / c ^ l := Nat.div_le_div_right h
    omega
  · rw [Nat.mul_add_div hp, Nat.div_eq_of_lt hd, Nat.add_zero]

/-- **WEBER-LIKE.** If level `l` no longer carries the item `k` back, level `l + 1`'s chunk width `c^(l+1)` is at most
`c k / (R + 1)`: read at the finest level that carries it, an age is known to within the fraction `c / (R + 1)`. -/
theorem weber {c R l k : ℕ} (hc : 0 < c) (h : ¬ carries c R l k) : (R + 1) * c ^ (l + 1) ≤ c * k := by
  rw [carries_iff hc, not_lt] at h
  calc (R + 1) * c ^ (l + 1) = c * ((R + 1) * c ^ l) := by ring
    _ ≤ c * k := Nat.mul_le_mul_left c h

/-! ## Chunk boundaries fixed by the clock -/

/-- After `s` presentations the current level-`l` chunk has received `s % c^l` of its `c^l` presentations and has not
struck yet; level `l`'s bank holds its newest `R + 1` COMPLETED chunks: the items at least `s % c^l` and less than
`s % c^l + (R + 1) c^l` back. -/
def clockedCarries (c R l s k : ℕ) : Prop := s % c ^ l ≤ k ∧ k < s % c ^ l + (R + 1) * c ^ l

/-- The clocked definition is the chunk count: the item `k < s` back, made at time `s - 1 - k`, is held iff its chunk
has completed (`(s - 1 - k) / c^l < s / c^l`) and is among the newest `R + 1` completed. -/
theorem clockedCarries_iff_chunk {c R l s k : ℕ} (hc : 0 < c) (hk : k < s) :
    clockedCarries c R l s k ↔
      (s - 1 - k) / c ^ l < s / c ^ l ∧ s / c ^ l ≤ (s - 1 - k) / c ^ l + R + 1 := by
  unfold clockedCarries
  have hC : 0 < c ^ l := pow_pos hc l
  generalize c ^ l = C at hC ⊢
  have hs := Nat.div_add_mod s C; have ht := Nat.div_add_mod (s - 1 - k) C
  have hq := Nat.mod_lt s hC; have hr := Nat.mod_lt (s - 1 - k) hC
  generalize s / C = p at hs ⊢
  generalize s % C = q at hs hq ⊢
  generalize (s - 1 - k) / C = j at ht ⊢
  generalize (s - 1 - k) % C = r at ht hr
  have e1 : C * (j + R + 2) = C * j + C * R + 2 * C := by ring
  have e2 : (R + 1) * C = C * R + C := by ring
  have e3 : C * (j + 1) = C * j + C := by ring
  have e4 : C * (j + R + 1) = C * j + C * R + C := by ring
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨Nat.lt_of_mul_lt_mul_left (a := C) (by omega), ?_⟩
    have : p < j + R + 2 := Nat.lt_of_mul_lt_mul_left (a := C) (by omega)
    omega
  · rintro ⟨h1, h2⟩
    have h1' : j + 1 ≤ p := h1
    have := Nat.mul_le_mul_left C h1'
    have := Nat.mul_le_mul_left C h2
    omega

/-- **CLOCKED, NO GAP WHEN `c ≤ R + 2`.** At every phase `s`, levels `0..L` together hold every item less than
`s % c^L + (R + 1) c^L` back. -/
theorem clocked_reach {c R : ℕ} (hc : 0 < c) (hcR : c ≤ R + 2) (s L : ℕ) :
    ∀ k < s % c ^ L + (R + 1) * c ^ L, ∃ l ≤ L, clockedCarries c R l s k := by
  induction L with
  | zero =>
    intro k hk
    refine ⟨0, le_rfl, ?_⟩
    simp only [clockedCarries, pow_zero, Nat.mod_one, mul_one, zero_add] at hk ⊢
    omega
  | succ L ih =>
    intro k hk
    by_cases h : s % c ^ (L + 1) ≤ k
    · exact ⟨L + 1, le_rfl, h, hk⟩
    · -- the level-(L+1) phase is the level-L phase plus at most c - 1 level-L chunks
      have h1 : s % c ^ (L + 1) ≤ s % c ^ L + c ^ L * (c - 1) := by
        rw [Nat.mod_pow_succ]
        exact Nat.add_le_add_left (Nat.mul_le_mul_left _ (Nat.le_sub_one_of_lt (Nat.mod_lt _ hc))) _
      have h2 : c ^ L * (c - 1) ≤ c ^ L * (R + 1) := Nat.mul_le_mul_left _ (by omega)
      have h3 : (R + 1) * c ^ L = c ^ L * (R + 1) := Nat.mul_comm _ _
      obtain ⟨l, hl, hcl⟩ := ih k (by omega)
      exact ⟨l, by omega, hcl⟩

/-- **CLOCKED, A GAP WHEN `c ≥ R + 3`.** After `c - 1` presentations the item `R + 1` back exists and lies within the
aligned reach `(R + 1) c` of one level above the presentations, yet no level holds it. -/
theorem clocked_gap {c R : ℕ} (hcR : R + 3 ≤ c) :
    R + 1 < c - 1 ∧ R + 1 < (R + 1) * c ∧ ∀ l, ¬ clockedCarries c R l (c - 1) (R + 1) := by
  refine ⟨by omega, by nlinarith, fun l h => ?_⟩
  unfold clockedCarries at h
  rcases Nat.eq_zero_or_pos l with rfl | hl
  · simp only [pow_zero, Nat.mod_one, mul_one, zero_add] at h
    omega
  · have hpow : c ≤ c ^ l := Nat.le_self_pow hl.ne' c
    have hm : (c - 1) % c ^ l = c - 1 := Nat.mod_eq_of_lt (by omega)
    rw [hm] at h
    omega

/-- **THE CLOCKED HIERARCHY KEEPS ITS REACH AT EVERY PHASE IFF `c ≤ R + 2`.** For each top level `L ≥ 1`, levels
`0..L` hold every item less than `(R + 1) c^L` back after any number of presentations iff the chunk factor is at most
`R + 2` (for `c ≥ R + 3` the item `R + 1` back is lost after `c - 1` presentations, `clocked_gap`). At `L = 0` there are
no chunks and the reach `R + 1` holds for every `c`, so `L ≥ 1` is needed. -/
theorem clocked_reach_iff {c R L : ℕ} (hc : 0 < c) (hL : 1 ≤ L) :
    (∀ s k, k < (R + 1) * c ^ L → ∃ l ≤ L, clockedCarries c R l s k) ↔ c ≤ R + 2 := by
  refine ⟨fun h => ?_, fun hcR s k hk => clocked_reach hc hcR s L k (lt_of_lt_of_le hk (Nat.le_add_left _ _))⟩
  by_contra hcR
  obtain ⟨_, h2, h3⟩ := clocked_gap (c := c) (R := R) (by omega)
  obtain ⟨l, _, hl⟩ := h (c - 1) (R + 1)
    (lt_of_lt_of_le h2 (Nat.mul_le_mul_left _ (Nat.le_self_pow (by omega) c)))
  exact h3 l hl

/-! ## As built (no physics claim) -/

/-- **AS BUILT.** Level 0 reading 32 back (`R = 32`), episodes of 8 items (`c = 8`), three levels above the
presentations: exactly the items less than `33 · 8³ = 16896` back are carried, so every item up to `32 · 8³ = 16384`
back; with clocked chunks at every phase (`8 ≤ 34`); and an age read where it is first carried is known to within
`8/33` of itself. -/
theorem as_built_reach :
    (∀ k, hierCarries 8 32 3 k ↔ k < 16896) ∧ (∀ k ≤ 16384, hierCarries 8 32 3 k) ∧
      (∀ s k, k < 16896 → ∃ l ≤ 3, clockedCarries 8 32 l s k) ∧
      (∀ l k, ¬ carries 8 32 l k → 33 * 8 ^ (l + 1) ≤ 8 * k) :=
  ⟨fun k => (hierarchy_reach (by norm_num) 32 3 k).2, fun k hk => reach_ge (by norm_num) (le_trans hk (by norm_num)),
    fun s k hk => (clocked_reach_iff (c := 8) (R := 32) (L := 3) (by norm_num) (by norm_num)).2 (by norm_num) s k
      (lt_of_lt_of_le hk (by norm_num)),
    fun _ _ h => weber (by norm_num) h⟩

/-- **AS BUILT, AGAINST ONE FLAT BANK.** If the level-0 bank's `N` oscillators read 32 back at the flat law's
efficiency (`32 = κ N`), a flat bank reading `16384` back needs at least `512 N` oscillators; the hierarchy has `4 N`
(its levels assumed to read 32 of their own events: SCOPE). -/
theorem as_built_flat {κ ρ M : ℝ} {N : ℕ} (hκ : 0 < κ) (hN : 0 < N) (hRN : (32 : ℝ) = κ * N) (hρ : ρ ≤ κ * M)
    (hH : (16384 : ℝ) ≤ ρ) : 512 * (N : ℝ) ≤ M ∧ 4 * (N : ℝ) < M := by
  obtain ⟨h1, h2⟩ := flat_cost_exponential (c := 8) (R := 32) (L := 3) hκ (by norm_num) (by norm_num) hN
    (by exact_mod_cast hRN) hρ (by norm_num; linarith)
  norm_num at h1 h2
  constructor <;> linarith

/-! ## Bounded theorem-graph surface -/

def node_hierarchy_reach : NodeMeta :=
  { decl := ``hierarchy_reach, rung := 0, kind := .proven, root := .mathematics,
    title := "Counting chunks from the present, levels 0..L (chunk factor c, each bank holding its newest R+1 events) carry exactly the items less than (R+1) c^L presentations back: each level multiplies the reach by c",
    paper := "ChunkReach.lean; OscillatorReach.lean; DESIGN 11.18x" }

def node_levels_needed_iff : NodeMeta :=
  { decl := ``levels_needed_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "To carry every item up to H >= R+1 presentations back, the fewest levels above the presentations is Nat.log c (H/(R+1)) + 1: the levels needed grow as log_c H",
    paper := "ChunkReach.lean; DESIGN 11.18x" }

def node_flat_cost_exponential : NodeMeta :=
  { decl := ``flat_cost_exponential, rung := 0, kind := .proven, root := .mathematics,
    title := "In oscillators: if each level's N oscillators read R = kappa N of their own events (assumed, not derived: SCOPE) and a flat bank of M reads at most kappa M back, a flat bank reading R c^L back has M >= N c^L > (L+1) N, the hierarchy's count, for c, L >= 2",
    paper := "ChunkReach.lean; OscillatorReach.lean (reach_le_count); DESIGN 11.18x" }

def node_clocked_reach_iff : NodeMeta :=
  { decl := ``clocked_reach_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "With chunk boundaries fixed by the clock, levels 0..L (L >= 1) hold every item less than (R+1) c^L back at every phase iff c <= R+2; for c >= R+3, after c-1 presentations the item R+1 back is held by no level",
    paper := "ChunkReach.lean; DESIGN 11.18x" }

end Foundation.Rung0.ChunkReach
