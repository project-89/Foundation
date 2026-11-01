/-
Rung 0 (a substrate design, stated over its own representation) — WHICH READOUTS OF A LOG-SPACED BELL BANK HEAR A
MEMORY THE SAME AT EVERY AGE: EXACTLY THE TIED ONES.

BellTransport.lean (`logspaced_shift`) proves the transport law of a log-spaced bank: aging a strike by one ratio of the
rates moves its profile over the bands one band slower (band b+1 at age rho tau reads as band b at age tau), and the
fastest band takes a new value. A row of the organism reads the bank through one weight per band (DESIGN 11.171); this
file asks which weightings read a memory the same before and after one step of the transport.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `tied_transport` (THE TIED READOUT IS TRANSPORT-COVARIANT): the equal-weight sum over the bands, extended by one band
  at the slow end, of the transported profile is the fastest band's new value plus the sum of the profile before:
  sum_{b <= n} (transport P p0) b = p0 + sum_{b < n} P b. A memory that has left the fastest band (p0 = 0) and has
  not reached the slow end is heard exactly as before.
* `transport_invariant_iff_tied` (ONLY THE TIED READOUT IS): a per-band readout w hears every profile over the first n
  bands the same after one step of the transport (with the fastest band empty) if and only if w (b + 1) = w b for every
  b < n: its weights are equal across the bands the memory crosses.
* `tied_of_invariant`: the forward half, used by the iff.

SCOPE (what is NOT shown): the organism's reading is pooled, floored and normalized (11.150-11.152), not the bare trace;
the charge of each band (1 - e^{-rate}) scales the transported profile by one ratio per band (PowerLawTraceBank), which a
normalized reading divides out; the slow end's boundary (a memory leaving the slowest band) is excluded by the sums'
ranges. Whether tied rows learn better is DESIGN 11.171's experiment, not a theorem here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.TiedReadout

open Foundation.Meta

/-- A per-band readout `w` of a profile `P` over the bands `0, ..., n - 1`. -/
def readout (w P : ℕ → ℝ) (n : ℕ) : ℝ := ∑ b ∈ Finset.range n, w b * P b

/-- One step of the transport (one ratio of age, BellTransport's `logspaced_shift`): band `b + 1` takes band `b`'s
value and the fastest band takes the value `p0`. -/
def transport (P : ℕ → ℝ) (p0 : ℝ) : ℕ → ℝ := fun b => if b = 0 then p0 else P (b - 1)

/-- **THE TIED READOUT IS TRANSPORT-COVARIANT.** Summed with equal weights over one more band at the slow end, the
transported profile reads as the fastest band's new value plus the profile before. -/
theorem tied_transport (P : ℕ → ℝ) (p0 : ℝ) (n : ℕ) :
    readout (fun _ => 1) (transport P p0) (n + 1) = p0 + readout (fun _ => 1) P n := by
  unfold readout transport
  rw [Finset.sum_range_succ']
  simp only [one_mul, Nat.succ_ne_zero, if_false, if_true, Nat.add_sub_cancel]
  ring

/-- The forward half: a readout that hears every profile the same after one transport step has equal weights on
neighbouring bands. -/
theorem tied_of_invariant (w : ℕ → ℝ) (n : ℕ)
    (h : ∀ P : ℕ → ℝ, readout w (transport P 0) (n + 1) = readout w P n) :
    ∀ b < n, w (b + 1) = w b := by
  intro b hb
  have hP := h (fun k => if k = b then 1 else 0)
  unfold readout transport at hP
  rw [Finset.sum_range_succ'] at hP
  simp only [Nat.succ_ne_zero, if_false, if_true, Nat.add_sub_cancel, mul_zero, add_zero] at hP
  rw [Finset.sum_eq_single b, Finset.sum_eq_single b] at hP
  · simpa using hP
  · intro k _ hk
    simp [hk]
  · intro hbn
    exact absurd (Finset.mem_range.mpr hb) hbn
  · intro k _ hk
    simp [hk]
  · intro hbn
    exact absurd (Finset.mem_range.mpr hb) hbn

/-- **ONLY THE TIED READOUT IS TRANSPORT-INVARIANT.** A per-band readout hears every profile over the first `n` bands
the same after one step of the transport (fastest band empty) if and only if its weights are equal on neighbouring bands
throughout: the tied readout. -/
theorem transport_invariant_iff_tied (w : ℕ → ℝ) (n : ℕ) :
    (∀ P : ℕ → ℝ, (∀ b, n ≤ b → P b = 0) → readout w (transport P 0) (n + 1) = readout w P n) ↔
      ∀ b < n, w (b + 1) = w b := by
  constructor
  · intro h b hb
    have hP := h (fun k => if k = b then 1 else 0) (by
      intro k hk
      have : k ≠ b := by omega
      simp [this])
    unfold readout transport at hP
    rw [Finset.sum_range_succ'] at hP
    simp only [Nat.succ_ne_zero, if_false, if_true, Nat.add_sub_cancel, mul_zero, add_zero] at hP
    rw [Finset.sum_eq_single b, Finset.sum_eq_single b] at hP
    · simpa using hP
    · intro k _ hk
      simp [hk]
    · intro hbn
      exact absurd (Finset.mem_range.mpr hb) hbn
    · intro k _ hk
      simp [hk]
    · intro hbn
      exact absurd (Finset.mem_range.mpr hb) hbn
  · intro hw P _
    unfold readout transport
    rw [Finset.sum_range_succ']
    simp only [Nat.succ_ne_zero, if_false, if_true, Nat.add_sub_cancel, mul_zero, add_zero]
    refine Finset.sum_congr rfl ?_
    intro b hb
    rw [hw b (Finset.mem_range.mp hb)]

/-! ## Bounded theorem-graph surface -/

def node_transport_invariant_iff_tied : NodeMeta :=
  { decl := ``transport_invariant_iff_tied, rung := 0, kind := .proven, root := .mathematics,
    title := "A per-band readout of a log-spaced bell bank hears a memory the same at every age iff its weights are equal across the bands it crosses: the tied readout",
    paper := "TiedReadout.lean; BellTransport.lean; DESIGN 11.171" }

end Foundation.Rung0.TiedReadout
