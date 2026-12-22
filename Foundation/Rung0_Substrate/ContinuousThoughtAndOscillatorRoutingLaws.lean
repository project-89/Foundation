/-
Rung 0 (substrate) — CONTINUOUS THOUGHT, RESONANT QUERY ROUTING, NON-COMMUTATIVE POLAR ROLE
BINDING, SILENT ENDOGENOUS DELIBERATION UNDER `ReafferentCut`, DETUNED MULTI-CLUSTER LOCKING,
AND SMOOTH BESSEL-`R₀` ↔ BISTABLE-`R_gww` COUPLING PROFILE BRIDGE.

Formalizes all five Rung-0 theorem families specified in
`docs/CONTINUOUS_THOUGHT_AND_OSCILLATOR_GAPS_BRIEF.md` (10 registered Rung-0 headline theorems
with 1-to-1 `NodeMeta` entries: 3 `.mathematics` theorems + 7 `spine_law_strict` `.rooted`
bridges; strictly finite-dimensional, zero `sorry`, standard Lean axioms
`[propext, Classical.choice, Quot.sound]` only):

1. **Family 1 — Selective Multi-Stage Resonant Query Routing vs. Flat Topic Pooling
   (2 `.mathematics` theorems):**
   - `flat_pooling_role_swap_obstruction_and_phase_routed_separation`: proves exact permutation
     invariance of flat document-level Born density `flatDocDensity (h ∘ σ) = flatDocDensity h`
     across arbitrary length `n` and dimension `D` (`n = 0` is trivial; concrete witness has
     `n = 2, D = 2`), making every flat-density functional blind to role swaps, contrasted with
     a 2-entity role-swap witness (`h₁ = ![e₀, e₁]` vs. `h₂ = ![e₁, e₀]`) separated cleanly by
     phase-indexed rotary routing (margin `+1` vs. `-1`, gap `2` vs. flat tie `0`).
   - `two_stage_resonant_query_key_retrieval_and_desync_bound`: proves exact rotary inner-product
     phase cancellation across `L` intervening distractors (`L = 0` is trivial), exact zero-error
     and bounded-crosstalk (`ℓ₂ ≤ L · ε · M`) single-stage retrieval, a genuine composed two-stage
     induction relay `twoStageInductionRelay` whose Stage-2 query IS the Stage-1 output vector
     `stage1SuccessorPointer α q₁ K₁ u` (taking NO target index `t*` and NO caller-supplied Stage-2
     query, with exact recovery `V (t* + 1)`, bounded two-stage crosstalk error
     `≤ (L · ε₂ + (L + 1) · L · ε₁ · B) · M`, and concrete `L = 1` constant-key witness), and the
     exact phase-desynchronization loss identity `1 - cos((β - α) t) = 2 sin²(((β - α) t)/2)` with
     sharp computable quadratic lower bound `(2 / π²) * ((β - α) t)²` on `|(β - α) t| ≤ π` and
     destructive `-1` sign-inversion witness at `(β - α) t = π`.

2. **Family 2 — Compositional Role & Variable Binding via Non-Commutative Polar Operators
   (2 theorems: 1 `.mathematics`, 1 `.rooted` `spine_law_strict`):**
   - `noncomm_polar_role_filler_binding_and_subspace_recovery` (`.mathematics`): proves exact
     orthogonal-subspace polar-contractive multi-slot unbinding `(c k)⁻¹ • (R k)ᵀ *ᵥ compositeState`
     for arbitrary `m, D` (`m = 0` is vacuous; concrete witness has `m = 2, D = 4`), general
     bounded-coherence cross-talk residual bound, and an explicit `D = 4` non-commuting polar pair
     (`A_subj4 = Q_subj4 * P_slot4`, `A_obj4 = Q_obj4 * P_slot4` with
     `A_subj4 * A_obj4 ≠ A_obj4 * A_subj4`, orthogonal column ranges, role-swap separation for all
     `x ≠ y`, and exact unbinding).
   - `zero_shot_relational_transfer_and_living_clr_role_equivariance` (`.rooted`,
     `spine_law_strict`): establishes BOTH (i) `O(D)` equivariance of `multiBondTraj` /
     `multiBondArbReadout` under simultaneous orthogonal relabeling of stream and readout, AND
     (ii) genuine **zero-shot relational transfer** via living `Spine.clr` role-slot bonds
     (`roleBondTraj`, `roleInferReadout`): training updates ONLY scalar role-slot bonds on training
     entities, and evaluating that **unchanged** training-learned `k_train` zero-shot (zero test
     updates) on any orthogonally relabeled entity tuple gives exact score preservation across
     `O(D)` — witnessed on `D = 6, S = 3` where `k_train` trained strictly on `{e₀, e₁, e₂}`
     separates the completely orthogonal unseen triple `{e₃, e₄, e₅} ⊥ {e₀, e₁, e₂}` with strict
     positive target-vs-distractor margin (`roleInferReadout k_train unseenSlots e₅ > 1/10 > 2/25`)
     while the frozen `η = 0` baseline ties at `1/10` (`margin = 0`).

3. **Family 3 — Silent Endogenous Deliberation Under `ReafferentCut` (Thinking Before Speaking)
   (2 `.rooted` `spine_law_strict` theorems):**
   - `reafferent_cut_silent_deliberation_external_bond_invariance`: causally wires
     `ReafferentCut.cutAnswer` directly into external `Spine.clr` plasticity via the post-cut
     reafferent self-echo field `reafferentEchoField A c cut r`, driving external write mobility
     `η_ext * ‖reafferentEchoField‖` and echo phase `Complex.arg (reafferentEchoField)` with NO
     exogenous boolean flag: proves the exact `(1 - cut)` echo scaling law, exact all-horizon
     (`∀ T`) invariance of external `Spine.clr` bonds at `cut = 1` while internal deliberation
     bonds evolve freely and orthogonal external patterns `u ⊥ c` remain untouched, contrasted on
     a concrete `2 × 1` answer block with uncut (`cut = 0`) self-echo contamination (`k_ext(1) > 1/10`
     physically driven by echo amplitude `1` and phase `Complex.arg 1 = 0`).
   - `silent_deliberation_escapes_greedy_trap_and_emission_threshold`: on Foundation's exact Spine
     free coherence capital `-Spine.energy - clrCost` driven by `Spine.clr` (`r = 10, λ = 1/10,
     η = 1/2, k₀ = 1/10`), proves a 1-step greedy emitter commits to a shallow trap (`F_B(1) < F_A(1)`
     and `k_B(1) < k_A(1)`), whereas 2-step silent deliberation selects the deep basin
     (`F_A(2) < F_B(2)` and `k_A(2) < k_B(2)`), explicitly noting that frozen bonds (`η = 0`) also
     reverse branch ranking under the prescribed terminal phases (`F_froz_A(2) < F_froz_B(2)`)
     while the uniquely living `Spine.clr` advantage is strictly stronger bond consolidation
     (`1/10 < k_B(2)`) and strictly higher Spine free capital (`F_froz_B(2) < F_B(2)`); also proves
     a three-way deliberation rule `DelibAction` (`continueSilent | emit | abstain`), guaranteed
     finite-step non-continuation (`delibDecision ≠ .continueSilent` at
     `N ≤ ⌊(F_max - F₀)/c_think⌋`), conditional emission under sharpness (`τ_emit ≤ ΔF N`), and an
     explicit tied-branch abstention witness (`ΔF = 0`, `G_delib = 0`, `.abstain`, `¬ shouldEmit`).

4. **Family 4 — Nonzero-Detuning Multi-Oscillator Reciprocal Lock & Multi-Thread Topic Capacity
   (2 `.rooted` `spine_law_strict` theorems):**
   - `detuned_reciprocal_phase_bond_locking_band_and_dissolution`: directly extends Theorem 6 of
     `LivingLatticeArbitrationAndReciprocalFeedback.lean` to nonzero detuning `Δω ≠ 0` in
     `Spine.canonPhaseFlow` coupled reciprocally to `Spine.clr`: proves (i) exact `Δω - 2 k sin θ`
     rooting and exact continuous fixed-bond phase-lock threshold
     `(∃ θ, twoOscDetunedGapDrift Δω k θ = 0) ↔ |Δω| ≤ 2 k`; (ii) exact coupled continuous positive
     equilibrium law & universal detuning ceiling (`4 λ < 1`, `2 λ k < 1`, `|Δω| < 2 k < 1 / λ`,
     and `Δω² = (2 k)² (1 - (2 λ k / R₀(k))²)` — zero coupled equilibria exist at `|Δω| ≥ 1 / λ`);
     (iii) all-time bounded discrete reciprocal lock and all-time (`n ≥ 2`) strict dominance over
     frozen-bond (`η = 0`) and (for `π/4 ≤ θ₀`) frozen-phase (`τ = 0`) controls inside
     `0 < Δω ≤ k₀`; (iv) exact supercritical discrete phase-slip and geometric bond dissolution
     (`k_n → 0`) at half-period resonance `Δω = 12 π` (`τ = 1/12`) vs. frozen `k₀`; and (v) an
     explicit discrete Nyquist-aliasing counterexample at `Δω = 24 π > 1 / λ` (`τ = 1/12`,
     `θ_n = 2 n π`, `cos θ_n ≡ 1`), where discrete sampling aliases back to zero detuning and grows
     the bond identically to the aligned control (proving discrete dissolution requires a sampling
     non-aliasing condition).
   - `multi_cluster_frequency_band_separation_and_topic_persistence`: on a non-degenerate
     `(nA + nB)`-oscillator coupled graph (`2 ≤ nA, 2 ≤ nB`) governed directly by
     `Spine.canonPhaseFlow` and `Spine.clr`, proves that distinct topic frequency bands
     (`ωB - ωA = 12 π`, `τ = 1/12`, `η = 1/2`, `λ = 1/10`, `k₀ = 1/10`) simultaneously preserve two
     synchronized topic populations with cross-phase `n π` (aligning mod `2π` on even steps and
     anti-aligning mod `2π` on odd steps), strengthen every intra-topic bond strictly above `1/10`,
     and dissolve every cross-topic bond geometrically to `0` (`> 0` at every finite step),
     contrasted against frozen-bond (`η = 0`, persistent cross-bond weight `1/10`) and
     zero-detuning (`ωB = ωA`, flat collapse) controls; additionally proves directly on the
     4-oscillator graph `clusterTraj 2 2` in the asymptotic zero-cross-bond limit (`K_X = 0`) that
     cross-bonds stay identically `0` while independent intra-cluster perturbations
     `θA₀, θB₀ ∈ (0, π/3]` lock exponentially to `0` for arbitrary `ωA, ωB`.

5. **Family 5 — Smooth Bessel-`R₀` ↔ Bistable-`R_gww` Coupling Profile Bridge
   (2 `.rooted` `spine_law_strict` theorems):**
   - `profile_parametric_clr_ascent_arbitration_and_reciprocal_lock_bridge`: introduces a
     `CLRProfile`-parametric law instantiated by BOTH `r0Profile` (`profileClr r0Profile = Spine.clr`)
     and `gwwProfile` (`profileBondStep gwwProfile η r⁻¹ 0 k = clrStepGww η r 1 k`, with
     `profileClr gwwProfile` the corresponding drift increment), proving verbatim transfer of
     mobility-weighted joint free-capital ascent (on `Spine.energy` + `Spine.phaseDrift`),
     living-bond habit-trap escape and geometric dissolution under anti-aligned evidence, and
     all-time (`n ≥ 2`) two-way reciprocal `Spine.canonPhaseFlow ↔ profileClr` lock beating both
     frozen controls.
   - `r0_concave_uniqueness_vs_rgww_first_order_overhang_separation`: explicitly separates smooth
     concave `R₀` from bistable `R_gww` inside the first-order overhang window `4148/1305 < r_eff < 4`:
     proves `Spine.clr` (`R₀`) has strictly negative drift (`< 0`, zero positive equilibria) for
     every `0 < r_eff ≤ 4` and dissolves EVERY positive seed geometrically at rate `≤ (27/28)^n` at
     the concrete witness `r_eff = 7/2` (`λ = 2/7, η = 1/2, cos Δφ = 1`), whereas at the exact same
     `r_eff = 7/2`, `R_gww` exhibits a seed-dependent bistable dichotomy (small seeds `0 < k₀ ≤ 1/10`
     decay geometrically to `0`; large seeds `k₀ ≥ 4/5` stay latched `≥ 4/5` for all `n`) together
     with an interior positive equilibrium `k* ∈ (4/5, 7/4)` and chord-slope overhang
     `R_gww(4/5)/(4/5) = 1305/2074 > 1/2 > R₀(k)/k` for all `k > 0`.

HARD BOUNDARY (honest; do not round up):
- Strictly finite-dimensional deterministic algebraic, ODE, and discrete-step theorems; no
  stochastic/Langevin convergence, floating-point rounding, or empirical perplexity / organism
  runtime conformance claims are proved here.
- Family 1's retrieval bounds, two-stage relay, and desynchronization laws cover rotary
  inner-product relays; softmax normalization and learned multi-head transformer dynamics remain
  outside scope.
- Family 2's polar unbinding assumes orthogonal or bounded-coherence role subspaces; zero-shot
  transfer via `(roleBondTraj, roleInferReadout)` assumes exact orthogonal relabeling `R ∈ O(D)` of
  entities and role slots.
- Family 3's silent deliberation causally couples `ReafferentCut.cutAnswer` into external
  `Spine.clr` mobility and echo phase under noiseless deterministic replay, and evaluates discrete
  1-bond Spine free-capital rollouts with prescribed candidate phase paths; open-ended semantic
  search and noisy sensory feedback remain outside scope.
- Family 4 proves the exact continuous fixed-bond lock threshold (`|Δω| ≤ 2 k`) and continuous
  coupled equilibrium ceiling (`|Δω| < 1 / λ`), while discrete supercritical dissolution (`Δω = 12 π`)
  and `(nA + nB)` multi-cluster separation use the exact half-period resonance `τ · Δω = π`
  (discrete dissolution is NOT unconditional in `Δω`, as witnessed by the full-period Nyquist
  aliasing counterexample at `Δω = 24 π`); multi-cluster intra-cluster perturbation capture is
  proved directly on `clusterTraj 2 2` in the asymptotic `K_X = 0` limit (finite-time nonzero
  cross-bond perturbation stability and arbitrary irrational detunings remain open frontiers).
- Family 5's `CLRProfile` bridge transfers ascent, arbitration escape/dissolution, and zero-detuning
  reciprocal locking across smooth `R₀` and rational `R_gww`, while separating concave `R₀` (strictly
  negative drift on all `0 < r_eff ≤ 4`; geometric decay proved at `r_eff = 7/2`) from bistable
  `R_gww` (seed-dependent decay-vs-latch dichotomy plus existence of an interior equilibrium
  `k* ∈ (4/5, 7/4)` at `r_eff = 7/2`; local attraction to `k*` and full parameter-sweep hysteresis
  loops across `r_eff` are NOT proved here).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineCoherenceAscent
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.SettledLattice
import Foundation.Rung0_Substrate.ReafferentCut
import Foundation.Rung0_Substrate.CrystallizedL2WitnessLattice
import Foundation.Rung0_Substrate.HankelRealizationEntanglement
import Foundation.Rung0_Substrate.LivingLatticeArbitrationAndReciprocalFeedback

namespace Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineCoherenceAscent
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.ReafferentCut
open Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.HankelRealizationEntanglement
open Foundation.Rung0.LivingLatticeArbitrationAndReciprocalFeedback
open Foundation.Bessel
open scoped Matrix BigOperators ComplexConjugate

noncomputable section

/-! ## Section 0 — Core Definitions Across All 5 Families -/

section CoreDefinitions

/-! ### Family 1 Definitions: Flat Document Density, Planar Rotary Phase & Resonant Relay -/

/-- Flat document-level Born density matrix `∑ t, h_t ⊗ h_t` (unordered topic reservoir). -/
def flatDocDensity {n D : ℕ} (h : Fin n → Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  ∑ t : Fin n, Matrix.vecMulVec (h t) (h t)

/-- 2D planar rotation matrix `rot2 θ = [[cos θ, -sin θ], [sin θ, cos θ]]`. -/
def rot2 (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![Real.cos θ, -Real.sin θ; Real.sin θ, Real.cos θ]

/-- Unit planar rotary phase key `![cos (ω t), sin (ω t)]` at sequence index `t : ℕ`. -/
def phaseKey (ω : ℝ) (t : ℕ) : Fin 2 → ℝ :=
  ![Real.cos (ω * (t : ℝ)), Real.sin (ω * (t : ℝ))]

/-- Phase-indexed key–value routed state `∑ t, h_t ⊗ phaseKey ω t`. -/
def phaseRoutedState {n D : ℕ} (ω : ℝ) (h : Fin n → Fin D → ℝ) : Matrix (Fin D) (Fin 2) ℝ :=
  ∑ t : Fin n, Matrix.vecMulVec (h t) (phaseKey ω t.1)

/-- Multi-plane (`m` rotary planes = `2m` coordinates) rotary inner product between key `k`
rotated by write angle `θ_w` and query `q` rotated by read angle `θ_r`. -/
def rotInner {m : ℕ} (θ_w θ_r : ℝ) (k q : Fin m → Fin 2 → ℝ) : ℝ :=
  ∑ p : Fin m, dotProduct (rot2 θ_w *ᵥ k p) (rot2 θ_r *ᵥ q p)

/-- Resonant query–key–value oscillator relay over a length-`L + 1` history with write phase scale
`α`, read phase scale `β`, and target query index `t*`. -/
def resonantRelay {L m D : ℕ} (α β : ℝ) (tStar : Fin (L + 1))
    (q : Fin m → Fin 2 → ℝ)
    (K : Fin (L + 1) → Fin m → Fin 2 → ℝ)
    (V : Fin (L + 1) → Fin D → ℝ) : Fin D → ℝ :=
  ∑ t : Fin (L + 1), (rotInner (α * (t.1 : ℝ)) (β * (tStar.1 : ℝ)) (K t) q) • V t

/-- Stage 1 content-to-successor-phase pointer relay (takes NO target index `t*`): matches
Stage-1 query `q₁` against keys `K₁` via phase-invariant content inner product and outputs the
superposed successor rotary query pointer `p₁(p) = ∑ s, rotInner 0 0 (K₁ s) q₁ • (rot2 (α (s+1)) *ᵥ u p)`. -/
def stage1SuccessorPointer {L m₁ m₂ : ℕ} (α : ℝ)
    (q₁ : Fin m₁ → Fin 2 → ℝ)
    (K₁ : Fin (L + 1) → Fin m₁ → Fin 2 → ℝ)
    (u : Fin m₂ → Fin 2 → ℝ) : Fin m₂ → Fin 2 → ℝ :=
  fun p => ∑ s : Fin (L + 1),
    (rotInner 0 0 (K₁ s) q₁) • (rot2 (α * ((s.1 + 1 : ℕ) : ℝ)) *ᵥ u p)

/-- Genuine composed two-stage induction/successor relay (takes NO target index `t*` and NO
caller-supplied Stage-2 query): Stage 1 produces `p₁ = stage1SuccessorPointer α q₁ K₁ u`, and
Stage 2 routes `p₁` directly against position-rotated Stage-2 keys `K₂` to retrieve the successor
token value. -/
def twoStageInductionRelay {L m₁ m₂ D : ℕ} (α : ℝ)
    (q₁ : Fin m₁ → Fin 2 → ℝ)
    (K₁ : Fin (L + 1) → Fin m₁ → Fin 2 → ℝ)
    (K₂ : Fin (L + 1) → Fin m₂ → Fin 2 → ℝ)
    (u : Fin m₂ → Fin 2 → ℝ)
    (V : Fin (L + 1) → Fin D → ℝ) : Fin D → ℝ :=
  let p₁ := stage1SuccessorPointer α q₁ K₁ u
  ∑ t : Fin (L + 1), (∑ p : Fin m₂, dotProduct (rot2 (α * (t.1 : ℝ)) *ᵥ K₂ t p) (p₁ p)) • V t

/-- Squared Euclidean norm `∑ i, (v i)²` on `Fin D → ℝ`. -/
def vecNormSq {D : ℕ} (v : Fin D → ℝ) : ℝ :=
  dotProduct v v

/-! ### Family 2 Definitions: Non-Commutative Polar Role Binding & Zero-Shot `O(D)` Transfer -/

/-- Composite multi-slot state `∑ k, R_k *ᵥ v_k` formed by applying role operators `R k` to
fillers `v k`. -/
def compositeState {m D : ℕ} (R : Fin m → Matrix (Fin D) (Fin D) ℝ)
    (v : Fin m → Fin D → ℝ) : Fin D → ℝ :=
  ∑ k : Fin m, R k *ᵥ v k

/-- Polar unbinding readout `(c)⁻¹ • (R_kᵀ *ᵥ s)` for slot `k` with contraction factor `c`. -/
def polarUnbind {D : ℕ} (c : ℝ) (Rk : Matrix (Fin D) (Fin D) ℝ) (s : Fin D → ℝ) : Fin D → ℝ :=
  c⁻¹ • (Rkᵀ *ᵥ s)

/-- Concrete `D = 4` orthogonal rotation factor for Subject slot (90° rotation in coords `{0,1}`). -/
def Q_subj4 : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, -1, 0, 0;
     1,  0, 0, 0;
     0,  0, 1, 0;
     0,  0, 0, 1]

/-- Concrete `D = 4` orthogonal swap factor for Object slot (swaps `{0,1} ↔ {2,3}`). -/
def Q_obj4 : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, 0, 1, 0;
     0, 0, 0, 1;
     1, 0, 0, 0;
     0, 1, 0, 0]

/-- Shared `D = 4` contractive PSD polar factor `P = diag(1/2, 1/2, 0, 0)`. -/
def P_slot4 : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.diagonal ![(1 / 2 : ℝ), (1 / 2 : ℝ), 0, 0]

/-- Subject polar operator `A_subj4 = Q_subj4 * P_slot4`. -/
def A_subj4 : Matrix (Fin 4) (Fin 4) ℝ := Q_subj4 * P_slot4

/-- Object polar operator `A_obj4 = Q_obj4 * P_slot4`. -/
def A_obj4 : Matrix (Fin 4) (Fin 4) ℝ := Q_obj4 * P_slot4

/-- Embedding of a 2D filler `x : Fin 2 → ℝ` into the active `{0, 1}` filler subspace of `ℝ⁴`. -/
def embed2to4 (x : Fin 2 → ℝ) : Fin 4 → ℝ :=
  ![x 0, x 1, 0, 0]

/-- Involution permutation on `Fin 6` swapping `{0, 1, 2} ↔ {3, 4, 5}`. -/
def swap6Perm : Equiv.Perm (Fin 6) where
  toFun i := ⟨(i.1 + 3) % 6, Nat.mod_lt _ (by decide)⟩
  invFun i := ⟨(i.1 + 3) % 6, Nat.mod_lt _ (by decide)⟩
  left_inv i := by ext; dsimp; omega
  right_inv i := by ext; dsimp; omega

/-- Concrete `D = 6` orthogonal block-swap matrix sending training entity subspace `{e₀,e₁,e₂}`
to completely orthogonal unseen entity subspace `{e₃,e₄,e₅}`. -/
def R_swap6 : Matrix (Fin 6) (Fin 6) ℝ :=
  Matrix.of (fun i j => if swap6Perm i = j then 1 else 0)

/-- Standard basis vector `e_i` in `ℝ^D`. -/
def stdBasis {D : ℕ} (i : Fin D) : Fin D → ℝ :=
  fun j => if j = i then 1 else 0

/-- Living `Spine.clr` update of an `S`-slot relational role-bond bank `k_role : Fin S → ℝ` on one
training entity tuple `(slots, target)` in `ℝ^D`. Because each slot alignment depends strictly on
the clamped inner product `dotProduct (slots s) target`, the learned role-bond bank is `O(D)`
invariant and stores zero entity-specific coordinates. -/
def roleBondStep {S D : ℕ} (η : ℝ) (lam : Fin S → ℝ)
    (slots : Fin S → Fin D → ℝ) (target : Fin D → ℝ) (k : Fin S → ℝ) : Fin S → ℝ :=
  fun s =>
    let c := max (-1 : ℝ) (min 1 (dotProduct (slots s) target))
    k s + Spine.clr η (lam s) (Real.arccos c) (k s)

/-- Multi-step living `Spine.clr` role-bond learning trajectory over a list of training tuples. -/
def roleBondTraj {S D : ℕ} (η : ℝ) (lam : Fin S → ℝ) :
    List ((Fin S → Fin D → ℝ) × (Fin D → ℝ)) → (Fin S → ℝ) → (Fin S → ℝ)
  | [], k => k
  | ev :: rest, k => roleBondTraj η lam rest (roleBondStep η lam ev.1 ev.2 k)

/-- Zero-shot relational inference readout evaluating a FIXED training-learned role-bond bank
`k_learned : Fin S → ℝ` on a novel entity tuple `slots_test` and candidate answer `cand`:
`∑ s, k_learned s * dotProduct (slots_test s) cand`. Performs ZERO updates on test entities. -/
def roleInferReadout {S D : ℕ} (k_learned : Fin S → ℝ)
    (slots_test : Fin S → Fin D → ℝ) (cand : Fin D → ℝ) : ℝ :=
  ∑ s : Fin S, k_learned s * dotProduct (slots_test s) cand

/-! ### Family 3 Definitions: Silent Endogenous Deliberation Under `ReafferentCut` -/

/-- Post-cut reafferent self-echo projection `(cᴴ A_cut)_r = ∑ k, conj (c k) * cutAnswer A c cut k r`
returning to register channel `r` when the mouth replays action `c` under `ReafferentCut` of
strength `cut`. -/
def reafferentEchoField {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℂ) (c : Fin n → ℂ)
    (cut : ℝ) (r : Fin m) : ℂ :=
  ∑ k, conj (c k) * ReafferentCut.cutAnswer A c cut k r

/-- External `Spine.clr` write mobility driven causally by the magnitude of the post-cut reafferent
self-echo field `‖reafferentEchoField A c cut r‖` (NO exogenous boolean switch). At `cut = 1`,
`ReafferentCut.cut_full_removes` forces `reafferentEchoField = 0` and hence zero external write
mobility for every unit-norm replayed action `c`. -/
def reafferentExtMobility {n m : ℕ} (η_ext : ℝ) (A : Matrix (Fin n) (Fin m) ℂ) (c : Fin n → ℂ)
    (cut : ℝ) (r : Fin m) : ℝ :=
  η_ext * ‖reafferentEchoField A c cut r‖

/-- External `Spine.clr` alignment angle driven causally by the complex argument of the post-cut
reafferent self-echo field `reafferentEchoField A c cut r`. -/
def reafferentEchoAngle {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℂ) (c : Fin n → ℂ)
    (cut : ℝ) (r : Fin m) : ℝ :=
  Complex.arg (reafferentEchoField A c cut r)

/-- Two-compartment living `Spine.clr` step separating external sensory bonds (`Fin E_ext`, each
wired to register channel `reg e : Fin m`) from internal silent deliberation bonds (`Fin E_int`):
- External bonds receive mobility `reafferentExtMobility η_ext A c cut (reg e)` and phase gap
  `reafferentEchoAngle A c cut (reg e)` derived directly from `ReafferentCut.cutAnswer A c cut`;
- Internal deliberation bonds evolve under `Spine.clr η_int (lam_int e) (Δφ_int e)`. -/
def reafferentTwoCompartmentStep {E_ext E_int n m : ℕ}
    (η_ext η_int : ℝ) (A : Matrix (Fin n) (Fin m) ℂ) (c : Fin n → ℂ) (cut : ℝ)
    (reg : Fin E_ext → Fin m)
    (lam_ext : Fin E_ext → ℝ) (lam_int : Fin E_int → ℝ)
    (Δφ_int : Fin E_int → ℝ)
    (st : (Fin E_ext → ℝ) × (Fin E_int → ℝ)) :
    (Fin E_ext → ℝ) × (Fin E_int → ℝ) :=
  (fun e =>
     st.1 e + Spine.clr (reafferentExtMobility η_ext A c cut (reg e))
       (lam_ext e) (reafferentEchoAngle A c cut (reg e)) (st.1 e),
   fun e =>
     st.2 e + Spine.clr η_int (lam_int e) (Δφ_int e) (st.2 e))

/-- Arbitrary-horizon `T`-step `ReafferentCut`-coupled two-compartment `Spine.clr` trajectory over
time-varying replayed mouth states `c : ℕ → Fin n → ℂ` and internal phase gaps `Δφ_int`. -/
def reafferentTwoCompartmentTraj {E_ext E_int n m : ℕ}
    (η_ext η_int : ℝ) (A : Matrix (Fin n) (Fin m) ℂ) (c : ℕ → Fin n → ℂ) (cut : ℝ)
    (reg : Fin E_ext → Fin m)
    (lam_ext : Fin E_ext → ℝ) (lam_int : Fin E_int → ℝ)
    (Δφ_int : ℕ → Fin E_int → ℝ)
    (st₀ : (Fin E_ext → ℝ) × (Fin E_int → ℝ)) :
    ℕ → (Fin E_ext → ℝ) × (Fin E_int → ℝ)
  | 0 => st₀
  | t + 1 =>
      reafferentTwoCompartmentStep η_ext η_int A (c t) cut reg lam_ext lam_int (Δφ_int t)
        (reafferentTwoCompartmentTraj η_ext η_int A c cut reg lam_ext lam_int Δφ_int st₀ t)

/-- Directed single-bond graph on 2 oscillators (`0 → 1`) for exact `SpineCoherenceAscent` rooting. -/
def singleBondGraph : BondGraph 2 1 :=
  ⟨fun _ => 0, fun _ => 1⟩

/-- Exact single-bond Spine free coherence capital `-(Spine.energy ...) - clrCost r k`. -/
def singleBondSpineFreeCap (r k Δφ : ℝ) : ℝ :=
  -(Spine.energy (bondCoupling singleBondGraph (fun _ => k.toNNReal)) (twoOscState Δφ)) -
    clrCost r k

/-- Living `Spine.clr` bond rollout along a finite candidate continuation branch of phase gaps. -/
def rolloutBranch (η lam : ℝ) : List ℝ → ℝ → ℝ
  | [], k => k
  | Δφ :: rest, k => rolloutBranch η lam rest (clrBondStep η lam Δφ k)

/-- Principled silence-vs-emission halting predicate: emit only when top-vs-runner-up free-capital
margin `ΔF` meets the sharpness threshold `τ_emit` AND marginal deliberation gain `G_delib` no
longer exceeds metabolic step cost `c_think`. -/
def shouldEmit (ΔF τ_emit G_delib c_think : ℝ) : Prop :=
  τ_emit ≤ ΔF ∧ G_delib ≤ c_think

/-- Three-way silent deliberation action: continue thinking silently (`continueSilent`), emit the
winning candidate (`emit`), or halt silent thinking and abstain (`abstain`) when marginal gain
falls to `≤ c_think` without meeting the sharpness margin `τ_emit`. -/
inductive DelibAction where
  | continueSilent
  | emit
  | abstain
  deriving DecidableEq

/-- Principled three-way deliberation decision rule mapping `(ΔF, τ_emit, G_delib, c_think)` to
`continueSilent`, `emit`, or `abstain`. -/
def delibDecision (ΔF τ_emit G_delib c_think : ℝ) : DelibAction :=
  if c_think < G_delib then .continueSilent
  else if τ_emit ≤ ΔF then .emit
  else .abstain

/-! ### Family 4 Definitions: Detuned Reciprocal Lock & Multi-Cluster Frequency Separation -/

/-- Exact 2-oscillator detuned phase-gap drift derived directly from Foundation's
`Spine.canonPhaseFlow` with intrinsic frequency difference `Δω = ω₀ - ω₁` (`![Δω, 0]`) and live
bond strength `k.toNNReal`. For `k ≥ 0`, equals `Δω - 2 * k * Real.sin θ`. -/
def twoOscDetunedGapDrift (Δω k θ : ℝ) : ℝ :=
  let K := twoOscCoupling k.toNNReal
  let s := twoOscState θ
  Spine.canonPhaseFlow K ![Δω, 0] 0 s 0 - Spine.canonPhaseFlow K ![Δω, 0] 0 s 1

/-- Single discrete two-way reciprocal phase–bond step with nonzero frequency detuning `Δω`. -/
def detunedRecipStep (η lam τ Δω : ℝ) (st : ℝ × ℝ) : ℝ × ℝ :=
  (st.1 + τ * twoOscDetunedGapDrift Δω st.2 st.1, st.2 + Spine.clr η lam st.1 st.2)

/-- Multi-step discrete detuned reciprocal phase–bond trajectory iterating `detunedRecipStep`. -/
def detunedRecipTraj (η lam τ Δω : ℝ) : ℕ → ℝ × ℝ → ℝ × ℝ
  | 0, st => st
  | n + 1, st => detunedRecipTraj η lam τ Δω n (detunedRecipStep η lam τ Δω st)

/-- Intrinsic frequency assignment on an `(nA + nB)`-oscillator two-cluster graph:
Topic A (`i < nA`) carries natural frequency `ωA`; Topic B (`nA ≤ i`) carries `ωB`. -/
def twoClusterFreq (nA nB : ℕ) (ωA ωB : ℝ) (i : Fin (nA + nB)) : ℝ :=
  if i.1 < nA then ωA else ωB

/-- Predicate identifying whether two oscillators belong to the same topic cluster. -/
def sameCluster (nA nB : ℕ) (i j : Fin (nA + nB)) : Prop :=
  i.1 < nA ↔ j.1 < nA

instance instDecidableSameCluster (nA nB : ℕ) (i j : Fin (nA + nB)) :
    Decidable (sameCluster nA nB i j) := by
  unfold sameCluster
  infer_instance

/-- Full `(nA + nB)`-oscillator coupled graph step driven directly by `Spine.canonPhaseFlow` (phases)
and `Spine.clr` (all off-diagonal bonds). -/
def clusterStep (nA nB : ℕ) (η lam τ ωA ωB : ℝ)
    (st : (Fin (nA + nB) → ℝ) × (Fin (nA + nB) → Fin (nA + nB) → ℝ)) :
    (Fin (nA + nB) → ℝ) × (Fin (nA + nB) → Fin (nA + nB) → ℝ) :=
  let Knn : Coupling (Fin (nA + nB)) := fun i j => if i ≠ j then (st.2 i j).toNNReal else 0
  let s : Spine.State (nA + nB) := Spine.unitState st.1
  (fun i => st.1 i + τ * Spine.canonPhaseFlow Knn (twoClusterFreq nA nB ωA ωB) 0 s i,
   fun i j => if i = j then 0 else st.2 i j + Spine.clr η lam (st.1 j - st.1 i) (st.2 i j))

/-- Iterated `n`-step trajectory of the full `(nA + nB)`-oscillator two-cluster coupled graph. -/
def clusterTraj (nA nB : ℕ) (η lam τ ωA ωB : ℝ) :
    ℕ → (Fin (nA + nB) → ℝ) × (Fin (nA + nB) → Fin (nA + nB) → ℝ) →
    (Fin (nA + nB) → ℝ) × (Fin (nA + nB) → Fin (nA + nB) → ℝ)
  | 0, st => st
  | n + 1, st => clusterStep nA nB η lam τ ωA ωB (clusterTraj nA nB η lam τ ωA ωB n st)

/-! ### Family 5 Definitions: Coupling Profile Bridge (`R₀` ↔ `R_gww`) -/

/-- Abstract CLR coupling response profile `R : ℝ → ℝ` capturing shared structural axioms of both
smooth Bessel `R₀` (`C = 1/2`) and bistable rational `R_gww` (`C = 2/3`). -/
structure CLRProfile where
  R : ℝ → ℝ
  C : ℝ
  hC_pos : 0 < C
  zero_eq : R 0 = 0
  pos_on_pos : ∀ {k : ℝ}, 0 < k → 0 < R k
  lt_one : ∀ {k : ℝ}, 0 ≤ k → R k < 1
  mono : ∀ {a b : ℝ}, 0 ≤ a → a ≤ b → R a ≤ R b
  cont : ContinuousOn R (Set.Ici (0 : ℝ))
  le_linear : ∀ {k : ℝ}, 0 ≤ k → R k ≤ C * k

/-- Profile-parametric CLR drift `η * (P.R k * cos Δφ - 2 * lam * k)`. -/
def profileClr (P : CLRProfile) (η lam Δφ k : ℝ) : ℝ :=
  η * (P.R k * Real.cos Δφ - 2 * lam * k)

/-- Profile-parametric discrete bond step `k ↦ k + profileClr P η lam Δφ k`. -/
def profileBondStep (P : CLRProfile) (η lam Δφ k : ℝ) : ℝ :=
  k + profileClr P η lam Δφ k

/-- Profile-parametric discrete bond trajectory at fixed angle `Δφ`. -/
def profileBondTraj (P : CLRProfile) (η lam Δφ : ℝ) : ℕ → ℝ → ℝ
  | 0, k => k
  | n + 1, k => profileBondTraj P η lam Δφ n (profileBondStep P η lam Δφ k)

/-- Profile-parametric discrete two-way reciprocal phase–bond step (`Spine.canonPhaseFlow ↔ profileClr`). -/
def profileRecipStep (P : CLRProfile) (η lam τ : ℝ) (st : ℝ × ℝ) : ℝ × ℝ :=
  (st.1 + τ * twoOscPhaseGapDrift st.2 st.1, st.2 + profileClr P η lam st.1 st.2)

/-- Profile-parametric discrete two-way reciprocal phase–bond trajectory. -/
def profileRecipTraj (P : CLRProfile) (η lam τ : ℝ) : ℕ → ℝ × ℝ → ℝ × ℝ
  | 0, st => st
  | n + 1, st => profileRecipTraj P η lam τ n (profileRecipStep P η lam τ st)

/-- Profile-parametric mobility `m_P(k) = η * P.R k`. -/
def profileMobility (P : CLRProfile) (η k : ℝ) : ℝ :=
  η * P.R k

/-- Profile-parametric structure cost slope `U'_P(k) = 2 * k / (r * P.R k)`. -/
def profileCostSlope (P : CLRProfile) (r k : ℝ) : ℝ :=
  2 * k / (r * P.R k)

/-- Profile-parametric structure cost `U_P(k) = ∫₁^k U'_P(s) ds`. -/
def profileCost (P : CLRProfile) (r k : ℝ) : ℝ :=
  ∫ s in (1 : ℝ)..k, profileCostSlope P r s

/-- Smooth concave `U(1)` Bessel profile `r0Profile` (`R := Bessel.R0`, `C := 1/2`). -/
def r0Profile : CLRProfile where
  R := Bessel.R0
  C := 1 / 2
  hC_pos := by norm_num
  zero_eq := Foundation.Rung0.R0_zero
  pos_on_pos := fun hk => div_pos (Bessel.I1_pos _ hk) (Bessel.I0_pos _)
  lt_one := fun {k} hk => by
    rcases eq_or_lt_of_le hk with rfl | hpos
    · rw [Foundation.Rung0.R0_zero]; norm_num
    · have hderiv := Bessel.R0_deriv_pos k hpos
      have hrpos : 0 < Bessel.R0 k := div_pos (Bessel.I1_pos k hpos) (Bessel.I0_pos k)
      have hdiv : 0 < Bessel.R0 k / k := div_pos hrpos hpos
      nlinarith only [hderiv, hrpos, hdiv]
  mono := fun ha hab => by
    rcases eq_or_lt_of_le hab with rfl | hlt
    · exact le_rfl
    · exact (Bessel.R0_strictMonoOn ha (le_trans ha hab) hlt).le
  cont := Bessel.continuous_R0.continuousOn
  le_linear := fun hk => by
    rcases eq_or_lt_of_le hk with rfl | hpos
    · rw [Foundation.Rung0.R0_zero]; norm_num
    · have hlt := SettledLattice.R0_lt_half hpos
      linarith

/-- Bistable rational `CLR-BISTABLE-N3` profile `gwwProfile` (`R := R_gww`, `C := 2/3`). -/
def gwwProfile : CLRProfile where
  R := R_gww
  C := 2 / 3
  hC_pos := by norm_num
  zero_eq := R_gww_zero
  pos_on_pos := fun hk => (R_gww_bounds hk.le).2.2 hk
  lt_one := fun hk => (R_gww_bounds hk).2.1
  mono := fun ha hab => R_gww_mono ha hab
  cont := R_gww_continuousOn
  le_linear := fun hk => R_gww_le_two_thirds hk

end CoreDefinitions

/-! ## Section 1 — Private Algebraic, Trigonometric, Bessel & Profile Helpers -/

section PrivateHelpers

private lemma vecNormSq_nonneg {D : ℕ} (v : Fin D → ℝ) : 0 ≤ vecNormSq v := by
  unfold vecNormSq dotProduct
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)

private lemma vecNormSq_smul {D : ℕ} (a : ℝ) (v : Fin D → ℝ) :
    vecNormSq (a • v) = a ^ 2 * vecNormSq v := by
  unfold vecNormSq dotProduct
  simp only [Pi.smul_apply, smul_eq_mul]
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => by ring

private lemma abs_dotProduct_le_sqrt_mul {D : ℕ} (u v : Fin D → ℝ) :
    |dotProduct u v| ≤ Real.sqrt (vecNormSq u) * Real.sqrt (vecNormSq v) := by
  have hcs : (dotProduct u v) ^ 2 ≤ vecNormSq u * vecNormSq v := by
    unfold vecNormSq dotProduct
    have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin D)) u v
    simpa [pow_two] using h
  have h1 : Real.sqrt ((dotProduct u v) ^ 2) ≤ Real.sqrt (vecNormSq u * vecNormSq v) :=
    Real.sqrt_le_sqrt hcs
  rw [Real.sqrt_sq_eq_abs, Real.sqrt_mul (vecNormSq_nonneg u)] at h1
  exact h1

private lemma sqrt_vecNormSq_add_le {D : ℕ} (u v : Fin D → ℝ) :
    Real.sqrt (vecNormSq (u + v)) ≤ Real.sqrt (vecNormSq u) + Real.sqrt (vecNormSq v) := by
  have hsq : vecNormSq (u + v) ≤ (Real.sqrt (vecNormSq u) + Real.sqrt (vecNormSq v)) ^ 2 := by
    have hexp : vecNormSq (u + v) = vecNormSq u + 2 * dotProduct u v + vecNormSq v := by
      unfold vecNormSq dotProduct
      simp only [Pi.add_apply]
      have h1 : ∀ i : Fin D, (u i + v i) * (u i + v i) = u i * u i + 2 * (u i * v i) + v i * v i :=
        fun i => by ring
      simp_rw [h1, Finset.sum_add_distrib, ← Finset.mul_sum]
    have hcs := abs_dotProduct_le_sqrt_mul u v
    have hle : dotProduct u v ≤ Real.sqrt (vecNormSq u) * Real.sqrt (vecNormSq v) :=
      le_trans (le_abs_self _) hcs
    have hsu : Real.sqrt (vecNormSq u) ^ 2 = vecNormSq u := Real.sq_sqrt (vecNormSq_nonneg u)
    have hsv : Real.sqrt (vecNormSq v) ^ 2 = vecNormSq v := Real.sq_sqrt (vecNormSq_nonneg v)
    nlinarith
  have hnn : 0 ≤ Real.sqrt (vecNormSq u) + Real.sqrt (vecNormSq v) :=
    add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
  exact (Real.sqrt_le_iff).2 ⟨hnn, hsq⟩

private lemma sqrt_vecNormSq_sum_le {ι : Type*} {D : ℕ} (s : Finset ι) (f : ι → Fin D → ℝ) :
    Real.sqrt (vecNormSq (∑ i ∈ s, f i)) ≤ ∑ i ∈ s, Real.sqrt (vecNormSq (f i)) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [vecNormSq]
  | insert a s ha ih =>
      rw [Finset.sum_insert ha, Finset.sum_insert ha]
      exact le_trans (sqrt_vecNormSq_add_le (f a) (∑ i ∈ s, f i)) (add_le_add le_rfl ih)

private lemma rot2_transpose (θ : ℝ) : (rot2 θ)ᵀ = rot2 (-θ) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [rot2, Real.cos_neg, Real.sin_neg]

private lemma rot2_mul (θ₁ θ₂ : ℝ) : rot2 θ₁ * rot2 θ₂ = rot2 (θ₁ + θ₂) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [rot2, Matrix.mul_apply, Fin.sum_univ_two, Real.cos_add, Real.sin_add] <;> ring

private lemma rot2_zero : rot2 0 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [rot2]

private lemma dotProduct_rot2 (θ₁ θ₂ : ℝ) (x y : Fin 2 → ℝ) :
    dotProduct (rot2 θ₁ *ᵥ x) (rot2 θ₂ *ᵥ y) = dotProduct x (rot2 (θ₂ - θ₁) *ᵥ y) := by
  calc
    dotProduct (rot2 θ₁ *ᵥ x) (rot2 θ₂ *ᵥ y)
        = dotProduct (x ᵥ* (rot2 θ₁)ᵀ) (rot2 θ₂ *ᵥ y) := by
            rw [← Matrix.mulVec_transpose, Matrix.transpose_transpose]
    _ = dotProduct x ((rot2 θ₁)ᵀ *ᵥ (rot2 θ₂ *ᵥ y)) :=
          (Matrix.dotProduct_mulVec x (rot2 θ₁)ᵀ (rot2 θ₂ *ᵥ y)).symm
    _ = dotProduct x (((rot2 θ₁)ᵀ * rot2 θ₂) *ᵥ y) := by rw [Matrix.mulVec_mulVec]
    _ = dotProduct x (rot2 (θ₂ - θ₁) *ᵥ y) := by
          rw [rot2_transpose, rot2_mul, show -θ₁ + θ₂ = θ₂ - θ₁ by ring]

private lemma dotProduct_rot2_self (θ : ℝ) (u : Fin 2 → ℝ) :
    dotProduct u (rot2 θ *ᵥ u) = Real.cos θ * dotProduct u u := by
  simp only [dotProduct, Matrix.mulVec, rot2, Fin.sum_univ_two, Matrix.of_apply,
    Matrix.cons_val_zero, Matrix.cons_val_one]
  ring

private lemma rotInner_eq_diff {m : ℕ} (θ_w θ_r : ℝ) (k q : Fin m → Fin 2 → ℝ) :
    rotInner θ_w θ_r k q = ∑ p : Fin m, dotProduct (k p) (rot2 (θ_r - θ_w) *ᵥ q p) := by
  unfold rotInner
  refine Finset.sum_congr rfl fun p _ => dotProduct_rot2 θ_w θ_r (k p) (q p)

private lemma rotInner_same_angle {m : ℕ} (θ : ℝ) (k q : Fin m → Fin 2 → ℝ) :
    rotInner θ θ k q = rotInner 0 0 k q := by
  rw [rotInner_eq_diff, rotInner_eq_diff, sub_self, sub_self]

private lemma one_sub_cos_eq_two_sin_sq (δ : ℝ) :
    1 - Real.cos δ = 2 * Real.sin (δ / 2) ^ 2 := by
  have h := Real.cos_two_mul (δ / 2)
  have h2 : 2 * (δ / 2) = δ := by ring
  rw [h2] at h
  have hsc := Real.sin_sq_add_cos_sq (δ / 2)
  nlinarith

private lemma one_sub_cos_ge_quad {δ : ℝ} (hδ : |δ| ≤ Real.pi) :
    (2 / Real.pi ^ 2) * δ ^ 2 ≤ 1 - Real.cos δ := by
  rw [one_sub_cos_eq_two_sin_sq]
  have habs0 : 0 ≤ |δ| / 2 := by positivity
  have habs1 : |δ| / 2 ≤ Real.pi / 2 := by linarith
  have hsin : (2 / Real.pi) * (|δ| / 2) ≤ Real.sin (|δ| / 2) := Real.mul_le_sin habs0 habs1
  have hsin_abs : Real.sin (|δ| / 2) = |Real.sin (δ / 2)| := by
    by_cases h : 0 ≤ δ
    · rw [abs_of_nonneg h, abs_of_nonneg
        (Real.sin_nonneg_of_nonneg_of_le_pi (by linarith) (by linarith [abs_of_nonneg h]))]
    · push Not at h
      rw [abs_of_neg h]
      have hneg : -δ / 2 = -(δ / 2) := by ring
      rw [hneg, Real.sin_neg]
      have hsn : 0 ≤ -Real.sin (δ / 2) := by
        rw [← Real.sin_neg]
        exact Real.sin_nonneg_of_nonneg_of_le_pi (by linarith) (by linarith [abs_of_neg h])
      rw [abs_of_nonpos (by linarith)]
  have hsq : ((2 / Real.pi) * (|δ| / 2)) ^ 2 ≤ Real.sin (δ / 2) ^ 2 := by
    have hnn : 0 ≤ (2 / Real.pi) * (|δ| / 2) := by positivity
    calc
      ((2 / Real.pi) * (|δ| / 2)) ^ 2 ≤ Real.sin (|δ| / 2) ^ 2 := pow_le_pow_left₀ hnn hsin 2
      _ = |Real.sin (δ / 2)| ^ 2 := by rw [hsin_abs]
      _ = Real.sin (δ / 2) ^ 2 := sq_abs _
  have hid : 2 * ((2 / Real.pi) * (|δ| / 2)) ^ 2 = (2 / Real.pi ^ 2) * δ ^ 2 := by
    have hpi : Real.pi ≠ 0 := Real.pi_pos.ne'
    have hsqd : |δ| ^ 2 = δ ^ 2 := sq_abs δ
    field_simp [hpi]
    nlinarith [hsqd]
  nlinarith

private lemma Q_subj4_orth : Q_subj4ᵀ * Q_subj4 = 1 ∧ Q_subj4 * Q_subj4ᵀ = 1 := by
  constructor <;> (ext i j; fin_cases i <;> fin_cases j <;>
    simp [Q_subj4, Matrix.mul_apply, Fin.sum_univ_four])

private lemma Q_obj4_orth : Q_obj4ᵀ * Q_obj4 = 1 ∧ Q_obj4 * Q_obj4ᵀ = 1 := by
  constructor <;> (ext i j; fin_cases i <;> fin_cases j <;>
    simp [Q_obj4, Matrix.mul_apply, Fin.sum_univ_four])

private lemma P_slot4_psd : P_slot4.PosSemidef := by
  unfold P_slot4
  refine Matrix.PosSemidef.diagonal fun i => ?_
  fin_cases i <;> norm_num

private lemma A_subj4_eq :
    A_subj4 = !![0, -(1 / 2 : ℝ), 0, 0;
                 (1 / 2 : ℝ), 0, 0, 0;
                 0, 0, 0, 0;
                 0, 0, 0, 0] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [A_subj4, Q_subj4, P_slot4, Matrix.mul_apply, Fin.sum_univ_four]

private lemma A_obj4_eq :
    A_obj4 = !![0, 0, 0, 0;
                0, 0, 0, 0;
                (1 / 2 : ℝ), 0, 0, 0;
                0, (1 / 2 : ℝ), 0, 0] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [A_obj4, Q_obj4, P_slot4, Matrix.mul_apply, Fin.sum_univ_four]

private lemma R_swap6_orth : R_swap6ᵀ * R_swap6 = 1 ∧ R_swap6 * R_swap6ᵀ = 1 := by
  constructor
  · ext i j
    simp only [Matrix.mul_apply, Matrix.transpose_apply, R_swap6, Matrix.of_apply, Matrix.one_apply]
    have hcomp := Equiv.sum_comp swap6Perm.symm
      (fun k : Fin 6 => (if swap6Perm k = i then (1 : ℝ) else 0) * (if swap6Perm k = j then 1 else 0))
    rw [← hcomp]
    simp only [Equiv.apply_symm_apply, mul_ite, mul_one, mul_zero]
    rw [Finset.sum_ite_eq']
    simp [eq_comm]
  · ext i j
    simp only [Matrix.mul_apply, Matrix.transpose_apply, R_swap6, Matrix.of_apply, Matrix.one_apply]
    simp only [mul_ite, mul_one, mul_zero]
    rw [Finset.sum_ite_eq]
    simp only [Finset.mem_univ, ↓reduceIte]
    by_cases h : i = j
    · subst h; simp
    · simp [h]

private lemma R_swap6_transpose_mulVec_stdBasis (k : Fin 6) :
    R_swap6ᵀ *ᵥ stdBasis k = stdBasis (swap6Perm k) := by
  ext i
  simp only [Matrix.mulVec, dotProduct, Matrix.transpose_apply, R_swap6, Matrix.of_apply, stdBasis]
  simp only [mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_eq']
  simp [Finset.mem_univ, eq_comm]

private lemma stdBasis_dot_eq {D : ℕ} (i j : Fin D) :
    dotProduct (stdBasis i) (stdBasis j) = if i = j then 1 else 0 := by
  unfold dotProduct stdBasis
  simp only [mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_eq']
  simp [Finset.mem_univ, eq_comm]

private lemma r0_lower_poly_local {k : ℝ} (hk : 0 < k) :
    (k / 2) * (1 - k ^ 2) < R0 k := by
  have hsharp : k * (1 - R0 k ^ 2) < 2 * R0 k := scha_sharp k hk
  have hpos : 0 < R0 k := div_pos (I1_pos k hk) (I0_pos k)
  have hlt : R0 k < k / 2 := SettledLattice.R0_lt_half hk
  have hsq : R0 k ^ 2 < k ^ 2 := by nlinarith
  have hcmp : k * (1 - k ^ 2) < k * (1 - R0 k ^ 2) := by nlinarith
  linarith

private lemma r0_ge_twelve_twentyfifths {k : ℝ} (hk0 : 0 < k) (hk1 : k ≤ 1 / 5) :
    (12 / 25 : ℝ) * k < R0 k := by
  have hlow := r0_lower_poly_local hk0
  have hsq : k ^ 2 ≤ 1 / 25 := by nlinarith
  nlinarith

private lemma r0_ge_two_fifths_on_quarter {k : ℝ} (hk0 : 0 < k) (hk1 : k ≤ 1 / 4) :
    (2 / 5 : ℝ) * k < R0 k := by
  have hlow := r0_lower_poly_local hk0
  have hsq : k ^ 2 ≤ 1 / 16 := by nlinarith
  nlinarith

private lemma cos_ge_half_pi_div_three {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ Real.pi / 3) :
    (1 / 2 : ℝ) ≤ Real.cos θ := by
  rw [← Real.cos_pi_div_three]
  exact Real.antitoneOn_cos ⟨h0, le_trans h1 (by linarith [Real.pi_pos])⟩
    ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩ h1

private lemma sin_ge_half_pi_div_three {θ : ℝ} (h0 : 0 ≤ θ) (h1 : θ ≤ Real.pi / 3) :
    (1 / 2 : ℝ) * θ ≤ Real.sin θ := by
  have h2pi : (2 / Real.pi) * θ ≤ Real.sin θ :=
    Real.mul_le_sin h0 (le_trans h1 (by linarith [Real.pi_pos]))
  have hpi4 : Real.pi ≤ 4 := le_trans Real.pi_lt_four.le le_rfl
  have hfrac : (1 / 2 : ℝ) ≤ 2 / Real.pi := by
    rw [div_le_div_iff₀ (by norm_num) Real.pi_pos]; linarith
  nlinarith

private lemma sin_pi_div_four_gt_seven_tenths : (7 / 10 : ℝ) < Real.sin (Real.pi / 4) := by
  rw [Real.sin_pi_div_four]
  have hsq : ((7 / 5 : ℝ)) ^ 2 < (Real.sqrt 2) ^ 2 := by
    rw [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]; norm_num
  have hrt : (7 / 5 : ℝ) < Real.sqrt 2 := by nlinarith [Real.sqrt_nonneg 2]
  linarith

private lemma sin_pi_div_three_gt_four_fifths : (4 / 5 : ℝ) < Real.sin (Real.pi / 3) := by
  rw [Real.sin_pi_div_three]
  have hsq : ((8 / 5 : ℝ)) ^ 2 < (Real.sqrt 3) ^ 2 := by
    rw [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)]; norm_num
  have hrt : (8 / 5 : ℝ) < Real.sqrt 3 := by nlinarith [Real.sqrt_nonneg 3]
  linarith

private lemma singleBondSpineFreeCap_eq {r k Δφ : ℝ} (hk : 0 ≤ k) :
    singleBondSpineFreeCap r k Δφ = k * Real.cos Δφ - clrCost r k := by
  unfold singleBondSpineFreeCap
  have hE : Spine.energy (bondCoupling singleBondGraph (fun _ => k.toNNReal)) (twoOscState Δφ) =
      -(k * Real.cos Δφ) := by
    rw [show twoOscState Δφ = Spine.unitState ![Δφ, 0] from rfl, energy_unit_eq_bondEnergy]
    unfold JointCoherenceAscent.energy bondDiff singleBondGraph
    simp [Real.coe_toNNReal k hk]
  rw [hE]
  ring

private lemma clrCost_diff_le_half {a b : ℝ} (ha : 0 < a) (hab : a ≤ b) (hb : b ≤ 1 / 5) :
    clrCost 10 b - clrCost 10 a ≤ (1 / 2 : ℝ) * (b - a) := by
  have hcont : ContinuousOn (clrCostSlope 10) (Set.Ioi 0) := by
    intro x hx
    have hR : R0 x ≠ 0 := (div_pos (I1_pos x hx) (I0_pos x)).ne'
    unfold clrCostSlope
    exact ((continuous_const.mul continuous_id).continuousAt.div
      (continuous_const.mul continuous_R0).continuousAt (mul_ne_zero (by norm_num) hR)).continuousWithinAt
  have hint_a : IntervalIntegrable (clrCostSlope 10) MeasureTheory.volume 1 a :=
    (hcont.mono fun x hx => by
      show 0 < x
      rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
  have hint_b : IntervalIntegrable (clrCostSlope 10) MeasureTheory.volume 1 b :=
    (hcont.mono fun x hx => by
      show 0 < x
      rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
  have hint_ab : IntervalIntegrable (clrCostSlope 10) MeasureTheory.volume a b :=
    (hcont.mono fun x hx => by
      show 0 < x
      rcases Set.mem_uIcc.mp hx with h | h <;> linarith).intervalIntegrable
  have hsub : clrCost 10 b - clrCost 10 a = ∫ s in a..b, clrCostSlope 10 s := by
    unfold clrCost
    have hadd := intervalIntegral.integral_add_adjacent_intervals hint_a hint_ab
    linarith
  rw [hsub]
  have hbound : ∫ s in a..b, clrCostSlope 10 s ≤ ∫ _s in a..b, (1 / 2 : ℝ) := by
    refine intervalIntegral.integral_mono_on hab hint_ab intervalIntegrable_const fun s hs => ?_
    have hs0 : 0 < s := lt_of_lt_of_le ha hs.1
    have hs1 : s ≤ 1 / 5 := le_trans hs.2 hb
    have hR : (12 / 25 : ℝ) * s < R0 s := r0_ge_twelve_twentyfifths hs0 hs1
    have hRpos : 0 < R0 s := div_pos (I1_pos s hs0) (I0_pos s)
    unfold clrCostSlope
    rw [div_le_iff₀ (mul_pos (by norm_num : (0 : ℝ) < 10) hRpos)]
    nlinarith only [hR, hs0]
  simpa [intervalIntegral.integral_const, smul_eq_mul, mul_comm] using hbound

private lemma twoOscDetunedGapDrift_eq {Δω k θ : ℝ} (hk : 0 ≤ k) :
    twoOscDetunedGapDrift Δω k θ = Δω - 2 * k * Real.sin θ := by
  unfold twoOscDetunedGapDrift Spine.canonPhaseFlow twoOscCoupling twoOscState Spine.unitState
    Spine.Kr
  simp only [Fin.sum_univ_two, ne_eq, not_true_eq_false, ↓reduceIte, Fin.isValue,
    Matrix.cons_val_zero, Matrix.cons_val_one, NNReal.coe_zero, NNReal.coe_one,
    zero_mul, mul_one, Pi.zero_apply, add_zero, zero_add]
  have h01 : ((0 : Fin 2) ≠ (1 : Fin 2)) := by decide
  have h10 : ((1 : Fin 2) ≠ (0 : Fin 2)) := by decide
  simp only [h01, h10, not_false_eq_true, ↓reduceIte, Real.coe_toNNReal k hk, ← Real.Angle.coe_sub,
    Real.Angle.sin_coe, zero_sub, sub_zero, Real.sin_neg]
  ring

private lemma detunedRecipTraj_succ (η lam τ Δω : ℝ) (n : ℕ) (st : ℝ × ℝ) :
    detunedRecipTraj η lam τ Δω (n + 1) st =
      detunedRecipStep η lam τ Δω (detunedRecipTraj η lam τ Δω n st) := by
  induction n generalizing st with
  | zero => rfl
  | succ m ih => exact ih (detunedRecipStep η lam τ Δω st)

private lemma profileBondTraj_succ (P : CLRProfile) (η lam Δφ : ℝ) (n : ℕ) (k : ℝ) :
    profileBondTraj P η lam Δφ (n + 1) k =
      profileBondStep P η lam Δφ (profileBondTraj P η lam Δφ n k) := by
  induction n generalizing k with
  | zero => rfl
  | succ m ih => exact ih (profileBondStep P η lam Δφ k)

private lemma profileRecipTraj_succ (P : CLRProfile) (η lam τ : ℝ) (n : ℕ) (st : ℝ × ℝ) :
    profileRecipTraj P η lam τ (n + 1) st =
      profileRecipStep P η lam τ (profileRecipTraj P η lam τ n st) := by
  induction n generalizing st with
  | zero => rfl
  | succ m ih => exact ih (profileRecipStep P η lam τ st)

private lemma clrBondTraj_succ_local (η lam θ : ℝ) (n : ℕ) (k : ℝ) :
    clrBondTraj η lam θ (n + 1) k = clrBondStep η lam θ (clrBondTraj η lam θ n k) := by
  induction n generalizing k with
  | zero => rfl
  | succ m ih => exact ih (clrBondStep η lam θ k)

private lemma detuned_phase_map_strictMono {τ Δω k θ₁ θ₂ : ℝ}
    (hτ0 : 0 < τ) (hτ1 : τ ≤ 1 / 12) (_hk0 : 0 ≤ k) (hk1 : k ≤ 5)
    (hθ1_0 : 0 ≤ θ₁) (hθ2_pi : θ₂ ≤ Real.pi / 3) (hlt : θ₁ < θ₂) :
    θ₁ + τ * (Δω - 2 * k * Real.sin θ₁) < θ₂ + τ * (Δω - 2 * k * Real.sin θ₂) := by
  have hsin_diff : Real.sin θ₂ - Real.sin θ₁ ≤ θ₂ - θ₁ := by
    have hlip := Real.abs_sin_sub_sin_le θ₂ θ₁
    have h1 := le_trans (le_abs_self _) hlip
    rwa [abs_of_pos (sub_pos.mpr hlt)] at h1
  have h2tk : 2 * τ * k ≤ 5 / 6 := by nlinarith only [hτ0, hτ1, _hk0, hk1]
  have hprod : 2 * τ * k * (Real.sin θ₂ - Real.sin θ₁) ≤ (5 / 6 : ℝ) * (θ₂ - θ₁) := by
    have hsin_nn : 0 ≤ Real.sin θ₂ - Real.sin θ₁ := by
      have hmono := Real.strictMonoOn_sin
        ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩
        ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩ hlt
      linarith
    calc
      2 * τ * k * (Real.sin θ₂ - Real.sin θ₁)
          ≤ (5 / 6 : ℝ) * (Real.sin θ₂ - Real.sin θ₁) := mul_le_mul_of_nonneg_right h2tk hsin_nn
      _ ≤ (5 / 6 : ℝ) * (θ₂ - θ₁) := mul_le_mul_of_nonneg_left hsin_diff (by norm_num)
  linarith

private lemma profile_tenth_step_bounds (P : CLRProfile)
    (hlow_small : ∀ {k : ℝ}, 0 < k → k ≤ 1 / 5 → (2 / 5 : ℝ) * k < P.R k)
    {η θ k₀ k : ℝ} (hη0 : 0 < η) (hη1 : η ≤ 1 / 2)
    (hθ0 : 0 ≤ θ) (hθ1 : θ ≤ Real.pi / 3)
    (hk0 : 0 < k₀) (hk0_le : k₀ ≤ 1 / 10)
    (hlo : k₀ ≤ k) (hhi : k ≤ 5) :
    k₀ < k + profileClr P η (10 : ℝ)⁻¹ θ k ∧
    k + profileClr P η (10 : ℝ)⁻¹ θ k ≤ 5 := by
  have hk_pos : 0 < k := lt_of_lt_of_le hk0 hlo
  have hcos_ge : (1 / 2 : ℝ) ≤ Real.cos θ := cos_ge_half_pi_div_three hθ0 hθ1
  have hcos_le : Real.cos θ ≤ 1 := Real.cos_le_one θ
  have hR_pos : 0 < P.R k := P.pos_on_pos hk_pos
  have hR_lt1 : P.R k < 1 := P.lt_one hk_pos.le
  have hstep_eq : k + profileClr P η (10 : ℝ)⁻¹ θ k =
      (1 - η / 5) * k + η * P.R k * Real.cos θ := by
    unfold profileClr; ring
  rw [hstep_eq]
  refine ⟨?_, ?_⟩
  · by_cases hksmall : k ≤ 1 / 5
    · have hRgt : (2 / 5 : ℝ) * k < P.R k := hlow_small hk_pos hksmall
      have hterm : (1 / 5 : ℝ) * k < P.R k * Real.cos θ := by nlinarith
      have hpos : 0 < η * (P.R k * Real.cos θ - k / 5) := mul_pos hη0 (by linarith)
      linarith
    · push Not at hksmall
      have hprod_pos : 0 < η * P.R k * Real.cos θ := by positivity
      have h9 : (9 / 10 : ℝ) * k ≤ (1 - η / 5) * k := by nlinarith
      linarith
  · have hprod_le : η * P.R k * Real.cos θ ≤ η := by
      have h1 : P.R k * Real.cos θ ≤ 1 := by nlinarith
      nlinarith
    have h1m : 0 ≤ 1 - η / 5 := by linarith
    have hlin : (1 - η / 5) * k ≤ (1 - η / 5) * 5 := mul_le_mul_of_nonneg_left hhi h1m
    linarith

private lemma profile_step_strictMono_k (P : CLRProfile) {η θ k₁ k₂ : ℝ}
    (hη0 : 0 < η) (hη1 : η ≤ 1 / 2) (hθ0 : 0 ≤ θ) (hθ1 : θ ≤ Real.pi / 3)
    (hk1 : 0 ≤ k₁) (hlt : k₁ < k₂) :
    k₁ + profileClr P η (10 : ℝ)⁻¹ θ k₁ < k₂ + profileClr P η (10 : ℝ)⁻¹ θ k₂ := by
  have hcos_nn : 0 ≤ Real.cos θ := le_trans (by norm_num) (cos_ge_half_pi_div_three hθ0 hθ1)
  have hRm : P.R k₁ ≤ P.R k₂ := P.mono hk1 hlt.le
  unfold profileClr
  have h1 : 0 < (1 - η / 5) * (k₂ - k₁) := mul_pos (by linarith) (by linarith)
  have h2 : η * P.R k₁ * Real.cos θ ≤ η * P.R k₂ * Real.cos θ :=
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hRm hη0.le) hcos_nn
  linarith

private lemma super_dissolve_bounds (n : ℕ) :
    let st := detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) n (0, 1 / 10)
    st.1 = (n : ℝ) * Real.pi ∧
    0 < st.2 ∧
    (∀ m : ℕ, n = 2 * m → st.2 ≤ (161 / 200 : ℝ) ^ m * (1 / 10)) ∧
    (∀ m : ℕ, n = 2 * m + 1 → st.2 ≤ (23 / 20 : ℝ) * (161 / 200 : ℝ) ^ m * (1 / 10)) := by
  induction n with
  | zero =>
      dsimp only [detunedRecipTraj]
      refine ⟨by simp, by norm_num, ?_, ?_⟩
      · intro m hm; have : m = 0 := by omega
        subst this; norm_num
      · intro m hm; omega
  | succ k ih =>
      obtain ⟨hθk, hkk_pos, heven, hodd⟩ := ih
      set stk := detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) k (0, 1 / 10)
      have hstep : detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) (k + 1) (0, 1 / 10) =
          detunedRecipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) stk :=
        detunedRecipTraj_succ _ _ _ _ k _
      have hsin0 : Real.sin stk.1 = 0 := by rw [hθk]; exact Real.sin_nat_mul_pi k
      have hθ_next : (detunedRecipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) stk).1 =
          ((k + 1 : ℕ) : ℝ) * Real.pi := by
        unfold detunedRecipStep
        rw [twoOscDetunedGapDrift_eq hkk_pos.le, hsin0, hθk]
        push_cast; ring
      have hR_lt : R0 stk.2 < stk.2 / 2 := SettledLattice.R0_lt_half hkk_pos
      have hR_pos : 0 < R0 stk.2 := div_pos (I1_pos _ hkk_pos) (I0_pos _)
      have hk_pos_next :
          0 < (detunedRecipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) stk).2 := by
        unfold detunedRecipStep Spine.clr
        have hcos_ge : -1 ≤ Real.cos stk.1 := Real.neg_one_le_cos _
        have h1 : -(stk.2 / 2) < R0 stk.2 * Real.cos stk.1 := by nlinarith
        linarith
      rw [hstep]
      refine ⟨hθ_next, hk_pos_next, ?_, ?_⟩
      · intro m hm
        cases m with
        | zero => omega
        | succ m' =>
            have hk_eq : k = 2 * m' + 1 := by omega
            have hle_k : stk.2 ≤ (23 / 20 : ℝ) * (161 / 200 : ℝ) ^ m' * (1 / 10) := hodd m' hk_eq
            have hpow_le : (161 / 200 : ℝ) ^ m' ≤ 1 :=
              pow_le_one₀ (by norm_num) (by norm_num)
            have hk_le_q : stk.2 ≤ 1 / 4 := by nlinarith
            have hR_low : (2 / 5 : ℝ) * stk.2 < R0 stk.2 :=
              r0_ge_two_fifths_on_quarter hkk_pos hk_le_q
            have hcos_odd : Real.cos stk.1 = -1 := by
              rw [hθk, hk_eq]
              have harg : ((2 * m' + 1 : ℕ) : ℝ) * Real.pi = (2 * m' : ℝ) * Real.pi + Real.pi := by
                push_cast; ring
              rw [harg, Real.cos_add_pi, show (2 * m' : ℝ) * Real.pi = (m' : ℝ) * (2 * Real.pi) by ring,
                Real.cos_nat_mul_two_pi]
            have hnext_eq :
                (detunedRecipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) stk).2 =
                  (9 / 10 : ℝ) * stk.2 - (1 / 2 : ℝ) * R0 stk.2 := by
              unfold detunedRecipStep Spine.clr; rw [hcos_odd]; ring
            rw [hnext_eq, pow_succ']
            nlinarith
      · intro m hm
        have hk_eq : k = 2 * m := by omega
        have hle_k : stk.2 ≤ (161 / 200 : ℝ) ^ m * (1 / 10) := heven m hk_eq
        have hcos_even : Real.cos stk.1 = 1 := by
          rw [hθk, hk_eq]
          rw [show ((2 * m : ℕ) : ℝ) * Real.pi = (m : ℝ) * (2 * Real.pi) by push_cast; ring,
            Real.cos_nat_mul_two_pi]
        have hnext_eq :
            (detunedRecipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) stk).2 =
              (9 / 10 : ℝ) * stk.2 + (1 / 2 : ℝ) * R0 stk.2 := by
          unfold detunedRecipStep Spine.clr; rw [hcos_even]; ring
        rw [hnext_eq]
        nlinarith

private lemma super_dissolve_tendsto :
    Filter.Tendsto
      (fun n => (detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) n (0, 1 / 10)).2)
      Filter.atTop (nhds 0) := by
  have hbound : ∀ n : ℕ,
      (detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) n (0, 1 / 10)).2 ≤
        (23 / 20 : ℝ) * (161 / 200 : ℝ) ^ (n / 2) * (1 / 10) := by
    intro n
    have hb := super_dissolve_bounds n
    rcases Nat.even_or_odd' n with ⟨m, rfl | rfl⟩
    · have hdiv : (2 * m) / 2 = m := by omega
      rw [hdiv]
      have h1 := hb.2.2.1 m rfl
      have hpow_nn : 0 ≤ (161 / 200 : ℝ) ^ m := by positivity
      nlinarith
    · have hdiv : (2 * m + 1) / 2 = m := by omega
      rw [hdiv]
      exact hb.2.2.2 m rfl
  have hpow : Filter.Tendsto (fun m : ℕ => (23 / 20 : ℝ) * (161 / 200 : ℝ) ^ m * (1 / 10))
      Filter.atTop (nhds 0) := by
    have h0 : Filter.Tendsto (fun m : ℕ => (161 / 200 : ℝ) ^ m) Filter.atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
    simpa using (h0.const_mul (23 / 20 : ℝ)).mul_const (1 / 10 : ℝ)
  have hdiv_top : Filter.Tendsto (fun n : ℕ => n / 2) Filter.atTop Filter.atTop := by
    rw [Filter.tendsto_atTop_atTop]
    intro b
    refine ⟨2 * b, fun n hn => by omega⟩
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds (hpow.comp hdiv_top)
    (fun n => (super_dissolve_bounds n).2.1.le) hbound

private lemma profileCost_hasDerivAt (P : CLRProfile) (r k : ℝ) (hk : 0 < k) :
    HasDerivAt (profileCost P r) (profileCostSlope P r k) k := by
  have hcont : ContinuousOn (profileCostSlope P r) (Set.Ioi 0) := by
    intro x hx
    have hR : P.R x ≠ 0 := (P.pos_on_pos hx).ne'
    have hPcont : ContinuousAt P.R x :=
      (P.cont.continuousWithinAt (show (0 : ℝ) ≤ x from le_of_lt hx)).continuousAt (Ici_mem_nhds hx)
    unfold profileCostSlope
    by_cases hr : r = 0
    · subst hr; simpa using continuousWithinAt_const
    · exact ((continuous_const.mul continuous_id).continuousAt.div
        (continuousAt_const.mul hPcont) (mul_ne_zero hr hR)).continuousWithinAt
  have hsub : Set.uIcc (1 : ℝ) k ⊆ Set.Ioi 0 := by
    intro x hx
    rcases Set.mem_uIcc.mp hx with h | h
    · exact lt_of_lt_of_le one_pos h.1
    · exact lt_of_lt_of_le hk h.1
  have hint : IntervalIntegrable (profileCostSlope P r) MeasureTheory.volume 1 k :=
    (hcont.mono hsub).intervalIntegrable
  have hmeas : StronglyMeasurableAtFilter (profileCostSlope P r) (nhds k) MeasureTheory.volume :=
    hcont.stronglyMeasurableAtFilter isOpen_Ioi k hk
  exact intervalIntegral.integral_hasDerivAt_right hint hmeas (hcont.continuousAt (isOpen_Ioi.mem_nhds hk))

private lemma profile_recip_theorem (P : CLRProfile)
    (hlow_small : ∀ {k : ℝ}, 0 < k → k ≤ 1 / 5 → (2 / 5 : ℝ) * k < P.R k)
    (η τ θ₀ k₀ : ℝ)
    (hη0 : 0 < η) (hη1 : η ≤ 1 / 2)
    (hτ0 : 0 < τ) (hτ1 : τ ≤ 1 / 12)
    (hθ0 : 0 < θ₀) (hθ1 : θ₀ ≤ Real.pi / 3)
    (hk0 : 0 < k₀) (hk1 : k₀ ≤ 1 / 10) :
    let live := fun n => profileRecipTraj P η (10 : ℝ)⁻¹ τ n (θ₀, k₀)
    let fb := fun n => profileRecipTraj P 0 (10 : ℝ)⁻¹ τ n (θ₀, k₀)
    let fp := fun n => profileRecipTraj P η (10 : ℝ)⁻¹ 0 n (θ₀, k₀)
    (∀ n : ℕ,
      0 < (live n).1 ∧ (live n).1 ≤ (1 - τ * k₀) ^ n * θ₀ ∧
      k₀ ≤ (live n).2 ∧ (live n).2 ≤ 5 ∧
      k₀ < (live (n + 1)).2) ∧
    Filter.Tendsto (fun n => (live n).1) Filter.atTop (nhds 0) ∧
    (∀ n : ℕ, (fb n).2 = k₀ ∧ (fp n).1 = θ₀) ∧
    (∀ n : ℕ, 2 ≤ n → (live n).1 < (fb n).1 ∧ (fp n).2 < (live n).2) := by
  set lam : ℝ := (10 : ℝ)⁻¹
  let live : ℕ → ℝ × ℝ := fun n => profileRecipTraj P η lam τ n (θ₀, k₀)
  let fb : ℕ → ℝ × ℝ := fun n => profileRecipTraj P 0 lam τ n (θ₀, k₀)
  let fp : ℕ → ℝ × ℝ := fun n => profileRecipTraj P η lam 0 n (θ₀, k₀)
  have hτk_le : τ * k₀ ≤ 1 / 120 := by nlinarith only [hτ0, hτ1, hk0, hk1]
  have hc0 : 0 < 1 - τ * k₀ := by linarith
  have hc1 : 1 - τ * k₀ < 1 := by
    have h := mul_pos hτ0 hk0; linarith
  have hlive_inv : ∀ n : ℕ,
      0 < (live n).1 ∧ (live n).1 ≤ (1 - τ * k₀) ^ n * θ₀ ∧
      k₀ ≤ (live n).2 ∧ (live n).2 ≤ 5 := by
    intro n
    induction n with
    | zero =>
        simp only [live, profileRecipTraj, pow_zero, one_mul]
        exact ⟨hθ0, le_rfl, le_rfl, by linarith⟩
    | succ m ih =>
        obtain ⟨hθm_pos, hθm_exp, hkm_lo, hkm_hi⟩ := ih
        have hpow_le1 : (1 - τ * k₀) ^ m ≤ 1 := pow_le_one₀ hc0.le hc1.le
        have hθm_le : (live m).1 ≤ θ₀ :=
          le_trans hθm_exp (by simpa using mul_le_mul_of_nonneg_right hpow_le1 hθ0.le)
        have hθm_pi3 : (live m).1 ≤ Real.pi / 3 := le_trans hθm_le hθ1
        have hkm_pos : 0 < (live m).2 := lt_of_lt_of_le hk0 hkm_lo
        have hsin_pos : 0 < Real.sin (live m).1 :=
          Real.sin_pos_of_pos_of_lt_pi hθm_pos (by linarith [Real.pi_pos])
        have hsin_le : Real.sin (live m).1 ≤ (live m).1 := Real.sin_le hθm_pos.le
        have hsin_ge : (1 / 2 : ℝ) * (live m).1 ≤ Real.sin (live m).1 :=
          sin_ge_half_pi_div_three hθm_pos.le hθm_pi3
        have hgap : twoOscPhaseGapDrift (live m).2 (live m).1 =
            -2 * (live m).2 * Real.sin (live m).1 :=
          (discrete_reciprocal_phase_bond_lock_and_two_way_separation
            η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1).1 (live m).2 (live m).1 hkm_pos.le
        have hstep_θ : (live (m + 1)).1 = (live m).1 - 2 * τ * (live m).2 * Real.sin (live m).1 := by
          dsimp only [live]; rw [profileRecipTraj_succ]; unfold profileRecipStep
          rw [hgap]; ring
        have hstep_k : (live (m + 1)).2 = (live m).2 + profileClr P η lam (live m).1 (live m).2 := by
          dsimp only [live]; rw [profileRecipTraj_succ]; rfl
        have hθ_pos : 0 < (live (m + 1)).1 := by
          rw [hstep_θ]
          have h2tk : 2 * τ * (live m).2 ≤ 5 / 6 := by nlinarith only [hτ0, hτ1, hkm_pos, hkm_hi]
          have hprod : 2 * τ * (live m).2 * Real.sin (live m).1 ≤ (5 / 6 : ℝ) * (live m).1 :=
            mul_le_mul h2tk hsin_le hsin_pos.le (by norm_num)
          linarith
        have hθ_exp : (live (m + 1)).1 ≤ (1 - τ * k₀) ^ (m + 1) * θ₀ := by
          rw [hstep_θ, pow_succ']
          have hprod : τ * k₀ * (live m).1 ≤ 2 * τ * (live m).2 * Real.sin (live m).1 := by
            have h1 : τ * k₀ * (live m).1 ≤ τ * (live m).2 * (live m).1 :=
              mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hkm_lo hτ0.le) hθm_pos.le
            have h2 : τ * (live m).2 * (live m).1 ≤ 2 * τ * (live m).2 * Real.sin (live m).1 := by
              have htkpos : 0 < τ * (live m).2 := mul_pos hτ0 hkm_pos
              nlinarith only [htkpos, hsin_ge]
            linarith
          have h2 : (1 - τ * k₀) * (live m).1 ≤ (1 - τ * k₀) * ((1 - τ * k₀) ^ m * θ₀) :=
            mul_le_mul_of_nonneg_left hθm_exp hc0.le
          linarith
        have hkb := profile_tenth_step_bounds P hlow_small hη0 hη1 hθm_pos.le hθm_pi3
          hk0 hk1 hkm_lo hkm_hi
        rw [← hstep_k] at hkb
        exact ⟨hθ_pos, hθ_exp, hkb.1.le, hkb.2⟩
  have hlive_kgt : ∀ n : ℕ, k₀ < (live (n + 1)).2 := by
    intro n
    obtain ⟨hθn_pos, hθn_exp, hkn_lo, hkn_hi⟩ := hlive_inv n
    have hpow_le1 : (1 - τ * k₀) ^ n ≤ 1 := pow_le_one₀ hc0.le hc1.le
    have hθn_pi3 : (live n).1 ≤ Real.pi / 3 :=
      le_trans (le_trans hθn_exp (by simpa using mul_le_mul_of_nonneg_right hpow_le1 hθ0.le)) hθ1
    have hstep_k : (live (n + 1)).2 = (live n).2 + profileClr P η lam (live n).1 (live n).2 := by
      dsimp only [live]; rw [profileRecipTraj_succ]; rfl
    rw [hstep_k]
    exact (profile_tenth_step_bounds P hlow_small hη0 hη1 hθn_pos.le hθn_pi3
      hk0 hk1 hkn_lo hkn_hi).1
  have hlive_tendsto : Filter.Tendsto (fun n => (live n).1) Filter.atTop (nhds 0) := by
    have hpow : Filter.Tendsto (fun n : ℕ => (1 - τ * k₀) ^ n * θ₀) Filter.atTop (nhds 0) := by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hc0.le hc1).mul_const θ₀
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hpow
      (fun n => (hlive_inv n).1.le) (fun n => (hlive_inv n).2.1)
  have hfb_inv : ∀ n : ℕ, (fb n).2 = k₀ ∧ 0 < (fb n).1 ∧ (fb n).1 ≤ θ₀ := by
    intro n
    induction n with
    | zero => exact ⟨rfl, hθ0, le_rfl⟩
    | succ m ih =>
        obtain ⟨hkm, hθm_pos, hθm_le⟩ := ih
        have hgap : twoOscPhaseGapDrift k₀ (fb m).1 = -2 * k₀ * Real.sin (fb m).1 :=
          (discrete_reciprocal_phase_bond_lock_and_two_way_separation
            η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1).1 k₀ (fb m).1 hk0.le
        have hstep_k : (fb (m + 1)).2 = (fb m).2 := by
          dsimp only [fb]; rw [profileRecipTraj_succ]; unfold profileRecipStep profileClr; ring
        have hstep_θ : (fb (m + 1)).1 = (fb m).1 - 2 * τ * k₀ * Real.sin (fb m).1 := by
          dsimp only [fb]; rw [profileRecipTraj_succ]; unfold profileRecipStep
          rw [hkm, hgap]; ring
        have hsin_pos : 0 < Real.sin (fb m).1 :=
          Real.sin_pos_of_pos_of_lt_pi hθm_pos (by linarith [Real.pi_pos])
        have hsin_le : Real.sin (fb m).1 ≤ (fb m).1 := Real.sin_le hθm_pos.le
        refine ⟨hstep_k.trans hkm, ?_, ?_⟩
        · rw [hstep_θ]
          have h2tk : 2 * τ * k₀ ≤ 1 / 60 := by nlinarith only [hτ0, hτ1, hk0, hk1]
          have hprod : 2 * τ * k₀ * Real.sin (fb m).1 ≤ (1 / 60 : ℝ) * (fb m).1 :=
            mul_le_mul h2tk hsin_le hsin_pos.le (by norm_num)
          linarith
        · rw [hstep_θ]; have hpos : 0 < 2 * τ * k₀ * Real.sin (fb m).1 := by positivity
          linarith
  have hfp_inv : ∀ n : ℕ, (fp n).1 = θ₀ ∧ k₀ ≤ (fp n).2 ∧ (fp n).2 ≤ 5 := by
    intro n
    induction n with
    | zero =>
        dsimp only [fp, profileRecipTraj]
        exact ⟨rfl, le_rfl, by linarith⟩
    | succ m ih =>
        obtain ⟨hθm, hkm_lo, hkm_hi⟩ := ih
        have hstep_θ : (fp (m + 1)).1 = (fp m).1 := by
          dsimp only [fp]; rw [profileRecipTraj_succ]; unfold profileRecipStep; ring
        have hstep_k : (fp (m + 1)).2 = (fp m).2 + profileClr P η lam θ₀ (fp m).2 := by
          dsimp only [fp]; rw [profileRecipTraj_succ]; unfold profileRecipStep; rw [hθm]
        have hkb := profile_tenth_step_bounds P hlow_small hη0 hη1 hθ0.le hθ1
          hk0 hk1 hkm_lo hkm_hi
        rw [← hstep_k] at hkb
        exact ⟨hstep_θ.trans hθm, hkb.1.le, hkb.2⟩
  have hθ1_lt : (live 1).1 < θ₀ := by
    have hgap : twoOscPhaseGapDrift k₀ θ₀ = -2 * k₀ * Real.sin θ₀ :=
      (discrete_reciprocal_phase_bond_lock_and_two_way_separation
        η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1).1 k₀ θ₀ hk0.le
    have hsin_pos : 0 < Real.sin θ₀ := Real.sin_pos_of_pos_of_lt_pi hθ0 (by linarith [Real.pi_pos])
    change θ₀ + τ * twoOscPhaseGapDrift k₀ θ₀ < θ₀
    rw [hgap]; have : 0 < 2 * τ * k₀ * Real.sin θ₀ := by positivity
    linarith
  have hsep : ∀ n : ℕ, 2 ≤ n → (live n).1 < (fb n).1 ∧ (fp n).2 < (live n).2 := by
    intro n hn
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
    clear hn
    induction m with
    | zero =>
        have hθ1_eq : (live 1).1 = (fb 1).1 := rfl
        have hk1_eq : (live 1).2 = (fp 1).2 := rfl
        have hθ1_pos : 0 < (live 1).1 := (hlive_inv 1).1
        have hk1_pos : 0 < (live 1).2 := lt_of_lt_of_le hk0 (hlive_inv 1).2.2.1
        have hk1_gt : k₀ < (live 1).2 := hlive_kgt 0
        have hsin1_pos : 0 < Real.sin (live 1).1 :=
          Real.sin_pos_of_pos_of_lt_pi hθ1_pos (by linarith [Real.pi_pos])
        have hgap_l : twoOscPhaseGapDrift (live 1).2 (live 1).1 =
            -2 * (live 1).2 * Real.sin (live 1).1 :=
          (discrete_reciprocal_phase_bond_lock_and_two_way_separation
            η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1).1 (live 1).2 (live 1).1 hk1_pos.le
        have hgap_fb : twoOscPhaseGapDrift k₀ (fb 1).1 = -2 * k₀ * Real.sin (fb 1).1 :=
          (discrete_reciprocal_phase_bond_lock_and_two_way_separation
            η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1).1 k₀ (fb 1).1 hk0.le
        have hθ2_sep : (live 2).1 < (fb 2).1 := by
          have hl2 : (live 2).1 = (live 1).1 - 2 * τ * (live 1).2 * Real.sin (live 1).1 := by
            dsimp only [live]; rw [profileRecipTraj_succ]; unfold profileRecipStep; rw [hgap_l]; ring
          have hf2 : (fb 2).1 = (fb 1).1 - 2 * τ * k₀ * Real.sin (fb 1).1 := by
            dsimp only [fb]; rw [profileRecipTraj_succ]; unfold profileRecipStep
            rw [(hfb_inv 1).1, hgap_fb]; ring
          rw [hl2, hf2, ← hθ1_eq]
          have : 0 < 2 * τ * ((live 1).2 - k₀) * Real.sin (live 1).1 := by
            have hd : 0 < (live 1).2 - k₀ := sub_pos.mpr hk1_gt
            positivity
          linarith
        have hk2_sep : (fp 2).2 < (live 2).2 := by
          have hl2 : (live 2).2 = (live 1).2 + profileClr P η lam (live 1).1 (live 1).2 := by
            dsimp only [live]; rw [profileRecipTraj_succ]; rfl
          have hf2 : (fp 2).2 = (fp 1).2 + profileClr P η lam θ₀ (fp 1).2 := by
            dsimp only [fp]; rw [profileRecipTraj_succ]; unfold profileRecipStep; rw [(hfp_inv 1).1]
          rw [hl2, hf2, ← hk1_eq]
          unfold profileClr
          have hcos_lt : Real.cos θ₀ < Real.cos (live 1).1 :=
            Real.strictAntiOn_cos ⟨hθ1_pos.le, le_trans hθ1_lt.le (le_trans hθ1 (by linarith [Real.pi_pos]))⟩
              ⟨hθ0.le, le_trans hθ1 (by linarith [Real.pi_pos])⟩ hθ1_lt
          have hR_pos : 0 < P.R (live 1).2 := P.pos_on_pos hk1_pos
          have : 0 < η * P.R (live 1).2 * (Real.cos (live 1).1 - Real.cos θ₀) := by
            have hc : 0 < Real.cos (live 1).1 - Real.cos θ₀ := sub_pos.mpr hcos_lt
            positivity
          linarith
        exact ⟨hθ2_sep, hk2_sep⟩
    | succ d ih =>
        set t : ℕ := 2 + d
        obtain ⟨hθt_sep, hkt_sep⟩ := ih
        have hθt_pos : 0 < (live t).1 := (hlive_inv t).1
        have hθt_lt_θ0 : (live t).1 < θ₀ := by
          have h1 : (live t).1 ≤ (1 - τ * k₀) ^ t * θ₀ := (hlive_inv t).2.1
          have hp : (1 - τ * k₀) ^ t < 1 := pow_lt_one₀ hc0.le hc1 (by omega)
          nlinarith only [h1, hp, hθ0]
        have hkt_pos : 0 < (live t).2 := lt_of_lt_of_le hk0 (hlive_inv t).2.2.1
        have hkt_gt : k₀ < (live t).2 := by
          have : t = (1 + d) + 1 := by omega
          rw [this]; exact hlive_kgt (1 + d)
        have hft_pos : 0 < (fb t).1 := (hfb_inv t).2.1
        have hft_le : (fb t).1 ≤ Real.pi / 3 := le_trans (hfb_inv t).2.2 hθ1
        have hsin_pos : 0 < Real.sin (live t).1 :=
          Real.sin_pos_of_pos_of_lt_pi hθt_pos (by linarith [Real.pi_pos])
        have hgap_l : twoOscPhaseGapDrift (live t).2 (live t).1 =
            -2 * (live t).2 * Real.sin (live t).1 :=
          (discrete_reciprocal_phase_bond_lock_and_two_way_separation
            η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1).1 (live t).2 (live t).1 hkt_pos.le
        have hgap_fb : twoOscPhaseGapDrift k₀ (fb t).1 = -2 * k₀ * Real.sin (fb t).1 :=
          (discrete_reciprocal_phase_bond_lock_and_two_way_separation
            η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1).1 k₀ (fb t).1 hk0.le
        have hθ_next_sep : (live (t + 1)).1 < (fb (t + 1)).1 := by
          have hl : (live (t + 1)).1 = (live t).1 - 2 * τ * (live t).2 * Real.sin (live t).1 := by
            dsimp only [live]; rw [profileRecipTraj_succ]; unfold profileRecipStep; rw [hgap_l]; ring
          have hf : (fb (t + 1)).1 = (fb t).1 - 2 * τ * k₀ * Real.sin (fb t).1 := by
            dsimp only [fb]; rw [profileRecipTraj_succ]; unfold profileRecipStep
            rw [(hfb_inv t).1, hgap_fb]; ring
          rw [hl, hf]
          have hmono := detuned_phase_map_strictMono (Δω := 0) hτ0 hτ1 hk0.le (by linarith)
            hθt_pos.le hft_le hθt_sep
          have h1 : (live t).1 - 2 * τ * (live t).2 * Real.sin (live t).1 <
              (live t).1 - 2 * τ * k₀ * Real.sin (live t).1 := by
            have : 0 < 2 * τ * ((live t).2 - k₀) * Real.sin (live t).1 := by
              have hd : 0 < (live t).2 - k₀ := sub_pos.mpr hkt_gt
              positivity
            linarith
          linarith
        have hk_next_sep : (fp (t + 1)).2 < (live (t + 1)).2 := by
          have hl : (live (t + 1)).2 = (live t).2 + profileClr P η lam (live t).1 (live t).2 := by
            dsimp only [live]; rw [profileRecipTraj_succ]; rfl
          have hf : (fp (t + 1)).2 = (fp t).2 + profileClr P η lam θ₀ (fp t).2 := by
            dsimp only [fp]; rw [profileRecipTraj_succ]; unfold profileRecipStep; rw [(hfp_inv t).1]
          rw [hl, hf]
          have hfp_nn : 0 ≤ (fp t).2 := le_trans hk0.le (hfp_inv t).2.1
          have h1 := profile_step_strictMono_k P hη0 hη1 hθ0.le hθ1 hfp_nn hkt_sep
          have hcos_lt : Real.cos θ₀ < Real.cos (live t).1 :=
            Real.strictAntiOn_cos ⟨hθt_pos.le, le_trans hθt_lt_θ0.le (le_trans hθ1 (by linarith [Real.pi_pos]))⟩
              ⟨hθ0.le, le_trans hθ1 (by linarith [Real.pi_pos])⟩ hθt_lt_θ0
          have hR_pos : 0 < P.R (live t).2 := P.pos_on_pos hkt_pos
          have h2 : (live t).2 + profileClr P η lam θ₀ (live t).2 <
              (live t).2 + profileClr P η lam (live t).1 (live t).2 := by
            unfold profileClr
            have : 0 < η * P.R (live t).2 * (Real.cos (live t).1 - Real.cos θ₀) := by
              have hc : 0 < Real.cos (live t).1 - Real.cos θ₀ := sub_pos.mpr hcos_lt
              positivity
            linarith
          exact lt_trans h1 h2
        exact ⟨hθ_next_sep, hk_next_sep⟩
  exact ⟨fun n => ⟨(hlive_inv n).1, (hlive_inv n).2.1, (hlive_inv n).2.2.1,
    (hlive_inv n).2.2.2, hlive_kgt n⟩, hlive_tendsto,
    fun n => ⟨(hfb_inv n).1, (hfp_inv n).1⟩, hsep⟩

private lemma stage2_score_eq {L m₁ m₂ : ℕ} (α : ℝ)
    (q₁ : Fin m₁ → Fin 2 → ℝ)
    (K₁ : Fin (L + 1) → Fin m₁ → Fin 2 → ℝ)
    (K₂ : Fin (L + 1) → Fin m₂ → Fin 2 → ℝ)
    (u : Fin m₂ → Fin 2 → ℝ) (t : Fin (L + 1)) :
    (∑ p : Fin m₂, dotProduct (rot2 (α * (t.1 : ℝ)) *ᵥ K₂ t p)
      (stage1SuccessorPointer α q₁ K₁ u p)) =
    ∑ s : Fin (L + 1),
      rotInner 0 0 (K₁ s) q₁ * rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u := by
  unfold stage1SuccessorPointer
  have h1 : ∀ p : Fin m₂,
      dotProduct (rot2 (α * (t.1 : ℝ)) *ᵥ K₂ t p)
        (∑ s : Fin (L + 1), (rotInner 0 0 (K₁ s) q₁) • (rot2 (α * ((s.1 + 1 : ℕ) : ℝ)) *ᵥ u p)) =
      ∑ s : Fin (L + 1),
        rotInner 0 0 (K₁ s) q₁ *
          dotProduct (rot2 (α * (t.1 : ℝ)) *ᵥ K₂ t p) (rot2 (α * ((s.1 + 1 : ℕ) : ℝ)) *ᵥ u p) := by
    intro p
    rw [dotProduct_sum]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [dotProduct_smul, smul_eq_mul]
  simp_rw [h1]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun s _ => ?_
  rw [← Finset.mul_sum]
  rfl

private lemma dotProduct_orth_mulVec {D : ℕ} {R : Matrix (Fin D) (Fin D) ℝ}
    (hRRt : R * Rᵀ = 1) (x y : Fin D → ℝ) :
    dotProduct (Rᵀ *ᵥ x) (Rᵀ *ᵥ y) = dotProduct x y := by
  calc
    dotProduct (Rᵀ *ᵥ x) (Rᵀ *ᵥ y)
        = dotProduct (x ᵥ* R) (Rᵀ *ᵥ y) := by rw [← Matrix.mulVec_transpose]
    _ = dotProduct x (R *ᵥ (Rᵀ *ᵥ y)) := (Matrix.dotProduct_mulVec x R (Rᵀ *ᵥ y)).symm
    _ = dotProduct x ((R * Rᵀ) *ᵥ y) := by rw [Matrix.mulVec_mulVec]
    _ = dotProduct x y := by rw [hRRt, Matrix.one_mulVec]

private lemma roleBondStep_orth {S D : ℕ} (η : ℝ) (lam : Fin S → ℝ)
    {R : Matrix (Fin D) (Fin D) ℝ} (hRRt : R * Rᵀ = 1)
    (slots : Fin S → Fin D → ℝ) (target : Fin D → ℝ) (k : Fin S → ℝ) :
    roleBondStep η lam (fun s => Rᵀ *ᵥ slots s) (Rᵀ *ᵥ target) k =
      roleBondStep η lam slots target k := by
  funext s
  unfold roleBondStep
  rw [dotProduct_orth_mulVec hRRt]

private lemma roleBondTraj_orth {S D : ℕ} (η : ℝ) (lam : Fin S → ℝ)
    {R : Matrix (Fin D) (Fin D) ℝ} (hRRt : R * Rᵀ = 1)
    (train : List ((Fin S → Fin D → ℝ) × (Fin D → ℝ))) (k₀ : Fin S → ℝ) :
    roleBondTraj η lam (train.map fun ev => (fun s => Rᵀ *ᵥ ev.1 s, Rᵀ *ᵥ ev.2)) k₀ =
      roleBondTraj η lam train k₀ := by
  induction train generalizing k₀ with
  | nil => rfl
  | cons ev rest ih =>
      simp only [List.map_cons, roleBondTraj]
      rw [roleBondStep_orth η lam hRRt]
      exact ih _

private lemma roleInferReadout_orth {S D : ℕ} {R : Matrix (Fin D) (Fin D) ℝ}
    (hRRt : R * Rᵀ = 1) (k : Fin S → ℝ)
    (slots : Fin S → Fin D → ℝ) (cand : Fin D → ℝ) :
    roleInferReadout k (fun s => Rᵀ *ᵥ slots s) (Rᵀ *ᵥ cand) =
      roleInferReadout k slots cand := by
  unfold roleInferReadout
  refine Finset.sum_congr rfl fun s _ => ?_
  rw [dotProduct_orth_mulVec hRRt]

private lemma recipTraj_succ_local (η lam τ : ℝ) (n : ℕ) (st : ℝ × ℝ) :
    recipTraj η lam τ (n + 1) st = recipStep η lam τ (recipTraj η lam τ n st) := by
  induction n generalizing st with
  | zero => rfl
  | succ m ih => exact ih (recipStep η lam τ st)

private lemma aligned_tenth_bounds (n : ℕ) :
    (1 / 10 : ℝ) ≤ clrBondTraj (1 / 2) (10 : ℝ)⁻¹ 0 n (1 / 10) ∧
    clrBondTraj (1 / 2) (10 : ℝ)⁻¹ 0 n (1 / 10) ≤ 5 ∧
    (1 ≤ n → (1 / 10 : ℝ) < clrBondTraj (1 / 2) (10 : ℝ)⁻¹ 0 n (1 / 10)) := by
  have hr0_low : ∀ {k : ℝ}, 0 < k → k ≤ 1 / 5 → (2 / 5 : ℝ) * k < r0Profile.R k := fun hk0 hk1 =>
    r0_ge_two_fifths_on_quarter hk0 (le_trans hk1 (by norm_num))
  induction n with
  | zero =>
      simp only [clrBondTraj]
      exact ⟨le_rfl, by norm_num, fun h => by omega⟩
  | succ m ih =>
      obtain ⟨hlo, hhi, _⟩ := ih
      rw [clrBondTraj_succ_local]
      have hb := profile_tenth_step_bounds r0Profile hr0_low (by norm_num) le_rfl le_rfl
        (by linarith [Real.pi_pos]) (by norm_num) le_rfl hlo hhi
      exact ⟨hb.1.le, hb.2, fun _ => hb.1⟩

private lemma cluster22_decoupled_eq (ωA ωB θA₀ θB₀ : ℝ)
    (hA0 : 0 < θA₀) (hA1 : θA₀ ≤ Real.pi / 3)
    (hB0 : 0 < θB₀) (hB1 : θB₀ ≤ Real.pi / 3) :
    let φ₀ : Fin (2 + 2) → ℝ := ![θA₀, 0, θB₀, 0]
    let K₀ : Fin (2 + 2) → Fin (2 + 2) → ℝ :=
      fun i j => if i ≠ j ∧ sameCluster 2 2 i j then 1 / 10 else 0
    let traj := fun n => clusterTraj 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB n (φ₀, K₀)
    let rA := fun n => recipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) n (θA₀, 1 / 10)
    let rB := fun n => recipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) n (θB₀, 1 / 10)
    ∀ n : ℕ,
      (traj n).1 0 - (traj n).1 1 = (rA n).1 ∧
      (traj n).1 2 - (traj n).1 3 = (rB n).1 ∧
      (traj n).2 0 1 = (rA n).2 ∧ (traj n).2 1 0 = (rA n).2 ∧
      (traj n).2 2 3 = (rB n).2 ∧ (traj n).2 3 2 = (rB n).2 ∧
      (∀ i j : Fin (2 + 2), ¬ sameCluster 2 2 i j → (traj n).2 i j = 0) := by
  dsimp only
  set φ₀ : Fin (2 + 2) → ℝ := ![θA₀, 0, θB₀, 0]
  set K₀ : Fin (2 + 2) → Fin (2 + 2) → ℝ :=
    fun i j => if i ≠ j ∧ sameCluster 2 2 i j then 1 / 10 else 0
  have hrecA := discrete_reciprocal_phase_bond_lock_and_two_way_separation
    (1 / 2) (1 / 12) θA₀ (1 / 10) (by norm_num) le_rfl (by norm_num) le_rfl
    hA0 hA1 (by norm_num) le_rfl
  have hrecB := discrete_reciprocal_phase_bond_lock_and_two_way_separation
    (1 / 2) (1 / 12) θB₀ (1 / 10) (by norm_num) le_rfl (by norm_num) le_rfl
    hB0 hB1 (by norm_num) le_rfl
  intro n
  induction n with
  | zero =>
      refine ⟨by simp [clusterTraj, recipTraj, φ₀], by simp [clusterTraj, recipTraj, φ₀],
        by simp [clusterTraj, recipTraj, K₀, sameCluster],
        by simp [clusterTraj, recipTraj, K₀, sameCluster],
        by simp [clusterTraj, recipTraj, K₀, sameCluster],
        by simp [clusterTraj, recipTraj, K₀, sameCluster], ?_⟩
      intro i j hns
      simp [clusterTraj, K₀, hns]
  | succ m ih =>
      obtain ⟨hgA, hgB, hk01, hk10, hk23, hk32, hcross⟩ := ih
      set stm := clusterTraj 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m (φ₀, K₀)
      set rAm := recipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) m (θA₀, 1 / 10)
      set rBm := recipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) m (θB₀, 1 / 10)
      have hkA_nn : 0 ≤ rAm.2 := le_trans (by norm_num) (hrecA.2.1.2.1 m).2.2.1
      have hkB_nn : 0 ≤ rBm.2 := le_trans (by norm_num) (hrecB.2.1.2.1 m).2.2.1
      have h02 : stm.2 0 2 = 0 := hcross 0 2 (by decide)
      have h03 : stm.2 0 3 = 0 := hcross 0 3 (by decide)
      have h12 : stm.2 1 2 = 0 := hcross 1 2 (by decide)
      have h13 : stm.2 1 3 = 0 := hcross 1 3 (by decide)
      have h20 : stm.2 2 0 = 0 := hcross 2 0 (by decide)
      have h21 : stm.2 2 1 = 0 := hcross 2 1 (by decide)
      have h30 : stm.2 3 0 = 0 := hcross 3 0 (by decide)
      have h31 : stm.2 3 1 = 0 := hcross 3 1 (by decide)
      have hgapA_eq : twoOscPhaseGapDrift rAm.2 rAm.1 = -2 * rAm.2 * Real.sin rAm.1 :=
        hrecA.1 rAm.2 rAm.1 hkA_nn
      have hgapB_eq : twoOscPhaseGapDrift rBm.2 rBm.1 = -2 * rBm.2 * Real.sin rBm.1 :=
        hrecB.1 rBm.2 rBm.1 hkB_nn
      have hsinA : Real.sin (stm.1 1 - stm.1 0) = -Real.sin rAm.1 := by
        rw [show stm.1 1 - stm.1 0 = -(stm.1 0 - stm.1 1) by ring, Real.sin_neg, hgA]
      have hsinB : Real.sin (stm.1 3 - stm.1 2) = -Real.sin rBm.1 := by
        rw [show stm.1 3 - stm.1 2 = -(stm.1 2 - stm.1 3) by ring, Real.sin_neg, hgB]
      have hcosA : Real.cos (stm.1 1 - stm.1 0) = Real.cos rAm.1 := by
        rw [show stm.1 1 - stm.1 0 = -(stm.1 0 - stm.1 1) by ring, Real.cos_neg, hgA]
      have hcosB : Real.cos (stm.1 3 - stm.1 2) = Real.cos rBm.1 := by
        rw [show stm.1 3 - stm.1 2 = -(stm.1 2 - stm.1 3) by ring, Real.cos_neg, hgB]
      have hsum4 : ∀ f : Fin (2 + 2) → ℝ, ∑ x : Fin (2 + 2), f x = f 0 + f 1 + f 2 + f 3 :=
        fun f => Fin.sum_univ_four f
      have hstep_gA : (clusterStep 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB stm).1 0 -
          (clusterStep 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB stm).1 1 =
          (recipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) rAm).1 := by
        unfold clusterStep recipStep Spine.canonPhaseFlow Spine.unitState twoClusterFreq Spine.Kr
        simp only [hsum4, Fin.isValue, NNReal.coe_one, mul_one, Pi.zero_apply, add_zero,
          ← Real.Angle.coe_sub, Real.Angle.sin_coe, hgapA_eq,
          show (0 : Fin (2 + 2)).1 < 2 by decide, show (1 : Fin (2 + 2)).1 < 2 by decide,
          ne_eq, not_true_eq_false, not_false_eq_true, show ((0 : Fin (2 + 2)) ≠ 1) by decide,
          show ((1 : Fin (2 + 2)) ≠ 0) by decide,
          hk01, hk10, h02, h03, h12, h13, Real.toNNReal_zero, ite_self, ↓reduceIte,
          NNReal.coe_zero, zero_mul, Real.coe_toNNReal rAm.2 hkA_nn, hsinA, hgA]
        linarith
      have hstep_gB : (clusterStep 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB stm).1 2 -
          (clusterStep 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB stm).1 3 =
          (recipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) rBm).1 := by
        unfold clusterStep recipStep Spine.canonPhaseFlow Spine.unitState twoClusterFreq Spine.Kr
        simp only [hsum4, Fin.isValue, NNReal.coe_one, mul_one, Pi.zero_apply, add_zero,
          ← Real.Angle.coe_sub, Real.Angle.sin_coe, hgapB_eq,
          show ¬ (2 : Fin (2 + 2)).1 < 2 by decide, show ¬ (3 : Fin (2 + 2)).1 < 2 by decide,
          ne_eq, not_true_eq_false, not_false_eq_true, show ((2 : Fin (2 + 2)) ≠ 3) by decide,
          show ((3 : Fin (2 + 2)) ≠ 2) by decide,
          hk23, hk32, h20, h21, h30, h31, Real.toNNReal_zero, ite_self, ↓reduceIte,
          NNReal.coe_zero, zero_mul, Real.coe_toNNReal rBm.2 hkB_nn, hsinB, hgB]
        linarith
      rw [recipTraj_succ_local, recipTraj_succ_local]
      refine ⟨hstep_gA, hstep_gB, ?_, ?_, ?_, ?_, ?_⟩
      · change (clusterStep 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB stm).2 0 1 =
          (recipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) rAm).2
        unfold clusterStep recipStep Spine.clr
        simp only [Fin.isValue, show (0 : Fin (2 + 2)) ≠ 1 by decide, ↓reduceIte, hk01, hcosA]
      · change (clusterStep 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB stm).2 1 0 =
          (recipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) rAm).2
        unfold clusterStep recipStep Spine.clr
        simp only [Fin.isValue, show (1 : Fin (2 + 2)) ≠ 0 by decide, ↓reduceIte, hk10, hgA]
      · change (clusterStep 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB stm).2 2 3 =
          (recipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) rBm).2
        unfold clusterStep recipStep Spine.clr
        simp only [Fin.isValue, show (2 : Fin (2 + 2)) ≠ 3 by decide, ↓reduceIte, hk23, hcosB]
      · change (clusterStep 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB stm).2 3 2 =
          (recipStep (1 / 2) (10 : ℝ)⁻¹ (1 / 12) rBm).2
        unfold clusterStep recipStep Spine.clr
        simp only [Fin.isValue, show (3 : Fin (2 + 2)) ≠ 2 by decide, ↓reduceIte, hk32, hgB]
      · intro i j hns
        have hne : i ≠ j := fun h => hns (by subst h; exact Iff.rfl)
        change (clusterStep 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB stm).2 i j = 0
        unfold clusterStep Spine.clr
        simp only [hne, ↓reduceIte, hcross i j hns, Foundation.Rung0.R0_zero, zero_mul, mul_zero,
          sub_self, add_zero]

end PrivateHelpers

/-! ## Section 2 — Family 1: Selective Multi-Stage Resonant Query Routing vs. Flat Topic Pooling -/

section Family1

/-- **Theorem 1 (`flat_pooling_role_swap_obstruction_and_phase_routed_separation`,
`root := .mathematics`):**
Establishes the flat-pooling role-swap confusion obstruction vs. phase-indexed rotary separation:
1. **Universal Permutation Invariance of Flat Document Density:** For every sequence length `n`,
   dimension `D`, history `h : Fin n → Fin D → ℝ`, and permutation `σ : Equiv.Perm (Fin n)`,
   `flatDocDensity (h ∘ σ) = flatDocDensity h`; hence EVERY readout `F (flatDocDensity h)` —
   including every Born quadratic form `dotProduct q (flatDocDensity h *ᵥ q)` — assigns identical
   scores to `h` and `h ∘ σ`.
2. **Concrete Multi-Entity Role-Swap Witness vs. Phase-Indexed Rotary Separation:** On `D = 2`
   with orthonormal entities `e₀ = ![1, 0]`, `e₁ = ![0, 1]` and swapped length-2 histories
   `h₁ = ![e₀, e₁]` vs. `h₂ = ![e₁, e₀]` (`h₂ = h₁ ∘ Equiv.swap 0 1`):
   - `flatDocDensity h₁ = flatDocDensity h₂ = 1`, so every flat-density functional ties (`=`),
     and Born readout scores `e₀` and `e₁` identically (`1 = 1`) on both histories;
   - querying slot `0` (`phaseKey (π/2) 0 = ![1, 0]`) on `phaseRoutedState (π/2)` recovers `e₀`
     on `h₁` (score `1` on `e₀`, `0` on `e₁`, margin `+1`) and `e₁` on `h₂` (score `0` on `e₀`,
     `1` on `e₁`, margin `-1`), separating the swapped histories by exact margin gap `2`. -/
theorem flat_pooling_role_swap_obstruction_and_phase_routed_separation :
    (∀ {n D : ℕ} (h : Fin n → Fin D → ℝ) (σ : Equiv.Perm (Fin n)),
      flatDocDensity (h ∘ σ) = flatDocDensity h ∧
      (∀ {α : Type} (F : Matrix (Fin D) (Fin D) ℝ → α),
        F (flatDocDensity (h ∘ σ)) = F (flatDocDensity h)) ∧
      (∀ q : Fin D → ℝ,
        dotProduct q (flatDocDensity (h ∘ σ) *ᵥ q) = dotProduct q (flatDocDensity h *ᵥ q))) ∧
    (let e₀ : Fin 2 → ℝ := ![1, 0]
     let e₁ : Fin 2 → ℝ := ![0, 1]
     let h₁ : Fin 2 → Fin 2 → ℝ := ![e₀, e₁]
     let h₂ : Fin 2 → Fin 2 → ℝ := ![e₁, e₀]
     let k₀ : Fin 2 → ℝ := phaseKey (Real.pi / 2) 0
     h₂ = h₁ ∘ Equiv.swap 0 1 ∧
     flatDocDensity h₁ = 1 ∧
     flatDocDensity h₂ = 1 ∧
     dotProduct e₀ (flatDocDensity h₁ *ᵥ e₀) = dotProduct e₁ (flatDocDensity h₁ *ᵥ e₁) ∧
     dotProduct e₀ (flatDocDensity h₂ *ᵥ e₀) = dotProduct e₁ (flatDocDensity h₂ *ᵥ e₁) ∧
     (phaseRoutedState (Real.pi / 2) h₁) *ᵥ k₀ = e₀ ∧
     (phaseRoutedState (Real.pi / 2) h₂) *ᵥ k₀ = e₁ ∧
     dotProduct e₀ ((phaseRoutedState (Real.pi / 2) h₁) *ᵥ k₀) -
       dotProduct e₁ ((phaseRoutedState (Real.pi / 2) h₁) *ᵥ k₀) = 1 ∧
     dotProduct e₀ ((phaseRoutedState (Real.pi / 2) h₂) *ᵥ k₀) -
       dotProduct e₁ ((phaseRoutedState (Real.pi / 2) h₂) *ᵥ k₀) = -1) := by
  refine ⟨?_, ?_⟩
  · intro n D h σ
    have hEq : flatDocDensity (h ∘ σ) = flatDocDensity h := by
      unfold flatDocDensity
      exact Equiv.sum_comp σ (fun t => Matrix.vecMulVec (h t) (h t))
    refine ⟨hEq, fun F => congrArg F hEq, fun q => by rw [hEq]⟩
  · dsimp only
    have hswap : (![![(1 : ℝ), 0], ![0, 1]] : Fin 2 → Fin 2 → ℝ) ∘ Equiv.swap 0 1 =
        ![![(0 : ℝ), 1], ![1, 0]] := by
      funext i; fin_cases i <;> rfl
    have hflat1 : flatDocDensity (![![(1 : ℝ), 0], ![0, 1]] : Fin 2 → Fin 2 → ℝ) = 1 := by
      ext i j
      fin_cases i <;> fin_cases j <;>
        simp [flatDocDensity, Fin.sum_univ_two]
    have hflat2 : flatDocDensity (![![(0 : ℝ), 1], ![1, 0]] : Fin 2 → Fin 2 → ℝ) = 1 := by
      rw [← hswap]
      have hperm : flatDocDensity ((![![(1 : ℝ), 0], ![0, 1]] : Fin 2 → Fin 2 → ℝ) ∘ Equiv.swap (0 : Fin 2) 1) =
          flatDocDensity (![![(1 : ℝ), 0], ![0, 1]] : Fin 2 → Fin 2 → ℝ) := by
        unfold flatDocDensity
        exact Equiv.sum_comp (Equiv.swap (0 : Fin 2) 1)
          (fun t : Fin 2 =>
            Matrix.vecMulVec ((![![(1 : ℝ), 0], ![0, 1]] : Fin 2 → Fin 2 → ℝ) t)
              ((![![(1 : ℝ), 0], ![0, 1]] : Fin 2 → Fin 2 → ℝ) t))
      rw [hperm, hflat1]
    have hrot1 :
        (phaseRoutedState (Real.pi / 2) (![![(1 : ℝ), 0], ![0, 1]] : Fin 2 → Fin 2 → ℝ)) *ᵥ
          phaseKey (Real.pi / 2) 0 = ![(1 : ℝ), 0] := by
      ext i
      fin_cases i <;>
        simp [phaseRoutedState, phaseKey, Matrix.mulVec, dotProduct, Fin.sum_univ_two,
          Real.cos_pi_div_two, Real.sin_pi_div_two]
    have hrot2 :
        (phaseRoutedState (Real.pi / 2) (![![(0 : ℝ), 1], ![1, 0]] : Fin 2 → Fin 2 → ℝ)) *ᵥ
          phaseKey (Real.pi / 2) 0 = ![(0 : ℝ), 1] := by
      ext i
      fin_cases i <;>
        simp [phaseRoutedState, phaseKey, Matrix.mulVec, dotProduct, Fin.sum_univ_two,
          Real.cos_pi_div_two, Real.sin_pi_div_two]
    refine ⟨hswap.symm, hflat1, hflat2, ?_, ?_, hrot1, hrot2, ?_, ?_⟩
    · rw [hflat1]; simp [dotProduct, Fin.sum_univ_two]
    · rw [hflat2]; simp [dotProduct, Fin.sum_univ_two]
    · rw [hrot1]; simp [dotProduct, Fin.sum_univ_two]
    · rw [hrot2]; simp [dotProduct, Fin.sum_univ_two]

/-- **Theorem 2 (`two_stage_resonant_query_key_retrieval_and_desync_bound`,
`root := .mathematics`):**
Establishes phase-locked multi-stage query–key resonant retrieval across `L` intervening distractors
(`L = 0` is trivial; concrete two-stage witness has `L = 1`) and the exact rotary
phase-desynchronization failure law (formalizing the `Fold-KV` audit finding):
1. **Single-Stage Rotary Retrieval (`resonantRelay`):** exact phase cancellation, zero-error
   retrieval under orthogonal distractors, and `ℓ₂ ≤ L · ε · M` bounded-crosstalk error.
2. **Genuine Composed Two-Stage Induction Relay (`twoStageInductionRelay`, NO `t*` or `qNext`
   supplied to Stage 2):** Stage 1 outputs `p₁ = stage1SuccessorPointer α q₁ K₁ u` directly into
   Stage 2; proves exact successor recovery `V (t* + 1)` under zero crosstalk, bounded two-stage
   composition error `≤ (L · ε₂ + (L + 1) · L · ε₁ · B) · M` under bounded Stage-1/Stage-2
   crosstalk, and a concrete non-vacuous `L = 1` constant-key witness at `α = π/2`.
3. **Rotary Phase-Desynchronization Failure Bound (`Fold-KV`):** exact `1 - cos((β - α) t) =
   2 sin²(((β - α) t)/2)` loss identity, sharp quadratic lower bound `(2 / π²) · ((β - α) t)²` on
   `|(β - α) t| ≤ π`, and `-1` sign-inversion witness at `(β - α) t = π`. -/
theorem two_stage_resonant_query_key_retrieval_and_desync_bound :
    (∀ {L m D : ℕ} (α : ℝ) (tStar : Fin (L + 1))
      (q : Fin m → Fin 2 → ℝ) (K : Fin (L + 1) → Fin m → Fin 2 → ℝ) (V : Fin (L + 1) → Fin D → ℝ),
      rotInner 0 0 (K tStar) q = 1 →
      (resonantRelay α α tStar q K V - V tStar =
        ∑ t ∈ Finset.univ.erase tStar,
          (rotInner (α * (t.1 : ℝ)) (α * (tStar.1 : ℝ)) (K t) q) • V t) ∧
      ((∀ t : Fin (L + 1), t ≠ tStar → rotInner (α * (t.1 : ℝ)) (α * (tStar.1 : ℝ)) (K t) q = 0) →
        resonantRelay α α tStar q K V = V tStar) ∧
      (∀ (ε M : ℝ), 0 ≤ ε → 0 ≤ M →
        (∀ t : Fin (L + 1), t ≠ tStar →
          |rotInner (α * (t.1 : ℝ)) (α * (tStar.1 : ℝ)) (K t) q| ≤ ε) →
        (∀ t : Fin (L + 1), Real.sqrt (vecNormSq (V t)) ≤ M) →
        Real.sqrt (vecNormSq (resonantRelay α α tStar q K V - V tStar)) ≤ (L : ℝ) * ε * M)) ∧
    ((∀ {L m₁ m₂ D : ℕ} (α : ℝ) (tStar : Fin (L + 1)) (hnext : tStar.1 + 1 < L + 1)
        (q₁ : Fin m₁ → Fin 2 → ℝ) (K₁ : Fin (L + 1) → Fin m₁ → Fin 2 → ℝ)
        (K₂ : Fin (L + 1) → Fin m₂ → Fin 2 → ℝ) (u : Fin m₂ → Fin 2 → ℝ)
        (V : Fin (L + 1) → Fin D → ℝ),
        let tNext : Fin (L + 1) := ⟨tStar.1 + 1, hnext⟩
        rotInner 0 0 (K₁ tStar) q₁ = 1 →
        rotInner 0 0 (K₂ tNext) u = 1 →
        ((∀ s : Fin (L + 1), s ≠ tStar → rotInner 0 0 (K₁ s) q₁ = 0) →
          (∀ t : Fin (L + 1), t ≠ tNext →
            rotInner (α * (t.1 : ℝ)) (α * (tNext.1 : ℝ)) (K₂ t) u = 0) →
          twoStageInductionRelay α q₁ K₁ K₂ u V = V tNext) ∧
        (∀ (ε₁ ε₂ B M : ℝ), 0 ≤ ε₁ → 0 ≤ ε₂ → 0 ≤ B → 0 ≤ M →
          (∀ s : Fin (L + 1), s ≠ tStar → |rotInner 0 0 (K₁ s) q₁| ≤ ε₁) →
          (∀ t : Fin (L + 1), t ≠ tNext →
            |rotInner (α * (t.1 : ℝ)) (α * (tNext.1 : ℝ)) (K₂ t) u| ≤ ε₂) →
          (∀ t s : Fin (L + 1), s ≠ tStar →
            |rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u| ≤ B) →
          (∀ t : Fin (L + 1), Real.sqrt (vecNormSq (V t)) ≤ M) →
          Real.sqrt (vecNormSq (twoStageInductionRelay α q₁ K₁ K₂ u V - V tNext)) ≤
            ((L : ℝ) * ε₂ + ((L : ℝ) + 1) * (L : ℝ) * ε₁ * B) * M)) ∧
      (∀ {D : ℕ} (v₀ v₁ : Fin D → ℝ),
        let q₁ : Fin 1 → Fin 2 → ℝ := fun _ => ![(1 : ℝ), 0]
        let K₁ : Fin 2 → Fin 1 → Fin 2 → ℝ := ![fun _ => ![1, 0], fun _ => ![0, 1]]
        let K₂ : Fin 2 → Fin 1 → Fin 2 → ℝ := fun _ _ => ![(1 : ℝ), 0]
        let u : Fin 1 → Fin 2 → ℝ := fun _ => ![(1 : ℝ), 0]
        twoStageInductionRelay (Real.pi / 2) q₁ K₁ K₂ u ![v₀, v₁] = v₁)) ∧
    (∀ (α β t : ℝ) (u : Fin 2 → ℝ), dotProduct u u = 1 →
      dotProduct (rot2 (α * t) *ᵥ u) (rot2 (β * t) *ᵥ u) = Real.cos ((β - α) * t) ∧
      1 - dotProduct (rot2 (α * t) *ᵥ u) (rot2 (β * t) *ᵥ u) =
        2 * Real.sin (((β - α) * t) / 2) ^ 2 ∧
      (|(β - α) * t| ≤ Real.pi →
        (2 / Real.pi ^ 2) * ((β - α) * t) ^ 2 ≤
          1 - dotProduct (rot2 (α * t) *ᵥ u) (rot2 (β * t) *ᵥ u)) ∧
      ((β - α) * t = Real.pi →
        dotProduct (rot2 (α * t) *ᵥ u) (rot2 (β * t) *ᵥ u) = -1 ∧
        dotProduct (rot2 (α * t) *ᵥ u) (rot2 (α * t) *ᵥ u) = 1)) := by
  have hres :
      ∀ {L m D : ℕ} (α : ℝ) (tStar : Fin (L + 1))
        (q : Fin m → Fin 2 → ℝ) (K : Fin (L + 1) → Fin m → Fin 2 → ℝ)
        (V : Fin (L + 1) → Fin D → ℝ),
        rotInner 0 0 (K tStar) q = 1 →
        resonantRelay α α tStar q K V - V tStar =
          ∑ t ∈ Finset.univ.erase tStar,
            (rotInner (α * (t.1 : ℝ)) (α * (tStar.1 : ℝ)) (K t) q) • V t := by
    intro L m D α tStar q K V hmatch
    unfold resonantRelay
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ tStar)]
    rw [rotInner_same_angle, hmatch, one_smul]
    abel
  refine ⟨?_, ?_, ?_⟩
  · intro L m D α tStar q K V hmatch
    have hdiff := hres α tStar q K V hmatch
    refine ⟨hdiff, ?_, ?_⟩
    · intro horth
      have hzero :
          ∑ t ∈ Finset.univ.erase tStar,
            (rotInner (α * (t.1 : ℝ)) (α * (tStar.1 : ℝ)) (K t) q) • V t = 0 := by
        refine Finset.sum_eq_zero fun t ht => ?_
        rw [horth t (Finset.ne_of_mem_erase ht), zero_smul]
      rw [hzero] at hdiff
      exact sub_eq_zero.mp hdiff
    · intro ε M hε hM hcross hV
      rw [hdiff]
      have htri := sqrt_vecNormSq_sum_le (Finset.univ.erase tStar)
        (fun t => (rotInner (α * (t.1 : ℝ)) (α * (tStar.1 : ℝ)) (K t) q) • V t)
      have hterm : ∀ t ∈ Finset.univ.erase tStar,
          Real.sqrt (vecNormSq ((rotInner (α * (t.1 : ℝ)) (α * (tStar.1 : ℝ)) (K t) q) • V t)) ≤
            ε * M := by
        intro t ht
        rw [vecNormSq_smul, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq_eq_abs]
        exact mul_le_mul (hcross t (Finset.ne_of_mem_erase ht)) (hV t) (Real.sqrt_nonneg _) hε
      have hsum_le :
          ∑ t ∈ Finset.univ.erase tStar,
            Real.sqrt (vecNormSq ((rotInner (α * (t.1 : ℝ)) (α * (tStar.1 : ℝ)) (K t) q) • V t)) ≤
          ∑ _t ∈ Finset.univ.erase tStar, (ε * M) :=
        Finset.sum_le_sum hterm
      have hcard : ((Finset.univ : Finset (Fin (L + 1))).erase tStar).card = L := by
        rw [Finset.card_erase_of_mem (Finset.mem_univ tStar), Finset.card_fin]
        omega
      rw [Finset.sum_const, hcard, nsmul_eq_mul] at hsum_le
      linarith
  · refine ⟨?_, ?_⟩
    · intro L m₁ m₂ D α tStar hnext q₁ K₁ K₂ u V tNext hm1 hm2
      have hdecomp :
          twoStageInductionRelay α q₁ K₁ K₂ u V - V tNext =
            (∑ t ∈ Finset.univ.erase tNext,
              (rotInner (α * (t.1 : ℝ)) (α * (tNext.1 : ℝ)) (K₂ t) u) • V t) +
            (∑ t : Fin (L + 1),
              (∑ s ∈ Finset.univ.erase tStar,
                rotInner 0 0 (K₁ s) q₁ *
                  rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u) • V t) := by
        unfold twoStageInductionRelay
        dsimp only
        have hrew : ∀ t : Fin (L + 1),
            (∑ p : Fin m₂, dotProduct (rot2 (α * (t.1 : ℝ)) *ᵥ K₂ t p)
              (stage1SuccessorPointer α q₁ K₁ u p)) • V t =
            (rotInner (α * (t.1 : ℝ)) (α * (tNext.1 : ℝ)) (K₂ t) u) • V t +
            (∑ s ∈ Finset.univ.erase tStar,
              rotInner 0 0 (K₁ s) q₁ *
                rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u) • V t := by
          intro t
          rw [stage2_score_eq, ← Finset.add_sum_erase _ _ (Finset.mem_univ tStar), hm1, one_mul]
          rw [show ((tStar.1 + 1 : ℕ) : ℝ) = (tNext.1 : ℝ) from rfl, add_smul]
        simp_rw [hrew, Finset.sum_add_distrib]
        rw [← Finset.add_sum_erase _ _ (Finset.mem_univ tNext), rotInner_same_angle, hm2, one_smul]
        abel
      refine ⟨?_, ?_⟩
      · intro horth1 horth2
        have hz1 :
            ∑ t ∈ Finset.univ.erase tNext,
              (rotInner (α * (t.1 : ℝ)) (α * (tNext.1 : ℝ)) (K₂ t) u) • V t = 0 := by
          refine Finset.sum_eq_zero fun t ht => ?_
          rw [horth2 t (Finset.ne_of_mem_erase ht), zero_smul]
        have hz2 :
            ∑ t : Fin (L + 1),
              (∑ s ∈ Finset.univ.erase tStar,
                rotInner 0 0 (K₁ s) q₁ *
                  rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u) • V t = 0 := by
          refine Finset.sum_eq_zero fun t _ => ?_
          have hinner : ∑ s ∈ Finset.univ.erase tStar,
              rotInner 0 0 (K₁ s) q₁ *
                rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u = 0 := by
            refine Finset.sum_eq_zero fun s hs => ?_
            rw [horth1 s (Finset.ne_of_mem_erase hs), zero_mul]
          rw [hinner, zero_smul]
        rw [hz1, hz2, add_zero] at hdecomp
        exact sub_eq_zero.mp hdecomp
      · intro ε₁ ε₂ B M hε1 hε2 hB hM hc1 hc2 hK2 hV
        rw [hdecomp]
        have htri := sqrt_vecNormSq_add_le
          (∑ t ∈ Finset.univ.erase tNext,
            (rotInner (α * (t.1 : ℝ)) (α * (tNext.1 : ℝ)) (K₂ t) u) • V t)
          (∑ t : Fin (L + 1),
            (∑ s ∈ Finset.univ.erase tStar,
              rotInner 0 0 (K₁ s) q₁ *
                rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u) • V t)
        have hcard_next : ((Finset.univ : Finset (Fin (L + 1))).erase tNext).card = L := by
          rw [Finset.card_erase_of_mem (Finset.mem_univ tNext), Finset.card_fin]; omega
        have hcard_star : ((Finset.univ : Finset (Fin (L + 1))).erase tStar).card = L := by
          rw [Finset.card_erase_of_mem (Finset.mem_univ tStar), Finset.card_fin]; omega
        have hpart1 :
            Real.sqrt (vecNormSq (∑ t ∈ Finset.univ.erase tNext,
              (rotInner (α * (t.1 : ℝ)) (α * (tNext.1 : ℝ)) (K₂ t) u) • V t)) ≤
              (L : ℝ) * ε₂ * M := by
          have ht := sqrt_vecNormSq_sum_le (Finset.univ.erase tNext)
            (fun t => (rotInner (α * (t.1 : ℝ)) (α * (tNext.1 : ℝ)) (K₂ t) u) • V t)
          have hsum :
              ∑ t ∈ Finset.univ.erase tNext,
                Real.sqrt (vecNormSq ((rotInner (α * (t.1 : ℝ)) (α * (tNext.1 : ℝ)) (K₂ t) u) • V t)) ≤
              ∑ _t ∈ Finset.univ.erase tNext, (ε₂ * M) := by
            refine Finset.sum_le_sum fun t ht => ?_
            rw [vecNormSq_smul, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq_eq_abs]
            exact mul_le_mul (hc2 t (Finset.ne_of_mem_erase ht)) (hV t) (Real.sqrt_nonneg _) hε2
          rw [Finset.sum_const, hcard_next, nsmul_eq_mul] at hsum
          linarith
        have hpart2 :
            Real.sqrt (vecNormSq (∑ t : Fin (L + 1),
              (∑ s ∈ Finset.univ.erase tStar,
                rotInner 0 0 (K₁ s) q₁ *
                  rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u) • V t)) ≤
              ((L : ℝ) + 1) * (L : ℝ) * ε₁ * B * M := by
          have ht := sqrt_vecNormSq_sum_le (Finset.univ : Finset (Fin (L + 1)))
            (fun t => (∑ s ∈ Finset.univ.erase tStar,
              rotInner 0 0 (K₁ s) q₁ *
                rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u) • V t)
          have hsum :
              ∑ t : Fin (L + 1),
                Real.sqrt (vecNormSq ((∑ s ∈ Finset.univ.erase tStar,
                  rotInner 0 0 (K₁ s) q₁ *
                    rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u) • V t)) ≤
              ∑ _t : Fin (L + 1), ((L : ℝ) * (ε₁ * B) * M) := by
            refine Finset.sum_le_sum fun t _ => ?_
            rw [vecNormSq_smul, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq_eq_abs]
            have habs :
                |∑ s ∈ Finset.univ.erase tStar,
                  rotInner 0 0 (K₁ s) q₁ *
                    rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u| ≤
                (L : ℝ) * (ε₁ * B) := by
              calc
                |∑ s ∈ Finset.univ.erase tStar,
                    rotInner 0 0 (K₁ s) q₁ *
                      rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u|
                    ≤ ∑ s ∈ Finset.univ.erase tStar,
                        |rotInner 0 0 (K₁ s) q₁ *
                          rotInner (α * (t.1 : ℝ)) (α * ((s.1 + 1 : ℕ) : ℝ)) (K₂ t) u| :=
                      Finset.abs_sum_le_sum_abs _ _
                _ ≤ ∑ _s ∈ Finset.univ.erase tStar, (ε₁ * B) := by
                      refine Finset.sum_le_sum fun s hs => ?_
                      rw [abs_mul]
                      exact mul_le_mul (hc1 s (Finset.ne_of_mem_erase hs))
                        (hK2 t s (Finset.ne_of_mem_erase hs)) (abs_nonneg _) hε1
                _ = (L : ℝ) * (ε₁ * B) := by rw [Finset.sum_const, hcard_star, nsmul_eq_mul]
            exact mul_le_mul habs (hV t) (Real.sqrt_nonneg _) (by positivity)
          rw [Finset.sum_const, Finset.card_fin, nsmul_eq_mul] at hsum
          have hcast : ((L + 1 : ℕ) : ℝ) * ((L : ℝ) * (ε₁ * B) * M) =
              ((L : ℝ) + 1) * (L : ℝ) * ε₁ * B * M := by push_cast; ring
          linarith
        linarith
    · intro D v₀ v₁
      dsimp only
      have hstep : twoStageInductionRelay (Real.pi / 2)
          (fun _ : Fin 1 => ![(1 : ℝ), 0])
          (![fun _ : Fin 1 => ![(1 : ℝ), 0], fun _ : Fin 1 => ![(0 : ℝ), 1]])
          (fun _ : Fin 2 => fun _ : Fin 1 => ![(1 : ℝ), 0])
          (fun _ : Fin 1 => ![(1 : ℝ), 0]) ![v₀, v₁] =
          (0 : ℝ) • v₀ + (1 : ℝ) • v₁ := by
        unfold twoStageInductionRelay
        dsimp only
        rw [Fin.sum_univ_two]
        congr 1
        · congr 1
          simp [stage1SuccessorPointer, rotInner, rot2, dotProduct, Matrix.mulVec, Fin.sum_univ_two,
            Real.cos_pi_div_two, Real.sin_pi_div_two]
        · congr 1
          simp [stage1SuccessorPointer, rotInner, rot2, dotProduct, Matrix.mulVec, Fin.sum_univ_two,
            Real.cos_pi_div_two, Real.sin_pi_div_two]
      rw [hstep, zero_smul, one_smul, zero_add]
  · intro α β t u hu
    have hdot : dotProduct (rot2 (α * t) *ᵥ u) (rot2 (β * t) *ᵥ u) = Real.cos ((β - α) * t) := by
      rw [dotProduct_rot2, dotProduct_rot2_self, hu, mul_one, show β * t - α * t = (β - α) * t by ring]
    refine ⟨hdot, ?_, ?_, ?_⟩
    · rw [hdot]; exact one_sub_cos_eq_two_sin_sq _
    · intro hle; rw [hdot]; exact one_sub_cos_ge_quad hle
    · intro hpi
      refine ⟨?_, ?_⟩
      · rw [hdot, hpi, Real.cos_pi]
      · rw [dotProduct_rot2, sub_self, rot2_zero, Matrix.one_mulVec, hu]

end Family1

/-! ## Section 3 — Family 2: Compositional Role & Variable Binding via Non-Commutative Polar Operators -/

section Family2

/-- **Theorem 3 (`noncomm_polar_role_filler_binding_and_subspace_recovery`,
`root := .mathematics`):**
Establishes compositional multi-slot role–filler binding and exact unbinding via non-commuting
polar-contractive operators, general quasi-orthogonal cross-talk bounds, and a concrete `D = 4`
non-commuting polar witness (`A_subj4`, `A_obj4`). -/
theorem noncomm_polar_role_filler_binding_and_subspace_recovery :
    (∀ {m D : ℕ} (R : Fin m → Matrix (Fin D) (Fin D) ℝ) (v : Fin m → Fin D → ℝ) (c : Fin m → ℝ),
      (∀ j k : Fin m, j ≠ k → (R j)ᵀ * R k = 0) →
      (∀ k : Fin m, 0 < c k ∧ (R k)ᵀ *ᵥ (R k *ᵥ v k) = c k • v k) →
      ∀ k : Fin m, polarUnbind (c k) (R k) (compositeState R v) = v k) ∧
    (∀ {m D : ℕ} (R : Fin m → Matrix (Fin D) (Fin D) ℝ) (v : Fin m → Fin D → ℝ)
      (k : Fin m) (ck μ M : ℝ),
      0 < ck → 0 ≤ μ → 0 ≤ M →
      (R k)ᵀ *ᵥ (R k *ᵥ v k) = ck • v k →
      (∀ j : Fin m, j ≠ k → vecNormSq ((R k)ᵀ *ᵥ (R j *ᵥ v j)) ≤ μ ^ 2 * vecNormSq (v j)) →
      (∀ j : Fin m, Real.sqrt (vecNormSq (v j)) ≤ M) →
      Real.sqrt (vecNormSq (polarUnbind ck (R k) (compositeState R v) - v k)) ≤
        (((Finset.univ : Finset (Fin m)).erase k).card : ℝ) * (μ / ck) * M) ∧
    (Q_subj4ᵀ * Q_subj4 = 1 ∧ Q_subj4 * Q_subj4ᵀ = 1 ∧
     Q_obj4ᵀ * Q_obj4 = 1 ∧ Q_obj4 * Q_obj4ᵀ = 1 ∧
     P_slot4.PosSemidef ∧
     A_subj4 * A_obj4 ≠ A_obj4 * A_subj4 ∧
     A_subj4ᵀ * A_obj4 = 0 ∧ A_obj4ᵀ * A_subj4 = 0 ∧
     ∀ x y : Fin 2 → ℝ,
       let R2 : Fin 2 → Matrix (Fin 4) (Fin 4) ℝ := ![A_subj4, A_obj4]
       let sxy := compositeState R2 ![embed2to4 x, embed2to4 y]
       let syx := compositeState R2 ![embed2to4 y, embed2to4 x]
       polarUnbind (1 / 4) A_subj4 sxy = embed2to4 x ∧
       polarUnbind (1 / 4) A_obj4 sxy = embed2to4 y ∧
       (x ≠ y → sxy ≠ syx)) := by
  have hdecomp :
      ∀ {m D : ℕ} (R : Fin m → Matrix (Fin D) (Fin D) ℝ) (v : Fin m → Fin D → ℝ)
        (k : Fin m) (ck : ℝ), 0 < ck → (R k)ᵀ *ᵥ (R k *ᵥ v k) = ck • v k →
        polarUnbind ck (R k) (compositeState R v) - v k =
          ck⁻¹ • ∑ j ∈ Finset.univ.erase k, (R k)ᵀ *ᵥ (R j *ᵥ v j) := by
    intro m D R v k ck hck hon
    unfold polarUnbind compositeState
    rw [Matrix.mulVec_sum, ← Finset.add_sum_erase _ _ (Finset.mem_univ k), hon,
      smul_add, inv_smul_smul₀ hck.ne']
    abel
  refine ⟨?_, ?_, ?_⟩
  · intro m D R v c horth hon k
    have hd := hdecomp R v k (c k) (hon k).1 (hon k).2
    have hzero : ∑ j ∈ Finset.univ.erase k, (R k)ᵀ *ᵥ (R j *ᵥ v j) = 0 := by
      refine Finset.sum_eq_zero fun j hj => ?_
      rw [Matrix.mulVec_mulVec, horth k j (Finset.ne_of_mem_erase hj).symm, Matrix.zero_mulVec]
    rw [hzero, smul_zero] at hd
    exact sub_eq_zero.mp hd
  · intro m D R v k ck μ M hck hμ hM hon hcoh hV
    rw [hdecomp R v k ck hck hon, vecNormSq_smul, Real.sqrt_mul (sq_nonneg _),
      Real.sqrt_sq (inv_nonneg.mpr hck.le)]
    have htri := sqrt_vecNormSq_sum_le (Finset.univ.erase k) (fun j => (R k)ᵀ *ᵥ (R j *ᵥ v j))
    have hterm : ∀ j ∈ Finset.univ.erase k,
        Real.sqrt (vecNormSq ((R k)ᵀ *ᵥ (R j *ᵥ v j))) ≤ μ * M := by
      intro j hj
      have hsq := hcoh j (Finset.ne_of_mem_erase hj)
      have hle : Real.sqrt (vecNormSq ((R k)ᵀ *ᵥ (R j *ᵥ v j))) ≤
          Real.sqrt (μ ^ 2 * vecNormSq (v j)) := Real.sqrt_le_sqrt hsq
      rw [Real.sqrt_mul (sq_nonneg μ), Real.sqrt_sq hμ] at hle
      exact le_trans hle (mul_le_mul_of_nonneg_left (hV j) hμ)
    have hsum : ∑ j ∈ Finset.univ.erase k, Real.sqrt (vecNormSq ((R k)ᵀ *ᵥ (R j *ᵥ v j))) ≤
        (((Finset.univ : Finset (Fin m)).erase k).card : ℝ) * (μ * M) := by
      calc
        ∑ j ∈ Finset.univ.erase k, Real.sqrt (vecNormSq ((R k)ᵀ *ᵥ (R j *ᵥ v j)))
            ≤ ∑ _j ∈ Finset.univ.erase k, (μ * M) := Finset.sum_le_sum hterm
        _ = (((Finset.univ : Finset (Fin m)).erase k).card : ℝ) * (μ * M) := by
            rw [Finset.sum_const, nsmul_eq_mul]
    have h1 := mul_le_mul_of_nonneg_left (le_trans htri hsum) (inv_nonneg.mpr hck.le)
    calc
      ck⁻¹ * Real.sqrt (vecNormSq (∑ j ∈ Finset.univ.erase k, (R k)ᵀ *ᵥ (R j *ᵥ v j)))
          ≤ ck⁻¹ * ((((Finset.univ : Finset (Fin m)).erase k).card : ℝ) * (μ * M)) := h1
      _ = (((Finset.univ : Finset (Fin m)).erase k).card : ℝ) * (μ / ck) * M := by ring
  · have hnc : A_subj4 * A_obj4 ≠ A_obj4 * A_subj4 := by
      intro heq
      have hentry := congrFun (congrFun heq 3) 0
      rw [A_subj4_eq, A_obj4_eq] at hentry
      simp [Matrix.mul_apply, Fin.sum_univ_four] at hentry
    have horth1 : A_subj4ᵀ * A_obj4 = 0 := by
      rw [A_subj4_eq, A_obj4_eq]
      ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_four]
    have horth2 : A_obj4ᵀ * A_subj4 = 0 := by
      rw [A_subj4_eq, A_obj4_eq]
      ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_four]
    have hunbind0 : ∀ x y : Fin 2 → ℝ,
        polarUnbind (1 / 4) A_subj4 (compositeState ![A_subj4, A_obj4] ![embed2to4 x, embed2to4 y]) =
          embed2to4 x := by
      intro x y
      ext i
      fin_cases i <;>
        simp [polarUnbind, compositeState, embed2to4, A_subj4_eq, A_obj4_eq,
          Matrix.mulVec, dotProduct, Fin.sum_univ_two, Fin.sum_univ_four] <;> ring
    have hunbind1 : ∀ x y : Fin 2 → ℝ,
        polarUnbind (1 / 4) A_obj4 (compositeState ![A_subj4, A_obj4] ![embed2to4 x, embed2to4 y]) =
          embed2to4 y := by
      intro x y
      ext i
      fin_cases i <;>
        simp [polarUnbind, compositeState, embed2to4, A_subj4_eq, A_obj4_eq,
          Matrix.mulVec, dotProduct, Fin.sum_univ_two, Fin.sum_univ_four] <;> ring
    refine ⟨Q_subj4_orth.1, Q_subj4_orth.2, Q_obj4_orth.1, Q_obj4_orth.2, P_slot4_psd,
      hnc, horth1, horth2, ?_⟩
    intro x y
    dsimp only
    refine ⟨hunbind0 x y, hunbind1 x y, ?_⟩
    intro hxy hsame
    have hrec : embed2to4 x = embed2to4 y := by
      calc
        embed2to4 x = polarUnbind (1 / 4) A_subj4
            (compositeState ![A_subj4, A_obj4] ![embed2to4 x, embed2to4 y]) := (hunbind0 x y).symm
        _ = polarUnbind (1 / 4) A_subj4
            (compositeState ![A_subj4, A_obj4] ![embed2to4 y, embed2to4 x]) := by rw [hsame]
        _ = embed2to4 y := hunbind0 y x
    apply hxy
    funext i
    fin_cases i
    · simpa [embed2to4] using congrFun hrec 0
    · simpa [embed2to4] using congrFun hrec 1

/-- Supporting `O(6)` block-swap characterization: `R_swap6` is orthogonal and sends the training
entity subspace `{e₀, e₁, e₂}` to the strictly orthogonal unseen subspace `{e₃, e₄, e₅}`. -/
lemma R_swap6_is_orth_subspace_swap :
    R_swap6ᵀ * R_swap6 = 1 ∧ R_swap6 * R_swap6ᵀ = 1 ∧
    (∀ i j : Fin 6, i.1 < 3 → 3 ≤ j.1 → dotProduct (stdBasis i) (stdBasis j) = 0) ∧
    R_swap6ᵀ *ᵥ stdBasis (0 : Fin 6) = stdBasis (3 : Fin 6) ∧
    R_swap6ᵀ *ᵥ stdBasis (1 : Fin 6) = stdBasis (4 : Fin 6) ∧
    R_swap6ᵀ *ᵥ stdBasis (2 : Fin 6) = stdBasis (5 : Fin 6) := by
  refine ⟨R_swap6_orth.1, R_swap6_orth.2, ?_, ?_, ?_, ?_⟩
  · intro i j hi hj
    rw [stdBasis_dot_eq]
    have hne : i ≠ j := fun h => by subst h; omega
    simp [hne]
  · rw [R_swap6_transpose_mulVec_stdBasis]; rfl
  · rw [R_swap6_transpose_mulVec_stdBasis]; rfl
  · rw [R_swap6_transpose_mulVec_stdBasis]; rfl

/-- **Theorem 4 (`zero_shot_relational_transfer_and_living_clr_role_equivariance`,
`root := .rooted`, `spine_law_strict`):**
Establishes BOTH equivariant living `Spine.clr` multi-bond plasticity AND genuine zero-shot
relational transfer without any test-time weight update:
1. **Multi-Bond Operator Plasticity Equivariance (`multiBondTraj` / `multiBondArbReadout`):**
   simultaneous orthogonal relabeling `R ∈ O(D)` of stream, initial operator, and readout preserves
   all living `Spine.clr` bonds, conjugates the operator `X`, and leaves the arbitrated readout
   identically invariant.
2. **Universal Zero-Shot Role-Bond Transfer (`roleBondTraj` / `roleInferReadout`):**
   living `Spine.clr` updates on role-slot bonds `k_role : Fin S → ℝ` are strictly `O(D)`-invariant
   across training relabelings, and evaluating the **unchanged** training-learned `k_train`
   zero-shot on any orthogonally relabeled test entity tuple `Rᵀ *ᵥ slots_test` preserves every
   candidate readout score identically.
3. **Concrete `D = 6, S = 3` Zero-Shot Witness on Completely Orthogonal Unseen Entities:**
   training ONLY on `{e₀, e₁, e₂}` (target `e₂`, `η = 1/2, λ = 1/5, k₀ = 1/10`) produces an
   unchanged `k_train` (`k_train 2 > 1/10`, `k_train 0 = k_train 1 = 2/25`); evaluated zero-shot
   with ZERO updates on the strictly orthogonal unseen triple `{e₃, e₄, e₅} = R_swap6ᵀ {e₀, e₁, e₂}`
   (`R_swap6_is_orth_subspace_swap`), `k_train` recovers the exact training score on `e₅`, separates
   true target `e₅` strictly above distractors `e₃, e₄`, and beats the frozen `η = 0` baseline
   (which ties `e₅` and `e₃` at `1/10` with zero margin). -/
theorem zero_shot_relational_transfer_and_living_clr_role_equivariance :
    (∀ {E D : ℕ} (η κ p : ℝ), 0 < κ →
      ∀ (lam k₀ : Fin E → ℝ) (X₀ : Matrix (Fin D) (Fin D) ℝ) (α₀ ω₀ : Fin D → ℝ)
        (es : List (Fin E → (Fin D → ℝ) × (Fin D → ℝ)))
        (R : Matrix (Fin D) (Fin D) ℝ), Rᵀ * R = 1 → R * Rᵀ = 1 →
        let esR := es.map (fun ev e => (Rᵀ *ᵥ (ev e).1, Rᵀ *ᵥ (ev e).2))
        let res := multiBondTraj η lam es (k₀, X₀)
        let resR := multiBondTraj η lam esR (k₀, conjOrth R X₀)
        (∀ e : Fin E, resR.1 e = res.1 e) ∧
        resR.2 = conjOrth R res.2 ∧
        multiBondArbReadout κ p (Rᵀ *ᵥ α₀) (Rᵀ *ᵥ ω₀) resR =
          multiBondArbReadout κ p α₀ ω₀ res) ∧
    (∀ {S D : ℕ} (η : ℝ) (lam k₀ : Fin S → ℝ)
      (train : List ((Fin S → Fin D → ℝ) × (Fin D → ℝ)))
      (slotsTest : Fin S → Fin D → ℝ) (cand : Fin D → ℝ)
      (R : Matrix (Fin D) (Fin D) ℝ), R * Rᵀ = 1 →
      let trainR := train.map fun ev => (fun s => Rᵀ *ᵥ ev.1 s, Rᵀ *ᵥ ev.2)
      let kTrain := roleBondTraj η lam train k₀
      roleBondTraj η lam trainR k₀ = kTrain ∧
      roleInferReadout kTrain (fun s => Rᵀ *ᵥ slotsTest s) (Rᵀ *ᵥ cand) =
        roleInferReadout kTrain slotsTest cand) ∧
    (let lam3 : Fin 3 → ℝ := fun _ => (5 : ℝ)⁻¹
     let k0 : Fin 3 → ℝ := fun _ => (1 / 10 : ℝ)
     let trainSlots : Fin 3 → Fin 6 → ℝ :=
       ![stdBasis (0 : Fin 6), stdBasis (1 : Fin 6), stdBasis (2 : Fin 6)]
     let trainTarget : Fin 6 → ℝ := stdBasis (2 : Fin 6)
     let unseenSlots : Fin 3 → Fin 6 → ℝ := fun s => R_swap6ᵀ *ᵥ trainSlots s
     let kTrain := roleBondTraj (1 / 2) lam3 [(trainSlots, trainTarget)] k0
     let kFroz := roleBondTraj 0 lam3 [(trainSlots, trainTarget)] k0
     roleInferReadout kTrain unseenSlots (stdBasis (5 : Fin 6)) =
       roleInferReadout kTrain trainSlots (stdBasis (2 : Fin 6)) ∧
     (1 / 10 : ℝ) < roleInferReadout kTrain unseenSlots (stdBasis (5 : Fin 6)) ∧
     roleInferReadout kTrain unseenSlots (stdBasis (3 : Fin 6)) = 2 / 25 ∧
     roleInferReadout kTrain unseenSlots (stdBasis (4 : Fin 6)) = 2 / 25 ∧
     roleInferReadout kTrain unseenSlots (stdBasis (3 : Fin 6)) <
       roleInferReadout kTrain unseenSlots (stdBasis (5 : Fin 6)) ∧
     roleInferReadout kTrain unseenSlots (stdBasis (4 : Fin 6)) <
       roleInferReadout kTrain unseenSlots (stdBasis (5 : Fin 6)) ∧
     roleInferReadout kFroz unseenSlots (stdBasis (5 : Fin 6)) = 1 / 10 ∧
     roleInferReadout kFroz unseenSlots (stdBasis (3 : Fin 6)) = 1 / 10 ∧
     roleInferReadout kFroz unseenSlots (stdBasis (5 : Fin 6)) <
       roleInferReadout kTrain unseenSlots (stdBasis (5 : Fin 6))) := by
  refine ⟨?_, ?_, ?_⟩
  · intro E D η κ p hκ lam k₀ X₀ α₀ ω₀ es R hRtR hRRt
    have hmain := (multibond_living_clr_operator_plasticity_and_arbitration_commutation
      η κ p hκ lam k₀ X₀ α₀ ω₀ es).1 R hRtR hRRt
    exact ⟨hmain.1, hmain.2.1, hmain.2.2.2⟩
  · intro S D η lam k₀ train slotsTest cand R hRRt
    exact ⟨roleBondTraj_orth η lam hRRt train k₀,
      roleInferReadout_orth hRRt (roleBondTraj η lam train k₀) slotsTest cand⟩
  · dsimp only
    set lam3 : Fin 3 → ℝ := fun _ => (5 : ℝ)⁻¹
    set k0 : Fin 3 → ℝ := fun _ => (1 / 10 : ℝ)
    set trainSlots : Fin 3 → Fin 6 → ℝ :=
      ![stdBasis (0 : Fin 6), stdBasis (1 : Fin 6), stdBasis (2 : Fin 6)]
    set trainTarget : Fin 6 → ℝ := stdBasis (2 : Fin 6)
    set unseenSlots : Fin 3 → Fin 6 → ℝ := fun s => R_swap6ᵀ *ᵥ trainSlots s
    set kTrain := roleBondTraj (1 / 2) lam3 [(trainSlots, trainTarget)] k0
    set kFroz := roleBondTraj 0 lam3 [(trainSlots, trainTarget)] k0
    have hu0 : unseenSlots 0 = stdBasis (3 : Fin 6) := by
      simpa [unseenSlots, trainSlots] using R_swap6_is_orth_subspace_swap.2.2.2.1
    have hu1 : unseenSlots 1 = stdBasis (4 : Fin 6) := by
      simpa [unseenSlots, trainSlots] using R_swap6_is_orth_subspace_swap.2.2.2.2.1
    have hu2 : unseenSlots 2 = stdBasis (5 : Fin 6) := by
      simpa [unseenSlots, trainSlots] using R_swap6_is_orth_subspace_swap.2.2.2.2.2
    have hk0_eq : kTrain 0 = 2 / 25 := by
      have hd : dotProduct (trainSlots 0) trainTarget = 0 := by
        simp [trainSlots, trainTarget, stdBasis_dot_eq]
      dsimp only [kTrain, roleBondTraj, roleBondStep, lam3, k0]
      rw [hd]
      have hcl : max (-1 : ℝ) (min 1 0) = 0 := by norm_num
      rw [hcl]
      unfold Spine.clr
      rw [Real.cos_arccos (by norm_num) (by norm_num)]
      norm_num
    have hk1_eq : kTrain 1 = 2 / 25 := by
      have hd : dotProduct (trainSlots 1) trainTarget = 0 := by
        simp [trainSlots, trainTarget, stdBasis_dot_eq]
      dsimp only [kTrain, roleBondTraj, roleBondStep, lam3, k0]
      rw [hd]
      have hcl : max (-1 : ℝ) (min 1 0) = 0 := by norm_num
      rw [hcl]
      unfold Spine.clr
      rw [Real.cos_arccos (by norm_num) (by norm_num)]
      norm_num
    have hk2_gt : (1 / 10 : ℝ) < kTrain 2 := by
      have hd : dotProduct (trainSlots 2) trainTarget = 1 := by
        simp [trainSlots, trainTarget, stdBasis_dot_eq]
      have hR := r0_ge_twelve_twentyfifths (k := 1 / 10) (by norm_num) (by norm_num)
      dsimp only [kTrain, roleBondTraj, roleBondStep, lam3, k0]
      rw [hd]
      have hcl : max (-1 : ℝ) (min 1 1) = 1 := by norm_num
      rw [hcl]
      unfold Spine.clr
      rw [Real.cos_arccos (by norm_num) (by norm_num)]
      linarith
    have hkf_eq : ∀ s : Fin 3, kFroz s = 1 / 10 := by
      intro s
      dsimp only [kFroz, roleBondTraj, roleBondStep, lam3, k0, Spine.clr]
      ring
    have hr_unseen5 : roleInferReadout kTrain unseenSlots (stdBasis (5 : Fin 6)) = kTrain 2 := by
      unfold roleInferReadout
      rw [Fin.sum_univ_three, hu0, hu1, hu2]
      simp [stdBasis_dot_eq]
    have hr_train2 : roleInferReadout kTrain trainSlots (stdBasis (2 : Fin 6)) = kTrain 2 := by
      unfold roleInferReadout
      rw [Fin.sum_univ_three]
      simp [trainSlots, stdBasis_dot_eq]
    have hr_unseen3 : roleInferReadout kTrain unseenSlots (stdBasis (3 : Fin 6)) = 2 / 25 := by
      unfold roleInferReadout
      rw [Fin.sum_univ_three, hu0, hu1, hu2]
      simp [stdBasis_dot_eq, hk0_eq]
    have hr_unseen4 : roleInferReadout kTrain unseenSlots (stdBasis (4 : Fin 6)) = 2 / 25 := by
      unfold roleInferReadout
      rw [Fin.sum_univ_three, hu0, hu1, hu2]
      simp [stdBasis_dot_eq, hk1_eq]
    have hrf_unseen5 : roleInferReadout kFroz unseenSlots (stdBasis (5 : Fin 6)) = 1 / 10 := by
      unfold roleInferReadout
      rw [Fin.sum_univ_three, hu0, hu1, hu2]
      simp [stdBasis_dot_eq, hkf_eq]
    have hrf_unseen3 : roleInferReadout kFroz unseenSlots (stdBasis (3 : Fin 6)) = 1 / 10 := by
      unfold roleInferReadout
      rw [Fin.sum_univ_three, hu0, hu1, hu2]
      simp [stdBasis_dot_eq, hkf_eq]
    refine ⟨hr_unseen5.trans hr_train2.symm, by linarith, hr_unseen3, hr_unseen4,
      by linarith, by linarith, hrf_unseen5, hrf_unseen3, by linarith⟩

end Family2

/-! ## Section 4 — Family 3: Silent Endogenous Deliberation Under `ReafferentCut` -/

section Family3

/-- **Theorem 5 (`reafferent_cut_silent_deliberation_external_bond_invariance`,
`root := .rooted`, `spine_law_strict`):**
Proves self-echo non-contamination during arbitrary-horizon silent deliberation by causally wiring
`ReafferentCut.cutAnswer` directly into external `Spine.clr` write mobility and echo phase (NO
exogenous boolean switch):
1. **Exact `(1 - cut)` Echo Scaling & All-Horizon External Bond Invariance (`∀ T : ℕ`):**
   For any answer block `A`, time-varying unit-norm replayed mouth actions `c t`, and cut strength
   `cut`, `reafferentEchoField A (c t) cut r = (1 - cut) * (c t)ᴴ A r` and
   `reafferentExtMobility η_ext A (c t) cut r = η_ext * |1 - cut| * ‖(c t)ᴴ A r‖`. At `cut = 1`,
   `ReafferentCut.cut_full_removes` forces `reafferentExtMobility = 0`, leaving EVERY external
   `Spine.clr` bond identically invariant across all horizons `T : ℕ` while every orthogonal
   external pattern `u ⊥ c t` sees the exact unmodified answer (`ReafferentCut.cut_orthogonal`).
2. **Concrete `2 × 1` Active `ReafferentCut` (`cut = 1`) vs. Uncut (`cut = 0`) Self-Echo Witness
   (`η_ext = η_int = 1/2, λ = 1/5, k₀ = 1/10`):**
   With `A = !![1; 1]`, replayed action `c = ![1, 0]`, orthogonal pattern `u = ![0, 1]`:
   - At `cut = 1`, external bond stays `1/10` for all `T`, orthogonal pattern `u` sees `1`, and
     internal deliberation bond actively strengthens (`k_int(1) > 1/10`);
   - At `cut = 0`, the uncut reafferent echo (`reafferentEchoField = 1`, `‖echo‖ = 1`,
     `reafferentEchoAngle = Complex.arg 1 = 0`) physically drives external `Spine.clr` self-echo
     contamination (`k_ext(1) > 1/10`) with zero external sensory input. -/
theorem reafferent_cut_silent_deliberation_external_bond_invariance :
    (∀ {E_ext E_int n m : ℕ} (η_ext η_int cut : ℝ)
      (A : Matrix (Fin n) (Fin m) ℂ) (c : ℕ → Fin n → ℂ) (u : Fin n → ℂ)
      (reg : Fin E_ext → Fin m)
      (lam_ext : Fin E_ext → ℝ) (lam_int : Fin E_int → ℝ)
      (Δφ_int : ℕ → Fin E_int → ℝ)
      (k_ext₀ : Fin E_ext → ℝ) (k_int₀ : Fin E_int → ℝ) (T : ℕ),
      (∀ t, ∑ j, ‖c t j‖ ^ 2 = 1) →
      (∀ t, ∑ k, conj (u k) * c t k = 0) →
      (∀ t r,
        reafferentEchoField A (c t) cut r =
          (1 - (cut : ℂ)) * ∑ k, conj (c t k) * A k r ∧
        reafferentExtMobility η_ext A (c t) cut r =
          η_ext * (|1 - cut| * ‖∑ k, conj (c t k) * A k r‖)) ∧
      (cut = 1 →
        (reafferentTwoCompartmentTraj η_ext η_int A c cut reg lam_ext lam_int Δφ_int
          (k_ext₀, k_int₀) T).1 = k_ext₀ ∧
        ∀ t r,
          reafferentEchoField A (c t) cut r = 0 ∧
          (∑ k, conj (u k) * ReafferentCut.cutAnswer A (c t) cut k r =
            ∑ k, conj (u k) * A k r))) ∧
    (let A : Matrix (Fin 2) (Fin 1) ℂ := !![(1 : ℂ); (1 : ℂ)]
     let c : ℕ → Fin 2 → ℂ := fun _ => ![(1 : ℂ), 0]
     let u : Fin 2 → ℂ := ![0, (1 : ℂ)]
     let reg : Fin 1 → Fin 1 := fun _ => 0
     let lam : Fin 1 → ℝ := fun _ => (5 : ℝ)⁻¹
     let k0 : Fin 1 → ℝ := fun _ => (1 / 10 : ℝ)
     let zeroAng : ℕ → Fin 1 → ℝ := fun _ _ => 0
     let cutTraj := reafferentTwoCompartmentTraj (1 / 2) (1 / 2) A c 1 reg lam lam zeroAng (k0, k0)
     let uncutTraj := reafferentTwoCompartmentTraj (1 / 2) (1 / 2) A c 0 reg lam lam zeroAng (k0, k0)
     (∀ T : ℕ, (cutTraj T).1 0 = 1 / 10) ∧
     (1 / 10 : ℝ) < (cutTraj 1).2 0 ∧
     (∑ k, conj (u k) * ReafferentCut.cutAnswer A (c 0) 1 k 0 = 1) ∧
     reafferentEchoField A (c 0) 0 0 = 1 ∧
     reafferentExtMobility (1 / 2) A (c 0) 0 0 = 1 / 2 ∧
     reafferentEchoAngle A (c 0) 0 0 = 0 ∧
     (1 / 10 : ℝ) < (uncutTraj 1).1 0) := by
  refine ⟨?_, ?_⟩
  · intro E_ext E_int n m η_ext η_int cut A c u reg lam_ext lam_int Δφ_int k_ext₀ k_int₀ T hc hu
    refine ⟨?_, ?_⟩
    · intro t r
      have he : reafferentEchoField A (c t) cut r = (1 - (cut : ℂ)) * ∑ k, conj (c t k) * A k r :=
        ReafferentCut.cut_removes A (hc t) cut r
      refine ⟨he, ?_⟩
      unfold reafferentExtMobility
      rw [he, norm_mul]
      have hnorm : ‖(1 - (cut : ℂ))‖ = |1 - cut| := by
        rw [← Complex.ofReal_one, ← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs]
      rw [hnorm]
    · intro hcut
      subst hcut
      refine ⟨?_, fun t r => ⟨ReafferentCut.cut_full_removes A (hc t) r,
        ReafferentCut.cut_orthogonal A (c t) 1 (hu t) r⟩⟩
      induction T with
      | zero => rfl
      | succ k ih =>
          unfold reafferentTwoCompartmentTraj reafferentTwoCompartmentStep reafferentExtMobility
            reafferentEchoField Spine.clr
          funext e
          simp only [ReafferentCut.cut_full_removes A (hc k) (reg e), norm_zero, mul_zero,
            zero_mul, add_zero]
          exact congrFun ih e
  · dsimp only
    set A : Matrix (Fin 2) (Fin 1) ℂ := !![(1 : ℂ); (1 : ℂ)]
    set c : ℕ → Fin 2 → ℂ := fun _ => ![(1 : ℂ), 0]
    set u : Fin 2 → ℂ := ![0, (1 : ℂ)]
    set reg : Fin 1 → Fin 1 := fun _ => 0
    set lam : Fin 1 → ℝ := fun _ => (5 : ℝ)⁻¹
    set k0 : Fin 1 → ℝ := fun _ => (1 / 10 : ℝ)
    set zeroAng : ℕ → Fin 1 → ℝ := fun _ _ => 0
    have hc_unit : ∀ t : ℕ, ∑ j : Fin 2, ‖c t j‖ ^ 2 = 1 := fun _ => by
      simp [c, Fin.sum_univ_two]
    have hecho0 : reafferentEchoField A (c 0) 0 0 = 1 := by
      unfold reafferentEchoField ReafferentCut.cutAnswer ReafferentCut.dirChange
      simp [A, c, Fin.sum_univ_two]
    have hmob0 : reafferentExtMobility (1 / 2) A (c 0) 0 0 = 1 / 2 := by
      unfold reafferentExtMobility
      rw [hecho0, norm_one, mul_one]
    have hang0 : reafferentEchoAngle A (c 0) 0 0 = 0 := by
      unfold reafferentEchoAngle
      rw [hecho0, Complex.arg_one]
    have hclr_pos : 0 < Spine.clr (1 / 2) (5 : ℝ)⁻¹ 0 (1 / 10) := by
      unfold Spine.clr
      rw [Real.cos_zero, mul_one]
      have hR := r0_ge_twelve_twentyfifths (by norm_num : (0 : ℝ) < 1 / 10) (by norm_num)
      linarith
    have hu_orth : ∑ k : Fin 2, conj (u k) * c 0 k = 0 := by
      simp [u, c, Fin.sum_univ_two]
    have hu_keep : ∑ k : Fin 2, conj (u k) * ReafferentCut.cutAnswer A (c 0) 1 k 0 = 1 := by
      rw [ReafferentCut.cut_orthogonal A (c 0) 1 hu_orth 0]
      simp [u, A, Fin.sum_univ_two]
    refine ⟨?_, ?_, hu_keep, hecho0, hmob0, hang0, ?_⟩
    · intro T
      induction T with
      | zero => rfl
      | succ k ih =>
          unfold reafferentTwoCompartmentTraj reafferentTwoCompartmentStep reafferentExtMobility
            reafferentEchoField Spine.clr
          simp only [ReafferentCut.cut_full_removes A (hc_unit k) (reg 0), norm_zero, mul_zero,
            zero_mul, add_zero]
          exact ih
    · change (1 / 10 : ℝ) < (1 / 10 : ℝ) + Spine.clr (1 / 2) (5 : ℝ)⁻¹ 0 (1 / 10)
      linarith
    · change (1 / 10 : ℝ) < (1 / 10 : ℝ) +
        Spine.clr (reafferentExtMobility (1 / 2) A (c 0) 0 (reg 0)) (5 : ℝ)⁻¹
          (reafferentEchoAngle A (c 0) 0 (reg 0)) (1 / 10)
      change (1 / 10 : ℝ) < (1 / 10 : ℝ) +
        Spine.clr (reafferentExtMobility (1 / 2) A (c 0) 0 0) (5 : ℝ)⁻¹
          (reafferentEchoAngle A (c 0) 0 0) (1 / 10)
      rw [hmob0, hang0]
      linarith

/-- General finite-time stopping lemma for any upper-bounded deliberation evaluation sequence `F`
under positive metabolic step cost `c_think > 0`: guarantees a finite step `N` where marginal gain
falls to `≤ c_think`. -/
lemma bounded_rollout_finite_halting (F : ℕ → ℝ) (F_max c_think : ℝ)
    (hc : 0 < c_think) (hbdd : ∀ n : ℕ, F n ≤ F_max) :
    ∃ N : ℕ, N ≤ Nat.floor ((F_max - F 0) / c_think) ∧ F (N + 1) - F N ≤ c_think := by
  set M : ℕ := Nat.floor ((F_max - F 0) / c_think)
  by_contra hnone
  push Not at hnone
  have hstep : ∀ k : ℕ, k ≤ M → F 0 + (k : ℝ) * c_think ≤ F k := by
    intro k hk
    induction k with
    | zero => simp
    | succ j ih =>
        have hj : j ≤ M := by omega
        have hgap := hnone j hj
        have ih' := ih hj
        push_cast
        linarith
  have hlast := hnone M le_rfl
  have hM := hstep M le_rfl
  have hfloor_lt : (F_max - F 0) / c_think < (M : ℝ) + 1 := Nat.lt_floor_add_one _
  have hmul : F_max - F 0 < ((M : ℝ) + 1) * c_think := (div_lt_iff₀ hc).mp hfloor_lt
  have hFM1 : F (M + 1) ≤ F_max := hbdd (M + 1)
  linarith

/-- **Theorem 6 (`silent_deliberation_escapes_greedy_trap_and_emission_threshold`,
`root := .rooted`, `spine_law_strict`):**
Establishes finite-horizon silent deliberation vs. greedy 1-step emission on Foundation's exact
Spine free coherence capital (`-Spine.energy - clrCost`) and the three-way silence/emission/abstain
halting law:
1. **Exact Spine Free-Capital Rooting:** `singleBondSpineFreeCap r k Δφ = k * cos Δφ - clrCost r k`
   for all `k ≥ 0`.
2. **Deliberation Escapes Greedy 1-Step Trap (`r = 10, λ = 1/10, η = 1/2, k₀ = 1/10`):**
   Comparing prescribed candidate branches `branchA = [0, π]` (shallow greedy trap) vs.
   `branchB = [π/3, 0]` (deep coherent basin):
   - at horizon 1, trap A strictly beats basin B on BOTH bond strength (`k_B1 < k_A1`) and Spine
     free capital (`F_B1 < F_A1`), forcing a 1-step greedy emitter into trap A;
   - at horizon 2, silent deliberation selects basin B (`k_A2 < k_B2` and `F_A2 < F_B2`);
   - note explicitly that the frozen-bond (`η = 0`) control also flips branch ranking at step 2
     because the prescribed terminal phases reverse (`F_froz_A2 < F_froz_B2`), while the uniquely
     living `Spine.clr` advantage is strictly stronger bond consolidation (`1/10 = k_Froz < k_B2`)
     and strictly higher Spine free capital (`F_froz_B2 < F_B2`).
3. **Three-Way Silence / Emit / Abstain Decision Rule (`DelibAction`) & Guaranteed Finite Stopping:**
   - `delibDecision = .emit ↔ shouldEmit`; `ΔF < τ_emit → delibDecision ≠ .emit`;
     `c_think < G_delib → delibDecision = .continueSilent`.
   - Along ANY upper-bounded Spine free-capital rollout `F n ≤ F_max` with `c_think > 0`, silent
     continuation halts in finite time `N ≤ ⌊(F_max - F₀) / c_think⌋` (`delibDecision ≠ .continueSilent`,
     i.e., either `.emit` or `.abstain`), and emits (`= .emit`) whenever sharpness `τ_emit ≤ ΔF N`
     holds at `N`.
   - Explicit tied-branch abstention witness: on two identical constant Spine free-capital
     sequences (`k = 1/10, Δφ = 0`), `ΔF = 0` and `G_delib = 0`, so for every `τ_emit > 0, c_think > 0`
     the decision is `.abstain` (`¬ shouldEmit`) at every step `n`. -/
theorem silent_deliberation_escapes_greedy_trap_and_emission_threshold :
    (∀ r k Δφ : ℝ, 0 ≤ k → singleBondSpineFreeCap r k Δφ = k * Real.cos Δφ - clrCost r k) ∧
    (let kA1 := rolloutBranch (1 / 2) (10 : ℝ)⁻¹ [0] (1 / 10)
     let kB1 := rolloutBranch (1 / 2) (10 : ℝ)⁻¹ [Real.pi / 3] (1 / 10)
     let kA2 := rolloutBranch (1 / 2) (10 : ℝ)⁻¹ [0, Real.pi] (1 / 10)
     let kB2 := rolloutBranch (1 / 2) (10 : ℝ)⁻¹ [Real.pi / 3, 0] (1 / 10)
     let kFrozA := rolloutBranch 0 (10 : ℝ)⁻¹ [0, Real.pi] (1 / 10)
     let kFrozB := rolloutBranch 0 (10 : ℝ)⁻¹ [Real.pi / 3, 0] (1 / 10)
     kB1 < kA1 ∧
     singleBondSpineFreeCap 10 kB1 (Real.pi / 3) < singleBondSpineFreeCap 10 kA1 0 ∧
     kA2 < kB2 ∧
     singleBondSpineFreeCap 10 kA2 Real.pi < singleBondSpineFreeCap 10 kB2 0 ∧
     kFrozA = 1 / 10 ∧
     kFrozB = 1 / 10 ∧
     singleBondSpineFreeCap 10 kFrozA Real.pi < singleBondSpineFreeCap 10 kFrozB 0 ∧
     kFrozB < kB2 ∧
     singleBondSpineFreeCap 10 kFrozB 0 < singleBondSpineFreeCap 10 kB2 0) ∧
    (∀ (r : ℝ) (k Δφ ΔF : ℕ → ℝ) (F_max τ_emit c_think : ℝ), 0 < c_think →
      (∀ n : ℕ, singleBondSpineFreeCap r (k n) (Δφ n) ≤ F_max) →
      (∀ d g : ℝ,
        (delibDecision d τ_emit g c_think = .emit ↔ shouldEmit d τ_emit g c_think) ∧
        (d < τ_emit → delibDecision d τ_emit g c_think ≠ .emit) ∧
        (c_think < g → delibDecision d τ_emit g c_think = .continueSilent)) ∧
      (∃ N : ℕ, N ≤ Nat.floor ((F_max - singleBondSpineFreeCap r (k 0) (Δφ 0)) / c_think) ∧
        let G := singleBondSpineFreeCap r (k (N + 1)) (Δφ (N + 1)) -
          singleBondSpineFreeCap r (k N) (Δφ N)
        G ≤ c_think ∧
        delibDecision (ΔF N) τ_emit G c_think ≠ .continueSilent ∧
        (τ_emit ≤ ΔF N → delibDecision (ΔF N) τ_emit G c_think = .emit)) ∧
      (0 < τ_emit → ∀ n : ℕ,
        let Ftie : ℕ → ℝ := fun _ => singleBondSpineFreeCap 10 (1 / 10) 0
        delibDecision (Ftie n - Ftie n) τ_emit (Ftie (n + 1) - Ftie n) c_think = .abstain ∧
        ¬ shouldEmit (Ftie n - Ftie n) τ_emit (Ftie (n + 1) - Ftie n) c_think)) := by
  refine ⟨fun _ _ _ hk => singleBondSpineFreeCap_eq hk, ?_, ?_⟩
  · dsimp only
    set kA1 := rolloutBranch (1 / 2) (10 : ℝ)⁻¹ [0] (1 / 10)
    set kB1 := rolloutBranch (1 / 2) (10 : ℝ)⁻¹ [Real.pi / 3] (1 / 10)
    set kA2 := rolloutBranch (1 / 2) (10 : ℝ)⁻¹ [0, Real.pi] (1 / 10)
    set kB2 := rolloutBranch (1 / 2) (10 : ℝ)⁻¹ [Real.pi / 3, 0] (1 / 10)
    set kFrozA := rolloutBranch 0 (10 : ℝ)⁻¹ [0, Real.pi] (1 / 10)
    set kFrozB := rolloutBranch 0 (10 : ℝ)⁻¹ [Real.pi / 3, 0] (1 / 10)
    have hR0_lo : (12 / 25 : ℝ) * (1 / 10) < R0 (1 / 10) :=
      r0_ge_twelve_twentyfifths (by norm_num) (by norm_num)
    have hR0_hi : R0 (1 / 10) < (1 / 10 : ℝ) / 2 := SettledLattice.R0_lt_half (by norm_num)
    have hkA1_eq : kA1 = (9 / 10 : ℝ) * (1 / 10) + (1 / 2 : ℝ) * R0 (1 / 10) := by
      dsimp only [kA1, rolloutBranch, clrBondStep, Spine.clr]; rw [Real.cos_zero]; ring
    have hkB1_eq : kB1 = (9 / 10 : ℝ) * (1 / 10) + (1 / 4 : ℝ) * R0 (1 / 10) := by
      dsimp only [kB1, rolloutBranch, clrBondStep, Spine.clr]; rw [Real.cos_pi_div_three]; ring
    have hkA1_lo : (114 / 1000 : ℝ) < kA1 := by linarith
    have hkA1_hi : kA1 < 115 / 1000 := by linarith
    have hkB1_lo : (102 / 1000 : ℝ) < kB1 := by linarith
    have hkB1_hi : kB1 < 1025 / 10000 := by linarith
    have hkB1_lt_A1 : kB1 < kA1 := by linarith
    have hRA1_lo : (12 / 25 : ℝ) * kA1 < R0 kA1 :=
      r0_ge_twelve_twentyfifths (by linarith) (by linarith)
    have hRA1_hi : R0 kA1 < kA1 / 2 := SettledLattice.R0_lt_half (by linarith)
    have hRB1_lo : (12 / 25 : ℝ) * kB1 < R0 kB1 :=
      r0_ge_twelve_twentyfifths (by linarith) (by linarith)
    have hRB1_hi : R0 kB1 < kB1 / 2 := SettledLattice.R0_lt_half (by linarith)
    have hkA2_eq : kA2 = (9 / 10 : ℝ) * kA1 - (1 / 2 : ℝ) * R0 kA1 := by
      dsimp only [kA2, kA1, rolloutBranch, clrBondStep, Spine.clr]; rw [Real.cos_pi]; ring
    have hkB2_eq : kB2 = (9 / 10 : ℝ) * kB1 + (1 / 2 : ℝ) * R0 kB1 := by
      dsimp only [kB2, kB1, rolloutBranch, clrBondStep, Spine.clr]; rw [Real.cos_zero]; ring
    have hkA2_pos : 0 < kA2 := by linarith
    have hkA2_hi : kA2 < 8 / 100 := by linarith
    have hkB2_lo : (116 / 1000 : ℝ) < kB2 := by linarith
    have hkB2_hi : kB2 < 1 / 5 := by linarith
    have hkFrozA_eq : kFrozA = 1 / 10 := by
      dsimp only [kFrozA, rolloutBranch, clrBondStep, Spine.clr]; ring
    have hkFrozB_eq : kFrozB = 1 / 10 := by
      dsimp only [kFrozB, rolloutBranch, clrBondStep, Spine.clr]; ring
    have hF1 : singleBondSpineFreeCap 10 kB1 (Real.pi / 3) < singleBondSpineFreeCap 10 kA1 0 := by
      rw [singleBondSpineFreeCap_eq (by linarith), singleBondSpineFreeCap_eq (by linarith),
        Real.cos_pi_div_three, Real.cos_zero]
      have hcd := clrCost_diff_le_half (by linarith : (0 : ℝ) < kB1) hkB1_lt_A1.le (by linarith)
      linarith
    have hF2 : singleBondSpineFreeCap 10 kA2 Real.pi < singleBondSpineFreeCap 10 kB2 0 := by
      rw [singleBondSpineFreeCap_eq hkA2_pos.le, singleBondSpineFreeCap_eq (by linarith),
        Real.cos_pi, Real.cos_zero]
      have hcd := clrCost_diff_le_half hkA2_pos (by linarith : kA2 ≤ kB2) hkB2_hi.le
      linarith
    have hFfroz_flip :
        singleBondSpineFreeCap 10 kFrozA Real.pi < singleBondSpineFreeCap 10 kFrozB 0 := by
      rw [hkFrozA_eq, hkFrozB_eq, singleBondSpineFreeCap_eq (by norm_num),
        singleBondSpineFreeCap_eq (by norm_num), Real.cos_pi, Real.cos_zero]
      linarith
    have hFfroz : singleBondSpineFreeCap 10 kFrozB 0 < singleBondSpineFreeCap 10 kB2 0 := by
      rw [hkFrozB_eq, singleBondSpineFreeCap_eq (by norm_num), singleBondSpineFreeCap_eq (by linarith),
        Real.cos_zero]
      have hcd := clrCost_diff_le_half (by norm_num : (0 : ℝ) < 1 / 10) (by linarith) hkB2_hi.le
      linarith
    exact ⟨hkB1_lt_A1, hF1, by linarith, hF2, hkFrozA_eq, hkFrozB_eq, hFfroz_flip, by linarith, hFfroz⟩
  · intro r k Δφ ΔF F_max τ_emit c_think hc hbdd
    refine ⟨?_, ?_, ?_⟩
    · intro d g
      refine ⟨?_, ?_, ?_⟩
      · unfold delibDecision shouldEmit
        by_cases h1 : c_think < g
        · simp [h1, not_le.mpr h1]
        · by_cases h2 : τ_emit ≤ d
          · simp [h1, h2, le_of_not_gt h1]
          · simp [h1, h2]
      · intro hlt
        unfold delibDecision
        split_ifs with h1 h2
        · decide
        · exact absurd h2 (not_le.mpr hlt)
        · decide
      · intro hgt
        unfold delibDecision
        simp [hgt]
    · obtain ⟨N, hN_le, hG_le⟩ := bounded_rollout_finite_halting
        (fun n => singleBondSpineFreeCap r (k n) (Δφ n)) F_max c_think hc hbdd
      refine ⟨N, hN_le, hG_le, ?_, ?_⟩
      · unfold delibDecision
        have hnot : ¬ c_think < singleBondSpineFreeCap r (k (N + 1)) (Δφ (N + 1)) -
            singleBondSpineFreeCap r (k N) (Δφ N) := not_lt.mpr hG_le
        simp only [hnot, ↓reduceIte]
        split_ifs <;> decide
      · intro hsharp
        unfold delibDecision
        have hnot : ¬ c_think < singleBondSpineFreeCap r (k (N + 1)) (Δφ (N + 1)) -
            singleBondSpineFreeCap r (k N) (Δφ N) := not_lt.mpr hG_le
        simp [hnot, hsharp]
    · intro hτ n
      dsimp only
      have hsub : singleBondSpineFreeCap 10 (1 / 10) 0 - singleBondSpineFreeCap 10 (1 / 10) 0 = 0 :=
        sub_self _
      rw [hsub]
      refine ⟨?_, ?_⟩
      · unfold delibDecision
        simp [not_lt.mpr hc.le, not_le.mpr hτ]
      · unfold shouldEmit
        exact fun h => not_le.mpr hτ h.1

end Family3

/-! ## Section 5 — Family 4: Detuned Reciprocal Lock & Multi-Cluster Frequency-Band Separation -/

section Family4

/-- **Theorem 7 (`detuned_reciprocal_phase_bond_locking_band_and_dissolution`,
`root := .rooted`, `spine_law_strict`):**
Directly extends Theorem 6 of `LivingLatticeArbitrationAndReciprocalFeedback.lean` to nonzero
intrinsic frequency detuning `Δω ≠ 0` in `Spine.canonPhaseFlow` reciprocally coupled to `Spine.clr`:
1. **Exact Continuous Fixed-Bond & Coupled Equilibrium Thresholds:**
   - `twoOscDetunedGapDrift Δω k θ = Δω - 2 k sin θ` for all `k ≥ 0`;
   - Exact fixed-bond phase-locking threshold: `(∃ θ, twoOscDetunedGapDrift Δω k θ = 0) ↔ |Δω| ≤ 2 k`;
   - Exact coupled continuous positive equilibrium law & universal detuning ceiling: for any
     `η, λ, k > 0` satisfying `twoOscDetunedGapDrift Δω k θ = 0` and `Spine.clr η λ θ k = 0`,
     necessarily `4 λ < 1`, `2 λ k < 1`, `|Δω| < 2 k < 1 / λ`, and
     `Δω² = (2 k)² (1 - (2 λ k / R₀(k))²)` (so zero coupled positive equilibria exist at `|Δω| ≥ 1 / λ`).
2. **Subcritical Discrete Locking Band (`0 < Δω ≤ k₀`, `k₀ ∈ (0, 1/10]`, `0 ≤ θ₀ ≤ π/3`,
   `0 < η ≤ 1/2`, `0 < τ ≤ 1/12`, `λ = 1/10`):**
   - All-time bounded phase lock `0 ≤ θ_n ≤ π/3` (`0 < θ_{n+1}`), persistent living bond
     `k₀ ≤ k_n ≤ 5` (`k₀ < k_{n+1}`),
   - All-time (`n ≥ 2`) strict dominance over frozen-bond (`η = 0`): `θ_live(n) < θ_fb(n)`,
   - And for `π/4 ≤ θ₀ ≤ π/3`, all-time (`n ≥ 2`) strict dominance over frozen-phase (`τ = 0`):
     `k_fp(n) < k_live(n)`.
3. **Supercritical Obstruction, Half-Period Discrete Dissolution, & Discrete Nyquist-Aliasing
   Boundary:**
   - For ALL `0 ≤ k ≤ k_max` with `2 k_max < Δω`, `twoOscDetunedGapDrift Δω k θ ≥ Δω - 2 k_max > 0`;
   - At half-period resonance `Δω = 12 π` (`τ = 1/12`, `η = 1/2, λ = 1/10, k₀ = 1/10, θ₀ = 0`),
     the discrete reciprocal trajectory slips by `θ_n = n π` and dissolves geometrically (`k_n → 0`)
     while frozen bonds remain stuck at `1/10`;
   - Explicit discrete Nyquist-aliasing counterexample: at full-period aliasing `Δω = 24 π > 10 = 1 / λ`
     (`τ = 1/12`), `θ_n = 2 n π`, `cos θ_n ≡ 1`, and the discrete bond grows identically to the
     zero-detuning aligned trajectory (`1/10 < k_n ≤ 5` for all `n ≥ 1`), proving discrete
     supercritical dissolution requires a sampling non-aliasing condition. -/
theorem detuned_reciprocal_phase_bond_locking_band_and_dissolution :
    ((∀ Δω k θ : ℝ, 0 ≤ k → twoOscDetunedGapDrift Δω k θ = Δω - 2 * k * Real.sin θ) ∧
     (∀ Δω k : ℝ, 0 ≤ k →
       ((∃ θ : ℝ, twoOscDetunedGapDrift Δω k θ = 0) ↔ |Δω| ≤ 2 * k)) ∧
     (∀ η lam Δω k θ : ℝ, 0 < η → 0 < lam → 0 < k →
       twoOscDetunedGapDrift Δω k θ = 0 → Spine.clr η lam θ k = 0 →
       4 * lam < 1 ∧ 2 * lam * k < 1 ∧ |Δω| < 2 * k ∧ |Δω| < 1 / lam ∧
       Δω ^ 2 = (2 * k) ^ 2 * (1 - (2 * lam * k / R0 k) ^ 2))) ∧
    (∀ η τ Δω θ₀ k₀ : ℝ,
      0 < η → η ≤ 1 / 2 → 0 < τ → τ ≤ 1 / 12 →
      0 < k₀ → k₀ ≤ 1 / 10 → 0 < Δω → Δω ≤ k₀ →
      0 ≤ θ₀ → θ₀ ≤ Real.pi / 3 →
      let live := fun n => detunedRecipTraj η (10 : ℝ)⁻¹ τ Δω n (θ₀, k₀)
      let fb := fun n => detunedRecipTraj 0 (10 : ℝ)⁻¹ τ Δω n (θ₀, k₀)
      let fp := fun n => detunedRecipTraj η (10 : ℝ)⁻¹ 0 Δω n (θ₀, k₀)
      (∀ n : ℕ,
        0 ≤ (live n).1 ∧ (live n).1 ≤ Real.pi / 3 ∧
        0 < (live (n + 1)).1 ∧
        k₀ ≤ (live n).2 ∧ (live n).2 ≤ 5 ∧
        k₀ < (live (n + 1)).2) ∧
      (∀ n : ℕ, (fb n).2 = k₀ ∧ (fp n).1 = θ₀) ∧
      (∀ n : ℕ, 2 ≤ n → (live n).1 < (fb n).1) ∧
      (Real.pi / 4 ≤ θ₀ → ∀ n : ℕ, 2 ≤ n → (fp n).2 < (live n).2)) ∧
    ((∀ Δω k_max k θ : ℝ, 0 ≤ k → k ≤ k_max → 2 * k_max < Δω →
        Δω - 2 * k_max ≤ twoOscDetunedGapDrift Δω k θ ∧
        0 < twoOscDetunedGapDrift Δω k θ) ∧
     (let super := fun n => detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) n (0, 1 / 10)
      let superFb := fun n => detunedRecipTraj 0 (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) n (0, 1 / 10)
      (∀ n : ℕ, (super n).1 = (n : ℝ) * Real.pi ∧ 0 < (super n).2 ∧ (superFb n).2 = 1 / 10) ∧
      (∀ m : ℕ, (super (2 * m)).2 ≤ (161 / 200 : ℝ) ^ m * (1 / 10)) ∧
      Filter.Tendsto (fun n => (super n).2) Filter.atTop (nhds 0)) ∧
     (let aliased := fun n => detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (24 * Real.pi) n (0, 1 / 10)
      (1 / (10 : ℝ)⁻¹ < 24 * Real.pi) ∧
      (∀ n : ℕ,
        (aliased n).1 = (2 * (n : ℝ)) * Real.pi ∧
        (aliased n).2 = clrBondTraj (1 / 2) (10 : ℝ)⁻¹ 0 n (1 / 10) ∧
        (1 ≤ n → (1 / 10 : ℝ) < (aliased n).2 ∧ (aliased n).2 ≤ 5)))) := by
  have hr0_low : ∀ {k : ℝ}, 0 < k → k ≤ 1 / 5 → (2 / 5 : ℝ) * k < r0Profile.R k := fun hk0 hk1 =>
    r0_ge_two_fifths_on_quarter hk0 (le_trans hk1 (by norm_num))
  refine ⟨⟨fun _ _ _ hk => twoOscDetunedGapDrift_eq hk, ?_, ?_⟩, ?_, ?_⟩
  · intro Δω k hk
    constructor
    · rintro ⟨θ, hθ⟩
      rw [twoOscDetunedGapDrift_eq hk] at hθ
      have heq : Δω = 2 * k * Real.sin θ := by linarith
      rw [heq, abs_mul, abs_of_nonneg (by linarith : (0 : ℝ) ≤ 2 * k)]
      have hs := Real.abs_sin_le_one θ
      nlinarith only [hk, hs]
    · intro hle
      rcases eq_or_lt_of_le hk with rfl | hpos
      · have h0 : Δω = 0 := abs_nonpos_iff.mp (by linarith)
        refine ⟨0, ?_⟩
        rw [twoOscDetunedGapDrift_eq le_rfl, h0]; simp
      · have h2k : 0 < 2 * k := by linarith
        refine ⟨Real.arcsin (Δω / (2 * k)), ?_⟩
        rw [twoOscDetunedGapDrift_eq hk]
        have hy_abs : |Δω / (2 * k)| ≤ 1 := by
          rw [abs_div, abs_of_pos h2k, div_le_one h2k]; exact hle
        have hbounds := abs_le.mp hy_abs
        rw [Real.sin_arcsin hbounds.1 hbounds.2]
        field_simp [h2k.ne']; ring
  · intro η lam Δω k θ hη hlam hk hφ hclr
    rw [twoOscDetunedGapDrift_eq hk.le] at hφ
    have hΔω_eq : Δω = 2 * k * Real.sin θ := by linarith
    unfold Spine.clr at hclr
    have hclr0 : R0 k * Real.cos θ - 2 * lam * k = 0 := (mul_eq_zero.mp hclr).resolve_left hη.ne'
    have hR_pos : 0 < R0 k := r0Profile.pos_on_pos hk
    have hR_half : R0 k < k / 2 := SettledLattice.R0_lt_half hk
    have hR_one : R0 k < 1 := r0Profile.lt_one hk.le
    have hcos_le : Real.cos θ ≤ 1 := Real.cos_le_one θ
    have h2lk_le_R : 2 * lam * k ≤ R0 k := by
      have : R0 k * Real.cos θ ≤ R0 k * 1 := mul_le_mul_of_nonneg_left hcos_le hR_pos.le
      linarith
    have h4lam : 4 * lam < 1 := by nlinarith only [hk, h2lk_le_R, hR_half]
    have h2lk1 : 2 * lam * k < 1 := by linarith
    have hcos_eq : Real.cos θ = 2 * lam * k / R0 k := by
      rw [eq_div_iff hR_pos.ne']; linarith
    have hcos_pos : 0 < Real.cos θ := by rw [hcos_eq]; positivity
    have hsin_sq : Real.sin θ ^ 2 = 1 - (2 * lam * k / R0 k) ^ 2 := by
      have hsc := Real.sin_sq_add_cos_sq θ
      rw [hcos_eq] at hsc; linarith
    have hΔω_sq : Δω ^ 2 = (2 * k) ^ 2 * (1 - (2 * lam * k / R0 k) ^ 2) := by
      rw [hΔω_eq, mul_pow, hsin_sq]
    have hcos_sq_pos : 0 < (2 * lam * k / R0 k) ^ 2 := by
      rw [← hcos_eq]; positivity
    have hΔω_sq_lt : |Δω| ^ 2 < (2 * k) ^ 2 := by
      rw [sq_abs, hΔω_sq]
      have h2k_sq_pos : 0 < (2 * k) ^ 2 := by positivity
      nlinarith only [h2k_sq_pos, hcos_sq_pos]
    have hΔω_lt_2k : |Δω| < 2 * k := by nlinarith only [hΔω_sq_lt, abs_nonneg Δω, hk]
    have h2k_lt_inv : 2 * k < 1 / lam := by
      rw [lt_div_iff₀ hlam]; linarith
    exact ⟨h4lam, h2lk1, hΔω_lt_2k, lt_trans hΔω_lt_2k h2k_lt_inv, hΔω_sq⟩
  · intro η τ Δω θ₀ k₀ hη0 hη1 hτ0 hτ1 hk0 hk1 hΔω0 hΔω1 hθ0 hθ1
    set lam : ℝ := (10 : ℝ)⁻¹
    let live := fun n => detunedRecipTraj η lam τ Δω n (θ₀, k₀)
    let fb := fun n => detunedRecipTraj 0 lam τ Δω n (θ₀, k₀)
    let fp := fun n => detunedRecipTraj η lam 0 Δω n (θ₀, k₀)
    have hstep_box : ∀ θ k : ℝ, 0 ≤ θ → θ ≤ Real.pi / 3 → k₀ ≤ k → k ≤ 5 →
        0 < θ + τ * (Δω - 2 * k * Real.sin θ) ∧
        θ + τ * (Δω - 2 * k * Real.sin θ) < Real.pi / 3 := by
      intro θ k hθ_0 hθ_1 hk_lo hk_hi
      have hsin_le : Real.sin θ ≤ θ := Real.sin_le hθ_0
      have hsin_nn : 0 ≤ Real.sin θ :=
        Real.sin_nonneg_of_nonneg_of_le_pi hθ_0 (by linarith [Real.pi_pos])
      have h2tk : 2 * τ * k ≤ 5 / 6 := by nlinarith only [hτ0, hτ1, hk0, hk_lo, hk_hi]
      have hprod : 2 * τ * k * Real.sin θ ≤ (5 / 6 : ℝ) * θ :=
        mul_le_mul h2tk hsin_le hsin_nn (by norm_num)
      refine ⟨by have htd := mul_pos hτ0 hΔω0; linarith, ?_⟩
      have htop : Real.pi / 3 + τ * (Δω - 2 * k * Real.sin (Real.pi / 3)) < Real.pi / 3 := by
        have hsin3 := sin_pi_div_three_gt_four_fifths
        have hneg : Δω - 2 * k * Real.sin (Real.pi / 3) < 0 := by
          nlinarith only [hsin3, hΔω1, hk0, hk_lo]
        have hmn := mul_neg_of_pos_of_neg hτ0 hneg
        linarith
      rcases eq_or_lt_of_le hθ_1 with rfl | hlt
      · exact htop
      · exact lt_trans (detuned_phase_map_strictMono hτ0 hτ1 (le_trans hk0.le hk_lo) hk_hi
          hθ_0 le_rfl hlt) htop
    have hlive_inv : ∀ n : ℕ,
        0 ≤ (live n).1 ∧ (live n).1 ≤ Real.pi / 3 ∧ k₀ ≤ (live n).2 ∧ (live n).2 ≤ 5 := by
      intro n
      induction n with
      | zero =>
          dsimp only [live, detunedRecipTraj]
          exact ⟨hθ0, hθ1, le_rfl, by linarith⟩
      | succ m ih =>
          obtain ⟨hθm0, hθm1, hkm0, hkm1⟩ := ih
          have hkm_pos : 0 < (live m).2 := lt_of_lt_of_le hk0 hkm0
          have hstep_θ : (live (m + 1)).1 =
              (live m).1 + τ * (Δω - 2 * (live m).2 * Real.sin (live m).1) := by
            dsimp only [live]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
            rw [twoOscDetunedGapDrift_eq hkm_pos.le]
          have hstep_k : (live (m + 1)).2 =
              (live m).2 + profileClr r0Profile η lam (live m).1 (live m).2 := by
            dsimp only [live]; rw [detunedRecipTraj_succ]; rfl
          have hbx := hstep_box (live m).1 (live m).2 hθm0 hθm1 hkm0 hkm1
          have hkb := profile_tenth_step_bounds r0Profile hr0_low hη0 hη1 hθm0 hθm1
            hk0 hk1 hkm0 hkm1
          rw [← hstep_θ] at hbx
          rw [← hstep_k] at hkb
          exact ⟨hbx.1.le, hbx.2.le, hkb.1.le, hkb.2⟩
    have hlive_succ : ∀ n : ℕ, 0 < (live (n + 1)).1 ∧ k₀ < (live (n + 1)).2 := by
      intro n
      obtain ⟨hθn0, hθn1, hkn0, hkn1⟩ := hlive_inv n
      have hkn_pos : 0 < (live n).2 := lt_of_lt_of_le hk0 hkn0
      have hstep_θ : (live (n + 1)).1 =
          (live n).1 + τ * (Δω - 2 * (live n).2 * Real.sin (live n).1) := by
        dsimp only [live]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
        rw [twoOscDetunedGapDrift_eq hkn_pos.le]
      have hstep_k : (live (n + 1)).2 =
          (live n).2 + profileClr r0Profile η lam (live n).1 (live n).2 := by
        dsimp only [live]; rw [detunedRecipTraj_succ]; rfl
      rw [hstep_θ, hstep_k]
      exact ⟨(hstep_box _ _ hθn0 hθn1 hkn0 hkn1).1,
        (profile_tenth_step_bounds r0Profile hr0_low hη0 hη1 hθn0 hθn1 hk0 hk1 hkn0 hkn1).1⟩
    have hfb_inv : ∀ n : ℕ, (fb n).2 = k₀ ∧ 0 ≤ (fb n).1 ∧ (fb n).1 ≤ Real.pi / 3 := by
      intro n
      induction n with
      | zero => exact ⟨rfl, hθ0, hθ1⟩
      | succ m ih =>
          obtain ⟨hkm, hθm0, hθm1⟩ := ih
          have hstep_k : (fb (m + 1)).2 = (fb m).2 := by
            dsimp only [fb]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep Spine.clr; ring
          have hstep_θ : (fb (m + 1)).1 = (fb m).1 + τ * (Δω - 2 * k₀ * Real.sin (fb m).1) := by
            dsimp only [fb]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
            rw [hkm, twoOscDetunedGapDrift_eq hk0.le]
          have hbx := hstep_box (fb m).1 k₀ hθm0 hθm1 le_rfl (by linarith)
          rw [← hstep_θ] at hbx
          exact ⟨hstep_k.trans hkm, hbx.1.le, hbx.2.le⟩
    have hfp_inv : ∀ n : ℕ, (fp n).1 = θ₀ ∧ k₀ ≤ (fp n).2 ∧ (fp n).2 ≤ 5 := by
      intro n
      induction n with
      | zero =>
          dsimp only [fp, detunedRecipTraj]
          exact ⟨rfl, le_rfl, by linarith⟩
      | succ m ih =>
          obtain ⟨hθm, hkm0, hkm1⟩ := ih
          have hstep_θ : (fp (m + 1)).1 = (fp m).1 := by
            dsimp only [fp]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep; ring
          have hstep_k : (fp (m + 1)).2 = (fp m).2 + profileClr r0Profile η lam θ₀ (fp m).2 := by
            dsimp only [fp]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep; rw [hθm]; rfl
          have hkb := profile_tenth_step_bounds r0Profile hr0_low hη0 hη1 hθ0 hθ1
            hk0 hk1 hkm0 hkm1
          rw [← hstep_k] at hkb
          exact ⟨hstep_θ.trans hθm, hkb.1.le, hkb.2⟩
    have hfb_sep : ∀ n : ℕ, 2 ≤ n → (live n).1 < (fb n).1 := by
      intro n hn
      obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
      clear hn
      induction m with
      | zero =>
          have hθ1_eq : (live 1).1 = (fb 1).1 := rfl
          have hθ1_pos : 0 < (live 1).1 := (hlive_succ 0).1
          have hθ1_le : (live 1).1 ≤ Real.pi / 3 := (hlive_inv 1).2.1
          have hk1_gt : k₀ < (live 1).2 := (hlive_succ 0).2
          have hk1_pos : 0 < (live 1).2 := lt_trans hk0 hk1_gt
          have hsin_pos : 0 < Real.sin (live 1).1 :=
            Real.sin_pos_of_pos_of_lt_pi hθ1_pos (by linarith [Real.pi_pos])
          have hl2 : (live 2).1 = (live 1).1 + τ * (Δω - 2 * (live 1).2 * Real.sin (live 1).1) := by
            dsimp only [live]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
            rw [twoOscDetunedGapDrift_eq hk1_pos.le]
          have hf2 : (fb 2).1 = (fb 1).1 + τ * (Δω - 2 * k₀ * Real.sin (fb 1).1) := by
            dsimp only [fb]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
            rw [(hfb_inv 1).1, twoOscDetunedGapDrift_eq hk0.le]
          rw [hl2, hf2, ← hθ1_eq]
          have : 0 < 2 * τ * ((live 1).2 - k₀) * Real.sin (live 1).1 := by
            have hd : 0 < (live 1).2 - k₀ := sub_pos.mpr hk1_gt
            positivity
          linarith
      | succ d ih =>
          set t : ℕ := 2 + d
          have hθt_pos : 0 < (live t).1 := by
            have : t = (1 + d) + 1 := by omega
            rw [this]; exact (hlive_succ (1 + d)).1
          have hkt_gt : k₀ < (live t).2 := by
            have : t = (1 + d) + 1 := by omega
            rw [this]; exact (hlive_succ (1 + d)).2
          have hkt_pos : 0 < (live t).2 := lt_trans hk0 hkt_gt
          have hsin_pos : 0 < Real.sin (live t).1 :=
            Real.sin_pos_of_pos_of_lt_pi hθt_pos (by linarith [(hlive_inv t).2.1, Real.pi_pos])
          have hl : (live (t + 1)).1 =
              (live t).1 + τ * (Δω - 2 * (live t).2 * Real.sin (live t).1) := by
            dsimp only [live]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
            rw [twoOscDetunedGapDrift_eq hkt_pos.le]
          have hf : (fb (t + 1)).1 = (fb t).1 + τ * (Δω - 2 * k₀ * Real.sin (fb t).1) := by
            dsimp only [fb]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
            rw [(hfb_inv t).1, twoOscDetunedGapDrift_eq hk0.le]
          change (live (t + 1)).1 < (fb (t + 1)).1
          rw [hl, hf]
          have hmono := detuned_phase_map_strictMono (Δω := Δω) hτ0 hτ1 hk0.le (by linarith)
            hθt_pos.le (hfb_inv t).2.2 ih
          have hdrop : (live t).1 + τ * (Δω - 2 * (live t).2 * Real.sin (live t).1) <
              (live t).1 + τ * (Δω - 2 * k₀ * Real.sin (live t).1) := by
            have : 0 < 2 * τ * ((live t).2 - k₀) * Real.sin (live t).1 := by
              have hd : 0 < (live t).2 - k₀ := sub_pos.mpr hkt_gt
              positivity
            linarith
          linarith
    have hfp_sep : Real.pi / 4 ≤ θ₀ → ∀ n : ℕ, 2 ≤ n → (fp n).2 < (live n).2 := by
      intro hθ_lo
      have hsin_θ0 : (7 / 10 : ℝ) < Real.sin θ₀ := by
        have h1 := sin_pi_div_four_gt_seven_tenths
        have h2 : Real.sin (Real.pi / 4) ≤ Real.sin θ₀ :=
          Real.monotoneOn_sin
            ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩
            ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩ hθ_lo
        linarith
      have hθ_lt_θ0 : ∀ n : ℕ, (live (n + 1)).1 < θ₀ := by
        intro n
        induction n with
        | zero =>
            have hl1 : (live 1).1 = θ₀ + τ * (Δω - 2 * k₀ * Real.sin θ₀) := by
              dsimp only [live, detunedRecipTraj, detunedRecipStep]
              rw [twoOscDetunedGapDrift_eq hk0.le]
            rw [hl1]
            have hneg : Δω - 2 * k₀ * Real.sin θ₀ < 0 := by
              nlinarith only [hsin_θ0, hΔω1, hk0]
            have hmn := mul_neg_of_pos_of_neg hτ0 hneg
            linarith
        | succ m ih =>
            have hkm_lo : k₀ ≤ (live (m + 1)).2 := (hlive_inv (m + 1)).2.2.1
            have hkm_hi : (live (m + 1)).2 ≤ 5 := (hlive_inv (m + 1)).2.2.2
            have hkm_pos : 0 < (live (m + 1)).2 := lt_of_lt_of_le hk0 hkm_lo
            have hl : (live (m + 2)).1 =
                (live (m + 1)).1 + τ * (Δω - 2 * (live (m + 1)).2 * Real.sin (live (m + 1)).1) := by
              dsimp only [live]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
              rw [twoOscDetunedGapDrift_eq hkm_pos.le]
            rw [hl]
            have hmono := detuned_phase_map_strictMono (Δω := Δω) hτ0 hτ1 hkm_pos.le hkm_hi
              (hlive_inv (m + 1)).1 hθ1 ih
            have htop : θ₀ + τ * (Δω - 2 * (live (m + 1)).2 * Real.sin θ₀) < θ₀ := by
              have hneg : Δω - 2 * (live (m + 1)).2 * Real.sin θ₀ < 0 := by
                nlinarith only [hsin_θ0, hΔω1, hk0, hkm_lo]
              have hmn := mul_neg_of_pos_of_neg hτ0 hneg
              linarith
            exact lt_trans hmono htop
      intro n hn
      obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
      clear hn
      induction m with
      | zero =>
          have hk1_eq : (live 1).2 = (fp 1).2 := rfl
          have hk1_pos : 0 < (live 1).2 := lt_of_lt_of_le hk0 (hlive_inv 1).2.2.1
          have hl2 : (live 2).2 = (live 1).2 + profileClr r0Profile η lam (live 1).1 (live 1).2 := by
            dsimp only [live]; rw [detunedRecipTraj_succ]; rfl
          have hf2 : (fp 2).2 = (fp 1).2 + profileClr r0Profile η lam θ₀ (fp 1).2 := by
            dsimp only [fp]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
            rw [(hfp_inv 1).1]; rfl
          rw [hl2, hf2, ← hk1_eq]
          unfold profileClr
          have hcos_lt : Real.cos θ₀ < Real.cos (live 1).1 :=
            Real.strictAntiOn_cos
              ⟨(hlive_inv 1).1, le_trans (hlive_inv 1).2.1 (by linarith [Real.pi_pos])⟩
              ⟨hθ0, le_trans hθ1 (by linarith [Real.pi_pos])⟩ (hθ_lt_θ0 0)
          have hR_pos : 0 < r0Profile.R (live 1).2 := r0Profile.pos_on_pos hk1_pos
          have : 0 < η * r0Profile.R (live 1).2 * (Real.cos (live 1).1 - Real.cos θ₀) := by
            have hc : 0 < Real.cos (live 1).1 - Real.cos θ₀ := sub_pos.mpr hcos_lt
            positivity
          linarith
      | succ d ih =>
          set t : ℕ := 2 + d
          have hkt_pos : 0 < (live t).2 := lt_of_lt_of_le hk0 (hlive_inv t).2.2.1
          have hfp_nn : 0 ≤ (fp t).2 := le_trans hk0.le (hfp_inv t).2.1
          have hl : (live (t + 1)).2 = (live t).2 + profileClr r0Profile η lam (live t).1 (live t).2 := by
            dsimp only [live]; rw [detunedRecipTraj_succ]; rfl
          have hf : (fp (t + 1)).2 = (fp t).2 + profileClr r0Profile η lam θ₀ (fp t).2 := by
            dsimp only [fp]; rw [detunedRecipTraj_succ]; unfold detunedRecipStep
            rw [(hfp_inv t).1]; rfl
          change (fp (t + 1)).2 < (live (t + 1)).2
          rw [hl, hf]
          have h1 := profile_step_strictMono_k r0Profile hη0 hη1 hθ0 hθ1 hfp_nn ih
          have hθt_lt : (live t).1 < θ₀ := by
            have : t = (1 + d) + 1 := by omega
            rw [this]; exact hθ_lt_θ0 (1 + d)
          have hcos_lt : Real.cos θ₀ < Real.cos (live t).1 :=
            Real.strictAntiOn_cos
              ⟨(hlive_inv t).1, le_trans (hlive_inv t).2.1 (by linarith [Real.pi_pos])⟩
              ⟨hθ0, le_trans hθ1 (by linarith [Real.pi_pos])⟩ hθt_lt
          have hR_pos : 0 < r0Profile.R (live t).2 := r0Profile.pos_on_pos hkt_pos
          have h2 : (live t).2 + profileClr r0Profile η lam θ₀ (live t).2 <
              (live t).2 + profileClr r0Profile η lam (live t).1 (live t).2 := by
            unfold profileClr
            have : 0 < η * r0Profile.R (live t).2 * (Real.cos (live t).1 - Real.cos θ₀) := by
              have hc : 0 < Real.cos (live t).1 - Real.cos θ₀ := sub_pos.mpr hcos_lt
              positivity
            linarith
          exact lt_trans h1 h2
    exact ⟨fun n => ⟨(hlive_inv n).1, (hlive_inv n).2.1, (hlive_succ n).1,
      (hlive_inv n).2.2.1, (hlive_inv n).2.2.2, (hlive_succ n).2⟩,
      fun n => ⟨(hfb_inv n).1, (hfp_inv n).1⟩, hfb_sep, hfp_sep⟩
  · refine ⟨?_, ?_, ?_⟩
    · intro Δω k_max k θ hk0 hkmax hsuper
      rw [twoOscDetunedGapDrift_eq hk0]
      have hsin_le : Real.sin θ ≤ 1 := Real.sin_le_one θ
      have h1 : 2 * k * Real.sin θ ≤ 2 * k_max := by nlinarith
      exact ⟨by linarith, by linarith⟩
    · have hfb_const : ∀ n : ℕ,
          (detunedRecipTraj 0 (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) n (0, 1 / 10)).2 = 1 / 10 := by
        intro n
        induction n with
        | zero => rfl
        | succ m ih =>
            rw [detunedRecipTraj_succ]; unfold detunedRecipStep Spine.clr
            simpa only [zero_mul, add_zero] using ih
      refine ⟨fun n => ⟨(super_dissolve_bounds n).1, (super_dissolve_bounds n).2.1, hfb_const n⟩,
        fun m => (super_dissolve_bounds (2 * m)).2.2.1 m rfl, super_dissolve_tendsto⟩
    · dsimp only
      have hpi3 : (3 : ℝ) < Real.pi := Real.pi_gt_three
      have halias_form : ∀ n : ℕ,
          (detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (24 * Real.pi) n (0, 1 / 10)).1 =
            (2 * (n : ℝ)) * Real.pi ∧
          (detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (24 * Real.pi) n (0, 1 / 10)).2 =
            clrBondTraj (1 / 2) (10 : ℝ)⁻¹ 0 n (1 / 10) := by
        intro n
        induction n with
        | zero => simp [detunedRecipTraj, clrBondTraj]
        | succ m ih =>
            obtain ⟨hθm, hkm⟩ := ih
            rw [detunedRecipTraj_succ, clrBondTraj_succ_local]
            unfold detunedRecipStep
            have hkm_nn : 0 ≤ (detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (24 * Real.pi) m (0, 1 / 10)).2 := by
              rw [hkm]; exact le_trans (by norm_num) (aligned_tenth_bounds m).1
            have hsin0 : Real.sin ((2 * (m : ℝ)) * Real.pi) = 0 := by
              rw [show (2 * (m : ℝ)) * Real.pi = ((2 * m : ℕ) : ℝ) * Real.pi by push_cast; ring,
                Real.sin_nat_mul_pi]
            have hcos1 : Real.cos ((2 * (m : ℝ)) * Real.pi) = 1 := by
              rw [show (2 * (m : ℝ)) * Real.pi = (m : ℝ) * (2 * Real.pi) by ring,
                Real.cos_nat_mul_two_pi]
            refine ⟨?_, ?_⟩
            · rw [twoOscDetunedGapDrift_eq hkm_nn, hθm, hsin0]
              push_cast; ring
            · rw [hθm, hkm]
              unfold clrBondStep Spine.clr
              rw [hcos1, Real.cos_zero]
      refine ⟨by norm_num; linarith, fun n => ?_⟩
      obtain ⟨hθn, hkn⟩ := halias_form n
      have hb := aligned_tenth_bounds n
      exact ⟨hθn, hkn, fun hn1 => ⟨by rw [hkn]; exact hb.2.2 hn1, by rw [hkn]; exact hb.2.1⟩⟩

/-- **Theorem 8 (`multi_cluster_frequency_band_separation_and_topic_persistence`,
`root := .rooted`, `spine_law_strict`):**
Establishes multi-topic persistence on any non-degenerate `(nA + nB)`-oscillator coupled graph
(`2 ≤ nA, 2 ≤ nB`) governed directly by `Spine.canonPhaseFlow` and `Spine.clr`:
1. **Living Multi-Cluster Frequency-Band Separation (`ωB - ωA = 12 π`, `η = 1/2, λ = 1/10, τ = 1/12,
   k₀ = 1/10`, synchronized initial state):**
   - Topic A (`i < nA`) and Topic B (`nA ≤ i`) persist on distinct trajectories
     `φ_n i = n · (1/12) · ωA` vs. `n · (1/12) · ωB` (cross-cluster phase difference `n · π`,
     aligning mod `2π` on even steps and anti-aligning mod `2π` on odd steps, with `sin(n π) = 0`
     at every step);
   - Every intra-topic bond (`i ≠ j`, `sameCluster i j`, non-vacuously witnessed by `(0, 1)` in A
     and `(nA, nA + 1)` in B) strengthens strictly above `1/10` for all `n ≥ 1` (`1/10 < K_n i j ≤ 5`);
   - Every cross-topic bond (`¬ sameCluster i j`, non-vacuously witnessed by `(0, nA)`) stays
     strictly positive at every finite step and dissolves geometrically to `0` (`Tendsto → 0`).
2. **Contrast vs. Frozen-Bond (`η = 0`) & Zero-Detuning (`ωB = ωA`) Controls:**
   - Frozen bonds (`η = 0`): every off-diagonal bond (including every cross-topic bond) retains
     persistent weight `1/10` forever (though sampled sine forces vanish at `n π` on this initial
     state);
   - Zero detuning (`ωB = ωA`): every cross-topic bond grows identically to intra-topic bonds
     (`= clrBondTraj (1/2) (1/10) 0 n (1/10) > 1/10` for `n ≥ 1`), collapsing both clusters into
     one undifferentiated population.
3. **Asymptotic Decoupled-Limit Intra-Cluster Capture Directly on `clusterTraj 2 2`:**
   In the asymptotic `K_X = 0` limit on the 4-oscillator coupled graph `clusterTraj 2 2` (for
   arbitrary `ωA, ωB`), all cross-cluster bonds stay identically `0` for all `n`, while arbitrary
   simultaneous intra-cluster perturbations `θA₀, θB₀ ∈ (0, π/3]` lock exponentially to `0`
   (`φ_n 0 - φ_n 1 → 0`, `φ_n 2 - φ_n 3 → 0`) and both intra-cluster bonds strengthen strictly
   above `1/10` for all `n ≥ 1`. -/
theorem multi_cluster_frequency_band_separation_and_topic_persistence
    (nA nB : ℕ) (hnA : 2 ≤ nA) (hnB : 2 ≤ nB) (ωA ωB : ℝ) (hdet : ωB - ωA = 12 * Real.pi) :
    let init : (Fin (nA + nB) → ℝ) × (Fin (nA + nB) → Fin (nA + nB) → ℝ) :=
      (fun _ => 0, fun i j => if i = j then 0 else 1 / 10)
    let live := fun n => clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB n init
    let froz := fun n => clusterTraj nA nB 0 (10 : ℝ)⁻¹ (1 / 12) ωA ωB n init
    let flat := fun n => clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωA n init
    let iA0 : Fin (nA + nB) := ⟨0, by omega⟩
    let iA1 : Fin (nA + nB) := ⟨1, by omega⟩
    let iB0 : Fin (nA + nB) := ⟨nA, by omega⟩
    let iB1 : Fin (nA + nB) := ⟨nA + 1, by omega⟩
    (∀ n : ℕ,
      (∀ i : Fin (nA + nB),
        (live n).1 i = (n : ℝ) * (1 / 12) * twoClusterFreq nA nB ωA ωB i) ∧
      (∀ i j : Fin (nA + nB), i ≠ j → sameCluster nA nB i j →
        (live n).2 i j = clrBondTraj (1 / 2) (10 : ℝ)⁻¹ 0 n (1 / 10) ∧
        (1 / 10 : ℝ) ≤ (live n).2 i j ∧ (live n).2 i j ≤ 5 ∧
        (1 ≤ n → (1 / 10 : ℝ) < (live n).2 i j)) ∧
      (∀ i j : Fin (nA + nB), ¬ sameCluster nA nB i j →
        (live n).2 i j =
          (detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) n (0, 1 / 10)).2 ∧
        0 < (live n).2 i j) ∧
      ((1 / 10 : ℝ) < (live (n + 1)).2 iA0 iA1 ∧
       (1 / 10 : ℝ) < (live (n + 1)).2 iB0 iB1 ∧
       (live n).1 iB0 - (live n).1 iA0 = (n : ℝ) * Real.pi)) ∧
    ((∀ i j : Fin (nA + nB), ¬ sameCluster nA nB i j →
        Filter.Tendsto (fun n => (live n).2 i j) Filter.atTop (nhds 0)) ∧
     Filter.Tendsto (fun n => (live n).2 iA0 iB0) Filter.atTop (nhds 0)) ∧
    (∀ n : ℕ, ∀ i j : Fin (nA + nB), i ≠ j → (froz n).2 i j = 1 / 10) ∧
    (∀ n : ℕ, ∀ i j : Fin (nA + nB), i ≠ j →
      (flat n).2 i j = clrBondTraj (1 / 2) (10 : ℝ)⁻¹ 0 n (1 / 10) ∧
      (1 ≤ n → (1 / 10 : ℝ) < (flat n).2 i j)) ∧
    (∀ ωA' ωB' θA₀ θB₀ : ℝ,
      0 < θA₀ → θA₀ ≤ Real.pi / 3 → 0 < θB₀ → θB₀ ≤ Real.pi / 3 →
      let φ₀ : Fin (2 + 2) → ℝ := ![θA₀, 0, θB₀, 0]
      let K₀ : Fin (2 + 2) → Fin (2 + 2) → ℝ :=
        fun i j => if i ≠ j ∧ sameCluster 2 2 i j then 1 / 10 else 0
      let dec := fun n => clusterTraj 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA' ωB' n (φ₀, K₀)
      (∀ n : ℕ,
        (∀ i j : Fin (2 + 2), ¬ sameCluster 2 2 i j → (dec n).2 i j = 0) ∧
        (1 / 10 : ℝ) < (dec (n + 1)).2 0 1 ∧ (dec (n + 1)).2 0 1 ≤ 5 ∧
        (1 / 10 : ℝ) < (dec (n + 1)).2 2 3 ∧ (dec (n + 1)).2 2 3 ≤ 5) ∧
      Filter.Tendsto (fun n => (dec n).1 0 - (dec n).1 1) Filter.atTop (nhds 0) ∧
      Filter.Tendsto (fun n => (dec n).1 2 - (dec n).1 3) Filter.atTop (nhds 0)) := by
  dsimp only
  set init : (Fin (nA + nB) → ℝ) × (Fin (nA + nB) → Fin (nA + nB) → ℝ) :=
    (fun _ => 0, fun i j => if i = j then 0 else 1 / 10)
  set iA0 : Fin (nA + nB) := ⟨0, by omega⟩
  set iA1 : Fin (nA + nB) := ⟨1, by omega⟩
  set iB0 : Fin (nA + nB) := ⟨nA, by omega⟩
  set iB1 : Fin (nA + nB) := ⟨nA + 1, by omega⟩
  have hlive_form : ∀ n : ℕ,
      (∀ i : Fin (nA + nB),
        (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB n init).1 i =
          (n : ℝ) * (1 / 12) * twoClusterFreq nA nB ωA ωB i) ∧
      (∀ i j : Fin (nA + nB), i ≠ j → sameCluster nA nB i j →
        (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB n init).2 i j =
          clrBondTraj (1 / 2) (10 : ℝ)⁻¹ 0 n (1 / 10)) ∧
      (∀ i j : Fin (nA + nB), ¬ sameCluster nA nB i j →
        (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB n init).2 i j =
          (detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) n (0, 1 / 10)).2) := by
    intro n
    induction n with
    | zero =>
        refine ⟨fun i => by simp [clusterTraj, init],
          fun i j hne _ => by simp [clusterTraj, init, clrBondTraj, hne],
          fun i j hns => ?_⟩
        have hne : i ≠ j := fun h => hns (by subst h; exact Iff.rfl)
        simp [clusterTraj, init, detunedRecipTraj, hne]
    | succ m ih =>
        obtain ⟨hφm, hsame_m, hcross_m⟩ := ih
        have hsin_zero : ∀ i j : Fin (nA + nB),
            Real.sin ((clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init).1 j -
              (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init).1 i) = 0 := by
          intro i j
          rw [hφm j, hφm i]
          unfold twoClusterFreq
          split_ifs with hj hi hi
          · simp
          · have harg : (m : ℝ) * (1 / 12) * ωA - (m : ℝ) * (1 / 12) * ωB = -((m : ℝ) * Real.pi) := by
              nlinarith [hdet]
            rw [harg, Real.sin_neg, Real.sin_nat_mul_pi, neg_zero]
          · have harg : (m : ℝ) * (1 / 12) * ωB - (m : ℝ) * (1 / 12) * ωA = (m : ℝ) * Real.pi := by
              nlinarith [hdet]
            rw [harg, Real.sin_nat_mul_pi]
          · simp
        refine ⟨?_, ?_, ?_⟩
        · intro i
          change (clusterStep nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB
            (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init)).1 i = _
          unfold clusterStep Spine.canonPhaseFlow Spine.unitState
          simp only [NNReal.coe_one, mul_one, ← Real.Angle.coe_sub, Real.Angle.sin_coe,
            Pi.zero_apply, add_zero, hsin_zero, mul_zero, Finset.sum_const_zero]
          rw [hφm i]; push_cast; ring
        · intro i j hne hs
          change (clusterStep nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB
            (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init)).2 i j = _
          unfold clusterStep
          simp only [hne, ↓reduceIte]
          rw [hsame_m i j hne hs, clrBondTraj_succ_local]
          have hdiff0 : (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init).1 j -
              (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init).1 i = 0 := by
            rw [hφm j, hφm i]
            unfold twoClusterFreq
            by_cases hi : i.1 < nA
            · have hj : j.1 < nA := hs.mp hi
              simp [hi, hj]
            · have hj : ¬ j.1 < nA := fun h => hi (hs.mpr h)
              simp [hi, hj]
          rw [hdiff0]; rfl
        · intro i j hns
          have hne : i ≠ j := fun h => hns (by subst h; exact Iff.rfl)
          change (clusterStep nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB
            (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init)).2 i j = _
          unfold clusterStep
          simp only [hne, ↓reduceIte]
          rw [hcross_m i j hns, detunedRecipTraj_succ]
          unfold detunedRecipStep Spine.clr
          have hcos_eq :
              Real.cos ((clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init).1 j -
                (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init).1 i) =
              Real.cos ((detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) m (0, 1 / 10)).1) := by
            rw [(super_dissolve_bounds m).1, hφm j, hφm i]
            unfold twoClusterFreq sameCluster at *
            split_ifs with hj hi hi
            · exact absurd (Iff.intro (fun _ => hj) (fun _ => hi)) hns
            · have harg : (m : ℝ) * (1 / 12) * ωA - (m : ℝ) * (1 / 12) * ωB = -((m : ℝ) * Real.pi) := by
                nlinarith [hdet]
              rw [harg, Real.cos_neg]
            · have harg : (m : ℝ) * (1 / 12) * ωB - (m : ℝ) * (1 / 12) * ωA = (m : ℝ) * Real.pi := by
                nlinarith [hdet]
              rw [harg]
            · exact absurd (Iff.intro (fun h => absurd h hi) (fun h => absurd h hj)) hns
          rw [hcos_eq]
  have hfroz_k : ∀ n : ℕ, ∀ i j : Fin (nA + nB), i ≠ j →
      (clusterTraj nA nB 0 (10 : ℝ)⁻¹ (1 / 12) ωA ωB n init).2 i j = 1 / 10 := by
    intro n
    induction n with
    | zero => intro i j hne; simp [clusterTraj, init, hne]
    | succ m ih =>
        intro i j hne
        change (clusterStep nA nB 0 (10 : ℝ)⁻¹ (1 / 12) ωA ωB
          (clusterTraj nA nB 0 (10 : ℝ)⁻¹ (1 / 12) ωA ωB m init)).2 i j = 1 / 10
        unfold clusterStep Spine.clr
        simpa only [hne, ↓reduceIte, zero_mul, add_zero] using ih i j hne
  have hflat_form : ∀ n : ℕ,
      (∀ i : Fin (nA + nB),
        (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωA n init).1 i = (n : ℝ) * (1 / 12) * ωA) ∧
      (∀ i j : Fin (nA + nB), i ≠ j →
        (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωA n init).2 i j =
          clrBondTraj (1 / 2) (10 : ℝ)⁻¹ 0 n (1 / 10)) := by
    intro n
    induction n with
    | zero =>
        exact ⟨fun _ => by simp [clusterTraj, init],
          fun i j hne => by simp [clusterTraj, init, clrBondTraj, hne]⟩
    | succ m ih =>
        obtain ⟨hφm, hKm⟩ := ih
        refine ⟨?_, ?_⟩
        · intro i
          change (clusterStep nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωA
            (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωA m init)).1 i = _
          unfold clusterStep Spine.canonPhaseFlow Spine.unitState twoClusterFreq
          simp only [ite_self, NNReal.coe_one, mul_one, Pi.zero_apply, add_zero, hφm, sub_self,
            Real.Angle.sin_zero, mul_zero, Finset.sum_const_zero]
          push_cast; ring
        · intro i j hne
          change (clusterStep nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωA
            (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωA m init)).2 i j = _
          unfold clusterStep
          simp only [hne, ↓reduceIte, hφm, sub_self, hKm i j hne, clrBondTraj_succ_local]
          rfl
  have hA_ne : iA0 ≠ iA1 := by intro h; have := congrArg Fin.val h; dsimp [iA0, iA1] at this; omega
  have hB_ne : iB0 ≠ iB1 := by intro h; have := congrArg Fin.val h; dsimp [iB0, iB1] at this; omega
  have hA_same : sameCluster nA nB iA0 iA1 := by
    unfold sameCluster; dsimp [iA0, iA1]; constructor <;> intro _ <;> omega
  have hB_same : sameCluster nA nB iB0 iB1 := by
    unfold sameCluster; dsimp [iB0, iB1]; constructor <;> intro h <;> omega
  have hAB_diff : ¬ sameCluster nA nB iA0 iB0 := by
    unfold sameCluster; dsimp [iA0, iB0]; intro h; have := h.mp (by omega); omega
  refine ⟨?_, ?_, hfroz_k, ?_, ?_⟩
  · intro n
    refine ⟨(hlive_form n).1, ?_, ?_, ?_⟩
    · intro i j hne hs
      rw [(hlive_form n).2.1 i j hne hs]
      exact ⟨rfl, aligned_tenth_bounds n⟩
    · intro i j hns
      rw [(hlive_form n).2.2 i j hns]
      exact ⟨rfl, (super_dissolve_bounds n).2.1⟩
    · refine ⟨?_, ?_, ?_⟩
      · rw [(hlive_form (n + 1)).2.1 iA0 iA1 hA_ne hA_same]
        exact (aligned_tenth_bounds (n + 1)).2.2 (by omega)
      · rw [(hlive_form (n + 1)).2.1 iB0 iB1 hB_ne hB_same]
        exact (aligned_tenth_bounds (n + 1)).2.2 (by omega)
      · rw [(hlive_form n).1 iB0, (hlive_form n).1 iA0]
        unfold twoClusterFreq
        dsimp [iA0, iB0]
        have h1 : ¬ nA < nA := lt_irrefl nA
        have h2 : 0 < nA := by omega
        simp only [h1, h2, ↓reduceIte]
        nlinarith [hdet]
  · have htend_cross : ∀ i j : Fin (nA + nB), ¬ sameCluster nA nB i j →
        Filter.Tendsto
          (fun n => (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB n init).2 i j)
          Filter.atTop (nhds 0) := by
      intro i j hns
      have heq : (fun n => (clusterTraj nA nB (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA ωB n init).2 i j) =
          fun n => (detunedRecipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) (12 * Real.pi) n (0, 1 / 10)).2 :=
        funext fun n => (hlive_form n).2.2 i j hns
      rw [heq]
      exact super_dissolve_tendsto
    exact ⟨htend_cross, htend_cross iA0 iB0 hAB_diff⟩
  · intro n i j hne
    rw [(hflat_form n).2 i j hne]
    exact ⟨rfl, (aligned_tenth_bounds n).2.2⟩
  · intro ωA' ωB' θA₀ θB₀ hA0 hA1 hB0 hB1
    have hdec := cluster22_decoupled_eq ωA' ωB' θA₀ θB₀ hA0 hA1 hB0 hB1
    have hrecA := discrete_reciprocal_phase_bond_lock_and_two_way_separation
      (1 / 2) (1 / 12) θA₀ (1 / 10) (by norm_num) le_rfl (by norm_num) le_rfl
      hA0 hA1 (by norm_num) le_rfl
    have hrecB := discrete_reciprocal_phase_bond_lock_and_two_way_separation
      (1 / 2) (1 / 12) θB₀ (1 / 10) (by norm_num) le_rfl (by norm_num) le_rfl
      hB0 hB1 (by norm_num) le_rfl
    refine ⟨fun n => ⟨(hdec n).2.2.2.2.2.2, ?_, ?_, ?_, ?_⟩, ?_, ?_⟩
    · rw [(hdec (n + 1)).2.2.1]; exact (hrecA.2.1.2.1 n).2.2.2.2.2
    · rw [(hdec (n + 1)).2.2.1]; exact (hrecA.2.1.2.1 (n + 1)).2.2.2.1
    · rw [(hdec (n + 1)).2.2.2.2.1]; exact (hrecB.2.1.2.1 n).2.2.2.2.2
    · rw [(hdec (n + 1)).2.2.2.2.1]; exact (hrecB.2.1.2.1 (n + 1)).2.2.2.1
    · have heq : (fun n => (clusterTraj 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA' ωB' n
          (![θA₀, 0, θB₀, 0], fun i j => if i ≠ j ∧ sameCluster 2 2 i j then 1 / 10 else 0)).1 0 -
        (clusterTraj 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA' ωB' n
          (![θA₀, 0, θB₀, 0], fun i j => if i ≠ j ∧ sameCluster 2 2 i j then 1 / 10 else 0)).1 1) =
        fun n => (recipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) n (θA₀, 1 / 10)).1 :=
        funext fun n => (hdec n).1
      rw [heq]; exact hrecA.2.1.2.2
    · have heq : (fun n => (clusterTraj 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA' ωB' n
          (![θA₀, 0, θB₀, 0], fun i j => if i ≠ j ∧ sameCluster 2 2 i j then 1 / 10 else 0)).1 2 -
        (clusterTraj 2 2 (1 / 2) (10 : ℝ)⁻¹ (1 / 12) ωA' ωB' n
          (![θA₀, 0, θB₀, 0], fun i j => if i ≠ j ∧ sameCluster 2 2 i j then 1 / 10 else 0)).1 3) =
        fun n => (recipTraj (1 / 2) (10 : ℝ)⁻¹ (1 / 12) n (θB₀, 1 / 10)).1 :=
        funext fun n => (hdec n).2.1
      rw [heq]; exact hrecB.2.1.2.2

end Family4

/-! ## Section 6 — Family 5: Smooth Bessel-`R₀` ↔ Bistable-`R_gww` Coupling Profile Bridge -/

section Family5

/-- **Theorem 9 (`profile_parametric_clr_ascent_arbitration_and_reciprocal_lock_bridge`,
`root := .rooted`, `spine_law_strict`):**
Establishes the `CLRProfile`-parametric bridge transferring joint free-capital ascent, living-bond
arbitration habit-trap escape & geometric dissolution, and zero-detuning two-way reciprocal
phase–bond locking verbatim across BOTH smooth concave Bessel `R₀` (`r0Profile`) AND bistable
rational `R_gww` (`gwwProfile`):
1. **Exact Profile Specializations:** `profileClr r0Profile = Spine.clr`,
   `profileClr gwwProfile η r⁻¹ Δφ k = η * (R_gww k * cos Δφ - 2 * k / r)` (the drift increment),
   and `profileBondStep gwwProfile η r⁻¹ 0 k = clrStepGww η r 1 k` (the full discrete step at
   alignment `c = 1`, `Δφ = 0`).
2. **Universal Mobility-Weighted Joint Coherence Ascent (`∀ P : CLRProfile`):** On any finite
   `BondGraph n m`, joint `Spine.phaseDrift` + `profileClr P η r⁻¹` flow satisfies exact nonnegative
   free-capital ascent `d/dt (-Spine.energy - ∑ profileCost P r k_e) = ∑ (Spine.phaseDrift)² +
   ∑ η P.R(k_e) (profileCostSlope P r k_e - cos Δφ_e)² ≥ 0`.
3. **Verbatim Living Arbitration Escape & Geometric Dissolution (Both `r0Profile` and `gwwProfile`):**
   At `λ = 1/5, k₀ = 1/10, η = 1/2, κ = 1/10, dP = -41, dL = 40`, BOTH profiles escape the habit
   trap in 1 step (`> 0` vs. frozen `-1/2`) and dissolve geometrically back to prior `p`
   (`0 < k_n ≤ (4/5)^n * k₀ → 0`) under anti-aligned `θ = π` for every `k₀ > 0, κ > 0`.
4. **Verbatim Two-Way Reciprocal `Spine.canonPhaseFlow ↔ profileClr` Lock (Both `r0Profile` and
   `gwwProfile`):** Inside `0 < η ≤ 1/2, 0 < τ ≤ 1/12, 0 < θ₀ ≤ π/3, 0 < k₀ ≤ 1/10, λ = 1/10`,
   BOTH profiles achieve exponential phase capture (`θ_n → 0`), persistent bond lock (`k₀ < k_{n+1} ≤ 5`),
   and all-time (`n ≥ 2`) strict separation against BOTH frozen-bond (`η = 0`) and frozen-phase
   (`τ = 0`) controls. -/
theorem profile_parametric_clr_ascent_arbitration_and_reciprocal_lock_bridge :
    (∀ η r Δφ k : ℝ,
      profileClr r0Profile η r⁻¹ Δφ k = Spine.clr η r⁻¹ Δφ k ∧
      profileClr gwwProfile η r⁻¹ Δφ k = η * (R_gww k * Real.cos Δφ - 2 * k / r) ∧
      profileBondStep gwwProfile η r⁻¹ 0 k = clrStepGww η r 1 k) ∧
    (∀ (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (η r : ℝ), 0 ≤ η → r ≠ 0 →
      ∀ (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → NNReal) (t : ℝ),
      (∀ e, 0 < (k t e : ℝ)) →
      (∀ i, HasDerivAt (fun s => φ s i) (Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i) t) →
      (∀ e, HasDerivAt (fun s => (k s e : ℝ)) (profileClr P η r⁻¹ (bondDiff g (φ t) e) (k t e)) t) →
      HasDerivAt
        (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) -
          ∑ e, profileCost P r (k s e))
        (∑ i, Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i ^ 2 +
          ∑ e, profileMobility P η (k t e) *
            (profileCostSlope P r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t ∧
      0 ≤ deriv (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) -
        ∑ e, profileCost P r (k s e)) t) ∧
    (∀ P : CLRProfile, (P = r0Profile ∨ P = gwwProfile) →
      profileBondTraj r0Profile = clrBondTraj ∧
      (0 < arbReal (bondGate (1 / 10) (profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ 0 1 (1 / 10))) (-41) 40 ∧
       arbReal (bondGate (1 / 10) (profileBondTraj P 0 (5 : ℝ)⁻¹ 0 1 (1 / 10))) (-41) 40 = -1 / 2) ∧
      (∀ k₀ κ p l : ℝ, 0 < k₀ → 0 < κ →
        (∀ n : ℕ, 0 < profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀ ∧
          profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀ ≤ (4 / 5 : ℝ) ^ n * k₀) ∧
        Filter.Tendsto
          (fun n => arbReal (bondGate κ (profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀)) p l)
          Filter.atTop (nhds p))) ∧
    (∀ P : CLRProfile, (P = r0Profile ∨ P = gwwProfile) →
      ∀ η τ θ₀ k₀ : ℝ, 0 < η → η ≤ 1 / 2 → 0 < τ → τ ≤ 1 / 12 →
        0 < θ₀ → θ₀ ≤ Real.pi / 3 → 0 < k₀ → k₀ ≤ 1 / 10 →
        let live := fun n => profileRecipTraj P η (10 : ℝ)⁻¹ τ n (θ₀, k₀)
        let fb := fun n => profileRecipTraj P 0 (10 : ℝ)⁻¹ τ n (θ₀, k₀)
        let fp := fun n => profileRecipTraj P η (10 : ℝ)⁻¹ 0 n (θ₀, k₀)
        (∀ n : ℕ, 0 < (live n).1 ∧ (live n).1 ≤ (1 - τ * k₀) ^ n * θ₀ ∧
          k₀ ≤ (live n).2 ∧ (live n).2 ≤ 5 ∧ k₀ < (live (n + 1)).2) ∧
        Filter.Tendsto (fun n => (live n).1) Filter.atTop (nhds 0) ∧
        (∀ n : ℕ, 2 ≤ n → (live n).1 < (fb n).1 ∧ (fp n).2 < (live n).2)) := by
  have hgww_low : ∀ {k : ℝ}, 0 < k → k ≤ 1 / 5 → (2 / 5 : ℝ) * k < gwwProfile.R k := by
    intro k hk0 hk1
    show (2 / 5 : ℝ) * k < R_gww k
    unfold R_gww
    rw [lt_div_iff₀ (R_gww_den_pos hk0.le)]
    have hpoly : 0 < k * (2 + (56 / 5 : ℝ) * k ^ 2 + (51 / 5 : ℝ) * k ^ 3) := by positivity
    nlinarith
  have hr0_low : ∀ {k : ℝ}, 0 < k → k ≤ 1 / 5 → (2 / 5 : ℝ) * k < r0Profile.R k := fun hk0 hk1 =>
    r0_ge_two_fifths_on_quarter hk0 (le_trans hk1 (by norm_num))
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro η r Δφ k
    refine ⟨rfl, ?_, ?_⟩
    · unfold profileClr gwwProfile
      dsimp only
      ring
    · unfold profileBondStep profileClr gwwProfile clrStepGww
      dsimp only
      rw [Real.cos_zero]
      ring
  · intro P n m g η r hη hr φ k t hpos hφ hk
    let kr : ℝ → Fin m → ℝ := fun s e => (k s e : ℝ)
    have hφ' : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (kr t) i) t := fun i => by
      have h := hφ i; rwa [phaseDrift_unit_eq_neg_phaseGrad] at h
    have hk' : ∀ e, HasDerivAt (fun s => kr s e)
        (-(profileMobility P η (kr t e)) * (profileCostSlope P r (kr t e) -
          Real.cos (bondDiff g (φ t) e))) t := fun e => by
      have h := hk e
      have hRne : P.R (kr t e) ≠ 0 := (P.pos_on_pos (hpos e)).ne'
      have heq : profileClr P η r⁻¹ (bondDiff g (φ t) e) (kr t e) =
          -(profileMobility P η (kr t e)) * (profileCostSlope P r (kr t e) -
            Real.cos (bondDiff g (φ t) e)) := by
        unfold profileClr profileMobility profileCostSlope
        field_simp [hr, hRne]; ring
      rwa [heq] at h
    have hU : ∀ e, HasDerivAt (profileCost P r) (profileCostSlope P r (kr t e)) (kr t e) :=
      fun e => profileCost_hasDerivAt P r (kr t e) (hpos e)
    have hjd := (joint_dissipation g φ kr (profileCost P r) (profileCostSlope P r)
      (profileMobility P η) t hφ' hk' hU).neg
    have hfun : (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) -
        ∑ e, profileCost P r (k s e)) =
        fun s => -(JointCoherenceAscent.energy g (φ s) (kr s) + ∑ e, profileCost P r (kr s e)) := by
      funext s
      rw [energy_unit_eq_bondEnergy]
      ring
    have hderiv_eq :
        -( -(∑ i, phaseGrad g (φ t) (kr t) i ^ 2) -
          ∑ e, profileMobility P η (kr t e) *
            (profileCostSlope P r (kr t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) =
        ∑ i, Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i ^ 2 +
          ∑ e, profileMobility P η (k t e) *
            (profileCostSlope P r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 := by
      have hsq : ∑ i, phaseGrad g (φ t) (kr t) i ^ 2 =
          ∑ i, Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i ^ 2 := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [phaseDrift_unit_eq_neg_phaseGrad, neg_sq]
      rw [← hsq]; ring
    have hmain : HasDerivAt
        (fun s => -(Spine.energy (bondCoupling g (k s)) (unitState (φ s))) -
          ∑ e, profileCost P r (k s e))
        (∑ i, Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i ^ 2 +
          ∑ e, profileMobility P η (k t e) *
            (profileCostSlope P r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t := by
      rw [hfun, ← hderiv_eq]
      exact hjd
    refine ⟨hmain, ?_⟩
    rw [hmain.deriv]
    have h1 : 0 ≤ ∑ i, Spine.phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i ^ 2 :=
      Finset.sum_nonneg fun i _ => sq_nonneg _
    have h2 : 0 ≤ ∑ e, profileMobility P η (k t e) *
        (profileCostSlope P r (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2 :=
      Finset.sum_nonneg fun e _ =>
        mul_nonneg (mul_nonneg hη (P.pos_on_pos (hpos e)).le) (sq_nonneg _)
    linarith
  · intro P hP
    have htraj_r0 : profileBondTraj r0Profile = clrBondTraj := by
      funext η lam Δφ n k
      induction n generalizing k with
      | zero => rfl
      | succ m ih => exact ih _
    have hescape :
        0 < arbReal (bondGate (1 / 10) (profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ 0 1 (1 / 10))) (-41) 40 := by
      have hR_gt : (48 / 1000 : ℝ) < P.R (1 / 10) := by
        rcases hP with rfl | rfl
        · have h := r0_ge_twelve_twentyfifths (k := 1 / 10) (by norm_num) (by norm_num)
          show (48 / 1000 : ℝ) < R0 (1 / 10)
          linarith
        · show (48 / 1000 : ℝ) < R_gww (1 / 10); unfold R_gww; norm_num
      have hk1_eq : profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ 0 1 (1 / 10) =
          (4 / 5 : ℝ) * (1 / 10) + (1 / 2 : ℝ) * P.R (1 / 10) := by
        simp only [profileBondTraj, profileBondStep, profileClr, Real.cos_zero]; ring
      set k₁ := profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ 0 1 (1 / 10)
      have hk1_gt : (104 / 1000 : ℝ) < k₁ := by linarith
      have hden : 0 < k₁ + 1 / 10 := by linarith
      unfold arbReal bondGate
      have hrew : (1 - k₁ / (k₁ + 1 / 10)) * (-41) + k₁ / (k₁ + 1 / 10) * 40 =
          ((1 / 10 : ℝ) * (-41) + k₁ * 40) / (k₁ + 1 / 10) := by
        field_simp [hden.ne']; ring
      rw [hrew]
      exact div_pos (by linarith) hden
    have hfroz :
        arbReal (bondGate (1 / 10) (profileBondTraj P 0 (5 : ℝ)⁻¹ 0 1 (1 / 10))) (-41) 40 = -1 / 2 := by
      simp only [profileBondTraj, profileBondStep, profileClr, arbReal, bondGate]; norm_num
    refine ⟨htraj_r0, ⟨hescape, hfroz⟩, ?_⟩
    intro k₀ κ p l hk₀ hκ
    have hC_le : P.C ≤ 2 / 3 := by rcases hP with rfl | rfl <;> norm_num [r0Profile, gwwProfile]
    have hgeom : ∀ n : ℕ,
        0 < profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀ ∧
        profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀ ≤ (4 / 5 : ℝ) ^ n * k₀ := by
      intro n
      induction n with
      | zero => simp only [profileBondTraj, pow_zero, one_mul]; exact ⟨hk₀, le_rfl⟩
      | succ m ih =>
          rw [profileBondTraj_succ]
          set km := profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi m k₀
          obtain ⟨hkm_pos, hkm_le⟩ := ih
          have hR_pos : 0 < P.R km := P.pos_on_pos hkm_pos
          have hR_le : P.R km ≤ (2 / 3 : ℝ) * km := le_trans (P.le_linear hkm_pos.le) (by nlinarith)
          have hstep : profileBondStep P (1 / 2) (5 : ℝ)⁻¹ Real.pi km =
              (4 / 5 : ℝ) * km - (1 / 2 : ℝ) * P.R km := by
            unfold profileBondStep profileClr; rw [Real.cos_pi]; ring
          rw [hstep]
          refine ⟨by linarith, ?_⟩
          calc
            (4 / 5 : ℝ) * km - (1 / 2 : ℝ) * P.R km ≤ (4 / 5 : ℝ) * km := by linarith
            _ ≤ (4 / 5 : ℝ) * ((4 / 5 : ℝ) ^ m * k₀) := by nlinarith
            _ = (4 / 5 : ℝ) ^ (m + 1) * k₀ := by rw [pow_succ']; ring
    have hw_tendsto : Filter.Tendsto
        (fun n => bondGate κ (profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀))
        Filter.atTop (nhds 0) := by
      have hpow : Filter.Tendsto (fun n : ℕ => (4 / 5 : ℝ) ^ n * (k₀ / κ))
          Filter.atTop (nhds 0) := by
        simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num : (4 / 5 : ℝ) < 1)).mul_const (k₀ / κ)
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hpow ?_ ?_
      · intro n; exact div_nonneg (hgeom n).1.le (by linarith [(hgeom n).1])
      · intro n
        unfold bondGate
        have hd : 0 < profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀ + κ := by linarith [(hgeom n).1]
        have h1 : profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀ /
            (profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀ + κ) ≤
            profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀ / κ := by
          rw [div_le_div_iff₀ hd hκ]; nlinarith [(hgeom n).1]
        have h2 : profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀ / κ ≤
            ((4 / 5 : ℝ) ^ n * k₀) / κ := div_le_div_of_nonneg_right (hgeom n).2 hκ.le
        linarith [show ((4 / 5 : ℝ) ^ n * k₀) / κ = (4 / 5 : ℝ) ^ n * (k₀ / κ) by ring]
    have harb_tendsto : Filter.Tendsto
        (fun n => arbReal (bondGate κ (profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀)) p l)
        Filter.atTop (nhds p) := by
      have h1 : Filter.Tendsto
          (fun n => (1 - bondGate κ (profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀)) * p +
            bondGate κ (profileBondTraj P (1 / 2) (5 : ℝ)⁻¹ Real.pi n k₀) * l)
          Filter.atTop (nhds ((1 - 0) * p + 0 * l)) :=
        ((tendsto_const_nhds.sub hw_tendsto).mul_const p).add (hw_tendsto.mul_const l)
      simpa [arbReal] using h1
    exact ⟨hgeom, harb_tendsto⟩
  · intro P hP η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1
    rcases hP with rfl | rfl
    · have h := profile_recip_theorem r0Profile hr0_low η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1
      exact ⟨h.1, h.2.1, h.2.2.2⟩
    · have h := profile_recip_theorem gwwProfile hgww_low η τ θ₀ k₀ hη0 hη1 hτ0 hτ1 hθ0 hθ1 hk0 hk1
      exact ⟨h.1, h.2.1, h.2.2.2⟩

/-- **Theorem 10 (`r0_concave_uniqueness_vs_rgww_first_order_overhang_separation`,
`root := .rooted`, `spine_law_strict`):**
Explicitly marks the qualitative physical boundary between smooth concave Bessel `R₀` (`Spine.clr`)
and bistable rational `R_gww` (`CLR-BISTABLE-N3`) inside the first-order overhang window
`4148 / 1305 < r_eff < 4`:
1. **Smooth Concave `R₀` (`Spine.clr`) — Strictly Negative Drift on All `0 < r_eff ≤ 4` & Geometric
   Decay at `r_eff = 7/2`:**
   - For EVERY `0 < r_eff ≤ 4`, `0 < η`, and `0 < k`, `Spine.clr η r_eff⁻¹ 0 k < 0` (no positive
     equilibrium exists anywhere in `(0, ∞)`);
   - At the concrete overhang witness `r_eff = 7/2` (`λ = 2/7`, `η = 1/2`, `cos Δφ = 1`), EVERY
     positive seed `k₀ > 0` (including `k₀ = 4/5`) dissolves geometrically to `0` at rate
     `0 < k_n ≤ (27 / 28)^n * k₀ → 0`.
2. **Bistable Rational `R_gww` — Seed-Dependent Dichotomy & Interior Equilibrium at the Exact Same
   `r_eff = 7/2 ∈ (4148 / 1305, 4)`:**
   - **Small-seed decay (`0 < k₀ ≤ 1/10`):** `0 < k_n ≤ (277 / 280)^n * k₀ → 0` (local stability of `0`);
   - **Large-seed permanent retention (`∀ k₀ ≥ 4/5`):** `4/5 ≤ k_n` for ALL `n : ℕ` (never dissolves
     to `0`), and there exists an interior positive equilibrium `k* ∈ (4/5, 7/4)` with
     `profileClr gwwProfile (1/2) (2/7) 0 k* = 0` (attraction to `k*` and parameter-sweep hysteresis
     loops across `r_eff` are NOT proved here);
   - **Exact Turán Chord-Slope Separation:** `∀ k > 0, Bessel.R0 k / k < 1 / 2`, whereas
     `R_gww (4 / 5) / (4 / 5) = 1305 / 2074 > 1 / 2` (and `4148 / 1305 < 7 / 2 < 4`). -/
theorem r0_concave_uniqueness_vs_rgww_first_order_overhang_separation :
    (∀ η r_eff k : ℝ, 0 < η → 0 < r_eff → r_eff ≤ 4 → 0 < k →
      Spine.clr η r_eff⁻¹ 0 k < 0 ∧
      Bessel.R0 k / k < 1 / 2 ∧
      (1 / 2 : ℝ) < R_gww (4 / 5) / (4 / 5) ∧
      R_gww (4 / 5) / (4 / 5) = 1305 / 2074) ∧
    (∀ k₀ : ℝ, 0 < k₀ →
      ((4148 / 1305 : ℝ) < 7 / 2 ∧ (7 / 2 : ℝ) < 4) ∧
      (∀ n : ℕ, 0 < clrBondTraj (1 / 2) (2 / 7) 0 n k₀ ∧
        clrBondTraj (1 / 2) (2 / 7) 0 n k₀ ≤ (27 / 28 : ℝ) ^ n * k₀) ∧
      Filter.Tendsto (fun n => clrBondTraj (1 / 2) (2 / 7) 0 n k₀) Filter.atTop (nhds 0) ∧
      (k₀ ≤ 1 / 10 →
        (∀ n : ℕ, 0 < profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀ ∧
          profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀ ≤ (277 / 280 : ℝ) ^ n * k₀) ∧
        Filter.Tendsto (fun n => profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀)
          Filter.atTop (nhds 0)) ∧
      (4 / 5 ≤ k₀ → ∀ n : ℕ,
        (4 / 5 : ℝ) ≤ profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀) ∧
      (∃ kStar ∈ Set.Ioo (4 / 5 : ℝ) (7 / 4),
        profileClr gwwProfile (1 / 2) (2 / 7) 0 kStar = 0)) := by
  refine ⟨?_, ?_⟩
  · intro η r_eff k hη hr0 hr4 hk
    have hlt : R0 k < k / 2 := SettledLattice.R0_lt_half hk
    have hdiv : k / 2 ≤ 2 * r_eff⁻¹ * k := by
      have h1 : (1 / 2 : ℝ) ≤ 2 * r_eff⁻¹ := by
        rw [show 2 * r_eff⁻¹ = 2 / r_eff by ring, div_le_div_iff₀ (by norm_num) hr0]; linarith
      nlinarith only [h1, hk]
    have hclr_neg : Spine.clr η r_eff⁻¹ 0 k < 0 := by
      unfold Spine.clr; rw [Real.cos_zero, mul_one]
      exact mul_neg_of_pos_of_neg hη (by linarith)
    have hchord : R0 k / k < 1 / 2 := by rw [div_lt_iff₀ hk]; linarith
    have hover : (1 / 2 : ℝ) < R_gww (4 / 5) / (4 / 5) := by
      rw [R_gww_turan_overhang.1]; exact R_gww_turan_overhang.2.1
    exact ⟨hclr_neg, hchord, hover, R_gww_turan_overhang.1⟩
  · intro k₀ hk₀
    have hgeom_r0 : ∀ n : ℕ, 0 < clrBondTraj (1 / 2) (2 / 7) 0 n k₀ ∧
        clrBondTraj (1 / 2) (2 / 7) 0 n k₀ ≤ (27 / 28 : ℝ) ^ n * k₀ := by
      intro n
      induction n with
      | zero => simp only [clrBondTraj, pow_zero, one_mul]; exact ⟨hk₀, le_rfl⟩
      | succ m ih =>
          rw [clrBondTraj_succ_local]
          set km := clrBondTraj (1 / 2) (2 / 7) 0 m k₀
          obtain ⟨hkm_pos, hkm_le⟩ := ih
          have hR_pos : 0 < R0 km := div_pos (I1_pos km hkm_pos) (I0_pos km)
          have hR_lt : R0 km < km / 2 := SettledLattice.R0_lt_half hkm_pos
          have hstep : clrBondStep (1 / 2) (2 / 7) 0 km =
              (5 / 7 : ℝ) * km + (1 / 2 : ℝ) * R0 km := by
            unfold clrBondStep Spine.clr; rw [Real.cos_zero]; ring
          rw [hstep]
          refine ⟨by linarith, ?_⟩
          calc
            (5 / 7 : ℝ) * km + (1 / 2 : ℝ) * R0 km ≤ (27 / 28 : ℝ) * km := by linarith
            _ ≤ (27 / 28 : ℝ) * ((27 / 28 : ℝ) ^ m * k₀) :=
                mul_le_mul_of_nonneg_left hkm_le (by norm_num)
            _ = (27 / 28 : ℝ) ^ (m + 1) * k₀ := by rw [pow_succ']; ring
    have htend_r0 : Filter.Tendsto (fun n => clrBondTraj (1 / 2) (2 / 7) 0 n k₀)
        Filter.atTop (nhds 0) := by
      have hpow : Filter.Tendsto (fun n : ℕ => (27 / 28 : ℝ) ^ n * k₀) Filter.atTop (nhds 0) := by
        simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num : (27 / 28 : ℝ) < 1)).mul_const k₀
      exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hpow
        (fun n => (hgeom_r0 n).1.le) (fun n => (hgeom_r0 n).2)
    have hsmall_gww : k₀ ≤ 1 / 10 →
        (∀ n : ℕ, 0 < profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀ ∧
          profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀ ≤ (277 / 280 : ℝ) ^ n * k₀) ∧
        Filter.Tendsto (fun n => profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀)
          Filter.atTop (nhds 0) := by
      intro hk0_le
      have hgeom : ∀ n : ℕ,
          0 < profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀ ∧
          profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀ ≤ (277 / 280 : ℝ) ^ n * k₀ := by
        intro n
        induction n with
        | zero => simp only [profileBondTraj, pow_zero, one_mul]; exact ⟨hk₀, le_rfl⟩
        | succ m ih =>
            rw [profileBondTraj_succ]
            set km := profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 m k₀
            obtain ⟨hkm_pos, hkm_le⟩ := ih
            have hpow_le : (277 / 280 : ℝ) ^ m ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
            have hkm_small : km ≤ 1 / 10 := by nlinarith only [hkm_le, hpow_le, hk₀, hk0_le]
            have hR_pos : 0 < R_gww km := (R_gww_bounds hkm_pos.le).2.2 hkm_pos
            have hR_upper : R_gww km ≤ (11 / 20 : ℝ) * km := by
              unfold R_gww
              rw [div_le_iff₀ (R_gww_den_pos hkm_pos.le)]
              have hsq : km ^ 2 ≤ 1 / 100 := by nlinarith only [hkm_pos, hkm_small]
              have hcb : 0 ≤ km ^ 3 := pow_nonneg hkm_pos.le 3
              nlinarith only [hkm_pos, hsq, hcb]
            have hstep : profileBondStep gwwProfile (1 / 2) (2 / 7) 0 km =
                (5 / 7 : ℝ) * km + (1 / 2 : ℝ) * R_gww km := by
              unfold profileBondStep profileClr gwwProfile; rw [Real.cos_zero]; ring
            rw [hstep]
            refine ⟨by linarith, ?_⟩
            calc
              (5 / 7 : ℝ) * km + (1 / 2 : ℝ) * R_gww km ≤ (277 / 280 : ℝ) * km := by linarith
              _ ≤ (277 / 280 : ℝ) * ((277 / 280 : ℝ) ^ m * k₀) :=
                  mul_le_mul_of_nonneg_left hkm_le (by norm_num)
              _ = (277 / 280 : ℝ) ^ (m + 1) * k₀ := by rw [pow_succ']; ring
      have htend : Filter.Tendsto (fun n => profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀)
          Filter.atTop (nhds 0) := by
        have hpow : Filter.Tendsto (fun n : ℕ => (277 / 280 : ℝ) ^ n * k₀) Filter.atTop (nhds 0) := by
          simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num : (277 / 280 : ℝ) < 1)).mul_const k₀
        exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hpow
          (fun n => (hgeom n).1.le) (fun n => (hgeom n).2)
      exact ⟨hgeom, htend⟩
    have hlatch_gww : 4 / 5 ≤ k₀ → ∀ n : ℕ,
        (4 / 5 : ℝ) ≤ profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 n k₀ := by
      intro h45 n
      have htraj_eq : ∀ m : ℕ, ∀ x : ℝ,
          profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 m x = clrTrajGww (1 / 2) (7 / 2) 1 x m := by
        intro m
        induction m with
        | zero => intro x; rfl
        | succ d ih =>
            intro x
            rw [profileBondTraj_succ]
            change profileBondStep gwwProfile (1 / 2) (2 / 7) 0
              (profileBondTraj gwwProfile (1 / 2) (2 / 7) 0 d x) =
              clrStepGww (1 / 2) (7 / 2) 1 (clrTrajGww (1 / 2) (7 / 2) 1 x d)
            rw [ih x]
            unfold profileBondStep profileClr gwwProfile clrStepGww
            rw [Real.cos_zero]; ring
      rw [htraj_eq n k₀]
      exact (clrStepGww_latch_ge_four_fifths (η := 1 / 2) (r := 7 / 2) (c := 1)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num)).2.2 k₀ h45 n
    have heq_gww : ∃ kStar ∈ Set.Ioo (4 / 5 : ℝ) (7 / 4),
        profileClr gwwProfile (1 / 2) (2 / 7) 0 kStar = 0 := by
      have hcont : ContinuousOn (fun k : ℝ => profileClr gwwProfile (1 / 2) (2 / 7) 0 k)
          (Set.Icc (4 / 5) (7 / 4)) := by
        unfold profileClr gwwProfile
        dsimp only
        refine continuousOn_const.mul (ContinuousOn.sub ?_ (by fun_prop))
        exact (R_gww_continuousOn.mono fun k hk => by show (0 : ℝ) ≤ k; linarith [hk.1]).mul
          continuousOn_const
      have hpos_lo : 0 < profileClr gwwProfile (1 / 2) (2 / 7) 0 (4 / 5) := by
        unfold profileClr gwwProfile R_gww; rw [Real.cos_zero]; norm_num
      have hneg_hi : profileClr gwwProfile (1 / 2) (2 / 7) 0 (7 / 4) < 0 := by
        unfold profileClr gwwProfile R_gww; rw [Real.cos_zero]; norm_num
      have hmem : (0 : ℝ) ∈ Set.Icc (profileClr gwwProfile (1 / 2) (2 / 7) 0 (7 / 4))
          (profileClr gwwProfile (1 / 2) (2 / 7) 0 (4 / 5)) := ⟨hneg_hi.le, hpos_lo.le⟩
      obtain ⟨kStar, hk_mem, hk_eq⟩ := intermediate_value_Icc' (by norm_num : (4 / 5 : ℝ) ≤ 7 / 4)
        hcont hmem
      refine ⟨kStar, ⟨?_, ?_⟩, hk_eq⟩
      · refine lt_of_le_of_ne hk_mem.1 ?_
        intro h; rw [← h] at hk_eq; linarith
      · refine lt_of_le_of_ne hk_mem.2 ?_
        intro h; rw [h] at hk_eq; linarith
    exact ⟨⟨by norm_num, by norm_num⟩, hgeom_r0, htend_r0, hsmall_gww, hlatch_gww, heq_gww⟩

end Family5

/-! ## Section 7 — Registered `NodeMeta` Entries (1-to-1 with All 10 Public Theorems) -/

def node_flat_pooling_role_swap_obstruction_and_phase_routed_separation : NodeMeta :=
  { decl := ``flat_pooling_role_swap_obstruction_and_phase_routed_separation,
    rung := 0, kind := .proven, root := .mathematics,
    title := "FLAT-POOLING ROLE-SWAP OBSTRUCTION VS. PHASE-INDEXED ROTARY ROUTING: proves exact permutation invariance of flat document Born density flatDocDensity (h ∘ σ) = flatDocDensity h for arbitrary length n and dimension D (all flat-density readouts tie), contrasted with a 2-entity role-swap witness (h₁ = ![e₀, e₁] vs h₂ = ![e₁, e₀]) cleanly separated by phaseRoutedState (π/2) with margin +1 vs -1",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 1); CONTINUOUS_THOUGHT_AND_OSCILLATOR_GAPS_BRIEF.md" }

def node_two_stage_resonant_query_key_retrieval_and_desync_bound : NodeMeta :=
  { decl := ``two_stage_resonant_query_key_retrieval_and_desync_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: rotary inner-product query-key-value oscillator relays across L distractors (L = 0 trivial; concrete two-stage witness has L = 1); softmax normalization and multi-head neural dynamics are outside scope"],
    title := "TWO-STAGE PHASE-LOCKED RESONANT RETRIEVAL & PHASE-DESYNCHRONIZATION FAILURE BOUND: proves single-stage rotary phase cancellation and ℓ₂ ≤ L·ε·M error bound, genuine composed twoStageInductionRelay feeding stage1SuccessorPointer directly into Stage 2 (no t* or qNext supplied) with exact recovery, bounded crosstalk ≤ (L·ε₂ + (L+1)·L·ε₁·B)·M, and concrete L = 1 constant-Stage-2-key witness, plus exact desync loss 1 - cos((β-α)t) = 2 sin²(((β-α)t)/2) with (2/π²)((β-α)t)² lower bound on |(β-α)t| ≤ π and -1 inversion at π",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 1); CONTINUOUS_THOUGHT_AND_OSCILLATOR_GAPS_BRIEF.md; FOLD_RUNTIME.md" }

def node_noncomm_polar_role_filler_binding_and_subspace_recovery : NodeMeta :=
  { decl := ``noncomm_polar_role_filler_binding_and_subspace_recovery,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["SCOPE: orthogonal or bounded-coherence multi-slot polar role subspaces (m = 0 vacuous; concrete witness has m = 2, D = 4 non-commuting polar pair A_subj4, A_obj4)"],
    title := "NON-COMMUTATIVE POLAR ROLE-FILLER BINDING & SUBSPACE UNBINDING: proves exact orthogonal-subspace multi-slot recovery polarUnbind (c k) (R k) (compositeState R v) = v k for arbitrary m, D, bounded-coherence ℓ₂ cross-talk residual bound, and explicit D = 4 non-commuting polar operators (Q_subj4, Q_obj4 ∈ O(4), P_slot4 PSD, A_subj4 * A_obj4 ≠ A_obj4 * A_subj4, orthogonal column ranges, role-swap separation for x ≠ y, exact unbinding)",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 2); HankelRealizationEntanglement.lean" }

def node_zero_shot_relational_transfer_and_living_clr_role_equivariance : NodeMeta :=
  { decl := ``zero_shot_relational_transfer_and_living_clr_role_equivariance,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: O(D) equivariance of multiBondTraj/multiBondArbReadout plus genuine zero-shot transfer via living Spine.clr role-slot bonds (roleBondTraj / roleInferReadout) evaluated unchanged on test entities under exact R ∈ O(D); η = 0 is the explicit frozen baseline"],
    title := "ZERO-SHOT RELATIONAL TRANSFER & LIVING Spine.clr O(D) EQUIVARIANCE: proves O(D) equivariance of multiBondTraj/multiBondArbReadout AND universal O(D) zero-shot score preservation of unchanged training-learned Spine.clr role-slot bonds (roleBondTraj / roleInferReadout), witnessed on D = 6, S = 3 where k_train trained solely on {e₀, e₁, e₂} separates orthogonal unseen entities {e₃, e₄, e₅} with zero test updates (> 1/10 vs 2/25 distractors) while frozen η = 0 ties at 1/10",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 2); LivingLatticeArbitrationAndReciprocalFeedback.lean" }

def node_reafferent_cut_silent_deliberation_external_bond_invariance : NodeMeta :=
  { decl := ``reafferent_cut_silent_deliberation_external_bond_invariance,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: two-compartment discrete Spine.clr dynamics whose external mobility η_ext * ‖reafferentEchoField‖ and angle Complex.arg(reafferentEchoField) are driven causally by ReafferentCut.cutAnswer (no exogenous boolean switch); deterministic noiseless replay"],
    title := "SILENT ENDOGENOUS DELIBERATION EXTERNAL BOND INVARIANCE UNDER ReafferentCut: causally wires ReafferentCut.cutAnswer into external Spine.clr mobility and echo angle via reafferentEchoField, proving exact (1 - cut) scaling and all-horizon (∀ T) external bond invariance at cut = 1 with orthogonal patterns u ⊥ c untouched, plus a 2×1 aligned witness where cut = 1 grows internal k_int(1) > 1/10 while uncut (cut = 0) echo amplitude 1 and phase 0 physically drive k_ext(1) > 1/10",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 3); ReafferentCut.lean; Spine.lean" }

def node_silent_deliberation_escapes_greedy_trap_and_emission_threshold : NodeMeta :=
  { decl := ``silent_deliberation_escapes_greedy_trap_and_emission_threshold,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: single-bond Spine free coherence capital (-Spine.energy - clrCost) driven by discrete Spine.clr (r = 10, η = 1/2, k₀ = 1/10) with prescribed 2-step phase paths and three-way DelibAction (continueSilent | emit | abstain); frozen bonds also flip ranking on terminal phases while living CLR yields strictly higher bond and capital"],
    title := "SILENT DELIBERATION ESCAPES GREEDY TRAP & THREE-WAY HALTING CRITERION: roots singleBondSpineFreeCap to Spine.energy/clrCost, proves 1-step greedy traps A vs 2-step basin B with strictly higher living bond and free capital than frozen η = 0, proves DelibAction (continueSilent | emit | abstain) finite-step stopping N ≤ ⌊(F_max - F 0)/c_think⌋ (emitting under τ_emit ≤ ΔF N), and exhibits a tied-branch abstain witness (¬ shouldEmit)",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 3); SpineCoherenceAscent.lean; JointCoherenceAscent.lean" }

def node_detuned_reciprocal_phase_bond_locking_band_and_dissolution : NodeMeta :=
  { decl := ``detuned_reciprocal_phase_bond_locking_band_and_dissolution,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: 2-oscillator detuned Spine.canonPhaseFlow ↔ Spine.clr continuous thresholds plus discrete loop (λ = 1/10, 0 < η ≤ 1/2, 0 < τ ≤ 1/12, 0 < k₀ ≤ 1/10); supercritical discrete dissolution at Δω = 12 π vs full-period Nyquist aliasing witness at Δω = 24 π proves discrete dissolution requires a sampling non-aliasing condition"],
    title := "NONZERO-DETUNING RECIPROCAL Spine.canonPhaseFlow ↔ Spine.clr THRESHOLDS, LOCKING BAND, DISSOLUTION & ALIASING BOUNDARY: proves exact continuous fixed-bond lock iff |Δω| ≤ 2 k, exact coupled continuous equilibrium law & ceiling |Δω| < 2 k < 1/λ, subcritical discrete lock (0 < Δω ≤ k₀) beating frozen-bond (η = 0) and (for π/4 ≤ θ₀) frozen-phase (τ = 0) controls for n ≥ 2, supercritical half-period dissolution k_n → 0 at Δω = 12 π vs frozen k₀, and full-period Nyquist-aliasing counterexample at Δω = 24 π",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 4); LivingLatticeArbitrationAndReciprocalFeedback.lean; Spine.lean" }

def node_multi_cluster_frequency_band_separation_and_topic_persistence : NodeMeta :=
  { decl := ``multi_cluster_frequency_band_separation_and_topic_persistence,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: non-degenerate (2 ≤ nA, 2 ≤ nB) coupled Spine.canonPhaseFlow + Spine.clr graph at half-period separation ωB - ωA = 12 π (τ = 1/12, η = 1/2, λ = 1/10, k₀ = 1/10) from synchronized initial state, plus clusterTraj 2 2 asymptotic K_X = 0 decoupled-limit capture; finite nonzero cross-bond perturbations and irrational detunings remain open"],
    title := "MULTI-CLUSTER FREQUENCY-BAND SEPARATION & ASYMPTOTIC DECOUPLED CAPTURE: on any (nA + nB)-oscillator coupled Spine.canonPhaseFlow + Spine.clr graph (2 ≤ nA, 2 ≤ nB, ωB - ωA = 12 π), proves distinct synchronized clusters with cross-phase n π, growing intra-bonds > 1/10, and geometrically dissolving positive cross-bonds → 0 vs frozen persistent 1/10 weight and flat ωB = ωA controls, plus exact clusterTraj 2 2 asymptotic K_X = 0 intra-cluster exponential capture",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 4); Spine.lean; FrequencyChannels.lean" }

def node_profile_parametric_clr_ascent_arbitration_and_reciprocal_lock_bridge : NodeMeta :=
  { decl := ``profile_parametric_clr_ascent_arbitration_and_reciprocal_lock_bridge,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: CLRProfile-parametric bridge instantiated by r0Profile (profileClr = Spine.clr) and gwwProfile (profileClr = drift increment; profileBondStep at Δφ = 0 equals clrStepGww at c = 1); covers mobility-weighted Spine ascent, single-bond arbitration escape/dissolution, and zero-detuning discrete reciprocal lock"],
    title := "SMOOTH BESSEL-R₀ ↔ BISTABLE-R_gww COUPLING PROFILE BRIDGE: defines CLRProfile instantiated by r0Profile (Spine.clr) and gwwProfile (drift increment + exact step match to clrStepGww at c = 1), proving verbatim transfer of mobility-weighted joint Spine.energy/phaseDrift free-capital ascent, 1-step habit-trap escape and anti-aligned geometric dissolution to prior p, and all-time (n ≥ 2) two-way reciprocal Spine.canonPhaseFlow ↔ profileClr lock beating both frozen controls",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 5); CrystallizedL2WitnessLattice.lean; LivingLatticeArbitrationAndReciprocalFeedback.lean" }

def node_r0_concave_uniqueness_vs_rgww_first_order_overhang_separation : NodeMeta :=
  { decl := ``r0_concave_uniqueness_vs_rgww_first_order_overhang_separation,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: smooth concave Bessel.R0 (strictly negative drift on all 0 < r_eff ≤ 4; geometric decay proved at r_eff = 7/2) vs bistable R_gww (seed-dependent decay-vs-latch dichotomy plus interior equilibrium existence at r_eff = 7/2; attraction to k* and parameter-sweep hysteresis loops are NOT proved here)"],
    title := "CONCAVE BESSEL-R₀ NEGATIVE DRIFT VS. BISTABLE-R_gww OVERHANG DICHOTOMY: proves Spine.clr (R₀) has strictly negative drift (< 0, zero positive equilibria) for all 0 < r_eff ≤ 4 and dissolves all positive seeds at rate ≤ (27/28)^n at r_eff = 7/2, whereas at r_eff = 7/2 ∈ (4148/1305, 4) bistable R_gww decays small seeds (≤ 1/10) to 0, latches large seeds (≥ 4/5) ≥ 4/5 forever, admits an interior equilibrium k* ∈ (4/5, 7/4), and exceeds 1/2 in chord slope (1305/2074 > 1/2 > R₀(k)/k)",
    paper := "ContinuousThoughtAndOscillatorRoutingLaws.lean (Family 5); CrystallizedL2WitnessLattice.lean; SettledLattice.lean" }

end

end Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
