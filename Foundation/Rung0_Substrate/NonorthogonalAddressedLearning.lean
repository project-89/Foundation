/-
Rung 0 -- exact interference algebra for overlapping addressed updates.

The existing one-step delta law exposes collateral displacement of another
readout.  This module records the two identities needed to reason about a
genuinely overlapping two-write mechanism:

* the second target residual receives the exact Gram cross-term from the
  first write; and
* reversing two fixed addressed writes produces an exact commutator.

Neither overlap nor noncommutativity is treated as learning by itself.  The
explicit witness built on this file must separately prove nonzero gains,
nonzero pre-write errors, contraction, selection, and physical support.
-/
import Foundation.Rung0_Substrate.OnlineAddressedLearning
import Foundation.Rung0_Substrate.SequentialAddressedLearning

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace

section ExactInterference

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The exact transported residual at cue `d` after an addressed write at
cue `c`.  The sign is the target-error sign convention
`target - readout`: positive collateral readout subtracts from the residual. -/
theorem addressedTargetError_after_other_delta
    (ηc yc yd : ℝ) (state c d : V) :
    addressedTargetError yd (addressedDeltaUpdate ηc yc state c) d =
      addressedTargetError yd state d -
        ηc * addressedTargetError yc state c * inner ℝ c d := by
  simp only [addressedTargetError, addressedDeltaUpdate, priorReadout,
    inner_add_left, real_inner_smul_left]
  ring

/-- Exact order defect for two fixed addressed delta writes.  This is the
nonorthogonal companion to `addressedDeltaUpdate_commute_of_orthogonal`.
The formula also makes clear that nonzero cue overlap alone is insufficient:
zero gain, zero pre-write error, or a cancelling error/cue combination can
still make the defect vanish. -/
theorem addressedDeltaUpdate_order_defect
    (ηc yc ηd yd : ℝ) (state c d : V) :
    addressedDeltaUpdate ηd yd
          (addressedDeltaUpdate ηc yc state c) d -
        addressedDeltaUpdate ηc yc
          (addressedDeltaUpdate ηd yd state d) c =
      ((ηc * ηd * inner ℝ c d) * addressedTargetError yd state d) • c -
        ((ηc * ηd * inner ℝ c d) * addressedTargetError yc state c) • d := by
  have hd := addressedTargetError_after_other_delta ηc yc yd state c d
  have hc := addressedTargetError_after_other_delta ηd yd yc state d c
  rw [real_inner_comm c d] at hc
  simp only [addressedDeltaUpdate] at hd hc ⊢
  rw [hd, hc]
  module

/-- With zero overlap, the exact commutator vanishes.  The explicit witness
uses this as the paired no-shared-coordinate control. -/
theorem addressedDeltaUpdate_order_defect_eq_zero_of_orthogonal
    (ηc yc ηd yd : ℝ) (state c d : V)
    (horth : inner ℝ c d = 0) :
    addressedDeltaUpdate ηd yd
          (addressedDeltaUpdate ηc yc state c) d -
        addressedDeltaUpdate ηc yc
          (addressedDeltaUpdate ηd yd state d) c = 0 := by
  rw [addressedDeltaUpdate_order_defect, horth]
  simp

/-- A zero first error kills both its write and its collateral effect even
when the cues overlap.  This is the first "overlap is not sufficient" fence. -/
theorem addressedTargetError_after_other_delta_of_first_error_zero
    (ηc yc yd : ℝ) (state c d : V)
    (herror : addressedTargetError yc state c = 0) :
    addressedTargetError yd (addressedDeltaUpdate ηc yc state c) d =
      addressedTargetError yd state d := by
  rw [addressedTargetError_after_other_delta, herror]
  ring

/-- A zero first gain likewise kills the collateral effect without changing
the cue geometry. -/
theorem addressedTargetError_after_other_delta_zero_rate
    (yc yd : ℝ) (state c d : V) :
    addressedTargetError yd (addressedDeltaUpdate 0 yc state c) d =
      addressedTargetError yd state d := by
  simp

end ExactInterference

def node_addressedDeltaUpdate_order_defect : NodeMeta :=
  { decl := ``addressedDeltaUpdate_order_defect, rung := 0, kind := .proven, root := .scaffold,
    title := "NONORTHOGONAL ADDRESSED-UPDATE COMMUTATOR: reversing two fixed delta writes produces exactly the cue-overlap times a gain/error-weighted vector defect; overlap alone remains insufficient when gains, errors, or the weighted cue difference vanish",
    paper := "OSCILLATORY_SYSTEM_REALIZATION_2026-08-28 nonorthogonal/interference continuation" }

end Foundation.Rung0
