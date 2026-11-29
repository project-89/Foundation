/-
Rung 0 (substrate) — CAUSAL SUBGOAL PLANNING OBSTRUCTION, TWO-STAGE SUBGOAL LANDSCAPE,
AND MULTI-TIMESCALE BELL-TRANSPORT TIME CELLS VS. MEMORYLESS FORAGING
(composing `SpatialConductanceNavigation`, `BidirectionalPlanningLandscape`, `BellTransport`,
and `NonAbelianWorldViability` for the `d421` complete-organism causal-door and multi-patch
timed-foraging architecture).

WHAT THIS MODULE PROVES (kernel-checked; zero `sorry`, zero custom axioms; Mathlib +
`SpatialConductanceNavigation` + `BidirectionalPlanningLandscape` + `BellTransport` +
`NonAbelianWorldViability`):
1. `locked_door_single_stage_obstruction` (`.rooted` via `SpatialConductanceNavigation` +
   `BidirectionalPlanningLandscape`):
   On a single shared site set `Fin n` with symmetric substrate conductance `g : Coupling (Fin n)`,
   when a locked door cuts conductance across start region `A : Finset (Fin n)` (`∀ u ∈ A, ∀ v ∉ A, g u v = 0`),
   THAT SINGLE DOOR CUT causes BOTH:
   (a) single-stage screened-Poisson flux from `Aᶜ` into `A` vanishes identically (`ψ*|_A ≡ 0`,
       zero cross-cut `bondFlux`), and
   (b) every orthogonal generator `M_locked k` whose off-diagonal support respects positive bonds
       (`M_locked k v u ≠ 0 → 0 < g v u ∨ v = u`) preserves `regionSupport A := {x | ∀ v ∉ A, x v = 0}`,
       so for any unit start `s ∈ regionSupport A` and unit goal `y ∉ regionSupport A`, EVERY
       clamped unit simplex-weighted trajectory incurs a strictly positive planning energy gap over
       the unlocked global lower bound `-((d : ℝ) + lamGoal)`.
2. `two_stage_causal_subgoal_energy_lower_bound_iff` (`.mathematics`, extending
   `BidirectionalPlanningLandscape.planEnergy`):
   For the coupled 2-stage planning energy `E_2stage = planEnergy(stage1; key, λ_k) +
   planEnergy(stage2; goal, λ_y)` with continuity clamp `x₂ 0 = x₁ (Fin.last d₁)`:
   universal lower bound `-((d₁ + d₂) + λ_k + λ_y)`, attained iff stage 1 sharply latches
   to `key` AND stage 2 starts at `key` and sharply latches to `y`; plus non-vacuous clamped
   attainment (when both legs are reachable) strictly dominating any trajectory that misses
   the key or goal.
3. `timecell_strict_unimodal_max` (`.mathematics`, upgrading `BellTransport.timecell_peak`):
   For `A > 0` and `0 < rs < rf`, `BellTransport.timecell A rs rf τ` is strictly increasing on
   `(-∞, τ*]` and strictly decreasing on `[τ*, ∞)`, certifying `τ* = log(rf/rs)/(rf - rs) > 0`
   as its unique global strict maximizer.
4. `logspaced_timecell_bank_period_coverage` (`.mathematics`, extending
   `BellTransport.timecell_peak_logspaced`):
   For a `B`-band log-spaced time-cell bank (`r_b = r₀ ρ^{-b}`, `ρ > 1`), every refill period
   `T ∈ [τ*_0, τ*_{B-1}]` admits a covering band `b : Fin B` with `T ≤ τ*_b ≤ ρ T`, whose matched
   periodic harvest rate (under the visit-reset patch model) is at least `(1 - c) / (ρ T)`.
5. `memoryless_poisson_forager_universal_upper_bound` (`.mathematics`):
   Under the visit-reset deterministic-refill patch model (period `T > 0`, visit cost `c ∈ [0, 1)`,
   where every visit resets the refill timer to `0`), the closed-form Poisson expected harvest rate
   `R_Pois(λ) = λ (exp(-λ T) - c)` obeys `T * R_Pois(λ) ≤ exp(-1)` at `c = 0` and
   `T * R_Pois(λ) < (1 - √c)²` strictly for all `c ∈ [0, 1)`.
6. `timecell_forager_strictly_beats_every_memoryless_forager` (`.mathematics`):
   Under the visit-reset deterministic-refill patch model:
   (a) a matched periodic forager (`τ = T`) strictly beats EVERY Poisson rate `λ > 0` for ALL `c ∈ [0, 1)`;
   (b) a log-spaced bank covering `T ∈ [τ*_0, τ*_{B-1}]` contains a band whose periodic rate strictly
       beats EVERY Poisson rate whenever `c ∈ (0, 1)` and `ρ < (1 + √c) / (1 - √c)` (and at `c = 0`,
       whenever `ρ < exp 1`);
   (c) Uniform `ρ = 2` dominance: a factor-2 log-spaced bank contains a band strictly beating EVERY
       Poisson rate uniformly for EVERY `c ∈ [0, 1)`.
7. `single_timescale_forager_bimodal_failure_witness` (`.mathematics`):
   On any 2-patch bimodal visit-reset environment (`0 < T₁ < T₂`, `0 < c < 1`), EVERY single-interval
   periodic forager applying one fixed interval `τ > 0` to both patches suffers strict suboptimality
   — either premature negative yield `-c / τ < 0` on `T₂` or under-harvesting `T₁` by `≤ T₁ / T₂ < 1`
   — whereas an explicit 2-band `BellTransport.timecell` bank peaks sharply at `T₁` and `T₂` and
   yields matched periodic rates on both patches simultaneously.

SCOPE (honest; do not round up):
- Theorem 1 is genuinely `.rooted` through ONE shared `g : Coupling (Fin n)` door cut that drives
  both the spatial screened-Poisson decoupling and the bond-respecting generator invariance of
  `regionSupport A`. Theorems 2–7 extend `.mathematics` trunk modules (`BidirectionalPlanningLandscape`,
  `BellTransport`) and are honestly flagged `.mathematics`.
- **Foraging patch model (visit-reset, closed-form rate definitions):** `periodicHarvestRate` and
  `poissonHarvestRate` encode the **visit-reset** deterministic-refill patch model, in which EVERY
  visit (productive or premature/empty) resets the patch's refill clock to `0`, so an arrival after
  inter-visit gap `Δ` yields `1` iff `Δ ≥ T` and costs `c`. No stochastic Poisson point-process or
  renewal-reward derivation is formalized here; we analyze the closed-form long-run rate functions
  directly. Under the alternative **harvest-reset** model (where empty visits do not reset the
  refill clock, yielding `λ (1 / (1 + λ T) - c)` with supremum `(1 - √c)²`), the uniform `ρ = 2`
  guarantee holds only for `c > 1/9` and no `ρ > 1` beats `λ → ∞` at `c = 0`.
- Theorem 4 establishes existence of a covering band `b : Fin B` in the log-spaced bank; online
  `T`-blind band selection, connecting `BellTransport.timecell` peaks to motor revisit scheduling,
  single-clock-with-counter policies, stochastic travel times, and finite-horizon transients are
  outside scope.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.BidirectionalPlanningLandscape
import Foundation.Rung0_Substrate.BellTransport
import Foundation.Rung0_Substrate.NonAbelianWorldViability
import Foundation.Rung0_Substrate.SpatialConductanceNavigation

namespace Foundation.Rung0.CausalSubgoalAndTimeCells

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.BidirectionalPlanningLandscape
open Foundation.Rung0.BellTransport
open Foundation.Rung0.SpatialConductanceNavigation
open scoped Matrix BigOperators

/-! ## Theorem 1: Locked-Door Single-Stage Obstruction (Unified Conductance-Cut Causality) -/

/-- State vectors supported inside a region `A : Finset (Fin n)`: zero amplitude outside `A`. -/
def regionSupport {n : ℕ} (A : Finset (Fin n)) : Set (Fin n → ℝ) :=
  {x | ∀ v : Fin n, v ∉ A → x v = 0}

/-- A matrix `M` whose off-diagonal entries are supported only on positive-conductance bonds of `g`
leaves `regionSupport A` invariant whenever `g` has zero conductance across the cut `A / Aᶜ`. -/
theorem bond_respecting_preserves_regionSupport {n : ℕ}
    (g : Coupling (Fin n)) (hg : ∀ u v, g u v = g v u) (A : Finset (Fin n))
    (hcut : ∀ u ∈ A, ∀ v, v ∉ A → g u v = 0)
    (M : Matrix (Fin n) (Fin n) ℝ)
    (hsupp : ∀ v u : Fin n, M v u ≠ 0 → 0 < (g v u : ℝ) ∨ v = u) :
    ∀ x ∈ regionSupport A, M *ᵥ x ∈ regionSupport A := by
  intro x hx v hv
  simp only [Matrix.mulVec, dotProduct]
  refine Finset.sum_eq_zero fun u _ => ?_
  by_cases hu : u ∈ A
  · have hguv : g u v = 0 := hcut u hu v hv
    have hgvu : (g v u : ℝ) = 0 := by rw [hg v u, hguv]; simp
    have hne : v ≠ u := fun h => hv (h ▸ hu)
    have hM0 : M v u = 0 := by
      by_contra hMne
      rcases hsupp v u hMne with hpos | heq
      · linarith
      · exact hne heq
    rw [hM0, zero_mul]
  · rw [hx u hu, mul_zero]

/-- Any discrete rollout starting in an `M`-invariant set `S_A` stays in `S_A` at every step. -/
theorem discreteRollout_mem_of_invariant {d n m : ℕ}
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ) (S_A : Set (Fin n → ℝ))
    (hinv : ∀ k : Fin m, ∀ v ∈ S_A, M k *ᵥ v ∈ S_A)
    (a : Fin d → Fin m) {s : Fin n → ℝ} (hs : s ∈ S_A) :
    ∀ t : Fin (d + 1), discreteRollout M a s t ∈ S_A := by
  intro t
  refine Fin.induction ?_ (fun i ih => ?_) t
  · simpa [discreteRollout] using hs
  · simpa [discreteRollout] using hinv (a i) _ ih

/-- **THEOREM 1 (LOCKED-DOOR SINGLE-STAGE OBSTRUCTION — UNIFIED CONDUCTANCE CUT).**
On ONE shared site set `Fin n` with symmetric substrate conductance `g : Coupling (Fin n)` and
door-separated start region `A : Finset (Fin n)` (`∀ u ∈ A, ∀ v ∉ A, g u v = 0`), THAT SINGLE
DOOR CUT simultaneously causes BOTH obstructions:
1. **Spatial conductance obstruction (`SpatialConductanceNavigation`):** with `∀ u ∈ A, S u = 0`,
   the equilibrium standing wave vanishes identically on `A` (`∀ u ∈ A, ψ u = 0`) and cross-door
   `bondFlux` is identically `0`;
2. **Derived generator invariance & projective planning obstruction (`BidirectionalPlanningLandscape`):**
   every orthogonal generator `M_locked k` whose off-diagonal support respects positive bonds of `g`
   (`M_locked k v u ≠ 0 → 0 < g v u ∨ v = u`) is PROVED to preserve `regionSupport A`; hence for
   any unit start `s ∈ regionSupport A`, unit goal `y ∉ regionSupport A`, and `lamGoal > 0`:
   - `y` is unreachable from `s` in `d` locked discrete hops;
   - EVERY clamped unit simplex-weighted trajectory `(x, α)` (`x 0 = s`) suffers a strictly
     positive energy gap above the unlocked global lower bound `-((d : ℝ) + lamGoal)`;
   - Any unit trajectory ending inside `regionSupport A` pays at least
     `(lamGoal / 2) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) > 0` above the lower bound. -/
theorem locked_door_single_stage_obstruction {d n m : ℕ}
    (g : Coupling (Fin n)) (hg : ∀ u v, g u v = g v u) {D : ℝ} (hD : 0 ≤ D)
    (κ S ψ : Fin n → ℝ) (hκ : ∀ u, 0 < κ u) (A : Finset (Fin n))
    (hcut : ∀ u ∈ A, ∀ v, v ∉ A → g u v = 0)
    (hsol : screenedLaplacian g D κ ψ = S) (hSA : ∀ u ∈ A, S u = 0)
    (M_locked : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (hM : ∀ k : Fin m, IsOrthogonal (M_locked k))
    (hsupp : ∀ k : Fin m, ∀ v u : Fin n, M_locked k v u ≠ 0 → 0 < (g v u : ℝ) ∨ v = u)
    (s y : Fin n → ℝ) (hs_unit : IsUnitVec s) (hy_unit : IsUnitVec y)
    (hs_mem : s ∈ regionSupport A) (hy_nmem : y ∉ regionSupport A)
    {lamGoal : ℝ} (hlam : 0 < lamGoal) :
    (∀ u ∈ A, ψ u = 0) ∧
    (∀ u ∈ A, ∀ v, v ∉ A → bondFlux g ψ u v = 0) ∧
    (∀ k : Fin m, ∀ x ∈ regionSupport A, M_locked k *ᵥ x ∈ regionSupport A) ∧
    (¬ ∃ a : Fin d → Fin m, discreteRollout M_locked a s (Fin.last d) = y) ∧
    (∀ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
      x 0 = s → (∀ t : Fin (d + 1), IsUnitVec (x t)) → (∀ t : Fin d, IsSimplex (α t)) →
      -((d : ℝ) + lamGoal) < planEnergy x α M_locked y lamGoal) ∧
    (∀ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
      (∀ t : Fin (d + 1), IsUnitVec (x t)) → (∀ t : Fin d, IsSimplex (α t)) →
      x (Fin.last d) ∈ regionSupport A →
      0 < (lamGoal / 2 : ℝ) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) ∧
      (lamGoal / 2 : ℝ) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y)
        ≤ planEnergy x α M_locked y lamGoal - (-((d : ℝ) + lamGoal))) := by
  have hdec := zero_flux_and_component_decoupling_across_cut g hg hD κ S ψ hκ A hcut
  have hψA : ∀ u ∈ A, ψ u = 0 := hdec.2.2.1 hsol hSA
  have hflux0 : ∀ u ∈ A, ∀ v, v ∉ A → bondFlux g ψ u v = 0 := fun u hu v hv =>
    (hdec.2.2.2 ψ u hu v hv).1
  have hinv : ∀ k : Fin m, ∀ x ∈ regionSupport A, M_locked k *ᵥ x ∈ regionSupport A :=
    fun k => bond_respecting_preserves_regionSupport g hg A hcut (M_locked k) (hsupp k)
  have hunreach : ¬ ∃ a : Fin d → Fin m, discreteRollout M_locked a s (Fin.last d) = y := by
    rintro ⟨a, ha⟩
    have hmem := discreteRollout_mem_of_invariant M_locked (regionSupport A) hinv a hs_mem (Fin.last d)
    rw [ha] at hmem
    exact hy_nmem hmem
  have hstrict_gap : ∀ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
      x 0 = s → (∀ t : Fin (d + 1), IsUnitVec (x t)) → (∀ t : Fin d, IsSimplex (α t)) →
      -((d : ℝ) + lamGoal) < planEnergy x α M_locked y lamGoal := by
    intro x α hx0 hx hα
    have hle := bidirectional_plan_energy_lower_bound x α M_locked y (le_of_lt hlam) hx hy_unit hα hM
    rcases hle.lt_or_eq with hlt | heq
    · exact hlt
    · exfalso
      apply hunreach
      exact (clamped_start_global_min_iff_reachable M_locked hM s y hs_unit hy_unit hlam).mp
        ⟨x, α, hx0, hx, hα, heq.symm⟩
  refine ⟨hψA, hflux0, hinv, hunreach, hstrict_gap, fun x α hx hα hx_mem => ?_⟩
  have hne : x (Fin.last d) ≠ y := fun heq => hy_nmem (heq ▸ hx_mem)
  have hdot_pos : 0 < dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) := by
    rcases (dotProduct_self_nonneg (x (Fin.last d) - y)).lt_or_eq with hlt | heq
    · exact hlt
    · exfalso
      exact hne (sub_eq_zero.mp ((dotProduct_self_eq_zero_iff _).mp heq.symm))
  have hmargin_pos : 0 < (lamGoal / 2 : ℝ) * dotProduct (x (Fin.last d) - y) (x (Fin.last d) - y) :=
    mul_pos (by linarith) hdot_pos
  have hgap := planEnergy_gap_eq_sum_sq x α M_locked y lamGoal hx hy_unit hα hM
  have hhop_nn : 0 ≤ ∑ t : Fin d, ∑ k : Fin m,
      α t k * dotProduct (x t.succ - M_locked k *ᵥ x t.castSucc)
        (x t.succ - M_locked k *ᵥ x t.castSucc) :=
    Finset.sum_nonneg fun t _ => Finset.sum_nonneg fun k _ =>
      mul_nonneg ((hα t).1 k) (dotProduct_self_nonneg _)
  exact ⟨hmargin_pos, by linarith⟩

/-! ## Theorem 2: Two-Stage Causal Subgoal Planning Energy Landscape -/

/-- Coupled 2-stage causal subgoal planning energy:
stage 1 plans from start to key subgoal `key` under locked generators `M₁`, and stage 2 plans
from `key` to final goal `y` under unlocked generators `M₂` (coupled by `x₂ 0 = x₁ (Fin.last d₁)`). -/
def twoStagePlanEnergy {d₁ d₂ n m₁ m₂ : ℕ}
    (x₁ : Fin (d₁ + 1) → (Fin n → ℝ)) (α₁ : Fin d₁ → (Fin m₁ → ℝ))
    (M₁ : Fin m₁ → Matrix (Fin n) (Fin n) ℝ) (key : Fin n → ℝ) (lamKey : ℝ)
    (x₂ : Fin (d₂ + 1) → (Fin n → ℝ)) (α₂ : Fin d₂ → (Fin m₂ → ℝ))
    (M₂ : Fin m₂ → Matrix (Fin n) (Fin n) ℝ) (y : Fin n → ℝ) (lamGoal : ℝ) : ℝ :=
  planEnergy x₁ α₁ M₁ key lamKey + planEnergy x₂ α₂ M₂ y lamGoal

/-- **THEOREM 2 (TWO-STAGE CAUSAL SUBGOAL ENERGY LOWER BOUND, SHARP ATTAINMENT & DOMINANCE).**
For unit trajectories `x₁, x₂` with continuity clamp `x₂ 0 = x₁ (Fin.last d₁)`, unit key `key`,
unit goal `y`, simplex weights `α₁, α₂`, orthogonal generators `M₁, M₂`, and `lamKey > 0`,
`lamGoal > 0`:
1. Universal lower bound: `−((d₁ + d₂) + lamKey + lamGoal) ≤ twoStagePlanEnergy`;
2. Exact global-minimum characterization (`iff`): the lower bound is attained iff stage 1 sharply
   latches onto `key` (`x₁ (Fin.last d₁) = key`, hence `x₂ 0 = key`) AND stage 2 sharply latches
   onto `y` (`x₂ (Fin.last d₂) = y`);
3. Clamped attainment & strict dominance: whenever `key` is `d₁`-reachable from unit start `s`
   under `M₁` and `y` is `d₂`-reachable from `key` under `M₂`, a continuous clamped 2-stage
   minimizer exists and strictly beats any myopic trajectory failing to hit `key` or `y`. -/
theorem two_stage_causal_subgoal_energy_lower_bound_iff {d₁ d₂ n m₁ m₂ : ℕ}
    (M₁ : Fin m₁ → Matrix (Fin n) (Fin n) ℝ) (hM₁ : ∀ k : Fin m₁, IsOrthogonal (M₁ k))
    (M₂ : Fin m₂ → Matrix (Fin n) (Fin n) ℝ) (hM₂ : ∀ k : Fin m₂, IsOrthogonal (M₂ k))
    (key y : Fin n → ℝ) (hkey : IsUnitVec key) (hy : IsUnitVec y)
    {lamKey lamGoal : ℝ} (hlamK : 0 < lamKey) (hlamG : 0 < lamGoal) :
    (∀ (x₁ : Fin (d₁ + 1) → (Fin n → ℝ)) (α₁ : Fin d₁ → (Fin m₁ → ℝ))
       (x₂ : Fin (d₂ + 1) → (Fin n → ℝ)) (α₂ : Fin d₂ → (Fin m₂ → ℝ)),
      (∀ t, IsUnitVec (x₁ t)) → (∀ t, IsSimplex (α₁ t)) →
      (∀ t, IsUnitVec (x₂ t)) → (∀ t, IsSimplex (α₂ t)) →
      -((d₁ : ℝ) + (d₂ : ℝ) + lamKey + lamGoal) ≤
        twoStagePlanEnergy x₁ α₁ M₁ key lamKey x₂ α₂ M₂ y lamGoal) ∧
    (∀ (x₁ : Fin (d₁ + 1) → (Fin n → ℝ)) (α₁ : Fin d₁ → (Fin m₁ → ℝ))
       (x₂ : Fin (d₂ + 1) → (Fin n → ℝ)) (α₂ : Fin d₂ → (Fin m₂ → ℝ)),
      (∀ t, IsUnitVec (x₁ t)) → (∀ t, IsSimplex (α₁ t)) →
      (∀ t, IsUnitVec (x₂ t)) → (∀ t, IsSimplex (α₂ t)) →
      x₂ 0 = x₁ (Fin.last d₁) →
      (twoStagePlanEnergy x₁ α₁ M₁ key lamKey x₂ α₂ M₂ y lamGoal
          = -((d₁ : ℝ) + (d₂ : ℝ) + lamKey + lamGoal) ↔
        ((∀ t : Fin d₁, (blendedOp (α₁ t) M₁) *ᵥ x₁ t.castSucc = x₁ t.succ) ∧
         (∀ t : Fin d₁, ∀ j : Fin m₁, 0 < α₁ t j → M₁ j *ᵥ x₁ t.castSucc = x₁ t.succ) ∧
         x₁ (Fin.last d₁) = key ∧
         x₂ 0 = key ∧
         (∀ t : Fin d₂, (blendedOp (α₂ t) M₂) *ᵥ x₂ t.castSucc = x₂ t.succ) ∧
         (∀ t : Fin d₂, ∀ j : Fin m₂, 0 < α₂ t j → M₂ j *ᵥ x₂ t.castSucc = x₂ t.succ) ∧
         x₂ (Fin.last d₂) = y))) ∧
    (∀ (s : Fin n → ℝ), IsUnitVec s →
      (∃ a₁ : Fin d₁ → Fin m₁, discreteRollout M₁ a₁ s (Fin.last d₁) = key) →
      (∃ a₂ : Fin d₂ → Fin m₂, discreteRollout M₂ a₂ key (Fin.last d₂) = y) →
      ∃ (x₁ : Fin (d₁ + 1) → (Fin n → ℝ)) (α₁ : Fin d₁ → (Fin m₁ → ℝ))
        (x₂ : Fin (d₂ + 1) → (Fin n → ℝ)) (α₂ : Fin d₂ → (Fin m₂ → ℝ)),
        x₁ 0 = s ∧ x₂ 0 = x₁ (Fin.last d₁) ∧
        (∀ t, IsUnitVec (x₁ t)) ∧ (∀ t, IsSimplex (α₁ t)) ∧
        (∀ t, IsUnitVec (x₂ t)) ∧ (∀ t, IsSimplex (α₂ t)) ∧
        x₁ (Fin.last d₁) = key ∧ x₂ (Fin.last d₂) = y ∧
        twoStagePlanEnergy x₁ α₁ M₁ key lamKey x₂ α₂ M₂ y lamGoal
          = -((d₁ : ℝ) + (d₂ : ℝ) + lamKey + lamGoal) ∧
        ∀ (x₁' : Fin (d₁ + 1) → (Fin n → ℝ)) (α₁' : Fin d₁ → (Fin m₁ → ℝ))
          (x₂' : Fin (d₂ + 1) → (Fin n → ℝ)) (α₂' : Fin d₂ → (Fin m₂ → ℝ)),
          (∀ t, IsUnitVec (x₁' t)) → (∀ t, IsSimplex (α₁' t)) →
          (∀ t, IsUnitVec (x₂' t)) → (∀ t, IsSimplex (α₂' t)) →
          (x₁' (Fin.last d₁) ≠ key ∨ x₂' (Fin.last d₂) ≠ y) →
          twoStagePlanEnergy x₁ α₁ M₁ key lamKey x₂ α₂ M₂ y lamGoal <
            twoStagePlanEnergy x₁' α₁' M₁ key lamKey x₂' α₂' M₂ y lamGoal) := by
  have hlb : ∀ (x₁ : Fin (d₁ + 1) → (Fin n → ℝ)) (α₁ : Fin d₁ → (Fin m₁ → ℝ))
      (x₂ : Fin (d₂ + 1) → (Fin n → ℝ)) (α₂ : Fin d₂ → (Fin m₂ → ℝ)),
      (∀ t, IsUnitVec (x₁ t)) → (∀ t, IsSimplex (α₁ t)) →
      (∀ t, IsUnitVec (x₂ t)) → (∀ t, IsSimplex (α₂ t)) →
      -((d₁ : ℝ) + (d₂ : ℝ) + lamKey + lamGoal) ≤
        twoStagePlanEnergy x₁ α₁ M₁ key lamKey x₂ α₂ M₂ y lamGoal := by
    intro x₁ α₁ x₂ α₂ hx₁ hα₁ hx₂ hα₂
    have h1 := bidirectional_plan_energy_lower_bound x₁ α₁ M₁ key (le_of_lt hlamK) hx₁ hkey hα₁ hM₁
    have h2 := bidirectional_plan_energy_lower_bound x₂ α₂ M₂ y (le_of_lt hlamG) hx₂ hy hα₂ hM₂
    unfold twoStagePlanEnergy
    linarith
  have hiff : ∀ (x₁ : Fin (d₁ + 1) → (Fin n → ℝ)) (α₁ : Fin d₁ → (Fin m₁ → ℝ))
      (x₂ : Fin (d₂ + 1) → (Fin n → ℝ)) (α₂ : Fin d₂ → (Fin m₂ → ℝ)),
      (∀ t, IsUnitVec (x₁ t)) → (∀ t, IsSimplex (α₁ t)) →
      (∀ t, IsUnitVec (x₂ t)) → (∀ t, IsSimplex (α₂ t)) →
      x₂ 0 = x₁ (Fin.last d₁) →
      (twoStagePlanEnergy x₁ α₁ M₁ key lamKey x₂ α₂ M₂ y lamGoal
          = -((d₁ : ℝ) + (d₂ : ℝ) + lamKey + lamGoal) ↔
        ((∀ t : Fin d₁, (blendedOp (α₁ t) M₁) *ᵥ x₁ t.castSucc = x₁ t.succ) ∧
         (∀ t : Fin d₁, ∀ j : Fin m₁, 0 < α₁ t j → M₁ j *ᵥ x₁ t.castSucc = x₁ t.succ) ∧
         x₁ (Fin.last d₁) = key ∧
         x₂ 0 = key ∧
         (∀ t : Fin d₂, (blendedOp (α₂ t) M₂) *ᵥ x₂ t.castSucc = x₂ t.succ) ∧
         (∀ t : Fin d₂, ∀ j : Fin m₂, 0 < α₂ t j → M₂ j *ᵥ x₂ t.castSucc = x₂ t.succ) ∧
         x₂ (Fin.last d₂) = y)) := by
    intro x₁ α₁ x₂ α₂ hx₁ hα₁ hx₂ hα₂ hcont
    have h1 := bidirectional_plan_energy_lower_bound x₁ α₁ M₁ key (le_of_lt hlamK) hx₁ hkey hα₁ hM₁
    have h2 := bidirectional_plan_energy_lower_bound x₂ α₂ M₂ y (le_of_lt hlamG) hx₂ hy hα₂ hM₂
    constructor
    · intro heq
      unfold twoStagePlanEnergy at heq
      have he1 : planEnergy x₁ α₁ M₁ key lamKey = -((d₁ : ℝ) + lamKey) := by linarith
      have he2 : planEnergy x₂ α₂ M₂ y lamGoal = -((d₂ : ℝ) + lamGoal) := by linarith
      obtain ⟨hb1, hl1, hk1⟩ := (bidirectional_plan_global_min_iff x₁ α₁ M₁ key hlamK hx₁ hkey hα₁ hM₁).mp he1
      obtain ⟨hb2, hl2, hy2⟩ := (bidirectional_plan_global_min_iff x₂ α₂ M₂ y hlamG hx₂ hy hα₂ hM₂).mp he2
      exact ⟨hb1, hl1, hk1, hcont.trans hk1, hb2, hl2, hy2⟩
    · rintro ⟨hb1, hl1, hk1, _, hb2, hl2, hy2⟩
      have he1 := (bidirectional_plan_global_min_iff x₁ α₁ M₁ key hlamK hx₁ hkey hα₁ hM₁).mpr ⟨hb1, hl1, hk1⟩
      have he2 := (bidirectional_plan_global_min_iff x₂ α₂ M₂ y hlamG hx₂ hy hα₂ hM₂).mpr ⟨hb2, hl2, hy2⟩
      unfold twoStagePlanEnergy
      linarith
  refine ⟨hlb, hiff, fun s hs hr1 hr2 => ?_⟩
  obtain ⟨x₁, α₁, hx₁0, hx₁, hα₁, hmin₁⟩ :=
    (clamped_start_global_min_iff_reachable M₁ hM₁ s key hs hkey hlamK).mpr hr1
  obtain ⟨x₂, α₂, hx₂0, hx₂, hα₂, hmin₂⟩ :=
    (clamped_start_global_min_iff_reachable M₂ hM₂ key y hkey hy hlamG).mpr hr2
  have hk₁ : x₁ (Fin.last d₁) = key :=
    ((bidirectional_plan_global_min_iff x₁ α₁ M₁ key hlamK hx₁ hkey hα₁ hM₁).mp hmin₁).2.2
  have hy₂ : x₂ (Fin.last d₂) = y :=
    ((bidirectional_plan_global_min_iff x₂ α₂ M₂ y hlamG hx₂ hy hα₂ hM₂).mp hmin₂).2.2
  have hE_min : twoStagePlanEnergy x₁ α₁ M₁ key lamKey x₂ α₂ M₂ y lamGoal
      = -((d₁ : ℝ) + (d₂ : ℝ) + lamKey + lamGoal) := by
    unfold twoStagePlanEnergy; linarith
  refine ⟨x₁, α₁, x₂, α₂, hx₁0, hx₂0.trans hk₁.symm, hx₁, hα₁, hx₂, hα₂, hk₁, hy₂, hE_min, ?_⟩
  intro x₁' α₁' x₂' α₂' hx₁' hα₁' hx₂' hα₂' hmiss
  have h1 := bidirectional_plan_energy_lower_bound x₁' α₁' M₁ key (le_of_lt hlamK) hx₁' hkey hα₁' hM₁
  have h2 := bidirectional_plan_energy_lower_bound x₂' α₂' M₂ y (le_of_lt hlamG) hx₂' hy hα₂' hM₂
  rw [hE_min]
  unfold twoStagePlanEnergy
  rcases hmiss with hmk | hmy
  · have hlt1 : -((d₁ : ℝ) + lamKey) < planEnergy x₁' α₁' M₁ key lamKey := by
      rcases h1.lt_or_eq with h | h
      · exact h
      · exfalso
        exact hmk ((bidirectional_plan_global_min_iff x₁' α₁' M₁ key hlamK hx₁' hkey hα₁' hM₁).mp h.symm).2.2
    linarith
  · have hlt2 : -((d₂ : ℝ) + lamGoal) < planEnergy x₂' α₂' M₂ y lamGoal := by
      rcases h2.lt_or_eq with h | h
      · exact h
      · exfalso
        exact hmy ((bidirectional_plan_global_min_iff x₂' α₂' M₂ y hlamG hx₂' hy hα₂' hM₂).mp h.symm).2.2
    linarith

/-! ## Theorem 3: Strict Unimodality & Unique Global Maximizer of `BellTransport.timecell` -/

/-- **THEOREM 3 (TIME CELL STRICT UNIMODAL MAXIMIZER).**
Upgrading `BellTransport.timecell_peak`: for `A > 0` and `0 < rs < rf`, let
`τ* = log(rf / rs) / (rf - rs)`. Then:
1. `0 < τ*`;
2. `BellTransport.timecell A rs rf` is strictly increasing on `(-∞, τ*]` and strictly decreasing
   on `[τ*, ∞)`;
3. `τ*` is the unique global strict maximizer on `ℝ` (and hence on `(0, ∞)`):
   `∀ τ ≠ τ*, timecell A rs rf τ < timecell A rs rf τ*`. -/
theorem timecell_strict_unimodal_max {A rs rf : ℝ} (hA : 0 < A) (hrs : 0 < rs) (hrsf : rs < rf) :
    let τ_star := Real.log (rf / rs) / (rf - rs)
    0 < τ_star ∧
    StrictMonoOn (BellTransport.timecell A rs rf) (Set.Iic τ_star) ∧
    StrictAntiOn (BellTransport.timecell A rs rf) (Set.Ici τ_star) ∧
    (∀ τ : ℝ, τ ≠ τ_star →
      BellTransport.timecell A rs rf τ < BellTransport.timecell A rs rf τ_star) := by
  dsimp only
  set τ_star := Real.log (rf / rs) / (rf - rs) with hτ_def
  have hdiff_pos : 0 < rf - rs := sub_pos.mpr hrsf
  have hratio_gt : 1 < rf / rs := (one_lt_div hrs).mpr hrsf
  have hτ_pos : 0 < τ_star := div_pos (Real.log_pos hratio_gt) hdiff_pos
  have hcont : Continuous (BellTransport.timecell A rs rf) :=
    continuous_iff_continuousAt.mpr fun τ => (BellTransport.timecell_hasDerivAt A rs rf τ).continuousAt
  have hderiv_factor : ∀ τ : ℝ,
      deriv (BellTransport.timecell A rs rf) τ
        = A * rs * Real.exp (-(rf * τ)) * (rf / rs - Real.exp ((rf - rs) * τ)) := by
    intro τ
    rw [(BellTransport.timecell_hasDerivAt A rs rf τ).deriv]
    have hexp : Real.exp (-(rs * τ)) = Real.exp (-(rf * τ)) * Real.exp ((rf - rs) * τ) := by
      rw [← Real.exp_add]; congr 1; ring
    rw [hexp]
    field_simp [hrs.ne']
  have hmono : StrictMonoOn (BellTransport.timecell A rs rf) (Set.Iic τ_star) := by
    refine strictMonoOn_of_deriv_pos (convex_Iic τ_star) hcont.continuousOn ?_
    intro τ hτ
    rw [interior_Iic] at hτ
    rw [hderiv_factor τ]
    have hmul_lt : (rf - rs) * τ < Real.log (rf / rs) := by
      have h1 : (rf - rs) * τ < (rf - rs) * τ_star := mul_lt_mul_of_pos_left hτ hdiff_pos
      have h2 : (rf - rs) * τ_star = Real.log (rf / rs) := by
        rw [hτ_def]; field_simp [hdiff_pos.ne']
      linarith
    have hexp_lt : Real.exp ((rf - rs) * τ) < rf / rs := by
      have h := Real.exp_lt_exp.mpr hmul_lt
      rwa [Real.exp_log (div_pos (lt_trans hrs hrsf) hrs)] at h
    exact mul_pos (mul_pos (mul_pos hA hrs) (Real.exp_pos _)) (sub_pos.mpr hexp_lt)
  have hanti : StrictAntiOn (BellTransport.timecell A rs rf) (Set.Ici τ_star) := by
    refine strictAntiOn_of_deriv_neg (convex_Ici τ_star) hcont.continuousOn ?_
    intro τ hτ
    rw [interior_Ici] at hτ
    rw [hderiv_factor τ]
    have hmul_gt : Real.log (rf / rs) < (rf - rs) * τ := by
      have h1 : (rf - rs) * τ_star < (rf - rs) * τ := mul_lt_mul_of_pos_left hτ hdiff_pos
      have h2 : (rf - rs) * τ_star = Real.log (rf / rs) := by
        rw [hτ_def]; field_simp [hdiff_pos.ne']
      linarith
    have hexp_gt : rf / rs < Real.exp ((rf - rs) * τ) := by
      have h := Real.exp_lt_exp.mpr hmul_gt
      rwa [Real.exp_log (div_pos (lt_trans hrs hrsf) hrs)] at h
    exact mul_neg_of_pos_of_neg (mul_pos (mul_pos hA hrs) (Real.exp_pos _)) (sub_neg.mpr hexp_gt)
  refine ⟨hτ_pos, hmono, hanti, fun τ hne => ?_⟩
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · exact hmono (Set.mem_Iic.mpr (le_of_lt hlt)) (Set.mem_Iic.mpr le_rfl) hlt
  · exact hanti (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr (le_of_lt hgt)) hgt

/-! ## Theorem 4: Log-Spaced Time-Cell Bank Period Coverage -/

/-- Slow rate of band `b` in a log-spaced bell bank: `r_b = r₀ ρ^{-b}`. -/
noncomputable def bandSlowRate (r₀ ρ : ℝ) (b : ℕ) : ℝ :=
  r₀ * ρ⁻¹ ^ b

/-- Fast neighbor rate paired with band `b`: `rf_b = ρ r_b`. -/
noncomputable def bandFastRate (r₀ ρ : ℝ) (b : ℕ) : ℝ :=
  ρ * bandSlowRate r₀ ρ b

/-- Peak age `τ*_b = log(rf_b / rs_b) / (rf_b - rs_b)` of band `b`'s `BellTransport.timecell`. -/
noncomputable def bandPeakAge (r₀ ρ : ℝ) (b : ℕ) : ℝ :=
  Real.log (bandFastRate r₀ ρ b / bandSlowRate r₀ ρ b) /
    (bandFastRate r₀ ρ b - bandSlowRate r₀ ρ b)

/-- Long-run average harvest rate of a periodic forager with fixed revisit interval `τ > 0` on a
**visit-reset** deterministic-refill patch of period `T > 0` and visit cost `c` (every visit,
whether productive or empty, resets the patch refill clock to `0`):
`((if T ≤ τ then 1 else 0) - c) / τ`. -/
noncomputable def periodicHarvestRate (T c τ : ℝ) : ℝ :=
  ((if T ≤ τ then (1 : ℝ) else 0) - c) / τ

theorem bandSlowRate_pos {r₀ ρ : ℝ} (hr₀ : 0 < r₀) (hρ : 0 < ρ) (b : ℕ) :
    0 < bandSlowRate r₀ ρ b :=
  mul_pos hr₀ (pow_pos (inv_pos.mpr hρ) b)

theorem bandPeakAge_eq {r₀ ρ : ℝ} (hr₀ : 0 < r₀) (hρ : 1 < ρ) (b : ℕ) :
    bandPeakAge r₀ ρ b = (Real.log ρ / ((ρ - 1) * r₀)) * ρ ^ b := by
  have hrs : 0 < bandSlowRate r₀ ρ b := bandSlowRate_pos hr₀ (by linarith) b
  unfold bandPeakAge bandFastRate
  rw [BellTransport.timecell_peak_logspaced (bandSlowRate r₀ ρ b) ρ hrs hρ]
  unfold bandSlowRate
  have hρ0 : ρ ≠ 0 := by linarith
  have hρ1 : ρ - 1 ≠ 0 := by linarith
  have hr0 : r₀ ≠ 0 := hr₀.ne'
  rw [inv_pow]
  field_simp [hρ0, hρ1, hr0]

theorem bandPeakAge_pos {r₀ ρ : ℝ} (hr₀ : 0 < r₀) (hρ : 1 < ρ) (b : ℕ) :
    0 < bandPeakAge r₀ ρ b := by
  rw [bandPeakAge_eq hr₀ hρ b]
  exact mul_pos (div_pos (Real.log_pos hρ) (mul_pos (by linarith) hr₀))
    (pow_pos (by linarith) b)

theorem bandPeakAge_succ {r₀ ρ : ℝ} (hr₀ : 0 < r₀) (hρ : 1 < ρ) (b : ℕ) :
    bandPeakAge r₀ ρ (b + 1) = ρ * bandPeakAge r₀ ρ b := by
  rw [bandPeakAge_eq hr₀ hρ (b + 1), bandPeakAge_eq hr₀ hρ b, pow_succ]
  ring

theorem bandPeakAge_strictMono {r₀ ρ : ℝ} (hr₀ : 0 < r₀) (hρ : 1 < ρ) :
    StrictMono (bandPeakAge r₀ ρ) := by
  refine strictMono_nat_of_lt_succ fun b => ?_
  rw [bandPeakAge_succ hr₀ hρ b]
  have hpos := bandPeakAge_pos hr₀ hρ b
  nlinarith

/-- **THEOREM 4 (LOG-SPACED TIME-CELL BANK PERIOD COVERAGE).**
For any `B ≥ 1` log-spaced bands (`r_b = r₀ ρ^{-b}`, `r₀ > 0`, `ρ > 1`), visit cost `c ∈ [0, 1)`,
and refill period `T ∈ [τ*_0, τ*_{B-1}]`, there exists a covering band `b : Fin B` in the bank
whose peak age `τ*_b` satisfies `T ≤ τ*_b ≤ ρ * T`, guaranteeing a periodic harvest rate (under
the visit-reset patch model) of at least `(1 - c) / (ρ * T)`.
(Establishes band existence in the bank; online `T`-blind selection of `b` is outside scope.) -/
theorem logspaced_timecell_bank_period_coverage {B : ℕ} (hB : 0 < B)
    {r₀ ρ c T : ℝ} (hr₀ : 0 < r₀) (hρ : 1 < ρ) (_hc0 : 0 ≤ c) (hc1 : c < 1)
    (hT_lo : bandPeakAge r₀ ρ 0 ≤ T) (hT_hi : T ≤ bandPeakAge r₀ ρ (B - 1)) :
    ∃ b : Fin B,
      T ≤ bandPeakAge r₀ ρ b.1 ∧
      bandPeakAge r₀ ρ b.1 ≤ ρ * T ∧
      (1 - c) / (ρ * T) ≤ periodicHarvestRate T c (bandPeakAge r₀ ρ b.1) := by
  let S : Finset (Fin B) := Finset.univ.filter (fun b : Fin B => T ≤ bandPeakAge r₀ ρ b.1)
  have hlast_mem : (⟨B - 1, by omega⟩ : Fin B) ∈ S := by
    simp [S, hT_hi]
  have hS_ne : S.Nonempty := ⟨⟨B - 1, by omega⟩, hlast_mem⟩
  let b := S.min' hS_ne
  have hb_mem : b ∈ S := Finset.min'_mem S hS_ne
  have hb_ge : T ≤ bandPeakAge r₀ ρ b.1 := (Finset.mem_filter.mp hb_mem).2
  have hT_pos : 0 < T := lt_of_lt_of_le (bandPeakAge_pos hr₀ hρ 0) hT_lo
  have hb_le : bandPeakAge r₀ ρ b.1 ≤ ρ * T := by
    by_cases h0 : b.1 = 0
    · rw [h0]
      nlinarith
    · have hprev_lt : b.1 - 1 < B := by omega
      let b_prev : Fin B := ⟨b.1 - 1, hprev_lt⟩
      have hnot_mem : b_prev ∉ S := by
        intro hmem
        have hle := Finset.min'_le S b_prev hmem
        have hlt : b_prev < b := by
          change b.1 - 1 < b.1
          omega
        exact not_lt_of_ge hle hlt
      have hprev_lt_T : bandPeakAge r₀ ρ b_prev.1 < T := by
        simp only [S, Finset.mem_filter, Finset.mem_univ, true_and, not_le] at hnot_mem
        exact hnot_mem
      have hsucc : b.1 = b_prev.1 + 1 := by
        change b.1 = (b.1 - 1) + 1
        omega
      rw [hsucc, bandPeakAge_succ hr₀ hρ b_prev.1]
      exact le_of_lt (mul_lt_mul_of_pos_left hprev_lt_T (by linarith))
  have hrate : (1 - c) / (ρ * T) ≤ periodicHarvestRate T c (bandPeakAge r₀ ρ b.1) := by
    unfold periodicHarvestRate
    rw [if_pos hb_ge]
    exact div_le_div_of_nonneg_left (by linarith) (bandPeakAge_pos hr₀ hρ b.1) hb_le
  exact ⟨b, hb_ge, hb_le, hrate⟩

/-! ## Theorem 5: Universal Upper Bound for Memoryless Poisson Foragers -/

/-- Closed-form expected harvest rate of a memoryless Poisson forager visiting a **visit-reset**
deterministic-refill patch (period `T > 0`, visit cost `c`; every visit resets the refill clock
to `0`, so inter-visit gap `Δ ~ Exp(λ)` yields `1` with probability `exp(-λ T)`) at rate `λ > 0`:
`R_Pois(λ) = λ (exp(-λ T) - c)`. -/
noncomputable def poissonHarvestRate (T c lam : ℝ) : ℝ :=
  lam * (Real.exp (-(lam * T)) - c)

/-- **THEOREM 5 (MEMORYLESS POISSON FORAGER UNIVERSAL UPPER BOUND — VISIT-RESET PATCH).**
On a **visit-reset** deterministic-refill patch (period `T > 0`, visit cost `c ∈ [0, 1)`),
EVERY Poisson visit rate `λ > 0` obeys:
1. At zero visit cost (`c = 0`): `T * R_Pois(λ) ≤ exp(-1)`;
2. For EVERY `c ∈ [0, 1)` (in particular `c ∈ (0, 1)`):
   `T * R_Pois(λ) < (1 - √c)²` strictly (and hence `≤ (1 - √c)²`).
Proved purely algebraically from `Real.add_one_lt_exp` via the identity
`(1 + x)((1 - u)² - x((1 + x)⁻¹ - u²)) = (u(1 + x) - 1)² ≥ 0`. -/
theorem memoryless_poisson_forager_universal_upper_bound {T c lam : ℝ}
    (hT : 0 < T) (hc0 : 0 ≤ c) (_hc1 : c < 1) (hlam : 0 < lam) :
    T * poissonHarvestRate T 0 lam ≤ Real.exp (-1) ∧
    T * poissonHarvestRate T c lam < (1 - Real.sqrt c) ^ 2 := by
  set x := lam * T with hx_def
  have hx : 0 < x := mul_pos hlam hT
  have hzero : T * poissonHarvestRate T 0 lam ≤ Real.exp (-1) := by
    unfold poissonHarvestRate
    have hrew : T * (lam * (Real.exp (-(lam * T)) - 0)) = x * Real.exp (-x) := by
      rw [hx_def]; ring
    rw [hrew]
    have h1 : x ≤ Real.exp (x - 1) := by linarith [Real.add_one_le_exp (x - 1)]
    have h2 := mul_le_mul_of_nonneg_right h1 (le_of_lt (Real.exp_pos (-x)))
    have hexp : Real.exp (x - 1) * Real.exp (-x) = Real.exp (-1) := by
      rw [← Real.exp_add]; congr 1; ring
    linarith
  have hgen : T * poissonHarvestRate T c lam < (1 - Real.sqrt c) ^ 2 := by
    unfold poissonHarvestRate
    have hrew : T * (lam * (Real.exp (-(lam * T)) - c)) = x * (Real.exp (-x) - c) := by
      rw [hx_def]; ring
    rw [hrew]
    have h1x_lt : 1 + x < Real.exp x := by linarith [Real.add_one_lt_exp hx.ne']
    have h1x_pos : 0 < 1 + x := by linarith
    have hexp_lt : Real.exp (-x) < (1 + x)⁻¹ := by
      rw [Real.exp_neg]
      exact inv_strictAnti₀ h1x_pos h1x_lt
    have hstep1 : x * (Real.exp (-x) - c) < x * ((1 + x)⁻¹ - c) :=
      mul_lt_mul_of_pos_left (sub_lt_sub_right hexp_lt c) hx
    have hstep2 : x * ((1 + x)⁻¹ - c) ≤ (1 - Real.sqrt c) ^ 2 := by
      set u := Real.sqrt c
      have hu2 : u ^ 2 = c := Real.sq_sqrt hc0
      have hdiff_id : (1 + x) * ((1 - u) ^ 2 - x * ((1 + x)⁻¹ - c)) = (u * (1 + x) - 1) ^ 2 := by
        rw [← hu2]
        field_simp [h1x_pos.ne']
        ring
      have hprod_nn : 0 ≤ (1 + x) * ((1 - u) ^ 2 - x * ((1 + x)⁻¹ - c)) := by
        rw [hdiff_id]; exact sq_nonneg _
      have hdiff_nn : 0 ≤ (1 - u) ^ 2 - x * ((1 + x)⁻¹ - c) :=
        nonneg_of_mul_nonneg_right hprod_nn h1x_pos
      linarith
    exact lt_of_lt_of_le hstep1 hstep2
  exact ⟨hzero, hgen⟩

/-! ## Theorem 6: Time-Cell Forager Strictly Beats EVERY Memoryless Poisson Forager -/

private lemma exp_neg_one_lt_four_ninths : Real.exp (-1) < 4 / 9 := by
  have hsum := Real.sum_le_exp_of_nonneg (by norm_num : (0 : ℝ) ≤ 1) 3
  have hval : (∑ k ∈ Finset.range 3, (1 : ℝ) ^ k / (Nat.factorial k : ℝ)) = 5 / 2 := by
    simp [Finset.sum_range_succ, Nat.factorial]
    norm_num
  rw [hval] at hsum
  rw [Real.exp_neg]
  have hinv : (Real.exp 1)⁻¹ ≤ (5 / 2 : ℝ)⁻¹ :=
    inv_anti₀ (by norm_num) hsum
  norm_num at hinv
  linarith

/-- **THEOREM 6 (PERIODIC / LOG-SPACED BANK STRICTLY BEATS EVERY MEMORYLESS POISSON RATE — VISIT-RESET PATCH).**
Under the **visit-reset** deterministic-refill patch model (`T > 0`, visit cost `c ∈ [0, 1)`):
1. **Matched-period dominance:** a periodic forager matched to `τ = T` strictly beats EVERY
   Poisson rate `λ > 0` across ALL `c ∈ [0, 1)`;
2. **Log-spaced bank dominance (`c ∈ (0, 1)`):** for `B ≥ 1` bands (`r₀ > 0`, `ρ > 1`) covering
   `T ∈ [τ*_0, τ*_{B-1}]`, whenever `0 < c` and `ρ < (1 + √c) / (1 - √c)` (non-vacuous since
   `1 < (1 + √c) / (1 - √c)` for all `0 < c < 1`), the bank contains a band whose periodic rate
   strictly beats EVERY Poisson rate `λ > 0`;
3. **Zero-cost sharp threshold (`c = 0`):** whenever `ρ < exp 1`, the bank contains a band
   strictly beating EVERY Poisson rate `λ > 0`;
4. **Uniform `ρ = 2` dominance:** a factor-2 log-spaced bank (`ρ = 2`) covering `T` contains a
   band strictly beating EVERY Poisson rate `λ > 0` UNIFORMLY for EVERY `c ∈ [0, 1)`. -/
theorem timecell_forager_strictly_beats_every_memoryless_forager {T c : ℝ}
    (hT : 0 < T) (hc0 : 0 ≤ c) (hc1 : c < 1) :
    (∀ lam : ℝ, 0 < lam → poissonHarvestRate T c lam < periodicHarvestRate T c T) ∧
    (0 < c → ∀ {B : ℕ} (_hB : 0 < B) {r₀ ρ : ℝ}, 0 < r₀ → 1 < ρ →
      bandPeakAge r₀ ρ 0 ≤ T → T ≤ bandPeakAge r₀ ρ (B - 1) →
      ρ < (1 + Real.sqrt c) / (1 - Real.sqrt c) →
      ∃ b : Fin B, ∀ lam : ℝ, 0 < lam →
        poissonHarvestRate T c lam < periodicHarvestRate T c (bandPeakAge r₀ ρ b.1)) ∧
    (c = 0 → ∀ {B : ℕ} (_hB : 0 < B) {r₀ ρ : ℝ}, 0 < r₀ → 1 < ρ →
      bandPeakAge r₀ ρ 0 ≤ T → T ≤ bandPeakAge r₀ ρ (B - 1) →
      ρ < Real.exp 1 →
      ∃ b : Fin B, ∀ lam : ℝ, 0 < lam →
        poissonHarvestRate T 0 lam < periodicHarvestRate T 0 (bandPeakAge r₀ ρ b.1)) ∧
    (∀ {B : ℕ} (_hB : 0 < B) {r₀ : ℝ}, 0 < r₀ →
      bandPeakAge r₀ 2 0 ≤ T → T ≤ bandPeakAge r₀ 2 (B - 1) →
      ∃ b : Fin B, ∀ lam : ℝ, 0 < lam →
        poissonHarvestRate T c lam < periodicHarvestRate T c (bandPeakAge r₀ 2 b.1)) := by
  have hsqrt_lt : Real.sqrt c < 1 := by
    rw [Real.sqrt_lt' (by norm_num)]
    linarith
  have hsqrt_nn : 0 ≤ Real.sqrt c := Real.sqrt_nonneg c
  have h1ms_pos : 0 < 1 - Real.sqrt c := by linarith
  have hdiff_fac : 1 - c = (1 - Real.sqrt c) * (1 + Real.sqrt c) := by
    have hsq := Real.sq_sqrt hc0
    nlinarith
  refine ⟨fun lam hlam => ?_, fun _hc_pos {B} hB {r₀ ρ} hr₀ hρ hTlo hThi hρ_lt => ?_,
    fun hc_zero {B} hB {r₀ ρ} hr₀ hρ hTlo hThi hρ_lt => ?_, fun {B} hB {r₀} hr₀ hTlo hThi => ?_⟩
  · -- Part 1: matched periodic beats every Poisson forager
    have hpois := (memoryless_poisson_forager_universal_upper_bound hT hc0 hc1 hlam).2
    have hsq_le : (1 - Real.sqrt c) ^ 2 ≤ 1 - c := by
      rw [hdiff_fac]
      nlinarith
    have hlt : T * poissonHarvestRate T c lam < 1 - c := lt_of_lt_of_le hpois hsq_le
    unfold periodicHarvestRate
    rw [if_pos le_rfl, lt_div_iff₀ hT]
    linarith
  · -- Part 2: general log-spaced bank for ρ < (1 + √c) / (1 - √c)
    obtain ⟨b, _, _, hrate⟩ :=
      logspaced_timecell_bank_period_coverage hB hr₀ hρ hc0 hc1 hTlo hThi
    refine ⟨b, fun lam hlam => ?_⟩
    have hpois := (memoryless_poisson_forager_universal_upper_bound hT hc0 hc1 hlam).2
    have hρ_pos : 0 < ρ := by linarith
    have hgap : (1 - Real.sqrt c) ^ 2 < (1 - c) / ρ := by
      rw [lt_div_iff₀ hρ_pos, hdiff_fac]
      have hmul := (lt_div_iff₀ h1ms_pos).mp hρ_lt
      nlinarith
    have hlt_rate : poissonHarvestRate T c lam < (1 - c) / (ρ * T) := by
      rw [lt_div_iff₀ (mul_pos hρ_pos hT)]
      have h1 : T * poissonHarvestRate T c lam < (1 - c) / ρ := lt_trans hpois hgap
      have h2 := (lt_div_iff₀ hρ_pos).mp h1
      linarith
    exact lt_of_lt_of_le hlt_rate hrate
  · -- Part 3: c = 0 sharp threshold ρ < exp 1
    subst hc_zero
    obtain ⟨b, _, _, hrate⟩ :=
      logspaced_timecell_bank_period_coverage hB hr₀ hρ le_rfl zero_lt_one hTlo hThi
    refine ⟨b, fun lam hlam => ?_⟩
    have hpois := (memoryless_poisson_forager_universal_upper_bound hT le_rfl zero_lt_one hlam).1
    have hρ_pos : 0 < ρ := by linarith
    have hinv_lt : Real.exp (-1) < 1 / ρ := by
      rw [Real.exp_neg, one_div]
      exact inv_strictAnti₀ hρ_pos hρ_lt
    have hlt_rate : poissonHarvestRate T 0 lam < (1 - 0) / (ρ * T) := by
      rw [sub_zero, lt_div_iff₀ (mul_pos hρ_pos hT)]
      have h1 : T * poissonHarvestRate T 0 lam < 1 / ρ := lt_of_le_of_lt hpois hinv_lt
      have h2 := (lt_div_iff₀ hρ_pos).mp h1
      linarith
    exact lt_of_lt_of_le hlt_rate hrate
  · -- Part 4: uniform ρ = 2 beats every memoryless forager for ALL c ∈ [0, 1)
    obtain ⟨b, _, _, hrate⟩ :=
      logspaced_timecell_bank_period_coverage hB hr₀ (by norm_num : (1 : ℝ) < 2) hc0 hc1 hTlo hThi
    refine ⟨b, fun lam hlam => ?_⟩
    have hlt_half : T * poissonHarvestRate T c lam < (1 - c) / 2 := by
      by_cases hc_small : c ≤ 1 / 9
      · have hpois0 := (memoryless_poisson_forager_universal_upper_bound hT hc0 hc1 hlam).1
        have hle0 : T * poissonHarvestRate T c lam ≤ T * poissonHarvestRate T 0 lam := by
          unfold poissonHarvestRate
          have hsub : Real.exp (-(lam * T)) - c ≤ Real.exp (-(lam * T)) - 0 := by linarith
          exact mul_le_mul_of_nonneg_left
            (mul_le_mul_of_nonneg_left hsub (le_of_lt hlam)) (le_of_lt hT)
        have he1 := exp_neg_one_lt_four_ninths
        linarith
      · push Not at hc_small
        have hpois := (memoryless_poisson_forager_universal_upper_bound hT hc0 hc1 hlam).2
        have hthird : (1 / 3 : ℝ) < Real.sqrt c := by
          rw [Real.lt_sqrt (by norm_num)]
          norm_num
          linarith
        have hsq_lt : (1 - Real.sqrt c) ^ 2 < (1 - c) / 2 := by
          rw [hdiff_fac]
          nlinarith
        exact lt_trans hpois hsq_lt
    have hlt_rate : poissonHarvestRate T c lam < (1 - c) / (2 * T) := by
      rw [lt_div_iff₀ (by positivity : (0 : ℝ) < 2 * T)]
      linarith
    exact lt_of_lt_of_le hlt_rate hrate

/-! ## Theorem 7: Single-Timescale Forager Bimodal Failure Witness -/

/-- **THEOREM 7 (SINGLE-TIMESCALE BIMODAL FAILURE VS. 2-BAND `BellTransport` TIME-CELL BANK).**
On any 2-patch bimodal environment with refill periods `0 < T₁ < T₂` and visit cost `0 < c < 1`:
1. **2-band `BellTransport.timecell` realization:** the two bands
   `(rs₁, rf₁) = (log 2 / T₁, 2 log 2 / T₁)` and `(rs₂, rf₂) = (log 2 / T₂, 2 log 2 / T₂)`
   have unique global strict maximizers at `T₁` and `T₂` respectively, achieving combined harvest
   rate `R_bank = (1 - c) / T₁ + (1 - c) / T₂`;
2. **Universal strict suboptimality of every single-timescale periodic forager (`τ > 0`):**
   `periodicHarvestRate T₁ c τ + periodicHarvestRate T₂ c τ < R_bank` for EVERY `τ > 0`, with
   exact failure dichotomy:
   - if `τ < T₂`, patch 2 suffers premature negative yield `periodicHarvestRate T₂ c τ = -c / τ < 0`;
   - if `T₂ ≤ τ`, patch 1 is under-harvested by at most `T₁ / T₂ < 1`:
     `periodicHarvestRate T₁ c τ ≤ (T₁ / T₂) * periodicHarvestRate T₁ c T₁`, losing at least
     `(1 - c) * (1 / T₁ - 1 / T₂) > 0`. -/
theorem single_timescale_forager_bimodal_failure_witness {T₁ T₂ c : ℝ}
    (hT₁ : 0 < T₁) (hT₁₂ : T₁ < T₂) (hc0 : 0 < c) (hc1 : c < 1) :
    let rs₁ := Real.log 2 / T₁
    let rf₁ := 2 * rs₁
    let rs₂ := Real.log 2 / T₂
    let rf₂ := 2 * rs₂
    let R_bank := periodicHarvestRate T₁ c T₁ + periodicHarvestRate T₂ c T₂
    (∀ τ : ℝ, τ ≠ T₁ → BellTransport.timecell 1 rs₁ rf₁ τ < BellTransport.timecell 1 rs₁ rf₁ T₁) ∧
    (∀ τ : ℝ, τ ≠ T₂ → BellTransport.timecell 1 rs₂ rf₂ τ < BellTransport.timecell 1 rs₂ rf₂ T₂) ∧
    R_bank = (1 - c) / T₁ + (1 - c) / T₂ ∧
    (∀ τ : ℝ, 0 < τ →
      periodicHarvestRate T₁ c τ + periodicHarvestRate T₂ c τ < R_bank ∧
      (τ < T₂ → periodicHarvestRate T₂ c τ = -c / τ ∧ periodicHarvestRate T₂ c τ < 0) ∧
      (T₂ ≤ τ →
        periodicHarvestRate T₁ c τ ≤ (T₁ / T₂) * periodicHarvestRate T₁ c T₁ ∧
        (1 - c) * (1 / T₁ - 1 / T₂) ≤
          R_bank - (periodicHarvestRate T₁ c τ + periodicHarvestRate T₂ c τ))) := by
  dsimp only
  have hT₂ : 0 < T₂ := lt_trans hT₁ hT₁₂
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  set rs₁ := Real.log 2 / T₁
  set rf₁ := 2 * rs₁
  set rs₂ := Real.log 2 / T₂
  set rf₂ := 2 * rs₂
  have hrs₁ : 0 < rs₁ := div_pos hlog2 hT₁
  have hrs₂ : 0 < rs₂ := div_pos hlog2 hT₂
  have hpeak₁ : Real.log (rf₁ / rs₁) / (rf₁ - rs₁) = T₁ := by
    have hdiv : rf₁ / rs₁ = 2 := by
      dsimp only [rf₁]; field_simp [hrs₁.ne']
    have hsub : rf₁ - rs₁ = rs₁ := by dsimp only [rf₁]; ring
    rw [hdiv, hsub]
    dsimp only [rs₁]
    field_simp [hlog2.ne', hT₁.ne']
  have hpeak₂ : Real.log (rf₂ / rs₂) / (rf₂ - rs₂) = T₂ := by
    have hdiv : rf₂ / rs₂ = 2 := by
      dsimp only [rf₂]; field_simp [hrs₂.ne']
    have hsub : rf₂ - rs₂ = rs₂ := by dsimp only [rf₂]; ring
    rw [hdiv, hsub]
    dsimp only [rs₂]
    field_simp [hlog2.ne', hT₂.ne']
  have hmax₁ : ∀ τ : ℝ, τ ≠ T₁ →
      BellTransport.timecell 1 rs₁ rf₁ τ < BellTransport.timecell 1 rs₁ rf₁ T₁ := by
    have hlt₁ : rs₁ < rf₁ := by show rs₁ < 2 * rs₁; linarith
    have h := (timecell_strict_unimodal_max zero_lt_one hrs₁ hlt₁).2.2.2
    simpa only [hpeak₁] using h
  have hmax₂ : ∀ τ : ℝ, τ ≠ T₂ →
      BellTransport.timecell 1 rs₂ rf₂ τ < BellTransport.timecell 1 rs₂ rf₂ T₂ := by
    have hlt₂ : rs₂ < rf₂ := by show rs₂ < 2 * rs₂; linarith
    have h := (timecell_strict_unimodal_max zero_lt_one hrs₂ hlt₂).2.2.2
    simpa only [hpeak₂] using h
  have hR_bank : periodicHarvestRate T₁ c T₁ + periodicHarvestRate T₂ c T₂
      = (1 - c) / T₁ + (1 - c) / T₂ := by
    unfold periodicHarvestRate
    rw [if_pos le_rfl, if_pos le_rfl]
  refine ⟨hmax₁, hmax₂, hR_bank, fun τ hτ => ?_⟩
  have hprem : τ < T₂ → periodicHarvestRate T₂ c τ = -c / τ ∧ periodicHarvestRate T₂ c τ < 0 := by
    intro hlt
    have heq : periodicHarvestRate T₂ c τ = -c / τ := by
      unfold periodicHarvestRate
      rw [if_neg (not_le.mpr hlt)]
      ring
    exact ⟨heq, by rw [heq]; exact div_neg_of_neg_of_pos (by linarith) hτ⟩
  have hslow : T₂ ≤ τ →
      periodicHarvestRate T₁ c τ ≤ (T₁ / T₂) * periodicHarvestRate T₁ c T₁ ∧
      (1 - c) * (1 / T₁ - 1 / T₂) ≤
        (periodicHarvestRate T₁ c T₁ + periodicHarvestRate T₂ c T₂) -
          (periodicHarvestRate T₁ c τ + periodicHarvestRate T₂ c τ) := by
    intro hge
    have hge1 : T₁ ≤ τ := le_trans (le_of_lt hT₁₂) hge
    have hp1 : periodicHarvestRate T₁ c τ = (1 - c) / τ := by
      unfold periodicHarvestRate; rw [if_pos hge1]
    have hp2 : periodicHarvestRate T₂ c τ = (1 - c) / τ := by
      unfold periodicHarvestRate; rw [if_pos hge]
    have hinv : (1 - c) / τ ≤ (1 - c) / T₂ :=
      div_le_div_of_nonneg_left (by linarith) hT₂ hge
    have hratio : (T₁ / T₂) * periodicHarvestRate T₁ c T₁ = (1 - c) / T₂ := by
      unfold periodicHarvestRate
      rw [if_pos le_rfl]
      field_simp [hT₁.ne', hT₂.ne']
    have hgap : (1 - c) * (1 / T₁ - 1 / T₂)
        = ((1 - c) / T₁ + (1 - c) / T₂) - ((1 - c) / T₂ + (1 - c) / T₂) := by
      ring
    refine ⟨by rw [hp1, hratio]; exact hinv, ?_⟩
    rw [hR_bank, hp1, hp2, hgap]
    linarith
  have hstrict : periodicHarvestRate T₁ c τ + periodicHarvestRate T₂ c τ
      < periodicHarvestRate T₁ c T₁ + periodicHarvestRate T₂ c T₂ := by
    rcases lt_or_ge τ T₂ with hlt | hge
    · have h2_neg := (hprem hlt).2
      have h1_le : periodicHarvestRate T₁ c τ ≤ (1 - c) / T₁ := by
        unfold periodicHarvestRate
        by_cases h1 : T₁ ≤ τ
        · rw [if_pos h1]
          exact div_le_div_of_nonneg_left (by linarith) hT₁ h1
        · rw [if_neg h1]
          have hneg : (0 - c) / τ < 0 := div_neg_of_neg_of_pos (by linarith) hτ
          have hpos : 0 < (1 - c) / T₁ := div_pos (by linarith) hT₁
          linarith
      have h2_pos : 0 < (1 - c) / T₂ := div_pos (by linarith) hT₂
      rw [hR_bank]
      linarith
    · have hgap_le := (hslow hge).2
      have hinv_diff : 0 < 1 / T₁ - 1 / T₂ := by
        have h := one_div_lt_one_div_of_lt hT₁ hT₁₂
        linarith
      have hgap_pos : 0 < (1 - c) * (1 / T₁ - 1 / T₂) := mul_pos (by linarith) hinv_diff
      linarith
  exact ⟨hstrict, hprem, hslow⟩

/-! ## Registered Rung-0 Nodes -/

def node_locked_door_single_stage_obstruction : NodeMeta :=
  { decl := ``locked_door_single_stage_obstruction, rung := 0, kind := .proven, root := .rooted,
    title := "LOCKED-DOOR SINGLE-STAGE OBSTRUCTION (UNIFIED CONDUCTANCE CUT): one zero-conductance door cut g = 0 on Fin n simultaneously forces screened-Poisson flux to vanish on A (psi*|_A = 0, zero bondFlux), forces every bond-respecting orthogonal generator to preserve regionSupport A, and imposes a strict BidirectionalPlanningLandscape energy gap above -(d + lamGoal) for every clamped unit trajectory",
    paper := "CausalSubgoalAndTimeCells.lean; SpatialConductanceNavigation.lean; BidirectionalPlanningLandscape.lean" }

def node_two_stage_causal_subgoal_energy_lower_bound_iff : NodeMeta :=
  { decl := ``two_stage_causal_subgoal_energy_lower_bound_iff, rung := 0, kind := .proven,
    root := .mathematics,
    title := "TWO-STAGE CAUSAL SUBGOAL PLANNING LANDSCAPE: coupled energy E_2stage = planEnergy(stage1; key, lam_k) + planEnergy(stage2; goal, lam_y) has universal lower bound -(d1 + d2 + lam_k + lam_y), attained iff stage 1 latches sharply to key and stage 2 continues from key to goal, strictly beating myopic misses when both stages are reachable",
    paper := "CausalSubgoalAndTimeCells.lean; BidirectionalPlanningLandscape.lean" }

def node_timecell_strict_unimodal_max : NodeMeta :=
  { decl := ``timecell_strict_unimodal_max, rung := 0, kind := .proven, root := .mathematics,
    title := "TIME-CELL STRICT UNIMODAL MAXIMIZER: for A > 0 and 0 < rs < rf, BellTransport.timecell is strictly increasing on (-inf, tau*] and strictly decreasing on [tau*, inf), certifying tau* = log(rf/rs)/(rf - rs) as its unique global strict maximizer",
    paper := "CausalSubgoalAndTimeCells.lean; BellTransport.lean" }

def node_logspaced_timecell_bank_period_coverage : NodeMeta :=
  { decl := ``logspaced_timecell_bank_period_coverage, rung := 0, kind := .proven,
    root := .mathematics,
    title := "LOG-SPACED TIME-CELL BANK PERIOD COVERAGE: for B log-spaced bands (r_b = r0 rho^{-b}, rho > 1), every refill period T in [tau*_0, tau*_{B-1}] admits a covering band b with T <= tau*_b <= rho T, guaranteeing visit-reset periodic harvest rate >= (1 - c)/(rho T)",
    paper := "CausalSubgoalAndTimeCells.lean; BellTransport.lean" }

def node_memoryless_poisson_forager_universal_upper_bound : NodeMeta :=
  { decl := ``memoryless_poisson_forager_universal_upper_bound, rung := 0, kind := .proven,
    root := .mathematics,
    title := "MEMORYLESS POISSON FORAGER UNIVERSAL UPPER BOUND (VISIT-RESET PATCH): on a visit-reset deterministic-refill patch (period T > 0, cost c in [0, 1)), every Poisson rate lam > 0 obeys T * R_Pois(lam) <= exp(-1) at c = 0 and T * R_Pois(lam) < (1 - sqrt c)^2 strictly for all c in [0, 1)",
    paper := "CausalSubgoalAndTimeCells.lean" }

def node_timecell_forager_strictly_beats_every_memoryless_forager : NodeMeta :=
  { decl := ``timecell_forager_strictly_beats_every_memoryless_forager, rung := 0, kind := .proven,
    root := .mathematics,
    title := "PERIODIC / LOG-SPACED BANK STRICTLY BEATS EVERY MEMORYLESS POISSON RATE (VISIT-RESET PATCH): matched periodic foraging beats every Poisson rate for all c in [0, 1), a log-spaced bank contains a band beating every Poisson rate for c in (0, 1) with rho < (1 + sqrt c)/(1 - sqrt c) (and rho < exp 1 at c = 0), and rho = 2 beats every Poisson rate uniformly for every c in [0, 1)",
    paper := "CausalSubgoalAndTimeCells.lean; BellTransport.lean" }

def node_single_timescale_forager_bimodal_failure_witness : NodeMeta :=
  { decl := ``single_timescale_forager_bimodal_failure_witness, rung := 0, kind := .proven,
    root := .mathematics,
    title := "SINGLE-INTERVAL BIMODAL FAILURE WITNESS (VISIT-RESET PATCHES): on any 2-patch environment (0 < T1 < T2, 0 < c < 1), every single-interval periodic forager applying one fixed tau > 0 to both patches suffers strict suboptimality (premature -c/tau < 0 loss on T2 or T1/T2 under-harvesting of T1), whereas a 2-band BellTransport time-cell bank peaks at T1 and T2 and harvests both simultaneously",
    paper := "CausalSubgoalAndTimeCells.lean; BellTransport.lean" }

end Foundation.Rung0.CausalSubgoalAndTimeCells
