/-
Rung 0 (substrate) — ROTATIONS WITH AN EXACT ZERO TEST SIMULATE COUNTER MACHINES STEP FOR STEP (SO, WITH MINSKY'S
THEOREM CITED, A FINITE CONTROL DRIVING TWO SUCH ROTATION COUNTERS IS TURING COMPLETE IN THE INFINITE-PRECISION
IDEALIZATION); AT ANY FINITE PRECISION ONLY FINITELY MANY COUNTS ARE DISTINGUISHABLE.

DESIGN 11.192: the Turing completeness of rotations, asked about by Michael. It is an external paper's claim ("The
Geometric Computer", on S³): the July external review (EXTREVIEW_GEOMETRIC_COMPUTER_2026-07-20, claim 4 and CE1-CE2)
verified as standard its two-counter Minsky machine on orbit rotations (INC/DEC one orbit step forward/back, JZ the
threshold test σ < ε) and found the zero test to be a selection, not a group operation; the intake spec
(LMH_LEAN_INTAKE_SPEC_2026-07-20, 6.1) rejected it for kernel intake and kept it as prose. Here the encoding half of
6.1's bridge (INC/DEC/JZ as a counter machine) and its precision limit are proven; Minsky's reduction is cited.

THE MODEL. A `k`-counter (Minsky) machine on a state type `Q`: each state carries an instruction `inc c q'` (add 1 to
counter `c`, go to `q'`), `jzdec c q₀ q₁` (if counter `c` is 0 go to `q₀`, else subtract 1 and go to `q₁`) or `halt`. A
configuration is `(q, n)`, `n : Fin k → ℕ`; `cntStep` gives the next one, `none` at `halt`. The rotation machine runs
the same program on `(q, z)`, `z : Fin k → ℂ`: `inc` turns `z c` by `u` (`turn`: multiplies it by `u`), `jzdec` tests
`z c = 1` exactly (go to `q₀`) and otherwise turns `z c` back by `u⁻¹` (go to `q₁`). The encoding is
`enc u (q, n) = (q, c ↦ u^{n c})`: the state kept, each count a phase. `runs f a t` is `t` steps of a partial step map.
For `u = e^{iθ}` each counter is a lossless phase turned by `θ` per count (a picture of a ringing phase, not the
organism's decaying, struck bells); the state and the program are a finite digital control.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `rotation_not_root`: if `θ/2π` is irrational, `(e^{iθ})ⁿ = 1` only for `n = 0` (`Complex.exp_eq_one_iff`).
* `one_radian_not_root`: so one radian, `u = e^{i}`, is no root of unity (`irrational_pi`).
* `pow_inj`, `enc_injective`: for `u ≠ 0` no root of unity, `uᵃ = uᵇ` only if `a = b`: the encoding is injective, so
  the counts are read back from the phases.
* `step_law` (THE STEP LAW): for such `u`, `rotStep (enc s) = Option.map enc (cntStep s)` for every program and every
  configuration: INC is `u^{n+1} = uⁿ u`, DEC is `u^{n−1} = uⁿ u⁻¹` for `n ≥ 1`, the test exact as `uⁿ = 1 ↔ n = 0`.
* `runs_law` (THE RUNS): the `t`-th rotation configuration is the encoding of the `t`-th counter configuration (as
  options). `halting_law`: the rotation machine is halted at step `t` in `w` iff `w = enc b` with the counter machine
  halted at step `t` in `b`: the same halting time, the encoded counts. `one_radian_simulates`: so for `u = e^{i}`.
* `precision_limit` (THE PRECISION LIMIT, Dirichlet): for any `θ` and `M ≥ 1` some count `1 ≤ k ≤ M` has
  `|e^{ikθ} − 1| ≤ 2π/(M + 1)`. `zero_test_confuses`: for `ε > 0` some count `1 ≤ k < 2π/ε + 1` turns the phase back to
  within `ε` of the zero mark.
* `noisy_test_errs`: so for ANY zero test that sees the phase only through a reading within `ε/2` of it, at count 0
  or at a count `1 ≤ k < 2π/ε + 1` some admissible reading makes it answer wrong (the worst case over readings).
* `distinguishable_card_le` (FINITE STATES): counts whose phases lie pairwise more than `ε` apart number at most
  `⌈2π/ε⌉`: read at precision `ε`, a phase holds at most `⌈2π/ε⌉` counts (no unbounded counter in a noisy phase).
* `group_sector`: INC and DEC act on the phases as turns by `u` and `u⁻¹`: each undoes the other, so each is a
  bijection, and any two turns commute. `turn_adds_angle`: on unit phases a turn adds its angle (CharacterLattice's
  sums). `inc_step_bijective`: an INC step maps the configurations at its state one to one onto those at its successor.
* `control_reads_only_test`: the next state depends on the phases only through the zero test.
* `selection_sector`: the zero test's action on the phases, the branch forgotten (`testAct`), is not injective (counts
  0 and 1 both land on 0) and is no turn. `jzdec_injective_iff`: the step at a test is injective exactly when its two
  branches differ: the outcome of the selection is kept only by the control state.
* Helpers: `norm_exp_sub_exp_le` (`|e^{is} − e^{it}| ≤ |s − t|`), `exp_fract` (a phase sees its angle mod 2π).

SCOPE (what is NOT shown): Turing completeness itself is Minsky's theorem (two-counter machines simulate Turing
machines: the tape held as a Gödel number, the input given encoded as `2^x`, the simulation exponentially or more
slower), cited, not proven: Mathlib has Turing machines (`Turing.TM0`, `TM1`, `TM2`; `Turing.PartrecToTM2` in
TMToPartrec) but no counter machines and no Minsky reduction; at `k = 2` with `Q` finite the machines here are
Minsky's. The control (the state and the program) is a finite digital controller; only the counters are phases. Exact
phases, a turn of infinite order (a root of unity of order `N` counts modulo `N`) and an exact zero test are the
idealization: `step_law` needs the test `z c = 1` exactly, and a reading of any finite precision confuses a nonzero
count with zero (`noisy_test_errs`). A threshold test such as the reviewed construction's JZ, `σ < ε`, passes a nonzero
count (`zero_test_confuses`, on the circle the orbit runs on), so, read literally, its counters are bounded: the Turing
completeness the review verified as standard is that of the exact idealization proven here. The read error here is
bounded, not random: thermal phase noise gives a finite capacity (ChannelCapacity's von Mises channel), not modelled
here. A decaying turn (`0 < |u| < 1`) is still nonzero and no root of unity, so the step law holds for it, but DEC then
multiplies the amplitude by `1/|u| > 1` (a gain); the precision results are stated for unit rotations. Neither the turn
nor the test is derived from oscillator dynamics. No claim that the organism computes this way.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.RotationCounterMachine

open Foundation.Meta
open Complex
open scoped Real

/-! ## The two machines -/

/-- One instruction of a `k`-counter (Minsky) machine on the states `Q`. -/
inductive Instr (Q : Type*) (k : ℕ) where
  /-- Add one to counter `c`, go to `q'`. -/
  | inc (c : Fin k) (q' : Q)
  /-- If counter `c` is zero go to `q₀`, else subtract one and go to `q₁`. -/
  | jzdec (c : Fin k) (q₀ q₁ : Q)
  /-- Stop. -/
  | halt

variable {Q : Type*} {k : ℕ}

/-- The counter machine's instruction on the counts (`none` at `halt`). -/
def cntExec : Instr Q k → (Fin k → ℕ) → Option (Q × (Fin k → ℕ))
  | .inc c q', n => some (q', Function.update n c (n c + 1))
  | .jzdec c q₀ q₁, n => if n c = 0 then some (q₀, n) else some (q₁, Function.update n c (n c - 1))
  | .halt, _ => none

/-- The counter machine's step. -/
def cntStep (P : Q → Instr Q k) (s : Q × (Fin k → ℕ)) : Option (Q × (Fin k → ℕ)) := cntExec (P s.1) s.2

/-- The turn of counter `c`'s phase by `g`: INC is `turn u`, DEC is `turn u⁻¹`. -/
noncomputable def turn (g : ℂ) (c : Fin k) (z : Fin k → ℂ) : Fin k → ℂ := Function.update z c (z c * g)

/-- The rotation machine's instruction on the phases: the same program, the zero test `z c = 1` exact. -/
noncomputable def rotExec (u : ℂ) : Instr Q k → (Fin k → ℂ) → Option (Q × (Fin k → ℂ))
  | .inc c q', z => some (q', turn u c z)
  | .jzdec c q₀ q₁, z => if z c = 1 then some (q₀, z) else some (q₁, turn u⁻¹ c z)
  | .halt, _ => none

/-- The rotation machine's step. -/
noncomputable def rotStep (u : ℂ) (P : Q → Instr Q k) (s : Q × (Fin k → ℂ)) : Option (Q × (Fin k → ℂ)) :=
  rotExec u (P s.1) s.2

/-- The encoding: the state kept, each count `n` turned into the phase `uⁿ`. -/
noncomputable def enc (u : ℂ) (s : Q × (Fin k → ℕ)) : Q × (Fin k → ℂ) := (s.1, fun c => u ^ s.2 c)

/-- `t` steps of a partial step map (`none` once it has halted). -/
def runs {α : Type*} (f : α → Option α) (a : α) : ℕ → Option α
  | 0 => some a
  | t + 1 => (runs f a t).bind f

/-! ## Part A — no root of unity: the counts are read back -/

/-- **AN IRRATIONAL TURN NEVER CLOSES.** If `θ/2π` is irrational, `(e^{iθ})ⁿ = 1` only for `n = 0`. -/
theorem rotation_not_root {θ : ℝ} (hθ : Irrational (θ / (2 * π))) (n : ℕ) (h : exp (θ * I) ^ n = 1) : n = 0 := by
  rw [← exp_nat_mul] at h
  obtain ⟨m, hm⟩ := Complex.exp_eq_one_iff.1 h
  by_contra hn
  have him : (n : ℝ) * θ = m * (2 * π) := by simpa using congrArg Complex.im hm
  apply hθ.ne_rational m n
  rw [Int.cast_natCast, div_eq_div_iff (by positivity) (Nat.cast_ne_zero.2 hn)]
  linear_combination him

/-- **ONE RADIAN IS NO ROOT OF UNITY.** `(e^{i})ⁿ = 1` only for `n = 0`, since `π` is irrational. -/
theorem one_radian_not_root (n : ℕ) (h : exp I ^ n = 1) : n = 0 := by
  have hθ : Irrational ((1 : ℝ) / (2 * π)) := by
    rw [one_div]; simpa using (irrational_pi.natCast_mul (two_ne_zero : (2 : ℕ) ≠ 0)).inv
  exact rotation_not_root hθ n (by simpa using h)

/-- For `u ≠ 0` no root of unity, `uᵃ = uᵇ` only if `a = b`. -/
theorem pow_inj {u : ℂ} (hu0 : u ≠ 0) (hu : ∀ n : ℕ, u ^ n = 1 → n = 0) {a b : ℕ} (h : u ^ a = u ^ b) : a = b := by
  wlog hab : a ≤ b generalizing a b
  · exact (this h.symm (by omega)).symm
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hab
  rw [pow_add] at h
  have hd : u ^ d = 1 := mul_left_cancel₀ (pow_ne_zero a hu0) (by rw [mul_one]; exact h.symm)
  rw [hu d hd, add_zero]

/-- **THE COUNTS ARE READ BACK FROM THE PHASES.** For `u ≠ 0` no root of unity the encoding is injective. -/
theorem enc_injective {u : ℂ} (hu0 : u ≠ 0) (hu : ∀ n : ℕ, u ^ n = 1 → n = 0) :
    Function.Injective (enc u : Q × (Fin k → ℕ) → Q × (Fin k → ℂ)) := by
  rintro ⟨q, n⟩ ⟨q', n'⟩ h
  simp only [enc, Prod.mk.injEq] at h
  obtain ⟨rfl, h2⟩ := h
  exact Prod.ext rfl (funext fun c => pow_inj hu0 hu (congrFun h2 c))

/-! ## Part B — the step law and the runs -/

/-- **THE STEP LAW.** For `u ≠ 0` no root of unity, the rotation machine's step on an encoded configuration is the
encoding of the counter machine's step, for every program: INC is `u^{n+1} = uⁿ u`, DEC is `u^{n−1} = uⁿ u⁻¹` for
`n ≥ 1`, and the zero test is exact because `uⁿ = 1` iff `n = 0`. -/
theorem step_law {u : ℂ} (hu0 : u ≠ 0) (hu : ∀ n : ℕ, u ^ n = 1 → n = 0) (P : Q → Instr Q k)
    (s : Q × (Fin k → ℕ)) : rotStep u P (enc u s) = Option.map (enc u) (cntStep P s) := by
  obtain ⟨q, n⟩ := s
  have hupd : ∀ (c : Fin k) (m : ℕ),
      Function.update (fun c' => u ^ n c') c (u ^ m) = fun c' => u ^ Function.update n c m c' := fun c m => by
    funext c'; simp only [Function.update_apply]; split_ifs <;> rfl
  show rotExec u (P q) (fun c => u ^ n c) = Option.map (enc u) (cntExec (P q) n)
  cases P q with
  | inc c q' =>
    show some (q', Function.update (fun c => u ^ n c) c (u ^ n c * u))
      = some (q', fun c' => u ^ Function.update n c (n c + 1) c')
    rw [← pow_succ, hupd]
  | jzdec c q₀ q₁ =>
    show (if u ^ n c = 1 then some (q₀, fun c => u ^ n c)
        else some (q₁, Function.update (fun c => u ^ n c) c (u ^ n c * u⁻¹)))
      = Option.map (enc u) (if n c = 0 then some (q₀, n) else some (q₁, Function.update n c (n c - 1)))
    by_cases h0 : n c = 0
    · rw [if_pos (by rw [h0, pow_zero]), if_pos h0]; rfl
    · obtain ⟨m, hm⟩ : ∃ m, n c = m + 1 := ⟨n c - 1, by omega⟩
      rw [if_neg (fun h => h0 (hu _ h)), if_neg h0, hm, pow_succ, mul_inv_cancel_right₀ hu0, Nat.add_sub_cancel,
        hupd]
      rfl
  | halt => rfl

/-- **THE RUNS.** The `t`-th configuration of the rotation machine from an encoded start is the encoding of the
counter machine's `t`-th configuration (`none` in both once halted). -/
theorem runs_law {u : ℂ} (hu0 : u ≠ 0) (hu : ∀ n : ℕ, u ^ n = 1 → n = 0) (P : Q → Instr Q k)
    (s : Q × (Fin k → ℕ)) (t : ℕ) :
    runs (rotStep u P) (enc u s) t = Option.map (enc u) (runs (cntStep P) s t) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    simp only [runs, ih]
    rcases runs (cntStep P) s t with _ | b
    · rfl
    · exact step_law hu0 hu P b

/-- **SAME HALTING TIME, ENCODED COUNTS.** The rotation machine is halted at step `t` in `w` exactly when `w` is the
encoding of a configuration in which the counter machine is halted at step `t` (unique, by `enc_injective`). -/
theorem halting_law {u : ℂ} (hu0 : u ≠ 0) (hu : ∀ n : ℕ, u ^ n = 1 → n = 0) (P : Q → Instr Q k)
    (s : Q × (Fin k → ℕ)) (t : ℕ) (w : Q × (Fin k → ℂ)) :
    (runs (rotStep u P) (enc u s) t = some w ∧ rotStep u P w = none) ↔
      ∃ b, w = enc u b ∧ runs (cntStep P) s t = some b ∧ cntStep P b = none := by
  rw [runs_law hu0 hu]
  constructor
  · rintro ⟨h1, h2⟩
    obtain ⟨b, hb, rfl⟩ := Option.map_eq_some_iff.1 h1
    rw [step_law hu0 hu, Option.map_eq_none_iff] at h2
    exact ⟨b, rfl, hb, h2⟩
  · rintro ⟨b, rfl, hb, h2⟩
    rw [hb, step_law hu0 hu, h2]
    exact ⟨rfl, rfl⟩

/-- **ONE RADIAN SIMULATES.** With one radian per count, `u = e^{i}`, the hypotheses hold: for every program every run
of the rotation machine is the encoded run of the counter machine. -/
theorem one_radian_simulates (P : Q → Instr Q k) (s : Q × (Fin k → ℕ)) (t : ℕ) :
    runs (rotStep (exp I) P) (enc (exp I) s) t = Option.map (enc (exp I)) (runs (cntStep P) s t) :=
  runs_law (exp_ne_zero I) one_radian_not_root P s t

/-! ## Part C — the precision limit -/

/-- `|e^{is} − e^{it}| ≤ |s − t|`. -/
theorem norm_exp_sub_exp_le (s t : ℝ) : ‖exp (s * I) - exp (t * I)‖ ≤ |s - t| := by
  have h : exp (s * I) - exp (t * I) = exp (t * I) * (exp (I * ((s - t : ℝ) : ℂ)) - 1) := by
    rw [mul_sub, ← exp_add, mul_one]; congr 2; push_cast; ring
  rw [h, norm_mul, norm_exp_ofReal_mul_I, one_mul]
  exact Real.norm_exp_I_mul_ofReal_sub_one_le.trans_eq (Real.norm_eq_abs _)

/-- A phase sees its angle only modulo `2π`: `e^{ix} = e^{i 2π fract(x/2π)}`. -/
theorem exp_fract (x : ℝ) : exp (x * I) = exp ((2 * π * Int.fract (x / (2 * π)) : ℝ) * I) := by
  have hx : x = 2 * π * Int.fract (x / (2 * π)) + ⌊x / (2 * π)⌋ * (2 * π) := by
    have h1 := Int.fract_add_floor (x / (2 * π))
    have h2 : 2 * π * (x / (2 * π)) = x := by field_simp
    linear_combination (-(2 * π)) * h1 - h2
  have hc : (x : ℂ) * I = ((2 * π * Int.fract (x / (2 * π)) : ℝ) : ℂ) * I + (⌊x / (2 * π)⌋ : ℤ) * (2 * π * I) := by
    conv_lhs => rw [hx]
    push_cast; ring
  rw [hc, exp_add, exp_int_mul_two_pi_mul_I, mul_one]

/-- **THE PRECISION LIMIT** (Dirichlet). For any angle `θ` and `M ≥ 1` some count `1 ≤ k ≤ M` turns the phase back to
within `2π/(M + 1)` of the zero mark: `|e^{ikθ} − 1| ≤ 2π/(M + 1)`. -/
theorem precision_limit (θ : ℝ) {M : ℕ} (hM : 0 < M) :
    ∃ k : ℕ, 0 < k ∧ k ≤ M ∧ ‖exp (θ * I) ^ k - 1‖ ≤ 2 * π / (M + 1) := by
  obtain ⟨j, k, hk0, hkM, hjk⟩ := Real.exists_int_int_abs_mul_sub_le (θ / (2 * π)) hM
  lift k to ℕ using hk0.le
  refine ⟨k, by exact_mod_cast hk0, by exact_mod_cast hkM, ?_⟩
  have hk : exp (θ * I) ^ k = exp ((k * θ : ℝ) * I) := by rw [← exp_nat_mul]; congr 1; push_cast; ring
  have h1 : (1 : ℂ) = exp ((2 * π * j : ℝ) * I) := by
    rw [← exp_int_mul_two_pi_mul_I j]; congr 1; push_cast; ring
  rw [hk, h1]
  refine (norm_exp_sub_exp_le _ _).trans ?_
  have hjk' : |(k : ℝ) * (θ / (2 * π)) - j| ≤ 1 / (M + 1) := by exact_mod_cast hjk
  have h2π : (0 : ℝ) < 2 * π := by positivity
  calc |(k : ℝ) * θ - 2 * π * j| = 2 * π * |(k : ℝ) * (θ / (2 * π)) - j| := by
        rw [← abs_of_pos h2π, ← abs_mul, abs_of_pos h2π]; congr 1; field_simp
    _ ≤ 2 * π * (1 / (M + 1)) := by gcongr
    _ = 2 * π / (M + 1) := by ring

/-- **A FINITE-PRECISION ZERO TEST CONFUSES A COUNT WITH ZERO.** For `ε > 0` some count `1 ≤ k < 2π/ε + 1` turns the
phase back to within `ε` of the zero mark. -/
theorem zero_test_confuses (θ : ℝ) {ε : ℝ} (hε : 0 < ε) :
    ∃ k : ℕ, 0 < k ∧ (k : ℝ) < 2 * π / ε + 1 ∧ ‖exp (θ * I) ^ k - 1‖ ≤ ε := by
  have hM : 0 < ⌈2 * π / ε⌉₊ := Nat.ceil_pos.2 (by positivity)
  obtain ⟨k, hk0, hkM, hk⟩ := precision_limit θ hM
  refine ⟨k, hk0, (Nat.cast_le.2 hkM).trans_lt (Nat.ceil_lt_add_one (by positivity)), hk.trans ?_⟩
  have hc := Nat.le_ceil (2 * π / ε)
  rw [div_le_iff₀ hε] at hc
  rw [div_le_iff₀ (by positivity)]
  nlinarith

/-- **NO EXACT ZERO TEST AT FINITE PRECISION.** Let `T r` be any test's answer "the count is zero" on a reading `r`. If
it sees the phase only through a reading within `ε/2` of it, then at count 0 or at some count `1 ≤ k < 2π/ε + 1` there
is an admissible reading on which it answers wrong (`T r` holds exactly when the count is not zero). This is the worst
case over readings: the midpoint of the phases of counts 0 and `k` lies within `ε/2` of both. -/
theorem noisy_test_errs (θ : ℝ) {ε : ℝ} (hε : 0 < ε) (T : ℂ → Prop) :
    ∃ n : ℕ, (n : ℝ) < 2 * π / ε + 1 ∧ ∃ r : ℂ, ‖r - exp (θ * I) ^ n‖ ≤ ε / 2 ∧ (T r ↔ n ≠ 0) := by
  obtain ⟨k, hk0, hkε, hk⟩ := zero_test_confuses θ hε
  have hr0 : ‖(exp (θ * I) ^ k + 1) / 2 - exp (θ * I) ^ 0‖ ≤ ε / 2 := by
    rw [pow_zero, show (exp (θ * I) ^ k + 1) / 2 - 1 = (exp (θ * I) ^ k - 1) / 2 by ring, norm_div]
    norm_num; linarith
  have hrk : ‖(exp (θ * I) ^ k + 1) / 2 - exp (θ * I) ^ k‖ ≤ ε / 2 := by
    rw [show (exp (θ * I) ^ k + 1) / 2 - exp (θ * I) ^ k = -((exp (θ * I) ^ k - 1) / 2) by ring, norm_neg, norm_div]
    norm_num; linarith
  by_cases hT : T ((exp (θ * I) ^ k + 1) / 2)
  · exact ⟨k, hkε, _, hrk, by simp [hT, hk0.ne']⟩
  · exact ⟨0, by rw [Nat.cast_zero]; positivity, _, hr0, by simp [hT]⟩

/-- **FINITELY MANY DISTINGUISHABLE COUNTS.** Counts whose phases `e^{inθ}` lie pairwise more than `ε` apart number at
most `⌈2π/ε⌉`: read at precision `ε`, a phase holds at most `⌈2π/ε⌉` counts (pigeonhole on `⌈2π/ε⌉` arcs). -/
theorem distinguishable_card_le (θ : ℝ) {ε : ℝ} (hε : 0 < ε) (S : Finset ℕ)
    (hS : ∀ a ∈ S, ∀ b ∈ S, a ≠ b → ε < ‖exp (θ * I) ^ a - exp (θ * I) ^ b‖) :
    S.card ≤ ⌈2 * π / ε⌉₊ := by
  by_contra hlt
  rw [not_le] at hlt
  set M := ⌈2 * π / ε⌉₊
  have hMr : (0 : ℝ) < M := Nat.cast_pos.2 (Nat.ceil_pos.2 (by positivity))
  have hMε : 2 * π ≤ M * ε := by have := Nat.le_ceil (2 * π / ε); rwa [div_le_iff₀ hε] at this
  have hmaps : ∀ a ∈ S, (fun a : ℕ => ⌊Int.fract (a * θ / (2 * π)) * M⌋) a ∈ Finset.Ico (0 : ℤ) M := fun a _ => by
    rw [Finset.mem_Ico]
    exact ⟨Int.floor_nonneg.2 (mul_nonneg (Int.fract_nonneg _) hMr.le),
      Int.floor_lt.2 (by push_cast; exact mul_lt_of_lt_one_left hMr (Int.fract_lt_one _))⟩
  have hcard : (Finset.Ico (0 : ℤ) M).card < S.card := by simpa using hlt
  obtain ⟨a, ha, b, hb, hab, hfab⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hcard hmaps
  have hdiff := Int.abs_sub_lt_one_of_floor_eq_floor hfab
  rw [← sub_mul, abs_mul, abs_of_pos hMr] at hdiff
  set D := |Int.fract (a * θ / (2 * π)) - Int.fract (b * θ / (2 * π))|
  have hpow : ∀ n : ℕ, exp (θ * I) ^ n = exp ((2 * π * Int.fract (n * θ / (2 * π)) : ℝ) * I) := fun n => by
    rw [← exp_fract, ← exp_nat_mul]; congr 1; push_cast; ring
  have hdist : ‖exp (θ * I) ^ a - exp (θ * I) ^ b‖ ≤ 2 * π * D := by
    rw [hpow a, hpow b]
    refine (norm_exp_sub_exp_le _ _).trans_eq ?_
    rw [← mul_sub, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 * π)]
  have h1 : 2 * π * D ≤ M * ε * D := mul_le_mul_of_nonneg_right hMε (abs_nonneg _)
  have h2 : M * ε * D < ε := by linarith [mul_lt_mul_of_pos_left hdiff hε]
  linarith [hS a ha b hb hab]

/-! ## Part D — the two sectors: group moves and one selection -/

/-- **THE GROUP SECTOR.** INC and DEC act on the phases as the turns by `u` and `u⁻¹`: each undoes the other, so a
turn is a bijection of the phase vectors, and any two turns commute (an abelian group action, CharacterLattice). -/
theorem group_sector {u : ℂ} (hu0 : u ≠ 0) (c : Fin k) :
    Function.LeftInverse (turn u⁻¹ c) (turn u c) ∧ Function.RightInverse (turn u⁻¹ c) (turn u c) ∧
      Function.Bijective (turn u c) ∧
      ∀ (g : ℂ) (d : Fin k) (z : Fin k → ℂ), turn u c (turn g d z) = turn g d (turn u c z) := by
  have hl : Function.LeftInverse (turn u⁻¹ c) (turn u c) := fun z => by simp [turn, mul_inv_cancel_right₀ hu0]
  have hr : Function.RightInverse (turn u⁻¹ c) (turn u c) := fun z => by simp [turn, inv_mul_cancel_right₀ hu0]
  refine ⟨hl, hr, ⟨hl.injective, hr.surjective⟩, fun g d z => ?_⟩
  by_cases hcd : c = d
  · subst hcd
    simp only [turn, Function.update_self, Function.update_idem]
    rw [mul_right_comm]
  · simp only [turn, Function.update_of_ne hcd, Function.update_of_ne (Ne.symm hcd)]
    exact Function.update_comm (Ne.symm hcd) _ _ _

/-- **A TURN ADDS ITS ANGLE.** Turning unit phases `e^{iφ}` by `e^{iθ}` on counter `c` gives `e^{i(φ_c + θ)}` there and
keeps the others: the phase sums of the character lattice (CharacterLattice.angle_sum_welldefined). -/
theorem turn_adds_angle (θ : ℝ) (φ : Fin k → ℝ) (c : Fin k) :
    turn (exp (θ * I)) c (fun c' => exp (φ c' * I))
      = Function.update (fun c' => exp (φ c' * I)) c (exp ((φ c + θ : ℝ) * I)) := by
  unfold turn; congr 1; rw [← exp_add]; congr 1; push_cast; ring

/-- **AN INC STEP IS A BIJECTION.** If `P q = inc c q'` (`u ≠ 0`), every configuration `(q', w)` is the step of exactly
one configuration `(q, z)`. -/
theorem inc_step_bijective {u : ℂ} (hu0 : u ≠ 0) (P : Q → Instr Q k) {q q' : Q} {c : Fin k}
    (hP : P q = .inc c q') (w : Fin k → ℂ) : ∃! z, rotStep u P (q, z) = some (q', w) := by
  obtain ⟨hl, hr, -, -⟩ := group_sector hu0 c
  have hstep : ∀ z, rotStep u P (q, z) = some (q', turn u c z) := fun z => by
    show rotExec u (P q) z = _; rw [hP]; rfl
  refine ⟨turn u⁻¹ c w, ?_, fun z hz => ?_⟩
  · show rotStep u P (q, turn u⁻¹ c w) = some (q', w)
    rw [hstep, hr w]
  · have hz' : rotStep u P (q, z) = some (q', w) := hz
    rw [hstep, Option.some.injEq, Prod.mk.injEq] at hz'
    rw [← hz'.2, hl z]

/-- **CONTROL READS THE PHASES ONLY THROUGH THE TEST.** From a state `q`, two phase vectors lead to the same next state
(or both halt) unless `q` carries a zero test on a counter read as 1 in one and not in the other: INC and DEC never
read the data. -/
theorem control_reads_only_test (u : ℂ) (P : Q → Instr Q k) (q : Q) (z z' : Fin k → ℂ)
    (h : ∀ c q₀ q₁, P q = .jzdec c q₀ q₁ → (z c = 1 ↔ z' c = 1)) :
    Option.map Prod.fst (rotStep u P (q, z)) = Option.map Prod.fst (rotStep u P (q, z')) := by
  show Option.map Prod.fst (rotExec u (P q) z) = Option.map Prod.fst (rotExec u (P q) z')
  cases hP : P q with
  | inc c q' => rfl
  | jzdec c q₀ q₁ =>
    have h' := h c q₀ q₁ hP
    simp only [rotExec]
    by_cases h1 : z c = 1
    · rw [if_pos h1, if_pos (h'.1 h1)]; rfl
    · rw [if_neg h1, if_neg (fun h2 => h1 (h'.2 h2))]; rfl
  | halt => rfl

/-- The zero test's action on the phases with the branch forgotten: counter `c` turned back by `u` unless it reads 1. -/
noncomputable def testAct (u : ℂ) (c : Fin k) (z : Fin k → ℂ) : Fin k → ℂ := if z c = 1 then z else turn u⁻¹ c z

/-- **THE SELECTION SECTOR.** For `u ≠ 0, 1` the zero test's action on the phases is not injective — the phase vectors
of count 0 and count 1 on counter `c` (the others at 0) both land on count 0 — and it is no turn: no `g` makes it
`turn g c`. -/
theorem selection_sector {u : ℂ} (hu0 : u ≠ 0) (hu1 : u ≠ 1) (c : Fin k) :
    testAct u c (fun _ => 1) = testAct u c (Function.update (fun _ => 1) c u) ∧
      (fun _ => (1 : ℂ)) ≠ Function.update (fun _ => 1) c u ∧ ¬ ∃ g : ℂ, ∀ z, testAct u c z = turn g c z := by
  have h1 : testAct u c (fun _ => 1) = fun _ => 1 := by simp [testAct]
  have h2 : testAct u c (Function.update (fun _ => 1) c u) = fun _ => 1 := by
    simp [testAct, hu1, turn, mul_inv_cancel₀ hu0]
  refine ⟨h1.trans h2.symm, fun h => hu1 ?_, ?_⟩
  · simpa using (congrFun h c).symm
  · rintro ⟨g, hg⟩
    have hg1 := congrFun (hg (fun _ => 1)) c
    have hg2 := congrFun (hg (Function.update (fun _ => 1) c u)) c
    rw [h1] at hg1; rw [h2] at hg2
    simp only [turn, Function.update_self, one_mul] at hg1 hg2
    rw [← hg1, mul_one] at hg2
    exact hu1 hg2.symm

/-- **THE SELECTION IS RECORDED ONLY IN THE CONTROL.** At a zero test `P q = jzdec c q₀ q₁` (`u ≠ 0, 1`) the step from
`q` is injective exactly when the two branches differ: when they agree, the configurations with count 0 and count 1
on counter `c` (the others at 0) step to the same configuration. -/
theorem jzdec_injective_iff {u : ℂ} (hu0 : u ≠ 0) (hu1 : u ≠ 1) (P : Q → Instr Q k) {q q₀ q₁ : Q} {c : Fin k}
    (hP : P q = .jzdec c q₀ q₁) : Function.Injective (fun z => rotStep u P (q, z)) ↔ q₀ ≠ q₁ := by
  have hstep : ∀ z, rotStep u P (q, z) = if z c = 1 then some (q₀, z) else some (q₁, turn u⁻¹ c z) := fun z => by
    show rotExec u (P q) z = _; rw [hP]; rfl
  constructor
  · intro hinj hq
    subst hq
    obtain ⟨heq, hne, -⟩ := selection_sector hu0 hu1 c
    refine hne (hinj ?_)
    have hm : ∀ z, rotStep u P (q, z) = some (q₀, testAct u c z) := fun z => by
      rw [hstep]; unfold testAct; split_ifs <;> rfl
    show rotStep u P (q, fun _ => 1) = rotStep u P (q, Function.update (fun _ => 1) c u)
    rw [hm, hm, heq]
  · intro hq z z' h
    simp only [hstep] at h
    split_ifs at h
    · exact (Prod.mk.inj (Option.some.inj h)).2
    · exact absurd (Prod.mk.inj (Option.some.inj h)).1 hq
    · exact absurd (Prod.mk.inj (Option.some.inj h)).1.symm hq
    · exact (group_sector (inv_ne_zero hu0) c).2.2.1.1 (Prod.mk.inj (Option.some.inj h)).2

/-! ## Bounded theorem-graph surface -/

def node_step_law : NodeMeta :=
  { decl := ``step_law, rung := 0, kind := .proven, root := .mathematics,
    title := "THE STEP LAW: for u nonzero and no root of unity, a rotation machine (INC multiplies a counter's phase by u, DEC by 1/u, the zero test reads phase = 1 exactly) takes one step exactly as the counter machine it encodes (count n as the phase u^n), for every program",
    paper := "RotationCounterMachine.lean; CharacterLattice; EXTREVIEW_GEOMETRIC_COMPUTER_2026-07-20 claim 4; DESIGN 11.192",
    imports := ["exact phases and an exact zero test z = 1 (the infinite-precision idealization; noisy_test_errs breaks it)",
      "a finite digital control holding the state and the program (only the counters are phases)"] }

def node_halting_law : NodeMeta :=
  { decl := ``halting_law, rung := 0, kind := .proven, root := .mathematics,
    title := "THE RUNS: the rotation machine is halted at step t in w iff w encodes a configuration in which the counter machine is halted at step t: the same halting time, the counts read back from the phases (enc_injective)",
    paper := "RotationCounterMachine.lean; CharacterLattice; EXTREVIEW_GEOMETRIC_COMPUTER_2026-07-20 claim 4; DESIGN 11.192",
    imports := ["Minsky's theorem (two-counter machines simulate Turing machines; cited, not proven) for the Turing-completeness reading",
      "exact phases and an exact zero test z = 1 (the infinite-precision idealization)"] }

def node_one_radian_simulates : NodeMeta :=
  { decl := ``one_radian_simulates, rung := 0, kind := .proven, root := .mathematics,
    title := "ONE RADIAN SIMULATES: with u = e^i (no root of unity since pi is irrational) every run of the rotation machine is the encoded run of the counter machine, for every program",
    paper := "RotationCounterMachine.lean; CharacterLattice; EXTREVIEW_GEOMETRIC_COMPUTER_2026-07-20 claim 4; DESIGN 11.192",
    imports := ["exact phases and an exact zero test z = 1 (the infinite-precision idealization)",
      "a finite digital control holding the state and the program (only the counters are phases)"] }

def node_noisy_test_errs : NodeMeta :=
  { decl := ``noisy_test_errs, rung := 0, kind := .proven, root := .mathematics,
    title := "NO EXACT ZERO TEST AT FINITE PRECISION: for any test that sees a unit phase only through a reading within eps/2 of it, at count 0 or at some count k with 1 <= k < 2 pi/eps + 1 some admissible reading makes it answer wrong (Dirichlet approximation; the worst case over readings)",
    paper := "RotationCounterMachine.lean; ChannelCapacity; DESIGN 11.192",
    imports := ["a bounded read error eps/2 (thermal phase noise, ChannelCapacity's von Mises channel, is not modelled)"] }

def node_distinguishable_card_le : NodeMeta :=
  { decl := ``distinguishable_card_le, rung := 0, kind := .proven, root := .mathematics,
    title := "FINITELY MANY DISTINGUISHABLE COUNTS: counts whose unit phases lie pairwise more than eps apart number at most ceil(2 pi/eps): read at precision eps a phase counter has at most ceil(2 pi/eps) distinguishable counts",
    paper := "RotationCounterMachine.lean; ChannelCapacity; DESIGN 11.192",
    imports := ["a reader that separates two phases only when they lie more than eps apart (a precision model, not derived)"] }

def node_selection_sector : NodeMeta :=
  { decl := ``selection_sector, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SELECTION SECTOR: INC and DEC are invertible commuting turns (group_sector), but the zero test's action on the phases is not injective (counts 0 and 1 both land on 0) and is no turn: the one non-group step is a selection",
    paper := "RotationCounterMachine.lean; CharacterLattice, BondTwistAlgebra; EXTREVIEW_GEOMETRIC_COMPUTER_2026-07-20 CE2; DESIGN 11.192" }

end Foundation.Rung0.RotationCounterMachine
