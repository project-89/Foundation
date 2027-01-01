/-
Rung 0 (substrate) — STAGE 5.7 WAVE BOOTSTRAP, LIVING CONTRAST RESPONSE,
OPPONENT-REPLY HORIZON FLIPS, FOCUSED-MASS ERROR & SHADOW INTERVALS,
OMITTED-SACRIFICE REGRET, AND PACKET PARENT NONINTERFERENCE LAWS.

Formalizes the Phase 9A proof contract in the mother-repository design blueprint
`docs/STAGE57_WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_DESIGN.md` (§2.1–§2.4, §3.1–§3.2, §4)
and its companion Foundation specification `docs/WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_LAWS.md`
as seven kernel-certified Rung-0 theorems (`root := .mathematics`):

  1. `anchoredWave_contracts` (§4.1 / §2.3)
  2. `anchor_gap_and_false_fixed_point` (§4.2 / §2.3)
  3. `living_contrast_response` (§4.3 / §2.1, §2.4)
  4. `opponent_reply_horizon_flip` (§4.4 / §1.3, §3.1)
  5. `focused_mass_error_and_shadow` (§4.5 / §3.2)
  6. `omitted_sacrifice_regret` (§4.6 / §3.2)
  7. `packet_parent_noninterference` (§4.7 / §2.1, §3.1)

Strictly Rung 0 (zero imports from upper rungs or `coherence-core`), zero `sorry`,
zero `admit`, zero `native_decide`, standard Lean axioms `[propext, Classical.choice, Quot.sound]`
only. Every premise, finite witness, negative counterexample, and scope boundary is stated
explicitly (no full-field calibration claim, no "even always wins" claim, no floating-point
runtime conformance claim).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AdversarialBasinEscapePlanningLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.WaveBootstrapAndFocusedZoomLaws

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.AdversarialBasinEscapePlanningLaws
open Filter Topology
open scoped BigOperators

noncomputable section

/-! ## Section 0 — Public Definitions Across Targets 1–7 (§4) -/

section CoreDefinitions

/-! ### Target 1 & 2 Definitions: Recursive Wave Tree, Backup Modes, & Anchored/Pure Operators -/

/-- Explicit backup mode keeping sharp extrema (`max`/`min`) separate from positive-temperature
normalized log-partition backups (`τ > 0`). -/
inductive BackupMode : Type
  | sharp : BackupMode
  | soft (τ : ℝ) : BackupMode

/-- Validity predicate for a backup mode: sharp needs no temperature; soft requires `0 < τ`. -/
def ModeValid : BackupMode → Prop
  | .sharp => True
  | .soft τ => 0 < τ

/-- Local finite nonempty signed backup for explicit `Actor` (reusing `hardBackup` / `softBackup`
from `AdversarialBasinEscapePlanningLaws`). -/
def localBackup (mode : BackupMode) (actor : Actor) {k : ℕ} (p q : Fin (k + 1) → ℝ) : ℝ :=
  match mode with
  | .sharp => hardBackup actor q
  | .soft τ => softBackup actor τ p q

/-- Recursive finite wave tree over state space `S`, built explicitly from four constructors:
clamped true terminal values, nonterminal horizon leaves, forced singleton passes, and finite
nonempty signed backups. -/
inductive WaveTree (S : Type) : Type
  | terminal (y : ℝ) : WaveTree S
  | leaf (s : S) : WaveTree S
  | pass (t : WaveTree S) : WaveTree S
  | branch (actor : Actor) (k : ℕ) (p : Fin (k + 1) → ℝ)
      (child : Fin (k + 1) → WaveTree S) : WaveTree S

/-- Fixed-support weight validity: every `.branch` carries nonnegative weights summing to `1`
on its fixed finite nonempty child type `Fin (k + 1)`. -/
def ValidSupport {S : Type} : WaveTree S → Prop
  | .terminal _ => True
  | .leaf _ => True
  | .pass t => ValidSupport t
  | .branch _ _ p child =>
      (∀ a, 0 ≤ p a) ∧ (∑ a, p a = 1) ∧ ∀ a, ValidSupport (child a)

/-- Terminal values clamped to the closed signed interval `[-1, 1]`. -/
def TerminalInCube {S : Type} : WaveTree S → Prop
  | .terminal y => -1 ≤ y ∧ y ≤ 1
  | .leaf _ => True
  | .pass t => TerminalInCube t
  | .branch _ _ _ child => ∀ a, TerminalInCube (child a)

/-- Recursive evaluation of a `WaveTree S` against a root-oriented leaf table `v : S → ℝ`. -/
def evalWave {S : Type} (mode : BackupMode) : WaveTree S → (S → ℝ) → ℝ
  | .terminal y, _ => y
  | .leaf s, v => v s
  | .pass t, v => evalWave mode t v
  | .branch actor _ p child, v => localBackup mode actor p (fun a => evalWave mode (child a) v)

/-- Perspective sign-and-actor duality on `WaveTree S`: negates terminal values and flips every
branch actor while keeping fixed child supports unchanged. -/
def negWaveTree {S : Type} : WaveTree S → WaveTree S
  | .terminal y => .terminal (-y)
  | .leaf s => .leaf s
  | .pass t => .pass (negWaveTree t)
  | .branch actor k p child => .branch actor.flip k p (fun a => negWaveTree (child a))

/-- Closed signed hypercube `[-1, 1]^S`. -/
def ClosedCube (S : Type) : Set (S → ℝ) :=
  { v | ∀ s, -1 ≤ v s ∧ v s ≤ 1 }

/-- §2.3 anchored wave-bootstrap operator `T(v)` on a finite state table:
`T(v)_s = yTerm s` on clamped terminals and `(1 - lam s) * a s + lam s * evalWave mode (tree s) v`
on nonterminals. -/
def anchoredOp {S : Type} (mode : BackupMode) (isTerm : S → Bool) (yTerm a lam : S → ℝ)
    (tree : S → WaveTree S) (v : S → ℝ) (s : S) : ℝ :=
  if isTerm s then yTerm s else (1 - lam s) * a s + lam s * evalWave mode (tree s) v

/-- Pure exact backup operator (`λ = 1`) on a finite state table with terminal clamps `yTerm`. -/
def pureOp {S : Type} (mode : BackupMode) (isTerm : S → Bool) (yTerm : S → ℝ)
    (tree : S → WaveTree S) (v : S → ℝ) (s : S) : ℝ :=
  if isTerm s then yTerm s else evalWave mode (tree s) v

/-- Strict rank descent predicate for acyclic finite-rank terminal propagation: every nonterminal
`.leaf s'` reached inside `t` has strictly smaller rank than `r`. -/
def TreeRankLt {S : Type} (rank : S → ℕ) (r : ℕ) : WaveTree S → Prop
  | .terminal _ => True
  | .leaf s' => rank s' < r
  | .pass t => TreeRankLt rank r t
  | .branch _ _ _ child => ∀ a, TreeRankLt rank r (child a)

/-! ### Target 3 Definitions: Living Rational Contrast Response, Clipping, & Wake-Up Pulse -/

/-- Rational scalar response `R(K) = K / (1 + K)` used in the executable living field (§2.1). -/
def ratResp (K : ℝ) : ℝ := K / (1 + K)

/-- Local frozen-exposure free-capital potential `F_sgn(K) = (η c + sgn η_c h)(K - log(1+K))
- (η + η_c a) K² / r` (§2.1). -/
def localCapPot (sgn η r c η_c h a K : ℝ) : ℝ :=
  (η * c + sgn * η_c * h) * (K - Real.log (1 + K)) - (η + η_c * a) * K ^ 2 / r

/-- Unclipped one-step rational living update for sign `sgn ∈ {+1, -1}` (§2.1). -/
def ratStep (sgn η r c η_c h a K : ℝ) : ℝ :=
  K + η * (c * ratResp K - 2 * K / r) + η_c * (sgn * h * ratResp K - 2 * a * K / r)

/-- Box clipping onto `[Kmin, Kmax]`. -/
def clipStep (Kmin Kmax x : ℝ) : ℝ := max Kmin (min Kmax x)

/-- Common-mode wake-up pulse increment `δ = min (Kmax - max K⁺ K⁻) (max 0 (Kstar - min K⁺ K⁻))`
(§2.4). -/
def wakePulseDelta (Kmax Kstar Kp Km : ℝ) : ℝ :=
  min (Kmax - max Kp Km) (max 0 (Kstar - min Kp Km))

/-- Common-mode wake-up pulse applied equally to both sign banks `(K⁺ + δ, K⁻ + δ)`. -/
def applyWakePulse (Kmax Kstar Kp Km : ℝ) : ℝ × ℝ :=
  let δ := wakePulseDelta Kmax Kstar Kp Km
  (Kp + δ, Km + δ)

/-! ### Target 4 Definitions: Placement-Depth vs. Forced-Pass Actor Parity -/

/-- Single transition step distinguishing a depth-consuming placement from a depth-free forced pass. -/
inductive DepthStep : Type
  | place : DepthStep
  | pass : DepthStep
  deriving DecidableEq

/-- Placement depth counts real placements only; forced passes consume `0` placement depth. -/
def placementDepth : List DepthStep → ℕ
  | [] => 0
  | .place :: rest => 1 + placementDepth rest
  | .pass :: rest => placementDepth rest

/-- Both real placements and forced passes reverse the active actor. -/
def finalActor (a : Actor) : List DepthStep → Actor
  | [] => a
  | _ :: rest => finalActor a.flip rest

/-- Wrap any `AdvTree d` below two forced singleton actions (`.own` then `.opp`). -/
def wrapTwoSingletons {d : ℕ} (t : AdvTree d) : AdvTree (d + 2) :=
  .node .own 0 (fun _ => 1) (fun _ => .node .opp 0 (fun _ => 1) (fun _ => t))

/-! ### Target 5 & 6 Definitions: Focused Mass Error, Shadow Intervals, & Transported Ties -/

/-- Finite-temperature partition function `Z_{σ,τ}(p, q) = ∑_a p_a exp(σ q_a / τ)`. -/
def tempPartition (actor : Actor) (τ : ℝ) {k : ℕ} (p q : Fin (k + 1) → ℝ) : ℝ :=
  ∑ a : Fin (k + 1), p a * Real.exp (actor.sign * q a / τ)

/-- Individual Gibbs probability weight `p_a exp(σ q_a / τ) / Z_{σ,τ}(p, q)`. -/
def gibbsMass (actor : Actor) (τ : ℝ) {k : ℕ} (p q : Fin (k + 1) → ℝ) (a : Fin (k + 1)) : ℝ :=
  p a * Real.exp (actor.sign * q a / τ) / tempPartition actor τ p q

/-- Total Gibbs probability mass on omitted subset `O` at hybrid vector `q`. -/
def omittedMass (actor : Actor) (τ : ℝ) {k : ℕ} (p q : Fin (k + 1) → ℝ)
    (O : Finset (Fin (k + 1))) : ℝ :=
  (∑ a ∈ O, p a * Real.exp (actor.sign * q a / τ)) / tempPartition actor τ p q

/-- Paired finite tree recording hybrid vs. full leaf values together with per-node omitted subsets
`O` and deviation bounds `δ` for lifting local focused-mass errors recursively (§3.2). -/
inductive FocusedDiffTree : ℕ → Type
  | leaf {d : ℕ} (vHyb vFull : ℝ) : FocusedDiffTree d
  | node {d : ℕ} (actor : Actor) (k : ℕ) (p : Fin (k + 1) → ℝ)
      (O : Finset (Fin (k + 1))) (δ : ℝ)
      (child : Fin (k + 1) → FocusedDiffTree d) : FocusedDiffTree (d + 1)

/-- Hybrid `AdvTree` projection of a `FocusedDiffTree`. -/
def FocusedDiffTree.hybTree : ∀ {d : ℕ}, FocusedDiffTree d → AdvTree d
  | _, .leaf vHyb _ => .leaf vHyb
  | _, .node actor k p _ _ child => .node actor k p (fun a => (child a).hybTree)

/-- Full `AdvTree` projection of a `FocusedDiffTree`. -/
def FocusedDiffTree.fullTree : ∀ {d : ℕ}, FocusedDiffTree d → AdvTree d
  | _, .leaf _ vFull => .leaf vFull
  | _, .node actor k p _ _ child => .node actor k p (fun a => (child a).fullTree)

/-- Recursive validity of full positive support (`0 < p a`, `∑ p = 1`) and omitted-set deviation
bounds (`δ ≥ 0`, `|full - hyb| ≤ δ` on `O`) at every node of a `FocusedDiffTree`. -/
def FocusedDiffValid (τ : ℝ) : ∀ {d : ℕ}, FocusedDiffTree d → Prop
  | _, .leaf _ _ => True
  | _, .node _ _ p O δ child =>
      (∀ a, 0 < p a) ∧ (∑ a, p a = 1) ∧ 0 ≤ δ ∧
      (∀ a ∈ O, |softVal τ (child a).fullTree - softVal τ (child a).hybTree| ≤ δ) ∧
      (∀ a, FocusedDiffValid τ (child a))

/-- Recursive leaf-boundedness `vHyb, vFull ∈ [-1, 1]` on a `FocusedDiffTree`. -/
def FocusedDiffInCube : ∀ {d : ℕ}, FocusedDiffTree d → Prop
  | _, .leaf vHyb vFull => -1 ≤ vHyb ∧ vHyb ≤ 1 ∧ -1 ≤ vFull ∧ vFull ≤ 1
  | _, .node _ _ _ _ _ child => ∀ a, FocusedDiffInCube (child a)

/-- Recursive accumulated focused-mass error bound adding each node's local post-active-update
bound `τ log(1 + ε(q_mid)(e^{δ/τ} - 1))` to the maximum propagated child error (§3.2). -/
def focusedTreeBound (τ : ℝ) : ∀ {d : ℕ}, FocusedDiffTree d → ℝ
  | _, .leaf vHyb vFull => |vFull - vHyb|
  | _, .node actor _ p O δ child =>
      let qMid := fun a =>
        if a ∈ O then softVal τ (child a).hybTree else softVal τ (child a).fullTree
      let ε := omittedMass actor τ p qMid O
      let childErr := Finset.univ.sup' Finset.univ_nonempty (fun a =>
        if a ∈ O then (0 : ℝ) else focusedTreeBound τ (child a))
      τ * Real.log (1 + ε * (Real.exp (δ / τ) - 1)) + childErr

/-- Simultaneous substitution of frontier leaves `s : S` in a `WaveTree S` by packet subtrees
`pkt s` (e.g., unselected leaves map to `.leaf s`, selected leaves map to complete 2-ply subtrees). -/
def substPackets {S : Type} (pkt : S → WaveTree S) : WaveTree S → WaveTree S
  | .terminal y => .terminal y
  | .leaf s => pkt s
  | .pass t => .pass (substPackets pkt t)
  | .branch actor k p child => .branch actor k p (fun a => substPackets pkt (child a))

/-- Explicit structural predicate for a complete two-placement packet (`§3.1 / §4.5`): a finite
nonempty first-placement `.branch` whose every legal child is either a clamped `.terminal`, a
second-placement `.branch` (opponent reply) terminating in terminals or frontier leaves, or a
forced `.pass` followed by such a second-placement `.branch`. -/
def IsTwoPlacementPacket {S : Type} : WaveTree S → Prop
  | .branch _ _ _ ch1 =>
      ∀ a, match ch1 a with
        | .terminal _ => True
        | .branch _ _ _ ch2 => ∀ b, match ch2 b with
            | .terminal _ => True
            | .leaf _ => True
            | _ => False
        | .pass (.branch _ _ _ ch2) => ∀ b, match ch2 b with
            | .terminal _ => True
            | .leaf _ => True
            | _ => False
        | _ => False
  | _ => False

/-- Simultaneous two-step packet substitution predicate: selected frontier leaves (`sel s = true`)
are replaced by valid-support complete two-placement packets, while unselected leaves
(`sel s = false`) remain untouched as `.leaf s` (retaining original probability mass and bounds). -/
def IsSimultaneousTwoStepSubst {S : Type} (sel : S → Bool) (pkt : S → WaveTree S) : Prop :=
  ∀ s, ValidSupport (pkt s) ∧
    (if sel s then IsTwoPlacementPacket (pkt s) else pkt s = .leaf s)

/-- Actor-oriented lower endpoint of an interval `[l, u]`: `+l` for `.own`, `-u` for `.opp`. -/
def optLower (actor : Actor) (l u : ℝ) : ℝ :=
  match actor with
  | .own => l
  | .opp => -u

/-- Actor-oriented upper endpoint of an interval `[l, u]`: `+u` for `.own`, `-l` for `.opp`. -/
def optUpper (actor : Actor) (l u : ℝ) : ℝ :=
  match actor with
  | .own => u
  | .opp => -l

/-- Strict interval-gap certificate for candidate action `w`: every rival's actor-oriented upper
bound lies strictly below `w`'s actor-oriented lower bound (`U b < L w` for `.own`;
`U w < L b` for `.opp`). -/
def certifiesGap (actor : Actor) {k : ℕ} (L U : Fin (k + 1) → ℝ) (w : Fin (k + 1)) : Prop :=
  ∀ b : Fin (k + 1), b ≠ w → optUpper actor (L b) (U b) < optLower actor (L w) (U w)

/-- Deterministic lexicographic optimality predicate using transported tie-break keys `tie`:
`w` beats or ties `b` on oriented score `actor.sign * q`, breaking exact ties by `tie`. -/
def IsBestWithTie (actor : Actor) {k : ℕ} (q tie : Fin (k + 1) → ℝ) (w : Fin (k + 1)) : Prop :=
  ∀ b : Fin (k + 1),
    actor.sign * q b < actor.sign * q w ∨
    (actor.sign * q b = actor.sign * q w ∧ tie b ≤ tie w)

/-! ### Target 7 Definitions: Structural Packet Coverage, Even Checkpoints, & Mixed-Trace Real Tickets -/

/-- Exact root-oriented terminal sign used as structural evidence for terminal closure. -/
inductive TerminalSign : Type
  | loss : TerminalSign
  | draw : TerminalSign
  | win : TerminalSign
  deriving DecidableEq

/-- Private speculative packet workspace with explicit structural coverage sets (`required`,
`examined`, `terminalItems`) and base-anchored non-regressing ply counter (`baseDepth`, `plySteps`),
strictly disjoint from protected parent state and real-event authority. -/
structure PacketWorkspace where
  active : Bool
  baseDepth : ℕ
  plySteps : ℕ
  required : Finset ℕ
  examined : Finset ℕ
  terminalItems : Finset ℕ
  inFlightActor : Actor
  cacheEntries : ℕ
  dirty : Bool
  deriving DecidableEq

/-- Published checkpoint state (the sole planner output visible to decision consumers), storing
its structural coverage sets rather than untrusted Booleans. -/
structure PublishedCheckpoint where
  depth : ℕ
  required : Finset ℕ
  examined : Finset ℕ
  terminalItems : Finset ℕ
  epoch : ℕ
  deriving DecidableEq

/-- Structural packet completeness: nonempty obligation set with every required sibling/reply examined. -/
def PublishedCheckpoint.isComplete (pub : PublishedCheckpoint) : Prop :=
  pub.required.Nonempty ∧ pub.examined = pub.required

/-- Structural terminal closure: complete packet whose every required sibling resolved to a terminal sign. -/
def PublishedCheckpoint.isTerminalClosed (pub : PublishedCheckpoint) : Prop :=
  pub.isComplete ∧ pub.terminalItems = pub.required

/-- Published even-complete invariant: every published checkpoint is structurally complete within
its packet, and every nonterminal published checkpoint has even depth. -/
def PublishedEvenComplete (pub : PublishedCheckpoint) : Prop :=
  pub.isComplete ∧ (¬ pub.isTerminalClosed → Even pub.depth)

/-- Separate monotonic computational meter tracking cumulative work units and time ticks. -/
structure WorkMeter where
  work : ℕ
  timeTicks : ℕ
  deriving DecidableEq

/-- Separate real-event authority ledger recording consumed one-shot real event IDs. -/
structure RealAuthority where
  consumedEvents : Finset ℕ
  writeCount : ℕ
  deriving DecidableEq

/-- Full Stage 5.7 packet-planner machine modeling all five components as distinct fields. -/
structure PacketMachine (P : Type) where
  parent : P
  workspace : PacketWorkspace
  published : PublishedCheckpoint
  meter : WorkMeter
  authority : RealAuthority

/-- Resting clean workspace anchored to the current published checkpoint. -/
def cleanWorkspace (pub : PublishedCheckpoint) : PacketWorkspace :=
  { active := false,
    baseDepth := pub.depth,
    plySteps := 0,
    required := ∅,
    examined := ∅,
    terminalItems := ∅,
    inFlightActor := .own,
    cacheEntries := 0,
    dirty := false }

/-- Exact 10-constructor packet-planner operation alphabet (`§4.7`):
`begin`, `expand`, `pass`, `cache`, `refine`, `interrupt`, `timeout`, `invalidDescriptor`,
`commit`, and `abort`. No constructor accepts untrusted completeness/terminal Booleans or
arbitrary target depths. -/
inductive PacketOp : Type
  | begin (required : Finset ℕ) (cost ticks : ℕ)
  | expand (cost ticks : ℕ)
  | pass (cost ticks : ℕ)
  | cache (cost ticks : ℕ)
  | refine (item : ℕ) (termSign : Option TerminalSign) (cost ticks : ℕ)
  | interrupt (cost ticks : ℕ)
  | timeout (cost ticks : ℕ)
  | invalidDescriptor (cost ticks : ℕ)
  | commit (cost ticks : ℕ)
  | abort (cost ticks : ℕ)

/-- Work cost of a packet operation. -/
def PacketOp.workCost : PacketOp → ℕ
  | .begin _ c _ => c
  | .expand c _ => c
  | .pass c _ => c
  | .cache c _ => c
  | .refine _ _ c _ => c
  | .interrupt c _ => c
  | .timeout c _ => c
  | .invalidDescriptor c _ => c
  | .commit c _ => c
  | .abort c _ => c

/-- Time-tick cost of a packet operation. -/
def PacketOp.tickCost : PacketOp → ℕ
  | .begin _ _ t => t
  | .expand _ t => t
  | .pass _ t => t
  | .cache _ t => t
  | .refine _ _ _ t => t
  | .interrupt _ t => t
  | .timeout _ t => t
  | .invalidDescriptor _ t => t
  | .commit _ t => t
  | .abort _ t => t

/-- Charge work and ticks to the monotonic meter. -/
def chargeMeter (m : WorkMeter) (w t : ℕ) : WorkMeter :=
  { work := m.work + w, timeTicks := m.timeTicks + t }

/-- Derived atomic commit publication gate: requires active workspace, nonempty required sibling
set, exact structural coverage `examined = required`, non-regressing depth
`pub.depth ≤ baseDepth + plySteps`, and either structural terminal closure
(`terminalItems = required`) or even depth (`(baseDepth + plySteps) % 2 == 0`). -/
def canPublish (pub : PublishedCheckpoint) (ws : PacketWorkspace) : Bool :=
  ws.active &&
  decide (ws.required ≠ ∅) &&
  decide (ws.examined = ws.required) &&
  decide (pub.depth ≤ ws.baseDepth + ws.plySteps) &&
  (decide (ws.terminalItems = ws.required) || ((ws.baseDepth + ws.plySteps) % 2 == 0))

/-- Single-step transition for the 10 packet-planner constructors (zero authority to modify
`parent` or `authority`). Advancing a ply via `.expand` increments `plySteps` by `1` and clears
prior-ply examination sets; `.refine` examines one required sibling at a time; `.commit` publishes
only when `canPublish` holds structurally. -/
def stepPacket {P : Type} (op : PacketOp) (st : PacketMachine P) : PacketMachine P :=
  let m' := chargeMeter st.meter op.workCost op.tickCost
  match op with
  | .begin req _ _ =>
      { st with
        workspace :=
          { active := true,
            baseDepth := st.published.depth,
            plySteps := 0,
            required := req,
            examined := ∅,
            terminalItems := ∅,
            inFlightActor := .own,
            cacheEntries := 0,
            dirty := false },
        meter := m' }
  | .expand _ _ =>
      if st.workspace.active then
        { st with
          workspace :=
            { st.workspace with
              plySteps := st.workspace.plySteps + 1,
              examined := ∅,
              terminalItems := ∅,
              inFlightActor := st.workspace.inFlightActor.flip,
              dirty := true },
          meter := m' }
      else
        { st with meter := m' }
  | .pass _ _ =>
      { st with
        workspace :=
          { st.workspace with
            inFlightActor := st.workspace.inFlightActor.flip,
            dirty := true },
        meter := m' }
  | .cache _ _ =>
      { st with
        workspace :=
          { st.workspace with
            cacheEntries := st.workspace.cacheEntries + 1,
            dirty := true },
        meter := m' }
  | .refine item termSign _ _ =>
      if st.workspace.active && decide (item ∈ st.workspace.required) then
        let term' := match termSign with
          | some _ => insert item st.workspace.terminalItems
          | none => st.workspace.terminalItems
        { st with
          workspace :=
            { st.workspace with
              examined := insert item st.workspace.examined,
              terminalItems := term',
              dirty := true },
          meter := m' }
      else
        { st with meter := m' }
  | .interrupt _ _ =>
      { st with
        workspace := cleanWorkspace st.published,
        meter := m' }
  | .timeout _ _ =>
      { st with
        workspace := cleanWorkspace st.published,
        meter := m' }
  | .invalidDescriptor _ _ =>
      { st with
        workspace := cleanWorkspace st.published,
        meter := m' }
  | .commit _ _ =>
      if canPublish st.published st.workspace then
        let pub' : PublishedCheckpoint :=
          { depth := st.workspace.baseDepth + st.workspace.plySteps,
            required := st.workspace.required,
            examined := st.workspace.examined,
            terminalItems := st.workspace.terminalItems,
            epoch := st.published.epoch + 1 }
        { st with
          workspace := cleanWorkspace pub',
          published := pub',
          meter := m' }
      else
        { st with
          workspace := cleanWorkspace st.published,
          meter := m' }
  | .abort _ _ =>
      { st with
        workspace := cleanWorkspace st.published,
        meter := m' }

/-- Fold a finite list of packet-planner operations over `PacketMachine P`. -/
def runPacketOps {P : Type} (ops : List PacketOp) (st : PacketMachine P) : PacketMachine P :=
  ops.foldl (fun s op => stepPacket op s) st

/-- Separate real-world transition/outcome ticket — the SOLE mechanism authorized to write `parent`,
and at most once per unique `eventId`. -/
structure RealTicket (P : Type) where
  eventId : ℕ
  newParent : P
  cost : ℕ
  ticks : ℕ

/-- One-shot real-ticket execution: writes `parent` once if `eventId` is fresh, and rejects any
replay with `accepted = false` leaving `parent` and `authority` unchanged. -/
def stepRealTicket {P : Type} (tk : RealTicket P) (st : PacketMachine P) :
    PacketMachine P × Bool :=
  let m' := chargeMeter st.meter tk.cost tk.ticks
  if tk.eventId ∈ st.authority.consumedEvents then
    ({ st with meter := m' }, false)
  else
    ({ st with
       parent := tk.newParent,
       meter := m',
       authority :=
         { consumedEvents := insert tk.eventId st.authority.consumedEvents,
           writeCount := st.authority.writeCount + 1 } }, true)

/-- Mixed operation alphabet interleaving speculative packet-planner steps and separate real-event
tickets in arbitrary order (`R1-P1-B`). -/
inductive MixedOp (P : Type) : Type
  | packet (op : PacketOp) : MixedOp P
  | ticket (tk : RealTicket P) : MixedOp P

/-- Single-step mixed transition returning updated machine state and acceptance bit (`true` only
for a fresh real-ticket write). -/
def stepMixed {P : Type} (op : MixedOp P) (st : PacketMachine P) : PacketMachine P × Bool :=
  match op with
  | .packet pop => (stepPacket pop st, false)
  | .ticket tk => stepRealTicket tk st

/-- Fold an arbitrary finite mixed trace of interleaved packet and real-ticket operations. -/
def runMixed {P : Type} (ops : List (MixedOp P)) (st : PacketMachine P) : PacketMachine P :=
  ops.foldl (fun s op => (stepMixed op s).1) st

/-- Negative countermodel: an unauthorized speculative write that leaks directly into `parent`
without consuming any real-event ticket. -/
def speculativeWriteCountermodel {P : Type} (specParent : P) (cost ticks : ℕ)
    (st : PacketMachine P) : PacketMachine P :=
  { st with
    parent := specParent,
    meter := chargeMeter st.meter cost ticks }

end CoreDefinitions

/-! ## Section 1 — Target 1 (`anchoredWave_contracts`) -/

section Target1

private lemma exists_pos_of_nonneg_sum_one {k : ℕ} (p : Fin (k + 1) → ℝ)
    (hp : ∀ a, 0 ≤ p a) (hs : ∑ a, p a = 1) : ∃ a : Fin (k + 1), 0 < p a := by
  by_contra hall
  push Not at hall
  have hzero : ∀ a, p a = 0 := fun a => le_antisymm (hall a) (hp a)
  have hsum0 : ∑ a, p a = 0 := Finset.sum_eq_zero fun a _ => hzero a
  linarith

private lemma wave_sum_pos {k : ℕ} (τ : ℝ) (p x : Fin (k + 1) → ℝ)
    (hp : ∀ a, 0 ≤ p a) (hs : ∑ a, p a = 1) :
    0 < ∑ a : Fin (k + 1), p a * Real.exp (x a / τ) := by
  obtain ⟨a₀, ha₀⟩ := exists_pos_of_nonneg_sum_one p hp hs
  have hterm : 0 < p a₀ * Real.exp (x a₀ / τ) := mul_pos ha₀ (Real.exp_pos _)
  have hle : p a₀ * Real.exp (x a₀ / τ) ≤ ∑ a : Fin (k + 1), p a * Real.exp (x a / τ) :=
    Finset.single_le_sum (f := fun a => p a * Real.exp (x a / τ))
      (fun a _ => mul_nonneg (hp a) (Real.exp_pos _).le) (Finset.mem_univ a₀)
  linarith

private lemma wave_mono {k : ℕ} {τ : ℝ} (hτ : 0 < τ) (p x y : Fin (k + 1) → ℝ)
    (hp : ∀ a, 0 ≤ p a) (hs : ∑ a, p a = 1) (hxy : ∀ a, x a ≤ y a) :
    wave τ p x ≤ wave τ p y := by
  unfold wave
  have hZx : 0 < ∑ a : Fin (k + 1), p a * Real.exp (x a / τ) := wave_sum_pos τ p x hp hs
  have hle : (∑ a : Fin (k + 1), p a * Real.exp (x a / τ)) ≤
      ∑ a : Fin (k + 1), p a * Real.exp (y a / τ) := by
    refine Finset.sum_le_sum fun a _ => mul_le_mul_of_nonneg_left ?_ (hp a)
    exact Real.exp_le_exp.mpr (div_le_div_of_nonneg_right (hxy a) hτ.le)
  exact mul_le_mul_of_nonneg_left (Real.log_le_log hZx hle) hτ.le

private lemma wave_const_eq {k : ℕ} {τ : ℝ} (hτ : 0 < τ) (p : Fin (k + 1) → ℝ)
    (hs : ∑ a, p a = 1) (c : ℝ) :
    wave τ p (fun _ => c) = c := by
  unfold wave
  rw [← Finset.sum_mul, hs, one_mul, Real.log_exp]
  field_simp [hτ.ne']

private lemma wave_add_const {k : ℕ} {τ : ℝ} (hτ : 0 < τ) (p x : Fin (k + 1) → ℝ)
    (hp : ∀ a, 0 ≤ p a) (hs : ∑ a, p a = 1) (c : ℝ) :
    wave τ p (fun a => x a + c) = wave τ p x + c := by
  unfold wave
  have hZx : 0 < ∑ a : Fin (k + 1), p a * Real.exp (x a / τ) := wave_sum_pos τ p x hp hs
  have hsum : (∑ a : Fin (k + 1), p a * Real.exp ((x a + c) / τ)) =
      (∑ a : Fin (k + 1), p a * Real.exp (x a / τ)) * Real.exp (c / τ) := by
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [add_div, Real.exp_add, mul_assoc]
  rw [hsum, Real.log_mul hZx.ne' (Real.exp_pos _).ne', Real.log_exp, mul_add]
  have hcancel : τ * (c / τ) = c := by field_simp [hτ.ne']
  rw [hcancel]

private lemma actor_sign_flip_eq (actor : Actor) : actor.flip.sign = -actor.sign := by
  cases actor <;> simp [Actor.flip, Actor.sign]

private lemma localBackup_mono (mode : BackupMode) (actor : Actor) {k : ℕ}
    (p q₁ q₂ : Fin (k + 1) → ℝ) (hm : ModeValid mode)
    (hp : ∀ a, 0 ≤ p a) (hs : ∑ a, p a = 1) (hq : ∀ a, q₁ a ≤ q₂ a) :
    localBackup mode actor p q₁ ≤ localBackup mode actor p q₂ := by
  cases mode with
  | sharp =>
      cases actor with
      | own =>
          simp only [localBackup, hardBackup, Finset.sup'_le_iff]
          intro a _
          exact (hq a).trans (Finset.le_sup' (f := q₂) (Finset.mem_univ a))
      | opp =>
          simp only [localBackup, hardBackup, Finset.le_inf'_iff]
          intro a _
          exact (Finset.inf'_le (f := q₁) (Finset.mem_univ a)).trans (hq a)
  | soft τ =>
      have hτ : 0 < τ := hm
      cases actor with
      | own =>
          simp only [localBackup, softBackup, Actor.sign, one_mul]
          exact wave_mono hτ p q₁ q₂ hp hs hq
      | opp =>
          simp only [localBackup, softBackup, Actor.sign, neg_one_mul]
          have hrev := wave_mono hτ p (fun a => -q₂ a) (fun a => -q₁ a) hp hs (fun a => by linarith [hq a])
          linarith

private lemma localBackup_const (mode : BackupMode) (actor : Actor) {k : ℕ}
    (p : Fin (k + 1) → ℝ) (hm : ModeValid mode) (hs : ∑ a, p a = 1) (c : ℝ) :
    localBackup mode actor p (fun _ => c) = c := by
  cases mode with
  | sharp =>
      cases actor with
      | own =>
          simp only [localBackup, hardBackup]
          apply le_antisymm
          · exact Finset.sup'_le _ _ fun _ _ => le_rfl
          · exact Finset.le_sup' (f := fun _ : Fin (k + 1) => c) (Finset.mem_univ 0)
      | opp =>
          simp only [localBackup, hardBackup]
          apply le_antisymm
          · exact Finset.inf'_le (f := fun _ : Fin (k + 1) => c) (Finset.mem_univ 0)
          · exact Finset.le_inf' _ _ fun _ _ => le_rfl
  | soft τ =>
      have hτ : 0 < τ := hm
      cases actor with
      | own =>
          simp only [localBackup, softBackup, Actor.sign, one_mul]
          exact wave_const_eq hτ p hs c
      | opp =>
          simp only [localBackup, softBackup, Actor.sign, neg_one_mul]
          rw [wave_const_eq hτ p hs (-c), neg_neg]

private lemma localBackup_add_const (mode : BackupMode) (actor : Actor) {k : ℕ}
    (p q : Fin (k + 1) → ℝ) (hm : ModeValid mode)
    (hp : ∀ a, 0 ≤ p a) (hs : ∑ a, p a = 1) (c : ℝ) :
    localBackup mode actor p (fun a => q a + c) = localBackup mode actor p q + c := by
  cases mode with
  | sharp =>
      cases actor with
      | own =>
          simp only [localBackup, hardBackup]
          apply le_antisymm
          · refine Finset.sup'_le _ _ fun a _ => ?_
            linarith [Finset.le_sup' (f := q) (Finset.mem_univ a)]
          · have hle : Finset.univ.sup' Finset.univ_nonempty q ≤
                Finset.univ.sup' Finset.univ_nonempty (fun a => q a + c) - c := by
              refine Finset.sup'_le _ _ fun a _ => ?_
              linarith [Finset.le_sup' (f := fun a => q a + c) (Finset.mem_univ a)]
            linarith
      | opp =>
          simp only [localBackup, hardBackup]
          apply le_antisymm
          · have hle : Finset.univ.inf' Finset.univ_nonempty (fun a => q a + c) - c ≤
                Finset.univ.inf' Finset.univ_nonempty q := by
              refine Finset.le_inf' _ _ fun a _ => ?_
              linarith [Finset.inf'_le (f := fun a => q a + c) (Finset.mem_univ a)]
            linarith
          · refine Finset.le_inf' _ _ fun a _ => ?_
            linarith [Finset.inf'_le (f := q) (Finset.mem_univ a)]
  | soft τ =>
      have hτ : 0 < τ := hm
      cases actor with
      | own =>
          simp only [localBackup, softBackup, Actor.sign, one_mul]
          exact wave_add_const hτ p q hp hs c
      | opp =>
          simp only [localBackup, softBackup, Actor.sign, neg_one_mul]
          have hrew : (fun a => -(q a + c)) = fun a => -q a + (-c) := by ext a; ring
          rw [hrew, wave_add_const hτ p (fun a => -q a) hp hs (-c)]
          ring

private lemma localBackup_sign_dual (mode : BackupMode) (actor : Actor) {k : ℕ}
    (p q : Fin (k + 1) → ℝ) :
    localBackup mode actor.flip p (fun a => -q a) = -localBackup mode actor p q := by
  cases mode with
  | sharp =>
      cases actor with
      | own =>
          simp only [localBackup, hardBackup, Actor.flip]
          apply le_antisymm
          · have hle : Finset.univ.sup' Finset.univ_nonempty q ≤
                -(Finset.univ.inf' Finset.univ_nonempty fun a => -q a) := by
              refine Finset.sup'_le _ _ fun a _ => ?_
              have := Finset.inf'_le (f := fun a => -q a) (Finset.mem_univ a)
              linarith
            linarith
          · refine Finset.le_inf' _ _ fun a _ => ?_
            have := Finset.le_sup' (f := q) (Finset.mem_univ a)
            linarith
      | opp =>
          simp only [localBackup, hardBackup, Actor.flip]
          apply le_antisymm
          · refine Finset.sup'_le _ _ fun a _ => ?_
            have := Finset.inf'_le (f := q) (Finset.mem_univ a)
            linarith
          · have hle : -(Finset.univ.sup' Finset.univ_nonempty fun a => -q a) ≤
                Finset.univ.inf' Finset.univ_nonempty q := by
              refine Finset.le_inf' _ _ fun a _ => ?_
              have := Finset.le_sup' (f := fun a => -q a) (Finset.mem_univ a)
              linarith
            linarith
  | soft τ =>
      simp only [localBackup, softBackup, actor_sign_flip_eq]
      have harg : (fun a => -actor.sign * -q a) = fun a => actor.sign * q a := by ext a; ring
      rw [harg]
      ring

private lemma evalWave_mono {S : Type} (mode : BackupMode) (t : WaveTree S) (u v : S → ℝ)
    (hm : ModeValid mode) (ht : ValidSupport t) (huv : ∀ s, u s ≤ v s) :
    evalWave mode t u ≤ evalWave mode t v := by
  induction t with
  | terminal y => exact le_rfl
  | leaf s => exact huv s
  | pass t ih => exact ih ht
  | branch actor k p child ih =>
      rcases ht with ⟨hp, hs, hch⟩
      exact localBackup_mono mode actor p _ _ hm hp hs (fun a => ih a (hch a))

private lemma evalWave_in_cube {S : Type} (mode : BackupMode) (t : WaveTree S) (v : S → ℝ)
    (hm : ModeValid mode) (ht : ValidSupport t) (hc : TerminalInCube t) (hv : v ∈ ClosedCube S) :
    -1 ≤ evalWave mode t v ∧ evalWave mode t v ≤ 1 := by
  induction t with
  | terminal y => exact hc
  | leaf s => exact hv s
  | pass t ih => exact ih ht hc
  | branch actor k p child ih =>
      rcases ht with ⟨hp, hs, hch⟩
      have hbounds : ∀ a, -1 ≤ evalWave mode (child a) v ∧ evalWave mode (child a) v ≤ 1 :=
        fun a => ih a (hch a) (hc a)
      constructor
      · calc (-1 : ℝ) = localBackup mode actor p (fun _ => -1) :=
              (localBackup_const mode actor p hm hs (-1)).symm
          _ ≤ localBackup mode actor p (fun a => evalWave mode (child a) v) :=
              localBackup_mono mode actor p _ _ hm hp hs (fun a => (hbounds a).1)
      · calc localBackup mode actor p (fun a => evalWave mode (child a) v)
            ≤ localBackup mode actor p (fun _ => 1) :=
              localBackup_mono mode actor p _ _ hm hp hs (fun a => (hbounds a).2)
          _ = 1 := localBackup_const mode actor p hm hs 1

private lemma evalWave_sign_dual {S : Type} (mode : BackupMode) (t : WaveTree S) (v : S → ℝ) :
    evalWave mode (negWaveTree t) (fun s => -v s) = -evalWave mode t v := by
  induction t with
  | terminal y => rfl
  | leaf s => rfl
  | pass _ ih => exact ih
  | branch actor k p child ih =>
      simp only [negWaveTree, evalWave]
      have harg : (fun a => evalWave mode (negWaveTree (child a)) fun s => -v s) =
          fun a => -evalWave mode (child a) v := by
        ext a; exact ih a
      rw [harg, localBackup_sign_dual]

private lemma evalWave_le_add_of_le_add {S : Type} (mode : BackupMode) (t : WaveTree S)
    (v u : S → ℝ) {ε : ℝ} (hε : 0 ≤ ε) (hm : ModeValid mode) (ht : ValidSupport t)
    (hvu : ∀ s, v s ≤ u s + ε) :
    evalWave mode t v ≤ evalWave mode t u + ε := by
  induction t with
  | terminal y => simp only [evalWave]; linarith
  | leaf s => exact hvu s
  | pass t ih => exact ih ht
  | branch actor k p child ih =>
      rcases ht with ⟨hp, hs, hch⟩
      calc localBackup mode actor p (fun a => evalWave mode (child a) v)
          ≤ localBackup mode actor p (fun a => evalWave mode (child a) u + ε) :=
            localBackup_mono mode actor p _ _ hm hp hs (fun a => ih a (hch a))
        _ = localBackup mode actor p (fun a => evalWave mode (child a) u) + ε :=
            localBackup_add_const mode actor p _ hm hp hs ε

private lemma evalWave_sup_nonexpansive {S : Type} (mode : BackupMode) (t : WaveTree S)
    (v u : S → ℝ) {ε : ℝ} (hε : 0 ≤ ε) (hm : ModeValid mode) (ht : ValidSupport t)
    (hvu : ∀ s, |v s - u s| ≤ ε) :
    |evalWave mode t v - evalWave mode t u| ≤ ε := by
  rw [abs_le]
  have h1 : evalWave mode t v ≤ evalWave mode t u + ε :=
    evalWave_le_add_of_le_add mode t v u hε hm ht fun s => by linarith [(abs_le.mp (hvu s)).2]
  have h2 : evalWave mode t u ≤ evalWave mode t v + ε :=
    evalWave_le_add_of_le_add mode t u v hε hm ht fun s => by linarith [(abs_le.mp (hvu s)).1]
  constructor <;> linarith

private lemma isClosed_closedCube (S : Type) : IsClosed (ClosedCube S) := by
  have heq : ClosedCube S = ⋂ s : S, (fun v : S → ℝ => v s) ⁻¹' Set.Icc (-1 : ℝ) 1 := by
    ext v; simp [ClosedCube, Set.mem_Icc]
  rw [heq]
  exact isClosed_iInter fun s => isClosed_Icc.preimage (continuous_apply s)

private lemma anchoredOp_maps_cube {S : Type} (mode : BackupMode) (isTerm : S → Bool)
    (yTerm a lam : S → ℝ) (tree : S → WaveTree S)
    (hm : ModeValid mode)
    (hy : ∀ s, isTerm s = true → -1 ≤ yTerm s ∧ yTerm s ≤ 1)
    (ha : ∀ s, -1 ≤ a s ∧ a s ≤ 1)
    (hlam : ∀ s, 0 ≤ lam s ∧ lam s ≤ 1)
    (ht : ∀ s, ValidSupport (tree s) ∧ TerminalInCube (tree s))
    {v : S → ℝ} (hv : v ∈ ClosedCube S) :
    anchoredOp mode isTerm yTerm a lam tree v ∈ ClosedCube S := by
  intro s
  unfold anchoredOp
  cases hts : isTerm s
  · simp only [Bool.false_eq_true, ↓reduceIte]
    have hw := evalWave_in_cube mode (tree s) v hm (ht s).1 (ht s).2 hv
    have hl := hlam s
    have has := ha s
    constructor <;> nlinarith
  · simp only [↓reduceIte]
    exact hy s hts

private lemma anchoredOp_contraction_norm {S : Type} [Fintype S] (mode : BackupMode)
    (isTerm : S → Bool) (yTerm a lam : S → ℝ) (tree : S → WaveTree S) {ρ : ℝ}
    (hρ0 : 0 ≤ ρ) (hm : ModeValid mode)
    (hlam : ∀ s, 0 ≤ lam s ∧ lam s ≤ ρ)
    (ht : ∀ s, ValidSupport (tree s)) (v u : S → ℝ) :
    ‖anchoredOp mode isTerm yTerm a lam tree v - anchoredOp mode isTerm yTerm a lam tree u‖ ≤
      ρ * ‖v - u‖ := by
  rw [pi_norm_le_iff_of_nonneg (mul_nonneg hρ0 (norm_nonneg _))]
  intro s
  simp only [Pi.sub_apply, Real.norm_eq_abs, anchoredOp]
  cases isTerm s
  · simp only [Bool.false_eq_true, ↓reduceIte]
    have hdiff : ((1 - lam s) * a s + lam s * evalWave mode (tree s) v) -
        ((1 - lam s) * a s + lam s * evalWave mode (tree s) u) =
        lam s * (evalWave mode (tree s) v - evalWave mode (tree s) u) := by ring
    rw [hdiff, abs_mul, abs_of_nonneg (hlam s).1]
    have hne : |evalWave mode (tree s) v - evalWave mode (tree s) u| ≤ ‖v - u‖ :=
      evalWave_sup_nonexpansive mode (tree s) v u (norm_nonneg _) hm (ht s) fun s' => by
        simpa [Pi.sub_apply, Real.norm_eq_abs] using norm_le_pi_norm (v - u) s'
    calc lam s * |evalWave mode (tree s) v - evalWave mode (tree s) u|
        ≤ lam s * ‖v - u‖ := mul_le_mul_of_nonneg_left hne (hlam s).1
      _ ≤ ρ * ‖v - u‖ := mul_le_mul_of_nonneg_right (hlam s).2 (norm_nonneg _)
  · simp only [↓reduceIte, sub_self, abs_zero]
    exact mul_nonneg hρ0 (norm_nonneg _)

/-- **Target 1 (`anchoredWave_contracts`, §4.1 / §2.3, `.mathematics`):**
Constructs recursive wave evaluation `evalWave` from terminal, leaf, pass, and finite nonempty
signed backup; proves boundedness, monotonicity, sign duality, and sup nonexpansion by structural
induction (zero Lipschitz axiom); and proves on the closed signed cube `[-1, 1]^S` with explicit
fixed supports:
1. Closed-cube invariance of `anchoredOp`;
2. Exact sup-norm contraction `‖T v - T u‖ ≤ ρ ‖v - u‖`;
3. Existence and uniqueness of the fixed point `v* ∈ [-1, 1]^S`;
4. Exact a posteriori residual bound `‖v - v*‖ ≤ ‖v - T v‖ / (1 - ρ)`. -/
theorem anchoredWave_contracts :
    -- (1) Structural induction laws for evalWave: boundedness, monotonicity, sign duality, sup nonexpansion
    (∀ {S : Type} (mode : BackupMode) (t : WaveTree S),
      ModeValid mode → ValidSupport t →
      ((TerminalInCube t → ∀ v ∈ ClosedCube S, -1 ≤ evalWave mode t v ∧ evalWave mode t v ≤ 1) ∧
       (∀ u v : S → ℝ, (∀ s, u s ≤ v s) → evalWave mode t u ≤ evalWave mode t v) ∧
       (∀ v : S → ℝ, evalWave mode (negWaveTree t) (fun s => -v s) = -evalWave mode t v) ∧
       (∀ (v u : S → ℝ) (ε : ℝ), 0 ≤ ε → (∀ s, |v s - u s| ≤ ε) →
          |evalWave mode t v - evalWave mode t u| ≤ ε))) ∧
    -- (2) §2.3 contraction on [-1, 1]^S, unique fixed point in [-1, 1]^S, and residual bound
    (∀ {S : Type} [Fintype S] (mode : BackupMode) (isTerm : S → Bool) (yTerm a lam : S → ℝ)
      (tree : S → WaveTree S) (ρ : ℝ),
      0 ≤ ρ → ρ < 1 → ModeValid mode →
      (∀ s, isTerm s = true → -1 ≤ yTerm s ∧ yTerm s ≤ 1) →
      (∀ s, -1 ≤ a s ∧ a s ≤ 1) →
      (∀ s, 0 ≤ lam s ∧ lam s ≤ ρ) →
      (∀ s, ValidSupport (tree s) ∧ TerminalInCube (tree s)) →
      let T := anchoredOp mode isTerm yTerm a lam tree
      (∀ v ∈ ClosedCube S, T v ∈ ClosedCube S) ∧
      (∀ v u : S → ℝ, ‖T v - T u‖ ≤ ρ * ‖v - u‖) ∧
      (∃! vStar : S → ℝ, vStar ∈ ClosedCube S ∧ T vStar = vStar) ∧
      (∀ vStar : S → ℝ, T vStar = vStar → ∀ v : S → ℝ, ‖v - vStar‖ ≤ ‖v - T v‖ / (1 - ρ))) := by
  constructor
  · intro S mode t hm ht
    exact ⟨fun hc v hv => evalWave_in_cube mode t v hm ht hc hv,
      fun u v huv => evalWave_mono mode t u v hm ht huv,
      fun v => evalWave_sign_dual mode t v,
      fun v u ε hε hvu => evalWave_sup_nonexpansive mode t v u hε hm ht hvu⟩
  · intro S _ mode isTerm yTerm a lam tree ρ hρ0 hρ1 hm hy ha hlam ht
    dsimp only
    set T := anchoredOp mode isTerm yTerm a lam tree
    have hlam1 : ∀ s, 0 ≤ lam s ∧ lam s ≤ 1 := fun s => ⟨(hlam s).1, (hlam s).2.trans hρ1.le⟩
    have hmaps : ∀ v ∈ ClosedCube S, T v ∈ ClosedCube S := fun v hv =>
      anchoredOp_maps_cube mode isTerm yTerm a lam tree hm hy ha hlam1 ht hv
    have hlip : ∀ v u : S → ℝ, ‖T v - T u‖ ≤ ρ * ‖v - u‖ := fun v u =>
      anchoredOp_contraction_norm mode isTerm yTerm a lam tree hρ0 hm hlam (fun s => (ht s).1) v u
    have hres : ∀ vStar : S → ℝ, T vStar = vStar → ∀ v : S → ℝ, ‖v - vStar‖ ≤ ‖v - T v‖ / (1 - ρ) := by
      intro vStar hfix v
      have h1 : ‖v - vStar‖ ≤ ‖v - T v‖ + ‖T v - vStar‖ := by
        have heq : v - vStar = (v - T v) + (T v - vStar) := by abel
        rw [heq]; exact norm_add_le _ _
      have h2 : ‖T v - vStar‖ ≤ ρ * ‖v - vStar‖ := by
        simpa [hfix] using hlip v vStar
      have h1m : 0 < 1 - ρ := sub_pos.mpr hρ1
      rw [le_div_iff₀ h1m]
      nlinarith
    -- Banach fixed point via Mathlib's `ContractingWith` on complete `S → ℝ`
    let K : NNReal := ⟨ρ, hρ0⟩
    have hK_lt : K < 1 := by exact_mod_cast hρ1
    have hLipWith : LipschitzWith K T :=
      LipschitzWith.of_dist_le_mul fun v u => by
        rw [dist_eq_norm, dist_eq_norm]
        exact hlip v u
    have hContr : ContractingWith K T := ⟨hK_lt, hLipWith⟩
    obtain ⟨vStar, hvFix, hvTendsto, _⟩ := hContr.exists_fixedPoint (0 : S → ℝ) (edist_ne_top _ _)
    have hiter_mem : ∀ n : ℕ, (T^[n] (0 : S → ℝ)) ∈ ClosedCube S := by
      intro n
      induction n with
      | zero => intro s; simp
      | succ m ih =>
          rw [Function.iterate_succ_apply']
          exact hmaps _ ih
    have hvCube : vStar ∈ ClosedCube S :=
      (isClosed_closedCube S).mem_of_tendsto hvTendsto (Eventually.of_forall hiter_mem)
    refine ⟨hmaps, hlip, ⟨vStar, ⟨hvCube, hvFix⟩, ?_⟩, hres⟩
    intro u ⟨_, huFix⟩
    exact (hContr.fixedPoint_unique huFix).trans (hContr.fixedPoint_unique hvFix).symm

end Target1

/-! ## Section 2 — Target 2 (`anchor_gap_and_false_fixed_point`) -/

section Target2

private lemma pureOp_iter_agree_lt {S : Type} (mode : BackupMode) (isTerm : S → Bool)
    (yTerm : S → ℝ) (tree : S → WaveTree S) (rank : S → ℕ)
    (hrank : ∀ s, isTerm s = false → TreeRankLt rank (rank s) (tree s))
    (n : ℕ) :
    ∀ u v : S → ℝ, ∀ s : S, rank s < n →
      ((pureOp mode isTerm yTerm tree)^[n] u) s = ((pureOp mode isTerm yTerm tree)^[n] v) s := by
  induction n with
  | zero => intro _ _ s hs; omega
  | succ m ih =>
      intro u v s hs
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
      unfold pureOp
      cases hts : isTerm s
      · simp only [Bool.false_eq_true, ↓reduceIte]
        have hlt : TreeRankLt rank (rank s) (tree s) := hrank s hts
        suffices ∀ (t : WaveTree S), TreeRankLt rank (rank s) t →
            evalWave mode t ((pureOp mode isTerm yTerm tree)^[m] u) =
            evalWave mode t ((pureOp mode isTerm yTerm tree)^[m] v) by
          exact this (tree s) hlt
        intro t ht
        induction t with
        | terminal y => rfl
        | leaf s' => exact ih u v s' (by exact lt_of_lt_of_le ht (Nat.lt_succ_iff.mp hs))
        | pass t' ih' => exact ih' ht
        | branch actor k p child ih' =>
            simp only [evalWave]
            congr 1; ext a; exact ih' a (ht a)
      · simp only [↓reduceIte]

/-- **Target 2 (`anchor_gap_and_false_fixed_point`, §4.2 / §2.3, `.mathematics`):**
1. **Two-State Fixed-Point Lower Bound & Common-Continuation Strengthening:** At two nonterminal
   states sharing weight `λ ∈ [0, 1)` on `v* ∈ [-1, 1]^S`, the oriented fixed-point difference
   satisfies `(1 - λ)(a₁ - a₂) - 2 λ ≤ v* s₁ - v* s₂`, tightening to exact `(1 - λ)(a₁ - a₂)`
   under a common wave continuation.
2. **Concrete Finite Witnesses (§2.3):**
   - Strict `±1/2` interior separation (`λ = 1/2`, anchors `![1, -1]`, common `0` continuation);
   - Complete cancellation to `0` (`λ = 1/2`, anchors `![1, -1]`, opposite `![-1, 1]` continuations);
   - Wrong-sign `1/4`-contracting fixed point (`Fin 2` with clamped winning terminal `+1` at state `1`,
     nonterminal state `0` with anchor `-1` and `tree 0 = .leaf 1`, uniquely converging to `-1/2 < 0`).
3. **Finite-Rank Terminal Propagation for Pure Exact Backup (`λ = 1`):** On any acyclic state space
   with `rank s ≤ R` (`isTerm s = false → TreeRankLt rank (rank s) (tree s)`), `pureOp` has a unique
   fixed point reached from EVERY initial table in at most `R + 1` iterations (and at most `R` when
   terminals are already clamped and nonterminals have positive rank).
4. **Missing-Coverage Self-Loop Counterexample:** On a 1-state self-loop (`isTerm 0 = false`,
   `tree 0 = .leaf 0`), every constant `c : ℝ` is a fixed point of `pureOp`, destroying uniqueness. -/
theorem anchor_gap_and_false_fixed_point :
    -- (1) Two-state lower bound and common-continuation strengthening
    (∀ {S : Type} (mode : BackupMode) (isTerm : S → Bool) (yTerm a lam : S → ℝ)
      (tree : S → WaveTree S) (vStar : S → ℝ) (s₁ s₂ : S) (lam₀ : ℝ),
      0 ≤ lam₀ → lam₀ < 1 → ModeValid mode →
      vStar ∈ ClosedCube S →
      anchoredOp mode isTerm yTerm a lam tree vStar = vStar →
      isTerm s₁ = false → isTerm s₂ = false →
      lam s₁ = lam₀ → lam s₂ = lam₀ →
      ValidSupport (tree s₁) → TerminalInCube (tree s₁) →
      ValidSupport (tree s₂) → TerminalInCube (tree s₂) →
      (1 - lam₀) * (a s₁ - a s₂) - 2 * lam₀ ≤ vStar s₁ - vStar s₂ ∧
      (evalWave mode (tree s₁) vStar = evalWave mode (tree s₂) vStar →
        vStar s₁ - vStar s₂ = (1 - lam₀) * (a s₁ - a s₂))) ∧
    -- (2) Concrete witnesses: strict ±1/2 separation, complete cancellation, wrong-sign contraction
    ((let T_sep := anchoredOp .sharp (fun _ : Fin 2 => false) (fun _ => 0) ![1, -1]
        (fun _ => 1 / 2) (fun _ => .terminal 0)
      let v_sep : Fin 2 → ℝ := ![1 / 2, -(1 / 2)]
      T_sep v_sep = v_sep ∧ (∀ u, T_sep u = u → u = v_sep) ∧
      v_sep 0 = 1 / 2 ∧ v_sep 1 = -(1 / 2) ∧ v_sep 0 - v_sep 1 = 1) ∧
     (let T_can := anchoredOp .sharp (fun _ : Fin 2 => false) (fun _ => 0) ![1, -1]
        (fun _ => 1 / 2) ![.terminal (-1), .terminal 1]
      let v_can : Fin 2 → ℝ := ![0, 0]
      T_can v_can = v_can ∧ (∀ u, T_can u = u → u = v_can) ∧
      v_can 0 = 0 ∧ v_can 1 = 0 ∧
      v_can 0 - v_can 1 = (1 - 1 / 2) * (1 - (-1)) - 2 * (1 / 2)) ∧
     (let T_bad := anchoredOp .sharp ![false, true] ![0, 1] ![-1, 1]
        (fun _ => 1 / 4) ![.leaf 1, .terminal 1]
      let v_bad : Fin 2 → ℝ := ![-(1 / 2), 1]
      (∀ v u : Fin 2 → ℝ, ‖T_bad v - T_bad u‖ ≤ (1 / 4 : ℝ) * ‖v - u‖) ∧
      T_bad v_bad = v_bad ∧ (∀ u, T_bad u = u → u = v_bad) ∧
      v_bad 1 = 1 ∧ v_bad 0 = -(1 / 2) ∧ v_bad 0 < 0)) ∧
    -- (3) Finite-rank terminal propagation for pure exact backup (λ = 1)
    (∀ {S : Type} (mode : BackupMode) (isTerm : S → Bool) (yTerm : S → ℝ)
      (tree : S → WaveTree S) (rank : S → ℕ) (R : ℕ),
      (∀ s, isTerm s = false → TreeRankLt rank (rank s) (tree s)) →
      (∀ s, rank s ≤ R) →
      let P := pureOp mode isTerm yTerm tree
      let vExact := P^[R + 1] (fun _ => 0)
      P vExact = vExact ∧
      (∀ v : S → ℝ, P^[R + 1] v = vExact) ∧
      (∀ u : S → ℝ, P u = u → u = vExact) ∧
      ((∀ s, isTerm s = false → 0 < rank s) →
        ∀ v : S → ℝ, (∀ s, isTerm s = true → v s = yTerm s) → P^[R] v = vExact)) ∧
    -- (4) Self-loop counterexample without terminal clamp: every constant is fixed
    (let P_loop := pureOp .sharp (fun _ : Fin 1 => false) (fun _ => 0) (fun _ => .leaf 0)
     (∀ c : ℝ, P_loop (fun _ => c) = fun _ => c) ∧
     P_loop ![-1] = ![-1] ∧ P_loop ![0] = ![0] ∧ P_loop ![1] = ![1]) := by
  refine ⟨?_, ⟨?_, ?_, ?_⟩, ?_, ?_⟩
  · -- (1) Two-state lower bound and common-continuation strengthening
    intro S mode isTerm yTerm a lam tree vStar s₁ s₂ lam₀ hlam0 _ hm hvCube hfix ht1 ht2 hl1 hl2 hsup1 hc1 hsup2 hc2
    have hvs1 : vStar s₁ = (1 - lam₀) * a s₁ + lam₀ * evalWave mode (tree s₁) vStar := by
      have h := congrFun hfix s₁
      simp only [anchoredOp, ht1, Bool.false_eq_true, ↓reduceIte, hl1] at h
      exact h.symm
    have hvs2 : vStar s₂ = (1 - lam₀) * a s₂ + lam₀ * evalWave mode (tree s₂) vStar := by
      have h := congrFun hfix s₂
      simp only [anchoredOp, ht2, Bool.false_eq_true, ↓reduceIte, hl2] at h
      exact h.symm
    have hw1 := evalWave_in_cube mode (tree s₁) vStar hm hsup1 hc1 hvCube
    have hw2 := evalWave_in_cube mode (tree s₂) vStar hm hsup2 hc2 hvCube
    constructor
    · nlinarith
    · intro hEq; rw [hvs1, hvs2, hEq]; ring
  · -- (2a) Strict ±1/2 separation
    dsimp only
    have hstep : ∀ u : Fin 2 → ℝ,
        anchoredOp .sharp (fun _ : Fin 2 => false) (fun _ => 0) ![1, -1]
          (fun _ => 1 / 2) (fun _ => .terminal 0) u = ![1 / 2, -(1 / 2)] := by
      intro u; ext i; fin_cases i <;> simp [anchoredOp, evalWave] <;> norm_num
    refine ⟨hstep _, fun u hu => hu.symm.trans (hstep u), rfl, rfl, by norm_num⟩
  · -- (2b) Complete cancellation
    dsimp only
    have hstep : ∀ u : Fin 2 → ℝ,
        anchoredOp .sharp (fun _ : Fin 2 => false) (fun _ => 0) ![1, -1]
          (fun _ => 1 / 2) ![.terminal (-1), .terminal 1] u = ![0, 0] := by
      intro u; ext i; fin_cases i <;> simp [anchoredOp, evalWave] <;> norm_num
    refine ⟨hstep _, fun u hu => hu.symm.trans (hstep u), rfl, rfl, by norm_num⟩
  · -- (2c) Wrong-sign 1/4-contracting fixed point on Fin 2
    dsimp only
    have hcontr : ∀ v u : Fin 2 → ℝ,
        ‖anchoredOp .sharp ![false, true] ![0, 1] ![-1, 1] (fun _ => 1 / 4)
            ![.leaf 1, .terminal 1] v -
          anchoredOp .sharp ![false, true] ![0, 1] ![-1, 1] (fun _ => 1 / 4)
            ![.leaf 1, .terminal 1] u‖ ≤ (1 / 4 : ℝ) * ‖v - u‖ :=
      anchoredOp_contraction_norm .sharp ![false, true] ![0, 1] ![-1, 1] (fun _ => 1 / 4)
        ![.leaf 1, .terminal 1] (by norm_num) trivial (fun _ => ⟨by norm_num, le_rfl⟩)
        (fun i => by fin_cases i <;> trivial)
    have hfix : anchoredOp .sharp ![false, true] ![0, 1] ![-1, 1] (fun _ => 1 / 4)
        ![.leaf 1, .terminal 1] ![-(1 / 2), 1] = ![-(1 / 2), 1] := by
      ext i; fin_cases i
      · simp [anchoredOp, evalWave]; norm_num
      · simp [anchoredOp]
    have huniq : ∀ u : Fin 2 → ℝ,
        anchoredOp .sharp ![false, true] ![0, 1] ![-1, 1] (fun _ => 1 / 4)
          ![.leaf 1, .terminal 1] u = u → u = ![-(1 / 2), 1] := by
      intro u hu
      have hu1 : u 1 = 1 := by
        have h := congrFun hu 1
        simpa [anchoredOp] using h.symm
      have hu0 : u 0 = -(1 / 2) := by
        have h := congrFun hu 0
        simp only [anchoredOp, evalWave, Matrix.cons_val_zero, Bool.false_eq_true, ↓reduceIte,
          hu1] at h
        linarith
      ext i; fin_cases i <;> simp [hu0, hu1]
    refine ⟨hcontr, hfix, huniq, rfl, rfl, by norm_num⟩
  · -- (3) Finite-rank terminal propagation for pure exact backup (λ = 1)
    intro S mode isTerm yTerm tree rank R hrank hR
    dsimp only
    set P := pureOp mode isTerm yTerm tree
    set vExact := P^[R + 1] (fun _ => 0)
    have hall : ∀ v : S → ℝ, P^[R + 1] v = vExact := by
      intro v; ext s
      exact pureOp_iter_agree_lt mode isTerm yTerm tree rank hrank (R + 1) v (fun _ => 0) s
        (Nat.lt_succ_of_le (hR s))
    have hfix : P vExact = vExact := by
      have h1 : P (P^[R + 1] (fun _ => 0)) = P^[R + 1] (P (fun _ => 0)) :=
        (Function.iterate_succ_apply' P (R + 1) (fun _ => 0)).symm.trans
          (Function.iterate_succ_apply P (R + 1) (fun _ => 0))
      rw [h1]
      exact hall (P (fun _ => 0))
    have huniq : ∀ u : S → ℝ, P u = u → u = vExact := by
      intro u hu
      have hiter : ∀ n : ℕ, P^[n] u = u := by
        intro n; induction n with
        | zero => rfl
        | succ m ih => rw [Function.iterate_succ_apply', ih, hu]
      rw [← hiter (R + 1), hall u]
    have hRsteps : (∀ s, isTerm s = false → 0 < rank s) →
        ∀ v : S → ℝ, (∀ s, isTerm s = true → v s = yTerm s) → P^[R] v = vExact := by
      intro hpos v hv
      have hvExTerm : ∀ s, isTerm s = true → vExact s = yTerm s := by
        intro s hts
        have := congrFun hfix s
        simpa [P, pureOp, hts] using this.symm
      have hfixIter : ∀ n : ℕ, P^[n] vExact = vExact := by
        intro n; induction n with
        | zero => rfl
        | succ m ih => rw [Function.iterate_succ_apply', ih, hfix]
      rw [← hfixIter R]
      ext s
      have hgen : ∀ n : ℕ, ∀ s' : S, rank s' ≤ n → (P^[n] v) s' = (P^[n] vExact) s' := by
        intro n
        induction n with
        | zero =>
            intro s' hs'
            simp only [Function.iterate_zero, id_eq]
            cases hts : isTerm s'
            · exfalso; exact Nat.not_lt_zero _ (lt_of_lt_of_le (hpos s' hts) hs')
            · exact (hv s' hts).trans (hvExTerm s' hts).symm
        | succ m ihm =>
            intro s' hs'
            rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
            unfold P pureOp
            cases hts : isTerm s'
            · simp only [Bool.false_eq_true, ↓reduceIte]
              suffices ∀ (t : WaveTree S), TreeRankLt rank (rank s') t →
                  evalWave mode t (P^[m] v) = evalWave mode t (P^[m] vExact) by
                exact this (tree s') (hrank s' hts)
              intro t ht
              induction t with
              | terminal y => rfl
              | leaf s'' => exact ihm s'' (Nat.lt_succ_iff.mp (lt_of_lt_of_le ht hs'))
              | pass t' ih' => exact ih' ht
              | branch actor k p child ih' =>
                  simp only [evalWave]; congr 1; ext a; exact ih' a (ht a)
            · simp only [↓reduceIte]
      exact hgen R s (hR s)
    exact ⟨hfix, hall, huniq, hRsteps⟩
  · -- (4) Self-loop counterexample
    dsimp only
    have hall : ∀ c : ℝ,
        pureOp .sharp (fun _ : Fin 1 => false) (fun _ => 0) (fun _ => .leaf 0) (fun _ => c) =
          fun _ => c := by
      intro c; ext i; fin_cases i; rfl
    have hconst : ∀ c : ℝ, (![c] : Fin 1 → ℝ) = fun _ => c := by
      intro c; ext i; fin_cases i; rfl
    refine ⟨hall, ?_, ?_, ?_⟩ <;> rw [hconst] <;> exact hall _

end Target2

/-! ## Section 3 — Target 3 (`living_contrast_response`) -/

section Target3

/-- **Target 3 (`living_contrast_response`, §4.3 / §2.1, §2.4, `.mathematics`):**
1. **Unclipped Living Contrast Response:** At `K⁺ = K⁻ = k` with identical common drift, one rational
   living step changes `K⁺ - K⁻` by exact `2 η_c h R(k)` (matching `clipStep` whenever both proposals
   stay inside `[Kmin, Kmax]`), which is strictly nonzero whenever `k > 0`, `η_c > 0`, `h ≠ 0`.
2. **Zero-Floor Extinction & Same-Cap Clipping Failure:** At `k = 0`, `R(0) = 0` so the contrast change
   vanishes identically; whenever both proposals clip to `Kmax` or both clip to `Kmin`, the clipped
   contrast change is `0` (verified on an explicit concrete witness with `k = 8 > 0, η_c > 0, h > 0`).
3. **Common-Mode Wake-Up Pulse Invariance (§2.4):** Applying `applyWakePulse` preserves `K⁺ - K⁻`
   identically for all inputs, and keeps both shifted banks inside `[Kmin, Kmax]` with `0 ≤ δ` when
   started inside `[Kmin, Kmax]`.
4. **Local Frozen-Exposure Potential Derivative (§2.1):** For `K > -1`, `localCapPot` has exact
   derivative equal to the unclipped rational increment `ΔK_±`.
*Explicit scope boundary:* proves local two-bank contrast mechanics only; no full-field calibration
conclusion is claimed. -/
theorem living_contrast_response :
    -- (1) Exact unclipped contrast response 2 η_c h R(k) & strict nonvanishing for k > 0, η_c > 0, h ≠ 0
    (∀ (η r c η_c h a k Kmin Kmax : ℝ),
      ratStep 1 η r c η_c h a k - ratStep (-1) η r c η_c h a k = 2 * η_c * h * ratResp k ∧
      (Kmin ≤ ratStep 1 η r c η_c h a k → ratStep 1 η r c η_c h a k ≤ Kmax →
       Kmin ≤ ratStep (-1) η r c η_c h a k → ratStep (-1) η r c η_c h a k ≤ Kmax →
       clipStep Kmin Kmax (ratStep 1 η r c η_c h a k) -
         clipStep Kmin Kmax (ratStep (-1) η r c η_c h a k) = 2 * η_c * h * ratResp k) ∧
      (0 < k → 0 < η_c → h ≠ 0 → 2 * η_c * h * ratResp k ≠ 0)) ∧
    -- (2) Zero response at k = 0 & same-cap clipping failure (general + concrete witness)
    ((∀ (η r c η_c h a : ℝ),
        ratResp 0 = 0 ∧
        ratStep 1 η r c η_c h a 0 - ratStep (-1) η r c η_c h a 0 = 0) ∧
     (∀ (Kmin Kmax x₁ x₂ : ℝ), Kmin ≤ Kmax →
        ((Kmax ≤ x₁ ∧ Kmax ≤ x₂) ∨ (x₁ ≤ Kmin ∧ x₂ ≤ Kmin)) →
        clipStep Kmin Kmax x₁ - clipStep Kmin Kmax x₂ = 0) ∧
     (let Kp' := ratStep 1 1 32 1 (1 / 10) (1 / 10) (1 / 10) 8
      let Km' := ratStep (-1) 1 32 1 (1 / 10) (1 / 10) (1 / 10) 8
      Kp' - Km' = 4 / 225 ∧ 0 < Kp' - Km' ∧
      8 ≤ Kp' ∧ 8 ≤ Km' ∧
      clipStep (1 / 10000) 8 Kp' - clipStep (1 / 10000) 8 Km' = 0)) ∧
    -- (3) Common-mode wake-up pulse leaves immediate contrast invariant and respects [Kmin, Kmax]
    (∀ (Kmin Kmax Kstar Kp Km : ℝ),
      (applyWakePulse Kmax Kstar Kp Km).1 - (applyWakePulse Kmax Kstar Kp Km).2 = Kp - Km ∧
      (Kmin ≤ Kp → Kp ≤ Kmax → Kmin ≤ Km → Km ≤ Kmax →
        0 ≤ wakePulseDelta Kmax Kstar Kp Km ∧
        Kmin ≤ (applyWakePulse Kmax Kstar Kp Km).1 ∧
        (applyWakePulse Kmax Kstar Kp Km).1 ≤ Kmax ∧
        Kmin ≤ (applyWakePulse Kmax Kstar Kp Km).2 ∧
        (applyWakePulse Kmax Kstar Kp Km).2 ≤ Kmax)) ∧
    -- (4) Exact local frozen-exposure free-capital potential derivative (§2.1)
    (∀ (sgn η r c η_c h a K : ℝ), -1 < K →
      HasDerivAt (localCapPot sgn η r c η_c h a)
        (η * (c * ratResp K - 2 * K / r) + η_c * (sgn * h * ratResp K - 2 * a * K / r)) K) := by
  refine ⟨?_, ⟨?_, ?_, ?_⟩, ?_, ?_⟩
  · -- (1) Contrast response
    intro η r c η_c h a k Kmin Kmax
    have hdiff : ratStep 1 η r c η_c h a k - ratStep (-1) η r c η_c h a k =
        2 * η_c * h * ratResp k := by
      unfold ratStep; ring
    refine ⟨hdiff, fun h1lo h1hi h2lo h2hi => ?_, fun hk hηc hh => ?_⟩
    · unfold clipStep
      rw [min_eq_right h1hi, max_eq_right h1lo, min_eq_right h2hi, max_eq_right h2lo]
      exact hdiff
    · have hRpos : 0 < ratResp k := div_pos hk (by linarith)
      exact mul_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero hηc.ne') hh) hRpos.ne'
  · -- (2a) Zero response at k = 0
    intro η r c η_c h a
    have hR0 : ratResp 0 = 0 := by unfold ratResp; norm_num
    refine ⟨hR0, ?_⟩
    unfold ratStep; rw [hR0]; ring
  · -- (2b) General same-cap clipping failure
    intro Kmin Kmax x₁ x₂ hle hcap
    unfold clipStep
    rcases hcap with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [min_eq_left h1, min_eq_left h2, max_eq_right hle, sub_self]
    · have hm1 : min Kmax x₁ ≤ Kmin := (min_le_right Kmax x₁).trans h1
      have hm2 : min Kmax x₂ ≤ Kmin := (min_le_right Kmax x₂).trans h2
      rw [max_eq_left hm1, max_eq_left hm2, sub_self]
  · -- (2c) Concrete upper-cap witness at k = 8
    dsimp only
    have h1 : ratStep 1 1 32 1 (1 / 10) (1 / 10) (1 / 10) 8 = 15107 / 1800 := by
      unfold ratStep ratResp; norm_num
    have h2 : ratStep (-1) 1 32 1 (1 / 10) (1 / 10) (1 / 10) 8 = 15075 / 1800 := by
      unfold ratStep ratResp; norm_num
    rw [h1, h2]
    refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, ?_⟩
    unfold clipStep
    norm_num
  · -- (3) Common-mode wake-up pulse invariance & box safety
    intro Kmin Kmax Kstar Kp Km
    refine ⟨by unfold applyWakePulse; ring, fun hplo hphi hmlo hmhi => ?_⟩
    have hmaxle : max Kp Km ≤ Kmax := max_le hphi hmhi
    have hδ0 : 0 ≤ wakePulseDelta Kmax Kstar Kp Km :=
      le_min (sub_nonneg.mpr hmaxle) (le_max_left 0 _)
    have hδhi : wakePulseDelta Kmax Kstar Kp Km ≤ Kmax - max Kp Km := min_le_left _ _
    have hple : Kp ≤ max Kp Km := le_max_left _ _
    have hmle : Km ≤ max Kp Km := le_max_right _ _
    unfold applyWakePulse
    dsimp only
    refine ⟨hδ0, by linarith, by linarith, by linarith, by linarith⟩
  · -- (4) Local free-capital potential derivative
    intro sgn η r c η_c h a K hK
    have h1K : 0 < 1 + K := by linarith
    have hd_log : HasDerivAt (fun x : ℝ => Real.log (1 + x)) (1 / (1 + K)) K := by
      have h1 : HasDerivAt (fun x : ℝ => 1 + x) 1 K := (hasDerivAt_id K).const_add 1
      simpa [one_div] using h1.log h1K.ne'
    have hd_G : HasDerivAt (fun x : ℝ => x - Real.log (1 + x)) (ratResp K) K := by
      have hsub := (hasDerivAt_id K).sub hd_log
      convert hsub using 1
      unfold ratResp
      field_simp [h1K.ne']
      ring
    have hd_sq : HasDerivAt (fun x : ℝ => (η + η_c * a) * x ^ 2 / r)
        ((η + η_c * a) * (2 * K) / r) K := by
      have h2 : HasDerivAt (fun x : ℝ => x ^ 2) (2 * K) K := by
        simpa using hasDerivAt_pow 2 K
      exact (h2.const_mul (η + η_c * a)).div_const r
    have hd_tot := (hd_G.const_mul (η * c + sgn * η_c * h)).sub hd_sq
    convert hd_tot using 1
    ring

end Target3

/-! ## Section 4 — Target 4 (`opponent_reply_horizon_flip`) -/

section Target4

private lemma fin2_opt_eq_zero {q : Fin 2 → ℝ} (h : q 1 < q 0) :
    optActions .own q = {0} := by
  ext a; simp only [optActions, Set.mem_setOf_eq, Set.mem_singleton_iff, Actor.sign, one_mul]
  constructor
  · intro ha; fin_cases a
    · rfl
    · exact absurd (ha 0) (not_le.mpr h)
  · intro ha b; rw [ha]; fin_cases b
    · exact le_rfl
    · exact h.le

private lemma fin2_opt_eq_one {q : Fin 2 → ℝ} (h : q 0 < q 1) :
    optActions .own q = {1} := by
  ext a; simp only [optActions, Set.mem_setOf_eq, Set.mem_singleton_iff, Actor.sign, one_mul]
  constructor
  · intro ha; fin_cases a
    · exact absurd (ha 1) (not_le.mpr h)
    · rfl
  · intro ha b; rw [ha]; fin_cases b
    · exact h.le
    · exact le_rfl

private lemma hardBackup_fin2_own (a b : ℝ) : hardBackup .own ![a, b] = max a b := by
  simp only [hardBackup]
  apply le_antisymm
  · refine Finset.sup'_le _ _ fun i _ => ?_
    fin_cases i
    · exact le_max_left a b
    · exact le_max_right a b
  · exact max_le
      (Finset.le_sup' (f := ![a, b]) (Finset.mem_univ (0 : Fin 2)))
      (Finset.le_sup' (f := ![a, b]) (Finset.mem_univ (1 : Fin 2)))

private lemma hardBackup_fin2_opp (a b : ℝ) : hardBackup .opp ![a, b] = min a b := by
  simp only [hardBackup]
  apply le_antisymm
  · exact le_min
      (Finset.inf'_le (f := ![a, b]) (Finset.mem_univ (0 : Fin 2)))
      (Finset.inf'_le (f := ![a, b]) (Finset.mem_univ (1 : Fin 2)))
  · refine Finset.le_inf' _ _ fun i _ => ?_
    fin_cases i
    · exact min_le_left a b
    · exact min_le_right a b

private lemma hardVal_wrapTwoSingletons {d : ℕ} (t : AdvTree d) :
    hardVal (wrapTwoSingletons t) = hardVal t := by
  simp only [wrapTwoSingletons, hardVal, hardBackup]
  have h1 : Finset.univ.inf' Finset.univ_nonempty (fun _ : Fin 1 => hardVal t) = hardVal t := by
    apply le_antisymm
    · exact Finset.inf'_le (f := fun _ : Fin 1 => hardVal t) (Finset.mem_univ 0)
    · exact Finset.le_inf' _ _ fun _ _ => le_rfl
  rw [h1]
  apply le_antisymm
  · exact Finset.sup'_le _ _ fun _ _ => le_rfl
  · exact Finset.le_sup' (f := fun _ : Fin 1 => hardVal t) (Finset.mem_univ 0)

/-- **Target 4 (`opponent_reply_horizon_flip`, §4.4 / §1.3, §3.1, `.mathematics`):**
1. **d1 → d2 Horizon Flip (`3/4, 1/4` trap vs. `(-1, 1)` & `(1/2, 1/2)` replies):** Sharp d1 selects
   the trap (`{0}`, value `3/4`), whereas sharp d2 selects safety (`{1}`, value `1/2`).
2. **Embedded 3 → 4 Reversal:** Embedding below two singleton actions yields both the depth-3→4 value
   reversal (`3/4 → 1/2`) and the root-choice 3→4 reversal (`{0} → {1}`).
3. **Reverse Witness (Refuting "Even Always Wins"):** Constructs a concrete tree where sharp d1 and
   true sharp d3 both select the winning line (`{0}`, values `1/2` and `+1`), while even sharp d2
   wrongly selects the losing line (`{1}`, value `1/4`).
4. **Forced Pass Changing Actor at Constant Placement Depth:** Proves that inserting a forced `.pass`
   flips `finalActor` at unchanged even `placementDepth = 2`, showing even placement depth does not
   guarantee actor parity. -/
theorem opponent_reply_horizon_flip :
    let p2 : Fin 2 → ℝ := fun _ => 1 / 2
    -- (1) d1 → d2 trap-to-safety flip
    let ch_d1 : Fin 2 → AdvTree 0 := ![.leaf (3 / 4), .leaf (1 / 4)]
    let tree_d1 : AdvTree 1 := .node .own 1 p2 ch_d1
    let ch_d2 : Fin 2 → AdvTree 1 :=
      ![.node .opp 1 p2 ![.leaf (-1), .leaf 1], .node .opp 1 p2 ![.leaf (1 / 2), .leaf (1 / 2)]]
    let tree_d2 : AdvTree 2 := .node .own 1 p2 ch_d2
    -- (2) Embedded 3 → 4 reversal (prefix wrap + root-choice wrap)
    let tree_d3_prefix : AdvTree 3 := wrapTwoSingletons tree_d1
    let tree_d4_prefix : AdvTree 4 := wrapTwoSingletons tree_d2
    let ch_d3_root : Fin 2 → AdvTree 2 := ![wrapTwoSingletons (.leaf (3 / 4)), wrapTwoSingletons (.leaf (1 / 4))]
    let ch_d4_root : Fin 2 → AdvTree 3 := ![wrapTwoSingletons (ch_d2 0), wrapTwoSingletons (ch_d2 1)]
    let tree_d3_root : AdvTree 3 := .node .own 1 p2 ch_d3_root
    let tree_d4_root : AdvTree 4 := .node .own 1 p2 ch_d4_root
    -- (3) Reverse witness: accurate d1, wrong d2 leaves corrected at d3
    let rev_ch1 : Fin 2 → AdvTree 0 := ![.leaf (1 / 2), .leaf (-(1 / 2))]
    let rev_d1 : AdvTree 1 := .node .own 1 p2 rev_ch1
    let rev_ch2 : Fin 2 → AdvTree 1 :=
      ![.node .opp 1 p2 ![.leaf (-(3 / 4)), .leaf (-(3 / 4))],
        .node .opp 1 p2 ![.leaf (1 / 4), .leaf (1 / 4)]]
    let rev_d2 : AdvTree 2 := .node .own 1 p2 rev_ch2
    let rev_ch3 : Fin 2 → AdvTree 2 :=
      ![.node .opp 1 p2 ![.node .own 1 p2 ![.leaf 1, .leaf (-1)], .node .own 1 p2 ![.leaf 1, .leaf (-1)]],
        .node .opp 1 p2 ![.node .own 1 p2 ![.leaf (-1), .leaf (-1)], .node .own 1 p2 ![.leaf (-1), .leaf (-1)]]]
    let rev_d3 : AdvTree 3 := .node .own 1 p2 rev_ch3
    -- Claims
    (hardVal tree_d1 = 3 / 4 ∧ optActions .own (fun a => hardVal (ch_d1 a)) = {0} ∧
     hardVal (ch_d2 0) = -1 ∧ hardVal (ch_d2 1) = 1 / 2 ∧
     hardVal tree_d2 = 1 / 2 ∧ optActions .own (fun a => hardVal (ch_d2 a)) = {1}) ∧
    (hardVal tree_d3_prefix = 3 / 4 ∧ hardVal tree_d4_prefix = 1 / 2 ∧
     hardVal tree_d3_root = 3 / 4 ∧ optActions .own (fun a => hardVal (ch_d3_root a)) = {0} ∧
     hardVal tree_d4_root = 1 / 2 ∧ optActions .own (fun a => hardVal (ch_d4_root a)) = {1}) ∧
    (hardVal rev_d1 = 1 / 2 ∧ optActions .own (fun a => hardVal (rev_ch1 a)) = {0} ∧
     hardVal rev_d2 = 1 / 4 ∧ optActions .own (fun a => hardVal (rev_ch2 a)) = {1} ∧
     hardVal rev_d3 = 1 ∧ optActions .own (fun a => hardVal (rev_ch3 a)) = {0}) ∧
    ((∀ (a : Actor) (s : List DepthStep),
        placementDepth (.pass :: s) = placementDepth s ∧
        finalActor a (.pass :: s) = (finalActor a s).flip) ∧
     placementDepth [.place, .place] = 2 ∧
     placementDepth [.place, .pass, .place] = 2 ∧
     finalActor .own [.place, .place] = .own ∧
     finalActor .own [.place, .pass, .place] = .opp) := by
  dsimp only
  have hfn2 : ∀ (f : Fin 2 → ℝ), f = ![f 0, f 1] := fun f => by ext i; fin_cases i <;> rfl
  have hd1_ch : (fun a : Fin 2 => hardVal ((![.leaf (3 / 4), .leaf (1 / 4)] : Fin 2 → AdvTree 0) a)) =
      ![3 / 4, 1 / 4] := by ext i; fin_cases i <;> rfl
  have hd2_0 : hardVal (.node .opp 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf 1] : AdvTree 1) = -1 := by
    simp only [hardVal]
    rw [hfn2 (fun a => hardVal ((![.leaf (-1), .leaf 1] : Fin 2 → AdvTree 0) a))]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, hardVal, hardBackup_fin2_opp]
    norm_num
  have hd2_1 : hardVal (.node .opp 1 (fun _ => 1 / 2) ![.leaf (1 / 2), .leaf (1 / 2)] : AdvTree 1) = 1 / 2 := by
    simp only [hardVal]
    rw [hfn2 (fun a => hardVal ((![.leaf (1 / 2), .leaf (1 / 2)] : Fin 2 → AdvTree 0) a))]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, hardVal, hardBackup_fin2_opp]
    norm_num
  have hd2_ch : (fun a : Fin 2 =>
      hardVal ((![.node .opp 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf 1],
                  .node .opp 1 (fun _ => 1 / 2) ![.leaf (1 / 2), .leaf (1 / 2)]] : Fin 2 → AdvTree 1) a)) =
      ![-1, 1 / 2] := by
    ext i; fin_cases i
    · simpa using hd2_0
    · simpa using hd2_1
  have hd1_val : hardVal (.node .own 1 (fun _ => 1 / 2) ![.leaf (3 / 4), .leaf (1 / 4)] : AdvTree 1) = 3 / 4 := by
    simp only [hardVal]; rw [hd1_ch, hardBackup_fin2_own]; norm_num
  have hd2_val : hardVal (.node .own 1 (fun _ => 1 / 2)
      ![.node .opp 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf 1],
        .node .opp 1 (fun _ => 1 / 2) ![.leaf (1 / 2), .leaf (1 / 2)]] : AdvTree 2) = 1 / 2 := by
    simp only [hardVal]; rw [hd2_ch, hardBackup_fin2_own]; norm_num
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- (1) d1 → d2 flip
    refine ⟨hd1_val, ?_, hd2_0, hd2_1, hd2_val, ?_⟩
    · rw [hd1_ch]; exact fin2_opt_eq_zero (by norm_num)
    · rw [hd2_ch]; exact fin2_opt_eq_one (by norm_num)
  · -- (2) 3 → 4 reversal
    have hd3_root_ch : (fun a : Fin 2 =>
        hardVal ((![wrapTwoSingletons (.leaf (3 / 4)), wrapTwoSingletons (.leaf (1 / 4))] : Fin 2 → AdvTree 2) a)) =
        ![3 / 4, 1 / 4] := by
      ext i; fin_cases i <;> simp [hardVal_wrapTwoSingletons, hardVal]
    have hd4_root_ch : (fun a : Fin 2 =>
        hardVal ((![wrapTwoSingletons ((![.node .opp 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf 1],
                                          .node .opp 1 (fun _ => 1 / 2) ![.leaf (1 / 2), .leaf (1 / 2)]] :
                                          Fin 2 → AdvTree 1) 0),
                    wrapTwoSingletons ((![.node .opp 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf 1],
                                          .node .opp 1 (fun _ => 1 / 2) ![.leaf (1 / 2), .leaf (1 / 2)]] :
                                          Fin 2 → AdvTree 1) 1)] :
          Fin 2 → AdvTree 3) a)) = ![-1, 1 / 2] := by
      ext i; fin_cases i
      · simp only [Matrix.cons_val_zero]; exact hd2_0
      · simp only [Matrix.cons_val_one]; exact hd2_1
    refine ⟨by rw [hardVal_wrapTwoSingletons, hd1_val],
      by rw [hardVal_wrapTwoSingletons, hd2_val],
      by simp only [hardVal]; rw [hd3_root_ch, hardBackup_fin2_own]; norm_num,
      by rw [hd3_root_ch]; exact fin2_opt_eq_zero (by norm_num),
      by simp only [hardVal]; rw [hd4_root_ch, hardBackup_fin2_own]; norm_num,
      by rw [hd4_root_ch]; exact fin2_opt_eq_one (by norm_num)⟩
  · -- (3) Reverse witness: accurate d1, wrong d2, corrected at d3
    have hrev1_ch : (fun a : Fin 2 => hardVal ((![.leaf (1 / 2), .leaf (-(1 / 2))] : Fin 2 → AdvTree 0) a)) =
        ![1 / 2, -(1 / 2)] := by ext i; fin_cases i <;> rfl
    have hrev2_0 : hardVal (.node .opp 1 (fun _ => 1 / 2) ![.leaf (-(3 / 4)), .leaf (-(3 / 4))] : AdvTree 1) =
        -(3 / 4) := by
      simp only [hardVal]
      rw [hfn2 (fun a => hardVal ((![.leaf (-(3 / 4)), .leaf (-(3 / 4))] : Fin 2 → AdvTree 0) a))]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, hardVal, hardBackup_fin2_opp]
      norm_num
    have hrev2_1 : hardVal (.node .opp 1 (fun _ => 1 / 2) ![.leaf (1 / 4), .leaf (1 / 4)] : AdvTree 1) =
        1 / 4 := by
      simp only [hardVal]
      rw [hfn2 (fun a => hardVal ((![.leaf (1 / 4), .leaf (1 / 4)] : Fin 2 → AdvTree 0) a))]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, hardVal, hardBackup_fin2_opp]
      norm_num
    have hrev2_ch : (fun a : Fin 2 =>
        hardVal ((![.node .opp 1 (fun _ => 1 / 2) ![.leaf (-(3 / 4)), .leaf (-(3 / 4))],
                    .node .opp 1 (fun _ => 1 / 2) ![.leaf (1 / 4), .leaf (1 / 4)]] : Fin 2 → AdvTree 1) a)) =
        ![-(3 / 4), 1 / 4] := by
      ext i; fin_cases i
      · simpa using hrev2_0
      · simpa using hrev2_1
    have hown_pm : hardVal (.node .own 1 (fun _ => 1 / 2) ![.leaf 1, .leaf (-1)] : AdvTree 1) = 1 := by
      simp only [hardVal]
      rw [hfn2 (fun a => hardVal ((![.leaf 1, .leaf (-1)] : Fin 2 → AdvTree 0) a))]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, hardVal, hardBackup_fin2_own]
      norm_num
    have hown_mm : hardVal (.node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)] : AdvTree 1) = -1 := by
      simp only [hardVal]
      rw [hfn2 (fun a => hardVal ((![.leaf (-1), .leaf (-1)] : Fin 2 → AdvTree 0) a))]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, hardVal, hardBackup_fin2_own]
      norm_num
    have hrev3_0 : hardVal (.node .opp 1 (fun _ => 1 / 2)
        ![.node .own 1 (fun _ => 1 / 2) ![.leaf 1, .leaf (-1)],
          .node .own 1 (fun _ => 1 / 2) ![.leaf 1, .leaf (-1)]] : AdvTree 2) = 1 := by
      simp only [hardVal]
      have hsub : (fun a : Fin 2 => hardVal ((![.node .own 1 (fun _ => 1 / 2) ![.leaf 1, .leaf (-1)],
          .node .own 1 (fun _ => 1 / 2) ![.leaf 1, .leaf (-1)]] : Fin 2 → AdvTree 1) a)) = ![1, 1] := by
        ext i; fin_cases i <;> simpa using hown_pm
      rw [hsub, hardBackup_fin2_opp]; norm_num
    have hrev3_1 : hardVal (.node .opp 1 (fun _ => 1 / 2)
        ![.node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)],
          .node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)]] : AdvTree 2) = -1 := by
      simp only [hardVal]
      have hsub : (fun a : Fin 2 => hardVal ((![.node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)],
          .node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)]] : Fin 2 → AdvTree 1) a)) = ![-1, -1] := by
        ext i; fin_cases i <;> simpa using hown_mm
      rw [hsub, hardBackup_fin2_opp]; norm_num
    have hrev3_ch : (fun a : Fin 2 =>
        hardVal ((![.node .opp 1 (fun _ => 1 / 2)
                      ![.node .own 1 (fun _ => 1 / 2) ![.leaf 1, .leaf (-1)],
                        .node .own 1 (fun _ => 1 / 2) ![.leaf 1, .leaf (-1)]],
                    .node .opp 1 (fun _ => 1 / 2)
                      ![.node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)],
                        .node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)]]] : Fin 2 → AdvTree 2) a)) =
        ![1, -1] := by
      ext i; fin_cases i
      · simpa using hrev3_0
      · simpa using hrev3_1
    refine ⟨by simp only [hardVal]; rw [hrev1_ch, hardBackup_fin2_own]; norm_num,
      by rw [hrev1_ch]; exact fin2_opt_eq_zero (by norm_num),
      by simp only [hardVal]; rw [hrev2_ch, hardBackup_fin2_own]; norm_num,
      by rw [hrev2_ch]; exact fin2_opt_eq_one (by norm_num),
      by simp only [hardVal]; rw [hrev3_ch, hardBackup_fin2_own]; norm_num,
      by rw [hrev3_ch]; exact fin2_opt_eq_zero (by norm_num)⟩
  · -- (4) Forced pass changing actor at constant placement depth
    have hpass_flip : ∀ (a : Actor) (s : List DepthStep),
        finalActor a.flip s = (finalActor a s).flip := by
      intro a s
      induction s generalizing a with
      | nil => rfl
      | cons _ _ ih => exact ih a.flip
    refine ⟨fun a s => ⟨rfl, by simp only [finalActor]; exact hpass_flip a s⟩,
      rfl, rfl, rfl, rfl⟩

end Target4

/-! ## Section 5 — Target 5 (`focused_mass_error_and_shadow`) -/

section Target5

private lemma tempPartition_pos (actor : Actor) {τ : ℝ} {k : ℕ} (p q : Fin (k + 1) → ℝ)
    (hp : ∀ a, 0 < p a) : 0 < tempPartition actor τ p q := by
  unfold tempPartition
  exact Finset.sum_pos (fun a _ => mul_pos (hp a) (Real.exp_pos _)) Finset.univ_nonempty

private lemma local_focused_mass_bounds (actor : Actor) {k : ℕ} (τ δ : ℝ)
    (p q q' : Fin (k + 1) → ℝ) (O : Finset (Fin (k + 1)))
    (hτ : 0 < τ) (hδ : 0 ≤ δ) (hp : ∀ a, 0 < p a)
    (hagree : ∀ a, a ∉ O → q' a = q a)
    (hdev : ∀ a, a ∈ O → |q' a - q a| ≤ δ) :
    let Zq := tempPartition actor τ p q
    let Zq' := tempPartition actor τ p q'
    let ε := omittedMass actor τ p q O
    0 < Zq ∧ 0 < Zq' ∧ 0 ≤ ε ∧ ε ≤ 1 ∧
    1 - ε + ε * Real.exp (-δ / τ) ≤ Zq' / Zq ∧
    Zq' / Zq ≤ 1 - ε + ε * Real.exp (δ / τ) ∧
    |softBackup actor τ p q' - softBackup actor τ p q| ≤
      τ * Real.log (1 + ε * (Real.exp (δ / τ) - 1)) := by
  dsimp only
  set w : Fin (k + 1) → ℝ := fun a => p a * Real.exp (actor.sign * q a / τ)
  set w' : Fin (k + 1) → ℝ := fun a => p a * Real.exp (actor.sign * q' a / τ)
  set Zq := tempPartition actor τ p q
  set Zq' := tempPartition actor τ p q'
  set SO := ∑ a ∈ O, w a
  set SC := ∑ a ∈ Oᶜ, w a
  set ε := omittedMass actor τ p q O
  have hZq : 0 < Zq := tempPartition_pos actor p q hp
  have hZq' : 0 < Zq' := tempPartition_pos actor p q' hp
  have hw_pos : ∀ a, 0 < w a := fun a => mul_pos (hp a) (Real.exp_pos _)
  have hSO_nn : 0 ≤ SO := Finset.sum_nonneg fun a _ => (hw_pos a).le
  have hSC_nn : 0 ≤ SC := Finset.sum_nonneg fun a _ => (hw_pos a).le
  have hsplit : SO + SC = Zq := Finset.sum_add_sum_compl O w
  have hsplit' : (∑ a ∈ O, w' a) + (∑ a ∈ Oᶜ, w' a) = Zq' := Finset.sum_add_sum_compl O w'
  have hCeq : ∑ a ∈ Oᶜ, w' a = SC := by
    refine Finset.sum_congr rfl fun a ha => ?_
    have hna : a ∉ O := Finset.mem_compl.mp ha
    simp only [w', w, hagree a hna]
  have hO_lo : Real.exp (-δ / τ) * SO ≤ ∑ a ∈ O, w' a := by
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun a ha => ?_
    have hdiff : |actor.sign * q' a - actor.sign * q a| ≤ δ := by
      have h1 : actor.sign * q' a - actor.sign * q a = actor.sign * (q' a - q a) := by ring
      have hsign : |actor.sign| = 1 := by cases actor <;> simp [Actor.sign]
      rw [h1, abs_mul, hsign, one_mul]
      exact hdev a ha
    have hle : actor.sign * q a / τ + (-δ / τ) ≤ actor.sign * q' a / τ := by
      have h0 := (abs_le.mp hdiff).1
      have hdiv := div_le_div_of_nonneg_right (by linarith : actor.sign * q a - δ ≤ actor.sign * q' a) hτ.le
      have halg : (actor.sign * q a - δ) / τ = actor.sign * q a / τ + (-δ / τ) := by ring
      linarith
    have hexp : Real.exp (-δ / τ) * Real.exp (actor.sign * q a / τ) ≤
        Real.exp (actor.sign * q' a / τ) := by
      rw [← Real.exp_add]
      exact Real.exp_le_exp.mpr (by linarith)
    calc Real.exp (-δ / τ) * (p a * Real.exp (actor.sign * q a / τ))
        = p a * (Real.exp (-δ / τ) * Real.exp (actor.sign * q a / τ)) := by ring
      _ ≤ p a * Real.exp (actor.sign * q' a / τ) := mul_le_mul_of_nonneg_left hexp (hp a).le
  have hO_hi : (∑ a ∈ O, w' a) ≤ Real.exp (δ / τ) * SO := by
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun a ha => ?_
    have hdiff : |actor.sign * q' a - actor.sign * q a| ≤ δ := by
      have h1 : actor.sign * q' a - actor.sign * q a = actor.sign * (q' a - q a) := by ring
      have hsign : |actor.sign| = 1 := by cases actor <;> simp [Actor.sign]
      rw [h1, abs_mul, hsign, one_mul]
      exact hdev a ha
    have hle : actor.sign * q' a / τ ≤ actor.sign * q a / τ + δ / τ := by
      have h0 := (abs_le.mp hdiff).2
      have hdiv := div_le_div_of_nonneg_right (by linarith : actor.sign * q' a ≤ actor.sign * q a + δ) hτ.le
      have halg : (actor.sign * q a + δ) / τ = actor.sign * q a / τ + δ / τ := by ring
      linarith
    have hexp : Real.exp (actor.sign * q' a / τ) ≤
        Real.exp (δ / τ) * Real.exp (actor.sign * q a / τ) := by
      rw [← Real.exp_add]
      exact Real.exp_le_exp.mpr (by linarith)
    calc p a * Real.exp (actor.sign * q' a / τ)
        ≤ p a * (Real.exp (δ / τ) * Real.exp (actor.sign * q a / τ)) :=
          mul_le_mul_of_nonneg_left hexp (hp a).le
      _ = Real.exp (δ / τ) * (p a * Real.exp (actor.sign * q a / τ)) := by ring
  have hε_eq : ε = SO / Zq := rfl
  have hε0 : 0 ≤ ε := div_nonneg hSO_nn hZq.le
  have hε1 : ε ≤ 1 := by
    rw [hε_eq, div_le_one hZq]; linarith
  have h1mε : 1 - ε = SC / Zq := by
    rw [hε_eq]; field_simp [hZq.ne']; linarith
  have hrat_lo : 1 - ε + ε * Real.exp (-δ / τ) ≤ Zq' / Zq := by
    rw [h1mε, hε_eq]
    have hlhs : SC / Zq + SO / Zq * Real.exp (-δ / τ) = (Real.exp (-δ / τ) * SO + SC) / Zq := by
      field_simp [hZq.ne']; ring
    rw [hlhs]
    refine div_le_div_of_nonneg_right ?_ hZq.le
    linarith [hsplit', hCeq, hO_lo]
  have hrat_hi : Zq' / Zq ≤ 1 - ε + ε * Real.exp (δ / τ) := by
    rw [h1mε, hε_eq]
    have hrhs : SC / Zq + SO / Zq * Real.exp (δ / τ) = (Real.exp (δ / τ) * SO + SC) / Zq := by
      field_simp [hZq.ne']; ring
    rw [hrhs]
    refine div_le_div_of_nonneg_right ?_ hZq.le
    linarith [hsplit', hCeq, hO_hi]
  -- Product inequality A * B ≥ 1 gives symmetric log bound
  set A := 1 - ε + ε * Real.exp (-δ / τ)
  set B := 1 - ε + ε * Real.exp (δ / τ)
  have hA_pos : 0 < A := by
    by_cases hεz : ε = 0
    · simp [A, hεz]
    · have hεp : 0 < ε := lt_of_le_of_ne hε0 (Ne.symm hεz)
      have h2p : 0 < ε * Real.exp (-δ / τ) := mul_pos hεp (Real.exp_pos _)
      linarith
  have hB_ge1 : 1 ≤ B := by
    have hexp_ge1 : 1 ≤ Real.exp (δ / τ) := Real.one_le_exp (div_nonneg hδ hτ.le)
    nlinarith
  have hB_pos : 0 < B := by linarith
  have hAB_ge1 : 1 ≤ A * B := by
    have hprod_exp : Real.exp (-δ / τ) * Real.exp (δ / τ) = 1 := by
      rw [← Real.exp_add]
      have h0 : -δ / τ + δ / τ = 0 := by ring
      rw [h0, Real.exp_zero]
    have hcosh : 2 ≤ Real.exp (δ / τ) + Real.exp (-δ / τ) := by
      have he1 : Real.exp (δ / (2 * τ)) ^ 2 = Real.exp (δ / τ) := by
        rw [sq, ← Real.exp_add]; congr 1; ring
      have he2 : Real.exp (-(δ / (2 * τ))) ^ 2 = Real.exp (-δ / τ) := by
        rw [sq, ← Real.exp_add]; congr 1; ring
      have he3 : Real.exp (δ / (2 * τ)) * Real.exp (-(δ / (2 * τ))) = 1 := by
        rw [← Real.exp_add]; simp
      nlinarith [sq_nonneg (Real.exp (δ / (2 * τ)) - Real.exp (-(δ / (2 * τ))))]
    have hident : A * B - 1 = ε * (1 - ε) * (Real.exp (δ / τ) + Real.exp (-δ / τ) - 2) := by
      have : A * B = (1 - ε) ^ 2 + ε * (1 - ε) * (Real.exp (δ / τ) + Real.exp (-δ / τ)) +
          ε ^ 2 * (Real.exp (-δ / τ) * Real.exp (δ / τ)) := by ring
      rw [this, hprod_exp]; ring
    have hnn : 0 ≤ ε * (1 - ε) * (Real.exp (δ / τ) + Real.exp (-δ / τ) - 2) :=
      mul_nonneg (mul_nonneg hε0 (by linarith)) (by linarith)
    linarith
  have hinvB_le : B⁻¹ ≤ Zq' / Zq := by
    have h1 : B⁻¹ ≤ A := (inv_le_iff_one_le_mul₀ hB_pos).mpr (by linarith)
    exact h1.trans hrat_lo
  have hlog_abs : |Real.log (Zq' / Zq)| ≤ Real.log B := by
    rw [abs_le]
    constructor
    · calc -Real.log B = Real.log B⁻¹ := (Real.log_inv B).symm
        _ ≤ Real.log (Zq' / Zq) := Real.log_le_log (inv_pos.mpr hB_pos) hinvB_le
    · exact Real.log_le_log (div_pos hZq' hZq) hrat_hi
  have hBeq : B = 1 + ε * (Real.exp (δ / τ) - 1) := by ring
  have hsoft_diff : |softBackup actor τ p q' - softBackup actor τ p q| = τ * |Real.log (Zq' / Zq)| := by
    unfold softBackup wave
    have h1 : actor.sign * (τ * Real.log Zq') - actor.sign * (τ * Real.log Zq) =
        actor.sign * (τ * Real.log (Zq' / Zq)) := by
      rw [Real.log_div hZq'.ne' hZq.ne']; ring
    have hsign : |actor.sign| = 1 := by cases actor <;> simp [Actor.sign]
    change |actor.sign * (τ * Real.log Zq') - actor.sign * (τ * Real.log Zq)| = _
    rw [h1, abs_mul, hsign, one_mul, abs_mul, abs_of_pos hτ]
  refine ⟨hZq, hZq', hε0, hε1, hrat_lo, hrat_hi, ?_⟩
  rw [hsoft_diff, ← hBeq]
  exact mul_le_mul_of_nonneg_left hlog_abs hτ.le

private lemma focused_tree_lift_aux {d : ℕ} (T : FocusedDiffTree d) {τ : ℝ} (hτ : 0 < τ)
    (hv : FocusedDiffValid τ T) :
    |softVal τ T.fullTree - softVal τ T.hybTree| ≤ focusedTreeBound τ T := by
  induction T with
  | leaf vHyb vFull => exact le_rfl
  | node actor k p O δ child ih =>
      rcases hv with ⟨hp, hs, hδ, hdev, hch⟩
      simp only [FocusedDiffTree.fullTree, FocusedDiffTree.hybTree, softVal, focusedTreeBound]
      set qFull : Fin (k + 1) → ℝ := fun a => softVal τ (child a).fullTree
      set qHyb : Fin (k + 1) → ℝ := fun a => softVal τ (child a).hybTree
      set qMid : Fin (k + 1) → ℝ := fun a => if a ∈ O then qHyb a else qFull a
      set childErr := Finset.univ.sup' Finset.univ_nonempty (fun a =>
        if a ∈ O then (0 : ℝ) else focusedTreeBound τ (child a))
      have hloc := (local_focused_mass_bounds actor τ δ p qMid qFull O hτ hδ hp
        (fun a hna => by simp [qMid, hna])
        (fun a ha => by simpa [qMid, ha] using hdev a ha)).2.2.2.2.2.2
      have hchildErr_nn : 0 ≤ childErr := by
        have h0 : (if (0 : Fin (k + 1)) ∈ O then (0 : ℝ) else focusedTreeBound τ (child 0)) ≤ childErr :=
          Finset.le_sup' (f := fun a => if a ∈ O then (0 : ℝ) else focusedTreeBound τ (child a))
            (Finset.mem_univ 0)
        by_cases h0O : (0 : Fin (k + 1)) ∈ O
        · simpa [h0O] using h0
        · have hbound_nn : 0 ≤ focusedTreeBound τ (child 0) :=
            (abs_nonneg _).trans (ih 0 (hch 0))
          rw [if_neg h0O] at h0
          exact hbound_nn.trans h0
      have hmid_hyb : |softBackup actor τ p qMid - softBackup actor τ p qHyb| ≤ childErr := by
        have hpoint : ∀ a, |qMid a - qHyb a| ≤ childErr := by
          intro a
          by_cases ha : a ∈ O
          · simp [qMid, ha, hchildErr_nn]
          · simp only [qMid, ha, ↓reduceIte]
            calc |qFull a - qHyb a| ≤ focusedTreeBound τ (child a) := ih a (hch a)
              _ = (if a ∈ O then (0 : ℝ) else focusedTreeBound τ (child a)) := by simp [ha]
              _ ≤ childErr :=
                Finset.le_sup' (f := fun b => if b ∈ O then (0 : ℝ) else focusedTreeBound τ (child b))
                  (Finset.mem_univ a)
        have h1 : softBackup actor τ p qMid ≤ softBackup actor τ p qHyb + childErr := by
          calc softBackup actor τ p qMid
              = localBackup (.soft τ) actor p qMid := rfl
            _ ≤ localBackup (.soft τ) actor p (fun a => qHyb a + childErr) :=
                localBackup_mono (.soft τ) actor p _ _ hτ (fun a => (hp a).le) hs
                  (fun a => by linarith [(abs_le.mp (hpoint a)).2])
            _ = softBackup actor τ p qHyb + childErr :=
                localBackup_add_const (.soft τ) actor p qHyb hτ (fun a => (hp a).le) hs childErr
        have h2 : softBackup actor τ p qHyb ≤ softBackup actor τ p qMid + childErr := by
          calc softBackup actor τ p qHyb
              = localBackup (.soft τ) actor p qHyb := rfl
            _ ≤ localBackup (.soft τ) actor p (fun a => qMid a + childErr) :=
                localBackup_mono (.soft τ) actor p _ _ hτ (fun a => (hp a).le) hs
                  (fun a => by linarith [(abs_le.mp (hpoint a)).1])
            _ = softBackup actor τ p qMid + childErr :=
                localBackup_add_const (.soft τ) actor p qMid hτ (fun a => (hp a).le) hs childErr
        rw [abs_le]; constructor <;> linarith
      calc |softBackup actor τ p qFull - softBackup actor τ p qHyb|
          = |(softBackup actor τ p qFull - softBackup actor τ p qMid) +
              (softBackup actor τ p qMid - softBackup actor τ p qHyb)| := by ring_nf
        _ ≤ |softBackup actor τ p qFull - softBackup actor τ p qMid| +
            |softBackup actor τ p qMid - softBackup actor τ p qHyb| := abs_add_le _ _
        _ ≤ τ * Real.log (1 + omittedMass actor τ p qMid O * (Real.exp (δ / τ) - 1)) + childErr :=
            add_le_add hloc hmid_hyb

private lemma focused_softVal_in_cube {d : ℕ} (T : FocusedDiffTree d) {τ : ℝ} (hτ : 0 < τ)
    (hv : FocusedDiffValid τ T) (hc : FocusedDiffInCube T) :
    (-1 ≤ softVal τ T.hybTree ∧ softVal τ T.hybTree ≤ 1) ∧
    (-1 ≤ softVal τ T.fullTree ∧ softVal τ T.fullTree ≤ 1) := by
  induction T with
  | leaf vHyb vFull => exact ⟨⟨hc.1, hc.2.1⟩, ⟨hc.2.2.1, hc.2.2.2⟩⟩
  | node actor k p O δ child ih =>
      rcases hv with ⟨hp, hs, _, _, hch⟩
      have hsub := fun a => ih a (hch a) (hc a)
      simp only [FocusedDiffTree.hybTree, FocusedDiffTree.fullTree, softVal]
      have hbox : ∀ q : Fin (k + 1) → ℝ, (∀ a, -1 ≤ q a ∧ q a ≤ 1) →
          -1 ≤ softBackup actor τ p q ∧ softBackup actor τ p q ≤ 1 := by
        intro q hq
        constructor
        · calc (-1 : ℝ) = localBackup (.soft τ) actor p (fun _ => -1) :=
                (localBackup_const (.soft τ) actor p hτ hs (-1)).symm
            _ ≤ localBackup (.soft τ) actor p q :=
                localBackup_mono (.soft τ) actor p _ _ hτ (fun a => (hp a).le) hs (fun a => (hq a).1)
        · calc localBackup (.soft τ) actor p q
              ≤ localBackup (.soft τ) actor p (fun _ => 1) :=
                localBackup_mono (.soft τ) actor p _ _ hτ (fun a => (hp a).le) hs (fun a => (hq a).2)
            _ = 1 := localBackup_const (.soft τ) actor p hτ hs 1
      exact ⟨hbox _ (fun a => (hsub a).1), hbox _ (fun a => (hsub a).2)⟩

private lemma evalWave_substPackets_eq {S : Type} (mode : BackupMode) (pkt : S → WaveTree S)
    (t : WaveTree S) (v : S → ℝ) :
    evalWave mode (substPackets pkt t) v = evalWave mode t (fun s => evalWave mode (pkt s) v) := by
  induction t with
  | terminal y => rfl
  | leaf s => rfl
  | pass _ ih => exact ih
  | branch actor k p child ih =>
      simp only [substPackets, evalWave]
      congr 1; ext a; exact ih a

private lemma opt_bounds_oriented (actor : Actor) {l q u : ℝ} (hl : l ≤ q) (hu : q ≤ u) :
    optLower actor l u ≤ actor.sign * q ∧ actor.sign * q ≤ optUpper actor l u := by
  cases actor <;> simp only [optLower, optUpper, Actor.sign, one_mul, neg_one_mul] <;>
    constructor <;> linarith

private lemma localBackup_equiv_perm (mode : BackupMode) (actor : Actor) {k : ℕ}
    (p p' q q' : Fin (k + 1) → ℝ) (π : Fin (k + 1) ≃ Fin (k + 1))
    (hp : ∀ a, p' (π a) = p a) (hq : ∀ a, q' (π a) = q a) :
    localBackup mode actor p' q' = localBackup mode actor p q := by
  cases mode with
  | sharp =>
      cases actor with
      | own =>
          simp only [localBackup, hardBackup]
          apply le_antisymm
          · refine Finset.sup'_le _ _ fun b _ => ?_
            have h1 : q' b = q (π.symm b) := by simpa using hq (π.symm b)
            rw [h1]; exact Finset.le_sup' (f := q) (Finset.mem_univ _)
          · refine Finset.sup'_le _ _ fun a _ => ?_
            rw [← hq a]; exact Finset.le_sup' (f := q') (Finset.mem_univ (π a))
      | opp =>
          simp only [localBackup, hardBackup]
          apply le_antisymm
          · refine Finset.le_inf' _ _ fun a _ => ?_
            rw [← hq a]; exact Finset.inf'_le (f := q') (Finset.mem_univ (π a))
          · refine Finset.le_inf' _ _ fun b _ => ?_
            have h1 : q' b = q (π.symm b) := by simpa using hq (π.symm b)
            rw [h1]; exact Finset.inf'_le (f := q) (Finset.mem_univ _)
  | soft τ =>
      simp only [localBackup, softBackup, wave]
      apply congrArg (fun z : ℝ => actor.sign * (τ * Real.log z))
      rw [← Equiv.sum_comp π (fun b => p' b * Real.exp (actor.sign * q' b / τ))]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [hp a, hq a]

private lemma existsUnique_bestWithTie (actor : Actor) {k : ℕ} (q tie : Fin (k + 1) → ℝ)
    (htie : Function.Injective tie) :
    ∃! w : Fin (k + 1), IsBestWithTie actor q tie w := by
  let M : ℝ := Finset.univ.sup' Finset.univ_nonempty (fun a => actor.sign * q a)
  let Sopt : Finset (Fin (k + 1)) := Finset.univ.filter (fun a => actor.sign * q a = M)
  have hSopt_ne : Sopt.Nonempty := by
    obtain ⟨a₀, _, ha₀⟩ := Finset.exists_mem_eq_sup' Finset.univ_nonempty (fun a => actor.sign * q a)
    exact ⟨a₀, Finset.mem_filter.mpr ⟨Finset.mem_univ a₀, ha₀.symm⟩⟩
  obtain ⟨w, hwMem, hwMax⟩ := Finset.exists_max_image Sopt tie hSopt_ne
  have hwEq : actor.sign * q w = M := (Finset.mem_filter.mp hwMem).2
  refine ⟨w, ?_, ?_⟩
  · intro b
    have hle : actor.sign * q b ≤ M := Finset.le_sup' (f := fun a => actor.sign * q a) (Finset.mem_univ b)
    rcases lt_or_eq_of_le hle with hlt | heq
    · exact Or.inl (by linarith)
    · refine Or.inr ⟨by linarith, hwMax b (Finset.mem_filter.mpr ⟨Finset.mem_univ b, heq⟩)⟩
  · intro u hu
    have hu_ge_w := hu w
    have hw_ge_u := (by
      have hle : actor.sign * q u ≤ M := Finset.le_sup' (f := fun a => actor.sign * q a) (Finset.mem_univ u)
      rcases lt_or_eq_of_le hle with hlt | heq
      · exact Or.inl (by linarith)
      · exact Or.inr ⟨by linarith, hwMax u (Finset.mem_filter.mpr ⟨Finset.mem_univ u, heq⟩)⟩ :
      actor.sign * q u < actor.sign * q w ∨ (actor.sign * q u = actor.sign * q w ∧ tie u ≤ tie w))
    rcases hu_ge_w with hlt | ⟨heq, htu⟩
    · rcases hw_ge_u with hlt' | ⟨heq', _⟩ <;> linarith
    · rcases hw_ge_u with hlt' | ⟨_, htw⟩
      · linarith
      · exact htie (le_antisymm htw htu)

/-- **Target 5 (`focused_mass_error_and_shadow`, §4.5 / §3.2, `.mathematics`):**
1. **Local Partition-Ratio & Absolute Focused-Mass Bounds:** For finite fixed full support (`0 < p a`),
   `δ ≥ 0`, `τ > 0`, and hybrid vs. full scores agreeing outside `O` and differing by `≤ δ` on `O`:
   `1 - ε + ε e^{-δ/τ} ≤ Z(q')/Z(q) ≤ 1 - ε + ε e^{δ/τ}` and
   `|W(q') - W(q)| ≤ τ log(1 + ε (e^{δ/τ} - 1))`.
2. **Finite-Tree Lift (with Root `[-1, 1]` Cap at `2`):** Recursive error propagation adding each
   node's post-active-update (`qMid`) focused-mass bound to the maximum propagated child error,
   capped at `2` at the root when all leaves lie in `[-1, 1]`.
3. **Single-Packet Frontier-to-Root Interval Containment, Explicit Two-Placement Packet Witness, &
   Strict Gap Certification:** For a SINGLE valid-support packet substitution map `pkt : S → WaveTree S`,
   given frontier leaf containment `L' ≤ Vtrue ≤ U'` and explicit outer envelope refinement
   `L s ≤ evalWave mode (pkt s) L'` and `evalWave mode (pkt s) U' ≤ U s`, derives the two inner
   packet-root inequalities `eval(L') ≤ eval(Vtrue) ≤ eval(U')` directly by monotonicity and proves
   full 5-term nesting `L_old ≤ L_new ≤ V_true ≤ U_new ≤ U_old` for both sharp and soft backups,
   together with an explicit `IsSimultaneousTwoStepSubst` two-placement packet witness; strict gap
   `certifiesGap actor L U w` certifies `w` as the unique exact optimal action for all `q ∈ [L, U]`.
4. **Child-Bijection Equivariance with Transported Ties:** Under any `π : Fin (k+1) ≃ Fin (k+1)`
   transporting weights, scores, intervals, and injective tie keys, backup values, omitted Gibbs
   mass, interval certificates, and the unique tie-broken selector are strictly equivariant. -/
theorem focused_mass_error_and_shadow :
    -- (1) Local partition-ratio inequalities & absolute bound
    (∀ (actor : Actor) {k : ℕ} (τ δ : ℝ) (p q q' : Fin (k + 1) → ℝ) (O : Finset (Fin (k + 1))),
      0 < τ → 0 ≤ δ → (∀ a, 0 < p a) →
      (∀ a, a ∉ O → q' a = q a) →
      (∀ a, a ∈ O → |q' a - q a| ≤ δ) →
      let Zq := tempPartition actor τ p q
      let Zq' := tempPartition actor τ p q'
      let ε := omittedMass actor τ p q O
      0 < Zq ∧ 0 < Zq' ∧ 0 ≤ ε ∧ ε ≤ 1 ∧
      1 - ε + ε * Real.exp (-δ / τ) ≤ Zq' / Zq ∧
      Zq' / Zq ≤ 1 - ε + ε * Real.exp (δ / τ) ∧
      |softBackup actor τ p q' - softBackup actor τ p q| ≤
        τ * Real.log (1 + ε * (Real.exp (δ / τ) - 1))) ∧
    -- (2) Finite-tree lift (uncapped & capped at 2 on [-1, 1])
    (∀ {d : ℕ} (T : FocusedDiffTree d) (τ : ℝ),
      0 < τ → FocusedDiffValid τ T →
      |softVal τ T.fullTree - softVal τ T.hybTree| ≤ focusedTreeBound τ T ∧
      (FocusedDiffInCube T →
        |softVal τ T.fullTree - softVal τ T.hybTree| ≤ min 2 (focusedTreeBound τ T))) ∧
    -- (3) Single-packet frontier containment + explicit 2-placement packet witness & strict gap certificate
    (((∀ {S : Type} (mode : BackupMode) (t : WaveTree S)
          (pkt : S → WaveTree S) (L U L' Vtrue U' : S → ℝ),
          ModeValid mode → ValidSupport t → (∀ s, ValidSupport (pkt s)) →
          (∀ s', L' s' ≤ Vtrue s' ∧ Vtrue s' ≤ U' s') →
          (∀ s, L s ≤ evalWave mode (pkt s) L' ∧ evalWave mode (pkt s) U' ≤ U s) →
          (∀ s, evalWave mode (pkt s) L' ≤ evalWave mode (pkt s) Vtrue ∧
                evalWave mode (pkt s) Vtrue ≤ evalWave mode (pkt s) U') ∧
          evalWave mode t L ≤ evalWave mode (substPackets pkt t) L' ∧
          evalWave mode (substPackets pkt t) L' ≤ evalWave mode (substPackets pkt t) Vtrue ∧
          evalWave mode (substPackets pkt t) Vtrue ≤ evalWave mode (substPackets pkt t) U' ∧
          evalWave mode (substPackets pkt t) U' ≤ evalWave mode t U) ∧
       (let p2 : Fin 2 → ℝ := fun _ => 1 / 2
        let tBase : WaveTree (Fin 2) := .branch .own 1 p2 ![.leaf 0, .leaf 1]
        let sel : Fin 2 → Bool := ![true, false]
        let pkt2 : Fin 2 → WaveTree (Fin 2) :=
          ![.branch .opp 1 p2
              ![.branch .own 1 p2 ![.leaf 0, .terminal 1],
                .branch .own 1 p2 ![.terminal (1 / 2), .leaf 1]],
            .leaf 1]
        let Lold : Fin 2 → ℝ := ![-1, -1]
        let Uold : Fin 2 → ℝ := ![1, 1]
        let L' : Fin 2 → ℝ := ![1 / 4, -1]
        let Vtrue : Fin 2 → ℝ := ![1 / 2, 0]
        let U' : Fin 2 → ℝ := ![3 / 4, 1]
        IsSimultaneousTwoStepSubst sel pkt2 ∧
        (∀ mode : BackupMode, ModeValid mode →
          evalWave mode tBase Lold ≤ evalWave mode (substPackets pkt2 tBase) L' ∧
          evalWave mode (substPackets pkt2 tBase) L' ≤ evalWave mode (substPackets pkt2 tBase) Vtrue ∧
          evalWave mode (substPackets pkt2 tBase) Vtrue ≤ evalWave mode (substPackets pkt2 tBase) U' ∧
          evalWave mode (substPackets pkt2 tBase) U' ≤ evalWave mode tBase Uold) ∧
        evalWave .sharp tBase Lold = -1 ∧
        evalWave .sharp (substPackets pkt2 tBase) L' = 1 / 2 ∧
        evalWave .sharp (substPackets pkt2 tBase) Vtrue = 1 / 2 ∧
        evalWave .sharp (substPackets pkt2 tBase) U' = 1 ∧
        evalWave .sharp tBase Uold = 1)) ∧
     (∀ (actor : Actor) {k : ℕ} (L q U : Fin (k + 1) → ℝ) (w : Fin (k + 1)),
        (∀ a, L a ≤ q a ∧ q a ≤ U a) →
        certifiesGap actor L U w →
        (∀ b, b ≠ w → actor.sign * q b < actor.sign * q w) ∧
        optActions actor q = {w})) ∧
    -- (4) Equivariance under child bijection with transported ties
    (∀ (mode : BackupMode) (actor : Actor) {k : ℕ} (τ : ℝ)
      (p p' q q' L L' U U' tie tie' : Fin (k + 1) → ℝ)
      (O : Finset (Fin (k + 1))) (π : Fin (k + 1) ≃ Fin (k + 1)),
      (∀ a, p' (π a) = p a) → (∀ a, q' (π a) = q a) →
      (∀ a, L' (π a) = L a) → (∀ a, U' (π a) = U a) →
      (∀ a, tie' (π a) = tie a) → Function.Injective tie →
      localBackup mode actor p' q' = localBackup mode actor p q ∧
      omittedMass actor τ p' q' (O.map π.toEmbedding) = omittedMass actor τ p q O ∧
      (∀ w, certifiesGap actor L' U' (π w) ↔ certifiesGap actor L U w) ∧
      (∃! w, IsBestWithTie actor q tie w) ∧
      (∀ w, IsBestWithTie actor q' tie' (π w) ↔ IsBestWithTie actor q tie w)) := by
  refine ⟨?_, ?_, ⟨⟨?_, ?_⟩, ?_⟩, ?_⟩
  · -- (1) Local partition-ratio & log-bound
    intro actor k τ δ p q q' O hτ hδ hp hagree hdev
    exact local_focused_mass_bounds actor τ δ p q q' O hτ hδ hp hagree hdev
  · -- (2) Finite-tree lift
    intro d T τ hτ hv
    have hmain := focused_tree_lift_aux T hτ hv
    refine ⟨hmain, fun hc => le_min ?_ hmain⟩
    have hbox := focused_softVal_in_cube T hτ hv hc
    rw [abs_le]; constructor <;> linarith [hbox.1.1, hbox.1.2, hbox.2.1, hbox.2.2]
  · -- (3a-i) Single-packet frontier-to-root containment (inner packet inequalities derived by monotonicity)
    intro S mode t pkt L U L' Vtrue U' hm ht hpkt hfront hrefine
    have hinner : ∀ s, evalWave mode (pkt s) L' ≤ evalWave mode (pkt s) Vtrue ∧
        evalWave mode (pkt s) Vtrue ≤ evalWave mode (pkt s) U' := fun s =>
      ⟨evalWave_mono mode (pkt s) L' Vtrue hm (hpkt s) (fun s' => (hfront s').1),
       evalWave_mono mode (pkt s) Vtrue U' hm (hpkt s) (fun s' => (hfront s').2)⟩
    rw [evalWave_substPackets_eq, evalWave_substPackets_eq, evalWave_substPackets_eq]
    exact ⟨hinner,
      evalWave_mono mode t _ _ hm ht (fun s => (hrefine s).1),
      evalWave_mono mode t _ _ hm ht (fun s => (hinner s).1),
      evalWave_mono mode t _ _ hm ht (fun s => (hinner s).2),
      evalWave_mono mode t _ _ hm ht (fun s => (hrefine s).2)⟩
  · -- (3a-ii) Explicit simultaneous two-placement packet substitution witness
    dsimp only
    let p2 : Fin 2 → ℝ := fun _ => 1 / 2
    have hp2_nn : ∀ a : Fin 2, 0 ≤ p2 a := fun _ => by norm_num [p2]
    have hp2_sum : ∑ a : Fin 2, p2 a = 1 := by simp [p2]
    let tBase : WaveTree (Fin 2) := .branch .own 1 p2 ![.leaf 0, .leaf 1]
    let sel : Fin 2 → Bool := ![true, false]
    let pkt0 : WaveTree (Fin 2) :=
      .branch .opp 1 p2
        ![.branch .own 1 p2 ![.leaf 0, .terminal 1],
          .branch .own 1 p2 ![.terminal (1 / 2), .leaf 1]]
    let pkt2 : Fin 2 → WaveTree (Fin 2) := ![pkt0, .leaf 1]
    have hBaseSup : ValidSupport tBase :=
      ⟨hp2_nn, hp2_sum, fun a => by fin_cases a <;> trivial⟩
    have hpkt0Sup : ValidSupport pkt0 :=
      ⟨hp2_nn, hp2_sum, fun a => by
        fin_cases a
        · exact ⟨hp2_nn, hp2_sum, fun b => by fin_cases b <;> trivial⟩
        · exact ⟨hp2_nn, hp2_sum, fun b => by fin_cases b <;> trivial⟩⟩
    have hpkt0Cube : TerminalInCube pkt0 := fun a => by
      fin_cases a
      · intro b; fin_cases b
        · trivial
        · exact ⟨by norm_num, by norm_num⟩
      · intro b; fin_cases b
        · exact ⟨by norm_num, by norm_num⟩
        · trivial
    have hSubst : IsSimultaneousTwoStepSubst sel pkt2 := by
      intro s; fin_cases s
      · refine ⟨hpkt0Sup, ?_⟩
        intro a; fin_cases a <;> (intro b; fin_cases b <;> trivial)
      · exact ⟨trivial, rfl⟩
    have hAllModes : ∀ mode : BackupMode, ModeValid mode →
        evalWave mode tBase ![-1, -1] ≤ evalWave mode (substPackets pkt2 tBase) ![1 / 4, -1] ∧
        evalWave mode (substPackets pkt2 tBase) ![1 / 4, -1] ≤ evalWave mode (substPackets pkt2 tBase) ![1 / 2, 0] ∧
        evalWave mode (substPackets pkt2 tBase) ![1 / 2, 0] ≤ evalWave mode (substPackets pkt2 tBase) ![3 / 4, 1] ∧
        evalWave mode (substPackets pkt2 tBase) ![3 / 4, 1] ≤ evalWave mode tBase ![1, 1] := by
      intro mode hm
      have hfront : ∀ s' : Fin 2,
          (![1 / 4, -1] : Fin 2 → ℝ) s' ≤ (![1 / 2, 0] : Fin 2 → ℝ) s' ∧
          (![1 / 2, 0] : Fin 2 → ℝ) s' ≤ (![3 / 4, 1] : Fin 2 → ℝ) s' := by
        intro s'; fin_cases s' <;> norm_num
      have hLcube : (![1 / 4, -1] : Fin 2 → ℝ) ∈ ClosedCube (Fin 2) := fun i => by fin_cases i <;> norm_num
      have hUcube : (![3 / 4, 1] : Fin 2 → ℝ) ∈ ClosedCube (Fin 2) := fun i => by fin_cases i <;> norm_num
      have hrefine : ∀ s : Fin 2,
          (![-1, -1] : Fin 2 → ℝ) s ≤ evalWave mode (pkt2 s) ![1 / 4, -1] ∧
          evalWave mode (pkt2 s) ![3 / 4, 1] ≤ (![1, 1] : Fin 2 → ℝ) s := by
        intro s; fin_cases s
        · exact ⟨(evalWave_in_cube mode pkt0 _ hm hpkt0Sup hpkt0Cube hLcube).1,
                 (evalWave_in_cube mode pkt0 _ hm hpkt0Sup hpkt0Cube hUcube).2⟩
        · simp [pkt2, evalWave]
      have hpktSup : ∀ s : Fin 2, ValidSupport (pkt2 s) := fun s => (hSubst s).1
      rw [evalWave_substPackets_eq, evalWave_substPackets_eq, evalWave_substPackets_eq]
      exact ⟨evalWave_mono mode tBase _ _ hm hBaseSup (fun s => (hrefine s).1),
        evalWave_mono mode tBase _ _ hm hBaseSup (fun s =>
          evalWave_mono mode (pkt2 s) _ _ hm (hpktSup s) (fun s' => (hfront s').1)),
        evalWave_mono mode tBase _ _ hm hBaseSup (fun s =>
          evalWave_mono mode (pkt2 s) _ _ hm (hpktSup s) (fun s' => (hfront s').2)),
        evalWave_mono mode tBase _ _ hm hBaseSup (fun s => (hrefine s).2)⟩
    have hfn2 : ∀ (f : Fin 2 → ℝ), f = ![f 0, f 1] := fun f => by ext i; fin_cases i <;> rfl
    have heval_pkt0 : ∀ (v : Fin 2 → ℝ), evalWave .sharp pkt0 v = min (max (v 0) 1) (max (1 / 2) (v 1)) := by
      intro v
      change hardBackup .opp (fun a => evalWave .sharp
        ((![.branch .own 1 p2 ![.leaf 0, .terminal 1],
            .branch .own 1 p2 ![.terminal (1 / 2), .leaf 1]] : Fin 2 → WaveTree (Fin 2)) a) v) = _
      rw [hfn2 (fun a => evalWave .sharp
        ((![.branch .own 1 p2 ![.leaf 0, .terminal 1],
            .branch .own 1 p2 ![.terminal (1 / 2), .leaf 1]] : Fin 2 → WaveTree (Fin 2)) a) v)]
      have h0 : evalWave .sharp (.branch .own 1 p2 ![.leaf 0, .terminal 1]) v = max (v 0) 1 := by
        change hardBackup .own (fun b => evalWave .sharp ((![.leaf 0, .terminal 1] : Fin 2 → WaveTree (Fin 2)) b) v) = _
        rw [hfn2 (fun b => evalWave .sharp ((![.leaf 0, .terminal 1] : Fin 2 → WaveTree (Fin 2)) b) v)]
        simp only [Matrix.cons_val_zero, Matrix.cons_val_one, evalWave, hardBackup_fin2_own]
      have h1 : evalWave .sharp (.branch .own 1 p2 ![.terminal (1 / 2), .leaf 1]) v = max (1 / 2) (v 1) := by
        change hardBackup .own (fun b => evalWave .sharp ((![.terminal (1 / 2), .leaf 1] : Fin 2 → WaveTree (Fin 2)) b) v) = _
        rw [hfn2 (fun b => evalWave .sharp ((![.terminal (1 / 2), .leaf 1] : Fin 2 → WaveTree (Fin 2)) b) v)]
        simp only [Matrix.cons_val_zero, Matrix.cons_val_one, evalWave, hardBackup_fin2_own]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, h0, h1, hardBackup_fin2_opp]
    have heval_base : ∀ (v : Fin 2 → ℝ), evalWave .sharp tBase v = max (v 0) (v 1) := by
      intro v
      change hardBackup .own (fun a => evalWave .sharp ((![.leaf 0, .leaf 1] : Fin 2 → WaveTree (Fin 2)) a) v) = _
      rw [hfn2 (fun a => evalWave .sharp ((![.leaf 0, .leaf 1] : Fin 2 → WaveTree (Fin 2)) a) v)]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, evalWave, hardBackup_fin2_own]
    have heval_sub : ∀ (v : Fin 2 → ℝ),
        evalWave .sharp (substPackets pkt2 tBase) v = max (min (max (v 0) 1) (max (1 / 2) (v 1))) (v 1) := by
      intro v
      rw [evalWave_substPackets_eq, heval_base]
      simp only [pkt2, Matrix.cons_val_zero, Matrix.cons_val_one, heval_pkt0, evalWave]
    refine ⟨hSubst, hAllModes, ?_, ?_, ?_, ?_, ?_⟩
    · rw [heval_base]; norm_num
    · rw [heval_sub]; norm_num
    · rw [heval_sub]; norm_num
    · rw [heval_sub]; norm_num
    · rw [heval_base]; norm_num
  · -- (3b) Strict gap certification
    intro actor k L q U w hq hcert
    have hstrict : ∀ b, b ≠ w → actor.sign * q b < actor.sign * q w := by
      intro b hne
      have hb := (opt_bounds_oriented actor (hq b).1 (hq b).2).2
      have hw := (opt_bounds_oriented actor (hq w).1 (hq w).2).1
      linarith [hcert b hne]
    refine ⟨hstrict, ?_⟩
    ext a
    simp only [optActions, Set.mem_setOf_eq, Set.mem_singleton_iff]
    constructor
    · intro ha
      by_contra hne
      linarith [ha w, hstrict a hne]
    · intro ha b
      rw [ha]
      by_cases hbw : b = w
      · rw [hbw]
      · exact (hstrict b hbw).le
  · -- (4) Child-bijection equivariance with transported ties
    intro mode actor k τ p p' q q' L L' U U' tie tie' O π hp hq hL hU htie hinj
    have hZ : tempPartition actor τ p' q' = tempPartition actor τ p q := by
      unfold tempPartition
      rw [← Equiv.sum_comp π]
      refine Finset.sum_congr rfl fun a _ => by rw [hp a, hq a]
    have hO : omittedMass actor τ p' q' (O.map π.toEmbedding) = omittedMass actor τ p q O := by
      unfold omittedMass
      rw [Finset.sum_map, hZ]
      congr 1
      refine Finset.sum_congr rfl fun a _ => ?_
      simp only [Equiv.toEmbedding_apply, hp a, hq a]
    have hcert : ∀ w, certifiesGap actor L' U' (π w) ↔ certifiesGap actor L U w := by
      intro w; unfold certifiesGap
      constructor
      · intro h b hbw
        have h1 := h (π b) (fun heq => hbw (π.injective heq))
        rwa [hL b, hU b, hL w, hU w] at h1
      · intro h b' hb'
        have hne : π.symm b' ≠ w := fun heq => hb' (by simpa using congrArg π heq)
        have h1 := h (π.symm b') hne
        have hLb : L' b' = L (π.symm b') := by simpa using hL (π.symm b')
        have hUb : U' b' = U (π.symm b') := by simpa using hU (π.symm b')
        rwa [hLb, hUb, hL w, hU w]
    have hbest : ∀ w, IsBestWithTie actor q' tie' (π w) ↔ IsBestWithTie actor q tie w := by
      intro w; unfold IsBestWithTie
      constructor
      · intro h b
        have h1 := h (π b)
        rwa [hq b, hq w, htie b, htie w] at h1
      · intro h b'
        have h1 := h (π.symm b')
        have hqb : q' b' = q (π.symm b') := by simpa using hq (π.symm b')
        have htb : tie' b' = tie (π.symm b') := by simpa using htie (π.symm b')
        rwa [hqb, htb, hq w, htie w]
    exact ⟨localBackup_equiv_perm mode actor p p' q q' π hp hq,
      hO, hcert, existsUnique_bestWithTie actor q tie hinj, hbest⟩

end Target5

/-! ## Section 6 — Target 6 (`omitted_sacrifice_regret`) -/

section Target6

private lemma quiet_gibbs_mass_formula (τ : ℝ) (hτ : 0 < τ) :
    let p2 : Fin 2 → ℝ := fun _ => 1 / 2
    gibbsMass .own τ p2 ![0, -(1 / 2)] 1 = 1 / (1 + Real.exp (1 / (2 * τ))) ∧
    gibbsMass .opp τ p2 ![0, 1 / 2] 1 = 1 / (1 + Real.exp (1 / (2 * τ))) := by
  dsimp only
  have hcalc : (1 / 2 : ℝ) * Real.exp (-(1 / 2) / τ) /
      ((1 / 2 : ℝ) * Real.exp (0 / τ) + (1 / 2 : ℝ) * Real.exp (-(1 / 2) / τ)) =
      1 / (1 + Real.exp (1 / (2 * τ))) := by
    have hmul : Real.exp (-(1 / 2) / τ) * Real.exp (1 / (2 * τ)) = 1 := by
      rw [← Real.exp_add]
      have h0 : -(1 / 2) / τ + 1 / (2 * τ) = 0 := by field_simp [hτ.ne']; ring
      rw [h0, Real.exp_zero]
    have hden1 : (1 / 2 : ℝ) * Real.exp (0 / τ) + (1 / 2 : ℝ) * Real.exp (-(1 / 2) / τ) ≠ 0 := by
      have : (0 : ℝ) < (1 / 2 : ℝ) * Real.exp (0 / τ) + (1 / 2 : ℝ) * Real.exp (-(1 / 2) / τ) := by
        positivity
      exact this.ne'
    have hden2 : (1 + Real.exp (1 / (2 * τ))) ≠ 0 := by positivity
    rw [div_eq_div_iff hden1 hden2]
    simp only [zero_div, Real.exp_zero, mul_one, one_mul]
    calc (1 / 2 : ℝ) * Real.exp (-(1 / 2) / τ) * (1 + Real.exp (1 / (2 * τ)))
        = (1 / 2 : ℝ) * Real.exp (-(1 / 2) / τ) +
          (1 / 2 : ℝ) * (Real.exp (-(1 / 2) / τ) * Real.exp (1 / (2 * τ))) := by ring
      _ = (1 / 2 : ℝ) + (1 / 2 : ℝ) * Real.exp (-(1 / 2) / τ) := by rw [hmul]; ring
  constructor
  · unfold gibbsMass tempPartition
    rw [Fin.sum_univ_two]
    simp only [Actor.sign, one_mul, Matrix.cons_val_zero, Matrix.cons_val_one]
    exact hcalc
  · unfold gibbsMass tempPartition
    rw [Fin.sum_univ_two]
    simp only [Actor.sign, neg_one_mul, neg_zero, Matrix.cons_val_zero, Matrix.cons_val_one]
    exact hcalc

private lemma tendsto_quiet_mass_zero :
    Tendsto (fun τ : ℝ => 1 / (1 + Real.exp (1 / (2 * τ))))
      (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) := by
  have h2τ : Tendsto (fun τ : ℝ => 2 * τ) (nhdsWithin 0 (Set.Ioi 0)) (nhdsWithin 0 (Set.Ioi 0)) := by
    rw [tendsto_nhdsWithin_iff]
    refine ⟨?_, ?_⟩
    · have hcont : ContinuousAt (fun τ : ℝ => 2 * τ) 0 := (continuous_const.mul continuous_id).continuousAt
      simpa using hcont.tendsto.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with τ hτ
      exact mul_pos two_pos (Set.mem_Ioi.mp hτ)
  have hinv : Tendsto (fun τ : ℝ => (2 * τ)⁻¹) (nhdsWithin 0 (Set.Ioi 0)) atTop :=
    tendsto_inv_nhdsGT_zero.comp h2τ
  have hexp : Tendsto (fun τ : ℝ => Real.exp (1 / (2 * τ))) (nhdsWithin 0 (Set.Ioi 0)) atTop := by
    simpa only [Function.comp_def, one_div] using Real.tendsto_exp_atTop.comp hinv
  have hadd : Tendsto (fun τ : ℝ => 1 + Real.exp (1 / (2 * τ))) (nhdsWithin 0 (Set.Ioi 0)) atTop :=
    tendsto_atTop_add_const_left _ 1 hexp
  simpa only [Function.comp_def, one_div] using tendsto_inv_atTop_zero.comp hadd

/-- **Target 6 (`omitted_sacrifice_regret`, §4.6 / §3.2, `.mathematics`):**
1. **Primal Quiet-Line Sacrifice Tree (`.own` root, §3.2):** Safe line `0` vs. quiet sacrifice scored
   `-1/2` at frontier with two `.opp` replies forced to `+1`:
   - Exact sharp regret `= 1` (`hardVal = 1` vs. safe `0`);
   - Exact quiet Gibbs mass `1 / (1 + e^{1/(2 τ_z)}) → 0` as `τ_z → 0⁺`;
   - Unresolved interval `[-1, 1]` blocks certification of `0`, whereas dropping it to `[-1/2, -1/2]`
     falsely certifies `0`.
2. **Actor- and Sign-Exchanged Dual (`.opp` root — Missed Enemy Reply):** Exact `RoleExchanged` dual
   with sharp `.opp` regret `= 1`, identical vanishing Gibbs mass `1 / (1 + e^{1/(2 τ_z)}) → 0`,
   and unresolved interval `[-1, 1]` blocking `.opp` certification of `0`.
3. **Complementary Exact Certification Witness:** A concrete 3-action `.own` root where every unchanged
   sibling's upper bound (`1/4, 0`) lies strictly below the selected action's lower bound (`1/2`),
   certifying action `0` across all completions in `[L, U]`. -/
theorem omitted_sacrifice_regret :
    let p2 : Fin 2 → ℝ := fun _ => 1 / 2
    -- Primal quiet-line tree (Max root)
    let safeBr : AdvTree 1 := .leaf 0
    let quietBr : AdvTree 1 := .node .opp 1 p2 ![.leaf 1, .leaf 1]
    let primalTree : AdvTree 2 := .node .own 1 p2 ![safeBr, quietBr]
    -- Dual missed-enemy-reply tree (Min root)
    let safeDual : AdvTree 1 := .leaf 0
    let quietDual : AdvTree 1 := .node .own 1 p2 ![.leaf (-1), .leaf (-1)]
    let dualTree : AdvTree 2 := .node .opp 1 p2 ![safeDual, quietDual]
    -- (1) Primal regret, vanishing mass, and unresolved-interval block
    (hardVal safeBr = 0 ∧ hardVal quietBr = 1 ∧ hardVal primalTree = 1 ∧
     hardVal primalTree - hardVal safeBr = 1 ∧
     (∀ τ : ℝ, 0 < τ → gibbsMass .own τ p2 ![0, -(1 / 2)] 1 = 1 / (1 + Real.exp (1 / (2 * τ)))) ∧
     Tendsto (fun τ : ℝ => gibbsMass .own τ p2 ![0, -(1 / 2)] 1)
       (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) ∧
     ¬ certifiesGap .own ![0, -1] ![0, 1] 0 ∧
     certifiesGap .own ![0, -(1 / 2)] ![0, -(1 / 2)] 0) ∧
    -- (2) Actor- and sign-exchanged dual
    (RoleExchanged primalTree dualTree ∧
     hardVal safeDual = 0 ∧ hardVal quietDual = -1 ∧ hardVal dualTree = -1 ∧
     hardVal safeDual - hardVal dualTree = 1 ∧
     (∀ τ : ℝ, 0 < τ → gibbsMass .opp τ p2 ![0, 1 / 2] 1 = 1 / (1 + Real.exp (1 / (2 * τ)))) ∧
     Tendsto (fun τ : ℝ => gibbsMass .opp τ p2 ![0, 1 / 2] 1)
       (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) ∧
     ¬ certifiesGap .opp ![0, -1] ![0, 1] 0) ∧
    -- (3) Complementary exact certification witness (unchanged siblings' upper bounds < selected lower bound)
    (let Lc : Fin 3 → ℝ := ![1 / 2, -1, -(1 / 2)]
     let Uc : Fin 3 → ℝ := ![3 / 4, 1 / 4, 0]
     (∀ a : Fin 3, Lc a ≤ Uc a) ∧
     (∀ b : Fin 3, b ≠ 0 → Uc b < Lc 0) ∧
     certifiesGap .own Lc Uc 0 ∧
     (∀ q : Fin 3 → ℝ, (∀ a, Lc a ≤ q a ∧ q a ≤ Uc a) → optActions .own q = {0})) := by
  dsimp only
  have hfn2 : ∀ (f : Fin 2 → ℝ), f = ![f 0, f 1] := fun f => by ext i; fin_cases i <;> rfl
  have hqBr : hardVal (.node .opp 1 (fun _ => 1 / 2) ![.leaf 1, .leaf 1] : AdvTree 1) = 1 := by
    simp only [hardVal]
    rw [hfn2 (fun a => hardVal ((![.leaf 1, .leaf 1] : Fin 2 → AdvTree 0) a))]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, hardVal, hardBackup_fin2_opp]; norm_num
  have hqDual : hardVal (.node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)] : AdvTree 1) = -1 := by
    simp only [hardVal]
    rw [hfn2 (fun a => hardVal ((![.leaf (-1), .leaf (-1)] : Fin 2 → AdvTree 0) a))]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, hardVal, hardBackup_fin2_own]; norm_num
  have hprimal : hardVal (.node .own 1 (fun _ => 1 / 2)
      ![.leaf 0, .node .opp 1 (fun _ => 1 / 2) ![.leaf 1, .leaf 1]] : AdvTree 2) = 1 := by
    simp only [hardVal]
    have hch : (fun a : Fin 2 => hardVal ((![.leaf 0, .node .opp 1 (fun _ => 1 / 2) ![.leaf 1, .leaf 1]] :
        Fin 2 → AdvTree 1) a)) = ![0, 1] := by
      ext i; fin_cases i
      · rfl
      · simpa using hqBr
    rw [hch, hardBackup_fin2_own]; norm_num
  have hdual : hardVal (.node .opp 1 (fun _ => 1 / 2)
      ![.leaf 0, .node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)]] : AdvTree 2) = -1 := by
    simp only [hardVal]
    have hch : (fun a : Fin 2 => hardVal ((![.leaf 0, .node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)]] :
        Fin 2 → AdvTree 1) a)) = ![0, -1] := by
      ext i; fin_cases i
      · rfl
      · simpa using hqDual
    rw [hch, hardBackup_fin2_opp]; norm_num
  refine ⟨?_, ?_, ?_⟩
  · -- (1) Primal
    have htend1 : Tendsto (fun τ : ℝ => gibbsMass .own τ (fun _ => 1 / 2) ![0, -(1 / 2)] 1)
        (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) :=
      tendsto_quiet_mass_zero.congr' (by
        filter_upwards [self_mem_nhdsWithin] with τ hτ
        exact ((quiet_gibbs_mass_formula τ hτ).1).symm)
    refine ⟨rfl, hqBr, hprimal, by rw [hprimal]; simp [hardVal],
      fun τ hτ => (quiet_gibbs_mass_formula τ hτ).1, htend1, ?_, ?_⟩
    · intro hcert
      have h1 := hcert 1 (by decide)
      simp only [optUpper, optLower, Matrix.cons_val_zero, Matrix.cons_val_one] at h1
      linarith
    · intro b hb
      fin_cases b
      · exact absurd rfl hb
      · simp only [optUpper, optLower, Matrix.cons_val_zero]; norm_num
  · -- (2) Dual
    have hRE_sub : RoleExchanged (.node .opp 1 (fun _ => 1 / 2) ![.leaf 1, .leaf 1] : AdvTree 1)
        (.node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)] : AdvTree 1) :=
      RoleExchanged.node .opp 1 (fun _ => 1 / 2) (fun _ => 1 / 2) _ _ (Equiv.refl _)
        (fun _ => rfl) (fun a => by fin_cases a <;> exact RoleExchanged.leaf 1)
    have hRE : RoleExchanged
        (.node .own 1 (fun _ => 1 / 2) ![.leaf 0, .node .opp 1 (fun _ => 1 / 2) ![.leaf 1, .leaf 1]] : AdvTree 2)
        (.node .opp 1 (fun _ => 1 / 2) ![.leaf 0, .node .own 1 (fun _ => 1 / 2) ![.leaf (-1), .leaf (-1)]] : AdvTree 2) :=
      RoleExchanged.node .own 1 (fun _ => 1 / 2) (fun _ => 1 / 2) _ _ (Equiv.refl _)
        (fun _ => rfl) (fun a => by
          fin_cases a
          · simpa using (RoleExchanged.leaf (d := 1) 0)
          · exact hRE_sub)
    have htend2 : Tendsto (fun τ : ℝ => gibbsMass .opp τ (fun _ => 1 / 2) ![0, 1 / 2] 1)
        (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) :=
      tendsto_quiet_mass_zero.congr' (by
        filter_upwards [self_mem_nhdsWithin] with τ hτ
        exact ((quiet_gibbs_mass_formula τ hτ).2).symm)
    refine ⟨hRE, rfl, hqDual, hdual, by rw [hdual]; simp [hardVal],
      fun τ hτ => (quiet_gibbs_mass_formula τ hτ).2, htend2, ?_⟩
    intro hcert
    have h1 := hcert 1 (by decide)
    simp only [optUpper, optLower, Matrix.cons_val_zero, Matrix.cons_val_one] at h1
    linarith
  · -- (3) Complementary exact certification witness
    have hcert : certifiesGap .own (![1 / 2, -1, -(1 / 2)] : Fin 3 → ℝ) (![3 / 4, 1 / 4, 0] : Fin 3 → ℝ) 0 := by
      intro b hb
      fin_cases b
      · exact absurd rfl hb
      · simp only [optUpper, optLower, Matrix.cons_val_zero]; norm_num
      · simp only [optUpper, optLower, Matrix.cons_val_zero]; norm_num
    refine ⟨fun a => by fin_cases a <;> norm_num,
      fun b hb => by fin_cases b <;> first | exact absurd rfl hb | norm_num,
      hcert,
      fun q hq => (focused_mass_error_and_shadow.2.2.1.2 .own _ q _ 0 hq hcert).2⟩

end Target6

/-! ## Section 7 — Target 7 (`packet_parent_noninterference`) -/

section Target7

private lemma stepPacket_invariants {P : Type} (op : PacketOp) (st : PacketMachine P)
    (hpub : PublishedEvenComplete st.published) :
    (stepPacket op st).parent = st.parent ∧
    (stepPacket op st).authority = st.authority ∧
    (stepPacket op st).meter.work = st.meter.work + op.workCost ∧
    (stepPacket op st).meter.timeTicks = st.meter.timeTicks + op.tickCost ∧
    st.published.depth ≤ (stepPacket op st).published.depth ∧
    PublishedEvenComplete (stepPacket op st).published := by
  cases op with
  | begin req c t =>
      exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩
  | expand c t =>
      simp only [stepPacket, PacketOp.workCost, PacketOp.tickCost, chargeMeter]
      split_ifs <;> exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩
  | pass c t =>
      exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩
  | cache c t =>
      exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩
  | refine item termSign c t =>
      simp only [stepPacket, PacketOp.workCost, PacketOp.tickCost, chargeMeter]
      split_ifs <;> exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩
  | interrupt c t =>
      exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩
  | timeout c t =>
      exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩
  | invalidDescriptor c t =>
      exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩
  | abort c t =>
      exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩
  | commit c t =>
      simp only [stepPacket, PacketOp.workCost, PacketOp.tickCost, chargeMeter]
      split_ifs with hcan
      · simp only [canPublish, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq,
          beq_iff_eq] at hcan
        rcases hcan with ⟨⟨⟨⟨_, hne⟩, hexam⟩, hdepth⟩, hterm | hmod⟩
        · have hcomp : PublishedCheckpoint.isComplete
              { depth := st.workspace.baseDepth + st.workspace.plySteps,
                required := st.workspace.required,
                examined := st.workspace.examined,
                terminalItems := st.workspace.terminalItems,
                epoch := st.published.epoch + 1 } :=
            ⟨Finset.nonempty_iff_ne_empty.mpr hne, hexam⟩
          have hclosed : PublishedCheckpoint.isTerminalClosed
              { depth := st.workspace.baseDepth + st.workspace.plySteps,
                required := st.workspace.required,
                examined := st.workspace.examined,
                terminalItems := st.workspace.terminalItems,
                epoch := st.published.epoch + 1 } :=
            ⟨hcomp, hterm⟩
          exact ⟨rfl, rfl, rfl, rfl, hdepth, ⟨hcomp, fun hnt => absurd hclosed hnt⟩⟩
        · have hcomp : PublishedCheckpoint.isComplete
              { depth := st.workspace.baseDepth + st.workspace.plySteps,
                required := st.workspace.required,
                examined := st.workspace.examined,
                terminalItems := st.workspace.terminalItems,
                epoch := st.published.epoch + 1 } :=
            ⟨Finset.nonempty_iff_ne_empty.mpr hne, hexam⟩
          exact ⟨rfl, rfl, rfl, rfl, hdepth, ⟨hcomp, fun _ => Nat.even_iff.mpr hmod⟩⟩
      · exact ⟨rfl, rfl, rfl, rfl, le_rfl, hpub⟩

private lemma stepMixed_invariants {P : Type} (op : MixedOp P) (st : PacketMachine P)
    (hpub : PublishedEvenComplete st.published) :
    st.authority.consumedEvents ⊆ (stepMixed op st).1.authority.consumedEvents ∧
    st.authority.writeCount ≤ (stepMixed op st).1.authority.writeCount ∧
    st.meter.work ≤ (stepMixed op st).1.meter.work ∧
    st.meter.timeTicks ≤ (stepMixed op st).1.meter.timeTicks ∧
    st.published.depth ≤ (stepMixed op st).1.published.depth ∧
    PublishedEvenComplete (stepMixed op st).1.published := by
  cases op with
  | packet pop =>
      dsimp only [stepMixed]
      have h := stepPacket_invariants pop st hpub
      refine ⟨by rw [h.2.1], by rw [h.2.1], by omega, by omega,
        h.2.2.2.2.1, h.2.2.2.2.2⟩
  | ticket tk =>
      simp only [stepMixed, stepRealTicket, chargeMeter]
      split_ifs
      · exact ⟨Finset.Subset.refl _, le_rfl, Nat.le_add_right _ _, Nat.le_add_right _ _, le_rfl, hpub⟩
      · exact ⟨Finset.subset_insert _ _, Nat.le_succ _, Nat.le_add_right _ _, Nat.le_add_right _ _, le_rfl, hpub⟩

private lemma runMixed_invariants {P : Type} (ops : List (MixedOp P)) (st : PacketMachine P)
    (hpub : PublishedEvenComplete st.published) :
    st.authority.consumedEvents ⊆ (runMixed ops st).authority.consumedEvents ∧
    st.authority.writeCount ≤ (runMixed ops st).authority.writeCount ∧
    st.meter.work ≤ (runMixed ops st).meter.work ∧
    st.meter.timeTicks ≤ (runMixed ops st).meter.timeTicks ∧
    st.published.depth ≤ (runMixed ops st).published.depth ∧
    PublishedEvenComplete (runMixed ops st).published := by
  induction ops generalizing st with
  | nil =>
      exact ⟨Finset.Subset.refl _, le_rfl, le_rfl, le_rfl, le_rfl, hpub⟩
  | cons op rest ih =>
      have h1 := stepMixed_invariants op st hpub
      have h2 := ih (stepMixed op st).1 h1.2.2.2.2.2
      simp only [runMixed, List.foldl_cons] at h2 ⊢
      exact ⟨h1.1.trans h2.1, h1.2.1.trans h2.2.1, h1.2.2.1.trans h2.2.2.1,
        h1.2.2.2.1.trans h2.2.2.2.1, h1.2.2.2.2.1.trans h2.2.2.2.2.1, h2.2.2.2.2.2⟩

/-- **Target 7 (`packet_parent_noninterference`, §4.7 / §2.1, §3.1, `.mathematics`):**
Models `parent`, `workspace` (with structural sibling coverage `required`/`examined`/`terminalItems`
and base-anchored ply counter `baseDepth`/`plySteps`), `published` checkpoint, `meter`, and
`authority` as five distinct values and proves:
1. **Inductive 10-Constructor Safety:** Across EVERY finite list `ops : List PacketOp` of
   `begin`, `expand`, `pass`, `cache`, `refine`, `interrupt`, `timeout`, `invalidDescriptor`,
   `commit`, and `abort`:
   - `parent` and `authority` are identically unchanged;
   - `meter.work` and `meter.timeTicks` are monotone (with exact additive sum);
   - `published.depth` never regresses (`st.published.depth ≤ st'.published.depth`) and
     `PublishedEvenComplete` is preserved structurally (every published checkpoint satisfies
     `required.Nonempty ∧ examined = required`, and every nonterminal published extension has even
     depth; untrusted completeness/terminal Booleans and depth regressions are structurally excluded).
2. **Arbitrary-History Mixed-Trace One-Shot Real-Ticket Authority (`R1-P1-B`):** Across ANY finite
   mixed trace `mid : List (MixedOp P)` interleaving arbitrary packet operations and arbitrary
   fresh real tickets, `consumedEvents` is monotone, so after consuming a fresh `eventId` once,
   ANY subsequent replay of that `eventId` after `mid` is rejected (`accepted = false`) with zero
   mutation of `parent` or `authority`.
3. **Concrete Witnesses (Odd Complete Rejection, Even Incomplete Rejection, Even Complete Extension,
   Structural Terminal Closure, Multi-Step Mixed-Trace Replay Rejection, & Speculative-Write
   Countermodel):** Verifies every positive and negative boundary explicitly on `PacketMachine ℕ`. -/
theorem packet_parent_noninterference :
    -- (1) Inductive 10-constructor invariance: parent/authority unchanged, meter & depth monotone, structural even-complete publication
    (∀ {P : Type} (ops : List PacketOp) (st : PacketMachine P),
      PublishedEvenComplete st.published →
      let st' := runPacketOps ops st
      st'.parent = st.parent ∧
      st'.authority = st.authority ∧
      st.meter.work ≤ st'.meter.work ∧
      st.meter.timeTicks ≤ st'.meter.timeTicks ∧
      st'.meter.work = st.meter.work + (ops.map PacketOp.workCost).sum ∧
      st'.meter.timeTicks = st.meter.timeTicks + (ops.map PacketOp.tickCost).sum ∧
      st.published.depth ≤ st'.published.depth ∧
      PublishedEvenComplete st'.published) ∧
    -- (2) Arbitrary-history mixed-trace monotonicity & replay rejection (interleaving arbitrary packets & fresh tickets)
    ((∀ {P : Type} (ops : List (MixedOp P)) (st : PacketMachine P),
        PublishedEvenComplete st.published →
        st.authority.consumedEvents ⊆ (runMixed ops st).authority.consumedEvents ∧
        st.authority.writeCount ≤ (runMixed ops st).authority.writeCount ∧
        st.meter.work ≤ (runMixed ops st).meter.work ∧
        st.meter.timeTicks ≤ (runMixed ops st).meter.timeTicks ∧
        st.published.depth ≤ (runMixed ops st).published.depth ∧
        PublishedEvenComplete (runMixed ops st).published) ∧
     (∀ {P : Type} (tk₁ tk₂ : RealTicket P) (mid : List (MixedOp P)) (st : PacketMachine P),
        PublishedEvenComplete st.published →
        tk₁.eventId ∉ st.authority.consumedEvents →
        tk₂.eventId = tk₁.eventId →
        let r₁ := stepRealTicket tk₁ st
        let stMid := runMixed mid r₁.1
        let r₂ := stepRealTicket tk₂ stMid
        r₁.2 = true ∧ r₁.1.parent = tk₁.newParent ∧
        tk₁.eventId ∈ r₁.1.authority.consumedEvents ∧
        r₁.1.authority.writeCount = st.authority.writeCount + 1 ∧
        tk₁.eventId ∈ stMid.authority.consumedEvents ∧
        r₂.2 = false ∧ r₂.1.parent = stMid.parent ∧
        r₂.1.authority = stMid.authority ∧
        st.meter.work ≤ r₁.1.meter.work ∧
        r₁.1.meter.work ≤ stMid.meter.work ∧
        stMid.meter.work ≤ r₂.1.meter.work)) ∧
    -- (3) Concrete witnesses: odd complete rejection, even incomplete rejection, even complete publish,
    --     structural terminal closure, multi-step mixed-trace replay rejection, & speculative-write countermodel
    (let pub₀ : PublishedCheckpoint :=
       { depth := 2, required := {0, 1}, examined := {0, 1}, terminalItems := ∅, epoch := 1 }
     let st₀ : PacketMachine ℕ :=
       { parent := 0, workspace := cleanWorkspace pub₀, published := pub₀,
         meter := { work := 0, timeTicks := 0 },
         authority := { consumedEvents := ∅, writeCount := 0 } }
     let st_odd_comp := runPacketOps
       [.begin {0, 1} 1 1, .expand 2 1, .refine 0 none 2 1, .refine 1 none 2 1, .commit 1 1] st₀
     let st_even_incomp := runPacketOps
       [.begin {0, 1} 1 1, .expand 2 1, .expand 2 1, .refine 0 none 2 1, .commit 1 1] st₀
     let st_even_comp := runPacketOps
       [.begin {0, 1} 1 1, .expand 2 1, .expand 2 1, .refine 0 none 2 1, .refine 1 none 2 1, .commit 1 1] st₀
     let st_term_closed := runPacketOps
       [.begin {0, 1} 1 1, .expand 2 1, .refine 0 (some .win) 2 1, .refine 1 (some .win) 2 1, .commit 1 1] st₀
     let tk₁ : RealTicket ℕ := { eventId := 7, newParent := 1, cost := 2, ticks := 1 }
     let tk_mid : RealTicket ℕ := { eventId := 8, newParent := 2, cost := 2, ticks := 1 }
     let tk_rep : RealTicket ℕ := { eventId := 7, newParent := 99, cost := 2, ticks := 1 }
     let midTrace : List (MixedOp ℕ) :=
       [.packet (.begin {0, 1} 1 1), .packet (.expand 2 1), .packet (.expand 2 1),
        .packet (.refine 0 none 2 1), .packet (.refine 1 none 2 1), .packet (.commit 1 1),
        .ticket tk_mid]
     let r₁ := stepRealTicket tk₁ st₀
     let stMid := runMixed midTrace r₁.1
     let r₂ := stepRealTicket tk_rep stMid
     let st_bug := speculativeWriteCountermodel 1 1 1 st₀
     PublishedEvenComplete pub₀ ∧
     -- Odd nonterminal complete commit rejected; even incomplete commit rejected
     st_odd_comp.published = pub₀ ∧ st_odd_comp.parent = 0 ∧
     st_even_incomp.published = pub₀ ∧ st_even_incomp.parent = 0 ∧
     -- Complete even 2-ply extension published; structural terminal closure published; both leave parent = 0
     st_even_comp.published.depth = 4 ∧ st_even_comp.published.isComplete ∧ st_even_comp.parent = 0 ∧
     st_term_closed.published.depth = 3 ∧ st_term_closed.published.isTerminalClosed ∧ st_term_closed.parent = 0 ∧
     -- Multi-step mixed-trace replay of eventId = 7 after intervening packet commit + fresh eventId = 8 rejected
     r₁.2 = true ∧ r₁.1.parent = 1 ∧
     stMid.parent = 2 ∧ stMid.published.depth = 4 ∧
     r₂.2 = false ∧ r₂.1.parent = 2 ∧ r₂.1.parent ≠ 99 ∧ r₂.1.authority.writeCount = 2 ∧
     -- Countermodel permits unauthorized speculative write into parent
     st_bug.parent = 1 ∧ st_bug.parent ≠ st₀.parent ∧ st_bug.authority.consumedEvents = ∅) := by
  refine ⟨?_, ⟨?_, ?_⟩, ?_⟩
  · -- (1) Induction over List PacketOp
    intro P ops
    induction ops with
    | nil =>
        intro st hpub
        exact ⟨rfl, rfl, le_rfl, le_rfl, by simp [runPacketOps], by simp [runPacketOps], le_rfl, hpub⟩
    | cons op rest ih =>
        intro st hpub
        have hstep := stepPacket_invariants op st hpub
        have hrest := ih (stepPacket op st) hstep.2.2.2.2.2
        simp only [runPacketOps, List.foldl_cons, List.map_cons, List.sum_cons] at hrest ⊢
        refine ⟨hrest.1.trans hstep.1, hrest.2.1.trans hstep.2.1, ?_, ?_, ?_, ?_,
          hstep.2.2.2.2.1.trans hrest.2.2.2.2.2.2.1, hrest.2.2.2.2.2.2.2⟩
        · omega
        · omega
        · rw [hrest.2.2.2.2.1, hstep.2.2.1]; omega
        · rw [hrest.2.2.2.2.2.1, hstep.2.2.2.1]; omega
  · -- (2a) Arbitrary-history mixed-trace monotonicity
    intro P ops st hpub
    exact runMixed_invariants ops st hpub
  · -- (2b) Arbitrary-history replay rejection after any intervening mixed trace
    intro P tk₁ tk₂ mid st hpub hfresh heq
    dsimp only
    have hr1 : stepRealTicket tk₁ st =
        ({ st with
           parent := tk₁.newParent,
           meter := chargeMeter st.meter tk₁.cost tk₁.ticks,
           authority :=
             { consumedEvents := insert tk₁.eventId st.authority.consumedEvents,
               writeCount := st.authority.writeCount + 1 } }, true) := by
      unfold stepRealTicket; rw [if_neg hfresh]
    have hpub1 : PublishedEvenComplete (stepRealTicket tk₁ st).1.published := by
      rw [hr1]; exact hpub
    have hmid := runMixed_invariants mid (stepRealTicket tk₁ st).1 hpub1
    have hmem1 : tk₁.eventId ∈ (stepRealTicket tk₁ st).1.authority.consumedEvents := by
      rw [hr1]; exact Finset.mem_insert_self _ _
    have hmemMid : tk₁.eventId ∈ (runMixed mid (stepRealTicket tk₁ st).1).authority.consumedEvents :=
      hmid.1 hmem1
    have hmem2 : tk₂.eventId ∈ (runMixed mid (stepRealTicket tk₁ st).1).authority.consumedEvents := by
      rw [heq]; exact hmemMid
    have hr2 : stepRealTicket tk₂ (runMixed mid (stepRealTicket tk₁ st).1) =
        ({ runMixed mid (stepRealTicket tk₁ st).1 with
           meter := chargeMeter (runMixed mid (stepRealTicket tk₁ st).1).meter tk₂.cost tk₂.ticks }, false) := by
      rw [stepRealTicket, if_pos hmem2]
    refine ⟨by rw [hr1], by rw [hr1], hmem1, by rw [hr1], hmemMid,
      by rw [hr2], by rw [hr2], by rw [hr2],
      by rw [hr1]; simp [chargeMeter], hmid.2.2.1,
      by rw [hr2]; simp [chargeMeter]⟩
  · -- (3) Concrete witnesses
    dsimp only
    set pub₀ : PublishedCheckpoint :=
      { depth := 2, required := {0, 1}, examined := {0, 1}, terminalItems := ∅, epoch := 1 }
    set st₀ : PacketMachine ℕ :=
      { parent := 0, workspace := cleanWorkspace pub₀, published := pub₀,
        meter := { work := 0, timeTicks := 0 },
        authority := { consumedEvents := ∅, writeCount := 0 } }
    have hpub0 : PublishedEvenComplete pub₀ :=
      ⟨⟨⟨0, by simp [pub₀]⟩, rfl⟩, fun _ => ⟨1, rfl⟩⟩
    have hset : ({1, 0} : Finset ℕ) = {0, 1} := by decide
    have h0ne : (∅ : Finset ℕ) ≠ {0, 1} := by decide
    have hodd : (runPacketOps [.begin {0, 1} 1 1, .expand 2 1, .refine 0 none 2 1, .refine 1 none 2 1, .commit 1 1] st₀).published = pub₀ ∧
        (runPacketOps [.begin {0, 1} 1 1, .expand 2 1, .refine 0 none 2 1, .refine 1 none 2 1, .commit 1 1] st₀).parent = 0 := by
      simp [runPacketOps, stepPacket, canPublish, cleanWorkspace, chargeMeter, st₀, pub₀, hset, h0ne]
    have hincomp : (runPacketOps [.begin {0, 1} 1 1, .expand 2 1, .expand 2 1, .refine 0 none 2 1, .commit 1 1] st₀).published = pub₀ ∧
        (runPacketOps [.begin {0, 1} 1 1, .expand 2 1, .expand 2 1, .refine 0 none 2 1, .commit 1 1] st₀).parent = 0 := by
      have hne : ({0} : Finset ℕ) ≠ {0, 1} := by decide
      simp [runPacketOps, stepPacket, canPublish, cleanWorkspace, chargeMeter, st₀, pub₀, hne]
    have heven : (runPacketOps [.begin {0, 1} 1 1, .expand 2 1, .expand 2 1, .refine 0 none 2 1, .refine 1 none 2 1, .commit 1 1] st₀).published =
        { depth := 4, required := {0, 1}, examined := {0, 1}, terminalItems := ∅, epoch := 2 } ∧
        (runPacketOps [.begin {0, 1} 1 1, .expand 2 1, .expand 2 1, .refine 0 none 2 1, .refine 1 none 2 1, .commit 1 1] st₀).parent = 0 := by
      simp [runPacketOps, stepPacket, canPublish, cleanWorkspace, chargeMeter, st₀, pub₀, hset]
    have hterm : (runPacketOps [.begin {0, 1} 1 1, .expand 2 1, .refine 0 (some .win) 2 1, .refine 1 (some .win) 2 1, .commit 1 1] st₀).published =
        { depth := 3, required := {0, 1}, examined := {0, 1}, terminalItems := {0, 1}, epoch := 2 } ∧
        (runPacketOps [.begin {0, 1} 1 1, .expand 2 1, .refine 0 (some .win) 2 1, .refine 1 (some .win) 2 1, .commit 1 1] st₀).parent = 0 := by
      simp [runPacketOps, stepPacket, canPublish, cleanWorkspace, chargeMeter, st₀, pub₀, hset]
    have hr1 : stepRealTicket { eventId := 7, newParent := (1 : ℕ), cost := 2, ticks := 1 } st₀ =
        ({ parent := 1, workspace := cleanWorkspace pub₀, published := pub₀,
           meter := { work := 2, timeTicks := 1 },
           authority := { consumedEvents := {7}, writeCount := 1 } }, true) := by
      simp [stepRealTicket, chargeMeter, st₀]
    set st1 := (stepRealTicket { eventId := 7, newParent := (1 : ℕ), cost := 2, ticks := 1 } st₀).1
    have hmid_eq : runMixed
        [.packet (.begin {0, 1} 1 1), .packet (.expand 2 1), .packet (.expand 2 1),
         .packet (.refine 0 none 2 1), .packet (.refine 1 none 2 1), .packet (.commit 1 1),
         .ticket { eventId := 8, newParent := (2 : ℕ), cost := 2, ticks := 1 }] st1 =
        { parent := 2,
          workspace := cleanWorkspace { depth := 4, required := {0, 1}, examined := {0, 1}, terminalItems := ∅, epoch := 2 },
          published := { depth := 4, required := {0, 1}, examined := {0, 1}, terminalItems := ∅, epoch := 2 },
          meter := { work := 14, timeTicks := 8 },
          authority := { consumedEvents := {8, 7}, writeCount := 2 } } := by
      have h87 : (8 : ℕ) ∉ ({7} : Finset ℕ) := by decide
      simp [st1, runMixed, stepMixed, stepPacket, stepRealTicket, canPublish, cleanWorkspace,
        chargeMeter, PacketOp.workCost, PacketOp.tickCost, st₀, pub₀, hset, h87]
    have hr2 : stepRealTicket { eventId := 7, newParent := (99 : ℕ), cost := 2, ticks := 1 }
        (runMixed [.packet (.begin {0, 1} 1 1), .packet (.expand 2 1), .packet (.expand 2 1),
          .packet (.refine 0 none 2 1), .packet (.refine 1 none 2 1), .packet (.commit 1 1),
          .ticket { eventId := 8, newParent := (2 : ℕ), cost := 2, ticks := 1 }] st1) =
        ({ parent := 2,
           workspace := cleanWorkspace { depth := 4, required := {0, 1}, examined := {0, 1}, terminalItems := ∅, epoch := 2 },
           published := { depth := 4, required := {0, 1}, examined := {0, 1}, terminalItems := ∅, epoch := 2 },
           meter := { work := 16, timeTicks := 9 },
           authority := { consumedEvents := {8, 7}, writeCount := 2 } }, false) := by
      rw [hmid_eq]
      have h7in : (7 : ℕ) ∈ ({8, 7} : Finset ℕ) := by decide
      simp [stepRealTicket, chargeMeter, h7in]
    refine ⟨hpub0, hodd.1, hodd.2, hincomp.1, hincomp.2,
      by rw [heven.1], by rw [heven.1]; exact ⟨⟨0, by simp⟩, rfl⟩, heven.2,
      by rw [hterm.1], by rw [hterm.1]; exact ⟨⟨⟨0, by simp⟩, rfl⟩, rfl⟩, hterm.2,
      by rw [hr1], by dsimp [st1]; rw [hr1],
      by rw [hmid_eq],
      by rw [hmid_eq],
      by rw [hr2],
      by rw [hr2],
      by rw [hr2]; decide,
      by rw [hr2],
      rfl, by simp [speculativeWriteCountermodel, st₀], rfl⟩

end Target7

/-! ## Section 8 — Registered Rung-0 `NodeMeta` Entries (7 Nodes) -/

def node_anchoredWave_contracts : NodeMeta :=
  { decl := ``anchoredWave_contracts,
    rung := 0, kind := .proven, root := .mathematics,
    title := "ANCHORED WAVE CONTRACTION & STRUCTURAL WAVE LAWS (STAGE 5.7 §4.1): constructs evalWave recursively from terminal, leaf, pass, and finite nonempty signed backup; proves closed-cube boundedness, monotonicity, sign duality, and sup nonexpansion by induction without assuming Lipschitz; and proves on [-1, 1]^S with explicit fixed supports exact ρ-contraction, existence and uniqueness of the fixed point in [-1, 1]^S, and the residual bound ‖v - v*‖ ≤ ‖v - T v‖ / (1 - ρ)",
    paper := "docs/WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_LAWS.md (§1); mother-repo docs/STAGE57_WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_DESIGN.md (§2.3, §4)" }

def node_anchor_gap_and_false_fixed_point : NodeMeta :=
  { decl := ``anchor_gap_and_false_fixed_point,
    rung := 0, kind := .proven, root := .mathematics,
    title := "ANCHOR GAP, FALSE FIXED POINT & FINITE-RANK TERMINAL PROPAGATION (STAGE 5.7 §4.2): proves the two-state fixed-point lower bound (1-λ)Δ - 2λ and common-continuation strengthening (1-λ)Δ; constructs concrete finite witnesses for strict ±1/2 separation, complete cancellation to 0, and wrong-sign 1/4-contracting convergence to -1/2 despite a true winning +1 terminal continuation; proves finite-rank exact terminal propagation for pure λ = 1 backup; and exhibits a 1-state self-loop counterexample fixing every constant",
    paper := "docs/WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_LAWS.md (§2); mother-repo docs/STAGE57_WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_DESIGN.md (§2.3, §4)" }

def node_living_contrast_response : NodeMeta :=
  { decl := ``living_contrast_response,
    rung := 0, kind := .proven, root := .mathematics,
    title := "LIVING RATIONAL CONTRAST RESPONSE, CLIPPING FAILURE & WAKE-UP PULSE INVARIANCE (STAGE 5.7 §4.3): proves one rational step at K⁺ = K⁻ = k with identical common drift changes contrast by exact 2 η_c h R(k) (nonzero for k > 0, η_c > 0, h ≠ 0), vanishes identically at k = 0, collapses to 0 when both proposals clip to the same cap (with concrete witness), preserves immediate contrast identically under the common-mode wake-up pulse inside [Kmin, Kmax], and matches the derivative of the frozen-exposure local free-capital potential (no full-field calibration claim)",
    paper := "docs/WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_LAWS.md (§3); mother-repo docs/STAGE57_WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_DESIGN.md (§2.1, §2.4, §4)" }

def node_opponent_reply_horizon_flip : NodeMeta :=
  { decl := ``opponent_reply_horizon_flip,
    rung := 0, kind := .proven, root := .mathematics,
    title := "OPPONENT-REPLY HORIZON FLIP, 3->4 REVERSAL, REVERSE d1/d3>d2 WITNESS & CONSTANT-DEPTH PASS (STAGE 5.7 §4.4): proves the (3/4, 1/4) vs (-1, 1)/(1/2, 1/2) d1->d2 trap-to-safety flip and embedded 3->4 reversals (prefix and root-choice), constructs a reverse witness where accurate d1 and true d3 both select the winning line while even d2 wrongly selects the losing line (refuting any 'even always wins' claim), and proves a forced singleton pass flips actor parity at constant even placement depth 2",
    paper := "docs/WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_LAWS.md (§4); mother-repo docs/STAGE57_WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_DESIGN.md (§1.3, §3.1, §4)" }

def node_focused_mass_error_and_shadow : NodeMeta :=
  { decl := ``focused_mass_error_and_shadow,
    rung := 0, kind := .proven, root := .mathematics,
    title := "FOCUSED-MASS PARTITION BOUNDS, TREE LIFT, SINGLE-PACKET FRONTIER CONTAINMENT & BIJECTION EQUIVARIANCE (STAGE 5.7 §4.5): derives both partition-ratio inequalities 1-ε+ε e^{-δ/τ} ≤ Z(q')/Z(q) ≤ 1-ε+ε e^{δ/τ} and absolute error |ΔW| ≤ τ log(1+ε(e^{δ/τ}-1)) on finite fixed full support (δ ≥ 0, τ > 0), lifts inductively to finite trees with root [-1, 1] cap 2, derives inner packet-root containment from frontier bounds L' ≤ Vtrue ≤ U' on a single valid-support packet tree (under explicit outer envelope refinement) with an explicit simultaneous two-placement packet witness and strict gap certification, and proves equivariance of backups, omitted mass, certificates, and tie-broken selection under child bijections with transported ties",
    paper := "docs/WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_LAWS.md (§5); mother-repo docs/STAGE57_WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_DESIGN.md (§3.2, §4)" }

def node_omitted_sacrifice_regret : NodeMeta :=
  { decl := ``omitted_sacrifice_regret,
    rung := 0, kind := .proven, root := .mathematics,
    title := "OMITTED-SACRIFICE REGRET, VANISHING QUIET MASS, ROLE-EXCHANGED DUAL & COMPLEMENTARY CERTIFICATE (STAGE 5.7 §4.6): proves the §3.2 quiet-line tree (safe 0 vs frontier -1/2 forced to +1) has sharp regret 1, exact quiet Gibbs mass 1/(1+e^{1/(2 τ_z)}) -> 0 as τ_z -> 0⁺, and unresolved [-1, 1] interval blocking certification (while dropping it falsely certifies 0); proves the RoleExchanged actor- and sign-exchanged dual; and exhibits a complementary 3-action witness where unchanged siblings' upper bounds lie strictly below the selected lower bound",
    paper := "docs/WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_LAWS.md (§6); mother-repo docs/STAGE57_WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_DESIGN.md (§3.2, §4)" }

def node_packet_parent_noninterference : NodeMeta :=
  { decl := ``packet_parent_noninterference,
    rung := 0, kind := .proven, root := .mathematics,
    title := "PACKET-PLANNER 10-CONSTRUCTOR PARENT NONINTERFERENCE, STRUCTURAL EVEN CHECKPOINTS & MIXED-TRACE ONE-SHOT REAL TICKETS (STAGE 5.7 §4.7): models parent, workspace (structural required/examined/terminalItems sets and base-anchored ply counter), published checkpoint, meter, and real-event authority as five distinct values; proves by induction over begin, expand, pass, cache, refine, interrupt, timeout, invalidDescriptor, commit, and abort that protected parent and authority stay unchanged, meter and published depth are monotone, and every published checkpoint is structurally complete (nonterminal extensions even; terminal closures structurally witnessed); proves consumedEvents monotonicity and replay rejection across arbitrary interleaved mixed traces of packets and fresh tickets; and exhibits odd-complete rejection, even-incomplete rejection, even-complete publish, structural terminal closure, multi-step mixed-trace replay rejection, and a speculative-write countermodel",
    paper := "docs/WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_LAWS.md (§7); mother-repo docs/STAGE57_WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_DESIGN.md (§2.1, §3.1, §4)" }

end
end Foundation.Rung0.WaveBootstrapAndFocusedZoomLaws
