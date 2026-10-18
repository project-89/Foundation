/-
Rung 0 (substrate correspondence for a controller state) — THE COMMIT BIT AS A PHYSICAL STATE: A REGISTER IS COMMITTED
WHEN ITS OUTPUT POWER ALONG ITS BEST ACTION CODE REACHES HALF THE SATURATED POWER AND HALF ITS OWN OUTPUT POWER.

The v0.15 learner keeps a commit bit per register (learner_v015 episode): a success on an uncommitted register writes
one EP contrast toward the taken action's code on the register's bonds, the commit_streak-th consecutive success commits
it, a committed register is not written, and a failure un-commits it and scales its output bonds by 1 − ρ = 1/2. The
physical read (gated_read.drive_index_read, DI_KW_V4) let only committed registers answer its first read. d175 measures
what the bit corresponds to in the couplings: a register's output current along its best action code (|c_aᴴ v| / 4,
v = C[L, units]) grows by about 0.1 per rewarded write, more slowly as it rises, and stops at the commit point because a
committed register is not written (committed registers: median 0.380, 98% of their output current along one code); observation-written registers (chain phase A') carry at most 0.47 of
their output current along an action code. The physical commit state replaces the bit in the read with two half-power
conditions, stated here on output POWERS (squared currents) so no square roots appear:
  P   the output power along the register's best action code (act²)
  Q   the register's largest output power (σ_max(v)²); P ≤ Q
  Psat the along-code power at commit (0.380², the level after a commit streak's five writes; called saturated below)
  physCommitted Psat P Q  :=  Psat / 2 ≤ P  ∧  Q / 2 ≤ P

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `physCommitted_smul_iff`: scaling a register's output bonds by a positive factor (a failure's depression, or uniform
  growth) leaves the alignment condition unchanged; only the strength condition moves.
* `depress_uncommits`, `failure_uncommits`: a register at or below saturation leaves the commit state after any
  depression whose power factor is below 1/2; one failure of the learner (amplitude × 1/2, power × 1/4) is one.
  `failure_survives_iff`: without that hypothesis, a register survives one failure exactly when P ≥ 2 Psat (act ≥ 0.537,
  about 11–12 writes on the measured curve) and it is aligned.
* `misaligned_not_physCommitted`: a register with less than half its output power along every action code is never
  committed, whatever its strength (the observation-written registers).
* `saturated_physCommitted`: a register at saturation with at least half its output power along its code is committed.
* `revising_not_physCommitted`: a revising register whose new code has not overtaken its depressed old code (best code
  power at most Psat / 4) stays out of the commit state; `revised_physCommitted_of_dominant`: once the new code carries at
  least the old code's power and half the saturated power, it is committed (output power at most the sum of the two
  codes' powers).
* Where a supersede stops (d176–d178). `supersede_stop_le`: a supersede writes until the register's settle says the new
  code, so it stops within one write's growth of the old code's current; `supersede_stop_not_physCommitted`: after one
  failure from saturation that stop is below half power whenever one write adds less than (1/√2 − 1/2) of the saturated
  amplitude; `supersede_band_straddles`: at the measured sizes (0.380, 0.09 per write) the stop band straddles the
  threshold, so U3's revision-committed registers land on either side of it (measured: 0.20–0.26, all below).
  `writes_reach`, `writes_reach_threshold`: writing until committed ends within (θ − start) / gmin writes.
* Supersede-to-physical (d178). `RegState.run_inv`: if every commit and every rewrite of a committed register lands at a
  physically committed state, every run keeps each committed register physically committed (the physical read misses
  none); `RegState.commit_below_breaks`: U3's commit at a stop below half power breaks it; `committed_failed_gap`: under
  the invariant a committed register and a just-failed one differ by a factor of two in power.

SCOPE: Psat and the per-write growth are measured (d175 receipt). Psat is NOT an EP fixed point (correction, d181): the
writes slow but keep raising the output current (0.40 / 0.43 / … 0.55 after 6 / 7 / … 12 writes from cleared outputs;
EPWriteGrowth.lean derives the write's size as a finite-time response of the nudged settle and a reduced simulation
reproduces the measured curve). The hypothesis P ≤ Psat (depress_uncommits, committed_failed_gap) therefore holds for
registers written only up to their commit, which U3's write gate gives (a committed register is not written) except
inside the supersede and rewrite loops. The learner still keeps its bit for its write gate; this is the read's
qualification rule.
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

/-- **EXACTLY WHICH REGISTERS SURVIVE ONE FAILURE.** The writes do not saturate (EPWriteGrowth; d181: 0.55 after 12
writes), so `P ≤ Psat` is not automatic. After one failure (powers × 1/4) a register is still physically committed iff
its along-code power was at least twice the commit level and it was aligned: `2 Psat ≤ P ∧ Q / 2 ≤ P`. On the measured
growth curve that is act ≥ √2 · 0.380 ≈ 0.537, about 11–12 writes, which only long write loops reach. -/
theorem failure_survives_iff {Psat P Q : ℝ} :
    physCommitted Psat ((1 / 2) ^ 2 * P) ((1 / 2) ^ 2 * Q) ↔ 2 * Psat ≤ P ∧ Q / 2 ≤ P := by
  unfold physCommitted
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨by nlinarith, by nlinarith⟩
  · rintro ⟨h1, h2⟩
    exact ⟨by nlinarith, by nlinarith⟩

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

/-! ### Where a supersede stops (d176–d178)

A supersede (learner_v015.py:547, 1358, 1954) writes toward the new code until the register's own settle says it, then
grants the register authority. The settle says the new code once the new code's output current overtakes the others,
so the stopping point is set by the competition, not by saturation. Stated on amplitudes (output currents `a`; powers
`a²`, `Psat = s²` with `s` = 0.380): before the last write the new current was at most the old code's, the old current
does not grow while the register is written toward the new code, and one write adds at most `g` to the new current. -/

/-- **A SUPERSEDE STOPS WITHIN ONE WRITE OF THE OLD CODE.** If the new code's current before the last write was at most
the old code's current, the old current is at most `a0`, and the last write added at most `g`, then the new current at
the stop is at most `a0 + g`. -/
theorem supersede_stop_le {aPrev aOldPrev a0 aStop g : ℝ} (hprev : aPrev ≤ aOldPrev) (hold : aOldPrev ≤ a0)
    (hg : aStop ≤ aPrev + g) : aStop ≤ a0 + g := by
  linarith

/-- **A SUPERSEDE AFTER ONE FAILURE STOPS BELOW HALF POWER WHEN A WRITE IS SMALL.** One failure from at most saturation
leaves the old code at most `s / 2`, so the stop is at most `s / 2 + g` (`supersede_stop_le`). If
`(s / 2 + g)² < s² / 2`, i.e. `g < (1/√2 − 1/2) s ≈ 0.207 s`, the register stops outside the physical commit state. At
the measured `s = 0.380` and `g ≈ 0.09` per write near this level the stop band `(old, s/2 + g] ≈ (·, 0.28]` straddles
the threshold `s/√2 = 0.269` instead (`supersede_band_straddles`): the d175 registers that the hp read excluded were
all committed this way, at 0.20–0.26. -/
theorem supersede_stop_not_physCommitted {s g aStop Q : ℝ} (h0 : 0 ≤ aStop) (hstop : aStop ≤ s / 2 + g)
    (hsmall : (s / 2 + g) ^ 2 < s ^ 2 / 2) : ¬ physCommitted (s ^ 2) (aStop ^ 2) Q := by
  rintro ⟨h1, _⟩
  have hsq : aStop ^ 2 ≤ (s / 2 + g) ^ 2 := by nlinarith
  linarith

/-- **AT THE MEASURED SIZES THE STOP BAND STRADDLES THE THRESHOLD.** With `s = 0.380` and `g = 0.09`, the band's top
`s / 2 + g = 0.28` lies above the half-power amplitude (`0.28² > 0.380² / 2`) while the depressed old code lies below it
(`0.19² < 0.380² / 2`): whether a supersede ends committed depends on where in the band it stops. -/
theorem supersede_band_straddles :
    (0.380 / 2 : ℝ) ^ 2 < (0.380 : ℝ) ^ 2 / 2 ∧ (0.380 : ℝ) ^ 2 / 2 < (0.380 / 2 + 0.09) ^ 2 := by
  constructor <;> norm_num

/-- **WRITING UNTIL COMMITTED ENDS WITHIN A BOUNDED NUMBER OF WRITES.** If each of the first `n` writes adds at least
`gmin` to the new code's current, the current after them is at least `a 0 + n · gmin`; so `n ≥ (θ − a 0) / gmin`
writes reach any threshold `θ`. d178's supersede writes until the register is physically committed (SUPERSEDE_BUDGET 8):
from a stop near the depressed old code (≥ 0.19) to `s/√2 = 0.269` at the growth measured there (≥ 0.06 per write) this
is at most two writes (d178: one to three extra writes). -/
theorem writes_reach {a : ℕ → ℝ} {gmin : ℝ} (n : ℕ) (hstep : ∀ k, k < n → a k + gmin ≤ a (k + 1)) :
    a 0 + n * gmin ≤ a n := by
  induction n with
  | zero => simp
  | succ m ih =>
    have h1 := ih (fun k hk => hstep k (Nat.lt_succ_of_lt hk))
    have h2 := hstep m (Nat.lt_succ_self m)
    push_cast
    linarith

theorem writes_reach_threshold {a : ℕ → ℝ} {gmin θ : ℝ} (n : ℕ) (hstep : ∀ k, k < n → a k + gmin ≤ a (k + 1))
    (hn : θ - a 0 ≤ n * gmin) : θ ≤ a n := by
  have := writes_reach n hstep
  linarith

/-! ### Supersede-to-physical keeps every committed register physically committed (d178)

A register's read-relevant state is its commit bit and its output powers. The events that touch them: a rewarded write
on an uncommitted register; a commit (the streak's sixth success, or a supersede's exit); a failure (bit cleared, powers
scaled); a rewrite of a register whose bit stays set (the authority path's recall fix, learner_v015.py:547); serving
without a write. d178 admits a commit or a rewrite only at a physically committed state: the supersede and the recall
fix write until the register is physically committed (exceeding SUPERSEDE_BUDGET is excluded by hypothesis), and a
streak commit is assumed to land there (5 rewarded writes: 0.385 from a fresh register). Then a committed register is
always physically committed, so the physical read's first pass misses none (counter `pc_missing` = 0, bandit 104/107).
U3's supersede commits at the stop (`supersede_stop_le`), which can lie below half power: the commit that breaks the
invariant (`commit_below_breaks`). -/

/-- A register's commit bit and output powers (best-code `P`, largest `Q`). -/
structure RegState where
  bit : Bool
  P : ℝ
  Q : ℝ

/-- The learner's events on one register. -/
inductive RegEvent
  | write (P Q : ℝ)
  | commit
  | fail (k : ℝ)
  | rewrite (P Q : ℝ)
  | serve

/-- One event. A committed register is not written (U3's write gate closes at commit). -/
def RegState.step (s : RegState) : RegEvent → RegState
  | .write P Q => if s.bit then s else ⟨false, P, Q⟩
  | .commit => ⟨true, s.P, s.Q⟩
  | .fail k => ⟨false, k * s.P, k * s.Q⟩
  | .rewrite P Q => ⟨s.bit, P, Q⟩
  | .serve => s

/-- d178's admissibility: a commit or a rewrite only at a physically committed state. -/
def RegState.admits (Psat : ℝ) (s : RegState) : RegEvent → Prop
  | .commit => physCommitted Psat s.P s.Q
  | .rewrite P Q => physCommitted Psat P Q
  | _ => True

/-- The invariant: a committed register is physically committed. -/
def RegState.inv (Psat : ℝ) (s : RegState) : Prop := s.bit = true → physCommitted Psat s.P s.Q

/-- **ONE ADMISSIBLE EVENT PRESERVES THE INVARIANT.** -/
theorem RegState.step_inv {Psat : ℝ} {s : RegState} {e : RegEvent} (hs : s.inv Psat) (he : s.admits Psat e) :
    (s.step e).inv Psat := by
  cases e with
  | write P Q =>
    unfold RegState.step
    by_cases hb : s.bit = true
    · simp only [hb, if_true]; exact hs
    · simp only [hb]; intro h; exact absurd h (by simp)
  | commit => intro _; exact he
  | fail k => intro h; exact absurd h (by simp [RegState.step])
  | rewrite P Q => intro h; exact he
  | serve => exact hs

/-- Running a list of events. -/
def RegState.run (s : RegState) : List RegEvent → RegState
  | [] => s
  | e :: es => (s.step e).run es

/-- Every event of the list is admissible at the state it meets. -/
def RegState.admitsAll (Psat : ℝ) (s : RegState) : List RegEvent → Prop
  | [] => True
  | e :: es => s.admits Psat e ∧ (s.step e).admitsAll Psat es

/-- **SUPERSEDE-TO-PHYSICAL KEEPS THE INVARIANT ON EVERY RUN.** From a state where it holds (an uncommitted register),
any run of admissible events ends with every committed register physically committed. -/
theorem RegState.run_inv {Psat : ℝ} : ∀ (es : List RegEvent) (s : RegState), s.inv Psat → s.admitsAll Psat es →
    (s.run es).inv Psat
  | [], _, hs, _ => hs
  | e :: es, s, hs, ⟨he, hrest⟩ => RegState.run_inv es (s.step e) (RegState.step_inv hs he) hrest

/-- **A COMMIT BELOW THE PHYSICAL COMMIT STATE BREAKS IT.** U3's supersede commits wherever it stops; a stop outside the
physical commit state (`supersede_stop_not_physCommitted`) leaves a committed register the physical read does not
qualify (bandit 107's register 4 at 0.220, bandit 104's register 6 at 0.208). -/
theorem RegState.commit_below_breaks {Psat : ℝ} {s : RegState} (h : ¬ physCommitted Psat s.P s.Q) :
    ¬ (s.step .commit).inv Psat :=
  fun hi => h (hi rfl)

/-- **UNDER THE INVARIANT ONE FAILURE SEPARATES BY A FACTOR OF TWO IN POWER.** A committed register has `P ≥ Psat / 2`;
one failure from at most saturation leaves `P ≤ Psat / 4`. So under d178 the couplings tell a committed register from a
just-failed one, which U3's early supersede stop (near `Psat / 4`) did not allow (DESIGN 8.7: at ρ = 1/2 two rewarded
writes and saturation-then-one-failure coincide). -/
theorem committed_failed_gap {Psat P Q : ℝ} (hc : physCommitted Psat P Q) (hP : P ≤ Psat) (hsat : 0 < Psat) :
    (1 / 2) ^ 2 * P ≤ Psat / 4 ∧ Psat / 4 < Psat / 2 ∧ Psat / 2 ≤ P := by
  refine ⟨by nlinarith, by linarith, hc.1⟩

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

def node_failure_survives_iff : NodeMeta :=
  { decl := ``failure_survives_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "After one failure (output powers x 1/4) a register is still in the physical commit state exactly when its along-code power was at least twice the commit level and it was aligned",
    paper := "PhysicalCommit.lean; v15/DESIGN.md sections 8.7, 8.9" }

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

def node_supersede_stop_le : NodeMeta :=
  { decl := ``supersede_stop_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A write sequence that stops at the first write after which the new code's current exceeds a non-growing old current bounded by a0 ends at most one write's growth above a0",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_supersede_stop_not_physCommitted : NodeMeta :=
  { decl := ``supersede_stop_not_physCommitted, rung := 0, kind := .proven, root := .mathematics,
    title := "A supersede that stops within one write of an old code depressed to half the saturated amplitude ends outside the physical commit state whenever one write adds less than (1/sqrt 2 - 1/2) of the saturated amplitude",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_supersede_band_straddles : NodeMeta :=
  { decl := ``supersede_band_straddles, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: d175 - saturated along-code current 0.380 (committed registers, median), growth about 0.09 per rewarded write at 0.2-0.29 (0.197 -> 0.288 from write 2 to 3); the 21 committed registers the half-power read excluded were all committed by a revision or the authority path, at 0.20-0.26; bandit 107's revised register 0.220, bandit 104's register 6 0.208"],
    title := "At the measured saturated current (0.380) and growth per write (0.09) the stop band of a supersede after one failure straddles the half-power threshold: the depressed old code lies below it and the band's top above it",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_writes_reach : NodeMeta :=
  { decl := ``writes_reach, rung := 0, kind := .proven, root := .mathematics,
    title := "If each of the first n writes adds at least gmin to a current, the current after them is at least its start plus n gmin",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_writes_reach_threshold : NodeMeta :=
  { decl := ``writes_reach_threshold, rung := 0, kind := .proven, root := .mathematics,
    title := "Writes that each add at least gmin reach a threshold theta within (theta - start) / gmin writes",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_RegState_step_inv : NodeMeta :=
  { decl := ``RegState.step_inv, rung := 0, kind := .proven, root := .controller,
    title := "Each event of the learner on a register (write while uncommitted, commit, failure, rewrite with the bit set, serve) preserves 'committed implies physically committed' when commits and rewrites land only at physically committed states",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_RegState_run_inv : NodeMeta :=
  { decl := ``RegState.run_inv, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: d178 (commit_arms.PhysCommitSupU3) - the supersede and the recall fix write until the register is physically committed: bandit 104 three extra writes, bandit 107 one, and the physical read misses no committed register (pc_missing 0) on either; streak commits are assumed to land in the commit state (5 rewarded writes: 0.385 from a fresh register), which capacity 103 contradicts once mid-training (a streak commit at 0.185, alignment 0.80)"],
    title := "If every commit and every rewrite of a committed register lands at a physically committed state (d178's supersede-to-physical), every run of the learner's events keeps each committed register physically committed",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_RegState_commit_below_breaks : NodeMeta :=
  { decl := ``RegState.commit_below_breaks, rung := 0, kind := .proven, root := .controller,
    title := "A commit at a state outside the physical commit state (U3's supersede stopping below half power) leaves a committed register that the physical commit state does not qualify",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

def node_committed_failed_gap : NodeMeta :=
  { decl := ``committed_failed_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "A physically committed register at or below saturation has at least half the saturated power, and one failure leaves it at most a quarter: a factor-two gap in power between committed and just-failed registers",
    paper := "PhysicalCommit.lean; v15/DESIGN.md section 8.7" }

end Foundation.Rung0.PhysicalCommit
