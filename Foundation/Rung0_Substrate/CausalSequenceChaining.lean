/-
Rung 0 (substrate) — CAUSAL SEQUENCE CHAINING: ABSTRACT OBSTRUCTIONS & COUPLED
MULTI-SHEET PRODUCT-GRAPH SCREENED-POISSON ORDERING
(analyzing abstract mathematical models of the four obstructions motivated by `d421 C4` and
`d422`, and proving the coupled product-graph screened-Poisson ordering/topological properties
under noiseless ascent; directly extending `SpatialConductanceNavigation` and
`WorkingContextDelayedCredit`).

THE ARCHITECTURE:
Part A analyzes abstract mathematical models of four obstructions:
1. Terminal-regime eligibility flush leaves every regime `r` in which no episode terminates
   identically unchanged across arbitrary episode batches (while dumping misattributed credit
   from all other regimes into `r_term`), whereas regime-partitioned forward traces recover the
   exact `WorkingContextDelayedCredit.forwardElig` discounted sum for every regime simultaneously
   while conserving total eligibility.
2. On a unit-conductance linear corridor `Fin (L + 1)` with diffusivity `D > 0` and uniform
   screening `κ > 0`, standing-wave amplitude attenuates at least exponentially
   (`ψ 0 ≤ (D / (D + κ))^L * ψ(last L)`) with uniform-in-`L` peak cap `ψ(last L) ≤ s₀ / κ`,
   drowning both amplitude and local start gradient below any floor `ε > 0` beyond a finite
   length `L₀`.
3. Any symmetric coupling matrix `W u v = W v u` has identically zero antisymmetric forward
   drive, zero cyclic circulation around every cycle, and zero detailed-balance net flux under
   equal occupancy, contrasting explicit directed acyclic (`m ≥ 2`) and cyclic (`m ≥ 3`) chains.
   (This obstructs only sequence order encoded in `W`'s antisymmetry under equal occupancy.)
4. On the 3-site corridor `0 (Key) -- 1 (Start) -- 2 (Relocated Open Goal)` with open goal
   `a > 0`, a decoupled static bridge injecting `b > a` at Key `0` flips the steepest-ascent
   neighbor at Start `1` to Key `0` (`bondFlux 1 2 < bondFlux 1 0`) and flips the Start–Key
   flux sign (`0 < bondFlux 1 0`), with true Start–Goal flux sign reversal (`bondFlux 1 2 < 0`)
   occurring iff `b > a * (2 + κ / D)`.

Part B analyzes the **Coupled Multi-Stage Product-Graph Conductance** `productCoupling` on
`ι × Fin (K + 1)` (symmetric intra-stage spatial conductances `g s` coupled across adjacent
stages `k ↔ k + 1` solely through symmetric two-way portal bonds `γ k > 0` at `keyOf k`),
resolving the **topological and causal-ordering obstruction under noiseless ascent** (while
inheriting Theorem 2's screening attenuation over the full causal path length; see SCOPE):
5. `productCoupling` is a symmetric `Coupling (ι × Fin (K + 1))` proving symmetry and the product
   degree upper bound `d_max + 2 γ_max` and lifting five core results of
   `SpatialConductanceNavigation`: positive-definite quadratic form, bijective unique equilibrium,
   strict global energy minimum, M-matrix non-negativity, and explicit Euler strict Lyapunov descent.
6. Multi-stage monotone causal chaining: with positive source ONLY at `(goal, Fin.last K)`
   (strictly ZERO direct reward at every pre-terminal Key), intra-stage reachability plus positive
   portals `γ k > 0` guarantees:
   - strict signal arrival `0 < ψ (u₀, 0)` across all `K` stages;
   - strict forward portal ascent `ψ (keyOf k, k.castSucc) < ψ (keyOf k, k.succ)` at EVERY stage
     `k : Fin K` (ruling out backward portal steps everywhere);
   - zero spurious interior maxima at every non-goal state with `0 < ψ x`;
   - existence of a finite strictly increasing forward-causal trajectory from `(u₀, 0)` to
     `(goal, Fin.last K)` crossing EVERY zero-reward Key portal in strictly increasing causal
     order (`StrictMono cross`), with two kernel-checked non-vacuity `example` instantiations
     (`K = 1` locked-door wing maze and `K = 2` two-key chain).
7. Relocation equilibrium properties under externally corrected source maps:
   - zero-source extinction for arbitrary `K` (coupled) and one-way causal boundary;
   - single-door empty locked-chamber non-injection (`ψ (u, 1) ≤ ψ (u, 0)` on `A` and portal flux
     `≤ 0` at Key `k ∈ A`) whenever `0 ≤ S (u, 1) ≤ S (u, 0)` and `κ (u, 0) ≤ κ (u, 1)` on `A`
     and `S = 0` on `Aᶜ` (with a kernel-checked non-vacuity `example` on `WingSite 2`);
   - zero-detour open-corner dominance on `k -- s -- g` when the relocated open goal is sourced
     equally on both sheets (zero cross-sheet portal flux, contrasting Theorem 4).
8. Multi-wing branching separation (`B ≥ 2` symmetric hub maze):
   - for ANY `w_star`-dependent family of locked single-stage systems `(Gf w_star, κf w_star, Sf w_star)`
     whose sealed `.goal` chamber is cut off (`Gf w_star u .goal = 0` for `u ≠ .goal`) with no
     source outside `.goal`, the open-region field vanishes identically (`myopicOpenField (ψf w_star) = 0`)
     for every `w_star : Fin B`, genuinely forcing any one-shot policy reading only
     `myopicOpenField (ψf w_star)` to have exact uniform-prior hit average `1 / B ≤ 1 / 2`;
   - given the portal location `.tip w_star`, the coupled two-sheet product-graph Laplacian makes
     `(.entry w_star, 0)` the UNIQUE strict maximum among all `B` wing entries and the SOLE wing
     with positive outgoing flux from the hub.

WHAT THIS MODULE PROVES (8 kernel-checked `NodeMeta` theorems; zero `sorry`, zero custom axioms;
Mathlib + `SpatialConductanceNavigation` + `WorkingContextDelayedCredit`):
1. `terminal_regime_flush_blinds_pre_transition_sheet` (`.mathematics`)
2. `corridor_screening_exponential_attenuation` (`.rooted`)
3. `symmetric_wseq_detailed_balance_obstruction` (`.mathematics`)
4. `decoupled_maxpeak_bridge_misleads_on_relocation` (`.rooted`)
5. `coupled_multisheet_causal_laplacian_wellposed` (`.rooted`)
6. `coupled_multisheet_multistage_monotone_navigation` (`.rooted`)
7. `coupled_multisheet_self_heals_on_relocation` (`.rooted`)
8. `multi_wing_branching_myopic_obstruction` (`.rooted`)

SCOPE (honest; do not round up):
- **Abstract models vs. empirical failures:** the Lean kernel proves mathematical properties of
  abstract models, not that these mechanisms were the sole empirical cause of `d421`/`d422`
  experiment outcomes.
- **Part B inherits screening attenuation (qualitatively; exact at unit portal weight):**
  Part B resolves topological / causal ordering under noiseless ascent and proves ONLY sign-level
  positivity/monotonicity, NOT a lower bound on `ψ (u₀, 0)` or on the start gradient against a
  noise floor. For instance, chaining two unit-conductance `n`-step corridors through a unit-weight
  (`γ = 1`) portal forms a `(2n + 2)`-site unit-conductance corridor obeying Theorem 2's bound
  `ψ (u₀, 0) ≤ (D / (D + κ))^(2n + 1) * (s₀ / κ)` (for general portal weight `γ`, the portal bond
  contributes factor `D γ / (D γ + κ)`, and on general product graphs screening attenuation scales
  with local degree; these product-graph amplitude bounds are informal remarks not separately
  kernel-checked here). Similarly, Theorem 1's partitioned pre-transition credit carries the
  weight factor `γ^(L - 1 - t)` (which decays geometrically whenever `0 < γ < 1`).
- **How Part B relates to Theorem 3:** whenever `g` is symmetric, the `ℝ`-coerced
  `productCoupling g keyOf γ` is symmetric (so Theorem 3(a)–(b) applies verbatim to it; the
  zero-drive conjunct is explicitly checked in `productCoupling_antisymDrive_zero`); Part B
  bypasses Theorem 3 by encoding causal order in the product-graph stage index `Fin (K + 1)` and
  terminal-stage source placement, not in asymmetric coupling weights.
- **Rooting and free parameters:** Theorems 2 and 4–8 inherit the `.rooted` classification of
  `SpatialConductanceNavigation`, whose homogeneous screened-Laplacian energy is identified with
  the second variation of `Spine.energy` on `Foundation.Rung0.Coupling` via the rooting lemma
  `SpatialConductanceNavigation.small_angle_spine_dirichlet_bridge`; however, `ψ`, `S`, `D`, `κ`,
  portal keys `keyOf`, portal weights `γ`, and the replicated-sheet topology are free model
  parameters here, not derived from `Spine.energy`. Theorem 1 carries `.mathematics` matching the
  `forwardElig` nodes in `WorkingContextDelayedCredit`, and Theorem 3 carries `.mathematics` as
  general finite-matrix algebra with no spine object.
- **Fixed parameters across all spatial theorems (Theorems 2, 4, 5, 6, 7, 8):** fixed
  conductances, screening `κ`, diffusivity `D`, sources `S`, and portal specifications; online
  discovery of `keyOf`, plasticity updates, and continuous-time trajectories are outside scope.
- **Symmetric two-way portals vs. one-way boundary coupling:** navigation theorems (T6, T7(b),
  T8(b)) are proved for symmetric two-way portals; the one-way boundary form appears only in
  T7(a2) for zero-source extinction.
- **Theorem 7 relocation preconditions:** T7 proves equilibrium properties under an externally
  updated source map `S` (not dynamical self-healing of `S`). T7(b) and T7(c) assume `S` is
  ALREADY corrected to the relocated open goal (`0 ≤ S(u, 1) ≤ S(u, 0)` and `κ(u, 0) ≤ κ(u, 1)`
  on `A` with `S = 0` on `Aᶜ` in (b), and equal open-goal source on both sheets in (c)).
  Informally (not separately formalized here): under T6's terminal-sheet-only convention
  (`S(·, 0) = 0`), placing a relocated goal only on sheet 1 would still route through the Key
  portal; a stale source left in `Aᶜ` could recreate a Key pull; and a two-door unlocked chamber
  shortcutting the open goal to `k` can make `ψ(k, 1) > ψ(k, 0)`.
- **Theorem 8 one-shot uniform-prior scope:** the `1 / B` result is an exact average over a
  uniform prior on `w_star : Fin B` for a ONE-SHOT wing choice reading only
  `myopicOpenField (ψf w_star)`; it does not cap a fixed `w_star` or sequential multi-wing search.
  In Part (b), the portal location `.tip w_star` is an explicit parameter of `wingTwoSheetCoupling`.
- **Theorem 3 cycle minimality:** a strictly one-way cycle requires `m ≥ 3` because on `m = 2`
  every matrix has identically zero 2-cycle circulation (`cycleCirculation_two_eq_zero`); acyclic
  one-way chains hold for every `m ≥ 2`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.SpatialConductanceNavigation
import Foundation.Rung0_Substrate.WorkingContextDelayedCredit

namespace Foundation.Rung0.CausalSequenceChaining

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.SpatialConductanceNavigation
open Foundation.Rung0.WorkingContextDelayedCredit
open scoped BigOperators

/-! ============================================================================
    PART A — ABSTRACT OBSTRUCTION MODELS (MOTIVATED BY `d421 C4` & `d422`)
    ============================================================================ -/

/-! ## Theorem 1: Terminal-Regime Eligibility Flush Blinds Pre-Transition Sheets -/

section RegimeEligibility

/-- Mask local transition sensitivities `g : ℕ → V` onto a single regime `r : Fin R`. -/
def regimeMask {R : ℕ} {V : Type*} [Zero V] (reg : ℕ → Fin R) (g : ℕ → V) (r : Fin R)
    (t : ℕ) : V :=
  if reg t = r then g t else 0

/-- Regime-partitioned local forward eligibility trace:
`e_r(0) = 0`, `e_r(t + 1) = γ • e_r(t) + (if reg t = r then g t else 0)`. -/
def regimeElig {R : ℕ} {V : Type*} [AddCommGroup V] [Module ℝ V]
    (reg : ℕ → Fin R) (γ : ℝ) (g : ℕ → V) (r : Fin R) : ℕ → V
  | 0 => 0
  | t + 1 => γ • regimeElig reg γ g r t + (if reg t = r then g t else 0)

/-- Unpartitioned terminal-regime flush (modeled on an unpartitioned terminal-flush rule):
consolidates the entire `forwardElig γ g L` trace ONLY into the terminal regime `r_term`. -/
def terminalFlushUpdate {R : ℕ} {V : Type*} [AddCommGroup V] [Module ℝ V]
    (W : Fin R → V) (r_term : Fin R) (γ rL : ℝ) (g : ℕ → V) (L : ℕ) : Fin R → V :=
  fun r => if r = r_term then W r + rL • forwardElig γ g L else W r

/-- Iterated terminal-regime flush across a finite batch of episodes
`(r_term, γ, rL, g, L)`. -/
def terminalFlushEpisodes {R : ℕ} {V : Type*} [AddCommGroup V] [Module ℝ V]
    (W₀ : Fin R → V) (eps : List (Fin R × ℝ × ℝ × (ℕ → V) × ℕ)) : Fin R → V :=
  eps.foldl (fun W ep => terminalFlushUpdate W ep.1 ep.2.1 ep.2.2.1 ep.2.2.2.1 ep.2.2.2.2) W₀

/-- Regime-partitioned consolidation: updates EVERY regime `r : Fin R` simultaneously from its
own local decaying trace `regimeElig reg γ g r L`. -/
def partitionedFlushUpdate {R : ℕ} {V : Type*} [AddCommGroup V] [Module ℝ V]
    (W : Fin R → V) (reg : ℕ → Fin R) (γ rL : ℝ) (g : ℕ → V) (L : ℕ) : Fin R → V :=
  fun r => W r + rL • regimeElig reg γ g r L

/-- Exact identification: `regimeElig reg γ g r L` IS `WorkingContextDelayedCredit.forwardElig`
applied to the regime-masked sensitivity stream `regimeMask reg g r`. -/
theorem regimeElig_eq_forwardElig {R : ℕ} {V : Type*} [AddCommGroup V] [Module ℝ V]
    (reg : ℕ → Fin R) (γ : ℝ) (g : ℕ → V) (r : Fin R) (L : ℕ) :
    regimeElig reg γ g r L = forwardElig γ (regimeMask reg g r) L := by
  induction L with
  | zero => rfl
  | succ L ih =>
    simp only [regimeElig, forwardElig, regimeMask, ih]

/-- **REGIME-PARTITIONED ELIGIBILITY RECOVERS ALL STAGES:**
consolidating each regime `r : Fin R` via `regimeElig` recovers the exact discounted credit sum
`∑_{t < L, reg t = r} γ^(L - 1 - t) • (rL • g t)` simultaneously for every regime `r`, and
summing `regimeElig` across all regimes conserves `forwardElig γ g L` identically. -/
theorem regime_partitioned_eligibility_recovers_all_stages {R : ℕ} {V : Type*}
    [AddCommGroup V] [Module ℝ V]
    (reg : ℕ → Fin R) (γ rL : ℝ) (g : ℕ → V) (L : ℕ) :
    (∀ (W₀ : Fin R → V) (r : Fin R),
      partitionedFlushUpdate W₀ reg γ rL g L r =
        W₀ r + ∑ t ∈ (Finset.range L).filter (fun t => reg t = r),
          γ ^ (L - 1 - t) • (rL • g t)) ∧
    (∑ r : Fin R, regimeElig reg γ g r L = forwardElig γ g L) := by
  constructor
  · intro W₀ r
    unfold partitionedFlushUpdate
    rw [regimeElig_eq_forwardElig, forwardElig_terminal_credit_eq_reverse_sum]
    congr 1
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun t _ => ?_
    unfold regimeMask
    split_ifs <;> simp
  · induction L with
    | zero => simp [regimeElig, forwardElig]
    | succ L ih =>
      simp only [regimeElig, forwardElig, Finset.sum_add_distrib, ← Finset.smul_sum, ih]
      congr 1
      rw [Finset.sum_ite_eq Finset.univ (reg L) (fun _ => g L)]
      simp

/-- **THEOREM 1 (TERMINAL-REGIME FLUSH OBSTRUCTION & REGIME-PARTITIONED RECOVERY).**
For an `R`-regime episode with regime schedule `reg : ℕ → Fin R`, local transition sensitivities
`g : ℕ → V`, discount `γ`, terminal outcome `rL`, and horizon `L`:
1. **(a1) Single-episode blindness:** flushing an unpartitioned `forwardElig γ g L` trace solely
   into `r_term` leaves `W r` strictly unchanged for EVERY `r ≠ r_term` (identically `0` from
   `W₀ = 0`, in particular on pre-transition regimes `r ≠ reg (L - 1)`); direct consequence of
   the `if` branch in `terminalFlushUpdate`;
2. **(a2) Multi-episode batch blindness:** across ANY finite sequence `eps` of episodes none of
   which terminates in regime `r`, `terminalFlushEpisodes W₀ eps r = W₀ r` (`0` from `W₀ = 0`;
   by induction on `eps` from (a1));
3. **(a3) Exact misattributed terminal credit:** at `r_term`, the unpartitioned flush equals the
   true partitioned update PLUS `rL • ∑_{r ≠ r_term} regimeElig reg γ g r L` of misattributed
   credit from all other regimes (which may vanish when non-terminal traces sum to `0`);
4. **(b1) Exact regime-partitioned recovery:** maintaining regime-indexed traces `regimeElig`
   recovers `W₀ r + ∑_{t < L, reg t = r} γ^(L - 1 - t) • (rL • g t)` simultaneously for EVERY
   regime `r : Fin R`;
5. **(b2) Exact eligibility conservation:** `∑ r, regimeElig reg γ g r L = forwardElig γ g L`;
6. **(b3) Non-zero pre-transition consolidation:** whenever `γ > 0`, `rL ≠ 0`, and some linear
   functional `φ : V →ₗ[ℝ] ℝ` satisfies `φ (g t) ≥ 0` on regime-`r` steps with `φ (g t₀) > 0`
   at some `t₀ < L` (`reg t₀ = r`), the regime-`r` partitioned update from `W₀ = 0` is strictly
   non-zero (and satisfies `0 < φ (...)` whenever `0 < rL`). -/
theorem terminal_regime_flush_blinds_pre_transition_sheet {R : ℕ} {V : Type*}
    [AddCommGroup V] [Module ℝ V]
    (reg : ℕ → Fin R) (γ rL : ℝ) (g : ℕ → V) (L : ℕ) :
    (∀ (W₀ : Fin R → V) (r_term r : Fin R), r ≠ r_term →
      terminalFlushUpdate W₀ r_term γ rL g L r = W₀ r) ∧
    (∀ (r : Fin R), r ≠ reg (L - 1) →
      terminalFlushUpdate (0 : Fin R → V) (reg (L - 1)) γ rL g L r = 0) ∧
    (∀ (W₀ : Fin R → V) (eps : List (Fin R × ℝ × ℝ × (ℕ → V) × ℕ)) (r : Fin R),
      (∀ ep ∈ eps, ep.1 ≠ r) →
      terminalFlushEpisodes W₀ eps r = W₀ r) ∧
    (∀ (W₀ : Fin R → V) (r_term : Fin R),
      terminalFlushUpdate W₀ r_term γ rL g L r_term =
        partitionedFlushUpdate W₀ reg γ rL g L r_term +
          rL • ∑ r ∈ Finset.univ.erase r_term, regimeElig reg γ g r L) ∧
    (∀ (W₀ : Fin R → V) (r : Fin R),
      regimeElig reg γ g r L = forwardElig γ (regimeMask reg g r) L ∧
      partitionedFlushUpdate W₀ reg γ rL g L r =
        W₀ r + ∑ t ∈ (Finset.range L).filter (fun t => reg t = r),
          γ ^ (L - 1 - t) • (rL • g t)) ∧
    (∑ r : Fin R, regimeElig reg γ g r L = forwardElig γ g L) ∧
    (∀ (r : Fin R) (φ : V →ₗ[ℝ] ℝ),
      0 < γ → rL ≠ 0 →
      (∀ t < L, reg t = r → 0 ≤ φ (g t)) →
      (∃ t₀ < L, reg t₀ = r ∧ 0 < φ (g t₀)) →
      partitionedFlushUpdate (0 : Fin R → V) reg γ rL g L r ≠ 0 ∧
      (0 < rL → 0 < φ (partitionedFlushUpdate (0 : Fin R → V) reg γ rL g L r))) := by
  have hrec := regime_partitioned_eligibility_recovers_all_stages reg γ rL g L
  refine ⟨fun W₀ r_term r hne => ?_, fun r hne => ?_, fun W₀ eps r heps => ?_,
    fun W₀ r_term => ?_,
    fun W₀ r => ⟨regimeElig_eq_forwardElig reg γ g r L, hrec.1 W₀ r⟩, hrec.2,
    fun r φ hγ hrL hnn ⟨t₀, ht₀L, ht₀reg, ht₀pos⟩ => ?_⟩
  · simp [terminalFlushUpdate, hne]
  · simp [terminalFlushUpdate, hne]
  · induction eps generalizing W₀ with
    | nil => rfl
    | cons ep rest ih =>
      simp only [terminalFlushEpisodes, List.foldl_cons]
      have hne : r ≠ ep.1 := (heps ep List.mem_cons_self).symm
      have hrest : ∀ e ∈ rest, e.1 ≠ r := fun e he => heps e (List.mem_cons_of_mem _ he)
      change terminalFlushEpisodes _ rest r = W₀ r
      rw [ih _ hrest]
      simp [terminalFlushUpdate, hne]
  · simp only [terminalFlushUpdate, partitionedFlushUpdate, ↓reduceIte]
    rw [← hrec.2, ← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ r_term), smul_add,
      add_assoc]
  · have hφ_elig : 0 < φ (regimeElig reg γ g r L) := by
      rw [regimeElig_eq_forwardElig, forwardElig_eq_discounted_sum, map_sum]
      have hterm_nn : ∀ t ∈ Finset.range L,
          0 ≤ φ (γ ^ (L - 1 - t) • regimeMask reg g r t) := by
        intro t ht
        rw [map_smul, smul_eq_mul]
        have htL : t < L := Finset.mem_range.mp ht
        unfold regimeMask
        split_ifs with hreg
        · exact mul_nonneg (pow_nonneg (le_of_lt hγ) _) (hnn t htL hreg)
        · simp
      have ht₀_mem : t₀ ∈ Finset.range L := Finset.mem_range.mpr ht₀L
      have ht₀_lt : 0 < φ (γ ^ (L - 1 - t₀) • regimeMask reg g r t₀) := by
        rw [map_smul, smul_eq_mul, regimeMask, if_pos ht₀reg]
        exact mul_pos (pow_pos hγ _) ht₀pos
      have hsum_pos := Finset.sum_lt_sum (s := Finset.range L)
        (f := fun _ => (0 : ℝ))
        (g := fun t => φ (γ ^ (L - 1 - t) • regimeMask reg g r t))
        (fun t ht => hterm_nn t ht) ⟨t₀, ht₀_mem, ht₀_lt⟩
      simpa using hsum_pos
    have hupd : partitionedFlushUpdate (0 : Fin R → V) reg γ rL g L r =
        rL • regimeElig reg γ g r L := by
      simp [partitionedFlushUpdate]
    rw [hupd]
    refine ⟨?_, fun hrL_pos => ?_⟩
    · intro hzero
      have h0 : φ (rL • regimeElig reg γ g r L) = 0 := by rw [hzero, map_zero]
      rw [map_smul, smul_eq_mul] at h0
      exact mul_ne_zero hrL hφ_elig.ne' h0
    · rw [map_smul, smul_eq_mul]
      exact mul_pos hrL_pos hφ_elig

end RegimeEligibility

/-! ## Theorem 2: Exponential Screening Attenuation Along a Linear Corridor -/

section CorridorAttenuation

/-- Uniform unit nearest-neighbor conductance on the linear corridor `Fin (L + 1)`:
`g i j = 1` iff `|i - j| = 1`, else `0`. -/
def corridorCoupling (L : ℕ) : Coupling (Fin (L + 1)) :=
  fun i j => if i.1 + 1 = j.1 ∨ j.1 + 1 = i.1 then 1 else 0

/-- Single distal goal source on `Fin (L + 1)`: `s₀` at `Fin.last L`, `0` everywhere else. -/
def corridorGoalSource (L : ℕ) (s₀ : ℝ) : Fin (L + 1) → ℝ :=
  fun j => if j = Fin.last L then s₀ else 0

lemma corridorCoupling_symm (L : ℕ) (i j : Fin (L + 1)) :
    corridorCoupling L i j = corridorCoupling L j i := by
  unfold corridorCoupling
  by_cases h : i.1 + 1 = j.1 ∨ j.1 + 1 = i.1
  · have h' : j.1 + 1 = i.1 ∨ i.1 + 1 = j.1 := h.symm
    simp [h, h']
  · have h' : ¬ (j.1 + 1 = i.1 ∨ i.1 + 1 = j.1) := fun hc => h hc.symm
    simp [h, h']

lemma corridorCoupling_reach_from_last (L : ℕ) (j : Fin (L + 1)) :
    Relation.ReflTransGen (bondStep (corridorCoupling L)) (Fin.last L) j := by
  have hdown : ∀ (d : ℕ) (hd : d ≤ L),
      Relation.ReflTransGen (bondStep (corridorCoupling L))
        (Fin.last L) ⟨L - d, by omega⟩ := by
    intro d
    induction d with
    | zero =>
      intro _
      have heq : (⟨L - 0, by omega⟩ : Fin (L + 1)) = Fin.last L := by ext; simp
      rw [heq]
    | succ d ih =>
      intro hd
      have hprev := ih (by omega)
      refine Relation.ReflTransGen.tail hprev ?_
      unfold bondStep corridorCoupling
      have hstep : (L - (d + 1)) + 1 = L - d := by omega
      simp [hstep]
  have hspec := hdown (L - j.1) (by omega)
  have heq : (⟨L - (L - j.1), by omega⟩ : Fin (L + 1)) = j := by ext; simp; omega
  rwa [heq] at hspec

lemma corridor_sum_zero {L : ℕ} (hL : 0 < L) (f : Fin (L + 1) → ℝ) :
    ∑ v : Fin (L + 1), (corridorCoupling L 0 v : ℝ) * f v = f ⟨1, by omega⟩ := by
  rw [Finset.sum_eq_single (⟨1, by omega⟩ : Fin (L + 1))]
  · simp [corridorCoupling]
  · intro v _ hv
    have hv1 : 1 ≠ v.1 := fun h => hv (Fin.ext h.symm)
    simp [corridorCoupling, hv1]
  · intro h; exact absurd (Finset.mem_univ _) h

lemma corridor_sum_interior {L : ℕ} {j : Fin (L + 1)} (hj0 : 0 < j.1) (hjL : j.1 < L)
    (f : Fin (L + 1) → ℝ) :
    ∑ v : Fin (L + 1), (corridorCoupling L j v : ℝ) * f v =
      f ⟨j.1 - 1, by omega⟩ + f ⟨j.1 + 1, by omega⟩ := by
  let vp : Fin (L + 1) := ⟨j.1 - 1, by omega⟩
  let vn : Fin (L + 1) := ⟨j.1 + 1, by omega⟩
  have hne : vp ≠ vn := by
    intro h
    have hval := congrArg Fin.val h
    simp only [vp, vn] at hval
    omega
  have hsub : ∑ v : Fin (L + 1), (corridorCoupling L j v : ℝ) * f v =
      ∑ v ∈ ({vp, vn} : Finset (Fin (L + 1))), (corridorCoupling L j v : ℝ) * f v := by
    symm
    refine Finset.sum_subset (Finset.subset_univ _) fun v _ hv => ?_
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hv
    have h1 : v.1 ≠ j.1 - 1 := fun h => hv.1 (Fin.ext h)
    have h2 : v.1 ≠ j.1 + 1 := fun h => hv.2 (Fin.ext h)
    have hcond : ¬ (j.1 + 1 = v.1 ∨ v.1 + 1 = j.1) := by omega
    simp [corridorCoupling, hcond]
  rw [hsub, Finset.sum_pair hne]
  have hp : j.1 + 1 = vp.1 ∨ vp.1 + 1 = j.1 := Or.inr (by simp [vp]; omega)
  simp [corridorCoupling, hp, vp, vn]

/-- **THEOREM 2 (EXPONENTIAL SCREENING ATTENUATION & NOISE-DROWNING ON A LINEAR CORRIDOR).**
On the linear corridor `Fin (L + 1)` with uniform unit nearest-neighbor conductance
`corridorCoupling L`, diffusivity `D > 0`, uniform screening `κ > 0`, and single distal goal
source `s₀ > 0` at `Fin.last L`:
1. For EVERY `L : ℕ`, a unique equilibrium `ψ` exists; every site is strictly positive
   (`0 < ψ j`), strictly monotone increasing toward `Fin.last L`, with exact base ratio
   `ψ 0 = (D / (D + κ)) * ψ 1` (for `L > 0`), per-step upper bound
   `ψ j ≤ (D / (D + κ)) * ψ (j + 1)`, at-least-exponential attenuation
   `ψ j ≤ (D / (D + κ)) ^ (L - j) * ψ (Fin.last L)` (in particular
   `ψ 0 ≤ (D / (D + κ)) ^ L * ψ (Fin.last L)`), and uniform-in-`L` peak cap
   `ψ (Fin.last L) ≤ s₀ / κ` yielding `ψ 0 ≤ (D / (D + κ)) ^ L * (s₀ / κ)`;
2. **Noise-Drowning Corollary:** for ANY floor `ε > 0`, there exists a finite corridor length
   `L₀ ≥ 1` such that for ALL `L ≥ L₀`, the unique equilibrium satisfies BOTH `ψ 0 < ε` and
   local start gradient `ψ 1 - ψ 0 < ε`. -/
theorem corridor_screening_exponential_attenuation {D κ s₀ : ℝ}
    (hD : 0 < D) (hκ : 0 < κ) (hs₀ : 0 < s₀) :
    (∀ L : ℕ, ∃! ψ : Fin (L + 1) → ℝ,
      screenedLaplacian (corridorCoupling L) D (fun _ => κ) ψ = corridorGoalSource L s₀) ∧
    (∀ (L : ℕ) (ψ : Fin (L + 1) → ℝ),
      screenedLaplacian (corridorCoupling L) D (fun _ => κ) ψ = corridorGoalSource L s₀ →
      (∀ j : Fin (L + 1), 0 < ψ j) ∧
      (∀ (_hL : 0 < L), ψ 0 = (D / (D + κ)) * ψ ⟨1, by omega⟩) ∧
      (∀ (j : Fin (L + 1)) (hj : j.1 < L),
        ψ j ≤ (D / (D + κ)) * ψ ⟨j.1 + 1, by omega⟩ ∧
        ψ j < ψ ⟨j.1 + 1, by omega⟩) ∧
      (∀ j : Fin (L + 1), ψ j ≤ (D / (D + κ)) ^ (L - j.1) * ψ (Fin.last L)) ∧
      ψ 0 ≤ (D / (D + κ)) ^ L * ψ (Fin.last L) ∧
      ψ (Fin.last L) ≤ s₀ / κ ∧
      ψ 0 ≤ (D / (D + κ)) ^ L * (s₀ / κ)) ∧
    (∀ ε : ℝ, 0 < ε → ∃ L₀ : ℕ, 1 ≤ L₀ ∧ ∀ (L : ℕ) (_hL : L₀ ≤ L),
      (∃! ψ : Fin (L + 1) → ℝ,
        screenedLaplacian (corridorCoupling L) D (fun _ => κ) ψ = corridorGoalSource L s₀) ∧
      (∀ ψ : Fin (L + 1) → ℝ,
        screenedLaplacian (corridorCoupling L) D (fun _ => κ) ψ = corridorGoalSource L s₀ →
        ψ 0 < ε ∧ ∀ (_hL1 : 0 < L), ψ ⟨1, by omega⟩ - ψ 0 < ε)) := by
  have hall_uniq : ∀ L : ℕ, ∃! ψ : Fin (L + 1) → ℝ,
      screenedLaplacian (corridorCoupling L) D (fun _ => κ) ψ = corridorGoalSource L s₀ :=
    fun L => (screenedLaplacian_bijective (corridorCoupling L) (corridorCoupling_symm L)
      (le_of_lt hD) (fun _ => κ) (fun _ => hκ)).2 (corridorGoalSource L s₀)
  have hDκ_pos : 0 < D + κ := by linarith
  have hα_pos : 0 < D / (D + κ) := div_pos hD hDκ_pos
  have hα_lt1 : D / (D + κ) < 1 := (div_lt_one hDκ_pos).mpr (by linarith)
  have hpart1 : ∀ (L : ℕ) (ψ : Fin (L + 1) → ℝ),
      screenedLaplacian (corridorCoupling L) D (fun _ => κ) ψ = corridorGoalSource L s₀ →
      (∀ j : Fin (L + 1), 0 < ψ j) ∧
      (∀ (_hL : 0 < L), ψ 0 = (D / (D + κ)) * ψ ⟨1, by omega⟩) ∧
      (∀ (j : Fin (L + 1)) (hj : j.1 < L),
        ψ j ≤ (D / (D + κ)) * ψ ⟨j.1 + 1, by omega⟩ ∧
        ψ j < ψ ⟨j.1 + 1, by omega⟩) ∧
      (∀ j : Fin (L + 1), ψ j ≤ (D / (D + κ)) ^ (L - j.1) * ψ (Fin.last L)) ∧
      ψ 0 ≤ (D / (D + κ)) ^ L * ψ (Fin.last L) ∧
      ψ (Fin.last L) ≤ s₀ / κ ∧
      ψ 0 ≤ (D / (D + κ)) ^ L * (s₀ / κ) := by
    intro L ψ hsol
    have hS_nn : ∀ j : Fin (L + 1), 0 ≤ corridorGoalSource L s₀ j := by
      intro j; unfold corridorGoalSource; split_ifs <;> linarith
    have hS_last : 0 < corridorGoalSource L s₀ (Fin.last L) := by
      simp [corridorGoalSource, hs₀]
    have hpos : ∀ j : Fin (L + 1), 0 < ψ j := fun j =>
      strict_positivity_on_connected_component (corridorCoupling L) (corridorCoupling_symm L)
        hD (fun _ => κ) (corridorGoalSource L s₀) ψ (fun _ => hκ) hS_nn hsol hS_last
        (corridorCoupling_reach_from_last L j)
    have hbase : ∀ (hL : 0 < L), ψ 0 = (D / (D + κ)) * ψ ⟨1, by omega⟩ := by
      intro hL
      have h0_ne : (0 : Fin (L + 1)) ≠ Fin.last L := by
        intro h
        have hv := congrArg Fin.val h
        simp only [Fin.val_zero, Fin.val_last] at hv
        omega
      have heq := congrFun hsol 0
      unfold screenedLaplacian at heq
      rw [corridor_sum_zero hL (fun v => ψ 0 - ψ v)] at heq
      simp only [corridorGoalSource, h0_ne, ↓reduceIte] at heq
      have hmul : (D + κ) * ψ 0 = D * ψ ⟨1, by omega⟩ := by linarith
      field_simp [hDκ_pos.ne']
      linarith
    have hstep_nat : ∀ (k : ℕ) (hk : k < L),
        ψ ⟨k, by omega⟩ ≤ (D / (D + κ)) * ψ ⟨k + 1, by omega⟩ ∧
        ψ ⟨k, by omega⟩ < ψ ⟨k + 1, by omega⟩ := by
      intro k
      induction k with
      | zero =>
        intro hL
        have hb := hbase hL
        have hp1 := hpos ⟨1, by omega⟩
        have hlt : ψ ⟨0, by omega⟩ < ψ ⟨1, by omega⟩ := by
          change ψ 0 < ψ ⟨1, by omega⟩
          rw [hb]
          nlinarith
        exact ⟨by change ψ 0 ≤ _; linarith, hlt⟩
      | succ k ih =>
        intro hk
        have hprev := ih (by omega)
        let j : Fin (L + 1) := ⟨k + 1, by omega⟩
        have hj_ne : j ≠ Fin.last L := by
          intro h
          have hv := congrArg Fin.val h
          simp only [j, Fin.val_last] at hv
          omega
        have heq := congrFun hsol j
        unfold screenedLaplacian at heq
        rw [corridor_sum_interior (j := j) (by simp [j]) (by simp [j]; omega)
          (fun v => ψ j - ψ v)] at heq
        simp only [corridorGoalSource, hj_ne, ↓reduceIte] at heq
        have hj_prev : (⟨j.1 - 1, by omega⟩ : Fin (L + 1)) = ⟨k, by omega⟩ := by
          ext; simp [j]
        have hj_next : (⟨j.1 + 1, by dsimp only [j]; omega⟩ : Fin (L + 1)) = ⟨k + 2, by omega⟩ := by
          ext; simp [j]
        rw [hj_prev, hj_next] at heq
        have hdiff_nn : 0 ≤ D * (ψ j - ψ ⟨k, by omega⟩) :=
          mul_nonneg (le_of_lt hD) (by linarith [hprev.2])
        have hmul_le : (D + κ) * ψ j ≤ D * ψ ⟨k + 2, by omega⟩ := by linarith
        have hratio : ψ j ≤ (D / (D + κ)) * ψ ⟨k + 2, by omega⟩ := by
          rw [div_mul_eq_mul_div, le_div_iff₀ hDκ_pos]
          linarith
        have hnext_pos := hpos ⟨k + 2, by omega⟩
        have hlt : ψ j < ψ ⟨k + 2, by omega⟩ := by nlinarith
        exact ⟨hratio, hlt⟩
    have hstep : ∀ (j : Fin (L + 1)) (hj : j.1 < L),
        ψ j ≤ (D / (D + κ)) * ψ ⟨j.1 + 1, by omega⟩ ∧
        ψ j < ψ ⟨j.1 + 1, by omega⟩ := by
      intro j hj
      simpa using hstep_nat j.1 hj
    have hexp_down : ∀ (d : ℕ) (hd : d ≤ L),
        ψ ⟨L - d, by omega⟩ ≤ (D / (D + κ)) ^ d * ψ (Fin.last L) := by
      intro d
      induction d with
      | zero =>
        intro _
        have heq : (⟨L - 0, by omega⟩ : Fin (L + 1)) = Fin.last L := by ext; simp
        rw [heq, pow_zero, one_mul]
      | succ d ih =>
        intro hd
        have h1 := hstep ⟨L - (d + 1), by omega⟩ (by dsimp only; omega)
        have hnext : (⟨L - (d + 1) + 1, by omega⟩ : Fin (L + 1)) = ⟨L - d, by omega⟩ := by
          ext; simp; omega
        rw [hnext] at h1
        have h2 := ih (by omega)
        have hmul := mul_le_mul_of_nonneg_left h2 (le_of_lt hα_pos)
        calc ψ ⟨L - (d + 1), by omega⟩
            ≤ (D / (D + κ)) * ψ ⟨L - d, by omega⟩ := h1.1
          _ ≤ (D / (D + κ)) * ((D / (D + κ)) ^ d * ψ (Fin.last L)) := hmul
          _ = (D / (D + κ)) ^ (d + 1) * ψ (Fin.last L) := by rw [pow_succ']; ring
    have hexp_all : ∀ j : Fin (L + 1), ψ j ≤ (D / (D + κ)) ^ (L - j.1) * ψ (Fin.last L) := by
      intro j
      have h := hexp_down (L - j.1) (by omega)
      have heq : (⟨L - (L - j.1), by omega⟩ : Fin (L + 1)) = j := by ext; simp; omega
      rwa [heq] at h
    have hexp0 : ψ 0 ≤ (D / (D + κ)) ^ L * ψ (Fin.last L) := by
      simpa using hexp_all 0
    have hle_last : ∀ j : Fin (L + 1), ψ j ≤ ψ (Fin.last L) := by
      intro j
      have hpow_le : (D / (D + κ)) ^ (L - j.1) ≤ 1 :=
        pow_le_one₀ (le_of_lt hα_pos) (le_of_lt hα_lt1)
      have hlast_pos := hpos (Fin.last L)
      calc ψ j ≤ (D / (D + κ)) ^ (L - j.1) * ψ (Fin.last L) := hexp_all j
        _ ≤ 1 * ψ (Fin.last L) := mul_le_mul_of_nonneg_right hpow_le (le_of_lt hlast_pos)
        _ = ψ (Fin.last L) := one_mul _
    have hcap : ψ (Fin.last L) ≤ s₀ / κ := by
      have heq := congrFun hsol (Fin.last L)
      unfold screenedLaplacian at heq
      simp only [corridorGoalSource, ↓reduceIte] at heq
      have hsum_nn : 0 ≤ ∑ v : Fin (L + 1),
          (corridorCoupling L (Fin.last L) v : ℝ) * (ψ (Fin.last L) - ψ v) :=
        Finset.sum_nonneg fun v _ =>
          mul_nonneg (NNReal.coe_nonneg _) (sub_nonneg.mpr (hle_last v))
      have hdiff_nn : 0 ≤ D * ∑ v : Fin (L + 1),
          (corridorCoupling L (Fin.last L) v : ℝ) * (ψ (Fin.last L) - ψ v) :=
        mul_nonneg (le_of_lt hD) hsum_nn
      rw [le_div_iff₀ hκ]
      linarith
    have hexp0_cap : ψ 0 ≤ (D / (D + κ)) ^ L * (s₀ / κ) :=
      le_trans hexp0 (mul_le_mul_of_nonneg_left hcap (pow_nonneg (le_of_lt hα_pos) L))
    exact ⟨hpos, hbase, hstep, hexp_all, hexp0, hcap, hexp0_cap⟩
  refine ⟨hall_uniq, hpart1, fun ε hε => ?_⟩
  set η : ℝ := min (ε * κ / s₀) (ε * D / s₀)
  have hη_pos : 0 < η := lt_min (div_pos (mul_pos hε hκ) hs₀) (div_pos (mul_pos hε hD) hs₀)
  obtain ⟨L₀', hL₀'⟩ := exists_pow_lt_of_lt_one hη_pos hα_lt1
  refine ⟨max L₀' 1, le_max_right _ _, fun L hL => ?_⟩
  have hL_ge : L₀' ≤ L := le_trans (le_max_left _ _) hL
  have huniq := (screenedLaplacian_bijective (corridorCoupling L) (corridorCoupling_symm L)
    (le_of_lt hD) (fun _ => κ) (fun _ => hκ)).2 (corridorGoalSource L s₀)
  refine ⟨huniq, fun ψ hsol => ?_⟩
  have hp := hpart1 L ψ hsol
  have hpow_le : (D / (D + κ)) ^ L ≤ (D / (D + κ)) ^ L₀' :=
    pow_le_pow_of_le_one (le_of_lt hα_pos) (le_of_lt hα_lt1) hL_ge
  have hpow_lt : (D / (D + κ)) ^ L < η := lt_of_le_of_lt hpow_le hL₀'
  have hpow_lt1 : (D / (D + κ)) ^ L < ε * κ / s₀ := lt_of_lt_of_le hpow_lt (min_le_left _ _)
  have hpow_lt2 : (D / (D + κ)) ^ L < ε * D / s₀ := lt_of_lt_of_le hpow_lt (min_le_right _ _)
  have hψ0_lt : ψ 0 < ε := by
    have hmul : (D / (D + κ)) ^ L * (s₀ / κ) < (ε * κ / s₀) * (s₀ / κ) :=
      mul_lt_mul_of_pos_right hpow_lt1 (div_pos hs₀ hκ)
    have hsimp : (ε * κ / s₀) * (s₀ / κ) = ε := by field_simp [hs₀.ne', hκ.ne']
    linarith [hp.2.2.2.2.2.2]
  have hgrad_lt : ∀ (hL1 : 0 < L), ψ ⟨1, by omega⟩ - ψ 0 < ε := by
    intro hL1
    have hbase := hp.2.1 hL1
    have hgrad_eq : ψ ⟨1, by omega⟩ - ψ 0 = (κ / D) * ψ 0 := by
      have h1 : (D + κ) * ψ 0 = D * ψ ⟨1, by omega⟩ := by
        have := congrArg (fun x => (D + κ) * x) hbase
        have hcancel : (D + κ) * (D / (D + κ) * ψ ⟨1, by omega⟩) = D * ψ ⟨1, by omega⟩ := by
          field_simp [hDκ_pos.ne']
        linarith
      field_simp [hD.ne']
      linarith
    have hbound : (κ / D) * ψ 0 ≤ (D / (D + κ)) ^ L * (s₀ / D) := by
      have h1 := mul_le_mul_of_nonneg_left hp.2.2.2.2.2.2 (le_of_lt (div_pos hκ hD))
      have hsimp : (κ / D) * ((D / (D + κ)) ^ L * (s₀ / κ)) = (D / (D + κ)) ^ L * (s₀ / D) := by
        field_simp [hκ.ne', hD.ne']
      linarith
    have hmul : (D / (D + κ)) ^ L * (s₀ / D) < (ε * D / s₀) * (s₀ / D) :=
      mul_lt_mul_of_pos_right hpow_lt2 (div_pos hs₀ hD)
    have hsimp2 : (ε * D / s₀) * (s₀ / D) = ε := by field_simp [hs₀.ne', hD.ne']
    linarith
  exact ⟨hψ0_lt, hgrad_lt⟩

end CorridorAttenuation

/-! ## Theorem 3: Symmetric `W_seq` Detailed-Balance & Zero-Circulation Obstruction -/

section SymmetricWSeqObstruction

/-- Pairwise antisymmetric forward drive `J(u, v) = W(v, u) - W(u, v)` from `u` toward `v`. -/
def antisymDrive {ι : Type*} (W : ι → ι → ℝ) (u v : ι) : ℝ :=
  W v u - W u v

/-- Detailed-balance net flux from `u` to `v` under occupancy `p`:
`W(v, u) * p(u) - W(u, v) * p(v)`. -/
def detailedBalanceFlux {ι : Type*} (W : ι → ι → ℝ) (p : ι → ℝ) (u v : ι) : ℝ :=
  W v u * p u - W u v * p v

/-- Cyclic successor on `Fin m` (`m ≠ 0`): `k ↦ (k + 1) mod m`. -/
def cycSucc {m : ℕ} [NeZero m] (k : Fin m) : Fin m :=
  ⟨(k.1 + 1) % m, Nat.mod_lt _ (NeZero.pos m)⟩

/-- Net directed circulation of `W` around a finite cyclic sequence `c : Fin m → ι`. -/
def cycleCirculation {ι : Type*} {m : ℕ} [NeZero m] (W : ι → ι → ℝ) (c : Fin m → ι) : ℝ :=
  ∑ k : Fin m, antisymDrive W (c k) (c (cycSucc k))

/-- Constructive strictly directed acyclic chain coupling along `a : Fin m → ι` with weight `w`. -/
def directedChainCoupling {ι : Type*} [DecidableEq ι] {m : ℕ}
    (a : Fin m → ι) (w : ℝ) : ι → ι → ℝ :=
  fun v u => if ∃ j : Fin (m - 1), a ⟨j.1, by omega⟩ = u ∧ a ⟨j.1 + 1, by omega⟩ = v then w else 0

/-- Constructive strictly directed cyclic chain coupling along `c : Fin m → ι` with weight `w`. -/
def directedCycleCoupling {ι : Type*} [DecidableEq ι] {m : ℕ} [NeZero m]
    (c : Fin m → ι) (w : ℝ) : ι → ι → ℝ :=
  fun v u => if ∃ k : Fin m, c k = u ∧ c (cycSucc k) = v then w else 0

/-- On `m = 2`, 2-cycle circulation vanishes identically for EVERY coupling matrix `W`,
explaining why `m ≥ 3` is sharp for strictly one-way cycles (while `m ≥ 2` holds for acyclic chains). -/
lemma cycleCirculation_two_eq_zero {ι : Type*} (W : ι → ι → ℝ) (c : Fin 2 → ι) :
    cycleCirculation W c = 0 := by
  have h0 : cycSucc (0 : Fin 2) = 1 := rfl
  have h1 : cycSucc (1 : Fin 2) = 0 := rfl
  unfold cycleCirculation antisymDrive
  rw [Fin.sum_univ_two, h0, h1]
  ring

/-- **THEOREM 3 (SYMMETRIC `W_seq` DETAILED-BALANCE & ZERO-CIRCULATION OBSTRUCTION).**
On any finite state space `ι`:
1. **(a) Symmetric zero forward drive & zero circulation:** for any symmetric coupling matrix
   `W u v = W v u`, `antisymDrive W u v = 0` for all `u, v` and `cycleCirculation W c = 0` around
   EVERY finite cyclic sequence `c : Fin m → ι` (direct algebraic consequence of symmetry);
2. **(b) Detailed-balance reversible trap:** for symmetric `W`, whenever `p u = p v`,
   `detailedBalanceFlux W p u v = 0`, and under uniform occupancy `p ≡ p₀`, total outgoing flux
   `∑ v, detailedBalanceFlux W p u v = 0` at every state `u`;
3. **(c1) Constructive directed acyclic chain (`m ≥ 2`):** for any injective `a : Fin m → ι`
   and `w > 0`, `directedChainCoupling a w` achieves strictly `+w` forward drive on every hop
   (zero reverse weight) and total forward drive `(m - 1) * w > 0`;
4. **(c2) Constructive directed cyclic chain (`m ≥ 3`):** for any injective `c : Fin m → ι`
   and `w > 0`, `directedCycleCoupling c w` achieves strictly `+w` forward drive at every hop
   (zero reverse weight), total cycle circulation `m * w > 0`, and strictly positive uniform
   occupancy net flux `w * p₀ > 0` at every hop.

Note on Part B: `productCoupling` in Part B is itself symmetric (so (a)–(b) apply verbatim to it);
Theorem 3 therefore obstructs only directed sequence order encoded in `W`'s antisymmetry under
equal occupancy, whereas Part B encodes causal order via the stage index `Fin (K + 1)` and
terminal-stage source placement. -/
theorem symmetric_wseq_detailed_balance_obstruction {ι : Type*} [Fintype ι] [DecidableEq ι] :
    (∀ (W : ι → ι → ℝ), (∀ u v, W u v = W v u) →
      (∀ u v, antisymDrive W u v = 0) ∧
      (∀ {m : ℕ} [NeZero m] (c : Fin m → ι), cycleCirculation W c = 0) ∧
      (∀ (p : ι → ℝ) (u v : ι), p u = p v → detailedBalanceFlux W p u v = 0) ∧
      (∀ (p₀ : ℝ) (u : ι), ∑ v : ι, detailedBalanceFlux W (fun _ => p₀) u v = 0)) ∧
    (∀ {m : ℕ}, 2 ≤ m → ∀ (a : Fin m → ι), Function.Injective a → ∀ {w : ℝ}, 0 < w →
      let Wc := directedChainCoupling a w
      (∀ j : Fin (m - 1),
        Wc (a ⟨j.1 + 1, by omega⟩) (a ⟨j.1, by omega⟩) = w ∧
        Wc (a ⟨j.1, by omega⟩) (a ⟨j.1 + 1, by omega⟩) = 0 ∧
        antisymDrive Wc (a ⟨j.1, by omega⟩) (a ⟨j.1 + 1, by omega⟩) = w) ∧
      (∑ j : Fin (m - 1), antisymDrive Wc (a ⟨j.1, by omega⟩) (a ⟨j.1 + 1, by omega⟩)
        = ((m - 1 : ℕ) : ℝ) * w) ∧
      0 < ∑ j : Fin (m - 1), antisymDrive Wc (a ⟨j.1, by omega⟩) (a ⟨j.1 + 1, by omega⟩)) ∧
    (∀ {m : ℕ} [NeZero m], 3 ≤ m → ∀ (c : Fin m → ι), Function.Injective c → ∀ {w : ℝ}, 0 < w →
      let Wk := directedCycleCoupling c w
      (∀ k : Fin m,
        Wk (c (cycSucc k)) (c k) = w ∧
        Wk (c k) (c (cycSucc k)) = 0 ∧
        antisymDrive Wk (c k) (c (cycSucc k)) = w) ∧
      cycleCirculation Wk c = (m : ℝ) * w ∧
      0 < cycleCirculation Wk c ∧
      (∀ {p₀ : ℝ}, 0 < p₀ → ∀ k : Fin m,
        detailedBalanceFlux Wk (fun _ => p₀) (c k) (c (cycSucc k)) = w * p₀ ∧
        0 < detailedBalanceFlux Wk (fun _ => p₀) (c k) (c (cycSucc k)))) := by
  refine ⟨fun W hsym => ?_, fun {m} hm a ha {w} hw => ?_, fun {m} _ hm c hc {w} hw => ?_⟩
  · have hJ : ∀ u v, antisymDrive W u v = 0 := fun u v => by
      unfold antisymDrive; rw [hsym v u, sub_self]
    have hcyc : ∀ {m : ℕ} [NeZero m] (c : Fin m → ι), cycleCirculation W c = 0 := by
      intro m _ c
      unfold cycleCirculation
      exact Finset.sum_eq_zero fun k _ => hJ _ _
    have hdb : ∀ (p : ι → ℝ) (u v : ι), p u = p v → detailedBalanceFlux W p u v = 0 := by
      intro p u v hp
      unfold detailedBalanceFlux
      rw [hsym v u, hp, sub_self]
    have hout : ∀ (p₀ : ℝ) (u : ι), ∑ v : ι, detailedBalanceFlux W (fun _ => p₀) u v = 0 := by
      intro p₀ u
      exact Finset.sum_eq_zero fun v _ => hdb (fun _ => p₀) u v rfl
    exact ⟨hJ, hcyc, hdb, hout⟩
  · dsimp only
    have hhop : ∀ j : Fin (m - 1),
        directedChainCoupling a w (a ⟨j.1 + 1, by omega⟩) (a ⟨j.1, by omega⟩) = w ∧
        directedChainCoupling a w (a ⟨j.1, by omega⟩) (a ⟨j.1 + 1, by omega⟩) = 0 ∧
        antisymDrive (directedChainCoupling a w) (a ⟨j.1, by omega⟩) (a ⟨j.1 + 1, by omega⟩) = w := by
      intro j
      have hfwd : directedChainCoupling a w (a ⟨j.1 + 1, by omega⟩) (a ⟨j.1, by omega⟩) = w := by
        unfold directedChainCoupling
        exact if_pos ⟨j, rfl, rfl⟩
      have hrev : directedChainCoupling a w (a ⟨j.1, by omega⟩) (a ⟨j.1 + 1, by omega⟩) = 0 := by
        unfold directedChainCoupling
        refine if_neg ?_
        rintro ⟨i, hi1, hi2⟩
        have h1 := congrArg Fin.val (ha hi1)
        have h2 := congrArg Fin.val (ha hi2)
        dsimp only at h1 h2
        omega
      refine ⟨hfwd, hrev, ?_⟩
      unfold antisymDrive
      rw [hfwd, hrev, sub_zero]
    have hsum : ∑ j : Fin (m - 1),
        antisymDrive (directedChainCoupling a w) (a ⟨j.1, by omega⟩) (a ⟨j.1 + 1, by omega⟩)
        = ((m - 1 : ℕ) : ℝ) * w := by
      calc ∑ j : Fin (m - 1),
            antisymDrive (directedChainCoupling a w) (a ⟨j.1, by omega⟩) (a ⟨j.1 + 1, by omega⟩)
          = ∑ _j : Fin (m - 1), w := Finset.sum_congr rfl fun j _ => (hhop j).2.2
        _ = ((m - 1 : ℕ) : ℝ) * w := by simp [Finset.sum_const]
    have hm1_pos : (0 : ℝ) < ((m - 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : 0 < m - 1)
    exact ⟨hhop, hsum, by rw [hsum]; exact mul_pos hm1_pos hw⟩
  · dsimp only
    have hhop : ∀ k : Fin m,
        directedCycleCoupling c w (c (cycSucc k)) (c k) = w ∧
        directedCycleCoupling c w (c k) (c (cycSucc k)) = 0 ∧
        antisymDrive (directedCycleCoupling c w) (c k) (c (cycSucc k)) = w := by
      intro k
      have hfwd : directedCycleCoupling c w (c (cycSucc k)) (c k) = w := by
        unfold directedCycleCoupling
        exact if_pos ⟨k, rfl, rfl⟩
      have hrev : directedCycleCoupling c w (c k) (c (cycSucc k)) = 0 := by
        unfold directedCycleCoupling
        refine if_neg ?_
        rintro ⟨j, hj1, hj2⟩
        have h1 := congrArg Fin.val (hc hj1)
        have h2 := congrArg Fin.val (hc hj2)
        simp only [cycSucc] at h1 h2
        have hlt_k : k.1 < m := k.2
        have hlt_j : j.1 < m := j.2
        have hmod1 : (k.1 + 1) % m = if k.1 + 1 < m then k.1 + 1 else 0 := by
          split_ifs with h
          · exact Nat.mod_eq_of_lt h
          · have : k.1 + 1 = m := by omega
            rw [this, Nat.mod_self]
        have hmod2 : (j.1 + 1) % m = if j.1 + 1 < m then j.1 + 1 else 0 := by
          split_ifs with h
          · exact Nat.mod_eq_of_lt h
          · have : j.1 + 1 = m := by omega
            rw [this, Nat.mod_self]
        rw [hmod1] at h1
        rw [hmod2] at h2
        split_ifs at h1 h2 <;> omega
      refine ⟨hfwd, hrev, ?_⟩
      unfold antisymDrive
      rw [hfwd, hrev, sub_zero]
    have hcirc : cycleCirculation (directedCycleCoupling c w) c = (m : ℝ) * w := by
      unfold cycleCirculation
      calc ∑ k : Fin m, antisymDrive (directedCycleCoupling c w) (c k) (c (cycSucc k))
          = ∑ _k : Fin m, w := Finset.sum_congr rfl fun k _ => (hhop k).2.2
        _ = (m : ℝ) * w := by simp [Finset.sum_const]
    have hm_pos : (0 : ℝ) < (m : ℝ) := by exact_mod_cast (by omega : 0 < m)
    refine ⟨hhop, hcirc, by rw [hcirc]; exact mul_pos hm_pos hw, fun {p₀} hp₀ k => ?_⟩
    have hdb : detailedBalanceFlux (directedCycleCoupling c w) (fun _ => p₀)
        (c k) (c (cycSucc k)) = w * p₀ := by
      unfold detailedBalanceFlux
      rw [(hhop k).1, (hhop k).2.1]
      ring
    exact ⟨hdb, by rw [hdb]; exact mul_pos hw hp₀⟩

end SymmetricWSeqObstruction

/-! ## Theorem 4: Decoupled Max-Peak Bridge Misleads on Relocation -/

section DecoupledBridgeFailure

/-- Clean open-goal source on the 3-site corridor `0 (Key) -- 1 (Start) -- 2 (Open Goal)`:
amplitude `a` at site `2`, `0` elsewhere. -/
def cleanRelocSource (a : ℝ) : Fin 3 → ℝ :=
  fun i => if i = 2 then a else 0

/-- Stale decoupled bridge injection at Key site `0`: amplitude `b` at site `0`, `0` elsewhere. -/
def fakeBridgeSource (b : ℝ) : Fin 3 → ℝ :=
  fun i => if i = 0 then b else 0

/-- Polluted source combining the true open goal `a` at `2` with the stale bridge `b` at `0`. -/
def pollutedRelocSource (a b : ℝ) : Fin 3 → ℝ :=
  cleanRelocSource a + fakeBridgeSource b

lemma corridor2_laplacian_eqs (D κ : ℝ) (ψ : Fin 3 → ℝ) :
    screenedLaplacian (corridorCoupling 2) D (fun _ => κ) ψ 0 = D * (ψ 0 - ψ 1) + κ * ψ 0 ∧
    screenedLaplacian (corridorCoupling 2) D (fun _ => κ) ψ 1 =
      D * ((ψ 1 - ψ 0) + (ψ 1 - ψ 2)) + κ * ψ 1 ∧
    screenedLaplacian (corridorCoupling 2) D (fun _ => κ) ψ 2 = D * (ψ 2 - ψ 1) + κ * ψ 2 := by
  refine ⟨?_, ?_, ?_⟩ <;>
  · unfold screenedLaplacian
    rw [Fin.sum_univ_three]
    simp [corridorCoupling]

/-- **THEOREM 4 (DECOUPLED MAX-PEAK BRIDGE MISLEADS ON GOAL RELOCATION).**
On the 3-site connected corridor `0 (Key) -- 1 (Start) -- 2 (Relocated Open Goal)` with
unit nearest-neighbor conductance `corridorCoupling 2`, `D > 0`, uniform `κ > 0`, open-goal
source `a > 0`, and a decoupled static bridge injecting `b > a` at Key `0`:
1. Both clean (`cleanRelocSource a`) and polluted (`pollutedRelocSource a b`) equilibria exist
   uniquely;
2. Under the clean source `S_true`, `0 < ψ_true 0 < ψ_true 1 < ψ_true 2`, and the gradient at
   Start `1` points strictly toward the open Goal `2` (`bondFlux 1 0 < 0 < bondFlux 1 2`);
3. Under the polluted source `S_true + S_fake` with `b > a`:
   - `ψ_bad 0 - ψ_bad 2 = (b - a) / (D + κ) > 0`, `ψ_bad 2 < ψ_bad 0`, and `ψ_bad 1 < ψ_bad 0`,
     so the Start–Key flux changes sign to strictly positive (`0 < bondFlux 1 0`) and the
     steepest-ascent neighbor at Start `1` flips from open Goal `2` to Key `0`
     (`bondFlux 1 2 < bondFlux 1 0`);
   - Exact Start–Goal sign-reversal threshold:
     `(D + κ) * (3 * D + κ) * (ψ_bad 2 - ψ_bad 1) = a * (2 * D + κ) - D * b`, so true sign
     reversal of the Start–Goal bond (`bondFlux 1 2 < 0`) occurs iff `a * (2 + κ / D) < b`
     (while for `a < b ≤ a * (2 + κ / D)`, `bondFlux 1 2 ≥ 0` remains non-negative yet strictly
     dominated by `bondFlux 1 0`). -/
theorem decoupled_maxpeak_bridge_misleads_on_relocation {D κ a b : ℝ}
    (hD : 0 < D) (hκ : 0 < κ) (ha : 0 < a) (hab : a < b) :
    (∃! ψ : Fin 3 → ℝ,
      screenedLaplacian (corridorCoupling 2) D (fun _ => κ) ψ = cleanRelocSource a) ∧
    (∃! ψ : Fin 3 → ℝ,
      screenedLaplacian (corridorCoupling 2) D (fun _ => κ) ψ = pollutedRelocSource a b) ∧
    (∀ ψ_true : Fin 3 → ℝ,
      screenedLaplacian (corridorCoupling 2) D (fun _ => κ) ψ_true = cleanRelocSource a →
      0 < ψ_true 0 ∧ ψ_true 0 < ψ_true 1 ∧ ψ_true 1 < ψ_true 2 ∧
      bondFlux (corridorCoupling 2) ψ_true 1 0 < 0 ∧
      0 < bondFlux (corridorCoupling 2) ψ_true 1 2) ∧
    (∀ ψ_bad : Fin 3 → ℝ,
      screenedLaplacian (corridorCoupling 2) D (fun _ => κ) ψ_bad = pollutedRelocSource a b →
      0 < ψ_bad 0 ∧ 0 < ψ_bad 1 ∧ 0 < ψ_bad 2 ∧
      ψ_bad 0 - ψ_bad 2 = (b - a) / (D + κ) ∧
      ψ_bad 2 < ψ_bad 0 ∧ ψ_bad 1 < ψ_bad 0 ∧
      0 < bondFlux (corridorCoupling 2) ψ_bad 1 0 ∧
      bondFlux (corridorCoupling 2) ψ_bad 1 2 < bondFlux (corridorCoupling 2) ψ_bad 1 0 ∧
      (D + κ) * (3 * D + κ) * (ψ_bad 2 - ψ_bad 1) = a * (2 * D + κ) - D * b ∧
      (bondFlux (corridorCoupling 2) ψ_bad 1 2 < 0 ↔ a * (2 + κ / D) < b)) := by
  have hbij := (screenedLaplacian_bijective (corridorCoupling 2) (corridorCoupling_symm 2)
    (le_of_lt hD) (fun _ => κ) (fun _ => hκ)).2
  refine ⟨hbij (cleanRelocSource a), hbij (pollutedRelocSource a b),
    fun ψ_true hsol => ?_, fun ψ_bad hsol => ?_⟩
  · have hclean_eq : cleanRelocSource a = corridorGoalSource 2 a := by
      ext i; unfold cleanRelocSource corridorGoalSource; rfl
    rw [hclean_eq] at hsol
    have hp := (corridor_screening_exponential_attenuation hD hκ ha).2.1 2 ψ_true hsol
    have h0_pos : 0 < ψ_true 0 := hp.1 0
    have h01 : ψ_true 0 < ψ_true 1 := (hp.2.2.1 0 (by decide)).2
    have h12 : ψ_true 1 < ψ_true 2 := (hp.2.2.1 1 (by decide)).2
    have hflux10 : bondFlux (corridorCoupling 2) ψ_true 1 0 = ψ_true 0 - ψ_true 1 := by
      simp [bondFlux, corridorCoupling]
    have hflux12 : bondFlux (corridorCoupling 2) ψ_true 1 2 = ψ_true 2 - ψ_true 1 := by
      simp [bondFlux, corridorCoupling]
    exact ⟨h0_pos, h01, h12, by linarith, by linarith⟩
  · have hS_nn : ∀ i : Fin 3, 0 ≤ pollutedRelocSource a b i := by
      intro i; fin_cases i <;> simp [pollutedRelocSource, cleanRelocSource, fakeBridgeSource] <;>
        linarith
    have hS_last : 0 < pollutedRelocSource a b (Fin.last 2) := by
      simp [pollutedRelocSource, cleanRelocSource, fakeBridgeSource, ha]
    have hpos : ∀ i : Fin 3, 0 < ψ_bad i := fun i =>
      strict_positivity_on_connected_component (corridorCoupling 2) (corridorCoupling_symm 2)
        hD (fun _ => κ) (pollutedRelocSource a b) ψ_bad (fun _ => hκ) hS_nn hsol hS_last
        (corridorCoupling_reach_from_last 2 i)
    have ⟨heq0', heq1', heq2'⟩ := corridor2_laplacian_eqs D κ ψ_bad
    have h0 : D * (ψ_bad 0 - ψ_bad 1) + κ * ψ_bad 0 = b := by
      have h := congrFun hsol 0
      rw [heq0'] at h
      simpa [pollutedRelocSource, cleanRelocSource, fakeBridgeSource] using h
    have h1 : D * ((ψ_bad 1 - ψ_bad 0) + (ψ_bad 1 - ψ_bad 2)) + κ * ψ_bad 1 = 0 := by
      have h := congrFun hsol 1
      rw [heq1'] at h
      simpa [pollutedRelocSource, cleanRelocSource, fakeBridgeSource] using h
    have h2 : D * (ψ_bad 2 - ψ_bad 1) + κ * ψ_bad 2 = a := by
      have h := congrFun hsol 2
      rw [heq2'] at h
      simpa [pollutedRelocSource, cleanRelocSource, fakeBridgeSource] using h
    have hDκ_pos : 0 < D + κ := by linarith
    have hdiff : ψ_bad 0 - ψ_bad 2 = (b - a) / (D + κ) := by
      rw [eq_div_iff hDκ_pos.ne']
      linarith
    have h2_lt_0 : ψ_bad 2 < ψ_bad 0 := by
      have hgap : 0 < (b - a) / (D + κ) := div_pos (by linarith) hDκ_pos
      linarith
    have h1_lt_0 : ψ_bad 1 < ψ_bad 0 := by
      have h0_pos := hpos 0
      have hmul : (2 * D + κ) * ψ_bad 1 < (2 * D + κ) * ψ_bad 0 := by
        nlinarith [h1, h2_lt_0, hD, hκ, h0_pos]
      nlinarith
    have hflux10 : bondFlux (corridorCoupling 2) ψ_bad 1 0 = ψ_bad 0 - ψ_bad 1 := by
      simp [bondFlux, corridorCoupling]
    have hflux12 : bondFlux (corridorCoupling 2) ψ_bad 1 2 = ψ_bad 2 - ψ_bad 1 := by
      simp [bondFlux, corridorCoupling]
    have hsg_id : (D + κ) * (3 * D + κ) * (ψ_bad 2 - ψ_bad 1) = a * (2 * D + κ) - D * b := by
      have hsum02 : (D + κ) * (ψ_bad 0 + ψ_bad 2) - 2 * D * ψ_bad 1 = a + b := by linarith
      have hmid : D * (ψ_bad 0 + ψ_bad 2) = (2 * D + κ) * ψ_bad 1 := by linarith
      have hψ1 : κ * (3 * D + κ) * ψ_bad 1 = D * (a + b) := by
        linear_combination D * hsum02 - (D + κ) * hmid
      linear_combination (3 * D + κ) * h2 - hψ1
    have hsg_iff : bondFlux (corridorCoupling 2) ψ_bad 1 2 < 0 ↔ a * (2 + κ / D) < b := by
      rw [hflux12]
      have hden_pos : 0 < (D + κ) * (3 * D + κ) := mul_pos hDκ_pos (by linarith)
      have h1_iff : ψ_bad 2 - ψ_bad 1 < 0 ↔ (D + κ) * (3 * D + κ) * (ψ_bad 2 - ψ_bad 1) < 0 :=
        ⟨fun h => mul_neg_of_pos_of_neg hden_pos h,
         fun h => neg_of_mul_neg_right h (le_of_lt hden_pos)⟩
      rw [h1_iff, hsg_id]
      have hmul_eq : D * (a * (2 + κ / D)) = a * (2 * D + κ) := by
        field_simp [hD.ne']
      constructor
      · intro hlt
        have hDb : D * (a * (2 + κ / D)) < D * b := by linarith
        exact (mul_lt_mul_iff_right₀ hD).mp hDb
      · intro hlt
        have hDb : D * (a * (2 + κ / D)) < D * b := mul_lt_mul_of_pos_left hlt hD
        linarith
    exact ⟨hpos 0, hpos 1, hpos 2, hdiff, h2_lt_0, h1_lt_0,
      by linarith, by linarith, hsg_id, hsg_iff⟩

end DecoupledBridgeFailure

/-! ============================================================================
    PART B — COUPLED MULTI-SHEET PRODUCT-GRAPH SCREENED LAPLACIAN
    (ORDERING & TOPOLOGY UNDER NOISELESS ASCENT)
    ============================================================================ -/

/-! ## Theorem 5: Coupled Multi-Stage Product-Graph Screened Laplacian Well-Posedness -/

section ProductGraphLaplacian

/-- Symmetric inter-stage portal conductance between stages `s₁` and `s₂` at spatial site `u`:
non-zero ONLY when `{s₁, s₂} = {k.castSucc, k.succ}` and `u = keyOf k`, taking value `γ k`. -/
def portalWeight {ι : Type*} [DecidableEq ι] {K : ℕ}
    (keyOf : Fin K → ι) (γ : Fin K → NNReal) (u : ι) (s₁ s₂ : Fin (K + 1)) : NNReal :=
  if h1 : s₁.1 + 1 = s₂.1 then
    if u = keyOf ⟨s₁.1, by omega⟩ then γ ⟨s₁.1, by omega⟩ else 0
  else if h2 : s₂.1 + 1 = s₁.1 then
    if u = keyOf ⟨s₂.1, by omega⟩ then γ ⟨s₂.1, by omega⟩ else 0
  else 0

/-- **COUPLED MULTI-STAGE PRODUCT-GRAPH CONDUCTANCE** on `ι × Fin (K + 1)`:
within each stage `s : Fin (K + 1)`, bonds follow the spatial conductance `g s`; across
adjacent stages `k ↔ k + 1`, a symmetric portal bond `γ k` connects
`(keyOf k, k.castSucc) ↔ (keyOf k, k.succ)` and vanishes everywhere else. -/
def productCoupling {ι : Type*} [DecidableEq ι] {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (keyOf : Fin K → ι) (γ : Fin K → NNReal) :
    Coupling (ι × Fin (K + 1)) :=
  fun x y =>
    if x.2 = y.2 then g x.2 x.1 y.1
    else if x.1 = y.1 then portalWeight keyOf γ x.1 x.2 y.2
    else 0

lemma portalWeight_symm {ι : Type*} [DecidableEq ι] {K : ℕ}
    (keyOf : Fin K → ι) (γ : Fin K → NNReal) (u : ι) (s₁ s₂ : Fin (K + 1)) :
    portalWeight keyOf γ u s₁ s₂ = portalWeight keyOf γ u s₂ s₁ := by
  unfold portalWeight
  by_cases h1 : s₁.1 + 1 = s₂.1
  · have h2 : ¬ (s₂.1 + 1 = s₁.1) := by omega
    simp [h1, h2]
  · by_cases h2 : s₂.1 + 1 = s₁.1
    · simp [h1, h2]
    · simp [h1, h2]

lemma portalWeight_self {ι : Type*} [DecidableEq ι] {K : ℕ}
    (keyOf : Fin K → ι) (γ : Fin K → NNReal) (u : ι) (s : Fin (K + 1)) :
    portalWeight keyOf γ u s s = 0 := by
  simp [portalWeight]

lemma productCoupling_symm {ι : Type*} [DecidableEq ι] {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (hg : ∀ s u v, g s u v = g s v u)
    (keyOf : Fin K → ι) (γ : Fin K → NNReal) (x y : ι × Fin (K + 1)) :
    productCoupling g keyOf γ x y = productCoupling g keyOf γ y x := by
  unfold productCoupling
  by_cases hs : x.2 = y.2
  · rw [if_pos hs, if_pos hs.symm, ← hs, hg]
  · rw [if_neg hs, if_neg (Ne.symm hs)]
    by_cases hu : x.1 = y.1
    · rw [if_pos hu, if_pos hu.symm, ← hu, portalWeight_symm]
    · rw [if_neg hu, if_neg (Ne.symm hu)]

lemma productCoupling_same_sheet {ι : Type*} [DecidableEq ι] {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (keyOf : Fin K → ι) (γ : Fin K → NNReal)
    (s : Fin (K + 1)) (u v : ι) :
    productCoupling g keyOf γ (u, s) (v, s) = g s u v := by
  simp [productCoupling]

lemma productCoupling_portal_fwd {ι : Type*} [DecidableEq ι] {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (keyOf : Fin K → ι) (γ : Fin K → NNReal) (k : Fin K) :
    productCoupling g keyOf γ (keyOf k, k.castSucc) (keyOf k, k.succ) = γ k := by
  have hne : k.castSucc ≠ k.succ := by
    intro h; have hv := congrArg Fin.val h; simp at hv
  simp [productCoupling, portalWeight, hne]

lemma productCoupling_portal_rev {ι : Type*} [DecidableEq ι] {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (keyOf : Fin K → ι) (γ : Fin K → NNReal) (k : Fin K) :
    productCoupling g keyOf γ (keyOf k, k.succ) (keyOf k, k.castSucc) = γ k := by
  have hne : k.succ ≠ k.castSucc := by
    intro h; have hv := congrArg Fin.val h; simp at hv
  have hnot : ¬ (k.succ.1 + 1 = k.castSucc.1) := by simp; omega
  have hyes : k.castSucc.1 + 1 = k.succ.1 := by simp
  unfold productCoupling portalWeight
  rw [if_neg hne, if_pos rfl, dif_neg hnot, dif_pos hyes]
  simp

/-- Kernel-checked corollary of Theorem 3(a): whenever `g` is symmetric, the `ℝ`-coerced
`productCoupling g keyOf γ` has identically zero antisymmetric forward drive (confirming that
Part B encodes causal order via stage index and terminal source placement, not asymmetric weights). -/
lemma productCoupling_antisymDrive_zero {ι : Type*} [Fintype ι] [DecidableEq ι] {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (hg : ∀ s u v, g s u v = g s v u)
    (keyOf : Fin K → ι) (γ : Fin K → NNReal) (x y : ι × Fin (K + 1)) :
    antisymDrive (fun u v => (productCoupling g keyOf γ u v : ℝ)) x y = 0 :=
  ((symmetric_wseq_detailed_balance_obstruction (ι := ι × Fin (K + 1))).1
    (fun u v => (productCoupling g keyOf γ u v : ℝ))
    (fun u v => congrArg NNReal.toReal (productCoupling_symm g hg keyOf γ u v))).1 x y

/-- Vertex-degree upper bound on the coupled multi-stage product graph:
each vertex `(u, s)` inherits its intra-stage degree plus at most two adjacent portal bonds
(`≤ vertexDeg (g s) u + 2 * γ_max`). -/
theorem vertexDeg_productCoupling_le {ι : Type*} [Fintype ι] [DecidableEq ι] {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (keyOf : Fin K → ι) (γ : Fin K → NNReal)
    {γ_max : ℝ} (hγ_nn : 0 ≤ γ_max) (hγ_le : ∀ k : Fin K, (γ k : ℝ) ≤ γ_max)
    (x : ι × Fin (K + 1)) :
    vertexDeg (productCoupling g keyOf γ) x ≤ vertexDeg (g x.2) x.1 + 2 * γ_max := by
  rcases x with ⟨u, s⟩
  unfold vertexDeg
  rw [Fintype.sum_prod_type_right]
  rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ s)]
  have hsame : ∑ v : ι, (productCoupling g keyOf γ (u, s) (v, s) : ℝ) =
      ∑ v : ι, (g s u v : ℝ) := by
    refine Finset.sum_congr rfl fun v _ => by simp [productCoupling]
  have hdiff : ∑ t ∈ Finset.univ.erase s, ∑ v : ι, (productCoupling g keyOf γ (u, s) (v, t) : ℝ)
      = ∑ t ∈ Finset.univ.erase s, (portalWeight keyOf γ u s t : ℝ) := by
    refine Finset.sum_congr rfl fun t ht => ?_
    have hst : s ≠ t := (Finset.mem_erase.mp ht).1.symm
    rw [Finset.sum_eq_single u]
    · simp [productCoupling, hst]
    · intro v _ hvu
      simp [productCoupling, hst, Ne.symm hvu]
    · intro h; exact absurd (Finset.mem_univ u) h
  have hportal_le : ∀ t : Fin (K + 1), (portalWeight keyOf γ u s t : ℝ) ≤ γ_max := by
    intro t
    unfold portalWeight
    split_ifs with h1 h1u h2 h2u
    · exact hγ_le ⟨s.1, by omega⟩
    · exact hγ_nn
    · exact hγ_le ⟨t.1, by omega⟩
    · exact hγ_nn
    · exact hγ_nn
  have hsplit : ∑ t ∈ Finset.univ.erase s, (portalWeight keyOf γ u s t : ℝ)
      ≤ (∑ t : Fin (K + 1), if s.1 + 1 = t.1 then (portalWeight keyOf γ u s t : ℝ) else 0)
        + (∑ t : Fin (K + 1), if t.1 + 1 = s.1 then (portalWeight keyOf γ u s t : ℝ) else 0) := by
    have hall : ∑ t ∈ Finset.univ.erase s, (portalWeight keyOf γ u s t : ℝ)
        ≤ ∑ t : Fin (K + 1), (portalWeight keyOf γ u s t : ℝ) :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.erase_subset s Finset.univ)
        (fun t _ _ => NNReal.coe_nonneg _)
    have hsum_eq : ∑ t : Fin (K + 1), (portalWeight keyOf γ u s t : ℝ)
        = (∑ t : Fin (K + 1), if s.1 + 1 = t.1 then (portalWeight keyOf γ u s t : ℝ) else 0)
          + (∑ t : Fin (K + 1), if t.1 + 1 = s.1 then (portalWeight keyOf γ u s t : ℝ) else 0) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun t _ => ?_
      by_cases h1 : s.1 + 1 = t.1
      · have h2 : ¬ (t.1 + 1 = s.1) := by omega
        simp [h1, h2]
      · by_cases h2 : t.1 + 1 = s.1
        · simp [h1, h2]
        · simp [portalWeight, h1, h2]
    linarith
  have hup : (∑ t : Fin (K + 1), if s.1 + 1 = t.1 then (portalWeight keyOf γ u s t : ℝ) else 0)
      ≤ γ_max := by
    by_cases h : s.1 + 1 < K + 1
    · rw [Finset.sum_eq_single (⟨s.1 + 1, h⟩ : Fin (K + 1))]
      · simp [hportal_le]
      · intro t _ ht
        have hne : s.1 + 1 ≠ t.1 := fun heq => ht (Fin.ext heq.symm)
        simp [hne]
      · intro hm; exact absurd (Finset.mem_univ _) hm
    · have hzero : ∑ t : Fin (K + 1),
          (if s.1 + 1 = t.1 then (portalWeight keyOf γ u s t : ℝ) else 0) = 0 := by
        refine Finset.sum_eq_zero fun t _ => ?_
        have hne : s.1 + 1 ≠ t.1 := by omega
        simp [hne]
      linarith
  have hdn : (∑ t : Fin (K + 1), if t.1 + 1 = s.1 then (portalWeight keyOf γ u s t : ℝ) else 0)
      ≤ γ_max := by
    by_cases h : 0 < s.1
    · rw [Finset.sum_eq_single (⟨s.1 - 1, by omega⟩ : Fin (K + 1))]
      · have heq : s.1 - 1 + 1 = s.1 := by omega
        simp [heq, hportal_le]
      · intro t _ ht
        have hne : t.1 + 1 ≠ s.1 := fun heq => ht (Fin.ext (show t.1 = s.1 - 1 by omega))
        simp [hne]
      · intro hm; exact absurd (Finset.mem_univ _) hm
    · have hzero : ∑ t : Fin (K + 1),
          (if t.1 + 1 = s.1 then (portalWeight keyOf γ u s t : ℝ) else 0) = 0 := by
        refine Finset.sum_eq_zero fun t _ => ?_
        have hne : t.1 + 1 ≠ s.1 := by omega
        simp [hne]
      linarith
  rw [hsame, hdiff]
  linarith

/-- **THEOREM 5 (COUPLED MULTI-STAGE PRODUCT-GRAPH SCREENED LAPLACIAN WELL-POSEDNESS).**
For symmetric intra-stage conductances `g : Fin (K + 1) → Coupling ι`, portal keys `keyOf`,
symmetric portal couplings `γ` bounded by `γ_max ≥ 0`, `D ≥ 0`, strictly positive screening
`κ > 0` capped by `κ_max`, and intra-stage degrees capped by `d_max`:
`G := productCoupling g keyOf γ` is a symmetric `Coupling (ι × Fin (K + 1))` (preserving zero
diagonal; a plain symmetric screened-Laplacian operator whose causal ordering comes from sheet
indexing and source placement in Theorem 6), proving symmetry and the product degree upper bound
`vertexDeg G x ≤ d_max + 2 * γ_max` and lifting five core results of
`SpatialConductanceNavigation`:
1. Positive-definite screened Laplacian quadratic form (`0 < ∑ x, h x * (L_κ h) x` for `h ≠ 0`);
2. Bijectivity & unique standing-wave equilibrium `∃! ψ*, L_κ ψ* = S`;
3. Strict global energy minimality (`E(ψ*) < E(ψ)` for every `ψ ≠ ψ*`);
4. M-matrix non-negativity (`0 ≤ S → 0 ≤ ψ*`);
5. Explicit Euler strict Lyapunov descent whenever `0 < dt`,
   `dt * (2 * D * (d_max + 2 * γ_max) + κ_max) < 2`, and `∇E ψ ≠ 0`. -/
theorem coupled_multisheet_causal_laplacian_wellposed {ι : Type*} [Fintype ι] [DecidableEq ι]
    {K : ℕ} (g : Fin (K + 1) → Coupling ι) (hg : ∀ s u v, g s u v = g s v u)
    (keyOf : Fin K → ι) (γ : Fin K → NNReal)
    {D d_max γ_max κ_max : ℝ} (hD : 0 ≤ D) (hγ_nn : 0 ≤ γ_max)
    (hd : ∀ s u, vertexDeg (g s) u ≤ d_max) (hγ_le : ∀ k : Fin K, (γ k : ℝ) ≤ γ_max)
    (κ : ι × Fin (K + 1) → ℝ) (hκ : ∀ x, 0 < κ x) (hκ_max : ∀ x, κ x ≤ κ_max) :
    let G := productCoupling g keyOf γ
    (∀ x y, G x y = G y x) ∧
    ((∀ s u, g s u u = 0) → ∀ x, G x x = 0) ∧
    (∀ h : ι × Fin (K + 1) → ℝ, h ≠ 0 → 0 < ∑ x, h x * screenedLaplacian G D κ h x) ∧
    (Function.Bijective (screenedLaplacian G D κ) ∧
      ∀ S, ∃! ψ, screenedLaplacian G D κ ψ = S) ∧
    (∀ S ψ_star, screenedLaplacian G D κ ψ_star = S →
      ∀ ψ, ψ ≠ ψ_star → screenedEnergy G D κ S ψ_star < screenedEnergy G D κ S ψ) ∧
    (∀ S ψ_star, (∀ x, 0 ≤ S x) → screenedLaplacian G D κ ψ_star = S →
      ∀ x, 0 ≤ ψ_star x) ∧
    (∀ x, vertexDeg G x ≤ d_max + 2 * γ_max) ∧
    (∀ S ψ dt, 0 < dt → dt * (2 * D * (d_max + 2 * γ_max) + κ_max) < 2 →
      energyGrad G D κ S ψ ≠ 0 →
      screenedEnergy G D κ S (eulerStep G D κ S dt ψ) < screenedEnergy G D κ S ψ) := by
  dsimp only
  set G := productCoupling g keyOf γ
  have hG_symm : ∀ x y, G x y = G y x := productCoupling_symm g hg keyOf γ
  have hG_diag : (∀ s u, g s u u = 0) → ∀ x, G x x = 0 := by
    intro h0 x
    simp [G, productCoupling, h0]
  have hdeg : ∀ x, vertexDeg G x ≤ d_max + 2 * γ_max := fun x =>
    le_trans (vertexDeg_productCoupling_le g keyOf γ hγ_nn hγ_le x) (by linarith [hd x.2 x.1])
  refine ⟨hG_symm, hG_diag,
    fun h hh => screenedLaplacian_quadform_posDef G hG_symm hD κ hκ h hh,
    screenedLaplacian_bijective G hG_symm hD κ hκ,
    fun S ψ_star hsol => (screenedPoisson_unique_global_min G hG_symm hD κ S ψ_star hκ hsol).2.1,
    fun S ψ_star hS hsol => m_matrix_nonneg_of_source_nonneg G hD κ S ψ_star hκ hS hsol,
    hdeg,
    fun S ψ dt hdt hcfl hne =>
      (explicit_euler_lyapunov_descent G hG_symm hD (le_of_lt hdt) κ S ψ hdeg hκ_max).2.2.1
        hdt hcfl hne⟩

end ProductGraphLaplacian

/-! ## Theorem 6: Multi-Stage Monotone Causal Chaining Through Zero-Reward Keys -/

section MultiStageNavigation

/-- Entry site of stage `s : Fin (K + 1)`: `u₀` on stage `0`, and `keyOf k` on stage `k + 1`. -/
def stageEntry {ι : Type*} {K : ℕ} (u₀ : ι) (keyOf : Fin K → ι) (s : Fin (K + 1)) : ι :=
  Fin.cases u₀ keyOf s

/-- Exit site of stage `s : Fin (K + 1)`: `keyOf k` on stage `k < K`, and `goal` on `Fin.last K`. -/
def stageExit {ι : Type*} {K : ℕ} (keyOf : Fin K → ι) (goal : ι) (s : Fin (K + 1)) : ι :=
  Fin.lastCases goal keyOf s

/-- Forward-causal strictly increasing step on the product manifold `ι × Fin (K + 1)`:
either a positive-conductance intra-sheet spatial step on the same stage `s`, OR a forward
portal transition `(keyOf k, k.castSucc) → (keyOf k, k.succ)` (never backward in stage!). -/
def causalAscentStep {ι : Type*} {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (keyOf : Fin K → ι) (ψ : ι × Fin (K + 1) → ℝ)
    (x y : ι × Fin (K + 1)) : Prop :=
  ψ x < ψ y ∧
  ((x.2 = y.2 ∧ 0 < (g x.2 x.1 y.1 : ℝ)) ∨
   (∃ k : Fin K, x = (keyOf k, k.castSucc) ∧ y = (keyOf k, k.succ)))

private lemma reflTransGen_symm {α : Type*} {r : α → α → Prop}
    (hsym : ∀ a b, r a b → r b a) {a b : α} (h : Relation.ReflTransGen r a b) :
    Relation.ReflTransGen r b a := by
  induction h with
  | refl => exact Relation.ReflTransGen.refl
  | tail _ hab ih => exact Relation.ReflTransGen.head (hsym _ _ hab) ih

private lemma lift_intra_reach {ι : Type*} [DecidableEq ι] {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (keyOf : Fin K → ι) (γ : Fin K → NNReal)
    (s : Fin (K + 1)) {a b : ι} (h : Relation.ReflTransGen (bondStep (g s)) a b) :
    Relation.ReflTransGen (bondStep (productCoupling g keyOf γ)) (a, s) (b, s) := by
  induction h with
  | refl => exact Relation.ReflTransGen.refl
  | tail _ hstep ih =>
    refine Relation.ReflTransGen.tail ih ?_
    unfold bondStep at hstep ⊢
    rwa [productCoupling_same_sheet]

private lemma product_reach_from_goal {ι : Type*} [DecidableEq ι] {K : ℕ}
    (g : Fin (K + 1) → Coupling ι) (hg : ∀ s u v, g s u v = g s v u)
    (keyOf : Fin K → ι) (γ : Fin K → NNReal) (hγ : ∀ k : Fin K, 0 < (γ k : ℝ))
    (u₀ goal : ι)
    (hreach : ∀ s : Fin (K + 1),
      Relation.ReflTransGen (bondStep (g s)) (stageEntry u₀ keyOf s) (stageExit keyOf goal s)) :
    (∀ s : Fin (K + 1),
      Relation.ReflTransGen (bondStep (productCoupling g keyOf γ))
        (goal, Fin.last K) (stageExit keyOf goal s, s) ∧
      Relation.ReflTransGen (bondStep (productCoupling g keyOf γ))
        (goal, Fin.last K) (stageEntry u₀ keyOf s, s)) := by
  set G := productCoupling g keyOf γ
  have hrev_intra : ∀ s : Fin (K + 1),
      Relation.ReflTransGen (bondStep G)
        (stageExit keyOf goal s, s) (stageEntry u₀ keyOf s, s) := by
    intro s
    have hsym : ∀ a b, bondStep (g s) a b → bondStep (g s) b a := fun a b hab => by
      unfold bondStep at hab ⊢; rwa [hg s b a]
    exact lift_intra_reach g keyOf γ s (reflTransGen_symm hsym (hreach s))
  have hdown : ∀ (d : ℕ) (hd : d ≤ K),
      Relation.ReflTransGen (bondStep G)
        (goal, Fin.last K) (stageExit keyOf goal ⟨K - d, by omega⟩, ⟨K - d, by omega⟩) := by
    intro d
    induction d with
    | zero =>
      intro _
      have heq : (⟨K - 0, by omega⟩ : Fin (K + 1)) = Fin.last K := by ext; simp
      rw [heq]
      simp only [stageExit, Fin.lastCases_last]
      exact Relation.ReflTransGen.refl
    | succ d ih =>
      intro hd
      let k : Fin K := ⟨K - (d + 1), by omega⟩
      have hsucc_eq : k.succ = ⟨K - d, by omega⟩ := by ext; simp [k]; omega
      have hcast_eq : k.castSucc = ⟨K - (d + 1), by omega⟩ := by ext; simp [k]
      have hprev_exit := ih (by omega)
      have hprev_entry := Relation.ReflTransGen.trans hprev_exit (hrev_intra ⟨K - d, by omega⟩)
      rw [← hsucc_eq] at hprev_entry
      simp only [stageEntry, Fin.cases_succ] at hprev_entry
      have hportal : bondStep G (keyOf k, k.succ) (keyOf k, k.castSucc) := by
        unfold bondStep G
        rw [productCoupling_portal_rev]
        exact hγ k
      have hreach_cast := Relation.ReflTransGen.tail hprev_entry hportal
      have hexit_k : stageExit keyOf goal k.castSucc = keyOf k := by
        simp [stageExit]
      rw [← hexit_k, hcast_eq] at hreach_cast
      exact hreach_cast
  intro s
  have heq : (⟨K - (K - s.1), by omega⟩ : Fin (K + 1)) = s := by ext; simp; omega
  have hexit := hdown (K - s.1) (by omega)
  rw [heq] at hexit
  exact ⟨hexit, Relation.ReflTransGen.trans hexit (hrev_intra s)⟩

private lemma reflTransGen_to_fin_path {α : Type*} {r : α → α → Prop} {a b : α}
    (h : Relation.ReflTransGen r a b) :
    ∃ (m : ℕ) (p : Fin (m + 1) → α),
      p 0 = a ∧ p (Fin.last m) = b ∧
      ∀ i : Fin m, r (p i.castSucc) (p i.succ) := by
  induction h with
  | refl =>
    exact ⟨0, fun _ => a, rfl, rfl, fun i => Fin.elim0 i⟩
  | @tail c d _ hcd ih =>
    obtain ⟨m, p, hp0, hplast, hsteps⟩ := ih
    let p' : Fin (m + 2) → α := fun t => if h : t.1 ≤ m then p ⟨t.1, by omega⟩ else d
    refine ⟨m + 1, p', ?_, ?_, ?_⟩
    · simp only [p', Fin.val_zero, Nat.zero_le, ↓reduceDIte]
      exact hp0
    · simp only [p', Fin.val_last, show ¬ (m + 1 ≤ m) by omega, ↓reduceDIte]
    · intro i
      by_cases hi : i.1 < m
      · have h1 : p' i.castSucc = p ⟨i.1, by omega⟩ := by
          simp only [p', Fin.val_castSucc, show i.1 ≤ m by omega, ↓reduceDIte]
        have h2 : p' i.succ = p ⟨i.1 + 1, by omega⟩ := by
          simp only [p', Fin.val_succ, show i.1 + 1 ≤ m by omega, ↓reduceDIte]
        rw [h1, h2]
        exact hsteps ⟨i.1, hi⟩
      · have him : i.1 = m := by omega
        have h1 : p' i.castSucc = c := by
          simp only [p', Fin.val_castSucc, show i.1 ≤ m by omega, ↓reduceDIte]
          have hlast : (⟨i.1, by omega⟩ : Fin (m + 1)) = Fin.last m := Fin.ext him
          rw [hlast, hplast]
        have h2 : p' i.succ = d := by
          simp only [p', Fin.val_succ, show ¬ (i.1 + 1 ≤ m) by omega, ↓reduceDIte]
        rw [h1, h2]
        exact hcd

/-- **THEOREM 6 (COUPLED MULTI-SHEET MULTI-STAGE MONOTONE CAUSAL CHAINING).**
On the `(K + 1)`-sheet coupled product graph `G = productCoupling g keyOf γ` with symmetric
two-way portals `γ k > 0`, `D > 0`, `κ > 0`, intra-stage reachability from `stageEntry s` to
`stageExit s` at every stage `s : Fin (K + 1)`, and a positive source ONLY at `(goal, Fin.last K)`
(strictly ZERO direct reward at every pre-terminal Key `(keyOf k, k.castSucc)`):
1. **(a) Strict arrival across all `K` stages:** `0 < ψ (u₀, 0)` and `0 < ψ (keyOf k, k.castSucc)`
   for every `k : Fin K` (sign-level positivity; inherits Theorem 2's screening attenuation in
   amplitude, see SCOPE);
2. **(b) Strict forward portal ascent & lower-sheet dominance:** for EVERY `k : Fin K`,
   `ψ (keyOf k, k.castSucc) < ψ (keyOf k, k.succ)` strictly AND `ψ x ≤ ψ (keyOf k, k.castSucc)`
   for every `x` on sheets `≤ k` (ruling out backward portal ascent everywhere);
3. **(c) Zero spurious interior maxima at positive non-goal states:** at EVERY non-goal state
   `(u, s) ≠ (goal, Fin.last K)` with `0 < ψ (u, s)`, EITHER there is a positively bonded
   same-sheet neighbor `v` with `ψ (u, s) < ψ (v, s)`, OR `s = k.castSucc` and `u = keyOf k`
   with `ψ (keyOf k, k.castSucc) < ψ (keyOf k, k.succ)`;
4. **(d) Existence of a forward-causal finite trajectory crossing ALL `K` zero-reward Keys in
   strictly increasing causal order:** every strictly increasing `G`-bond step is a
   `causalAscentStep`, and there exist `m`, `path : Fin (m + 1) → ι × Fin (K + 1)`, and a
   strictly increasing crossing-index map `cross : Fin K → Fin m` (`StrictMono cross`) such that
   `path 0 = (u₀, 0)`, `path (Fin.last m) = (goal, Fin.last K)`, every step is a
   `causalAscentStep`, and `path (cross k).castSucc = (keyOf k, k.castSucc)`,
   `path (cross k).succ = (keyOf k, k.succ)` for EVERY `k : Fin K`. -/
theorem coupled_multisheet_multistage_monotone_navigation {ι : Type*} [Fintype ι] [DecidableEq ι]
    {K : ℕ} (g : Fin (K + 1) → Coupling ι) (hg : ∀ s u v, g s u v = g s v u)
    (keyOf : Fin K → ι) (γ : Fin K → NNReal) (hγ : ∀ k : Fin K, 0 < (γ k : ℝ))
    {D : ℝ} (hD : 0 < D) (κ S ψ : ι × Fin (K + 1) → ℝ) (hκ : ∀ x, 0 < κ x)
    (u₀ goal : ι)
    (hS_goal : 0 < S (goal, Fin.last K))
    (hS_zero : ∀ x : ι × Fin (K + 1), x ≠ (goal, Fin.last K) → S x = 0)
    (hreach : ∀ s : Fin (K + 1),
      Relation.ReflTransGen (bondStep (g s)) (stageEntry u₀ keyOf s) (stageExit keyOf goal s))
    (hsol : screenedLaplacian (productCoupling g keyOf γ) D κ ψ = S) :
    let G := productCoupling g keyOf γ
    0 < ψ (u₀, 0) ∧
    (∀ k : Fin K,
      0 < ψ (keyOf k, k.castSucc) ∧
      ψ (keyOf k, k.castSucc) < ψ (keyOf k, k.succ) ∧
      ∀ x : ι × Fin (K + 1), x.2.1 ≤ k.1 → ψ x ≤ ψ (keyOf k, k.castSucc)) ∧
    (∀ x : ι × Fin (K + 1), x ≠ (goal, Fin.last K) → 0 < ψ x →
      (∃ v : ι, 0 < (g x.2 x.1 v : ℝ) ∧ ψ x < ψ (v, x.2)) ∨
      (∃ k : Fin K, x = (keyOf k, k.castSucc) ∧
        ψ (keyOf k, k.castSucc) < ψ (keyOf k, k.succ))) ∧
    (∀ x y : ι × Fin (K + 1), 0 < (G x y : ℝ) → ψ x < ψ y →
      causalAscentStep g keyOf ψ x y) ∧
    (∃ (m : ℕ) (path : Fin (m + 1) → ι × Fin (K + 1)) (cross : Fin K → Fin m),
      path 0 = (u₀, 0) ∧
      path (Fin.last m) = (goal, Fin.last K) ∧
      (∀ i : Fin m, causalAscentStep g keyOf ψ (path i.castSucc) (path i.succ)) ∧
      StrictMono cross ∧
      (∀ k : Fin K,
        path (cross k).castSucc = (keyOf k, k.castSucc) ∧
        path (cross k).succ = (keyOf k, k.succ))) := by
  dsimp only
  set G := productCoupling g keyOf γ
  have hG_symm : ∀ x y, G x y = G y x := productCoupling_symm g hg keyOf γ
  have hS_nn : ∀ x, 0 ≤ S x := by
    intro x
    by_cases hx : x = (goal, Fin.last K)
    · rw [hx]; exact le_of_lt hS_goal
    · rw [hS_zero x hx]
  have hprod_reach := product_reach_from_goal g hg keyOf γ hγ u₀ goal hreach
  have hu₀_pos : 0 < ψ (u₀, 0) := by
    have h0 := (hprod_reach 0).2
    simp only [stageEntry, Fin.cases_zero] at h0
    exact strict_positivity_on_connected_component G hG_symm hD κ S ψ hκ hS_nn hsol hS_goal h0
  have hkey_pos : ∀ k : Fin K, 0 < ψ (keyOf k, k.castSucc) := by
    intro k
    have hk := (hprod_reach k.castSucc).1
    simp only [stageExit, Fin.lastCases_castSucc] at hk
    exact strict_positivity_on_connected_component G hG_symm hD κ S ψ hκ hS_nn hsol hS_goal hk
  -- Key lower-sheet maximum principle: for every k : Fin K, (keyOf k, k.castSucc) maximizes ψ on
  -- all sheets ≤ k and strictly climbs across portal k to (keyOf k, k.succ).
  have hportal_ascent : ∀ k : Fin K,
      ψ (keyOf k, k.castSucc) < ψ (keyOf k, k.succ) ∧
      ∀ x : ι × Fin (K + 1), x.2.1 ≤ k.1 → ψ x ≤ ψ (keyOf k, k.castSucc) := by
    intro k
    let Low : Finset (ι × Fin (K + 1)) := Finset.univ.filter (fun x => x.2.1 ≤ k.1)
    have hk_mem : (keyOf k, k.castSucc) ∈ Low := by
      simp [Low]
    obtain ⟨x_max, hx_mem, hx_max⟩ := Finset.exists_max_image Low ψ ⟨_, hk_mem⟩
    have hx_le_k : x_max.2.1 ≤ k.1 := (Finset.mem_filter.mp hx_mem).2
    have hx_pos : 0 < ψ x_max := lt_of_lt_of_le (hkey_pos k) (hx_max _ hk_mem)
    have hx_ne_goal : x_max ≠ (goal, Fin.last K) := by
      intro h
      have hv := congrArg (fun p : ι × Fin (K + 1) => p.2.1) h
      simp only [Fin.val_last] at hv
      omega
    have hSx : S x_max = 0 := hS_zero x_max hx_ne_goal
    have heq : D * ∑ y : ι × Fin (K + 1), (G x_max y : ℝ) * (ψ x_max - ψ y) +
        κ x_max * ψ x_max = 0 := by
      have h := congrFun hsol x_max
      unfold screenedLaplacian at h
      rw [hSx] at h
      exact h
    have hlow_nn : 0 ≤ ∑ y ∈ Low, (G x_max y : ℝ) * (ψ x_max - ψ y) :=
      Finset.sum_nonneg fun y hy =>
        mul_nonneg (NNReal.coe_nonneg _) (sub_nonneg.mpr (hx_max y hy))
    have hsplit : ∑ y : ι × Fin (K + 1), (G x_max y : ℝ) * (ψ x_max - ψ y)
        = (∑ y ∈ Low, (G x_max y : ℝ) * (ψ x_max - ψ y))
          + (∑ y ∈ Lowᶜ, (G x_max y : ℝ) * (ψ x_max - ψ y)) :=
      (Finset.sum_add_sum_compl Low _).symm
    have hκ_pos : 0 < κ x_max * ψ x_max := mul_pos (hκ x_max) hx_pos
    have hcompl_neg : ∑ y ∈ Lowᶜ, (G x_max y : ℝ) * (ψ x_max - ψ y) < 0 := by
      rw [hsplit] at heq
      nlinarith
    have hex_y : ∃ y ∈ Lowᶜ, (G x_max y : ℝ) * (ψ x_max - ψ y) < 0 := by
      by_contra hall
      push Not at hall
      have hnn := Finset.sum_nonneg hall
      linarith
    obtain ⟨y, hy_compl, hy_neg⟩ := hex_y
    have hy_gt_k : k.1 < y.2.1 := by
      simp only [Low, Finset.mem_compl, Finset.mem_filter, Finset.mem_univ, true_and, not_le]
        at hy_compl
      exact hy_compl
    have hG_pos : 0 < (G x_max y : ℝ) := by
      rcases (NNReal.coe_nonneg (G x_max y)).lt_or_eq with hp | hz
      · exact hp
      · rw [← hz, zero_mul] at hy_neg; exact absurd hy_neg (lt_irrefl 0)
    have hψ_lt : ψ x_max < ψ y := by
      have hneg_diff : ψ x_max - ψ y < 0 := by
        by_contra hge
        push Not at hge
        have hnn := mul_nonneg (le_of_lt hG_pos) hge
        linarith
      linarith
    have hs_ne : x_max.2 ≠ y.2 := by
      intro h
      have hv := congrArg Fin.val h
      omega
    have hu_eq : x_max.1 = y.1 := by
      by_contra hne
      have h0 : G x_max y = 0 := by simp [G, productCoupling, hs_ne, hne]
      rw [h0] at hG_pos
      exact lt_irrefl 0 hG_pos
    have hpw_pos : 0 < (portalWeight keyOf γ x_max.1 x_max.2 y.2 : ℝ) := by
      simpa [G, productCoupling, hs_ne, hu_eq] using hG_pos
    have hstep_val : x_max.2.1 + 1 = y.2.1 := by
      by_contra hne
      have hnot2 : ¬ (y.2.1 + 1 = x_max.2.1) := by omega
      have h0 : portalWeight keyOf γ x_max.1 x_max.2 y.2 = 0 := by
        simp [portalWeight, hne, hnot2]
      rw [h0] at hpw_pos
      exact lt_irrefl 0 hpw_pos
    have hx_stage : x_max.2 = k.castSucc := by ext; simp; omega
    have hy_stage : y.2 = k.succ := by ext; simp; omega
    have hx_site : x_max.1 = keyOf k := by
      by_contra hne
      have hk_eq : (⟨x_max.2.1, by omega⟩ : Fin K) = k := by ext; simp [hx_stage]
      have h0 : portalWeight keyOf γ x_max.1 x_max.2 y.2 = 0 := by
        unfold portalWeight
        rw [dif_pos hstep_val, hk_eq, if_neg hne]
      rw [h0] at hpw_pos
      exact lt_irrefl 0 hpw_pos
    have hx_eq : x_max = (keyOf k, k.castSucc) := Prod.ext hx_site hx_stage
    have hy_eq : y = (keyOf k, k.succ) := Prod.ext (hu_eq.symm.trans hx_site) hy_stage
    rw [hx_eq, hy_eq] at hψ_lt
    refine ⟨hψ_lt, fun x hx => ?_⟩
    rw [← hx_eq]
    exact hx_max x (Finset.mem_filter.mpr ⟨Finset.mem_univ x, hx⟩)
  -- Every strictly increasing positive G-bond step is forward-causal (backward portals ruled out!)
  have hstep_causal : ∀ x y : ι × Fin (K + 1), 0 < (G x y : ℝ) → ψ x < ψ y →
      causalAscentStep g keyOf ψ x y := by
    intro x y hGxy hlt
    refine ⟨hlt, ?_⟩
    by_cases hs : x.2 = y.2
    · left
      refine ⟨hs, ?_⟩
      simpa [G, productCoupling, hs] using hGxy
    · right
      have hu : x.1 = y.1 := by
        by_contra hne
        have h0 : G x y = 0 := by simp [G, productCoupling, hs, hne]
        rw [h0] at hGxy
        exact lt_irrefl 0 hGxy
      have hpw : 0 < (portalWeight keyOf γ x.1 x.2 y.2 : ℝ) := by
        simpa [G, productCoupling, hs, hu] using hGxy
      by_cases h1 : x.2.1 + 1 = y.2.1
      · let k : Fin K := ⟨x.2.1, by omega⟩
        have hxk : x.1 = keyOf k := by
          by_contra hne
          have h0 : portalWeight keyOf γ x.1 x.2 y.2 = 0 := by
            unfold portalWeight; rw [dif_pos h1, if_neg hne]
          rw [h0] at hpw
          exact lt_irrefl 0 hpw
        refine ⟨k, Prod.ext hxk (Fin.ext rfl), Prod.ext (hu.symm.trans hxk) (Fin.ext h1.symm)⟩
      · by_cases h2 : y.2.1 + 1 = x.2.1
        · exfalso
          let k : Fin K := ⟨y.2.1, by omega⟩
          have hxk : x.1 = keyOf k := by
            by_contra hne
            have h0 : portalWeight keyOf γ x.1 x.2 y.2 = 0 := by
              unfold portalWeight; rw [dif_neg h1, dif_pos h2, if_neg hne]
            rw [h0] at hpw
            exact lt_irrefl 0 hpw
          have hx_eq : x = (keyOf k, k.succ) := Prod.ext hxk (Fin.ext h2.symm)
          have hy_eq : y = (keyOf k, k.castSucc) := Prod.ext (hu.symm.trans hxk) (Fin.ext rfl)
          rw [hx_eq, hy_eq] at hlt
          exact lt_asymm hlt (hportal_ascent k).1
        · exfalso
          have h0 : portalWeight keyOf γ x.1 x.2 y.2 = 0 := by
            simp [portalWeight, h1, h2]
          rw [h0] at hpw
          exact lt_irrefl 0 hpw
  -- Zero spurious interior maxima across all K + 1 stages
  have hno_max : ∀ x : ι × Fin (K + 1), x ≠ (goal, Fin.last K) → 0 < ψ x →
      (∃ v : ι, 0 < (g x.2 x.1 v : ℝ) ∧ ψ x < ψ (v, x.2)) ∨
      (∃ k : Fin K, x = (keyOf k, k.castSucc) ∧
        ψ (keyOf k, k.castSucc) < ψ (keyOf k, k.succ)) := by
    intro x hne hψx
    have hmax := (no_spurious_interior_maxima G hD κ S ψ hκ hsol (hS_zero x hne) hψx).1.2
    obtain ⟨y, hGxy, hlt, _⟩ := hmax
    rcases (hstep_causal x y hGxy hlt).2 with ⟨hs, hgx⟩ | ⟨k, hx_eq, hy_eq⟩
    · left
      refine ⟨y.1, hgx, ?_⟩
      have hy : (y.1, x.2) = y := Prod.ext rfl hs
      rwa [hy]
    · right
      rw [hx_eq, hy_eq] at hlt
      exact ⟨k, hx_eq, hlt⟩
  -- Existence of a strictly increasing forward-causal finite trajectory crossing every
  -- zero-reward key in strictly increasing causal order (StrictMono cross)
  have hex_path : ∃ (m : ℕ) (path : Fin (m + 1) → ι × Fin (K + 1)) (cross : Fin K → Fin m),
      path 0 = (u₀, 0) ∧
      path (Fin.last m) = (goal, Fin.last K) ∧
      (∀ i : Fin m, causalAscentStep g keyOf ψ (path i.castSucc) (path i.succ)) ∧
      StrictMono cross ∧
      (∀ k : Fin K,
        path (cross k).castSucc = (keyOf k, k.castSucc) ∧
        path (cross k).succ = (keyOf k, k.succ)) := by
    have hchain_G : ∃ w : ι × Fin (K + 1), 0 < S w ∧
        Relation.ReflTransGen (fun a b => 0 < (G a b : ℝ) ∧ ψ a < ψ b) (u₀, 0) w := by
      by_cases h0 : (u₀, (0 : Fin (K + 1))) = (goal, Fin.last K)
      · exact ⟨(u₀, 0), by rwa [h0], Relation.ReflTransGen.refl⟩
      · exact (no_spurious_interior_maxima G hD κ S ψ hκ hsol (hS_zero _ h0) hu₀_pos).2.2 hS_nn
    obtain ⟨w, hSw, hGchain⟩ := hchain_G
    have hw_eq : w = (goal, Fin.last K) := by
      by_contra hne
      have h0 := hS_zero w hne
      linarith
    rw [hw_eq] at hGchain
    have hcchain : Relation.ReflTransGen (causalAscentStep g keyOf ψ) (u₀, 0) (goal, Fin.last K) :=
      Relation.ReflTransGen.mono (fun a b hab => hstep_causal a b hab.1 hab.2) hGchain
    obtain ⟨m, path, hp0, hplast, hsteps⟩ := reflTransGen_to_fin_path hcchain
    -- Stage index along `path` is monotone non-decreasing (each step changes stage by 0 or +1).
    have hstage_step : ∀ i : Fin m, (path i.castSucc).2.1 ≤ (path i.succ).2.1 := by
      intro i
      rcases (hsteps i).2 with ⟨hsame, _⟩ | ⟨j, hj1, hj2⟩
      · rw [hsame]
      · rw [hj1, hj2]; simp
    have hstage_mono : ∀ t₁ t₂ : Fin (m + 1), t₁ ≤ t₂ → (path t₁).2.1 ≤ (path t₂).2.1 := by
      intro t₁ t₂ hle
      have hdiff : ∀ (d : ℕ) (hd : t₁.1 + d ≤ m),
          (path t₁).2.1 ≤ (path ⟨t₁.1 + d, by omega⟩).2.1 := by
        intro d
        induction d with
        | zero =>
          intro _
          have heq : (⟨t₁.1 + 0, by omega⟩ : Fin (m + 1)) = t₁ := by ext; simp
          rw [heq]
        | succ d ih =>
          intro hd
          have h1 := ih (by omega)
          let idx : Fin m := ⟨t₁.1 + d, by omega⟩
          have h2 := hstage_step idx
          have hc1 : idx.castSucc = ⟨t₁.1 + d, by omega⟩ := by ext; simp [idx]
          have hc2 : idx.succ = ⟨t₁.1 + (d + 1), by omega⟩ := by ext; simp [idx]; omega
          rw [hc1, hc2] at h2
          exact le_trans h1 h2
      have hspec := hdiff (t₂.1 - t₁.1) (by omega)
      have heq : (⟨t₁.1 + (t₂.1 - t₁.1), by omega⟩ : Fin (m + 1)) = t₂ := by
        ext; change t₁.1 + (t₂.1 - t₁.1) = t₂.1; have : t₁.1 ≤ t₂.1 := hle; omega
      rwa [heq] at hspec
    -- Discrete IVT on stage index yields a crossing index for each k : Fin K.
    have hex_cross : ∀ k : Fin K, ∃ i : Fin m,
        path i.castSucc = (keyOf k, k.castSucc) ∧ path i.succ = (keyOf k, k.succ) := by
      intro k
      let T : Finset (Fin (m + 1)) := Finset.univ.filter (fun t => k.1 < (path t).2.1)
      have hlast_mem : Fin.last m ∈ T := by
        simp only [T, Finset.mem_filter, Finset.mem_univ, true_and, hplast, Fin.val_last]
        exact k.2
      let t_first := T.min' ⟨Fin.last m, hlast_mem⟩
      have ht_mem : t_first ∈ T := Finset.min'_mem T ⟨Fin.last m, hlast_mem⟩
      have ht_gt : k.1 < (path t_first).2.1 := (Finset.mem_filter.mp ht_mem).2
      have ht_ne0 : t_first.1 ≠ 0 := by
        intro h0
        have ht0 : t_first = 0 := Fin.ext h0
        rw [ht0, hp0] at ht_gt
        simp at ht_gt
      let i : Fin m := ⟨t_first.1 - 1, by omega⟩
      have hi_succ : i.succ = t_first := by ext; simp [i]; omega
      have hi_cast_not : i.castSucc ∉ T := by
        intro hmem
        have hle := Finset.min'_le T i.castSucc hmem
        have hlt : i.castSucc < t_first := by
          change i.1 < t_first.1
          simp only [i]; omega
        exact not_lt_of_ge hle hlt
      have hi_cast_le : (path i.castSucc).2.1 ≤ k.1 := by
        simp only [T, Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hi_cast_not
        exact hi_cast_not
      have hst := hsteps i
      rw [hi_succ] at hst
      rcases hst.2 with ⟨hsame, _⟩ | ⟨j, hj1, hj2⟩
      · exfalso
        have hv := congrArg Fin.val hsame
        omega
      · have hjk : j = k := by
          have h1 : (path i.castSucc).2.1 = j.1 := by rw [hj1]; rfl
          have h2 : (path t_first).2.1 = j.1 + 1 := by rw [hj2]; rfl
          ext; omega
        rw [hjk] at hj1 hj2
        exact ⟨i, hj1, by rw [hi_succ]; exact hj2⟩
    choose cross hcross using hex_cross
    have hcross_mono : StrictMono cross := by
      intro k₁ k₂ hlt
      by_contra hge
      push Not at hge
      have hsucc_le : (cross k₂).succ ≤ (cross k₁).succ := by
        change (cross k₂).1 + 1 ≤ (cross k₁).1 + 1
        have : (cross k₂).1 ≤ (cross k₁).1 := hge
        omega
      have hst := hstage_mono (cross k₂).succ (cross k₁).succ hsucc_le
      rw [(hcross k₂).2, (hcross k₁).2] at hst
      simp only [Fin.val_succ] at hst
      have : k₁.1 < k₂.1 := hlt
      omega
    exact ⟨m, path, cross, hp0, hplast, hsteps, hcross_mono, hcross⟩
  exact ⟨hu₀_pos, fun k => ⟨hkey_pos k, (hportal_ascent k).1, (hportal_ascent k).2⟩,
    hno_max, hstep_causal, hex_path⟩

end MultiStageNavigation

/-! ## Theorem 7: Relocation Equilibrium Properties (Corrected Sources) & Zero-Detour Open-Corner Dominance -/

section RelocationSelfHealing

/-- **THEOREM 7 (COUPLED MULTI-SHEET RELOCATION EQUILIBRIUM PROPERTIES UNDER CORRECTED SOURCES).**
Under an externally updated source map `S` (zero-source / empty locked chamber / relocated open
goal; symmetric two-way portals in (a1), (b), (c); one-way boundary injection in (a2)):
1. **(a1) Coupled multi-sheet zero-source extinction (arbitrary `K`):** on any symmetric
   `(K + 1)`-sheet product graph, if `S = 0` identically, the unique equilibrium is `ψ = 0`
   identically (zero stale pull);
2. **(a2) One-way causal boundary zero-source extinction:** if sheet 1 drives sheet 0 at key `k`
   via `S_eff u = S₀ u + (if u = k then D * γ₀ * ψ₁ k else 0)`, then whenever `k ∈ A₁` lies in a
   zero-source component of `g₁` (in particular whenever `S₁ ≡ 0`), `ψ₁ k = 0` identically so the
   key injection vanishes and `screenedLaplacian g₀ D κ₀ ψ₀ = S₀`;
3. **(b) Single-door empty locked-chamber non-injection (sharpened inequalities):** on ANY
   symmetric 2-sheet product graph where `g 0` cuts off `Aᶜ`, `g 1` agrees with `g 0` inside `A`
   and opens into an empty chamber `Aᶜ` (`S = 0` on `Aᶜ`) through a single door site `d ∈ A`,
   with `k ∈ A`, `0 ≤ S (u, 1) ≤ S (u, 0)` and `κ (u, 0) ≤ κ (u, 1)` on `A`:
   `∀ u ∈ A, ψ (u, 1) ≤ ψ (u, 0)` and cross-sheet portal flux at Key `k` satisfies
   `bondFlux G ψ (k, 0) (k, 1) ≤ 0` (never injects a fake positive peak);
4. **(c) Open-corner direct dominance (`k -- s -- g` contrast to Theorem 4):** on `corridorCoupling 2`
   across both sheets with the relocated open goal `a > 0` sourced equally at site `2` on BOTH
   sheets and symmetric portal at Key `0`, `ψ (u, 0) = ψ (u, 1)` identically, cross-sheet portal
   flux `bondFlux G ψ (0, 0) (0, 1) = 0`, `0 < ψ (0, 0) < ψ (1, 0) < ψ (2, 0)`, and
   `bondFlux G ψ (1, 0) (0, 0) < 0 < bondFlux G ψ (1, 0) (2, 0)` (zero detour to the Key;
   contrast SCOPE regarding T6's terminal-sheet-only source convention). -/
theorem coupled_multisheet_self_heals_on_relocation :
    -- (a1) Coupled (K + 1)-sheet empty-chamber auto-extinction (arbitrary K : ℕ)
    (∀ {ι : Type*} [Fintype ι] [DecidableEq ι] {K : ℕ}
      (g : Fin (K + 1) → Coupling ι), (∀ s u v, g s u v = g s v u) →
      ∀ (keyOf : Fin K → ι) (γ : Fin K → NNReal) {D : ℝ}, 0 ≤ D →
      ∀ (κ ψ : ι × Fin (K + 1) → ℝ), (∀ x, 0 < κ x) →
      screenedLaplacian (productCoupling g keyOf γ) D κ ψ = 0 →
      ∀ x, ψ x = 0) ∧
    -- (a2) One-way causal boundary auto-extinction
    (∀ {ι : Type*} [Fintype ι] [DecidableEq ι]
      (g₀ g₁ : Coupling ι), (∀ u v, g₁ u v = g₁ v u) →
      ∀ {D γ₀ : ℝ}, 0 ≤ D →
      ∀ (κ₀ κ₁ S₀ S₁ ψ₀ ψ₁ : ι → ℝ), (∀ u, 0 < κ₁ u) →
      ∀ (A₁ : Finset ι) (k : ι), k ∈ A₁ →
      (∀ u ∈ A₁, ∀ v, v ∉ A₁ → g₁ u v = 0) →
      (∀ u ∈ A₁, S₁ u = 0) →
      screenedLaplacian g₁ D κ₁ ψ₁ = S₁ →
      screenedLaplacian g₀ D κ₀ ψ₀ = (fun u => S₀ u + if u = k then D * γ₀ * ψ₁ k else 0) →
      ψ₁ k = 0 ∧ screenedLaplacian g₀ D κ₀ ψ₀ = S₀) ∧
    -- (b) Single-door empty locked-chamber non-injection (sharpened: S₁ ≤ S₀ and κ₀ ≤ κ₁ on A)
    (∀ {ι : Type*} [Fintype ι] [DecidableEq ι]
      (g : Fin 2 → Coupling ι), (∀ s u v, g s u v = g s v u) →
      ∀ (A : Finset ι) (k d : ι), k ∈ A → d ∈ A →
      (∀ u ∈ A, ∀ v, v ∉ A → g 0 u v = 0) →
      (∀ u ∈ A, ∀ v ∈ A, g 1 u v = g 0 u v) →
      (∀ u ∈ A, ∀ v, v ∉ A → g 1 u v ≠ 0 → u = d) →
      ∀ (γ : Fin 1 → NNReal) {D : ℝ}, 0 < D →
      ∀ (κ S ψ : ι × Fin 2 → ℝ),
      (∀ x, 0 < κ x) → (∀ u ∈ A, κ (u, 0) ≤ κ (u, 1)) →
      (∀ u ∈ A, S (u, 1) ≤ S (u, 0) ∧ 0 ≤ S (u, 1)) →
      (∀ v, v ∉ A → S (v, 0) = 0 ∧ S (v, 1) = 0) →
      screenedLaplacian (productCoupling g (fun _ => k) γ) D κ ψ = S →
      (∀ u ∈ A, ψ (u, 1) ≤ ψ (u, 0)) ∧
      bondFlux (productCoupling g (fun _ => k) γ) ψ (k, 0) (k, 1) ≤ 0) ∧
    -- (c) Open-corner direct dominance on k -- s -- g (contrasting Theorem 4)
    (∀ {D κ a : ℝ} (γ : Fin 1 → NNReal), 0 < D → 0 < κ → 0 < a →
      let G := productCoupling (fun _ : Fin 2 => corridorCoupling 2) (fun _ : Fin 1 => (0 : Fin 3)) γ
      let S_rel : Fin 3 × Fin 2 → ℝ := fun x => cleanRelocSource a x.1
      (∃! ψ : Fin 3 × Fin 2 → ℝ, screenedLaplacian G D (fun _ => κ) ψ = S_rel) ∧
      ∀ ψ : Fin 3 × Fin 2 → ℝ, screenedLaplacian G D (fun _ => κ) ψ = S_rel →
        (∀ u : Fin 3, ψ (u, 0) = ψ (u, 1)) ∧
        bondFlux G ψ (0, 0) (0, 1) = 0 ∧
        0 < ψ (0, 0) ∧ ψ (0, 0) < ψ (1, 0) ∧ ψ (1, 0) < ψ (2, 0) ∧
        bondFlux G ψ (1, 0) (0, 0) < 0 ∧
        0 < bondFlux G ψ (1, 0) (2, 0)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- (a1)
    intro ι _ _ K g hg keyOf γ D hD κ ψ hκ hsol x
    have hbij := (screenedLaplacian_bijective (productCoupling g keyOf γ)
      (productCoupling_symm g hg keyOf γ) hD κ hκ).1
    have h0 : screenedLaplacian (productCoupling g keyOf γ) D κ 0 = 0 := by
      ext y; simp [screenedLaplacian]
    have hψ0 : ψ = 0 := hbij.1 (hsol.trans h0.symm)
    exact congrFun hψ0 x
  · -- (a2)
    intro ι _ _ g₀ g₁ hg₁ D γ₀ hD κ₀ κ₁ S₀ S₁ ψ₀ ψ₁ hκ₁ A₁ k hk hcut hSA hsol1 hsol0
    have hdec := zero_flux_and_component_decoupling_across_cut g₁ hg₁ hD κ₁ S₁ ψ₁ hκ₁ A₁ hcut
    have hψ1k : ψ₁ k = 0 := hdec.2.2.1 hsol1 hSA k hk
    refine ⟨hψ1k, ?_⟩
    rw [hsol0]
    ext u
    simp [hψ1k]
  · -- (b)
    intro ι _ _ g hg A k d hk hd hcut0 hagree hdoor1 γ D hD κ S ψ hκ hκle hSA hSAc hsol
    set G := productCoupling g (fun _ => k) γ
    have hS_nn : ∀ x : ι × Fin 2, 0 ≤ S x := by
      rintro ⟨u, s⟩
      by_cases hu : u ∈ A
      · rcases Fin.eq_zero_or_eq_succ s with rfl | ⟨j, rfl⟩
        · exact le_trans (hSA u hu).2 (hSA u hu).1
        · have hj : j.succ = (1 : Fin 2) := by rw [Subsingleton.elim j 0]; rfl
          rw [hj]; exact (hSA u hu).2
      · rcases Fin.eq_zero_or_eq_succ s with rfl | ⟨j, rfl⟩
        · rw [(hSAc u hu).1]
        · have hj : j.succ = (1 : Fin 2) := by rw [Subsingleton.elim j 0]; rfl
          rw [hj, (hSAc u hu).2]
    have hψ_nn : ∀ x : ι × Fin 2, 0 ≤ ψ x :=
      m_matrix_nonneg_of_source_nonneg G (le_of_lt hD) κ S ψ hκ hS_nn hsol
    -- Step 1: On empty chamber Aᶜ on sheet 1, ψ (v, 1) ≤ ψ (d, 1) for every v ∉ A
    have hAc_le_d : ∀ v : ι, v ∉ A → ψ (v, 1) ≤ ψ (d, 1) := by
      intro v hv
      have hne_Ac : Aᶜ.Nonempty := ⟨v, Finset.mem_compl.mpr hv⟩
      obtain ⟨v_max, hv_mem, hv_max⟩ :=
        Finset.exists_max_image Aᶜ (fun w => ψ (w, 1)) hne_Ac
      have hv_notA : v_max ∉ A := Finset.mem_compl.mp hv_mem
      have hv_le : ψ (v, 1) ≤ ψ (v_max, 1) := hv_max v (Finset.mem_compl.mpr hv)
      rcases (hψ_nn (v_max, 1)).lt_or_eq with hpos | hzero
      · have hne_k : v_max ≠ k := fun heq => hv_notA (heq ▸ hk)
        have heq := congrFun hsol (v_max, 1)
        unfold screenedLaplacian at heq
        rw [(hSAc v_max hv_notA).2] at heq
        rw [Fintype.sum_prod_type_right, Fin.sum_univ_two] at heq
        have hsheet0 : ∑ w : ι, (G (v_max, 1) (w, 0) : ℝ) * (ψ (v_max, 1) - ψ (w, 0)) = 0 := by
          refine Finset.sum_eq_zero fun w _ => ?_
          have hG0 : G (v_max, 1) (w, 0) = 0 := by
            by_cases hw : v_max = w
            · simp [G, productCoupling, portalWeight, hne_k]
            · simp [G, productCoupling, hw]
          rw [hG0]; simp
        have hsheet1 : ∑ w : ι, (G (v_max, 1) (w, 1) : ℝ) * (ψ (v_max, 1) - ψ (w, 1))
            = (∑ w ∈ A, (g 1 v_max w : ℝ) * (ψ (v_max, 1) - ψ (w, 1)))
              + (∑ w ∈ Aᶜ, (g 1 v_max w : ℝ) * (ψ (v_max, 1) - ψ (w, 1))) := by
          rw [← Finset.sum_add_sum_compl A]
          rfl
        have hA_term : ∑ w ∈ A, (g 1 v_max w : ℝ) * (ψ (v_max, 1) - ψ (w, 1))
            = (g 1 v_max d : ℝ) * (ψ (v_max, 1) - ψ (d, 1)) := by
          rw [Finset.sum_eq_single d]
          · intro w hw hwd
            have h0 : g 1 w v_max = 0 := by
              by_contra hne
              exact hwd (hdoor1 w hw v_max hv_notA hne)
            rw [hg 1 v_max w, h0]; simp
          · intro h; exact absurd hd h
        have hAc_nn : 0 ≤ ∑ w ∈ Aᶜ, (g 1 v_max w : ℝ) * (ψ (v_max, 1) - ψ (w, 1)) :=
          Finset.sum_nonneg fun w hw =>
            mul_nonneg (NNReal.coe_nonneg _) (sub_nonneg.mpr (hv_max w hw))
        rw [hsheet0, zero_add, hsheet1, hA_term] at heq
        have hκpos : 0 < κ (v_max, 1) * ψ (v_max, 1) := mul_pos (hκ (v_max, 1)) hpos
        have hdoor_neg : D * ((g 1 v_max d : ℝ) * (ψ (v_max, 1) - ψ (d, 1))) < 0 := by
          nlinarith
        have hdiff_neg : ψ (v_max, 1) - ψ (d, 1) < 0 := by
          by_contra hge
          push Not at hge
          have hnn : 0 ≤ D * ((g 1 v_max d : ℝ) * (ψ (v_max, 1) - ψ (d, 1))) :=
            mul_nonneg (le_of_lt hD) (mul_nonneg (NNReal.coe_nonneg _) hge)
          linarith
        linarith
      · linarith [hψ_nn (d, 1)]
    -- Step 2: M-matrix minimum principle on Δ u = ψ (u, 0) - ψ (u, 1) over A
    let Δ : ι → ℝ := fun u => ψ (u, 0) - ψ (u, 1)
    obtain ⟨u_min, hu_mem, hu_min⟩ := Finset.exists_min_image A Δ ⟨k, hk⟩
    have hΔ_nn : 0 ≤ Δ u_min := by
      by_contra hlt
      push Not at hlt
      have heq0 := congrFun hsol (u_min, 0)
      have heq1 := congrFun hsol (u_min, 1)
      unfold screenedLaplacian at heq0 heq1
      rw [Fintype.sum_prod_type_right, Fin.sum_univ_two] at heq0 heq1
      -- Expand sheet 0 equation at (u_min, 0)
      have h0_s0 : ∑ w : ι, (G (u_min, 0) (w, 0) : ℝ) * (ψ (u_min, 0) - ψ (w, 0))
          = ∑ w ∈ A, (g 0 u_min w : ℝ) * (ψ (u_min, 0) - ψ (w, 0)) := by
        rw [← Finset.sum_add_sum_compl A]
        have hcompl0 : ∑ w ∈ Aᶜ, (G (u_min, 0) (w, 0) : ℝ) * (ψ (u_min, 0) - ψ (w, 0)) = 0 := by
          refine Finset.sum_eq_zero fun w hw => ?_
          have h0 : g 0 u_min w = 0 := hcut0 u_min hu_mem w (Finset.mem_compl.mp hw)
          simp [G, productCoupling, h0]
        rw [hcompl0, add_zero]
        exact Finset.sum_congr rfl fun w _ => by simp [G, productCoupling]
      have h0_s1 : ∑ w : ι, (G (u_min, 0) (w, 1) : ℝ) * (ψ (u_min, 0) - ψ (w, 1))
          = (if u_min = k then (γ 0 : ℝ) * Δ u_min else 0) := by
        rw [Finset.sum_eq_single u_min]
        · by_cases huk : u_min = k
          · subst huk
            have h01 : G (u_min, 0) (u_min, 1) = γ 0 := productCoupling_portal_fwd g (fun _ => u_min) γ 0
            simp [h01, Δ]
          · simp [G, productCoupling, portalWeight, huk]
        · intro w _ hwu
          simp [G, productCoupling, Ne.symm hwu]
        · intro h; exact absurd (Finset.mem_univ u_min) h
      -- Expand sheet 1 equation at (u_min, 1)
      have h1_s0 : ∑ w : ι, (G (u_min, 1) (w, 0) : ℝ) * (ψ (u_min, 1) - ψ (w, 0))
          = -(if u_min = k then (γ 0 : ℝ) * Δ u_min else 0) := by
        rw [Finset.sum_eq_single u_min]
        · by_cases huk : u_min = k
          · subst huk
            have h10 : G (u_min, 1) (u_min, 0) = γ 0 := productCoupling_portal_rev g (fun _ => u_min) γ 0
            simp [h10, Δ]; ring
          · simp [G, productCoupling, portalWeight, huk]
        · intro w _ hwu
          simp [G, productCoupling, Ne.symm hwu]
        · intro h; exact absurd (Finset.mem_univ u_min) h
      have h1_s1 : ∑ w : ι, (G (u_min, 1) (w, 1) : ℝ) * (ψ (u_min, 1) - ψ (w, 1))
          = (∑ w ∈ A, (g 0 u_min w : ℝ) * (ψ (u_min, 1) - ψ (w, 1)))
            + (∑ w ∈ Aᶜ, (g 1 u_min w : ℝ) * (ψ (u_min, 1) - ψ (w, 1))) := by
        rw [← Finset.sum_add_sum_compl A]
        refine congrArg₂ (· + ·) ?_ ?_
        · refine Finset.sum_congr rfl fun w hw => ?_
          simp [G, productCoupling, hagree u_min hu_mem w hw]
        · refine Finset.sum_congr rfl fun w _ => by simp [G, productCoupling]
      rw [h0_s0, h0_s1] at heq0
      rw [h1_s0, h1_s1] at heq1
      -- Subtract equations
      have hdiff_sum : (∑ w ∈ A, (g 0 u_min w : ℝ) * (ψ (u_min, 0) - ψ (w, 0)))
          - (∑ w ∈ A, (g 0 u_min w : ℝ) * (ψ (u_min, 1) - ψ (w, 1)))
          = ∑ w ∈ A, (g 0 u_min w : ℝ) * (Δ u_min - Δ w) := by
        rw [← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun w _ => by simp only [Δ]; ring
      have hA_le : ∑ w ∈ A, (g 0 u_min w : ℝ) * (Δ u_min - Δ w) ≤ 0 :=
        Finset.sum_nonpos fun w hw =>
          mul_nonpos_of_nonneg_of_nonpos (NNReal.coe_nonneg _) (sub_nonpos.mpr (hu_min w hw))
      have hportal_le : (if u_min = k then (γ 0 : ℝ) * Δ u_min else 0) ≤ 0 := by
        split_ifs
        · exact mul_nonpos_of_nonneg_of_nonpos (NNReal.coe_nonneg _) (le_of_lt hlt)
        · exact le_rfl
      have hdoor_nn : 0 ≤ ∑ w ∈ Aᶜ, (g 1 u_min w : ℝ) * (ψ (u_min, 1) - ψ (w, 1)) := by
        refine Finset.sum_nonneg fun w hw => ?_
        have hw_notA : w ∉ A := Finset.mem_compl.mp hw
        by_cases hud : u_min = d
        · rw [hud]
          exact mul_nonneg (NNReal.coe_nonneg _) (sub_nonneg.mpr (hAc_le_d w hw_notA))
        · have h0 : g 1 u_min w = 0 := by
            by_contra hne
            exact hud (hdoor1 u_min hu_mem w hw_notA hne)
          rw [h0]; simp
      have hS_le : S (u_min, 1) ≤ S (u_min, 0) := (hSA u_min hu_mem).1
      have hκ_le : κ (u_min, 0) ≤ κ (u_min, 1) := hκle u_min hu_mem
      have hκ_neg : κ (u_min, 0) * Δ u_min < 0 := mul_neg_of_pos_of_neg (hκ (u_min, 0)) hlt
      have hκ_extra_le : (κ (u_min, 0) - κ (u_min, 1)) * ψ (u_min, 1) ≤ 0 :=
        mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hκ_le) (hψ_nn (u_min, 1))
      have hsub_eq : D * (∑ w ∈ A, (g 0 u_min w : ℝ) * (Δ u_min - Δ w))
          + 2 * D * (if u_min = k then (γ 0 : ℝ) * Δ u_min else 0)
          + κ (u_min, 0) * Δ u_min
          + (κ (u_min, 0) - κ (u_min, 1)) * ψ (u_min, 1)
          = (S (u_min, 0) - S (u_min, 1))
            + D * ∑ w ∈ Aᶜ, (g 1 u_min w : ℝ) * (ψ (u_min, 1) - ψ (w, 1)) := by
        have hΔ_def : ψ (u_min, 0) - ψ (u_min, 1) = Δ u_min := rfl
        have hκ_split : κ (u_min, 0) * ψ (u_min, 0) - κ (u_min, 1) * ψ (u_min, 1)
            = κ (u_min, 0) * Δ u_min + (κ (u_min, 0) - κ (u_min, 1)) * ψ (u_min, 1) := by
          rw [← hΔ_def]; ring
        rw [← hdiff_sum]
        linarith
      nlinarith
    have hle_all : ∀ u ∈ A, ψ (u, 1) ≤ ψ (u, 0) := by
      intro u hu
      have h := le_trans hΔ_nn (hu_min u hu)
      dsimp only [Δ] at h
      linarith
    refine ⟨hle_all, ?_⟩
    unfold bondFlux
    exact mul_nonpos_of_nonneg_of_nonpos (NNReal.coe_nonneg _) (sub_nonpos.mpr (hle_all k hk))
  · -- (c) Open-corner direct dominance on k -- s -- g
    intro D κ a γ hD hκ ha
    dsimp only
    set G := productCoupling (fun _ : Fin 2 => corridorCoupling 2) (fun _ : Fin 1 => (0 : Fin 3)) γ
    set S_rel : Fin 3 × Fin 2 → ℝ := fun x => cleanRelocSource a x.1
    have hG_symm : ∀ x y, G x y = G y x :=
      productCoupling_symm _ (fun _ => corridorCoupling_symm 2) _ _
    have hbij := screenedLaplacian_bijective G hG_symm (le_of_lt hD) (fun _ => κ) (fun _ => hκ)
    refine ⟨hbij.2 S_rel, fun ψ hsol => ?_⟩
    -- Obtain clean 1-sheet solution ψ₀ and lift it identically to both sheets!
    obtain ⟨ψ₀, hψ₀_sol, _⟩ := (screenedLaplacian_bijective (corridorCoupling 2)
      (corridorCoupling_symm 2) (le_of_lt hD) (fun _ => κ) (fun _ => hκ)).2 (cleanRelocSource a)
    let ψ_lift : Fin 3 × Fin 2 → ℝ := fun x => ψ₀ x.1
    have hlift_sol : screenedLaplacian G D (fun _ => κ) ψ_lift = S_rel := by
      ext ⟨u, s⟩
      unfold screenedLaplacian
      rw [Fintype.sum_prod_type_right]
      have hsame : ∑ t : Fin 2, ∑ v : Fin 3, (G (u, s) (v, t) : ℝ) * (ψ_lift (u, s) - ψ_lift (v, t))
          = ∑ v : Fin 3, (corridorCoupling 2 u v : ℝ) * (ψ₀ u - ψ₀ v) := by
        rw [Finset.sum_eq_single s]
        · refine Finset.sum_congr rfl fun v _ => by simp [G, productCoupling, ψ_lift]
        · intro t _ hts
          refine Finset.sum_eq_zero fun v _ => ?_
          by_cases huv : u = v
          · subst huv; simp [ψ_lift]
          · simp [G, productCoupling, Ne.symm hts, huv]
        · intro h; exact absurd (Finset.mem_univ s) h
      rw [hsame]
      exact congrFun hψ₀_sol u
    have hψ_eq : ψ = ψ_lift := hbij.1.1 (hsol.trans hlift_sol.symm)
    have hclean := (decoupled_maxpeak_bridge_misleads_on_relocation hD hκ ha
      (lt_add_one a)).2.2.1 ψ₀ hψ₀_sol
    have hsheet_eq : ∀ u : Fin 3, ψ (u, 0) = ψ (u, 1) := by
      intro u; rw [hψ_eq]
    have hportal0 : bondFlux G ψ (0, 0) (0, 1) = 0 := by
      unfold bondFlux; rw [hsheet_eq 0, sub_self, mul_zero]
    have hflux10 : bondFlux G ψ (1, 0) (0, 0) = bondFlux (corridorCoupling 2) ψ₀ 1 0 := by
      rw [hψ_eq]; simp [bondFlux, G, productCoupling, ψ_lift]
    have hflux12 : bondFlux G ψ (1, 0) (2, 0) = bondFlux (corridorCoupling 2) ψ₀ 1 2 := by
      rw [hψ_eq]; simp [bondFlux, G, productCoupling, ψ_lift]
    refine ⟨hsheet_eq, hportal0, ?_, ?_, ?_, ?_, ?_⟩
    · rw [hψ_eq]; exact hclean.1
    · rw [hψ_eq]; exact hclean.2.1
    · rw [hψ_eq]; exact hclean.2.2.1
    · rw [hflux10]; exact hclean.2.2.2.1
    · rw [hflux12]; exact hclean.2.2.2.2

end RelocationSelfHealing

/-! ## Theorem 8: Multi-Wing Branching Myopic Obstruction vs. Two-Sheet Unique Identification -/

section MultiWingBranching

/-- Sites of a `B`-wing symmetric hub maze with a sealed goal chamber:
- `hub`: central choice junction connecting symmetrically to all `B` wing entries;
- `entry w`: entry corridor of wing `w : Fin B`;
- `tip w`: deep tip of wing `w : Fin B` (wing `w*` holds the Key; all other `w ≠ w*` are decoys);
- `goal`: sealed goal chamber (`0`-conductance cut on sheet `0`, unlocked to `hub` on sheet `1`). -/
inductive WingSite (B : ℕ) where
  | hub : WingSite B
  | entry : Fin B → WingSite B
  | tip : Fin B → WingSite B
  | goal : WingSite B
  deriving DecidableEq

/-- Explicit equivalence `Unit ⊕ Fin B ⊕ Fin B ⊕ Unit ≃ WingSite B` yielding a canonical
`Fintype` instance and clean 4-part sum decomposition. -/
def wingSiteEquiv (B : ℕ) : (Unit ⊕ Fin B ⊕ Fin B ⊕ Unit) ≃ WingSite B where
  toFun
    | .inl () => .hub
    | .inr (.inl w) => .entry w
    | .inr (.inr (.inl w)) => .tip w
    | .inr (.inr (.inr ())) => .goal
  invFun
    | .hub => .inl ()
    | .entry w => .inr (.inl w)
    | .tip w => .inr (.inr (.inl w))
    | .goal => .inr (.inr (.inr ()))
  left_inv x := by rcases x with ⟨⟩ | w | w | ⟨⟩ <;> rfl
  right_inv x := by cases x <;> rfl

instance (B : ℕ) : Fintype (WingSite B) :=
  Fintype.ofEquiv _ (wingSiteEquiv B)

lemma sum_wingSite {B : ℕ} (f : WingSite B → ℝ) :
    ∑ x : WingSite B, f x =
      f .hub + (∑ w : Fin B, f (.entry w)) + (∑ w : Fin B, f (.tip w)) + f .goal := by
  rw [← (wingSiteEquiv B).sum_comp]
  simp [wingSiteEquiv, Fintype.sum_sum_type, add_assoc]

/-- Sheet-0 (locked-door) conductance on `WingSite B`: symmetric hub radiating to all `B` open
wings (`hub ↔ entry w ↔ tip w`), with zero conductance to the sealed `goal` chamber. -/
def wingLockedCoupling (B : ℕ) : Coupling (WingSite B)
  | .hub, .entry _ => 1
  | .entry _, .hub => 1
  | .entry w₁, .tip w₂ => if w₁ = w₂ then 1 else 0
  | .tip w₁, .entry w₂ => if w₁ = w₂ then 1 else 0
  | _, _ => 0

/-- Sheet-1 (unlocked-door) conductance on `WingSite B`: identical open wings plus the unlocked
door bond `hub ↔ goal`. -/
def wingUnlockedCoupling (B : ℕ) : Coupling (WingSite B)
  | .hub, .goal => 1
  | .goal, .hub => 1
  | u, v => wingLockedCoupling B u v

/-- Coupled two-sheet product-graph conductance on `WingSite B × Fin 2` with Key portal `γ₀`
strictly at `(tip w_star, 0) ↔ (tip w_star, 1)`. -/
def wingTwoSheetCoupling {B : ℕ} (w_star : Fin B) (γ₀ : NNReal) :
    Coupling (WingSite B × Fin 2) :=
  productCoupling
    (fun s => if s = 0 then wingLockedCoupling B else wingUnlockedCoupling B)
    (fun _ => WingSite.tip w_star)
    (fun _ => γ₀)

/-- Single-stage myopic source supported solely in the sealed goal chamber. -/
def wingMyopicSource {B : ℕ} (a : ℝ) : WingSite B → ℝ :=
  fun x => if x = .goal then a else 0

/-- Two-sheet source supported solely at `(goal, 1)` (unlocked goal chamber; zero at all keys). -/
def wingTwoSheetSource {B : ℕ} (a : ℝ) : WingSite B × Fin 2 → ℝ :=
  fun x => if x = (.goal, 1) then a else 0

lemma wingLockedCoupling_symm (B : ℕ) (u v : WingSite B) :
    wingLockedCoupling B u v = wingLockedCoupling B v u := by
  cases u <;> cases v <;> simp [wingLockedCoupling, eq_comm]

lemma wingUnlockedCoupling_symm (B : ℕ) (u v : WingSite B) :
    wingUnlockedCoupling B u v = wingUnlockedCoupling B v u := by
  cases u <;> cases v <;> simp [wingUnlockedCoupling, wingLockedCoupling, eq_comm]

/-- Restriction of a `WingSite B` field to the open region outside the sealed `.goal` chamber
(the observable portion of the myopic field available to an agent at the hub/wings). -/
def myopicOpenField {B : ℕ} (ψ : WingSite B → ℝ) : WingSite B → ℝ :=
  fun x => if x = .goal then 0 else ψ x

/-- Standalone elementary simplex average over a uniform prior on `w_star : Fin B` (`2 ≤ B`):
for any probability distribution `q : Fin B → ℝ` (`0 ≤ q w`, `∑ w, q w = 1`), the one-shot
uniform-prior average hit probability is exactly `1 / B ≤ 1 / 2` and failure average is
`(B - 1) / B ≥ 1 / 2` (exact average for one-shot selection, not a cap on sequential search). -/
lemma uniform_oneshot_choice_exact_average {B : ℕ} (hB : 2 ≤ B)
    (q : Fin B → ℝ) (_hq_nn : ∀ w, 0 ≤ q w) (hq_sum : ∑ w : Fin B, q w = 1) :
    (1 / (B : ℝ)) * (∑ w_star : Fin B, q w_star) = 1 / (B : ℝ) ∧
    (1 / (B : ℝ)) * (∑ w_star : Fin B, (1 - q w_star)) = ((B : ℝ) - 1) / (B : ℝ) ∧
    (1 / (B : ℝ)) ≤ 1 / 2 ∧ (1 / 2 : ℝ) ≤ ((B : ℝ) - 1) / (B : ℝ) := by
  have hB_pos : (0 : ℝ) < (B : ℝ) := by exact_mod_cast (by omega : 0 < B)
  have hB_ge2 : (2 : ℝ) ≤ (B : ℝ) := by exact_mod_cast hB
  refine ⟨by rw [hq_sum, mul_one], ?_, ?_, ?_⟩
  · rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul, mul_one, hq_sum]
    ring
  · rw [div_le_div_iff₀ hB_pos (by norm_num : (0 : ℝ) < 2)]; linarith
  · rw [div_le_div_iff₀ (by norm_num : (0 : ℝ) < 2) hB_pos]; linarith

/-- **THEOREM 8 (MULTI-WING BRANCHING MYOPIC OBSTRUCTION VS. TWO-SHEET UNIQUE IDENTIFICATION).**
On the `B`-wing symmetric hub maze (`2 ≤ B`) with sealed goal chamber `.goal` (`a > 0`),
`D > 0`, uniform `κ > 0`, and key-wing parameter `w_star : Fin B`:
1. **(a1) Concrete symmetric myopic blindness:** on `wingLockedCoupling B` with source
   `wingMyopicSource a`, the unique equilibrium vanishes identically across the hub and ALL `B`
   wings (`myopicOpenField ψ_myop = 0`);
2. **(a2) Load-bearing `w_star`-dependent myopic policy collapse:** for ANY `w_star`-indexed
   family of symmetric single-stage locked systems `(Gf w_star, κf w_star, Sf w_star, ψf w_star)`
   whose sealed `.goal` chamber is cut off (`Gf w_star u .goal = 0` for `u ≠ .goal`) with zero
   source outside `.goal` (allowing arbitrary `w_star`-dependence everywhere else!),
   `zero_flux_and_component_decoupling_across_cut` forces `myopicOpenField (ψf w_star) = 0`
   for EVERY `w_star : Fin B`. Because this vanishing eliminates all `w_star`-dependence from
   `myopicOpenField (ψf w_star)`, EVERY one-shot policy `π` reading only
   `myopicOpenField (ψf w_star)` (randomized with `0 ≤ π f w, ∑ w, π f w = 1`, or deterministic
   `π_det`) achieves exact uniform-prior one-shot hit average `1 / B ≤ 1 / 2` and failure average
   `(B - 1) / B ≥ 1 / 2` over `w_star : Fin B` (one-shot uniform-prior average; sequential wing
   search is outside scope);
3. **(b) Coupled two-sheet unique strict identification:** given the portal location `.tip w_star`,
   under `wingTwoSheetCoupling w_star γ₀` (symmetric two-way portal `γ₀ > 0` at `.tip w_star`)
   with source ONLY at `(.goal, 1)`, the unique equilibrium `ψ` satisfies:
   - `0 < ψ (.hub, 0) < ψ (.entry w_star, 0) < ψ (.tip w_star, 0) < ψ (.tip w_star, 1)` and
     `0 < bondFlux G ψ (.hub, 0) (.entry w_star, 0)`;
   - for EVERY decoy wing `w ≠ w_star`:
     `0 < ψ (.tip w, 0) < ψ (.entry w, 0) < ψ (.hub, 0) < ψ (.entry w_star, 0)` and
     `bondFlux G ψ (.hub, 0) (.entry w, 0) < 0`
     (so `.entry w_star` is the UNIQUE strict maximum among all `B` wing entries and the SOLE
     wing with positive outgoing flux from the hub). -/
theorem multi_wing_branching_myopic_obstruction {B : ℕ} (hB : 2 ≤ B)
    {D κ a : ℝ} (hD : 0 < D) (hκ : 0 < κ) (ha : 0 < a) :
    -- (a1) Concrete symmetric myopic locked-door field vanishes across hub and all B wings
    ((∃! ψ : WingSite B → ℝ,
      screenedLaplacian (wingLockedCoupling B) D (fun _ => κ) ψ = wingMyopicSource a) ∧
     (∀ ψ_myop : WingSite B → ℝ,
      screenedLaplacian (wingLockedCoupling B) D (fun _ => κ) ψ_myop = wingMyopicSource a →
      myopicOpenField ψ_myop = 0 ∧
      ψ_myop .hub = 0 ∧
      (∀ w : Fin B, ψ_myop (.entry w) = 0 ∧ ψ_myop (.tip w) = 0))) ∧
    -- (a2) Load-bearing w_star-dependent family: door cut forces myopicOpenField (ψf w_star) = 0,
    --      erasing w_star dependence and yielding exact 1/B one-shot uniform-prior average
    (∀ (Gf : Fin B → Coupling (WingSite B)) (κf Sf ψf : Fin B → WingSite B → ℝ),
      (∀ w u v, Gf w u v = Gf w v u) →
      (∀ w u, u ≠ .goal → Gf w u .goal = 0) →
      (∀ w x, 0 < κf w x) →
      (∀ w x, x ≠ .goal → Sf w x = 0) →
      (∀ w, screenedLaplacian (Gf w) D (κf w) (ψf w) = Sf w) →
      (∀ w_star : Fin B, myopicOpenField (ψf w_star) = 0) ∧
      (∀ π : (WingSite B → ℝ) → (Fin B → ℝ),
        (∀ f, (∀ w, 0 ≤ π f w) ∧ ∑ w : Fin B, π f w = 1) →
        (1 / (B : ℝ)) * (∑ w_star : Fin B, π (myopicOpenField (ψf w_star)) w_star) = 1 / (B : ℝ) ∧
        (1 / (B : ℝ)) * (∑ w_star : Fin B, (1 - π (myopicOpenField (ψf w_star)) w_star))
          = ((B : ℝ) - 1) / (B : ℝ) ∧
        (1 / (B : ℝ)) ≤ 1 / 2 ∧ (1 / 2 : ℝ) ≤ ((B : ℝ) - 1) / (B : ℝ)) ∧
      (∀ π_det : (WingSite B → ℝ) → Fin B,
        (1 / (B : ℝ)) * (∑ w_star : Fin B,
          if π_det (myopicOpenField (ψf w_star)) = w_star then (1 : ℝ) else 0) = 1 / (B : ℝ) ∧
        (1 / (B : ℝ)) * (∑ w_star : Fin B,
          if π_det (myopicOpenField (ψf w_star)) ≠ w_star then (1 : ℝ) else 0)
          = ((B : ℝ) - 1) / (B : ℝ))) ∧
    -- (b) Coupled two-sheet Laplacian (given portal at tip w_star) uniquely identifies w_star
    (∀ (w_star : Fin B) (γ₀ : NNReal), 0 < (γ₀ : ℝ) →
      let G := wingTwoSheetCoupling w_star γ₀
      (∃! ψ : WingSite B × Fin 2 → ℝ,
        screenedLaplacian G D (fun _ => κ) ψ = wingTwoSheetSource a) ∧
      ∀ ψ : WingSite B × Fin 2 → ℝ,
        screenedLaplacian G D (fun _ => κ) ψ = wingTwoSheetSource a →
        0 < ψ (.hub, 0) ∧
        ψ (.hub, 0) < ψ (.entry w_star, 0) ∧
        ψ (.entry w_star, 0) < ψ (.tip w_star, 0) ∧
        ψ (.tip w_star, 0) < ψ (.tip w_star, 1) ∧
        0 < bondFlux G ψ (.hub, 0) (.entry w_star, 0) ∧
        (∀ w : Fin B, w ≠ w_star →
          0 < ψ (.tip w, 0) ∧
          ψ (.tip w, 0) < ψ (.entry w, 0) ∧
          ψ (.entry w, 0) < ψ (.hub, 0) ∧
          ψ (.entry w, 0) < ψ (.entry w_star, 0) ∧
          bondFlux G ψ (.hub, 0) (.entry w, 0) < 0)) := by
  -- Helper: any locked-door system on WingSite B vanishes identically outside .goal
  have hlocked_open0 : ∀ (G0 : Coupling (WingSite B)) (κ0 S0 ψ0 : WingSite B → ℝ),
      (∀ u v, G0 u v = G0 v u) →
      (∀ u, u ≠ .goal → G0 u .goal = 0) →
      (∀ x, 0 < κ0 x) →
      (∀ x, x ≠ .goal → S0 x = 0) →
      screenedLaplacian G0 D κ0 ψ0 = S0 →
      (∀ x, x ≠ .goal → ψ0 x = 0) ∧ myopicOpenField ψ0 = 0 := by
    intro G0 κ0 S0 ψ0 hsym hcut0 hκ0 hS0 hsol
    let A : Finset (WingSite B) := Finset.univ.erase .goal
    have hcut : ∀ u ∈ A, ∀ v, v ∉ A → G0 u v = 0 := by
      intro u hu v hv
      have hv_eq : v = .goal := by
        simp only [A, Finset.mem_erase, Finset.mem_univ, and_true, not_not] at hv
        exact hv
      subst hv_eq
      exact hcut0 u (Finset.mem_erase.mp hu).1
    have hSA : ∀ u ∈ A, S0 u = 0 := fun u hu => hS0 u (Finset.mem_erase.mp hu).1
    have hdec := (zero_flux_and_component_decoupling_across_cut G0 hsym (le_of_lt hD)
      κ0 S0 ψ0 hκ0 A hcut).2.2.1 hsol hSA
    have hpt : ∀ x, x ≠ .goal → ψ0 x = 0 := fun x hx =>
      hdec x (Finset.mem_erase.mpr ⟨hx, Finset.mem_univ x⟩)
    refine ⟨hpt, ?_⟩
    ext x
    unfold myopicOpenField
    by_cases hx : x = .goal
    · simp [hx]
    · simp [hx, hpt x hx]
  -- Part (a1): Concrete symmetric myopic locked-door decoupling
  have hmyop_uniq := (screenedLaplacian_bijective (wingLockedCoupling B)
    (wingLockedCoupling_symm B) (le_of_lt hD) (fun _ => κ) (fun _ => hκ)).2 (wingMyopicSource a)
  have hmyop_zero : ∀ ψ_myop : WingSite B → ℝ,
      screenedLaplacian (wingLockedCoupling B) D (fun _ => κ) ψ_myop = wingMyopicSource a →
      myopicOpenField ψ_myop = 0 ∧
      ψ_myop .hub = 0 ∧
      (∀ w : Fin B, ψ_myop (.entry w) = 0 ∧ ψ_myop (.tip w) = 0) := by
    intro ψ_myop hsol
    have hres := hlocked_open0 (wingLockedCoupling B) (fun _ => κ) (wingMyopicSource a) ψ_myop
      (wingLockedCoupling_symm B) (fun u _ => by cases u <;> simp [wingLockedCoupling])
      (fun _ => hκ) (fun x hx => by simp [wingMyopicSource, hx]) hsol
    exact ⟨hres.2, hres.1 .hub (by intro h; cases h),
      fun w => ⟨hres.1 (.entry w) (by intro h; cases h), hres.1 (.tip w) (by intro h; cases h)⟩⟩
  -- Part (a2): Load-bearing w_star-dependent myopic family policy collapse
  have hfamily : ∀ (Gf : Fin B → Coupling (WingSite B)) (κf Sf ψf : Fin B → WingSite B → ℝ),
      (∀ w u v, Gf w u v = Gf w v u) →
      (∀ w u, u ≠ .goal → Gf w u .goal = 0) →
      (∀ w x, 0 < κf w x) →
      (∀ w x, x ≠ .goal → Sf w x = 0) →
      (∀ w, screenedLaplacian (Gf w) D (κf w) (ψf w) = Sf w) →
      (∀ w_star : Fin B, myopicOpenField (ψf w_star) = 0) ∧
      (∀ π : (WingSite B → ℝ) → (Fin B → ℝ),
        (∀ f, (∀ w, 0 ≤ π f w) ∧ ∑ w : Fin B, π f w = 1) →
        (1 / (B : ℝ)) * (∑ w_star : Fin B, π (myopicOpenField (ψf w_star)) w_star) = 1 / (B : ℝ) ∧
        (1 / (B : ℝ)) * (∑ w_star : Fin B, (1 - π (myopicOpenField (ψf w_star)) w_star))
          = ((B : ℝ) - 1) / (B : ℝ) ∧
        (1 / (B : ℝ)) ≤ 1 / 2 ∧ (1 / 2 : ℝ) ≤ ((B : ℝ) - 1) / (B : ℝ)) ∧
      (∀ π_det : (WingSite B → ℝ) → Fin B,
        (1 / (B : ℝ)) * (∑ w_star : Fin B,
          if π_det (myopicOpenField (ψf w_star)) = w_star then (1 : ℝ) else 0) = 1 / (B : ℝ) ∧
        (1 / (B : ℝ)) * (∑ w_star : Fin B,
          if π_det (myopicOpenField (ψf w_star)) ≠ w_star then (1 : ℝ) else 0)
          = ((B : ℝ) - 1) / (B : ℝ)) := by
    intro Gf κf Sf ψf hsym hcut hκf hSf hsolf
    have hopen0 : ∀ w_star : Fin B, myopicOpenField (ψf w_star) = 0 := fun w_star =>
      (hlocked_open0 (Gf w_star) (κf w_star) (Sf w_star) (ψf w_star)
        (hsym w_star) (hcut w_star) (hκf w_star) (hSf w_star) (hsolf w_star)).2
    refine ⟨hopen0, fun π hπ => ?_, fun π_det => ?_⟩
    · simp_rw [hopen0]
      exact uniform_oneshot_choice_exact_average hB (π 0) (hπ 0).1 (hπ 0).2
    · simp_rw [hopen0]
      let q : Fin B → ℝ := fun w => if π_det 0 = w then 1 else 0
      have hq_nn : ∀ w, 0 ≤ q w := fun w => by unfold q; split_ifs <;> norm_num
      have hq_sum : ∑ w : Fin B, q w = 1 := by simp [q]
      have h := uniform_oneshot_choice_exact_average hB q hq_nn hq_sum
      refine ⟨h.1, ?_⟩
      have hrewrite : (∑ w_star : Fin B, if π_det 0 ≠ w_star then (1 : ℝ) else 0)
          = ∑ w_star : Fin B, (1 - q w_star) := by
        refine Finset.sum_congr rfl fun w _ => ?_
        by_cases hw : π_det 0 = w <;> simp [q, hw]
      rw [hrewrite]
      exact h.2.1
  -- Part (b): Coupled two-sheet unique strict identification
  refine ⟨⟨hmyop_uniq, hmyop_zero⟩, hfamily, fun w_star γ₀ hγ₀ => ?_⟩
  dsimp only
  set g_sh : Fin 2 → Coupling (WingSite B) :=
    fun s => if s = 0 then wingLockedCoupling B else wingUnlockedCoupling B
  set G := wingTwoSheetCoupling w_star γ₀
  have hg_symm : ∀ s u v, g_sh s u v = g_sh s v u := by
    intro s u v; fin_cases s
    · exact wingLockedCoupling_symm B u v
    · exact wingUnlockedCoupling_symm B u v
  have hG_symm : ∀ x y, G x y = G y x :=
    productCoupling_symm g_sh hg_symm (fun _ => .tip w_star) (fun _ => γ₀)
  have hG_uniq := (screenedLaplacian_bijective G hG_symm (le_of_lt hD)
    (fun _ => κ) (fun _ => hκ)).2 (wingTwoSheetSource a)
  refine ⟨hG_uniq, fun ψ hsol => ?_⟩
  have hS_nn : ∀ x : WingSite B × Fin 2, 0 ≤ wingTwoSheetSource a x := by
    intro x; unfold wingTwoSheetSource; split_ifs <;> linarith
  have hS_goal : 0 < wingTwoSheetSource (B := B) a (.goal, 1) := by simp [wingTwoSheetSource, ha]
  -- Explicit reachability chain from (.goal, 1) to every non-goal site on sheet 0
  have hstep1 : bondStep G (.goal, 1) (.hub, 1) := by
    simp [bondStep, G, wingTwoSheetCoupling, productCoupling, wingUnlockedCoupling]
  have hstep2 : bondStep G (.hub, 1) (.entry w_star, 1) := by
    simp [bondStep, G, wingTwoSheetCoupling, productCoupling, wingUnlockedCoupling,
      wingLockedCoupling]
  have hstep3 : bondStep G (.entry w_star, 1) (.tip w_star, 1) := by
    simp [bondStep, G, wingTwoSheetCoupling, productCoupling, wingUnlockedCoupling,
      wingLockedCoupling]
  have hstep4 : bondStep G (.tip w_star, 1) (.tip w_star, 0) := by
    unfold bondStep G wingTwoSheetCoupling
    rw [show (1 : Fin 2) = (0 : Fin 1).succ from rfl,
      show (0 : Fin 2) = (0 : Fin 1).castSucc from rfl,
      productCoupling_portal_rev]
    exact hγ₀
  have hstep5 : bondStep G (.tip w_star, 0) (.entry w_star, 0) := by
    simp [bondStep, G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
  have hstep6 : bondStep G (.entry w_star, 0) (.hub, 0) := by
    simp [bondStep, G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
  have hr_tip_star : Relation.ReflTransGen (bondStep G) (.goal, 1) (.tip w_star, 0) :=
    ((((Relation.ReflTransGen.refl.tail hstep1).tail hstep2).tail hstep3).tail hstep4)
  have hr_entry_star : Relation.ReflTransGen (bondStep G) (.goal, 1) (.entry w_star, 0) :=
    hr_tip_star.tail hstep5
  have hr_hub : Relation.ReflTransGen (bondStep G) (.goal, 1) (.hub, 0) :=
    hr_entry_star.tail hstep6
  have hr_entry : ∀ w : Fin B, Relation.ReflTransGen (bondStep G) (.goal, 1) (.entry w, 0) := by
    intro w
    refine hr_hub.tail ?_
    simp [bondStep, G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
  have hr_tip : ∀ w : Fin B, Relation.ReflTransGen (bondStep G) (.goal, 1) (.tip w, 0) := by
    intro w
    refine (hr_entry w).tail ?_
    simp [bondStep, G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
  have hpos_of : ∀ x, Relation.ReflTransGen (bondStep G) (.goal, 1) x → 0 < ψ x := fun x hr =>
    strict_positivity_on_connected_component G hG_symm hD (fun _ => κ) (wingTwoSheetSource a) ψ
      (fun _ => hκ) hS_nn hsol hS_goal hr
  have hhub_pos : 0 < ψ (.hub, 0) := hpos_of _ hr_hub
  have hentry_pos : ∀ w : Fin B, 0 < ψ (.entry w, 0) := fun w => hpos_of _ (hr_entry w)
  have htip_pos : ∀ w : Fin B, 0 < ψ (.tip w, 0) := fun w => hpos_of _ (hr_tip w)
  -- Helper: expand the sheet-0 Laplacian equation at non-portal sites
  have heq_tip_decoy : ∀ w : Fin B, w ≠ w_star →
      D * (ψ (.tip w, 0) - ψ (.entry w, 0)) + κ * ψ (.tip w, 0) = 0 := by
    intro w hw
    have h := congrFun hsol (.tip w, 0)
    unfold screenedLaplacian at h
    rw [Fintype.sum_prod_type_right, Fin.sum_univ_two] at h
    have hs1 : ∑ v : WingSite B, (G (.tip w, 0) (v, 1) : ℝ) * (ψ (.tip w, 0) - ψ (v, 1)) = 0 := by
      refine Finset.sum_eq_zero fun v _ => ?_
      have hG0 : G (.tip w, 0) (v, 1) = 0 := by
        by_cases hv : WingSite.tip w = v
        · rw [← hv]
          simp [G, wingTwoSheetCoupling, productCoupling, portalWeight, hw]
        · simp [G, wingTwoSheetCoupling, productCoupling, hv]
      rw [hG0]; simp
    have hs0 : ∑ v : WingSite B, (G (.tip w, 0) (v, 0) : ℝ) * (ψ (.tip w, 0) - ψ (v, 0))
        = ψ (.tip w, 0) - ψ (.entry w, 0) := by
      rw [sum_wingSite]
      have hentry_sum : ∑ u : Fin B, (G (.tip w, 0) (.entry u, 0) : ℝ) *
            (ψ (.tip w, 0) - ψ (.entry u, 0))
          = ψ (.tip w, 0) - ψ (.entry w, 0) := by
        rw [Finset.sum_eq_single w]
        · simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
        · intro u _ hu
          simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling, Ne.symm hu]
        · intro hm; exact absurd (Finset.mem_univ w) hm
      have htip_sum : ∑ u : Fin B, (G (.tip w, 0) (.tip u, 0) : ℝ) *
            (ψ (.tip w, 0) - ψ (.tip u, 0)) = 0 := by
        refine Finset.sum_eq_zero fun u _ => by
          simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      have hhub0 : (G (.tip w, 0) (.hub, 0) : ℝ) = 0 := by
        simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      have hgoal0 : (G (.tip w, 0) (.goal, 0) : ℝ) = 0 := by
        simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      rw [hentry_sum, htip_sum, hhub0, hgoal0]
      ring
    rw [hs0, hs1, add_zero] at h
    simpa [wingTwoSheetSource] using h
  have heq_entry : ∀ w : Fin B,
      D * ((ψ (.entry w, 0) - ψ (.hub, 0)) + (ψ (.entry w, 0) - ψ (.tip w, 0)))
        + κ * ψ (.entry w, 0) = 0 := by
    intro w
    have h := congrFun hsol (.entry w, 0)
    unfold screenedLaplacian at h
    rw [Fintype.sum_prod_type_right, Fin.sum_univ_two] at h
    have hs1 : ∑ v : WingSite B, (G (.entry w, 0) (v, 1) : ℝ) * (ψ (.entry w, 0) - ψ (v, 1)) = 0 := by
      refine Finset.sum_eq_zero fun v _ => ?_
      have hG0 : G (.entry w, 0) (v, 1) = 0 := by
        by_cases hv : WingSite.entry w = v
        · rw [← hv]
          simp [G, wingTwoSheetCoupling, productCoupling, portalWeight]
        · simp [G, wingTwoSheetCoupling, productCoupling, hv]
      rw [hG0]; simp
    have hs0 : ∑ v : WingSite B, (G (.entry w, 0) (v, 0) : ℝ) * (ψ (.entry w, 0) - ψ (v, 0))
        = (ψ (.entry w, 0) - ψ (.hub, 0)) + (ψ (.entry w, 0) - ψ (.tip w, 0)) := by
      rw [sum_wingSite]
      have hentry_sum : ∑ u : Fin B, (G (.entry w, 0) (.entry u, 0) : ℝ) *
            (ψ (.entry w, 0) - ψ (.entry u, 0)) = 0 := by
        refine Finset.sum_eq_zero fun u _ => by
          simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      have htip_sum : ∑ u : Fin B, (G (.entry w, 0) (.tip u, 0) : ℝ) *
            (ψ (.entry w, 0) - ψ (.tip u, 0))
          = ψ (.entry w, 0) - ψ (.tip w, 0) := by
        rw [Finset.sum_eq_single w]
        · simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
        · intro u _ hu
          simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling, Ne.symm hu]
        · intro hm; exact absurd (Finset.mem_univ w) hm
      have hhub1 : (G (.entry w, 0) (.hub, 0) : ℝ) = 1 := by
        simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      have hgoal0 : (G (.entry w, 0) (.goal, 0) : ℝ) = 0 := by
        simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      rw [hentry_sum, htip_sum, hhub1, hgoal0]
      ring
    rw [hs0, hs1, add_zero] at h
    simpa [wingTwoSheetSource] using h
  have heq_hub : D * (∑ w : Fin B, (ψ (.hub, 0) - ψ (.entry w, 0))) + κ * ψ (.hub, 0) = 0 := by
    have h := congrFun hsol (.hub, 0)
    unfold screenedLaplacian at h
    rw [Fintype.sum_prod_type_right, Fin.sum_univ_two] at h
    have hs1 : ∑ v : WingSite B, (G (.hub, 0) (v, 1) : ℝ) * (ψ (.hub, 0) - ψ (v, 1)) = 0 := by
      refine Finset.sum_eq_zero fun v _ => ?_
      have hG0 : G (.hub, 0) (v, 1) = 0 := by
        by_cases hv : WingSite.hub = v
        · rw [← hv]
          simp [G, wingTwoSheetCoupling, productCoupling, portalWeight]
        · simp [G, wingTwoSheetCoupling, productCoupling, hv]
      rw [hG0]; simp
    have hs0 : ∑ v : WingSite B, (G (.hub, 0) (v, 0) : ℝ) * (ψ (.hub, 0) - ψ (v, 0))
        = ∑ w : Fin B, (ψ (.hub, 0) - ψ (.entry w, 0)) := by
      rw [sum_wingSite]
      have hentry_sum : ∑ u : Fin B, (G (.hub, 0) (.entry u, 0) : ℝ) *
            (ψ (.hub, 0) - ψ (.entry u, 0))
          = ∑ u : Fin B, (ψ (.hub, 0) - ψ (.entry u, 0)) := by
        refine Finset.sum_congr rfl fun u _ => by
          simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      have htip_sum : ∑ u : Fin B, (G (.hub, 0) (.tip u, 0) : ℝ) *
            (ψ (.hub, 0) - ψ (.tip u, 0)) = 0 := by
        refine Finset.sum_eq_zero fun u _ => by
          simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      have hhub0 : (G (.hub, 0) (.hub, 0) : ℝ) = 0 := by
        simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      have hgoal0 : (G (.hub, 0) (.goal, 0) : ℝ) = 0 := by
        simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      rw [hentry_sum, htip_sum, hhub0, hgoal0]
      ring
    rw [hs0, hs1, add_zero] at h
    simpa [wingTwoSheetSource] using h
  have heq_tip_star :
      D * ((ψ (.tip w_star, 0) - ψ (.entry w_star, 0))
        + (γ₀ : ℝ) * (ψ (.tip w_star, 0) - ψ (.tip w_star, 1)))
        + κ * ψ (.tip w_star, 0) = 0 := by
    have h := congrFun hsol (.tip w_star, 0)
    unfold screenedLaplacian at h
    rw [Fintype.sum_prod_type_right, Fin.sum_univ_two] at h
    have hs1 : ∑ v : WingSite B, (G (.tip w_star, 0) (v, 1) : ℝ) * (ψ (.tip w_star, 0) - ψ (v, 1))
        = (γ₀ : ℝ) * (ψ (.tip w_star, 0) - ψ (.tip w_star, 1)) := by
      rw [Finset.sum_eq_single (WingSite.tip w_star)]
      · have h01 : G (.tip w_star, 0) (.tip w_star, 1) = γ₀ := by
          unfold G wingTwoSheetCoupling
          rw [show (0 : Fin 2) = (0 : Fin 1).castSucc from rfl,
            show (1 : Fin 2) = (0 : Fin 1).succ from rfl]
          exact productCoupling_portal_fwd _ _ _ 0
        rw [h01]
      · intro v _ hv
        simp [G, wingTwoSheetCoupling, productCoupling, Ne.symm hv]
      · intro hm; exact absurd (Finset.mem_univ _) hm
    have hs0 : ∑ v : WingSite B, (G (.tip w_star, 0) (v, 0) : ℝ) * (ψ (.tip w_star, 0) - ψ (v, 0))
        = ψ (.tip w_star, 0) - ψ (.entry w_star, 0) := by
      rw [sum_wingSite]
      have hentry_sum : ∑ u : Fin B, (G (.tip w_star, 0) (.entry u, 0) : ℝ) *
            (ψ (.tip w_star, 0) - ψ (.entry u, 0))
          = ψ (.tip w_star, 0) - ψ (.entry w_star, 0) := by
        rw [Finset.sum_eq_single w_star]
        · simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
        · intro u _ hu
          simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling, Ne.symm hu]
        · intro hm; exact absurd (Finset.mem_univ w_star) hm
      have htip_sum : ∑ u : Fin B, (G (.tip w_star, 0) (.tip u, 0) : ℝ) *
            (ψ (.tip w_star, 0) - ψ (.tip u, 0)) = 0 := by
        refine Finset.sum_eq_zero fun u _ => by
          simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      have hhub0 : (G (.tip w_star, 0) (.hub, 0) : ℝ) = 0 := by
        simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      have hgoal0 : (G (.tip w_star, 0) (.goal, 0) : ℝ) = 0 := by
        simp [G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
      rw [hentry_sum, htip_sum, hhub0, hgoal0]
      ring
    rw [hs0, hs1] at h
    simpa [wingTwoSheetSource] using h
  -- Derive the strict inequality chain!
  have hdecoy_tip_lt : ∀ w : Fin B, w ≠ w_star → ψ (.tip w, 0) < ψ (.entry w, 0) := by
    intro w hw
    have h := heq_tip_decoy w hw
    have hκp : 0 < κ * ψ (.tip w, 0) := mul_pos hκ (htip_pos w)
    nlinarith
  have hdecoy_entry_lt : ∀ w : Fin B, w ≠ w_star → ψ (.entry w, 0) < ψ (.hub, 0) := by
    intro w hw
    have h := heq_entry w
    have ht := hdecoy_tip_lt w hw
    have hκp : 0 < κ * ψ (.entry w, 0) := mul_pos hκ (hentry_pos w)
    nlinarith
  have hhub_lt_star : ψ (.hub, 0) < ψ (.entry w_star, 0) := by
    have hsplit : ∑ w : Fin B, (ψ (.hub, 0) - ψ (.entry w, 0))
        = (ψ (.hub, 0) - ψ (.entry w_star, 0))
          + ∑ w ∈ Finset.univ.erase w_star, (ψ (.hub, 0) - ψ (.entry w, 0)) :=
      (Finset.add_sum_erase Finset.univ _ (Finset.mem_univ w_star)).symm
    have hdecoys_nn : 0 ≤ ∑ w ∈ Finset.univ.erase w_star, (ψ (.hub, 0) - ψ (.entry w, 0)) :=
      Finset.sum_nonneg fun w hw =>
        le_of_lt (sub_pos.mpr (hdecoy_entry_lt w (Finset.mem_erase.mp hw).1))
    have hκp : 0 < κ * ψ (.hub, 0) := mul_pos hκ hhub_pos
    rw [hsplit] at heq_hub
    nlinarith
  have hentry_star_lt_tip : ψ (.entry w_star, 0) < ψ (.tip w_star, 0) := by
    have h := heq_entry w_star
    have hκp : 0 < κ * ψ (.entry w_star, 0) := mul_pos hκ (hentry_pos w_star)
    nlinarith
  have htip_star_lt_s1 : ψ (.tip w_star, 0) < ψ (.tip w_star, 1) := by
    have hκp : 0 < κ * ψ (.tip w_star, 0) := mul_pos hκ (htip_pos w_star)
    have hDγ : 0 < D * (γ₀ : ℝ) := mul_pos hD hγ₀
    nlinarith [heq_tip_star, hentry_star_lt_tip]
  have hflux_star : bondFlux G ψ (.hub, 0) (.entry w_star, 0) =
      ψ (.entry w_star, 0) - ψ (.hub, 0) := by
    simp [bondFlux, G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
  refine ⟨hhub_pos, hhub_lt_star, hentry_star_lt_tip, htip_star_lt_s1,
    by rw [hflux_star]; linarith [hhub_lt_star], fun w hw => ?_⟩
  have hflux_w : bondFlux G ψ (.hub, 0) (.entry w, 0) = ψ (.entry w, 0) - ψ (.hub, 0) := by
    simp [bondFlux, G, wingTwoSheetCoupling, productCoupling, wingLockedCoupling]
  exact ⟨htip_pos w, hdecoy_tip_lt w hw, hdecoy_entry_lt w hw,
    lt_trans (hdecoy_entry_lt w hw) hhub_lt_star, by rw [hflux_w]; linarith [hdecoy_entry_lt w hw]⟩

end MultiWingBranching

/-! ============================================================================
    NON-VACUITY WITNESSES FOR THEOREMS 6 & 7(b)
    (`K = 1` LOCKED-DOOR, `K = 2` TWO-KEY, AND T7(b) NON-EMPTY CHAMBER)
    ============================================================================ -/

section NonVacuityExamples

/-- Kernel-checked non-vacuity witness (`K = 1`): instantiates Theorem 6's full hypothesis
bundle on the 2-wing locked-door maze `WingSite 2` where sheet 0 genuinely cuts off `.goal`
(`wingLockedCoupling 2`), sheet 1 unlocks `.hub ↔ .goal`, and the portal sits at `.tip 0`. -/
example :
    let g : Fin 2 → Coupling (WingSite 2) :=
      fun s => if s = 0 then wingLockedCoupling 2 else wingUnlockedCoupling 2
    let keyOf : Fin 1 → WingSite 2 := fun _ => .tip 0
    let γ : Fin 1 → NNReal := fun _ => 1
    let S : WingSite 2 × Fin 2 → ℝ := wingTwoSheetSource 1
    ∃ ψ : WingSite 2 × Fin 2 → ℝ,
      screenedLaplacian (productCoupling g keyOf γ) 1 (fun _ => 1) ψ = S ∧
      0 < ψ (.hub, 0) ∧
      ψ (.tip 0, 0) < ψ (.tip 0, 1) ∧
      ∃ (m : ℕ) (path : Fin (m + 1) → WingSite 2 × Fin 2) (cross : Fin 1 → Fin m),
        path 0 = (.hub, 0) ∧
        path (Fin.last m) = (.goal, 1) ∧
        StrictMono cross ∧
        path (cross 0).castSucc = (.tip 0, 0) ∧
        path (cross 0).succ = (.tip 0, 1) := by
  dsimp only
  let g : Fin 2 → Coupling (WingSite 2) :=
    fun s => if s = 0 then wingLockedCoupling 2 else wingUnlockedCoupling 2
  let keyOf : Fin 1 → WingSite 2 := fun _ => .tip 0
  let γ : Fin 1 → NNReal := fun _ => 1
  let S : WingSite 2 × Fin 2 → ℝ := wingTwoSheetSource 1
  have hg : ∀ s u v, g s u v = g s v u := by
    intro s u v; fin_cases s
    · exact wingLockedCoupling_symm 2 u v
    · exact wingUnlockedCoupling_symm 2 u v
  obtain ⟨ψ, hsol, _⟩ := (screenedLaplacian_bijective (productCoupling g keyOf γ)
    (productCoupling_symm g hg keyOf γ) (by norm_num : (0 : ℝ) ≤ 1) (fun _ => (1 : ℝ))
    (fun _ => by norm_num)).2 S
  have hreach : ∀ s : Fin 2,
      Relation.ReflTransGen (bondStep (g s)) (stageEntry .hub keyOf s) (stageExit keyOf .goal s) := by
    intro s
    rcases Fin.eq_zero_or_eq_succ s with rfl | ⟨j, rfl⟩
    · have h1 : bondStep (g 0) .hub (.entry 0) := by simp [bondStep, g, wingLockedCoupling]
      have h2 : bondStep (g 0) (.entry 0) (.tip 0) := by simp [bondStep, g, wingLockedCoupling]
      exact (Relation.ReflTransGen.refl.tail h1).tail h2
    · have hj : j = 0 := Subsingleton.elim j 0
      subst hj
      have h1 : bondStep (g 1) (.tip 0) (.entry 0) := by
        simp [bondStep, g, wingUnlockedCoupling, wingLockedCoupling]
      have h2 : bondStep (g 1) (.entry 0) .hub := by
        simp [bondStep, g, wingUnlockedCoupling, wingLockedCoupling]
      have h3 : bondStep (g 1) .hub .goal := by
        simp [bondStep, g, wingUnlockedCoupling]
      exact ((Relation.ReflTransGen.refl.tail h1).tail h2).tail h3
  have hnav := coupled_multisheet_multistage_monotone_navigation g hg keyOf γ
    (fun _ => by norm_num) (by norm_num : (0 : ℝ) < 1) (fun _ => 1) S ψ (fun _ => by norm_num)
    .hub .goal (by simp [S, wingTwoSheetSource])
    (fun x hx => by
      have hx' : x ≠ (.goal, (1 : Fin 2)) := hx
      simp [S, wingTwoSheetSource, hx']) hreach hsol
  obtain ⟨m, path, cross, hp0, hplast, _, hmono, hcross⟩ := hnav.2.2.2.2
  exact ⟨ψ, hsol, hnav.1, (hnav.2.1 0).2.1, m, path, cross, hp0, hplast, hmono,
    (hcross 0).1, (hcross 0).2⟩

/-- Kernel-checked non-vacuity witness (`K = 2`): instantiates Theorem 6's full hypothesis
bundle on a two-key locked-door chain on `Fin 4` (`u₀ = 0`, `keyOf 0 = 1`, `keyOf 1 = 2`,
`goal = 3`), where `g 0` cuts off `{2, 3}`, `g 1` cuts off `{3}`, and `g 2` unlocks `2 ↔ 3`,
certifying strictly ordered crossings `cross 0 < cross 1` through both zero-reward keys. -/
example :
    let g : Fin 3 → Coupling (Fin 4) := fun s i j =>
      if (i.1 + 1 = j.1 ∨ j.1 + 1 = i.1) ∧ max i.1 j.1 ≤ s.1 + 1 then 1 else 0
    let keyOf : Fin 2 → Fin 4 := fun k => ⟨k.1 + 1, by omega⟩
    let γ : Fin 2 → NNReal := fun _ => 1
    let S : Fin 4 × Fin 3 → ℝ := fun x => if x = (3, 2) then 1 else 0
    ∃ ψ : Fin 4 × Fin 3 → ℝ,
      screenedLaplacian (productCoupling g keyOf γ) 1 (fun _ => 1) ψ = S ∧
      0 < ψ (0, 0) ∧
      ∃ (m : ℕ) (path : Fin (m + 1) → Fin 4 × Fin 3) (cross : Fin 2 → Fin m),
        path 0 = (0, 0) ∧
        path (Fin.last m) = (3, 2) ∧
        cross 0 < cross 1 ∧
        path (cross 0).castSucc = (1, 0) ∧ path (cross 0).succ = (1, 1) ∧
        path (cross 1).castSucc = (2, 1) ∧ path (cross 1).succ = (2, 2) := by
  dsimp only
  let g : Fin 3 → Coupling (Fin 4) := fun s i j =>
    if (i.1 + 1 = j.1 ∨ j.1 + 1 = i.1) ∧ max i.1 j.1 ≤ s.1 + 1 then 1 else 0
  let keyOf : Fin 2 → Fin 4 := fun k => ⟨k.1 + 1, by omega⟩
  let γ : Fin 2 → NNReal := fun _ => 1
  let S : Fin 4 × Fin 3 → ℝ := fun x => if x = (3, 2) then 1 else 0
  have hg : ∀ s u v, g s u v = g s v u := by
    intro s u v
    dsimp only [g]
    have h1 : (u.1 + 1 = v.1 ∨ v.1 + 1 = u.1) ↔ (v.1 + 1 = u.1 ∨ u.1 + 1 = v.1) := or_comm
    have h2 : max u.1 v.1 = max v.1 u.1 := max_comm u.1 v.1
    simp only [h1, h2]
  obtain ⟨ψ, hsol, _⟩ := (screenedLaplacian_bijective (productCoupling g keyOf γ)
    (productCoupling_symm g hg keyOf γ) (by norm_num : (0 : ℝ) ≤ 1) (fun _ => (1 : ℝ))
    (fun _ => by norm_num)).2 S
  have hreach : ∀ s : Fin 3,
      Relation.ReflTransGen (bondStep (g s)) (stageEntry (0 : Fin 4) keyOf s)
        (stageExit keyOf (3 : Fin 4) s) := by
    intro s
    fin_cases s
    · refine Relation.ReflTransGen.single ?_
      change 0 < (g 0 0 (keyOf 0) : ℝ)
      simp [g, keyOf]
    · refine Relation.ReflTransGen.single ?_
      change 0 < (g 1 (keyOf 0) (keyOf 1) : ℝ)
      simp [g, keyOf]
    · refine Relation.ReflTransGen.single ?_
      change 0 < (g 2 (keyOf 1) 3 : ℝ)
      simp [g, keyOf]
  have hnav := coupled_multisheet_multistage_monotone_navigation g hg keyOf γ
    (fun _ => by norm_num) (by norm_num : (0 : ℝ) < 1) (fun _ => 1) S ψ (fun _ => by norm_num)
    (0 : Fin 4) (3 : Fin 4) (by simp [S])
    (fun x hx => by
      have hx' : x ≠ ((3 : Fin 4), (2 : Fin 3)) := hx
      simp [S, hx']) hreach hsol
  obtain ⟨m, path, cross, hp0, hplast, _, hmono, hcross⟩ := hnav.2.2.2.2
  refine ⟨ψ, hsol, hnav.1, m, path, cross, hp0, hplast, hmono (by decide : (0 : Fin 2) < 1),
    (hcross 0).1, (hcross 0).2, (hcross 1).1, (hcross 1).2⟩

/-- Kernel-checked non-vacuity witness for Theorem 7(b) with a genuinely non-empty locked chamber
`Aᶜ = {.goal}`: on `WingSite 2`, sheet 0 cuts off `.goal`, sheet 1 opens `.hub ↔ .goal` at the
single door `d = .hub`, the key portal sits at `k = .tip 0`, and the relocated open goal sits at
`.tip 1 ∈ A` on both sheets, certifying `ψ (u, 1) ≤ ψ (u, 0)` on `A` and non-positive portal flux. -/
example :
    let g : Fin 2 → Coupling (WingSite 2) :=
      fun s => if s = 0 then wingLockedCoupling 2 else wingUnlockedCoupling 2
    let S : WingSite 2 × Fin 2 → ℝ := fun x => if x.1 = .tip 1 then 1 else 0
    ∃ ψ : WingSite 2 × Fin 2 → ℝ,
      screenedLaplacian (productCoupling g (fun _ => .tip 0) (fun _ => 1)) 1 (fun _ => 1) ψ = S ∧
      (∀ u : WingSite 2, u ≠ .goal → ψ (u, 1) ≤ ψ (u, 0)) ∧
      bondFlux (productCoupling g (fun _ => .tip 0) (fun _ => 1)) ψ (.tip 0, 0) (.tip 0, 1) ≤ 0 := by
  dsimp only
  let g : Fin 2 → Coupling (WingSite 2) :=
    fun s => if s = 0 then wingLockedCoupling 2 else wingUnlockedCoupling 2
  let S : WingSite 2 × Fin 2 → ℝ := fun x => if x.1 = .tip 1 then 1 else 0
  let A : Finset (WingSite 2) := Finset.univ.erase .goal
  have hg : ∀ s u v, g s u v = g s v u := by
    intro s u v; fin_cases s
    · exact wingLockedCoupling_symm 2 u v
    · exact wingUnlockedCoupling_symm 2 u v
  obtain ⟨ψ, hsol, _⟩ := (screenedLaplacian_bijective
    (productCoupling g (fun _ => .tip 0) (fun _ => 1))
    (productCoupling_symm g hg (fun _ => .tip 0) (fun _ => 1))
    (by norm_num : (0 : ℝ) ≤ 1) (fun _ => (1 : ℝ)) (fun _ => by norm_num)).2 S
  have h7b := coupled_multisheet_self_heals_on_relocation.{0, 0, 0}.2.2.1 g hg A (.tip 0) .hub
    (by simp [A]) (by simp [A])
    (fun u _ v hv => by
      have hv' : v = .goal := by
        simp only [A, Finset.mem_erase, Finset.mem_univ, and_true, not_not] at hv; exact hv
      subst hv'; cases u <;> simp [g, wingLockedCoupling])
    (fun u hu v hv => by
      have hu' : u ≠ .goal := (Finset.mem_erase.mp hu).1
      have hv' : v ≠ .goal := (Finset.mem_erase.mp hv).1
      cases u <;> cases v
      · rfl
      · rfl
      · rfl
      · exact absurd rfl hv'
      · rfl
      · rfl
      · rfl
      · exact absurd rfl hv'
      · rfl
      · rfl
      · rfl
      · exact absurd rfl hv'
      · exact absurd rfl hu'
      · exact absurd rfl hu'
      · exact absurd rfl hu'
      · exact absurd rfl hu')
    (fun u _ v hv hne => by
      have hv' : v = .goal := by
        simp only [A, Finset.mem_erase, Finset.mem_univ, and_true, not_not] at hv; exact hv
      subst hv'
      cases u with
      | hub => rfl
      | entry w => exact absurd (by simp [g, wingUnlockedCoupling, wingLockedCoupling]) hne
      | tip w => exact absurd (by simp [g, wingUnlockedCoupling, wingLockedCoupling]) hne
      | goal => exact absurd (by simp [g, wingUnlockedCoupling, wingLockedCoupling]) hne)
    (fun _ => 1) (by norm_num : (0 : ℝ) < 1) (fun _ => 1) S ψ
    (fun _ => by norm_num) (fun _ _ => le_rfl)
    (fun u _ => ⟨le_rfl, by simp [S]; split_ifs <;> norm_num⟩)
    (fun v hv => by
      have hv' : v = .goal := by
        simp only [A, Finset.mem_erase, Finset.mem_univ, and_true, not_not] at hv; exact hv
      subst hv'; simp [S])
    hsol
  exact ⟨ψ, hsol, fun u hu => h7b.1 u (Finset.mem_erase.mpr ⟨hu, Finset.mem_univ u⟩), h7b.2⟩

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (8 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_terminal_regime_flush_blinds_pre_transition_sheet : NodeMeta :=
  { decl := ``terminal_regime_flush_blinds_pre_transition_sheet, rung := 0, kind := .proven,
    root := .mathematics,
    title := "TERMINAL-REGIME FLUSH OBSTRUCTION & REGIME-PARTITIONED RECOVERY: flushing an unpartitioned forwardElig trace solely into the terminal regime leaves every regime in which no episode terminates unchanged across arbitrary episode batches while dumping misattributed credit into r_term, whereas regime-partitioned traces recover the exact discounted credit sum for every regime simultaneously, conserve total eligibility, and yield non-zero pre-transition consolidation under gamma > 0, rL != 0, and a sign-coherent linear functional",
    paper := "CausalSequenceChaining.lean; WorkingContextDelayedCredit.lean; d422" }

def node_corridor_screening_exponential_attenuation : NodeMeta :=
  { decl := ``corridor_screening_exponential_attenuation, rung := 0, kind := .proven,
    root := .rooted,
    title := "CORRIDOR SCREENING EXPONENTIAL ATTENUATION & NOISE-DROWNING: on a unit-conductance linear corridor Fin (L+1) with D > 0, uniform kappa > 0, and distal goal s0 > 0, unique equilibrium psi exists for every L and attenuates at least exponentially (0 < psi j, psi 0 <= (D/(D+kappa))^L * psi(last L) <= (D/(D+kappa))^L * (s0/kappa)), drowning both psi 0 and local gradient psi 1 - psi 0 below any floor eps > 0 beyond a finite length L0",
    paper := "CausalSequenceChaining.lean; SpatialConductanceNavigation.lean" }

def node_symmetric_wseq_detailed_balance_obstruction : NodeMeta :=
  { decl := ``symmetric_wseq_detailed_balance_obstruction, rung := 0, kind := .proven,
    root := .mathematics,
    title := "SYMMETRIC W_SEQ DETAILED-BALANCE & ZERO-CIRCULATION OBSTRUCTION: every symmetric coupling matrix W has identically zero antisymmetric forward drive, zero circulation around every cycle, and zero detailed-balance net flux under equal occupancy, whereas explicit directed acyclic (m >= 2) and cyclic (m >= 3) chains yield strictly positive forward drive and cycle circulation m*w > 0",
    paper := "CausalSequenceChaining.lean; d421 C4" }

def node_decoupled_maxpeak_bridge_misleads_on_relocation : NodeMeta :=
  { decl := ``decoupled_maxpeak_bridge_misleads_on_relocation, rung := 0, kind := .proven,
    root := .rooted,
    title := "DECOUPLED MAX-PEAK BRIDGE RELOCATION FAILURE: on the 3-site unit-conductance corridor k -- s -- g with uniform kappa > 0 and open goal a > 0 at g, clean screened-Poisson points strictly from s to g, whereas injecting a decoupled bridge b > a at key k yields psi_bad k - psi_bad g = (b - a)/(D + kappa) > 0, flips the steepest-ascent neighbor at s to key k, and reverses the Start-Goal flux sign iff b > a*(2 + kappa/D)",
    paper := "CausalSequenceChaining.lean; SpatialConductanceNavigation.lean; d422" }

def node_coupled_multisheet_causal_laplacian_wellposed : NodeMeta :=
  { decl := ``coupled_multisheet_causal_laplacian_wellposed, rung := 0, kind := .proven,
    root := .rooted,
    title := "COUPLED MULTI-STAGE PRODUCT-GRAPH SCREENED LAPLACIAN WELL-POSEDNESS: symmetric productCoupling on iota x Fin (K+1) proves symmetry and product degree upper bound d_max + 2*gamma_max and lifts five core results of SpatialConductanceNavigation: positive-definiteness, unique equilibrium, unique strict global energy minimum, M-matrix non-negativity, and explicit Euler strict Lyapunov descent",
    paper := "CausalSequenceChaining.lean; SpatialConductanceNavigation.lean" }

def node_coupled_multisheet_multistage_monotone_navigation : NodeMeta :=
  { decl := ``coupled_multisheet_multistage_monotone_navigation, rung := 0, kind := .proven,
    root := .rooted,
    title := "MULTI-STAGE MONOTONE CAUSAL CHAINING THROUGH ZERO-REWARD KEYS: on the (K+1)-sheet symmetric product graph with source solely at (goal, K), equilibrium gives 0 < psi(u0, 0) across all K stages, strict forward portal ascent at every stage k, zero spurious interior maxima at positive non-goal states, and existence of a finite strictly increasing trajectory from (u0, 0) to (goal, K) crossing every zero-reward key portal in strictly increasing causal order",
    paper := "CausalSequenceChaining.lean; SpatialConductanceNavigation.lean" }

def node_coupled_multisheet_self_heals_on_relocation : NodeMeta :=
  { decl := ``coupled_multisheet_self_heals_on_relocation, rung := 0, kind := .proven,
    root := .rooted,
    title := "COUPLED MULTI-SHEET RELOCATION EQUILIBRIUM PROPERTIES (CORRECTED SOURCES): proves zero-source extinction for arbitrary K (coupled) and one-way boundary coupling, non-positive key portal flux psi(k, 1) <= psi(k, 0) for any single-door empty locked chamber with 0 <= S1 <= S0 and kappa0 <= kappa1 on A, and zero-detour open-corner dominance on k -- s -- g when the relocated open goal is sourced equally on both sheets",
    paper := "CausalSequenceChaining.lean; SpatialConductanceNavigation.lean" }

def node_multi_wing_branching_myopic_obstruction : NodeMeta :=
  { decl := ``multi_wing_branching_myopic_obstruction, rung := 0, kind := .proven,
    root := .rooted,
    title := "MULTI-WING BRANCHING MYOPIC OBSTRUCTION VS. TWO-SHEET UNIQUE IDENTIFICATION: on a B-wing symmetric hub maze (B >= 2) with sealed goal chamber, any w_star-dependent locked single-stage family vanishes across hub and all B wings, forcing every one-shot policy reading only the open-region field to have exact uniform-prior hit average 1/B over w_star, whereas the coupled two-sheet Laplacian (given portal at tip w_star) makes the key wing entry the unique strict maximum and sole positive-flux exit from the hub",
    paper := "CausalSequenceChaining.lean; SpatialConductanceNavigation.lean" }

end Foundation.Rung0.CausalSequenceChaining
