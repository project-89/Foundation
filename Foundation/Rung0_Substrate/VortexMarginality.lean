/-
Rung 0 (substrate) — VORTEX MARGINALITY + the composed EDGE LAW statics (kernel).

This file adds the FORMALIZABLE CORES of the constrained-ascent (Edge Law) arc as kernel nodes,
extending BandEdge.lean / KKT.lean. Three pieces:

(1) THE MARGINALITY LEMMA (`vortex_marginality`, + the binding `vortex_free_energy_binding`).
    The Kosterlitz vortex-pair free energy `F(R) = (πK − 2)·log(R/a)` on the transverse plane
    (α paper part (ii), `papers/publication/coherence_lattice_alpha/paper.tex:753-759`), as pure
    real analysis:
      • K > 2/π ⇒ F > 0 (and StrictMono ↑ in R: the pair binding force is attractive, F → +∞ —
        the vortex is CONFINED, `vortex_free_energy_binding`);
      • K < 2/π ⇒ F < 0 (→ −∞: pair proliferation);
      • K = 2/π ⇒ F = 0 for ALL R (MARGINAL — neither confined nor proliferating);
      • UNIQUENESS: `F(K,R) = 0 ↔ K = 2/π` for any single R > a (log(R/a) ≠ 0).
    ROLE (say it plainly): this formalizes the MARGINALITY CONDITION — 2/π in its correct,
    UNIVERSAL-JUMP role (the stiffness at which a free vortex is marginal), NOT a bare-coupling
    assignment. The identification of the `K` in `F` with the substrate's frozen CLR coupling
    `K_eff` is the link **[H-STIFF]** — a HYPOTHESIS, **NOT proven here** (on a frozen-J lattice it
    FAILS: bare β_c ≈ 1.12 vs the renormalized jump 2/π). See
    `docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md §1-2` and `docs/EDGE_LAW_PINNING_2026-07-04.md §9`.

(2) THE COMPOSED EDGE LAW (`edge_law_pinned`). Given the hypotheses of `kkt_stationarity_1d`
    (KKT.lean) PLUS a NONVANISHING objective gradient `deriv f Kstar ≠ 0`, a KKT point is
    BOUNDARY-PINNED: `g Kstar = 0` AND the multiplier is STRICTLY positive, μ > 0. The interior
    branch is logically impossible (it forces `deriv f = 0`); complementary slackness + stationarity
    then give g = 0 and μ = −f′/g′ > 0. This is the Edge Law STATICS as ONE kernel statement. The
    nonvanishing-gradient hypothesis is discharged NUMERICALLY by the repel cert
    (`certs/clr_repulsion/repel_cert.py`: `V′(K_BKT) = −0.1192·η ≠ 0`) [CERT] — supplied as the
    hypothesis `hf'`, not proven inside Lean. See `docs/EDGE_LAW_PINNING_2026-07-04.md §2,4,7`.

(3) THE QLRO AMPLITUDE (`qlro_amplitude`). The spin-wave/Debye–Waller amplitude relation
    `A = ⟨e^{iθ}⟩ = exp(−Var/2)` for a centered Gaussian phase θ, as a thin kernel WRAPPER over
    mathlib's `ProbabilityTheory.charFun_gaussianReal`: `charFun (gaussianReal 0 v) 1 = exp(−v/2)`,
    with v the phase variance. HONEST SCOPE: this is the GAUSSIAN IDENTITY ONLY. The LATTICE
    Green-function log-divergence step — `Var(θ) ∼ (T/2πK)·log(L/a)`, which turns this amplitude into
    the QLRO algebraic decay — stays DERIVED-paper, NOT kernel (not formalized here).

HONEST STATUS: `proven` (all nodes kernel-certified, no sorry; axiom basis = blessed three). K_BKT =
2/π stays THE PROGRAM IMPORT; [H-STIFF] stays HYPOTHESIS; the dynamics half (T-PD convergence) stays
OPEN (`docs/EDGE_LAW_PINNING_2026-07-04.md §8`). Rides `kkt_stationarity_1d` (KKT.lean) and mathlib.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.KKT
import Foundation.Rung0_Substrate.BandEdge

namespace Foundation.Rung0
open Real Foundation.Meta

/-- **The Kosterlitz vortex-pair free energy** `F(R) = (πK − 2)·log(R/a)** on the transverse plane
(α paper part (ii), `paper.tex:753-759`). `K` is the effective coupling/stiffness, `R` the
pair separation, `a` the core radius. -/
noncomputable def vortexFreeEnergy (K R a : ℝ) : ℝ := (π * K - 2) * Real.log (R / a)

/-- **THE MARGINALITY LEMMA** — the three vortex regimes and the UNIQUENESS of `2/π`, as pure real
analysis (kernel). For `0 < a < R` (so `log(R/a) > 0`):

  • **(i) confined**  `2/π < K → 0 < F`  (binding; StrictMono ↑ in R is `vortex_free_energy_binding`);
  • **(ii) proliferating**  `K < 2/π → F < 0`;
  • **(iii) marginal**  `K = 2/π → F = 0`  (for all R);
  • **UNIQUENESS**  `F = 0 ↔ K = 2/π`  (single R > a suffices, since `log(R/a) ≠ 0`).

ROLE: this is the MARGINALITY CONDITION — `2/π` in its universal-jump role, the unique coupling
consistent with a single isolated stable vortex. **[H-STIFF]** — that the `K` here IS the substrate's
frozen CLR coupling `K_eff` — is a HYPOTHESIS and is **NOT proven here** (`ALPHA_2PI_ROLE_AUDIT_2026-07-05`
§2; on a frozen-J lattice the identification FAILS). `2/π` is IMPORTED (Kosterlitz); this fixes its
ROLE, not its value. -/
theorem vortex_marginality {a R K : ℝ} (ha : 0 < a) (haR : a < R) :
    (2 / π < K → 0 < vortexFreeEnergy K R a) ∧
    (K < 2 / π → vortexFreeEnergy K R a < 0) ∧
    (K = 2 / π → vortexFreeEnergy K R a = 0) ∧
    (vortexFreeEnergy K R a = 0 ↔ K = 2 / π) := by
  have hπ : (0 : ℝ) < π := Real.pi_pos
  have hπ0 : (π : ℝ) ≠ 0 := ne_of_gt hπ
  have hval : π * (2 / π) = 2 := by field_simp
  have hlog : 0 < Real.log (R / a) := Real.log_pos ((one_lt_div ha).mpr haR)
  -- (iii) marginal, reused for the reverse direction of the uniqueness iff
  have hmarg : K = 2 / π → vortexFreeEnergy K R a = 0 := by
    intro h
    have hc0 : π * K - 2 = 0 := by rw [h, hval]; norm_num
    simp only [vortexFreeEnergy, hc0, zero_mul]
  refine ⟨?_, ?_, hmarg, ?_⟩
  · -- (i) confined: πK − 2 > 0, times positive log ⇒ F > 0
    intro hK
    have hcoef : 0 < π * K - 2 := by
      have h1 := mul_lt_mul_of_pos_left hK hπ    -- π * (2/π) < π * K
      rw [hval] at h1                             -- 2 < π * K
      linarith
    simp only [vortexFreeEnergy]
    exact mul_pos hcoef hlog
  · -- (ii) proliferating: πK − 2 < 0, times positive log ⇒ F < 0
    intro hK
    have hcoef : π * K - 2 < 0 := by
      have h1 := mul_lt_mul_of_pos_left hK hπ    -- π * K < π * (2/π)
      rw [hval] at h1                             -- π * K < 2
      linarith
    simp only [vortexFreeEnergy]
    exact mul_neg_of_neg_of_pos hcoef hlog
  · -- UNIQUENESS: F = 0 ↔ K = 2/π (log(R/a) ≠ 0 kills the trivial branch)
    constructor
    · intro h
      simp only [vortexFreeEnergy] at h
      have hc0 : π * K - 2 = 0 := by
        rcases mul_eq_zero.mp h with h1 | h2
        · exact h1
        · exact absurd h2 hlog.ne'
      field_simp
      linear_combination hc0
    · exact hmarg

/-- **The binding (confined) regime is StrictMono in R** — the "F → +∞" content (kernel).
For `0 < a` and `2/π < K`, `R ↦ F(R) = (πK − 2)·log(R/a)` is strictly increasing on `(a, ∞)`: the
positive coefficient `πK − 2 > 0` times the strictly-increasing `log(R/a)`. Physically the pair
binding force is attractive and a single isolated vortex costs unbounded free energy — the vortex is
CONFINED (α paper part (ii), confined branch). -/
theorem vortex_free_energy_binding {a K : ℝ} (ha : 0 < a) (hK : 2 / π < K) :
    StrictMonoOn (fun R => vortexFreeEnergy K R a) (Set.Ioi a) := by
  have hπ : (0 : ℝ) < π := Real.pi_pos
  have hval : π * (2 / π) = 2 := by field_simp
  have hcoef : 0 < π * K - 2 := by
    have h1 := mul_lt_mul_of_pos_left hK hπ
    rw [hval] at h1
    linarith
  intro x hx y _ hxy
  have hx' : a < x := hx
  have hx0 : (0 : ℝ) < x := ha.trans hx'
  have hxa : (0 : ℝ) < x / a := div_pos hx0 ha
  have hlt : x / a < y / a := by
    rw [div_eq_mul_inv, div_eq_mul_inv]
    exact mul_lt_mul_of_pos_right hxy (inv_pos.mpr ha)
  simp only [vortexFreeEnergy]
  exact mul_lt_mul_of_pos_left (Real.log_lt_log hxa hlt) hcoef

/-- **THE COMPOSED EDGE LAW (statics)** — a KKT point with NONVANISHING objective gradient is
BOUNDARY-PINNED with a STRICTLY POSITIVE multiplier (kernel). Under the hypotheses of
`kkt_stationarity_1d` (`f, g` differentiable at `Kstar`; `Kstar` a local min of `f` on `{g ≤ 0}`;
feasibility; the 1-D constraint qualification) PLUS `hf' : deriv f Kstar ≠ 0`:

  `g Kstar = 0`  AND  `∃ μ, 0 < μ ∧ deriv f Kstar + μ · deriv g Kstar = 0`.

The interior branch of KKT (which forces `deriv f = 0`) is excluded by `hf'`, so the optimum sits on
the boundary with `μ = −f′/g′ > 0` — the Edge Law statics as one statement. The nonvanishing-gradient
hypothesis `hf'` is the CERT-supplied fact `V′(K_BKT) = −0.1192·η ≠ 0` (`certs/clr_repulsion/repel_cert.py`),
NOT proven inside Lean. See `docs/EDGE_LAW_PINNING_2026-07-04.md §2,4,7`. Rides `kkt_stationarity_1d`. -/
theorem edge_law_pinned (f g : ℝ → ℝ) (Kstar : ℝ)
    (hf : DifferentiableAt ℝ f Kstar) (hg : DifferentiableAt ℝ g Kstar)
    (hmin : IsLocalMinOn f {K | g K ≤ 0} Kstar) (hfeas : g Kstar ≤ 0)
    (hcq : g Kstar = 0 → deriv g Kstar ≠ 0)
    (hf' : deriv f Kstar ≠ 0) :
    g Kstar = 0 ∧ ∃ μ : ℝ, 0 < μ ∧ deriv f Kstar + μ * deriv g Kstar = 0 := by
  obtain ⟨μ, hμ0, hslack, hstat⟩ :=
    kkt_stationarity_1d f g Kstar hf hg hmin hfeas hcq
  -- μ > 0: interior (μ = 0) would force deriv f = 0 via stationarity, contradicting hf'
  have hμpos : 0 < μ := by
    rcases hμ0.lt_or_eq with h | h
    · exact h
    · exfalso
      rw [← h, zero_mul, add_zero] at hstat
      exact hf' hstat
  -- boundary: complementary slackness with μ ≠ 0 forces g = 0
  have hg0 : g Kstar = 0 := by
    rcases mul_eq_zero.mp hslack with h | h
    · exact absurd h hμpos.ne'
    · exact h
  exact ⟨hg0, μ, hμpos, hstat⟩

open MeasureTheory ProbabilityTheory in
/-- **QLRO spin-wave amplitude** `A = ⟨e^{iθ}⟩ = exp(−Var/2)` for a centered Gaussian phase (kernel
wrapper). The characteristic function of the centered Gaussian `gaussianReal 0 v` (variance `v`) at
unit wavevector `t = 1` is `exp(−v/2)` — the coherent order-parameter amplitude. Thin wrapper over
mathlib's `ProbabilityTheory.charFun_gaussianReal`. HONEST SCOPE: this is the GAUSSIAN IDENTITY ONLY;
the lattice Green-function log-divergence `Var(θ) ∼ (T/2πK)·log(L/a)` that turns this amplitude into
the QLRO algebraic decay stays DERIVED-paper, NOT kernel. -/
theorem qlro_amplitude (v : NNReal) :
    charFun (gaussianReal 0 v) 1 = Complex.exp (- (v : ℝ) / 2) := by
  rw [charFun_gaussianReal]
  congr 1
  push_cast
  ring

/-! ### THE COEFFICIENT DERIVATION — the `F`-form's `π` and `2` derived from the profile integral
    (kernel; D2). The `F(R) = (πK − 2)·log(R/a)` shape used in `vortex_marginality` above takes its
    coefficients `π` and `2` as GIVEN. Here they are DERIVED-in-kernel from the two carried continuum
    inputs, upgrading the `F`-form from assumed-shape to assembled-shape:

      • the **energy** side: the unit-vortex spin-wave energy over the transverse annulus,
        `E = (K/2)·∫_{a≤r≤R} |∇θ|²·(2πr) dr` with the far-field profile `|∇θ| = 1/r`, equals
        `π·K·log(R/a)` — the coefficient **π is the ANGULAR integral** `∫dφ = 2π` (the `2πr dr`
        area element) folded against the `K/2` energy prefactor (`vortex_energy_coefficient`);
      • the **entropy** side: the placement/configurational count of a core in the transverse
        annulus scales as `(R/a)²`, so `S = log((R/a)²) = 2·log(R/a)` — the coefficient **2 is the
        SPATIAL DIMENSION** `d_perp = 2` of the vortex-line cross-section, appearing as the count's
        exponent (`vortex_entropy_coefficient`);
      • the **balance**: `F = E − T·S` at the program units `T = 1` reassembles
        `(πK − 2)·log(R/a)`, marginal (`F = 0 ∀R`) iff `K = 2/π = d_perp/π = 2/π`
        (`two_over_pi_balance`), reusing the uniqueness leg of `vortex_marginality`.

    **HONEST SCOPE — what is DERIVED vs CARRIED (the referee's import-laundering line).** The kernel
    derives the COEFFICIENTS (`π`, `2`) *from* the carried inputs; it does NOT derive `2/π` from
    substrate primitives. CARRIED (continuum/counting physics, standard 2D-XY / superfluid, cited
    `paper.tex:751-759`, NelsonKosterlitz1977): (a) the far-field profile `|∇θ| = 1/r` of a unit
    vortex; (b) the annulus area element `2πr dr`; (c) the placement count `∼ (R/a)²`. What is proven
    in-kernel: the radial integral `∫_a^R r⁻¹ = log(R/a)` (mathlib `integral_inv_of_pos`), the
    assembly of the `π` coefficient, the count-exponent identity `log((R/a)²) = 2·log(R/a)`
    (`Real.log_pow`), and the `F = E − S` balance whose zero locus is `K = 2/π`. So `2/π` is now
    exhibited as the RATIO `(cross-section dimension 2)/(angular integral π)` of two DERIVED
    coefficients — which LOCATES the import inside the carried profile+measure, not eliminates it.
    `2/π` stays IMPORTED (Kosterlitz); D1 quantifies the diamond-lattice corrections to (a)-(c). -/

/-- **THE VORTEX ENERGY COEFFICIENT** (kernel; D2). The spin-wave energy of a unit-charge vortex,
`E = (K/2)·∫_{a≤r≤R} |∇θ|²·(2πr) dr` with the far-field profile `|∇θ| = 1/r`, over the transverse
annulus `a ≤ r ≤ R`, equals `π·K·log(R/a)`. The **coefficient `π` is the angular integral**: the
`2π` from the area element `2πr dr` folded against the `K/2` energy prefactor, times the radial
integral `∫_a^R r⁻¹ = log(R/a)` (mathlib `integral_inv_of_pos`). CARRIED: the `1/r` profile and the
`2πr dr` measure (continuum 2D-XY, `paper.tex:751-759`). DERIVED here: the integral and the
`π`-coefficient assembly. -/
theorem vortex_energy_coefficient {a R K : ℝ} (ha : 0 < a) (haR : a < R) :
    (K / 2) * (∫ r in a..R, (1 / r) ^ 2 * (2 * π * r)) = π * K * Real.log (R / a) := by
  have hR : (0 : ℝ) < R := ha.trans haR
  -- On the annulus (r > 0) the integrand collapses: (1/r)²·(2πr) = 2π·r⁻¹ (the r from the area
  -- element cancels one power of the 1/r² profile — this is where the ANGULAR 2π survives).
  have hEq : Set.EqOn (fun r : ℝ => (1 / r) ^ 2 * (2 * π * r))
      (fun r : ℝ => 2 * π * r⁻¹) (Set.uIcc a R) := by
    intro x hx
    rw [Set.uIcc_of_le haR.le] at hx
    have hxne : x ≠ 0 := (ha.trans_le hx.1).ne'
    show (1 / x) ^ 2 * (2 * π * x) = 2 * π * x⁻¹
    field_simp
  have hint : (∫ r in a..R, (1 / r) ^ 2 * (2 * π * r)) = 2 * π * Real.log (R / a) := by
    have hinv : (∫ r in a..R, r⁻¹) = Real.log (R / a) := integral_inv_of_pos ha hR
    have hcm : (∫ r in a..R, 2 * π * r⁻¹) = 2 * π * ∫ r in a..R, r⁻¹ :=
      intervalIntegral.integral_const_mul (2 * π) (fun r => r⁻¹)
    rw [intervalIntegral.integral_congr hEq, hcm, hinv]
  rw [hint]; ring

/-- **THE VORTEX ENTROPY COEFFICIENT** (kernel; D2). The configurational entropy of a vortex core
placed in the transverse annulus, `S = log(placement count)` with count `∼ (R/a)²`, equals
`2·log(R/a)`. The **coefficient `2` is the spatial dimension `d_perp = 2`** of the vortex-line
cross-section, entering as the count's exponent — a thin wrapper over `Real.log_pow`. CARRIED: the
placement count `∼ (R/a)²` (the `d_perp = 2` transverse area, `paper.tex:751-757`). DERIVED here:
the exponent-as-coefficient identity `log(x²) = 2·log x`. -/
theorem vortex_entropy_coefficient {a R : ℝ} :
    Real.log ((R / a) ^ 2) = 2 * Real.log (R / a) := by
  rw [Real.log_pow]
  push_cast
  ring

/-- **THE `2/π` BALANCE** (kernel; D2) — the `F`-form assembled from the two DERIVED coefficients,
and its marginal locus. For `0 < a < R`:

  • `F(R) = E − S` where `E = (K/2)·∫_{a≤r≤R}|∇θ|²(2πr)dr` is the annulus energy
    (`vortex_energy_coefficient`, coefficient `π`) and `S = log((R/a)²)` is the count entropy
    (`vortex_entropy_coefficient`, coefficient `2`) — so `F = (πK − 2)·log(R/a)` is now the
    ASSEMBLED shape, its coefficients derived from the profile integral + the `d_perp = 2` count,
    not posited;
  • `F = 0` for all `R` iff `K = 2/π` (the marginal coupling; reuses the uniqueness leg of
    `vortex_marginality`).

This exhibits `2/π = 2/π = (cross-section dimension)/(angular integral)` as the ratio of the two
derived coefficients. `2/π` stays IMPORTED (Kosterlitz); the CONTINUUM `1/r` profile + `(R/a)²`
count are CARRIED (D1 quantifies the lattice corrections). Rides `vortex_energy_coefficient`,
`vortex_entropy_coefficient`, and `vortex_marginality`. -/
theorem two_over_pi_balance {a R K : ℝ} (ha : 0 < a) (haR : a < R) :
    vortexFreeEnergy K R a
        = (K / 2) * (∫ r in a..R, (1 / r) ^ 2 * (2 * π * r)) - Real.log ((R / a) ^ 2)
      ∧ (vortexFreeEnergy K R a = 0 ↔ K = 2 / π) := by
  refine ⟨?_, (vortex_marginality ha haR).2.2.2⟩
  rw [vortex_energy_coefficient ha haR, vortex_entropy_coefficient]
  simp only [vortexFreeEnergy]
  ring

/-! ### THE PROFILE DERIVATION — attacking the ONE input `vortex_energy_coefficient` CARRIES:
    the `1/r` far-field profile (T-3, `docs/VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md`).

    `vortex_energy_coefficient` above takes `|∇θ| = 1/r` as GIVEN (it appears literally as the
    integrand `(1/r)²`). The `TWO_OVER_PI_DERIVATION §2` note reconstructed the COEFFICIENT `π`
    (the angular integral) numerically but left the FORM — the `1/r` profile itself — an IMPORT
    from continuum XY. These two lemmas close the gap AT THE LEVEL THE FORM IS DETERMINED: the
    `1/r` profile is not an assumption but the ENERGY-MINIMIZER of the program's own spin-wave
    energy in the unit-winding class. The split is the physical one — azimuthal × radial:

      • **azimuthal half** (`vortex_azimuthal_gradient`): the winding constraint `∮∇θ·dl = 2π`
        (`π₁(S¹)=ℤ`, `paper.tex:451`, `CodimTwo.lean`) spread by rotational symmetry over a circle
        of circumference `2πr` forces the azimuthal gradient `g` to satisfy `g·(2πr) = 2π`, i.e.
        `g = 1/r`. THE `1/r` IS THE WINDING PER CIRCUMFERENCE — DERIVED, not posited;
      • **radial half** (`vortex_energy_minimizing`): among rotationally-symmetric unit-winding
        profiles — the fixed azimuthal `1/r` PLUS an arbitrary radial gradient `s(r)` — the
        spin-wave energy is `E[s] = πK·log(R/a) + (K/2)∫ s²·(2πr) dr ≥ πK·log(R/a)`, the excess
        the MANIFESTLY NONNEGATIVE radial-gradient energy (azimuthal ⊥ radial ⇒ NO cross term —
        the Pythagorean split). The minimum `πK·log(R/a)` is attained exactly at `s ≡ 0`, i.e.
        `|∇θ| = 1/r`. So the `1/r` profile is ENERGY-SELECTED — any deviation only ADDS energy.

    **HONEST TIERING (the residual import, stated plainly).** What is now DERIVED: (i) the azimuthal
    `1/r` is the winding-per-circumference (`vortex_azimuthal_gradient`); (ii) the radial part is
    zeroed by energy minimization, the excess being a positive quadratic form
    (`vortex_energy_minimizing`) — this is the lattice fact that stationarity of the spin-wave energy
    is the discrete Laplace/harmonic condition and the harmonic profile MINIMIZES (PSD graph
    Laplacian). What stays CARRIED: (a) the reduction of the full 2D minimizer to the
    rotationally-symmetric family (the cross-term-vanishing Fourier argument — NUMERIC: cross term
    `X = −0.0000` vs `E_pert`, `vortex_profile_from_energy.py` §C); (b) the EXACT `1/r` vs the
    discrete-harmonic profile with `O((a/r)²)` lattice corrections (the continuum limit — NUMERIC:
    the relaxed minimiser's azimuthal gradient → `1/r` to 0.1% and its energy slope → `π`, §A/§E);
    (c) the selection of the UNIT vortex as the excitation (topological, `π₁(S¹)=ℤ`, CARRIED). The
    NUMERIC (`experiments/ep_kuramoto/vortex_profile_from_energy.py`) MINIMISES the actual Kuramoto
    energy `H=−K∑cos(Δθ)` (NOT an imprint) and confirms the minimiser is discrete-harmonic
    (`(Lθ)_i → 8·10⁻⁷` far field), has `|∇θ|→1/r`, and energy slope `→π`. `2/π` stays IMPORTED. -/

/-- **THE AZIMUTHAL GRADIENT FROM WINDING** (kernel; T-3). For a rotationally-symmetric unit-vortex
profile the azimuthal phase gradient is `1/r`, DERIVED from the winding constraint (not posited):
the winding `∮∇θ·dl = 2π` (`π₁(S¹)=ℤ`) is spread uniformly by rotational symmetry over a circle of
circumference `2πr`, so the constant azimuthal gradient `g` obeys `g·(2πr) = 2π`, giving `g = 1/r`.
This supplies the ANGULAR half of the `1/r` far-field profile that `vortex_energy_coefficient`
CARRIES: the `1/r` is the winding per unit circumference. CARRIED: the unit-winding selection and
rotational symmetry (the excitation being a single vortex). -/
theorem vortex_azimuthal_gradient {r g : ℝ} (hr : 0 < r) (hwind : g * (2 * π * r) = 2 * π) :
    g = 1 / r := by
  have h2π : (0 : ℝ) < 2 * π := by positivity
  have hgr : g * r = 1 := by
    have h : 2 * π * (g * r) = 2 * π * 1 := by linear_combination hwind
    exact mul_left_cancel₀ (ne_of_gt h2π) h
  rw [eq_div_iff (ne_of_gt hr)]
  exact hgr

/-- **THE VORTEX PROFILE IS ENERGY-SELECTED** (kernel; T-3) — the `1/r` far-field profile is the
ENERGY-MINIMIZER, not an assumption. Parameterize a rotationally-symmetric unit-winding profile by
its radial gradient `s : ℝ → ℝ` ON TOP OF the fixed azimuthal winding gradient `1/r`
(`vortex_azimuthal_gradient`); since azimuthal ⊥ radial, `|∇θ|² = 1/r² + s(r)²` (NO cross term — the
Pythagorean split). The spin-wave energy over the transverse annulus then splits as
  `(K/2)·∫_{a≤r≤R} (1/r² + s²)·(2πr) dr = πK·log(R/a) + (K/2)·∫ s²·(2πr) dr`,
and the excess `(K/2)·∫ s²·(2πr) dr ≥ 0` is the MANIFESTLY NONNEGATIVE radial-gradient energy
(`s²≥0`, `r>0`, `K≥0`). Hence the energy is `≥ πK·log(R/a)`, with the minimum attained exactly at
`s ≡ 0` — i.e. at `|∇θ| = 1/r`. This UPGRADES the `1/r` profile from the ASSUMED input of
`vortex_energy_coefficient` to the energy-minimizer in the unit-winding class: any radial deviation
only ADDS energy (the graph Laplacian is PSD). Rides `vortex_energy_coefficient` for the base term.

CARRIED (the honest residual, `docs/VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md`): (a) the reduction
of the full 2D minimizer to this rotationally-symmetric family (the cross-term-vanishing Fourier
argument — NUMERIC, cross term `≈ 0`); (b) the EXACT `1/r` vs the discrete-harmonic minimizer with
`O((a/r)²)` lattice corrections (the continuum limit — NUMERIC, gradient → `1/r`, slope → `π`). -/
theorem vortex_energy_minimizing {a R K : ℝ} (ha : 0 < a) (haR : a < R) (hK : 0 ≤ K)
    (s : ℝ → ℝ)
    (hs : IntervalIntegrable (fun r => s r ^ 2 * (2 * π * r)) MeasureTheory.volume a R) :
    (K / 2) * (∫ r in a..R, ((1 / r) ^ 2 + s r ^ 2) * (2 * π * r))
        = π * K * Real.log (R / a)
          + (K / 2) * (∫ r in a..R, s r ^ 2 * (2 * π * r))
      ∧ π * K * Real.log (R / a)
          ≤ (K / 2) * (∫ r in a..R, ((1 / r) ^ 2 + s r ^ 2) * (2 * π * r)) := by
  -- the base (winding) integrand is continuous on `[a,R]` (r ≠ 0), hence integrable
  have hbase : IntervalIntegrable (fun r => (1 / r) ^ 2 * (2 * π * r))
      MeasureTheory.volume a R := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.mul
    · apply ContinuousOn.pow
      apply ContinuousOn.div continuousOn_const continuousOn_id
      intro x hx; rw [Set.uIcc_of_le haR.le] at hx; exact (ha.trans_le hx.1).ne'
    · exact continuousOn_const.mul continuousOn_id
  -- split the energy integral: no cross term (azimuthal ⊥ radial), pure `add_mul`
  have hsplit : (∫ r in a..R, ((1 / r) ^ 2 + s r ^ 2) * (2 * π * r))
      = (∫ r in a..R, (1 / r) ^ 2 * (2 * π * r)) + (∫ r in a..R, s r ^ 2 * (2 * π * r)) := by
    rw [← intervalIntegral.integral_add hbase hs]
    exact intervalIntegral.integral_congr (fun x _ => by ring)
  -- the base term is `πK log(R/a)` by `vortex_energy_coefficient`; the excess is the radial energy
  have henergy : (K / 2) * (∫ r in a..R, ((1 / r) ^ 2 + s r ^ 2) * (2 * π * r))
      = π * K * Real.log (R / a) + (K / 2) * (∫ r in a..R, s r ^ 2 * (2 * π * r)) := by
    rw [hsplit, mul_add, vortex_energy_coefficient ha haR]
  -- the excess radial-gradient energy is nonnegative (`s²≥0`, `r>0`, `K≥0`)
  have hnonneg : 0 ≤ (K / 2) * (∫ r in a..R, s r ^ 2 * (2 * π * r)) := by
    apply mul_nonneg (by linarith : (0:ℝ) ≤ K / 2)
    apply intervalIntegral.integral_nonneg haR.le
    intro x hx
    have hx0 : (0:ℝ) ≤ x := ha.le.trans hx.1
    exact mul_nonneg (sq_nonneg _) (mul_nonneg (by positivity) hx0)
  refine ⟨henergy, ?_⟩
  rw [henergy]; linarith [hnonneg]

/-! ### THE CONTINUUM LIMIT — the log-slope is EXACTLY `πK`; the lattice tail is ADDITIVE
    (kernel; item-3 residual, `docs/CONTINUUM_LIMIT_RIGOR_2026-07-07.md`).

    `vortex_energy_coefficient` / `vortex_energy_minimizing` establish the FORM
    `E = πK·log(R/a)` in the continuum, within the rotationally-symmetric ansatz. The
    CARRIED residual is the CONTINUUM LIMIT: on the lattice the discrete-harmonic profile
    is `1/r + O((a/r)²)` (not exact `1/r`), and the coarse-graining
    `−Σ K cos(Δθ) → (K_cont/2)∫|∇θ|²` dresses the stiffness by higher-`k` dispersion. The
    physical question: do these corrections touch the LOG COEFFICIENT (a MULTIPLICATIVE
    `πK → πK·(1+ε)`) or only the CORE CONSTANT (an ADDITIVE `C(R)`)?

    These two lemmas are the KERNELIZABLE core of the answer — **ADDITIVE, not multiplicative**.
    They isolate the pure real-analysis fact that a BOUNDED / CONVERGENT additive correction
    `C(R)` to a `πK·log`-leading energy CANNOT masquerade as a change in the log coefficient:
    its contribution to any windowed log-slope is `1/log(window)`-suppressed
    (`vortex_log_slope_pinned`), and if the tail is convergent to `C_∞` with a decaying bound,
    the octave slope converges to `πK` at the tail rate (`vortex_octave_slope_tail`). A genuine
    coefficient change `πK → πK'` would instead give slope `→ πK'` with NO suppression.

    The physics INPUT — that the vortex energy HAS this decomposition with a bounded / decaying
    additive tail — is DERIVED + NUMERIC (the winding fixes the LEADING `1/r` coefficient EXACTLY
    via `vortex_azimuthal_gradient`, so every lattice correction is strictly subleading and
    integrable; NUMERIC: `experiments/ep_kuramoto/continuum_limit_tail.py` measures, on the real
    diamond cross-section, the reduced log-slope `→ π` with an octave-excess tail `∼ R^{−q}`,
    `q ≈ 1` — the counting-cutoff boundary layer — while the log COEFFICIENT is UNIVERSAL across
    square/honeycomb/triangular and the additive CONSTANT is lattice-dependent; a synthetic
    multiplicative control FAILS every additive signature). The lemmas supply the LOGICAL step
    "additive ⟹ coefficient exact"; the doc supplies "the corrections ARE additive". Neither
    lemma assumes `2/π` or the value of `π·K` — `K` is a free real. `2/π` stays IMPORTED. -/

/-- **THE LOG-SLOPE IS PINNED BY THE LEADING TERM** (kernel; item-3). If the vortex energy
decomposes as `E(R) = πK·log(R/a) + C(R)` with the correction `C` BOUNDED (`|C x| ≤ B` for all
`x`), then any windowed log-slope `[E R₂ − E R₁]/log(R₂/R₁)` (over `a < R₁ < R₂`) equals `πK` up
to an error `≤ 2B/log(R₂/R₁)`. A BOUNDED additive core correction is therefore `1/log(window)`-
suppressed in every log-slope measurement — it CANNOT renormalize the log coefficient (which stays
EXACTLY `πK`). This is "additive, not multiplicative": a real coefficient change would survive with
no `1/log` suppression. `K` free (no `2/π` assumed). -/
theorem vortex_log_slope_pinned {a K B R₁ R₂ : ℝ}
    (C E : ℝ → ℝ)
    (hE : ∀ x, E x = π * K * Real.log (x / a) + C x)
    (hB : ∀ x, |C x| ≤ B)
    (ha : 0 < a) (h1 : a < R₁) (h12 : R₁ < R₂) :
    |(E R₂ - E R₁) / Real.log (R₂ / R₁) - π * K| ≤ 2 * B / Real.log (R₂ / R₁) := by
  have hR₁ : 0 < R₁ := ha.trans h1
  have hR₂ : 0 < R₂ := hR₁.trans h12
  have hlog : 0 < Real.log (R₂ / R₁) := Real.log_pos ((one_lt_div hR₁).mpr h12)
  -- log(R₂/a) − log(R₁/a) = log(R₂/R₁)
  have hlogdiff : Real.log (R₂ / a) - Real.log (R₁ / a) = Real.log (R₂ / R₁) := by
    rw [Real.log_div hR₂.ne' ha.ne', Real.log_div hR₁.ne' ha.ne',
        Real.log_div hR₂.ne' hR₁.ne']
    ring
  -- E R₂ − E R₁ = πK·log(R₂/R₁) + (C R₂ − C R₁)
  have hnum : E R₂ - E R₁ = π * K * Real.log (R₂ / R₁) + (C R₂ - C R₁) := by
    rw [hE R₂, hE R₁, ← hlogdiff]; ring
  -- the slope minus πK collapses to (C R₂ − C R₁)/log(R₂/R₁)
  have hslope : (E R₂ - E R₁) / Real.log (R₂ / R₁) - π * K
      = (C R₂ - C R₁) / Real.log (R₂ / R₁) := by
    rw [hnum]; field_simp; ring
  -- |C R₂ − C R₁| ≤ 2B by the triangle inequality
  have hCB : |C R₂ - C R₁| ≤ 2 * B := by
    have e1 := abs_le.mp (hB R₂)
    have e2 := abs_le.mp (hB R₁)
    rw [abs_le]
    constructor <;> linarith [e1.1, e1.2, e2.1, e2.2]
  rw [hslope, abs_div, abs_of_pos hlog]
  exact div_le_div_of_nonneg_right hCB hlog.le

/-- **THE OCTAVE SLOPE CONVERGES TO `πK` AT THE TAIL RATE** (kernel; item-3). If
`E(R) = πK·log(R/a) + C(R)` and the correction `C` is CONVERGENT to `C_∞` with tail bounds
`|C R − C_∞| ≤ t₁` and `|C (2R) − C_∞| ≤ t₂` at the two octave scales, then the octave log-slope
`[E(2R) − E R]/log 2` equals `πK` up to `(t₁ + t₂)/log 2`. So a DECAYING additive tail
(`t₁, t₂ → 0`, e.g. the NUMERIC `t ∼ (a/R)^q`, `q ≈ 1`) drives the octave slope `→ πK` at the tail
rate — the continuum limit converges to the EXACT `πK`, with the lattice correction living entirely
in the vanishing additive tail. `K` free (no `2/π` assumed). -/
theorem vortex_octave_slope_tail {a K Cinf R t₁ t₂ : ℝ}
    (C E : ℝ → ℝ)
    (hE : ∀ x, E x = π * K * Real.log (x / a) + C x)
    (ha : 0 < a) (hR : a < R)
    (h1 : |C R - Cinf| ≤ t₁) (h2 : |C (2 * R) - Cinf| ≤ t₂) :
    |(E (2 * R) - E R) / Real.log 2 - π * K| ≤ (t₁ + t₂) / Real.log 2 := by
  have hR0 : 0 < R := ha.trans hR
  have h2R : 0 < 2 * R := by positivity
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  -- log(2R/a) − log(R/a) = log 2
  have hlogdiff : Real.log (2 * R / a) - Real.log (R / a) = Real.log 2 := by
    rw [Real.log_div h2R.ne' ha.ne', Real.log_div hR0.ne' ha.ne',
        Real.log_mul (two_ne_zero) hR0.ne']
    ring
  have hnum : E (2 * R) - E R = π * K * Real.log 2 + (C (2 * R) - C R) := by
    rw [hE (2 * R), hE R, ← hlogdiff]; ring
  have hslope : (E (2 * R) - E R) / Real.log 2 - π * K
      = (C (2 * R) - C R) / Real.log 2 := by
    rw [hnum]; field_simp; ring
  -- |C(2R) − C R| ≤ |C(2R) − C_∞| + |C R − C_∞| ≤ t₂ + t₁
  have hCB : |C (2 * R) - C R| ≤ t₁ + t₂ := by
    have e1 := abs_le.mp h1
    have e2 := abs_le.mp h2
    rw [abs_le]
    constructor <;> linarith [e1.1, e1.2, e2.1, e2.2]
  rw [hslope, abs_div, abs_of_pos hlog2]
  exact div_le_div_of_nonneg_right hCB hlog2.le

/-! ### Node records (vortex marginality + composed Edge Law + QLRO amplitude; Rung 0) -/

/-- THE MARGINALITY LEMMA node — role: universal-jump condition; [H-STIFF] not proven here. -/
def node_vortex_marginality : NodeMeta :=
  { decl := ``vortex_marginality, rung := 0, kind := .proven, root := .unrooted,
    title := "vortex-pair free energy F(R)=(πK−2)log(R/a): K>2/π confined (F>0), K<2/π proliferating (F<0), K=2/π MARGINAL (F=0 ∀R), and 2/π is the UNIQUE marginal coupling (F=0 ↔ K=2/π) — role: universal-jump / MARGINALITY condition (α paper part (ii), paper.tex:753-759); [H-STIFF] the identification of this K with the substrate frozen CLR coupling is NOT proven here (HYPOTHESIS, ALPHA_2PI_ROLE_AUDIT_2026-07-05); 2/π stays IMPORTED",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:753-759 (part ii); foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md §1-2; EDGE_LAW_PINNING_2026-07-04.md §9" }

/-- The binding/confined-regime StrictMono node — the "F → +∞" content. -/
def node_vortex_free_energy_binding : NodeMeta :=
  { decl := ``vortex_free_energy_binding, rung := 0, kind := .proven, root := .unrooted,
    title := "vortex binding (confined regime K>2/π): F(R)=(πK−2)log(R/a) StrictMono ↑ in R on (a,∞) — attractive pair binding force, a single free vortex costs unbounded free energy (α paper part (ii), confined branch)",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:753-759 (confined branch); foundation/docs/EDGE_LAW_PINNING_2026-07-04.md §9" }

/-- THE COMPOSED EDGE LAW node — nonvanishing-gradient KKT point ⇒ boundary-pinned, μ > 0. -/
def node_edge_law_pinned : NodeMeta :=
  { decl := ``edge_law_pinned, rung := 0, kind := .proven, root := .mathematics,
    title := "Edge Law statics (composed, kernel): a KKT point of f on {g≤0} with NONVANISHING objective gradient (deriv f Kstar ≠ 0 — discharged by the repel cert +0.1192·η) is BOUNDARY-PINNED — g(Kstar)=0 AND multiplier μ>0 STRICTLY (interior branch impossible); the constrained-ascent pin in one statement; rides kkt_stationarity_1d",
    paper := "foundation/docs/EDGE_LAW_PINNING_2026-07-04.md §2,4,7; certs/clr_repulsion/repel_cert.py:44-62 (deriv f = −0.1192·η ≠ 0, CERT); rides KKT.lean kkt_stationarity_1d" }

/-- The QLRO spin-wave amplitude node — the Gaussian identity A = exp(−Var/2) (wrapper). -/
def node_qlro_amplitude : NodeMeta :=
  { decl := ``qlro_amplitude, rung := 0, kind := .proven, root := .mathematics,
    title := "QLRO spin-wave amplitude A = ⟨e^{iθ}⟩ = exp(−Var/2) for a centered Gaussian phase (charFun of gaussianReal 0 v at t=1; kernel wrapper over mathlib charFun_gaussianReal) — the Gaussian identity ONLY; the lattice Green-function log-divergence Var∼(T/2πK)log(L/a) yielding the QLRO power law stays DERIVED-paper, NOT kernel",
    paper := "mathlib ProbabilityTheory.charFun_gaussianReal; QLRO/Debye–Waller amplitude; lattice log-divergence step is DERIVED-paper (not formalized here)" }

/-- THE VORTEX ENERGY COEFFICIENT node — the `π` in the `F`-form is the angular integral (kernel; D2). -/
def node_vortex_energy_coefficient : NodeMeta :=
  { decl := ``vortex_energy_coefficient, rung := 0, kind := .proven, root := .mathematics,
    title := "vortex energy coefficient (D2): (K/2)·∫_{a≤r≤R}(1/r)²(2πr)dr = πK·log(R/a) — the coefficient π of the F-form is the ANGULAR integral (2π area element × K/2 prefactor × radial ∫r⁻¹=log(R/a), mathlib integral_inv_of_pos); CARRIED continuum inputs = the 1/r far-field profile + the 2πr dr measure (standard 2D-XY, paper.tex:751-759); DERIVED in-kernel = the integral + the π-coefficient assembly (upgrades the F-form from assumed-shape); 2/π stays IMPORTED",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:751-759 (part ii, vortex-line transverse cross-section, NelsonKosterlitz1977); mathlib integral_inv_of_pos / intervalIntegral.integral_const_mul; D1 quantifies the lattice corrections to the carried profile+measure" }

/-- THE VORTEX ENTROPY COEFFICIENT node — the `2` in the `F`-form is the cross-section dimension (kernel; D2). -/
def node_vortex_entropy_coefficient : NodeMeta :=
  { decl := ``vortex_entropy_coefficient, rung := 0, kind := .proven, root := .mathematics,
    title := "vortex entropy coefficient (D2): log((R/a)²) = 2·log(R/a) — the coefficient 2 of the F-form is the SPATIAL DIMENSION d_perp=2 of the vortex-line cross-section, entering as the placement-count exponent (mathlib Real.log_pow); CARRIED = the count ∼(R/a)² (the d_perp=2 transverse area); DERIVED in-kernel = the exponent-as-coefficient identity log(x²)=2log x",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:751-757 (transverse cross-section, d_perp=2); mathlib Real.log_pow; the (R/a)² count is CARRIED continuum/counting physics" }

/-- THE 2/π BALANCE node — the `F`-form assembled from the two derived coefficients, marginal at 2/π (kernel; D2). -/
def node_two_over_pi_balance : NodeMeta :=
  { decl := ``two_over_pi_balance, rung := 0, kind := .proven, root := .unrooted,
    title := "2/π balance (D2): F(R) = E − S = (K/2)∫|∇θ|²(2πr)dr − log((R/a)²) = (πK−2)log(R/a), assembled from the DERIVED energy coefficient (π = angular integral) and entropy coefficient (2 = cross-section dimension) — upgrades the F-form from assumed-shape to assembled-shape — and F=0 ∀R ⟺ K=2/π (reuses vortex_marginality uniqueness); exhibits 2/π = (cross-section dimension)/(angular integral); 2/π stays IMPORTED (Kosterlitz), the 1/r profile + (R/a)² count are CARRIED; rides vortex_energy_coefficient · vortex_entropy_coefficient · vortex_marginality",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:751-773 (part ii + [H-STIFF] note); foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md; STATE.md keystone-2 (attack 2/π irreducibility — the coefficients derived, the value still imported)" }

/-- THE AZIMUTHAL GRADIENT node — the `1/r` angular profile is the winding per circumference (T-3). -/
def node_vortex_azimuthal_gradient : NodeMeta :=
  { decl := ``vortex_azimuthal_gradient, rung := 0, kind := .proven, root := .mathematics,
    title := "vortex azimuthal gradient (T-3): winding ∮∇θ·dl=2π spread by rotational symmetry over a circle of circumference 2πr forces g·(2πr)=2π ⇒ g=1/r — the ANGULAR half of the 1/r far-field profile that vortex_energy_coefficient CARRIES is DERIVED (the 1/r is the winding per unit circumference, π₁(S¹)=ℤ), not posited; CARRIED = the unit-winding selection + rotational symmetry",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:451 (winding π₁(S¹)=ℤ); foundation/docs/VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md §azimuthal; Foundation/Rung2_Matter_3D/CodimTwo.lean (codim-2 winding)" }

/-- THE VORTEX ENERGY MINIMIZER node — the `1/r` profile is energy-SELECTED, not assumed (T-3). -/
def node_vortex_energy_minimizing : NodeMeta :=
  { decl := ``vortex_energy_minimizing, rung := 0, kind := .proven, root := .mathematics,
    title := "vortex profile energy-selected (T-3): among rotationally-symmetric unit-winding profiles (azimuthal 1/r + radial gradient s), E[s]=(K/2)∫(1/r²+s²)(2πr)dr = πK·log(R/a) + (K/2)∫s²(2πr)dr ≥ πK·log(R/a), the excess a MANIFESTLY NONNEGATIVE radial-gradient energy (azimuthal⊥radial ⇒ NO cross term, the Pythagorean split), minimum at s≡0 i.e. |∇θ|=1/r — UPGRADES the 1/r profile from the ASSUMED input of vortex_energy_coefficient to the energy-MINIMIZER (PSD graph Laplacian: any radial deviation only ADDS energy); rides vortex_energy_coefficient; CARRIED residual = the 2D→rotationally-symmetric reduction (cross term ≈0 NUMERIC) + the exact-1/r-vs-discrete-harmonic continuum limit (O((a/r)²) NUMERIC); 2/π stays IMPORTED",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:751-759; foundation/docs/VORTEX_ENERGY_FROM_PRIMITIVES_2026-07-07.md; NUMERIC foundation/experiments/ep_kuramoto/vortex_profile_from_energy.py (minimises H=−K∑cos(Δθ): minimiser discrete-harmonic (Lθ)→8e-7, |∇θ|→1/r to 0.1%, slope→π)" }

/-- THE LOG-SLOPE PINNED node — a bounded additive tail is 1/log(window)-suppressed (item-3). -/
def node_vortex_log_slope_pinned : NodeMeta :=
  { decl := ``vortex_log_slope_pinned, rung := 0, kind := .proven, root := .mathematics,
    title := "continuum-limit log-slope pinned (item-3): if E(R)=πK·log(R/a)+C(R) with |C|≤B BOUNDED, then any windowed log-slope [E R₂−E R₁]/log(R₂/R₁) equals πK up to ≤2B/log(R₂/R₁) — a BOUNDED additive core correction is 1/log(window)-SUPPRESSED and CANNOT renormalize the log coefficient (which stays EXACTLY πK): ADDITIVE, not multiplicative (a real coeff change πK→πK' would survive with no 1/log suppression); K free, no 2/π assumed; the physics input (E has this decomposition, C bounded) is DERIVED+NUMERIC (winding fixes leading 1/r exactly ⇒ corrections subleading; continuum_limit_tail.py)",
    paper := "foundation/docs/CONTINUUM_LIMIT_RIGOR_2026-07-07.md §Lean; NUMERIC foundation/experiments/ep_kuramoto/continuum_limit_tail.py (reduced log-slope→π universal across square/honeycomb/triangular, additive constant lattice-dependent, synthetic-multiplicative control fails); rides vortex_energy_coefficient (the leading form)" }

/-- THE OCTAVE-SLOPE TAIL node — a convergent tail drives the octave slope to πK at the tail rate (item-3). -/
def node_vortex_octave_slope_tail : NodeMeta :=
  { decl := ``vortex_octave_slope_tail, rung := 0, kind := .proven, root := .mathematics,
    title := "continuum-limit octave slope → πK (item-3): if E(R)=πK·log(R/a)+C(R) with C CONVERGENT to C_∞ (|C R−C_∞|≤t₁, |C 2R−C_∞|≤t₂), then the octave slope [E 2R−E R]/log2 equals πK up to (t₁+t₂)/log2 — a DECAYING additive tail (t→0, NUMERIC t∼(a/R)^q, q≈1 counting-cutoff boundary layer) drives the octave slope to the EXACT πK at the tail rate, the lattice correction living entirely in the vanishing additive tail; K free, no 2/π assumed",
    paper := "foundation/docs/CONTINUUM_LIMIT_RIGOR_2026-07-07.md §Lean; NUMERIC foundation/experiments/ep_kuramoto/continuum_limit_tail.py (octave-excess eps(R)=s(R)−π ∼ R^−q, q≈1>0 additive, bounded away from the multiplicative q=0)" }

end Foundation.Rung0
