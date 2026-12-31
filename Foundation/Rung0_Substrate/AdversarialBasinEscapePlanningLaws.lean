/-
Rung 0 (substrate) — ADVERSARIAL BASIN-ESCAPE PLANNING, LIVING RELATIONAL SEPARATION,
NORMALIZED SOFT-RETURN WAVE DUALITY, SELECTIVE DEPTH RISK, AND PARENT NONINTERFERENCE LAWS.

Formalizes the locked §4 Rung-0 proof contract in the parent mother-repository document
`docs/PURE_PHYSICS_PLANNING_BASIN_ESCAPE_AND_OTHELLO_DESIGN.md` (companion `foundation/`
specification: `docs/ADVERSARIAL_BASIN_ESCAPE_PLANNING_LAWS.md`) as three kernel-certified public
Rung-0 theorems (`root := .mathematics` / `standalone_mathematics`, zero conjunction-bundle
piggybacking, directly referencing `Spine.clr`, `TimeAsDepthAndAdaptiveSettling.oscContAmp`,
`ProspectiveBasinCorrelatedSurvivalAndRimStability.networkFreeCap` / `openLawBondStep` /
`reafferentTwoCompartmentProfileTraj`, and `RecursiveCoherenceReturnLaws.avg` / `cellMass` /
`condMean` in their statements, and invoking `JointCoherenceAscent.R0_pos_lt_self` and
`ProspectiveBasinCorrelatedSurvivalAndRimStability.prospective_multibasin_reafferent_dip_and_recovery_ascent`
in their proofs):

  1. `living_relational_separation_and_grade_two_recovery` (§4.1)
  2. `adversarial_wave_duality_valley_and_stopping` (§4.2)
  3. `selective_depth_risk_and_parent_noninterference` (§4.3)

Strictly Rung 0 (zero imports from upper rungs, compiled runtime, or games), zero `sorry`,
zero `admit`, zero `native_decide`, standard Lean axioms `[propext, Classical.choice, Quot.sound]`
only. All observables (game signs, observed learner value, and physical free capital) are kept
explicitly separate.
-/
import Foundation.Rung0_Substrate.BidirectionalPlanningLandscape
import Foundation.Rung0_Substrate.ProspectiveBasinCorrelatedSurvivalAndRimStability
import Foundation.Rung0_Substrate.ContinuousThoughtAndOscillatorRoutingLaws
import Foundation.Rung0_Substrate.TimeAsDepthAndAdaptiveSettling
import Foundation.Rung0_Substrate.JointCoherenceAscentExtensions
import Foundation.Rung0_Substrate.RecursiveCoherenceReturnLaws

set_option linter.unusedVariables.analyzeTactics true

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Rung0.FiniteStepAlternatingCoherenceAscent
open Foundation.Rung0.ProspectiveBasinCorrelatedSurvivalAndRimStability
open Foundation.Rung0.TimeAsDepthAndAdaptiveSettling
open Foundation.Rung0.RecursiveCoherenceReturnLaws
open Foundation.Bessel
open Filter Topology
open scoped BigOperators Matrix

namespace Foundation.Rung0.AdversarialBasinEscapePlanningLaws

noncomputable section

/-! ## Section 0 — Public Definitions Across Targets I–III (§4.1–§4.4) -/

section CoreDefinitions

/-! ### Target I Definitions: Additive Obstruction, Role Channels & Exterior Grade-2 Contraction -/

/-- General two-factor additive model `b + f(x) + g(y)` over arbitrary real unaries `f, g`. -/
def additiveBinary (b : ℝ) (f g : ℝ → ℝ) (x y : ℝ) : ℝ :=
  b + f x + g y

/-- Role-odd channel under simultaneous sign reversal `(x, y) ↦ (-x, -y)`. -/
def IsRoleOdd (F : ℝ → ℝ → ℝ) : Prop :=
  ∀ x y : ℝ, F (-x) (-y) = -F x y

/-- Role-even channel under simultaneous sign reversal `(x, y) ↦ (-x, -y)`. -/
def IsRoleEven (F : ℝ → ℝ → ℝ) : Prop :=
  ∀ x y : ℝ, F (-x) (-y) = F x y

/-- Antisymmetric grade-2 exterior tensor `(a ∧ b)_{ij} = a_i b_j - a_j b_i`. -/
def wedgeMat {D : ℕ} (a b : Fin D → ℝ) (i j : Fin D) : ℝ :=
  a i * b j - a j * b i

/-- Exterior bivector contraction `⟨a ∧ b, e ∧ f⟩ = (1/2) ∑_{i, j} (a ∧ b)_{ij} (e ∧ f)_{ij}`. -/
def bivectorContract {D : ℕ} (a b e f : Fin D → ℝ) : ℝ :=
  (1 / 2 : ℝ) * ∑ i : Fin D, ∑ j : Fin D, wedgeMat a b i j * wedgeMat e f i j

/-- One-sided rectifier `[x]_+ = max 0 x`. -/
def posPart (x : ℝ) : ℝ := max 0 x

/-! ### Target II Definitions: Explicit-Actor Fuel-Indexed Adversarial Trees, Normalized Wave & Flow -/

/-- Explicit actor role stored at every decision node (`own`: `+1` max, `opp`: `-1` min).
Never inferred from tree layer parity so forced passes are represented faithfully. -/
inductive Actor : Type
  | own : Actor
  | opp : Actor
  deriving DecidableEq

/-- Flip actor role (`own ↔ opp`). -/
def Actor.flip : Actor → Actor
  | .own => .opp
  | .opp => .own

/-- Numeric sign of an actor (`own ↦ +1`, `opp ↦ -1`). -/
def Actor.sign : Actor → ℝ
  | .own => 1
  | .opp => -1

/-- Fuel-indexed alternating finite transition tree with explicit actor bit at every interior
node and finite nonempty legal action set `Fin (k + 1)`. -/
inductive AdvTree : ℕ → Type
  | leaf {d : ℕ} (val : ℝ) : AdvTree d
  | node {d : ℕ} (actor : Actor) (k : ℕ) (base : Fin (k + 1) → ℝ)
      (child : Fin (k + 1) → AdvTree d) : AdvTree (d + 1)

/-- Recursive validity of strictly positive normalized base measures bounded below by `pmin`. -/
def ValidBase (pmin : ℝ) : ∀ {d : ℕ}, AdvTree d → Prop
  | _, .leaf _ => True
  | _, .node _ _ base child =>
      (∀ a, 0 < base a) ∧ (∀ a, pmin ≤ base a) ∧ (∑ a, base a = 1) ∧
      ∀ a, ValidBase pmin (child a)

/-- Structural role exchange on fuel-`d` trees: negates every leaf value, flips every explicit
actor bit, and transports children and base measures through an arbitrary per-node action bijection. -/
inductive RoleExchanged : ∀ {d : ℕ}, AdvTree d → AdvTree d → Prop
  | leaf {d : ℕ} (v : ℝ) : RoleExchanged (d := d) (.leaf v) (.leaf (-v))
  | node {d : ℕ} (actor : Actor) (k : ℕ)
      (base base' : Fin (k + 1) → ℝ)
      (child child' : Fin (k + 1) → AdvTree d)
      (π : Fin (k + 1) ≃ Fin (k + 1))
      (hbase : ∀ a, base' (π a) = base a)
      (hchild : ∀ a, RoleExchanged (child a) (child' (π a))) :
      RoleExchanged (.node actor k base child) (.node actor.flip k base' child')

/-- Normalized soft-maximum wave (§4.4): `τ log (∑ p_i exp(x_i / τ))`. -/
def wave {ι : Type} [Fintype ι] (τ : ℝ) (p x : ι → ℝ) : ℝ :=
  τ * Real.log (∑ i, p i * Real.exp (x i / τ))

/-- Exact sharp (`max` / `min`) local backup for explicit actor `actor`. -/
def hardBackup (actor : Actor) {k : ℕ} (q : Fin (k + 1) → ℝ) : ℝ :=
  match actor with
  | .own => Finset.univ.sup' Finset.univ_nonempty q
  | .opp => Finset.univ.inf' Finset.univ_nonempty q

/-- Normalized finite-temperature local backup `W_σ(q) = σ τ log (∑ p_a exp(σ q_a / τ))`. -/
def softBackup (actor : Actor) (τ : ℝ) {k : ℕ} (p q : Fin (k + 1) → ℝ) : ℝ :=
  actor.sign * wave τ p (fun a => actor.sign * q a)

/-- Sharp recursive game-tree value (`hardVal`). -/
def hardVal : ∀ {d : ℕ}, AdvTree d → ℝ
  | _, .leaf v => v
  | _, .node actor _ _ child => hardBackup actor (fun a => hardVal (child a))

/-- Normalized finite-temperature recursive game-tree value (`softVal`). -/
def softVal (τ : ℝ) : ∀ {d : ℕ}, AdvTree d → ℝ
  | _, .leaf v => v
  | _, .node actor _ base child => softBackup actor τ base (fun a => softVal τ (child a))

/-- Set of optimal legal actions for `actor` given child scores `q`. -/
def optActions (actor : Actor) {k : ℕ} (q : Fin (k + 1) → ℝ) : Set (Fin (k + 1)) :=
  { a | ∀ b, actor.sign * q b ≤ actor.sign * q a }

/-- Clamped-drive partition function `Z(t) = ∑_b p_b exp(t σ q_b)` (§2.3 / §4.2). -/
def clampPartition (actor : Actor) {k : ℕ} (p q : Fin (k + 1) → ℝ) (t : ℝ) : ℝ :=
  ∑ b : Fin (k + 1), p b * Real.exp (t * (actor.sign * q b))

/-- Clamped-amplitude normalized oscillator trajectory `u_a(t) = √p_a exp((t/2) σ q_a) / √Z(t)`. -/
def clampAmp (actor : Actor) {k : ℕ} (p q : Fin (k + 1) → ℝ) (t : ℝ) (a : Fin (k + 1)) : ℝ :=
  Real.sqrt (p a) * Real.exp ((t / 2) * (actor.sign * q a)) /
    Real.sqrt (clampPartition actor p q t)

/-- Clamped-amplitude cumulative log-partition `ℓ(t) = log Z(t)`. -/
def clampLogZ (actor : Actor) {k : ℕ} (p q : Fin (k + 1) → ℝ) (t : ℝ) : ℝ :=
  Real.log (clampPartition actor p q t)

/-! ### Target III Definitions: Selective Depth Risk & Inductive Parent-Noninterference Machine -/

/-- Net benefit of depth `D_i = L_0i - L_1i - c_i`. -/
def depthBenefit {ι : Type} (L₀ L₁ c : ι → ℝ) (i : ι) : ℝ :=
  L₀ i - L₁ i - c i

/-- Expected selective-depth risk `R(g) = E[L_0 - g * (L_0 - L_1 - c)]` (`§4.3`). -/
def selRisk {ι : Type} [Fintype ι] (w L₀ L₁ c g : ι → ℝ) : ℝ :=
  avg w fun i => L₀ i - g i * depthBenefit L₀ L₁ c i

/-- Protected parent substrate state: site phases, living bond strengths `K`, and authority epoch. -/
structure ParentState (V E : ℕ) where
  phi : Fin V → ℝ
  K : Fin E → ℝ
  authEpoch : ℕ

/-- Disposable deliberation scratch memory: scratch phases `z`, scratch bonds `k`, root action
preferences `pref`, and active flag. -/
structure ScratchMem (V E A : ℕ) where
  z : Fin V → ℝ
  k : Fin E → ℝ
  pref : Fin A → ℝ
  active : Bool

/-- Opaque legal transition response logged during hypothetical deliberation. -/
structure OpaqueResp where
  stateTok : ℕ
  actTok : ℕ
  nextActor : Actor
  isTerminal : Bool
  terminalSign : Option Int

/-- Full planning state machine: protected parent, disposable scratch, metered dose, and opaque trace. -/
structure PlanMachine (V E A : ℕ) where
  parent : ParentState V E
  scratch : ScratchMem V E A
  dose : ℝ
  trace : List OpaqueResp

/-- Resting clean scratch state synchronized to `parent` with zero preferences and `active = false`. -/
def cleanScratch {V E A : ℕ} (p : ParentState V E) : ScratchMem V E A :=
  { z := p.phi, k := p.K, pref := fun _ => 0, active := false }

/-- Bond-derived root action preference readout from scratch coupling strength `k` against
threshold `7 / 8`: prefers action `0` while `k 0 > 7 / 8` and reverses to action `1` once
living anti-aligned `Spine.clr` relaxation weakens `k 0 < 7 / 8`. -/
def scratchBondPref (k : Fin 1 → ℝ) : Fin 2 → ℝ :=
  ![k 0 - 7 / 8, 7 / 8 - k 0]

/-- Internal deliberation constructors (zero authority to modify `parent`). Note: `adversarialReturn`
evaluates a readout directly on the live scratch state `(st.scratch.z, st.scratch.k)`. -/
inductive InternalOp (V E A : ℕ) : Type
  | birth (cost : ℝ)
  | expansion (resp : OpaqueResp) (z' : Fin V → ℝ) (cost : ℝ)
  | relaxation (z' : Fin V → ℝ) (k' : Fin E → ℝ) (cost : ℝ)
  | adversarialReturn (readout : (Fin V → ℝ) → (Fin E → ℝ) → Fin A → ℝ) (cost : ℝ)
  | hold (cost : ℝ)
  | reject (cost : ℝ)
  | exhaustion (cost : ℝ)
  | discard (cost : ℝ)

/-- External trusted real-world constructors (sole authorized writers to `parent`; authentication
and outcome provenance are interface premises enforced outside this algebraic state machine). -/
inductive ExternalOp (V E : ℕ) : Type
  | realAdmission (phi' : Fin V → ℝ) (K' : Fin E → ℝ) (cost : ℝ)
  | externalCommit (K' : Fin E → ℝ) (cost : ℝ)

/-- Unified 10-constructor planning-machine operation type (`§4.3`). -/
inductive PlanOp (V E A : ℕ) : Type
  | internal (op : InternalOp V E A)
  | external (op : ExternalOp V E)

/-- Dose cost of an internal deliberation step. -/
def InternalOp.cost {V E A : ℕ} : InternalOp V E A → ℝ
  | .birth c => c
  | .expansion _ _ c => c
  | .relaxation _ _ c => c
  | .adversarialReturn _ c => c
  | .hold c => c
  | .reject c => c
  | .exhaustion c => c
  | .discard c => c

/-- Transition function for an internal deliberation step. -/
def stepInternal {V E A : ℕ} (op : InternalOp V E A) (st : PlanMachine V E A) :
    PlanMachine V E A :=
  match op with
  | .birth c =>
      { st with
        scratch := { z := st.parent.phi, k := st.parent.K, pref := st.scratch.pref, active := true }
        dose := st.dose + c }
  | .expansion resp z' c =>
      { st with
        scratch := { st.scratch with z := z' }
        dose := st.dose + c
        trace := st.trace ++ [resp] }
  | .relaxation z' k' c =>
      { st with
        scratch := { st.scratch with z := z', k := k' }
        dose := st.dose + c }
  | .adversarialReturn readout c =>
      { st with
        scratch := { st.scratch with pref := readout st.scratch.z st.scratch.k }
        dose := st.dose + c }
  | .hold c =>
      { st with dose := st.dose + c }
  | .reject c =>
      { st with dose := st.dose + c }
  | .exhaustion c =>
      { st with
        scratch := { st.scratch with active := false }
        dose := st.dose + c }
  | .discard c =>
      { st with
        scratch := cleanScratch st.parent
        dose := st.dose + c
        trace := [] }

/-- Transition function for an external authenticated real-world event. -/
def stepExternal {V E A : ℕ} (op : ExternalOp V E) (st : PlanMachine V E A) :
    PlanMachine V E A :=
  match op with
  | .realAdmission phi' K' c =>
      let p' : ParentState V E := { phi := phi', K := K', authEpoch := st.parent.authEpoch + 1 }
      { st with parent := p', scratch := cleanScratch p', dose := st.dose + c, trace := [] }
  | .externalCommit K' c =>
      let p' : ParentState V E := { st.parent with K := K', authEpoch := st.parent.authEpoch + 1 }
      { st with parent := p', scratch := cleanScratch p', dose := st.dose + c, trace := [] }

/-- Unified transition function across all 10 constructors. -/
def stepPlan {V E A : ℕ} : PlanOp V E A → PlanMachine V E A → PlanMachine V E A
  | .internal op, st => stepInternal op st
  | .external op, st => stepExternal op st

/-- Execute a finite list of internal deliberation steps left-to-right. -/
def runInternal {V E A : ℕ} : List (InternalOp V E A) → PlanMachine V E A → PlanMachine V E A
  | [], st => st
  | op :: rest, st => runInternal rest (stepInternal op st)

/-- Explicit illegal feedback violation leaking scratch bond strengths directly into `parent.K`. -/
def illegalFeedbackStep {V E A : ℕ} (k_leak : Fin E → ℝ) (cost : ℝ) (st : PlanMachine V E A) :
    PlanMachine V E A :=
  { st with
    parent := { st.parent with K := k_leak }
    dose := st.dose + cost }

end CoreDefinitions

/-! ## Section 1 — Private Helpers & Target I (`living_relational_separation_and_grade_two_recovery`) -/

section Target1

private lemma bivectorContract_eq_det {D : ℕ} (a b e f : Fin D → ℝ) :
    bivectorContract a b e f = dotProduct a e * dotProduct b f - dotProduct a f * dotProduct b e := by
  unfold bivectorContract wedgeMat dotProduct
  have h1 : (∑ i : Fin D, ∑ j : Fin D, (a i * b j - a j * b i) * (e i * f j - e j * f i)) =
      (∑ i : Fin D, ∑ j : Fin D, a i * e i * (b j * f j)) -
      (∑ i : Fin D, ∑ j : Fin D, a i * f i * (b j * e j)) -
      (∑ i : Fin D, ∑ j : Fin D, b i * e i * (a j * f j)) +
      (∑ i : Fin D, ∑ j : Fin D, b i * f i * (a j * e j)) := by
    simp only [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    ring
  have hfac : ∀ u v : Fin D → ℝ,
      (∑ i : Fin D, ∑ j : Fin D, u i * v j) = (∑ i : Fin D, u i) * (∑ j : Fin D, v j) := by
    intro u v
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
  rw [h1, hfac (fun i => a i * e i) (fun j => b j * f j),
    hfac (fun i => a i * f i) (fun j => b j * e j),
    hfac (fun i => b i * e i) (fun j => a j * f j),
    hfac (fun i => b i * f i) (fun j => a j * e j)]
  ring

private lemma dotProduct_orth_mulVec {D : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ)
    (hQ : Qᵀ * Q = 1) (u v : Fin D → ℝ) :
    dotProduct (Q *ᵥ u) (Q *ᵥ v) = dotProduct u v := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hQ, Matrix.one_mulVec]

private lemma bivectorContract_orth_invar {D : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ)
    (hQ : Qᵀ * Q = 1) (a b e f : Fin D → ℝ) :
    bivectorContract (Q *ᵥ a) (Q *ᵥ b) (Q *ᵥ e) (Q *ᵥ f) = bivectorContract a b e f := by
  rw [bivectorContract_eq_det, bivectorContract_eq_det,
    dotProduct_orth_mulVec Q hQ a e, dotProduct_orth_mulVec Q hQ b f,
    dotProduct_orth_mulVec Q hQ a f, dotProduct_orth_mulVec Q hQ b e]

private lemma bivectorContract_swap_left {D : ℕ} (a b e f : Fin D → ℝ) :
    bivectorContract b a e f = -bivectorContract a b e f := by
  rw [bivectorContract_eq_det, bivectorContract_eq_det]; ring

private lemma bivectorContract_collinear {D : ℕ} (a e f : Fin D → ℝ) (c : ℝ) :
    bivectorContract a (c • a) e f = 0 := by
  rw [bivectorContract_eq_det, smul_dotProduct, smul_dotProduct]
  simp only [smul_eq_mul]; ring

private lemma posPart_sub_neg (z : ℝ) : posPart z - posPart (-z) = z := by
  unfold posPart
  rcases le_total 0 z with hz | hz
  · rw [max_eq_right hz, max_eq_left (by linarith)]; ring
  · rw [max_eq_left hz, max_eq_right (by linarith)]; ring

/-- **Target I (`living_relational_separation_and_grade_two_recovery`, §4.1, `.mathematics`):**
Establishes the exact additive relational obstruction on binary factors, independent role-odd and
role-even channels, exterior grade-2 bivector contraction and full $O(D)$ invariance (including
reflections $\det = -1$), one-sided rectifier collinear/orientation-swap failures with exact
two-orientation signed recovery, and the concrete living `Spine.clr` witness (with explicit
frozen-rate and identical-exposure negative controls):
1. **Additive Obstruction & Strictly Monotone Calibration:** Over all real unaries `f, g : ℝ → ℝ`,
   intercept `b`, and arbitrary pairs `(x₁, x₂, y₁, y₂)`, `additiveBinary` has identically zero mixed
   finite difference; consequently no additive model separates XOR strictly (nor with margin `δ > 0`)
   in either orientation, and the obstruction survives arbitrary strictly increasing calibration `φ`.
2. **Independent Role-Odd & Role-Even Channels:** Every function decomposes uniquely into role-odd +
   role-even channels (`F(-x, -y) = ∓ F(x, y)`), `F(s) - F(-s)` isolates `2 F_odd` while annihilating
   `F_even`, role-odd and role-even channels are orthogonal under role-symmetric weights, and concrete
   witnesses `ψ_odd(x, y) = x (2 y² - 1)` vs. `ψ_even(x, y) = x y` on `{-1, 0, 1}²` (and `x` vs. `xy`
   on `{-1, 1}²`) are linearly independent.
3. **Exterior Grade-2 Bivector Contraction, $O(D)$ Invariance & Rectifier Recovery:** Proves
   `bivectorContract a b e f = (a·e)(b·f) - (a·f)(b·e)`, invariance under arbitrary orthogonal
   matrices `Qᵀ Q = 1` (with explicit `Fin 2` reflection `det Q = -1`), orthonormal factorization
   `bivectorContract (x•e) (y•f) e f = x * y`, collinear zero-wedge failure, orientation-swap
   failure for one-sided `posPart`, and exact signed recovery `posPart(a∧b) - posPart(b∧a) = a∧b`.
4. **Living `Spine.clr` Witness (`JointCoherenceAscent.R0_pos_lt_self`) & Negative Controls:**
   With unit seeds, `η = 1/4, λ = 1/4`, `p = 1 + clr(1/4, 1/4, 0, 1)` and `m = 1 + clr(1/4, 1/4, π, 1)`:
   `0 < m < 1`, `0 < p`, `p - m = R₀(1)/2 > 0`, the grade-2 score `-(p - m)xy` separates XOR with
   exact margin `R₀(1)/2` at threshold `0`, while `η = 0` and identical-exposure (`cos θ₁ = cos θ₂`)
   banks both give zero living contrast and an identically zero induced grade-2 score. -/
theorem living_relational_separation_and_grade_two_recovery :
    -- (1) Zero mixed finite difference, XOR impossibility, & preservation under strictly increasing calibration
    ((∀ (b : ℝ) (f g : ℝ → ℝ) (x₁ x₂ y₁ y₂ : ℝ),
        additiveBinary b f g x₁ y₁ + additiveBinary b f g x₂ y₂ -
          (additiveBinary b f g x₁ y₂ + additiveBinary b f g x₂ y₁) = 0) ∧
     (∀ (b θ : ℝ) (f g : ℝ → ℝ),
        ¬ (θ < additiveBinary b f g 1 (-1) ∧ θ < additiveBinary b f g (-1) 1 ∧
           additiveBinary b f g 1 1 < θ ∧ additiveBinary b f g (-1) (-1) < θ) ∧
        ¬ (θ < additiveBinary b f g 1 1 ∧ θ < additiveBinary b f g (-1) (-1) ∧
           additiveBinary b f g 1 (-1) < θ ∧ additiveBinary b f g (-1) 1 < θ) ∧
        ∀ (δ : ℝ), 0 < δ →
          ¬ (θ + δ ≤ additiveBinary b f g 1 (-1) ∧ θ + δ ≤ additiveBinary b f g (-1) 1 ∧
             additiveBinary b f g 1 1 ≤ θ - δ ∧ additiveBinary b f g (-1) (-1) ≤ θ - δ) ∧
          ¬ (θ + δ ≤ additiveBinary b f g 1 1 ∧ θ + δ ≤ additiveBinary b f g (-1) (-1) ∧
             additiveBinary b f g 1 (-1) ≤ θ - δ ∧ additiveBinary b f g (-1) 1 ≤ θ - δ)) ∧
     (∀ (b θ : ℝ) (f g φ : ℝ → ℝ), StrictMono φ →
        ¬ (θ < φ (additiveBinary b f g 1 (-1)) ∧ θ < φ (additiveBinary b f g (-1) 1) ∧
           φ (additiveBinary b f g 1 1) < θ ∧ φ (additiveBinary b f g (-1) (-1)) < θ) ∧
        ¬ (θ < φ (additiveBinary b f g 1 1) ∧ θ < φ (additiveBinary b f g (-1) (-1)) ∧
           φ (additiveBinary b f g 1 (-1)) < θ ∧ φ (additiveBinary b f g (-1) 1) < θ) ∧
        ∀ (δ : ℝ), 0 < δ →
          ¬ (θ + δ ≤ φ (additiveBinary b f g 1 (-1)) ∧ θ + δ ≤ φ (additiveBinary b f g (-1) 1) ∧
             φ (additiveBinary b f g 1 1) ≤ θ - δ ∧ φ (additiveBinary b f g (-1) (-1)) ≤ θ - δ) ∧
          ¬ (θ + δ ≤ φ (additiveBinary b f g 1 1) ∧ θ + δ ≤ φ (additiveBinary b f g (-1) (-1)) ∧
             φ (additiveBinary b f g 1 (-1)) ≤ θ - δ ∧ φ (additiveBinary b f g (-1) 1) ≤ θ - δ))) ∧
    -- (2) Independent role-odd & role-even channels, unique odd/even decomposition & orthogonality
    ((∀ (F : ℝ → ℝ → ℝ),
        let F_odd : ℝ → ℝ → ℝ := fun x y => (F x y - F (-x) (-y)) / 2
        let F_even : ℝ → ℝ → ℝ := fun x y => (F x y + F (-x) (-y)) / 2
        IsRoleOdd F_odd ∧ IsRoleEven F_even ∧ (∀ x y, F x y = F_odd x y + F_even x y) ∧
        (∀ G_odd G_even : ℝ → ℝ → ℝ,
          IsRoleOdd G_odd → IsRoleEven G_even → (∀ x y, F x y = G_odd x y + G_even x y) →
          G_odd = F_odd ∧ G_even = F_even) ∧
        (∀ x y, F x y - F (-x) (-y) = 2 * F_odd x y) ∧
        (∀ x y, F_even x y - F_even (-x) (-y) = 0)) ∧
     (∀ (w F_odd F_even : ℝ → ℝ → ℝ) (S : Finset ℝ),
        (∀ x ∈ S, -x ∈ S) → (∀ x y, w (-x) (-y) = w x y) →
        IsRoleOdd F_odd → IsRoleEven F_even →
        ∑ x ∈ S, ∑ y ∈ S, w x y * F_odd x y * F_even x y = 0) ∧
     (let ψ_odd : ℝ → ℝ → ℝ := fun x y => x * (2 * y ^ 2 - 1)
      let ψ_even : ℝ → ℝ → ℝ := fun x y => x * y
      IsRoleOdd ψ_odd ∧ IsRoleEven ψ_even ∧
      (∀ α β : ℝ,
        (∀ x ∈ ({-1, 0, 1} : Finset ℝ), ∀ y ∈ ({-1, 0, 1} : Finset ℝ),
          α * ψ_odd x y + β * ψ_even x y = 0) → α = 0 ∧ β = 0) ∧
      (∀ α β : ℝ,
        (∀ x ∈ ({-1, 1} : Finset ℝ), ∀ y ∈ ({-1, 1} : Finset ℝ),
          α * x + β * (x * y) = 0) → α = 0 ∧ β = 0))) ∧
    -- (3) Exterior bivector contraction identity, full O(D) invariance (incl. reflection), & rectifier failures/recovery
    ((∀ {D : ℕ} (a b e f : Fin D → ℝ),
        bivectorContract a b e f = dotProduct a e * dotProduct b f - dotProduct a f * dotProduct b e ∧
        bivectorContract b a e f = -bivectorContract a b e f ∧
        (∀ c : ℝ, bivectorContract a (c • a) e f = 0 ∧ posPart (bivectorContract a (c • a) e f) = 0) ∧
        posPart (bivectorContract a b e f) - posPart (bivectorContract b a e f) =
          bivectorContract a b e f) ∧
     (∀ {D : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ) (a b e f : Fin D → ℝ),
        Qᵀ * Q = 1 →
        bivectorContract (Q *ᵥ a) (Q *ᵥ b) (Q *ᵥ e) (Q *ᵥ f) = bivectorContract a b e f) ∧
     (let Q_ref : Matrix (Fin 2) (Fin 2) ℝ := ![![-1, 0], ![0, 1]]
      let e0 : Fin 2 → ℝ := ![1, 0]
      let e1 : Fin 2 → ℝ := ![0, 1]
      Q_refᵀ * Q_ref = 1 ∧ Matrix.det Q_ref = -1 ∧
      (∀ a b : Fin 2 → ℝ,
        bivectorContract (Q_ref *ᵥ a) (Q_ref *ᵥ b) (Q_ref *ᵥ e0) (Q_ref *ᵥ e1) =
          bivectorContract a b e0 e1) ∧
      -- Orthonormal independent-channel factorization & one-sided rectifier orientation-swap failure
      (∀ x y : ℝ, bivectorContract (x • e0) (y • e1) e0 e1 = x * y) ∧
      bivectorContract ((1 : ℝ) • e0) ((-(1 : ℝ)) • e1) e0 e1 = -1 ∧
      posPart (bivectorContract ((1 : ℝ) • e0) ((-(1 : ℝ)) • e1) e0 e1) = 0 ∧
      posPart (bivectorContract ((-(1 : ℝ)) • e1) ((1 : ℝ) • e0) e0 e1) = 1)) ∧
    -- (4) Concrete living Spine.clr witness (η = 1/4, λ = 1/4) + frozen-rate & identical-exposure negative controls
    (let p : ℝ := 1 + Spine.clr (1 / 4) (1 / 4) 0 1
     let m : ℝ := 1 + Spine.clr (1 / 4) (1 / 4) Real.pi 1
     let e0 : Fin 2 → ℝ := ![1, 0]
     let e1 : Fin 2 → ℝ := ![0, 1]
     let score : ℝ → ℝ → ℝ := fun x y => -(p - m) * bivectorContract (x • e0) (y • e1) e0 e1
     let p_frozen : ℝ := 1 + Spine.clr 0 (1 / 4) 0 1
     let m_frozen : ℝ := 1 + Spine.clr 0 (1 / 4) Real.pi 1
     let score_frozen : ℝ → ℝ → ℝ := fun x y => -(p_frozen - m_frozen) * bivectorContract (x • e0) (y • e1) e0 e1
     0 < m ∧ m < 1 ∧ 0 < p ∧
     p - m = Foundation.Bessel.R0 1 / 2 ∧
     0 < p - m ∧
     (∀ x y : ℝ, score x y = -(p - m) * (x * y)) ∧
     score 1 (-1) = Foundation.Bessel.R0 1 / 2 ∧
     score (-1) 1 = Foundation.Bessel.R0 1 / 2 ∧
     score 1 1 = -(Foundation.Bessel.R0 1 / 2) ∧
     score (-1) (-1) = -(Foundation.Bessel.R0 1 / 2) ∧
     p_frozen - m_frozen = 0 ∧
     (∀ x y : ℝ, score_frozen x y = 0) ∧
     (∀ θ₁ θ₂ : ℝ, Real.cos θ₁ = Real.cos θ₂ →
       let p_same : ℝ := 1 + Spine.clr (1 / 4) (1 / 4) θ₁ 1
       let m_same : ℝ := 1 + Spine.clr (1 / 4) (1 / 4) θ₂ 1
       p_same - m_same = 0 ∧
       ∀ x y : ℝ, -(p_same - m_same) * bivectorContract (x • e0) (y • e1) e0 e1 = 0)) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ?_⟩
  · -- (1a) Zero mixed finite difference
    intro b f g x₁ x₂ y₁ y₂
    unfold additiveBinary; ring
  · -- (1b) XOR impossibility for additiveBinary
    intro b θ f g
    have hbal : additiveBinary b f g 1 1 + additiveBinary b f g (-1) (-1) =
        additiveBinary b f g 1 (-1) + additiveBinary b f g (-1) 1 := by
      unfold additiveBinary; ring
    refine ⟨?_, ?_, fun δ hδ => ⟨?_, ?_⟩⟩
    · rintro ⟨h1, h2, h3, h4⟩; linarith
    · rintro ⟨h1, h2, h3, h4⟩; linarith
    · rintro ⟨h1, h2, h3, h4⟩; linarith
    · rintro ⟨h1, h2, h3, h4⟩; linarith
  · -- (1c) Preservation under strictly increasing calibration
    intro b θ f g φ hφ
    have hbal : additiveBinary b f g 1 1 + additiveBinary b f g (-1) (-1) =
        additiveBinary b f g 1 (-1) + additiveBinary b f g (-1) 1 := by
      unfold additiveBinary; ring
    have hlt_of_φ : ∀ u v : ℝ, φ u < φ v → u < v := fun u v h => hφ.lt_iff_lt.mp h
    refine ⟨?_, ?_, fun δ hδ => ⟨?_, ?_⟩⟩
    · rintro ⟨h1, h2, h3, h4⟩
      have hlt1 := hlt_of_φ _ _ (lt_trans h3 h1)
      have hlt2 := hlt_of_φ _ _ (lt_trans h4 h2)
      linarith
    · rintro ⟨h1, h2, h3, h4⟩
      have hlt1 := hlt_of_φ _ _ (lt_trans h3 h1)
      have hlt2 := hlt_of_φ _ _ (lt_trans h4 h2)
      linarith
    · rintro ⟨h1, h2, h3, h4⟩
      have hlt1 := hlt_of_φ _ _ (by linarith : φ (additiveBinary b f g 1 1) < φ (additiveBinary b f g 1 (-1)))
      have hlt2 := hlt_of_φ _ _ (by linarith : φ (additiveBinary b f g (-1) (-1)) < φ (additiveBinary b f g (-1) 1))
      linarith
    · rintro ⟨h1, h2, h3, h4⟩
      have hlt1 := hlt_of_φ _ _ (by linarith : φ (additiveBinary b f g 1 (-1)) < φ (additiveBinary b f g 1 1))
      have hlt2 := hlt_of_φ _ _ (by linarith : φ (additiveBinary b f g (-1) 1) < φ (additiveBinary b f g (-1) (-1)))
      linarith
  · -- (2a) Unique odd/even decomposition & role-odd isolation
    intro F
    dsimp only
    refine ⟨fun x y => ?_, fun x y => ?_, fun x y => ?_, ?_, fun x y => ?_, fun x y => ?_⟩
    · simp only [neg_neg]; ring
    · simp only [neg_neg]; ring
    · ring
    · intro G_odd G_even hGo hGe hsum
      constructor
      · funext x y
        have h1 := hsum x y
        have h2 := hsum (-x) (-y)
        rw [hGo x y, hGe x y] at h2
        linarith
      · funext x y
        have h1 := hsum x y
        have h2 := hsum (-x) (-y)
        rw [hGo x y, hGe x y] at h2
        linarith
    · ring
    · simp only [neg_neg]; ring
  · -- (2b) Exact orthogonality of role-odd & role-even channels under role-symmetric weights
    intro w F_odd F_even S hS hw hodd heven
    let negE : ℝ ↪ ℝ := ⟨Neg.neg, neg_injective⟩
    have hSneg : S.map negE = S := by
      ext x
      simp only [Finset.mem_map, negE, Function.Embedding.coeFn_mk]
      constructor
      · rintro ⟨y, hy, rfl⟩; exact hS y hy
      · intro hx; exact ⟨-x, hS x hx, neg_neg x⟩
    have hinner : ∀ x : ℝ, (∑ y ∈ S, w (-x) y * F_odd (-x) y * F_even (-x) y) =
        -(∑ y ∈ S, w x y * F_odd x y * F_even x y) := by
      intro x
      conv_lhs => rw [← hSneg]
      rw [Finset.sum_map, ← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun y _ => ?_
      simp only [negE, Function.Embedding.coeFn_mk]
      rw [hw x y, hodd x y, heven x y]; ring
    have hneg_eq : (∑ x ∈ S, ∑ y ∈ S, w x y * F_odd x y * F_even x y) =
        -(∑ x ∈ S, ∑ y ∈ S, w x y * F_odd x y * F_even x y) := by
      calc (∑ x ∈ S, ∑ y ∈ S, w x y * F_odd x y * F_even x y)
          = ∑ x ∈ S.map negE, ∑ y ∈ S, w x y * F_odd x y * F_even x y := by rw [hSneg]
        _ = ∑ x ∈ S, ∑ y ∈ S, w (-x) y * F_odd (-x) y * F_even (-x) y := by
            rw [Finset.sum_map]; rfl
        _ = ∑ x ∈ S, -(∑ y ∈ S, w x y * F_odd x y * F_even x y) :=
            Finset.sum_congr rfl fun x _ => hinner x
        _ = -(∑ x ∈ S, ∑ y ∈ S, w x y * F_odd x y * F_even x y) := by rw [Finset.sum_neg_distrib]
    linarith
  · -- (2c) Concrete independent role-odd & role-even witnesses
    dsimp only
    refine ⟨fun x y => by ring, fun x y => by ring, ?_, ?_⟩
    · intro α β h
      have h11 := h 1 (by simp) 1 (by simp)
      have h10 := h 1 (by simp) 0 (by simp)
      norm_num at h11 h10
      exact ⟨by linarith, by linarith⟩
    · intro α β h
      have h11 := h 1 (by simp) 1 (by simp)
      have h1m := h 1 (by simp) (-1) (by simp)
      norm_num at h11 h1m
      exact ⟨by linarith, by linarith⟩
  · -- (3a) Exterior bivector contraction identity, antisymmetry, collinear zero-wedge, & two-orientation recovery
    intro D a b e f
    refine ⟨bivectorContract_eq_det a b e f, bivectorContract_swap_left a b e f, fun c => ?_, ?_⟩
    · have h0 := bivectorContract_collinear a e f c
      exact ⟨h0, by rw [h0]; simp [posPart]⟩
    · rw [bivectorContract_swap_left a b e f, posPart_sub_neg]
  · -- (3b) Arbitrary O(D) invariance
    intro D Q a b e f hQ
    exact bivectorContract_orth_invar Q hQ a b e f
  · -- (3c) Explicit Fin 2 reflection witness (det = -1) + orthonormal factorization + rectifier orientation-swap failure
    dsimp only
    let Q_ref : Matrix (Fin 2) (Fin 2) ℝ := ![![-1, 0], ![0, 1]]
    let e0 : Fin 2 → ℝ := ![1, 0]
    let e1 : Fin 2 → ℝ := ![0, 1]
    have hQorth : Q_refᵀ * Q_ref = 1 := by
      ext i j
      fin_cases i <;> fin_cases j <;> simp [Q_ref, Matrix.mul_apply, Fin.sum_univ_two]
    have hQdet : Matrix.det Q_ref = -1 := by
      simp [Q_ref, Matrix.det_fin_two]
    have hfact : ∀ x y : ℝ, bivectorContract (x • e0) (y • e1) e0 e1 = x * y := by
      intro x y
      rw [bivectorContract_eq_det]
      simp [dotProduct, e0, e1, Fin.sum_univ_two]
    have hswap_neg : bivectorContract ((-(1 : ℝ)) • e1) ((1 : ℝ) • e0) e0 e1 = 1 := by
      rw [bivectorContract_swap_left, hfact]; norm_num
    refine ⟨hQorth, hQdet, fun a b => bivectorContract_orth_invar Q_ref hQorth a b e0 e1, hfact, ?_, ?_, ?_⟩
    · rw [hfact]; norm_num
    · rw [hfact]; unfold posPart; norm_num
    · rw [hswap_neg]; unfold posPart; norm_num
  · -- (4) Concrete living Spine.clr witness & frozen / identical-exposure negative controls
    dsimp only
    obtain ⟨hR0pos, hR0lt1⟩ := JointCoherenceAscent.R0_pos_lt_self 1 zero_lt_one
    have hp_eq : 1 + Spine.clr (1 / 4) (1 / 4) 0 1 = 7 / 8 + Foundation.Bessel.R0 1 / 4 := by
      unfold Spine.clr; rw [Real.cos_zero]; ring
    have hm_eq : 1 + Spine.clr (1 / 4) (1 / 4) Real.pi 1 = 7 / 8 - Foundation.Bessel.R0 1 / 4 := by
      unfold Spine.clr; rw [Real.cos_pi]; ring
    have hdiff : (1 + Spine.clr (1 / 4) (1 / 4) 0 1) - (1 + Spine.clr (1 / 4) (1 / 4) Real.pi 1) =
        Foundation.Bessel.R0 1 / 2 := by
      rw [hp_eq, hm_eq]; ring
    have hfact : ∀ x y : ℝ,
        bivectorContract (x • (![1, 0] : Fin 2 → ℝ)) (y • (![0, 1] : Fin 2 → ℝ)) ![1, 0] ![0, 1] = x * y := by
      intro x y
      rw [bivectorContract_eq_det]
      simp [dotProduct, Fin.sum_univ_two]
    have hpf : 1 + Spine.clr 0 (1 / 4) 0 1 = 1 := by unfold Spine.clr; ring
    have hmf : 1 + Spine.clr 0 (1 / 4) Real.pi 1 = 1 := by unfold Spine.clr; ring
    refine ⟨by linarith, by linarith, by linarith, hdiff, by linarith,
      fun x y => by rw [hfact], ?_, ?_, ?_, ?_, by linarith, ?_, ?_⟩
    · rw [hfact, hdiff]; ring
    · rw [hfact, hdiff]; ring
    · rw [hfact, hdiff]; ring
    · rw [hfact, hdiff]; ring
    · intro x y; rw [hpf, hmf]; ring
    · intro θ₁ θ₂ hcos
      have hsame : (1 + Spine.clr (1 / 4) (1 / 4) θ₁ 1) - (1 + Spine.clr (1 / 4) (1 / 4) θ₂ 1) = 0 := by
        unfold Spine.clr; rw [hcos]; ring
      exact ⟨hsame, fun x y => by rw [hsame]; ring⟩

end Target1

/-! ## Section 2 — Private Helpers & Target II (`adversarial_wave_duality_valley_and_stopping`) -/

section Target2

private lemma actor_sign_flip (a : Actor) : a.flip.sign = -a.sign := by
  cases a <;> simp [Actor.flip, Actor.sign]

private lemma actor_sign_mul_self (a : Actor) : a.sign * a.sign = 1 := by
  cases a <;> norm_num [Actor.sign]

private lemma abs_actor_sign (a : Actor) : |a.sign| = 1 := by
  cases a <;> norm_num [Actor.sign]

/-- Exact §4.4 soft-maximum bounds (`softBounds`). -/
private lemma wave_softBounds {ι : Type} [Fintype ι] (τ : ℝ) (hτ : 0 < τ)
    (p x : ι → ℝ) (j : ι) (hp : ∀ i, 0 < p i) (hs : ∑ i, p i = 1) (hx : ∀ i, x i ≤ x j) :
    x j + τ * Real.log (p j) ≤ wave τ p x ∧ wave τ p x ≤ x j := by
  let Z := ∑ i, p i * Real.exp (x i / τ)
  have h1 : p j * Real.exp (x j / τ) ≤ Z :=
    Finset.single_le_sum (f := fun i => p i * Real.exp (x i / τ))
      (fun i _ => mul_nonneg (hp i).le (Real.exp_pos _).le) (Finset.mem_univ j)
  have h2 : Z ≤ Real.exp (x j / τ) := by
    calc Z ≤ ∑ i, p i * Real.exp (x j / τ) := by
            apply Finset.sum_le_sum
            intro i _
            exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr
              (div_le_div_of_nonneg_right (hx i) hτ.le)) (hp i).le
      _ = Real.exp (x j / τ) := by rw [← Finset.sum_mul, hs, one_mul]
  have hpos : 0 < p j * Real.exp (x j / τ) := mul_pos (hp j) (Real.exp_pos _)
  have lo := mul_le_mul_of_nonneg_left (Real.log_le_log hpos h1) hτ.le
  have hi := mul_le_mul_of_nonneg_left (Real.log_le_log (hpos.trans_le h1) h2) hτ.le
  rw [Real.log_mul (hp j).ne' (Real.exp_pos _).ne', Real.log_exp, mul_add,
    mul_div_cancel₀ _ hτ.ne', add_comm] at lo
  rw [Real.log_exp, mul_div_cancel₀ _ hτ.ne'] at hi
  exact ⟨lo, hi⟩

private lemma wave_add_const {ι : Type} [Fintype ι] [Nonempty ι] (τ : ℝ) (hτ : 0 < τ)
    (p x : ι → ℝ) (hp : ∀ i, 0 < p i) (c : ℝ) :
    wave τ p (fun i => x i + c) = wave τ p x + c := by
  unfold wave
  have hZpos : 0 < ∑ i, p i * Real.exp (x i / τ) :=
    Finset.sum_pos (fun i _ => mul_pos (hp i) (Real.exp_pos _)) Finset.univ_nonempty
  have hsum : (∑ i, p i * Real.exp ((x i + c) / τ)) =
      (∑ i, p i * Real.exp (x i / τ)) * Real.exp (c / τ) := by
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [add_div, Real.exp_add]; ring
  rw [hsum, Real.log_mul hZpos.ne' (Real.exp_pos _).ne', Real.log_exp, mul_add,
    mul_div_cancel₀ _ hτ.ne']

private lemma wave_const {ι : Type} [Fintype ι] (τ : ℝ) (hτ : 0 < τ)
    (p : ι → ℝ) (hs : ∑ i, p i = 1) (c : ℝ) :
    wave τ p (fun _ => c) = c := by
  unfold wave
  rw [← Finset.sum_mul, hs, one_mul, Real.log_exp, mul_div_cancel₀ _ hτ.ne']

private lemma wave_mono {ι : Type} [Fintype ι] [Nonempty ι] (τ : ℝ) (hτ : 0 < τ)
    (p x₁ x₂ : ι → ℝ) (hp : ∀ i, 0 < p i) (hle : ∀ i, x₁ i ≤ x₂ i) :
    wave τ p x₁ ≤ wave τ p x₂ := by
  unfold wave
  have hZ1 : 0 < ∑ i, p i * Real.exp (x₁ i / τ) :=
    Finset.sum_pos (fun i _ => mul_pos (hp i) (Real.exp_pos _)) Finset.univ_nonempty
  refine mul_le_mul_of_nonneg_left (Real.log_le_log hZ1 ?_) hτ.le
  refine Finset.sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (div_le_div_of_nonneg_right (hle i) hτ.le)) (hp i).le

private lemma wave_lipschitz {ι : Type} [Fintype ι] [Nonempty ι] (τ : ℝ) (hτ : 0 < τ)
    (p x₁ x₂ : ι → ℝ) (hp : ∀ i, 0 < p i) (ε : ℝ) (hε : ∀ i, |x₁ i - x₂ i| ≤ ε) :
    |wave τ p x₁ - wave τ p x₂| ≤ ε := by
  have hup : wave τ p x₁ ≤ wave τ p x₂ + ε := by
    rw [← wave_add_const τ hτ p x₂ hp ε]
    exact wave_mono τ hτ p x₁ (fun i => x₂ i + ε) hp fun i => by linarith [(abs_le.mp (hε i)).2]
  have hlo : wave τ p x₂ - ε ≤ wave τ p x₁ := by
    have h := wave_mono τ hτ p (fun i => x₂ i + (-ε)) x₁ hp fun i => by linarith [(abs_le.mp (hε i)).1]
    rw [wave_add_const τ hτ p x₂ hp (-ε)] at h
    linarith
  exact abs_le.mpr ⟨by linarith, by linarith⟩

private lemma softBackup_lipschitz (actor : Actor) (τ : ℝ) (hτ : 0 < τ) {k : ℕ}
    (p q₁ q₂ : Fin (k + 1) → ℝ) (hp : ∀ a, 0 < p a) (ε : ℝ) (hε : ∀ a, |q₁ a - q₂ a| ≤ ε) :
    |softBackup actor τ p q₁ - softBackup actor τ p q₂| ≤ ε := by
  unfold softBackup
  have hsub : actor.sign * wave τ p (fun a => actor.sign * q₁ a) -
      actor.sign * wave τ p (fun a => actor.sign * q₂ a) =
      actor.sign * (wave τ p (fun a => actor.sign * q₁ a) - wave τ p (fun a => actor.sign * q₂ a)) := by ring
  rw [hsub, abs_mul, abs_actor_sign, one_mul]
  refine wave_lipschitz τ hτ p (fun a => actor.sign * q₁ a) (fun a => actor.sign * q₂ a) hp ε fun a => ?_
  have hs : actor.sign * q₁ a - actor.sign * q₂ a = actor.sign * (q₁ a - q₂ a) := by ring
  rw [hs, abs_mul, abs_actor_sign, one_mul]
  exact hε a

private lemma hardBackup_lipschitz (actor : Actor) {k : ℕ}
    (q₁ q₂ : Fin (k + 1) → ℝ) (ε : ℝ) (hε : ∀ a, |q₁ a - q₂ a| ≤ ε) :
    |hardBackup actor q₁ - hardBackup actor q₂| ≤ ε := by
  cases actor
  · simp only [hardBackup]
    have h1 : Finset.univ.sup' Finset.univ_nonempty q₁ ≤ Finset.univ.sup' Finset.univ_nonempty q₂ + ε := by
      rw [Finset.sup'_le_iff]
      intro a _
      have ha := (abs_le.mp (hε a)).2
      have hle : q₂ a ≤ Finset.univ.sup' Finset.univ_nonempty q₂ := Finset.le_sup' q₂ (Finset.mem_univ a)
      linarith
    have h2 : Finset.univ.sup' Finset.univ_nonempty q₂ ≤ Finset.univ.sup' Finset.univ_nonempty q₁ + ε := by
      rw [Finset.sup'_le_iff]
      intro a _
      have ha := (abs_le.mp (hε a)).1
      have hle : q₁ a ≤ Finset.univ.sup' Finset.univ_nonempty q₁ := Finset.le_sup' q₁ (Finset.mem_univ a)
      linarith
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  · simp only [hardBackup]
    have h1 : Finset.univ.inf' Finset.univ_nonempty q₂ - ε ≤ Finset.univ.inf' Finset.univ_nonempty q₁ := by
      rw [Finset.le_inf'_iff]
      intro a _
      have ha := (abs_le.mp (hε a)).1
      have hle : Finset.univ.inf' Finset.univ_nonempty q₂ ≤ q₂ a := Finset.inf'_le q₂ (Finset.mem_univ a)
      linarith
    have h2 : Finset.univ.inf' Finset.univ_nonempty q₁ - ε ≤ Finset.univ.inf' Finset.univ_nonempty q₂ := by
      rw [Finset.le_inf'_iff]
      intro a _
      have ha := (abs_le.mp (hε a)).2
      have hle : Finset.univ.inf' Finset.univ_nonempty q₁ ≤ q₁ a := Finset.inf'_le q₁ (Finset.mem_univ a)
      linarith
    exact abs_le.mpr ⟨by linarith, by linarith⟩

private lemma softBackup_local_bounds (actor : Actor) (τ : ℝ) (hτ : 0 < τ) {k : ℕ}
    (p q : Fin (k + 1) → ℝ) (hp : ∀ a, 0 < p a) (hs : ∑ a, p a = 1) :
    (∀ j : Fin (k + 1), j ∈ optActions actor q →
      actor.sign * q j + τ * Real.log (p j) ≤ actor.sign * softBackup actor τ p q ∧
      actor.sign * softBackup actor τ p q ≤ actor.sign * q j ∧
      actor.sign * q j = actor.sign * hardBackup actor q ∧
      |softBackup actor τ p q - hardBackup actor q| ≤ τ * Real.log (1 / p j)) ∧
    (optActions actor q).Nonempty ∧
    (∀ pmin : ℝ, 0 < pmin → (∀ a, pmin ≤ p a) →
      |softBackup actor τ p q - hardBackup actor q| ≤ τ * Real.log (1 / pmin)) := by
  have hall : ∀ j : Fin (k + 1), j ∈ optActions actor q →
      actor.sign * q j + τ * Real.log (p j) ≤ actor.sign * softBackup actor τ p q ∧
      actor.sign * softBackup actor τ p q ≤ actor.sign * q j ∧
      actor.sign * q j = actor.sign * hardBackup actor q ∧
      |softBackup actor τ p q - hardBackup actor q| ≤ τ * Real.log (1 / p j) := by
    intro j hj
    have hwave : actor.sign * softBackup actor τ p q = wave τ p (fun a => actor.sign * q a) := by
      unfold softBackup; rw [← mul_assoc, actor_sign_mul_self, one_mul]
    have hb := wave_softBounds τ hτ p (fun a => actor.sign * q a) j hp hs hj
    rw [← hwave] at hb
    have hhard : actor.sign * q j = actor.sign * hardBackup actor q := by
      cases actor
      · simp only [Actor.sign, one_mul, hardBackup]
        apply le_antisymm
        · exact Finset.le_sup' q (Finset.mem_univ j)
        · rw [Finset.sup'_le_iff]; intro b _
          simpa [Actor.sign] using hj b
      · simp only [Actor.sign, neg_one_mul, hardBackup]
        congr 1
        apply le_antisymm
        · rw [Finset.le_inf'_iff]; intro b _
          have := hj b; simp only [Actor.sign, neg_one_mul] at this; linarith
        · exact Finset.inf'_le q (Finset.mem_univ j)
    have habs : |softBackup actor τ p q - hardBackup actor q| ≤ τ * Real.log (1 / p j) := by
      have heq : |softBackup actor τ p q - hardBackup actor q| =
          |actor.sign * softBackup actor τ p q - actor.sign * hardBackup actor q| := by
        have : actor.sign * softBackup actor τ p q - actor.sign * hardBackup actor q =
            actor.sign * (softBackup actor τ p q - hardBackup actor q) := by ring
        rw [this, abs_mul, abs_actor_sign, one_mul]
      have hlog : Real.log (1 / p j) = -Real.log (p j) := by rw [one_div, Real.log_inv]
      rw [heq, ← hhard, hlog, abs_le]
      exact ⟨by linarith [hb.1], by linarith [hb.2]⟩
    exact ⟨hb.1, hb.2, hhard, habs⟩
  have hne : (optActions actor q).Nonempty := by
    cases actor
    · obtain ⟨j, _, hj⟩ := Finset.exists_mem_eq_sup' Finset.univ_nonempty q
      exact ⟨j, fun b => by simp only [Actor.sign, one_mul]; rw [← hj]; exact Finset.le_sup' q (Finset.mem_univ b)⟩
    · obtain ⟨j, _, hj⟩ := Finset.exists_mem_eq_inf' Finset.univ_nonempty q
      exact ⟨j, fun b => by simp only [Actor.sign, neg_one_mul]; rw [← hj]; exact neg_le_neg (Finset.inf'_le q (Finset.mem_univ b))⟩
  refine ⟨hall, hne, fun pmin hpmin hfloor => ?_⟩
  obtain ⟨j, hj⟩ := hne
  have hbd := (hall j hj).2.2.2
  have hlogle : Real.log (1 / p j) ≤ Real.log (1 / pmin) :=
    Real.log_le_log (div_pos one_pos (hp j)) (one_div_le_one_div_of_le hpmin (hfloor j))
  exact hbd.trans (mul_le_mul_of_nonneg_left hlogle hτ.le)

private lemma softBackup_relabel_swap (actor : Actor) (τ : ℝ) {k : ℕ}
    (p p' q q' : Fin (k + 1) → ℝ) (π : Fin (k + 1) ≃ Fin (k + 1))
    (hp : ∀ a, p' (π a) = p a) (hq : ∀ a, q' (π a) = -q a) :
    softBackup actor.flip τ p' q' = -softBackup actor τ p q := by
  unfold softBackup wave
  rw [actor_sign_flip]
  have hsum : (∑ a : Fin (k + 1), p' a * Real.exp (-actor.sign * q' a / τ)) =
      ∑ a : Fin (k + 1), p a * Real.exp (actor.sign * q a / τ) := by
    rw [← Equiv.sum_comp π]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [hp a, hq a]; ring_nf
  rw [hsum]; ring

private lemma hardBackup_relabel_swap (actor : Actor) {k : ℕ}
    (q q' : Fin (k + 1) → ℝ) (π : Fin (k + 1) ≃ Fin (k + 1))
    (hq : ∀ a, q' (π a) = -q a) :
    hardBackup actor.flip q' = -hardBackup actor q := by
  cases actor
  · simp only [Actor.flip, hardBackup]
    apply le_antisymm
    · obtain ⟨j, _, hj⟩ := Finset.exists_mem_eq_sup' Finset.univ_nonempty q
      rw [hj]
      have h1 : Finset.univ.inf' Finset.univ_nonempty q' ≤ q' (π j) := Finset.inf'_le q' (Finset.mem_univ (π j))
      rw [hq j] at h1; exact h1
    · rw [Finset.le_inf'_iff]
      intro b _
      have hb : q' b = -q (π.symm b) := by
        have := hq (π.symm b); rwa [Equiv.apply_symm_apply] at this
      rw [hb]
      exact neg_le_neg (Finset.le_sup' q (Finset.mem_univ (π.symm b)))
  · simp only [Actor.flip, hardBackup]
    apply le_antisymm
    · rw [Finset.sup'_le_iff]
      intro b _
      have hb : q' b = -q (π.symm b) := by
        have := hq (π.symm b); rwa [Equiv.apply_symm_apply] at this
      rw [hb]
      exact neg_le_neg (Finset.inf'_le q (Finset.mem_univ (π.symm b)))
    · obtain ⟨j, _, hj⟩ := Finset.exists_mem_eq_inf' Finset.univ_nonempty q
      rw [hj]
      have h1 : q' (π j) ≤ Finset.univ.sup' Finset.univ_nonempty q' := Finset.le_sup' q' (Finset.mem_univ (π j))
      rw [hq j] at h1; exact h1

private lemma roleExchanged_negates {d : ℕ} {T T' : AdvTree d} (h : RoleExchanged T T') (τ : ℝ) :
    hardVal T' = -hardVal T ∧ softVal τ T' = -softVal τ T := by
  induction h with
  | leaf v => exact ⟨rfl, rfl⟩
  | node actor k base base' child child' π hbase _ ih =>
    constructor
    · exact hardBackup_relabel_swap actor (fun a => hardVal (child a)) (fun a => hardVal (child' a))
        π (fun a => (ih a).1)
    · exact softBackup_relabel_swap actor τ base base' (fun a => softVal τ (child a))
        (fun a => softVal τ (child' a)) π hbase (fun a => (ih a).2)

private lemma optActions_transport (actor : Actor) {k : ℕ}
    (q q' : Fin (k + 1) → ℝ) (π : Fin (k + 1) ≃ Fin (k + 1))
    (hq : ∀ a, q' (π a) = -q a) (a : Fin (k + 1)) :
    a ∈ optActions actor q ↔ π a ∈ optActions actor.flip q' := by
  unfold optActions
  simp only [Set.mem_setOf_eq, actor_sign_flip]
  constructor
  · intro h b
    have hb : q' b = -q (π.symm b) := by
      have := hq (π.symm b); rwa [Equiv.apply_symm_apply] at this
    rw [hb, hq a]
    have := h (π.symm b)
    linarith
  · intro h b
    have := h (π b)
    rw [hq b, hq a] at this
    linarith

private lemma singleton_pass_equiv (passActor : Actor) {d : ℕ} (T : AdvTree d) (τ : ℝ) (hτ : 0 < τ) :
    let T_pass : AdvTree (d + 1) := .node passActor 0 (fun _ => 1) (fun _ => T)
    hardVal T_pass = hardVal T ∧ softVal τ T_pass = softVal τ T := by
  dsimp only
  constructor
  · cases passActor <;> simp [hardVal, hardBackup]
  · simp only [softVal, softBackup]
    rw [wave_const τ hτ (fun _ : Fin 1 => (1 : ℝ)) (by simp) (passActor.sign * softVal τ T),
      ← mul_assoc, actor_sign_mul_self, one_mul]

private lemma softVal_hardVal_uniform_bound {d : ℕ} (T : AdvTree d) (pmin τ : ℝ)
    (hpmin0 : 0 < pmin) (hpmin1 : pmin ≤ 1) (hτ : 0 < τ) (hv : ValidBase pmin T) :
    |softVal τ T - hardVal T| ≤ (d : ℝ) * τ * Real.log (1 / pmin) := by
  have hlognn : 0 ≤ Real.log (1 / pmin) := Real.log_nonneg ((one_le_div hpmin0).mpr hpmin1)
  induction T with
  | @leaf d' v =>
    simp only [softVal, hardVal, sub_self, abs_zero]
    positivity
  | @node d' actor k base child ih =>
    obtain ⟨hpos, hfloor, hsum, hch⟩ := hv
    have hlip := softBackup_lipschitz actor τ hτ base
      (fun a => softVal τ (child a)) (fun a => hardVal (child a)) hpos
      ((d' : ℝ) * τ * Real.log (1 / pmin)) (fun a => ih a (hch a))
    have hloc := (softBackup_local_bounds actor τ hτ base (fun a => hardVal (child a)) hpos hsum).2.2
      pmin hpmin0 hfloor
    simp only [softVal, hardVal]
    calc |softBackup actor τ base (fun a => softVal τ (child a)) -
            hardBackup actor (fun a => hardVal (child a))|
        = |(softBackup actor τ base (fun a => softVal τ (child a)) -
            softBackup actor τ base (fun a => hardVal (child a))) +
           (softBackup actor τ base (fun a => hardVal (child a)) -
            hardBackup actor (fun a => hardVal (child a)))| := by ring_nf
      _ ≤ |softBackup actor τ base (fun a => softVal τ (child a)) -
            softBackup actor τ base (fun a => hardVal (child a))| +
          |softBackup actor τ base (fun a => hardVal (child a)) -
            hardBackup actor (fun a => hardVal (child a))| := abs_add_le _ _
      _ ≤ (d' : ℝ) * τ * Real.log (1 / pmin) + τ * Real.log (1 / pmin) := add_le_add hlip hloc
      _ = ((d' + 1 : ℕ) : ℝ) * τ * Real.log (1 / pmin) := by push_cast; ring

private lemma clampFlow_exact (actor : Actor) {k : ℕ} (p q : Fin (k + 1) → ℝ)
    (hp : ∀ a, 0 < p a) (hs : ∑ a, p a = 1) :
    (∀ a, clampAmp actor p q 0 a = Real.sqrt (p a)) ∧
    clampLogZ actor p q 0 = 0 ∧
    (∀ t a, (clampAmp actor p q t a) ^ 2 =
      p a * Real.exp (t * (actor.sign * q a)) / clampPartition actor p q t) ∧
    (∀ t, ∑ a : Fin (k + 1), (clampAmp actor p q t a) ^ 2 = 1) ∧
    (∀ t, HasDerivAt (clampLogZ actor p q)
      (∑ b : Fin (k + 1), (clampAmp actor p q t b) ^ 2 * (actor.sign * q b)) t) ∧
    (∀ t a, HasDerivAt (fun τ => clampAmp actor p q τ a)
      ((1 / 2 : ℝ) * clampAmp actor p q t a *
        (actor.sign * q a - ∑ b : Fin (k + 1), (clampAmp actor p q t b) ^ 2 * (actor.sign * q b))) t) ∧
    (∀ t a, clampAmp actor p q t a =
      oscContAmp p (fun b => actor.sign * q b) (t / 2) a) ∧
    (∀ τ : ℝ, 0 < τ → actor.sign * τ * clampLogZ actor p q (1 / τ) = softBackup actor τ p q) := by
  have hZpos : ∀ t : ℝ, 0 < clampPartition actor p q t := fun t =>
    Finset.sum_pos (fun b _ => mul_pos (hp b) (Real.exp_pos _)) Finset.univ_nonempty
  have hZ0 : clampPartition actor p q 0 = 1 := by
    unfold clampPartition; simp [hs]
  have hsq : ∀ t a, (clampAmp actor p q t a) ^ 2 =
      p a * Real.exp (t * (actor.sign * q a)) / clampPartition actor p q t := by
    intro t a
    unfold clampAmp
    rw [div_pow, mul_pow, Real.sq_sqrt (hp a).le, Real.sq_sqrt (hZpos t).le, ← Real.exp_nat_mul]
    congr 3; ring
  have hsum1 : ∀ t, ∑ a : Fin (k + 1), (clampAmp actor p q t a) ^ 2 = 1 := by
    intro t
    simp_rw [hsq t]
    rw [← Finset.sum_div]
    exact div_self (hZpos t).ne'
  have hZderiv : ∀ t, HasDerivAt (clampPartition actor p q)
      (∑ b : Fin (k + 1), p b * (Real.exp (t * (actor.sign * q b)) * (actor.sign * q b))) t := by
    intro t
    unfold clampPartition
    refine HasDerivAt.fun_sum fun b _ => ?_
    have hlin : HasDerivAt (fun τ => τ * (actor.sign * q b)) (actor.sign * q b) t := by
      simpa using (hasDerivAt_id t).mul_const (actor.sign * q b)
    exact (hlin.exp).const_mul (p b)
  have hmean_eq : ∀ t,
      (∑ b : Fin (k + 1), p b * (Real.exp (t * (actor.sign * q b)) * (actor.sign * q b))) /
        clampPartition actor p q t =
      ∑ b : Fin (k + 1), (clampAmp actor p q t b) ^ 2 * (actor.sign * q b) := by
    intro t
    rw [Finset.sum_div]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [hsq t b]; ring
  refine ⟨fun a => by unfold clampAmp; rw [hZ0]; simp, by unfold clampLogZ; rw [hZ0, Real.log_one],
    hsq, hsum1, ?_, ?_, ?_, ?_⟩
  · intro t
    unfold clampLogZ
    rw [← hmean_eq t]
    exact (hZderiv t).log (hZpos t).ne'
  · intro t a
    have hN : HasDerivAt (fun τ => Real.sqrt (p a) * Real.exp ((τ / 2) * (actor.sign * q a)))
        (Real.sqrt (p a) * (Real.exp ((t / 2) * (actor.sign * q a)) * ((actor.sign * q a) / 2))) t := by
      have hlin : HasDerivAt (fun τ => (τ / 2) * (actor.sign * q a)) ((actor.sign * q a) / 2) t := by
        have h1 : HasDerivAt (fun τ => τ / 2) (1 / 2) t := (hasDerivAt_id t).div_const 2
        convert h1.mul_const (actor.sign * q a) using 1; ring
      exact (hlin.exp).const_mul (Real.sqrt (p a))
    have hD : HasDerivAt (fun τ => Real.sqrt (clampPartition actor p q τ))
        ((∑ b : Fin (k + 1), p b * (Real.exp (t * (actor.sign * q b)) * (actor.sign * q b))) /
          (2 * Real.sqrt (clampPartition actor p q t))) t :=
      (hZderiv t).sqrt (hZpos t).ne'
    have hdiv := hN.div hD (Real.sqrt_ne_zero'.mpr (hZpos t))
    convert hdiv using 1
    rw [← hmean_eq t]
    unfold clampAmp
    have hsqZ : Real.sqrt (clampPartition actor p q t) ^ 2 = clampPartition actor p q t :=
      Real.sq_sqrt (hZpos t).le
    have hsqrt_ne : Real.sqrt (clampPartition actor p q t) ≠ 0 := Real.sqrt_ne_zero'.mpr (hZpos t)
    have hZ_ne : clampPartition actor p q t ≠ 0 := (hZpos t).ne'
    field_simp [hsqrt_ne, hZ_ne]
    rw [hsqZ]
  · intro t a
    unfold clampAmp oscContAmp clampPartition oscContPartition
    change Real.sqrt (p a) * Real.exp ((t / 2) * (actor.sign * q a)) /
        Real.sqrt (∑ b : Fin (k + 1), p b * Real.exp (t * (actor.sign * q b))) =
      Real.sqrt (p a) * Real.exp ((t / 2) * (actor.sign * q a)) /
        Real.sqrt (∑ b : Fin (k + 1), p b * Real.exp (2 * (t / 2) * (actor.sign * q b)))
    congr 2
    refine Finset.sum_congr rfl fun b _ => ?_
    congr 2; ring
  · intro τ _hτ
    unfold clampLogZ clampPartition softBackup wave
    rw [mul_assoc]
    congr 3
    refine Finset.sum_congr rfl fun b _ => ?_
    congr 2; ring

private lemma clampAmp_relabel_swap (actor : Actor) {k : ℕ}
    (p p' q q' : Fin (k + 1) → ℝ) (π : Fin (k + 1) ≃ Fin (k + 1))
    (hp : ∀ a, p' (π a) = p a) (hq : ∀ a, q' (π a) = -q a) (t : ℝ) (a : Fin (k + 1)) :
    clampAmp actor.flip p' q' t (π a) = clampAmp actor p q t a ∧
    (clampAmp actor.flip p' q' t (π a)) ^ 2 = (clampAmp actor p q t a) ^ 2 := by
  have hZ : clampPartition actor.flip p' q' t = clampPartition actor p q t := by
    unfold clampPartition
    rw [← Equiv.sum_comp π]
    refine Finset.sum_congr rfl fun b _ => ?_
    have hexp : t * (-actor.sign * -q b) = t * (actor.sign * q b) := by ring
    rw [hp b, hq b, actor_sign_flip, hexp]
  have hamp : clampAmp actor.flip p' q' t (π a) = clampAmp actor p q t a := by
    unfold clampAmp
    have hexp : (t / 2) * (-actor.sign * -q a) = (t / 2) * (actor.sign * q a) := by ring
    rw [hp a, hq a, actor_sign_flip, hZ, hexp]
  exact ⟨hamp, by rw [hamp]⟩

private lemma soft_pos_not_forced_win :
    let T_loss : AdvTree 1 :=
      .node .opp 3 (fun _ => 1 / 4) ![.leaf 1, .leaf 1, .leaf 1, .leaf (-1)]
    ValidBase (1 / 4) T_loss ∧
    hardVal T_loss = -1 ∧
    0 < softVal 2 T_loss := by
  dsimp only
  let ch : Fin 4 → AdvTree 0 := ![.leaf 1, .leaf 1, .leaf 1, .leaf (-1)]
  let T_loss : AdvTree 1 := .node .opp 3 (fun _ => 1 / 4) ch
  have hval : ValidBase (1 / 4) T_loss := by
    refine ⟨fun _ => by norm_num, fun _ => le_refl _, by simp,
      fun a => by fin_cases a <;> trivial⟩
  have hhard : hardVal T_loss = -1 := by
    simp only [T_loss, hardVal, hardBackup]
    apply le_antisymm
    · exact (Finset.inf'_le (f := fun a : Fin 4 => hardVal (ch a))
        (Finset.mem_univ 3)).trans (by simp [ch, hardVal])
    · rw [Finset.le_inf'_iff]
      intro a _
      fin_cases a <;> simp [ch, hardVal]
  have hsoft : 0 < softVal 2 T_loss := by
    have hch0 : softVal 2 (ch 0) = 1 := rfl
    have hch1 : softVal 2 (ch 1) = 1 := rfl
    have hch2 : softVal 2 (ch 2) = 1 := rfl
    have hch3 : softVal 2 (ch 3) = -1 := rfl
    have hsum_eq : (∑ a : Fin 4, (1 / 4 : ℝ) * Real.exp (-(softVal 2 (ch a)) / 2)) =
        (3 * Real.exp (-(1 / 2)) + Real.exp (1 / 2)) / 4 := by
      rw [Fin.sum_univ_four, hch0, hch1, hch2, hch3, neg_neg]
      have hneg : (-1 : ℝ) / 2 = -(1 / 2) := by ring
      rw [hneg]; ring
    have hsq_half : Real.exp (1 / 2) ^ 2 = Real.exp 1 := by
      rw [sq, ← Real.exp_add]; norm_num
    have hexp_pos : 0 < Real.exp (1 / 2) := Real.exp_pos _
    have hexp_gt : (3 / 2 : ℝ) < Real.exp (1 / 2) := by
      nlinarith [Real.exp_one_gt_d9]
    have hexp_lt : Real.exp (1 / 2) < 7 / 4 := by
      nlinarith [Real.exp_one_lt_d9]
    have hneg_exp : Real.exp (-(1 / 2)) < 2 / 3 := by
      rw [Real.exp_neg, inv_lt_comm₀ hexp_pos (by norm_num)]
      linarith
    have hZ_pos : 0 < (3 * Real.exp (-(1 / 2)) + Real.exp (1 / 2)) / 4 := by positivity
    have hZ_lt1 : (3 * Real.exp (-(1 / 2)) + Real.exp (1 / 2)) / 4 < 1 := by linarith
    have hlog_neg : Real.log ((3 * Real.exp (-(1 / 2)) + Real.exp (1 / 2)) / 4) < 0 :=
      Real.log_neg hZ_pos hZ_lt1
    simp only [T_loss, softVal, softBackup, wave, Actor.sign, neg_one_mul]
    rw [hsum_eq]
    linarith
  exact ⟨hval, hhard, hsoft⟩

private lemma telescoping_bound (T : ℕ) (f : ℕ → ℝ) (c : ℝ)
    (h : ∀ i < T, c ≤ f (i + 1) - f i) : (T : ℝ) * c ≤ f T - f 0 := by
  calc (T : ℝ) * c = ∑ _i ∈ Finset.range T, c := by simp
    _ ≤ ∑ i ∈ Finset.range T, (f (i + 1) - f i) :=
      Finset.sum_le_sum fun i hi => h i (Finset.mem_range.mp hi)
    _ = f T - f 0 := Finset.sum_range_sub f T

/-- **Target II (`adversarial_wave_duality_valley_and_stopping`, §4.2, `.mathematics`):**
Establishes adversarial wave duality on explicit-actor fuel-indexed transition trees, finite-temperature
accuracy/stability/convergence bounds and symmetric-tie impossibility, the clamped-amplitude normalized
oscillator tangent flow, the minimal `2×2` alternating contingent-plan valley witness paired with the
living changing-bond `ProspectiveBasinCorrelatedSurvivalAndRimStability` witness (keeping game signs,
learner values, and physical free capital strictly separate), and nested certificate telescoping
stopping with its flat-shell greedy-stopping counterexample:
1. **Explicit-Actor Duality, Optimizer Transport & Folded-Pass Invariance:** Structural induction on
   `RoleExchanged` (leaf negation, all-actor flip, arbitrary per-node child bijection `π`, transported
   base measure `p`) proving exact negation of `hardVal` and `softVal τ`, exact transport of `optActions`,
   and exact equivalence of a folded pass and an explicit singleton turn (for both `.own` and `.opp`)
   when fuel counts actual actions.
2. **Local Sharp Bounds, `1`-Lipschitz Stability, `d τ log(1/p_min)` Error, `τ → 0⁺` Convergence,
   Robust Winner Preservation & Symmetric-Tie Non-Invariance:** Proves §4.4 `softBounds` for both actors,
   sup-norm `1`-Lipschitz stability of `hardBackup` and `softBackup`, recursive uniform error
   `|softVal τ T - hardVal T| ≤ d τ log(1 / p_min)` (`0 < p_min ≤ 1`), convergence `softVal τ T → hardVal T`
   as `τ → 0⁺`, strict-margin winner preservation, and impossibility of any swap-equivariant deterministic
   singleton selector on a symmetric tie.
3. **Clamped-Amplitude Normalized Oscillator Flow (§2.3):** Exact differentiation and normalization
   (`u_a(0) = √p_a`, `ℓ(0) = 0`, `∑ u_a(t)² = 1`, `u̇_a = ½ u_a (σ q_a - ∑ u_b² σ q_b)`,
   `ℓ̇ = ∑ u_b² σ q_b`), exact identity `clampAmp = oscContAmp (t / 2)` with `TimeAsDepthAndAdaptiveSettling`,
   and endpoint `σ τ ℓ(1 / τ) = softBackup actor τ p q`.
4. **Minimal `2×2` Contingent-Plan Valley Witness + Positive-Temperature Non-Certificate + Paired Living
   Changing-Bond Witness (`L6:850–903`):** Proves greedy takes `A`, cooperative gives both `+1`, minimax
   gives `A = -1, B = +1`, every fixed open-loop `B` column loses to a counter-reply (contingent plan
   required), `B` crosses valley `+1/10 → -2/5 → +1`, `2 τ log 2 < 1` preserves both child signs,
   while `T_loss` (`Fin 4`, `![1, 1, 1, -1]`, `τ = 2`) has `softVal 2 > 0` despite `hardVal = -1`;
   and pairs `B`'s two replies with the actual changing-bond `gBasin` departure `φ₀ → φ₁` (`-2` charged
   work, identical departure for both replies, two continuation labels selecting recovery `φ₂` at `+4`,
   live bond ascent `k₂ ≠ k₀` beating myopic, and cut-`1` external isolation).
5. **Nested Certificate Telescoping Stopping & Flat-Certificate Counterexample:** Proves
   `T ≤ ⌊(1 - P₀) / c⌋` accepted packets (at most `⌊(1 - P₀) / c⌋ + 1` checked packets including the
   first unprofitable packet), descending fuel termination, and an initial flat nested certificate
   (`0, 0, 1`) where 1-shell greedy stopping halts prematurely at `0` before decisive shell `2`. -/
theorem adversarial_wave_duality_valley_and_stopping :
    -- (1) Explicit-actor RoleExchanged duality, optimizer transport, folded-pass equivalence, & constant-shift invariance
    ((∀ {d : ℕ} {T T' : AdvTree d} (τ : ℝ), RoleExchanged T T' →
        hardVal T' = -hardVal T ∧ softVal τ T' = -softVal τ T) ∧
     (∀ {d : ℕ} (actor : Actor) (k : ℕ) (base base' : Fin (k + 1) → ℝ)
        (child child' : Fin (k + 1) → AdvTree d) (π : Fin (k + 1) ≃ Fin (k + 1)) (τ : ℝ),
        (∀ a, base' (π a) = base a) → (∀ a, RoleExchanged (child a) (child' (π a))) →
        ∀ a, (a ∈ optActions actor (fun b => hardVal (child b)) ↔
              π a ∈ optActions actor.flip (fun b => hardVal (child' b))) ∧
             (a ∈ optActions actor (fun b => softVal τ (child b)) ↔
              π a ∈ optActions actor.flip (fun b => softVal τ (child' b)))) ∧
     (∀ (passActor : Actor) {d : ℕ} (T : AdvTree d) (τ : ℝ), 0 < τ →
        let T_pass : AdvTree (d + 1) := .node passActor 0 (fun _ => 1) (fun _ => T)
        hardVal T_pass = hardVal T ∧ softVal τ T_pass = softVal τ T) ∧
     (∀ (actor : Actor) {k : ℕ} (τ c : ℝ) (p : Fin (k + 1) → ℝ), 0 < τ → ∑ a, p a = 1 →
        softBackup actor τ p (fun _ => c) = c)) ∧
    -- (2) Directed local sharp bounds for all j ∈ optActions, 1-Lipschitz stability, d τ log(1/p_min) bound, τ → 0⁺ convergence, winner preservation, & symmetric-tie non-invariance
    ((∀ (actor : Actor) {k : ℕ} (τ : ℝ) (p q : Fin (k + 1) → ℝ),
        0 < τ → (∀ a, 0 < p a) → ∑ a, p a = 1 →
        (∀ j : Fin (k + 1), j ∈ optActions actor q →
          actor.sign * q j + τ * Real.log (p j) ≤ actor.sign * softBackup actor τ p q ∧
          actor.sign * softBackup actor τ p q ≤ actor.sign * q j ∧
          actor.sign * q j = actor.sign * hardBackup actor q ∧
          |softBackup actor τ p q - hardBackup actor q| ≤ τ * Real.log (1 / p j)) ∧
        (optActions actor q).Nonempty ∧
        (∀ pmin : ℝ, 0 < pmin → (∀ a, pmin ≤ p a) →
          |softBackup actor τ p q - hardBackup actor q| ≤ τ * Real.log (1 / pmin))) ∧
     (∀ (actor : Actor) {k : ℕ} (τ ε : ℝ) (p q₁ q₂ : Fin (k + 1) → ℝ),
        0 < τ → (∀ a, 0 < p a) → (∀ a, |q₁ a - q₂ a| ≤ ε) →
        |hardBackup actor q₁ - hardBackup actor q₂| ≤ ε ∧
        |softBackup actor τ p q₁ - softBackup actor τ p q₂| ≤ ε) ∧
     (∀ {d : ℕ} (T : AdvTree d) (pmin : ℝ), 0 < pmin → pmin ≤ 1 → ValidBase pmin T →
        (∀ τ : ℝ, 0 < τ → |softVal τ T - hardVal T| ≤ (d : ℝ) * τ * Real.log (1 / pmin)) ∧
        Tendsto (fun τ => softVal τ T) (nhdsWithin 0 (Set.Ioi 0)) (nhds (hardVal T))) ∧
     (∀ (actor : Actor) {k : ℕ} (q q_hat : Fin (k + 1) → ℝ) (w : Fin (k + 1)) (ε : ℝ),
        (∀ a, |q_hat a - q a| ≤ ε) →
        (∀ b, b ≠ w → actor.sign * q b + 2 * ε < actor.sign * q w) →
        ∀ b, b ≠ w → actor.sign * q_hat b < actor.sign * q_hat w) ∧
     (let q_tie : Fin 2 → ℝ := ![0, 0]
      let π_swap : Fin 2 ≃ Fin 2 := Equiv.swap 0 1
      optActions .own q_tie = Set.univ ∧
      ¬ ∃ sel : (Fin 2 → ℝ) → Fin 2, ∀ q : Fin 2 → ℝ, sel (q ∘ π_swap) = π_swap.symm (sel q))) ∧
    -- (3) Clamped-amplitude normalized oscillator tangent flow, Boltzmann weight role-exchange equivariance, & oscContAmp bridge
    ((∀ (actor : Actor) {k : ℕ} (p q : Fin (k + 1) → ℝ),
        (∀ a, 0 < p a) → ∑ a, p a = 1 →
        (∀ a, clampAmp actor p q 0 a = Real.sqrt (p a)) ∧
        clampLogZ actor p q 0 = 0 ∧
        (∀ t a, (clampAmp actor p q t a) ^ 2 =
          p a * Real.exp (t * (actor.sign * q a)) / clampPartition actor p q t) ∧
        (∀ t, ∑ a : Fin (k + 1), (clampAmp actor p q t a) ^ 2 = 1) ∧
        (∀ t, HasDerivAt (clampLogZ actor p q)
          (∑ b : Fin (k + 1), (clampAmp actor p q t b) ^ 2 * (actor.sign * q b)) t) ∧
        (∀ t a, HasDerivAt (fun τ => clampAmp actor p q τ a)
          ((1 / 2 : ℝ) * clampAmp actor p q t a *
            (actor.sign * q a - ∑ b : Fin (k + 1), (clampAmp actor p q t b) ^ 2 * (actor.sign * q b))) t) ∧
        (∀ t a, clampAmp actor p q t a =
          oscContAmp p (fun b => actor.sign * q b) (t / 2) a) ∧
        (∀ τ : ℝ, 0 < τ → actor.sign * τ * clampLogZ actor p q (1 / τ) = softBackup actor τ p q)) ∧
     (∀ (actor : Actor) {k : ℕ} (p p' q q' : Fin (k + 1) → ℝ) (π : Fin (k + 1) ≃ Fin (k + 1)),
        (∀ a, p' (π a) = p a) → (∀ a, q' (π a) = -q a) →
        ∀ t a, clampAmp actor.flip p' q' t (π a) = clampAmp actor p q t a ∧
               (clampAmp actor.flip p' q' t (π a)) ^ 2 = (clampAmp actor p q t a) ^ 2)) ∧
    -- (4) Minimal 2×2 contingent-plan valley witness, positive-temp non-certificate, & paired living changing-bond witness
    ((let V_now : ℝ := 1 / 10
      let V_imm : Fin 2 → ℝ := ![3 / 5, -(2 / 5)]
      let M_A : Fin 2 → Fin 2 → ℝ := ![![1, -1], ![-1, -1]]
      let M_B : Fin 2 → Fin 2 → ℝ := ![![1, -1], ![-1, 1]]
      let p2 : Fin 2 → ℝ := fun _ => 1 / 2
      let branchA : AdvTree 2 := .node .opp 1 p2 fun r => .node .own 1 p2 fun c => .leaf (M_A r c)
      let branchB : AdvTree 2 := .node .opp 1 p2 fun r => .node .own 1 p2 fun c => .leaf (M_B r c)
      let rootTree : AdvTree 3 := .node .own 1 p2 ![branchA, branchB]
      let coopA : AdvTree 2 := .node .own 1 p2 fun r => .node .own 1 p2 fun c => .leaf (M_A r c)
      let coopB : AdvTree 2 := .node .own 1 p2 fun r => .node .own 1 p2 fun c => .leaf (M_B r c)
      -- Greedy picks A; cooperative ties at +1; minimax picks B = +1 over A = -1
      V_imm 1 < V_now ∧ V_now < V_imm 0 ∧
      hardVal coopA = 1 ∧ hardVal coopB = 1 ∧
      hardVal branchA = -1 ∧ hardVal branchB = 1 ∧ hardVal rootTree = 1 ∧
      -- Fixed open-loop B column fails against counter-reply; contingent plan π(r) = r wins every reply
      (∀ c : Fin 2, ∃ r : Fin 2, M_B r c = -1) ∧
      (∀ r : Fin 2, M_B r r = 1) ∧
      -- Valley crossing on B: +1/10 → -2/5 → +1, & uniform binary 2τ log 2 < 1 preserves both child signs
      V_imm 1 < V_now ∧ V_now < hardVal branchB ∧
      (∀ τ : ℝ, 0 < τ → 2 * τ * Real.log 2 < 1 → softVal τ branchA < 0 ∧ 0 < softVal τ branchB)) ∧
     -- Positive softVal alone is NOT a forced-win certificate
     (let T_loss : AdvTree 1 :=
        .node .opp 3 (fun _ => 1 / 4) ![.leaf 1, .leaf 1, .leaf 1, .leaf (-1)]
      ValidBase (1 / 4) T_loss ∧ hardVal T_loss = -1 ∧ 0 < softVal 2 T_loss) ∧
     -- Paired living changing-bond witness (ProspectiveBasinCorrelatedSurvivalAndRimStability) with separate observables
     (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
        let M_B : Fin 2 → Fin 2 → ℝ := ![![1, -1], ![-1, 1]]
        let k₀ : Fin 3 → ℝ := ![1, 3, 4]
        let φ₀ : Fin 4 → ℝ := ![0, Real.pi, 0, 0]
        let physDepartB : Fin 2 → (Fin 4 → ℝ) := fun _ => Function.update φ₀ 3 Real.pi
        let physRecoverB : Fin 2 → Fin 2 → (Fin 4 → ℝ) := fun r c =>
          if c = r then singleSiteAlignStep gBasin k₀ (physDepartB r) 2 else physDepartB r
        let k_myopic : Fin 3 → ℝ := openLawBondStep P (1 / 10) 10 (fun _ => 1) gBasin φ₀ k₀
        let k₂ : Fin 2 → Fin 3 → ℝ := fun r =>
          openLawBondStep P (1 / 10) 10 (fun _ => 1) gBasin (physRecoverB r r) k₀
        -- Same physical departure for both B replies, charged work = 2, two legal continuation labels selecting recovery,
        -- and live bond consolidation strictly ascending, moving k₂ r ≠ k₀, and beating myopic update for BOTH r : Fin 2
        physDepartB 0 = physDepartB 1 ∧
        (∀ r : Fin 2,
          M_B r r = 1 ∧ M_B r (1 - r) = -1 ∧
          networkFreeCap P gBasin 10 (physDepartB r) k₀ = networkFreeCap P gBasin 10 φ₀ k₀ - 2 ∧
          networkFreeCap P gBasin 10 φ₀ k₀ - networkFreeCap P gBasin 10 (physDepartB r) k₀ = 2 ∧
          networkFreeCap P gBasin 10 (physRecoverB r r) k₀ = networkFreeCap P gBasin 10 φ₀ k₀ + 4 ∧
          networkFreeCap P gBasin 10 (physRecoverB r (1 - r)) k₀ = networkFreeCap P gBasin 10 φ₀ k₀ - 2 ∧
          networkFreeCap P gBasin 10 (physRecoverB r r) k₀ < networkFreeCap P gBasin 10 (physRecoverB r r) (k₂ r) ∧
          k₂ r ≠ k₀ ∧
          networkFreeCap P gBasin 10 φ₀ k_myopic < networkFreeCap P gBasin 10 (physRecoverB r r) (k₂ r)) ∧
        (∀ {E_ext E_int n m : ℕ} (η_ext η_int : ℝ)
          (A : Matrix (Fin n) (Fin m) ℂ) (c_vec : ℕ → Fin n → ℂ)
          (reg : Fin E_ext → Fin m) (lam_ext : Fin E_ext → ℝ) (lam_int : Fin E_int → ℝ)
          (Δφ_int : ℕ → Fin E_int → ℝ) (st₀ : (Fin E_ext → ℝ) × (Fin E_int → ℝ)),
          (∀ t, ∑ j, ‖c_vec t j‖ ^ 2 = 1) →
          ∀ T : ℕ,
            (reafferentTwoCompartmentProfileTraj P η_ext η_int A c_vec 1 reg lam_ext lam_int
              Δφ_int st₀ T).1 = st₀.1))) ∧
    -- (5) Nested certificate telescoping stopping bound, descending natural-number fuel termination, & initial flat-certificate counterexample
    ((∀ (T : ℕ) (P : ℕ → ℝ) (c : ℝ),
        0 < c → (∀ n, 0 ≤ P n ∧ P n ≤ 1) → (∀ i < T, c < P (i + 1) - P i) →
        (T : ℝ) * c ≤ P T - P 0 ∧ (T : ℝ) * c ≤ 1 - P 0 ∧
        T ≤ Nat.floor ((1 - P 0) / c) ∧
        T + 1 ≤ Nat.floor ((1 - P 0) / c) + 1) ∧
     (∀ (B : ℕ) (fuel : ℕ → ℕ),
        fuel 0 = B → (∀ t, fuel t ≠ 0 → fuel (t + 1) < fuel t) →
        ∃ T ≤ B, fuel T = 0) ∧
     (let P_flat : ℕ → ℝ := fun n => if n ≤ 1 then 0 else 1
      let c_thr : ℝ := 1 / 4
      (∀ n, 0 ≤ P_flat n ∧ P_flat n ≤ 1 ∧ P_flat n ≤ P_flat (n + 1)) ∧
      P_flat 1 - P_flat 0 ≤ c_thr ∧
      c_thr < P_flat 2 - P_flat 1 ∧
      c_thr < (P_flat 2 - P_flat 0) / 2)) := by
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_⟩, ?_, ⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩
  · -- (1a) RoleExchanged negates hardVal and softVal
    intro d T T' τ h
    exact roleExchanged_negates h τ
  · -- (1b) Optimizer sets transport under RoleExchanged
    intro d actor k base base' child child' π τ _ hch a
    exact ⟨optActions_transport actor (fun b => hardVal (child b)) (fun b => hardVal (child' b))
        π (fun b => (roleExchanged_negates (hch b) τ).1) a,
      optActions_transport actor (fun b => softVal τ (child b)) (fun b => softVal τ (child' b))
        π (fun b => (roleExchanged_negates (hch b) τ).2) a⟩
  · -- (1c) Folded pass equals explicit singleton turn
    intro passActor d T τ hτ
    exact singleton_pass_equiv passActor T τ hτ
  · -- (1d) Constant-shift invariance (zero τ log |L| bias)
    intro actor k τ c p hτ hs
    unfold softBackup
    rw [wave_const τ hτ p hs (actor.sign * c), ← mul_assoc, actor_sign_mul_self, one_mul]
  · -- (2a) Local sharp bounds
    intro actor k τ p q hτ hp hs
    exact softBackup_local_bounds actor τ hτ p q hp hs
  · -- (2b) Sup-norm 1-Lipschitz stability
    intro actor k τ ε p q₁ q₂ hτ hp hε
    exact ⟨hardBackup_lipschitz actor q₁ q₂ ε hε, softBackup_lipschitz actor τ hτ p q₁ q₂ hp ε hε⟩
  · -- (2c) Recursive uniform error bound d τ log(1/pmin) & τ → 0⁺ convergence
    intro d T pmin hpmin0 hpmin1 hv
    have hbd : ∀ τ : ℝ, 0 < τ → |softVal τ T - hardVal T| ≤ (d : ℝ) * τ * Real.log (1 / pmin) :=
      fun τ hτ => softVal_hardVal_uniform_bound T pmin τ hpmin0 hpmin1 hτ hv
    refine ⟨hbd, ?_⟩
    rw [Metric.tendsto_nhdsWithin_nhds]
    intro ε hε
    have hlognn : 0 ≤ Real.log (1 / pmin) := Real.log_nonneg ((one_le_div hpmin0).mpr hpmin1)
    by_cases hC0 : (d : ℝ) * Real.log (1 / pmin) = 0
    · refine ⟨1, one_pos, fun τ hτ_mem _ => ?_⟩
      have hτpos : 0 < τ := hτ_mem
      rw [Real.dist_eq]
      have h1 := hbd τ hτpos
      have hmul0 : (d : ℝ) * τ * Real.log (1 / pmin) = 0 := by
        calc (d : ℝ) * τ * Real.log (1 / pmin) = τ * ((d : ℝ) * Real.log (1 / pmin)) := by ring
          _ = 0 := by rw [hC0, mul_zero]
      linarith
    · have hCpos : 0 < (d : ℝ) * Real.log (1 / pmin) :=
        lt_of_le_of_ne (mul_nonneg (Nat.cast_nonneg d) hlognn) (Ne.symm hC0)
      refine ⟨ε / ((d : ℝ) * Real.log (1 / pmin)), div_pos hε hCpos, fun τ hτ_mem hdist => ?_⟩
      have hτpos : 0 < τ := hτ_mem
      rw [Real.dist_eq, sub_zero, abs_of_pos hτpos] at hdist
      rw [Real.dist_eq]
      have h1 := hbd τ hτpos
      have h2 : τ * ((d : ℝ) * Real.log (1 / pmin)) < ε := (lt_div_iff₀ hCpos).mp hdist
      linarith
  · -- (2d) Robust winner preservation under strict margin gap
    intro actor k q q_hat w ε hε hgap b hbw
    have hqw : |actor.sign * q_hat w - actor.sign * q w| ≤ ε := by
      have : actor.sign * q_hat w - actor.sign * q w = actor.sign * (q_hat w - q w) := by ring
      rw [this, abs_mul, abs_actor_sign, one_mul]; exact hε w
    have hqb : |actor.sign * q_hat b - actor.sign * q b| ≤ ε := by
      have : actor.sign * q_hat b - actor.sign * q b = actor.sign * (q_hat b - q b) := by ring
      rw [this, abs_mul, abs_actor_sign, one_mul]; exact hε b
    have hw1 := (abs_le.mp hqw).1
    have hb2 := (abs_le.mp hqb).2
    linarith [hgap b hbw]
  · -- (2e) Symmetric-tie failure of singleton invariance
    dsimp only
    constructor
    · ext a
      simp only [optActions, Set.mem_setOf_eq, Set.mem_univ, iff_true]
      intro b; fin_cases a <;> fin_cases b <;> simp
    · rintro ⟨sel, hsel⟩
      have hcomp : (![0, 0] : Fin 2 → ℝ) ∘ Equiv.swap (0 : Fin 2) 1 = ![0, 0] := by
        funext i; fin_cases i <;> simp [Equiv.swap_apply_left, Equiv.swap_apply_right]
      have hfix := hsel ![0, 0]
      rw [hcomp] at hfix
      generalize h : sel ![0, 0] = x at hfix
      fin_cases x
      · simp [Equiv.swap_apply_left] at hfix
      · simp [Equiv.swap_apply_right] at hfix
  · -- (3) Clamped-amplitude normalized oscillator tangent flow, Boltzmann weight equivariance, & oscContAmp bridge
    refine ⟨fun actor k p q hp hs => clampFlow_exact actor p q hp hs,
      fun actor k p p' q q' π hp hq t a => clampAmp_relabel_swap actor p p' q q' π hp hq t a⟩
  · -- (4a) Minimal 2×2 contingent-plan valley witness
    dsimp only
    let M_A : Fin 2 → Fin 2 → ℝ := ![![1, -1], ![-1, -1]]
    let M_B : Fin 2 → Fin 2 → ℝ := ![![1, -1], ![-1, 1]]
    let p2 : Fin 2 → ℝ := fun _ => 1 / 2
    let branchA : AdvTree 2 := .node .opp 1 p2 fun r => .node .own 1 p2 fun c => .leaf (M_A r c)
    let branchB : AdvTree 2 := .node .opp 1 p2 fun r => .node .own 1 p2 fun c => .leaf (M_B r c)
    let rootTree : AdvTree 3 := .node .own 1 p2 ![branchA, branchB]
    let coopA : AdvTree 2 := .node .own 1 p2 fun r => .node .own 1 p2 fun c => .leaf (M_A r c)
    let coopB : AdvTree 2 := .node .own 1 p2 fun r => .node .own 1 p2 fun c => .leaf (M_B r c)
    have hsup2 : ∀ f : Fin 2 → ℝ, Finset.univ.sup' Finset.univ_nonempty f = max (f 0) (f 1) := by
      intro f
      apply le_antisymm
      · rw [Finset.sup'_le_iff]; intro i _; fin_cases i
        · exact le_max_left _ _
        · exact le_max_right _ _
      · exact max_le (Finset.le_sup' f (Finset.mem_univ 0)) (Finset.le_sup' f (Finset.mem_univ 1))
    have hinf2 : ∀ f : Fin 2 → ℝ, Finset.univ.inf' Finset.univ_nonempty f = min (f 0) (f 1) := by
      intro f
      apply le_antisymm
      · exact le_min (Finset.inf'_le f (Finset.mem_univ 0)) (Finset.inf'_le f (Finset.mem_univ 1))
      · rw [Finset.le_inf'_iff]; intro i _; fin_cases i
        · exact min_le_left _ _
        · exact min_le_right _ _
    have hcoopA : hardVal coopA = 1 := by
      simp only [coopA, hardVal, hardBackup, hsup2, M_A, Matrix.cons_val_zero, Matrix.cons_val_one]
      norm_num
    have hcoopB : hardVal coopB = 1 := by
      simp only [coopB, hardVal, hardBackup, hsup2, M_B, Matrix.cons_val_zero, Matrix.cons_val_one]
      norm_num
    have hbrA : hardVal branchA = -1 := by
      simp only [branchA, hardVal, hardBackup, hsup2, hinf2, M_A, Matrix.cons_val_zero, Matrix.cons_val_one]
      norm_num
    have hbrB : hardVal branchB = 1 := by
      simp only [branchB, hardVal, hardBackup, hsup2, hinf2, M_B, Matrix.cons_val_zero, Matrix.cons_val_one]
      norm_num
    have hroot : hardVal rootTree = 1 := by
      simp only [rootTree, hardVal, hardBackup, hsup2, Matrix.cons_val_zero, Matrix.cons_val_one, hbrA, hbrB]
      norm_num
    have hvA : ValidBase (1 / 2) branchA :=
      ⟨fun _ => by norm_num, fun _ => le_refl _, by simp [p2],
        fun _ => ⟨fun _ => by norm_num, fun _ => le_refl _, by simp [p2],
          fun _ => trivial⟩⟩
    have hvB : ValidBase (1 / 2) branchB :=
      ⟨fun _ => by norm_num, fun _ => le_refl _, by simp [p2],
        fun _ => ⟨fun _ => by norm_num, fun _ => le_refl _, by simp [p2],
          fun _ => trivial⟩⟩
    refine ⟨by norm_num, by norm_num, hcoopA, hcoopB, hbrA, hbrB, hroot, ?_, ?_,
      by norm_num, by linarith, ?_⟩
    · intro c; fin_cases c
      · exact ⟨1, by simp⟩
      · exact ⟨0, by simp⟩
    · intro r; fin_cases r <;> simp
    · intro τ hτ hgap
      have h12 : (1 / (1 / 2 : ℝ)) = 2 := by norm_num
      have hbdA := softVal_hardVal_uniform_bound branchA (1 / 2) τ (by norm_num) (by norm_num) hτ hvA
      have hbdB := softVal_hardVal_uniform_bound branchB (1 / 2) τ (by norm_num) (by norm_num) hτ hvB
      rw [hbrA, h12] at hbdA
      rw [hbrB, h12] at hbdB
      push_cast at hbdA hbdB
      exact ⟨by linarith [(abs_le.mp hbdA).2], by linarith [(abs_le.mp hbdB).1]⟩
  · -- (4b) Positive softVal is NOT a forced-win certificate
    exact soft_pos_not_forced_win
  · -- (4c) Paired living changing-bond witness (ProspectiveBasinCorrelatedSurvivalAndRimStability)
    intro P hP
    dsimp only
    have hpb := prospective_multibasin_reafferent_dip_and_recovery_ascent.2 P hP
    obtain ⟨_, _, _, hF1, hF2, _, _, hFk2, hFmyo⟩ := hpb
    have hne_k : openLawBondStep P (1 / 10) 10 (fun _ => 1) gBasin
        (singleSiteAlignStep gBasin ![1, 3, 4] (Function.update ![0, Real.pi, 0, 0] 3 Real.pi) 2) ![1, 3, 4] ≠
        ![1, 3, 4] := by
      intro heq
      rw [heq] at hFk2
      exact lt_irrefl _ hFk2
    refine ⟨rfl, ?_, ?_⟩
    · intro r
      have h1r : (1 - r : Fin 2) ≠ r := by fin_cases r <;> decide
      have hMB_same : (![![1, -1], ![-1, 1]] : Fin 2 → Fin 2 → ℝ) r r = 1 := by
        fin_cases r <;> simp
      have hMB_diff : (![![1, -1], ![-1, 1]] : Fin 2 → Fin 2 → ℝ) r (1 - r) = -1 := by
        fin_cases r <;> simp
      refine ⟨hMB_same, hMB_diff, hF1, by linarith, ?_, ?_, ?_, ?_, ?_⟩
      · simp only [↓reduceIte]; exact hF2
      · simp only [if_neg h1r]; exact hF1
      · simp only [↓reduceIte]; exact hFk2
      · simp only [↓reduceIte]; exact hne_k
      · simp only [↓reduceIte]; exact hFmyo
    · intro E_ext E_int n m η_ext η_int A c_vec reg lam_ext lam_int Δφ_int st₀ hc T
      exact (prospective_multibasin_reafferent_dip_and_recovery_ascent.1 P η_ext η_int A c_vec reg
        lam_ext lam_int Δφ_int st₀ hc).1 T
  · -- (5a) Nested certificate telescoping stopping bound
    intro T P c hc hP hstep
    have htel := telescoping_bound T P c fun i hi => (hstep i hi).le
    have h1 : (T : ℝ) * c ≤ 1 - P 0 := by linarith [(hP T).2]
    have hdiv : (T : ℝ) ≤ (1 - P 0) / c := (le_div_iff₀ hc).mpr h1
    have hfl : T ≤ Nat.floor ((1 - P 0) / c) := Nat.le_floor hdiv
    exact ⟨htel, h1, hfl, Nat.add_le_add_right hfl 1⟩
  · -- (5b) Descending natural-number fuel budget termination
    intro B
    induction B using Nat.strong_induction_on with
    | h B ih =>
      intro fuel h0 hdec
      by_cases hB0 : B = 0
      · subst hB0; exact ⟨0, le_refl 0, h0⟩
      · have hf1_lt : fuel 1 < B := h0 ▸ hdec 0 (h0.symm ▸ hB0)
        obtain ⟨T', hT'le, hT'0⟩ := ih (fuel 1) hf1_lt (fun t => fuel (t + 1)) rfl
          (fun t ht => hdec (t + 1) ht)
        exact ⟨T' + 1, by omega, hT'0⟩
  · -- (5c) Initial flat nested certificate counterexample (1-shell greedy stops too early)
    dsimp only
    refine ⟨fun n => ?_, ?_, ?_, ?_⟩
    · by_cases h1 : n ≤ 1
      · by_cases h2 : n + 1 ≤ 1
        · simp [h1, h2]
        · simp [h1, h2]
      · have h2 : ¬ (n + 1 ≤ 1) := by omega
        simp [h1, h2]
    · norm_num
    · norm_num
    · norm_num

end Target2

/-! ## Section 3 — Private Helpers & Target III (`selective_depth_risk_and_parent_noninterference`) -/

section Target3

private lemma selRisk_sub_const {ι : Type} [Fintype ι] (w L₀ L₁ c g : ι → ℝ) (q : ℝ) :
    selRisk w L₀ L₁ c g - selRisk w L₀ L₁ c (fun _ => q) =
      -avg w (fun i => (g i - q) * depthBenefit L₀ L₁ c i) := by
  unfold selRisk avg
  rw [← Finset.sum_sub_distrib, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

private lemma selRisk_eq_bool_selected_loss {ι : Type} [Fintype ι] (w L₀ L₁ c : ι → ℝ) (g : ι → Bool) :
    selRisk w L₀ L₁ c (fun i => if g i then 1 else 0) =
      avg w (fun i => if g i then L₁ i + c i else L₀ i) := by
  unfold selRisk depthBenefit avg
  refine Finset.sum_congr rfl fun i _ => ?_
  dsimp only
  cases g i
  · simp
  · simp only [↓reduceIte]; ring

private lemma selRisk_cell_decomp {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq κ]
    (w L₀ L₁ c : ι → ℝ) (H : ι → κ) (g_H : κ → ℝ) (hw : ∀ i, 0 ≤ w i) :
    selRisk w L₀ L₁ c (fun i => g_H (H i)) =
      avg w L₀ - ∑ k : κ, g_H k * (cellMass w H k * condMean w (depthBenefit L₀ L₁ c) H k) := by
  have hcell_mul : ∀ k : κ,
      cellMass w H k * condMean w (depthBenefit L₀ L₁ c) H k =
        ∑ i : ι, if H i = k then w i * depthBenefit L₀ L₁ c i else 0 := by
    intro k
    by_cases hk : cellMass w H k = 0
    · rw [hk, zero_mul]
      symm
      refine Finset.sum_eq_zero fun i _ => ?_
      by_cases hik : H i = k
      · have hwi0 : w i = 0 := by
          have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => by
            split_ifs
            · exact hw j
            · exact le_refl 0)).mp hk i (Finset.mem_univ i)
          rwa [if_pos hik] at hall
        rw [if_pos hik, hwi0, zero_mul]
      · rw [if_neg hik]
    · unfold condMean
      rw [if_neg hk, mul_div_cancel₀ _ hk]
  have hsum_cells : (∑ k : κ, g_H k * (cellMass w H k * condMean w (depthBenefit L₀ L₁ c) H k)) =
      avg w (fun i => g_H (H i) * depthBenefit L₀ L₁ c i) := by
    have h1 : (∑ k : κ, g_H k * (cellMass w H k * condMean w (depthBenefit L₀ L₁ c) H k)) =
        ∑ k : κ, ∑ i : ι, if H i = k then g_H k * (w i * depthBenefit L₀ L₁ c i) else 0 := by
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [hcell_mul k, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      split_ifs <;> ring
    rw [h1, Finset.sum_comm]
    unfold avg
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_ite_eq Finset.univ (H i)]
    simp only [Finset.mem_univ, ↓reduceIte]
    ring
  rw [hsum_cells]
  unfold selRisk avg
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

private lemma runInternal_invariants {V E A : ℕ} (ops : List (InternalOp V E A)) (st : PlanMachine V E A) :
    (runInternal ops st).parent = st.parent ∧
    (runInternal ops st).dose = st.dose + (ops.map InternalOp.cost).sum ∧
    ((∀ op ∈ ops, 0 ≤ op.cost) → st.dose ≤ (runInternal ops st).dose) := by
  induction ops generalizing st with
  | nil => simp [runInternal]
  | cons op rest ih =>
    have h1 : (stepInternal op st).parent = st.parent := by
      cases op <;> rfl
    have h2 : (stepInternal op st).dose = st.dose + op.cost := by
      cases op <;> rfl
    obtain ⟨hp, hd, hmono⟩ := ih (stepInternal op st)
    refine ⟨hp.trans h1, ?_, ?_⟩
    · simp only [runInternal, List.map_cons, List.sum_cons, hd, h2]
      ring
    · intro hnn
      have hstep : st.dose ≤ (stepInternal op st).dose := by
        rw [h2]; linarith [hnn op (List.mem_cons_self ..)]
      exact hstep.trans (hmono fun o ho => hnn o (List.mem_cons_of_mem op ho))

private lemma runInternal_append {V E A : ℕ} (ops₁ ops₂ : List (InternalOp V E A))
    (st : PlanMachine V E A) :
    runInternal (ops₁ ++ ops₂) st = runInternal ops₂ (runInternal ops₁ st) := by
  induction ops₁ generalizing st with
  | nil => rfl
  | cons op _ ih => exact ih (stepInternal op st)

/-- **Target III (`selective_depth_risk_and_parent_noninterference`, §4.3, `.mathematics`):**
Establishes the exact selective-depth risk biconditionals, Boolean selected-loss identity,
unequal-cost matched randomized baseline, optimal unconstrained cell decision rule, all three
concrete action-level role-mirrored nonvacuity/harm witnesses (positive selective gain,
reversed-loss harm, and omitted-reply model-error harm under nontrivial action bijection
`Equiv.swap 0 1`), and full inductive parent noninterference over the 10-constructor planning
state machine:
1. **Selective-Depth Risk Biconditionals, Boolean Selected-Loss Identity, Matched `q` & Optimal
   Cell Policy:** Proves all three exact biconditionals (`R(g) < R(0) ↔ E[g D] > 0`,
   `R(g) < R(1) ↔ E[(1 - g) D] < 0`, `R(g) < R(q) ↔ E[(g - q) D] > 0`), the exact Boolean
   selected-loss expectation identity (`selRisk` on a `{0, 1}`-indicator equals
   `E[if gb then L₁ + c else L₀]`), exact expected-cost matching `q = E[g c] / E[c] ∈ [0, 1]`
   for general unequal costs (`E[c] > 0`), and weak/strict optimality of the cell-mean sign rule
   `g_opt(k) = 1{E[D | H = k] > 0}`.
2. **Concrete Action-Level Role-Mirrored Nonvacuity & Failure Witnesses (`π = Equiv.swap 0 1`):**
   - Positive witness (`L₀ = (1,0,0,0), L₁ = (0,0,0,0), c = 1/4`): `R(g) = 1/16 < R(0) = R(1) = R(1/4) = 1/4`,
     both on `Fin 4` and on the equally weighted `Bool × Fin 4` role-mirrored action-loss table
     (carrying explicit action bijection `π`, role-equivariant `lossMirr` & policies `act₀, act₁`,
     and all baseline equalities);
   - Reversed-loss negative witness (swapping shallow/deep policies on the same action-loss table):
     `R(g) = 5/16 > R(0) = 0` (and `R(1/4) = 1/8`, `R(1) = 1/2`), hurting on both `Fin 4` and `Bool × Fin 4`;
   - Omitted-reply model-error witness (role-mirrored via `Equiv.swap 0 1`): safe shallow draw `0`
     vs. risky `(1, -1)` where omitting `-1` predicts `+1` and realizes `-1 < 0`.
3. **Inductive Parent Noninterference Over Explicit 10-Constructor State Machine:** Structural
   induction over every finite list of internal ops (`birth`, `expansion`, `relaxation`,
   `adversarialReturn`, `hold`, `reject`, `exhaustion`, `discard`) proving exact parent projection
   invariance (`parent' = parent`, zero fresh `authEpoch`), exact dose additivity (and monotonicity
   when step costs are nonnegative), and exact restoration of `(parent, scratch, trace)` after
   `discard` from a clean resting state (`st.scratch = cleanScratch st.parent ∧ st.trace = []`);
   paired with a causal living `Spine.clr` witness (starting from `cleanScratch p₀`, consistent
   anti-aligned phases `z_anti = ![0, π]`, common bond-derived readout `scratchBondPref` showing
   live `η = 1/4` moves scratch `k` and reverses preference while the matched frozen `η = 0`
   control with identical readout/phases/dose does NOT reverse preference, plus exact discard
   restoration on the witness itself), an explicit `illegalFeedbackStep` breaking invariance,
   and trusted external `externalCommit`/`realAdmission` witnesses moving `parent` and incrementing
   `authEpoch` (authentication and outcome provenance are interface premises). -/
theorem selective_depth_risk_and_parent_noninterference :
    -- (1) Exact selRisk biconditionals, Boolean selected-loss identity, unequal-cost matched q, & optimal cell decision
    ((∀ {ι : Type} [Fintype ι] (w L₀ L₁ c g : ι → ℝ) (q : ℝ),
        let D := depthBenefit L₀ L₁ c
        (selRisk w L₀ L₁ c g < selRisk w L₀ L₁ c (fun _ => 0) ↔ 0 < avg w (fun i => g i * D i)) ∧
        (selRisk w L₀ L₁ c g < selRisk w L₀ L₁ c (fun _ => 1) ↔ avg w (fun i => (1 - g i) * D i) < 0) ∧
        (selRisk w L₀ L₁ c g < selRisk w L₀ L₁ c (fun _ => q) ↔ 0 < avg w (fun i => (g i - q) * D i)) ∧
        (∀ gb : ι → Bool,
          selRisk w L₀ L₁ c (fun i => if gb i then 1 else 0) =
            avg w (fun i => if gb i then L₁ i + c i else L₀ i))) ∧
     (∀ {ι : Type} [Fintype ι] (w c g : ι → ℝ),
        (∀ i, 0 ≤ w i) → (∀ i, 0 ≤ c i) → (∀ i, 0 ≤ g i ∧ g i ≤ 1) → 0 < avg w c →
        let q := avg w (fun i => g i * c i) / avg w c
        0 ≤ q ∧ q ≤ 1 ∧ avg w (fun i => g i * c i) = q * avg w c ∧
        (∀ c₀ : ℝ, (∀ i, c i = c₀) → avg w (fun _ => 1) = 1 → q = avg w g)) ∧
     (∀ {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq κ]
        (w L₀ L₁ c : ι → ℝ) (H : ι → κ),
        (∀ i, 0 ≤ w i) →
        let D := depthBenefit L₀ L₁ c
        let g_opt : κ → ℝ := fun k => if 0 < condMean w D H k then 1 else 0
        (∀ g_H : κ → ℝ, (∀ k, 0 ≤ g_H k ∧ g_H k ≤ 1) →
          selRisk w L₀ L₁ c (fun i => g_opt (H i)) ≤ selRisk w L₀ L₁ c (fun i => g_H (H i))) ∧
        (∀ g_H : κ → ℝ, (∀ k, 0 ≤ g_H k ∧ g_H k ≤ 1) →
          (∃ k : κ, 0 < cellMass w H k ∧ condMean w D H k ≠ 0 ∧ g_H k ≠ g_opt k) →
          selRisk w L₀ L₁ c (fun i => g_opt (H i)) < selRisk w L₀ L₁ c (fun i => g_H (H i))))) ∧
    -- (2) Concrete action-level role-mirrored nonvacuity witnesses (positive selective depth, reversed-loss harm, & omitted-reply model error)
    ((let w4 : Fin 4 → ℝ := fun _ => 1 / 4
      let L₀ : Fin 4 → ℝ := ![1, 0, 0, 0]
      let L₁ : Fin 4 → ℝ := ![0, 0, 0, 0]
      let c4 : Fin 4 → ℝ := fun _ => 1 / 4
      let g4 : Fin 4 → ℝ := ![1, 0, 0, 0]
      let L₀_rev : Fin 4 → ℝ := ![0, 0, 0, 0]
      let L₁_rev : Fin 4 → ℝ := ![1, 0, 0, 0]
      let π : Fin 2 ≃ Fin 2 := Equiv.swap 0 1
      let lossBase : Fin 4 → Fin 2 → ℝ := fun s a => if s = 0 ∧ a = 0 then 1 else 0
      let lossMirr : Bool → Fin 4 → Fin 2 → ℝ := fun r s a => if r then lossBase s (π a) else lossBase s a
      let act₀ : Bool → Fin 4 → Fin 2 := fun r _ => if r then π 0 else 0
      let act₁ : Bool → Fin 4 → Fin 2 := fun r _ => if r then π 1 else 1
      let w8 : Bool × Fin 4 → ℝ := fun _ => 1 / 8
      let L₀_m : Bool × Fin 4 → ℝ := fun p => lossMirr p.1 p.2 (act₀ p.1 p.2)
      let L₁_m : Bool × Fin 4 → ℝ := fun p => lossMirr p.1 p.2 (act₁ p.1 p.2)
      let c8 : Bool × Fin 4 → ℝ := fun p => c4 p.2
      let g8 : Bool × Fin 4 → ℝ := fun p => g4 p.2
      -- 4-state positive witness: 1/16 < 1/4 = 1/4 = 1/4
      selRisk w4 L₀ L₁ c4 g4 = 1 / 16 ∧
      selRisk w4 L₀ L₁ c4 (fun _ => 0) = 1 / 4 ∧
      selRisk w4 L₀ L₁ c4 (fun _ => 1) = 1 / 4 ∧
      selRisk w4 L₀ L₁ c4 (fun _ => 1 / 4) = 1 / 4 ∧
      -- 4-state reversed-loss negative witness: 5/16 > 0
      selRisk w4 L₀_rev L₁_rev c4 g4 = 5 / 16 ∧
      selRisk w4 L₀_rev L₁_rev c4 (fun _ => 0) = 0 ∧
      -- Explicit action-level role correspondence on Bool × Fin 4 with nontrivial bijection π = Equiv.swap 0 1
      (∀ r s a, lossMirr (!r) s (π a) = lossMirr r s a) ∧
      (∀ r s, act₀ (!r) s = π (act₀ r s)) ∧
      (∀ r s, act₁ (!r) s = π (act₁ r s)) ∧
      (∀ r s, L₀_m (!r, s) = L₀_m (r, s) ∧ L₁_m (!r, s) = L₁_m (r, s)) ∧
      -- 8-state role-mirrored positive witness with ALL baselines: 1/16 < 1/4 = 1/4 = 1/4
      selRisk w8 L₀_m L₁_m c8 g8 = 1 / 16 ∧
      selRisk w8 L₀_m L₁_m c8 (fun _ => 0) = 1 / 4 ∧
      selRisk w8 L₀_m L₁_m c8 (fun _ => 1) = 1 / 4 ∧
      selRisk w8 L₀_m L₁_m c8 (fun _ => 1 / 4) = 1 / 4 ∧
      -- 8-state role-mirrored reversed-loss negative witness (swapped policies) with ALL baselines
      selRisk w8 L₁_m L₀_m c8 g8 = 5 / 16 ∧
      selRisk w8 L₁_m L₀_m c8 (fun _ => 0) = 0 ∧
      selRisk w8 L₁_m L₀_m c8 (fun _ => 1 / 4) = 1 / 8 ∧
      selRisk w8 L₁_m L₀_m c8 (fun _ => 1) = 1 / 2) ∧
     -- Role-mirrored omitted-reply model-error harm witness with nontrivial action bijection Equiv.swap 0 1
     (let π : Fin 2 ≃ Fin 2 := Equiv.swap 0 1
      let U_base : Fin 2 → Fin 2 → ℝ := fun a => if a = 0 then ![0, 0] else ![1, -1]
      let U_true : Bool → Fin 2 → Fin 2 → ℝ := fun r a => if r then U_base (π a) else U_base a
      let U_model : Bool → Fin 2 → ℝ := fun r a => U_true r a 0
      let worstVal : Bool → Fin 2 → ℝ := fun r a => hardBackup .opp (U_true r a)
      -- Role equivariance under (r ↦ !r, a ↦ π a)
      (∀ r a rep, U_true (!r) (π a) rep = U_true r a rep) ∧
      (∀ r a, U_model (!r) (π a) = U_model r a) ∧
      (∀ r a, worstVal (!r) (π a) = worstVal r a) ∧
      -- Omitted reply makes model pick risky action (1 on false, 0 = π 1 on true) realizing -1 < 0 = safe shallow draw
      U_model false 0 < U_model false 1 ∧
      worstVal false 1 = -1 ∧ worstVal false 0 = 0 ∧
      U_model true 1 < U_model true 0 ∧
      worstVal true 0 = -1 ∧ worstVal true 1 = 0)) ∧
    -- (3) Inductive parent noninterference, dose additivity/monotonicity, clean-start discard restoration, causal living vs frozen scratch witness, illegal feedback, & external commit
    ((∀ {V E A : ℕ} (ops : List (InternalOp V E A)) (st : PlanMachine V E A),
        (runInternal ops st).parent = st.parent ∧
        (runInternal ops st).parent.authEpoch = st.parent.authEpoch ∧
        (runInternal ops st).dose = st.dose + (ops.map InternalOp.cost).sum ∧
        ((∀ op ∈ ops, 0 ≤ op.cost) → st.dose ≤ (runInternal ops st).dose)) ∧
     (∀ {V E A : ℕ} (ops : List (InternalOp V E A)) (st : PlanMachine V E A) (c_disc : ℝ),
        st.scratch = cleanScratch st.parent → st.trace = [] →
        let st' := runInternal (ops ++ [.discard c_disc]) st
        st'.parent = st.parent ∧ st'.scratch = st.scratch ∧ st'.trace = st.trace ∧
        st'.dose = st.dose + (ops.map InternalOp.cost).sum + c_disc) ∧
     (let p₀ : ParentState 2 1 := { phi := ![0, Real.pi], K := ![1], authEpoch := 0 }
      let st₀ : PlanMachine 2 1 2 :=
        { parent := p₀, scratch := cleanScratch p₀, dose := 0, trace := [] }
      let z_anti : Fin 2 → ℝ := ![0, Real.pi]
      let readout : (Fin 2 → ℝ) → (Fin 1 → ℝ) → Fin 2 → ℝ := fun _ k => scratchBondPref k
      let kStep : ℝ → Fin 1 → ℝ := fun η =>
        ![p₀.K 0 + Spine.clr η (1 / 4) (z_anti 1 - z_anti 0) (p₀.K 0)]
      let ops_base : List (InternalOp 2 1 2) :=
        [.birth (1 / 10), .adversarialReturn readout (1 / 10)]
      let ops_branch : ℝ → List (InternalOp 2 1 2) := fun η =>
        ops_base ++
        [.expansion ⟨1, 1, .opp, false, none⟩ z_anti (1 / 10),
         .relaxation z_anti (kStep η) (1 / 10),
         .adversarialReturn readout (1 / 10)]
      let k_live : Fin 1 → ℝ := kStep (1 / 4)
      let k_frozen : Fin 1 → ℝ := kStep 0
      let st_base := runInternal ops_base st₀
      let st_live := runInternal (ops_branch (1 / 4)) st₀
      let st_frozen := runInternal (ops_branch 0) st₀
      let st_live_disc := runInternal (ops_branch (1 / 4) ++ [.discard (1 / 10)]) st₀
      let st_bad := illegalFeedbackStep k_live (1 / 10) st₀
      let st_ext := stepPlan (.external (.externalCommit k_live (1 / 10))) st₀
      let st_adm := stepPlan (.external (.realAdmission ![Real.pi, 0] k_live (1 / 10))) st₀
      -- Clean start & consistent anti-aligned scratch phase difference Δ = π
      st₀.scratch = cleanScratch p₀ ∧ st₀.trace = [] ∧
      z_anti 1 - z_anti 0 = Real.pi ∧
      -- Baseline shallow readout prefers action 0 before relaxation
      st_base.scratch.pref = scratchBondPref p₀.K ∧
      st_base.scratch.pref 1 < st_base.scratch.pref 0 ∧
      st_base.parent = p₀ ∧
      -- Live η = 1/4 run: Spine.clr moves scratch k, bond-derived readout reverses preference, parent untouched
      0 < k_live 0 ∧ k_live 0 ≠ p₀.K 0 ∧
      st_live.scratch.z = z_anti ∧
      st_live.scratch.k = k_live ∧
      st_live.scratch.pref = scratchBondPref st_live.scratch.k ∧
      st_live.scratch.pref 0 < st_live.scratch.pref 1 ∧
      st_live.parent = p₀ ∧ st_live.parent.authEpoch = p₀.authEpoch ∧
      st_live.dose = 1 / 2 ∧
      -- Matched frozen η = 0 control (identical st₀, z_anti, readout, trace, dose): k fixed & preference does NOT reverse
      k_frozen = p₀.K ∧
      st_frozen.scratch.z = z_anti ∧
      st_frozen.scratch.k = p₀.K ∧
      st_frozen.scratch.pref = scratchBondPref st_frozen.scratch.k ∧
      st_frozen.scratch.pref 1 < st_frozen.scratch.pref 0 ∧
      st_frozen.parent = p₀ ∧
      st_frozen.dose = st_live.dose ∧
      -- Exact discard restoration on the live witness itself
      st_live_disc.parent = st₀.parent ∧
      st_live_disc.scratch = st₀.scratch ∧
      st_live_disc.trace = st₀.trace ∧
      st_live_disc.dose = 3 / 5 ∧
      -- Illegal feedback breaks parent invariance
      st_bad.parent ≠ p₀ ∧ st_bad.parent.K = k_live ∧
      -- Trusted externalCommit & realAdmission move parent and increment authEpoch
      st_ext.parent.K = k_live ∧ st_ext.parent.K ≠ p₀.K ∧
      st_ext.parent.authEpoch = p₀.authEpoch + 1 ∧
      st_adm.parent.K = k_live ∧ st_adm.parent.phi = ![Real.pi, 0] ∧
      st_adm.parent.authEpoch = p₀.authEpoch + 1)) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩
  · -- (1a) All three exact selRisk biconditionals & Boolean selected-loss identity
    intro ι _ w L₀ L₁ c g q
    dsimp only
    have hq := selRisk_sub_const w L₀ L₁ c g q
    have h0 := selRisk_sub_const w L₀ L₁ c g 0
    have h1 := selRisk_sub_const w L₀ L₁ c g 1
    have hneg1 : avg w (fun i => (g i - 1) * depthBenefit L₀ L₁ c i) =
        -avg w (fun i => (1 - g i) * depthBenefit L₀ L₁ c i) := by
      unfold avg; rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun i _ => by ring
    refine ⟨?_, ?_, ?_, fun gb => selRisk_eq_bool_selected_loss w L₀ L₁ c gb⟩
    · simp only [sub_zero] at h0
      constructor <;> intro h <;> linarith
    · rw [hneg1, neg_neg] at h1
      constructor <;> intro h <;> linarith
    · constructor <;> intro h <;> linarith
  · -- (1b) Unequal-cost matched q ∈ [0, 1] & equal-cost specialization q = E[g]
    intro ι _ w c g hw hc hg hpos
    dsimp only
    have hnum_nn : 0 ≤ avg w (fun i => g i * c i) :=
      Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (mul_nonneg (hg i).1 (hc i))
    have hnum_le : avg w (fun i => g i * c i) ≤ avg w c := by
      unfold avg
      refine Finset.sum_le_sum fun i _ => ?_
      have h1 : g i * c i ≤ c i := by nlinarith [(hg i).2, hc i]
      exact mul_le_mul_of_nonneg_left h1 (hw i)
    refine ⟨div_nonneg hnum_nn hpos.le, (div_le_one hpos).mpr hnum_le, (div_mul_cancel₀ _ hpos.ne').symm, ?_⟩
    intro c₀ hc₀ hsum1
    have hc_eq : avg w c = c₀ := by
      have : avg w c = c₀ * avg w (fun _ => 1) := by
        unfold avg; rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun i _ => by rw [hc₀ i]; ring
      rw [this, hsum1, mul_one]
    have hgc_eq : avg w (fun i => g i * c i) = avg w g * c₀ := by
      unfold avg; rw [Finset.sum_mul]; refine Finset.sum_congr rfl fun i _ => by dsimp only; rw [hc₀ i]; ring
    have hc₀_ne : c₀ ≠ 0 := by rw [← hc_eq]; exact hpos.ne'
    rw [hgc_eq, hc_eq, mul_div_cancel_right₀ _ hc₀_ne]
  · -- (1c) Optimal unconstrained cell decision from cell-mean sign (weak & strict)
    intro ι κ _ _ _ w L₀ L₁ c H hw
    dsimp only
    let D := depthBenefit L₀ L₁ c
    let g_opt : κ → ℝ := fun k => if 0 < condMean w D H k then 1 else 0
    have hterm_le : ∀ (g_H : κ → ℝ), (∀ k, 0 ≤ g_H k ∧ g_H k ≤ 1) → ∀ k : κ,
        g_H k * (cellMass w H k * condMean w D H k) ≤ g_opt k * (cellMass w H k * condMean w D H k) := by
      intro g_H hg k
      have hcm_nn : 0 ≤ cellMass w H k :=
        Finset.sum_nonneg fun i _ => by split_ifs <;> [exact hw i; exact le_refl 0]
      dsimp only [g_opt]
      by_cases hpos : 0 < condMean w D H k
      · rw [if_pos hpos, one_mul]
        exact mul_le_of_le_one_left (mul_nonneg hcm_nn hpos.le) (hg k).2
      · rw [if_neg hpos, zero_mul]
        have hle0 : cellMass w H k * condMean w D H k ≤ 0 :=
          mul_nonpos_of_nonneg_of_nonpos hcm_nn (not_lt.mp hpos)
        exact mul_nonpos_of_nonneg_of_nonpos (hg k).1 hle0
    refine ⟨fun g_H hg => ?_, fun g_H hg ⟨k₀, hmass, hne0, hne_g⟩ => ?_⟩
    · rw [selRisk_cell_decomp w L₀ L₁ c H g_opt hw, selRisk_cell_decomp w L₀ L₁ c H g_H hw]
      linarith [Finset.sum_le_sum fun k (_ : k ∈ Finset.univ) => hterm_le g_H hg k]
    · rw [selRisk_cell_decomp w L₀ L₁ c H g_opt hw, selRisk_cell_decomp w L₀ L₁ c H g_H hw]
      have hstrict_k₀ : g_H k₀ * (cellMass w H k₀ * condMean w D H k₀) <
          g_opt k₀ * (cellMass w H k₀ * condMean w D H k₀) := by
        dsimp only [g_opt] at hne_g ⊢
        by_cases hpos : 0 < condMean w D H k₀
        · rw [if_pos hpos] at hne_g ⊢
          have hlt1 : g_H k₀ < 1 := lt_of_le_of_ne (hg k₀).2 hne_g
          have hprod : 0 < cellMass w H k₀ * condMean w D H k₀ := mul_pos hmass hpos
          nlinarith
        · rw [if_neg hpos] at hne_g ⊢
          have hgt0 : 0 < g_H k₀ := lt_of_le_of_ne (hg k₀).1 (Ne.symm hne_g)
          have hlt0 : condMean w D H k₀ < 0 := lt_of_le_of_ne (not_lt.mp hpos) hne0
          have hprod : cellMass w H k₀ * condMean w D H k₀ < 0 := mul_neg_of_pos_of_neg hmass hlt0
          nlinarith
      have hsum_lt : (∑ k : κ, g_H k * (cellMass w H k * condMean w D H k)) <
          ∑ k : κ, g_opt k * (cellMass w H k * condMean w D H k) :=
        Finset.sum_lt_sum (fun k _ => hterm_le g_H hg k) ⟨k₀, Finset.mem_univ k₀, hstrict_k₀⟩
      linarith
  · -- (2a) Concrete 4-state & 8-state action-level role-mirrored positive & reversed-loss witnesses
    dsimp only
    let π : Fin 2 ≃ Fin 2 := Equiv.swap 0 1
    let lossBase : Fin 4 → Fin 2 → ℝ := fun s a => if s = 0 ∧ a = 0 then 1 else 0
    let lossMirr : Bool → Fin 4 → Fin 2 → ℝ := fun r s a => if r then lossBase s (π a) else lossBase s a
    let act₀ : Bool → Fin 4 → Fin 2 := fun r _ => if r then π 0 else 0
    let act₁ : Bool → Fin 4 → Fin 2 := fun r _ => if r then π 1 else 1
    have hloss_eq : ∀ r s a, lossMirr (!r) s (π a) = lossMirr r s a := by
      intro r s a
      cases r <;> simp [lossMirr, π, Equiv.swap_apply_self]
    have hact0_eq : ∀ r s, act₀ (!r) s = π (act₀ r s) := by
      intro r s
      cases r <;> simp [act₀, π]
    have hact1_eq : ∀ r s, act₁ (!r) s = π (act₁ r s) := by
      intro r s
      cases r <;> simp [act₁, π]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, hloss_eq, hact0_eq, hact1_eq, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · unfold selRisk depthBenefit avg; simp [Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fin.sum_univ_four]
    · unfold selRisk depthBenefit avg; simp [Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fin.sum_univ_four]
    · intro r s
      cases r <;> simp
    · unfold selRisk depthBenefit avg; simp [Fintype.sum_prod_type, Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fintype.sum_prod_type, Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fintype.sum_prod_type, Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fintype.sum_prod_type, Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fintype.sum_prod_type, Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fintype.sum_prod_type, Fin.sum_univ_four]
    · unfold selRisk depthBenefit avg; simp [Fintype.sum_prod_type, Fin.sum_univ_four]; norm_num
    · unfold selRisk depthBenefit avg; simp [Fintype.sum_prod_type, Fin.sum_univ_four]; norm_num
  · -- (2b) Role-mirrored omitted-reply model-error harm witness
    dsimp only
    have hinf2 : ∀ f : Fin 2 → ℝ, Finset.univ.inf' Finset.univ_nonempty f = min (f 0) (f 1) := by
      intro f
      apply le_antisymm
      · exact le_min (Finset.inf'_le f (Finset.mem_univ 0)) (Finset.inf'_le f (Finset.mem_univ 1))
      · rw [Finset.le_inf'_iff]; intro i _; fin_cases i
        · exact min_le_left _ _
        · exact min_le_right _ _
    have hU_eq : ∀ r a rep,
        (if !r then (if Equiv.swap (0 : Fin 2) 1 (Equiv.swap (0 : Fin 2) 1 a) = 0 then (![0, 0] : Fin 2 → ℝ) else ![1, -1])
         else (if Equiv.swap (0 : Fin 2) 1 a = 0 then ![0, 0] else ![1, -1])) rep =
        (if r then (if Equiv.swap (0 : Fin 2) 1 a = 0 then ![0, 0] else ![1, -1])
         else (if a = 0 then ![0, 0] else ![1, -1])) rep := by
      intro r a rep
      cases r <;> simp [Equiv.swap_apply_self]
    refine ⟨hU_eq, fun r a => hU_eq r a 0, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro r a
      simp only [hardBackup, hinf2, hU_eq r a 0, hU_eq r a 1]
    · simp
    · simp [hardBackup, hinf2]
    · simp [hardBackup, hinf2]
    · simp [Equiv.swap_apply_left, Equiv.swap_apply_right]
    · simp [hardBackup, hinf2, Equiv.swap_apply_left]
    · simp [hardBackup, hinf2, Equiv.swap_apply_right]
  · -- (3a) Inductive parent projection invariance, dose additivity, & nonneg-cost monotonicity
    intro V E A ops st
    obtain ⟨hp, hd, hmono⟩ := runInternal_invariants ops st
    exact ⟨hp, congrArg ParentState.authEpoch hp, hd, hmono⟩
  · -- (3b) Exact restoration after discard from clean resting state
    intro V E A ops st c_disc hscr htr
    dsimp only
    rw [runInternal_append]
    obtain ⟨hp, hd, _⟩ := runInternal_invariants ops st
    simp [runInternal, stepInternal, hp, hd, hscr, htr, add_assoc]
  · -- (3c) Causal living vs frozen scratch witness (common readout, consistent phase Δ = π, clean discard), illegal feedback, & external commit
    dsimp only
    obtain ⟨hR0pos, hR0lt1⟩ := JointCoherenceAscent.R0_pos_lt_self 1 zero_lt_one
    have hz_diff : (![0, Real.pi] : Fin 2 → ℝ) 1 - (![0, Real.pi] : Fin 2 → ℝ) 0 = Real.pi := by
      simp
    have hk_live_eq : 1 + Spine.clr (1 / 4) (1 / 4) ((![0, Real.pi] : Fin 2 → ℝ) 1 - (![0, Real.pi] : Fin 2 → ℝ) 0) 1 =
        7 / 8 - Foundation.Bessel.R0 1 / 4 := by
      rw [hz_diff]; unfold Spine.clr; rw [Real.cos_pi]; ring
    have hk_froz_eq : 1 + Spine.clr 0 (1 / 4) ((![0, Real.pi] : Fin 2 → ℝ) 1 - (![0, Real.pi] : Fin 2 → ℝ) 0) 1 = 1 := by
      unfold Spine.clr; ring
    have hk_pos : 0 < 1 + Spine.clr (1 / 4) (1 / 4) ((![0, Real.pi] : Fin 2 → ℝ) 1 - (![0, Real.pi] : Fin 2 → ℝ) 0) 1 := by
      linarith
    have hk_ne : 1 + Spine.clr (1 / 4) (1 / 4) ((![0, Real.pi] : Fin 2 → ℝ) 1 - (![0, Real.pi] : Fin 2 → ℝ) 0) 1 ≠ 1 := by
      linarith
    have hk_froz_vec :
        (![1 + Spine.clr 0 (1 / 4) ((![0, Real.pi] : Fin 2 → ℝ) 1 - (![0, Real.pi] : Fin 2 → ℝ) 0) 1] : Fin 1 → ℝ) = ![1] := by
      ext i; fin_cases i; simpa using hk_froz_eq
    refine ⟨rfl, rfl, hz_diff,
      by simp [runInternal, stepInternal], ?_, by simp [runInternal, stepInternal],
      by simpa using hk_pos, by simpa using hk_ne,
      by simp [runInternal, stepInternal], by simp [runInternal, stepInternal],
      by simp [runInternal, stepInternal], ?_,
      by simp [runInternal, stepInternal], by simp [runInternal, stepInternal],
      by simp [runInternal, stepInternal]; norm_num,
      hk_froz_vec,
      by simp [runInternal, stepInternal], by simp [runInternal, stepInternal, Spine.clr],
      by simp [runInternal, stepInternal], ?_,
      by simp [runInternal, stepInternal], by simp [runInternal, stepInternal],
      by simp [runInternal, stepInternal], by simp [runInternal, stepInternal],
      by simp [runInternal, stepInternal], by simp [runInternal, stepInternal]; norm_num,
      ?_, rfl, rfl, ?_, rfl, rfl, rfl, rfl⟩
    · simp only [runInternal, stepInternal, scratchBondPref, Matrix.cons_val_zero, Matrix.cons_val_one]
      norm_num
    · simp only [runInternal, stepInternal, List.cons_append, List.nil_append, scratchBondPref,
        Matrix.cons_val_zero, Matrix.cons_val_one, sub_zero]
      unfold Spine.clr; rw [Real.cos_pi]; linarith
    · simp only [runInternal, stepInternal, List.cons_append, List.nil_append, scratchBondPref,
        Matrix.cons_val_zero, Matrix.cons_val_one]
      unfold Spine.clr; norm_num
    · intro hEq
      have hK := congrFun (congrArg ParentState.K hEq) 0
      simp only [illegalFeedbackStep, Matrix.cons_val_zero] at hK
      exact hk_ne hK
    · intro hK
      have h0 := congrFun hK 0
      simp only [stepPlan, stepExternal, Matrix.cons_val_zero] at h0
      exact hk_ne h0

end Target3

/-! ## Section 4 — Registered Rung-0 `NodeMeta` Entries (3 Nodes) -/

def node_living_relational_separation_and_grade_two_recovery : NodeMeta :=
  { decl := ``living_relational_separation_and_grade_two_recovery,
    rung := 0, kind := .proven, root := .mathematics,
    title := "LIVING RELATIONAL SEPARATION & EXTERIOR GRADE-2 RECOVERY: proves zero mixed finite difference for arbitrary real unary additive models on binary factors, impossibility of strict XOR separation (both orientations, margin δ > 0) preserved under arbitrary strictly increasing calibration StrictMono φ; proves unique role-odd/role-even decomposition (existence and uniqueness), exact orthogonality under role-symmetric weights, and linear independence of role-odd x(2y²-1) vs role-even xy; proves exterior bivector contraction ⟨a∧b, e∧f⟩ = (a·e)(b·f)-(a·f)(b·e), full O(D) invariance including explicit det = -1 reflection, collinear zero-wedge and one-sided rectifier orientation-swap failures with exact signed recovery posPart(a∧b) - posPart(b∧a) = a∧b; and constructs the living Spine.clr witness (η = 1/4, λ = 1/4, 0 < m < 1, p - m = R₀(1)/2 > 0 via R0_pos_lt_self, exact XOR margin R₀(1)/2) paired with frozen-rate (η = 0) and identical-exposure (cos θ₁ = cos θ₂) zero-contrast negative controls",
    paper := "docs/ADVERSARIAL_BASIN_ESCAPE_PLANNING_LAWS.md (§1); mother-repo docs/PURE_PHYSICS_PLANNING_BASIN_ESCAPE_AND_OTHELLO_DESIGN.md (§4.1)" }

def node_adversarial_wave_duality_valley_and_stopping : NodeMeta :=
  { decl := ``adversarial_wave_duality_valley_and_stopping,
    rung := 0, kind := .proven, root := .mathematics,
    title := "ADVERSARIAL WAVE DUALITY, CLAMPED OSCILLATOR FLOW, CONTINGENT-PLAN VALLEY ESCAPE & TELESCOPING STOPPING: proves explicit-actor fuel-indexed RoleExchanged structural induction (leaf negation, all-actor flip, arbitrary per-node child bijection, transported base measure) giving exact negation of hardVal and softVal τ, optimizer-set transport, folded-pass singleton-turn equivalence, and constant-shift invariance; proves directed local sharp bounds for all j ∈ optActions, 1-Lipschitz stability, recursive d τ log(1/p_min) error bound, τ → 0⁺ convergence, robust winner preservation, and symmetric-tie impossibility of equivariant singleton selection; proves exact clamped-amplitude normalized oscillator tangent flow (u̇_a = ½ u_a(σ q_a - ∑ u_b² σ q_b), ℓ̇ = ∑ u_b² σ q_b, Boltzmann weight role-exchange equivariance, bridge to TimeAsDepthAndAdaptiveSettling.oscContAmp, σ τ ℓ(1/τ) = softBackup); proves minimal 2×2 contingent-plan valley witness (+1/10 → -2/5 → +1, fixed B column failure, 2τ log 2 < 1 sign preservation, plus forced-loss positive-softVal counterexample) paired with the changing-bond ProspectiveBasinCorrelatedSurvivalAndRimStability witness (shared departure -2 charged work, recovery +4, k₂ r ≠ k₀ and live beats myopic for both r : Fin 2, cut=1 external isolation, separate observables); and proves nested certificate telescoping bound ⌊(1-P₀)/c⌋ plus flat-shell greedy-stopping counterexample",
    paper := "docs/ADVERSARIAL_BASIN_ESCAPE_PLANNING_LAWS.md (§2); mother-repo docs/PURE_PHYSICS_PLANNING_BASIN_ESCAPE_AND_OTHELLO_DESIGN.md (§4.2)" }

def node_selective_depth_risk_and_parent_noninterference : NodeMeta :=
  { decl := ``selective_depth_risk_and_parent_noninterference,
    rung := 0, kind := .proven, root := .mathematics,
    title := "SELECTIVE DEPTH RISK BICONDITIONALS & INDUCTIVE 10-CONSTRUCTOR PARENT NONINTERFERENCE: proves all three exact selective-depth risk biconditionals (R(g) < R(0) ↔ E[g D] > 0, R(g) < R(1) ↔ E[(1-g) D] < 0, R(g) < R(q) ↔ E[(g-q) D] > 0), exact Boolean selected-loss expectation identity, unequal-cost matched randomized baseline q = E[g c]/E[c] ∈ [0,1], and weak/strict optimality of cell-mean sign gating; constructs all three action-level role-mirrored nonvacuity witnesses under nontrivial bijection Equiv.swap 0 1 (positive 1/16 < 1/4 = 1/4 = 1/4 with all mirrored baselines, reversed-loss harm 5/16 > 0 with all mirrored baselines, and omitted-reply model-error harm -1 < 0); and proves inductive parent projection invariance, zero fresh authEpoch, exact dose additivity and nonneg-cost monotonicity, and clean-start (scratch = cleanScratch parent ∧ trace = []) discard restoration across every finite list of internal constructors, alongside a causal living Spine.clr vs matched frozen control witness (common scratchBondPref readout, consistent phase Δ = π, exact discard restoration), an explicit illegal-feedback violation, and trusted externalCommit/realAdmission witnesses",
    paper := "docs/ADVERSARIAL_BASIN_ESCAPE_PLANNING_LAWS.md (§3); mother-repo docs/PURE_PHYSICS_PLANNING_BASIN_ESCAPE_AND_OTHELLO_DESIGN.md (§4.3)" }

end
end Foundation.Rung0.AdversarialBasinEscapePlanningLaws
