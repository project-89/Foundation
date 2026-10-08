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
  then on an access hits exactly when its item is one of those `R`: `R` hits in every subsequent cycle of `n`.

SCOPE (do not round up). The stream here is strictly cyclic; the nursery presents shuffled cycles, where LRU's hit
rate is small but not zero. Nothing here models addressing noise, false-novel carving, consolidation, or a
Nursery capability. The theorem explains the A24 mechanism class (cyclic working set > bank under LRU); it does
not certify the organism.
-/
import Mathlib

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

end Foundation.Rung0.CyclicLRUThrash
