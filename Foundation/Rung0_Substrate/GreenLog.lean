/-
Rung 0 (substrate) — THE GREEN-LOG LEMMA: the 2D lattice symbol has a quadratic zero comparable
to the continuum `|k|²`, which reduces the discrete-Green log-asymptotics to the classical
continuum integral (kernel).

TARGET (the paper-level lemma, stated in full in `docs/GREEN_LOG_LEMMA_2026-07-08.md`): the 2D
lattice Green-function difference
    G_Λ(0) − G_Λ(x)  =  (1/2π)·ln|x|  +  κ  +  o(1),      κ = (2γ + ln 8)/(4π)
(the McCrea–Whipple / Duffin / Fukai–Uchiyama constant). It is the SINGLE missing analytic input for
BOTH consumers in-tree:
  (a) the explicit McBryan–Spencer exponent — back-substituting the optimal Green profile,
      `|⟨e^{i(θ₀−θ_x)}⟩| ≤ exp(−[G(0)−G(x)]/K) = |x|^{−1/(2πK)}` (`McBryanSpencer.lean`, §1.6); and
  (b) H2, the Gaussian spin-wave two-point function `⟨e^{i(θ₀−θ_x)}⟩_Gauss = exp(−[G(0)−G(x)]/K)`,
      via `qlro_amplitude` (`VortexMarginality.lean:175`) with `Var(θ₀−θ_x) = (2/K)[G(0)−G(x)]`.
Both consumers invoke the SAME lattice Green function of `(−Δ)⁻¹`; the lemma is UPSTREAM of any spin
model (no cosine-XY / Villain / Coulomb-gas scope attaches to it — anti same-object trap).

THE ROUTE (honest scoping — mathlib has NO discrete lattice Green's function, NO discrete Laplacian
inverse, NO lattice-asymptotics machinery; see `docs/GREEN_LOG_LEMMA_2026-07-08.md §1`). The Fourier
representation on the torus is the finite sum
    G_Λ(0) − G_Λ(x)  =  (1/|Λ|)·Σ_{k≠0} (1 − cos(k·x)) / λ(k),     λ(k) = 4 − 2cos k₁ − 2cos k₂,
with `λ` the lattice Laplacian symbol. The log comes from the `k→0` QUADRATIC ZERO of `λ`: near the
origin `λ(k) = |k|² + O(|k|⁴)`, so the integrand `~ (1−cos(k·x))/|k|²`, whose 2D integral is
`(1/2π)ln|x| + O(1)` (the classical continuum computation — the `2π` is the angular measure over
`(2π)²`).

WHAT KERNELIZES HERE (the lattice-specific reduction; `K` / model NOWHERE — pure discrete analysis):
  (1) `latticeSymbol_nonneg` / `latticeSymbol_pos` — `λ(k) ≥ 0`, and `> 0` off the zero mode.
  (2) `latticeSymbol_le_normSq` — the UPPER pinch `λ(k) ≤ k₁² + k₂²` (from `1 − x²/2 ≤ cos x`). This
      is the MS-load-bearing half: `λ ≤ |k|²` ⇒ each Green mode `(1−cos)/λ ≥ (1−cos)/|k|²`, so
      `G(0)−G(x) ≥ Σ (1−cos)/|k|²`, whose leading `(1/2π)ln|x|` (classical) gives the MS power law
      with the EXACT exponent constant `1/(2πK)`.
  (3) `latticeSymbol_ge` — the LOWER pinch `(4/π²)(k₁²+k₂²) ≤ λ(k)` on the Brillouin zone
      `|kᵢ| ≤ π` (from `cos x ≤ 1 − (2/π²)x²`, mathlib `cos_le_one_sub_mul_cos_sq`). Stated
      division-free as `4(k₁²+k₂²) ≤ π²·λ(k)`.
  (4) `greenDiff` (spectral def) + `greenDiff_nonneg` — the finite Fourier-mode sum, and `G(0) ≥ G(x)`
      (the Green function is maximal at the origin).
  (5) `greenDiff_ge_continuum` / `greenDiff_le_continuum` — the mode-by-mode SANDWICH
      `Σ (1−cos)/|k|²  ≤  greenDiff  ≤  (π²/4)·Σ (1−cos)/|k|²`.
      The kernel thus OWNS the whole lattice→continuum reduction; the two-sided LOG bound is this
      sandwich composed with the classical continuum log-integral.

WHAT STAYS PAPER-LEVEL (the CARRIED remainder, `docs/GREEN_LOG_LEMMA_2026-07-08.md §5`): the continuum
integral `∫_{[−π,π]²} (1−cos(k·x))/|k|² d²k/(2π)² = (1/2π)ln|x| + O(1)` (the log itself and its
`1/2π` constant), and the exact lattice constant `κ = (2γ+ln 8)/(4π)`. These are the classical
discrete-potential-theory asymptotics (McCrea–Whipple 1940; Duffin 1953; Spitzer 1964;
Fukai–Uchiyama 1996 / Lawler–Limic) — a genuine mathlib gap (2D lattice-Green log-asymptotics are
unformalized), NOT a value question. The finite-volume spectral IDENTITY
`G_Λ(0)−G_Λ(x) = (1/|Λ|)Σ(1−cos)/λ` (that `greenDiff` equals the grounded-Laplacian-inverse
difference) is likewise carried: `greenDiff` is DEFINED as the spectral sum; identifying it with
`(−Δ)⁻¹` needs the grounded-Laplacian spectral decomposition (not in mathlib; `GroundedLaplacian.lean`
supplies the grounded quadratic form but not its inverse).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0

open Real Foundation.Meta

/-- **THE 2D LATTICE LAPLACIAN SYMBOL** `λ(k₁,k₂) = 2(1−cos k₁) + 2(1−cos k₂) = 4 − 2cos k₁ − 2cos k₂`.
The Fourier symbol of the degree-4 nearest-neighbour graph Laplacian `−Δ` on `ℤ²`; its inverse is the
lattice Green function. The `k→0` quadratic zero of `λ` (this `= |k|² + O(|k|⁴)`) is the source of the
2D log in `G(0)−G(x)`. -/
noncomputable def latticeSymbol (k₁ k₂ : ℝ) : ℝ := 2 * (1 - Real.cos k₁) + 2 * (1 - Real.cos k₂)

/-- **SYMBOL NONNEGATIVITY** (kernel) — `0 ≤ λ(k)`. Immediate from `cos ≤ 1`: the lattice Laplacian
is positive-semidefinite (each `2(1−cos kᵢ) ≥ 0`). -/
theorem latticeSymbol_nonneg (k₁ k₂ : ℝ) : 0 ≤ latticeSymbol k₁ k₂ := by
  unfold latticeSymbol
  have h1 := Real.cos_le_one k₁
  have h2 := Real.cos_le_one k₂
  linarith

/-- **SYMBOL POSITIVITY OFF THE ZERO MODE** (kernel) — `0 < λ(k)` whenever `k` is a nonzero momentum,
i.e. `cos k₁ < 1 ∨ cos k₂ < 1`. This is exactly the "`k ≠ 0`" condition under which the Green summand
`(1−cos(k·x))/λ(k)` is well-defined; the zero mode `cos k₁ = cos k₂ = 1` is the removed constant
(the grounding). -/
theorem latticeSymbol_pos {k₁ k₂ : ℝ} (h : Real.cos k₁ < 1 ∨ Real.cos k₂ < 1) :
    0 < latticeSymbol k₁ k₂ := by
  unfold latticeSymbol
  have h1 := Real.cos_le_one k₁
  have h2 := Real.cos_le_one k₂
  rcases h with h | h <;> linarith

/-- **THE UPPER PINCH** (kernel; the MS-load-bearing half) — `λ(k) ≤ k₁² + k₂² = ‖k‖²`. The lattice
symbol is DOMINATED by the continuum symbol everywhere, from `1 − x²/2 ≤ cos x`
(mathlib `Real.one_sub_sq_div_two_le_cos`), i.e. `2(1−cos x) ≤ x²`. Consequence: `1/λ ≥ 1/‖k‖²`, so
each Green mode `(1−cos(k·x))/λ(k) ≥ (1−cos(k·x))/‖k‖²`, whence `G(0)−G(x) ≥ Σ(1−cos)/‖k‖²`, whose
classical leading asymptotic `(1/2π)ln|x|` yields the McBryan–Spencer power-law upper bound
`|x|^{−1/(2πK)}` with the EXACT exponent constant. `K` / model NOWHERE. -/
theorem latticeSymbol_le_normSq (k₁ k₂ : ℝ) :
    latticeSymbol k₁ k₂ ≤ k₁ ^ 2 + k₂ ^ 2 := by
  have h1 : 1 - k₁ ^ 2 / 2 ≤ Real.cos k₁ := Real.one_sub_sq_div_two_le_cos
  have h2 : 1 - k₂ ^ 2 / 2 ≤ Real.cos k₂ := Real.one_sub_sq_div_two_le_cos
  unfold latticeSymbol
  linarith

/-- **THE LOWER PINCH** (kernel; the H2 half) — on the Brillouin zone `|k₁| ≤ π`, `|k₂| ≤ π`,
`4(k₁² + k₂²) ≤ π²·λ(k)`, i.e. `λ(k) ≥ (4/π²)‖k‖²`. The lattice symbol is BOUNDED BELOW by a constant
multiple of the continuum symbol (Jordan-type, from `cos x ≤ 1 − (2/π²)x²` on `|x| ≤ π`, mathlib
`Real.cos_le_one_sub_mul_cos_sq`). Consequence: `1/λ ≤ (π²/4)/‖k‖²`, so `G(0)−G(x) ≤ (π²/4)Σ(1−cos)/‖k‖²`
— the upper half of the two-sided log sandwich. Together with the upper pinch this certifies that `λ`
has a NONDEGENERATE quadratic zero comparable to `|k|²` (`(4/π²)‖k‖² ≤ λ ≤ ‖k‖²`), which is the whole
reason `G(0)−G(x)` grows logarithmically. -/
theorem latticeSymbol_ge {k₁ k₂ : ℝ} (h1 : |k₁| ≤ π) (h2 : |k₂| ≤ π) :
    4 * (k₁ ^ 2 + k₂ ^ 2) ≤ π ^ 2 * latticeSymbol k₁ k₂ := by
  -- per-coordinate: `2 t² ≤ π²(1 − cos t)` on `|t| ≤ π`, division-cleared from `cos_le_one_sub_mul_cos_sq`
  have key : ∀ t : ℝ, |t| ≤ π → 2 * t ^ 2 ≤ π ^ 2 * (1 - Real.cos t) := by
    intro t ht
    have hc : Real.cos t ≤ 1 - 2 / π ^ 2 * t ^ 2 := Real.cos_le_one_sub_mul_cos_sq ht
    have hπ2 : (0 : ℝ) < π ^ 2 := by positivity
    have hπ0 : (π : ℝ) ^ 2 ≠ 0 := ne_of_gt hπ2
    have hstep : 2 / π ^ 2 * t ^ 2 ≤ 1 - Real.cos t := by linarith
    have hmul := mul_le_mul_of_nonneg_left hstep hπ2.le
    have hcancel : π ^ 2 * (2 / π ^ 2 * t ^ 2) = 2 * t ^ 2 := by
      rw [show (2 : ℝ) / π ^ 2 * t ^ 2 = 2 * t ^ 2 / π ^ 2 by ring, ← mul_div_assoc,
          mul_div_cancel_left₀ _ hπ0]
    linarith [hmul, hcancel]
  have K1 := key k₁ h1
  have K2 := key k₂ h2
  unfold latticeSymbol
  have expand : π ^ 2 * (2 * (1 - Real.cos k₁) + 2 * (1 - Real.cos k₂))
      = 2 * (π ^ 2 * (1 - Real.cos k₁)) + 2 * (π ^ 2 * (1 - Real.cos k₂)) := by ring
  rw [expand]
  linarith

/-- **THE FINITE-VOLUME GREEN DIFFERENCE** `G_Λ(0) − G_Λ(x)` (spectral representation) — the sum over a
finite set `S` of nonzero lattice momenta `κ i = ((κ i).1, (κ i).2)` of the Green modes
`(1 − cos(κ·x)) / λ(κ)`. On the torus `(ℤ/L)²`, `S = {0,…,L−1}² ∖ {0}`, `κ(n) = (2π/L)n`, and the
physical Green difference is `(1/|Λ|)·greenDiff` — the volume normalization `1/|Λ| > 0` is a positive
scalar that preserves every inequality below, so it is elided here. (That `greenDiff` equals the actual
`(−Δ)⁻¹` difference is the carried Fourier-inversion identity; `greenDiff` is DEFINED as the spectral
sum — see the file header.) -/
noncomputable def greenDiff {ι : Type*} (S : Finset ι) (κ : ι → ℝ × ℝ) (x : ℝ × ℝ) : ℝ :=
  ∑ i ∈ S, (1 - Real.cos ((κ i).1 * x.1 + (κ i).2 * x.2)) / latticeSymbol (κ i).1 (κ i).2

/-- **GREEN DIFFERENCE NONNEGATIVITY** (kernel) — `0 ≤ G_Λ(0) − G_Λ(x)`, i.e. the lattice Green
function is MAXIMAL at the origin. A finite sum of nonnegative modes: `1 − cos(κ·x) ≥ 0` and
`λ(κ) > 0` off the zero mode (`hs`). -/
theorem greenDiff_nonneg {ι : Type*} (S : Finset ι) (κ : ι → ℝ × ℝ) (x : ℝ × ℝ)
    (hs : ∀ i ∈ S, 0 < latticeSymbol (κ i).1 (κ i).2) :
    0 ≤ greenDiff S κ x := by
  unfold greenDiff
  apply Finset.sum_nonneg
  intro i hi
  apply div_nonneg
  · linarith [Real.cos_le_one ((κ i).1 * x.1 + (κ i).2 * x.2)]
  · exact (hs i hi).le

/-- **THE PER-MODE LOWER COMPARISON** (kernel) — each lattice Green mode DOMINATES the continuum mode:
`(1 − cos t)/‖k‖² ≤ (1 − cos t)/λ(k)` (from the upper pinch `λ ≤ ‖k‖²`, dividing a nonnegative
numerator by the smaller positive denominator). Summed, this is `greenDiff_ge_continuum`. -/
theorem greenMode_ge_continuum {k₁ k₂ t : ℝ} (hpos : 0 < latticeSymbol k₁ k₂) :
    (1 - Real.cos t) / (k₁ ^ 2 + k₂ ^ 2) ≤ (1 - Real.cos t) / latticeSymbol k₁ k₂ := by
  have hN : 0 ≤ 1 - Real.cos t := by linarith [Real.cos_le_one t]
  have hle : latticeSymbol k₁ k₂ ≤ k₁ ^ 2 + k₂ ^ 2 := latticeSymbol_le_normSq k₁ k₂
  exact div_le_div_of_nonneg_left hN hpos hle

/-- **THE PER-MODE UPPER COMPARISON** (kernel) — each lattice Green mode is BOUNDED by `π²/4` times the
continuum mode: `(1 − cos t)/λ(k) ≤ (π²/4)·(1 − cos t)/‖k‖²` (from the lower pinch
`4‖k‖² ≤ π²λ`). Summed, this is `greenDiff_le_continuum`. -/
theorem greenMode_le_continuum {k₁ k₂ t : ℝ} (hs : 0 < latticeSymbol k₁ k₂)
    (h1 : |k₁| ≤ π) (h2 : |k₂| ≤ π) (hq : 0 < k₁ ^ 2 + k₂ ^ 2) :
    (1 - Real.cos t) / latticeSymbol k₁ k₂
      ≤ π ^ 2 / 4 * ((1 - Real.cos t) / (k₁ ^ 2 + k₂ ^ 2)) := by
  have hN : 0 ≤ 1 - Real.cos t := by linarith [Real.cos_le_one t]
  have hlow : 4 * (k₁ ^ 2 + k₂ ^ 2) ≤ π ^ 2 * latticeSymbol k₁ k₂ := latticeSymbol_ge h1 h2
  have hrhs : π ^ 2 / 4 * ((1 - Real.cos t) / (k₁ ^ 2 + k₂ ^ 2))
      = (π ^ 2 * (1 - Real.cos t)) / (4 * (k₁ ^ 2 + k₂ ^ 2)) := div_mul_div_comm _ _ _ _
  rw [hrhs, div_le_div_iff₀ hs (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_left hlow hN]

/-- **LATTICE ≥ CONTINUUM (summed)** (kernel; MS discharge, lower) — the finite-volume Green difference
DOMINATES the continuum-symbol sum mode-by-mode:
`Σ (1 − cos(κ·x))/‖κ‖²  ≤  greenDiff`.
The continuum sum's classical asymptotic `Σ (1−cos)/‖k‖² ~ (1/2π)ln|x|` (paper-level) then delivers
`G(0)−G(x) ≥ (1/2π)ln|x| − O(1)`, which is exactly the input MS needs to convert its bond-sum bound
into the power law `|⟨e^{i(θ₀−θ_x)}⟩| ≤ |x|^{−1/(2πK)}` with the EXACT exponent constant. Rides
`greenMode_ge_continuum` (the upper pinch). `K` / model NOWHERE. -/
theorem greenDiff_ge_continuum {ι : Type*} (S : Finset ι) (κ : ι → ℝ × ℝ) (x : ℝ × ℝ)
    (hs : ∀ i ∈ S, 0 < latticeSymbol (κ i).1 (κ i).2) :
    (∑ i ∈ S, (1 - Real.cos ((κ i).1 * x.1 + (κ i).2 * x.2)) / ((κ i).1 ^ 2 + (κ i).2 ^ 2))
      ≤ greenDiff S κ x := by
  unfold greenDiff
  apply Finset.sum_le_sum
  intro i hi
  exact greenMode_ge_continuum (hs i hi)

/-- **LATTICE ≤ (π²/4)·CONTINUUM (summed)** (kernel; H2 direction, upper) — the finite-volume Green
difference is BOUNDED by `π²/4` times the continuum-symbol sum, on the Brillouin zone:
`greenDiff  ≤  (π²/4)·Σ (1 − cos(κ·x))/‖κ‖²`.
Combined with `greenDiff_ge_continuum` this is the two-sided SANDWICH
`Σ(1−cos)/‖k‖² ≤ greenDiff ≤ (π²/4)Σ(1−cos)/‖k‖²`; composing with the classical continuum log
`Σ(1−cos)/‖k‖² ~ (1/2π)ln|x|` gives the two-sided log bound
`(1/2π)ln|x| − C ≤ G(0)−G(x) ≤ (π/8)ln|x| + C` (explicit, non-matching constants — the EXACT matching
`1/2π` on both sides is the paper-level full asymptotic). Rides `greenMode_le_continuum` (the lower
pinch). `K` / model NOWHERE. -/
theorem greenDiff_le_continuum {ι : Type*} (S : Finset ι) (κ : ι → ℝ × ℝ) (x : ℝ × ℝ)
    (hs : ∀ i ∈ S, 0 < latticeSymbol (κ i).1 (κ i).2)
    (hbz1 : ∀ i ∈ S, |(κ i).1| ≤ π) (hbz2 : ∀ i ∈ S, |(κ i).2| ≤ π)
    (hq : ∀ i ∈ S, 0 < (κ i).1 ^ 2 + (κ i).2 ^ 2) :
    greenDiff S κ x
      ≤ π ^ 2 / 4
        * ∑ i ∈ S, (1 - Real.cos ((κ i).1 * x.1 + (κ i).2 * x.2)) / ((κ i).1 ^ 2 + (κ i).2 ^ 2) := by
  unfold greenDiff
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  exact greenMode_le_continuum (hs i hi) (hbz1 i hi) (hbz2 i hi) (hq i hi)

/-! ### Node records (Green-log lemma; Rung 0) -/

/-- Lattice symbol nonnegativity node. -/
def node_latticeSymbol_nonneg : NodeMeta :=
  { decl := ``latticeSymbol_nonneg, rung := 0, kind := .proven, root := .mathematics,
    title := "2D lattice Laplacian symbol λ(k)=4−2cos k₁−2cos k₂ ≥ 0 (positive-semidefinite; cos ≤ 1) — the symbol whose inverse is the lattice Green function; K/model NOWHERE",
    paper := "foundation/docs/GREEN_LOG_LEMMA_2026-07-08.md §2; mathlib Real.cos_le_one" }

/-- Lattice symbol positivity off the zero mode node. -/
def node_latticeSymbol_pos : NodeMeta :=
  { decl := ``latticeSymbol_pos, rung := 0, kind := .proven, root := .mathematics,
    title := "2D lattice symbol λ(k) > 0 off the zero mode (cos k₁ < 1 ∨ cos k₂ < 1) — the 'k ≠ 0' condition under which the Green summand (1−cos(k·x))/λ(k) is well-defined; the removed constant/zero mode is the grounding; K/model NOWHERE",
    paper := "foundation/docs/GREEN_LOG_LEMMA_2026-07-08.md §2; mathlib Real.cos_le_one" }

/-- Upper pinch node — λ(k) ≤ ‖k‖² (the MS-load-bearing half). -/
def node_latticeSymbol_le_normSq : NodeMeta :=
  { decl := ``latticeSymbol_le_normSq, rung := 0, kind := .proven, root := .mathematics,
    title := "GREEN-LOG upper pinch: λ(k) ≤ k₁²+k₂² = ‖k‖² (from 1−x²/2 ≤ cos x) — the lattice symbol dominated by the continuum symbol; gives 1/λ ≥ 1/‖k‖², so G(0)−G(x) ≥ Σ(1−cos)/‖k‖², whose classical (1/2π)ln|x| leading term yields the McBryan–Spencer power law |x|^{−1/(2πK)} with the EXACT exponent constant. K/model NOWHERE",
    paper := "foundation/docs/GREEN_LOG_LEMMA_2026-07-08.md §2,§3 (MS discharge); mathlib Real.one_sub_sq_div_two_le_cos" }

/-- Lower pinch node — 4‖k‖² ≤ π²λ(k) on the Brillouin zone (the H2 half). -/
def node_latticeSymbol_ge : NodeMeta :=
  { decl := ``latticeSymbol_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "GREEN-LOG lower pinch: 4(k₁²+k₂²) ≤ π²·λ(k) on |kᵢ| ≤ π, i.e. λ(k) ≥ (4/π²)‖k‖² (Jordan-type, from cos x ≤ 1−(2/π²)x²) — the lattice symbol bounded below by a constant multiple of the continuum symbol; certifies the NONDEGENERATE quadratic zero (4/π²)‖k‖² ≤ λ ≤ ‖k‖² that produces the 2D log. K/model NOWHERE",
    paper := "foundation/docs/GREEN_LOG_LEMMA_2026-07-08.md §2; mathlib Real.cos_le_one_sub_mul_cos_sq" }

/-- Green difference nonnegativity node — G(0) ≥ G(x). -/
def node_greenDiff_nonneg : NodeMeta :=
  { decl := ``greenDiff_nonneg, rung := 0, kind := .proven, root := .mathematics,
    title := "GREEN-LOG finite-volume Green difference G_Λ(0)−G_Λ(x) ≥ 0 (spectral Fourier-mode sum Σ_{k≠0}(1−cos(k·x))/λ(k) over a finite mode set) — the lattice Green function is maximal at the origin; a finite sum of nonnegative modes. greenDiff is DEFINED as the spectral sum (the (−Δ)⁻¹ identification is carried). K/model NOWHERE",
    paper := "foundation/docs/GREEN_LOG_LEMMA_2026-07-08.md §2,§5; mathlib Finset.sum_nonneg/div_nonneg" }

/-- Lattice ≥ continuum summed node — the MS-discharge lower bound. -/
def node_greenDiff_ge_continuum : NodeMeta :=
  { decl := ``greenDiff_ge_continuum, rung := 0, kind := .proven, root := .mathematics,
    title := "GREEN-LOG lattice ≥ continuum (summed): Σ(1−cos(κ·x))/‖κ‖² ≤ greenDiff — the finite-volume Green difference dominates the continuum-symbol sum mode-by-mode (rides the upper pinch). Composed with the classical Σ(1−cos)/‖k‖² ~ (1/2π)ln|x| (paper-level), gives G(0)−G(x) ≥ (1/2π)ln|x|−O(1) — the exact input the McBryan–Spencer bound needs for |x|^{−1/(2πK)}. K/model NOWHERE",
    paper := "foundation/docs/GREEN_LOG_LEMMA_2026-07-08.md §3 (MS discharge); rides latticeSymbol_le_normSq; McBryanSpencer.lean §1.6" }

/-- Lattice ≤ (π²/4)·continuum summed node — the H2-direction upper bound (two-sided sandwich). -/
def node_greenDiff_le_continuum : NodeMeta :=
  { decl := ``greenDiff_le_continuum, rung := 0, kind := .proven, root := .mathematics,
    title := "GREEN-LOG lattice ≤ (π²/4)·continuum (summed): greenDiff ≤ (π²/4)Σ(1−cos(κ·x))/‖κ‖² on the Brillouin zone (rides the lower pinch) — with greenDiff_ge_continuum the two-sided sandwich Σ(1−cos)/‖k‖² ≤ greenDiff ≤ (π²/4)Σ(1−cos)/‖k‖²; composed with the classical continuum log gives the two-sided log bound (1/2π)ln|x|−C ≤ G(0)−G(x) ≤ (π/8)ln|x|+C (the EXACT matching 1/2π is paper-level). K/model NOWHERE",
    paper := "foundation/docs/GREEN_LOG_LEMMA_2026-07-08.md §3,§4 (H2 discharge, two-sided); rides latticeSymbol_ge; VortexMarginality.lean:175 (qlro_amplitude)" }

end Foundation.Rung0
