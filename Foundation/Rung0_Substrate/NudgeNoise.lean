/-
Rung 0 (why the learning nudge should be finite, not small) — THE SYMMETRIC EQUILIBRIUM-PROPAGATION WRITE (NUDGE THE
OUTPUT BY +β AND −β, DIVIDE THE DIFFERENCE BY 2β) IS BIASED ONLY AT SECOND ORDER (AT MOST M β²), WHILE ITS NOISE FALLS
EXACTLY AS 1/β (VARIANCE σ²/(2β²)); THE SUM OF THE SQUARED BIAS AND THE VARIANCE, M² β⁴ + v/β², IS SMALLEST AT THE
FINITE NUDGE β* WITH β*⁶ = v/(2M²), AND EVERY SMALLER NUDGE COSTS STRICTLY MORE.

In the organism the coupling learns by equilibrium propagation: two windows are run with the output nudged by +β and −β,
and the difference of the measured correlations, over 2β, is the write. A small β is the textbook choice (the estimate
is exact in the limit β → 0), but each window's correlation is a time average with thermal noise σ², and dividing by 2β
blows that noise up. Measured (v15/DESIGN.md 11.83, the receipt below): the write's noise norm is 4.90, 2.43, 1.22, 0.62,
0.34 at β = 1, 2, 4, 8, 16 (exactly 1/β), while its signal along the target barely moves (0.42 → 0.36 from 1 to 8). At
β = 1 a write is about 12 times more noise than signal.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `estSym_eq`, `estOne_eq`: if the measured correlation is A(β) = a₀ + s β + c β² + r(β), the symmetric estimator is
  s + (r(β) − r(−β))/(2β) (the even term c cancels) and the one-sided estimator (A(β) − A(0))/β is s + c β + (r(β) −
  r(0))/β (the even term survives).
* `estSym_bias_le`: if |r(x)| ≤ M |x|³, the symmetric write is within M β² of the true gradient s.
* `estOne_err_le`, `estOne_bias_ge`: the one-sided write is within M β² of s + c β, so its error is at least
  |c| β − M β²: first order whenever c ≠ 0.
* `var_symEstimator`: two independent windows with variance σ² each give the symmetric write the variance
  `symVar σ² β = 2σ²/(4β²)`; `symVar_eq` (= σ²/(2β²)), `symVar_double` (doubling β divides it by 4),
  `symVar_strictAntiOn` (it falls strictly in β), `symNoise_eq` (its standard deviation is √(σ²/2)/β: the 1/β law).
* `nudgeCost_eq`: with v = σ²/2, the cost `nudgeCost M v β = M² β⁴ + v/β²` is the squared bias bound plus the variance.
* `nudgeCost_sub_eq` (THE IDENTITY): with x = β², y = β*², v = 2M² y³, cost(β) − cost(β*) = M² (x − y)² (x + 2y)/x.
* `optimal_nudge`, `optimal_nudge_strict`: β* minimizes the cost over β > 0, strictly for M > 0.
* `small_nudge_costs`, `nudgeCost_strictAntiOn`: below β* the cost falls strictly as β grows: shrinking the nudge only
  makes the write worse.
* `exists_optimal_nudge`: for M > 0 and v > 0 the minimizer is a positive real β* = (v/(2M²))^(1/6): the optimal nudge
  is finite.

SCOPE: a scalar estimator with a cubic remainder bound and two independent equal-variance windows. The real write is a
matrix of correlations, its remainder constant M and window variance σ² are not measured here, and the nudge also moves
the operating point of a nonlinear substrate (the signal's slow drift 0.42 → 0.36 is that); which finite β serves the
organism best is a question for the experiment.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.NudgeNoise

open Foundation.Meta MeasureTheory ProbabilityTheory

/-! ## (a) The bias of the two estimators -/

/-- The symmetric (two-sided) equilibrium-propagation estimator: the correlation measured with the output nudged by `+β`
minus the one at `−β`, over `2β`. -/
noncomputable def estSym (A : ℝ → ℝ) (β : ℝ) : ℝ := (A β - A (-β)) / (2 * β)

/-- The one-sided estimator: the nudged correlation minus the free one, over `β`. -/
noncomputable def estOne (A : ℝ → ℝ) (β : ℝ) : ℝ := (A β - A 0) / β

/-- **THE EVEN TERM CANCELS IN THE SYMMETRIC WRITE.** -/
theorem estSym_eq {A r : ℝ → ℝ} {a0 s c β : ℝ} (hA : ∀ x, A x = a0 + s * x + c * x ^ 2 + r x) (hβ : β ≠ 0) :
    estSym A β = s + (r β - r (-β)) / (2 * β) := by
  unfold estSym
  rw [hA, hA]
  field_simp
  ring

/-- **THE EVEN TERM SURVIVES IN THE ONE-SIDED WRITE.** -/
theorem estOne_eq {A r : ℝ → ℝ} {a0 s c β : ℝ} (hA : ∀ x, A x = a0 + s * x + c * x ^ 2 + r x) (hβ : β ≠ 0) :
    estOne A β = s + c * β + (r β - r 0) / β := by
  unfold estOne
  rw [hA, hA]
  field_simp
  ring

/-- **THE SYMMETRIC WRITE IS BIASED ONLY AT SECOND ORDER.** With a cubic remainder `|r x| ≤ M |x|³`, it is within
`M β²` of the true gradient `s`. -/
theorem estSym_bias_le {A r : ℝ → ℝ} {a0 s c M β : ℝ} (hA : ∀ x, A x = a0 + s * x + c * x ^ 2 + r x)
    (hr : ∀ x, |r x| ≤ M * |x| ^ 3) (hβ : 0 < β) :
    |estSym A β - s| ≤ M * β ^ 2 := by
  rw [estSym_eq hA hβ.ne', add_sub_cancel_left, abs_div, abs_of_pos (by positivity : (0 : ℝ) < 2 * β),
    div_le_iff₀ (by positivity)]
  have h1 := hr β
  have h2 := hr (-β)
  rw [abs_of_pos hβ] at h1
  rw [abs_neg, abs_of_pos hβ] at h2
  obtain ⟨h1l, h1r⟩ := abs_le.mp h1
  obtain ⟨h2l, h2r⟩ := abs_le.mp h2
  rw [abs_le]
  constructor <;> nlinarith

/-- The one-sided write is within `M β²` of `s + c β`. -/
theorem estOne_err_le {A r : ℝ → ℝ} {a0 s c M β : ℝ} (hA : ∀ x, A x = a0 + s * x + c * x ^ 2 + r x)
    (hr : ∀ x, |r x| ≤ M * |x| ^ 3) (hβ : 0 < β) :
    |estOne A β - (s + c * β)| ≤ M * β ^ 2 := by
  have h0 : r 0 = 0 := by
    have := hr 0
    simp only [abs_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, mul_zero] at this
    exact abs_nonpos_iff.mp this
  rw [estOne_eq hA hβ.ne', h0, sub_zero, add_sub_cancel_left, abs_div, abs_of_pos hβ, div_le_iff₀ hβ]
  have h1 := hr β
  rw [abs_of_pos hβ] at h1
  calc |r β| ≤ M * β ^ 3 := h1
    _ = M * β ^ 2 * β := by ring

/-- **THE ONE-SIDED WRITE IS BIASED AT FIRST ORDER.** Its error is at least `|c| β − M β²`. -/
theorem estOne_bias_ge {A r : ℝ → ℝ} {a0 s c M β : ℝ} (hA : ∀ x, A x = a0 + s * x + c * x ^ 2 + r x)
    (hr : ∀ x, |r x| ≤ M * |x| ^ 3) (hβ : 0 < β) :
    |c| * β - M * β ^ 2 ≤ |estOne A β - s| := by
  obtain ⟨hl, hu⟩ := abs_le.mp (estOne_err_le hA hr hβ)
  rcases le_or_gt 0 c with hc | hc
  · rw [abs_of_nonneg hc]
    exact le_abs.mpr (Or.inl (by linarith))
  · rw [abs_of_neg hc]
    exact le_abs.mpr (Or.inr (by linarith))

/-! ## (b) The noise of the symmetric write -/

/-- The variance of the symmetric write `(X − Y)/(2β)` built from two independent windows of variance `σ²` each. -/
noncomputable def symVar (σsq β : ℝ) : ℝ := 2 * σsq / (4 * β ^ 2)

/-- **THE VARIANCE OF THE SYMMETRIC WRITE.** Two independent windows of variance `σ²` give `(X − Y)/(2β)` the variance
`symVar σ² β`. -/
theorem var_symEstimator {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {X Y : Ω → ℝ} {σsq β : ℝ}
    (hX : MemLp X 2 μ) (hY : MemLp Y 2 μ) (hXY : IndepFun X Y μ)
    (hVX : variance X μ = σsq) (hVY : variance Y μ = σsq) :
    variance (fun ω => (X ω - Y ω) / (2 * β)) μ = symVar σsq β := by
  have hfun : (fun ω => (X ω - Y ω) / (2 * β)) = fun ω => (1 / (2 * β)) * (X + -Y) ω := by
    ext ω
    simp only [Pi.add_apply, Pi.neg_apply]
    ring
  rw [hfun, variance_const_mul, hXY.neg_right.variance_add hX hY.neg, variance_neg, hVX, hVY]
  unfold symVar
  ring

theorem symVar_eq (σsq β : ℝ) : symVar σsq β = σsq / (2 * β ^ 2) := by
  unfold symVar
  ring

/-- **DOUBLING THE NUDGE DIVIDES THE VARIANCE BY 4.** -/
theorem symVar_double (σsq β : ℝ) : symVar σsq (2 * β) = symVar σsq β / 4 := by
  unfold symVar
  ring

/-- The variance falls strictly as the nudge grows. -/
theorem symVar_strictAntiOn {σsq : ℝ} (hσ : 0 < σsq) : StrictAntiOn (symVar σsq) (Set.Ioi 0) := by
  intro b1 hb1 b2 _ h12
  have hb1' : (0 : ℝ) < b1 := hb1
  rw [symVar_eq, symVar_eq]
  have hsq : b1 ^ 2 < b2 ^ 2 := pow_lt_pow_left₀ h12 hb1'.le two_ne_zero
  exact div_lt_div_of_pos_left hσ (by positivity) (by linarith)

/-- **THE NOISE OF THE WRITE FALLS EXACTLY AS 1/β.** Its standard deviation is `√(σ²/2)/β`. -/
theorem symNoise_eq {σsq β : ℝ} (hβ : 0 < β) : Real.sqrt (symVar σsq β) = Real.sqrt (σsq / 2) / β := by
  have e : symVar σsq β = (σsq / 2) / β ^ 2 := by
    unfold symVar
    field_simp
    ring
  rw [e, Real.sqrt_div' _ (by positivity), Real.sqrt_sq hβ.le]

/-! ## (c) The optimal nudge is finite -/

/-- The cost of a write at nudge `β`: the squared bias bound `M² β⁴` plus the variance `v/β²`. -/
noncomputable def nudgeCost (M v β : ℝ) : ℝ := M ^ 2 * β ^ 4 + v / β ^ 2

/-- With `v = σ²/2` the cost is the square of the bias bound of `estSym_bias_le` plus the variance `symVar`. -/
theorem nudgeCost_eq (M σsq β : ℝ) : nudgeCost M (σsq / 2) β = (M * β ^ 2) ^ 2 + symVar σsq β := by
  unfold nudgeCost symVar
  ring

/-- **THE IDENTITY.** With `x = β²`, `y = β*²` and `v = 2 M² y³`: `cost(β) − cost(β*) = M² (x − y)² (x + 2y)/x`. -/
theorem nudgeCost_sub_eq {M v b bs : ℝ} (hb : b ≠ 0) (hv : v = 2 * M ^ 2 * bs ^ 6) :
    nudgeCost M v b - nudgeCost M v bs = M ^ 2 * (b ^ 2 - bs ^ 2) ^ 2 * (b ^ 2 + 2 * bs ^ 2) / b ^ 2 := by
  subst hv
  unfold nudgeCost
  field_simp
  ring

/-- **THE OPTIMAL NUDGE.** The nudge `β*` with `β*⁶ = v/(2M²)` minimizes the cost over `β > 0`. -/
theorem optimal_nudge {M v b bs : ℝ} (hb : 0 < b) (hbs : 0 < bs) (hv : v = 2 * M ^ 2 * bs ^ 6) :
    nudgeCost M v bs ≤ nudgeCost M v b := by
  have h := nudgeCost_sub_eq hb.ne' hv
  have hnn : 0 ≤ M ^ 2 * (b ^ 2 - bs ^ 2) ^ 2 * (b ^ 2 + 2 * bs ^ 2) / b ^ 2 := by positivity
  linarith

/-- The optimum is strict: every other nudge costs strictly more. -/
theorem optimal_nudge_strict {M v b bs : ℝ} (hM : 0 < M) (hb : 0 < b) (hbs : 0 < bs)
    (hv : v = 2 * M ^ 2 * bs ^ 6) (hne : b ≠ bs) :
    nudgeCost M v bs < nudgeCost M v b := by
  have h := nudgeCost_sub_eq hb.ne' hv
  have hsq : b ^ 2 - bs ^ 2 ≠ 0 := by
    intro h0
    apply hne
    have : b ^ 2 = bs ^ 2 := by linarith
    exact (pow_left_inj₀ hb.le hbs.le two_ne_zero).mp this
  have hpos : 0 < M ^ 2 * (b ^ 2 - bs ^ 2) ^ 2 * (b ^ 2 + 2 * bs ^ 2) / b ^ 2 := by
    have : 0 < (b ^ 2 - bs ^ 2) ^ 2 := by positivity
    positivity
  linarith

/-- **A SMALLER NUDGE COSTS MORE.** For `0 < β < β*` the write is strictly worse than at `β*`. -/
theorem small_nudge_costs {M v b bs : ℝ} (hM : 0 < M) (hb : 0 < b) (hlt : b < bs) (hv : v = 2 * M ^ 2 * bs ^ 6) :
    nudgeCost M v bs < nudgeCost M v b :=
  optimal_nudge_strict hM hb (hb.trans hlt) hv hlt.ne

/-- **BELOW THE OPTIMUM, SHRINKING THE NUDGE ONLY MAKES IT WORSE.** The cost falls strictly on `(0, β*]`. -/
theorem nudgeCost_strictAntiOn {M v bs : ℝ} (hM : 0 < M) (hbs : 0 < bs) (hv : v = 2 * M ^ 2 * bs ^ 6) :
    StrictAntiOn (nudgeCost M v) (Set.Ioc 0 bs) := by
  intro b1 hb1 b2 hb2 h12
  obtain ⟨hb1p, -⟩ := hb1
  obtain ⟨hb2p, hb2le⟩ := hb2
  have hx1 : 0 < b1 ^ 2 := by positivity
  have hx12 : b1 ^ 2 < b2 ^ 2 := pow_lt_pow_left₀ h12 hb1p.le two_ne_zero
  have hx2y : b2 ^ 2 ≤ bs ^ 2 := pow_le_pow_left₀ hb2p.le hb2le 2
  have e : nudgeCost M v b1 - nudgeCost M v b2
      = (b2 ^ 2 - b1 ^ 2) * (v - M ^ 2 * (b1 ^ 2 + b2 ^ 2) * (b1 ^ 2 * b2 ^ 2)) / (b1 ^ 2 * b2 ^ 2) := by
    unfold nudgeCost
    field_simp
    ring
  -- (x₁ + x₂) x₁ x₂ < 2y · x₁ x₂ ≤ 2y · y² = 2 y³
  have hprod : b1 ^ 2 * b2 ^ 2 ≤ bs ^ 2 * bs ^ 2 :=
    mul_le_mul (hx12.le.trans hx2y) hx2y (by positivity) (by positivity)
  have hsum : b1 ^ 2 + b2 ^ 2 < 2 * bs ^ 2 := by linarith
  have hcube : (b1 ^ 2 + b2 ^ 2) * (b1 ^ 2 * b2 ^ 2) < 2 * bs ^ 6 := by
    have h1 : (b1 ^ 2 + b2 ^ 2) * (b1 ^ 2 * b2 ^ 2) < 2 * bs ^ 2 * (b1 ^ 2 * b2 ^ 2) :=
      mul_lt_mul_of_pos_right hsum (by positivity)
    have h2 : 2 * bs ^ 2 * (b1 ^ 2 * b2 ^ 2) ≤ 2 * bs ^ 2 * (bs ^ 2 * bs ^ 2) :=
      mul_le_mul_of_nonneg_left hprod (by positivity)
    nlinarith
  have hgap : 0 < v - M ^ 2 * (b1 ^ 2 + b2 ^ 2) * (b1 ^ 2 * b2 ^ 2) := by
    rw [hv]
    have hM2 : 0 < M ^ 2 := by positivity
    nlinarith [mul_lt_mul_of_pos_left hcube hM2]
  have hpos : 0 < (b2 ^ 2 - b1 ^ 2) * (v - M ^ 2 * (b1 ^ 2 + b2 ^ 2) * (b1 ^ 2 * b2 ^ 2)) / (b1 ^ 2 * b2 ^ 2) :=
    div_pos (mul_pos (by linarith) hgap) (by positivity)
  linarith

/-- **THE OPTIMAL NUDGE IS FINITE.** For `M > 0` and `v > 0` there is a positive nudge `β* = (v/(2M²))^(1/6)` that
minimizes the cost over all `β > 0`. -/
theorem exists_optimal_nudge {M v : ℝ} (hM : 0 < M) (hv : 0 < v) :
    ∃ bs > 0, bs ^ 6 = v / (2 * M ^ 2) ∧ ∀ b > 0, nudgeCost M v bs ≤ nudgeCost M v b := by
  have hq : 0 < v / (2 * M ^ 2) := by positivity
  refine ⟨(v / (2 * M ^ 2)) ^ (((6 : ℕ) : ℝ)⁻¹), Real.rpow_pos_of_pos hq _, ?_, ?_⟩
  · exact Real.rpow_inv_natCast_pow hq.le (by norm_num)
  · intro b hb
    refine optimal_nudge hb (Real.rpow_pos_of_pos hq _) ?_
    rw [Real.rpow_inv_natCast_pow hq.le (by norm_num)]
    field_simp

/-! ## Bounded theorem-graph surface -/

def node_estSym_bias_le : NodeMeta :=
  { decl := ``estSym_bias_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The symmetric write (A(beta) - A(-beta))/(2 beta) is within M beta^2 of the true gradient when the remainder is cubic: the even term cancels",
    paper := "NudgeNoise.lean; v15/DESIGN.md 11.83" }

def node_estOne_bias_ge : NodeMeta :=
  { decl := ``estOne_bias_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "The one-sided write (A(beta) - A(0))/beta errs by at least |c| beta - M beta^2: first order whenever the even term c is nonzero",
    paper := "NudgeNoise.lean; v15/DESIGN.md 11.83" }

def node_var_symEstimator : NodeMeta :=
  { decl := ``var_symEstimator, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.83, scratchpad night/snr_probe.py: write noise norm 4.90/2.43/1.22/0.62/0.34 at nudge 1/2/4/8/16 (seed 309), signal along the target 0.42 -> 0.36 from 1 to 8",
                "modelling correspondence: the two nudged windows are independent time averages of equal variance sigma^2"],
    title := "Two independent windows of variance sigma^2 give the symmetric write (X - Y)/(2 beta) the variance sigma^2/(2 beta^2)",
    paper := "NudgeNoise.lean; v15/DESIGN.md 11.83" }

def node_symNoise_eq : NodeMeta :=
  { decl := ``symNoise_eq, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.83, scratchpad night/snr_probe.py: write noise norm 4.90/2.43/1.22/0.62/0.34 at nudge 1/2/4/8/16 (seed 309), signal along the target 0.42 -> 0.36 from 1 to 8"],
    title := "The noise of the symmetric write falls exactly as 1/beta: its standard deviation is sqrt(sigma^2/2)/beta",
    paper := "NudgeNoise.lean; v15/DESIGN.md 11.83" }

def node_optimal_nudge : NodeMeta :=
  { decl := ``optimal_nudge, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.83, scratchpad night/snr_probe.py: write noise norm 4.90/2.43/1.22/0.62/0.34 at nudge 1/2/4/8/16 (seed 309), signal along the target 0.42 -> 0.36 from 1 to 8"],
    title := "The nudge beta* with beta*^6 = v/(2 M^2) minimizes squared bias bound plus variance M^2 beta^4 + v/beta^2 over beta > 0",
    paper := "NudgeNoise.lean; v15/DESIGN.md 11.83" }

def node_small_nudge_costs : NodeMeta :=
  { decl := ``small_nudge_costs, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.83, scratchpad night/snr_probe.py: write noise norm 4.90/2.43/1.22/0.62/0.34 at nudge 1/2/4/8/16 (seed 309), signal along the target 0.42 -> 0.36 from 1 to 8"],
    title := "Every nudge smaller than the optimum costs strictly more: the learning nudge should be finite, not small",
    paper := "NudgeNoise.lean; v15/DESIGN.md 11.83" }

def node_nudgeCost_strictAntiOn : NodeMeta :=
  { decl := ``nudgeCost_strictAntiOn, rung := 0, kind := .proven, root := .mathematics,
    title := "Below the optimal nudge the cost M^2 beta^4 + v/beta^2 falls strictly as beta grows",
    paper := "NudgeNoise.lean; v15/DESIGN.md 11.83" }

def node_exists_optimal_nudge : NodeMeta :=
  { decl := ``exists_optimal_nudge, rung := 0, kind := .proven, root := .mathematics,
    title := "For M > 0 and v > 0 the optimal nudge is a positive real, (v/(2 M^2))^(1/6): finite, not zero",
    paper := "NudgeNoise.lean; v15/DESIGN.md 11.83" }

end Foundation.Rung0.NudgeNoise
