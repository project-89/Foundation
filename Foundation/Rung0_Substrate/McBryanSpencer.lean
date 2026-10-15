/-
Rung 0 (substrate) — THE McBRYAN–SPENCER COMPLEX-TRANSLATION BOUND (kernel).

The finite-volume 2D-XY two-point upper bound of McBryan & Spencer (Commun. Math. Phys. 53, 299,
1977): the "no true long-range order — at most power-law" character of the low-temperature XY phase.
This is the tractable, trap-free half of item-4's transition character — Link C's UPPER bound half
(`docs/MARGINALITY_TRANSITION_LOGIC_2026-07-07.md`, `docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md`).

MODEL SCOPE (say it plainly — anti same-value/wrong-object): everything here is the **cosine XY
model** `H = −K·Σ cos(θ_i−θ_j)` on a FINITE bond set, with the Lebesgue/Haar a-priori product
measure. It is NOT the Villain model, NOT an integer-valued height function, NOT the Coulomb gas. MS
is native to the cosine XY model (duality-free) — that is why it formalizes without a universality
transfer. `K` is a FREE real throughout: **no `2/π` is assumed anywhere.**

Five nodes (all `proven`, blessed-three basis, no sorry):

(1) `mcbryan_spencer_shift_re` — the analyticity identity `Re cos(θ + iφ) = cos θ · cosh φ`. This is
    the whole content of "translate the integration variable into the complex plane": shifting a bond
    angle-difference by `+i·(a_i−a_j)` multiplies the Boltzmann weight's MODULUS by `cosh(a_i−a_j)`.

(2) `mcbryan_spencer_shift_modulus` — the per-bond shifted-weight modulus
    `‖exp(K·cos(θ+iφ))‖ = exp(K·cos θ·cosh φ)` (rides `Complex.norm_exp` + (1)).

(3) `mcbryan_spencer_bond_bound` — the cosh constant-extraction (K ≥ 0):
    `K·cos θ·cosh φ ≤ K·cos θ + K·(cosh φ − 1)`. The gap `K·(1−cos θ)(cosh φ−1) ≥ 0` is where `cos ≤ 1`
    pulls the θ-INDEPENDENT constant out of the integral.

(4) `mcbryan_spencer_pointwise` — the POINTWISE MS core, assembled over a finite bond set:
    `‖exp(K·Σ_E cos(Δθ+iΔa))‖ ≤ exp(K·Σ_E cos Δθ) · exp(K·Σ_E (cosh Δa − 1))` (rides (1),(3)). The
    second factor is θ-independent — the constant that factors out.

(5) `mcbryan_spencer_two_point_bound` — the finite-volume MS BOUND
    `‖(∫ s·w)/Z‖ ≤ exp(−(a₀−a_x) + K·Σ_E (cosh Δa − 1))`, CONDITIONAL on the contour-shift identity
    `∫ s·w = e^{−bdry}·∫ s·w(·+ia)` supplied as a named hypothesis `hshift`. That hypothesis is the one
    genuinely-Cauchy step (analytic continuation of the periodic finite-dim Gibbs integral; STANDARD),
    carried the way `edge_law_pinned` carries its cert-supplied fact. Everything downstream — `|∫|≤∫|·|`,
    `integral_mono`, `integral_mul_const`, normalize by `Z>0` — is proved in-kernel via (4).

HONEST SCOPE: the Green-profile choice `a_j = (1/K)[G(j,0)−G(j,x)]` and the discrete-Green
log-asymptotics `G(0,0)−G(0,x) = (1/2π)ln|x|+O(1)` that turn the bond-sum bound into the explicit power
law `η = 1/(2πK)` stay CARRIED / paper-level: mathlib has no discrete lattice Green's-function machinery
nor its asymptotics (`docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md §5`). `2/π` stays IMPORTED; item-4 does
not close (Links A+B remain carried).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Real Foundation.Meta

/-- **THE MS ANALYTICITY IDENTITY** (kernel) — `Re cos(θ + iφ) = cos θ · cosh φ`. Shifting a real
angle `θ` by the imaginary amount `i·φ` (the McBryan–Spencer complex translation) has real part
`cos θ · cosh φ`: `cos(θ+iφ) = cos θ cosh φ − i sin θ sinh φ` via `cos_add`, `cos_mul_I`, `sin_mul_I`.
This is the whole content of "translate the integration variable into the complex plane" — the bond
Boltzmann weight's modulus gains exactly the `cosh` factor. -/
theorem mcbryan_spencer_shift_re (θ φ : ℝ) :
    (Complex.cos ((θ : ℂ) + (φ : ℂ) * Complex.I)).re = Real.cos θ * Real.cosh φ := by
  rw [Complex.cos_add, Complex.cos_mul_I, Complex.sin_mul_I]
  simp only [Complex.sub_re, Complex.mul_re, Complex.mul_im,
             Complex.cos_ofReal_re, Complex.cos_ofReal_im,
             Complex.cosh_ofReal_re, Complex.cosh_ofReal_im,
             Complex.sin_ofReal_re, Complex.sin_ofReal_im,
             Complex.sinh_ofReal_re, Complex.sinh_ofReal_im,
             Complex.I_re, Complex.I_im]
  ring

/-- **THE SHIFTED-WEIGHT MODULUS** (kernel) — per-bond, the modulus of the complex-shifted Boltzmann
weight `‖exp(K·cos(θ+iφ))‖ = exp(K·cos θ·cosh φ)`. Rides `Complex.norm_exp` (`‖exp z‖ = exp z.re`) and
the analyticity identity `mcbryan_spencer_shift_re`. `K` free. -/
theorem mcbryan_spencer_shift_modulus (K θ φ : ℝ) :
    ‖Complex.exp ((K : ℂ) * Complex.cos ((θ : ℂ) + (φ : ℂ) * Complex.I))‖
      = Real.exp (K * (Real.cos θ * Real.cosh φ)) := by
  rw [Complex.norm_exp, Complex.re_ofReal_mul, mcbryan_spencer_shift_re]

/-- **THE COSH BOND BOUND** (kernel) — the constant-extraction inequality. For `0 ≤ K`,
`K·cos θ·cosh φ ≤ K·cos θ + K·(cosh φ − 1)`. The gap is `K·(1−cos θ)(cosh φ − 1) ≥ 0` (from `cos θ ≤ 1`,
`1 ≤ cosh φ`, `0 ≤ K`) — the step where `cos ≤ 1` lets the θ-INDEPENDENT constant `K·(cosh φ − 1)` be
pulled out of the Gibbs integral. `K` free. -/
theorem mcbryan_spencer_bond_bound {K : ℝ} (hK : 0 ≤ K) (θ φ : ℝ) :
    K * (Real.cos θ * Real.cosh φ) ≤ K * Real.cos θ + K * (Real.cosh φ - 1) := by
  have hc : 0 ≤ 1 - Real.cos θ := sub_nonneg.mpr (Real.cos_le_one θ)
  have hh : 0 ≤ Real.cosh φ - 1 := sub_nonneg.mpr (Real.one_le_cosh φ)
  nlinarith [mul_nonneg hK (mul_nonneg hc hh)]

/-- **THE POINTWISE MS CORE** (kernel) — the McBryan–Spencer per-configuration inequality, assembled
over a finite bond set `E`. For `0 ≤ K`, with bond phase-differences `dθ` and shift-differences `da`,
```
  ‖exp(K·Σ_{b∈E} cos(dθ b + i·da b))‖
      ≤ exp(K·Σ_{b∈E} cos(dθ b)) · exp(K·Σ_{b∈E} (cosh(da b) − 1)).
```
The left side is the modulus of the complex-shifted finite-volume Boltzmann weight; the first right
factor is the ORIGINAL weight, the second is the θ-INDEPENDENT MS constant. Proof: `Complex.norm_exp`
turns the norm into `exp` of the real part; `re_ofReal_mul` + `re_sum` + `mcbryan_spencer_shift_re`
compute that real part as `K·Σ cos·cosh`; `mcbryan_spencer_bond_bound` (summed) + `exp` monotone splits
it. Rides `mcbryan_spencer_shift_re`. `K` free — NO `2/π` assumed. -/
theorem mcbryan_spencer_pointwise {β : Type*} (E : Finset β) {K : ℝ} (hK : 0 ≤ K)
    (dθ da : β → ℝ) :
    ‖Complex.exp ((K : ℂ) * ∑ b ∈ E, Complex.cos ((dθ b : ℂ) + (da b : ℂ) * Complex.I))‖
      ≤ Real.exp (K * ∑ b ∈ E, Real.cos (dθ b))
        * Real.exp (K * ∑ b ∈ E, (Real.cosh (da b) - 1)) := by
  rw [Complex.norm_exp]
  -- the real part of the complex-shifted exponent is `K · Σ cos·cosh`
  have hre : ((K : ℂ) * ∑ b ∈ E, Complex.cos ((dθ b : ℂ) + (da b : ℂ) * Complex.I)).re
           = K * ∑ b ∈ E, (Real.cos (dθ b) * Real.cosh (da b)) := by
    rw [Complex.re_ofReal_mul, Complex.re_sum]
    congr 1
    exact Finset.sum_congr rfl (fun b _ => mcbryan_spencer_shift_re (dθ b) (da b))
  rw [hre, ← Real.exp_add]
  apply Real.exp_le_exp.mpr
  -- `K·Σ cos·cosh ≤ K·Σ cos + K·Σ (cosh − 1)`
  have hsum : ∑ b ∈ E, (Real.cos (dθ b) * Real.cosh (da b))
            ≤ ∑ b ∈ E, (Real.cos (dθ b) + (Real.cosh (da b) - 1)) := by
    apply Finset.sum_le_sum
    intro b _
    nlinarith [Real.cos_le_one (dθ b), Real.one_le_cosh (da b),
               mul_nonneg (sub_nonneg.mpr (Real.cos_le_one (dθ b)))
                          (sub_nonneg.mpr (Real.one_le_cosh (da b)))]
  calc K * ∑ b ∈ E, (Real.cos (dθ b) * Real.cosh (da b))
      ≤ K * ∑ b ∈ E, (Real.cos (dθ b) + (Real.cosh (da b) - 1)) :=
        mul_le_mul_of_nonneg_left hsum hK
    _ = K * ∑ b ∈ E, Real.cos (dθ b) + K * ∑ b ∈ E, (Real.cosh (da b) - 1) := by
        rw [Finset.sum_add_distrib, mul_add]

open MeasureTheory in
/-- **THE FINITE-VOLUME McBRYAN–SPENCER TWO-POINT BOUND** (kernel; CONDITIONAL on the contour-shift
identity). For the cosine-XY Gibbs measure on a finite bond set, with base Boltzmann weight
`w ω = exp(K·Σ_E cos(dθ b ω))`, shifted-numerator integrand `F ω = s ω · exp(K·Σ_E cos(dθ+iΔa))`, a
source `s` with `‖s‖ ≤ 1`, and normalization `Z = ∫ w > 0`:
```
   ‖(∫ s·w)/Z‖  ≤  exp( −(a₀−a_x) + K·Σ_E (cosh(da b) − 1) ) .
```
The ONE carried input is the **contour-shift identity** `hshift : ∫ s·w = e^{−bdry}·∫ F` — the genuinely-
Cauchy step (analytic continuation of the periodic finite-dim Gibbs integral over the translation-invariant
a-priori measure; STANDARD), supplied as a NAMED hypothesis the same way `edge_law_pinned` takes its
cert-supplied fact. Everything downstream is proved in-kernel: the per-config bound `‖F ω‖ ≤ w ω·C`
(from `mcbryan_spencer_pointwise` and `‖s‖≤1`), `‖∫F‖ ≤ ∫‖F‖ ≤ Z·C` (`norm_integral_le_integral_norm`,
`integral_mono`, `integral_mul_const`), and division by `Z>0`. Integrability of `w`, `F` is taken as a
hypothesis (true on `𝕋^V`; orthogonal bookkeeping). Rides `mcbryan_spencer_pointwise`. `K` free — no
`2/π` assumed. The Green-profile choice + discrete-Green log-asymptotics giving the explicit exponent
`1/(2πK)` stay CARRIED / paper-level (`docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md §5`). -/
theorem mcbryan_spencer_two_point_bound
    {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    {β : Type*} (E : Finset β) {K : ℝ} (hK : 0 ≤ K)
    (dθ : β → Ω → ℝ) (da : β → ℝ) (bdry Z : ℝ) (hZ : 0 < Z)
    (s : Ω → ℂ) (hs : ∀ ω, ‖s ω‖ ≤ 1)
    (w : Ω → ℝ) (hw : ∀ ω, w ω = Real.exp (K * ∑ b ∈ E, Real.cos (dθ b ω)))
    (F : Ω → ℂ)
    (hF : ∀ ω, F ω = s ω *
        Complex.exp ((K : ℂ) * ∑ b ∈ E, Complex.cos ((dθ b ω : ℂ) + (da b : ℂ) * Complex.I)))
    (hintF : Integrable F μ) (hintw : Integrable w μ)
    (hZeq : Z = ∫ ω, w ω ∂μ)
    (hshift : (∫ ω, s ω * (w ω : ℂ) ∂μ)
              = Complex.exp (-(bdry : ℂ)) * ∫ ω, F ω ∂μ) :
    ‖(∫ ω, s ω * (w ω : ℂ) ∂μ) / (Z : ℂ)‖
      ≤ Real.exp (-bdry + K * ∑ b ∈ E, (Real.cosh (da b) - 1)) := by
  -- per-configuration McBryan–Spencer bound: ‖F ω‖ ≤ w ω · C, with C the θ-independent MS constant
  have hpt : ∀ ω, ‖F ω‖
      ≤ w ω * Real.exp (K * ∑ b ∈ E, (Real.cosh (da b) - 1)) := by
    intro ω
    rw [hF ω, norm_mul, hw ω]
    refine le_trans (mul_le_mul_of_nonneg_right (hs ω) (norm_nonneg _)) ?_
    rw [one_mul]
    exact mcbryan_spencer_pointwise E hK (fun b => dθ b ω) da
  -- ‖∫ F‖ ≤ ∫ ‖F‖ ≤ ∫ (w·C) = Z·C
  have hbound : ‖∫ ω, F ω ∂μ‖
      ≤ Z * Real.exp (K * ∑ b ∈ E, (Real.cosh (da b) - 1)) := by
    calc ‖∫ ω, F ω ∂μ‖
        ≤ ∫ ω, ‖F ω‖ ∂μ := norm_integral_le_integral_norm F
      _ ≤ ∫ ω, w ω * Real.exp (K * ∑ b ∈ E, (Real.cosh (da b) - 1)) ∂μ :=
          integral_mono hintF.norm (hintw.mul_const _) hpt
      _ = (∫ ω, w ω ∂μ) * Real.exp (K * ∑ b ∈ E, (Real.cosh (da b) - 1)) :=
          integral_mul_const _ w
      _ = Z * Real.exp (K * ∑ b ∈ E, (Real.cosh (da b) - 1)) := by rw [hZeq]
  -- numerator norm: pull out the boundary factor e^{−bdry}, apply the shift identity
  have hnum : ‖∫ ω, s ω * (w ω : ℂ) ∂μ‖
      ≤ Real.exp (-bdry) * (Z * Real.exp (K * ∑ b ∈ E, (Real.cosh (da b) - 1))) := by
    rw [hshift, norm_mul]
    have hexp : ‖Complex.exp (-(bdry : ℂ))‖ = Real.exp (-bdry) := by
      rw [Complex.norm_exp, Complex.neg_re, Complex.ofReal_re]
    rw [hexp]
    exact mul_le_mul_of_nonneg_left hbound (Real.exp_pos _).le
  -- divide by Z > 0 and split the exponential
  have hZnorm : ‖(Z : ℂ)‖ = Z := by
    rw [Complex.norm_real, Real.norm_eq_abs, abs_of_pos hZ]
  rw [norm_div, hZnorm, Real.exp_add, div_le_iff₀ hZ]
  calc ‖∫ ω, s ω * (w ω : ℂ) ∂μ‖
      ≤ Real.exp (-bdry) * (Z * Real.exp (K * ∑ b ∈ E, (Real.cosh (da b) - 1))) := hnum
    _ = Real.exp (-bdry) * Real.exp (K * ∑ b ∈ E, (Real.cosh (da b) - 1)) * Z := by ring

/-! ### Node records (McBryan–Spencer complex-translation bound; Rung 0) -/

/-- MS analyticity identity node — `Re cos(θ+iφ) = cos θ cosh φ` (the complex-translation core). -/
def node_mcbryan_spencer_shift_re : NodeMeta :=
  { decl := ``mcbryan_spencer_shift_re, rung := 0, kind := .proven, root := .mathematics,
    title := "McBryan–Spencer analyticity identity: Re cos(θ+iφ) = cos θ·cosh φ — shifting a bond angle-difference by the imaginary amount i·(a_i−a_j) (the MS complex translation) has real part cos·cosh; the bond Boltzmann-weight modulus gains exactly the cosh factor (cos_add + cos_mul_I + sin_mul_I). Model scope = cosine XY (NOT Villain/height/Coulomb); K free, no 2/π",
    paper := "McBryan & Spencer, Commun. Math. Phys. 53, 299 (1977); foundation/docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md §1.3 (identity A); mathlib Complex.cos_add/cos_mul_I/sin_mul_I" }

/-- MS shifted-weight modulus node — ‖exp(K cos(θ+iφ))‖ = exp(K cos θ cosh φ). -/
def node_mcbryan_spencer_shift_modulus : NodeMeta :=
  { decl := ``mcbryan_spencer_shift_modulus, rung := 0, kind := .proven, root := .mathematics,
    title := "McBryan–Spencer shifted-weight modulus: ‖exp(K·cos(θ+iφ))‖ = exp(K·cos θ·cosh φ) — the per-bond complex-shifted Boltzmann weight's modulus (Complex.norm_exp + the analyticity identity); K free, no 2/π",
    paper := "McBryan & Spencer 1977; foundation/docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md §1.3; rides mcbryan_spencer_shift_re; mathlib Complex.norm_exp" }

/-- MS cosh bond bound node — the θ-independent constant extraction (cos ≤ 1). -/
def node_mcbryan_spencer_bond_bound : NodeMeta :=
  { decl := ``mcbryan_spencer_bond_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "McBryan–Spencer cosh bond bound (K≥0): K·cos θ·cosh φ ≤ K·cos θ + K·(cosh φ − 1), gap K·(1−cos θ)(cosh φ−1) ≥ 0 — where cos ≤ 1 pulls the θ-INDEPENDENT constant K·(cosh φ−1) out of the Gibbs integral; K free, no 2/π",
    paper := "McBryan & Spencer 1977; foundation/docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md §1.4 (identity B); mathlib Real.cos_le_one/Real.one_le_cosh" }

/-- MS pointwise core node — the assembled per-configuration inequality over a finite bond set. -/
def node_mcbryan_spencer_pointwise : NodeMeta :=
  { decl := ``mcbryan_spencer_pointwise, rung := 0, kind := .proven, root := .mathematics,
    title := "McBryan–Spencer POINTWISE core: ‖exp(K·Σ_E cos(Δθ+iΔa))‖ ≤ exp(K·Σ_E cos Δθ)·exp(K·Σ_E(cosh Δa−1)) — the modulus of the complex-shifted finite-volume Boltzmann weight bounded by the ORIGINAL weight times the θ-INDEPENDENT MS constant (norm_exp + re_sum + shift_re + summed bond bound + exp monotone); the constant that factors out of the integral; rides mcbryan_spencer_shift_re; cosine XY, K free, no 2/π",
    paper := "McBryan & Spencer 1977; foundation/docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md §1.4 (POINTWISE core); mathlib Complex.re_sum/Finset.sum_le_sum" }

/-- MS finite-volume two-point bound node — the McBryan–Spencer correlation bound, conditional on the
contour-shift (Cauchy) identity supplied as a named hypothesis. -/
def node_mcbryan_spencer_two_point_bound : NodeMeta :=
  { decl := ``mcbryan_spencer_two_point_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "McBryan–Spencer finite-volume TWO-POINT BOUND (conditional): ‖(∫ s·w)/Z‖ ≤ exp(−(a₀−a_x) + K·Σ_E(cosh(da b)−1)) for the cosine-XY Gibbs measure — the 'no true LRO / at-most-power-law' upper bound (item-4 Link C upper half). CONDITIONAL on the contour-shift identity ∫ s·w = e^{−bdry}·∫ F (analytic continuation of the periodic finite-dim Gibbs integral, STANDARD/Cauchy) supplied as a NAMED hypothesis, like edge_law_pinned's cert-fact; everything downstream (‖∫‖≤∫‖·‖, integral_mono, integral_mul_const, normalize by Z>0) proved in-kernel via mcbryan_spencer_pointwise. Model scope = cosine XY (NOT Villain/height/Coulomb); K free, no 2/π. The Green-profile + discrete-Green log-asymptotics giving the explicit exponent η=1/(2πK) stay CARRIED/paper-level (mathlib has no discrete lattice Green machinery). Rides mcbryan_spencer_pointwise",
    paper := "McBryan & Spencer, Commun. Math. Phys. 53, 299 (1977); foundation/docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md §1.5,§2.1,§5; docs/MARGINALITY_TRANSITION_LOGIC_2026-07-07.md (item-4 Link C); mathlib MeasureTheory.norm_integral_le_integral_norm/integral_mono/integral_mul_const" }

end Foundation.Rung0
