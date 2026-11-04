/-
Rung 0 (a substrate design, stated over its own representation) — BINDING BY PHASE ADDITION: EXACT UNBINDING; BINDING
IS AN ISOMETRY, SO BINDING NOISE IS SUPERPOSITION NOISE; A FOURIER-CODED PAIR'S VALUE READS EXACTLY 1 UNLESS ANOTHER
PAIR'S LABEL SUM COLLIDES, AND A CLEAN TABLE HOLDS AT MOST N KEY-WORD CELLS; A RINGING BANK BINDS EVERY ITEM TO ITS AGE;
AND PHASE BINDING COMPOSES SUM RULES ONLY (THE ABELIAN BOUNDARY).

DESIGN 11.192: can one large shared bank of bells be a general store? (11.93-11.94: a shared bank mixing every item into
the same capped units lost the record past 16-32 items; a row of 6 bells per slot held 256 and more.) Here items are
BOUND to keys by phase addition instead of mixed in, and read back by UNBINDING.

THE MODEL (PhasorSuperposition's overlap, restated). A code is `c : Fin N → ℂ` with `‖c n‖ = 1`;
`ov c d = (1/N) Σₙ conj (c n) d n`; `bind a b = fun n => a n * b n` (each bell adds the two phases); unbinding `x` by `a`
is `bind x (conj a)`. The Fourier code of `x : Fin N` (addition mod N) is `f x n = exp (2πi x n / N)`. A ringing bank
turns every bell `n` by its clock phasor `p n` each presentation, then adds the presentation's item (PhaseClock's
rotation, without decay); the Fourier clock is `p n = exp (i ω_n)`, `ω_n = 2πn/N`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `bind_code`, `bind_comm`, `bind_assoc`, `unbind_exact`, `ov_bind_adjoint`, `bind_isometry`: binds of codes are codes;
  binding commutes and associates; `bind (bind a b) (conj a) = b`; for any `a`, `ov (bind a x) y = ov x (bind y
  (conj a))`, so binding by a code keeps every overlap.
* `unbind_superposition` (BINDING NOISE IS SUPERPOSITION NOISE): unbinding `Σⱼ bind aⱼ bⱼ` by `aᵢ` and reading `bᵢ` gives
  `1 + Σ_{j≠i} ov bᵢ (bind (bind (conj aᵢ) aⱼ) bⱼ)`, each term the overlap `ov (aᵢbᵢ) (aⱼbⱼ)` of two bound pairs.
* `four_add`, `ov_four`, `fourier_read`, `fourier_pairs_exact`: `f (x + y) = bind (f x) (f y)`; Fourier codes are
  orthonormal; unbinding Fourier pairs `(f αⱼ, f βⱼ)` by a key `f k`, a candidate `f b` reads the number of pairs with
  `αⱼ + βⱼ = k + b` (mod N) (each pair fills the cell of its label sum), so `bᵢ` under `αᵢ` reads 1 plus the number of
  other pairs whose sum is pair i's: exact, but a wrong word reads its own cell, which other pairs may fill, so telling
  `bᵢ` from the other words needs `fourier_clean`.
* `fourier_clean`, `clean_capacity`, `radix_clean`, `radix_card` (A FOURIER-BOUND BANK IS A TABLE OF AT MOST N CELLS):
  if no other pair's sum is the key plus a vocabulary word, each word reads 1 or 0 as it is or is not the stored value;
  keys and a vocabulary reading every assignment of words cleanly have (keys)(words) ≤ N; the mixed-radix code (keys
  t < T, words T m, N = T M) reads every assignment cleanly with exactly T M = N cells, so the bound is tight.
* `ringing_binds_age`, `turn_older`, `turn_younger`, `ringing_rewind`, `ringing_unbind` (A RINGING BANK BINDS EVERY
  ITEM TO ITS AGE): after T presentations the bank is `Σ_τ bind (p^τ) (item struck τ ago)`; for a unit clock,
  unbinding by `conj (p^D)` turns an age `τ ≥ D` to `p^(τ - D)` and an age `τ < D` back by `conj (p^(D - τ))`, so it
  gives exactly the bank as it stood D presentations ago (the item struck D back unbound) plus the D younger items.
* `turn_fclock`, `fclock_binds`, `fclock_wraps`, `fourier_ringing_exact`, `ringing_radix_clean`, `ringing_capacity`: on
  the Fourier clock `p^τ = f τ`, so `f a` struck τ ago reads `f (a + τ)`; the clock wraps at N presentations; the item
  struck D back reads 1 plus the number of other ages with its (age + item) label mod N; with N = T M and words
  `f (T m)` a bank struck T times from rest reads all T items back cleanly; and if every T-item sequence over a
  vocabulary V reads back cleanly then T |V| ≤ N (A PHASOR SEQUENCE MEMORY OF AT MOST N/|V| ITEMS).
* `bound_read_sum_only`, `sum_rule_generalizes`, `sum_rule_from_N_pairs`, `no_bound_product` (SUM RULES ONLY): every
  read of `bind (f x) (f y)` is a function of `x + y` (pairs of one sum bind to the same code), so a read right on the
  training pairs is right on every held-out pair whose sum was seen (N pairs `(s, 0)` teach all N²); none returns
  `x y` mod N (N ≥ 2). The canon's G2, `(f1 + f2) mod 4` in world1.py, is such a rule and its split trains every sum,
  but its cue lays the two factors side by side, unbound. `no_phase_product` (THE ABELIAN BOUNDARY; CharacterLattice's
  proof): no function of two unit phasors `e^{ix}`, `e^{iy}` returns `e^{ixy}` for all real x, y.
* Helpers: `mul_conj_code`, `conj_mul_code`, `ov_self`, `ov_sum_right`, `rebind`, `bind_sum_left`, `bind_sum_right`
  (unit phasors, the self-read, linearity); `four_eq_pow`, `zeta_prim`, `zeta_pow_congr`, `four_code`, `conj_four`,
  `sum_four` (Fourier codes as powers of the primitive root; the character sum); `radix_direct_sum` (mixed-radix labels
  are distinct mod N); `turn_code`, `fclock_eq_pow`.

SCOPE (what is NOT shown): linear phasors with no noise, no cap and no decay (the as-built bells decay at log-spaced
rates, so their turns are not codes; PhaseClock's blur law limits a clock at heat T). Codes, clock, labels and
vocabularies are the model; exactness is for Fourier codes. For random codes `unbind_superposition` hands the bound
family (codes, by `bind_code`) to PhasorSuperposition's 1/N crosstalk and complex Welch ceiling (`welch_max`), neither
restated here; no random-code statement and no bound on noisy or best-match reads is proven here (the capacity laws
are for clean reads of every assignment). Unbinding multiplies by a conjugate (a phase detector: mixing two
oscillators), which an amplitude read does not do; the as-built bells are read by amplitude (organism.py) and their
rotation (bell_omega) is off by default, so none of this holds of the organism as built. The sequence laws are for a
bank struck T times from rest: with no decay nothing fades, so a longer history refills the same N cells (the clock
wraps), and a sliding window would need a clear or a decay, not modelled; the limit is a capacity, not
PowerLawMemoryHorizon's horizons of decaying weights. Products of two variable operands lie outside phase binding
(`no_bound_product`, `no_phase_product`); whether a non-abelian bond (MatrixBond) or a branching program on rotation
counters (RotationCounterMachine.lean) computes them is not shown here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PhaseBinding

open Foundation.Meta
open Complex Finset ComplexConjugate
open scoped Real Fin.NatCast

variable {N : ℕ}

/-! ## The model (PhasorSuperposition's overlap, restated) -/

/-- A code over `N` bells: one unit phasor per bell. -/
def IsCode (c : Fin N → ℂ) : Prop := ∀ n, ‖c n‖ = 1

/-- PhasorSuperposition's overlap: `ov c d = (1/N) Σₙ conj (c n) · d n`. -/
noncomputable def ov (c d : Fin N → ℂ) : ℂ := 1 / (N : ℂ) * ∑ n, conj (c n) * d n

/-- Binding: bell by bell the phasors multiply, so the phases add. -/
noncomputable def bind (a b : Fin N → ℂ) : Fin N → ℂ := fun n => a n * b n

/-- The conjugate code, every phase reversed: unbinding by `a` is binding by `cc a`. -/
noncomputable def cc (a : Fin N → ℂ) : Fin N → ℂ := fun n => conj (a n)

/-- A unit phasor times its conjugate is 1. -/
theorem mul_conj_code {z : ℂ} (hz : ‖z‖ = 1) : z * conj z = 1 := by
  rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, hz]; norm_num

/-- A unit phasor's conjugate times the phasor is 1. -/
theorem conj_mul_code {z : ℂ} (hz : ‖z‖ = 1) : conj z * z = 1 := by rw [mul_comm, mul_conj_code hz]

/-- A code reads 1 against itself. -/
theorem ov_self [NeZero N] {c : Fin N → ℂ} (hc : IsCode c) : ov c c = 1 := by
  have hN : (N : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  simp only [ov, conj_mul_code (hc _), Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
  field_simp

/-- The overlap is additive in its second argument. -/
theorem ov_sum_right {ι : Type*} (S : Finset ι) (x : Fin N → ℂ) (y : ι → Fin N → ℂ) :
    ov x (∑ j ∈ S, y j) = ∑ j ∈ S, ov x (y j) := by
  simp only [ov, Finset.sum_apply, Finset.mul_sum]
  exact Finset.sum_comm

/-! ## Binding -/

/-- The bind of two codes is a code. -/
theorem bind_code {a b : Fin N → ℂ} (ha : IsCode a) (hb : IsCode b) : IsCode (bind a b) := fun n => by
  simp only [bind, norm_mul, ha n, hb n, mul_one]

/-- Binding commutes. -/
theorem bind_comm (a b : Fin N → ℂ) : bind a b = bind b a := funext fun n => mul_comm (a n) (b n)

/-- Binding associates. -/
theorem bind_assoc (a b c : Fin N → ℂ) : bind (bind a b) c = bind a (bind b c) :=
  funext fun n => mul_assoc (a n) (b n) (c n)

/-- **EXACT UNBINDING.** Unbinding a bound pair by its key's conjugate returns the value:
`bind (bind a b) (conj a) = b`. -/
theorem unbind_exact {a : Fin N → ℂ} (ha : IsCode a) (b : Fin N → ℂ) : bind (bind a b) (cc a) = b := by
  funext n; simp only [bind, cc]; rw [mul_right_comm, mul_conj_code (ha n), one_mul]

/-- Unbinding a bound pair by `c` binds `conj c` to the key, then the value. -/
theorem rebind (a x c : Fin N → ℂ) : bind (bind a x) (cc c) = bind (bind (cc c) a) x := by
  funext n; simp only [bind]; ring

/-- Binding distributes over a superposition (on the left). -/
theorem bind_sum_left {ι : Type*} (S : Finset ι) (y : ι → Fin N → ℂ) (c : Fin N → ℂ) :
    bind (∑ j ∈ S, y j) c = ∑ j ∈ S, bind (y j) c := by
  funext n; simp only [bind, Finset.sum_apply, Finset.sum_mul]

/-- Binding distributes over a superposition (on the right). -/
theorem bind_sum_right {ι : Type*} (S : Finset ι) (c : Fin N → ℂ) (y : ι → Fin N → ℂ) :
    bind c (∑ j ∈ S, y j) = ∑ j ∈ S, bind c (y j) := by
  funext n; simp only [bind, Finset.sum_apply, Finset.mul_sum]

/-- **BINDING IS ADJOINT TO UNBINDING.** For any `a`, `ov (bind a x) y = ov x (bind y (conj a))`. -/
theorem ov_bind_adjoint (a x y : Fin N → ℂ) : ov (bind a x) y = ov x (bind y (cc a)) := by
  simp only [ov, bind, cc, map_mul]; congr 1; exact Finset.sum_congr rfl fun n _ => by ring

/-- **BINDING IS AN ISOMETRY.** Binding by a fixed code keeps every overlap. -/
theorem bind_isometry {a : Fin N → ℂ} (ha : IsCode a) (x y : Fin N → ℂ) : ov (bind a x) (bind a y) = ov x y := by
  rw [ov_bind_adjoint, unbind_exact ha]

/-- **BINDING NOISE IS SUPERPOSITION NOISE.** Unbinding the bank `Σⱼ bind aⱼ bⱼ` by the key `aᵢ` and reading `bᵢ`
gives 1 plus, for every other pair, `ov bᵢ (bind (bind (conj aᵢ) aⱼ) bⱼ)`; that term is `ov (bind aᵢ bᵢ) (bind aⱼ bⱼ)`,
the overlap of two bound pairs. Only the pair read (`aᵢ`, `bᵢ`) need be codes. -/
theorem unbind_superposition [NeZero N] {ι : Type*} [DecidableEq ι] (S : Finset ι) (a b : ι → Fin N → ℂ) {i : ι}
    (hi : i ∈ S) (ha : IsCode (a i)) (hb : IsCode (b i)) :
    ov (b i) (bind (∑ j ∈ S, bind (a j) (b j)) (cc (a i)))
        = 1 + ∑ j ∈ S.erase i, ov (b i) (bind (bind (cc (a i)) (a j)) (b j)) ∧
      ov (b i) (bind (∑ j ∈ S, bind (a j) (b j)) (cc (a i)))
        = 1 + ∑ j ∈ S.erase i, ov (bind (a i) (b i)) (bind (a j) (b j)) := by
  have h2 : ov (b i) (bind (∑ j ∈ S, bind (a j) (b j)) (cc (a i)))
      = 1 + ∑ j ∈ S.erase i, ov (bind (a i) (b i)) (bind (a j) (b j)) := by
    rw [← ov_bind_adjoint, ov_sum_right, ← Finset.add_sum_erase _ _ hi]
    simp only [ov_self (bind_code ha hb)]
  refine ⟨h2.trans ?_, h2⟩
  congr 1
  exact Finset.sum_congr rfl fun j _ => by rw [ov_bind_adjoint]; congr 1; funext n; simp only [bind, cc]; ring

/-! ## Fourier codes: binding adds labels -/

/-- The Fourier code of a label `x : Fin N`: bell `n` at phase `2π x n / N`. -/
noncomputable def four (x : Fin N) : Fin N → ℂ := fun n => exp (2 * π * I * (((x : ℕ) * (n : ℕ) : ℕ) : ℂ) / N)

/-- The primitive root `ζ = exp (2πi / N)`. -/
noncomputable def zeta (N : ℕ) : ℂ := exp (2 * π * I / N)

/-- The Fourier code in powers of `ζ`: `f x n = ζ^(x n)`. -/
theorem four_eq_pow (x n : Fin N) : four x n = zeta N ^ ((x : ℕ) * (n : ℕ)) := by
  simp only [four, zeta]; rw [← Complex.exp_nat_mul]; congr 1; ring

/-- `ζ` is a primitive N-th root of unity. -/
theorem zeta_prim [NeZero N] : IsPrimitiveRoot (zeta N) N := Complex.isPrimitiveRoot_exp N (NeZero.ne N)

/-- Powers of `ζ` depend on the exponent mod N only. -/
theorem zeta_pow_congr [NeZero N] {a b : ℕ} (h : a % N = b % N) : zeta N ^ a = zeta N ^ b := by
  have hm : ∀ m : ℕ, zeta N ^ m = zeta N ^ (m % N) := fun m => by
    conv_lhs => rw [← Nat.div_add_mod m N, pow_add, pow_mul, zeta_prim.pow_eq_one, one_pow, one_mul]
  rw [hm a, h, ← hm b]

/-- **BINDING ADDS LABELS.** `f (x + y) = bind (f x) (f y)`, addition mod N. -/
theorem four_add [NeZero N] (x y : Fin N) : four (x + y) = bind (four x) (four y) := by
  funext n; simp only [bind, four_eq_pow, ← pow_add, Fin.val_add]
  exact zeta_pow_congr (by rw [Nat.mod_mul_mod, Nat.add_mul])

/-- Fourier codes are codes. -/
theorem four_code [NeZero N] (x : Fin N) : IsCode (four x) := fun n => by
  rw [four_eq_pow, norm_pow, zeta_prim.norm'_eq_one (NeZero.ne N), one_pow]

/-- Conjugating a Fourier code negates its label. -/
theorem conj_four [NeZero N] (x n : Fin N) : conj (four x n) = four (-x) n := by
  have h := congrFun (four_add x (-x)) n
  rw [add_neg_cancel, four_eq_pow] at h
  calc conj (four x n) = conj (four x n) * (four x n * four (-x) n) := by
        rw [show four x n * four (-x) n = 1 by simpa [bind] using h.symm, mul_one]
    _ = four (-x) n := by rw [← mul_assoc, conj_mul_code (four_code x n), one_mul]

/-- The character sum: `Σₙ f k n` is `N` if `k = 0` and `0` otherwise. -/
theorem sum_four [NeZero N] (k : Fin N) : ∑ n, four k n = if k = 0 then (N : ℂ) else 0 := by
  have h := Fin.sum_univ_eq_sum_range (fun m => (zeta N ^ (k : ℕ)) ^ m) N
  simp only [four_eq_pow, pow_mul]
  rw [h]
  split_ifs with hk
  · subst hk; simp
  · have hne : zeta N ^ (k : ℕ) ≠ 1 := zeta_prim.pow_ne_one_of_pos_of_lt (Fin.val_ne_zero_iff.mpr hk) k.isLt
    rw [geom_sum_eq hne, ← pow_mul, mul_comm (k : ℕ) N, pow_mul, zeta_prim.pow_eq_one, one_pow, sub_self, zero_div]

/-- **FOURIER CODES ARE ORTHONORMAL.** `ov (f x) (f y)` is 1 if `x = y` and 0 otherwise. -/
theorem ov_four [NeZero N] (x y : Fin N) : ov (four x) (four y) = if x = y then 1 else 0 := by
  have h : ∀ n, conj (four x n) * four y n = four (-x + y) n := fun n => by
    simp only [conj_four, four_add, bind]
  have hN : (N : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  simp only [ov, h, sum_four, neg_add_eq_zero]
  split_ifs <;> simp [hN]

/-- **THE READ COUNTS LABEL SUMS.** Unbinding a bank of Fourier pairs `(f αⱼ, f βⱼ)` by any key `f k`, the read of a
candidate `f b` is the number of pairs whose label sum `αⱼ + βⱼ` is `k + b` (mod N). -/
theorem fourier_read [NeZero N] {ι : Type*} (S : Finset ι) (α β : ι → Fin N) (k b : Fin N) :
    ov (four b) (bind (∑ j ∈ S, bind (four (α j)) (four (β j))) (cc (four k)))
      = (#{j ∈ S | α j + β j = k + b} : ℂ) := by
  rw [← ov_bind_adjoint, ← four_add, ov_sum_right]
  simp only [← four_add, ov_four, eq_comm (a := k + b), Finset.sum_boole]

/-- **FOURIER-CODED PAIRS READ EXACTLY UNLESS THEIR LABEL SUMS COLLIDE.** The true value `bᵢ` under the key `αᵢ` reads
1 plus the number of other pairs whose label sum equals pair i's: exactly 1 iff no other sum collides. This is the true
value's read only: a wrong word `f b` reads the pairs with sum `αᵢ + b` (`fourier_read`) and can read 1 as well, so
telling `bᵢ` from the other words needs `fourier_clean`'s condition. -/
theorem fourier_pairs_exact [NeZero N] {ι : Type*} [DecidableEq ι] (S : Finset ι) (α β : ι → Fin N) {i : ι}
    (hi : i ∈ S) :
    ov (four (β i)) (bind (∑ j ∈ S, bind (four (α j)) (four (β j))) (cc (four (α i))))
      = 1 + (#{j ∈ S.erase i | α j + β j = α i + β i} : ℂ) := by
  have hmem : i ∈ S.filter (fun j => α j + β j = α i + β i) := Finset.mem_filter.mpr ⟨hi, rfl⟩
  rw [fourier_read, Finset.filter_erase, ← Finset.card_erase_add_one hmem]
  push_cast; ring

/-- **A CLEAN READ.** If no stored pair's label sum is the key `αᵢ` plus a word of the vocabulary `V` other than through
pair i itself, every word `b ∈ V` reads 1 if it is the stored value `βᵢ` and 0 otherwise. -/
theorem fourier_clean [NeZero N] {ι : Type*} (S : Finset ι) (α β : ι → Fin N) (V : Finset (Fin N)) {i : ι}
    (hi : i ∈ S) (hds : ∀ j ∈ S, ∀ b ∈ V, α j + β j = α i + b → j = i ∧ b = β i) {b : Fin N} (hb : b ∈ V) :
    ov (four b) (bind (∑ j ∈ S, bind (four (α j)) (four (β j))) (cc (four (α i)))) = if b = β i then 1 else 0 := by
  rw [fourier_read]
  split_ifs with hbi
  · have hs : S.filter (fun j => α j + β j = α i + b) = {i} := by
      ext j
      simp only [Finset.mem_filter, Finset.mem_singleton]
      exact ⟨fun h => (hds j h.1 b hb h.2).1, fun h => by subst h; exact ⟨hi, by rw [hbi]⟩⟩
    rw [hs, Finset.card_singleton, Nat.cast_one]
  · rw [Finset.filter_eq_empty_iff.mpr fun j hj h => hbi (hds j hj b hb h).2, Finset.card_empty, Nat.cast_zero]

/-- **A FOURIER-BOUND BANK IS A TABLE OF AT MOST N CELLS.** If Fourier keys `α` on `S` and a vocabulary `V` read every
pair cleanly for EVERY assignment of words to the keys, then (keys)(words) `= |S| |V| ≤ N`: two cells with one label sum
would be confused by the assignment that fills both. -/
theorem clean_capacity [NeZero N] {ι : Type*} [DecidableEq ι] (S : Finset ι) (α : ι → Fin N) (V : Finset (Fin N))
    (hclean : ∀ β : ι → Fin N, (∀ j ∈ S, β j ∈ V) → ∀ i ∈ S, ∀ b ∈ V,
      ov (four b) (bind (∑ j ∈ S, bind (four (α j)) (four (β j))) (cc (four (α i)))) = if b = β i then 1 else 0) :
    S.card * V.card ≤ N := by
  have hinj : Set.InjOn (fun q : ι × Fin N => α q.1 + q.2) ↑(S ×ˢ V) := by
    rintro ⟨j, v⟩ hq ⟨j', v'⟩ hq' h
    have hj : j ∈ S := (Finset.mem_product.mp (Finset.mem_coe.mp hq)).1
    have hv : v ∈ V := (Finset.mem_product.mp (Finset.mem_coe.mp hq)).2
    have hj' : j' ∈ S := (Finset.mem_product.mp (Finset.mem_coe.mp hq')).1
    have hv' : v' ∈ V := (Finset.mem_product.mp (Finset.mem_coe.mp hq')).2
    change α j + v = α j' + v' at h
    by_cases hjj : j = j'
    · subst hjj; rw [add_left_cancel h]
    · have h1 := hclean (fun l => if l = j' then v' else v) (fun l _ => by split_ifs <;> assumption)
        j hj v hv
      simp only [fourier_read, hjj, ↓reduceIte] at h1
      have h2 : ({j, j'} : Finset ι) ⊆ S.filter (fun l => α l + (if l = j' then v' else v) = α j + v) := by
        intro l hl
        rcases Finset.mem_insert.mp hl with rfl | hl
        · simp [hj, hjj]
        · rw [Finset.mem_singleton.mp hl]; simp [hj', h]
      have h3 := Finset.card_le_card h2
      rw [Finset.card_pair hjj] at h3
      have h4 : #{l ∈ S | α l + (if l = j' then v' else v) = α j + v} = 1 := by exact_mod_cast h1
      omega
  simpa [Finset.card_product] using
    Finset.card_le_card_of_injOn (t := Finset.univ) _ (fun q _ => Finset.mem_coe.mpr (Finset.mem_univ _)) hinj

/-- The mixed-radix labels `t + T m` (`t < T`, `m < M`, `N = T M`) are distinct mod N. -/
theorem radix_direct_sum [NeZero N] {T M t t' m m' : ℕ} (hN : N = T * M) (ht : t < T) (ht' : t' < T) (hm : m < M)
    (hm' : m' < M) (h : (t : Fin N) + ((T * m : ℕ) : Fin N) = (t' : Fin N) + ((T * m' : ℕ) : Fin N)) :
    t = t' ∧ m = m' := by
  have hlt : ∀ s k, s < T → k < M → s + T * k < N := fun s k hs hk => by
    rw [hN]
    calc s + T * k < T + T * k := Nat.add_lt_add_right hs _
      _ = T * (k + 1) := by ring
      _ ≤ T * M := Nat.mul_le_mul_left T (Nat.succ_le_of_lt hk)
  rw [← Nat.cast_add, ← Nat.cast_add] at h
  have h' := congrArg Fin.val h
  rw [Fin.val_natCast, Fin.val_natCast, Nat.mod_eq_of_lt (hlt t m ht hm), Nat.mod_eq_of_lt (hlt t' m' ht' hm')] at h'
  have htt : t = t' := by
    simpa only [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ht, Nat.mod_eq_of_lt ht'] using congrArg (· % T) h'
  subst htt
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_left (by omega) (Nat.add_left_cancel h')⟩

/-- **N CELLS ARE REACHED (THE MIXED-RADIX CODE).** With `N = T M`, the keys `0, …, T - 1` and the `M` words `T m`, every
assignment of words to the keys reads back cleanly (with `radix_card`: `clean_capacity` is tight). -/
theorem radix_clean [NeZero N] {T M : ℕ} (hN : N = T * M) (β : ℕ → Fin N)
    (hβ : ∀ j ∈ range T, β j ∈ (range M).image fun k => ((T * k : ℕ) : Fin N)) {i : ℕ} (hi : i ∈ range T) {b : Fin N}
    (hb : b ∈ (range M).image fun k => ((T * k : ℕ) : Fin N)) :
    ov (four b) (bind (∑ j ∈ range T, bind (four (j : Fin N)) (four (β j))) (cc (four (i : Fin N))))
      = if b = β i then 1 else 0 := by
  refine fourier_clean (range T) (fun j => (j : Fin N)) β _ hi (fun j hj b' hb' h => ?_) hb
  obtain ⟨k, hk, rfl⟩ := Finset.mem_image.mp hb'
  obtain ⟨kj, hkj, hβj⟩ := Finset.mem_image.mp (hβ j hj)
  rw [← hβj] at h
  obtain ⟨rfl, rfl⟩ := radix_direct_sum hN (Finset.mem_range.mp hj) (Finset.mem_range.mp hi) (Finset.mem_range.mp hkj)
    (Finset.mem_range.mp hk) h
  exact ⟨rfl, hβj⟩

/-- The mixed-radix table fills all `N = T M` cells: `T` keys times `M` distinct words. -/
theorem radix_card [NeZero N] {T M : ℕ} (hN : N = T * M) :
    (range T).card * ((range M).image fun k => ((T * k : ℕ) : Fin N)).card = N := by
  have hT : 0 < T := Nat.pos_of_ne_zero fun h => NeZero.ne N (by rw [hN, h, zero_mul])
  rw [Finset.card_range, Finset.card_image_of_injOn, Finset.card_range, hN]
  intro m hm m' hm' h
  exact (radix_direct_sum hN hT hT (Finset.mem_range.mp hm) (Finset.mem_range.mp hm')
    (congrArg (((0 : ℕ) : Fin N) + ·) h)).2

/-! ## A ringing bank binds every item to its age -/

/-- The clock's `τ`-th turn: every bell's phasor raised to the power `τ`. -/
noncomputable def turn (p : Fin N → ℂ) (τ : ℕ) : Fin N → ℂ := fun n => p n ^ τ

/-- A ringing bank: at each presentation every bell turns by its phasor `p n`, then the presentation's item is added
(`x t` is the item of presentation `t`). -/
noncomputable def ringBank (p : Fin N → ℂ) (x : ℕ → Fin N → ℂ) : ℕ → Fin N → ℂ
  | 0 => 0
  | t + 1 => bind p (ringBank p x t) + x t

/-- **A RINGING BANK BINDS EVERY ITEM TO ITS AGE.** After `T` presentations the item struck `τ` presentations ago
(presentation `T - 1 - τ`) reads bound to the clock's `τ`-th turn. -/
theorem ringing_binds_age (p : Fin N → ℂ) (x : ℕ → Fin N → ℂ) (T : ℕ) :
    ringBank p x T = ∑ τ ∈ range T, bind (turn p τ) (x (T - 1 - τ)) := by
  induction T with
  | zero => simp [ringBank]
  | succ T ih =>
    rw [ringBank, ih, bind_sum_right, Finset.sum_range_succ']
    congr 1
    · refine Finset.sum_congr rfl fun τ _ => ?_
      funext n
      simp only [bind, turn, pow_succ, show T + 1 - 1 - (τ + 1) = T - 1 - τ by omega]
      ring
    · funext n; simp [bind, turn]

/-- The turns of a unit clock are codes. -/
theorem turn_code {p : Fin N → ℂ} (hp : IsCode p) (τ : ℕ) : IsCode (turn p τ) := fun n => by
  simp only [turn, norm_pow, hp n, one_pow]

/-- An item older than `D` reads, after unbinding by `conj (p^D)`, at its age minus `D`. -/
theorem turn_older {p : Fin N → ℂ} (hp : IsCode p) {D τ : ℕ} (h : D ≤ τ) :
    bind (cc (turn p D)) (turn p τ) = turn p (τ - D) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
  funext n; simp only [bind, cc, turn, Nat.add_sub_cancel_left, pow_add]
  rw [← mul_assoc, conj_mul_code (z := p n ^ D) (turn_code hp D n), one_mul]

/-- An item younger than `D` is turned backward by `D` minus its age. -/
theorem turn_younger {p : Fin N → ℂ} (hp : IsCode p) {D τ : ℕ} (h : τ ≤ D) :
    bind (cc (turn p D)) (turn p τ) = cc (turn p (D - τ)) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
  funext n; simp only [bind, cc, turn, Nat.add_sub_cancel_left, pow_add, map_mul]
  rw [mul_right_comm, conj_mul_code (z := p n ^ τ) (turn_code hp τ n), one_mul]

/-- **UNBINDING REWINDS THE CLOCK.** For a unit clock, unbinding the bank by `conj (p^D)` gives exactly the bank as it
stood `D` presentations ago, plus the `D` younger items turned backward. -/
theorem ringing_rewind {p : Fin N → ℂ} (hp : IsCode p) (x : ℕ → Fin N → ℂ) (D R : ℕ) :
    bind (ringBank p x (D + R)) (cc (turn p D))
      = ringBank p x R + ∑ τ ∈ range D, bind (cc (turn p (D - τ))) (x (D + R - 1 - τ)) := by
  have hold : ∑ σ ∈ range R, bind (bind (turn p (D + σ)) (x (D + R - 1 - (D + σ)))) (cc (turn p D))
      = ringBank p x R := by
    rw [ringing_binds_age]
    refine Finset.sum_congr rfl fun σ _ => ?_
    rw [rebind, turn_older hp (Nat.le_add_right D σ), show D + R - 1 - (D + σ) = R - 1 - σ by omega,
      Nat.add_sub_cancel_left]
  have hyoung : ∑ τ ∈ range D, bind (bind (turn p τ) (x (D + R - 1 - τ))) (cc (turn p D))
      = ∑ τ ∈ range D, bind (cc (turn p (D - τ))) (x (D + R - 1 - τ)) :=
    Finset.sum_congr rfl fun τ hτ => by rw [rebind, turn_younger hp (Finset.mem_range.mp hτ).le]
  rw [ringing_binds_age p x (D + R), bind_sum_left, Finset.sum_range_add, hold, hyoung]
  exact add_comm _ _

/-- **THE ITEM D BACK COMES BACK UNBOUND.** After `D + R + 1` presentations, unbinding by `conj (p^D)` returns the item
struck `D` back (`x R`) unbound, plus the older items at their ages minus `D` (`bind p (ringBank p x R)`), plus the `D`
younger items turned backward. -/
theorem ringing_unbind {p : Fin N → ℂ} (hp : IsCode p) (x : ℕ → Fin N → ℂ) (D R : ℕ) :
    bind (ringBank p x (D + (R + 1))) (cc (turn p D))
      = x R + bind p (ringBank p x R) + ∑ τ ∈ range D, bind (cc (turn p (D - τ))) (x (D + R - τ)) := by
  rw [ringing_rewind hp, ringBank, add_comm (x R)]
  congr 1

/-- The Fourier clock: bell `n` turns by `ω_n = 2π n / N` per presentation. -/
noncomputable def fclock (N : ℕ) : Fin N → ℂ := fun n => exp (((2 * π * (n : ℕ) / N : ℝ) : ℂ) * I)

/-- The Fourier clock in powers of `ζ`: bell `n` turns by `ζ^n`. -/
theorem fclock_eq_pow (n : Fin N) : fclock N n = zeta N ^ (n : ℕ) := by
  simp only [fclock, zeta]; rw [← Complex.exp_nat_mul]; congr 1; push_cast; ring

/-- **THE FOURIER CLOCK'S TURNS ARE FOURIER CODES.** `p^τ = f τ`. -/
theorem turn_fclock [NeZero N] (τ : ℕ) : turn (fclock N) τ = four (τ : Fin N) := by
  funext n; simp only [turn, fclock_eq_pow, four_eq_pow, ← pow_mul, Fin.val_natCast]
  exact zeta_pow_congr (by rw [Nat.mod_mul_mod, mul_comm])

/-- With the Fourier clock an item `f a` struck `τ` presentations ago reads `f (a + τ)`. -/
theorem fclock_binds [NeZero N] (a : Fin N) (τ : ℕ) : bind (turn (fclock N) τ) (four a) = four (a + (τ : Fin N)) := by
  rw [turn_fclock, ← four_add, add_comm]

/-- **THE CLOCK WRAPS AT N.** Ages `N` apart are bound to the same code. -/
theorem fclock_wraps [NeZero N] (τ : ℕ) : turn (fclock N) (τ + N) = turn (fclock N) τ := by
  rw [turn_fclock, turn_fclock, Nat.cast_add, Fin.natCast_self, add_zero]

/-- **EXACT WHILE NO TWO (AGE + ITEM) LABELS COLLIDE.** The item struck `D` back reads 1 plus the number of other ages
whose (age + item) label equals its own, mod N (the true item's read only; a clean read: `ringing_radix_clean`). -/
theorem fourier_ringing_exact [NeZero N] (a : ℕ → Fin N) {T D : ℕ} (hD : D < T) :
    ov (four (a (T - 1 - D))) (bind (ringBank (fclock N) (fun t => four (a t)) T) (cc (turn (fclock N) D)))
      = 1 + (#{τ ∈ (range T).erase D | ((τ : ℕ) : Fin N) + a (T - 1 - τ) = (D : Fin N) + a (T - 1 - D)} : ℂ) := by
  rw [ringing_binds_age, turn_fclock]; simp only [turn_fclock]
  exact fourier_pairs_exact (range T) (fun τ => (τ : Fin N)) (fun τ => a (T - 1 - τ)) (Finset.mem_range.mpr hD)

/-- **A CLEAN SEQUENCE MEMORY.** A ringing bank of `N = T M` bells on the Fourier clock, struck `T` times from rest with
words `f (T m)`, `m < M`, reads each of the `T` items back cleanly against the `M` words. -/
theorem ringing_radix_clean [NeZero N] {T M : ℕ} (hN : N = T * M) (w : ℕ → Fin N)
    (hw : ∀ t < T, w t ∈ (range M).image fun k => ((T * k : ℕ) : Fin N)) {D : ℕ} (hD : D < T) {b : Fin N}
    (hb : b ∈ (range M).image fun k => ((T * k : ℕ) : Fin N)) :
    ov (four b) (bind (ringBank (fclock N) (fun t => four (w t)) T) (cc (turn (fclock N) D)))
      = if b = w (T - 1 - D) then 1 else 0 := by
  rw [ringing_binds_age, turn_fclock]; simp only [turn_fclock]
  exact radix_clean hN (fun τ => w (T - 1 - τ)) (fun τ hτ => hw _ (by simp only [Finset.mem_range] at hτ; omega))
    (Finset.mem_range.mpr hD) hb

/-- **AND NO MORE (THE SEQUENCE CAPACITY).** If every sequence of `T` words from `V`, struck from rest into a ringing
bank on the Fourier clock, reads back cleanly, then `T |V| ≤ N` (`clean_capacity` with the ages as keys); the
mixed-radix sequence memory (`ringing_radix_clean`, `radix_card`) meets it. -/
theorem ringing_capacity [NeZero N] {T : ℕ} (V : Finset (Fin N))
    (hclean : ∀ w : ℕ → Fin N, (∀ t < T, w t ∈ V) → ∀ D < T, ∀ b ∈ V,
      ov (four b) (bind (ringBank (fclock N) (fun t => four (w t)) T) (cc (turn (fclock N) D)))
        = if b = w (T - 1 - D) then 1 else 0) :
    T * V.card ≤ N := by
  simpa using clean_capacity (range T) (fun τ => (τ : Fin N)) V fun β hβ i hi b hb => by
    have hi' := Finset.mem_range.mp hi
    have h := hclean (fun t => β (T - 1 - t)) (fun t ht => hβ _ (Finset.mem_range.mpr (by omega))) i hi' b hb
    have hs : ∑ τ ∈ range T, bind (four (τ : Fin N)) (four (β (T - 1 - (T - 1 - τ))))
        = ∑ τ ∈ range T, bind (four (τ : Fin N)) (four (β τ)) :=
      Finset.sum_congr rfl fun τ hτ => by rw [Nat.sub_sub_self (by simp only [Finset.mem_range] at hτ; omega)]
    rw [ringing_binds_age, turn_fclock, Nat.sub_sub_self (by omega : i ≤ T - 1)] at h
    simp only [turn_fclock] at h
    rwa [hs] at h

/-! ## Binding composes sum rules only -/

/-- **SUM RULES GENERALIZE.** A read of the bound code that answers `g (x + y)` on the training pairs answers every
held-out pair whose sum was seen: that pair binds to the very code of a training pair, so the generalization is the
code's, whatever the read. -/
theorem sum_rule_generalizes [NeZero N] {A : Type*} (read : (Fin N → ℂ) → A) (g : Fin N → A)
    (train : Set (Fin N × Fin N)) (htrain : ∀ q ∈ train, read (bind (four q.1) (four q.2)) = g (q.1 + q.2))
    {x y : Fin N} (hseen : ∃ q ∈ train, q.1 + q.2 = x + y) :
    read (bind (four x) (four y)) = g (x + y) := by
  obtain ⟨q, hq, hsum⟩ := hseen
  rw [← four_add, ← hsum, four_add]
  exact htrain q hq

/-- N training pairs `(s, 0)`, one per sum, teach the read all N² pairs. -/
theorem sum_rule_from_N_pairs [NeZero N] {A : Type*} (read : (Fin N → ℂ) → A) (g : Fin N → A)
    (htrain : ∀ s, read (bind (four s) (four 0)) = g s) (x y : Fin N) :
    read (bind (four x) (four y)) = g (x + y) :=
  sum_rule_generalizes read g {q | q.2 = 0} (fun q (hq : q.2 = 0) => by rw [hq, add_zero]; exact htrain q.1)
    ⟨(x + y, 0), rfl, add_zero _⟩

/-- **A READ OF THE BOUND CODE SEES ONLY THE SUM.** Pairs with equal sums give equal reads, whatever the read. -/
theorem bound_read_sum_only [NeZero N] {A : Type*} (read : (Fin N → ℂ) → A) {x y x' y' : Fin N}
    (h : x + y = x' + y') : read (bind (four x) (four y)) = read (bind (four x') (four y')) := by
  rw [← four_add, ← four_add, h]

/-- No read of the bound code returns the product `x y` (mod N), for `N ≥ 2`. -/
theorem no_bound_product [NeZero N] (hN : 2 ≤ N) :
    ¬ ∃ read : (Fin N → ℂ) → Fin N, ∀ x y, read (bind (four x) (four y)) = x * y := by
  rintro ⟨read, hread⟩
  have h := bound_read_sum_only read (show (1 : Fin N) + 1 = (1 + 1) + 0 by rw [add_zero])
  rw [hread, hread, mul_one, mul_zero] at h
  exact absurd (Fin.one_eq_zero_iff.mp h) (by omega)

/-- **THE ABELIAN BOUNDARY** (CharacterLattice's `no_variable_angle_product`, restated over the bells' phasors). No
function of two unit phasors `e^{ix}`, `e^{iy}` returns `e^{ixy}` for all real `x`, `y`: the lifts `0` and `2π` give the
same phasor `1`, yet at `y = 1/2` the targets are `e^0 = 1` and `e^{iπ} = -1`. -/
theorem no_phase_product :
    ¬ ∃ F : ℂ → ℂ → ℂ, ∀ x y : ℝ, F (exp (x * I)) (exp (y * I)) = exp (((x * y : ℝ) : ℂ) * I) := by
  rintro ⟨F, hF⟩
  have h0 := hF 0 (1 / 2)
  have h2 := hF (2 * π) (1 / 2)
  have hlift : exp (((2 * π : ℝ) : ℂ) * I) = exp (((0 : ℝ) : ℂ) * I) := by
    rw [show ((2 * π : ℝ) : ℂ) * I = 2 * π * I by push_cast; ring, Complex.exp_two_pi_mul_I,
      Complex.ofReal_zero, zero_mul, Complex.exp_zero]
  rw [hlift, h0] at h2
  rw [show (((0 * (1 / 2) : ℝ)) : ℂ) * I = 0 by push_cast; ring,
    show (((2 * π * (1 / 2) : ℝ)) : ℂ) * I = π * I by push_cast; ring, Complex.exp_zero, Complex.exp_pi_mul_I] at h2
  norm_num at h2

/-! ## Bounded theorem-graph surface -/

def node_unbind_superposition : NodeMeta :=
  { decl := ``unbind_superposition, rung := 0, kind := .proven, root := .mathematics,
    title := "BINDING NOISE IS SUPERPOSITION NOISE: unbinding a bank of phase-bound pairs by key a_i and reading b_i (both codes) gives 1 plus the overlaps ov(a_i b_i, a_j b_j) of the other bound pairs (binding by a code is an isometry: bind_isometry)",
    paper := "PhaseBinding.lean; PhasorSuperposition.lean; DESIGN 11.192",
    imports := ["linear phasor bells: one unit complex amplitude each, superposed by addition, no cap or noise (model)",
      "unbinding as a multiply by the key's conjugate, a phase-detector read (model; as built, amplitude only)"] }

def node_fourier_pairs_exact : NodeMeta :=
  { decl := ``fourier_pairs_exact, rung := 0, kind := .proven, root := .mathematics,
    title := "FOURIER-CODED PAIRS READ EXACTLY UNLESS THEIR LABEL SUMS COLLIDE: the read of the true value b_i under key alpha_i is 1 plus the number of other pairs with alpha_j + beta_j = alpha_i + beta_i mod N (the true value's read only: a wrong word can read 1 too, so recall needs fourier_clean)",
    paper := "PhaseBinding.lean; PhasorSuperposition.lean; DESIGN 11.192",
    imports := ["Fourier codes f x n = exp(2 pi i x n / N) with labels added mod N (model choice)",
      "unbinding as a multiply by the key's conjugate, a phase-detector read (model)"] }

def node_clean_capacity : NodeMeta :=
  { decl := ``clean_capacity, rung := 0, kind := .proven, root := .mathematics,
    title := "A FOURIER-BOUND BANK IS A TABLE OF AT MOST N CELLS: Fourier keys and a vocabulary that read every assignment of words to keys cleanly satisfy (keys)(words) <= N bells; the mixed-radix code (keys 0..T-1, words T m, N = T M) reads every assignment cleanly with T M = N cells (radix_clean, radix_card)",
    paper := "PhaseBinding.lean; PhasorSuperposition.lean, AddressedBank.lean; DESIGN 11.192",
    imports := ["Fourier codes f x n = exp(2 pi i x n / N) with labels added mod N (model choice)",
      "unbinding as a multiply by the key's conjugate, a phase-detector read (model)"] }

def node_ringing_unbind : NodeMeta :=
  { decl := ``ringing_unbind, rung := 0, kind := .proven, root := .mathematics,
    title := "A RINGING BANK BINDS EVERY ITEM TO ITS AGE: unbinding by the conjugate of a unit clock's D-th turn returns the item struck D back unbound, the older items at their ages minus D, the younger ones turned backward",
    paper := "PhaseBinding.lean; PhasorSuperposition.lean, PhaseClock.lean; DESIGN 11.192",
    imports := ["bells turning by a unit phasor e^{i omega_n} per presentation, without decay (PhaseClock at r = 0)",
      "unbinding as a multiply by the clock turn's conjugate, a phase-detector read (model; bell_omega off as built)"] }

def node_ringing_radix_clean : NodeMeta :=
  { decl := ``ringing_radix_clean, rung := 0, kind := .proven, root := .mathematics,
    title := "A PHASOR SEQUENCE MEMORY: a ringing bank of N = T M phasor bells on the Fourier clock omega_n = 2 pi n/N, struck T times from rest with words f(T m), m < M, reads each of the T items back cleanly against the M words; none does better (ringing_capacity: clean recall of every T-item sequence over V needs T |V| <= N)",
    paper := "PhaseBinding.lean; PhasorSuperposition.lean, PhaseClock.lean; DESIGN 11.192",
    imports := ["the Fourier clock omega_n = 2 pi n / N, Fourier words, a bank struck T times from rest (model choice)",
      "bells without decay or noise (model; as built they decay at log-spaced rates and bell_omega is off)"] }

def node_sum_rule_generalizes : NodeMeta :=
  { decl := ``sum_rule_generalizes, rung := 0, kind := .proven, root := .mathematics,
    title := "PHASE BINDING COMPOSES SUM RULES ONLY: any read of the bound Fourier code f(x) f(y) is a function of x + y (bound_read_sum_only), so a read right on the training pairs is right on every held-out pair whose sum was seen (world1.py's G2, (f1 + f2) mod 4, is a sum rule; its cue is not bound)",
    paper := "PhaseBinding.lean; PhasorSuperposition.lean, CharacterLattice.lean; DESIGN 11.192",
    imports := ["Fourier codes f x n = exp(2 pi i x n / N) with labels added mod N (model choice)"] }

end Foundation.Rung0.PhaseBinding
