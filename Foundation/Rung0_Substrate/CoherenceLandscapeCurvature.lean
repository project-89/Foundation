/-
Rung 0 (substrate) — COHERENCE LANDSCAPE 2D VON MISES FISHER–RAO GEOMETRY &
STRICT NEGATIVE GAUSSIAN CURVATURE THEOREM (Family 5).

Builds directly on Foundation's kernel-proven von Mises Bessel / susceptibility /
Turán / ChannelCapacity / CLR spine (`Bessel.lean`, `BesselDeriv.lean`,
`BesselFamily.lean`, `EntropySpectrum.lean`, `R0Monotone.lean`, `ProjectedAscent.lean`,
`BesselTuran.lean`, `ChannelCapacity.lean`, `CLR.lean`). Zero redefinition of `I0`,
`I1`, `R0`; zero `sorry`; standard axioms only.

WHAT IS PROVEN:
1. **Full-Circle 2D von Mises Fisher–Rao Metric (Arbitrary Mean Angle `μ ∈ ℝ`):**
   Explicitly defines the 2D von Mises density `vonMisesDensity K μ θ = exp(K cos(θ - μ)) / (2π I₀(K))`
   and exact log-likelihood score functions `scoreK K μ θ = cos(θ - μ) - R₀(K)` and
   `scoreMu K μ θ = K sin(θ - μ)`, proving `∂_K log p = scoreK` and `∂_μ log p = scoreMu`.
   Proves for EVERY `μ ∈ ℝ` on the full circle `[-π, π]` (via `2π`-periodicity and parity):
   - `fisherKK_fullCircle` (`K ≠ 0`): `∫_{-π}^{π} p(θ; K, μ) (∂_K log p)² dθ = gKK K`,
     where `gKK K := 1 - R₀(K)² - R₀(K)/K`. (Note: `gKK 0 = 1` is a division-by-zero junk value;
     the true `K → 0⁺` limit and second derivative at `0` is `R₀'(0) = 1/2`.)
   - `fisherMuMu_fullCircle`: `∫_{-π}^{π} p(θ; K, μ) (∂_μ log p)² dθ = gMuMu K = K · R₀(K)`.
   - `fisherKMu_fullCircle`: `∫_{-π}^{π} p(θ; K, μ) (∂_K log p)(∂_μ log p) dθ = 0`.
   - Half-circle `[0, π]` (`μ = 0`) expectation forms follow as immediate corollaries.
   - **Strict positive-definiteness** for all `K > 0`: `0 < gKK K`, `0 < gMuMu K`,
     `0 < gKK K * gMuMu K`, and `0 < vonMisesFisherForm K dK dMu` for `(dK, dMu) ≠ (0, 0)`.

2. **Global Strict Convexity, True Legendre–Fenchel Duality & Spine-Rooted CLR Hessian:**
   - `R0_neg`: `R₀(-K) = -R₀(K)` and `R0_strictMono`: `StrictMono R₀` on ALL of `ℝ`.
   - `logPartition_strictConvexOn_univ`: `ψ(K) = log I₀(K)` (up to additive `log 2π`) is
     strictly convex on ALL of `ℝ`, with `ψ'(K) = R₀(K)` everywhere and `ψ''(K) = gKK K > 0`
     on `(0, ∞)`.
   - `channelCapacity_eq_legendre_sup`: PROVES the true Legendre–Fenchel conjugate supremum
     property `∀ K K', K' * R₀(K) - ψ(K') ≤ channelCapacity K`, with strict inequality for
     `K' ≠ K` and exact attainment at `K' = K`, plus `channelCapacity_strictMonoOn` on `[0, ∞)`.
   - **Spine-rooted CLR Second Derivative & Equilibrium Hessian (`clrPotential_second_deriv`,
     `clrPotential_hessian_pos_at_fixedPoint`, `clrDrift_fixedPoint_iff_supercritical`):**
     Links `CLR.clrDrift_eq_neg_grad_vonMisesPotential` directly to `deriv (vonMisesPotential η r c) = -clrDrift η r c`,
     proves `HasDerivAt (deriv (vonMisesPotential η r c)) (η * (2 / r - c * gKK K)) K` for `K ≠ 0`,
     proves the exact supercritical iff `(∃ K, 0 < K ∧ clrDrift η r c K = 0) ↔ 4 < r * c` (and
     uniqueness when `4 < r * c`), and proves at EVERY positive equilibrium `clrDrift η r c K = 0`
     (`η > 0, c > 0, K > 0`, deriving `0 < r` automatically!) that
       `deriv (deriv (vonMisesPotential η r c)) K = (η * c / K) * (2 R₀(K) - K(1 - R₀(K)²)) > 0`.

3. **Exact 2D Diagonal Liouville/Brioschi Gaussian Curvature & Global Negative Curvature:**
   - Defines `diagonalBrioschiCurvature E G E' G' G'' := -(2 E G G'' - E G'² - E' G G') / (4 (E G)²)`
     and proves exact agreement with the Liouville orthogonal-coordinate formula
     `-(1 / (2 √(E G))) * d/dK (G' / √(E G))` (`hasDerivAt_liouville_diagonal`), PLUS the
     intrinsic `deriv`-only identity `vonMisesGaussianCurvature_eq_liouville_deriv` with no
     hand-supplied derivative functions!
   - Calibrated against FOUR constant-curvature models, including a NON-CONSTANT `E` model:
     polar ℝ² (`0`), unit sphere S² (`+1`), hyperbolic disk (`-1`), and Poincaré upper half-plane
     `E = G = 1/y²` (`-1`, testing the `E' G G'` term!).
   - Proves the exact two-factor algebraic decomposition:
       `vonMisesGaussianCurvature K = -(F₁(K) * F₂(K)) / (4 * (gKK K * gMuMu K)²)`,
     where `F₁(K) = 2 R₀(K) - K(1 - R₀(K)²)` (`> 0` for `K > 0` by `BesselTuran.scha_sharp`) and
     `F₂(K) = K(1 - R₀(K)⁴) - 2 R₀(K)` (`> 0` for `K > 0` by `curvatureFactor2_pos`, proved via
     `F₂(K) = K(I₂(K)/I₀(K) - R₀(K)⁴)` near `0⁺` and the Riccati differential barrier
     `F₂'(K) = 2 R₀²(1 - R₀²)² / (1 + R₀²) > 0` whenever `F₂(K) = 0`).
   - Proves **`vonMisesGaussianCurvature K < 0` for ALL `K ≠ 0`** (both `K > 0` and `K < 0`,
     while noting curvature approaches `0⁻` as `K → 0` and is NOT uniformly bounded away from `0`;
     `vonMisesGaussianCurvature 0 = 0` is a division-by-zero junk value coinciding with the limit).

NOTE ON `NodeMeta.imports`:
In Foundation, `NodeMeta.imports` records external/carried empirical imports (see `Tools/GenViews.lean`);
Lean kernel constant dependencies and `.rooted` provenance are mechanically verified by `Tools/GenViews.lean`
via `foundationDeps` and `reachesSpine` on the compiled `Environment`.

HARD BOUNDARY (do not round up):
- Proves the exact 2D Fisher–Rao Riemannian geometry and global negative Gaussian curvature of
  the single-oscillator von Mises statistical manifold (note: `diagonalBrioschiCurvature` is the
  standard Liouville/Brioschi orthogonal-coordinate curvature formula, calibrated on four exact
  geometries, rather than derived from a Mathlib Levi-Civita/Riemann tensor bundle).
- Does NOT prove uniform negativity (curvature approaches `0⁻` as `K → 0⁺`), does NOT prove
  asymptotic limits `K → 0⁺` or `K → ∞`, does NOT prove dynamical stability/Lyapunov convergence
  from `V'' > 0` alone, and does NOT claim negative sectional curvature for multi-bond networks.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.BesselFamily
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.ChannelCapacity
import Foundation.Rung0_Substrate.CLR

namespace Foundation.Rung0.CoherenceLandscape

open Real intervalIntegral MeasureTheory Filter Topology Set
open Foundation.Meta Foundation.Bessel Foundation.Rung0

/-! ## 1. Full-Circle 2D von Mises Density, Scores & Fisher–Rao Metric -/

section FisherRaoMetric

/-- Log-partition (cumulant generating) function of the von Mises family (up to additive `log 2π`):
`ψ(K) = log I₀(K)`. -/
noncomputable def logPartition (K : ℝ) : ℝ := Real.log (I0 K)

/-- The 2D von Mises probability density on `[-π, π]` with concentration `K` and mean angle `μ`:
`p(θ; K, μ) = exp(K cos(θ - μ)) / (2π I₀(K))`. -/
noncomputable def vonMisesDensity (K μ θ : ℝ) : ℝ :=
  Real.exp (K * Real.cos (θ - μ)) / (2 * π * I0 K)

/-- Radial log-likelihood score `∂_K log p(θ; K, μ) = cos(θ - μ) - R₀(K)`. -/
noncomputable def scoreK (K μ θ : ℝ) : ℝ := Real.cos (θ - μ) - R0 K

/-- Angular log-likelihood score `∂_μ log p(θ; K, μ) = K sin(θ - μ)`. -/
noncomputable def scoreMu (K μ θ : ℝ) : ℝ := K * Real.sin (θ - μ)

/-- Radial Fisher–Rao metric component `g_KK(K) = 1 - R₀(K)² - R₀(K)/K`.
Valid for `K ≠ 0` (equals `ψ''(K) = R₀'(K) = Var_{vM(K)}[cos(θ - μ)]`).
Note: at `K = 0`, Lean's division-by-zero yields the junk value `gKK 0 = 1`, whereas the true
`K → 0` limit and second derivative at `0` is `R₀'(0) = 1/2`. -/
noncomputable def gKK (K : ℝ) : ℝ := 1 - R0 K ^ 2 - R0 K / K

/-- Angular Fisher–Rao metric component `g_μμ(K) = K · R₀(K)`. -/
noncomputable def gMuMu (K : ℝ) : ℝ := K * R0 K

/-- Diagonal 2D von Mises Fisher–Rao quadratic form `g_KK(K) dK² + g_μμ(K) dμ²`. -/
noncomputable def vonMisesFisherForm (K dK dMu : ℝ) : ℝ :=
  gKK K * dK ^ 2 + gMuMu K * dMu ^ 2

/-- Strict positivity of the von Mises density everywhere. -/
theorem vonMisesDensity_pos (K μ θ : ℝ) : 0 < vonMisesDensity K μ θ := by
  unfold vonMisesDensity
  exact div_pos (Real.exp_pos _) (mul_pos (mul_pos (by norm_num) Real.pi_pos) (I0_pos K))

/-- Certified `K`-derivative of `log p(θ; K, μ)` equals `scoreK K μ θ`. -/
theorem hasDerivAt_log_vonMisesDensity_K (K μ θ : ℝ) :
    HasDerivAt (fun k => Real.log (vonMisesDensity k μ θ)) (scoreK K μ θ) K := by
  have hfun : (fun k => Real.log (vonMisesDensity k μ θ)) =
      fun k => k * Real.cos (θ - μ) - Real.log (2 * π) - Real.log (I0 k) := by
    funext k
    unfold vonMisesDensity
    have h2π : (2 * π : ℝ) ≠ 0 := by positivity
    have hI0 : I0 k ≠ 0 := (I0_pos k).ne'
    rw [Real.log_div (Real.exp_pos _).ne' (mul_ne_zero h2π hI0), Real.log_exp,
        Real.log_mul h2π hI0]
    ring
  rw [hfun]
  have h1 : HasDerivAt (fun k : ℝ => k * Real.cos (θ - μ)) (Real.cos (θ - μ)) K := by
    simpa using (hasDerivAt_id' K).mul_const (Real.cos (θ - μ))
  have h2 : HasDerivAt (fun _ : ℝ => Real.log (2 * π)) 0 K := hasDerivAt_const K _
  have h3 : HasDerivAt (fun k => Real.log (I0 k)) (R0 K) K := hasDerivAt_log_I0 K
  convert (h1.sub h2).sub h3 using 1
  unfold scoreK
  ring

/-- Certified `μ`-derivative of `log p(θ; K, μ)` equals `scoreMu K μ θ`. -/
theorem hasDerivAt_log_vonMisesDensity_mu (K μ θ : ℝ) :
    HasDerivAt (fun m => Real.log (vonMisesDensity K m θ)) (scoreMu K μ θ) μ := by
  have hfun : (fun m => Real.log (vonMisesDensity K m θ)) =
      fun m => K * Real.cos (θ - m) - Real.log (2 * π * I0 K) := by
    funext m
    unfold vonMisesDensity
    have hden : 2 * π * I0 K ≠ 0 := mul_ne_zero (by positivity) (I0_pos K).ne'
    rw [Real.log_div (Real.exp_pos _).ne' hden, Real.log_exp]
  rw [hfun]
  have hsub : HasDerivAt (fun m : ℝ => θ - m) (-1) μ := by
    have h := (hasDerivAt_id' μ).neg.const_add θ
    simpa [sub_eq_add_neg] using h
  have hcos : HasDerivAt (fun m => Real.cos (θ - m)) (-Real.sin (θ - μ) * (-1)) μ :=
    (Real.hasDerivAt_cos (θ - μ)).comp μ hsub
  have hmul : HasDerivAt (fun m => K * Real.cos (θ - m)) (K * (-Real.sin (θ - μ) * (-1))) μ :=
    hcos.const_mul K
  convert hmul.sub (hasDerivAt_const μ _) using 1
  unfold scoreMu
  ring

/-- First derivative of the log-partition function: `ψ'(K) = R₀(K)`. -/
theorem hasDerivAt_logPartition (K : ℝ) : HasDerivAt logPartition (R0 K) K :=
  hasDerivAt_log_I0 K

/-- Second derivative of the log-partition function (first derivative of `R₀`): `R₀'(K) = g_KK(K)`
for `K ≠ 0`. -/
theorem hasDerivAt_R0_eq_gKK (K : ℝ) (hK : K ≠ 0) : HasDerivAt R0 (gKK K) K :=
  hasDerivAt_R0 K hK

/-- Strict positivity of `R₀(K)` for `K > 0`. -/
theorem R0_pos {K : ℝ} (hK : 0 < K) : 0 < R0 K :=
  div_pos (I1_pos K hK) (I0_pos K)

/-- Translation invariance on `[-π, π]` for any `2π`-periodic function. -/
private theorem periodic_integral_sub_eq {f : ℝ → ℝ} (hf : Function.Periodic f (2 * π)) (μ : ℝ) :
    ∫ θ in (-π)..π, f (θ - μ) = ∫ θ in (-π)..π, f θ := by
  rw [intervalIntegral.integral_comp_sub_right f μ]
  have h1 : π - μ = (-π - μ) + 2 * π := by ring
  have h2 : π = (-π) + 2 * π := by ring
  rw [h1, hf.intervalIntegral_add_eq (-π - μ) (-π), ← h2]

/-- Even-function doubling on `[-π, π]`: `∫_{-π}^{π} f = 2 ∫₀^π f`. -/
private theorem even_integral_neg_pi_pi {f : ℝ → ℝ} (hc : Continuous f)
    (heven : ∀ θ, f (-θ) = f θ) :
    ∫ θ in (-π)..π, f θ = 2 * ∫ θ in (0:ℝ)..π, f θ := by
  have hsplit : (∫ θ in (-π)..π, f θ) =
      (∫ θ in (-π)..(0:ℝ), f θ) + ∫ θ in (0:ℝ)..π, f θ :=
    (intervalIntegral.integral_add_adjacent_intervals
      (hc.intervalIntegrable _ _) (hc.intervalIntegrable _ _)).symm
  have hleft : (∫ θ in (-π)..(0:ℝ), f θ) = ∫ θ in (0:ℝ)..π, f θ := by
    have h := intervalIntegral.integral_comp_neg (a := (0:ℝ)) (b := π) f
    simp only [neg_zero] at h
    rw [intervalIntegral.integral_congr (fun θ _ => heven θ)] at h
    exact h.symm
  rw [hsplit, hleft]
  ring

/-- Odd-function vanishing on `[-π, π]`: `∫_{-π}^{π} f = 0`. -/
private theorem odd_integral_neg_pi_pi {f : ℝ → ℝ} (hodd : ∀ θ, f (-θ) = -f θ) :
    ∫ θ in (-π)..π, f θ = 0 := by
  have hneg : (∫ θ in (-π)..π, f θ) = ∫ θ in (-π)..π, f (-θ) := by
    have h := intervalIntegral.integral_comp_neg (a := -π) (b := π) f
    rw [neg_neg] at h
    exact h.symm
  have hflip : (∫ θ in (-π)..π, f (-θ)) = -(∫ θ in (-π)..π, f θ) := by
    rw [intervalIntegral.integral_congr (fun θ _ => hodd θ), intervalIntegral.integral_neg]
  linarith

/-- Normalization of the 2D von Mises density on `[-π, π]` for every `K, μ ∈ ℝ`:
`∫_{-π}^{π} p(θ; K, μ) dθ = 1`. -/
theorem integral_vonMisesDensity (K μ : ℝ) :
    ∫ θ in (-π)..π, vonMisesDensity K μ θ = 1 := by
  have hper : Function.Periodic (fun θ => vonMisesDensity K 0 θ) (2 * π) := by
    intro θ
    unfold vonMisesDensity
    simp [Real.cos_add_two_pi]
  have hshift : (∫ θ in (-π)..π, vonMisesDensity K μ θ) =
      ∫ θ in (-π)..π, vonMisesDensity K 0 θ := by
    simpa [vonMisesDensity] using periodic_integral_sub_eq hper μ
  rw [hshift]
  have hc : Continuous (fun θ => vonMisesDensity K 0 θ) := by
    unfold vonMisesDensity; fun_prop
  have heven : ∀ θ, vonMisesDensity K 0 (-θ) = vonMisesDensity K 0 θ := by
    intro θ; unfold vonMisesDensity; simp [Real.cos_neg]
  rw [even_integral_neg_pi_pi hc heven]
  unfold vonMisesDensity
  simp only [sub_zero, div_eq_inv_mul]
  rw [intervalIntegral.integral_const_mul]
  have e0 : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ)) = π * I0 K := by
    unfold I0; field_simp
  rw [e0]
  have hπ : (π : ℝ) ≠ 0 := Real.pi_ne_zero
  have hI0 : I0 K ≠ 0 := (I0_pos K).ne'
  field_simp

/-- Half-circle `[0, π]` (`μ = 0`) Fisher variance identity for `g_KK(K)` (`K ≠ 0`):
`g_KK(K) = (1 / (π I₀(K))) ∫₀^π e^{K cos θ} (cos θ - R₀(K))² dθ`. -/
theorem gKK_eq_vonMises_variance (K : ℝ) (hK : K ≠ 0) :
    gKK K =
      (1 / (π * I0 K)) *
        ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2 := by
  have hI0ne : I0 K ≠ 0 := (I0_pos K).ne'
  have hquot : HasDerivAt R0 ((I2c K * I0 K - I1 K * I1 K) / I0 K ^ 2) K :=
    (hasDerivAt_I1_second_moment K).div (hasDerivAt_I0 K) hI0ne
  have huniq : gKK K = (I2c K * I0 K - I1 K * I1 K) / I0 K ^ 2 :=
    (hasDerivAt_R0 K hK).unique hquot
  have hI1R0 : I1 K = R0 K * I0 K := by
    unfold R0
    field_simp
  have c_sq : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ ^ 2 := by fun_prop
  have c_cos : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ := by fun_prop
  have c_exp : Continuous fun θ => Real.exp (K * Real.cos θ) := by fun_prop
  have hexpand : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2)
      = ∫ θ in (0:ℝ)..π,
          (Real.exp (K * Real.cos θ) * Real.cos θ ^ 2
            - 2 * R0 K * (Real.exp (K * Real.cos θ) * Real.cos θ)
            + R0 K ^ 2 * Real.exp (K * Real.cos θ)) :=
    intervalIntegral.integral_congr fun θ _ => by ring
  have hsplit : (∫ θ in (0:ℝ)..π,
          (Real.exp (K * Real.cos θ) * Real.cos θ ^ 2
            - 2 * R0 K * (Real.exp (K * Real.cos θ) * Real.cos θ)
            + R0 K ^ 2 * Real.exp (K * Real.cos θ)))
      = (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2)
        - 2 * R0 K * (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ)
        + R0 K ^ 2 * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) := by
    rw [intervalIntegral.integral_add
        ((c_sq.sub (c_cos.const_mul _)).intervalIntegrable _ _)
        ((c_exp.const_mul _).intervalIntegrable _ _),
      intervalIntegral.integral_sub (c_sq.intervalIntegrable _ _)
        ((c_cos.const_mul _).intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
  have e2 : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2) = π * I2c K := by
    unfold I2c; field_simp
  have e1 : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ) = π * I1 K := by
    unfold I1; field_simp
  have e0 : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ)) = π * I0 K := by
    unfold I0; field_simp
  rw [huniq, hexpand, hsplit, e2, e1, e0, hI1R0]
  field_simp
  ring

/-- Half-circle `[0, π]` (`μ = 0`) angular Fisher expectation identity for `g_μμ(K)`:
`g_μμ(K) = (1 / (π I₀(K))) ∫₀^π e^{K cos θ} (K sin θ)² dθ`. -/
theorem gMuMu_eq_vonMises_angular_fisher (K : ℝ) :
    gMuMu K =
      (1 / (π * I0 K)) *
        ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (K * Real.sin θ) ^ 2 := by
  have c_exp : Continuous fun θ => Real.exp (K * Real.cos θ) := by fun_prop
  have c_sq : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ ^ 2 := by fun_prop
  have hsin_int : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (K * Real.sin θ) ^ 2)
      = K ^ 2 * ((∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ))
        - ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2) := by
    rw [← intervalIntegral.integral_sub (c_exp.intervalIntegrable _ _) (c_sq.intervalIntegrable _ _),
        ← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr fun θ _ => ?_
    have hcs : Real.sin θ ^ 2 = 1 - Real.cos θ ^ 2 := by
      linarith [Real.sin_sq_add_cos_sq θ]
    rw [mul_pow, hcs]; ring
  have e0 : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ)) = π * I0 K := by
    unfold I0; field_simp
  have e2 : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2) = π * I2c K := by
    unfold I2c; field_simp
  have hrec : I1 K = K / 2 * (I0 K - In 2 K) := by
    have h := In_recurrence 0 K
    simp only [Nat.cast_zero, zero_add] at h
    rw [In_zero, In_one, one_mul] at h
    exact h
  have hdiff : I0 K - I2c K = (I0 K - In 2 K) / 2 := by
    rw [I2c_eq K]; ring
  rw [hsin_int, e0, e2]
  have hfactor : π * I0 K - π * I2c K = π * ((I0 K - In 2 K) / 2) := by
    rw [← mul_sub, hdiff]
  rw [hfactor]
  unfold gMuMu R0
  rw [hrec]
  field_simp

/-- **Full-Circle 2D Fisher Information `I_{KK}(K, μ) = g_KK(K)` (All `μ ∈ ℝ`, `K ≠ 0`):**
`∫_{-π}^{π} p(θ; K, μ) · (∂_K log p(θ; K, μ))² dθ = g_KK(K)`. -/
theorem fisherKK_fullCircle (K μ : ℝ) (hK : K ≠ 0) :
    ∫ θ in (-π)..π, vonMisesDensity K μ θ * (scoreK K μ θ) ^ 2 = gKK K := by
  let f : ℝ → ℝ := fun θ => vonMisesDensity K 0 θ * (scoreK K 0 θ) ^ 2
  have hper : Function.Periodic f (2 * π) := by
    intro θ; dsimp only [f]; unfold vonMisesDensity scoreK
    simp [Real.cos_add_two_pi]
  have hshift : (∫ θ in (-π)..π, vonMisesDensity K μ θ * (scoreK K μ θ) ^ 2) =
      ∫ θ in (-π)..π, f θ := by
    simpa [f, vonMisesDensity, scoreK] using periodic_integral_sub_eq hper μ
  rw [hshift]
  have hc : Continuous f := by dsimp only [f]; unfold vonMisesDensity scoreK; fun_prop
  have heven : ∀ θ, f (-θ) = f θ := by
    intro θ; dsimp only [f]; unfold vonMisesDensity scoreK; simp [Real.cos_neg]
  rw [even_integral_neg_pi_pi hc heven, gKK_eq_vonMises_variance K hK]
  dsimp only [f]; unfold vonMisesDensity scoreK
  simp only [sub_zero]
  have hrew : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) / (2 * π * I0 K) * (Real.cos θ - R0 K) ^ 2) =
      (1 / (2 * π * I0 K)) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2 := by
    rw [← intervalIntegral.integral_const_mul]
    exact intervalIntegral.integral_congr fun θ _ => by ring
  rw [hrew]
  ring

/-- **Full-Circle 2D Fisher Information `I_{μμ}(K, μ) = g_μμ(K)` (All `K, μ ∈ ℝ`):**
`∫_{-π}^{π} p(θ; K, μ) · (∂_μ log p(θ; K, μ))² dθ = g_μμ(K)`. -/
theorem fisherMuMu_fullCircle (K μ : ℝ) :
    ∫ θ in (-π)..π, vonMisesDensity K μ θ * (scoreMu K μ θ) ^ 2 = gMuMu K := by
  let f : ℝ → ℝ := fun θ => vonMisesDensity K 0 θ * (scoreMu K 0 θ) ^ 2
  have hper : Function.Periodic f (2 * π) := by
    intro θ; dsimp only [f]; unfold vonMisesDensity scoreMu
    simp [Real.cos_add_two_pi, Real.sin_add_two_pi]
  have hshift : (∫ θ in (-π)..π, vonMisesDensity K μ θ * (scoreMu K μ θ) ^ 2) =
      ∫ θ in (-π)..π, f θ := by
    simpa [f, vonMisesDensity, scoreMu] using periodic_integral_sub_eq hper μ
  rw [hshift]
  have hc : Continuous f := by dsimp only [f]; unfold vonMisesDensity scoreMu; fun_prop
  have heven : ∀ θ, f (-θ) = f θ := by
    intro θ; dsimp only [f]; unfold vonMisesDensity scoreMu
    simp [Real.cos_neg, Real.sin_neg]
  rw [even_integral_neg_pi_pi hc heven, gMuMu_eq_vonMises_angular_fisher K]
  dsimp only [f]; unfold vonMisesDensity scoreMu
  simp only [sub_zero]
  have hrew : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) / (2 * π * I0 K) * (K * Real.sin θ) ^ 2) =
      (1 / (2 * π * I0 K)) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (K * Real.sin θ) ^ 2 := by
    rw [← intervalIntegral.integral_const_mul]
    exact intervalIntegral.integral_congr fun θ _ => by ring
  rw [hrew]
  ring

/-- **Full-Circle Off-Diagonal Fisher Information `I_{Kμ}(K, μ) = 0` (All `K, μ ∈ ℝ`):**
`∫_{-π}^{π} p(θ; K, μ) · (∂_K log p(θ; K, μ)) · (∂_μ log p(θ; K, μ)) dθ = 0`. -/
theorem fisherKMu_fullCircle (K μ : ℝ) :
    ∫ θ in (-π)..π, vonMisesDensity K μ θ * scoreK K μ θ * scoreMu K μ θ = 0 := by
  let f : ℝ → ℝ := fun θ => vonMisesDensity K 0 θ * scoreK K 0 θ * scoreMu K 0 θ
  have hper : Function.Periodic f (2 * π) := by
    intro θ; dsimp only [f]; unfold vonMisesDensity scoreK scoreMu
    simp [Real.cos_add_two_pi, Real.sin_add_two_pi]
  have hshift : (∫ θ in (-π)..π, vonMisesDensity K μ θ * scoreK K μ θ * scoreMu K μ θ) =
      ∫ θ in (-π)..π, f θ := by
    simpa [f, vonMisesDensity, scoreK, scoreMu] using periodic_integral_sub_eq hper μ
  rw [hshift]
  refine odd_integral_neg_pi_pi fun θ => ?_
  dsimp only [f]; unfold vonMisesDensity scoreK scoreMu
  simp only [sub_zero, Real.cos_neg, Real.sin_neg]
  ring

/-- Unnormalized `μ = 0` off-diagonal integral vanishes identically on `[-π, π]`. -/
theorem fisher_offdiag_eq_zero (K : ℝ) :
    ∫ θ in (-π)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) * (K * Real.sin θ) = 0 :=
  odd_integral_neg_pi_pi fun θ => by rw [Real.cos_neg, Real.sin_neg]; ring

/-- Strict positivity of `g_KK(K)` for all `K > 0` (rides `R0_deriv_pos`). -/
theorem gKK_pos {K : ℝ} (hK : 0 < K) : 0 < gKK K :=
  R0_deriv_pos K hK

/-- Strict positivity of `g_μμ(K) = K * R₀(K)` for all `K > 0`. -/
theorem gMuMu_pos {K : ℝ} (hK : 0 < K) : 0 < gMuMu K :=
  mul_pos hK (R0_pos hK)

/-- Strict positivity of the Fisher–Rao metric determinant `det g = g_KK · g_μμ` for all `K > 0`. -/
theorem fisherDet_pos {K : ℝ} (hK : 0 < K) : 0 < gKK K * gMuMu K :=
  mul_pos (gKK_pos hK) (gMuMu_pos hK)

/-- **Strict Positive-Definiteness of the 2D von Mises Fisher–Rao Metric:**
for all `K > 0` and every nonzero tangent vector `(dK, dMu) ≠ (0, 0)`,
`g_KK(K) dK² + g_μμ(K) dμ² > 0`. -/
theorem vonMisesFisherForm_pos {K dK dMu : ℝ} (hK : 0 < K) (hne : (dK, dMu) ≠ (0, 0)) :
    0 < vonMisesFisherForm K dK dMu := by
  unfold vonMisesFisherForm
  have hE : 0 < gKK K := gKK_pos hK
  have hG : 0 < gMuMu K := gMuMu_pos hK
  have hor : dK ≠ 0 ∨ dMu ≠ 0 := by
    by_contra h
    push Not at h
    exact hne (Prod.ext h.1 h.2)
  rcases hor with h1 | h2
  · have ht1 : 0 < gKK K * dK ^ 2 := mul_pos hE (sq_pos_of_ne_zero h1)
    have ht2 : 0 ≤ gMuMu K * dMu ^ 2 := mul_nonneg hG.le (sq_nonneg dMu)
    linarith
  · have ht1 : 0 ≤ gKK K * dK ^ 2 := mul_nonneg hE.le (sq_nonneg dK)
    have ht2 : 0 < gMuMu K * dMu ^ 2 := mul_pos hG (sq_pos_of_ne_zero h2)
    linarith

end FisherRaoMetric

/-! ## 2. Parity, Global Strict Convexity, Legendre–Fenchel Duality & Spine-Rooted CLR Hessian -/

section LegendreAndCLR

/-- `I₀` is even: `I₀(-K) = I₀(K)` (by `θ ↦ π - θ`). -/
theorem I0_neg (K : ℝ) : I0 (-K) = I0 K := by
  unfold I0
  congr 1
  have h := intervalIntegral.integral_comp_sub_left (a := (0:ℝ)) (b := π)
    (fun θ => Real.exp (K * Real.cos θ)) π
  simp only [sub_self, sub_zero] at h
  rw [← h]
  refine intervalIntegral.integral_congr fun θ _ => ?_
  rw [Real.cos_pi_sub]
  ring_nf

/-- `I₁` is odd: `I₁(-K) = -I₁(K)` (by `θ ↦ π - θ`). -/
theorem I1_neg (K : ℝ) : I1 (-K) = -I1 K := by
  unfold I1
  have h := intervalIntegral.integral_comp_sub_left (a := (0:ℝ)) (b := π)
    (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ) π
  simp only [sub_self, sub_zero] at h
  have hint : (∫ θ in (0:ℝ)..π, Real.exp (-K * Real.cos θ) * Real.cos θ) =
      -(∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ) := by
    rw [← h, ← intervalIntegral.integral_neg]
    refine intervalIntegral.integral_congr fun θ _ => ?_
    rw [Real.cos_pi_sub]
    ring_nf
  rw [hint]
  ring

/-- `R₀` is odd: `R₀(-K) = -R₀(K)`. -/
theorem R0_neg (K : ℝ) : R0 (-K) = -R0 K := by
  unfold R0
  rw [I1_neg, I0_neg, neg_div]

/-- `R₀` is strictly increasing on ALL of `ℝ` (extending `R0_strictMonoOn` on `[0, ∞)` via oddness). -/
theorem R0_strictMono : StrictMono R0 := by
  intro x y hxy
  by_cases hx : 0 ≤ x
  · exact R0_strictMonoOn hx (le_trans hx hxy.le) hxy
  · push Not at hx
    by_cases hy : 0 ≤ y
    · have h1 : R0 x < 0 := by
        have hpos : 0 < R0 (-x) := R0_pos (by linarith)
        rw [R0_neg] at hpos; linarith
      have h2 : 0 ≤ R0 y := by
        rcases eq_or_lt_of_le hy with rfl | hypos
        · rw [R0_zero]
        · exact (R0_pos hypos).le
      linarith
    · push Not at hy
      have hlt : R0 (-y) < R0 (-x) :=
        R0_strictMonoOn (Set.mem_Ici.mpr (by linarith)) (Set.mem_Ici.mpr (by linarith)) (by linarith)
      rw [R0_neg, R0_neg] at hlt
      linarith

/-- **Global Strict Convexity of the von Mises Log-Partition Function `ψ(K) = log I₀(K)` on ALL of `ℝ`.** -/
theorem logPartition_strictConvexOn_univ : StrictConvexOn ℝ Set.univ logPartition := by
  have hdiff : Differentiable ℝ logPartition := fun K => (hasDerivAt_logPartition K).differentiableAt
  have hmono : StrictMono (deriv logPartition) := by
    intro x y hxy
    rw [(hasDerivAt_logPartition x).deriv, (hasDerivAt_logPartition y).deriv]
    exact R0_strictMono hxy
  exact hmono.strictConvexOn_univ_of_deriv hdiff.continuous

/-- **True Legendre–Fenchel Conjugate Characterization of `channelCapacity`:**
For ALL `K, K' ∈ ℝ`:
  `K' * R₀(K) - logPartition K' ≤ channelCapacity K`,
with **equality at `K' = K`** and **strict inequality whenever `K' ≠ K`**.
Thus `channelCapacity K = sup_{K' ∈ ℝ} (K' · R₀(K) - log I₀(K')) = ψ*(R₀(K))`. -/
theorem channelCapacity_eq_legendre_sup (K : ℝ) :
    K * R0 K - logPartition K = channelCapacity K ∧
    (∀ K' : ℝ, K' * R0 K - logPartition K' ≤ channelCapacity K) ∧
    (∀ K' : ℝ, K' ≠ K → K' * R0 K - logPartition K' < channelCapacity K) := by
  have hdef : K * R0 K - logPartition K = channelCapacity K := by
    unfold logPartition channelCapacity; ring
  have hstrict : ∀ K' : ℝ, K' ≠ K → K' * R0 K - logPartition K' < channelCapacity K := by
    intro K' hne
    rw [← hdef]
    let φ : ℝ → ℝ := fun t => logPartition t - t * R0 K
    have hdφ : ∀ t, HasDerivAt φ (R0 t - R0 K) t := fun t =>
      (hasDerivAt_logPartition t).sub (by simpa using (hasDerivAt_id' t).mul_const (R0 K))
    have hcφ : Continuous φ :=
      Differentiable.continuous (fun t => (hdφ t).differentiableAt)
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · obtain ⟨c, hc, hslope⟩ := exists_hasDerivAt_eq_slope φ (fun t => R0 t - R0 K) hlt
        hcφ.continuousOn (fun t _ => hdφ t)
      have hneg : R0 c - R0 K < 0 := sub_neg.mpr (R0_strictMono hc.2)
      have hdiff_pos : 0 < K - K' := sub_pos.mpr hlt
      have hnum_neg : φ K - φ K' < 0 := by
        have hmul := mul_neg_of_neg_of_pos (by linarith [hslope] : (φ K - φ K') / (K - K') < 0) hdiff_pos
        rwa [div_mul_cancel₀ _ hdiff_pos.ne'] at hmul
      dsimp only [φ] at hnum_neg
      linarith
    · obtain ⟨c, hc, hslope⟩ := exists_hasDerivAt_eq_slope φ (fun t => R0 t - R0 K) hgt
        hcφ.continuousOn (fun t _ => hdφ t)
      have hpos : 0 < R0 c - R0 K := sub_pos.mpr (R0_strictMono hc.1)
      have hdiff_pos : 0 < K' - K := sub_pos.mpr hgt
      have hnum_pos : 0 < φ K' - φ K := by
        have hmul := mul_pos (by linarith [hslope] : 0 < (φ K' - φ K) / (K' - K)) hdiff_pos
        rwa [div_mul_cancel₀ _ hdiff_pos.ne'] at hmul
      dsimp only [φ] at hnum_pos
      linarith
  refine ⟨hdef, fun K' => ?_, hstrict⟩
  by_cases h : K' = K
  · rw [h, hdef]
  · exact (hstrict K' h).le

/-- The derivative of `channelCapacity` for `K ≠ 0` is `K · g_KK(K)`, strictly positive for `K > 0`. -/
theorem hasDerivAt_channelCapacity_eq_mul_gKK (K : ℝ) (hK : K ≠ 0) :
    HasDerivAt channelCapacity (K * gKK K) K :=
  channelCapacity_hasDerivAt K hK

/-- Strict positivity of the channel-capacity slope `K · g_KK(K) > 0` for `K > 0`. -/
theorem channelCapacity_slope_pos {K : ℝ} (hK : 0 < K) : 0 < K * gKK K :=
  mul_pos hK (gKK_pos hK)

/-- `channelCapacity` is strictly increasing on `[0, ∞)`. -/
theorem channelCapacity_strictMonoOn : StrictMonoOn channelCapacity (Set.Ici (0:ℝ)) := by
  have hcont : Continuous channelCapacity := by
    unfold channelCapacity
    have hlog : Continuous (fun k => Real.log (I0 k)) :=
      Differentiable.continuous (fun k => (hasDerivAt_log_I0 k).differentiableAt)
    exact hlog.neg.add (continuous_id.mul continuous_R0)
  refine strictMonoOn_of_deriv_pos (convex_Ici 0) hcont.continuousOn fun x hx => ?_
  rw [interior_Ici] at hx
  rw [(hasDerivAt_channelCapacity_eq_mul_gKK x hx.ne').deriv]
  exact channelCapacity_slope_pos hx

/-- Exact first-derivative identity for the spine-rooted CLR potential:
`deriv (vonMisesPotential η r c) K = -(clrDrift η r c K)` everywhere on `ℝ`. -/
theorem deriv_vonMisesPotential_eq_neg_clrDrift (η r c K : ℝ) :
    deriv (vonMisesPotential η r c) K = -(clrDrift η r c K) :=
  (clrDrift_eq_neg_grad_vonMisesPotential η r c K).deriv

/-- Derivative of `-(clrDrift η r c)` for `K ≠ 0`. -/
theorem hasDerivAt_neg_clrDrift (η r c K : ℝ) (hK : K ≠ 0) :
    HasDerivAt (fun k => -(clrDrift η r c k)) (η * (2 / r - c * gKK K)) K := by
  have hR : HasDerivAt (fun k => c * R0 k) (c * gKK K) K :=
    (hasDerivAt_R0_eq_gKK K hK).const_mul c
  have hlin : HasDerivAt (fun k : ℝ => 2 * k / r) (2 / r) K := by
    have h1 := ((hasDerivAt_id' K).const_mul (2 : ℝ)).div_const r
    simpa [mul_one] using h1
  have hsub : HasDerivAt (fun k => -(η * (c * R0 k - 2 * k / r)))
      (-(η * (c * gKK K - 2 / r))) K :=
    ((hR.sub hlin).const_mul η).neg
  convert hsub using 1
  ring

/-- **Spine-Rooted Second Derivative of `vonMisesPotential` (`V''(K) = η (2/r - c g_KK(K))`):**
Connects `CLR.clrDrift_eq_neg_grad_vonMisesPotential` directly to the radial Fisher–Rao metric `g_KK`. -/
theorem clrPotential_second_deriv (η r c K : ℝ) (hK : K ≠ 0) :
    HasDerivAt (deriv (vonMisesPotential η r c)) (η * (2 / r - c * gKK K)) K := by
  have hfun : deriv (vonMisesPotential η r c) = fun k => -(clrDrift η r c k) :=
    funext (deriv_vonMisesPotential_eq_neg_clrDrift η r c)
  rw [hfun]
  exact hasDerivAt_neg_clrDrift η r c K hK

/-- Sharp Bessel ratio upper bound `R₀(K) / K < 1 / 2` for every `K > 0`
(from `R0_div_id_strictAntiOn scha_sharp` and `lim_{t → 0⁺} R₀(t)/t = R₀'(0) = 1/2`). -/
theorem R0_div_lt_half {K : ℝ} (hK : 0 < K) : R0 K / K < 1 / 2 := by
  have hanti : StrictAntiOn (fun t => R0 t / t) (Set.Ioi (0:ℝ)) :=
    R0_div_id_strictAntiOn scha_sharp
  have htend : Tendsto (fun t => R0 t / t) (𝓝[>] (0:ℝ)) (𝓝 (1 / 2)) := by
    have hs := (hasDerivAt_iff_tendsto_slope.mp hasDerivAt_R0_zero).mono_left (nhdsGT_le_nhdsNE 0)
    refine hs.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with t _
    rw [slope_def_field, R0_zero, sub_zero, sub_zero]
  have hle_half : ∀ x : ℝ, 0 < x → R0 x / x ≤ 1 / 2 := by
    intro x hx
    have hev : ∀ᶠ t in 𝓝[>] (0:ℝ), R0 x / x ≤ R0 t / t := by
      have hlt : ∀ᶠ t in 𝓝[>] (0:ℝ), t < x :=
        Filter.Eventually.filter_mono nhdsWithin_le_nhds (Iio_mem_nhds hx)
      filter_upwards [self_mem_nhdsWithin, hlt] with t ht0 htx
      exact (hanti ht0 hx htx).le
    exact ge_of_tendsto htend hev
  have hhalf_pos : 0 < K / 2 := by linarith
  have hlt1 : R0 K / K < R0 (K / 2) / (K / 2) := hanti hhalf_pos hK (by linarith)
  exact lt_of_lt_of_le hlt1 (hle_half (K / 2) hhalf_pos)

/-- **Exact Supercritical Bifurcation Characterization for Spine-Rooted `clrDrift`:**
For `η ≠ 0`, `r > 0`, `c > 0`:
1. A positive CLR equilibrium (`0 < K ∧ clrDrift η r c K = 0`) exists IF AND ONLY IF `4 < r * c`.
2. When `4 < r * c`, that positive equilibrium is UNIQUE (`∃! K, 0 < K ∧ clrDrift η r c K = 0`). -/
theorem clrDrift_fixedPoint_iff_supercritical
    {η r c : ℝ} (hη : η ≠ 0) (hr : 0 < r) (hc : 0 < c) :
    ((∃ K : ℝ, 0 < K ∧ clrDrift η r c K = 0) ↔ 4 < r * c) ∧
    (4 < r * c → ∃! K : ℝ, 0 < K ∧ clrDrift η r c K = 0) := by
  have hfp_iff : ∀ K : ℝ, clrDrift η r c K = 0 ↔ K = (r * c / 2) * R0 K := by
    intro K
    unfold clrDrift
    constructor
    · intro h
      have h0 : c * R0 K - 2 * K / r = 0 := (mul_eq_zero.mp h).resolve_left hη
      field_simp [hr.ne'] at h0 ⊢
      linarith
    · intro h
      have h0 : c * R0 K - 2 * K / r = 0 := by
        field_simp [hr.ne'] at h ⊢
        linarith
      rw [h0, mul_zero]
  have huniq : 4 < r * c → ∃! K : ℝ, 0 < K ∧ clrDrift η r c K = 0 := by
    intro hsup
    obtain ⟨Kstar, ⟨hKp, hKeq⟩, hKu⟩ := scha_fixed_point_existsUnique_uncond (by linarith : 2 < r * c / 2)
    refine ⟨Kstar, ⟨hKp, (hfp_iff Kstar).mpr hKeq⟩, ?_⟩
    rintro K ⟨hKpos, hKfp⟩
    exact hKu K ⟨hKpos, (hfp_iff K).mp hKfp⟩
  refine ⟨⟨?_, fun hsup => let ⟨K, hK, _⟩ := huniq hsup; ⟨K, hK⟩⟩, huniq⟩
  rintro ⟨K, hKpos, hfp⟩
  have hKeq : K = (r * c / 2) * R0 K := (hfp_iff K).mp hfp
  have hrat : R0 K / K < 1 / 2 := R0_div_lt_half hKpos
  have hmul : R0 K < K / 2 := by
    have := mul_lt_mul_of_pos_right hrat hKpos
    rw [div_mul_cancel₀ _ hKpos.ne'] at this
    linarith
  have hrc_pos : 0 < r * c / 2 := by positivity
  have hlt : (r * c / 2) * R0 K < (r * c / 2) * (K / 2) := mul_lt_mul_of_pos_left hmul hrc_pos
  rw [← hKeq] at hlt
  nlinarith

/-- **Spine-Rooted CLR Equilibrium Hessian Identity & Strict Positivity (`V''(K) > 0`):**
At ANY positive CLR equilibrium `clrDrift η r c K = 0` (`η > 0, c > 0, K > 0` — note `0 < r` is
DERIVED automatically from the equilibrium equation, not assumed!), the actual second derivative
`V''(K) = deriv (deriv (vonMisesPotential η r c)) K` of the spine-rooted Lyapunov potential
equals `(η * c / K) · (2 R₀(K) - K(1 - R₀(K)²))` and is **strictly positive** via
`BesselTuran.scha_sharp`. -/
theorem clrPotential_hessian_pos_at_fixedPoint
    {η r c K : ℝ} (hη : 0 < η) (hc : 0 < c) (hK : 0 < K)
    (hfp : clrDrift η r c K = 0) :
    0 < r ∧
    deriv (deriv (vonMisesPotential η r c)) K =
      (η * c / K) * (2 * R0 K - K * (1 - R0 K ^ 2)) ∧
    0 < deriv (deriv (vonMisesPotential η r c)) K := by
  have hbal : c * R0 K = 2 * K / r := by
    unfold clrDrift at hfp
    have h0 : c * R0 K - 2 * K / r = 0 := (mul_eq_zero.mp hfp).resolve_left hη.ne'
    linarith
  have hlhs_pos : 0 < c * R0 K := mul_pos hc (R0_pos hK)
  have hr_pos : 0 < r := by
    by_contra hrle
    push Not at hrle
    rcases eq_or_lt_of_le hrle with rfl | hrneg
    · rw [div_zero] at hbal; linarith
    · have hneg : 2 * K / r < 0 := div_neg_of_pos_of_neg (by linarith) hrneg
      linarith
  have h2r : 2 / r = c * R0 K / K := by
    field_simp [hr_pos.ne', hK.ne'] at hbal ⊢
    linarith
  have hd2 : deriv (deriv (vonMisesPotential η r c)) K = η * (2 / r - c * gKK K) :=
    (clrPotential_second_deriv η r c K hK.ne').deriv
  have heq : deriv (deriv (vonMisesPotential η r c)) K =
      (η * c / K) * (2 * R0 K - K * (1 - R0 K ^ 2)) := by
    rw [hd2, h2r]
    unfold gKK
    field_simp [hK.ne']
    ring
  refine ⟨hr_pos, heq, ?_⟩
  rw [heq]
  have hsharp : 0 < 2 * R0 K - K * (1 - R0 K ^ 2) := by
    linarith [scha_sharp K hK]
  exact mul_pos (div_pos (mul_pos hη hc) hK) hsharp

/-- At any CLR equilibrium `clrDrift η r c K = 0` (`η ≠ 0`, `c ≠ 0`), the angular Fisher–Rao
metric satisfies `g_μμ(K) = 2 K² / (r * c)`; and when `c = 1`, the spine-rooted
`vonMisesPotential` decomposes via `channelCapacity` as `V(K)/η = C(K) - K²/r`.
(Note: at `r = 0` the equation `2K/0 = 0` holds only at `K = 0` by Lean's division convention.) -/
theorem clr_fixedPoint_metric_and_capacity
    {η r c K : ℝ} (hη : η ≠ 0) (hc : c ≠ 0) (hfp : clrDrift η r c K = 0) :
    gMuMu K = 2 * K ^ 2 / (r * c) ∧
    (c = 1 → vonMisesPotential η r 1 K / η = channelCapacity K - K ^ 2 / r) := by
  have hbal : c * R0 K = 2 * K / r := by
    unfold clrDrift at hfp
    have h0 : c * R0 K - 2 * K / r = 0 := (mul_eq_zero.mp hfp).resolve_left hη
    linarith
  have hR0 : R0 K = 2 * K / (r * c) := by
    have h1 := congrArg (fun x => x / c) hbal
    rw [mul_div_cancel_left₀ _ hc, div_div] at h1
    exact h1
  refine ⟨?_, ?_⟩
  · unfold gMuMu; rw [hR0]; ring
  · intro hc1
    subst hc1
    have hR0_1 : R0 K = 2 * K / r := by simpa using hR0
    exact clrPotential_eq_capacity_sub η r K hη hR0_1

end LegendreAndCLR

/-! ## 3. Exact 2D Diagonal Liouville/Brioschi Curvature & Four Constant-Curvature Calibrations -/

section BrioschiGeneral

/-- **Exact Brioschi / Liouville Gaussian Curvature** for any 2D orthogonal diagonal metric
`ds² = E(K) dK² + G(K) dμ²` whose coefficients depend only on `K`:
  `K_Gauss = -(2 E G G'' - E (G')² - E' G G') / (4 (E G)²)`.
Equivalently `K_Gauss = -(1 / (2 √(E G))) · d/dK (G' / √(E G))`, proven below. -/
noncomputable def diagonalBrioschiCurvature (E G E' G' G'' : ℝ) : ℝ :=
  -(2 * E * G * G'' - E * G' ^ 2 - E' * G * G') / (4 * (E * G) ^ 2)

/-- **Liouville Orthogonal-Coordinate Curvature Identity:**
For any smooth diagonal metric `ds² = E(K) dK² + G(K) dμ²` with `E(K) > 0, G(K) > 0`,
`HasDerivAt E E' K`, `HasDerivAt G (G_deriv K) K`, and `HasDerivAt G_deriv G'' K`,
the Liouville derivative `d/dK (G_deriv(K) / √(E(K) G(K)))` equals
`-2 √(E(K) G(K)) · diagonalBrioschiCurvature(E(K), G(K), E', G_deriv(K), G'')`. -/
theorem hasDerivAt_liouville_diagonal
    {E G G_deriv : ℝ → ℝ} {K E' G'' : ℝ}
    (hE : 0 < E K) (hG : 0 < G K)
    (hdE : HasDerivAt E E' K)
    (hdG : HasDerivAt G (G_deriv K) K)
    (hdG' : HasDerivAt G_deriv G'' K) :
    HasDerivAt (fun k => G_deriv k / Real.sqrt (E k * G k))
      (-2 * Real.sqrt (E K * G K) *
        diagonalBrioschiCurvature (E K) (G K) E' (G_deriv K) G'') K := by
  have hEG : 0 < E K * G K := mul_pos hE hG
  have hEGne : E K * G K ≠ 0 := hEG.ne'
  have hsqPos : 0 < Real.sqrt (E K * G K) := Real.sqrt_pos.mpr hEG
  have hsqNe : Real.sqrt (E K * G K) ≠ 0 := hsqPos.ne'
  have hprod : HasDerivAt (fun k => E k * G k) (E' * G K + E K * G_deriv K) K :=
    hdE.mul hdG
  have hsqrt : HasDerivAt (fun k => Real.sqrt (E k * G k))
      ((E' * G K + E K * G_deriv K) / (2 * Real.sqrt (E K * G K))) K := by
    have h := (Real.hasDerivAt_sqrt hEGne).comp K hprod
    convert h using 1
    ring
  have hdiv : HasDerivAt (fun k => G_deriv k / Real.sqrt (E k * G k))
      ((G'' * Real.sqrt (E K * G K) -
        G_deriv K * ((E' * G K + E K * G_deriv K) / (2 * Real.sqrt (E K * G K)))) /
        (Real.sqrt (E K * G K)) ^ 2) K :=
    hdG'.div hsqrt hsqNe
  convert hdiv using 1
  unfold diagonalBrioschiCurvature
  have hsq2 : (Real.sqrt (E K * G K)) ^ 2 = E K * G K := Real.sq_sqrt hEG.le
  have hsq4 : (Real.sqrt (E K * G K)) ^ 4 = (E K * G K) ^ 2 := by
    rw [show (4 : ℕ) = 2 * 2 from rfl, pow_mul, hsq2]
  field_simp [hsqNe, hEGne]
  rw [hsq4, hsq2]
  ring

/-- Calibration 1 (Flat Euclidean plane in polar coordinates `ds² = dr² + r² dμ²`): `K_Gauss = 0`. -/
theorem brioschi_flat_polar {r : ℝ} (hr : r ≠ 0) :
    diagonalBrioschiCurvature 1 (r ^ 2) 0 (2 * r) 2 = 0 := by
  unfold diagonalBrioschiCurvature
  field_simp [hr]
  ring

/-- Calibration 2 (Unit 2-sphere `ds² = dθ² + sin²θ dφ²`): `K_Gauss = +1`. -/
theorem brioschi_unit_sphere {θ : ℝ} (hsin : Real.sin θ ≠ 0) :
    diagonalBrioschiCurvature 1 (Real.sin θ ^ 2) 0
      (2 * Real.sin θ * Real.cos θ)
      (2 * (Real.cos θ ^ 2 - Real.sin θ ^ 2)) = 1 := by
  unfold diagonalBrioschiCurvature
  field_simp [hsin]
  nlinarith [Real.sin_sq_add_cos_sq θ]

/-- Calibration 3 (Hyperbolic plane in geodesic polar coords `ds² = dr² + sinh²r dφ²`): `K_Gauss = -1`. -/
theorem brioschi_hyperbolic_plane {r : ℝ} (hsinh : Real.sinh r ≠ 0) :
    diagonalBrioschiCurvature 1 (Real.sinh r ^ 2) 0
      (2 * Real.sinh r * Real.cosh r)
      (2 * (Real.cosh r ^ 2 + Real.sinh r ^ 2)) = -1 := by
  unfold diagonalBrioschiCurvature
  field_simp [hsinh]
  nlinarith [Real.cosh_sq_sub_sinh_sq r]

/-- Calibration 4 (Poincaré upper half-plane `ds² = (1/y²) dy² + (1/y²) dx²`, NON-CONSTANT `E`!):
`E = G = 1/y²`, `E' = G' = -2/y³`, `G'' = 6/y⁴` ⇒ `K_Gauss = -1`.
Independently validates the non-constant-`E` (`-E' G G'`) term of `diagonalBrioschiCurvature`. -/
theorem brioschi_upper_half_plane {y : ℝ} (hy : y ≠ 0) :
    diagonalBrioschiCurvature (1 / y ^ 2) (1 / y ^ 2) (-2 / y ^ 3) (-2 / y ^ 3) (6 / y ^ 4) = -1 := by
  unfold diagonalBrioschiCurvature
  field_simp [hy]
  ring

end BrioschiGeneral

/-! ## 4. Exact Derivatives, Intrinsic `deriv` Form & Two-Factor Curvature Identity -/

section VonMisesCurvatureAlgebra

/-- First derivative of `g_μμ(K) = K R₀(K)` for `K ≠ 0`: `g_μμ'(K) = K (1 - R₀(K)²)`. -/
noncomputable def gMuMuDeriv (K : ℝ) : ℝ := K * (1 - R0 K ^ 2)

/-- Second derivative of `g_μμ(K)` for `K ≠ 0`: `g_μμ''(K) = (1 - R₀(K)²) - 2 K R₀(K) g_KK(K)`. -/
noncomputable def gMuMuDeriv2 (K : ℝ) : ℝ := (1 - R0 K ^ 2) - 2 * K * R0 K * gKK K

/-- First derivative of `g_KK(K)` for `K ≠ 0`: `g_KK'(K) = -2 R₀(K) g_KK(K) - g_KK(K)/K + R₀(K)/K²`. -/
noncomputable def gKKDeriv (K : ℝ) : ℝ := -2 * R0 K * gKK K - gKK K / K + R0 K / K ^ 2

/-- Proof of `g_μμ'(K) = K (1 - R₀(K)²)`. -/
theorem hasDerivAt_gMuMu (K : ℝ) (hK : K ≠ 0) :
    HasDerivAt gMuMu (gMuMuDeriv K) K := by
  have h := (hasDerivAt_id' K).mul (hasDerivAt_R0_eq_gKK K hK)
  convert h using 1
  unfold gMuMuDeriv gKK
  field_simp [hK]
  ring

/-- Proof of `g_μμ''(K) = (1 - R₀(K)²) - 2 K R₀(K) g_KK(K)`. -/
theorem hasDerivAt_gMuMuDeriv (K : ℝ) (hK : K ≠ 0) :
    HasDerivAt gMuMuDeriv (gMuMuDeriv2 K) K := by
  have hR2 : HasDerivAt (fun k => R0 k ^ 2) (2 * R0 K * gKK K) K := by
    have h := (hasDerivAt_R0_eq_gKK K hK).fun_pow 2
    simpa [pow_one] using h
  have h1m : HasDerivAt (fun k => 1 - R0 k ^ 2) (-(2 * R0 K * gKK K)) K :=
    (hasDerivAt_const K (1:ℝ)).sub hR2 |>.congr_deriv (by ring)
  have h := (hasDerivAt_id' K).mul h1m
  convert h using 1
  unfold gMuMuDeriv2
  ring

/-- Proof of `g_KK'(K) = -2 R₀(K) g_KK(K) - g_KK(K)/K + R₀(K)/K²`. -/
theorem hasDerivAt_gKK (K : ℝ) (hK : K ≠ 0) :
    HasDerivAt gKK (gKKDeriv K) K := by
  have hR : HasDerivAt R0 (gKK K) K := hasDerivAt_R0_eq_gKK K hK
  have hR2 : HasDerivAt (fun k => R0 k ^ 2) (2 * R0 K * gKK K) K := by
    have h := hR.fun_pow 2
    simpa [pow_one] using h
  have hdiv : HasDerivAt (fun k => R0 k / k) ((gKK K * K - R0 K * 1) / K ^ 2) K :=
    hR.div (hasDerivAt_id' K) hK
  have h1 : HasDerivAt (fun k => 1 - R0 k ^ 2 - R0 k / k)
      (0 - 2 * R0 K * gKK K - (gKK K * K - R0 K * 1) / K ^ 2) K :=
    ((hasDerivAt_const K (1:ℝ)).sub hR2).sub hdiv
  convert h1 using 1
  unfold gKKDeriv
  field_simp [hK]
  ring

/-- **The Exact 2D von Mises Gaussian Curvature** `K_Gauss(K)` of the Coherence Landscape
Fisher–Rao manifold `ds² = g_KK(K) dK² + g_μμ(K) dμ²` (`K ≠ 0`; at `K = 0`, division-by-zero
produces `0`, coinciding accidentally with the `K → 0` limit). -/
noncomputable def vonMisesGaussianCurvature (K : ℝ) : ℝ :=
  diagonalBrioschiCurvature (gKK K) (gMuMu K) (gKKDeriv K) (gMuMuDeriv K) (gMuMuDeriv2 K)

/-- Liouville derivative identity specialized to the von Mises Fisher–Rao metric. -/
theorem vonMisesGaussianCurvature_hasDerivAt_liouville {K : ℝ} (hK : 0 < K) :
    HasDerivAt (fun k => gMuMuDeriv k / Real.sqrt (gKK k * gMuMu k))
      (-2 * Real.sqrt (gKK K * gMuMu K) * vonMisesGaussianCurvature K) K :=
  hasDerivAt_liouville_diagonal (gKK_pos hK) (gMuMu_pos hK)
    (hasDerivAt_gKK K hK.ne') (hasDerivAt_gMuMu K hK.ne') (hasDerivAt_gMuMuDeriv K hK.ne')

/-- **Intrinsic `deriv`-Only Liouville Curvature Identity (Zero Hand-Supplied Derivative Functions):**
For every `K > 0`:
  `vonMisesGaussianCurvature K = -(1 / (2 √(g_KK g_μμ))) · deriv (fun k => deriv gMuMu k / √(gKK k * gMuMu k)) K`. -/
theorem vonMisesGaussianCurvature_eq_liouville_deriv {K : ℝ} (hK : 0 < K) :
    vonMisesGaussianCurvature K =
      -(1 / (2 * Real.sqrt (gKK K * gMuMu K))) *
        deriv (fun k => deriv gMuMu k / Real.sqrt (gKK k * gMuMu k)) K := by
  have hev : (fun k => deriv gMuMu k / Real.sqrt (gKK k * gMuMu k)) =ᶠ[𝓝 K]
      (fun k => gMuMuDeriv k / Real.sqrt (gKK k * gMuMu k)) := by
    filter_upwards [isOpen_Ioi.mem_nhds hK] with k hk
    rw [(hasDerivAt_gMuMu k hk.ne').deriv]
  have hd : HasDerivAt (fun k => deriv gMuMu k / Real.sqrt (gKK k * gMuMu k))
      (-2 * Real.sqrt (gKK K * gMuMu K) * vonMisesGaussianCurvature K) K :=
    (vonMisesGaussianCurvature_hasDerivAt_liouville hK).congr_of_eventuallyEq hev
  rw [hd.deriv]
  have hsq : Real.sqrt (gKK K * gMuMu K) ≠ 0 := (Real.sqrt_pos.mpr (fisherDet_pos hK)).ne'
  field_simp [hsq]

/-- **Exact Two-Factor Decomposition of the von Mises Gaussian Curvature (`K ≠ 0`):**
  `K_Gauss(K) = - ((2 R₀(K) - K(1 - R₀(K)²)) · (K(1 - R₀(K)⁴) - 2 R₀(K))) / (4 (g_KK g_μμ)²)`.
The first numerator factor is `BesselTuran.scha_sharp`'s strictly positive Turán gap `F₁(K) > 0`
(for `K > 0`); the second is `F₂(K) = K(1 - R₀(K)⁴) - 2 R₀(K) = K (I₂(K)/I₀(K) - R₀(K)⁴)`. -/
theorem vonMisesGaussianCurvature_eq_factored {K : ℝ} (hK : K ≠ 0) :
    vonMisesGaussianCurvature K =
      -((2 * R0 K - K * (1 - R0 K ^ 2)) * (K * (1 - R0 K ^ 4) - 2 * R0 K)) /
        (4 * (gKK K * gMuMu K) ^ 2) := by
  unfold vonMisesGaussianCurvature diagonalBrioschiCurvature
    gKKDeriv gMuMuDeriv gMuMuDeriv2 gMuMu gKK
  congr 1
  field_simp [hK]
  ring

end VonMisesCurvatureAlgebra

/-! ## 5. Proof of `F₂(K) = K(1 - R₀(K)⁴) - 2 R₀(K) > 0` & Global Negative Curvature Theorem -/

section NegativeCurvatureProof

/-- Second numerator factor in the von Mises Gaussian curvature factorization:
`F₂(K) := K (1 - R₀(K)⁴) - 2 R₀(K)`. -/
noncomputable def curvatureFactor2 (K : ℝ) : ℝ := K * (1 - R0 K ^ 4) - 2 * R0 K

/-- Exact Bessel-ratio identity: `F₂(K) = K · (I₂(K)/I₀(K) - R₀(K)⁴)`. -/
theorem curvatureFactor2_eq_In2 (K : ℝ) :
    curvatureFactor2 K = K * (In 2 K / I0 K - R0 K ^ 4) := by
  have hI0ne : I0 K ≠ 0 := (I0_pos K).ne'
  have hrec : I1 K = K / 2 * (I0 K - In 2 K) := by
    have h := In_recurrence 0 K
    simp only [Nat.cast_zero, zero_add] at h
    rw [In_zero, In_one, one_mul] at h
    exact h
  unfold curvatureFactor2 R0
  rw [hrec]
  field_simp [hI0ne]
  ring

/-- `I₃(0) = 0`. -/
private theorem In3_zero : In 3 0 = 0 := by
  unfold In
  have hF : ∀ θ ∈ Set.uIcc (0:ℝ) π,
      HasDerivAt (fun y => Real.sin (3 * y) / 3) (Real.cos (3 * θ)) θ := by
    intro θ _
    have h := (((hasDerivAt_id' θ).const_mul (3:ℝ)).sin).div_const (3:ℝ)
    convert h using 1
    ring
  have hint : IntervalIntegrable (fun θ => Real.cos (3 * θ)) volume 0 π :=
    (by fun_prop : Continuous fun θ => Real.cos (3 * θ)).intervalIntegrable _ _
  have h0 : (∫ θ in (0:ℝ)..π, Real.exp (0 * Real.cos θ) * Real.cos ((3:ℕ) * θ)) = 0 := by
    have hcongr : (∫ θ in (0:ℝ)..π, Real.exp (0 * Real.cos θ) * Real.cos ((3:ℕ) * θ))
        = ∫ θ in (0:ℝ)..π, Real.cos (3 * θ) :=
      intervalIntegral.integral_congr fun θ _ => by push_cast; simp
    rw [hcongr, intervalIntegral.integral_eq_sub_of_hasDerivAt hF hint]
    have hsin3 : Real.sin (3 * π) = 0 := by
      have h3 := Real.sin_nat_mul_pi 3
      norm_num at h3
      exact h3
    simp [hsin3]
  rw [h0, mul_zero]

/-- `I₃'(0) = 0` (since `∫₀^π cos θ cos(3θ) dθ = 0`). -/
private theorem hasDerivAt_In3_zero : HasDerivAt (In 3) 0 0 := by
  have h := hasDerivAt_In 3 0
  have hint0 : (∫ θ in (0:ℝ)..π,
      Real.exp (0 * Real.cos θ) * Real.cos θ * Real.cos ((3:ℕ) * θ)) = 0 := by
    have hpt : ∀ θ : ℝ,
        Real.exp (0 * Real.cos θ) * Real.cos θ * Real.cos ((3:ℕ) * θ) =
          (Real.cos (2 * θ) + Real.cos (4 * θ)) / 2 := by
      intro θ
      push_cast
      simp only [zero_mul, Real.exp_zero, one_mul]
      have hadd := Real.cos_add (3 * θ) θ
      have hsub := Real.cos_sub (3 * θ) θ
      rw [show (3:ℝ) * θ + θ = 4 * θ by ring] at hadd
      rw [show (3:ℝ) * θ - θ = 2 * θ by ring] at hsub
      linear_combination -(hadd + hsub) / 2
    have hF : ∀ θ ∈ Set.uIcc (0:ℝ) π,
        HasDerivAt (fun y => Real.sin (2 * y) / 4 + Real.sin (4 * y) / 8)
          ((Real.cos (2 * θ) + Real.cos (4 * θ)) / 2) θ := by
      intro θ _
      have h1 := (((hasDerivAt_id' θ).const_mul (2:ℝ)).sin).div_const (4:ℝ)
      have h2 := (((hasDerivAt_id' θ).const_mul (4:ℝ)).sin).div_const (8:ℝ)
      convert h1.add h2 using 1
      ring
    have hint : IntervalIntegrable (fun θ => (Real.cos (2 * θ) + Real.cos (4 * θ)) / 2)
        volume 0 π :=
      (by fun_prop : Continuous fun θ => (Real.cos (2 * θ) + Real.cos (4 * θ)) / 2).intervalIntegrable _ _
    rw [intervalIntegral.integral_congr (fun θ _ => hpt θ),
        intervalIntegral.integral_eq_sub_of_hasDerivAt hF hint]
    have hs2 : Real.sin (2 * π) = 0 := by simp
    have hs4 : Real.sin (4 * π) = 0 := by
      have h4 := Real.sin_nat_mul_pi 4
      norm_num at h4
      exact h4
    simp [hs2, hs4]
  rw [hint0, mul_zero] at h
  exact h

/-- Near `0⁺`, `F₂(K) = K(1 - R₀(K)⁴) - 2 R₀(K)` is strictly positive (since
`I₂(K)/I₀(K) ~ K²/8` while `R₀(K)⁴ ~ K⁴/16`). -/
private theorem eventually_curvatureFactor2_pos :
    ∀ᶠ K in 𝓝[>] (0:ℝ), 0 < curvatureFactor2 K := by
  have hd_mid : HasDerivAt (fun k => (I1 k + In 3 k) / 2) (1 / 4) 0 := by
    have h1 : HasDerivAt I1 (1 / 2) 0 := by
      have h := hasDerivAt_I1_second_moment 0
      rwa [I2c_zero] at h
    have hsum := (h1.add hasDerivAt_In3_zero).div_const (2:ℝ)
    convert hsum using 1
    norm_num
  have hval0 : (I1 0 + In 3 0) / 2 = 0 := by rw [I1_zero, In3_zero]; norm_num
  have hslope_mid : ∀ᶠ t in 𝓝[>] (0:ℝ), (1 / 8 : ℝ) < slope (fun k => (I1 k + In 3 k) / 2) 0 t :=
    ((hasDerivAt_iff_tendsto_slope.mp hd_mid).mono_left (nhdsGT_le_nhdsNE 0)).eventually_const_lt
      (by norm_num : (1 / 8 : ℝ) < 1 / 4)
  have hI2'_gt : ∀ᶠ t in 𝓝[>] (0:ℝ), t / 8 < (I1 t + In 3 t) / 2 := by
    filter_upwards [hslope_mid, self_mem_nhdsWithin] with t ht ht0
    have htpos : (0:ℝ) < t := ht0
    rw [slope_def_field, hval0, sub_zero, sub_zero] at ht
    have hmul := mul_lt_mul_of_pos_right ht htpos
    rw [div_mul_cancel₀ _ htpos.ne'] at hmul
    linarith
  rw [eventually_nhdsWithin_iff, Metric.eventually_nhds_iff] at hI2'_gt
  obtain ⟨δ₁, hδ₁pos, hδ₁⟩ := hI2'_gt
  have hIn2_lower : ∀ K, 0 < K → K < δ₁ → K ^ 2 / 16 < In 2 K := by
    intro K hKpos hKlt
    let g : ℝ → ℝ := fun t => In 2 t - t ^ 2 / 16
    have hgcont : ContinuousOn g (Set.Icc 0 K) :=
      ((continuous_In 2).sub ((continuous_pow 2).div_const 16)).continuousOn
    have hgmono : StrictMonoOn g (Set.Icc 0 K) := by
      refine strictMonoOn_of_deriv_pos (convex_Icc 0 K) hgcont fun t ht => ?_
      rw [interior_Icc] at ht
      have ht_dist : dist t (0:ℝ) < δ₁ := by
        rw [Real.dist_eq, sub_zero, abs_of_pos ht.1]
        linarith [ht.2]
      have hgt : t / 8 < (I1 t + In 3 t) / 2 := hδ₁ ht_dist ht.1
      have hdg : HasDerivAt g ((I1 t + In 3 t) / 2 - t / 8) t := by
        have hsq : HasDerivAt (fun x : ℝ => x ^ 2 / 16) (t / 8) t := by
          have h := (hasDerivAt_pow 2 t).div_const (16:ℝ)
          convert h using 1
          ring
        exact (hasDerivAt_In2 t).sub hsq
      rw [hdg.deriv]
      linarith
    have hlt := hgmono ⟨le_refl 0, hKpos.le⟩ ⟨hKpos.le, le_refl K⟩ hKpos
    dsimp only [g] at hlt
    rw [In2_zero] at hlt
    linarith
  have hI0_cont : ContinuousAt I0 0 := (hasDerivAt_I0 0).continuousAt
  have hI0_lt2 : ∀ᶠ K in 𝓝[>] (0:ℝ), I0 K < 2 := by
    refine Filter.Eventually.filter_mono nhdsWithin_le_nhds ?_
    have hmem : Set.Iio (2:ℝ) ∈ 𝓝 (I0 0) := by
      rw [I0_zero]; exact Iio_mem_nhds (by norm_num)
    exact hI0_cont.preimage_mem_nhds hmem
  have hR0_ltK : ∀ᶠ K in 𝓝[>] (0:ℝ), R0 K < K := by
    have hslopeR : ∀ᶠ K in 𝓝[>] (0:ℝ), slope R0 0 K < 1 :=
      ((hasDerivAt_iff_tendsto_slope.mp hasDerivAt_R0_zero).mono_left (nhdsGT_le_nhdsNE 0)).eventually_lt_const
        (by norm_num : (1 / 2 : ℝ) < 1)
    filter_upwards [hslopeR, self_mem_nhdsWithin] with K hK hK0
    have hKpos : (0:ℝ) < K := hK0
    rw [slope_def_field, R0_zero, sub_zero, sub_zero] at hK
    have hmul := mul_lt_mul_of_pos_right hK hKpos
    rw [div_mul_cancel₀ _ hKpos.ne', one_mul] at hmul
    exact hmul
  have hsmall1 : ∀ᶠ K in 𝓝[>] (0:ℝ), K < δ₁ :=
    Filter.Eventually.filter_mono nhdsWithin_le_nhds (Iio_mem_nhds hδ₁pos)
  have hsmall2 : ∀ᶠ K in 𝓝[>] (0:ℝ), K < 1 / 6 :=
    Filter.Eventually.filter_mono nhdsWithin_le_nhds (Iio_mem_nhds (by norm_num))
  filter_upwards [self_mem_nhdsWithin, hsmall1, hsmall2, hI0_lt2, hR0_ltK] with K hK0 hKδ hK6 hI02 hR0K
  have hKpos : (0:ℝ) < K := hK0
  have hI0pos : 0 < I0 K := I0_pos K
  have hIn2 : K ^ 2 / 16 < In 2 K := hIn2_lower K hKpos hKδ
  have hratio : K ^ 2 / 32 < In 2 K / I0 K := by
    rw [lt_div_iff₀ hI0pos]
    have h1 : (K ^ 2 / 32) * I0 K < (K ^ 2 / 32) * 2 :=
      mul_lt_mul_of_pos_left hI02 (by positivity)
    linarith
  have hR0_nonneg : 0 ≤ R0 K := (R0_pos hKpos).le
  have hR04 : R0 K ^ 4 < K ^ 4 := pow_lt_pow_left₀ hR0K hR0_nonneg (by norm_num)
  have hK4 : K ^ 4 < K ^ 2 / 32 := by
    have hKsq : 0 < K ^ 2 := pow_pos hKpos 2
    have hlt32 : K ^ 2 < 1 / 32 := by nlinarith
    have hmul := mul_lt_mul_of_pos_left hlt32 hKsq
    linarith
  rw [curvatureFactor2_eq_In2]
  exact mul_pos hKpos (by linarith)

/-- Derivative of `curvatureFactor2` for `K ≠ 0`. -/
theorem hasDerivAt_curvatureFactor2 (K : ℝ) (hK : K ≠ 0) :
    HasDerivAt curvatureFactor2
      ((1 - R0 K ^ 4) - (4 * K * R0 K ^ 3 + 2) * gKK K) K := by
  have hR : HasDerivAt R0 (gKK K) K := hasDerivAt_R0_eq_gKK K hK
  have hR4 : HasDerivAt (fun k => R0 k ^ 4) (4 * R0 K ^ 3 * gKK K) K := by
    have h := hR.fun_pow 4
    simpa using h
  have h1m : HasDerivAt (fun k => 1 - R0 k ^ 4) (-(4 * R0 K ^ 3 * gKK K)) K :=
    ((hasDerivAt_const K (1:ℝ)).sub hR4).congr_deriv (by ring)
  have h1 := (hasDerivAt_id' K).mul h1m
  have h2 := hR.const_mul (2:ℝ)
  have h := h1.sub h2
  convert h using 1
  ring

/-- **Riccati Differential Barrier for `F₂`:**
At ANY `K > 0` where `F₂(K) = K(1 - R₀(K)⁴) - 2 R₀(K) = 0`, its derivative is strictly positive:
  `F₂'(K) = 2 R₀(K)² (1 - R₀(K)²)² / (1 + R₀(K)²) > 0`. -/
theorem curvatureFactor2_deriv_pos_of_eq_zero {K : ℝ} (hK : 0 < K)
    (hzero : curvatureFactor2 K = 0) :
    0 < (1 - R0 K ^ 4) - (4 * K * R0 K ^ 3 + 2) * gKK K := by
  set y : ℝ := R0 K
  have hy_pos : 0 < y := R0_pos hK
  have hy_lt1 : y < 1 := R0_lt_one K
  have h1my2 : 0 < 1 - y ^ 2 := by nlinarith
  have h1py2 : 0 < 1 + y ^ 2 := by positivity
  have h1my4 : 0 < 1 - y ^ 4 := by
    have : 1 - y ^ 4 = (1 - y ^ 2) * (1 + y ^ 2) := by ring
    rw [this]; exact mul_pos h1my2 h1py2
  have hKeq : K = 2 * y / (1 - y ^ 4) := by
    have hmul : K * (1 - y ^ 4) = 2 * y := by
      have hz : K * (1 - y ^ 4) - 2 * y = 0 := hzero
      linarith
    exact eq_div_of_mul_eq h1my4.ne' hmul
  have hid : (1 - y ^ 4) - (4 * K * y ^ 3 + 2) * (1 - y ^ 2 - y / K) =
      2 * y ^ 2 * (1 - y ^ 2) ^ 2 / (1 + y ^ 2) := by
    rw [hKeq]
    field_simp [hy_pos.ne', h1my4.ne', h1py2.ne']
    ring
  change 0 < (1 - y ^ 4) - (4 * K * y ^ 3 + 2) * (1 - y ^ 2 - y / K)
  rw [hid]
  exact div_pos (mul_pos (mul_pos (by norm_num) (pow_pos hy_pos 2)) (pow_pos h1my2 2)) h1py2

/-- **Global Positivity of `F₂(K) = K(1 - R₀(K)⁴) - 2 R₀(K) > 0` for ALL `K > 0`:**
Equivalently the sharp modified-Bessel ratio inequality `2 R₀(K) < K (1 - R₀(K)⁴)` (or
`R₀(K)⁴ < I₂(K)/I₀(K)`). Proved via small-`K` positivity plus the Riccati first-crossing barrier. -/
theorem curvatureFactor2_pos (K : ℝ) (hK : 0 < K) : 0 < curvatureFactor2 K := by
  by_contra hle
  push Not at hle
  have hev := eventually_curvatureFactor2_pos
  rw [eventually_nhdsWithin_iff, Metric.eventually_nhds_iff] at hev
  obtain ⟨δ, hδpos, hδ⟩ := hev
  have hpos_on_small : ∀ t, 0 < t → t < δ → 0 < curvatureFactor2 t := by
    intro t htpos htlt
    apply hδ
    · rw [Real.dist_eq, sub_zero, abs_of_pos htpos]; exact htlt
    · exact htpos
  have hKge : δ ≤ K := by
    by_contra hlt
    push Not at hlt
    linarith [hpos_on_small K hK hlt]
  have hcont : Continuous curvatureFactor2 := by
    unfold curvatureFactor2
    exact (continuous_id.mul (continuous_const.sub (continuous_R0.pow 4))).sub
      (continuous_const.mul continuous_R0)
  let S : Set ℝ := {t ∈ Set.Icc (δ / 2) K | curvatureFactor2 t ≤ 0}
  have hS_closed : IsClosed S :=
    isClosed_Icc.inter (isClosed_le hcont continuous_const)
  have hS_compact : IsCompact S :=
    isCompact_Icc.of_isClosed_subset hS_closed (fun _ ht => ht.1)
  have hS_ne : S.Nonempty := ⟨K, ⟨⟨by linarith, le_refl K⟩, hle⟩⟩
  obtain ⟨tstar, htstar_mem, htstar_min⟩ := hS_compact.exists_isMinOn hS_ne continuousOn_id
  have htstar_pos : 0 < tstar := by linarith [htstar_mem.1.1]
  have hpos_left : ∀ t, 0 < t → t < tstar → 0 < curvatureFactor2 t := by
    intro t htpos htlt
    by_cases htd : t < δ
    · exact hpos_on_small t htpos htd
    · push Not at htd
      by_contra ht_le
      push Not at ht_le
      have htS : t ∈ S := ⟨⟨by linarith, le_trans htlt.le htstar_mem.1.2⟩, ht_le⟩
      have hmin : tstar ≤ t := isMinOn_iff.mp htstar_min t htS
      linarith
  have htstar_zero : curvatureFactor2 tstar = 0 := by
    apply le_antisymm htstar_mem.2
    have hnonneg : ∀ᶠ t in 𝓝[<] tstar, (0:ℝ) ≤ curvatureFactor2 t := by
      have hpos_nhds : ∀ᶠ t in 𝓝[<] tstar, (0:ℝ) < t :=
        Filter.Eventually.filter_mono nhdsWithin_le_nhds (Ioi_mem_nhds htstar_pos)
      filter_upwards [hpos_nhds, self_mem_nhdsWithin] with t ht0 htlt
      exact (hpos_left t ht0 htlt).le
    have htend : Tendsto curvatureFactor2 (𝓝[<] tstar) (𝓝 (curvatureFactor2 tstar)) :=
      hcont.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
    exact ge_of_tendsto htend hnonneg
  have hd := hasDerivAt_curvatureFactor2 tstar htstar_pos.ne'
  have hd_pos : 0 < (1 - R0 tstar ^ 4) - (4 * tstar * R0 tstar ^ 3 + 2) * gKK tstar :=
    curvatureFactor2_deriv_pos_of_eq_zero htstar_pos htstar_zero
  have hslope_pos : ∀ᶠ t in 𝓝[<] tstar, (0:ℝ) < slope curvatureFactor2 tstar t :=
    ((hasDerivAt_iff_tendsto_slope.mp hd).mono_left (nhdsLT_le_nhdsNE tstar)).eventually_const_lt
      hd_pos
  have hpos_nhds : ∀ᶠ t in 𝓝[<] tstar, (0:ℝ) < t :=
    Filter.Eventually.filter_mono nhdsWithin_le_nhds (Ioi_mem_nhds htstar_pos)
  have hcontra : ∀ᶠ t in 𝓝[<] tstar, False := by
    filter_upwards [hslope_pos, hpos_nhds, self_mem_nhdsWithin] with t hst ht0 htlt
    have hsub_neg : t - tstar < 0 := sub_neg.mpr htlt
    rw [slope_def_field, htstar_zero, sub_zero] at hst
    have hneg : curvatureFactor2 t < 0 := by
      have hmul := mul_neg_of_pos_of_neg hst hsub_neg
      rwa [div_mul_cancel₀ _ hsub_neg.ne] at hmul
    linarith [hpos_left t ht0 htlt]
  exact hcontra.exists.choose_spec

/-- **Global Negative Gaussian Curvature of the 2D von Mises Fisher–Rao Manifold (`K > 0`):**
For EVERY coupling `K > 0`, `vonMisesGaussianCurvature K < 0` (not bounded away from `0`:
approaches `0⁻` as `K → 0⁺`). -/
theorem vonMisesGaussianCurvature_neg (K : ℝ) (hK : 0 < K) :
    vonMisesGaussianCurvature K < 0 := by
  rw [vonMisesGaussianCurvature_eq_factored hK.ne']
  have hF1 : 0 < 2 * R0 K - K * (1 - R0 K ^ 2) := by
    linarith [scha_sharp K hK]
  have hF2 : 0 < K * (1 - R0 K ^ 4) - 2 * R0 K := curvatureFactor2_pos K hK
  have hden : 0 < 4 * (gKK K * gMuMu K) ^ 2 := by
    have hdet := fisherDet_pos hK
    positivity
  exact div_neg_of_neg_of_pos (neg_neg_of_pos (mul_pos hF1 hF2)) hden

/-- Evenness of `vonMisesGaussianCurvature`: `K_Gauss(-K) = K_Gauss(K)` for all `K ≠ 0`. -/
theorem vonMisesGaussianCurvature_neg_arg {K : ℝ} (hK : K ≠ 0) :
    vonMisesGaussianCurvature (-K) = vonMisesGaussianCurvature K := by
  rw [vonMisesGaussianCurvature_eq_factored (neg_ne_zero.mpr hK),
      vonMisesGaussianCurvature_eq_factored hK]
  unfold gKK gMuMu
  rw [R0_neg]
  field_simp [hK]
  ring

/-- Global negative curvature for ALL nonzero couplings `K ≠ 0` (by evenness from `K > 0`). -/
theorem vonMisesGaussianCurvature_neg_of_ne_zero {K : ℝ} (hK : K ≠ 0) :
    vonMisesGaussianCurvature K < 0 := by
  rcases lt_or_gt_of_ne hK with hneg | hpos
  · rw [← vonMisesGaussianCurvature_neg_arg hK]
    exact vonMisesGaussianCurvature_neg (-K) (by linarith)
  · exact vonMisesGaussianCurvature_neg K hpos

end NegativeCurvatureProof

/-! ## Registered Foundation Nodes (One Dedicated Decl per Claim) -/

section RegisteredNodes

-- `imports := []` denotes zero external/carried empirical imports; Lean DAG dependencies and
-- `.rooted` provenance are checked automatically by `Tools/GenViews.lean` via `foundationDeps`.

def node_fisherKK_fullCircle : NodeMeta :=
  { decl := ``fisherKK_fullCircle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FULL-CIRCLE RADIAL VON MISES FISHER INFORMATION: for all μ ∈ ℝ and K ≠ 0, ∫_{-π}^{π} p(θ;K,μ)(∂_K log p)² dθ = g_KK(K) = 1 - R₀² - R₀/K",
    paper := "Coherence Landscape Curvature (Family 5); full-circle Fisher–Rao metric from Bessel.lean" }

def node_fisherMuMu_fullCircle : NodeMeta :=
  { decl := ``fisherMuMu_fullCircle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FULL-CIRCLE ANGULAR VON MISES FISHER INFORMATION: for all K, μ ∈ ℝ, ∫_{-π}^{π} p(θ;K,μ)(∂_μ log p)² dθ = g_μμ(K) = K R₀(K)",
    paper := "Coherence Landscape Curvature (Family 5); rides In_recurrence and I2c_eq" }

def node_fisherKMu_fullCircle : NodeMeta :=
  { decl := ``fisherKMu_fullCircle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FULL-CIRCLE OFF-DIAGONAL VON MISES FISHER VANISHING: for all K, μ ∈ ℝ, ∫_{-π}^{π} p(θ;K,μ)(∂_K log p)(∂_μ log p) dθ = 0",
    paper := "Coherence Landscape Curvature (Family 5); 2π-periodicity and odd parity" }

def node_vonMisesFisherForm_pos : NodeMeta :=
  { decl := ``vonMisesFisherForm_pos,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "2D VON MISES FISHER–RAO POSITIVE-DEFINITENESS: for K > 0 and (dK, dMu) ≠ (0, 0), g_KK(K) dK² + g_μμ(K) dμ² > 0",
    paper := "Coherence Landscape Curvature (Family 5); rides R0_deriv_pos and I1_pos" }

def node_logPartition_strictConvexOn_univ : NodeMeta :=
  { decl := ``logPartition_strictConvexOn_univ,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GLOBAL STRICT CONVEXITY OF VON MISES LOG-PARTITION: ψ(K) = log I₀(K) is strictly convex on all of ℝ (via R₀ odd and strictly increasing)",
    paper := "Coherence Landscape Curvature (Family 5); rides R0_strictMonoOn" }

def node_channelCapacity_eq_legendre_sup : NodeMeta :=
  { decl := ``channelCapacity_eq_legendre_sup,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LEGENDRE–FENCHEL CONJUGATE CHARACTERIZATION OF CHANNEL CAPACITY: channelCapacity K = sup_{K' ∈ ℝ}(K' R₀(K) - log I₀(K')), uniquely attained at K' = K",
    paper := "Coherence Landscape Curvature (Family 5); bridges logPartition to ChannelCapacity" }

def node_clrPotential_second_deriv : NodeMeta :=
  { decl := ``clrPotential_second_deriv,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED CLR POTENTIAL SECOND DERIVATIVE: for K ≠ 0 (and r ≠ 0 in the physical regime; 2/0 = 0 in Lean), HasDerivAt (deriv (vonMisesPotential η r c)) (η (2/r - c g_KK(K))) K",
    paper := "Coherence Landscape Curvature (Family 5); rooted on CLR.vonMisesPotential & clrDrift" }

def node_clrDrift_fixedPoint_iff_supercritical : NodeMeta :=
  { decl := ``clrDrift_fixedPoint_iff_supercritical,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED CLR SUPERCRITICAL BIFURCATION IFF: for η ≠ 0, r > 0, c > 0, positive clrDrift = 0 exists iff 4 < r·c (and is unique when 4 < r·c)",
    paper := "Coherence Landscape Curvature (Family 5); rooted on CLR.clrDrift via BesselTuran.scha_sharp" }

def node_clrPotential_hessian_pos_at_fixedPoint : NodeMeta :=
  { decl := ``clrPotential_hessian_pos_at_fixedPoint,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED CLR EQUILIBRIUM HESSIAN POSITIVITY: at any clrDrift η r c K = 0 (η,c,K > 0), r > 0 and V''(K) = (ηc/K)(2R₀(K) - K(1-R₀(K)²)) > 0",
    paper := "Coherence Landscape Curvature (Family 5); rooted on CLR.vonMisesPotential & clrDrift" }

def node_vonMisesGaussianCurvature_eq_liouville_deriv : NodeMeta :=
  { decl := ``vonMisesGaussianCurvature_eq_liouville_deriv,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "INTRINSIC LIOUVILLE CURVATURE FORMULA FOR 2D VON MISES METRIC: vonMisesGaussianCurvature K = -(1/(2√(g_KK g_μμ))) deriv(deriv g_μμ / √(g_KK g_μμ)) K",
    paper := "Coherence Landscape Curvature (Family 5); calibrated on ℝ², S², hyperbolic polar, and Poincaré upper half-plane" }

def node_vonMisesGaussianCurvature_eq_factored : NodeMeta :=
  { decl := ``vonMisesGaussianCurvature_eq_factored,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT TWO-FACTOR VON MISES GAUSSIAN CURVATURE IDENTITY: K_Gauss(K) = -(F₁(K) · F₂(K)) / (4(g_KK g_μμ)²) for all K ≠ 0",
    paper := "Coherence Landscape Curvature (Family 5)" }

def node_curvatureFactor2_pos : NodeMeta :=
  { decl := ``curvatureFactor2_pos,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SHARP BESSEL RATIO INEQUALITY F₂ > 0: for all K > 0, K(1 - R₀(K)⁴) > 2 R₀(K) (equiv. R₀(K)⁴ < I₂(K)/I₀(K)), proved via Riccati differential barrier",
    paper := "Coherence Landscape Curvature (Family 5)" }

def node_vonMisesGaussianCurvature_neg : NodeMeta :=
  { decl := ``vonMisesGaussianCurvature_neg_of_ne_zero,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GLOBAL NEGATIVE GAUSSIAN CURVATURE OF 2D VON MISES MANIFOLD: for all K ≠ 0 (via K > 0 and evenness), vonMisesGaussianCurvature K < 0",
    paper := "Coherence Landscape Curvature (Family 5); formal sign verification of 2D von Mises Fisher–Rao curvature" }

end RegisteredNodes

end Foundation.Rung0.CoherenceLandscape

#print axioms Foundation.Rung0.CoherenceLandscape.integral_vonMisesDensity
#print axioms Foundation.Rung0.CoherenceLandscape.hasDerivAt_log_vonMisesDensity_K
#print axioms Foundation.Rung0.CoherenceLandscape.hasDerivAt_log_vonMisesDensity_mu
#print axioms Foundation.Rung0.CoherenceLandscape.fisherKK_fullCircle
#print axioms Foundation.Rung0.CoherenceLandscape.fisherMuMu_fullCircle
#print axioms Foundation.Rung0.CoherenceLandscape.fisherKMu_fullCircle
#print axioms Foundation.Rung0.CoherenceLandscape.gKK_eq_vonMises_variance
#print axioms Foundation.Rung0.CoherenceLandscape.gMuMu_eq_vonMises_angular_fisher
#print axioms Foundation.Rung0.CoherenceLandscape.fisher_offdiag_eq_zero
#print axioms Foundation.Rung0.CoherenceLandscape.vonMisesFisherForm_pos
#print axioms Foundation.Rung0.CoherenceLandscape.R0_strictMono
#print axioms Foundation.Rung0.CoherenceLandscape.logPartition_strictConvexOn_univ
#print axioms Foundation.Rung0.CoherenceLandscape.channelCapacity_eq_legendre_sup
#print axioms Foundation.Rung0.CoherenceLandscape.channelCapacity_strictMonoOn
#print axioms Foundation.Rung0.CoherenceLandscape.clrPotential_second_deriv
#print axioms Foundation.Rung0.CoherenceLandscape.clrDrift_fixedPoint_iff_supercritical
#print axioms Foundation.Rung0.CoherenceLandscape.clrPotential_hessian_pos_at_fixedPoint
#print axioms Foundation.Rung0.CoherenceLandscape.clr_fixedPoint_metric_and_capacity
#print axioms Foundation.Rung0.CoherenceLandscape.brioschi_flat_polar
#print axioms Foundation.Rung0.CoherenceLandscape.brioschi_unit_sphere
#print axioms Foundation.Rung0.CoherenceLandscape.brioschi_hyperbolic_plane
#print axioms Foundation.Rung0.CoherenceLandscape.brioschi_upper_half_plane
#print axioms Foundation.Rung0.CoherenceLandscape.vonMisesGaussianCurvature_eq_liouville_deriv
#print axioms Foundation.Rung0.CoherenceLandscape.vonMisesGaussianCurvature_eq_factored
#print axioms Foundation.Rung0.CoherenceLandscape.curvatureFactor2_deriv_pos_of_eq_zero
#print axioms Foundation.Rung0.CoherenceLandscape.curvatureFactor2_pos
#print axioms Foundation.Rung0.CoherenceLandscape.vonMisesGaussianCurvature_neg
#print axioms Foundation.Rung0.CoherenceLandscape.vonMisesGaussianCurvature_neg_of_ne_zero
