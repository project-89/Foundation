/-
Rung 0 (substrate) — GROUNDED NON-ABELIAN WORLD CAUSALITY, GOAL-COUPLED PLANNING VS. `1/K`
GOAL-BLIND BOUND, AND COST-GATED / NOISY-ESTIMATE PLASTICITY OPTIMALITY
(idealized mathematical models motivated by `d414` criteria `WORLD-1`, `WORLD-2`, `THOUGHT-3`, and
`AGENCY-2`; no formal correspondence to empirical `d414` simulation code is certified here).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib +
`BidirectionalPlanningLandscape` + `ActiveQuestioningAgency`):
1. CAUSAL WORLD-ACTION SENSITIVITY (`WORLD-1`-MOTIVATED MODEL):
   * `openLoopNext O_replay t _a := O_replay (t + 1)` models an open-loop replay trace independent
     of action; `leftRegularWorld act s a := act a * s` models a left-regular group world.
   * `open_loop_zero_action_sensitivity` & `open_loop_vs_left_regular_action_sensitivity`:
     contrasts open-loop replay (`euclidDist = 0` for all actions) against a left-regular group
     world under an injective readout (`0 < euclidDist` for every pair of distinct actions `a₁ ≠ a₂`
     from every state `s`).
   * `left_regular_group_world_causal` & `free_group_world_causal`: under left-regular or free
     group actions with injective `act : Action → G`, distinct actions `a₁ ≠ a₂` produce distinct
     next states from EVERY state `s`.
   * `faithful_group_world_causal` & `faithful_not_free_witness`: under any faithful group action
     (`FaithfulSMul G State`), distinct actions separate at SOME state `s`, and the explicit
     `Equiv.Perm (Fin 3)` witness (`swap 0 1` vs. `1` fixing state `2`) proves faithful does NOT
     imply separation at every state.
   * `nonabelian_group_world_order_sensitive` & `free_nonabelian_group_world_order_sensitive`: in
     the left-regular group world (or any free group action), non-commuting actions
     `act a₁ * act a₂ ≠ act a₂ * act a₁` produce strictly distinct 2-step states from every state `s`.
2. GOAL-COUPLED PLANNING REACHABILITY VS. DERIVED `1/K` GOAL-BLIND BOUND (`WORLD-2`/`THOUGHT-3`-MOTIVATED):
   * `projective_planning_reaches_goal`: linking directly to `BidirectionalPlanningLandscape`
     (`bidirectional_plan_energy_lower_bound`, `clamped_start_global_min_iff_reachable`,
     `bidirectional_plan_global_min_iff`), certifies the global lower bound `-((d : ℝ) + lamGoal)`,
     existence of a clamped global-minimum plan reaching any `d`-hop reachable unit goal `y`, and
     that EVERY unit simplex-weighted global minimizer attains `x (Fin.last d) = y`.
   * `goal_blind_vs_goal_coupled_landscape`: direct contrast between `lamGoal = 0` target
     invariance (`goal_off_energy_indep_of_target`) and `lamGoal > 0` strict goal selection
     (`valid_path_strictly_beats_missed_goal`).
   * `goal_off_argmin_target_indep`: any selection rule depending solely on the `lamGoal = 0`
     energy landscape is formally target-independent (`∀ y₁ y₂, sel y₁ = sel y₂`).
   * `uniformTargetSuccess`, `goal_blind_hits_at_most_one`, and
     `goal_blind_uniform_success_le_inv_K`: for ANY target-independent selection rule
     (`∀ y₁ y₂, sel y₁ = sel y₂`) over `K ≥ 1` pairwise-distinct targets `ys : Fin K → (Fin n → ℝ)`,
     `sel` hits at most `1` target, proving the **derived** upper bound
     `uniformTargetSuccess ys sel ≤ 1 / (K : ℝ)`.
   * `projective_planning_strictly_beats_goal_blind_on_K_targets`: over `K ≥ 1` distinct unit
     targets all reachable in `d` hops from `s` with `lamGoal > 0`:
     (a) **universality of `lamGoal > 0`:** EVERY selector returning the endpoint of any unit
         simplex-weighted global minimizer of `planEnergy · · M (ys k) lamGoal` achieves
         **derived** `uniformTargetSuccess ys sel = 1` (which fails at `lamGoal = 0` for `K ≥ 2`),
     (b) **existence / non-vacuity:** a clamped global-minimum selector `sel_plan` exists, and
     (c) **viability dominance:** for `0 < R + pen` and `c_think < (1 - 1 / (K : ℝ)) * (R + pen)`
         (note: for `K = 1`, `1 - 1/K = 0` so this requires `c_think < 0`; for `K ≥ 2`, `c_think ≤ 0`
         suffices automatically by `zero_cost_beats_goal_blind_margin`), goal-coupled planning
         strictly beats any goal-blind selector with net lift at least
         `(1 - 1 / (K : ℝ)) * (R + pen) - c_think > 0`.
3. PER-UPDATE-COST PLASTICITY GATE & NOISY-ESTIMATE REGRET BOUND (`AGENCY-2`-MOTIVATED):
   * For a finite stream of `N` encounters with additive per-step future value gains `g : Fin N → ℝ`
     and per-update cost `c_learn : ℝ`:
     - `policyNetViability g c_learn pol`, `learnAlwaysViability`, `learnNeverViability`,
       `thresholdGateViability`, and attaining policy `thresholdGatePolicy`
       (`policyNetViability_thresholdGate`).
     - `gated_plasticity_dominates_always` (`≥`, strict `>` iff `∃ i, g i < c_learn`).
     - `gated_plasticity_dominates_never` (`≥`, strict `>` iff `∃ i, c_learn < g i`).
     - `gated_plasticity_optimal_over_all_policies`: certifies BOTH exact attainment by
       `thresholdGatePolicy` AND global optimality over all binary policies `pol : Fin N → Bool`
       with exact equality characterization.
     - `noisy_gate_regret_bound`: if the gate uses noisy gain estimates `g_hat : Fin N → ℝ` with
       `|g_hat i - g i| ≤ δ` (`δ ≥ 0`), then (1) for every step outside the `δ`-deadband
       (`δ < |g i - c_learn|`), `thresholdGatePolicy g_hat c_learn i = thresholdGatePolicy g c_learn i`
       (exact per-step agreement / zero regret), and (2) total regret relative to the oracle
       threshold gate is bounded by `δ * #{i : |g i - c_learn| ≤ δ}`.
     - `gated_plasticity_mixed_stream_strict_witness`: explicit `N = 2` stream where
       `Learn-Always = 0`, `Learn-Never = 0`, and `Threshold-Gate = 1 > 0`.

SCOPE (honest; do not round up):
- Idealized mathematical models motivated by `d414` (`WORLD-1`, `WORLD-2`, `THOUGHT-3`, `AGENCY-2`);
  no formal correspondence to empirical `d414` simulation code or trajectories is certified here.
- Part 1 distinguishes left-regular / free actions (separation at every state `s`) from general
  faithful actions (separation at some state `s`, witnessed by `faithful_not_free_witness`).
- Part 2 analyzes global minima of `planEnergy` and uniform target success over `K` distinct
  reachable targets; it does not prove gradient-descent convergence.
- Part 3 assumes additive per-step gains `g i` and per-update cost `c_learn` (with no hard global
  update-count budget constraint), plus uniform estimation error `|g_hat i - g i| ≤ δ` in
  `noisy_gate_regret_bound`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BidirectionalPlanningLandscape
import Foundation.Rung0_Substrate.ActiveQuestioningAgency

namespace Foundation.Rung0.NonAbelianWorldViability

open Foundation.Meta
open Foundation.Rung0.BidirectionalPlanningLandscape
  (IsUnitVec IsSimplex IsOrthogonal blendedOp planEnergy discreteRollout
   bidirectional_plan_energy_lower_bound bidirectional_plan_global_min_iff
   clamped_start_global_min_iff_reachable goal_off_energy_indep_of_target
   valid_path_strictly_beats_missed_goal)
open Foundation.Rung0.ActiveQuestioningAgency
  (euclidDist sqDist sqDist_eq_zero_iff euclidDist_nonneg actUtility)
open scoped Matrix BigOperators

/-! ## Part 1: Causal World-Action Sensitivity (`WORLD-1`-Motivated Model) -/

/-- Open-loop replay transition: advances along a fixed trace `O_replay : ℕ → State` completely
independently of the chosen action `a : Action`. -/
def openLoopNext {State Action : Type*} (O_replay : ℕ → State) (t : ℕ) (_a : Action) : State :=
  O_replay (t + 1)

/-- Open-loop replay has identically zero action sensitivity (both in state and Euclidean readout). -/
theorem open_loop_zero_action_sensitivity {State Action : Type*} {n : ℕ}
    (O_replay : ℕ → State) (t : ℕ) (a₁ a₂ : Action) (readout : State → (Fin n → ℝ)) :
    openLoopNext O_replay t a₁ = openLoopNext O_replay t a₂ ∧
    euclidDist (readout (openLoopNext O_replay t a₁)) (readout (openLoopNext O_replay t a₂)) = 0 := by
  refine ⟨rfl, ?_⟩
  simp [openLoopNext, euclidDist, sqDist]

/-- Left-regular group world transition `T s a := act a * s` on `State := G`. -/
def leftRegularWorld {G Action : Type*} [Mul G] (act : Action → G) (s : G) (a : Action) : G :=
  act a * s

/-- **LEFT-REGULAR GROUP WORLD CAUSAL SENSITIVITY:**
in a left-regular group world `T s a = act a * s` with injective action map `act : Action → G`,
distinct actions `a₁ ≠ a₂` produce strictly distinct next states `T s a₁ ≠ T s a₂` for EVERY
state `s : G`. -/
theorem left_regular_group_world_causal {G Action : Type*} [Group G]
    (act : Action → G) (hinj : Function.Injective act)
    {a₁ a₂ : Action} (hne : a₁ ≠ a₂) (s : G) :
    leftRegularWorld act s a₁ ≠ leftRegularWorld act s a₂ := by
  intro h
  exact hne (hinj (mul_right_cancel h))

/-- **OPEN-LOOP REPLAY VS. LEFT-REGULAR GROUP WORLD CONTRAST:**
for any injective action map `act : Action → G`, any injective Euclidean readout
`readout : G → (Fin n → ℝ)`, and any distinct actions `a₁ ≠ a₂`:
- Any open-loop replay trace `O_replay` has identically `0` Euclidean action sensitivity;
- The left-regular group world has strictly positive Euclidean action sensitivity `0 < euclidDist`
  from EVERY state `s : G`. -/
theorem open_loop_vs_left_regular_action_sensitivity {G Action : Type*} [Group G] {n : ℕ}
    (O_replay : ℕ → G) (t : ℕ)
    (act : Action → G) (hact : Function.Injective act)
    (readout : G → (Fin n → ℝ)) (hread : Function.Injective readout)
    {a₁ a₂ : Action} (hne : a₁ ≠ a₂) (s : G) :
    euclidDist (readout (openLoopNext O_replay t a₁)) (readout (openLoopNext O_replay t a₂)) = 0 ∧
    0 < euclidDist (readout (leftRegularWorld act s a₁)) (readout (leftRegularWorld act s a₂)) := by
  refine ⟨(open_loop_zero_action_sensitivity O_replay t a₁ a₂ readout).2, ?_⟩
  have hne_state : leftRegularWorld act s a₁ ≠ leftRegularWorld act s a₂ :=
    left_regular_group_world_causal act hact hne s
  have hne_vec : readout (leftRegularWorld act s a₁) ≠ readout (leftRegularWorld act s a₂) :=
    fun h => hne_state (hread h)
  have hnn := euclidDist_nonneg (readout (leftRegularWorld act s a₁))
    (readout (leftRegularWorld act s a₂))
  refine lt_of_le_of_ne hnn ?_
  intro h0
  have hsq : sqDist (readout (leftRegularWorld act s a₁))
      (readout (leftRegularWorld act s a₂)) = 0 := by
    have hsq' : euclidDist (readout (leftRegularWorld act s a₁))
        (readout (leftRegularWorld act s a₂)) ^ 2 = 0 := by
      rw [← h0]; norm_num
    rwa [Foundation.Rung0.ActiveQuestioningAgency.euclidDist_sq] at hsq'
  exact hne_vec ((sqDist_eq_zero_iff _ _).mp hsq)

/-- **FREE GROUP ACTION WORLD CAUSAL SENSITIVITY:**
when `G` acts freely at state `s` (`∀ g, g • s = s → g = 1`) and `act : Action → G` is injective,
distinct actions `a₁ ≠ a₂` produce strictly distinct next states `act a₁ • s ≠ act a₂ • s`. -/
theorem free_group_world_causal {G State Action : Type*} [Group G] [MulAction G State]
    {s : State} (hfree : ∀ g : G, g • s = s → g = 1)
    (act : Action → G) (hinj : Function.Injective act)
    {a₁ a₂ : Action} (hne : a₁ ≠ a₂) :
    act a₁ • s ≠ act a₂ • s := by
  intro h
  have h1 : ((act a₂)⁻¹ * act a₁) • s = s := by
    rw [mul_smul, h, inv_smul_smul]
  have heq : (act a₂)⁻¹ * act a₁ = 1 := hfree _ h1
  have hact : act a₁ = act a₂ := (inv_mul_eq_one.mp heq).symm
  exact hne (hinj hact)

/-- **FAITHFUL GROUP ACTION WORLD CAUSAL SENSITIVITY:**
for ANY faithful group action (`FaithfulSMul G State`) with injective action encoding
`act : Action → G`, distinct actions `a₁ ≠ a₂` are causally distinguishable at SOME state
`s : State` (`∃ s, act a₁ • s ≠ act a₂ • s`). -/
theorem faithful_group_world_causal {G State Action : Type*} [Group G] [MulAction G State]
    [FaithfulSMul G State]
    (act : Action → G) (hinj : Function.Injective act)
    {a₁ a₂ : Action} (hne : a₁ ≠ a₂) :
    ∃ s : State, act a₁ • s ≠ act a₂ • s := by
  by_contra hall
  push Not at hall
  have hact : act a₁ = act a₂ := eq_of_smul_eq_smul hall
  exact hne (hinj hact)

/-- **FAITHFUL-VS-FREE SEPARATION WITNESS:**
`Equiv.Perm (Fin 3)` acts faithfully on `Fin 3` (`FaithfulSMul (Equiv.Perm (Fin 3)) (Fin 3)`),
yet the distinct group elements `swap 0 1 ≠ 1` yield the exact same next state on `2 : Fin 3`,
certifying that faithfulness alone does NOT imply action separation at every state. -/
theorem faithful_not_free_witness :
    let g₁ : Equiv.Perm (Fin 3) := Equiv.swap 0 1
    let g₂ : Equiv.Perm (Fin 3) := 1
    FaithfulSMul (Equiv.Perm (Fin 3)) (Fin 3) ∧
    g₁ ≠ g₂ ∧ g₁ • (2 : Fin 3) = g₂ • (2 : Fin 3) ∧
    (∃ s : Fin 3, g₁ • s ≠ g₂ • s) := by
  dsimp only
  refine ⟨inferInstance, by decide, by decide, ⟨0, by decide⟩⟩

/-- **NON-ABELIAN ORDER SENSITIVITY (LEFT-REGULAR GROUP WORLD):**
in the left-regular group world `T s a := act a * s`, whenever `act a₁ * act a₂ ≠ act a₂ * act a₁`,
executing `a₁` then `a₂` vs. `a₂` then `a₁` yields strictly distinct final states from EVERY
initial state `s : G`. -/
theorem nonabelian_group_world_order_sensitive {G Action : Type*} [Group G]
    (act : Action → G) {a₁ a₂ : Action} (hnc : act a₁ * act a₂ ≠ act a₂ * act a₁) (s : G) :
    leftRegularWorld act (leftRegularWorld act s a₁) a₂ ≠
      leftRegularWorld act (leftRegularWorld act s a₂) a₁ := by
  intro h
  unfold leftRegularWorld at h
  rw [← mul_assoc, ← mul_assoc] at h
  exact hnc (mul_right_cancel h).symm

/-- **NON-ABELIAN ORDER SENSITIVITY (FREE GROUP ACTION):**
under any free group action at state `s` (`∀ g, g • s = s → g = 1`), non-commuting actions
`act a₁ * act a₂ ≠ act a₂ * act a₁` yield strictly distinct 2-step states
`act a₂ • (act a₁ • s) ≠ act a₁ • (act a₂ • s)`. -/
theorem free_nonabelian_group_world_order_sensitive {G State Action : Type*} [Group G]
    [MulAction G State] {s : State} (hfree : ∀ g : G, g • s = s → g = 1)
    (act : Action → G) {a₁ a₂ : Action} (hnc : act a₁ * act a₂ ≠ act a₂ * act a₁) :
    act a₂ • (act a₁ • s) ≠ act a₁ • (act a₂ • s) := by
  intro h
  rw [← mul_smul, ← mul_smul] at h
  have h1 : ((act a₁ * act a₂)⁻¹ * (act a₂ * act a₁)) • s = s := by
    rw [mul_smul, h, inv_smul_smul]
  have heq := hfree _ h1
  exact hnc (inv_mul_eq_one.mp heq)

/-! ## Part 2: Goal-Coupled Planning Reachability vs. Derived `1/K` Goal-Blind Bound -/

/-- **GOAL-COUPLED BIDIRECTIONAL PLANNING REACHABILITY:**
linking directly to `BidirectionalPlanningLandscape`: for orthogonal generators `M`, unit start `s`,
unit target `y`, and `lamGoal > 0`:
1. `-((d : ℝ) + lamGoal)` is a universal global lower bound on `planEnergy` over all unit
   trajectories and simplex weights;
2. If `y` is reachable from `s` in `d` discrete hops, there exists a clamped global-minimum plan
   `(x, α)` (`x 0 = s`, `planEnergy x α M y lamGoal = -(d + lamGoal)`) hitting `x (Fin.last d) = y`;
3. EVERY unit simplex-weighted global minimizer `(x', α')` attains the exact target
   `x' (Fin.last d) = y`. -/
theorem projective_planning_reaches_goal {d n m : ℕ}
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ) (hM : ∀ k : Fin m, IsOrthogonal (M k))
    (s y : Fin n → ℝ) (hs : IsUnitVec s) (hy : IsUnitVec y)
    {lamGoal : ℝ} (hlam : 0 < lamGoal)
    (hreach : ∃ a : Fin d → Fin m, discreteRollout M a s (Fin.last d) = y) :
    (∀ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
      (∀ t : Fin (d + 1), IsUnitVec (x t)) →
      (∀ t : Fin d, IsSimplex (α t)) →
      -((d : ℝ) + lamGoal) ≤ planEnergy x α M y lamGoal) ∧
    (∃ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
      x 0 = s ∧
      (∀ t : Fin (d + 1), IsUnitVec (x t)) ∧
      (∀ t : Fin d, IsSimplex (α t)) ∧
      planEnergy x α M y lamGoal = -((d : ℝ) + lamGoal) ∧
      x (Fin.last d) = y) ∧
    (∀ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
      (∀ t : Fin (d + 1), IsUnitVec (x t)) →
      (∀ t : Fin d, IsSimplex (α t)) →
      planEnergy x α M y lamGoal = -((d : ℝ) + lamGoal) →
      x (Fin.last d) = y) := by
  obtain ⟨x, α, hx0, hx, hα, hmin⟩ :=
    (clamped_start_global_min_iff_reachable M hM s y hs hy hlam).mpr hreach
  have hhit : x (Fin.last d) = y :=
    ((bidirectional_plan_global_min_iff x α M y hlam hx hy hα hM).mp hmin).2.2
  refine ⟨fun x' α' hx' hα' =>
      bidirectional_plan_energy_lower_bound x' α' M y (le_of_lt hlam) hx' hy hα' hM,
    ⟨x, α, hx0, hx, hα, hmin, hhit⟩, ?_⟩
  intro x' α' hx' hα' hmin'
  exact ((bidirectional_plan_global_min_iff x' α' M y hlam hx' hy hα' hM).mp hmin').2.2

/-- **GOAL-OFF BLINDNESS VS. GOAL-COUPLED SELECTION:**
when `lamGoal = 0`, `planEnergy` is identically invariant across all targets `y, y_alt`; when
`lamGoal > 0`, any valid unit path hitting `y` strictly lowers `planEnergy` below any unit
simplex-weighted trajectory ending at `x_miss (Fin.last d) ≠ y`. -/
theorem goal_blind_vs_goal_coupled_landscape {d n m : ℕ}
    (x_valid x_miss : Fin (d + 1) → (Fin n → ℝ))
    (α_valid α_miss : Fin d → (Fin m → ℝ))
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (y y_alt : Fin n → ℝ) {lamGoal : ℝ} (hlam : 0 < lamGoal)
    (hx_v : ∀ t : Fin (d + 1), IsUnitVec (x_valid t))
    (hx_m : ∀ t : Fin (d + 1), IsUnitVec (x_miss t))
    (hy : IsUnitVec y)
    (hα_v : ∀ t : Fin d, IsSimplex (α_valid t))
    (hα_m : ∀ t : Fin d, IsSimplex (α_miss t))
    (hM : ∀ k : Fin m, IsOrthogonal (M k))
    (hvalid : ∀ t : Fin d, (blendedOp (α_valid t) M) *ᵥ x_valid t.castSucc = x_valid t.succ)
    (hreach : x_valid (Fin.last d) = y)
    (hmiss : x_miss (Fin.last d) ≠ y) :
    planEnergy x_miss α_miss M y 0 = planEnergy x_miss α_miss M y_alt 0 ∧
    planEnergy x_valid α_valid M y lamGoal < planEnergy x_miss α_miss M y lamGoal :=
  ⟨(goal_off_energy_indep_of_target x_miss α_miss M y y_alt).1,
   (valid_path_strictly_beats_missed_goal x_valid x_miss α_valid α_miss M y hlam
      hx_v hx_m hy hα_v hα_m hM hvalid hreach hmiss).2.2.2⟩

/-- **GOAL-OFF ARGMIN RULES ARE TARGET-INDEPENDENT:**
any selection functional `chooseFromEnergy` that depends solely on the `lamGoal = 0` planning
energy landscape `fun x α => planEnergy x α M y 0` is identically target-independent. -/
theorem goal_off_argmin_target_indep {d n m : ℕ} {β : Type*}
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ)
    (chooseFromEnergy :
      ((Fin (d + 1) → (Fin n → ℝ)) → (Fin d → (Fin m → ℝ)) → ℝ) → β)
    (y₁ y₂ : Fin n → ℝ) :
    chooseFromEnergy (fun x α => planEnergy x α M y₁ 0) =
      chooseFromEnergy (fun x α => planEnergy x α M y₂ 0) := by
  congr 1
  funext x α
  exact (goal_off_energy_indep_of_target x α M y₁ y₂).1

/-- Uniform-target success probability of an endpoint-selection policy
`sel : (Fin n → ℝ) → (Fin n → ℝ)` across `K` targets `ys : Fin K → (Fin n → ℝ)`. -/
noncomputable def uniformTargetSuccess {K n : ℕ}
    (ys : Fin K → (Fin n → ℝ)) (sel : (Fin n → ℝ) → (Fin n → ℝ)) : ℝ := by
  classical
  exact ((Finset.univ.filter fun k : Fin K => sel (ys k) = ys k).card : ℝ) / (K : ℝ)

/-- Any target-independent selector (`∀ y₁ y₂, sel y₁ = sel y₂`, licensed by `lamGoal = 0` target
invariance) hits at most one of `K` pairwise-distinct targets `ys`. -/
theorem goal_blind_hits_at_most_one {K n : ℕ}
    (ys : Fin K → (Fin n → ℝ)) (hys : Function.Injective ys)
    (sel : (Fin n → ℝ) → (Fin n → ℝ)) (hblind : ∀ y₁ y₂ : Fin n → ℝ, sel y₁ = sel y₂)
    [DecidablePred fun k : Fin K => sel (ys k) = ys k] :
    (Finset.univ.filter fun k : Fin K => sel (ys k) = ys k).card ≤ 1 := by
  refine Finset.card_le_one.mpr ?_
  intro k₁ hk₁ k₂ hk₂
  simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hk₁ hk₂
  exact hys (hk₁.symm.trans ((hblind (ys k₁) (ys k₂)).trans hk₂))

/-- **DERIVED `1/K` UPPER BOUND FOR GOAL-BLIND POLICIES:**
over `K ≥ 1` pairwise-distinct targets `ys`, any target-independent selector `sel` has uniform
success probability at most `1 / (K : ℝ)`. -/
theorem goal_blind_uniform_success_le_inv_K {K n : ℕ} (hK : 0 < K)
    (ys : Fin K → (Fin n → ℝ)) (hys : Function.Injective ys)
    (sel : (Fin n → ℝ) → (Fin n → ℝ)) (hblind : ∀ y₁ y₂ : Fin n → ℝ, sel y₁ = sel y₂) :
    uniformTargetSuccess ys sel ≤ 1 / (K : ℝ) := by
  classical
  unfold uniformTargetSuccess
  have hcard : ((Finset.univ.filter fun k : Fin K => sel (ys k) = ys k).card : ℝ) ≤ 1 := by
    exact_mod_cast goal_blind_hits_at_most_one ys hys sel hblind
  have hKpos : (0 : ℝ) < (K : ℝ) := Nat.cast_pos.mpr hK
  exact div_le_div_of_nonneg_right hcard (le_of_lt hKpos)

/-- **GOAL-COUPLED BIDIRECTIONAL PLANNING STRICTLY BEATS GOAL-BLIND SELECTION ON `K` TARGETS:**
suppose `K ≥ 1` pairwise-distinct unit targets `ys : Fin K → (Fin n → ℝ)` are each reachable from
unit start `s` in `d` discrete hops under orthogonal generators `M`, and `lamGoal > 0`.
Then:
1. **Universality of `lamGoal > 0`:** EVERY selector `sel` returning the endpoint of ANY unit
   simplex-weighted global minimizer of `planEnergy x α M (ys k) lamGoal` achieves **derived**
   uniform success `uniformTargetSuccess ys sel = 1` (this fails at `lamGoal = 0` for `K ≥ 2`,
   where a constant rollout to `ys 0` minimizes energy for every target);
2. **Non-vacuous clamped attainment:** there exists a clamped global-minimum selector `sel_plan`
   (`x 0 = s`) achieving `uniformTargetSuccess ys sel_plan = 1`;
3. **Derived `1/K` goal-blind ceiling & strict viability lift:** every target-independent selector
   `sel_blind` has `uniformTargetSuccess ys sel_blind ≤ 1 / (K : ℝ)`; hence whenever `0 < R + pen`
   and `c_think < (1 - 1 / (K : ℝ)) * (R + pen)` (note: for `K = 1`, `1 - 1/K = 0` so this requires
   `c_think < 0`; for `K ≥ 2`, `c_think ≤ 0` suffices automatically), every global-minimum
   goal-coupled selector strictly beats `sel_blind` with net viability lift at least
   `(1 - 1 / (K : ℝ)) * (R + pen) - c_think > 0`. -/
theorem projective_planning_strictly_beats_goal_blind_on_K_targets {K d n m : ℕ} (hK : 0 < K)
    (M : Fin m → Matrix (Fin n) (Fin n) ℝ) (hM : ∀ k : Fin m, IsOrthogonal (M k))
    (s : Fin n → ℝ) (hs : IsUnitVec s)
    (ys : Fin K → (Fin n → ℝ)) (hys_inj : Function.Injective ys)
    (hys_unit : ∀ k : Fin K, IsUnitVec (ys k))
    {lamGoal : ℝ} (hlam : 0 < lamGoal)
    (hreach : ∀ k : Fin K, ∃ a : Fin d → Fin m, discreteRollout M a s (Fin.last d) = ys k)
    (sel_blind : (Fin n → ℝ) → (Fin n → ℝ))
    (hblind : ∀ y₁ y₂ : Fin n → ℝ, sel_blind y₁ = sel_blind y₂)
    {R pen c_think : ℝ} (hRL : 0 < R + pen)
    (hcost : c_think < (1 - 1 / (K : ℝ)) * (R + pen)) :
    (∀ sel : (Fin n → ℝ) → (Fin n → ℝ),
      (∀ k : Fin K, ∃ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
        (∀ t : Fin (d + 1), IsUnitVec (x t)) ∧
        (∀ t : Fin d, IsSimplex (α t)) ∧
        planEnergy x α M (ys k) lamGoal = -((d : ℝ) + lamGoal) ∧
        sel (ys k) = x (Fin.last d)) →
      uniformTargetSuccess ys sel = 1 ∧
      (1 - 1 / (K : ℝ)) * (R + pen) - c_think ≤
        (actUtility (uniformTargetSuccess ys sel) R pen - c_think) -
          actUtility (uniformTargetSuccess ys sel_blind) R pen ∧
      actUtility (uniformTargetSuccess ys sel_blind) R pen <
        actUtility (uniformTargetSuccess ys sel) R pen - c_think) ∧
    (∃ sel_plan : (Fin n → ℝ) → (Fin n → ℝ),
      (∀ k : Fin K, ∃ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
        x 0 = s ∧
        (∀ t : Fin (d + 1), IsUnitVec (x t)) ∧
        (∀ t : Fin d, IsSimplex (α t)) ∧
        planEnergy x α M (ys k) lamGoal = -((d : ℝ) + lamGoal) ∧
        sel_plan (ys k) = x (Fin.last d)) ∧
      uniformTargetSuccess ys sel_plan = 1) ∧
    uniformTargetSuccess ys sel_blind ≤ 1 / (K : ℝ) := by
  classical
  have hKne : (K : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hK)
  have hblind_le : uniformTargetSuccess ys sel_blind ≤ 1 / (K : ℝ) :=
    goal_blind_uniform_success_le_inv_K hK ys hys_inj sel_blind hblind
  have huniv : ∀ sel : (Fin n → ℝ) → (Fin n → ℝ),
      (∀ k : Fin K, ∃ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
        (∀ t : Fin (d + 1), IsUnitVec (x t)) ∧
        (∀ t : Fin d, IsSimplex (α t)) ∧
        planEnergy x α M (ys k) lamGoal = -((d : ℝ) + lamGoal) ∧
        sel (ys k) = x (Fin.last d)) →
      uniformTargetSuccess ys sel = 1 := by
    intro sel hsel
    unfold uniformTargetSuccess
    have hhit : ∀ k : Fin K, sel (ys k) = ys k := by
      intro k
      obtain ⟨x, α, hx, hα, hmin, hsel_k⟩ := hsel k
      rw [hsel_k]
      exact ((bidirectional_plan_global_min_iff x α M (ys k) hlam hx (hys_unit k) hα hM).mp hmin).2.2
    have hfilt : (Finset.univ.filter fun k : Fin K => sel (ys k) = ys k) = Finset.univ := by
      ext k; simp [hhit k]
    rw [hfilt, Finset.card_univ, Fintype.card_fin]
    exact div_self hKne
  have hex : ∀ k : Fin K, ∃ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
      x 0 = s ∧
      (∀ t : Fin (d + 1), IsUnitVec (x t)) ∧
      (∀ t : Fin d, IsSimplex (α t)) ∧
      planEnergy x α M (ys k) lamGoal = -((d : ℝ) + lamGoal) ∧
      x (Fin.last d) = ys k :=
    fun k => (projective_planning_reaches_goal M hM s (ys k) hs (hys_unit k) hlam (hreach k)).2.1
  choose x_opt α_opt hopt using hex
  let sel_plan : (Fin n → ℝ) → (Fin n → ℝ) := fun y =>
    if h : ∃ k : Fin K, ys k = y then x_opt h.choose (Fin.last d) else s
  have hsel_eq : ∀ k : Fin K, sel_plan (ys k) = x_opt k (Fin.last d) := by
    intro k
    have hexk : ∃ j : Fin K, ys j = ys k := ⟨k, rfl⟩
    simp only [sel_plan, dif_pos hexk]
    have hchoose : hexk.choose = k := hys_inj hexk.choose_spec
    rw [hchoose]
  have hsel_plan_min : ∀ k : Fin K, ∃ (x : Fin (d + 1) → (Fin n → ℝ)) (α : Fin d → (Fin m → ℝ)),
      x 0 = s ∧
      (∀ t : Fin (d + 1), IsUnitVec (x t)) ∧
      (∀ t : Fin d, IsSimplex (α t)) ∧
      planEnergy x α M (ys k) lamGoal = -((d : ℝ) + lamGoal) ∧
      sel_plan (ys k) = x (Fin.last d) :=
    fun k => ⟨x_opt k, α_opt k, (hopt k).1, (hopt k).2.1, (hopt k).2.2.1, (hopt k).2.2.2.1, hsel_eq k⟩
  have hplan_one : uniformTargetSuccess ys sel_plan = 1 :=
    huniv sel_plan fun k =>
      let ⟨x, α, _, hx, hα, hmin, heq⟩ := hsel_plan_min k
      ⟨x, α, hx, hα, hmin, heq⟩
  refine ⟨fun sel hsel => ?_, ⟨sel_plan, hsel_plan_min, hplan_one⟩, hblind_le⟩
  have hone := huniv sel hsel
  have hdiff : (actUtility (uniformTargetSuccess ys sel) R pen - c_think) -
      actUtility (uniformTargetSuccess ys sel_blind) R pen =
      (1 - uniformTargetSuccess ys sel_blind) * (R + pen) - c_think := by
    rw [hone]
    unfold actUtility
    ring
  have hmul : (1 - 1 / (K : ℝ)) * (R + pen) ≤
      (1 - uniformTargetSuccess ys sel_blind) * (R + pen) :=
    mul_le_mul_of_nonneg_right (by linarith) (le_of_lt hRL)
  exact ⟨hone, by linarith, by linarith⟩

/-- Zero-or-nonpositive thinking-cost corollary: for `K ≥ 2` distinct reachable targets, `0 < R + pen`,
and `c_think ≤ 0`, `c_think < (1 - 1 / (K : ℝ)) * (R + pen)` holds automatically. -/
theorem zero_cost_beats_goal_blind_margin {K : ℕ} (hK : 2 ≤ K) {R pen c_think : ℝ}
    (hRL : 0 < R + pen) (hc : c_think ≤ 0) :
    c_think < (1 - 1 / (K : ℝ)) * (R + pen) := by
  have hK2 : (2 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK
  have hinv : 1 / (K : ℝ) ≤ 1 / 2 := by
    exact one_div_le_one_div_of_le (by norm_num) hK2
  have hpos : 0 < (1 - 1 / (K : ℝ)) * (R + pen) := mul_pos (by linarith) hRL
  linarith

/-! ## Part 3: Per-Update-Cost Plasticity Gate & Noisy-Estimate Regret Bound (`AGENCY-2`-Motivated) -/

/-- Total net viability of an arbitrary binary learn/skip plasticity policy `pol : Fin N → Bool`
over `N` encounters with per-step future value gains `g : Fin N → ℝ` and per-update cost
`c_learn : ℝ`. -/
def policyNetViability {N : ℕ} (g : Fin N → ℝ) (c_learn : ℝ) (pol : Fin N → Bool) : ℝ :=
  ∑ i : Fin N, if pol i then (g i - c_learn) else 0

/-- Net viability of the `Learn-Always` policy (`pol ≡ true`): `∑ i, (g i - c_learn)`. -/
def learnAlwaysViability {N : ℕ} (g : Fin N → ℝ) (c_learn : ℝ) : ℝ :=
  ∑ i : Fin N, (g i - c_learn)

/-- Net viability of the `Learn-Never` policy (`pol ≡ false`): `0`. -/
def learnNeverViability : ℝ := 0

/-- Net viability of the `Threshold-Gate` policy (`learn iff c_learn < g i`):
`∑ i, max 0 (g i - c_learn)`. -/
def thresholdGateViability {N : ℕ} (g : Fin N → ℝ) (c_learn : ℝ) : ℝ :=
  ∑ i : Fin N, max 0 (g i - c_learn)

/-- Explicit binary threshold-gate plasticity policy (`learn iff c_learn < g i`). -/
noncomputable def thresholdGatePolicy {N : ℕ} (g : Fin N → ℝ) (c_learn : ℝ) : Fin N → Bool := by
  classical
  exact fun i => if c_learn < g i then true else false

theorem policyNetViability_always {N : ℕ} (g : Fin N → ℝ) (c_learn : ℝ) :
    policyNetViability g c_learn (fun _ => true) = learnAlwaysViability g c_learn := by
  simp [policyNetViability, learnAlwaysViability]

theorem policyNetViability_never {N : ℕ} (g : Fin N → ℝ) (c_learn : ℝ) :
    policyNetViability g c_learn (fun _ => false) = learnNeverViability := by
  simp [policyNetViability, learnNeverViability]

/-- The explicit binary policy `thresholdGatePolicy` attains `thresholdGateViability` identically. -/
theorem policyNetViability_thresholdGate {N : ℕ} (g : Fin N → ℝ) (c_learn : ℝ) :
    policyNetViability g c_learn (thresholdGatePolicy g c_learn) =
      thresholdGateViability g c_learn := by
  classical
  unfold policyNetViability thresholdGateViability thresholdGatePolicy
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases h : c_learn < g i
  · simp [h, max_eq_right (by linarith : (0 : ℝ) ≤ g i - c_learn)]
  · simp [h, max_eq_left (by linarith : g i - c_learn ≤ 0)]

/-- **THRESHOLD-GATE PLASTICITY DOMINATES `LEARN-ALWAYS`:**
`thresholdGateViability g c_learn ≥ learnAlwaysViability g c_learn` always, with strict dominance
`>` if and only if there exists at least one encounter where learning is net-negative
(`∃ i, g i < c_learn`). -/
theorem gated_plasticity_dominates_always {N : ℕ} (g : Fin N → ℝ) (c_learn : ℝ) :
    learnAlwaysViability g c_learn ≤ thresholdGateViability g c_learn ∧
    (learnAlwaysViability g c_learn < thresholdGateViability g c_learn ↔
      ∃ i : Fin N, g i < c_learn) := by
  have hle : learnAlwaysViability g c_learn ≤ thresholdGateViability g c_learn :=
    Finset.sum_le_sum fun i _ => le_max_right 0 (g i - c_learn)
  refine ⟨hle, ?_⟩
  constructor
  · intro hlt
    by_contra hnone
    push Not at hnone
    have heq : learnAlwaysViability g c_learn = thresholdGateViability g c_learn := by
      unfold learnAlwaysViability thresholdGateViability
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [max_eq_right (by linarith [hnone i] : (0 : ℝ) ≤ g i - c_learn)]
    linarith
  · rintro ⟨i, hi⟩
    unfold learnAlwaysViability thresholdGateViability
    exact Finset.sum_lt_sum (fun j _ => le_max_right 0 (g j - c_learn))
      ⟨i, Finset.mem_univ i, lt_of_lt_of_le (by linarith) (le_max_left 0 (g i - c_learn))⟩

/-- **THRESHOLD-GATE PLASTICITY DOMINATES `LEARN-NEVER`:**
`thresholdGateViability g c_learn ≥ 0` always, with strict dominance `>` if and only if there
exists at least one encounter where learning is net-positive (`∃ i, c_learn < g i`). -/
theorem gated_plasticity_dominates_never {N : ℕ} (g : Fin N → ℝ) (c_learn : ℝ) :
    learnNeverViability ≤ thresholdGateViability g c_learn ∧
    (learnNeverViability < thresholdGateViability g c_learn ↔
      ∃ i : Fin N, c_learn < g i) := by
  have hle : learnNeverViability ≤ thresholdGateViability g c_learn := by
    unfold learnNeverViability thresholdGateViability
    exact Finset.sum_nonneg fun i _ => le_max_left 0 (g i - c_learn)
  refine ⟨hle, ?_⟩
  constructor
  · intro hlt
    by_contra hnone
    push Not at hnone
    have heq : thresholdGateViability g c_learn = 0 := by
      unfold thresholdGateViability
      refine Finset.sum_eq_zero fun i _ => ?_
      rw [max_eq_left (by linarith [hnone i] : g i - c_learn ≤ 0)]
    unfold learnNeverViability at hlt
    linarith
  · rintro ⟨i, hi⟩
    unfold learnNeverViability thresholdGateViability
    calc (0 : ℝ) = ∑ _j : Fin N, (0 : ℝ) := by simp
      _ < ∑ j : Fin N, max 0 (g j - c_learn) :=
        Finset.sum_lt_sum (fun j _ => le_max_left 0 (g j - c_learn))
          ⟨i, Finset.mem_univ i, lt_of_lt_of_le (by linarith) (le_max_right 0 (g i - c_learn))⟩

/-- **GLOBAL OPTIMALITY & ATTAINMENT OF THRESHOLD-GATED PLASTICITY OVER ALL BINARY POLICIES:**
1. The explicit binary policy `thresholdGatePolicy g c_learn` attains `thresholdGateViability g c_learn`;
2. For EVERY binary learn/skip policy `pol : Fin N → Bool`,
   `policyNetViability g c_learn pol ≤ thresholdGateViability g c_learn`;
3. Equality holds if and only if `pol` never learns on strictly unprofitable steps (`g i < c_learn`)
   and never skips strictly profitable steps (`c_learn < g i`). -/
theorem gated_plasticity_optimal_over_all_policies {N : ℕ}
    (g : Fin N → ℝ) (c_learn : ℝ) (pol : Fin N → Bool) :
    policyNetViability g c_learn (thresholdGatePolicy g c_learn) = thresholdGateViability g c_learn ∧
    policyNetViability g c_learn pol ≤ thresholdGateViability g c_learn ∧
    (policyNetViability g c_learn pol = thresholdGateViability g c_learn ↔
      ∀ i : Fin N, (pol i = true → c_learn ≤ g i) ∧ (pol i = false → g i ≤ c_learn)) := by
  have hstep : ∀ i : Fin N,
      (if pol i then g i - c_learn else 0) ≤ max 0 (g i - c_learn) := by
    intro i
    cases hpol : pol i
    · simp
    · simp
  have hle : policyNetViability g c_learn pol ≤ thresholdGateViability g c_learn :=
    Finset.sum_le_sum fun i _ => hstep i
  refine ⟨policyNetViability_thresholdGate g c_learn, hle, ?_⟩
  constructor
  · intro heq i
    have hdiff0 : ∑ j : Fin N,
        (max 0 (g j - c_learn) - if pol j then g j - c_learn else 0) = 0 := by
      rw [Finset.sum_sub_distrib]
      unfold policyNetViability thresholdGateViability at heq
      linarith
    have hall := (Finset.sum_eq_zero_iff_of_nonneg
      (fun j _ => sub_nonneg.mpr (hstep j))).mp hdiff0 i (Finset.mem_univ i)
    have hEq_i : (if pol i then g i - c_learn else 0) = max 0 (g i - c_learn) := by linarith
    constructor
    · intro ht
      rw [ht] at hEq_i
      simp only [↓reduceIte] at hEq_i
      have h0 : (0 : ℝ) ≤ g i - c_learn := hEq_i ▸ le_max_left 0 (g i - c_learn)
      linarith
    · intro hf
      rw [hf] at hEq_i
      simp only [Bool.false_eq_true, ↓reduceIte] at hEq_i
      have h0 : g i - c_learn ≤ 0 := hEq_i ▸ le_max_right 0 (g i - c_learn)
      linarith
  · intro hopt
    unfold policyNetViability thresholdGateViability
    refine Finset.sum_congr rfl fun i _ => ?_
    cases hpol : pol i
    · have hle0 : g i - c_learn ≤ 0 := by linarith [(hopt i).2 hpol]
      simp [max_eq_left hle0]
    · have hge0 : 0 ≤ g i - c_learn := by linarith [(hopt i).1 hpol]
      simp [max_eq_right hge0]

/-- **NOISY-ESTIMATE PLASTICITY GATE REGRET BOUND:**
if the agent applies `thresholdGatePolicy g_hat c_learn` using noisy per-step gain estimates
`g_hat : Fin N → ℝ` satisfying `∀ i, |g_hat i - g i| ≤ δ` (`δ ≥ 0`), then:
1. For every step outside the `δ`-deadband (`δ < |g i - c_learn|`), the noisy gate agrees
   identically with the oracle gate (`thresholdGatePolicy g_hat c_learn i = thresholdGatePolicy g c_learn i`,
   incurring `0` per-step regret);
2. Total regret relative to the oracle threshold gate is bounded by
   `δ * ((Finset.univ.filter fun i : Fin N => |g i - c_learn| ≤ δ).card : ℝ)`. -/
theorem noisy_gate_regret_bound {N : ℕ}
    (g g_hat : Fin N → ℝ) (c_learn : ℝ) {δ : ℝ} (hδ : 0 ≤ δ)
    (herr : ∀ i : Fin N, |g_hat i - g i| ≤ δ)
    [DecidablePred fun i : Fin N => |g i - c_learn| ≤ δ] :
    (∀ i : Fin N, δ < |g i - c_learn| →
      thresholdGatePolicy g_hat c_learn i = thresholdGatePolicy g c_learn i) ∧
    thresholdGateViability g c_learn -
      policyNetViability g c_learn (thresholdGatePolicy g_hat c_learn) ≤
        δ * ((Finset.univ.filter fun i : Fin N => |g i - c_learn| ≤ δ).card : ℝ) := by
  classical
  have hagree : ∀ i : Fin N, δ < |g i - c_learn| →
      thresholdGatePolicy g_hat c_learn i = thresholdGatePolicy g c_learn i := by
    intro i hgt
    have hi := abs_le.mp (herr i)
    unfold thresholdGatePolicy
    rcases lt_abs.mp hgt with hpos | hneg
    · have h1 : c_learn < g_hat i := by linarith
      have h2 : c_learn < g i := by linarith
      simp [h1, h2]
    · have h1 : ¬ c_learn < g_hat i := by linarith
      have h2 : ¬ c_learn < g i := by linarith
      simp [h1, h2]
  refine ⟨hagree, ?_⟩
  unfold thresholdGateViability policyNetViability thresholdGatePolicy
  rw [← Finset.sum_sub_distrib]
  have hstep : ∀ i : Fin N,
      max 0 (g i - c_learn) -
        (if (if c_learn < g_hat i then true else false) = true then g i - c_learn else 0) ≤
      if |g i - c_learn| ≤ δ then δ else 0 := by
    intro i
    have hi := abs_le.mp (herr i)
    by_cases hband : |g i - c_learn| ≤ δ
    · rw [if_pos hband]
      have hbi := abs_le.mp hband
      by_cases hg : c_learn < g_hat i
      · simp only [hg, ↓reduceIte]
        have hmax : max 0 (g i - c_learn) - (g i - c_learn) = max (-(g i - c_learn)) 0 := by
          rcases le_total 0 (g i - c_learn) with h | h
          · rw [max_eq_right h, max_eq_right (by linarith)]; linarith
          · rw [max_eq_left h, max_eq_left (by linarith)]; linarith
        rw [hmax]
        exact max_le (by linarith) hδ
      · simp only [hg, Bool.false_eq_true, ↓reduceIte, sub_zero]
        exact max_le hδ (by linarith)
    · rw [if_neg hband]
      have hgt : δ < |g i - c_learn| := not_le.mp hband
      rcases lt_abs.mp hgt with hpos | hneg
      · have hgh : c_learn < g_hat i := by linarith
        simp only [hgh, ↓reduceIte]
        rw [max_eq_right (by linarith)]
        linarith
      · have hgh : ¬ c_learn < g_hat i := by linarith
        simp only [hgh, Bool.false_eq_true, ↓reduceIte, sub_zero]
        rw [max_eq_left (by linarith)]
  calc ∑ i : Fin N,
        (max 0 (g i - c_learn) -
          if (if c_learn < g_hat i then true else false) = true then g i - c_learn else 0)
      ≤ ∑ i : Fin N, (if |g i - c_learn| ≤ δ then δ else 0) :=
        Finset.sum_le_sum fun i _ => hstep i
    _ = δ * ((Finset.univ.filter fun i : Fin N => |g i - c_learn| ≤ δ).card : ℝ) := by
        rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const, nsmul_eq_mul,
          mul_comm]

/-- Explicit finite mixed-stream witness (`N = 2`, `g = ![0, 2]`, `c_learn = 1`):
`Learn-Always = 0`, `Learn-Never = 0`, while `Threshold-Gate = 1 > 0` strictly beats both. -/
theorem gated_plasticity_mixed_stream_strict_witness :
    let g : Fin 2 → ℝ := ![0, 2]
    let c_learn : ℝ := 1
    learnAlwaysViability g c_learn = 0 ∧
    learnNeverViability = 0 ∧
    thresholdGateViability g c_learn = 1 ∧
    learnAlwaysViability g c_learn < thresholdGateViability g c_learn ∧
    learnNeverViability < thresholdGateViability g c_learn := by
  dsimp only
  have halways : learnAlwaysViability (![0, 2] : Fin 2 → ℝ) 1 = 0 := by
    simp [learnAlwaysViability, Fin.sum_univ_two]
  have hgate : thresholdGateViability (![0, 2] : Fin 2 → ℝ) 1 = 1 := by
    simp [thresholdGateViability, Fin.sum_univ_two]
    norm_num
  exact ⟨halways, rfl, hgate, by linarith, by unfold learnNeverViability; linarith⟩

/-! ## Registered Rung-0 nodes -/

def node_open_loop_vs_left_regular_action_sensitivity : NodeMeta :=
  { decl := ``open_loop_vs_left_regular_action_sensitivity, rung := 0, kind := .proven,
    root := .mathematics,
    title := "OPEN-LOOP VS. LEFT-REGULAR ACTION SENSITIVITY: for injective act and readout, distinct actions yield 0 Euclidean sensitivity in open-loop replay vs. strictly positive sensitivity from every state in a left-regular group world",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-1" }

def node_left_regular_group_world_causal : NodeMeta :=
  { decl := ``left_regular_group_world_causal, rung := 0, kind := .proven, root := .mathematics,
    title := "LEFT-REGULAR GROUP WORLD CAUSAL SENSITIVITY: under T s a = act a * s with injective act : Action → G, distinct actions produce distinct next states from every state s",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-1" }

def node_free_group_world_causal : NodeMeta :=
  { decl := ``free_group_world_causal, rung := 0, kind := .proven, root := .mathematics,
    title := "FREE GROUP ACTION WORLD CAUSALITY: when G acts freely at state s and act : Action → G is injective, distinct actions produce distinct next states act a₁ • s ≠ act a₂ • s",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-1" }

def node_faithful_group_world_causal : NodeMeta :=
  { decl := ``faithful_group_world_causal, rung := 0, kind := .proven, root := .mathematics,
    title := "FAITHFUL GROUP ACTION WORLD CAUSALITY: under any faithful group action with injective act : Action → G, distinct actions produce distinct next states at some state s",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-1" }

def node_faithful_not_free_witness : NodeMeta :=
  { decl := ``faithful_not_free_witness, rung := 0, kind := .proven, root := .mathematics,
    title := "FAITHFUL-VS-FREE SEPARATION WITNESS: in Equiv.Perm (Fin 3) acting faithfully on Fin 3, swap 0 1 ≠ 1 both fix state 2, proving faithfulness does not imply universal-state separation",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-1" }

def node_nonabelian_group_world_order_sensitive : NodeMeta :=
  { decl := ``nonabelian_group_world_order_sensitive, rung := 0, kind := .proven,
    root := .mathematics,
    title := "LEFT-REGULAR NON-ABELIAN ORDER SENSITIVITY: in the left-regular group world, non-commuting actions act a₁ * act a₂ ≠ act a₂ * act a₁ produce distinct 2-step states from every initial state s",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-1" }

def node_free_nonabelian_group_world_order_sensitive : NodeMeta :=
  { decl := ``free_nonabelian_group_world_order_sensitive, rung := 0, kind := .proven,
    root := .mathematics,
    title := "FREE-ACTION NON-ABELIAN ORDER SENSITIVITY: under any free group action at state s, non-commuting actions produce distinct 2-step states act a₂ • (act a₁ • s) ≠ act a₁ • (act a₂ • s)",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-1" }

def node_projective_planning_reaches_goal : NodeMeta :=
  { decl := ``projective_planning_reaches_goal, rung := 0, kind := .proven, root := .mathematics,
    title := "GOAL-COUPLED BIDIRECTIONAL PLANNING REACHABILITY: -(d + lamGoal) is the global energy lower bound, attained by a clamped plan for any d-hop reachable unit goal y, and every global minimizer hits x_d = y",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-2 THOUGHT-3" }

def node_goal_off_argmin_target_indep : NodeMeta :=
  { decl := ``goal_off_argmin_target_indep, rung := 0, kind := .proven, root := .mathematics,
    title := "GOAL-OFF ARGMIN TARGET INDEPENDENCE: any selection functional depending only on planEnergy at lamGoal = 0 is identically independent of the target vector y",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 THOUGHT-3" }

def node_goal_blind_uniform_success_le_inv_K : NodeMeta :=
  { decl := ``goal_blind_uniform_success_le_inv_K, rung := 0, kind := .proven, root := .mathematics,
    title := "DERIVED 1/K GOAL-BLIND BOUND: over K ≥ 1 pairwise-distinct targets, any target-independent selector hits at most 1 target and has uniformTargetSuccess ≤ 1 / K",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-2 THOUGHT-3" }

def node_projective_planning_strictly_beats_goal_blind_on_K_targets : NodeMeta :=
  { decl := ``projective_planning_strictly_beats_goal_blind_on_K_targets, rung := 0, kind := .proven,
    root := .mathematics,
    title := "UNIVERSAL GOAL-COUPLED PLANNING BEATS GOAL-BLIND ON K TARGETS: at lamGoal > 0 over K ≥ 1 distinct reachable targets, EVERY global-minimum selector derives uniformTargetSuccess = 1 (and a clamped one exists) vs. ≤ 1/K goal-blind, strictly beating goal-blind whenever c_think < (1 - 1/K)(R + pen)",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 WORLD-2 THOUGHT-3" }

def node_gated_plasticity_dominates_always : NodeMeta :=
  { decl := ``gated_plasticity_dominates_always, rung := 0, kind := .proven, root := .mathematics,
    title := "PER-UPDATE-COST GATE DOMINATES LEARN-ALWAYS: threshold-gated plasticity ∑ max(0, g_i - c_learn) ≥ ∑ (g_i - c_learn), strictly > iff ∃ i, g_i < c_learn",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 AGENCY-2" }

def node_gated_plasticity_dominates_never : NodeMeta :=
  { decl := ``gated_plasticity_dominates_never, rung := 0, kind := .proven, root := .mathematics,
    title := "PER-UPDATE-COST GATE DOMINATES LEARN-NEVER: threshold-gated plasticity ∑ max(0, g_i - c_learn) ≥ 0, strictly > iff ∃ i, c_learn < g_i",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 AGENCY-2" }

def node_gated_plasticity_optimal_over_all_policies : NodeMeta :=
  { decl := ``gated_plasticity_optimal_over_all_policies, rung := 0, kind := .proven,
    root := .mathematics,
    title := "GLOBAL OPTIMALITY & ATTAINMENT OF PER-UPDATE-COST PLASTICITY GATE: thresholdGatePolicy attains thresholdGateViability and maximizes total net viability over all binary learn/skip policies",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 AGENCY-2" }

def node_noisy_gate_regret_bound : NodeMeta :=
  { decl := ``noisy_gate_regret_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "NOISY-ESTIMATE PLASTICITY GATE REGRET BOUND: gating on estimates g_hat within δ of g agrees identically with the oracle gate outside |g_i - c_learn| ≤ δ and has total regret ≤ δ * #{i : |g_i - c_learn| ≤ δ}",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 AGENCY-2" }

def node_gated_plasticity_mixed_stream_strict_witness : NodeMeta :=
  { decl := ``gated_plasticity_mixed_stream_strict_witness, rung := 0, kind := .proven,
    root := .mathematics,
    title := "MIXED-STREAM PLASTICITY GATE STRICT WITNESS: on N = 2 stream g = ![0, 2] with c_learn = 1, Learn-Always = 0 and Learn-Never = 0 while Threshold-Gate = 1 > 0",
    paper := "NonAbelianWorldViability.lean; idealized model motivated by d414 AGENCY-2" }

end Foundation.Rung0.NonAbelianWorldViability
