/-
Rung 0 (substrate) — A ROTATION SUBSTRATE'S THREE OPERATIONS: FLAT HOLONOMY ADDS (AND ONLY ADDS), CURVATURE
MULTIPLIES (AT LEADING ORDER), AND AN EXACT ZERO TEST CONTROLS; THE FLAT TURNS AND THE TEST SIMULATE COUNTER MACHINES;
AT FINITE PRECISION EACH HOLDS FINITELY MANY DISTINGUISHABLE VALUES (THE PRODUCTS: OF BOUNDED OPERANDS).

DESIGN 11.193 (the phase organ: past items as phasors that keep turning, read by phase-aware rows) and the open end of
11.192 (phase binding composes sum rules only; products need "a non-abelian bond or a branching program, not shown").
A bridge in the style of LongContextRoute, but self-contained: what it needs from CharacterLattice, PlaquetteCurvature
and RotationCounterMachine is restated (the precision laws generalized), not imported.

THE MODEL. SUMS (the flat sector): bonds `j : Fin K` carry twists `ψ j ∈ ℝ` (BondTwistAlgebra's); a path is a list of
steps `(j, n)`, bond `j` crossed `n ∈ ℤ` times (backward for `n < 0`); its phase is `Σ n ψ_j`, its holonomy the unit
phasor `e^{i Σ n ψ_j}` in `Circle`. PRODUCTS (the curvature sector): so(3) as `ℝ³`, the cross product its bracket,
generators `e_x, e_y, e_z` (PlaquetteCurvature's `Jx, Jy, Jz`); the plaquette of turns by `a` about `e_x` and by `b`
about `e_y` has the bracket `(a e_x) × (b e_y)` as its leading term. CONTROL (RotationCounterMachine's machines): a
`k`-counter Minsky machine on states `Q` (`inc c q'`, `jzdec c q₀ q₁`, `halt`; `cntStep`) and the rotation machine
running the same program on phases (`rotStep`: INC multiplies counter `c`'s phase by `u`, DEC by `u⁻¹`, the zero test
reads `z c = 1` exactly); `enc u (q, n) = (q, c ↦ u^{n c})`; `runs f a t` is `t` steps of a partial map. PRECISION `ε`:
two values are told apart only when more than `ε` apart (unit phasors in `ℂ`; a product on its `e_z` read-out).

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `phase_append`, `hol_append`: concatenating two paths adds their phases and multiplies their holonomies.
* `hol_eq_prod`, `hol_welldefined`: a holonomy is the product of the bond phasors `e^{iψ_j}` to the integer crossings,
  so twists with the same bond phasors (differing by multiples of `2π`) give every path the same holonomy.
* `scale_welldefined_iff`: `ψ ↦ e^{irψ}` is a function of `e^{iψ}` (a circle map) exactly when `r` is an integer.
* `flat_adds` (SUMS): the facts above as one conjunction (of `scale_welldefined_iff` the integer direction).
  `flat_no_product` (THE FLAT SECTOR ONLY ADDS; CharacterLattice.no_variable_angle_product, reproved through
  `scale_welldefined_iff`): no `f : Circle → Circle → Circle` has `f (e^{ia}) (e^{ib}) = e^{iab}` for all real `a, b`.
  `flat_commutator`: the commutator loop (`j`, `l`, back along `j`, back along `l`) has holonomy 1 for any twists.
* `cross_ex_ey`, `ez_ne_zero`, `bracket_scaled`: `e_x × e_y = e_z ≠ 0`; `(a e_x) × (b e_y) = (a b) e_z`.
* `curvature_multiplies` (PRODUCTS): that bracket, its `e_z` read-out exactly `a b`; `(a, b) ↦ (a e_x) × (b e_y)` is a
  nonzero bilinear map; and, in the same statement, the flat commutator loop is trivial and no circle map multiplies.
* `rotation_not_root`, `irrational_one_radian`: if `θ/2π` is irrational, `(e^{iθ})ⁿ = 1` only for `n = 0`; `1/2π` is.
* `control_simulates` (THE STEP LAW): for `u ≠ 0` no root of unity, `rotStep (enc s) = Option.map enc (cntStep s)` for
  every program and configuration; `runs_law`: so run for run. `count_holonomy`: the phase `e^{iθn}` of count `n` is the
  flat holonomy of `n` crossings of one bond of twist `θ` (INC and DEC add or remove a crossing: `hol_append`).
* `zero_test_confuses` (Dirichlet): for any `θ` and `ε > 0` some count `1 ≤ n < 2π/ε + 1` has `|e^{iθn} − 1| ≤ ε`.
* `bucket_card_le`, `circle_card_le`, `line_card_le` (PIGEONHOLE): reals in `[0, Mδ)` pairwise at least `δ` apart number
  at most `M`; so unit phasors pairwise more than `ε` apart at most `⌈2π/ε⌉`, reals in `[−L, L]` at most `⌊2L/ε⌋ + 1`.
  `flat_card_le`, `count_card_le`, `product_card_le`: at precision `ε` flat holonomies hold at most `⌈2π/ε⌉` values, a
  rotation counter at most `⌈2π/ε⌉` counts, products of operands bounded by `R` at most `⌊2R²/ε⌋ + 1` values.
* `precision_finite` (FINITE PRECISION): the confusion and the three capacities as one conjunction.
* `rotation_alu` (THE BRIDGE): the sums (and only sums), the products (the flat commutator trivial), exact control
  (every `θ` with `θ/2π` irrational, one radian among them, runs every counter machine step for step and run for run,
  its counts flat holonomies) and finite precision, as one statement.
* Helpers: `norm_exp_sub_exp_le` (`|e^{is} − e^{it}| ≤ |s − t|`), `exp_fract` (a phasor sees its angle mod `2π`).

SCOPE (what is NOT shown): "only adds" means what is proven: a flat holonomy is a product of integer powers of the bond
phasors (`hol_eq_prod`), a real multiple is a circle map only when it is an integer, and no circle map multiplies two
angles; the classification of the continuous characters of `U(1)^K` (CharacterLattice's SCOPE) is not shown. The
curvature product is the leading (Lie-bracket) order only. The plaquette's holonomy is
`exp(a b e_z + ½ a b² e_x − ½ a² b e_y + O(4))` (PlaquetteCurvature, LMH_PLAQUETTE_MULTIPLIER): the order-3 BCH terms
are off-axis, no remainder is bounded (quantitative BCH is absent from Mathlib), and no group-level plaquette is
computed. A group-level plaquette repeats in `a` and in `b` with period `2π`, so `flat_no_product`'s lift argument (not
formalized for SO(3) here) excludes an exact product of all real operands there too: curvature multiplies small
operands (hence the bound `R` in `product_card_le`). Zanardi-Rasetti universality of non-abelian holonomy and Minsky's
reduction (two-counter machines simulate Turing machines; Mathlib has no counter machines) are cited, not proven. The
bridge is a conjunction: the sectors are juxtaposed, not composed by one dynamics; the counter simulation uses the flat
turns and the zero test only, its state and program a finite digital controller. Exact phases, a turn of infinite order
and an exact zero test are idealizations (RotationCounterMachine.noisy_test_errs: any test reading within `ε/2` errs);
precision is a bounded worst-case read error, not thermal noise (ChannelCapacity). Twists, turns and the test are given,
not derived from oscillator dynamics. The organism computes none of this as built: by default its strikes relax toward
a target over a variable lit time (a soft ceiling), its bells do not turn (bell_omega, phase_tick off) and its rows read
`|z|`; a bell pulled toward its target while it turns starts its clock at an offset set by the strike's strength and
duration, at steady amplitude `g B/|g + r − iω|` (DESIGN 11.162), so even exact phase sums need impulse strikes. The
phase organ (11.193 (c): strikes that add, a presentation-locked turn, complex rows; options, off by default) is not
modelled here; it adds no exact zero test or counter control, and its bells are scalar: no curvature sector.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.RotationALU

open Foundation.Meta
open Complex
open scoped Real Matrix

/-! ## Part A — sums: the flat sector -/

/-- A path over `K` bonds: a list of steps `(j, n)`, bond `j` crossed `n` times (`n < 0`: against its orientation). -/
abbrev BondPath (K : ℕ) := List (Fin K × ℤ)

/-- The path's phase `Σ n ψ_j` over its steps, for the bond twists `ψ`. -/
def phase {K : ℕ} (ψ : Fin K → ℝ) (p : BondPath K) : ℝ := (p.map fun s => (s.2 : ℝ) * ψ s.1).sum

/-- The path's flat holonomy, the unit phasor `e^{i Σ n ψ_j}`. -/
noncomputable def hol {K : ℕ} (ψ : Fin K → ℝ) (p : BondPath K) : Circle := Circle.exp (phase ψ p)

/-- Concatenating two paths adds their phases. -/
theorem phase_append {K : ℕ} (ψ : Fin K → ℝ) (p q : BondPath K) : phase ψ (p ++ q) = phase ψ p + phase ψ q := by
  simp [phase]

/-- Concatenating two paths multiplies their holonomies: `e^{i(x + y)} = e^{ix} e^{iy}`. -/
theorem hol_append {K : ℕ} (ψ : Fin K → ℝ) (p q : BondPath K) : hol ψ (p ++ q) = hol ψ p * hol ψ q := by
  rw [hol, phase_append, Circle.exp_add]; rfl

/-- A holonomy is the product of the bond phasors `e^{iψ_j}` raised to the integer crossings. -/
theorem hol_eq_prod {K : ℕ} (ψ : Fin K → ℝ) (p : BondPath K) :
    hol ψ p = (p.map fun s => Circle.exp (ψ s.1) ^ s.2).prod := by
  induction p with
  | nil => simp [hol, phase]
  | cons s p ih =>
    rw [List.map_cons, List.prod_cons, ← ih]
    simp only [hol, phase, List.map_cons, List.sum_cons, Circle.exp_add, Circle.exp_intCast_mul]

/-- **A FLAT HOLONOMY IS A FUNCTION OF THE BOND PHASES.** Twists with the same bond phasors give every path the same
holonomy: adding `2π` to any twist (any multiple of `2π` to each) changes none. -/
theorem hol_welldefined {K : ℕ} (ψ ψ' : Fin K → ℝ) (h : ∀ j, Circle.exp (ψ j) = Circle.exp (ψ' j))
    (p : BondPath K) : hol ψ p = hol ψ' p := by
  rw [hol_eq_prod, hol_eq_prod]; simp only [h]

/-- **ONLY INTEGER MULTIPLES ARE CIRCLE MAPS.** `ψ ↦ e^{irψ}` is a function of `e^{iψ}` exactly when `r` is an integer
(then it is `z ↦ zʳ`): the lifts `0` and `2π` of the phasor 1 must land on one value. -/
theorem scale_welldefined_iff (r : ℝ) :
    (∃ g : Circle → Circle, ∀ x : ℝ, g (Circle.exp x) = Circle.exp (r * x)) ↔ ∃ n : ℤ, r = n := by
  constructor
  · rintro ⟨g, hg⟩
    have h := (hg 0).symm.trans ((congrArg g (Circle.exp_zero.trans Circle.exp_two_pi.symm)).trans (hg (2 * π)))
    rw [mul_zero, Circle.exp_zero, eq_comm, Circle.exp_eq_one] at h
    obtain ⟨n, hn⟩ := h
    exact ⟨n, mul_right_cancel₀ (by positivity : (2 * π) ≠ 0) hn⟩
  · rintro ⟨n, rfl⟩
    exact ⟨fun z => z ^ n, fun x => (Circle.exp_intCast_mul x n).symm⟩

/-- **SUMS.** In the flat sector concatenation adds phases and multiplies holonomies; a holonomy is the product of the
bond phasors to integer powers, so a function of the bond phases (blind to `2π` in any twist); and an integer multiple
`ψ ↦ e^{inψ}` is a circle map. -/
theorem flat_adds {K : ℕ} (ψ : Fin K → ℝ) (p q : BondPath K) :
    phase ψ (p ++ q) = phase ψ p + phase ψ q ∧ hol ψ (p ++ q) = hol ψ p * hol ψ q ∧
      hol ψ p = (p.map fun s => Circle.exp (ψ s.1) ^ s.2).prod ∧
      (∀ ψ' : Fin K → ℝ, (∀ j, Circle.exp (ψ j) = Circle.exp (ψ' j)) → hol ψ p = hol ψ' p) ∧
      ∀ n : ℤ, ∃ g : Circle → Circle, ∀ x : ℝ, g (Circle.exp x) = Circle.exp (n * x) :=
  ⟨phase_append ψ p q, hol_append ψ p q, hol_eq_prod ψ p, fun ψ' h => hol_welldefined ψ ψ' h p,
    fun n => (scale_welldefined_iff n).2 ⟨n, rfl⟩⟩

/-- **THE FLAT SECTOR ONLY ADDS** (CharacterLattice.no_variable_angle_product). No map of two circle points returns
`e^{iab}` from `e^{ia}` and `e^{ib}` for all real `a, b`: at `b = 1/2` it would make `x ↦ e^{ix/2}` a circle map. -/
theorem flat_no_product :
    ¬ ∃ f : Circle → Circle → Circle, ∀ a b : ℝ, f (Circle.exp a) (Circle.exp b) = Circle.exp (a * b) := by
  rintro ⟨f, hf⟩
  obtain ⟨n, hn⟩ := (scale_welldefined_iff (1 / 2)).1 ⟨fun z => f z (Circle.exp (1 / 2)), fun x => by
    show f (Circle.exp x) (Circle.exp (1 / 2)) = Circle.exp (1 / 2 * x); rw [hf, mul_comm]⟩
  have h2 : ((2 * n : ℤ) : ℝ) = 1 := by push_cast; rw [← hn]; norm_num
  have h2' : (2 * n : ℤ) = 1 := by exact_mod_cast h2
  omega

/-- **THE FLAT COMMUTATOR IS TRIVIAL.** The commutator loop (bond `j`, bond `l`, back along `j`, back along `l`) has
holonomy 1 whatever the twists (a loop round distinct bonds keeps its flux `Σ ±ψ`; here each crossing is undone). -/
theorem flat_commutator {K : ℕ} (ψ : Fin K → ℝ) (j l : Fin K) : hol ψ [(j, 1), (l, 1), (j, -1), (l, -1)] = 1 := by
  have h0 : phase ψ [(j, 1), (l, 1), (j, -1), (l, -1)] = 0 := by
    simp only [phase, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil]; push_cast; ring
  rw [hol, h0, Circle.exp_zero]

/-! ## Part B — products: the curvature sector (PlaquetteCurvature's facts, restated) -/

/-- The so(3) generators `e_x, e_y, e_z` as `ℝ³` basis vectors (the bracket is the cross product). -/
def ex : Fin 3 → ℝ := ![1, 0, 0]
def ey : Fin 3 → ℝ := ![0, 1, 0]
def ez : Fin 3 → ℝ := ![0, 0, 1]

/-- `e_x × e_y = e_z` (the so(3) structure constant). -/
theorem cross_ex_ey : ex ⨯₃ ey = ez := by
  ext i; fin_cases i <;> simp [ex, ey, ez, cross_apply]

/-- `e_z ≠ 0`: the bracket is not degenerate. -/
theorem ez_ne_zero : ez ≠ 0 := fun h => by simpa [ez] using congrFun h 2

/-- `(a e_x) × (b e_y) = (a b) e_z`: the bracket of the scaled generators. -/
theorem bracket_scaled (a b : ℝ) : (a • ex) ⨯₃ (b • ey) = (a * b) • ez := by
  show (crossProduct (a • ex)) (b • ey) = (a * b) • ez
  simp only [map_smul, LinearMap.smul_apply, cross_ex_ey, smul_smul]
  rw [mul_comm]

/-- **PRODUCTS.** `(a e_x) × (b e_y) = (a b) e_z`, read on `e_z` as exactly `a b`; `(a, b) ↦ (a e_x) × (b e_y)` is
bilinear and not zero; while the flat commutator loop is trivial and no circle map multiplies two angles. -/
theorem curvature_multiplies :
    (∀ a b : ℝ, (a • ex) ⨯₃ (b • ey) = (a * b) • ez ∧ ((a • ex) ⨯₃ (b • ey)) 2 = a * b) ∧
      (∃ B : ℝ →ₗ[ℝ] ℝ →ₗ[ℝ] (Fin 3 → ℝ), (∀ a b, B a b = (a • ex) ⨯₃ (b • ey)) ∧ B ≠ 0) ∧
      (∀ {K : ℕ} (ψ : Fin K → ℝ) (j l : Fin K), hol ψ [(j, 1), (l, 1), (j, -1), (l, -1)] = 1) ∧
      ¬ ∃ f : Circle → Circle → Circle, ∀ a b : ℝ, f (Circle.exp a) (Circle.exp b) = Circle.exp (a * b) := by
  refine ⟨fun a b => ⟨bracket_scaled a b, by rw [bracket_scaled]; simp [ez]⟩, ⟨crossProduct.compl₁₂
    (LinearMap.toSpanSingleton ℝ _ ex) (LinearMap.toSpanSingleton ℝ _ ey), fun a b => rfl, fun h => ez_ne_zero ?_⟩,
    fun ψ j l => flat_commutator ψ j l, flat_no_product⟩
  simpa [cross_ex_ey] using LinearMap.congr_fun₂ h 1 1

/-! ## Part C — control: the counter machine and its rotation encoding (RotationCounterMachine's, restated) -/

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

/-- **AN IRRATIONAL TURN NEVER CLOSES.** If `θ/2π` is irrational, `(e^{iθ})ⁿ = 1` only for `n = 0`. -/
theorem rotation_not_root {θ : ℝ} (hθ : Irrational (θ / (2 * π))) (n : ℕ) (h : exp (θ * I) ^ n = 1) : n = 0 := by
  rw [← exp_nat_mul] at h
  obtain ⟨m, hm⟩ := Complex.exp_eq_one_iff.1 h
  by_contra hn
  have him : (n : ℝ) * θ = m * (2 * π) := by simpa using congrArg Complex.im hm
  apply hθ.ne_rational m n
  rw [Int.cast_natCast, div_eq_div_iff (by positivity) (Nat.cast_ne_zero.2 hn)]
  linear_combination him

/-- **ONE RADIAN QUALIFIES.** `1/2π` is irrational (`π` is), so `u = e^{i}` is no root of unity. -/
theorem irrational_one_radian : Irrational (1 / (2 * π)) := by
  rw [one_div]; simpa using (irrational_pi.natCast_mul (two_ne_zero : (2 : ℕ) ≠ 0)).inv

/-- **THE STEP LAW** (RotationCounterMachine.step_law). For `u ≠ 0` no root of unity, the rotation machine's step on an
encoded configuration is the encoding of the counter machine's step, for every program: INC is `u^{n+1} = uⁿ u`, DEC is
`u^{n−1} = uⁿ u⁻¹` for `n ≥ 1`, and the zero test is exact because `uⁿ = 1` iff `n = 0`. -/
theorem control_simulates {u : ℂ} (hu0 : u ≠ 0) (hu : ∀ n : ℕ, u ^ n = 1 → n = 0) (P : Q → Instr Q k)
    (s : Q × (Fin k → ℕ)) : rotStep u P (enc u s) = Option.map (enc u) (cntStep P s) := by
  obtain ⟨q, n⟩ := s
  have hupd : ∀ (c : Fin k) (m : ℕ),
      Function.update (fun c' => u ^ n c') c (u ^ m) = fun c' => u ^ Function.update n c m c' := fun c m => by
    funext c'; simp only [Function.update_apply]; split_ifs <;> rfl
  show rotExec u (P q) (fun c => u ^ n c) = Option.map (enc u) (cntExec (P q) n)
  cases P q with
  | inc c q' => simp only [rotExec, cntExec, turn, ← pow_succ, hupd]; rfl
  | jzdec c q₀ q₁ =>
    by_cases h0 : n c = 0
    · simp only [rotExec, cntExec, h0, pow_zero, if_true]; rfl
    · obtain ⟨m, hm⟩ : ∃ m, n c = m + 1 := ⟨n c - 1, by omega⟩
      simp only [rotExec, cntExec, turn, if_neg (fun h => h0 (hu _ h) : ¬ u ^ n c = 1), if_neg h0]
      rw [hm, pow_succ, mul_inv_cancel_right₀ hu0, Nat.add_sub_cancel, hupd]; rfl
  | halt => rfl

/-- **RUN FOR RUN.** The `t`-th configuration of the rotation machine from an encoded start is the encoding of the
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
    · exact control_simulates hu0 hu P b

/-- **A COUNT IS A FLAT HOLONOMY.** The phase `e^{iθn}` of count `n` is the holonomy of the path that crosses one bond
of twist `θ` `n` times: INC and DEC add or remove a crossing (`hol_append`); that the zero test is no turn is
RotationCounterMachine.selection_sector (not restated). -/
theorem count_holonomy (θ : ℝ) (n : ℕ) : exp (θ * I) ^ n = (hol (fun _ : Fin 1 => θ) [(0, (n : ℤ))] : ℂ) := by
  rw [← exp_nat_mul, hol, Circle.coe_exp]
  congr 1
  simp only [phase, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero]
  push_cast; ring

/-! ## Part D — finite precision -/

/-- `|e^{is} − e^{it}| ≤ |s − t|`. -/
theorem norm_exp_sub_exp_le (s t : ℝ) : ‖exp (s * I) - exp (t * I)‖ ≤ |s - t| := by
  have h : exp (s * I) - exp (t * I) = exp (t * I) * (exp (I * ((s - t : ℝ) : ℂ)) - 1) := by
    rw [mul_sub, ← exp_add, mul_one]; congr 2; push_cast; ring
  rw [h, norm_mul, norm_exp_ofReal_mul_I, one_mul]
  exact Real.norm_exp_I_mul_ofReal_sub_one_le.trans_eq (Real.norm_eq_abs _)

/-- A phasor sees its angle only modulo `2π`: `e^{ix} = e^{i 2π fract(x/2π)}`. -/
theorem exp_fract (x : ℝ) : exp (x * I) = exp ((2 * π * Int.fract (x / (2 * π)) : ℝ) * I) := by
  have hπ : (π : ℂ) ≠ 0 := Complex.ofReal_ne_zero.2 Real.pi_ne_zero
  have h : ((2 * π * Int.fract (x / (2 * π)) : ℝ) : ℂ) * I = x * I - ⌊x / (2 * π)⌋ * (2 * π * I) := by
    rw [Int.fract]; push_cast; field_simp
  rw [h, exp_sub, exp_int_mul_two_pi_mul_I, div_one]

/-- **A FINITE-PRECISION ZERO TEST CONFUSES A COUNT WITH ZERO** (Dirichlet; RotationCounterMachine's). For any `θ` and
`ε > 0` some count `1 ≤ n < 2π/ε + 1` turns the phase back to within `ε` of the zero mark (informative for `ε < 2`). -/
theorem zero_test_confuses (θ : ℝ) {ε : ℝ} (hε : 0 < ε) :
    ∃ n : ℕ, 0 < n ∧ (n : ℝ) < 2 * π / ε + 1 ∧ ‖exp (θ * I) ^ n - 1‖ ≤ ε := by
  have hM : 0 < ⌈2 * π / ε⌉₊ := Nat.ceil_pos.2 (by positivity)
  obtain ⟨j, n, hn0, hnM, hjn⟩ := Real.exists_int_int_abs_mul_sub_le (θ / (2 * π)) hM
  lift n to ℕ using hn0.le
  have hnM' : (n : ℝ) ≤ ⌈2 * π / ε⌉₊ := by exact_mod_cast hnM
  refine ⟨n, by exact_mod_cast hn0, hnM'.trans_lt (Nat.ceil_lt_add_one (by positivity)), ?_⟩
  have hn : exp (θ * I) ^ n = exp ((n * θ : ℝ) * I) := by rw [← exp_nat_mul]; congr 1; push_cast; ring
  have h1 : (1 : ℂ) = exp ((2 * π * j : ℝ) * I) := by
    rw [← exp_int_mul_two_pi_mul_I j]; congr 1; push_cast; ring
  rw [hn, h1]
  refine (norm_exp_sub_exp_le _ _).trans ?_
  have hjn' : |(n : ℝ) * (θ / (2 * π)) - j| ≤ 1 / (⌈2 * π / ε⌉₊ + 1) := by exact_mod_cast hjn
  have hc : 2 * π ≤ ⌈2 * π / ε⌉₊ * ε := by have := Nat.le_ceil (2 * π / ε); rwa [div_le_iff₀ hε] at this
  have h2π : (0 : ℝ) < 2 * π := by positivity
  calc |(n : ℝ) * θ - 2 * π * j| = 2 * π * |(n : ℝ) * (θ / (2 * π)) - j| := by
        rw [← abs_of_pos h2π, ← abs_mul, abs_of_pos h2π]; congr 1; field_simp
    _ ≤ 2 * π * (1 / (⌈2 * π / ε⌉₊ + 1)) := by gcongr
    _ ≤ ε := by rw [mul_one_div, div_le_iff₀ (by positivity)]; nlinarith

/-- **PIGEONHOLE ON `M` CELLS.** Reals in `[0, M δ)` pairwise at least `δ` apart number at most `M`. -/
theorem bucket_card_le {ι : Type*} (S : Finset ι) (y : ι → ℝ) {δ : ℝ} {M : ℕ} (hδ : 0 < δ)
    (hy : ∀ i ∈ S, 0 ≤ y i ∧ y i < M * δ) (hS : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → δ ≤ |y i - y j|) : S.card ≤ M := by
  by_contra hlt
  have hmaps : ∀ i ∈ S, (fun i => ⌊y i / δ⌋) i ∈ Finset.Ico (0 : ℤ) M := fun i hi => by
    rw [Finset.mem_Ico]
    exact ⟨Int.floor_nonneg.2 (div_nonneg (hy i hi).1 hδ.le),
      Int.floor_lt.2 (by push_cast; rw [div_lt_iff₀ hδ]; exact (hy i hi).2)⟩
  have hcard : (Finset.Ico (0 : ℤ) M).card < S.card := by simpa using hlt
  obtain ⟨i, hi, j, hj, hij, hf⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hcard hmaps
  have hd := Int.abs_sub_lt_one_of_floor_eq_floor hf
  rw [← sub_div, abs_div, abs_of_pos hδ, div_lt_one hδ] at hd
  linarith [hS i hi j hj hij]

/-- **PIGEONHOLE ON THE CIRCLE.** Unit phasors `e^{ix_i}` pairwise more than `ε` apart number at most `⌈2π/ε⌉` (cut the
circle into `⌈2π/ε⌉` arcs; two on one arc lie within `ε`). -/
theorem circle_card_le {ι : Type*} (S : Finset ι) (x : ι → ℝ) {ε : ℝ} (hε : 0 < ε)
    (hS : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → ε < ‖exp (x i * I) - exp (x j * I)‖) : S.card ≤ ⌈2 * π / ε⌉₊ := by
  have hMε : 2 * π ≤ ⌈2 * π / ε⌉₊ * ε := by have := Nat.le_ceil (2 * π / ε); rwa [div_le_iff₀ hε] at this
  refine bucket_card_le S (fun i => 2 * π * Int.fract (x i / (2 * π))) hε
    (fun i _ => ⟨mul_nonneg (by positivity) (Int.fract_nonneg _),
      (mul_lt_of_lt_one_right (by positivity) (Int.fract_lt_one _)).trans_le hMε⟩) fun i hi j hj hij => ?_
  have h := hS i hi j hj hij
  rw [exp_fract (x i), exp_fract (x j)] at h
  exact (h.trans_le (norm_exp_sub_exp_le _ _)).le

/-- **PIGEONHOLE ON A LINE.** Reals in `[−L, L]` pairwise more than `ε` apart number at most `⌊2L/ε⌋ + 1`. -/
theorem line_card_le {ι : Type*} (S : Finset ι) (x : ι → ℝ) {L ε : ℝ} (hε : 0 < ε) (hx : ∀ i ∈ S, |x i| ≤ L)
    (hS : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → ε < |x i - x j|) : S.card ≤ ⌊2 * L / ε⌋₊ + 1 := by
  have hM : 2 * L < ((⌊2 * L / ε⌋₊ + 1 : ℕ) : ℝ) * ε := by
    rw [← div_lt_iff₀ hε]; push_cast; exact Nat.lt_floor_add_one _
  refine bucket_card_le S (fun i => x i + L) hε (fun i hi => ?_) fun i hi j hj hij => ?_
  · obtain ⟨h1, h2⟩ := abs_le.1 (hx i hi)
    exact ⟨by linarith, by linarith⟩
  · show ε ≤ |x i + L - (x j + L)|
    rw [show x i + L - (x j + L) = x i - x j by ring]; exact (hS i hi j hj hij).le

/-- **FLAT SUMS HOLD FINITELY MANY VALUES.** Paths whose holonomies lie pairwise more than `ε` apart number at most
`⌈2π/ε⌉`, whatever the twists and however long the paths. -/
theorem flat_card_le {K : ℕ} (ψ : Fin K → ℝ) {ε : ℝ} (hε : 0 < ε) (S : Finset (BondPath K))
    (hS : ∀ p ∈ S, ∀ q ∈ S, p ≠ q → ε < ‖(hol ψ p : ℂ) - hol ψ q‖) : S.card ≤ ⌈2 * π / ε⌉₊ :=
  circle_card_le S (phase ψ) hε hS

/-- **A ROTATION COUNTER HOLDS FINITELY MANY COUNTS** (RotationCounterMachine.distinguishable_card_le). Counts whose
phases `e^{inθ}` lie pairwise more than `ε` apart number at most `⌈2π/ε⌉`. -/
theorem count_card_le (θ : ℝ) {ε : ℝ} (hε : 0 < ε) (S : Finset ℕ)
    (hS : ∀ a ∈ S, ∀ b ∈ S, a ≠ b → ε < ‖exp (θ * I) ^ a - exp (θ * I) ^ b‖) : S.card ≤ ⌈2 * π / ε⌉₊ :=
  circle_card_le S (fun n => phase (fun _ : Fin 1 => θ) [(0, (n : ℤ))]) hε fun a ha b hb hab => by
    have h := hS a ha b hb hab; rw [count_holonomy, count_holonomy] at h; exact h

/-- **BOUNDED PRODUCTS HOLD FINITELY MANY VALUES.** Brackets `(a e_x) × (b e_y)` of operands bounded by `R`, read on
`e_z` and pairwise more than `ε` apart, number at most `⌊2R²/ε⌋ + 1`. -/
theorem product_card_le {ι : Type*} (S : Finset ι) (a b : ι → ℝ) {R ε : ℝ} (hε : 0 < ε)
    (hR : ∀ i ∈ S, |a i| ≤ R ∧ |b i| ≤ R)
    (hS : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → ε < |((a i • ex) ⨯₃ (b i • ey)) 2 - ((a j • ex) ⨯₃ (b j • ey)) 2|) :
    S.card ≤ ⌊2 * R ^ 2 / ε⌋₊ + 1 := by
  have hz : ∀ i, ((a i • ex) ⨯₃ (b i • ey)) 2 = a i * b i := fun i => (curvature_multiplies.1 (a i) (b i)).2
  refine line_card_le S (fun i => a i * b i) hε (fun i hi => ?_) fun i hi j hj hij => by
    simpa only [hz] using hS i hi j hj hij
  rw [abs_mul, sq]
  exact mul_le_mul (hR i hi).1 (hR i hi).2 (abs_nonneg _) ((abs_nonneg _).trans (hR i hi).1)

/-- **FINITE PRECISION.** At any `ε > 0`: some count `1 ≤ n < 2π/ε + 1` turns `e^{iθ}`'s phase back to within `ε` of
the zero mark; flat holonomies, counts and products of operands bounded by `R` hold at most `⌈2π/ε⌉`, `⌈2π/ε⌉` and
`⌊2R²/ε⌋ + 1` distinguishable values. -/
theorem precision_finite (θ : ℝ) {ε : ℝ} (hε : 0 < ε) :
    (∃ n : ℕ, 0 < n ∧ (n : ℝ) < 2 * π / ε + 1 ∧ ‖exp (θ * I) ^ n - 1‖ ≤ ε) ∧
      (∀ {K : ℕ} (ψ : Fin K → ℝ) (S : Finset (BondPath K)),
        (∀ p ∈ S, ∀ q ∈ S, p ≠ q → ε < ‖(hol ψ p : ℂ) - hol ψ q‖) → S.card ≤ ⌈2 * π / ε⌉₊) ∧
      (∀ S : Finset ℕ, (∀ a ∈ S, ∀ b ∈ S, a ≠ b → ε < ‖exp (θ * I) ^ a - exp (θ * I) ^ b‖) →
        S.card ≤ ⌈2 * π / ε⌉₊) ∧
      (∀ {ι : Type*} (S : Finset ι) (a b : ι → ℝ) (R : ℝ), (∀ i ∈ S, |a i| ≤ R ∧ |b i| ≤ R) →
        (∀ i ∈ S, ∀ j ∈ S, i ≠ j → ε < |((a i • ex) ⨯₃ (b i • ey)) 2 - ((a j • ex) ⨯₃ (b j • ey)) 2|) →
        S.card ≤ ⌊2 * R ^ 2 / ε⌋₊ + 1) :=
  ⟨zero_test_confuses θ hε, fun ψ S hS => flat_card_le ψ hε S hS, count_card_le θ hε,
    fun S a b _ hR hS => product_card_le S a b hε hR hS⟩

/-! ## The bridge -/

/-- **THE ROTATION ALU.** SUMS: flat holonomy multiplies along concatenation, is a product of integer powers of the bond
phasors (a function of the bond phases), and only adds (a multiple is a circle map exactly when it is an integer; no
circle map multiplies two angles). PRODUCTS: `(a e_x) × (b e_y) = (a b) e_z`, bilinear and not zero, where the flat
commutator loop is trivial. CONTROL: for every `θ` with `θ/2π` irrational (one radian is one) the rotation machine with
its exact zero test runs every counter machine step for step and run for run, and a count's phase is a flat holonomy.
FINITE PRECISION: `precision_finite` at every `ε > 0`. -/
theorem rotation_alu :
    -- SUMS (flat_adds, scale_welldefined_iff, flat_no_product)
    (∀ {K : ℕ} (ψ : Fin K → ℝ) (p q : BondPath K), hol ψ (p ++ q) = hol ψ p * hol ψ q ∧
      hol ψ p = (p.map fun s => Circle.exp (ψ s.1) ^ s.2).prod ∧
      ∀ ψ' : Fin K → ℝ, (∀ j, Circle.exp (ψ j) = Circle.exp (ψ' j)) → hol ψ p = hol ψ' p) ∧
    (∀ r : ℝ, (∃ g : Circle → Circle, ∀ x : ℝ, g (Circle.exp x) = Circle.exp (r * x)) ↔ ∃ n : ℤ, r = n) ∧
    (¬ ∃ f : Circle → Circle → Circle, ∀ a b : ℝ, f (Circle.exp a) (Circle.exp b) = Circle.exp (a * b)) ∧
    -- PRODUCTS (curvature_multiplies)
    (∀ a b : ℝ, (a • ex) ⨯₃ (b • ey) = (a * b) • ez) ∧
    (∃ B : ℝ →ₗ[ℝ] ℝ →ₗ[ℝ] (Fin 3 → ℝ), (∀ a b, B a b = (a • ex) ⨯₃ (b • ey)) ∧ B ≠ 0) ∧
    (∀ {K : ℕ} (ψ : Fin K → ℝ) (j l : Fin K), hol ψ [(j, 1), (l, 1), (j, -1), (l, -1)] = 1) ∧
    -- CONTROL (control_simulates, runs_law, count_holonomy; one radian qualifies)
    Irrational (1 / (2 * π)) ∧
    (∀ {Q : Type*} {k : ℕ} {θ : ℝ}, Irrational (θ / (2 * π)) → ∀ (P : Q → Instr Q k) (s : Q × (Fin k → ℕ)),
      rotStep (exp (θ * I)) P (enc (exp (θ * I)) s) = Option.map (enc (exp (θ * I))) (cntStep P s) ∧
      ∀ t, runs (rotStep (exp (θ * I)) P) (enc (exp (θ * I)) s) t
        = Option.map (enc (exp (θ * I))) (runs (cntStep P) s t)) ∧
    (∀ (θ : ℝ) (n : ℕ), exp (θ * I) ^ n = (hol (fun _ : Fin 1 => θ) [(0, (n : ℤ))] : ℂ)) ∧
    -- FINITE PRECISION (precision_finite)
    (∀ (θ : ℝ) {ε : ℝ}, 0 < ε →
      (∃ n : ℕ, 0 < n ∧ (n : ℝ) < 2 * π / ε + 1 ∧ ‖exp (θ * I) ^ n - 1‖ ≤ ε) ∧
      (∀ {K : ℕ} (ψ : Fin K → ℝ) (S : Finset (BondPath K)),
        (∀ p ∈ S, ∀ q ∈ S, p ≠ q → ε < ‖(hol ψ p : ℂ) - hol ψ q‖) → S.card ≤ ⌈2 * π / ε⌉₊) ∧
      (∀ S : Finset ℕ, (∀ a ∈ S, ∀ b ∈ S, a ≠ b → ε < ‖exp (θ * I) ^ a - exp (θ * I) ^ b‖) →
        S.card ≤ ⌈2 * π / ε⌉₊) ∧
      (∀ {ι : Type*} (S : Finset ι) (a b : ι → ℝ) (R : ℝ), (∀ i ∈ S, |a i| ≤ R ∧ |b i| ≤ R) →
        (∀ i ∈ S, ∀ j ∈ S, i ≠ j → ε < |((a i • ex) ⨯₃ (b i • ey)) 2 - ((a j • ex) ⨯₃ (b j • ey)) 2|) →
        S.card ≤ ⌊2 * R ^ 2 / ε⌋₊ + 1)) := by
  refine ⟨fun ψ p q => ⟨hol_append ψ p q, hol_eq_prod ψ p, fun ψ' h => hol_welldefined ψ ψ' h p⟩,
    scale_welldefined_iff, flat_no_product, bracket_scaled, curvature_multiplies.2.1, flat_commutator,
    irrational_one_radian, ?_, count_holonomy, fun θ ε hε => precision_finite θ hε⟩
  intro Q k θ hθ P s
  have hu0 : exp (θ * I) ≠ 0 := exp_ne_zero _
  exact ⟨control_simulates hu0 (rotation_not_root hθ) P s, runs_law hu0 (rotation_not_root hθ) P s⟩

/-! ## Bounded theorem-graph surface -/

def node_flat_no_product : NodeMeta :=
  { decl := ``flat_no_product, rung := 0, kind := .proven, root := .mathematics,
    title := "THE FLAT SECTOR ONLY ADDS: no map of two circle points returns e^{iab} from e^{ia}, e^{ib} for all real a, b (it would depend on the lift), while flat holonomy multiplies phasors along concatenated paths as a product of integer powers of the bond phasors (flat_adds) and psi -> e^{i r psi} is a circle map exactly for integer r (scale_welldefined_iff)",
    paper := "RotationALU.lean; CharacterLattice, PlaquetteCurvature; DESIGN 11.193",
    imports := ["a flat U(1) sector: real bond twists, the holonomy the unit phasor of the summed crossings (model)",
      "exact phases (idealization)"] }

def node_curvature_multiplies : NodeMeta :=
  { decl := ``curvature_multiplies, rung := 0, kind := .proven, root := .mathematics,
    title := "CURVATURE MULTIPLIES: in so(3) = R^3 with the cross product, (a e_x) x (b e_y) = (a b) e_z, read on e_z as exactly a b; (a, b) -> (a e_x) x (b e_y) is a nonzero bilinear map, where the flat commutator loop is trivial and no circle map multiplies two angles",
    paper := "RotationALU.lean; PlaquetteCurvature, CharacterLattice; DESIGN 11.193",
    imports := ["the plaquette's leading (Lie-bracket) order only: BCH order-3 terms off-axis, no remainder bound (LMH_PLAQUETTE_MULTIPLIER; quantitative BCH absent from Mathlib)",
      "non-abelian so(3) bonds (model; the organism's bells are scalar complex amplitudes, no curvature sector)"] }

def node_precision_finite : NodeMeta :=
  { decl := ``precision_finite, rung := 0, kind := .proven, root := .mathematics,
    title := "FINITE PRECISION: at precision eps some count 1 <= n < 2 pi/eps + 1 turns the phase of e^{i theta} back to within eps of the zero mark; flat holonomies and rotation counts hold at most ceil(2 pi/eps) distinguishable values, products of operands bounded by R at most floor(2 R^2/eps) + 1",
    paper := "RotationALU.lean; RotationCounterMachine, PlaquetteCurvature; DESIGN 11.193",
    imports := ["a bounded worst-case read error eps (thermal phase noise, ChannelCapacity's von Mises channel, not modelled)",
      "products read on the e_z coordinate with operands bounded by R (model; the leading order needs small operands)"] }

def node_rotation_alu : NodeMeta :=
  { decl := ``rotation_alu, rung := 0, kind := .proven, root := .mathematics,
    title := "THE ROTATION ALU: sums by flat holonomy (only sums: integer powers of the bond phasors, no circle map multiplies), products by curvature (leading order: bilinear, not zero, where the flat commutator is trivial), exact control by a zero test simulating every counter machine step for step and run for run on counters that are flat holonomies (one radian is a valid turn), and finitely many distinguishable values in each sector at every finite precision (products: of operands bounded by R)",
    paper := "RotationALU.lean; CharacterLattice, PlaquetteCurvature, RotationCounterMachine; DESIGN 11.193",
    imports := ["exact phases, a turn of infinite order and an exact zero test z = 1 (the infinite-precision idealization)",
      "Minsky's two-counter reduction for Turing completeness (cited, not proven)",
      "Zanardi-Rasetti universality of non-abelian holonomy (cited, not proven)",
      "the three sectors juxtaposed in one conjunction, not composed by one dynamics (model)"] }

end Foundation.Rung0.RotationALU
