/-
Rung 0 (a controller step's mathematics) — LEAST-RECENTLY-USED RECYCLING THRASHES WHEN THE CUES OUTNUMBER THE
REGISTERS.

The nursery learner, when no carved register matches a presentation and none is free, recycles the least recently used
uncommitted register (learner_v015 `fn__learners_2s__address`). In the capacity suite 24 cues share 16 registers. This
file proves the classic fact behind the churn seen there: under LRU replacement with capacity `k`, the cyclic access
sequence `0, 1, …, n−1, 0, 1, …` over `n > k` items misses on EVERY access. The cache always holds exactly the last
`min k t` items accessed, and the next item is never among them. A cue's register is always recycled before the cue
returns, so no six-success streak can complete until commits shrink the set of cues competing for uncommitted
registers.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `not_mem_window`: the next item of the cycle is not among the last `min k t` accessed when `k < n`.
* `window_succ`: one miss shifts the window (the new item in front, the least recent dropped beyond `k`).
* `lruRun_eq_window`: the LRU cache after `t` cyclic accesses is exactly that window.
* `lru_cyclic_always_misses`: every access of the cycle misses.

RECEIPTS (d185, v15/DESIGN.md section 8.9). The suite's order is shuffled per day, not strictly cyclic, which softens
but does not remove the thrashing. Seed 101, V4, day 1: 131 recycles in 384 episodes. The two noise realizations then
split: the one that committed 7 registers by the end of day 2 stopped recycling (5–44 per day after day 3) and ended
with 14 committed registers and A24 0.934. The other kept recycling (~100 per day), ended with 10, and scored 0.698.

SCOPE: the cyclic sequence and a single LRU pool are the model; the learner also has an eviction gate, releases and
committed (pinned) registers.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.RegisterRecycling

open Foundation.Meta

def lruStep (k : ℕ) (cache : List ℕ) (x : ℕ) : List ℕ :=
  if x ∈ cache then x :: cache.erase x else (x :: cache).take k

def lruRun (k n : ℕ) : ℕ → List ℕ
  | 0 => []
  | t + 1 => lruStep k (lruRun k n t) (t % n)

def window (k n t : ℕ) : List ℕ := (List.range (min k t)).map (fun j => (t - 1 - j) % n)

theorem not_mem_window {k n t : ℕ} (hkn : k < n) : t % n ∉ window k n t := by
  unfold window
  simp only [List.mem_map, List.mem_range, not_exists, not_and]
  intro j hj heq
  have hjk : j < k := lt_of_lt_of_le hj (min_le_left _ _)
  have hjt : j < t := lt_of_lt_of_le hj (min_le_right _ _)
  have ht : t = (t - 1 - j) + (j + 1) := by omega
  have h2 : ((t - 1 - j) + (j + 1)) % n = ((t - 1 - j) + 0) % n := by
    rw [← ht, add_zero]; exact heq.symm
  have h3 : (j + 1) % n = 0 % n := Nat.ModEq.add_left_cancel' (t - 1 - j) h2
  have h4 : n ∣ j + 1 := Nat.dvd_of_mod_eq_zero (by simpa using h3)
  have h5 : n ≤ j + 1 := Nat.le_of_dvd (by omega) h4
  omega

theorem window_succ {k n t : ℕ} (hk : 0 < k) : window k n (t + 1) = (t % n :: window k n t).take k := by
  unfold window
  obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  rcases Nat.lt_or_ge t (k' + 1) with h | h
  · rw [min_eq_right (by omega : t + 1 ≤ k' + 1), min_eq_right (by omega : t ≤ k' + 1)]
    rw [List.take_of_length_le (by simp; omega)]
    conv_lhs => rw [List.range_succ_eq_map]
    rw [List.map_cons, List.map_map]
    congr 1
    simp only [List.map_inj_left, List.mem_range, Function.comp]
    intro a _
    congr 1
    omega
  · rw [min_eq_left (by omega : k' + 1 ≤ t + 1), min_eq_left h]
    rw [List.take_succ_cons, ← List.map_take, List.take_range, min_eq_left (by omega : k' ≤ k' + 1)]
    conv_lhs => rw [List.range_succ_eq_map]
    rw [List.map_cons, List.map_map]
    congr 1
    simp only [List.map_inj_left, List.mem_range, Function.comp]
    intro a _
    congr 1
    omega

/-- **LRU THRASHES ON A CYCLE LONGER THAN THE CACHE.** -/
theorem lruRun_eq_window {k n : ℕ} (hkn : k < n) (hk : 0 < k) : ∀ t, lruRun k n t = window k n t := by
  intro t
  induction t with
  | zero => simp [lruRun, window]
  | succ t ih =>
    simp only [lruRun, ih, lruStep, if_neg (not_mem_window hkn)]
    exact (window_succ hk).symm

theorem lru_cyclic_always_misses {k n : ℕ} (hkn : k < n) (hk : 0 < k) (t : ℕ) : t % n ∉ lruRun k n t := by
  rw [lruRun_eq_window hkn hk]; exact not_mem_window hkn

def node_not_mem_window : NodeMeta :=
  { decl := ``not_mem_window, rung := 0, kind := .proven, root := .mathematics,
    title := "In a cyclic access sequence over n items, the next item is not among the last min(k, t) items accessed when k < n",
    paper := "RegisterRecycling.lean; v15/DESIGN.md section 8.9" }

def node_window_succ : NodeMeta :=
  { decl := ``window_succ, rung := 0, kind := .proven, root := .mathematics,
    title := "One LRU miss shifts the window of the last accesses: the new item in front, the least recent dropped beyond capacity",
    paper := "RegisterRecycling.lean; v15/DESIGN.md section 8.9" }

def node_lruRun_eq_window : NodeMeta :=
  { decl := ``lruRun_eq_window, rung := 0, kind := .proven, root := .mathematics,
    title := "Under LRU replacement with capacity k < n, the cache after t cyclic accesses over n items is exactly the last min(k, t) items accessed",
    paper := "RegisterRecycling.lean; v15/DESIGN.md section 8.9" }

def node_lru_cyclic_always_misses : NodeMeta :=
  { decl := ``lru_cyclic_always_misses, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: d185 - capacity suite (24 cues, 16 registers, LRU recycling of uncommitted registers; per-day shuffled order): V4 seed 101 recycles 131 times in day 1's 384 episodes; the noise realization that committed 7 registers by the end of day 2 stopped recycling (5-44 per day after day 3; 14 committed at the end, A24 0.934), the one with 2 kept recycling ~100 per day (10 committed, A24 0.698); the per-day traces reproduce the d179n runs exactly"],
    title := "Least-recently-used replacement with capacity k misses on every access of a cyclic sequence over n > k items: with more cues than uncommitted registers, a cue's register is always recycled before the cue returns",
    paper := "RegisterRecycling.lean; v15/DESIGN.md section 8.9" }

end Foundation.Rung0.RegisterRecycling
