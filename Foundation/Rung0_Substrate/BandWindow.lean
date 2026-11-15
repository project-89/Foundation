/-
Rung 0 (the depth law's reading) — THE BAND WINDOW, DERIVED. A BAND'S CONTEXT WEIGHT IS d²/(d² + V + F) WHILE THE
STRIKE'S DEVIATION d IS ABOVE THE FLOOR, AND ZERO OTHERWISE. THE DEVIATION HAS A CLOSED FORM, SO THE WINDOW'S SLOW EDGE
AND A FLOOR UNDER THE WINDOW FOLLOW FROM ADAPTATIONHORIZON'S RECURSION INSTEAD OF BEING ASSUMED.

BandHandoff.lean takes the window function `w` as a hypothesis: `window_sum_ge` needs `w ≥ 0` everywhere and
`w ≥ w_min` on `[z₁, z₂]`; `window_sum_eq_zero` needs `w = 0` above `z_cap`. The worker's report
(studies/d1247_rung128/sources/law_mechanism_first.md, sections 2.2 and 4.1) proposes the window
`w_b = 1[d_b > φ] · d_b²/(d_b² + V_b + F)`: `d_b` is AdaptationHorizon's deviation `n = D − 1` onsets after the strike,
`V_b` the crowding by the other homes' strikes in earlier trials, `F` the above-floor power of fillers and targets.
Its section 4.2 (items 1-3) asks for `dev_closed`, `crowd_moments` and `between_share_block`. This file proves them,
defines the weight, and derives both window hypotheses of BandHandoff for the as-built bank: rates `r = z/n`, each
band's slow average adapting at `α = min(1/100, r/3)` (organism.py :3037-3041, as quoted by the report), unit strike,
floor `φ = 1/6`.

WHAT IS PROVEN (kernel-checked; Mathlib and the canon AdaptationHorizon, DepthLaw, BandHandoff; no new axiom, no sorry):
* `dev_mul_closed` (exact, all reals): `((1 − α) − ρ) d_n = ((1 − ρ) ρ^n − α (1 − α)^n) A`.
  `dev_closed` (ρ ≠ 1 − α): `d_n = ((1 − α)^n − (1 − ρ)((1 − α)^n − ρ^n)/((1 − α) − ρ)) A`; with `A = 1` this is the
  report's formula, which is correct. `dev_degenerate`: for `ρ = 1 − α`, `d_(n+1) = (1 − α)^n (1 − α − (n + 1) α) A`.
  `dev_stays_below`: once `d_n ≤ φ A` (with `φ A ≥ 0`, `ρ, α ∈ [0, 1]`, `A ≥ 0`) it stays there at every later onset.
* `crowd_mean`, `crowd_variance` (Mathlib probability): strikes `ξ_k ∈ {0, 1}` with mean `p`, pairwise independent,
  in the `k + 1`-th earlier trial at the same position (trial length `T`); any response `h` (the strike's contribution
  `m` onsets later). The summed response `n` onsets after the position has mean `p Σ_k h(n + (k+1)T)` and variance
  `p(1 − p) Σ_k h(n + (k+1)T)²` (`N` earlier trials). `crowd_moments`: for the bell's excess `h(m) = ρ^m`
  (`0 ≤ ρ < 1`, `T ≥ 1`), mean `p ρ^n y (1 − y^N)/(1 − y)` and variance
  `p(1 − p) (ρ²)^n y² (1 − (y²)^N)/(1 − y²)`, `y = ρ^T`; `crowd_moments_limit`: as `N → ∞` these tend to the
  report's `p ρ^n y/(1 − y)` and `p(1 − p) ρ^(2n) y²/(1 − y²)`. `power_split`: `E[X²] = E[X]² + Var X`.
* `between_share_block` (second moments, in the manner of DepthLaw's `betweenShare_eq`, reusing `gram_powers`):
  per-context mean readings of a band block with Gram matrix `Γ + G [c = c']` (`K` contexts, equally likely) and
  within-context power `V + F` in every context have between-context power over block power
  `(1 − 1/K) G/(Γ + G + V + F)`; with `Γ = 0` (the slow average has absorbed every shared part) this is the report's
  `(1 − 1/K) G/(G + V + F)`. `between_share_block_twoMode`: the same for DepthLaw's two-mode readings.
  `block_share_ge_weight`: with `Γ = 0`, `G = d²`, that share is at least `(1 − 1/K)` times the band weight.
* `bandWeight` (the report's `w`), `bandWeight_nonneg`, `bandWeight_le_one` (`0 ≤ w ≤ 1` when `V + F ≥ 0`),
  `bandWeight_eq_zero_of_le` (`w = 0` once `d ≤ φ`), `bandWeight_ge` (`w ≥ d_lo²/(d_lo² + Q)` when
  `φ < d_lo ≤ d` and `V + F ≤ Q`).
* `dev_le_floor_of_gap`, `slow_edge_of` (THE SLOW EDGE, general): a band of rate `r ∈ (0, 1]` whose average adapts at
  `r/3` has `d_n ≤ φ A` at every onset with `n r ≥ z₀`, whenever `e^(−z₀) − (1/3) e^(−z₀/(3 − r)) ≤ φ (2/3 − r/2)`.
  `slow_edge` (as built): `0 < r ≤ 3/100` and `(D − 1) r ≥ 11/10` give `d ≤ A/6`.
* `window_floor` (THE FLOOR UNDER THE WINDOW): a band of rate `0 < r ≤ 1/24` with any average `0 ≤ α ≤ r/3` has
  `d_n ≥ 3/8` (unit strike) at every onset with `n r ≤ 5/8`.
* `asBuiltWindow n φ F V` (the as-built weight at lag `n`, as a function of `z = n r`): `asBuiltWindow_at_band` (at
  `z = n r₀/3^b` it is band `b`'s weight), `asBuiltWindow_nonneg`, `asBuiltWindow_eq_zero` (`n ≥ 67`: zero for
  every `z > 11/10`; BandHandoff's `window_sum_eq_zero` hypothesis with `z_cap = 11/10`), `asBuiltWindow_ge`
  (`n ≥ 15`: at least `(3/8)²/((3/8)² + Q)` on `[5/24, 5/8]` given `0 ≤ V z + F ≤ Q` there; the hypothesis of
  `window_sum_ge`). `bank_window_sum_ge`, `bank_window_sum_eq_zero`: BandHandoff's two theorems applied to it.
  `six_band_window_sum_ge` (six bands, `16 ≤ D ≤ 304`: the weights sum to at least `(3/8)²/((3/8)² + Q)`),
  `six_band_slow_edge` (six bands, `D ≥ 536`: every weight is zero). `stepWindow_le`: the single step window
  `w_min · 1[5/24 ≤ z ≤ 5/8]` lies below the as-built weight at every lag `n ≥ 15`.
* Numerical helpers: `exp_neg_11_10_le`, `exp_neg_10_27_ge`, `exp_neg_5_8_ge`, `exp_neg_two_le`; elementary bounds
  `one_sub_exp_neg_le`, `exp_neg_le_quad`, `exp_neg_div_le`, `exp_neg_pow`, `gap_envelope`, `avg_mul_le`,
  `dev_ge_geom`.

WHAT IS ASSUMED OR MEASURED (hypotheses, not proven here):
* AdaptationHorizon's one-strike model (its SCOPE): the deviation of one strike, later strikes adding linearly, no
  thermal noise on the deviation, the floor a hard cut at `φ` (the real floor acts per row and is thermal).
* The strike train: `ξ_k` Bernoulli with mean `p` and pairwise independent across trials (contexts i.i.d. uniform
  gives `p = 1/K`); the crowd is modelled through the bell's EXCESS `ρ^m`, as the report does. Under the same linear
  superposition each earlier strike enters the reading through its DEVIATION `d_m`, whose tail decays on the average's
  slower clock and changes sign; `crowd_mean` and `crowd_variance` take any response `h`, so that version is covered,
  but its closed form is not computed here.
* The block: the within-context part has mean zero and the same power `V + F` in every context (`V` the crowd's
  variance summed over the block's homes, `F` the fillers' and targets' above-floor power: FITTED on 16-32 back, 0.49
  at P48 and 0.67 at P96). A crowd mean that the slow average has not absorbed is a shared part and enters as `Γ`.
  The power adds over coordinates, so the homes need not be independent of each other; the context signal `G = d²`
  and orthonormal home coordinates are the model.
* The window's lower bound takes an explicit bound `V z + F ≤ Q` on the window as a hypothesis; `V` is not bounded
  here from `crowd_moments`.
* Equal band powers, the efficiency, and DepthLaw's H2 are untouched: this file derives the window, not the budget.
* BandHandoff's `w` is ONE function of `z` for every depth; the derived weight is a FAMILY indexed by the lag `n` (a
  function of `z` alone only in the small-rate limit). The derived bounds hold uniformly in `n` (`n ≥ 15` for the
  floor, `n ≥ 67` for the edge); `stepWindow_le` gives one `w` that lies below every member of the family.
* The derived `w_min` is loose: with `F = 0.67` and the report's crowding at `z = 5/24` (about 0.98, arithmetic in
  REPORT.md, not in Lean), `Q ≈ 1.65` gives `w_min ≈ 0.079`, against the measured 0.21-0.30 (DESIGN 11.266): the bound
  takes the deviation at the window's upper edge and the crowding at its lower edge together.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AdaptationHorizon
import Foundation.Rung0_Substrate.DepthLaw
import Foundation.Rung0_Substrate.BandHandoff

namespace Foundation.Rung0.BandWindow

open Foundation.Meta
open Real
open Filter
open scoped Topology RealInnerProductSpace

/-! ## Part A — the deviation in closed form -/

/-- **THE CLOSED FORM, MULTIPLIED OUT (exact for all reals).** `((1 − α) − ρ) d_n = ((1 − ρ) ρ^n − α (1 − α)^n) A`. -/
theorem dev_mul_closed (A ρ α : ℝ) (n : ℕ) :
    ((1 - α) - ρ) * AdaptationHorizon.dev A ρ α n = ((1 - ρ) * ρ ^ n - α * (1 - α) ^ n) * A := by
  induction n with
  | zero =>
    simp only [AdaptationHorizon.dev, AdaptationHorizon.excess, AdaptationHorizon.avg, pow_zero]
    ring
  | succ n ih =>
    have h := AdaptationHorizon.dev_succ A ρ α n
    rw [AdaptationHorizon.excess_eq] at h
    rw [h]
    linear_combination (1 - α) * ih

/-- **`dev_closed` (report section 4.2, item 1).** For `ρ ≠ 1 − α`,
`d_n = ((1 − α)^n − (1 − ρ)((1 − α)^n − ρ^n)/((1 − α) − ρ)) A`. With a unit strike (`A = 1`) this is the report's
formula exactly. -/
theorem dev_closed {A ρ α : ℝ} (h : ρ ≠ 1 - α) (n : ℕ) :
    AdaptationHorizon.dev A ρ α n
      = ((1 - α) ^ n - (1 - ρ) * ((1 - α) ^ n - ρ ^ n) / ((1 - α) - ρ)) * A := by
  have hne : (1 - α) - ρ ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  have key := dev_mul_closed A ρ α n
  have e : ((1 - α) - ρ) * ((1 - ρ) * ((1 - α) ^ n - ρ ^ n) / ((1 - α) - ρ))
      = (1 - ρ) * ((1 - α) ^ n - ρ ^ n) := mul_div_cancel₀ _ hne
  apply mul_left_cancel₀ hne
  linear_combination key + A * e

/-- **THE DEGENERATE CASE.** For `ρ = 1 − α`, `d_(n+1) = (1 − α)^n (1 − α − (n + 1) α) A`. -/
theorem dev_degenerate (A α : ℝ) (n : ℕ) :
    AdaptationHorizon.dev A (1 - α) α (n + 1) = (1 - α) ^ n * (1 - α - ((n : ℝ) + 1) * α) * A := by
  induction n with
  | zero =>
    rw [AdaptationHorizon.dev_succ, AdaptationHorizon.excess_eq]
    simp only [AdaptationHorizon.dev, AdaptationHorizon.excess, AdaptationHorizon.avg]
    push_cast
    ring
  | succ n ih =>
    rw [AdaptationHorizon.dev_succ, ih, AdaptationHorizon.excess_eq]
    push_cast
    ring

/-- **ONCE BELOW THE FLOOR, ALWAYS BELOW.** If `d_(n₀) ≤ φ A` with `φ A ≥ 0` (and `ρ, α ∈ [0, 1]`, `A ≥ 0`), then
`d_(n₀ + m) ≤ φ A` for every `m`: the recursion `d_(n+1) = (1 − α) d_n − (1 − ρ) ρ^n A` never lifts the deviation back
above a nonnegative floor. -/
theorem dev_stays_below {A ρ α φ : ℝ} (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) (hA : 0 ≤ A)
    (hφA : 0 ≤ φ * A) {n₀ : ℕ} (h0 : AdaptationHorizon.dev A ρ α n₀ ≤ φ * A) :
    ∀ m : ℕ, AdaptationHorizon.dev A ρ α (n₀ + m) ≤ φ * A := by
  intro m
  induction m with
  | zero => simpa using h0
  | succ m ih =>
    rw [← add_assoc, AdaptationHorizon.dev_succ]
    have hx : 0 ≤ (1 - ρ) * AdaptationHorizon.excess A ρ (n₀ + m) :=
      mul_nonneg (by linarith) (AdaptationHorizon.excess_nonneg hA hρ0 _)
    have h1 : (1 - α) * AdaptationHorizon.dev A ρ α (n₀ + m) ≤ (1 - α) * (φ * A) :=
      mul_le_mul_of_nonneg_left ih (by linarith)
    have h2 : (1 - α) * (φ * A) ≤ φ * A := mul_le_of_le_one_left hφA (by linarith)
    linarith

/-! ## Part B — the crowd: moments of a train of earlier strikes -/

/-- The finite geometric train: `Σ_(k<N) ρ^(n + (k+1)T) = ρ^n y (1 − y^N)/(1 − y)`, `y = ρ^T ≠ 1`. -/
theorem geom_train_sum {ρ : ℝ} (T n N : ℕ) (hy : ρ ^ T ≠ 1) :
    ∑ k ∈ Finset.range N, ρ ^ (n + (k + 1) * T) = ρ ^ n * ρ ^ T * (1 - (ρ ^ T) ^ N) / (1 - ρ ^ T) := by
  have e : ∀ k : ℕ, ρ ^ (n + (k + 1) * T) = ρ ^ n * ρ ^ T * (ρ ^ T) ^ k := by
    intro k
    rw [show n + (k + 1) * T = n + T + T * k by ring, pow_add, pow_add, pow_mul]
  rw [Finset.sum_congr rfl (fun k _ => e k), ← Finset.mul_sum, geom_sum_eq hy]
  have h1 : ρ ^ T - 1 ≠ 0 := sub_ne_zero.mpr hy
  have h2 : 1 - ρ ^ T ≠ 0 := sub_ne_zero.mpr (Ne.symm hy)
  have e2 : ((ρ ^ T) ^ N - 1) / (ρ ^ T - 1) = (1 - (ρ ^ T) ^ N) / (1 - ρ ^ T) := by
    rw [div_eq_div_iff h1 h2]; ring
  rw [e2]
  ring

section Crowd

open MeasureTheory ProbabilityTheory

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- The crowd: the summed response of the strikes of `N` earlier trials, read `n` onsets after the current trial's
strike position. `ξ k ω ∈ {0, 1}` says whether the home was struck in the `k + 1`-th trial back (trial length `T`, so
that strike is `n + (k + 1) T` onsets before the read); `h m` is a strike's contribution `m` onsets later (the bell's
excess `ρ^m` in the report). -/
noncomputable def crowd (ξ : ℕ → Ω → ℝ) (h : ℕ → ℝ) (T n N : ℕ) (ω : Ω) : ℝ :=
  ∑ k ∈ Finset.range N, ξ k ω * h (n + (k + 1) * T)

/-- **THE POWER SPLITS.** For a square-integrable `X`, `E[X²] = E[X]² + Var X`. -/
theorem power_split {X : Ω → ℝ} (hX : MemLp X 2 μ) : μ[X ^ 2] = μ[X] ^ 2 + Var[X; μ] := by
  rw [variance_eq_sub hX]; ring

theorem bern_memLp {ξ : ℕ → Ω → ℝ} (hmeas : ∀ k, Measurable (ξ k)) (hbin : ∀ k ω, ξ k ω = 0 ∨ ξ k ω = 1)
    (k : ℕ) : MemLp (ξ k) 2 μ :=
  memLp_of_bounded (a := 0) (b := 1) (ae_of_all μ fun ω => by rcases hbin k ω with h | h <;> simp [h])
    (hmeas k).aestronglyMeasurable 2

/-- A `{0, 1}`-valued variable with mean `p` has variance `p (1 − p)`. -/
theorem bern_variance {ξ : ℕ → Ω → ℝ} {p : ℝ} (hmeas : ∀ k, Measurable (ξ k))
    (hbin : ∀ k ω, ξ k ω = 0 ∨ ξ k ω = 1) (hp : ∀ k, ∫ ω, ξ k ω ∂μ = p) (k : ℕ) :
    Var[ξ k; μ] = p * (1 - p) := by
  rw [variance_eq_sub (bern_memLp (μ := μ) hmeas hbin k)]
  have hsq : ξ k ^ 2 = ξ k := by
    funext ω
    rcases hbin k ω with h | h <;> simp [h]
  rw [hsq, hp k]
  ring

/-- **THE CROWD'S MEAN.** Strikes in `{0, 1}` with mean `p`: the crowd has mean `p Σ_(k<N) h(n + (k+1)T)`. -/
theorem crowd_mean {ξ : ℕ → Ω → ℝ} {p : ℝ} (hmeas : ∀ k, Measurable (ξ k))
    (hbin : ∀ k ω, ξ k ω = 0 ∨ ξ k ω = 1) (hp : ∀ k, ∫ ω, ξ k ω ∂μ = p) (h : ℕ → ℝ) (T n N : ℕ) :
    ∫ ω, crowd ξ h T n N ω ∂μ = p * ∑ k ∈ Finset.range N, h (n + (k + 1) * T) := by
  unfold crowd
  rw [integral_finsetSum, Finset.mul_sum]
  · refine Finset.sum_congr rfl fun k _ => ?_
    rw [integral_mul_const, hp k]
  · intro k _
    exact ((bern_memLp (μ := μ) hmeas hbin k).integrable one_le_two).mul_const _

/-- **THE CROWD'S VARIANCE.** Strikes in `{0, 1}` with mean `p`, pairwise independent across trials: the crowd has
variance `p (1 − p) Σ_(k<N) h(n + (k+1)T)²`. -/
theorem crowd_variance {ξ : ℕ → Ω → ℝ} {p : ℝ} (hmeas : ∀ k, Measurable (ξ k))
    (hbin : ∀ k ω, ξ k ω = 0 ∨ ξ k ω = 1) (hp : ∀ k, ∫ ω, ξ k ω ∂μ = p)
    (hind : Pairwise fun i j => ξ i ⟂ᵢ[μ] ξ j) (h : ℕ → ℝ) (T n N : ℕ) :
    Var[crowd ξ h T n N; μ] = p * (1 - p) * ∑ k ∈ Finset.range N, h (n + (k + 1) * T) ^ 2 := by
  have hfun : crowd ξ h T n N = ∑ k ∈ Finset.range N, fun ω => ξ k ω * h (n + (k + 1) * T) := by
    funext ω
    simp only [crowd, Finset.sum_apply]
  rw [hfun, IndepFun.variance_sum, Finset.mul_sum]
  · refine Finset.sum_congr rfl fun k _ => ?_
    rw [variance_mul_const, bern_variance hmeas hbin hp k]
  · intro k _
    exact (bern_memLp (μ := μ) hmeas hbin k).mul_const _
  · intro i _ j _ hij
    exact (hind hij).comp (φ := fun x => x * h (n + (i + 1) * T)) (ψ := fun x => x * h (n + (j + 1) * T))
      (by fun_prop) (by fun_prop)

/-- **`crowd_moments` (report section 4.2, item 2), for a finite train.** With the bell's excess as the response
(`h m = ρ^m`, `0 ≤ ρ < 1`, trials of length `T ≥ 1`, `y = ρ^T`), strikes in `{0, 1}` with mean `p` and pairwise
independent across the `N` earlier trials: the crowd's mean is `p ρ^n y (1 − y^N)/(1 − y)` and its variance is
`p (1 − p) (ρ²)^n y² (1 − (y²)^N)/(1 − y²)` (`y² = (ρ²)^T`). -/
theorem crowd_moments {ξ : ℕ → Ω → ℝ} {p ρ : ℝ} (hmeas : ∀ k, Measurable (ξ k))
    (hbin : ∀ k ω, ξ k ω = 0 ∨ ξ k ω = 1) (hp : ∀ k, ∫ ω, ξ k ω ∂μ = p)
    (hind : Pairwise fun i j => ξ i ⟂ᵢ[μ] ξ j) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1) {T : ℕ} (hT : 0 < T) (n N : ℕ) :
    ∫ ω, crowd ξ (fun m => ρ ^ m) T n N ω ∂μ = p * (ρ ^ n * ρ ^ T * (1 - (ρ ^ T) ^ N) / (1 - ρ ^ T)) ∧
      Var[crowd ξ (fun m => ρ ^ m) T n N; μ]
        = p * (1 - p) * ((ρ ^ 2) ^ n * (ρ ^ 2) ^ T * (1 - ((ρ ^ 2) ^ T) ^ N) / (1 - (ρ ^ 2) ^ T)) := by
  have hy1 : ρ ^ T < 1 := pow_lt_one₀ hρ0 hρ1 hT.ne'
  have hρ2 : ρ ^ 2 < 1 := pow_lt_one₀ hρ0 hρ1 two_ne_zero
  have hy2 : (ρ ^ 2) ^ T < 1 := pow_lt_one₀ (sq_nonneg ρ) hρ2 hT.ne'
  refine ⟨?_, ?_⟩
  · rw [crowd_mean hmeas hbin hp, geom_train_sum T n N hy1.ne]
  · rw [crowd_variance hmeas hbin hp hind]
    have e : ∀ k : ℕ, (ρ ^ (n + (k + 1) * T)) ^ 2 = (ρ ^ 2) ^ (n + (k + 1) * T) :=
      fun k => pow_right_comm ρ _ 2
    rw [Finset.sum_congr rfl (fun k _ => e k), geom_train_sum T n N hy2.ne]

end Crowd

/-- **THE INFINITE TRAIN.** As the number of earlier trials grows, the finite-train moments of `crowd_moments` tend to
the report's `p ρ^n y/(1 − y)` and `p (1 − p) ρ^(2n) y²/(1 − y²)` (written `(ρ²)^n (ρ²)^T/(1 − (ρ²)^T)`). -/
theorem crowd_moments_limit (p : ℝ) {ρ : ℝ} (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1) {T : ℕ} (hT : 0 < T) (n : ℕ) :
    Tendsto (fun N : ℕ => p * (ρ ^ n * ρ ^ T * (1 - (ρ ^ T) ^ N) / (1 - ρ ^ T))) atTop
        (𝓝 (p * (ρ ^ n * ρ ^ T / (1 - ρ ^ T)))) ∧
      Tendsto (fun N : ℕ => p * (1 - p) * ((ρ ^ 2) ^ n * (ρ ^ 2) ^ T * (1 - ((ρ ^ 2) ^ T) ^ N) / (1 - (ρ ^ 2) ^ T)))
        atTop (𝓝 (p * (1 - p) * ((ρ ^ 2) ^ n * (ρ ^ 2) ^ T / (1 - (ρ ^ 2) ^ T)))) := by
  have lim : ∀ {y : ℝ} (c d : ℝ), 0 ≤ y → y < 1 →
      Tendsto (fun N : ℕ => d * (c * (1 - y ^ N) / (1 - y))) atTop (𝓝 (d * (c / (1 - y)))) := by
    intro y c d hy0 hy1
    have h1 : Tendsto (fun N : ℕ => y ^ N) atTop (𝓝 0) := tendsto_pow_atTop_nhds_zero_of_lt_one hy0 hy1
    have h3 := (((h1.const_sub 1).const_mul c).div_const (1 - y)).const_mul d
    rw [sub_zero, mul_one] at h3
    exact h3
  have hy1 : ρ ^ T < 1 := pow_lt_one₀ hρ0 hρ1 hT.ne'
  have hρ2 : ρ ^ 2 < 1 := pow_lt_one₀ hρ0 hρ1 two_ne_zero
  have hy2 : (ρ ^ 2) ^ T < 1 := pow_lt_one₀ (sq_nonneg ρ) hρ2 hT.ne'
  exact ⟨lim _ _ (pow_nonneg hρ0 T) hy1, lim _ _ (pow_nonneg (sq_nonneg ρ) T) hy2⟩

/-! ## Part C — the between-context share of a band block -/

section Block

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {K : ℕ}

/-- The block's power, contexts equally likely: per context, the power of its mean reading `m c` plus its
within-context second moment `W c` (`power_split`, coordinate by coordinate). -/
noncomputable def blockPower (m : Fin K → E) (W : Fin K → ℝ) : ℝ := (1 / (K : ℝ)) * ∑ c, (‖m c‖ ^ 2 + W c)

/-- **`between_share_block` (report section 4.2, item 3).** `K ≥ 2` equally likely contexts; the block's mean reading
in context `c` is `m c`, with Gram matrix `⟪m c, m c'⟫ = Γ + G [c = c']` (the current home's signal `G` in its own
coordinate, a part `Γ` shared by every context); every context adds the same within-context power `V + F`. Then the
between-context power (DepthLaw's `betweenPower`) over the block's power is `(1 − 1/K) G/(Γ + G + V + F)`. -/
theorem between_share_block (hK : 2 ≤ K) {Γ G V F : ℝ} (m : Fin K → E)
    (hgram : ∀ c c', ⟪m c, m c'⟫ = Γ + if c = c' then G else 0) :
    DepthLaw.betweenPower m / blockPower m (fun _ => V + F) = (1 - 1 / (K : ℝ)) * G / (Γ + G + V + F) := by
  have hK0 : 0 < K := by omega
  have hK' : (K : ℝ) ≠ 0 := by exact_mod_cast hK0.ne'
  obtain ⟨htot, -, hbet⟩ := DepthLaw.gram_powers hK0 Γ G m hgram
  have htot' : (1 / (K : ℝ)) * ∑ c, ‖m c‖ ^ 2 = Γ + G := htot
  have hblock : blockPower m (fun _ => V + F) = Γ + G + V + F := by
    unfold blockPower
    show (1 / (K : ℝ)) * ∑ c, (‖m c‖ ^ 2 + (V + F)) = Γ + G + V + F
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_add,
      htot', ← mul_assoc, one_div_mul_cancel hK', one_mul]
    ring
  rw [hblock, hbet, sub_div, div_self hK']

/-- The same for DepthLaw's two-mode readings `√Γ e + √G u_c` (`e` a unit vector, the `u_c` orthonormal and orthogonal
to `e`). -/
theorem between_share_block_twoMode (hK : 2 ≤ K) {Γ G V F : ℝ} (hΓ : 0 ≤ Γ) (hG : 0 ≤ G) (e : E) (u : Fin K → E)
    (he : ⟪e, e⟫ = 1) (heu : ∀ c, ⟪e, u c⟫ = 0) (hu : ∀ c c', ⟪u c, u c'⟫ = if c = c' then 1 else 0) :
    DepthLaw.betweenPower (DepthLaw.twoModeReading Γ G e u)
        / blockPower (DepthLaw.twoModeReading Γ G e u) (fun _ => V + F)
      = (1 - 1 / (K : ℝ)) * G / (Γ + G + V + F) :=
  between_share_block hK _ (DepthLaw.twoModeReading_gram hΓ hG e u he heu hu)

end Block

/-! ## Part D — the band weight -/

/-- **THE BAND WEIGHT** (the report's `w_b`): `d²/(d² + V + F)` when the deviation `d` is above the floor `φ`, else
`0`. -/
noncomputable def bandWeight (φ V F d : ℝ) : ℝ := if φ < d then d ^ 2 / (d ^ 2 + V + F) else 0

theorem bandWeight_nonneg {φ V F d : ℝ} (hVF : 0 ≤ V + F) : 0 ≤ bandWeight φ V F d := by
  unfold bandWeight
  split_ifs
  · exact div_nonneg (sq_nonneg d) (by linarith [sq_nonneg d])
  · exact le_refl 0

theorem bandWeight_le_one {φ V F d : ℝ} (hVF : 0 ≤ V + F) : bandWeight φ V F d ≤ 1 := by
  unfold bandWeight
  split_ifs
  · exact div_le_one_of_le₀ (by linarith) (by linarith [sq_nonneg d])
  · exact zero_le_one

/-- **AT OR BELOW THE FLOOR THE WEIGHT VANISHES.** -/
theorem bandWeight_eq_zero_of_le {φ V F d : ℝ} (hd : d ≤ φ) : bandWeight φ V F d = 0 := by
  unfold bandWeight
  rw [if_neg (not_lt.mpr hd)]

/-- The weight never exceeds the unfloored ratio `d²/(d² + V + F)`. -/
theorem bandWeight_le_ratio {φ V F d : ℝ} (hVF : 0 ≤ V + F) : bandWeight φ V F d ≤ d ^ 2 / (d ^ 2 + V + F) := by
  unfold bandWeight
  split_ifs
  · exact le_refl _
  · exact div_nonneg (sq_nonneg d) (by linarith [sq_nonneg d])

/-- **A FLOOR ON THE WEIGHT.** If `0 ≤ φ < d_lo ≤ d` and `0 ≤ V + F ≤ Q`, then `w ≥ d_lo²/(d_lo² + Q)`. -/
theorem bandWeight_ge {φ V F d dlo Q : ℝ} (hφ0 : 0 ≤ φ) (hφ : φ < dlo) (hd : dlo ≤ d) (hVF0 : 0 ≤ V + F)
    (hQ : V + F ≤ Q) : dlo ^ 2 / (dlo ^ 2 + Q) ≤ bandWeight φ V F d := by
  unfold bandWeight
  rw [if_pos (lt_of_lt_of_le hφ hd)]
  have hdlo : 0 < dlo := lt_of_le_of_lt hφ0 hφ
  have hd2 : dlo ^ 2 ≤ d ^ 2 := pow_le_pow_left₀ hdlo.le hd 2
  have hdlo2 : 0 < dlo ^ 2 := pow_pos hdlo 2
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith [mul_le_mul hd2 hQ hVF0 (by linarith : (0 : ℝ) ≤ d ^ 2)]

/-- **THE BLOCK'S SHARE IS AT LEAST THE WEIGHT.** With no shared part (`Γ = 0`) and the current home's signal
`G = d²`, the block's between-context share is at least `(1 − 1/K)` times the band weight (the floor only removes). -/
theorem block_share_ge_weight {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {K : ℕ} (hK : 2 ≤ K)
    {φ V F d : ℝ} (hVF : 0 ≤ V + F) (m : Fin K → E)
    (hgram : ∀ c c', ⟪m c, m c'⟫ = if c = c' then d ^ 2 else 0) :
    (1 - 1 / (K : ℝ)) * bandWeight φ V F d ≤ DepthLaw.betweenPower m / blockPower m (fun _ => V + F) := by
  have h := between_share_block hK (Γ := 0) (G := d ^ 2) (V := V) (F := F) m
    (by intro c c'; rw [hgram, zero_add])
  rw [h, zero_add, mul_div_assoc]
  have hK1 : 0 ≤ 1 - 1 / (K : ℝ) := by
    have : (2 : ℝ) ≤ K := by exact_mod_cast hK
    rw [sub_nonneg, div_le_one (by linarith)]
    linarith
  exact mul_le_mul_of_nonneg_left (bandWeight_le_ratio hVF) hK1

/-! ## Part E — bounds on the deviation: the slow edge and the floor under the window -/

theorem one_sub_exp_neg_le (r : ℝ) : 1 - exp (-r) ≤ r := by
  linarith [Real.add_one_le_exp (-r)]

/-- `e^(−r) ≤ 1 − r + r²/2` for `r ≥ 0`. -/
theorem exp_neg_le_quad {r : ℝ} (hr : 0 ≤ r) : exp (-r) ≤ 1 - r + r ^ 2 / 2 := by
  have hq := Real.quadratic_le_exp_of_nonneg hr
  have h1 : exp (-r) * exp r = 1 := by rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
  have hpos : 0 < 1 + r + r ^ 2 / 2 := by linarith [sq_nonneg r]
  have h3 : (1 - r + r ^ 2 / 2) * (1 + r + r ^ 2 / 2) = 1 + r ^ 4 / 4 := by ring
  have h4 : exp (-r) * (1 + r + r ^ 2 / 2) ≤ (1 - r + r ^ 2 / 2) * (1 + r + r ^ 2 / 2) := by
    rw [h3]
    have h5 : 0 ≤ r ^ 4 / 4 := by positivity
    have h6 : exp (-r) * (1 + r + r ^ 2 / 2) ≤ exp (-r) * exp r :=
      mul_le_mul_of_nonneg_left hq (exp_pos _).le
    linarith
  exact le_of_mul_le_mul_right h4 hpos

/-- `e^(−x/(1 − x)) ≤ 1 − x` for `0 ≤ x < 1`. -/
theorem exp_neg_div_le {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x < 1) : exp (-(x / (1 - x))) ≤ 1 - x := by
  have h1x : 0 < 1 - x := by linarith
  have hu : 0 ≤ x / (1 - x) := div_nonneg hx0 h1x.le
  have hq := Real.add_one_le_exp (x / (1 - x))
  have h1 : exp (-(x / (1 - x))) * exp (x / (1 - x)) = 1 := by
    rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
  have h2 : (1 - x) * (x / (1 - x) + 1) = 1 := by
    rw [mul_add, mul_div_cancel₀ x h1x.ne', mul_one]; ring
  have h3 : exp (-(x / (1 - x))) * (x / (1 - x) + 1) ≤ (1 - x) * (x / (1 - x) + 1) := by
    rw [h2]
    calc exp (-(x / (1 - x))) * (x / (1 - x) + 1) ≤ exp (-(x / (1 - x))) * exp (x / (1 - x)) :=
          mul_le_mul_of_nonneg_left hq (exp_pos _).le
      _ = 1 := h1
  exact le_of_mul_le_mul_right h3 (by linarith)

/-- `(e^(−r))^n = e^(−n r)`. -/
theorem exp_neg_pow (r : ℝ) (n : ℕ) : exp (-r) ^ n = exp (-((n : ℝ) * r)) := by
  rw [← Real.exp_nat_mul]; congr 1; ring

/-- **THE GAP ENVELOPE.** For `0 ≤ s ≤ 1` and any real `a`, `g(z) = e^(−z) − a e^(−s z)` satisfies, for `z ≥ z₀`,
`g(z) ≤ e^(−s (z − z₀)) g(z₀)`; so a nonnegative bound on `g(z₀)` holds at every `z ≥ z₀`. -/
theorem gap_envelope {a s z0 z Φ : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hz : z0 ≤ z) (hΦ : 0 ≤ Φ)
    (h0 : exp (-z0) - a * exp (-(s * z0)) ≤ Φ) : exp (-z) - a * exp (-(s * z)) ≤ Φ := by
  have ht : 0 ≤ z - z0 := by linarith
  have e1 : exp (-z) = exp (-z0) * exp (-(z - z0)) := by rw [← Real.exp_add]; congr 1; ring
  have e2 : exp (-(s * z)) = exp (-(s * z0)) * exp (-(s * (z - z0))) := by
    rw [← Real.exp_add]; congr 1; ring
  have m1 : exp (-(z - z0)) ≤ exp (-(s * (z - z0))) :=
    Real.exp_le_exp.mpr (by nlinarith [mul_nonneg (sub_nonneg.mpr hs1) ht])
  have m2 : exp (-(s * (z - z0))) ≤ 1 := Real.exp_le_one_iff.mpr (by nlinarith [mul_nonneg hs0 ht])
  have p1 := exp_pos (-z0)
  have p2 := exp_pos (-(s * (z - z0)))
  have key : exp (-z) - a * exp (-(s * z)) ≤ exp (-(s * (z - z0))) * (exp (-z0) - a * exp (-(s * z0))) := by
    rw [e1, e2]
    nlinarith [mul_le_mul_of_nonneg_left m1 p1.le]
  rcases le_or_gt 0 (exp (-z0) - a * exp (-(s * z0))) with hg | hg
  · have := mul_le_of_le_one_left hg m2
    linarith
  · have := mul_neg_of_pos_of_neg p2 hg
    linarith

/-- **THE DEVIATION FALLS BELOW THE FLOOR WHERE THE GAP IS SMALL.** A band of rate `r > 0` (bell factor `e^(−r)`) and
average rate `0 ≤ α < 1` with `κ = r − α − r²/2 > 0`: if
`r e^(−n r) − α e^(−n α/(1 − α)) ≤ φ κ` (`φ ≥ 0`), then `d_n ≤ φ A`. (Exact closed form, `1 − e^(−r) ≤ r`,
`(1 − α)^n ≥ e^(−n α/(1 − α))` and `(1 − α) − e^(−r) ≥ κ`.) -/
theorem dev_le_floor_of_gap {A r α φ : ℝ} (hA : 0 ≤ A) (hr : 0 < r) (hα0 : 0 ≤ α) (hα1 : α < 1) (hφ : 0 ≤ φ)
    (hκ : 0 < r - α - r ^ 2 / 2) (n : ℕ)
    (hgap : r * exp (-((n : ℝ) * r)) - α * exp (-((n : ℝ) * (α / (1 - α)))) ≤ φ * (r - α - r ^ 2 / 2)) :
    AdaptationHorizon.dev A (exp (-r)) α n ≤ φ * A := by
  have key := dev_mul_closed A (exp (-r)) α n
  rw [exp_neg_pow] at key
  have hq := exp_neg_le_quad hr.le
  have h1ρ := one_sub_exp_neg_le r
  have hβ : exp (-((n : ℝ) * (α / (1 - α)))) ≤ (1 - α) ^ n := by
    rw [← exp_neg_pow]
    exact pow_le_pow_left₀ (exp_pos _).le (exp_neg_div_le hα0 hα1) n
  have hgapρ : r - α - r ^ 2 / 2 ≤ (1 - α) - exp (-r) := by linarith
  have hpos : 0 < (1 - α) - exp (-r) := by linarith
  have hz := exp_pos (-((n : ℝ) * r))
  have hnum : ((1 - exp (-r)) * exp (-((n : ℝ) * r)) - α * (1 - α) ^ n) * A
      ≤ (r * exp (-((n : ℝ) * r)) - α * exp (-((n : ℝ) * (α / (1 - α))))) * A := by
    refine mul_le_mul_of_nonneg_right ?_ hA
    have := mul_le_mul_of_nonneg_right h1ρ hz.le
    have := mul_le_mul_of_nonneg_left hβ hα0
    linarith
  have hgapA := mul_le_mul_of_nonneg_right hgap hA
  have hφA : (φ * (r - α - r ^ 2 / 2)) * A ≤ (φ * ((1 - α) - exp (-r))) * A :=
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hgapρ hφ) hA
  have h3 : ((1 - α) - exp (-r)) * AdaptationHorizon.dev A (exp (-r)) α n ≤ ((1 - α) - exp (-r)) * (φ * A) := by
    rw [key]
    linarith
  exact le_of_mul_le_mul_left h3 hpos

/-- **THE SLOW EDGE (general form).** A band of rate `0 < r ≤ 1` whose own average adapts at `r/3` (DESIGN 11.157's
`c = 3`): if `e^(−z₀) − (1/3) e^(−z₀/(3 − r)) ≤ φ (2/3 − r/2)` (`φ ≥ 0`), then `d_n ≤ φ A` at every onset with
`n r ≥ z₀` (`n = D − 1`). -/
theorem slow_edge_of {A r φ z0 : ℝ} (hA : 0 ≤ A) (hr : 0 < r) (hr1 : r ≤ 1) (hφ : 0 ≤ φ)
    (h0 : exp (-z0) - 1 / 3 * exp (-(1 / (3 - r) * z0)) ≤ φ * (2 / 3 - r / 2)) (n : ℕ)
    (hn : z0 ≤ (n : ℝ) * r) : AdaptationHorizon.dev A (exp (-r)) (r / 3) n ≤ φ * A := by
  have h3r : 0 < 3 - r := by linarith
  have hs0 : 0 ≤ 1 / (3 - r) := (div_pos one_pos h3r).le
  have hs1 : 1 / (3 - r) ≤ 1 := by rw [div_le_one h3r]; linarith
  have hΦ : 0 ≤ φ * (2 / 3 - r / 2) := mul_nonneg hφ (by linarith)
  have henv := gap_envelope (a := 1 / 3) hs0 hs1 hn hΦ h0
  have h1 : (r / 3) / (1 - r / 3) = r / (3 - r) := by
    rw [div_eq_div_iff (by linarith : (0 : ℝ) < 1 - r / 3).ne' h3r.ne']; ring
  have e : (n : ℝ) * ((r / 3) / (1 - r / 3)) = 1 / (3 - r) * ((n : ℝ) * r) := by
    rw [h1]; ring
  have hr2 : r ^ 2 ≤ r := by nlinarith
  refine dev_le_floor_of_gap hA hr (div_pos hr (by norm_num)).le (by linarith) hφ (by linarith) n ?_
  rw [e]
  have := mul_le_mul_of_nonneg_left henv hr.le
  linarith

theorem exp_neg_11_10_le : exp (-(11 / 10 : ℝ)) ≤ 100 / 299 := by
  have h1 := Real.exp_one_gt_d9
  have h2 := Real.add_one_le_exp (1 / 10 : ℝ)
  have e : exp (11 / 10 : ℝ) = exp 1 * exp (1 / 10) := by rw [← Real.exp_add]; norm_num
  have h3 : (299 / 100 : ℝ) ≤ exp (11 / 10) := by
    rw [e]; nlinarith [exp_pos (1 / 10 : ℝ), exp_pos (1 : ℝ)]
  rw [Real.exp_neg]
  calc (exp (11 / 10))⁻¹ ≤ (299 / 100 : ℝ)⁻¹ := inv_anti₀ (by norm_num) h3
    _ = 100 / 299 := by norm_num

theorem exp_neg_10_27_ge : (6856 / 10000 : ℝ) ≤ exp (-(10 / 27)) := by
  have h1 : (26 / 27 : ℝ) ≤ exp (-(1 / 27)) := by linarith [Real.add_one_le_exp (-(1 / 27) : ℝ)]
  have h2 : (26 / 27 : ℝ) ^ 10 ≤ exp (-(1 / 27)) ^ 10 := pow_le_pow_left₀ (by norm_num) h1 10
  rw [exp_neg_pow] at h2
  have h3 : exp (-(((10 : ℕ) : ℝ) * (1 / 27))) = exp (-(10 / 27)) := by norm_num
  rw [h3] at h2
  have h4 : (6856 / 10000 : ℝ) ≤ (26 / 27) ^ 10 := by norm_num
  exact le_trans h4 h2

theorem exp_neg_5_8_ge : (100 / 187 : ℝ) ≤ exp (-(5 / 8)) := by
  have h := Real.exp_bound' (x := 5 / 8) (n := 4) (by norm_num) (by norm_num) (by norm_num)
  norm_num [Finset.sum_range_succ, Nat.factorial] at h
  have h2 : exp (5 / 8 : ℝ) ≤ 187 / 100 := by linarith
  rw [Real.exp_neg]
  calc (100 / 187 : ℝ) = (187 / 100 : ℝ)⁻¹ := by norm_num
    _ ≤ (exp (5 / 8))⁻¹ := inv_anti₀ (exp_pos _) h2

theorem exp_neg_two_le : exp (-2 : ℝ) ≤ 1 / 6 := by
  have h1 := Real.exp_one_gt_d9
  have e : exp (2 : ℝ) = exp 1 * exp 1 := by rw [← Real.exp_add]; norm_num
  have h2 : (6 : ℝ) ≤ exp 2 := by rw [e]; nlinarith
  rw [Real.exp_neg]
  calc (exp 2)⁻¹ ≤ (6 : ℝ)⁻¹ := inv_anti₀ (by norm_num) h2
    _ = 1 / 6 := by norm_num

/-- **THE SLOW EDGE, AS BUILT.** A band of rate `0 < r ≤ 3/100` whose average adapts at `r/3` (as built for every band
with `r/3 ≤ 1/100`, bands 3-5) has a deviation at most one sixth of the strike at every onset with
`(D − 1) r = n r ≥ 11/10`: past `z = 11/10` the strike is at or below a floor of `A/6`. -/
theorem slow_edge {A r : ℝ} (hA : 0 ≤ A) (hr : 0 < r) (hr3 : r ≤ 3 / 100) (n : ℕ) (hn : 11 / 10 ≤ (n : ℝ) * r) :
    AdaptationHorizon.dev A (exp (-r)) (r / 3) n ≤ 1 / 6 * A := by
  refine slow_edge_of hA hr (by linarith) (by norm_num) ?_ n hn
  have hE1 := exp_neg_11_10_le
  have hs' : 1 / (3 - r) ≤ 100 / 297 := by
    rw [div_le_div_iff₀ (by linarith) (by norm_num)]; linarith
  have hs : 1 / (3 - r) * (11 / 10) ≤ 10 / 27 := by
    calc 1 / (3 - r) * (11 / 10) ≤ 100 / 297 * (11 / 10) := mul_le_mul_of_nonneg_right hs' (by norm_num)
      _ = 10 / 27 := by norm_num
  have hE2 : (6856 / 10000 : ℝ) ≤ exp (-(1 / (3 - r) * (11 / 10))) :=
    le_trans exp_neg_10_27_ge (Real.exp_le_exp.mpr (by linarith))
  linarith

/-- The average of a nonnegative excess gains at most `α A (1 − ρ^n)/(1 − ρ)`: `(1 − ρ) m_n ≤ α A (1 − ρ^n)`. -/
theorem avg_mul_le {A ρ α : ℝ} (hA : 0 ≤ A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) (n : ℕ) :
    (1 - ρ) * AdaptationHorizon.avg A ρ α n ≤ α * A * (1 - ρ ^ n) := by
  induction n with
  | zero => simp [AdaptationHorizon.avg]
  | succ n ih =>
    have hm := AdaptationHorizon.avg_nonneg hA hρ0 hα0 hα1 n
    have h1 : 0 ≤ (1 - ρ) * (α * AdaptationHorizon.avg A ρ α n) :=
      mul_nonneg (by linarith) (mul_nonneg hα0 hm)
    simp only [AdaptationHorizon.avg]
    rw [AdaptationHorizon.excess_eq, pow_succ]
    linarith [ih, h1]

/-- `(1 − ρ) d_n ≥ (1 − ρ) ρ^n A − α A (1 − ρ^n)`. -/
theorem dev_ge_geom {A ρ α : ℝ} (hA : 0 ≤ A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) (n : ℕ) :
    (1 - ρ) * (ρ ^ n * A) - α * A * (1 - ρ ^ n) ≤ (1 - ρ) * AdaptationHorizon.dev A ρ α n := by
  have h := avg_mul_le hA hρ0 hρ1 hα0 hα1 n
  unfold AdaptationHorizon.dev
  rw [AdaptationHorizon.excess_eq]
  linarith

/-- **THE FLOOR UNDER THE WINDOW.** A unit strike on a band of rate `0 < r ≤ 1/24` with any average adapting at
`0 ≤ α ≤ r/3` (the as-built `min(1/100, r/3)` included) is read at a deviation of at least `3/8` at every onset with
`n r ≤ 5/8`. -/
theorem window_floor {r α : ℝ} (hr : 0 < r) (hr24 : r ≤ 1 / 24) (hα0 : 0 ≤ α) (hα : α ≤ r / 3) (n : ℕ)
    (hz : (n : ℝ) * r ≤ 5 / 8) : 3 / 8 ≤ AdaptationHorizon.dev 1 (exp (-r)) α n := by
  have hρ0 : 0 ≤ exp (-r) := (exp_pos _).le
  have hρ1 : exp (-r) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have hα1 : α ≤ 1 := by linarith
  have key := dev_ge_geom (A := 1) zero_le_one hρ0 hρ1 hα0 hα1 n
  rw [exp_neg_pow] at key
  have hnr0 : 0 ≤ (n : ℝ) * r := mul_nonneg (Nat.cast_nonneg n) hr.le
  have hE58 : exp (-(5 / 8)) ≤ exp (-((n : ℝ) * r)) := Real.exp_le_exp.mpr (by linarith)
  have hE1 : exp (-((n : ℝ) * r)) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have hElo : 100 / 187 ≤ exp (-((n : ℝ) * r)) := le_trans exp_neg_5_8_ge hE58
  have hq := exp_neg_le_quad hr.le
  have hqlo : r - r ^ 2 / 2 ≤ 1 - exp (-r) := by linarith
  have hr2 : r ^ 2 ≤ r / 24 := by nlinarith
  have hqpos : 0 < 1 - exp (-r) := by linarith
  have s1 : α * (1 - exp (-((n : ℝ) * r))) ≤ r / 3 * (1 - exp (-((n : ℝ) * r))) :=
    mul_le_mul_of_nonneg_right hα (by linarith)
  have s2 : (r - r ^ 2 / 2) * (exp (-((n : ℝ) * r)) - 3 / 8) ≤ (1 - exp (-r)) * (exp (-((n : ℝ) * r)) - 3 / 8) :=
    mul_le_mul_of_nonneg_right hqlo (by linarith)
  have s3a : 47 / 48 * (exp (-((n : ℝ) * r)) - 3 / 8) ≤ (1 - r / 2) * (exp (-((n : ℝ) * r)) - 3 / 8) :=
    mul_le_mul_of_nonneg_right (by linarith) (by linarith)
  have s3b : 0 ≤ r * ((1 - r / 2) * (exp (-((n : ℝ) * r)) - 3 / 8) - (1 - exp (-((n : ℝ) * r))) / 3) :=
    mul_nonneg hr.le (by linarith)
  have s3 : r / 3 * (1 - exp (-((n : ℝ) * r))) ≤ (r - r ^ 2 / 2) * (exp (-((n : ℝ) * r)) - 3 / 8) := by
    linarith [s3b]
  have h3 : (1 - exp (-r)) * (3 / 8) ≤ (1 - exp (-r)) * AdaptationHorizon.dev 1 (exp (-r)) α n := by
    linarith [key, s1, s2, s3]
  exact le_of_mul_le_mul_left h3 hqpos

/-! ## Part F — the as-built window, and BandHandoff's two hypotheses derived -/

/-- **THE AS-BUILT WINDOW AT LAG `n`**, as a function of `z = n r`: the weight of a band of rate `r = z/n` (bell factor
`e^(−r)`, its average adapting at `min(1/100, r/3)`, organism.py :3037-3041 as quoted by the report), read with a unit
strike `n` onsets after it, floor `φ`, crowding `V z` and above-floor power `F`. -/
noncomputable def asBuiltWindow (n : ℕ) (φ F : ℝ) (V : ℝ → ℝ) (z : ℝ) : ℝ :=
  bandWeight φ (V z) F (AdaptationHorizon.dev 1 (exp (-(z / n))) (min (1 / 100) (z / n / 3)) n)

/-- At the band's own argument `z = n r₀/3^b` the window is band `b`'s weight: rate `r₀/3^b`. -/
theorem asBuiltWindow_at_band {n : ℕ} (hn : n ≠ 0) (φ F : ℝ) (V : ℝ → ℝ) (r₀ : ℝ) (b : ℕ) :
    asBuiltWindow n φ F V ((n : ℝ) * r₀ / 3 ^ b)
      = bandWeight φ (V ((n : ℝ) * r₀ / 3 ^ b)) F
          (AdaptationHorizon.dev 1 (exp (-(r₀ / 3 ^ b))) (min (1 / 100) (r₀ / 3 ^ b / 3)) n) := by
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hn
  have e : (n : ℝ) * r₀ / 3 ^ b / n = r₀ / 3 ^ b := by
    rw [mul_div_assoc, mul_div_cancel_left₀ _ hn']
  unfold asBuiltWindow
  rw [e]

theorem asBuiltWindow_nonneg {n : ℕ} {φ F : ℝ} {V : ℝ → ℝ} (hV : ∀ z, 0 ≤ V z + F) (z : ℝ) :
    0 ≤ asBuiltWindow n φ F V z :=
  bandWeight_nonneg (hV z)

/-- **THE SLOW EDGE OF THE AS-BUILT WINDOW** (BandHandoff's `window_sum_eq_zero` hypothesis, derived). At every lag
`n ≥ 67` and floor `1/6`, the window vanishes for every `z > 11/10`: whether the band's average is on its own clock
(`r ≤ 3/100`: `slow_edge`) or clamped at `1/100` (`r > 3/100`, so `z > 2`: the bell's own decay `e^(−z) ≤ e^(−2)`). -/
theorem asBuiltWindow_eq_zero {n : ℕ} (hn : 67 ≤ n) (F : ℝ) (V : ℝ → ℝ) {z : ℝ} (hz : 11 / 10 < z) :
    asBuiltWindow n (1 / 6) F V z = 0 := by
  unfold asBuiltWindow
  apply bandWeight_eq_zero_of_le
  have hn67 : (67 : ℝ) ≤ n := by exact_mod_cast hn
  have hn0 : (0 : ℝ) < n := by linarith
  have hr : 0 < z / n := div_pos (by linarith) hn0
  have hnr : (n : ℝ) * (z / n) = z := mul_div_cancel₀ z hn0.ne'
  rcases le_or_gt (z / n) (3 / 100) with h | h
  · have hmin : min (1 / 100 : ℝ) (z / n / 3) = z / n / 3 := min_eq_right (by linarith)
    rw [hmin]
    have := slow_edge zero_le_one hr h n (by rw [hnr]; linarith)
    linarith
  · have hα0 : 0 ≤ min (1 / 100 : ℝ) (z / n / 3) := le_min (by norm_num) (div_pos hr (by norm_num)).le
    have hα1 : min (1 / 100 : ℝ) (z / n / 3) ≤ 1 := (min_le_left _ _).trans (by norm_num)
    have h1 := AdaptationHorizon.dev_le_excess zero_le_one (exp_pos (-(z / n))).le hα0 hα1 n
    rw [exp_neg_pow, hnr, mul_one] at h1
    have hz2 : 2 < z := by
      have h4 : (3 / 100 : ℝ) * n < z / n * n := mul_lt_mul_of_pos_right h hn0
      rw [div_mul_cancel₀ z hn0.ne'] at h4
      linarith
    have h2 : exp (-z) ≤ exp (-2) := Real.exp_le_exp.mpr (by linarith)
    linarith [exp_neg_two_le]

/-- **THE FLOOR ON THE AS-BUILT WINDOW** (BandHandoff's `window_sum_ge` hypothesis, derived given a bound on the
crowding). At every lag `n ≥ 15`, floor `1/6`, and every `z ∈ [5/24, 5/8]` where `0 ≤ V z + F ≤ Q`, the window is at
least `(3/8)²/((3/8)² + Q)`. -/
theorem asBuiltWindow_ge {n : ℕ} (hn : 15 ≤ n) {F Q : ℝ} {V : ℝ → ℝ} {z : ℝ} (hz1 : 5 / 24 ≤ z) (hz2 : z ≤ 5 / 8)
    (hVF0 : 0 ≤ V z + F) (hQ : V z + F ≤ Q) :
    (3 / 8) ^ 2 / ((3 / 8) ^ 2 + Q) ≤ asBuiltWindow n (1 / 6) F V z := by
  unfold asBuiltWindow
  have hn15 : (15 : ℝ) ≤ n := by exact_mod_cast hn
  have hn0 : (0 : ℝ) < n := by linarith
  have hr : 0 < z / n := div_pos (by linarith) hn0
  have hr24 : z / n ≤ 1 / 24 := by
    rw [div_le_iff₀ hn0]; linarith
  have hnr : (n : ℝ) * (z / n) = z := mul_div_cancel₀ z hn0.ne'
  have hα0 : 0 ≤ min (1 / 100 : ℝ) (z / n / 3) := le_min (by norm_num) (div_pos hr (by norm_num)).le
  have hα : min (1 / 100 : ℝ) (z / n / 3) ≤ z / n / 3 := min_le_right _ _
  have hd := window_floor hr hr24 hα0 hα n (by rw [hnr]; exact hz2)
  exact bandWeight_ge (by norm_num) (by norm_num) hd hVF0 hQ

/-- **THE HAND-OFF ON THE DERIVED WINDOW.** BandHandoff's `window_sum_ge` with the as-built window at lag `n ≥ 15`:
bands of rates `r₀/3^b`, `b ≤ B`, with the fastest past `5/24` and the slowest not past `5/8`, have weights summing to
at least `(3/8)²/((3/8)² + Q)`, given `V z + F ≥ 0` everywhere and `≤ Q` on `[5/24, 5/8]`. -/
theorem bank_window_sum_ge {n : ℕ} (hn : 15 ≤ n) {r₀ F Q : ℝ} {V : ℝ → ℝ} (hV : ∀ z, 0 ≤ V z + F)
    (hQ : ∀ z, 5 / 24 ≤ z → z ≤ 5 / 8 → V z + F ≤ Q) (B : ℕ) (hlo : 5 / 24 ≤ (n : ℝ) * r₀)
    (hhi : (n : ℝ) * r₀ / 3 ^ B ≤ 5 / 8) :
    (3 / 8) ^ 2 / ((3 / 8) ^ 2 + Q)
      ≤ ∑ b ∈ Finset.range (B + 1), asBuiltWindow n (1 / 6) F V ((n : ℝ) * r₀ / 3 ^ b) :=
  BandHandoff.window_sum_ge (asBuiltWindow_nonneg hV)
    (fun z h1 h2 => asBuiltWindow_ge hn h1 h2 (hV z) (hQ z h1 h2)) (by norm_num) B hlo hhi

/-- **THE SLOW EDGE OF A FIXED BANK, DERIVED.** BandHandoff's `window_sum_eq_zero` with the as-built window at lag
`n ≥ 67`: once the slowest band's argument `n r₀/3^B` is past `11/10`, every band's weight is zero. -/
theorem bank_window_sum_eq_zero {n : ℕ} (hn : 67 ≤ n) {r₀ : ℝ} (hr₀ : 0 ≤ r₀) (F : ℝ) (V : ℝ → ℝ) (B : ℕ)
    (hpast : 11 / 10 < (n : ℝ) * r₀ / 3 ^ B) :
    ∑ b ∈ Finset.range (B + 1), asBuiltWindow n (1 / 6) F V ((n : ℝ) * r₀ / 3 ^ b) = 0 :=
  BandHandoff.window_sum_eq_zero (mul_nonneg (Nat.cast_nonneg n) hr₀)
    (fun _ hz => asBuiltWindow_eq_zero hn F V hz) B hpast

/-- **AS BUILT, SIX BANDS, INSIDE THE REACH.** Rates `1/(2·3^b)`, `b ≤ 5`: at every depth `D = n + 1` with
`16 ≤ D ≤ 304` the six weights sum to at least `(3/8)²/((3/8)² + Q)` (given the crowding bound). -/
theorem six_band_window_sum_ge {n : ℕ} (hn : 15 ≤ n) (hn' : n ≤ 303) {F Q : ℝ} {V : ℝ → ℝ}
    (hV : ∀ z, 0 ≤ V z + F) (hQ : ∀ z, 5 / 24 ≤ z → z ≤ 5 / 8 → V z + F ≤ Q) :
    (3 / 8) ^ 2 / ((3 / 8) ^ 2 + Q)
      ≤ ∑ b ∈ Finset.range (5 + 1), asBuiltWindow n (1 / 6) F V ((n : ℝ) * (1 / 2) / 3 ^ b) := by
  have h1 : (15 : ℝ) ≤ n := by exact_mod_cast hn
  have h2 : (n : ℝ) ≤ 303 := by exact_mod_cast hn'
  refine bank_window_sum_ge hn hV hQ 5 (by linarith) ?_
  rw [div_le_iff₀ (by norm_num)]
  norm_num
  linarith

/-- **AS BUILT, SIX BANDS, THE SLOW EDGE.** Rates `1/(2·3^b)`, `b ≤ 5`: at every depth `D = n + 1 ≥ 536` every band's
weight is zero (the slowest band's `z = (D − 1)/486` is past `11/10`). -/
theorem six_band_slow_edge {n : ℕ} (hn : 535 ≤ n) (F : ℝ) (V : ℝ → ℝ) :
    ∑ b ∈ Finset.range (5 + 1), asBuiltWindow n (1 / 6) F V ((n : ℝ) * (1 / 2) / 3 ^ b) = 0 := by
  refine bank_window_sum_eq_zero (by omega) (by norm_num) F V 5 ?_
  have h : (535 : ℝ) ≤ n := by exact_mod_cast hn
  rw [lt_div_iff₀ (by norm_num)]
  norm_num
  linarith

/-- The step window `w_min · 1[5/24 ≤ z ≤ 5/8]`: one function of `z`, as BandHandoff's theorems take it. -/
noncomputable def stepWindow (wmin z : ℝ) : ℝ := if 5 / 24 ≤ z ∧ z ≤ 5 / 8 then wmin else 0

/-- **ONE WINDOW FOR EVERY LAG.** The step window with `w_min = (3/8)²/((3/8)² + Q)` lies below the as-built window at
every lag `n ≥ 15` (given the crowding bound), so it can stand for the whole family in BandHandoff's single-`w`
theorems. -/
theorem stepWindow_le {n : ℕ} (hn : 15 ≤ n) {F Q : ℝ} {V : ℝ → ℝ} (hV : ∀ z, 0 ≤ V z + F)
    (hQ : ∀ z, 5 / 24 ≤ z → z ≤ 5 / 8 → V z + F ≤ Q) (z : ℝ) :
    stepWindow ((3 / 8) ^ 2 / ((3 / 8) ^ 2 + Q)) z ≤ asBuiltWindow n (1 / 6) F V z := by
  unfold stepWindow
  split_ifs with h
  · exact asBuiltWindow_ge hn h.1 h.2 (hV z) (hQ z h.1 h.2)
  · exact asBuiltWindow_nonneg hV z

/-! ## Bounded theorem-graph surface -/

def node_dev_closed : NodeMeta :=
  { decl := ``dev_closed, rung := 0, kind := .proven, root := .mathematics,
    imports := ["AdaptationHorizon's one-strike deviation recursion (model)"],
    title := "The deviation of a strike read against a slow average has the closed form d_n = ((1 - alpha)^n - (1 - rho)((1 - alpha)^n - rho^n)/((1 - alpha) - rho)) A for rho /= 1 - alpha (the report's formula, A = 1)",
    paper := "BandWindow.lean; AdaptationHorizon.lean; studies/d1247_rung128/sources/law_mechanism_first.md 4.2" }

def node_dev_stays_below : NodeMeta :=
  { decl := ``dev_stays_below, rung := 0, kind := .proven, root := .mathematics,
    imports := ["AdaptationHorizon's one-strike deviation recursion (model)"],
    title := "Once a strike's deviation is at or below a nonnegative floor it stays there at every later onset",
    paper := "BandWindow.lean; AdaptationHorizon.lean" }

def node_crowd_mean : NodeMeta :=
  { decl := ``crowd_mean, rung := 0, kind := .proven, root := .mathematics,
    title := "A train of {0,1} strikes with mean p, one per earlier trial, has summed response with mean p sum_k h(n + (k+1)T)",
    paper := "BandWindow.lean" }

def node_crowd_variance : NodeMeta :=
  { decl := ``crowd_variance, rung := 0, kind := .proven, root := .mathematics,
    title := "A pairwise independent train of {0,1} strikes with mean p has summed response with variance p(1 - p) sum_k h(n + (k+1)T)^2",
    paper := "BandWindow.lean" }

def node_crowd_moments : NodeMeta :=
  { decl := ``crowd_moments, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the crowd enters through the bell's excess rho^m (the report's model; under linear superposition it enters through the deviation)",
                "strikes Bernoulli(p) and pairwise independent across trials (contexts i.i.d. uniform gives p = 1/K)"],
    title := "Crowding by earlier trials: with the bell's excess, N earlier trials of length T give mean p rho^n y(1 - y^N)/(1 - y) and variance p(1 - p) rho^(2n) y^2 (1 - y^(2N))/(1 - y^2), y = rho^T",
    paper := "BandWindow.lean; studies/d1247_rung128/sources/law_mechanism_first.md 2.2, 4.2" }

def node_crowd_moments_limit : NodeMeta :=
  { decl := ``crowd_moments_limit, rung := 0, kind := .proven, root := .mathematics,
    title := "As the number of earlier trials grows the crowd's moments tend to the report's p rho^n y/(1 - y) and p(1 - p) rho^(2n) y^2/(1 - y^2)",
    paper := "BandWindow.lean; studies/d1247_rung128/sources/law_mechanism_first.md 4.2" }

def node_between_share_block : NodeMeta :=
  { decl := ``between_share_block, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the block's per-context mean readings have Gram matrix Gamma + G [c = c'] and every context adds the same within-context power V + F (model; Gamma = 0 when the slow average has absorbed every shared part)"],
    title := "In a band block with K equally likely contexts the between-context power over the block's power is (1 - 1/K) G/(Gamma + G + V + F)",
    paper := "BandWindow.lean; DepthLaw.lean (gram_powers); studies/d1247_rung128/sources/law_mechanism_first.md 4.2" }

def node_bandWeight_le_one : NodeMeta :=
  { decl := ``bandWeight_le_one, rung := 0, kind := .proven, root := .mathematics,
    title := "The band weight 1[d > phi] d^2/(d^2 + V + F) is at most 1 (and at least 0) when V + F >= 0",
    paper := "BandWindow.lean" }

def node_bandWeight_eq_zero_of_le : NodeMeta :=
  { decl := ``bandWeight_eq_zero_of_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The band weight is zero once the deviation is at or below the floor",
    paper := "BandWindow.lean" }

def node_slow_edge_of : NodeMeta :=
  { decl := ``slow_edge_of, rung := 0, kind := .proven, root := .mathematics,
    imports := ["AdaptationHorizon's one-strike deviation recursion; the band's average adapting at r/3 (DESIGN 11.157, c = 3)"],
    title := "THE SLOW EDGE: a band of rate r whose average adapts at r/3 reads a strike at or below a floor phi A at every onset with n r >= z0, once exp(-z0) - (1/3) exp(-z0/(3 - r)) <= phi (2/3 - r/2)",
    paper := "BandWindow.lean; AdaptationHorizon.lean" }

def node_slow_edge : NodeMeta :=
  { decl := ``slow_edge, rung := 0, kind := .proven, root := .unrooted,
    imports := ["AdaptationHorizon's one-strike deviation recursion; average at r/3 (as built for r/3 <= 1/100); a hard floor at one sixth of the strike (AdaptationHorizon's six-floor receipt)"],
    title := "As built: a band of rate r <= 3/100 reads a strike at or below one sixth of it at every onset with (D - 1) r >= 11/10",
    paper := "BandWindow.lean; studies/d1247_rung128/sources/law_mechanism_first.md 2.2" }

def node_window_floor : NodeMeta :=
  { decl := ``window_floor, rung := 0, kind := .proven, root := .mathematics,
    imports := ["AdaptationHorizon's one-strike deviation recursion"],
    title := "A unit strike on a band of rate r <= 1/24 with any average at most r/3 is read at a deviation of at least 3/8 at every onset with n r <= 5/8",
    paper := "BandWindow.lean; AdaptationHorizon.lean" }

def node_asBuiltWindow_eq_zero : NodeMeta :=
  { decl := ``asBuiltWindow_eq_zero, rung := 0, kind := .proven, root := .unrooted,
    imports := ["the as-built average min(1/100, r/3) (organism.py :3037-3041 as quoted by the report)",
                "a hard floor at one sixth of the strike"],
    title := "BandHandoff's window_sum_eq_zero hypothesis, derived: at every lag n >= 67 the as-built window vanishes for every z > 11/10",
    paper := "BandWindow.lean; BandHandoff.lean" }

def node_asBuiltWindow_ge : NodeMeta :=
  { decl := ``asBuiltWindow_ge, rung := 0, kind := .proven, root := .unrooted,
    imports := ["the crowding and above-floor power are bounded: 0 <= V z + F <= Q on [5/24, 5/8] (hypothesis; F fitted on 16-32 back: 0.49 at P48, 0.67 at P96)",
                "the as-built average min(1/100, r/3); a hard floor at one sixth of the strike"],
    title := "BandHandoff's window_sum_ge hypothesis, derived: at every lag n >= 15 the as-built window is at least (3/8)^2/((3/8)^2 + Q) on [5/24, 5/8]",
    paper := "BandWindow.lean; BandHandoff.lean" }

def node_bank_window_sum_ge : NodeMeta :=
  { decl := ``bank_window_sum_ge, rung := 0, kind := .proven, root := .unrooted,
    imports := ["the hypotheses of asBuiltWindow_ge (the crowding bound Q)"],
    title := "THE HAND-OFF ON THE DERIVED WINDOW: bands of rates r0/3^b have as-built weights summing to at least (3/8)^2/((3/8)^2 + Q) between the fastest band's entry and the slowest band's exit",
    paper := "BandWindow.lean; BandHandoff.lean" }

def node_six_band_slow_edge : NodeMeta :=
  { decl := ``six_band_slow_edge, rung := 0, kind := .proven, root := .unrooted,
    imports := ["the as-built bank has six bands, the slowest of rate 1/486 (organism.py; DepthLaw's header)",
                "the as-built average min(1/100, r/3); a hard floor at one sixth of the strike"],
    title := "As built, six bands: at every depth D >= 536 every band's derived weight is zero (the slowest band's z = (D - 1)/486 is past 11/10)",
    paper := "BandWindow.lean; BandHandoff.lean" }

def node_stepWindow_le : NodeMeta :=
  { decl := ``stepWindow_le, rung := 0, kind := .proven, root := .unrooted,
    imports := ["the hypotheses of asBuiltWindow_ge (the crowding bound Q)"],
    title := "One step window w_min 1[5/24 <= z <= 5/8] lies below the as-built window at every lag n >= 15",
    paper := "BandWindow.lean; BandHandoff.lean" }

end Foundation.Rung0.BandWindow
