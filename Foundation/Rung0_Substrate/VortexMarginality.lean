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

/-! ### Node records (vortex marginality + composed Edge Law + QLRO amplitude; Rung 0) -/

/-- THE MARGINALITY LEMMA node — role: universal-jump condition; [H-STIFF] not proven here. -/
def node_vortex_marginality : NodeMeta :=
  { decl := ``vortex_marginality, rung := 0, kind := .proven,
    title := "vortex-pair free energy F(R)=(πK−2)log(R/a): K>2/π confined (F>0), K<2/π proliferating (F<0), K=2/π MARGINAL (F=0 ∀R), and 2/π is the UNIQUE marginal coupling (F=0 ↔ K=2/π) — role: universal-jump / MARGINALITY condition (α paper part (ii), paper.tex:753-759); [H-STIFF] the identification of this K with the substrate frozen CLR coupling is NOT proven here (HYPOTHESIS, ALPHA_2PI_ROLE_AUDIT_2026-07-05); 2/π stays IMPORTED",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:753-759 (part ii); foundation/docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md §1-2; EDGE_LAW_PINNING_2026-07-04.md §9" }

/-- The binding/confined-regime StrictMono node — the "F → +∞" content. -/
def node_vortex_free_energy_binding : NodeMeta :=
  { decl := ``vortex_free_energy_binding, rung := 0, kind := .proven,
    title := "vortex binding (confined regime K>2/π): F(R)=(πK−2)log(R/a) StrictMono ↑ in R on (a,∞) — attractive pair binding force, a single free vortex costs unbounded free energy (α paper part (ii), confined branch)",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:753-759 (confined branch); foundation/docs/EDGE_LAW_PINNING_2026-07-04.md §9" }

/-- THE COMPOSED EDGE LAW node — nonvanishing-gradient KKT point ⇒ boundary-pinned, μ > 0. -/
def node_edge_law_pinned : NodeMeta :=
  { decl := ``edge_law_pinned, rung := 0, kind := .proven,
    title := "Edge Law statics (composed, kernel): a KKT point of f on {g≤0} with NONVANISHING objective gradient (deriv f Kstar ≠ 0 — discharged by the repel cert +0.1192·η) is BOUNDARY-PINNED — g(Kstar)=0 AND multiplier μ>0 STRICTLY (interior branch impossible); the constrained-ascent pin in one statement; rides kkt_stationarity_1d",
    paper := "foundation/docs/EDGE_LAW_PINNING_2026-07-04.md §2,4,7; certs/clr_repulsion/repel_cert.py:44-62 (deriv f = −0.1192·η ≠ 0, CERT); rides KKT.lean kkt_stationarity_1d" }

/-- The QLRO spin-wave amplitude node — the Gaussian identity A = exp(−Var/2) (wrapper). -/
def node_qlro_amplitude : NodeMeta :=
  { decl := ``qlro_amplitude, rung := 0, kind := .proven,
    title := "QLRO spin-wave amplitude A = ⟨e^{iθ}⟩ = exp(−Var/2) for a centered Gaussian phase (charFun of gaussianReal 0 v at t=1; kernel wrapper over mathlib charFun_gaussianReal) — the Gaussian identity ONLY; the lattice Green-function log-divergence Var∼(T/2πK)log(L/a) yielding the QLRO power law stays DERIVED-paper, NOT kernel",
    paper := "mathlib ProbabilityTheory.charFun_gaussianReal; QLRO/Debye–Waller amplitude; lattice log-divergence step is DERIVED-paper (not formalized here)" }

end Foundation.Rung0
