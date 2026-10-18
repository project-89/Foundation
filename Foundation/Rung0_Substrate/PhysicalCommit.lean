/-
Rung 0 (substrate correspondence for a controller state) — THE COMMIT BIT AS A PHYSICAL STATE: A REGISTER IS COMMITTED
WHEN ITS OUTPUT POWER ALONG ITS BEST ACTION CODE REACHES HALF THE SATURATED POWER AND HALF ITS OWN OUTPUT POWER.

The v0.15 learner keeps a commit bit per register (learner_v015 episode): a success on an uncommitted register writes
one EP contrast toward the taken action's code on the register's bonds, the commit_streak-th consecutive success commits
it, a committed register is not written, and a failure un-commits it and scales its output bonds by 1 − ρ = 1/2. The
physical read (gated_read.drive_index_read, DI_KW_V4) let only committed registers answer its first read. d175 measures
what the bit corresponds to in the couplings: a register's output current along its best action code (|c_aᴴ v| / 4,
v = C[L, units]) grows by about 0.1 per rewarded write and saturates at the commit point (committed registers: median
0.380, 98% of their output current along one code); observation-written registers (chain phase A') carry at most 0.47 of
their output current along an action code. The physical commit state replaces the bit in the read with two half-power
conditions, stated here on output POWERS (squared currents) so no square roots appear:
  P   the output power along the register's best action code (act²)
  Q   the register's largest output power (σ_max(v)²); P ≤ Q
  Psat the saturated along-code power (0.380²)
  physCommitted Psat P Q  :=  Psat / 2 ≤ P  ∧  Q / 2 ≤ P

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `physCommitted_smul_iff`: scaling a register's output bonds by a positive factor (a failure's depression, or uniform
  growth) leaves the alignment condition unchanged; only the strength condition moves.
* `depress_uncommits`, `failure_uncommits`: a register at or below saturation leaves the commit state after any
  depression whose power factor is below 1/2; one failure of the learner (amplitude × 1/2, power × 1/4) is one.
* `misaligned_not_physCommitted`: a register with less than half its output power along every action code is never
  committed, whatever its strength (the observation-written registers).
* `saturated_physCommitted`: a register at saturation with at least half its output power along its code is committed.
* `revising_not_physCommitted`: a revising register whose new code has not overtaken its depressed old code (best code
  power at most Psat / 4) stays out of the commit state; `revised_physCommitted_of_dominant`: once the new code carries at
  least the old code's power and half the saturated power, it is committed (output power at most the sum of the two
  codes' powers).

SCOPE: the saturation bound P ≤ Psat and the per-write growth are measured (d175 receipt), not derived; EP's own
convergence (the contrast vanishes as the free state matches the target) is the physical reason the writes saturate.
The learner still keeps its bit for its write gate; this is the read's qualification rule.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PhysicalCommit

open Foundation.Meta

/-- **THE PHYSICAL COMMIT STATE.** A register whose output power along its best action code `P` reaches half the
saturated power `Psat` and at least half its own largest output power `Q`. -/
def physCommitted (Psat P Q : ℝ) : Prop := Psat / 2 ≤ P ∧ Q / 2 ≤ P

/-- **ALIGNMENT IS SCALE-FREE.** Scaling a register's output powers by `c > 0` (a failure's depression, or uniform
growth) keeps the alignment condition as it was; only the strength condition moves. -/
theorem physCommitted_smul_iff {Psat P Q c : ℝ} (hc : 0 < c) :
    physCommitted Psat (c * P) (c * Q) ↔ Psat / 2 ≤ c * P ∧ Q / 2 ≤ P := by
  unfold physCommitted
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h1, by nlinarith⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, by nlinarith⟩

/-- **A DEPRESSION BELOW HALF POWER UN-COMMITS.** A register at or below saturation (`P ≤ Psat`, `0 < Psat`) is out of
the commit state after its output powers are scaled by any `k` with `0 ≤ k < 1/2`. -/
theorem depress_uncommits {Psat P Q k : ℝ} (hsat : 0 < Psat) (hP : P ≤ Psat) (hk0 : 0 ≤ k) (hk : k < 1 / 2) :
    ¬ physCommitted Psat (k * P) (k * Q) := by
  rintro ⟨h1, _⟩
  have : k * P ≤ k * Psat := mul_le_mul_of_nonneg_left hP hk0
  nlinarith

/-- **ONE FAILURE UN-COMMITS.** The learner's failure scales a register's output bonds by `1 − ρ = 1/2`, its output
powers by `1/4`; a register at or below saturation leaves the commit state. -/
theorem failure_uncommits {Psat P Q : ℝ} (hsat : 0 < Psat) (hP : P ≤ Psat) :
    ¬ physCommitted Psat ((1 / 2) ^ 2 * P) ((1 / 2) ^ 2 * Q) :=
  depress_uncommits hsat hP (by norm_num) (by norm_num)

/-- **MISALIGNED REGISTERS ARE NEVER COMMITTED.** Less than half the output power along the best action code excludes a
register at any strength (the registers written by observation, whose output lies along consequence patterns). -/
theorem misaligned_not_physCommitted {Psat P Q : ℝ} (h : P < Q / 2) : ¬ physCommitted Psat P Q :=
  fun hc => absurd hc.2 (not_le.mpr h)

/-- **A SATURATED, ALIGNED REGISTER IS COMMITTED.** -/
theorem saturated_physCommitted {Psat Q : ℝ} (h0 : 0 ≤ Psat) (hal : Q ≤ 2 * Psat) : physCommitted Psat Psat Q :=
  ⟨by linarith, by linarith⟩

/-- **A REVISION IS NOT COMMITTED WHILE THE OLD CODE DOMINATES.** After a failure the old code's power is at most
`Psat / 4`; while the new code's power has not overtaken it, the best code is the old one and the register stays out of
the commit state. -/
theorem revising_not_physCommitted {Psat pOld pNew Q : ℝ} (hsat : 0 < Psat) (hold : pOld ≤ Psat / 4)
    (hdom : pNew ≤ pOld) : ¬ physCommitted Psat (max pOld pNew) Q := by
  rintro ⟨h1, _⟩
  rw [max_eq_left hdom] at h1
  linarith

/-- **A REVISION IS COMMITTED ONCE THE NEW CODE DOMINATES.** With the register's output power at most the two codes'
powers together, a new code carrying at least the old code's power and half the saturated power is committed. -/
theorem revised_physCommitted_of_dominant {Psat pOld pNew Q : ℝ} (hQ : Q ≤ pOld + pNew) (hdom : pOld ≤ pNew)
    (hstr : Psat / 2 ≤ pNew) : physCommitted Psat pNew Q :=
  ⟨hstr, by linarith⟩

def node_physCommitted_smul_iff : NodeMeta :=
  { decl := ``physCommitted_smul_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Scaling a register's output powers by a positive factor leaves the physical commit state's alignment condition unchanged; only its strength condition moves",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_depress_uncommits : NodeMeta :=
  { decl := ``depress_uncommits, rung := 0, kind := .proven, root := .mathematics,
    title := "A register at or below saturation leaves the physical commit state after any depression of its output powers by a factor below 1/2",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_failure_uncommits : NodeMeta :=
  { decl := ``failure_uncommits, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: d175 - on 937 carved registers of U3's captured, end and chain states the output current along the best action code is 0.11/0.20/0.29/0.35/0.39 after 1-5 rewarded writes and 0.381 (median) when committed, 98.6% along one code; observation-written registers carry at most 0.47 of their current along an action code. With the physical commit state in place of the bit the physical read scores R5 3/4 (as the bit), capacity 0.892 vs 0.885, near-copy A kept 0.732 vs 0.698 and S 0.836 vs 0.898 (registers committed by a revision stay below threshold)"],
    title := "One failure of the learner (output bonds x 1/2, output powers x 1/4) takes a register at or below saturation out of the physical commit state (half the saturated along-code power and half its own output power along its best action code)",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_misaligned_not_physCommitted : NodeMeta :=
  { decl := ``misaligned_not_physCommitted, rung := 0, kind := .proven, root := .mathematics,
    title := "A register with less than half its output power along its best action code is never in the physical commit state, whatever its strength",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_saturated_physCommitted : NodeMeta :=
  { decl := ``saturated_physCommitted, rung := 0, kind := .proven, root := .mathematics,
    title := "A register at the saturated along-code power with at least half its output power along that code is in the physical commit state",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_revising_not_physCommitted : NodeMeta :=
  { decl := ``revising_not_physCommitted, rung := 0, kind := .proven, root := .mathematics,
    title := "A revising register whose new code has not overtaken its depressed old code (best code power at most a quarter of saturation) stays out of the physical commit state",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_revised_physCommitted_of_dominant : NodeMeta :=
  { decl := ``revised_physCommitted_of_dominant, rung := 0, kind := .proven, root := .mathematics,
    title := "A revised register whose new code carries at least its old code's power and half the saturated power is in the physical commit state (output power at most the two codes' powers together)",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

end Foundation.Rung0.PhysicalCommit
