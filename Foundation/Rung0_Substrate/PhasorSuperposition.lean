/-
Rung 0 (a substrate design, stated over its own representation) — A SHARED BANK OF PHASORS: A MATCHED READ IS THE
ITEM'S OWN WEIGHT PLUS CROSSTALK; N BELLS HOLD N ITEMS WITH NO CROSSTALK (FOURIER CODES; THE PER-SLOT BANK IS THE SAME
LAW IN THE STANDARD BASIS) AND NO MORE (THE WELCH CEILING); RANDOM PHASE CODES CROSS-TALK 1/N PER PAIR ON AVERAGE; THE
MATCHED READ GAINS N AGAINST PHASE-RANDOM NOISE ON AVERAGE (NOT AGAINST EVERY NOISE); A DECAYING BAND READS THE ITEM D
BACK WITH SIGNAL AT LEAST N (1 - rho^2) rho^(2D) TIMES ITS MEAN SQUARED CROSSTALK: A REACH OF log N AT A FIXED RATE,
LINEAR IN N AT A RATE TUNED TO THE DEPTH.

DESIGN 11.192. Michael asked whether a large SHARED bank of bells, coupled to many slots, could serve as a general
store (today each slot has its own row of 6 bells). DESIGN 11.93 (a standalone bank): mixing every item into the same
capped units lost the record past 16-32 items (the cap turned superposition into loss); uncapped it held items while
they spanned less than its dimension; one row per item held 256 at the organism's temperature. DESIGN 11.94 (the living
organism, to lag 64): the rows did not beat a random mix of the same size (quiet units' weak answers filled every
row's slow bells, and recurring cues pinned them at the cap).

THE MODEL. `N ≥ 1` bells hold complex amplitudes. A code `c : Fin N → ℂ` gives each bell a phase (`‖c n‖ = 1`);
`ov c d = (1/N) ∑ₙ conj (c n) d n`. Items `j ∈ S` of weights `w j` superpose as `s = ∑_{j ∈ S} w j • c j` (a strike
ADDS a phasor); the matched read of item `i` is `ov (c i) s`. On the `m`-phase grid (`ζ = e^{2πi/m}`) a code is
`n ↦ ζ^(K n)` (`K : Fin N → Fin m`); "random" means the exact average over all `m^N` of them.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `ov_self`, `read_decompose`, `crosstalk_le` (THE READ): a code overlaps itself by 1; the read of item `i` is its own
  weight (0 if not stored) plus the crosstalk `∑_{j ∈ S, j ≠ i} w j ov (c i) (c j)`, within `μ ∑_{j ≠ i} |w j|` of
  the weight when the overlaps are at most `μ`. `membership_separates`: unit weights on `k` items: members read with
  real part `≥ 1 - (k - 1) μ`, the others `≤ k μ` in modulus, so the bar `(1 + μ)/2` separates them when
  `(2k - 1) μ < 1` (ContextCapacity.group_margin's law, for phasors).
* `dft_orthonormal`, `fourier_exact_recall` (N ITEMS, NO CROSSTALK): the Fourier codes `n ↦ e^{2πi a n/N}` overlap as
  `[a = b]`, so the read of any superposition of Fourier-coded items returns every weight exactly;
  `orthogonal_exact_recall` is the law in any orthogonal family of equal norms and `perslot_exact_recall` the
  per-slot bank (one bell per item: the standard basis) as its instance. Up to N items, sharing the bank costs nothing
  in crosstalk.
* `frame_identity`, `welch`, `welch_max` (THE CEILING, complex Welch): K vectors of mean power 1 per bell (codes among
  them) have `∑_{i,j} |ov|² ≥ K²/N` (frame operator, Cauchy-Schwarz on its diagonal), so for K > 1 some pair `i ≠ j`
  has `|ov|² ≥ (K - N)/(N (K - 1))`, positive once K > N: beyond N items the overlaps cannot all vanish.
* `grid_corr`, `random_phase_parseval`: `∑_K ζ^(K p) conj ζ^(K q) = m^|ι| [p = q]` (the `m`-th roots sum to 0), so the
  grid mean of `|∑_p a p ζ^(K p)|²` is `∑_p |a p|²`. `random_overlap_mean` (1/N PER PAIR): for any fixed code the mean
  of `|ov c d|²` over the `m^N` grid codes `d` is exactly `1/N`. `random_crosstalk_mean` (THE JOINT LAW): with an
  independent grid code per other item and any weights, the mean squared crosstalk is exactly `∑_j |w j|²/N` (the
  cross terms average to 0): `(k - 1)/N` for `k - 1` unit-weight items.
* `noise_read_le`, `noise_aligned`, `random_read_mean` (THE NOISE): for every noise `|ov c ξ|² ≤ (1/N) ∑ₙ |ξ n|²`,
  attained by noise aligned with the code, so for `N ≥ 2` no `1/N` gain holds for every noise; averaged over
  independent grid phases on the bells (any amplitudes `a n`) the read sees exactly `(1/N) ((1/N) ∑ₙ |a n|²)`: THE
  MATCHED READ GAINS N against phase-random noise.
* `band_weights_le`, `band_snr`, `band_depth_iff`, `band_readable` (A DECAYING BAND): the item struck `t`
  presentations ago carries `ρ^t`; over any set of ages the squared weights sum to at most `1/(1 - ρ²)`
  (PowerLawMemoryHorizon's geometric bound), so with random codes the mean squared crosstalk on any read is at most
  `1/(N (1 - ρ²))` and the item `D` back reads with signal `ρ^(2D)` at least `N (1 - ρ²) ρ^(2D)` times it; that bound
  is `≥ σ` exactly when `D ≤ log (N (1 - ρ²)/σ)/(2 log (1/ρ))`, and every such depth reads at ratio `σ`: at a FIXED
  rate reach grows with log N (by `log 2/(2 log (1/ρ))` per doubling of the bells).
* `band_tuned` (A RATE TUNED TO THE DEPTH): at `ρ² = D/(D + 1)` the item `D` back reads with signal at least
  `N/(e (D + 1))` times the mean squared crosstalk, so at ratio `σ` whenever `e σ (D + 1) ≤ N`: a reach LINEAR in N.
* `powerLaw_crosstalk`, `powerLaw_meanCrosstalk` (THE POWER-LAW CONTRAST): weights `(t + 1)^(-a)` have summable
  squares iff `a > 1/2` (PowerLawMemoryHorizon's p-series route, for the squared kernel), so with a random code per
  item the mean squared crosstalk on a read stays at most `(∑' t, ((t + 1)^(-a))²)/N` for `a > 1/2` whatever the
  history's length, and grows without bound with it for `a ≤ 1/2`. Of the canon's "infinite memory" kernels
  (divergent amplitude horizon, `a ≤ 1`), only those with `a ≤ 1/2` carry a crosstalk that grows without bound with
  the history (BankReadingHorizon's critical exponent 1/2).
* Helpers: `ip_superpose`, `ov_superpose` (a read is linear in the superposition), `code_energy` (a code has
  `∑ₙ |c n|² = N`), `ov_self_of_energy`, `ov_conj_symm` (`ov c d = conj (ov d c)`), `unitRoot_prim`,
  `norm_unitRoot_pow` (`ζ` is a primitive `m`-th root of unity, its powers of modulus 1), `fourier_isCode`, `sum_swap4`.

SCOPE (what is NOT shown): amplitudes are linear (a strike ADDS a phasor); the as-built bells relax toward a target at
a soft ceiling, which blends items: DESIGN 11.93's cap loss is outside this model. Codes, weights and noise are the
model's; the averages are exact over a finite phase grid (`m ≥ 2`), not a probability space, and the noise law
randomizes phases only (that noise of variance T per bell leaves a mean read noise T/N is its standard consequence,
not a theorem here). The gain N is per unit amplitude on every bell: an item struck into all N bells carries N times
the energy of one struck into a single bell, so at equal strike energy the shared and the per-slot bank meet the same
noise ratio (a remark, not a theorem here). A read is a matched filter: the organism's rows are learned linear reads
(RowAveraging, ReadingBudget); how a row comes to match a code, the bells' decay within a presentation and a physical
wiring of orthogonal codes are not modelled. The band's ratio is the signal over the MEAN squared crosstalk, not a
tail bound; its items are distinct, each with its own independent code (an item that recurs adds to its own signal:
not modelled); it is one band of one rate, not the log-spaced bank; that `ρ² = D/(D + 1)` is the best rate for depth
`D`, and the depth law of a power-law band with `a > 1/2`, are not derived. Binding (a pointwise phase product of two
codes) is not treated here (PhaseBinding.lean). The comparison with the per-slot bank is about crosstalk, not about
learning.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PhasorSuperposition

open Foundation.Meta
open Finset Filter ComplexConjugate

variable {N : ℕ}

/-! ## The model -/

/-- A code: one phase per bell, every entry of modulus 1. -/
def IsCode (c : Fin N → ℂ) : Prop := ∀ n, ‖c n‖ = 1

/-- The plain inner product `∑ₙ conj (u n) v n` of two bank states. -/
noncomputable def ip (u v : Fin N → ℂ) : ℂ := ∑ n, conj (u n) * v n

/-- The normalized overlap `(1/N) ∑ₙ conj (c n) d n`. -/
noncomputable def ov (c d : Fin N → ℂ) : ℂ := 1 / (N : ℂ) * ip c d

/-- The superposition `∑_{j ∈ S} w j • c j` of the items in `S` with weights `w`. -/
noncomputable def superpose {ι : Type*} (c : ι → Fin N → ℂ) (S : Finset ι) (w : ι → ℂ) : Fin N → ℂ :=
  ∑ j ∈ S, w j • c j

/-- `ζ = e^{2πi/m}`, the primitive `m`-th root of unity. -/
noncomputable def unitRoot (m : ℕ) : ℂ := Complex.exp (2 * Real.pi * Complex.I / m)

/-- The plain inner product is linear in the superposition: `ip u s = ∑_{j ∈ S} w j ip u (c j)`. -/
theorem ip_superpose {ι : Type*} (u : Fin N → ℂ) (c : ι → Fin N → ℂ) (S : Finset ι) (w : ι → ℂ) :
    ip u (superpose c S w) = ∑ j ∈ S, w j * ip u (c j) := by
  simp only [ip, superpose, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  rw [Finset.sum_comm]; exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun n _ => by ring

/-- So is the overlap: `ov u s = ∑_{j ∈ S} w j ov u (c j)`. -/
theorem ov_superpose {ι : Type*} (u : Fin N → ℂ) (c : ι → Fin N → ℂ) (S : Finset ι) (w : ι → ℂ) :
    ov u (superpose c S w) = ∑ j ∈ S, w j * ov u (c j) := by
  simp only [ov, ip_superpose, Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by ring

/-- A code carries power 1 per bell: `∑ₙ |c n|² = N`. -/
theorem code_energy {c : Fin N → ℂ} (hc : IsCode c) : ∑ n, ‖c n‖ ^ 2 = N := by simp [hc _]

/-- A bank state of mean power 1 per bell overlaps itself by exactly 1. -/
theorem ov_self_of_energy {c : Fin N → ℂ} (hN : 0 < N) (h : ∑ n, ‖c n‖ ^ 2 = N) : ov c c = 1 := by
  have hip : ip c c = N := by simp only [ip, Complex.conj_mul']; exact_mod_cast h
  rw [ov, hip, one_div_mul_cancel (by exact_mod_cast hN.ne')]

/-- A code overlaps itself by 1. -/
theorem ov_self {c : Fin N → ℂ} (hc : IsCode c) (hN : 0 < N) : ov c c = 1 := ov_self_of_energy hN (code_energy hc)

/-- The overlap is conjugate symmetric: `ov c d = conj (ov d c)`. -/
theorem ov_conj_symm (c d : Fin N → ℂ) : ov c d = conj (ov d c) := by
  simp only [ov, ip, map_mul, map_sum, map_div₀, map_one, map_natCast, Complex.conj_conj]
  congr 1; exact Finset.sum_congr rfl fun n _ => mul_comm _ _

/-! ## The read: own weight plus crosstalk -/

/-- **THE READ.** The matched read of item `i` is its own weight (0 if it is not stored) plus the crosstalk. -/
theorem read_decompose {ι : Type*} [DecidableEq ι] {c : ι → Fin N → ℂ} (hc : ∀ j, IsCode (c j)) (hN : 0 < N)
    (S : Finset ι) (w : ι → ℂ) (i : ι) :
    ov (c i) (superpose c S w) = (if i ∈ S then w i else 0) + ∑ j ∈ S.erase i, w j * ov (c i) (c j) := by
  rw [ov_superpose]; split_ifs with hi
  · rw [← Finset.add_sum_erase S _ hi, ov_self (hc i) hN, mul_one]
  · rw [Finset.erase_eq_of_notMem hi, zero_add]

/-- **THE CROSSTALK BOUND.** With every overlap on item `i` at most `μ` in modulus, the read is within
`μ ∑_{j ∈ S, j ≠ i} |w j|` of the item's own weight. -/
theorem crosstalk_le {ι : Type*} [DecidableEq ι] {c : ι → Fin N → ℂ} (hc : ∀ j, IsCode (c j)) (hN : 0 < N)
    (S : Finset ι) (w : ι → ℂ) (i : ι) (μ : ℝ) (hμ : ∀ j ∈ S, j ≠ i → ‖ov (c i) (c j)‖ ≤ μ) :
    ‖ov (c i) (superpose c S w) - (if i ∈ S then w i else 0)‖ ≤ μ * ∑ j ∈ S.erase i, ‖w j‖ := by
  rw [read_decompose hc hN S w i, add_sub_cancel_left, Finset.mul_sum]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun j hj => ?_)
  rw [norm_mul, mul_comm μ]
  exact mul_le_mul_of_nonneg_left (hμ j (Finset.mem_of_mem_erase hj) (Finset.ne_of_mem_erase hj)) (norm_nonneg _)

/-- **MEMBERSHIP SEPARATES.** Unit weights on the `k` items of `S`, overlaps at most `μ` in modulus: members read with
real part at least `1 - (k - 1) μ`, non-members at most `k μ` in modulus; if `(2k - 1) μ < 1` the bar `(1 + μ)/2`
lies strictly between, so a threshold read tells the stored items from the rest. -/
theorem membership_separates {ι : Type*} [DecidableEq ι] {c : ι → Fin N → ℂ} (hc : ∀ j, IsCode (c j)) (hN : 0 < N)
    (S : Finset ι) (μ : ℝ) (hμ : ∀ i j, i ≠ j → ‖ov (c i) (c j)‖ ≤ μ) :
    (∀ i ∈ S, 1 - ((S.card : ℝ) - 1) * μ ≤ (ov (c i) (superpose c S 1)).re) ∧
      (∀ i, i ∉ S → ‖ov (c i) (superpose c S 1)‖ ≤ S.card * μ) ∧
      ((2 * (S.card : ℝ) - 1) * μ < 1 → (∀ i ∈ S, (1 + μ) / 2 < (ov (c i) (superpose c S 1)).re) ∧
        ∀ i, i ∉ S → ‖ov (c i) (superpose c S 1)‖ < (1 + μ) / 2) := by
  have h1 : ∀ i ∈ S, 1 - ((S.card : ℝ) - 1) * μ ≤ (ov (c i) (superpose c S 1)).re := fun i hi => by
    have h := crosstalk_le hc hN S 1 i μ fun j _ hj => hμ i j (Ne.symm hj)
    simp only [if_pos hi, Pi.one_apply, norm_one, Finset.sum_const, Finset.card_erase_of_mem hi, nsmul_eq_mul,
      mul_one] at h
    rw [Nat.cast_sub (Finset.card_pos.mpr ⟨i, hi⟩), Nat.cast_one] at h
    have h2 := Complex.abs_re_le_norm (ov (c i) (superpose c S 1) - 1); rw [Complex.sub_re, Complex.one_re] at h2
    nlinarith [neg_abs_le ((ov (c i) (superpose c S 1)).re - 1)]
  have h2 : ∀ i, i ∉ S → ‖ov (c i) (superpose c S 1)‖ ≤ S.card * μ := fun i hi => by
    have h := crosstalk_le hc hN S 1 i μ fun j _ hj => hμ i j (Ne.symm hj)
    rw [if_neg hi, sub_zero, Finset.erase_eq_of_notMem hi] at h
    simp only [Pi.one_apply, norm_one, Finset.sum_const, nsmul_eq_mul, mul_one] at h; linarith
  exact ⟨h1, h2, fun hsep => ⟨fun i hi => by nlinarith [h1 i hi], fun i hi => by nlinarith [h2 i hi]⟩⟩

/-! ## N items with no crosstalk: Fourier codes, and the per-slot bank as the same law -/

/-- `ζ = e^{2πi/m}` is a primitive `m`-th root of unity (`m ≠ 0`). -/
theorem unitRoot_prim {m : ℕ} (hm : m ≠ 0) : IsPrimitiveRoot (unitRoot m) m := Complex.isPrimitiveRoot_exp m hm

/-- Every power of `ζ` has modulus 1. -/
theorem norm_unitRoot_pow {m : ℕ} (hm : m ≠ 0) (k : ℕ) : ‖unitRoot m ^ k‖ = 1 := by
  rw [norm_pow, (unitRoot_prim hm).norm'_eq_one hm, one_pow]

/-- The Fourier code of index `a`: bell `n` at phase `ζ^(a n) = e^{2πi a n/N}`. -/
noncomputable def fourier (a n : Fin N) : ℂ := unitRoot N ^ ((a : ℕ) * (n : ℕ))

/-- The Fourier codes are codes: every entry has modulus 1. -/
theorem fourier_isCode (a : Fin N) : IsCode (fourier a) := fun _ => norm_unitRoot_pow (Fin.pos a).ne' _

/-- **THE FOURIER CODES ARE ORTHONORMAL**: `ov (f a) (f b) = [a = b]` (for `a < b` the terms are the powers of
`ζ^(b - a) ≠ 1`, an `N`-th root of unity, whose geometric sum vanishes). -/
theorem dft_orthonormal (a b : Fin N) : ov (fourier a) (fourier b) = if a = b then 1 else 0 := by
  have hN : 0 < N := Fin.pos a
  have hζ := unitRoot_prim hN.ne'
  have key : ∀ a b : Fin N, (a : ℕ) < b → ov (fourier a) (fourier b) = 0 := by
    intro a b hab
    obtain ⟨d, hd⟩ : ∃ d, (b : ℕ) = a + (d + 1) := ⟨b - a - 1, by omega⟩
    have hx : unitRoot N ^ (d + 1) ≠ 1 := by
      rw [Ne, hζ.pow_eq_one_iff_dvd]; intro h; have := Nat.le_of_dvd (Nat.succ_pos d) h; have := b.isLt; omega
    have hpow : (unitRoot N ^ (d + 1)) ^ N = 1 := by rw [← pow_mul, mul_comm, pow_mul, hζ.pow_eq_one, one_pow]
    have hsum : ∑ n : Fin N, (unitRoot N ^ (d + 1)) ^ (n : ℕ) = 0 := by
      rw [Fin.sum_univ_eq_sum_range (fun n => (unitRoot N ^ (d + 1)) ^ n) N]
      have h := geom_sum_mul (unitRoot N ^ (d + 1)) N; rw [hpow, sub_self] at h
      exact (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr hx)
    have hterm : ∀ n : Fin N, conj (fourier a n) * fourier b n = (unitRoot N ^ (d + 1)) ^ (n : ℕ) := fun n => by
      have h1 : conj (unitRoot N ^ ((a : ℕ) * n)) * unitRoot N ^ ((a : ℕ) * n) = 1 := by
        rw [Complex.conj_mul', norm_unitRoot_pow hN.ne']; norm_num
      simp only [fourier, hd]; rw [add_mul, pow_add, ← mul_assoc, h1, one_mul, pow_mul]
    simp only [ov, ip, hterm, hsum, mul_zero]
  split_ifs with h
  · subst h; exact ov_self (fourier_isCode a) hN
  · rcases lt_or_gt_of_ne (fun h' : (a : ℕ) = b => h (Fin.ext h')) with h' | h'
    · exact key a b h'
    · rw [ov_conj_symm, key b a h', map_zero]

/-- **NO CROSSTALK IN AN ORTHOGONAL BASIS.** If the codes `u` are orthogonal with a common squared norm `κ`, the plain
read of any superposition returns `κ` times each stored item's weight and nothing of the others. -/
theorem orthogonal_exact_recall {ι : Type*} [DecidableEq ι] (u : ι → Fin N → ℂ) (κ : ℂ)
    (horth : ∀ i j, ip (u i) (u j) = if i = j then κ else 0) (S : Finset ι) (w : ι → ℂ) (i : ι) :
    ip (u i) (superpose u S w) = if i ∈ S then w i * κ else 0 := by
  simp_rw [ip_superpose, horth, mul_ite, mul_zero]; exact Finset.sum_ite_eq S i fun j => w j * κ

/-- **N ITEMS, NO CROSSTALK (the Fourier basis, `κ = N`).** The matched read of any superposition of Fourier-coded
items returns each stored item's weight exactly. -/
theorem fourier_exact_recall (S : Finset (Fin N)) (w : Fin N → ℂ) (i : Fin N) :
    ov (fourier i) (superpose fourier S w) = if i ∈ S then w i else 0 := by
  have hN' : (N : ℂ) ≠ 0 := by exact_mod_cast (Fin.pos i).ne'
  have horth : ∀ a b : Fin N, ip (fourier a) (fourier b) = if a = b then (N : ℂ) else 0 := fun a b => by
    have h := dft_orthonormal a b; rw [ov] at h
    split_ifs at h ⊢ <;> field_simp at h <;> simpa using h
  rw [ov, orthogonal_exact_recall fourier N horth]; split_ifs
  · field_simp
  · simp

/-- The per-slot bank: item `j` keeps its own bell `j` (the standard basis vector). -/
def slot (j n : Fin N) : ℂ := if n = j then 1 else 0

/-- **THE PER-SLOT BANK IS THE SAME LAW (the standard basis, `κ = 1`).** Reading item `i`'s own bell returns its
weight and nothing of the others. -/
theorem perslot_exact_recall (S : Finset (Fin N)) (w : Fin N → ℂ) (i : Fin N) :
    ip (slot i) (superpose slot S w) = if i ∈ S then w i else 0 := by
  have horth : ∀ a b : Fin N, ip (slot a) (slot b) = if a = b then 1 else 0 := fun a b => by
    by_cases hab : a = b <;> simp [ip, slot, hab, eq_comm]
  rw [orthogonal_exact_recall slot 1 horth]; simp

/-! ## The ceiling: complex Welch -/

/-- Exchanging the order of a four-fold finite sum (ContextCapacity's `sum_swap4`, over two index types). -/
theorem sum_swap4 {α β M : Type*} [Fintype α] [Fintype β] [AddCommMonoid M] (F : α → α → β → β → M) :
    ∑ i, ∑ j, ∑ a, ∑ b, F i j a b = ∑ a, ∑ b, ∑ i, ∑ j, F i j a b := by
  calc ∑ i, ∑ j, ∑ a, ∑ b, F i j a b = ∑ i, ∑ a, ∑ j, ∑ b, F i j a b :=
        Finset.sum_congr rfl fun i _ => Finset.sum_comm
    _ = ∑ a, ∑ i, ∑ j, ∑ b, F i j a b := Finset.sum_comm
    _ = ∑ a, ∑ i, ∑ b, ∑ j, F i j a b :=
        Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun i _ => Finset.sum_comm
    _ = ∑ a, ∑ b, ∑ i, ∑ j, F i j a b := Finset.sum_congr rfl fun a _ => Finset.sum_comm

/-- **THE FRAME IDENTITY.** The squared inner products of K bank states sum to the squared entries of their N x N
frame operator `F n m = ∑ᵢ conj (x i n) x i m`. -/
theorem frame_identity {K : ℕ} (x : Fin K → Fin N → ℂ) :
    ∑ i, ∑ j, ‖ip (x i) (x j)‖ ^ 2 = ∑ n, ∑ m, ‖∑ i, conj (x i n) * x i m‖ ^ 2 := by
  apply Complex.ofReal_injective
  push_cast
  simp only [← Complex.mul_conj', ip, map_sum, map_mul, Complex.conj_conj, Finset.sum_mul_sum]
  rw [sum_swap4]
  exact Finset.sum_congr rfl fun n _ => Finset.sum_congr rfl fun m _ =>
    Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

/-- **THE CEILING (complex Welch).** K vectors of mean power 1 per bell (every code is one): their squared overlaps sum
to at least `K²/N` (the frame operator's diagonal sums to `K N`; Cauchy-Schwarz on it). -/
theorem welch {K : ℕ} (x : Fin K → Fin N → ℂ) (hx : ∀ i, ∑ n, ‖x i n‖ ^ 2 = N) (hN : 0 < N) :
    (K : ℝ) ^ 2 / N ≤ ∑ i, ∑ j, ‖ov (x i) (x j)‖ ^ 2 := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hov : ∀ i j, ‖ov (x i) (x j)‖ ^ 2 = ‖ip (x i) (x j)‖ ^ 2 / (N : ℝ) ^ 2 := fun i j => by
    rw [ov, norm_mul, norm_div, norm_one, Complex.norm_natCast]; ring
  simp_rw [hov, ← Finset.sum_div]
  rw [frame_identity, div_le_div_iff₀ hNr (by positivity)]
  have hdiag : ∀ n, (∑ i, ‖x i n‖ ^ 2) ^ 2 ≤ ∑ m, ‖∑ i, conj (x i n) * x i m‖ ^ 2 := fun n => by
    have h1 : ‖∑ i, conj (x i n) * x i n‖ = ∑ i, ‖x i n‖ ^ 2 := by
      simp_rw [Complex.conj_mul']; rw [show ∑ i, ((‖x i n‖ : ℂ)) ^ 2 = ((∑ i, ‖x i n‖ ^ 2 : ℝ) : ℂ) by push_cast; rfl,
        Complex.norm_of_nonneg (by positivity)]
    rw [← h1]; exact Finset.single_le_sum (f := fun m => ‖∑ i, conj (x i n) * x i m‖ ^ 2) (fun m _ => sq_nonneg _)
      (Finset.mem_univ n)
  have hcs := sq_sum_le_card_mul_sum_sq (s := (Finset.univ : Finset (Fin N))) (f := fun n => ∑ i, ‖x i n‖ ^ 2)
  have htot : ∑ n, ∑ i, ‖x i n‖ ^ 2 = K * N := by rw [Finset.sum_comm]; simp [hx]
  rw [htot, Finset.card_univ, Fintype.card_fin] at hcs
  have hsum := Finset.sum_le_sum fun n (_ : n ∈ Finset.univ) => hdiag n
  nlinarith [mul_le_mul_of_nonneg_left hsum hNr.le]

/-- **BEYOND N ITEMS CROSSTALK CANNOT VANISH.** Among K > 1 vectors of mean power 1 per bell some pair `i ≠ j` overlaps
by at least `(K - N)/(N (K - 1))` in squared modulus, positive once K > N (ContextCapacity's `welch_max`, for phasors:
the pair of largest overlap bounds every pair, and Welch bounds the sum). -/
theorem welch_max {K : ℕ} (x : Fin K → Fin N → ℂ) (hx : ∀ i, ∑ n, ‖x i n‖ ^ 2 = N) (hN : 0 < N) (hK : 1 < K) :
    ∃ i j, i ≠ j ∧ ((K : ℝ) - N) / (N * (K - 1)) ≤ ‖ov (x i) (x j)‖ ^ 2 := by
  set P := (Finset.univ : Finset (Fin K × Fin K)).filter fun p => p.1 ≠ p.2
  obtain ⟨p, hp, hmax⟩ := P.exists_max_image (fun p => ‖ov (x p.1) (x p.2)‖ ^ 2)
    ⟨(⟨0, by omega⟩, ⟨1, hK⟩), by simp [P]⟩
  refine ⟨p.1, p.2, (Finset.mem_filter.mp hp).2, ?_⟩
  set μ := ‖ov (x p.1) (x p.2)‖ ^ 2
  have hrow : ∀ i, ∑ j, ‖ov (x i) (x j)‖ ^ 2 ≤ 1 + (K - 1) * μ := fun i => by
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i), ov_self_of_energy hN (hx i), norm_one, one_pow]
    have hcard : ((Finset.univ.erase i).card : ℝ) = K - 1 := by
      rw [Finset.card_erase_of_mem (Finset.mem_univ i)]; simp [Nat.cast_sub (by omega : 1 ≤ K)]
    have h := Finset.sum_le_sum fun j (hj : j ∈ Finset.univ.erase i) =>
      hmax (i, j) (by simp [P, (Finset.ne_of_mem_erase hj).symm])
    rw [Finset.sum_const, nsmul_eq_mul, hcard] at h; linarith
  have hsplit := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => hrow i
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hsplit
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hK1 : (1 : ℝ) < K := by exact_mod_cast hK
  rw [div_le_iff₀ (by nlinarith)]
  have hKD : (K : ℝ) ^ 2 ≤ N * (K * (1 + (K - 1) * μ)) := by
    have := le_trans (welch x hx hN) hsplit; rw [div_le_iff₀ hNr] at this; linarith
  nlinarith

/-! ## Random phase codes: the exact grid average -/

/-- **CHARACTER ORTHOGONALITY ON THE GRID.** Summed over all `K : ι → Fin m`, `ζ^(K p) conj ζ^(K q)` is `m^|ι|` if
`p = q` and 0 otherwise (the coordinate `p` alone contributes `∑_{a < m} ζ^a = 0`). -/
theorem grid_corr {ι : Type*} [Fintype ι] [DecidableEq ι] {m : ℕ} (hm : 2 ≤ m) (p q : ι) :
    ∑ K : ι → Fin m, unitRoot m ^ (K p : ℕ) * conj (unitRoot m ^ (K q : ℕ))
      = if p = q then (m : ℂ) ^ Fintype.card ι else 0 := by
  have hm0 : m ≠ 0 := by omega
  split_ifs with hpq
  · subst hpq
    have h1 : ∀ k : ℕ, unitRoot m ^ k * conj (unitRoot m ^ k) = 1 := fun k => by
      rw [Complex.mul_conj', norm_unitRoot_pow hm0]; norm_num
    simp only [h1, Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_fin, nsmul_eq_mul, mul_one,
      Nat.cast_pow]
  · have hprod : ∀ K : ι → Fin m, unitRoot m ^ (K p : ℕ) * conj (unitRoot m ^ (K q : ℕ)) =
        ∏ l, ((if l = p then unitRoot m ^ (K l : ℕ) else 1) *
          (if l = q then conj (unitRoot m ^ (K l : ℕ)) else 1)) := fun K => by
      rw [Finset.prod_mul_distrib]; simp
    simp_rw [hprod]
    rw [← Fintype.prod_sum (fun l (a : Fin m) => (if l = p then unitRoot m ^ (a : ℕ) else 1) *
      (if l = q then conj (unitRoot m ^ (a : ℕ)) else 1))]
    refine Finset.prod_eq_zero (Finset.mem_univ p) ?_
    have hz : ∑ a : Fin m, unitRoot m ^ (a : ℕ) = 0 := by
      rw [Fin.sum_univ_eq_sum_range (fun a => unitRoot m ^ a) m]
      exact (unitRoot_prim hm0).geom_sum_eq_zero (by omega)
    simpa [hpq] using hz

/-- **PARSEVAL FOR RANDOM PHASES.** For any coefficients `a`, the grid sum of `|∑_p a p ζ^(K p)|²` is `m^|ι| ∑ |a p|²`:
the mean is `∑ |a p|²`, the cross terms averaging to 0. -/
theorem random_phase_parseval {ι : Type*} [Fintype ι] [DecidableEq ι] {m : ℕ} (hm : 2 ≤ m) (a : ι → ℂ) :
    ∑ K : ι → Fin m, ‖∑ p, a p * unitRoot m ^ (K p : ℕ)‖ ^ 2 = (m : ℝ) ^ Fintype.card ι * ∑ p, ‖a p‖ ^ 2 := by
  apply Complex.ofReal_injective
  push_cast
  calc ∑ K : ι → Fin m, ((‖∑ p, a p * unitRoot m ^ (K p : ℕ)‖ : ℝ) : ℂ) ^ 2
      = ∑ K : ι → Fin m, ∑ p, ∑ q, a p * conj (a q) *
          (unitRoot m ^ (K p : ℕ) * conj (unitRoot m ^ (K q : ℕ))) := by
        refine Finset.sum_congr rfl fun K _ => ?_
        rw [← Complex.mul_conj', map_sum, Finset.sum_mul_sum]; simp only [map_mul]
        exact Finset.sum_congr rfl fun p _ => Finset.sum_congr rfl fun q _ => by ring
    _ = ∑ p, ∑ q, a p * conj (a q) *
          ∑ K : ι → Fin m, unitRoot m ^ (K p : ℕ) * conj (unitRoot m ^ (K q : ℕ)) := by
        rw [Finset.sum_comm]; refine Finset.sum_congr rfl fun p _ => ?_
        rw [Finset.sum_comm]; exact Finset.sum_congr rfl fun q _ => (Finset.mul_sum _ _ _).symm
    _ = ∑ p, a p * conj (a p) * (m : ℂ) ^ Fintype.card ι := by
        refine Finset.sum_congr rfl fun p _ => ?_
        simp_rw [grid_corr hm, mul_ite, mul_zero]; rw [Finset.sum_ite_eq]; simp
    _ = (m : ℂ) ^ Fintype.card ι * ∑ p, ((‖a p‖ : ℝ) : ℂ) ^ 2 := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun p _ => by rw [Complex.mul_conj']; ring

/-- **THE NOISE GAIN, ON AVERAGE.** Noise with independent grid phases on every bell and any amplitudes `a n`: the
mean over the `m^N` phase patterns of a code's read noise `|ov c ξ|²` is exactly `(1/N) ((1/N) ∑ₙ |a n|²)`, `1/N` of
the bells' mean noise power. -/
theorem random_read_mean {c : Fin N → ℂ} (hc : IsCode c) (hN : 0 < N) {m : ℕ} (hm : 2 ≤ m) (a : Fin N → ℂ) :
    (∑ K : Fin N → Fin m, ‖ov c (fun n => a n * unitRoot m ^ (K n : ℕ))‖ ^ 2) / (m : ℝ) ^ N
      = 1 / N * (1 / N * ∑ n, ‖a n‖ ^ 2) := by
  have hX : ∀ K : Fin N → Fin m, ov c (fun n => a n * unitRoot m ^ (K n : ℕ))
      = ∑ n, 1 / (N : ℂ) * conj (c n) * a n * unitRoot m ^ (K n : ℕ) := fun K => by
    simp only [ov, ip, Finset.mul_sum]; exact Finset.sum_congr rfl fun n _ => by ring
  have hcoef : ∀ n, ‖1 / (N : ℂ) * conj (c n) * a n‖ ^ 2 = ‖a n‖ ^ 2 / (N : ℝ) ^ 2 := fun n => by
    rw [norm_mul, norm_mul, Complex.norm_conj, hc n, norm_div, norm_one, Complex.norm_natCast]; ring
  have hm' : (0 : ℝ) < (m : ℝ) ^ N := pow_pos (by exact_mod_cast (by omega : 0 < m)) N
  simp_rw [hX]; rw [random_phase_parseval hm, Fintype.card_fin]; simp_rw [hcoef]
  rw [← Finset.sum_div, mul_div_cancel_left₀ _ hm'.ne']; field_simp

/-- **1/N PER PAIR.** For any fixed code `c`, the mean of `|ov c d|²` over the `m^N` codes `d` whose entries are
`m`-th roots of unity is exactly `1/N`. -/
theorem random_overlap_mean {c : Fin N → ℂ} (hc : IsCode c) (hN : 0 < N) {m : ℕ} (hm : 2 ≤ m) :
    (∑ K : Fin N → Fin m, ‖ov c (fun n => unitRoot m ^ (K n : ℕ))‖ ^ 2) / (m : ℝ) ^ N = 1 / N := by
  have h := random_read_mean hc hN hm fun _ => 1
  simp only [one_mul, norm_one, one_pow, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    mul_one] at h
  have hNr : (N : ℝ) ≠ 0 := by exact_mod_cast hN.ne'
  rw [h]; field_simp

/-- The mean squared crosstalk on the matched read of a code `c` from other items `j` of weights `w j`, each with its
own code drawn independently and uniformly from the `m`-phase grid (item `j`'s phase at bell `n` is `K (j, n)`): the
exact average over all `m^(|J| N)` assignments. -/
noncomputable def meanCrosstalk (m : ℕ) {J : Type*} [Fintype J] [DecidableEq J] (c : Fin N → ℂ) (w : J → ℂ) : ℝ :=
  (∑ K : J × Fin N → Fin m, ‖∑ j, w j * ov c (fun n => unitRoot m ^ (K (j, n) : ℕ))‖ ^ 2) /
    (m : ℝ) ^ (Fintype.card J * N)

/-- **THE JOINT LAW.** With independent random grid codes for the other items, the mean squared crosstalk on a code's
read is exactly `∑_j |w j|²/N` (unit weights on `k - 1` other items: `(k - 1)/N`). -/
theorem random_crosstalk_mean {J : Type*} [Fintype J] [DecidableEq J] {c : Fin N → ℂ} (hc : IsCode c) (hN : 0 < N)
    {m : ℕ} (hm : 2 ≤ m) (w : J → ℂ) : meanCrosstalk m c w = (∑ j, ‖w j‖ ^ 2) / N := by
  have hX : ∀ K : J × Fin N → Fin m, ∑ j, w j * ov c (fun n => unitRoot m ^ (K (j, n) : ℕ)) =
      ∑ p : J × Fin N, w p.1 * (1 / (N : ℂ)) * conj (c p.2) * unitRoot m ^ (K p : ℕ) := fun K => by
    rw [Fintype.sum_prod_type]; refine Finset.sum_congr rfl fun j _ => ?_
    simp only [ov, ip, Finset.mul_sum]; exact Finset.sum_congr rfl fun n _ => by ring
  have hcoef : ∀ p : J × Fin N, ‖w p.1 * (1 / (N : ℂ)) * conj (c p.2)‖ ^ 2 = ‖w p.1‖ ^ 2 / (N : ℝ) ^ 2 :=
    fun p => by rw [norm_mul, norm_mul, Complex.norm_conj, hc, norm_div, norm_one, Complex.norm_natCast]; ring
  have hsum : ∑ p : J × Fin N, ‖w p.1‖ ^ 2 / (N : ℝ) ^ 2 = (∑ j, ‖w j‖ ^ 2) / N := by
    have hNr : (N : ℝ) ≠ 0 := by exact_mod_cast hN.ne'
    rw [Fintype.sum_prod_type]; simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [← Finset.mul_sum, ← Finset.sum_div]; field_simp
  have hm' : (0 : ℝ) < (m : ℝ) ^ (Fintype.card J * N) := pow_pos (by exact_mod_cast (by omega : 0 < m)) _
  unfold meanCrosstalk
  simp_rw [hX]; rw [random_phase_parseval hm, Fintype.card_prod, Fintype.card_fin]; simp_rw [hcoef]
  rw [hsum, mul_div_cancel_left₀ _ hm'.ne']

/-! ## The noise, deterministically -/

/-- **THE READ NEVER SEES MORE THAN THE MEAN NOISE POWER.** For any noise `ξ`, `|ov c ξ|² ≤ (1/N) ∑ₙ |ξ n|²`. -/
theorem noise_read_le {c : Fin N → ℂ} (hc : IsCode c) (hN : 0 < N) (ξ : Fin N → ℂ) :
    ‖ov c ξ‖ ^ 2 ≤ 1 / N * ∑ n, ‖ξ n‖ ^ 2 := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have h1 : ‖ip c ξ‖ ≤ ∑ n, ‖ξ n‖ := by
    unfold ip; exact (norm_sum_le _ _).trans_eq (Finset.sum_congr rfl fun n _ => by
      rw [norm_mul, Complex.norm_conj, hc n, one_mul])
  have h2 := sq_sum_le_card_mul_sum_sq (s := (Finset.univ : Finset (Fin N))) (f := fun n => ‖ξ n‖)
  rw [Finset.card_univ, Fintype.card_fin] at h2
  have h3 : ‖ip c ξ‖ ^ 2 ≤ N * ∑ n, ‖ξ n‖ ^ 2 := (pow_le_pow_left₀ (norm_nonneg _) h1 2).trans h2
  rw [ov, norm_mul, norm_div, norm_one, Complex.norm_natCast, mul_pow, div_pow, one_pow]
  calc 1 / (N : ℝ) ^ 2 * ‖ip c ξ‖ ^ 2 ≤ 1 / (N : ℝ) ^ 2 * (N * ∑ n, ‖ξ n‖ ^ 2) := by gcongr
    _ = 1 / N * ∑ n, ‖ξ n‖ ^ 2 := by field_simp

/-- **NO GAIN AGAINST EVERY NOISE.** Noise aligned with the code is read in full: `noise_read_le` is attained, and for
`N ≥ 2` that exceeds `1/N` of the mean noise power. -/
theorem noise_aligned {c : Fin N → ℂ} (hc : IsCode c) (hN : 1 < N) :
    ‖ov c c‖ ^ 2 = 1 / N * ∑ n, ‖c n‖ ^ 2 ∧ 1 / N * (1 / N * ∑ n, ‖c n‖ ^ 2) < ‖ov c c‖ ^ 2 := by
  have hNr : (1 : ℝ) < N := by exact_mod_cast hN
  rw [ov_self hc (by omega), code_energy hc, norm_one, one_pow, one_div_mul_cancel (by positivity)]
  exact ⟨rfl, by rw [mul_one, div_lt_one (by positivity)]; exact hNr⟩

/-! ## A decaying band -/

/-- **THE BAND'S SQUARED WEIGHTS.** Over any finite set of ages, `∑ (ρ^t)² ≤ 1/(1 - ρ²)` (PowerLawMemoryHorizon's
`geometric_memoryHorizon_le`, for the squared kernel). -/
theorem band_weights_le {ρ : ℝ} (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1) (A : Finset ℕ) :
    ∑ t ∈ A, (ρ ^ t) ^ 2 ≤ 1 / (1 - ρ ^ 2) := by
  have hq1 : ρ ^ 2 < 1 := by nlinarith
  obtain ⟨M, hM⟩ : ∃ M, A ⊆ Finset.range M :=
    ⟨A.sup id + 1, fun t ht => Finset.mem_range.mpr (Nat.lt_succ_of_le (Finset.le_sup (f := id) ht))⟩
  calc ∑ t ∈ A, (ρ ^ t) ^ 2 = ∑ t ∈ A, (ρ ^ 2) ^ t := Finset.sum_congr rfl fun t _ => by ring
    _ ≤ ∑ t ∈ Finset.range M, (ρ ^ 2) ^ t := Finset.sum_le_sum_of_subset_of_nonneg hM fun t _ _ => by positivity
    _ ≤ 1 / (1 - ρ ^ 2) := by
        simpa using geom_sum_Ico_le_of_lt_one (x := ρ ^ 2) (m := 0) (n := M) (sq_nonneg ρ) hq1

/-- **A DECAYING BAND READS ITS PAST.** The other items, at ages `A`, carry weights `ρ^t` and random grid codes: the mean
squared crosstalk on a code's read is at most `1/(N (1 - ρ²))`, so the item `D` back (signal `ρ^(2D)`) reads with
signal at least `N (1 - ρ²) ρ^(2D)` times that crosstalk. -/
theorem band_snr {c : Fin N → ℂ} (hc : IsCode c) (hN : 0 < N) {m : ℕ} (hm : 2 ≤ m) {ρ : ℝ} (hρ0 : 0 < ρ)
    (hρ1 : ρ < 1) (A : Finset ℕ) (D : ℕ) :
    meanCrosstalk m c (fun t : A => (ρ : ℂ) ^ (t : ℕ)) ≤ 1 / (N * (1 - ρ ^ 2)) ∧
      N * (1 - ρ ^ 2) * (ρ ^ D) ^ 2 * meanCrosstalk m c (fun t : A => (ρ : ℂ) ^ (t : ℕ)) ≤ (ρ ^ D) ^ 2 := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hq : 0 < 1 - ρ ^ 2 := by nlinarith
  have h1 : meanCrosstalk m c (fun t : A => (ρ : ℂ) ^ (t : ℕ)) ≤ 1 / (N * (1 - ρ ^ 2)) := by
    rw [random_crosstalk_mean hc hN hm]
    have hw : ∑ t : A, ‖(ρ : ℂ) ^ (t : ℕ)‖ ^ 2 = ∑ t ∈ A, (ρ ^ t) ^ 2 := by
      rw [← Finset.sum_coe_sort A]; exact Finset.sum_congr rfl fun t _ => by rw [norm_pow, Complex.norm_of_nonneg hρ0.le]
    have hb := band_weights_le hρ0.le hρ1 A
    rw [hw, div_le_div_iff₀ hNr (by positivity)]; rw [le_div_iff₀ hq] at hb; nlinarith
  refine ⟨h1, ?_⟩
  calc N * (1 - ρ ^ 2) * (ρ ^ D) ^ 2 * meanCrosstalk m c (fun t : A => (ρ : ℂ) ^ (t : ℕ))
      ≤ N * (1 - ρ ^ 2) * (ρ ^ D) ^ 2 * (1 / (N * (1 - ρ ^ 2))) := mul_le_mul_of_nonneg_left h1 (by positivity)
    _ = (ρ ^ D) ^ 2 := by field_simp

/-- **THE READABLE DEPTH.** The band's ratio bound `N (1 - ρ²) ρ^(2D)` is at least `σ` exactly when
`D ≤ log (N (1 - ρ²)/σ)/(2 log (1/ρ))`; as `log (N (1 - ρ²)/σ) = log N + log ((1 - ρ²)/σ)`, each doubling of the
bells adds `log 2/(2 log (1/ρ))` to the depth. -/
theorem band_depth_iff {ρ σ : ℝ} (hρ0 : 0 < ρ) (hρ1 : ρ < 1) (hσ : 0 < σ) (hN : 0 < N) (D : ℕ) :
    σ ≤ N * (1 - ρ ^ 2) * (ρ ^ D) ^ 2 ↔ (D : ℝ) ≤ Real.log (N * (1 - ρ ^ 2) / σ) / (2 * Real.log (1 / ρ)) := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hq : 0 < 1 - ρ ^ 2 := by nlinarith
  have hL : 0 < Real.log (1 / ρ) := Real.log_pos (one_lt_one_div hρ0 hρ1)
  have hM : 0 < (N : ℝ) * (1 - ρ ^ 2) := mul_pos hNr hq
  have hP : 0 < (ρ ^ D) ^ 2 := by positivity
  rw [le_div_iff₀ (by positivity), ← Real.log_le_log_iff hσ (mul_pos hM hP), Real.log_mul hM.ne' hP.ne',
    Real.log_pow, Real.log_pow, Real.log_div hM.ne' hσ.ne', one_div, Real.log_inv]
  push_cast
  constructor <;> intro h <;> linarith

/-- **THE READABLE DEPTH, ON THE CROSSTALK.** At a fixed rate `ρ`, the item at any depth
`D ≤ log (N (1 - ρ²)/σ)/(2 log (1/ρ))` reads with signal `ρ^(2D)` at least `σ` times the band's mean squared
crosstalk (`band_depth_iff` with `band_snr`). -/
theorem band_readable {c : Fin N → ℂ} (hc : IsCode c) (hN : 0 < N) {m : ℕ} (hm : 2 ≤ m) {ρ σ : ℝ} (hρ0 : 0 < ρ)
    (hρ1 : ρ < 1) (hσ : 0 < σ) (A : Finset ℕ) {D : ℕ}
    (hD : (D : ℝ) ≤ Real.log (N * (1 - ρ ^ 2) / σ) / (2 * Real.log (1 / ρ))) :
    σ * meanCrosstalk m c (fun t : A => (ρ : ℂ) ^ (t : ℕ)) ≤ (ρ ^ D) ^ 2 := by
  have h0 : 0 ≤ meanCrosstalk m c (fun t : A => (ρ : ℂ) ^ (t : ℕ)) := by unfold meanCrosstalk; positivity
  exact (mul_le_mul_of_nonneg_right ((band_depth_iff hρ0 hρ1 hσ hN D).mpr hD) h0).trans
    (band_snr hc hN hm hρ0 hρ1 A D).2

/-- **A RATE TUNED TO THE DEPTH: REACH LINEAR IN N.** With the rate set by `ρ² = D/(D + 1)`, the item `D` back reads
with signal at least `N/(e (D + 1))` times the band's mean squared crosstalk, so at ratio `σ` whenever
`e σ (D + 1) ≤ N`: a fixed rate reaches `log N` (`band_readable`), a rate tuned to the depth about `N/(e σ)`. -/
theorem band_tuned {c : Fin N → ℂ} (hc : IsCode c) (hN : 0 < N) {m : ℕ} (hm : 2 ≤ m) {ρ σ : ℝ} (hρ0 : 0 < ρ)
    {D : ℕ} (hρ : ρ ^ 2 = D / (D + 1)) (A : Finset ℕ) (hσ : Real.exp 1 * σ * (D + 1) ≤ N) :
    σ * meanCrosstalk m c (fun t : A => (ρ : ℂ) ^ (t : ℕ)) ≤ (ρ ^ D) ^ 2 := by
  have hD1 : (0 : ℝ) < D + 1 := by positivity
  have hρ1 : ρ < 1 := by
    have : ρ ^ 2 < 1 := by rw [hρ, div_lt_one hD1]; linarith
    nlinarith
  have hq : Real.exp (-1) ≤ (ρ ^ D) ^ 2 := by
    rw [show (ρ ^ D) ^ 2 = (ρ ^ 2) ^ D by ring, hρ]
    rcases Nat.eq_zero_or_pos D with h | h
    · subst h; simp [Real.exp_le_one_iff]
    · have hpos : (0 : ℝ) < D / (D + 1) := by positivity
      have hDr : (0 : ℝ) < D := by exact_mod_cast h
      have hlog := Real.one_sub_inv_le_log_of_pos hpos
      rw [inv_div] at hlog
      have h3 : (D : ℝ) * (1 - (D + 1) / D) = -1 := by field_simp; ring
      have h2 : (-1 : ℝ) ≤ D * Real.log (D / (D + 1)) := by nlinarith
      calc Real.exp (-1) ≤ Real.exp (D * Real.log (D / (D + 1))) := Real.exp_le_exp.mpr h2
        _ = ((D : ℝ) / (D + 1)) ^ D := by rw [← Real.log_pow, Real.exp_log (pow_pos hpos D)]
  have hb : σ ≤ N * (1 - ρ ^ 2) * (ρ ^ D) ^ 2 := by
    have h1 : 1 - ρ ^ 2 = 1 / (D + 1) := by rw [hρ]; field_simp; ring
    have he : 0 < Real.exp 1 := Real.exp_pos 1
    calc σ ≤ N / (Real.exp 1 * (D + 1)) := by rw [le_div_iff₀ (by positivity)]; linarith
      _ = N * (1 - ρ ^ 2) * Real.exp (-1) := by rw [h1, Real.exp_neg]; field_simp
      _ ≤ N * (1 - ρ ^ 2) * (ρ ^ D) ^ 2 := mul_le_mul_of_nonneg_left hq (by rw [h1]; positivity)
  have h0 : 0 ≤ meanCrosstalk m c (fun t : A => (ρ : ℂ) ^ (t : ℕ)) := by unfold meanCrosstalk; positivity
  exact (mul_le_mul_of_nonneg_right hb h0).trans (band_snr hc hN hm hρ0 hρ1 A D).2

/-- **THE POWER-LAW CONTRAST.** Weights `(t + 1)^(-a)`: the squared weights are summable iff `a > 1/2`, and for
`a ≤ 1/2` their partial sums grow without bound (the p-series route of PowerLawMemoryHorizon's
`powerLaw_memoryHorizon_tendsto_atTop`, for the squared kernel); with random codes the mean squared crosstalk on a
read is that sum over N (`random_crosstalk_mean`), so it grows without bound as the history grows
(`powerLaw_meanCrosstalk`). -/
theorem powerLaw_crosstalk (a : ℝ) :
    (Summable (fun t : ℕ => (((t : ℝ) + 1) ^ (-a)) ^ 2) ↔ 1 / 2 < a) ∧
      (a ≤ 1 / 2 → Tendsto (fun H => ∑ t ∈ range H, (((t : ℝ) + 1) ^ (-a)) ^ 2) atTop atTop) := by
  have hsq : (fun t : ℕ => (((t : ℝ) + 1) ^ (-a)) ^ 2) = fun t : ℕ => 1 / |(t : ℝ) + 1| ^ (2 * a) := by
    funext t; have ht : (0 : ℝ) < (t : ℝ) + 1 := by positivity
    rw [abs_of_pos ht, ← Real.rpow_natCast, ← Real.rpow_mul ht.le, one_div, ← Real.rpow_neg ht.le]
    congr 1; push_cast; ring
  have hs : Summable (fun t : ℕ => (((t : ℝ) + 1) ^ (-a)) ^ 2) ↔ 1 / 2 < a := by
    rw [hsq, Real.summable_one_div_nat_add_rpow 1 (2 * a)]; constructor <;> intro h <;> linarith
  refine ⟨hs, fun ha => ?_⟩
  have hns : ¬ Summable (fun t : ℕ => (((t : ℝ) + 1) ^ (-a)) ^ 2) := by rw [hs]; exact not_lt.mpr ha
  exact (not_summable_iff_tendsto_nat_atTop_of_nonneg fun t => sq_nonneg _).mp hns

/-- **THE POWER-LAW CONTRAST, ON THE CROSSTALK.** The history `t = 0, ..., H - 1` at weights `(t + 1)^(-a)`, each item
with its own random grid code: for `a > 1/2` the mean squared crosstalk on a read stays at most
`(∑' t, ((t + 1)^(-a))²)/N` whatever `H`; for `a ≤ 1/2` it grows without bound in `H`. -/
theorem powerLaw_meanCrosstalk {c : Fin N → ℂ} (hc : IsCode c) (hN : 0 < N) {m : ℕ} (hm : 2 ≤ m) (a : ℝ) :
    (1 / 2 < a → ∀ H : ℕ, meanCrosstalk m c (fun t : Fin H => (((((t : ℕ) : ℝ) + 1) ^ (-a) : ℝ) : ℂ))
        ≤ (∑' t : ℕ, (((t : ℝ) + 1) ^ (-a)) ^ 2) / N) ∧
      (a ≤ 1 / 2 → Tendsto (fun H : ℕ => meanCrosstalk m c
        (fun t : Fin H => (((((t : ℕ) : ℝ) + 1) ^ (-a) : ℝ) : ℂ))) atTop atTop) := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have h : ∀ H : ℕ, meanCrosstalk m c (fun t : Fin H => (((((t : ℕ) : ℝ) + 1) ^ (-a) : ℝ) : ℂ))
      = (∑ t ∈ range H, (((t : ℝ) + 1) ^ (-a)) ^ 2) / N := fun H => by
    rw [random_crosstalk_mean hc hN hm,
      Fin.sum_univ_eq_sum_range (fun t => ‖((((t : ℝ) + 1) ^ (-a) : ℝ) : ℂ)‖ ^ 2) H]
    congr 1; exact Finset.sum_congr rfl fun t _ => by rw [Complex.norm_of_nonneg (by positivity)]
  simp_rw [h]
  refine ⟨fun ha H => div_le_div_of_nonneg_right ?_ hNr.le,
    fun ha => ((powerLaw_crosstalk a).2 ha).atTop_div_const hNr⟩
  exact ((powerLaw_crosstalk a).1.mpr ha).sum_le_tsum _ fun t _ => sq_nonneg _

/-! ## Bounded theorem-graph surface -/

def node_fourier_exact_recall : NodeMeta :=
  { decl := ``fourier_exact_recall, rung := 0, kind := .proven, root := .mathematics,
    title := "N BELLS HOLD N ITEMS WITH NO CROSSTALK: with Fourier phase codes the matched read of any superposition returns every stored item's weight exactly (the per-slot bank, one bell per item, is the same law in the standard basis: perslot_exact_recall)",
    paper := "PhasorSuperposition.lean; AddressedBank; DESIGN 11.93, 11.192",
    imports := ["linear superposition: a strike adds a phasor (model; the as-built bells relax toward a target at a soft ceiling)",
      "a read is a matched filter on the item's code (model; the organism's rows are learned linear reads)"] }

def node_welch_max : NodeMeta :=
  { decl := ``welch_max, rung := 0, kind := .proven, root := .mathematics,
    title := "THE CEILING (complex Welch): among K > 1 phase codes on N bells some pair overlaps by at least (K - N)/(N(K - 1)) in squared modulus, so beyond N items the pairwise overlaps cannot all vanish",
    paper := "PhasorSuperposition.lean; ContextCapacity (real Welch), AddressedBank; DESIGN 11.192" }

def node_random_crosstalk_mean : NodeMeta :=
  { decl := ``random_crosstalk_mean, rung := 0, kind := .proven, root := .mathematics,
    title := "RANDOM PHASE CODES CROSS-TALK 1/N PER PAIR: with independent uniform m-phase codes for the other items, the mean squared crosstalk on a read is exactly the sum of their squared weights over N",
    paper := "PhasorSuperposition.lean; ContextCapacity; DESIGN 11.192",
    imports := ["codes drawn independently and uniformly from a finite m-phase grid (model)",
      "linear superposition and a matched-filter read (model)"] }

def node_random_read_mean : NodeMeta :=
  { decl := ``random_read_mean, rung := 0, kind := .proven, root := .mathematics,
    title := "THE MATCHED READ GAINS N AGAINST PHASE-RANDOM NOISE: averaged over independent grid phases on every bell, a code's read sees exactly 1/N of the bells' mean noise power (not for every noise: aligned noise is read in full, noise_aligned)",
    paper := "PhasorSuperposition.lean; MemoryBudget, ThermalReading; DESIGN 11.192",
    imports := ["noise with independent uniform phases on a finite grid and arbitrary amplitudes (model)"] }

def node_band_tuned : NodeMeta :=
  { decl := ``band_tuned, rung := 0, kind := .proven, root := .mathematics,
    title := "A RATE TUNED TO THE DEPTH GIVES A REACH LINEAR IN N: weights rho^age with rho^2 = D/(D + 1) and random phase codes on N bells read the item D back with signal at least sigma times the mean squared crosstalk whenever e sigma (D + 1) <= N (at a fixed rate the reach is log N: band_readable)",
    paper := "PhasorSuperposition.lean; PowerLawMemoryHorizon (geometric bound), BankReadingHorizon; DESIGN 11.192",
    imports := ["one strike per presentation, the item t back at weight rho^t (model; no cap, no blending)",
      "codes drawn independently and uniformly from a finite m-phase grid (model)"] }

def node_powerLaw_meanCrosstalk : NodeMeta :=
  { decl := ``powerLaw_meanCrosstalk, rung := 0, kind := .proven, root := .mathematics,
    title := "THE POWER-LAW CONTRAST: a history at weights (t + 1)^(-a), each item with its own random phase code, keeps the mean squared crosstalk on a read bounded in the history's length for a > 1/2 and makes it grow without bound for a <= 1/2",
    paper := "PhasorSuperposition.lean; PowerLawMemoryHorizon (divergent horizon), BankReadingHorizon (critical exponent 1/2); DESIGN 11.192",
    imports := ["codes drawn independently and uniformly from a finite m-phase grid (model)",
      "linear superposition and a matched-filter read (model)"] }

end Foundation.Rung0.PhasorSuperposition
