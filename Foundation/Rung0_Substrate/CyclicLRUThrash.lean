/-
Rung 0 (substrate) — CYCLIC LRU THRASH: recycling the least-recently-used register cannot hold a cyclic
working set larger than the register bank, while refusing eviction holds exactly a bank's worth.

Empirical source: nursery v0.9 dev D2/D5/D6 (`experiments/lm_core/nursery_gate_v0/v09/DESIGN.md`). With 24 cues
presented in shuffled cycles through 16 registers recycled least-recently-used, A24 shows ~1,000 recycles in
2,304 episodes and almost no register reaches its commit streak; an eviction guard cuts recycling ~5x.

WHAT IS PROVEN (exact, combinatorial; no probability):
* `lruRun_eq`: under the strictly cyclic stream 0, 1, ..., n-1, 0, 1, ... with capacity `R < n`, the LRU bank after
  `k` accesses holds exactly the last `min k R` items, most recent first.
* `lru_every_access_misses`: hence EVERY access misses — zero hits forever. Any per-register success streak that
  only advances on a hit therefore never exceeds one, so no register can reach a commit streak `≥ 2`.
* `admitRun_eq`, `admit_hit_iff`: the never-evict (admission) policy holds items `0, ..., R-1` once filled, and from
  then on an access hits exactly when its item is one of those `R`.
* `hits_per_window_le`: for ANY bank policy (keeps at most `R` items, only ever adds the item just accessed; covers
  LRU, admission, staleness guards, random and clairvoyant eviction), every window of `n` consecutive accesses of
  the cyclic stream has at most `R` hits: a hit must already have been resident when the window began.
* `admit_hits_per_window`: admission attains that bound exactly (`R` hits per window once full) — it is OPTIMAL for
  cyclic working sets, and LRU (`lru_zero_hits`, 0 hits) is the worst possible policy.

SCOPE (do not round up). The stream here is strictly cyclic; the nursery presents shuffled cycles, where LRU's hit
rate is small but not zero. Nothing here models addressing noise, false-novel carving, consolidation, or a
Nursery capability. The theorem explains the A24 mechanism class (cyclic working set > bank under LRU); it does
not certify the organism.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.CyclicLRUThrash

/-- One LRU access on a recency-ordered bank (most recent first) of capacity `R`. -/
def lruAccess (R : ℕ) (bank : List ℕ) (x : ℕ) : List ℕ :=
  (x :: bank.erase x).take R

/-- The LRU bank after the first `k` accesses of the cyclic stream `0, 1, ..., n-1, 0, 1, ...`. -/
def lruRun (R n : ℕ) : ℕ → List ℕ
  | 0 => []
  | k + 1 => lruAccess R (lruRun R n k) (k % n)

/-- The item requested at step `k` was last requested `n` steps ago, so it is not among the last `R < n`. -/
theorem not_mem_recent (R n k : ℕ) (hRn : R < n) :
    k % n ∉ (List.range (min k R)).map (fun i => (k - 1 - i) % n) := by
  simp only [List.mem_map, List.mem_range, not_exists, not_and]
  intro i hi heq
  have hik : i < k := lt_of_lt_of_le hi (min_le_left _ _)
  have hiR : i < R := lt_of_lt_of_le hi (min_le_right _ _)
  have h0 : (k - (k - 1 - i)) % n = 0 := Nat.sub_mod_eq_zero_of_mod_eq heq.symm
  have hsub : k - (k - 1 - i) = i + 1 := by omega
  rw [hsub, Nat.mod_eq_of_lt (by omega)] at h0
  omega

/-- Closed form of the LRU bank under the cyclic stream. -/
theorem lruRun_eq (R n : ℕ) (hRn : R < n) (k : ℕ) :
    lruRun R n k = (List.range (min k R)).map (fun i => (k - 1 - i) % n) := by
  induction k with
  | zero => simp [lruRun]
  | succ k ih =>
    have hmiss := not_mem_recent R n k hRn
    rw [lruRun, ih, lruAccess, List.erase_of_not_mem hmiss]
    have hcons : k % n :: (List.range (min k R)).map (fun i => (k - 1 - i) % n)
        = (List.range (min k R + 1)).map (fun i => (k + 1 - 1 - i) % n) := by
      rw [List.range_succ_eq_map, List.map_cons, List.map_map]
      congr 1
      simp only [List.map_inj_left, List.mem_range, Function.comp_apply]
      intro a ha
      congr 1
      omega
    rw [hcons, ← List.map_take, List.take_range]
    congr 2
    omega

/-- Under LRU with `R < n`, every access of the cyclic stream misses: zero hits, ever. -/
theorem lru_every_access_misses (R n : ℕ) (hRn : R < n) (k : ℕ) : k % n ∉ lruRun R n k := by
  rw [lruRun_eq R n hRn k]
  exact not_mem_recent R n k hRn

/-- The count of hits over the first `T` accesses. -/
def lruHits (R n T : ℕ) : ℕ := ((List.range T).filter (fun k => decide (k % n ∈ lruRun R n k))).length

theorem lru_zero_hits (R n : ℕ) (hRn : R < n) (T : ℕ) : lruHits R n T = 0 := by
  simp only [lruHits, List.length_eq_zero_iff, List.filter_eq_nil_iff, decide_eq_true_eq]
  intro k _
  exact lru_every_access_misses R n hRn k

/-- Never-evict admission: a new item enters only while the bank has room. -/
def admitAccess (R : ℕ) (bank : List ℕ) (x : ℕ) : List ℕ :=
  if x ∈ bank then bank else if bank.length < R then bank ++ [x] else bank

def admitRun (R n : ℕ) : ℕ → List ℕ
  | 0 => []
  | k + 1 => admitAccess R (admitRun R n k) (k % n)

/-- Closed form: the admission bank holds `0, ..., min k R - 1`. -/
theorem admitRun_eq (R n : ℕ) (hRn : R ≤ n) (k : ℕ) : admitRun R n k = List.range (min k R) := by
  induction k with
  | zero => simp [admitRun]
  | succ k ih =>
    rw [admitRun, ih, admitAccess]
    by_cases hk : k < R
    · have hkn : k % n = k := Nat.mod_eq_of_lt (by omega)
      have h1 : min k R = k := min_eq_left hk.le
      have h2 : min (k + 1) R = k + 1 := min_eq_left hk
      rw [hkn, h1, h2, if_neg (by simp), if_pos (by simp [hk]), List.range_succ]
    · have h1 : min k R = R := min_eq_right (by omega)
      have h2 : min (k + 1) R = R := min_eq_right (by omega)
      rw [h1, h2]
      split_ifs <;> simp_all

/-- After the bank fills (`k ≥ R`), an access hits exactly when its item is one of the first `R`. -/
theorem admit_hit_iff (R n : ℕ) (hRn : R ≤ n) (k : ℕ) (hk : R ≤ k) :
    k % n ∈ admitRun R n k ↔ k % n < R := by
  rw [admitRun_eq R n hRn k, min_eq_right hk, List.mem_range]

/-! ## Any bank policy: at most `R` hits per cycle, so admission is optimal and LRU is the worst case.

A bank policy is ANY update `step : Finset ℕ → ℕ → Finset ℕ` that keeps at most `R` items and can only add the
item just accessed (`step B x ⊆ insert x B`). This covers LRU, never-evict admission, staleness guards, random
eviction, and clairvoyant (Belady) eviction. -/

section AnyPolicy

variable (n : ℕ) (step : Finset ℕ → ℕ → Finset ℕ)

/-- The bank after `k` accesses of the cyclic stream, from an initial bank `B0`. -/
def policyRun (B0 : Finset ℕ) : ℕ → Finset ℕ
  | 0 => B0
  | k + 1 => step (policyRun B0 k) (k % n)

theorem policyRun_card_le (R : ℕ) (hcard : ∀ B x, (step B x).card ≤ R) (B0 : Finset ℕ) (hB0 : B0.card ≤ R) :
    ∀ k, (policyRun n step B0 k).card ≤ R
  | 0 => hB0
  | _ + 1 => hcard _ _

/-- Over a stretch of accesses the bank only gains the items accessed in that stretch. -/
theorem policyRun_subset (hsub : ∀ B x, step B x ⊆ insert x B) (B0 : Finset ℕ) (a : ℕ) :
    ∀ m, policyRun n step B0 (a + m) ⊆ policyRun n step B0 a ∪ (Finset.Ico a (a + m)).image (· % n) := by
  intro m
  induction m with
  | zero => simp
  | succ m ih =>
    intro y hy
    have hy' := hsub _ _ hy
    rw [Finset.mem_insert] at hy'
    rcases hy' with h | h
    · refine Finset.mem_union_right _ (Finset.mem_image.mpr ⟨a + m, ?_, h.symm⟩)
      simp
    · rcases Finset.mem_union.mp (ih h) with h2 | h2
      · exact Finset.mem_union_left _ h2
      · refine Finset.mem_union_right _ ?_
        obtain ⟨s, hs, hs'⟩ := Finset.mem_image.mp h2
        exact Finset.mem_image.mpr ⟨s, by simp at hs ⊢; omega, hs'⟩

/-- Two times less than `n` apart carry different items. -/
theorem mod_ne_of_close (s t : ℕ) (hst : s < t) (hgap : t - s < n) : s % n ≠ t % n := by
  intro h
  have h0 : (t - s) % n = 0 := Nat.sub_mod_eq_zero_of_mod_eq h.symm
  rw [Nat.mod_eq_of_lt hgap] at h0
  omega

/-- A hit within the cycle that starts at `a` was already in the bank at `a`. -/
theorem hit_was_resident (hsub : ∀ B x, step B x ⊆ insert x B) (B0 : Finset ℕ) (a m : ℕ) (hm : m < n)
    (hit : (a + m) % n ∈ policyRun n step B0 (a + m)) : (a + m) % n ∈ policyRun n step B0 a := by
  rcases Finset.mem_union.mp (policyRun_subset n step hsub B0 a m hit) with h | h
  · exact h
  · obtain ⟨s, hs, hs'⟩ := Finset.mem_image.mp h
    simp only [Finset.mem_Ico] at hs
    exact absurd hs' (mod_ne_of_close n s (a + m) (by omega) (by omega))

/-- **Any bank policy hits at most `R` times in any window of `n` consecutive accesses.** -/
theorem hits_per_window_le (R : ℕ) (hsub : ∀ B x, step B x ⊆ insert x B) (hcard : ∀ B x, (step B x).card ≤ R)
    (B0 : Finset ℕ) (hB0 : B0.card ≤ R) (a : ℕ) :
    ((Finset.Ico a (a + n)).filter (fun t => t % n ∈ policyRun n step B0 t)).card ≤ R := by
  refine le_trans (Finset.card_le_card_of_injOn (· % n) (fun t ht => ?_) ?_)
    (policyRun_card_le n step R hcard B0 hB0 a)
  · simp only [Finset.coe_filter, Finset.mem_Ico, Set.mem_setOf_eq] at ht
    obtain ⟨⟨h1, h2⟩, h3⟩ := ht
    have := hit_was_resident n step hsub B0 a (t - a) (by omega) (by rwa [Nat.add_sub_cancel' h1])
    rwa [Nat.add_sub_cancel' h1] at this
  · intro s hs t ht hst
    simp only [Finset.coe_filter, Finset.mem_Ico, Set.mem_setOf_eq] at hs ht
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · exact mod_ne_of_close n s t h (by omega) hst
    · exact mod_ne_of_close n t s h (by omega) hst.symm

end AnyPolicy

/-- Residues of `n` consecutive times hit each item once: exactly `R` of them fall below `R ≤ n`. -/
theorem window_residues_below (n R a : ℕ) (hRn : R ≤ n) :
    ((Finset.Ico a (a + n)).filter (fun t => t % n < R)).card = R := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp at hRn; subst hRn; simp
  have himg : ((Finset.Ico a (a + n)).filter (fun t => t % n < R)).image (· % n) = Finset.range R := by
    ext r
    simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_Ico, Finset.mem_range]
    constructor
    · rintro ⟨t, ⟨_, h⟩, rfl⟩; exact h
    · intro hr
      refine ⟨a + (r + n - a % n) % n, ⟨⟨by omega, by have := Nat.mod_lt (r + n - a % n) hn; omega⟩, ?_⟩, ?_⟩
      all_goals
        have ha := Nat.mod_add_div a n
        have hk : (a % n + (r + n - a % n) % n) % n = r := by
          rw [Nat.add_mod_mod, show a % n + (r + n - a % n) = r + n by have := Nat.mod_lt a hn; omega,
            Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
        rw [Nat.add_mod, Nat.mod_mod, hk]
      omega
  have hinj : Set.InjOn (· % n) ((Finset.Ico a (a + n)).filter (fun t => t % n < R) : Set ℕ) := by
    intro s hs t ht hst
    simp only [Finset.coe_filter, Finset.mem_Ico, Set.mem_setOf_eq] at hs ht
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · exact mod_ne_of_close n s t h (by omega) hst
    · exact mod_ne_of_close n t s h (by omega) hst.symm
  calc ((Finset.Ico a (a + n)).filter (fun t => t % n < R)).card
      = (((Finset.Ico a (a + n)).filter (fun t => t % n < R)).image (· % n)).card :=
        (Finset.card_image_of_injOn hinj).symm
    _ = R := by rw [himg, Finset.card_range]

/-- **Admission is optimal**: once full it attains the universal bound of `R` hits in every window of `n` accesses;
LRU (`lru_zero_hits`) attains `0`, the worst case. -/
theorem admit_hits_per_window (R n a : ℕ) (hRn : R ≤ n) (ha : R ≤ a) :
    ((Finset.Ico a (a + n)).filter (fun t => t % n ∈ admitRun R n t)).card = R := by
  have hc : (Finset.Ico a (a + n)).filter (fun t => t % n ∈ admitRun R n t)
      = (Finset.Ico a (a + n)).filter (fun t => t % n < R) := by
    apply Finset.filter_congr
    intro t ht
    simp only [Finset.mem_Ico] at ht
    exact admit_hit_iff R n hRn t (by omega)
  rw [hc]
  exact window_residues_below n R a hRn


/-! ## Registered nodes (rooting program 2026-10-14) -/

open Foundation.Meta in
section RegisteredNodes

def node_lru_zero_hits : Foundation.Meta.NodeMeta :=
  { decl := ``lru_zero_hits, rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "LRU recycling under cyclic access of more stimuli than slots never hits (thrash)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_admit_hits_per_window : Foundation.Meta.NodeMeta :=
  { decl := ``admit_hits_per_window, rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "Admission control bounds the hits per access window",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

end RegisteredNodes

end Foundation.Rung0.CyclicLRUThrash
