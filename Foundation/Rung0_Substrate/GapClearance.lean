/-
Rung 0 (a physical form for a controller decision) — THE GAP BETWEEN ITEMS CLEARS THE BODY AT ANY SIZE IFF ITS DEPTH
BEATS THE SENSORY <-> REGISTER COUPLING. A FIXED DEPTH MUST FAIL ONCE THE BODY IS LARGE; A DECOUPLED GAP, OR A DEPTH SET
FROM THE COUPLING'S STRENGTH, CLEARS IT WHATEVER ITS SIZE.

Between two cues the organism runs a GAP: every sensory and hidden unit's excitability is lowered (by the clear depth),
so that whatever the last cue lit fades before the next competition opens (v15/DESIGN.md 11.35-11.36: a register still
lit starts the next race far ahead). During the gap the senses and the registers are still coupled through the keys:
a register pushes the sensory units toward its key's phases (the mirror half of the Hermitian coupling) and the senses
push every register through its key. Linearized around quiet, with x the hidden units and y the sensory units,

    dx/dt = -a x + K y,     dy/dt = -b y + Kᵀ x,

where a and b are the hidden and sensory decay rates during the gap (depth minus excitability) and K is the key block
C[hidden, sensory]. The energy E = (|x|² + |y|²)/2 then changes at

    dE/dt = rate a b K x y = -a |x|² - b |y|² + 2 ⟨x, K y⟩.

WHAT IS PROVEN (kernel-checked; Mathlib only; real vectors, the static linearization):
* `rate_le_of_window`, `gap_energy_decays`: if every cross term is bounded by the coupling strength s
  (|⟨x, K y⟩| ≤ s |x| |y|, s the top singular value), and c ≤ a, c ≤ b, s² ≤ (a - c)(b - c), then the energy
  falls at rate at least 2c: rate ≤ -c (|x|² + |y|²), for bodies of EVERY size. The bound uses s alone.
* `decoupled_gap_decays`: with the couplings switched off for the gap (K = 0, a broadcast like encoding mode),
  rate ≤ -min(a, b) (|x|² + |y|²): the clear does not depend on the body at all.
* `spectral_depth_decays`: with the depth set from the coupling strength,
  D = λ + (e_h + e_s)/2 + sqrt(((e_s - e_h)/2)² + s²) (e_h, e_s the hidden and sensory excitabilities), the gap's
  energy falls at rate at least 2λ, whatever s, and so whatever the size.
* `fixed_gap_grows_of_size` (THE FAILURE): if every key row has length r and a b m < n r² (n hidden units, m sensory
  units), some state's energy GROWS during the gap: the quiet state is unstable and the gap amplifies instead of
  clearing. With the depth fixed this must happen once the body has enough registers, since n grows and a, b, m, r do
  not. The proof finds a sensory unit whose column of keys carries at least the average energy n r² / m.

THE NUMBERS (v15 organism, width m = 64, key rows r = 0.3 sqrt 64 = 2.4, depth 8: a = 8.2, b = 7): the bound of
`fixed_gap_grows_of_size` fails the gap beyond n > a b m / r² ≈ 638 hidden units (319 registers). The measured top
singular value of the key block is larger than this bound guarantees (11.3 at 448 registers, against 5.5 at 64), so the
measured loop is unstable already at 448 registers and stable at 64: decay rate +2.1 at 64 registers, growth 3.7 at
448 (d280, organism.py's gap comment). That matches where physical selection works (64 registers: 0.96) and fails
(448 registers: every failed read lost to the previous cue's register).

SCOPE: the linearization around quiet, with real vectors standing in for the complex phasors (the energy argument is
the same with the Hermitian inner product); no saturation, no noise, no lateral inhibition. It says when the gap's
quiet state is stable, not what the nonlinear dynamics do once a mode has grown (measured: lit-only inhibition hands
the growing mode to the register lit last).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.GapClearance

open Foundation.Meta

variable {n m : ℕ}

/-- The rate of change of the energy `(|x|² + |y|²)/2` of the linearized gap: hidden units `x` decaying at `a`,
sensory units `y` at `b`, coupled through the key block `K` and its transpose. -/
noncomputable def rate (a b : ℝ) (K : Fin n → Fin m → ℝ) (x : Fin n → ℝ) (y : Fin m → ℝ) : ℝ :=
  -a * ∑ i, x i ^ 2 - b * ∑ j, y j ^ 2 + 2 * ∑ i, x i * ∑ j, K i j * y j

/-- A 2x2 quadratic form `[[p, -s], [-s, q]]` with `p, q ≥ 0` and `s² ≤ p q` is nonnegative. -/
theorem quad_nonneg {p q s u v : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hpq : s ^ 2 ≤ p * q) :
    0 ≤ p * u ^ 2 + q * v ^ 2 - 2 * s * u * v := by
  rcases hp.lt_or_eq with hp' | hp'
  · have h : 0 ≤ p * (p * u ^ 2 + q * v ^ 2 - 2 * s * u * v) := by
      have e : p * (p * u ^ 2 + q * v ^ 2 - 2 * s * u * v) = (p * u - s * v) ^ 2 + (p * q - s ^ 2) * v ^ 2 := by
        ring
      rw [e]
      exact add_nonneg (sq_nonneg _) (mul_nonneg (by linarith) (sq_nonneg _))
    exact (mul_nonneg_iff_of_pos_left hp').mp h
  · have hs2 : s ^ 2 = 0 := le_antisymm (by rw [← hp'] at hpq; simpa using hpq) (sq_nonneg s)
    have hs : s = 0 := pow_eq_zero_iff (two_ne_zero) |>.mp hs2
    rw [← hp', hs]
    nlinarith [mul_nonneg hq (sq_nonneg v)]

/-- **THE TWO-MODE BOUND.** With the cross term at most `s u v` (`u = |x|`, `v = |y|`): if `c ≤ a`, `c ≤ b` and
`s² ≤ (a - c)(b - c)`, the energy rate is at most `-c (u² + v²)`. -/
theorem rate_le_of_window {a b c s u v X : ℝ} (hca : c ≤ a) (hcb : c ≤ b)
    (hprod : s ^ 2 ≤ (a - c) * (b - c)) (hX : X ≤ s * u * v) :
    -a * u ^ 2 - b * v ^ 2 + 2 * X ≤ -c * (u ^ 2 + v ^ 2) := by
  have h := quad_nonneg (u := u) (v := v) (sub_nonneg.mpr hca) (sub_nonneg.mpr hcb) hprod
  nlinarith

/-- **THE GAP CLEARS AT ANY SIZE IF ITS DEPTH BEATS THE COUPLING.** If every cross term is bounded by the coupling
strength `s` (the top singular value of `K`), and `c ≤ a`, `c ≤ b`, `s² ≤ (a - c)(b - c)`, the energy of every state
falls at rate at least `2c`. Nothing here depends on `n` or `m`: only on `s`. -/
theorem gap_energy_decays (K : Fin n → Fin m → ℝ) {a b c s : ℝ}
    (hK : ∀ (x : Fin n → ℝ) (y : Fin m → ℝ),
      ∑ i, x i * ∑ j, K i j * y j ≤ s * √(∑ i, x i ^ 2) * √(∑ j, y j ^ 2))
    (hca : c ≤ a) (hcb : c ≤ b) (hprod : s ^ 2 ≤ (a - c) * (b - c)) (x : Fin n → ℝ) (y : Fin m → ℝ) :
    rate a b K x y ≤ -c * (∑ i, x i ^ 2 + ∑ j, y j ^ 2) := by
  have hx2 : √(∑ i, x i ^ 2) ^ 2 = ∑ i, x i ^ 2 := Real.sq_sqrt (Finset.sum_nonneg fun i _ => sq_nonneg _)
  have hy2 : √(∑ j, y j ^ 2) ^ 2 = ∑ j, y j ^ 2 := Real.sq_sqrt (Finset.sum_nonneg fun j _ => sq_nonneg _)
  have h := rate_le_of_window hca hcb hprod (hK x y)
  rw [hx2, hy2] at h
  unfold rate
  linarith

/-- **A DECOUPLED GAP CLEARS ANY BODY.** With the sensory <-> register couplings switched off for the gap, the energy
falls at rate at least `2 min(a, b)`, whatever the body. -/
theorem decoupled_gap_decays {a b : ℝ} (x : Fin n → ℝ) (y : Fin m → ℝ) :
    rate a b (fun _ _ => 0) x y ≤ -(min a b) * (∑ i, x i ^ 2 + ∑ j, y j ^ 2) := by
  have hX : 0 ≤ ∑ i, x i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have hY : 0 ≤ ∑ j, y j ^ 2 := Finset.sum_nonneg fun j _ => sq_nonneg _
  unfold rate
  simp only [zero_mul, Finset.sum_const_zero, mul_zero, add_zero]
  nlinarith [mul_nonneg (sub_nonneg.mpr (min_le_left a b)) hX, mul_nonneg (sub_nonneg.mpr (min_le_right a b)) hY]

/-- **A DEPTH SET FROM THE COUPLING CLEARS ANY BODY.** Hidden and sensory excitabilities `eh`, `es`, coupling strength
`s`: with the depth `D = λ + (eh + es)/2 + sqrt(((es - eh)/2)² + s²)`, the gap's decay rates are `D - eh` and `D - es`,
and every state's energy falls at rate at least `2λ`, whatever `s`. -/
theorem spectral_depth_decays (K : Fin n → Fin m → ℝ) {eh es s lam D : ℝ}
    (hK : ∀ (x : Fin n → ℝ) (y : Fin m → ℝ),
      ∑ i, x i * ∑ j, K i j * y j ≤ s * √(∑ i, x i ^ 2) * √(∑ j, y j ^ 2))
    (hD : D = lam + (eh + es) / 2 + √(((es - eh) / 2) ^ 2 + s ^ 2)) (x : Fin n → ℝ) (y : Fin m → ℝ) :
    rate (D - eh) (D - es) K x y ≤ -lam * (∑ i, x i ^ 2 + ∑ j, y j ^ 2) := by
  set δ := (es - eh) / 2 with hδ
  set R := √(δ ^ 2 + s ^ 2) with hR
  have hRsq : R ^ 2 = δ ^ 2 + s ^ 2 := Real.sq_sqrt (by positivity)
  have hRabs : |δ| ≤ R := Real.abs_le_sqrt (by nlinarith [sq_nonneg s])
  have h1 : lam ≤ D - eh := by
    have : D - eh - lam = δ + R := by rw [hD, hδ]; ring
    nlinarith [neg_abs_le δ]
  have h2 : lam ≤ D - es := by
    have : D - es - lam = R - δ := by rw [hD, hδ]; ring
    nlinarith [le_abs_self δ]
  have hprod : s ^ 2 ≤ (D - eh - lam) * (D - es - lam) := by
    have e1 : D - eh - lam = δ + R := by rw [hD, hδ]; ring
    have e2 : D - es - lam = R - δ := by rw [hD, hδ]; ring
    rw [e1, e2]
    nlinarith [hRsq]
  exact gap_energy_decays K hK h1 h2 hprod x y

/-- **A FIXED-DEPTH GAP FAILS ON A LARGE BODY.** Every key row of length `r`, `n` hidden units, `m > 0` sensory units,
gap decay rates `a, b > 0`: if `a b m < n r²`, some state's energy grows during the gap, so the gap's quiet state is
unstable. With `a`, `b`, `m`, `r` fixed, this holds once `n` is large enough. -/
theorem fixed_gap_grows_of_size (K : Fin n → Fin m → ℝ) {r a b : ℝ} (hrow : ∀ i, ∑ j, K i j ^ 2 = r ^ 2)
    (hm : 0 < m) (ha : 0 < a) (hb : 0 < b) (hsize : a * b * m < n * r ^ 2) :
    ∃ (x : Fin n → ℝ) (y : Fin m → ℝ), 0 < rate a b K x y := by
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  -- the keys' total energy, counted by sensory unit (by column)
  have htot : ∑ j, ∑ i, K i j ^ 2 = n * r ^ 2 := by
    rw [Finset.sum_comm]
    simp [hrow]
  -- some sensory unit's column carries at least the average energy n r² / m
  obtain ⟨j0, hj0⟩ : ∃ j0, n * r ^ 2 / m ≤ ∑ i, K i j0 ^ 2 := by
    by_contra h
    simp only [not_exists, not_le] at h
    have hlt : ∑ j : Fin m, ∑ i, K i j ^ 2 < ∑ _j : Fin m, n * r ^ 2 / m :=
      Finset.sum_lt_sum_of_nonempty (Finset.univ_nonempty_iff.mpr ⟨⟨0, hm⟩⟩) fun j _ => h j
    rw [htot, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hlt
    have : (m : ℝ) * (n * r ^ 2 / m) = n * r ^ 2 := by field_simp
    linarith
  set c := ∑ i, K i j0 ^ 2 with hc
  have hab : a * b < c := by
    have : a * b < n * r ^ 2 / m := by rw [lt_div_iff₀ hmR]; linarith
    linarith
  have hcpos : 0 < c := lt_trans (mul_pos ha hb) hab
  refine ⟨fun i => K i j0, fun j => if j = j0 then c / b else 0, ?_⟩
  have hy2 : ∑ j : Fin m, (if j = j0 then c / b else 0) ^ 2 = (c / b) ^ 2 := by
    simp [ite_pow]
  have hKy : ∀ i, ∑ j, K i j * (if j = j0 then c / b else 0) = K i j0 * (c / b) := by
    intro i
    simp [mul_ite]
  have hcross : ∑ i, K i j0 * (K i j0 * (c / b)) = c * (c / b) := by
    rw [hc, Finset.sum_mul]
    exact Finset.sum_congr rfl fun i _ => by ring
  unfold rate
  simp only [hKy]
  rw [hy2, hcross, ← hc]
  have e : -a * c - b * (c / b) ^ 2 + 2 * (c * (c / b)) = c * (c - a * b) / b := by
    field_simp
    ring
  rw [e]
  exact div_pos (mul_pos hcpos (by linarith)) hb

/-! ## Bounded theorem-graph surface -/

def node_gap_energy_decays : NodeMeta :=
  { decl := ``gap_energy_decays, rung := 0, kind := .proven, root := .mathematics,
    title := "Linearized gap between items: if the cross terms are bounded by the coupling strength s and s^2 <= (a - c)(b - c) with c <= a, b, every state's energy falls at rate at least 2c, at any number of units",
    paper := "GapClearance.lean" }

def node_decoupled_gap_decays : NodeMeta :=
  { decl := ``decoupled_gap_decays, rung := 0, kind := .proven, root := .mathematics,
    title := "A gap with the sensory <-> register couplings switched off (a broadcast, like encoding mode) clears at rate at least 2 min(a, b), whatever the body's size",
    paper := "GapClearance.lean" }

def node_spectral_depth_decays : NodeMeta :=
  { decl := ``spectral_depth_decays, rung := 0, kind := .proven, root := .mathematics,
    title := "A gap whose depth is set from the coupling strength, D = lambda + (eh + es)/2 + sqrt(((es - eh)/2)^2 + s^2), clears at rate at least 2 lambda, whatever the coupling strength and so whatever the size",
    paper := "GapClearance.lean" }

def node_fixed_gap_grows_of_size : NodeMeta :=
  { decl := ``fixed_gap_grows_of_size, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: d280 (organism.py gap comment), the key block's top singular value is 5.5 at 64 registers and 11.3 at 448 (width 64); depth 8 decays the loop at 64 registers and amplifies it at 448",
                "receipt: d280, physical selection on a screen-trained memory at 448 registers loses every first read of a new cue to the previous cue's register (18 of 18)"],
    title := "Key rows of length r, n hidden and m sensory units: if a b m < n r^2 some state's energy grows during the gap, so a gap of fixed depth must fail once the body has enough registers",
    paper := "GapClearance.lean; organism.py (d280)" }

end Foundation.Rung0.GapClearance
