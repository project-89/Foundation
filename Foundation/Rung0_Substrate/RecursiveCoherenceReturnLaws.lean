/-
Rung 0 (substrate) — RECURSIVE COHERENCE RETURN, LIVING THRESHOLD CONNECTIVITY,
EXCESS SEPARATION, CENTERED ELIGIBILITY SURVIVAL, AND SELECTIVE ARBITRATION LAWS.

Formalizes the locked §4 Rung-0 proof contract in
`docs/RECURSIVE_COHERENCE_RETURN_AND_CROSS_TRACK_DIAGNOSIS.md` (companion specification:
`docs/RECURSIVE_COHERENCE_RETURN_LAWS.md`) as three kernel-certified public Rung-0 theorems
(`root := .mathematics` / `standalone_mathematics`, zero conjunction-bundle piggybacking,
while directly instantiating `Spine.clr` and `Foundation.Bessel.R0` inside the living-graph
and two-channel eligibility theorems):

  1. `coarse_return_obstruction_and_calibrated_transport` (§4.1)
  2. `living_threshold_connectivity_and_excess_separation` (§4.2)
  3. `centered_eligibility_survival_and_selective_arbitration` (§4.3)

Strictly Rung 0 (only `RecursiveCoherenceBridge` and `CliffordMotherPrimitive` imported;
zero upper-rung imports), zero `sorry`, zero `admit`, zero `native_decide`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only.
Real-scalar Rung-0 proofs are kept strictly separate from any integer runtime refinement.
-/
import Foundation.Rung0_Substrate.RecursiveCoherenceBridge
import Foundation.Rung0_Substrate.CliffordMotherPrimitive

set_option linter.unusedVariables.analyzeTactics true

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.RecursiveCoherenceBridge
open Foundation.Rung0.CliffordMotherPrimitive
open Foundation.Rung0.LivingLLGGyrotropicCoherence
open Foundation.Rung0.MaxwellOrganogenesisAndScaleLaws
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Bessel
open Filter Topology
open scoped BigOperators Matrix

namespace Foundation.Rung0.RecursiveCoherenceReturnLaws

noncomputable section

/-! ## Section 0 — Exact Locked §4 Specification Primitives & Public Definitions -/

section CoreSpecs

variable {ι : Type} [Fintype ι] {V : Type} [Fintype V]

/-- Finite weighted average `∑ i, w i * f i`. -/
def avg (w f : ι → ℝ) : ℝ := ∑ i, w i * f i

/-- Weighted squared risk `∑ i, w i * (p i - y i)^2`. -/
def risk (w y p : ι → ℝ) : ℝ := avg w fun i => (p i - y i) ^ 2

/-- Exact scalar return risk-change identity and sharp strict-benefit criterion (`§4`). -/
def returnSpec (w y p d : ι → ℝ) (a : ℝ) : Prop :=
  let A := avg w (fun i => (y i - p i) * d i)
  let B := avg w (fun i => d i ^ 2)
  let q := fun i => p i + a * d i
  risk w y q - risk w y p = a ^ 2 * B - 2 * a * A ∧
  (0 < a → (risk w y q < risk w y p ↔ a * B < 2 * A))

/-- Affine-invariant excess keep predicate: positive spread `lo < hi` and strict excess
above the interpolated threshold `lo + t * (hi - lo)`. -/
def keep (lo hi t x : ℝ) : Prop :=
  lo < hi ∧ t * (hi - lo) < x - lo

/-- Positive affine invariance specification for `keep` under `x ↦ u * x + v` (`u > 0`). -/
def affineSpec (lo hi t x u v : ℝ) : Prop :=
  0 < u → (keep (u * lo + v) (u * hi + v) t (u * x + v) ↔ keep lo hi t x)

/-- Graph reachability (reflexive-transitive closure) on edge relation `e`. -/
def link (e : V → V → Prop) (i j : V) : Prop :=
  Relation.ReflTransGen e i j

/-- Graph connectivity ↔ nontrivial cut-crossing equivalence for symmetric relations (`§4`). -/
def cutSpec (e : V → V → Prop) : Prop :=
  (∀ i j, e i j → e j i) →
  ((∀ i j, link e i j) ↔
    ∀ S : Set V, S.Nonempty → Sᶜ.Nonempty →
      ∃ i ∈ S, ∃ j ∉ S, e i j)

/-- Two-channel living `Spine.clr` + signed eligibility Euler update with unsigned upkeep (`§4`). -/
def live (η r θ k a : ℝ) : ℝ :=
  k + Spine.clr η r⁻¹ θ k +
    η * (a * Foundation.Bessel.R0 k - |a| * (2 / r) * k)

/-- Exact conditional-mean drift under centered eligibility `avg w a = 0` (`§4`):
zero mean drive still leaves negative unsigned upkeep `-η * E|a| * (2/r) * k`. -/
def centeredSpec (w a : ι → ℝ) (η r θ k : ℝ) : Prop :=
  avg w (fun _ => 1) = 1 → avg w a = 0 →
  avg w (fun i => live η r θ k (a i)) =
    k + Spine.clr η r⁻¹ θ k - η * avg w (fun i => |a i|) * (2 / r) * k

/-- Cost-sensitive selective gate risk difference identity (`§4`). -/
def gateSpec (w base alt cost : ι → ℝ) (g : ι → Bool) : Prop :=
  let choose := fun i => if g i then alt i + cost i else base i
  avg w choose - avg w base =
    avg w (fun i => if g i then alt i + cost i - base i else 0)

/-! ### Shared Public Helpers Referenced in the Three Public Theorems -/

/-- Weighted vector squared risk `∑ i, w i * ‖p i - y i‖²`. -/
def vecRisk {D : ℕ} (w : ι → ℝ) (y p : ι → Fin D → ℝ) : ℝ :=
  avg w fun i => vecNormSq (p i - y i)

/-- Weighted vector alignment term `A = ∑ i, w i * ⟨y i - p i, d i⟩`. -/
def vecA {D : ℕ} (w : ι → ℝ) (y p d : ι → Fin D → ℝ) : ℝ :=
  avg w fun i => dotProduct (y i - p i) (d i)

/-- Weighted vector squared step `B = ∑ i, w i * ‖d i‖²`. -/
def vecB {D : ℕ} (w : ι → ℝ) (d : ι → Fin D → ℝ) : ℝ :=
  avg w fun i => vecNormSq (d i)

/-- Finite cell total weight `∑_{H i = c} w i`. -/
def cellMass {κ : Type} [DecidableEq κ] (w : ι → ℝ) (H : ι → κ) (c : κ) : ℝ :=
  ∑ i, if H i = c then w i else 0

/-- Finite conditional mean `E[y | H = c]` (convention `0` on zero-mass cells). -/
def condMean {κ : Type} [DecidableEq κ] (w y : ι → ℝ) (H : ι → κ) (c : κ) : ℝ :=
  if cellMass w H c = 0 then 0 else (∑ i, if H i = c then w i * y i else 0) / cellMass w H c

/-- Cell-constant conditional expectation `i ↦ E[y | H = H i]`. -/
def condExp {κ : Type} [DecidableEq κ] (w y : ι → ℝ) (H : ι → κ) (i : ι) : ℝ :=
  condMean w y H (H i)

/-- Value-grouped conditional expectation `μ_v(i) = E[y | v = v i]` for Murphy decomposition. -/
def valueCondExp (w y v : ι → ℝ) (i : ι) : ℝ := by
  classical exact condExp w y v i

/-- Forecast reliability (calibration) error `C_v = E[(v - μ_v)²]`. -/
def calibErr (w y v : ι → ℝ) : ℝ :=
  avg w fun i => (v i - valueCondExp w y v i) ^ 2

/-- Forecast resolution `D_v = E[(μ_v - E[y])²]`. -/
def resol (w y v : ι → ℝ) : ℝ :=
  avg w fun i => (valueCondExp w y v i - avg w y) ^ 2

/-- Label variance `Var(y) = E[(y - E[y])²]`. -/
def labelVar (w y : ι → ℝ) : ℝ :=
  avg w fun i => (y i - avg w y) ^ 2

/-- Unit clipping `clip1 x = max (-1) (min 1 x)`. -/
def clip1 (x : ℝ) : ℝ := max (-1) (min 1 x)

/-- Crossing eligible microscopic opportunities between two quotient blocks `A, B`. -/
def crossOpps {V₀ : Type} [DecidableEq V₀] (elig : V₀ → V₀ → Prop) [DecidableRel elig]
    (A B : Finset V₀) : Finset (V₀ × V₀) :=
  (A ×ˢ B).filter fun p => elig p.1 p.2

/-- Opportunity-averaged interface density `W_{AB} / |crossOpps elig A B|`. -/
def ifaceDens {V₀ : Type} [DecidableEq V₀] (elig : V₀ → V₀ → Prop) [DecidableRel elig]
    (K : V₀ → V₀ → ℝ) (A B : Finset V₀) : ℝ :=
  (∑ p ∈ crossOpps elig A B, K p.1 p.2) / ((crossOpps elig A B).card : ℝ)

/-- Distinct blocks of a partition map `part : V₀ → Finset V₀`. -/
def blocksOf {V₀ : Type} [Fintype V₀] [DecidableEq V₀] (part : V₀ → Finset V₀) :
    Finset (Finset V₀) :=
  Finset.univ.image part

/-- Active ordered distinct block interfaces having at least one eligible crossing opportunity. -/
def activeIfaces {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (part : V₀ → Finset V₀) :
    Finset (Finset V₀ × Finset V₀) :=
  (blocksOf part ×ˢ blocksOf part).filter fun p =>
    p.1 ≠ p.2 ∧ (crossOpps elig p.1 p.2).Nonempty

/-- Minimum density across active interfaces (0 on empty). -/
def ifaceLo {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ)
    (part : V₀ → Finset V₀) : ℝ :=
  if h : (activeIfaces elig part).Nonempty then
    (activeIfaces elig part).inf' h fun p => ifaceDens elig K p.1 p.2
  else 0

/-- Maximum density across active interfaces (0 on empty). -/
def ifaceHi {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ)
    (part : V₀ → Finset V₀) : ℝ :=
  if h : (activeIfaces elig part).Nonempty then
    (activeIfaces elig part).sup' h fun p => ifaceDens elig K p.1 p.2
  else 0

/-- Unweighted mean density `K_iso` across active interfaces (0 on empty). -/
def ifaceMean {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ)
    (part : V₀ → Finset V₀) : ℝ :=
  if (activeIfaces elig part).card = 0 then 0
  else (∑ p ∈ activeIfaces elig part, ifaceDens elig K p.1 p.2) /
    ((activeIfaces elig part).card : ℝ)

/-- Equal-weight block-average readout induced by a partition map `part : V₀ → Finset V₀`. -/
def blockAvgRead {V₀ : Type} [DecidableEq V₀] (part : V₀ → Finset V₀) (f : V₀ → ℝ) (v : V₀) : ℝ :=
  (∑ w ∈ part v, f w) / ((part v).card : ℝ)

/-- Partition invariant on `part : V₀ → Finset V₀`: every site belongs to its own block, and
any two sites sharing membership share the exact same block. -/
def IsPartition {V₀ : Type} [Fintype V₀] [DecidableEq V₀] (part : V₀ → Finset V₀) : Prop :=
  (∀ u, u ∈ part u) ∧ (∀ u v, v ∈ part u → part v = part u)

/-- Native quotient-level block edge predicate (`§4.2`): active distinct blocks with crossing
eligible microscopic opportunities passing both alignment predicate `cosOk` and affinity
threshold `τ ≤ aff A B`. -/
def nativeQuotEdge {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig]
    (cosOk : Finset V₀ → Finset V₀ → Prop) (aff : Finset V₀ → Finset V₀ → ℝ) (τ : ℝ)
    (part : V₀ → Finset V₀) (A B : Finset V₀) : Prop :=
  (A, B) ∈ activeIfaces elig part ∧ cosOk A B ∧ τ ≤ aff A B

/-- Kept quotient-level block edge predicate under the excess criterion `keep`. -/
def excessEdge {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t : ℝ)
    (part : V₀ → Finset V₀) (A B : Finset V₀) : Prop :=
  (A, B) ∈ activeIfaces elig part ∧
    keep (ifaceLo elig K part) (ifaceHi elig K part) t (ifaceDens elig K A B)

/-- Whether a quotient proposal triggers global halt (all blocks in one component while `≥ 2` blocks). -/
def isGlobalHalt {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (e : Finset V₀ → Finset V₀ → Prop) (part : V₀ → Finset V₀) : Prop :=
  2 ≤ (blocksOf part).card ∧
    ∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, link e A B

/-- Whether a quotient proposal has no strict merge (no distinct pair passes). -/
def isNoMerge {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (e : Finset V₀ → Finset V₀ → Prop) (part : V₀ → Finset V₀) : Prop :=
  ∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, A ≠ B → ¬ e A B

/-- One quotient update driven by an arbitrary block-edge predicate `e`. -/
def excessStepOf {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (e : Finset V₀ → Finset V₀ → Prop) (part : V₀ → Finset V₀) : V₀ → Finset V₀ := by
  classical
  exact if isGlobalHalt e part ∨ isNoMerge e part then part
    else fun u => (blocksOf part).biUnion fun B => if link e (part u) B then B else ∅

/-- Accepted-depth increment (`0` on global halt or no-merge, `1` on strict non-global merge). -/
def acceptedIncrOf {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (e : Finset V₀ → Finset V₀ → Prop) (part : V₀ → Finset V₀) : ℕ := by
  classical
  exact if isGlobalHalt e part ∨ isNoMerge e part then 0 else 1

/-- One accepted step of the recursive excess quotient: merges connected components of
`excessEdge` when strictly non-global and non-empty; halts (leaving `part` fixed) on
global halt or no-merge. -/
def excessStep {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t : ℝ)
    (part : V₀ → Finset V₀) : V₀ → Finset V₀ :=
  excessStepOf (excessEdge elig K t part) part

/-- Recursive excess partition sequence starting from singletons `u ↦ {u}`. -/
def excessSeq {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t : ℝ) :
    ℕ → (V₀ → Finset V₀)
  | 0 => fun u => {u}
  | n + 1 => excessStep elig K t (excessSeq elig K t n)

/-- Accepted depth count after `n` proposals (increments iff step `m` neither globally halts nor no-merges). -/
def acceptedDepth {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t : ℝ) : ℕ → ℕ
  | 0 => 0
  | n + 1 =>
    acceptedDepth elig K t n +
      acceptedIncrOf (excessEdge elig K t (excessSeq elig K t n)) (excessSeq elig K t n)

/-- Eight-site hierarchical living witness vertex set `V₈ = Fin 2 × Fin 2 × Fin 2`
(`quartet × pair × leaf`). -/
abbrev V8 : Type := Fin 2 × Fin 2 × Fin 2

/-- Initial symmetric strengths `K₀` on `V₈`: `6` within pair, `3` within quartet, `1` outer, `0` self. -/
def livingK0 (u v : V8) : ℝ :=
  if u = v then 0
  else if u.1 = v.1 ∧ u.2.1 = v.2.1 then 6
  else if u.1 = v.1 then 3
  else 1

/-- One explicit aligned Euler step of `Spine.clr` at `η = 1/100, r = 2, θ = 0` on distinct edges of `V₈`. -/
def livingK1 (u v : V8) : ℝ :=
  if u = v then 0
  else livingK0 u v + Spine.clr (1 / 100) (2 : ℝ)⁻¹ 0 (livingK0 u v)

/-- Common nonzero-speed aligned circular motion on `V₈`: `z(t) = (cos(ω t), sin(ω t), 0)`. -/
def livingAlignedSpin (ω t : ℝ) (_ : V8) : Fin 3 → ℝ :=
  ![Real.cos (ω * t), Real.sin (ω * t), 0]

/-- Product trajectory weight on `Ω₀ × (Fin n → Ξ)` for independent step innovations `ν`. -/
def trajWeight {Ω₀ Ξ : Type} [Fintype Ω₀] [Fintype Ξ]
    (w₀ : Ω₀ → ℝ) (ν : Ξ → ℝ) (n : ℕ) (p : Ω₀ × (Fin n → Ξ)) : ℝ :=
  w₀ p.1 * ∏ j : Fin n, ν (p.2 j)

/-- `n`-step stochastic state trajectory driven by `step : ℝ → Ξ → ℝ`. -/
def stochTraj {Ξ : Type} (step : ℝ → Ξ → ℝ) (k₀ : ℝ) :
    ∀ n : ℕ, (Fin n → Ξ) → ℝ
  | 0, _ => k₀
  | n + 1, seq => step (stochTraj step k₀ n fun j => seq j.castSucc) (seq (Fin.last n))

/-- Explicit controlled dose `a = ±(16 R₀(k))⁻¹` on `[3/4, 5/4]` (`§4.3` controlled witness). -/
def ctrlDose (k : ℝ) (s : Bool) : ℝ :=
  (if s then (1 : ℝ) else -1) / (16 * Foundation.Bessel.R0 k)

/-- Explicit declared external regulating work term for the controlled band witness (`§4.3`). -/
def ctrlRegWork (k : ℝ) : ℝ :=
  (1 + (k - 1) / 2) - (k + Foundation.Bessel.R0 k - (1 + 1 / (16 * Foundation.Bessel.R0 k)) * k / 4)

/-- Controlled moving update `live 1 8 0 k (ctrlDose k s) + ctrlRegWork k` (`§4.3`). -/
def ctrlStep (k : ℝ) (s : Bool) : ℝ :=
  live 1 8 0 k (ctrlDose k s) + ctrlRegWork k

/-- Pre-decision cost-sensitive selective gate indicator (`§4.3`):
`g_H = 1{m_H ≤ m_* ∧ S_* ≤ S_H ∧ 0 < dLo_H}`. -/
def gateRule {ι : Type} (m S dLo : ι → ℝ) (m_star S_star : ℝ) (i : ι) : Bool := by
  classical exact decide (m i ≤ m_star ∧ S_star ≤ S i ∧ 0 < dLo i)

/-- Optimal legal action set (`argmax` set under tied scores, `§4.3`). -/
def argmaxSet {ι A : Type} (U : ι → A → ℝ) (legal : ι → A → Prop) (i : ι) : Set A :=
  { a | legal i a ∧ ∀ b, legal i b → U i b ≤ U i a }

/-- Expected counterfactual utility `V(a) = E_ρ[U(a, ·)]` and paired advantage `V(a) - V(b)`. -/
def expectedVal {R : Type} [Fintype R] (ρ : R → ℝ) (U : R → ℝ) : ℝ := avg ρ U

def pairedAdv {A R : Type} [Fintype R] (ρ : R → ℝ) (U : A → R → ℝ) (a b : A) : ℝ :=
  expectedVal ρ (U a) - expectedVal ρ (U b)

end CoreSpecs

/-! ## Section 0.5 — Shared 8-Site Living `Spine.clr` Witness (Used by Both Target I and Target II) -/

section SharedLivingWitness

private lemma R0_pos_of_pos (K : ℝ) (hK : 0 < K) : 0 < Foundation.Bessel.R0 K :=
  div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K)

private lemma livingK1_bounds :
    (∀ u v : V8, u ≠ v → livingK1 u v < livingK0 u v ∧ 0 < livingK1 u v) ∧
    (∀ u v : V8, u ≠ v → u.1 = v.1 ∧ u.2.1 = v.2.1 →
      (594 / 100 : ℝ) < livingK1 u v ∧ livingK1 u v < (595 / 100 : ℝ)) ∧
    (∀ u v : V8, u.1 = v.1 → u.2.1 ≠ v.2.1 →
      (297 / 100 : ℝ) < livingK1 u v ∧ livingK1 u v < (298 / 100 : ℝ)) ∧
    (∀ u v : V8, u.1 ≠ v.1 →
      (99 / 100 : ℝ) < livingK1 u v ∧ livingK1 u v < (1 : ℝ)) := by
  have hstep : ∀ K : ℝ, 0 < K →
      K - K / 100 < K + Spine.clr (1 / 100) (2 : ℝ)⁻¹ 0 K ∧
      K + Spine.clr (1 / 100) (2 : ℝ)⁻¹ 0 K < K + (1 - K) / 100 := by
    intro K hK
    have hR0p : 0 < Foundation.Bessel.R0 K := R0_pos_of_pos K hK
    have hR01 : Foundation.Bessel.R0 K < 1 := Foundation.Rung0.R0_lt_one K
    unfold Spine.clr
    rw [Real.cos_zero, mul_one]
    constructor <;> linarith
  have h6 := hstep 6 (by norm_num)
  have h3 := hstep 3 (by norm_num)
  have h1 := hstep 1 (by norm_num)
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro u v huv
    unfold livingK1 livingK0
    rw [if_neg huv, if_neg huv]
    by_cases h12 : u.1 = v.1 ∧ u.2.1 = v.2.1
    · rw [if_pos h12]; constructor <;> linarith
    · rw [if_neg h12]
      by_cases h1eq : u.1 = v.1
      · rw [if_pos h1eq]; constructor <;> linarith
      · rw [if_neg h1eq]; constructor <;> linarith
  · intro u v huv h12
    unfold livingK1 livingK0
    rw [if_neg huv, if_neg huv, if_pos h12]
    constructor <;> linarith
  · intro u v h1eq h2ne
    have huv : u ≠ v := fun h => h2ne (congrArg (fun x => x.2.1) h)
    unfold livingK1 livingK0
    rw [if_neg huv, if_neg huv, if_neg (fun h => h2ne h.2), if_pos h1eq]
    constructor <;> linarith
  · intro u v h1ne
    have huv : u ≠ v := fun h => h1ne (congrArg Prod.fst h)
    unfold livingK1 livingK0
    rw [if_neg huv, if_neg huv, if_neg (fun h => h1ne h.1), if_neg h1ne]
    constructor <;> linarith

private def v8Elig (u v : V8) : Prop := u ≠ v
private instance : DecidableRel v8Elig := fun u v => inferInstanceAs (Decidable (u ≠ v))
private def v8SingleBlk (u : V8) : Finset V8 := {u}
private def v8PairBlk (u : V8) : Finset V8 := Finset.univ.filter fun v => v.1 = u.1 ∧ v.2.1 = u.2.1
private def v8QuartBlk (u : V8) : Finset V8 := Finset.univ.filter fun v => v.1 = u.1

private lemma living8_step0_edge (K : V8 → V8 → ℝ) (k_p k_q k_out : ℝ)
    (hKp : ∀ u v : V8, u ≠ v → u.1 = v.1 ∧ u.2.1 = v.2.1 → K u v = k_p)
    (hKq : ∀ u v : V8, u.1 = v.1 → u.2.1 ≠ v.2.1 → K u v = k_q)
    (hKout : ∀ u v : V8, u.1 ≠ v.1 → K u v = k_out)
    (hlt1 : k_out < k_q) (hlt2 : k_q < (k_out + k_p) / 2) :
    ∀ A B : Finset V8,
      excessEdge v8Elig K (1 / 2) v8SingleBlk A B ↔
        ∃ u v : V8, A = {u} ∧ B = {v} ∧ u ≠ v ∧ u.1 = v.1 ∧ u.2.1 = v.2.1 := by
  let v000 : V8 := (0, 0, 0)
  let v001 : V8 := (0, 0, 1)
  let v100 : V8 := (1, 0, 0)
  have hv01 : v000 ≠ v001 := fun h => Fin.zero_ne_one (congrArg (fun x => x.2.2) h)
  have hv10 : v000 ≠ v100 := fun h => Fin.zero_ne_one (congrArg Prod.fst h)
  have hact0 : ∀ A B : Finset V8,
      (A, B) ∈ activeIfaces v8Elig v8SingleBlk ↔ ∃ u v : V8, A = {u} ∧ B = {v} ∧ u ≠ v := by
    intro A B
    simp only [activeIfaces, blocksOf, v8SingleBlk, Finset.mem_filter, Finset.mem_product, Finset.mem_image,
      Finset.mem_univ, true_and]
    constructor
    · rintro ⟨⟨⟨u, rfl⟩, ⟨v, rfl⟩⟩, hne, _⟩
      exact ⟨u, v, rfl, rfl, fun h => hne (by rw [h])⟩
    · rintro ⟨u, v, rfl, rfl, huv⟩
      refine ⟨⟨⟨u, rfl⟩, ⟨v, rfl⟩⟩, fun h => huv (Finset.singleton_injective h), ⟨(u, v), ?_⟩⟩
      simp [crossOpps, v8Elig, huv]
  have hdens0 : ∀ u v : V8, u ≠ v → ifaceDens v8Elig K {u} {v} = K u v := by
    intro u v huv
    unfold ifaceDens crossOpps
    have hf : (({u} : Finset V8) ×ˢ ({v} : Finset V8)).filter (fun p => v8Elig p.1 p.2) = {(u, v)} := by
      ext ⟨a, b⟩; simp [v8Elig]; rintro rfl rfl; exact huv
    rw [hf]; simp
  have hm01 := (hact0 (v8SingleBlk v000) (v8SingleBlk v001)).mpr ⟨v000, v001, rfl, rfl, hv01⟩
  have hm10 := (hact0 (v8SingleBlk v000) (v8SingleBlk v100)).mpr ⟨v000, v100, rfl, rfl, hv10⟩
  have hne0 : (activeIfaces v8Elig v8SingleBlk).Nonempty := ⟨(v8SingleBlk v000, v8SingleBlk v001), hm01⟩
  have hval10 : ifaceDens v8Elig K (v8SingleBlk v000) (v8SingleBlk v100) = k_out := by
    rw [show v8SingleBlk v000 = {v000} from rfl, show v8SingleBlk v100 = {v100} from rfl,
      hdens0 v000 v100 hv10, hKout v000 v100 Fin.zero_ne_one]
  have hval01 : ifaceDens v8Elig K (v8SingleBlk v000) (v8SingleBlk v001) = k_p := by
    rw [show v8SingleBlk v000 = {v000} from rfl, show v8SingleBlk v001 = {v001} from rfl,
      hdens0 v000 v001 hv01, hKp v000 v001 hv01 ⟨rfl, rfl⟩]
  have hlo0 : ifaceLo v8Elig K v8SingleBlk = k_out := by
    unfold ifaceLo; rw [dif_pos hne0]
    apply le_antisymm
    · rw [Finset.inf'_le_iff]
      exact ⟨(v8SingleBlk v000, v8SingleBlk v100), hm10, hval10.le⟩
    · rw [Finset.le_inf'_iff]
      intro p hp
      obtain ⟨u, v, hA, hB, huv⟩ := (hact0 p.1 p.2).mp hp
      rw [hA, hB, hdens0 u v huv]
      by_cases h1 : u.1 = v.1
      · by_cases h2 : u.2.1 = v.2.1
        · rw [hKp u v huv ⟨h1, h2⟩]; linarith
        · rw [hKq u v h1 h2]; linarith
      · rw [hKout u v h1]
  have hhi0 : ifaceHi v8Elig K v8SingleBlk = k_p := by
    unfold ifaceHi; rw [dif_pos hne0]
    apply le_antisymm
    · rw [Finset.sup'_le_iff]
      intro p hp
      obtain ⟨u, v, hA, hB, huv⟩ := (hact0 p.1 p.2).mp hp
      rw [hA, hB, hdens0 u v huv]
      by_cases h1 : u.1 = v.1
      · by_cases h2 : u.2.1 = v.2.1
        · rw [hKp u v huv ⟨h1, h2⟩]
        · rw [hKq u v h1 h2]; linarith
      · rw [hKout u v h1]; linarith
    · rw [Finset.le_sup'_iff]
      exact ⟨(v8SingleBlk v000, v8SingleBlk v001), hm01, hval01.ge⟩
  intro A B
  unfold excessEdge
  rw [hlo0, hhi0, hact0]
  constructor
  · rintro ⟨⟨u, v, rfl, rfl, huv⟩, _, hgt⟩
    rw [hdens0 u v huv] at hgt
    refine ⟨u, v, rfl, rfl, huv, ?_⟩
    by_contra hnot
    by_cases h1 : u.1 = v.1
    · have h2 : u.2.1 ≠ v.2.1 := fun h => hnot ⟨h1, h⟩
      rw [hKq u v h1 h2] at hgt; linarith
    · rw [hKout u v h1] at hgt; linarith
  · rintro ⟨u, v, rfl, rfl, huv, h1, h2⟩
    refine ⟨⟨u, v, rfl, rfl, huv⟩, ?_⟩
    unfold keep
    rw [hdens0 u v huv, hKp u v huv ⟨h1, h2⟩]
    constructor <;> linarith

private lemma living8_step0 (K : V8 → V8 → ℝ) (k_p k_q k_out : ℝ)
    (hKp : ∀ u v : V8, u ≠ v → u.1 = v.1 ∧ u.2.1 = v.2.1 → K u v = k_p)
    (hKq : ∀ u v : V8, u.1 = v.1 → u.2.1 ≠ v.2.1 → K u v = k_q)
    (hKout : ∀ u v : V8, u.1 ≠ v.1 → K u v = k_out)
    (hlt1 : k_out < k_q) (hlt2 : k_q < (k_out + k_p) / 2) :
    ¬ (isGlobalHalt (excessEdge v8Elig K (1 / 2) v8SingleBlk) v8SingleBlk ∨
        isNoMerge (excessEdge v8Elig K (1 / 2) v8SingleBlk) v8SingleBlk) ∧
    excessStep v8Elig K (1 / 2) v8SingleBlk = v8PairBlk := by
  let v000 : V8 := (0, 0, 0)
  let v001 : V8 := (0, 0, 1)
  let v100 : V8 := (1, 0, 0)
  have hv01 : v000 ≠ v001 := fun h => Fin.zero_ne_one (congrArg (fun x => x.2.2) h)
  have h0_edge := living8_step0_edge K k_p k_q k_out hKp hKq hKout hlt1 hlt2
  have hlink0 : ∀ u v : V8, link (excessEdge v8Elig K (1 / 2) v8SingleBlk) {u} {v} ↔
      u.1 = v.1 ∧ u.2.1 = v.2.1 := by
    intro u v
    constructor
    · intro h
      have : ∀ A B, link (excessEdge v8Elig K (1 / 2) v8SingleBlk) A B →
          ∀ x y : V8, A = {x} → B = {y} → x.1 = y.1 ∧ x.2.1 = y.2.1 := by
        intro A B hl
        induction hl with
        | refl => intro x y hx hy; rw [hx] at hy; have := Finset.singleton_injective hy; rw [this]; exact ⟨rfl, rfl⟩
        | tail _ hbc ih =>
          intro x y hx hy
          obtain ⟨b, c, hb, hc, _, h1, h2⟩ := (h0_edge _ _).mp hbc
          have hxb := ih x b hx hb
          have hcy : c = y := Finset.singleton_injective (hc.symm.trans hy)
          rw [← hcy]; exact ⟨hxb.1.trans h1, hxb.2.trans h2⟩
      exact this _ _ h u v rfl rfl
    · rintro ⟨h1, h2⟩
      by_cases huv : u = v
      · rw [huv]; exact Relation.ReflTransGen.refl
      · exact Relation.ReflTransGen.single ((h0_edge _ _).mpr ⟨u, v, rfl, rfl, huv, h1, h2⟩)
  have hnot_halt0 : ¬ (isGlobalHalt (excessEdge v8Elig K (1 / 2) v8SingleBlk) v8SingleBlk ∨
      isNoMerge (excessEdge v8Elig K (1 / 2) v8SingleBlk) v8SingleBlk) := by
    rintro (⟨_, hgl⟩ | hnm)
    · have hm1 : ({v000} : Finset V8) ∈ blocksOf v8SingleBlk :=
        Finset.mem_image_of_mem v8SingleBlk (Finset.mem_univ v000)
      have hm2 : ({v100} : Finset V8) ∈ blocksOf v8SingleBlk :=
        Finset.mem_image_of_mem v8SingleBlk (Finset.mem_univ v100)
      exact absurd ((hlink0 v000 v100).mp (hgl _ hm1 _ hm2)).1 Fin.zero_ne_one
    · have hm1 : ({v000} : Finset V8) ∈ blocksOf v8SingleBlk :=
        Finset.mem_image_of_mem v8SingleBlk (Finset.mem_univ v000)
      have hm2 : ({v001} : Finset V8) ∈ blocksOf v8SingleBlk :=
        Finset.mem_image_of_mem v8SingleBlk (Finset.mem_univ v001)
      exact hnm _ hm1 _ hm2 (fun h => hv01 (Finset.singleton_injective h))
        ((h0_edge _ _).mpr ⟨v000, v001, rfl, rfl, hv01, rfl, rfl⟩)
  refine ⟨hnot_halt0, ?_⟩
  funext u
  simp only [excessStep, excessStepOf, if_neg hnot_halt0]
  ext v
  simp only [Finset.mem_biUnion, blocksOf, v8SingleBlk, Finset.mem_image, Finset.mem_univ, true_and, v8PairBlk,
    Finset.mem_filter]
  constructor
  · rintro ⟨B, ⟨w, rfl⟩, hv⟩
    split_ifs at hv with hl
    · have hvw : v = w := Finset.mem_singleton.mp hv
      subst hvw
      have h := (hlink0 u v).mp hl
      exact ⟨h.1.symm, h.2.symm⟩
    · exact absurd hv (Finset.notMem_empty v)
  · rintro ⟨h1, h2⟩
    refine ⟨{v}, ⟨v, rfl⟩, ?_⟩
    rw [if_pos ((hlink0 u v).mpr ⟨h1.symm, h2.symm⟩)]
    exact Finset.mem_singleton_self v

private lemma living8_step1 (K : V8 → V8 → ℝ) (k_q k_out : ℝ)
    (hKq : ∀ u v : V8, u.1 = v.1 → u.2.1 ≠ v.2.1 → K u v = k_q)
    (hKout : ∀ u v : V8, u.1 ≠ v.1 → K u v = k_out)
    (hlt1 : k_out < k_q) :
    ¬ (isGlobalHalt (excessEdge v8Elig K (1 / 2) v8PairBlk) v8PairBlk ∨
        isNoMerge (excessEdge v8Elig K (1 / 2) v8PairBlk) v8PairBlk) ∧
    excessStep v8Elig K (1 / 2) v8PairBlk = v8QuartBlk := by
  let v000 : V8 := (0, 0, 0)
  let v010 : V8 := (0, 1, 0)
  let v100 : V8 := (1, 0, 0)
  have hp_eq : ∀ u v : V8, v8PairBlk u = v8PairBlk v ↔ u.1 = v.1 ∧ u.2.1 = v.2.1 := by
    intro u v
    constructor
    · intro h
      have : v ∈ v8PairBlk u := by rw [h]; simp [v8PairBlk]
      simp only [v8PairBlk, Finset.mem_filter, Finset.mem_univ, true_and] at this
      exact ⟨this.1.symm, this.2.symm⟩
    · rintro ⟨h1, h2⟩
      ext x; simp [v8PairBlk, h1, h2]
  have hact1 : ∀ A B : Finset V8,
      (A, B) ∈ activeIfaces v8Elig v8PairBlk ↔
        ∃ u v : V8, A = v8PairBlk u ∧ B = v8PairBlk v ∧ ¬ (u.1 = v.1 ∧ u.2.1 = v.2.1) := by
    intro A B
    simp only [activeIfaces, blocksOf, Finset.mem_filter, Finset.mem_product, Finset.mem_image,
      Finset.mem_univ, true_and]
    constructor
    · rintro ⟨⟨⟨u, rfl⟩, ⟨v, rfl⟩⟩, hne, _⟩
      exact ⟨u, v, rfl, rfl, fun h => hne ((hp_eq u v).mpr h)⟩
    · rintro ⟨u, v, rfl, rfl, hne⟩
      refine ⟨⟨⟨u, rfl⟩, ⟨v, rfl⟩⟩, fun h => hne ((hp_eq u v).mp h), ⟨(u, v), ?_⟩⟩
      have huv : u ≠ v := fun h => hne (by rw [h]; exact ⟨rfl, rfl⟩)
      simp [crossOpps, v8PairBlk, v8Elig, huv]
  have hdens1_same : ∀ u v : V8, u.1 = v.1 → u.2.1 ≠ v.2.1 →
      ifaceDens v8Elig K (v8PairBlk u) (v8PairBlk v) = k_q := by
    intro u v h1 h2
    unfold ifaceDens
    have hne_c : (crossOpps v8Elig (v8PairBlk u) (v8PairBlk v)).Nonempty := by
      refine ⟨(u, v), ?_⟩
      have huv : u ≠ v := fun h => h2 (congrArg (fun x => x.2.1) h)
      simp [crossOpps, v8PairBlk, v8Elig, huv]
    have hsum : ∑ p ∈ crossOpps v8Elig (v8PairBlk u) (v8PairBlk v), K p.1 p.2 =
        ((crossOpps v8Elig (v8PairBlk u) (v8PairBlk v)).card : ℝ) * k_q := by
      rw [← nsmul_eq_mul, ← Finset.sum_const]
      refine Finset.sum_congr rfl fun p hp => ?_
      simp only [crossOpps, v8PairBlk, Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and] at hp
      exact hKq p.1 p.2 (by rw [hp.1.1.1, hp.1.2.1, h1]) (by rw [hp.1.1.2, hp.1.2.2]; exact h2)
    rw [hsum, mul_div_cancel_left₀ _ (by exact_mod_cast hne_c.card_pos.ne')]
  have hdens1_diff : ∀ u v : V8, u.1 ≠ v.1 →
      ifaceDens v8Elig K (v8PairBlk u) (v8PairBlk v) = k_out := by
    intro u v h1
    unfold ifaceDens
    have hne_c : (crossOpps v8Elig (v8PairBlk u) (v8PairBlk v)).Nonempty := by
      refine ⟨(u, v), ?_⟩
      have huv : u ≠ v := fun h => h1 (congrArg Prod.fst h)
      simp [crossOpps, v8PairBlk, v8Elig, huv]
    have hsum : ∑ p ∈ crossOpps v8Elig (v8PairBlk u) (v8PairBlk v), K p.1 p.2 =
        ((crossOpps v8Elig (v8PairBlk u) (v8PairBlk v)).card : ℝ) * k_out := by
      rw [← nsmul_eq_mul, ← Finset.sum_const]
      refine Finset.sum_congr rfl fun p hp => ?_
      simp only [crossOpps, v8PairBlk, Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and] at hp
      exact hKout p.1 p.2 (by rw [hp.1.1.1, hp.1.2.1]; exact h1)
    rw [hsum, mul_div_cancel_left₀ _ (by exact_mod_cast hne_c.card_pos.ne')]
  have hne1 : (activeIfaces v8Elig v8PairBlk).Nonempty :=
    ⟨(v8PairBlk v000, v8PairBlk v010), (hact1 _ _).mpr ⟨v000, v010, rfl, rfl, by decide⟩⟩
  have hlo1 : ifaceLo v8Elig K v8PairBlk = k_out := by
    unfold ifaceLo; rw [dif_pos hne1]
    apply le_antisymm
    · have hm := (hact1 (v8PairBlk v000) (v8PairBlk v100)).mpr ⟨v000, v100, rfl, rfl, by decide⟩
      rw [Finset.inf'_le_iff]
      exact ⟨(v8PairBlk v000, v8PairBlk v100), hm, (hdens1_diff v000 v100 (by decide)).le⟩
    · rw [Finset.le_inf'_iff]
      intro p hp
      obtain ⟨u, v, hA, hB, hne⟩ := (hact1 p.1 p.2).mp hp
      rw [hA, hB]
      by_cases h1 : u.1 = v.1
      · rw [hdens1_same u v h1 (fun h2 => hne ⟨h1, h2⟩)]; exact hlt1.le
      · rw [hdens1_diff u v h1]
  have hhi1 : ifaceHi v8Elig K v8PairBlk = k_q := by
    unfold ifaceHi; rw [dif_pos hne1]
    apply le_antisymm
    · rw [Finset.sup'_le_iff]
      intro p hp
      obtain ⟨u, v, hA, hB, hne⟩ := (hact1 p.1 p.2).mp hp
      rw [hA, hB]
      by_cases h1 : u.1 = v.1
      · rw [hdens1_same u v h1 (fun h2 => hne ⟨h1, h2⟩)]
      · rw [hdens1_diff u v h1]; exact hlt1.le
    · have hm := (hact1 (v8PairBlk v000) (v8PairBlk v010)).mpr ⟨v000, v010, rfl, rfl, by decide⟩
      rw [Finset.le_sup'_iff]
      exact ⟨(v8PairBlk v000, v8PairBlk v010), hm, (hdens1_same v000 v010 rfl (by decide)).ge⟩
  have h1_edge : ∀ A B : Finset V8,
      excessEdge v8Elig K (1 / 2) v8PairBlk A B ↔
        ∃ u v : V8, A = v8PairBlk u ∧ B = v8PairBlk v ∧ u.1 = v.1 ∧ u.2.1 ≠ v.2.1 := by
    intro A B
    unfold excessEdge
    rw [hlo1, hhi1, hact1]
    constructor
    · rintro ⟨⟨u, v, rfl, rfl, hne⟩, _, hgt⟩
      by_cases h1 : u.1 = v.1
      · exact ⟨u, v, rfl, rfl, h1, fun h2 => hne ⟨h1, h2⟩⟩
      · rw [hdens1_diff u v h1] at hgt; linarith
    · rintro ⟨u, v, rfl, rfl, h1, h2⟩
      refine ⟨⟨u, v, rfl, rfl, fun h => h2 h.2⟩, ?_⟩
      unfold keep
      rw [hdens1_same u v h1 h2]
      constructor <;> linarith
  have hlink1 : ∀ u v : V8, link (excessEdge v8Elig K (1 / 2) v8PairBlk) (v8PairBlk u) (v8PairBlk v) ↔
      u.1 = v.1 := by
    intro u v
    constructor
    · intro h
      have : ∀ A B, link (excessEdge v8Elig K (1 / 2) v8PairBlk) A B →
          ∀ x y : V8, A = v8PairBlk x → B = v8PairBlk y → x.1 = y.1 := by
        intro A B hl
        induction hl with
        | refl => intro x y hx hy; exact ((hp_eq x y).mp (hx.symm.trans hy)).1
        | tail _ hbc ih =>
          intro x y hx hy
          obtain ⟨b, c, hb, hc, h1, _⟩ := (h1_edge _ _).mp hbc
          have hxb := ih x b hx hb
          have hcy := ((hp_eq c y).mp (hc.symm.trans hy)).1
          exact hxb.trans (h1.trans hcy)
      exact this _ _ h u v rfl rfl
    · intro h1
      by_cases h2 : u.2.1 = v.2.1
      · rw [(hp_eq u v).mpr ⟨h1, h2⟩]; exact Relation.ReflTransGen.refl
      · exact Relation.ReflTransGen.single ((h1_edge _ _).mpr ⟨u, v, rfl, rfl, h1, h2⟩)
  have hnot_halt1 : ¬ (isGlobalHalt (excessEdge v8Elig K (1 / 2) v8PairBlk) v8PairBlk ∨
      isNoMerge (excessEdge v8Elig K (1 / 2) v8PairBlk) v8PairBlk) := by
    rintro (⟨_, hgl⟩ | hnm)
    · have hm1 : v8PairBlk v000 ∈ blocksOf v8PairBlk := Finset.mem_image_of_mem _ (Finset.mem_univ _)
      have hm2 : v8PairBlk v100 ∈ blocksOf v8PairBlk := Finset.mem_image_of_mem _ (Finset.mem_univ _)
      exact absurd ((hlink1 v000 v100).mp (hgl _ hm1 _ hm2)) (by decide)
    · have hm1 : v8PairBlk v000 ∈ blocksOf v8PairBlk := Finset.mem_image_of_mem _ (Finset.mem_univ _)
      have hm2 : v8PairBlk v010 ∈ blocksOf v8PairBlk := Finset.mem_image_of_mem _ (Finset.mem_univ _)
      have hne : v8PairBlk v000 ≠ v8PairBlk v010 := fun h => by
        have := (hp_eq v000 v010).mp h; exact absurd this.2 (by decide)
      exact hnm _ hm1 _ hm2 hne ((h1_edge _ _).mpr ⟨v000, v010, rfl, rfl, rfl, by decide⟩)
  refine ⟨hnot_halt1, ?_⟩
  funext u
  simp only [excessStep, excessStepOf, if_neg hnot_halt1]
  ext v
  simp only [Finset.mem_biUnion, blocksOf, Finset.mem_image, Finset.mem_univ, true_and, v8QuartBlk,
    Finset.mem_filter]
  constructor
  · rintro ⟨B, ⟨w, rfl⟩, hv⟩
    split_ifs at hv with hl
    · simp only [v8PairBlk, Finset.mem_filter, Finset.mem_univ, true_and] at hv
      exact hv.1.trans ((hlink1 u w).mp hl).symm
    · exact absurd hv (Finset.notMem_empty v)
  · intro h1
    refine ⟨v8PairBlk v, ⟨v, rfl⟩, ?_⟩
    rw [if_pos ((hlink1 u v).mpr h1.symm)]
    simp [v8PairBlk]

private lemma living8_step2 (K : V8 → V8 → ℝ) (k_out : ℝ)
    (hKout : ∀ u v : V8, u.1 ≠ v.1 → K u v = k_out) :
    isNoMerge (excessEdge v8Elig K (1 / 2) v8QuartBlk) v8QuartBlk := by
  have hq_eq : ∀ u v : V8, v8QuartBlk u = v8QuartBlk v ↔ u.1 = v.1 := by
    intro u v
    constructor
    · intro h
      have : v ∈ v8QuartBlk u := by rw [h]; simp [v8QuartBlk]
      simp only [v8QuartBlk, Finset.mem_filter, Finset.mem_univ, true_and] at this
      exact this.symm
    · intro h1; ext x; simp [v8QuartBlk, h1]
  have hdens2 : ∀ u v : V8, u.1 ≠ v.1 →
      ifaceDens v8Elig K (v8QuartBlk u) (v8QuartBlk v) = k_out := by
    intro u v h1
    unfold ifaceDens
    have hne_c : (crossOpps v8Elig (v8QuartBlk u) (v8QuartBlk v)).Nonempty := by
      refine ⟨(u, v), ?_⟩
      have huv : u ≠ v := fun h => h1 (congrArg Prod.fst h)
      simp [crossOpps, v8QuartBlk, v8Elig, huv]
    have hsum : ∑ p ∈ crossOpps v8Elig (v8QuartBlk u) (v8QuartBlk v), K p.1 p.2 =
        ((crossOpps v8Elig (v8QuartBlk u) (v8QuartBlk v)).card : ℝ) * k_out := by
      rw [← nsmul_eq_mul, ← Finset.sum_const]
      refine Finset.sum_congr rfl fun p hp => ?_
      simp only [crossOpps, v8QuartBlk, Finset.mem_filter, Finset.mem_product, Finset.mem_univ, true_and] at hp
      exact hKout p.1 p.2 (by rw [hp.1.1, hp.1.2]; exact h1)
    rw [hsum, mul_div_cancel_left₀ _ (by exact_mod_cast hne_c.card_pos.ne')]
  have hconst : ∀ p ∈ activeIfaces v8Elig v8QuartBlk, ifaceDens v8Elig K p.1 p.2 = k_out := by
    intro p hp
    simp only [activeIfaces, blocksOf, Finset.mem_filter, Finset.mem_product, Finset.mem_image,
      Finset.mem_univ, true_and] at hp
    obtain ⟨⟨⟨u, hu⟩, ⟨v, hv⟩⟩, hne, _⟩ := hp
    rw [← hu, ← hv]
    exact hdens2 u v (fun h1 => hne (by rw [← hu, ← hv, (hq_eq u v).mpr h1]))
  intro A _ B _ _ ⟨hmem, hlt, _⟩
  have hne2 : (activeIfaces v8Elig v8QuartBlk).Nonempty := ⟨(A, B), hmem⟩
  have hlo2 : ifaceLo v8Elig K v8QuartBlk = k_out := by
    unfold ifaceLo; rw [dif_pos hne2]
    apply le_antisymm
    · rw [Finset.inf'_le_iff]
      exact ⟨(A, B), hmem, (hconst (A, B) hmem).le⟩
    · rw [Finset.le_inf'_iff]
      exact fun p hp => (hconst p hp).ge
  have hhi2 : ifaceHi v8Elig K v8QuartBlk = k_out := by
    unfold ifaceHi; rw [dif_pos hne2]
    apply le_antisymm
    · rw [Finset.sup'_le_iff]
      exact fun p hp => (hconst p hp).le
    · rw [Finset.le_sup'_iff]
      exact ⟨(A, B), hmem, (hconst (A, B) hmem).ge⟩
  linarith

private lemma living8_hier_run (K : V8 → V8 → ℝ) (k_p k_q k_out : ℝ)
    (hKp : ∀ u v : V8, u ≠ v → u.1 = v.1 ∧ u.2.1 = v.2.1 → K u v = k_p)
    (hKq : ∀ u v : V8, u.1 = v.1 → u.2.1 ≠ v.2.1 → K u v = k_q)
    (hKout : ∀ u v : V8, u.1 ≠ v.1 → K u v = k_out)
    (hlt1 : k_out < k_q) (hlt2 : k_q < (k_out + k_p) / 2) :
    excessSeq v8Elig K (1 / 2) 1 = v8PairBlk ∧
    excessSeq v8Elig K (1 / 2) 2 = v8QuartBlk ∧
    excessSeq v8Elig K (1 / 2) 3 = v8QuartBlk ∧
    acceptedDepth v8Elig K (1 / 2) 3 = 2 := by
  obtain ⟨hnh0, hs1_step⟩ := living8_step0 K k_p k_q k_out hKp hKq hKout hlt1 hlt2
  have hs1 : excessSeq v8Elig K (1 / 2) 1 = v8PairBlk := hs1_step
  obtain ⟨hnh1, hs2⟩ := living8_step1 K k_q k_out hKq hKout hlt1
  have hh2 := living8_step2 K k_out hKout
  have hseq2 : excessSeq v8Elig K (1 / 2) 2 = v8QuartBlk := by
    change excessStep v8Elig K (1 / 2) (excessSeq v8Elig K (1 / 2) 1) = v8QuartBlk
    rw [hs1, hs2]
  have hseq3 : excessSeq v8Elig K (1 / 2) 3 = v8QuartBlk := by
    change excessStep v8Elig K (1 / 2) (excessSeq v8Elig K (1 / 2) 2) = v8QuartBlk
    rw [hseq2]
    simp only [excessStep, excessStepOf, if_pos (Or.inr hh2)]
  have hdep3 : acceptedDepth v8Elig K (1 / 2) 3 = 2 := by
    change 0 + acceptedIncrOf (excessEdge v8Elig K (1 / 2) (excessSeq v8Elig K (1 / 2) 0)) (excessSeq v8Elig K (1 / 2) 0) +
      acceptedIncrOf (excessEdge v8Elig K (1 / 2) (excessSeq v8Elig K (1 / 2) 1)) (excessSeq v8Elig K (1 / 2) 1) +
      acceptedIncrOf (excessEdge v8Elig K (1 / 2) (excessSeq v8Elig K (1 / 2) 2)) (excessSeq v8Elig K (1 / 2) 2) = 2
    rw [hs1, hseq2]
    change 0 + acceptedIncrOf (excessEdge v8Elig K (1 / 2) v8SingleBlk) v8SingleBlk +
      acceptedIncrOf (excessEdge v8Elig K (1 / 2) v8PairBlk) v8PairBlk +
      acceptedIncrOf (excessEdge v8Elig K (1 / 2) v8QuartBlk) v8QuartBlk = 2
    simp only [acceptedIncrOf, if_neg hnh0, if_neg hnh1, if_pos (Or.inr hh2)]
  exact ⟨hs1, hseq2, hseq3, hdep3⟩

private lemma living8_excess_witness :
    let elig : V8 → V8 → Prop := fun u v => u ≠ v
    let pairBlk : V8 → Finset V8 := fun u => Finset.univ.filter fun v => v.1 = u.1 ∧ v.2.1 = u.2.1
    let quartBlk : V8 → Finset V8 := fun u => Finset.univ.filter fun v => v.1 = u.1
    -- Raw threshold 0.6 collapses globally at both t = 0 and t = 1
    (∀ u v : V8, link (fun a b => a ≠ b ∧ (3 / 5 : ℝ) ≤ livingK0 a b) u v) ∧
    (∀ u v : V8, link (fun a b => a ≠ b ∧ (3 / 5 : ℝ) ≤ livingK1 a b) u v) ∧
    -- Excess fraction 1/2 yields exact 8 → 4 → 2 and stops at BOTH K0 and K1
    (blocksOf (excessSeq elig livingK0 (1 / 2) 0)).card = 8 ∧
    excessSeq elig livingK0 (1 / 2) 1 = pairBlk ∧
    (blocksOf (excessSeq elig livingK0 (1 / 2) 1)).card = 4 ∧
    excessSeq elig livingK0 (1 / 2) 2 = quartBlk ∧
    (blocksOf (excessSeq elig livingK0 (1 / 2) 2)).card = 2 ∧
    excessSeq elig livingK0 (1 / 2) 3 = quartBlk ∧
    acceptedDepth elig livingK0 (1 / 2) 3 = 2 ∧
    excessSeq elig livingK1 (1 / 2) 1 = pairBlk ∧
    (blocksOf (excessSeq elig livingK1 (1 / 2) 1)).card = 4 ∧
    excessSeq elig livingK1 (1 / 2) 2 = quartBlk ∧
    (blocksOf (excessSeq elig livingK1 (1 / 2) 2)).card = 2 ∧
    excessSeq elig livingK1 (1 / 2) 3 = quartBlk ∧
    acceptedDepth elig livingK1 (1 / 2) 3 = 2 := by
  dsimp only
  have hK0_res := living8_hier_run livingK0 6 3 1
    (fun u v huv h12 => by unfold livingK0; rw [if_neg huv, if_pos h12])
    (fun u v h1 h2 => by
      have huv : u ≠ v := fun h => h2 (congrArg (fun x => x.2.1) h)
      unfold livingK0; rw [if_neg huv, if_neg (fun h => h2 h.2), if_pos h1])
    (fun u v h1 => by
      have huv : u ≠ v := fun h => h1 (congrArg Prod.fst h)
      unfold livingK0; rw [if_neg huv, if_neg (fun h => h1 h.1), if_neg h1])
    (by norm_num) (by norm_num)
  let k1_p : ℝ := 6 + Spine.clr (1 / 100) (2 : ℝ)⁻¹ 0 6
  let k1_q : ℝ := 3 + Spine.clr (1 / 100) (2 : ℝ)⁻¹ 0 3
  let k1_o : ℝ := 1 + Spine.clr (1 / 100) (2 : ℝ)⁻¹ 0 1
  have hb := livingK1_bounds
  have hk1_p_b : (594 / 100 : ℝ) < k1_p ∧ k1_p < (595 / 100 : ℝ) := by
    have := hb.2.1 (0, 0, 0) (0, 0, 1) (by decide) ⟨rfl, rfl⟩
    simpa [livingK1, livingK0, k1_p] using this
  have hk1_q_b : (297 / 100 : ℝ) < k1_q ∧ k1_q < (298 / 100 : ℝ) := by
    have := hb.2.2.1 (0, 0, 0) (0, 1, 0) rfl (by decide)
    simpa [livingK1, livingK0, k1_q] using this
  have hk1_o_b : (99 / 100 : ℝ) < k1_o ∧ k1_o < (1 : ℝ) := by
    have := hb.2.2.2 (0, 0, 0) (1, 0, 0) (by decide)
    simpa [livingK1, livingK0, k1_o] using this
  have hK1_res := living8_hier_run livingK1 k1_p k1_q k1_o
    (fun u v huv h12 => by unfold livingK1 livingK0; rw [if_neg huv, if_neg huv, if_pos h12])
    (fun u v h1 h2 => by
      have huv : u ≠ v := fun h => h2 (congrArg (fun x => x.2.1) h)
      unfold livingK1 livingK0; rw [if_neg huv, if_neg huv, if_neg (fun h => h2 h.2), if_pos h1])
    (fun u v h1 => by
      have huv : u ≠ v := fun h => h1 (congrArg Prod.fst h)
      unfold livingK1 livingK0; rw [if_neg huv, if_neg huv, if_neg (fun h => h1 h.1), if_neg h1])
    (by linarith) (by linarith)
  have hcard8 : (blocksOf (fun u : V8 => {u})).card = 8 := by decide
  have hcard4 : (blocksOf v8PairBlk).card = 4 := by decide
  have hcard2 : (blocksOf v8QuartBlk).card = 2 := by decide
  have hraw0 : ∀ u v : V8, link (fun a b => a ≠ b ∧ (3 / 5 : ℝ) ≤ livingK0 a b) u v := by
    intro u v
    by_cases huv : u = v
    · rw [huv]; exact Relation.ReflTransGen.refl
    · refine Relation.ReflTransGen.single ⟨huv, ?_⟩
      unfold livingK0; rw [if_neg huv]
      split_ifs <;> norm_num
  have hraw1 : ∀ u v : V8, link (fun a b => a ≠ b ∧ (3 / 5 : ℝ) ≤ livingK1 a b) u v := by
    intro u v
    by_cases huv : u = v
    · rw [huv]; exact Relation.ReflTransGen.refl
    · refine Relation.ReflTransGen.single ⟨huv, ?_⟩
      by_cases h1 : u.1 = v.1
      · by_cases h2 : u.2.1 = v.2.1
        · linarith [(hb.2.1 u v huv ⟨h1, h2⟩).1]
        · linarith [(hb.2.2.1 u v h1 h2).1]
      · linarith [(hb.2.2.2 u v h1).1]
  have hc4_0 : (blocksOf (excessSeq (fun u v : V8 => u ≠ v) livingK0 (1 / 2) 1)).card = 4 := by
    change (blocksOf (excessSeq v8Elig livingK0 (1 / 2) 1)).card = 4
    rw [hK0_res.1]; exact hcard4
  have hc2_0 : (blocksOf (excessSeq (fun u v : V8 => u ≠ v) livingK0 (1 / 2) 2)).card = 2 := by
    change (blocksOf (excessSeq v8Elig livingK0 (1 / 2) 2)).card = 2
    rw [hK0_res.2.1]; exact hcard2
  have hc4_1 : (blocksOf (excessSeq (fun u v : V8 => u ≠ v) livingK1 (1 / 2) 1)).card = 4 := by
    change (blocksOf (excessSeq v8Elig livingK1 (1 / 2) 1)).card = 4
    rw [hK1_res.1]; exact hcard4
  have hc2_1 : (blocksOf (excessSeq (fun u v : V8 => u ≠ v) livingK1 (1 / 2) 2)).card = 2 := by
    change (blocksOf (excessSeq v8Elig livingK1 (1 / 2) 2)).card = 2
    rw [hK1_res.2.1]; exact hcard2
  exact ⟨hraw0, hraw1, hcard8, hK0_res.1, hc4_0,
    hK0_res.2.1, hc2_0, hK0_res.2.2.1, hK0_res.2.2.2,
    hK1_res.1, hc4_1,
    hK1_res.2.1, hc2_1, hK1_res.2.2.1, hK1_res.2.2.2⟩

end SharedLivingWitness

/-! ## Section 1 — Private Helpers & Target I (`coarse_return_obstruction_and_calibrated_transport`) -/

section Target1

private lemma avg_const {ι : Type} [Fintype ι] (w : ι → ℝ) (c : ℝ) :
    avg w (fun _ => c) = c * avg w (fun _ => 1) := by
  unfold avg
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

private lemma avg_add {ι : Type} [Fintype ι] (w f g : ι → ℝ) :
    avg w (fun i => f i + g i) = avg w f + avg w g := by
  unfold avg
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

private lemma avg_sub {ι : Type} [Fintype ι] (w f g : ι → ℝ) :
    avg w (fun i => f i - g i) = avg w f - avg w g := by
  unfold avg
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

private lemma avg_smul {ι : Type} [Fintype ι] (w f : ι → ℝ) (c : ℝ) :
    avg w (fun i => c * f i) = c * avg w f := by
  unfold avg
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

private lemma avg_nonneg {ι : Type} [Fintype ι] (w f : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hf : ∀ i, 0 ≤ f i) : 0 ≤ avg w f :=
  Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (hf i)

private lemma return_risk_diff {ι : Type} [Fintype ι] (w y p d : ι → ℝ) (a : ℝ) :
    risk w y (fun i => p i + a * d i) - risk w y p =
      a ^ 2 * avg w (fun i => d i ^ 2) - 2 * a * avg w (fun i => (y i - p i) * d i) := by
  unfold risk avg
  rw [← Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

private lemma returnSpec_holds {ι : Type} [Fintype ι] (w y p d : ι → ℝ) (a : ℝ) :
    returnSpec w y p d a := by
  unfold returnSpec
  dsimp only
  refine ⟨return_risk_diff w y p d a, fun ha => ?_⟩
  rw [sub_lt_zero.symm, return_risk_diff]
  constructor
  · intro h
    have : a * (a * avg w (fun i => d i ^ 2) - 2 * avg w (fun i => (y i - p i) * d i)) < 0 := by
      linarith
    nlinarith
  · intro h
    nlinarith

private lemma return_trichotomy {ι : Type} [Fintype ι] (w y p d : ι → ℝ) (a : ℝ) (ha : 0 < a) :
    let A := avg w (fun i => (y i - p i) * d i)
    let B := avg w (fun i => d i ^ 2)
    let q := fun i => p i + a * d i
    (risk w y q = risk w y p ↔ a * B = 2 * A) ∧
    (risk w y p < risk w y q ↔ 2 * A < a * B) := by
  dsimp only
  have hdiff := return_risk_diff w y p d a
  constructor
  · constructor
    · intro h
      have h0 : a * (a * avg w (fun i => d i ^ 2) - 2 * avg w (fun i => (y i - p i) * d i)) = 0 := by
        linarith
      rcases mul_eq_zero.mp h0 with hzero | hlin
      · linarith
      · linarith
    · intro h
      have : a ^ 2 * avg w (fun i => d i ^ 2) - 2 * a * avg w (fun i => (y i - p i) * d i) = 0 := by
        nlinarith
      linarith
  · constructor
    · intro h
      have : 0 < a * (a * avg w (fun i => d i ^ 2) - 2 * avg w (fun i => (y i - p i) * d i)) := by
        linarith
      nlinarith
    · intro h
      nlinarith

private lemma return_zero_B {ι : Type} [Fintype ι] (w y p d : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hB : avg w (fun i => d i ^ 2) = 0) :
    avg w (fun i => (y i - p i) * d i) = 0 ∧
    ∀ a : ℝ, risk w y (fun i => p i + a * d i) = risk w y p := by
  have hterm : ∀ i : ι, w i * d i ^ 2 = 0 := by
    have h0 := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => mul_nonneg (hw i) (sq_nonneg (d i)))).mp hB
    intro i; exact h0 i (Finset.mem_univ i)
  have hA : avg w (fun i => (y i - p i) * d i) = 0 := by
    unfold avg
    refine Finset.sum_eq_zero fun i _ => ?_
    rcases mul_eq_zero.mp (hterm i) with hwi | hdi2
    · dsimp only; rw [hwi, zero_mul]
    · have hdi : d i = 0 := sq_eq_zero_iff.mp hdi2
      dsimp only; rw [hdi, mul_zero, mul_zero]
  refine ⟨hA, fun a => ?_⟩
  have hdiff := return_risk_diff w y p d a
  rw [hB, hA] at hdiff
  linarith

private lemma return_opt_convex_gain {ι : Type} [Fintype ι] (w y p d : ι → ℝ)
    (hB : 0 < avg w (fun i => d i ^ 2)) :
    let A := avg w (fun i => (y i - p i) * d i)
    let B := avg w (fun i => d i ^ 2)
    let a_opt := max 0 (min 1 (A / B))
    (0 ≤ a_opt ∧ a_opt ≤ 1) ∧
    ∀ a : ℝ, 0 ≤ a → a ≤ 1 →
      risk w y (fun i => p i + a_opt * d i) ≤ risk w y (fun i => p i + a * d i) := by
  dsimp only
  set A := avg w (fun i => (y i - p i) * d i)
  set B := avg w (fun i => d i ^ 2)
  set a_opt := max (0 : ℝ) (min 1 (A / B))
  have ha0 : 0 ≤ a_opt := le_max_left 0 _
  have ha1 : a_opt ≤ 1 := max_le zero_le_one (min_le_left 1 _)
  refine ⟨⟨ha0, ha1⟩, fun a h0 h1 => ?_⟩
  have hdiff : risk w y (fun i => p i + a * d i) - risk w y (fun i => p i + a_opt * d i) =
      (a - a_opt) * (B * (a + a_opt) - 2 * A) := by
    have h1d := return_risk_diff w y p d a
    have h2d := return_risk_diff w y p d a_opt
    linarith
  have hnonneg : 0 ≤ (a - a_opt) * (B * (a + a_opt) - 2 * A) := by
    by_cases hlo : A / B ≤ 0
    · have hopt0 : a_opt = 0 := by
        show max 0 (min 1 (A / B)) = 0
        rw [min_eq_right (by linarith), max_eq_left hlo]
      have hAle0 : A ≤ 0 := by
        have := (div_le_iff₀ hB).mp hlo
        linarith
      rw [hopt0]
      have hterm : 0 ≤ B * (a + 0) - 2 * A := by nlinarith
      exact mul_nonneg (by linarith) hterm
    · push Not at hlo
      by_cases hhi : 1 ≤ A / B
      · have hopt1 : a_opt = 1 := by
          show max 0 (min 1 (A / B)) = 1
          rw [min_eq_left hhi, max_eq_right zero_le_one]
        have hAgeB : B ≤ A := by
          have := (le_div_iff₀ hB).mp hhi
          linarith
        rw [hopt1]
        have hfac : (a - 1) * (B * (a + 1) - 2 * A) = (1 - a) * (2 * A - B * (a + 1)) := by ring
        rw [hfac]
        exact mul_nonneg (by linarith) (by nlinarith)
      · push Not at hhi
        have hoptm : a_opt = A / B := by
          show max 0 (min 1 (A / B)) = A / B
          rw [min_eq_right hhi.le, max_eq_right hlo.le]
        have hBopt : B * a_opt = A := by rw [hoptm]; field_simp
        have hfac : (a - a_opt) * (B * (a + a_opt) - 2 * A) = B * (a - a_opt) ^ 2 := by
          nlinarith
        rw [hfac]
        exact mul_nonneg hB.le (sq_nonneg _)
  linarith

private lemma vec_return_diff {ι : Type} [Fintype ι] {D : ℕ}
    (w : ι → ℝ) (y p d : ι → Fin D → ℝ) (a : ℝ) :
    vecRisk w y (fun i => p i + a • d i) - vecRisk w y p =
      a ^ 2 * vecB w d - 2 * a * vecA w y p d := by
  unfold vecRisk vecA vecB avg vecNormSq
  rw [← Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hdot : dotProduct (p i + a • d i - y i) (p i + a • d i - y i) -
      dotProduct (p i - y i) (p i - y i) =
      a ^ 2 * dotProduct (d i) (d i) - 2 * a * dotProduct (y i - p i) (d i) := by
    simp only [dotProduct, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    rw [← Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    ring
  rw [← mul_sub, hdot]
  ring

private lemma stratum_varying_gain_diff {ι H : Type} [Fintype ι] [Fintype H] [DecidableEq H]
    (w y p d : ι → ℝ) (h : ι → H) (α : H → ℝ) :
    risk w y (fun i => p i + α (h i) * d i) - risk w y p =
      ∑ c : H, ((α c) ^ 2 * (∑ i, if h i = c then w i * d i ^ 2 else 0) -
        2 * α c * (∑ i, if h i = c then w i * ((y i - p i) * d i) else 0)) := by
  unfold risk avg
  rw [← Finset.sum_sub_distrib]
  have hpart : ∀ f : ι → ℝ, ∑ i : ι, f i = ∑ c : H, ∑ i : ι, if h i = c then f i else 0 := fun f => by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp
  rw [hpart]
  refine Finset.sum_congr rfl fun c _ => ?_
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  dsimp only
  split_ifs with hic
  · rw [hic]; ring
  · ring

private lemma orth_vec_dot {D : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ) (hQ : Qᵀ * Q = 1)
    (u v : Fin D → ℝ) : dotProduct (Q *ᵥ u) (Q *ᵥ v) = dotProduct u v := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hQ, Matrix.one_mulVec]

private lemma transport_OD_covariant {n D : ℕ}
    (w : Fin n → ℝ) (t : Fin n → Fin n → ℝ)
    (U : Fin n → Fin n → Matrix (Fin D) (Fin D) ℝ)
    (v p y : Fin n → Fin D → ℝ)
    (Q : Fin n → Matrix (Fin D) (Fin D) ℝ) (hQ : ∀ i, (Q i)ᵀ * Q i = 1) :
    let d : Fin n → Fin D → ℝ := fun i => (∑ j, t i j • (U i j *ᵥ v j)) - p i
    let v' : Fin n → Fin D → ℝ := fun j => Q j *ᵥ v j
    let p' : Fin n → Fin D → ℝ := fun i => Q i *ᵥ p i
    let y' : Fin n → Fin D → ℝ := fun i => Q i *ᵥ y i
    let U' : Fin n → Fin n → Matrix (Fin D) (Fin D) ℝ := fun i j => Q i * U i j * (Q j)ᵀ
    let d' : Fin n → Fin D → ℝ := fun i => (∑ j, t i j • (U' i j *ᵥ v' j)) - p' i
    (∀ i, d' i = Q i *ᵥ d i) ∧
    vecA w y' p' d' = vecA w y p d ∧
    vecB w d' = vecB w d ∧
    ∀ a : ℝ, vecRisk w y' (fun i => p' i + a • d' i) = vecRisk w y (fun i => p i + a • d i) := by
  dsimp only
  have hd : ∀ i, (∑ j, t i j • ((Q i * U i j * (Q j)ᵀ) *ᵥ (Q j *ᵥ v j))) - Q i *ᵥ p i =
      Q i *ᵥ ((∑ j, t i j • (U i j *ᵥ v j)) - p i) := by
    intro i
    rw [Matrix.mulVec_sub, Matrix.mulVec_sum]
    congr 1
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Matrix.mulVec_smul, Matrix.mulVec_mulVec, Matrix.mul_assoc (Q i * U i j),
      hQ j, Matrix.mul_one, Matrix.mulVec_mulVec]
  have hA : vecA w (fun i => Q i *ᵥ y i) (fun i => Q i *ᵥ p i)
      (fun i => (∑ j, t i j • ((Q i * U i j * (Q j)ᵀ) *ᵥ (Q j *ᵥ v j))) - Q i *ᵥ p i) =
      vecA w y p (fun i => (∑ j, t i j • (U i j *ᵥ v j)) - p i) := by
    unfold vecA avg
    refine Finset.sum_congr rfl fun i _ => ?_
    dsimp only
    rw [hd i, ← Matrix.mulVec_sub, orth_vec_dot (Q i) (hQ i)]
  have hB : vecB w (fun i => (∑ j, t i j • ((Q i * U i j * (Q j)ᵀ) *ᵥ (Q j *ᵥ v j))) - Q i *ᵥ p i) =
      vecB w (fun i => (∑ j, t i j • (U i j *ᵥ v j)) - p i) := by
    unfold vecB avg vecNormSq
    refine Finset.sum_congr rfl fun i _ => ?_
    dsimp only
    rw [hd i, orth_vec_dot (Q i) (hQ i)]
  refine ⟨hd, hA, hB, fun a => ?_⟩
  unfold vecRisk avg vecNormSq
  refine Finset.sum_congr rfl fun i _ => ?_
  dsimp only
  rw [hd i, ← Matrix.mulVec_smul, ← Matrix.mulVec_add, ← Matrix.mulVec_sub,
    orth_vec_dot (Q i) (hQ i)]

private lemma precision_correlation_corollary {ι : Type} [Fintype ι]
    (w μ ε p b : ι → ℝ)
    (horth : avg w (fun i => ε i * (b i - p i)) = 0) :
    let y := fun i => μ i + ε i
    let d := fun i => b i - p i
    let V_p := avg w (fun i => (p i - μ i) ^ 2)
    let V_b := avg w (fun i => (b i - μ i) ^ 2)
    let C := avg w (fun i => (p i - μ i) * (b i - μ i))
    avg w (fun i => (y i - p i) * d i) = V_p - C ∧
    avg w (fun i => d i ^ 2) = V_p + V_b - 2 * C ∧
    (C = 0 → 0 ≤ V_p → 0 ≤ V_b → 0 < V_p + V_b →
      let a_star := V_p / (V_p + V_b)
      0 ≤ a_star ∧ a_star ≤ 1 ∧
      ∀ a : ℝ, risk w y (fun i => p i + a_star * d i) ≤ risk w y (fun i => p i + a * d i)) ∧
    (V_p ≤ C → (∀ i, 0 ≤ w i) → ∀ a : ℝ, 0 < a →
      risk w y p ≤ risk w y (fun i => p i + a * d i)) := by
  dsimp only
  set y := fun i => μ i + ε i
  set d := fun i => b i - p i
  set V_p := avg w (fun i => (p i - μ i) ^ 2)
  set V_b := avg w (fun i => (b i - μ i) ^ 2)
  set C := avg w (fun i => (p i - μ i) * (b i - μ i))
  have hA : avg w (fun i => (y i - p i) * d i) = V_p - C := by
    have hsplit : avg w (fun i => (y i - p i) * d i) =
        (V_p - C) + avg w (fun i => ε i * (b i - p i)) := by
      unfold V_p C y d avg
      rw [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      ring
    rw [hsplit, horth, add_zero]
  have hB : avg w (fun i => d i ^ 2) = V_p + V_b - 2 * C := by
    unfold V_p V_b C d avg
    rw [← Finset.sum_add_distrib, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    ring
  refine ⟨hA, hB, ?_, ?_⟩
  · intro hC0 hVp hVb hpos
    set a_star := V_p / (V_p + V_b)
    have ha0 : 0 ≤ a_star := div_nonneg hVp hpos.le
    have ha1 : a_star ≤ 1 := (div_le_one hpos).mpr (by linarith)
    refine ⟨ha0, ha1, fun a => ?_⟩
    have h1 := return_risk_diff w y p d a
    have h2 := return_risk_diff w y p d a_star
    rw [hA, hB, hC0, sub_zero, mul_zero, sub_zero] at h1 h2
    have hmul : (V_p + V_b) * a_star = V_p := by unfold a_star; field_simp
    have hsq : risk w y (fun i => p i + a * d i) - risk w y (fun i => p i + a_star * d i) =
        (V_p + V_b) * (a - a_star) ^ 2 := by
      calc risk w y (fun i => p i + a * d i) - risk w y (fun i => p i + a_star * d i)
          = (a ^ 2 * (V_p + V_b) - 2 * a * V_p) - (a_star ^ 2 * (V_p + V_b) - 2 * a_star * V_p) := by linarith
        _ = (V_p + V_b) * (a - a_star) ^ 2 - 2 * (a - a_star) * (V_p - (V_p + V_b) * a_star) := by ring
        _ = (V_p + V_b) * (a - a_star) ^ 2 := by rw [hmul, sub_self, mul_zero, sub_zero]
    have : 0 ≤ (V_p + V_b) * (a - a_star) ^ 2 := mul_nonneg hpos.le (sq_nonneg _)
    linarith
  · intro hCge hw a ha
    have h1 := return_risk_diff w y p d a
    have hBnn : 0 ≤ avg w (fun i => d i ^ 2) := avg_nonneg w _ hw (fun i => sq_nonneg _)
    rw [hA] at h1
    nlinarith

private lemma projector_preserves_complement {D : ℕ}
    (P : Matrix (Fin D) (Fin D) ℝ) (hP : P * P = P) (p b : Fin D → ℝ) (a : ℝ) :
    ((1 : Matrix (Fin D) (Fin D) ℝ) - P) *ᵥ (p + a • (P *ᵥ (b - p))) =
      ((1 : Matrix (Fin D) (Fin D) ℝ) - P) *ᵥ p := by
  rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_mulVec,
    Matrix.sub_mul, Matrix.one_mul, hP, sub_self, Matrix.zero_mulVec, smul_zero, add_zero]

private lemma avg_sub_condExp_mul_const {ι κ : Type} [Fintype ι] [DecidableEq κ]
    (w y : ι → ℝ) (H : ι → κ) (g : κ → ℝ) (hw : ∀ i, 0 ≤ w i) :
    avg w (fun i => (y i - condExp w y H i) * g (H i)) = 0 := by
  unfold avg
  have hfib : ∑ i : ι, w i * ((y i - condExp w y H i) * g (H i)) =
      ∑ c ∈ Finset.univ.image H, ∑ i ∈ Finset.univ.filter (fun i => H i = c),
        w i * ((y i - condExp w y H i) * g (H i)) :=
    (Finset.sum_fiberwise_of_maps_to (fun i _ => Finset.mem_image_of_mem H (Finset.mem_univ i)) _).symm
  rw [hfib]
  refine Finset.sum_eq_zero fun c _ => ?_
  by_cases hm : cellMass w H c = 0
  · have hzero := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => by
      split_ifs
      · exact hw i
      · exact le_rfl)).mp hm
    refine Finset.sum_eq_zero fun i hi => ?_
    have hHi : H i = c := (Finset.mem_filter.mp hi).2
    have hwi : w i = 0 := by
      have := hzero i (Finset.mem_univ i)
      simpa [hHi] using this
    rw [hwi, zero_mul]
  · have hsum_filt : ∀ f : ι → ℝ,
        ∑ i ∈ Finset.univ.filter (fun i => H i = c), f i = ∑ i : ι, if H i = c then f i else 0 :=
      fun f => Finset.sum_filter _ _
    have hrewrite :
        ∑ i ∈ Finset.univ.filter (fun i => H i = c), w i * ((y i - condExp w y H i) * g (H i)) =
        g c * ((∑ i, if H i = c then w i * y i else 0) - condMean w y H c * cellMass w H c) := by
      rw [← hsum_filt (fun i => w i * y i)]
      unfold cellMass
      rw [← hsum_filt w, Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i hi => ?_
      have hHi : H i = c := (Finset.mem_filter.mp hi).2
      unfold condExp
      rw [hHi]
      ring
    rw [hrewrite]
    unfold condMean
    rw [if_neg hm, div_mul_cancel₀ _ hm, sub_self, mul_zero]

private lemma condExp_orth_const_fn {ι κ : Type} [Fintype ι] [DecidableEq κ]
    (w y f : ι → ℝ) (H : ι → κ) (hw : ∀ i, 0 ≤ w i)
    (hf : ∀ i j, H i = H j → f i = f j) :
    avg w (fun i => (y i - condExp w y H i) * f i) = 0 := by
  classical
  let g : κ → ℝ := fun c => if h : ∃ j : ι, H j = c then f h.choose else 0
  have hfg : ∀ i : ι, f i = g (H i) := by
    intro i
    have hex : ∃ j : ι, H j = H i := ⟨i, rfl⟩
    simp only [g, dif_pos hex]
    exact hf i hex.choose hex.choose_spec.symm
  have heq : avg w (fun i => (y i - condExp w y H i) * f i) =
      avg w (fun i => (y i - condExp w y H i) * g (H i)) := by
    unfold avg
    refine Finset.sum_congr rfl fun i _ => by dsimp only; rw [hfg i]
  rw [heq]
  exact avg_sub_condExp_mul_const w y H g hw

private lemma risk_eq_condExp_pythag {ι κ : Type} [Fintype ι] [DecidableEq κ]
    (w y f : ι → ℝ) (H : ι → κ) (hw : ∀ i, 0 ≤ w i)
    (hf : ∀ i j, H i = H j → f i = f j) :
    risk w y f = risk w y (condExp w y H) + avg w (fun i => (f i - condExp w y H i) ^ 2) := by
  have hcross : avg w (fun i => (y i - condExp w y H i) * (condExp w y H i - f i)) = 0 :=
    condExp_orth_const_fn w y (fun i => condExp w y H i - f i) H hw (fun i j hij => by
      unfold condExp; rw [hij, hf i j hij])
  have hexp : risk w y f - risk w y (condExp w y H) - avg w (fun i => (f i - condExp w y H i) ^ 2) =
      2 * avg w (fun i => (y i - condExp w y H i) * (condExp w y H i - f i)) := by
    unfold risk avg
    rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    ring
  rw [hcross, mul_zero] at hexp
  linarith

private lemma condExp_self_calibrated {ι κ : Type} [Fintype ι] [DecidableEq κ]
    (w y : ι → ℝ) (H : ι → κ) (hw : ∀ i, 0 ≤ w i) :
    ∀ val : ℝ,
      let mass := ∑ i, if condExp w y H i = val then w i else 0
      0 < mass → (∑ i, if condExp w y H i = val then w i * y i else 0) / mass = val := by
  intro val mass hpos
  let g : κ → ℝ := fun c => if condMean w y H c = val then 1 else 0
  have h0 := avg_sub_condExp_mul_const w y H g hw
  have hsum : (∑ i, if condExp w y H i = val then w i * y i else 0) = val * mass := by
    have heq : (∑ i, if condExp w y H i = val then w i * y i else 0) - val * mass =
        avg w (fun i => (y i - condExp w y H i) * g (H i)) := by
      unfold mass avg g condExp
      rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      dsimp only
      split_ifs with hcv
      · rw [hcv]; ring
      · ring
    linarith
  rw [hsum, mul_div_cancel_right₀ _ hpos.ne']

private lemma murphy_decomposition_and_joint_iff {ι : Type} [Fintype ι]
    (w y : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hsum : avg w (fun _ => 1) = 1) :
    (∀ v : ι → ℝ, risk w y v = labelVar w y - resol w y v + calibErr w y v) ∧
    (∀ p q : ι → ℝ,
      (calibErr w y q < calibErr w y p ∧ risk w y q < risk w y p) ↔
        max 0 (resol w y p - resol w y q) < calibErr w y p - calibErr w y q) ∧
    (∀ p q : ι → ℝ, calibErr w y p = 0 →
      ((calibErr w y q = 0 ∧ risk w y q < risk w y p) ↔
        (calibErr w y q = 0 ∧ resol w y p < resol w y q))) := by
  have hmurphy : ∀ v : ι → ℝ, risk w y v = labelVar w y - resol w y v + calibErr w y v := by
    intro v
    classical
    have h1 : risk w y v = risk w y (condExp w y v) + avg w (fun i => (v i - condExp w y v i) ^ 2) :=
      risk_eq_condExp_pythag w y v v hw (fun _ _ h => h)
    have h2 : risk w y (fun _ => avg w y) =
        risk w y (condExp w y v) + avg w (fun i => (avg w y - condExp w y v i) ^ 2) :=
      risk_eq_condExp_pythag w y (fun _ => avg w y) v hw (fun _ _ _ => rfl)
    have hvar : risk w y (fun _ => avg w y) = labelVar w y := by
      unfold risk labelVar avg
      refine Finset.sum_congr rfl fun i _ => ?_
      dsimp only; ring
    have hres : avg w (fun i => (avg w y - condExp w y v i) ^ 2) = resol w y v := by
      unfold resol valueCondExp avg
      refine Finset.sum_congr rfl fun i _ => ?_
      dsimp only; ring
    have hcal : avg w (fun i => (v i - condExp w y v i) ^ 2) = calibErr w y v := by
      unfold calibErr valueCondExp avg
      refine Finset.sum_congr rfl fun i _ => ?_
      dsimp only
    linarith
  have _ := hsum
  refine ⟨hmurphy, ?_, ?_⟩
  · intro p q
    have hp := hmurphy p
    have hq := hmurphy q
    rw [max_lt_iff]
    constructor
    · rintro ⟨hc, hl⟩
      exact ⟨by linarith, by linarith⟩
    · rintro ⟨h1, h2⟩
      exact ⟨by linarith, by linarith⟩
  · intro p q hcp
    have hp := hmurphy p
    have hq := hmurphy q
    constructor
    · rintro ⟨hcq, hl⟩
      exact ⟨hcq, by linarith⟩
    · rintro ⟨hcq, hr⟩
      exact ⟨hcq, by linarith⟩

/-- **Target I (`coarse_return_obstruction_and_calibrated_transport`, §4.1, `.mathematics`):**
Establishes the exact squared-risk return obstruction, geometric $O(D)$ residual covariance,
precision/correlation and projector corollaries, finite calibration and Murphy reliability/resolution
decompositions, all required §4.1 finite witnesses, and an embedded fixed-axis block-average read
computed directly from the living `Spine.clr`-evolving quotient partitions `excessSeq ... livingK0`
and `excessSeq ... livingK1` of §4.2:
1. **Scalar & Vector Return Criterion (`returnSpec`):** Exact scalar squared-risk identity and full
   sign trichotomy (`<, =, >`) for `a > 0`, `B = 0` invariance, `A ≤ 0 < B` strict harm for all
   `a > 0`, optimal convex gain `max 0 (min 1 (A / B))` on `[0, 1]`; vector squared-risk identity
   and strict-benefit iff for `a > 0`; and pre-decision varying-gain stratum test (with sufficient
   interior-bound conservative policy).
2. **Geometric $O(D)$ Covariance, Precision/Correlation & Subspace Projector:** Exact local
   $O(D)$ covariance (`Q_iᵀ Q_i = 1`, including reflections) of transported residual
   `d_i = ∑_j t_{ij} U_{ij} v_j - p_i` and invariance of `A, B, vecRisk`; precision/correlation
   identities `A = V_p - C`, `B = V_p + V_b - 2C`, optimal uncorrelated gain `V_p / (V_p + V_b)`,
   zero-gain boundary `C ≥ V_p`; and linear complement preservation `(I - P)(p + a P(b - p)) = (I - P) p`.
3. **Calibration & Murphy Joint Reliability/Resolution Decomposition:** Cell-constant risk difference
   identity, calibration of `q = μ_H`, nested conditional-mean risk reduction (`= E[(μ_enr - μ_loc)²]`,
   strictly positive iff differing on positive mass), Murphy identity `L_v = Var(y) - D_v + C_v`,
   exact joint improvement equivalence `C_q < C_p ∧ L_q < L_p ↔ max 0 (D_p - D_q) < C_p - C_q`,
   and already-calibrated resolution-gain corollary.
4. **All Concrete §4.1 Finite Witnesses + Embedded Living-Graph Read:** Two-leaf opposing-sign witness
   (`1/16`, `9/16`, `1/4`, `25/256`, `1/64` with fixed reversal); mis-scaling witness (`A = 1/16, B = 5/32`,
   gain `2/5` improves, gain `1` worsens, legal `[0, 1]` probabilities); four-event calibration/reliability
   contrast (`1/4 → 1/16` loss while reliability worsens `0 → 1/16`) & zero-incremental-information
   balanced control; and embedded fixed-axis `blockAvgRead` evaluated directly on the living `excessSeq`
   pair partitions of BOTH `livingK0` and `livingK1` (`1/16 → 1/4` vs fixed reversal `1/64`). -/
theorem coarse_return_obstruction_and_calibrated_transport :
    -- (1) Scalar & vector returnSpec, trichotomy, boundary cases, optimal convex gain, & varying-gain strata
    ((∀ {ι : Type} [Fintype ι] (w y p d : ι → ℝ) (a : ℝ),
        let A := avg w (fun i => (y i - p i) * d i)
        let B := avg w (fun i => d i ^ 2)
        returnSpec w y p d a ∧
        (0 < a → (risk w y (fun i => p i + a * d i) = risk w y p ↔ a * B = 2 * A) ∧
          (risk w y p < risk w y (fun i => p i + a * d i) ↔ 2 * A < a * B)) ∧
        ((∀ i, 0 ≤ w i) → B = 0 → A = 0 ∧ ∀ α, risk w y (fun i => p i + α * d i) = risk w y p) ∧
        (0 < B → A ≤ 0 → ∀ α, 0 < α → risk w y p < risk w y (fun i => p i + α * d i)) ∧
        (0 < B → 0 < A →
          (∀ α, 0 < α → α < 2 * A / B → risk w y (fun i => p i + α * d i) < risk w y p) ∧
          risk w y (fun i => p i + (2 * A / B) * d i) = risk w y p ∧
          (∀ α, 2 * A / B < α → risk w y p < risk w y (fun i => p i + α * d i))) ∧
        (0 < B →
          let a_opt := max 0 (min 1 (A / B))
          0 ≤ a_opt ∧ a_opt ≤ 1 ∧
          ∀ α, 0 ≤ α → α ≤ 1 →
            risk w y (fun i => p i + a_opt * d i) ≤ risk w y (fun i => p i + α * d i))) ∧
     (∀ {ι : Type} [Fintype ι] {D : ℕ} (w : ι → ℝ) (y p d : ι → Fin D → ℝ) (a : ℝ),
        vecRisk w y (fun i => p i + a • d i) - vecRisk w y p =
          a ^ 2 * vecB w d - 2 * a * vecA w y p d ∧
        (0 < a → (vecRisk w y (fun i => p i + a • d i) < vecRisk w y p ↔ a * vecB w d < 2 * vecA w y p d))) ∧
     (∀ {ι H : Type} [Fintype ι] [Fintype H] [DecidableEq H]
        (w y p d : ι → ℝ) (h : ι → H) (α : H → ℝ),
        let A_c : H → ℝ := fun c => ∑ i, if h i = c then w i * ((y i - p i) * d i) else 0
        let B_c : H → ℝ := fun c => ∑ i, if h i = c then w i * d i ^ 2 else 0
        (risk w y (fun i => p i + α (h i) * d i) < risk w y p ↔
          0 < ∑ c : H, (2 * α c * A_c c - (α c) ^ 2 * B_c c)) ∧
        (∀ (a_lo b_hi : H → ℝ), (∀ c, 0 ≤ α c) → (∃ c, 0 < α c) →
          (∀ c, 0 < α c → 0 < a_lo c ∧ a_lo c ≤ A_c c ∧ B_c c ≤ b_hi c ∧ 0 < b_hi c ∧
            α c < 2 * a_lo c / b_hi c) →
          risk w y (fun i => p i + α (h i) * d i) < risk w y p))) ∧
    -- (2) Local O(D) transport covariance, precision/correlation corollary & orthogonal projector
    ((∀ {n D : ℕ} (w : Fin n → ℝ) (t : Fin n → Fin n → ℝ)
        (U : Fin n → Fin n → Matrix (Fin D) (Fin D) ℝ)
        (v p y : Fin n → Fin D → ℝ)
        (Q : Fin n → Matrix (Fin D) (Fin D) ℝ),
        (∀ i, (Q i)ᵀ * Q i = 1) →
        let d : Fin n → Fin D → ℝ := fun i => (∑ j, t i j • (U i j *ᵥ v j)) - p i
        let v' : Fin n → Fin D → ℝ := fun j => Q j *ᵥ v j
        let p' : Fin n → Fin D → ℝ := fun i => Q i *ᵥ p i
        let y' : Fin n → Fin D → ℝ := fun i => Q i *ᵥ y i
        let U' : Fin n → Fin n → Matrix (Fin D) (Fin D) ℝ := fun i j => Q i * U i j * (Q j)ᵀ
        let d' : Fin n → Fin D → ℝ := fun i => (∑ j, t i j • (U' i j *ᵥ v' j)) - p' i
        (∀ i, d' i = Q i *ᵥ d i) ∧
        vecA w y' p' d' = vecA w y p d ∧
        vecB w d' = vecB w d ∧
        ∀ a : ℝ, vecRisk w y' (fun i => p' i + a • d' i) = vecRisk w y (fun i => p i + a • d i)) ∧
     (∀ {ι : Type} [Fintype ι] (w μ ε p b : ι → ℝ),
        avg w (fun i => ε i * (b i - p i)) = 0 →
        let y := fun i => μ i + ε i
        let d := fun i => b i - p i
        let V_p := avg w (fun i => (p i - μ i) ^ 2)
        let V_b := avg w (fun i => (b i - μ i) ^ 2)
        let C := avg w (fun i => (p i - μ i) * (b i - μ i))
        avg w (fun i => (y i - p i) * d i) = V_p - C ∧
        avg w (fun i => d i ^ 2) = V_p + V_b - 2 * C ∧
        (C = 0 → 0 ≤ V_p → 0 ≤ V_b → 0 < V_p + V_b →
          0 ≤ V_p / (V_p + V_b) ∧ V_p / (V_p + V_b) ≤ 1 ∧
          ∀ a : ℝ, risk w y (fun i => p i + (V_p / (V_p + V_b)) * d i) ≤ risk w y (fun i => p i + a * d i)) ∧
        (V_p ≤ C → (∀ i, 0 ≤ w i) → ∀ a : ℝ, 0 < a →
          risk w y p ≤ risk w y (fun i => p i + a * d i))) ∧
     (∀ {D : ℕ} (P : Matrix (Fin D) (Fin D) ℝ) (p b : Fin D → ℝ) (a : ℝ),
        P * P = P →
        ((1 : Matrix (Fin D) (Fin D) ℝ) - P) *ᵥ (p + a • (P *ᵥ (b - p))) =
          ((1 : Matrix (Fin D) (Fin D) ℝ) - P) *ᵥ p)) ∧
    -- (3) Calibration, nested conditional-mean gain, & Murphy joint reliability/resolution iff
    ((∀ {ι κ : Type} [Fintype ι] [DecidableEq κ] (w y p q : ι → ℝ) (H : ι → κ),
        (∀ i, 0 ≤ w i) →
        (∀ i j, H i = H j → p i = p j) → (∀ i j, H i = H j → q i = q j) →
        risk w y p - risk w y q =
          avg w (fun i => (p i - condExp w y H i) ^ 2) - avg w (fun i => (q i - condExp w y H i) ^ 2) ∧
        (∀ val : ℝ,
          let mass := ∑ i, if condExp w y H i = val then w i else 0
          0 < mass → (∑ i, if condExp w y H i = val then w i * y i else 0) / mass = val)) ∧
     (∀ {ι κ₁ κ₂ : Type} [Fintype ι] [DecidableEq κ₁] [DecidableEq κ₂]
        (w y : ι → ℝ) (H_loc : ι → κ₁) (H_enr : ι → κ₂),
        (∀ i, 0 ≤ w i) → (∀ i j, H_enr i = H_enr j → H_loc i = H_loc j) →
        risk w y (condExp w y H_loc) - risk w y (condExp w y H_enr) =
          avg w (fun i => (condExp w y H_enr i - condExp w y H_loc i) ^ 2) ∧
        (risk w y (condExp w y H_enr) < risk w y (condExp w y H_loc) ↔
          ∃ i, 0 < w i ∧ condExp w y H_enr i ≠ condExp w y H_loc i)) ∧
     (∀ {ι : Type} [Fintype ι] (w y : ι → ℝ),
        (∀ i, 0 ≤ w i) → avg w (fun _ => 1) = 1 →
        (∀ v : ι → ℝ, risk w y v = labelVar w y - resol w y v + calibErr w y v) ∧
        (∀ p q : ι → ℝ,
          (calibErr w y q < calibErr w y p ∧ risk w y q < risk w y p) ↔
            max 0 (resol w y p - resol w y q) < calibErr w y p - calibErr w y q) ∧
        (∀ p q : ι → ℝ, calibErr w y p = 0 →
          ((calibErr w y q = 0 ∧ risk w y q < risk w y p) ↔
            (calibErr w y q = 0 ∧ resol w y p < resol w y q))))) ∧
    -- (4) All required finite §4.1 witnesses + embedded fixed-axis read on livingK0 → livingK1
    ((let w2 : Fin 2 → ℝ := fun _ => 1 / 2
      let y2 : Fin 2 → ℝ := ![1, 0]
      let p2 : Fin 2 → ℝ := ![3 / 4, 1 / 4]
      let p_swap : Fin 2 → ℝ := ![1 / 4, 3 / 4]
      let p_avg : Fin 2 → ℝ := ![1 / 2, 1 / 2]
      let p_qtr : Fin 2 → ℝ := fun i => (3 / 4) * p2 i + (1 / 4) * p_avg i
      let p_peer : Fin 2 → ℝ := ![1 / 8, 7 / 8]
      risk w2 y2 p2 = 1 / 16 ∧
      risk w2 y2 p_swap = 9 / 16 ∧
      risk w2 y2 p_avg = 1 / 4 ∧
      risk w2 y2 p_qtr = 25 / 256 ∧
      risk w2 y2 (fun i => 1 - p_peer i) = 1 / 64) ∧
     (let w2 : Fin 2 → ℝ := fun _ => 1 / 2
      let y_ms : Fin 2 → ℝ := ![1, 1]
      let p_ms : Fin 2 → ℝ := ![1 / 2, 1 / 2]
      let d_ms : Fin 2 → ℝ := ![1 / 2, -(1 / 4)]
      avg w2 (fun i => (y_ms i - p_ms i) * d_ms i) = 1 / 16 ∧
      avg w2 (fun i => d_ms i ^ 2) = 5 / 32 ∧
      (∀ i, 0 ≤ p_ms i + (2 / 5) * d_ms i ∧ p_ms i + (2 / 5) * d_ms i ≤ 1) ∧
      (∀ i, 0 ≤ p_ms i + 1 * d_ms i ∧ p_ms i + 1 * d_ms i ≤ 1) ∧
      risk w2 y_ms (fun i => p_ms i + (2 / 5) * d_ms i) < risk w2 y_ms p_ms ∧
      risk w2 y_ms p_ms < risk w2 y_ms (fun i => p_ms i + 1 * d_ms i)) ∧
     (let w4 : Fin 4 → ℝ := fun _ => 1 / 4
      let y4 : Fin 4 → ℝ := ![0, 0, 1, 1]
      let p4 : Fin 4 → ℝ := fun _ => 1 / 2
      let q4 : Fin 4 → ℝ := ![1 / 4, 1 / 4, 3 / 4, 3 / 4]
      let H_bal : Fin 4 → Fin 2 := ![0, 1, 0, 1]
      risk w4 y4 p4 = 1 / 4 ∧ calibErr w4 y4 p4 = 0 ∧
      risk w4 y4 q4 = 1 / 16 ∧ calibErr w4 y4 q4 = 1 / 16 ∧
      (∀ i, condExp w4 y4 H_bal i = 1 / 2) ∧
      risk w4 y4 (condExp w4 y4 H_bal) = risk w4 y4 p4) ∧
     (let elig : V8 → V8 → Prop := fun u v => u ≠ v
      let w8 : V8 → ℝ := fun _ => 1 / 8
      let u_obs : Fin 3 → ℝ := ![1, 0, 0]
      let y8 : V8 → ℝ := fun v => if v.2.2 = 0 then 1 else 0
      let s_loc : V8 → Fin 3 → ℝ := fun v => (if v.2.2 = 0 then (3 / 4 : ℝ) else 1 / 4) • u_obs
      let s_peer : V8 → Fin 3 → ℝ := fun v => (if v.2.2 = 0 then (1 / 8 : ℝ) else 7 / 8) • u_obs
      let p8 : V8 → ℝ := fun v => dotProduct u_obs (s_loc v)
      let p8_avg0 : V8 → ℝ := blockAvgRead (excessSeq elig livingK0 (1 / 2) 1) p8
      let p8_avg1 : V8 → ℝ := blockAvgRead (excessSeq elig livingK1 (1 / 2) 1) p8
      let p8_rev : V8 → ℝ := fun v => 1 - dotProduct u_obs (s_peer v)
      vecNormSq u_obs = 1 ∧
      (∀ u v : V8, u ≠ v → livingK1 u v < livingK0 u v ∧ 0 < livingK1 u v) ∧
      risk w8 y8 p8 = 1 / 16 ∧
      risk w8 y8 p8_avg0 = 1 / 4 ∧
      risk w8 y8 p8_avg1 = 1 / 4 ∧
      risk w8 y8 p8_rev = 1 / 64 ∧
      risk w8 y8 p8_rev < risk w8 y8 p8 ∧
      risk w8 y8 p8 < risk w8 y8 p8_avg0 ∧
      risk w8 y8 p8 < risk w8 y8 p8_avg1)) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩⟩
  · -- (1a) Scalar returnSpec, trichotomy, boundary cases, & optimal convex gain
    intro ι _ w y p d a
    dsimp only
    refine ⟨returnSpec_holds w y p d a, fun ha => return_trichotomy w y p d a ha,
      fun hw hB => return_zero_B w y p d hw hB, ?_, ?_, ?_⟩
    · intro hB hA α hα
      have hdiff := return_risk_diff w y p d α
      nlinarith [sq_pos_of_pos hα]
    · intro hB hA
      refine ⟨fun α hα hlt => ?_, ?_, fun α hgt => ?_⟩
      · have hdiff := return_risk_diff w y p d α
        have hmul : α * avg w (fun i => d i ^ 2) < 2 * avg w (fun i => (y i - p i) * d i) :=
          (lt_div_iff₀ hB).mp hlt
        nlinarith
      · have hdiff := return_risk_diff w y p d (2 * avg w (fun i => (y i - p i) * d i) / avg w (fun i => d i ^ 2))
        have hBne : avg w (fun i => d i ^ 2) ≠ 0 := hB.ne'
        have hzero : (2 * avg w (fun i => (y i - p i) * d i) / avg w (fun i => d i ^ 2)) ^ 2 *
            avg w (fun i => d i ^ 2) - 2 * (2 * avg w (fun i => (y i - p i) * d i) /
            avg w (fun i => d i ^ 2)) * avg w (fun i => (y i - p i) * d i) = 0 := by
          field_simp; ring
        linarith
      · have hdiff := return_risk_diff w y p d α
        have hmul : 2 * avg w (fun i => (y i - p i) * d i) < α * avg w (fun i => d i ^ 2) :=
          (div_lt_iff₀ hB).mp hgt
        have : 0 < α := lt_trans (div_pos (by linarith) hB) hgt
        nlinarith
    · intro hB
      have hopt := return_opt_convex_gain w y p d hB
      exact ⟨hopt.1.1, hopt.1.2, hopt.2⟩
  · -- (1b) Vector returnSpec
    intro ι _ D w y p d a
    refine ⟨vec_return_diff w y p d a, fun ha => ?_⟩
    rw [← sub_lt_zero, vec_return_diff]
    constructor <;> intro h <;> nlinarith
  · -- (1c) Varying-gain stratum test & conservative interior policy
    intro ι H _ _ _ w y p d h α
    dsimp only
    have hdiff := stratum_varying_gain_diff w y p d h α
    have hiff : risk w y (fun i => p i + α (h i) * d i) < risk w y p ↔
        0 < ∑ c : H, (2 * α c * (∑ i, if h i = c then w i * ((y i - p i) * d i) else 0) -
          α c ^ 2 * (∑ i, if h i = c then w i * d i ^ 2 else 0)) := by
      have hneg : ∑ c : H, (2 * α c * (∑ i, if h i = c then w i * ((y i - p i) * d i) else 0) -
            α c ^ 2 * (∑ i, if h i = c then w i * d i ^ 2 else 0)) =
          -(∑ c : H, (α c ^ 2 * (∑ i, if h i = c then w i * d i ^ 2 else 0) -
            2 * α c * (∑ i, if h i = c then w i * ((y i - p i) * d i) else 0))) := by
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun c _ => by ring
      rw [hneg]
      constructor <;> intro hh <;> linarith
    refine ⟨hiff, fun a_lo b_hi hαnn ⟨c₀, hc₀⟩ hpol => ?_⟩
    rw [hiff]
    refine Finset.sum_pos' (fun c _ => ?_) ⟨c₀, Finset.mem_univ c₀, ?_⟩
    · by_cases hc : 0 < α c
      · obtain ⟨_, hAle, hBle, hbpos, hαlt⟩ := hpol c hc
        have hmul : α c * b_hi c < 2 * a_lo c := (lt_div_iff₀ hbpos).mp hαlt
        have hsq : α c ^ 2 * (∑ i, if h i = c then w i * d i ^ 2 else 0) ≤ α c ^ 2 * b_hi c :=
          mul_le_mul_of_nonneg_left hBle (sq_nonneg _)
        nlinarith
      · have hα0 : α c = 0 := le_antisymm (not_lt.mp hc) (hαnn c)
        rw [hα0]; norm_num
    · obtain ⟨_, hAle, hBle, hbpos, hαlt⟩ := hpol c₀ hc₀
      have hmul : α c₀ * b_hi c₀ < 2 * a_lo c₀ := (lt_div_iff₀ hbpos).mp hαlt
      have hsq : α c₀ ^ 2 * (∑ i, if h i = c₀ then w i * d i ^ 2 else 0) ≤ α c₀ ^ 2 * b_hi c₀ :=
        mul_le_mul_of_nonneg_left hBle (sq_nonneg _)
      nlinarith
  · -- (2a) Local O(D) transport covariance
    intro n D w t U v p y Q hQ
    exact transport_OD_covariant w t U v p y Q hQ
  · -- (2b) Precision / correlation corollary
    intro ι _ w μ ε p b horth
    exact precision_correlation_corollary w μ ε p b horth
  · -- (2c) Orthogonal projector complement preservation
    intro D P p b a hP
    exact projector_preserves_complement P hP p b a
  · -- (3a) Cell-constant risk difference & calibration of q = μ_H
    intro ι κ _ _ w y p q H hw hp hq
    refine ⟨?_, condExp_self_calibrated w y H hw⟩
    have h1 := risk_eq_condExp_pythag w y p H hw hp
    have h2 := risk_eq_condExp_pythag w y q H hw hq
    linarith
  · -- (3b) Nested conditional-mean gain
    intro ι κ₁ κ₂ _ _ _ w y H_loc H_enr hw href
    have hloc_const : ∀ i j, H_enr i = H_enr j → condExp w y H_loc i = condExp w y H_loc j := by
      intro i j hij
      unfold condExp
      rw [href i j hij]
    have hpyth := risk_eq_condExp_pythag w y (condExp w y H_loc) H_enr hw hloc_const
    have hdiff : risk w y (condExp w y H_loc) - risk w y (condExp w y H_enr) =
        avg w (fun i => (condExp w y H_enr i - condExp w y H_loc i) ^ 2) := by
      have hsym : avg w (fun i => (condExp w y H_loc i - condExp w y H_enr i) ^ 2) =
          avg w (fun i => (condExp w y H_enr i - condExp w y H_loc i) ^ 2) := by
        unfold avg
        refine Finset.sum_congr rfl fun i _ => by ring
      linarith
    refine ⟨hdiff, ?_⟩
    rw [← sub_pos, hdiff]
    constructor
    · intro hpos
      by_contra hall
      push Not at hall
      have hzero : avg w (fun i => (condExp w y H_enr i - condExp w y H_loc i) ^ 2) = 0 := by
        unfold avg
        refine Finset.sum_eq_zero fun i _ => ?_
        dsimp only
        by_cases hwi : 0 < w i
        · rw [hall i hwi, sub_self, zero_pow two_ne_zero, mul_zero]
        · have : w i = 0 := le_antisymm (not_lt.mp hwi) (hw i)
          rw [this, zero_mul]
      linarith
    · rintro ⟨i₀, hwi₀, hne⟩
      unfold avg
      refine Finset.sum_pos' (fun i _ => mul_nonneg (hw i) (sq_nonneg _))
        ⟨i₀, Finset.mem_univ i₀, mul_pos hwi₀ (sq_pos_of_ne_zero (sub_ne_zero.mpr hne))⟩
  · -- (3c) Murphy decomposition & joint reliability/loss improvement iff
    intro ι _ w y hw hsum
    exact murphy_decomposition_and_joint_iff w y hw hsum
  · -- (4a) Two-leaf opposing-sign witness
    dsimp only
    unfold risk avg
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
    norm_num
  · -- (4b) Mis-scaling witness
    dsimp only
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · unfold avg; simp [Fin.sum_univ_two]; norm_num
    · unfold avg; simp [Fin.sum_univ_two]; norm_num
    · intro i; fin_cases i <;> simp <;> norm_num
    · intro i; fin_cases i <;> simp <;> norm_num
    · unfold risk avg; simp [Fin.sum_univ_two]; norm_num
    · unfold risk avg; simp [Fin.sum_univ_two]; norm_num
  · -- (4c) Four-event reliability/loss contrast & balanced zero-gain control
    dsimp only
    have hp_val : ∀ i : Fin 4, valueCondExp (fun _ : Fin 4 => (1 / 4 : ℝ)) ![0, 0, 1, 1] (fun _ => 1 / 2) i = 1 / 2 := by
      intro i
      unfold valueCondExp condExp condMean cellMass
      simp [Fin.sum_univ_four]
      norm_num
    have hq_val : ∀ i : Fin 4, valueCondExp (fun _ : Fin 4 => (1 / 4 : ℝ)) ![0, 0, 1, 1] ![1 / 4, 1 / 4, 3 / 4, 3 / 4] i =
        (![0, 0, 1, 1] : Fin 4 → ℝ) i := by
      intro i
      fin_cases i <;>
        (unfold valueCondExp condExp condMean cellMass; simp [Fin.sum_univ_four]; norm_num)
    have hbal : ∀ i : Fin 4, condExp (fun _ : Fin 4 => (1 / 4 : ℝ)) ![0, 0, 1, 1] (![0, 1, 0, 1] : Fin 4 → Fin 2) i = 1 / 2 := by
      intro i
      fin_cases i <;>
        (unfold condExp condMean cellMass; simp [Fin.sum_univ_four]; norm_num)
    refine ⟨?_, ?_, ?_, ?_, hbal, ?_⟩
    · unfold risk avg; simp [Fin.sum_univ_four]; norm_num
    · unfold calibErr avg
      simp only [Fin.sum_univ_four, hp_val]
      norm_num
    · unfold risk avg; simp [Fin.sum_univ_four]; norm_num
    · unfold calibErr avg
      simp only [Fin.sum_univ_four, hq_val, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val_two, Matrix.cons_val_three]
      norm_num
    · unfold risk avg
      simp only [hbal]
  · -- (4d) Embedded fixed-axis block-average read evaluated directly on livingK0 → livingK1 excessSeq
    dsimp only
    have hu : vecNormSq (![1, 0, 0] : Fin 3 → ℝ) = 1 := by
      simp [vecNormSq, dotProduct, Fin.sum_univ_three]
    have hdot_eval : ∀ x : ℝ, dotProduct (![1, 0, 0] : Fin 3 → ℝ) (x • (![1, 0, 0] : Fin 3 → ℝ)) = x := by
      intro x
      simp [dotProduct, Fin.sum_univ_three]
    have hp8 : risk (fun _ : V8 => (1 / 8 : ℝ)) (fun v => if v.2.2 = 0 then 1 else 0)
        (fun v => dotProduct ![1, 0, 0] ((if v.2.2 = 0 then (3 / 4 : ℝ) else 1 / 4) • ![1, 0, 0])) = 1 / 16 := by
      unfold risk avg
      simp only [hdot_eval, Fintype.sum_prod_type, Fin.sum_univ_two]
      norm_num
    have hpair_enum : ∀ v : V8, v8PairBlk v = {(v.1, v.2.1, 0), (v.1, v.2.1, 1)} := by
      intro v
      ext w
      rcases w with ⟨a, b, c⟩
      rcases v with ⟨a', b', c'⟩
      simp only [v8PairBlk, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
        Finset.mem_singleton, Prod.mk.injEq]
      fin_cases c <;> simp
    have hblk_read : ∀ v : V8,
        blockAvgRead v8PairBlk
          (fun w => dotProduct ![1, 0, 0] ((if w.2.2 = 0 then (3 / 4 : ℝ) else 1 / 4) • ![1, 0, 0])) v = 1 / 2 := by
      intro v
      have hne01 : ((v.1, v.2.1, (0 : Fin 2)) : V8) ≠ (v.1, v.2.1, (1 : Fin 2)) :=
        fun h => Fin.zero_ne_one (congrArg (fun x : V8 => x.2.2) h)
      unfold blockAvgRead
      rw [hpair_enum v, Finset.sum_pair hne01, Finset.card_pair hne01]
      simp only [hdot_eval, ↓reduceIte, Fin.one_eq_zero_iff, OfNat.ofNat_ne_one]
      norm_num
    have hwit := living8_excess_witness
    have hseq0 : excessSeq (fun u v : V8 => u ≠ v) livingK0 (1 / 2) 1 = v8PairBlk := hwit.2.2.2.1
    have hseq1 : excessSeq (fun u v : V8 => u ≠ v) livingK1 (1 / 2) 1 = v8PairBlk :=
      hwit.2.2.2.2.2.2.2.2.2.1
    have hp8_avg_pair : risk (fun _ : V8 => (1 / 8 : ℝ)) (fun v => if v.2.2 = 0 then 1 else 0)
        (blockAvgRead v8PairBlk
          (fun w => dotProduct ![1, 0, 0] ((if w.2.2 = 0 then (3 / 4 : ℝ) else 1 / 4) • ![1, 0, 0]))) = 1 / 4 := by
      unfold risk avg
      simp only [hblk_read, Fintype.sum_prod_type, Fin.sum_univ_two]
      norm_num
    have hp8_avg0 : risk (fun _ : V8 => (1 / 8 : ℝ)) (fun v => if v.2.2 = 0 then 1 else 0)
        (blockAvgRead (excessSeq (fun u v : V8 => u ≠ v) livingK0 (1 / 2) 1)
          (fun w => dotProduct ![1, 0, 0] ((if w.2.2 = 0 then (3 / 4 : ℝ) else 1 / 4) • ![1, 0, 0]))) = 1 / 4 := by
      rw [hseq0]; exact hp8_avg_pair
    have hp8_avg1 : risk (fun _ : V8 => (1 / 8 : ℝ)) (fun v => if v.2.2 = 0 then 1 else 0)
        (blockAvgRead (excessSeq (fun u v : V8 => u ≠ v) livingK1 (1 / 2) 1)
          (fun w => dotProduct ![1, 0, 0] ((if w.2.2 = 0 then (3 / 4 : ℝ) else 1 / 4) • ![1, 0, 0]))) = 1 / 4 := by
      rw [hseq1]; exact hp8_avg_pair
    have hp8_rev : risk (fun _ : V8 => (1 / 8 : ℝ)) (fun v => if v.2.2 = 0 then 1 else 0)
        (fun v => 1 - dotProduct ![1, 0, 0] ((if v.2.2 = 0 then (1 / 8 : ℝ) else 7 / 8) • ![1, 0, 0])) = 1 / 64 := by
      unfold risk avg
      simp only [hdot_eval, Fintype.sum_prod_type, Fin.sum_univ_two]
      norm_num
    exact ⟨hu, livingK1_bounds.1, hp8, hp8_avg0, hp8_avg1, hp8_rev, by linarith, by linarith, by linarith⟩

end Target1

/-! ## Section 2 — Private Helpers & Target II (`living_threshold_connectivity_and_excess_separation`) -/

section Target2

private lemma link_symm {V : Type} [Fintype V] {e : V → V → Prop}
    (hsym : ∀ i j, e i j → e j i) {i j : V} (h : link e i j) : link e j i := by
  induction h with
  | refl => exact Relation.ReflTransGen.refl
  | tail _ hbc ih => exact Relation.ReflTransGen.head (hsym _ _ hbc) ih

private lemma cutSpec_holds {V : Type} [Fintype V] (e : V → V → Prop) : cutSpec e := by
  intro _hsym
  constructor
  · intro hconn S ⟨i₀, hi₀⟩ ⟨j₀, hj₀⟩
    have hstep : ∀ x, link e i₀ x → x ∉ S → ∃ i ∈ S, ∃ j ∉ S, e i j := by
      intro x hpath
      induction hpath with
      | refl => intro hnot; exact absurd hi₀ hnot
      | @tail b c _ hbc ih =>
        intro hc
        by_cases hb : b ∈ S
        · exact ⟨b, hb, c, hc, hbc⟩
        · exact ih hb
    exact hstep j₀ (hconn i₀ j₀) hj₀
  · intro hcut i j
    let S : Set V := { x | link e i x }
    by_contra hnot
    have hSne : S.Nonempty := ⟨i, Relation.ReflTransGen.refl⟩
    have hScne : Sᶜ.Nonempty := ⟨j, hnot⟩
    obtain ⟨u, hu, v, hv, huv⟩ := hcut S hSne hScne
    exact hv (Relation.ReflTransGen.tail hu huv)

private lemma no_merge_iff {V : Type} [Fintype V] (e : V → V → Prop) :
    (∀ i j, link e i j ↔ i = j) ↔ ∀ i j, i ≠ j → ¬ e i j := by
  constructor
  · intro h i j hij he
    exact hij ((h i j).mp (Relation.ReflTransGen.single he))
  · intro h i j
    constructor
    · intro hlink
      induction hlink with
      | refl => rfl
      | @tail b c _ hbc ih =>
        subst ih
        by_contra hne
        exact h i c hne hbc
    · rintro rfl; exact Relation.ReflTransGen.refl

private lemma affineSpec_holds (lo hi t x u v : ℝ) : affineSpec lo hi t x u v := by
  intro hu
  unfold keep
  have h1 : u * lo + v < u * hi + v ↔ lo < hi := by
    constructor <;> intro h <;> nlinarith
  have h2 : t * (u * hi + v - (u * lo + v)) < u * x + v - (u * lo + v) ↔ t * (hi - lo) < x - lo := by
    have heq1 : t * (u * hi + v - (u * lo + v)) = u * (t * (hi - lo)) := by ring
    have heq2 : u * x + v - (u * lo + v) = u * (x - lo) := by ring
    rw [heq1, heq2, mul_lt_mul_iff_right₀ hu]
  exact and_congr h1 h2

private lemma ifaceDens_affine {V₀ : Type} [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig]
    (K : V₀ → V₀ → ℝ) (A B : Finset V₀) (u v : ℝ)
    (hne : (crossOpps elig A B).Nonempty) :
    ifaceDens elig (fun i j => u * K i j + v) A B = u * ifaceDens elig K A B + v := by
  unfold ifaceDens
  have hcard : ((crossOpps elig A B).card : ℝ) ≠ 0 := by
    exact_mod_cast hne.card_pos.ne'
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul,
    add_div, mul_div_assoc, mul_div_cancel_left₀ _ hcard]

private lemma ifaceLo_affine {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ)
    (part : V₀ → Finset V₀) (u v : ℝ) (hu : 0 < u)
    (hne : (activeIfaces elig part).Nonempty) :
    ifaceLo elig (fun i j => u * K i j + v) part = u * ifaceLo elig K part + v := by
  unfold ifaceLo
  rw [dif_pos hne, dif_pos hne]
  apply le_antisymm
  · obtain ⟨p₀, hp₀, hmin⟩ := Finset.exists_mem_eq_inf' hne (fun p => ifaceDens elig K p.1 p.2)
    rw [hmin]
    have hne_p : (crossOpps elig p₀.1 p₀.2).Nonempty := (Finset.mem_filter.mp hp₀).2.2
    calc (activeIfaces elig part).inf' hne (fun p => ifaceDens elig (fun i j => u * K i j + v) p.1 p.2)
        ≤ ifaceDens elig (fun i j => u * K i j + v) p₀.1 p₀.2 := Finset.inf'_le _ hp₀
      _ = u * ifaceDens elig K p₀.1 p₀.2 + v := ifaceDens_affine elig K p₀.1 p₀.2 u v hne_p
  · rw [Finset.le_inf'_iff]
    intro p hp
    have hne_p : (crossOpps elig p.1 p.2).Nonempty := (Finset.mem_filter.mp hp).2.2
    rw [ifaceDens_affine elig K p.1 p.2 u v hne_p]
    have hle := Finset.inf'_le (f := fun p => ifaceDens elig K p.1 p.2) hp
    nlinarith

private lemma ifaceHi_affine {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ)
    (part : V₀ → Finset V₀) (u v : ℝ) (hu : 0 < u)
    (hne : (activeIfaces elig part).Nonempty) :
    ifaceHi elig (fun i j => u * K i j + v) part = u * ifaceHi elig K part + v := by
  unfold ifaceHi
  rw [dif_pos hne, dif_pos hne]
  apply le_antisymm
  · rw [Finset.sup'_le_iff]
    intro p hp
    have hne_p : (crossOpps elig p.1 p.2).Nonempty := (Finset.mem_filter.mp hp).2.2
    rw [ifaceDens_affine elig K p.1 p.2 u v hne_p]
    have hle := Finset.le_sup' (f := fun p => ifaceDens elig K p.1 p.2) hp
    nlinarith
  · obtain ⟨p₀, hp₀, hmax⟩ := Finset.exists_mem_eq_sup' hne (fun p => ifaceDens elig K p.1 p.2)
    rw [hmax]
    have hne_p : (crossOpps elig p₀.1 p₀.2).Nonempty := (Finset.mem_filter.mp hp₀).2.2
    rw [Finset.le_sup'_iff]
    exact ⟨p₀, hp₀, (ifaceDens_affine elig K p₀.1 p₀.2 u v hne_p).ge⟩

private lemma excessEdge_affine {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t u v : ℝ) (hu : 0 < u)
    (part : V₀ → Finset V₀) :
    excessEdge elig (fun i j => u * K i j + v) t part = excessEdge elig K t part := by
  funext A B
  apply propext
  unfold excessEdge
  constructor
  · rintro ⟨hmem, hkeep⟩
    have hne : (activeIfaces elig part).Nonempty := ⟨(A, B), hmem⟩
    have hne_ab : (crossOpps elig A B).Nonempty := (Finset.mem_filter.mp hmem).2.2
    rw [ifaceLo_affine elig K part u v hu hne, ifaceHi_affine elig K part u v hu hne,
      ifaceDens_affine elig K A B u v hne_ab] at hkeep
    exact ⟨hmem, (affineSpec_holds _ _ _ _ u v hu).mp hkeep⟩
  · rintro ⟨hmem, hkeep⟩
    have hne : (activeIfaces elig part).Nonempty := ⟨(A, B), hmem⟩
    have hne_ab : (crossOpps elig A B).Nonempty := (Finset.mem_filter.mp hmem).2.2
    rw [ifaceLo_affine elig K part u v hu hne, ifaceHi_affine elig K part u v hu hne,
      ifaceDens_affine elig K A B u v hne_ab]
    exact ⟨hmem, (affineSpec_holds _ _ _ _ u v hu).mpr hkeep⟩

private lemma excessSeq_affine {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t u v : ℝ) (hu : 0 < u) :
    ∀ n : ℕ,
      excessSeq elig (fun i j => u * K i j + v) t n = excessSeq elig K t n ∧
      acceptedDepth elig (fun i j => u * K i j + v) t n = acceptedDepth elig K t n := by
  intro n
  induction n with
  | zero => exact ⟨rfl, rfl⟩
  | succ n ih =>
    obtain ⟨hseq, hdep⟩ := ih
    have hedge : excessEdge elig (fun i j => u * K i j + v) t (excessSeq elig K t n) =
        excessEdge elig K t (excessSeq elig K t n) :=
      excessEdge_affine elig K t u v hu _
    constructor
    · simp only [excessSeq, hseq, excessStep]
      exact congrArg (fun e => excessStepOf e (excessSeq elig K t n)) hedge
    · simp only [acceptedDepth, hseq, hdep]
      exact congrArg (fun e => acceptedDepth elig K t n + acceptedIncrOf e (excessSeq elig K t n)) hedge

private lemma keep_perturbation_robust {ι : Type} (s : Finset ι) (hs : s.Nonempty)
    (x x' : ι → ℝ) (t ε : ℝ) (ht0 : 0 ≤ t) (ht1 : t ≤ 1)
    (hpert : ∀ e ∈ s, |x' e - x e| ≤ ε)
    (hspread : s.inf' hs x < s.sup' hs x)
    (hspread' : s.inf' hs x' < s.sup' hs x') :
    let lo := s.inf' hs x
    let hi := s.sup' hs x
    let lo' := s.inf' hs x'
    let hi' := s.sup' hs x'
    ∀ e ∈ s, 2 * ε < |x e - (lo + t * (hi - lo))| →
      (keep lo' hi' t (x' e) ↔ keep lo hi t (x e)) := by
  dsimp only
  set lo := s.inf' hs x
  set hi := s.sup' hs x
  set lo' := s.inf' hs x'
  set hi' := s.sup' hs x'
  have hlo : |lo' - lo| ≤ ε := by
    rw [abs_le]
    constructor
    · have : ∀ a ∈ s, lo - ε ≤ x' a := fun a ha => by
        have h1 := Finset.inf'_le (f := x) ha
        have h2 := (abs_le.mp (hpert a ha)).1
        linarith
      have h3 := (Finset.le_inf'_iff hs (f := x')).mpr this
      linarith
    · obtain ⟨a, ha, hmin⟩ := Finset.exists_mem_eq_inf' hs x
      have h1 := Finset.inf'_le (f := x') ha
      have h2 := (abs_le.mp (hpert a ha)).2
      linarith
  have hhi : |hi' - hi| ≤ ε := by
    rw [abs_le]
    constructor
    · obtain ⟨a, ha, hmax⟩ := Finset.exists_mem_eq_sup' hs x
      have h1 := Finset.le_sup' (f := x') ha
      have h2 := (abs_le.mp (hpert a ha)).1
      linarith
    · have : ∀ a ∈ s, x' a ≤ hi + ε := fun a ha => by
        have h1 := Finset.le_sup' (f := x) ha
        have h2 := (abs_le.mp (hpert a ha)).2
        linarith
      have h3 := (Finset.sup'_le_iff hs (f := x')).mpr this
      linarith
  intro e he hmarg
  have hxe := abs_le.mp (hpert e he)
  have hlo_b := abs_le.mp hlo
  have hhi_b := abs_le.mp hhi
  have hthr_diff : |(lo' + t * (hi' - lo')) - (lo + t * (hi - lo))| ≤ ε := by
    have heq : (lo' + t * (hi' - lo')) - (lo + t * (hi - lo)) =
        (1 - t) * (lo' - lo) + t * (hi' - hi) := by ring
    rw [heq, abs_le]
    constructor <;> nlinarith
  have hthr_b := abs_le.mp hthr_diff
  unfold keep
  have hside : (t * (hi' - lo') < x' e - lo') ↔ (t * (hi - lo) < x e - lo) := by
    rcases lt_abs.mp hmarg with hpos | hneg
    · constructor <;> intro _ <;> linarith
    · constructor <;> intro h <;> linarith
  exact ⟨fun h => ⟨hspread, hside.mp h.2⟩, fun h => ⟨hspread', hside.mpr h.2⟩⟩

private lemma exact_recovery_iff {V Q : Type} [Fintype V]
    (e : V → V → Prop) (P : V → Q) :
    (∀ i j, link e i j ↔ P i = P j) ↔
      ((∀ c : Q, ∀ S : Set V, (∃ i ∈ S, P i = c) → (∃ j ∉ S, P j = c) →
          ∃ i ∈ S, ∃ j ∉ S, P i = c ∧ P j = c ∧ e i j) ∧
       (∀ i j, e i j → P i = P j)) := by
  constructor
  · intro hrec
    refine ⟨?_, fun i j he => (hrec i j).mp (Relation.ReflTransGen.single he)⟩
    intro c S ⟨i₀, hi₀, hPi₀⟩ ⟨j₀, hj₀, hPj₀⟩
    have hpath : link e i₀ j₀ := (hrec i₀ j₀).mpr (by rw [hPi₀, hPj₀])
    induction hpath with
    | refl => exact absurd hi₀ hj₀
    | tail hab hbc ih =>
      rename_i b c'
      have hPb : P b = c := by
        have := (hrec i₀ b).mp hab
        rw [← this, hPi₀]
      have hPc' : P c' = c := by
        have := (hrec b c').mp (Relation.ReflTransGen.single hbc)
        rw [← this, hPb]
      by_cases hb : b ∈ S
      · exact ⟨b, hb, c', hj₀, hPb, hPc', hbc⟩
      · exact ih hb hPb
  · rintro ⟨hint, hnoext⟩ i j
    constructor
    · intro hlink
      induction hlink with
      | refl => rfl
      | tail _ hbc ih => exact ih.trans (hnoext _ _ hbc)
    · intro hPeq
      let S : Set V := { x | link e i x }
      by_contra hnot
      obtain ⟨u, hu, v, hv, _, _, huv⟩ := hint (P i) S ⟨i, Relation.ReflTransGen.refl, rfl⟩ ⟨j, hnot, hPeq.symm⟩
      exact hv (Relation.ReflTransGen.tail hu huv)

private lemma isPartition_props {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    {part : V₀ → Finset V₀} (hP : IsPartition part) :
    (∀ B ∈ blocksOf part, B.Nonempty) ∧
    (∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, A ≠ B → Disjoint A B) ∧
    (blocksOf part).biUnion id = Finset.univ := by
  refine ⟨?_, ?_, ?_⟩
  · intro B hB
    obtain ⟨u, _, rfl⟩ := Finset.mem_image.mp hB
    exact ⟨u, hP.1 u⟩
  · intro A hA B hB hne
    obtain ⟨u, _, rfl⟩ := Finset.mem_image.mp hA
    obtain ⟨v, _, rfl⟩ := Finset.mem_image.mp hB
    rw [Finset.disjoint_left]
    intro w hwA hwB
    exact hne ((hP.2 u w hwA).symm.trans (hP.2 v w hwB))
  · ext u
    simp only [Finset.mem_biUnion, id_eq, Finset.mem_univ, iff_true]
    exact ⟨part u, Finset.mem_image_of_mem part (Finset.mem_univ u), hP.1 u⟩

private lemma crossOpps_swap {V₀ : Type} [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig]
    (helig : ∀ u v, elig u v → elig v u) (A B : Finset V₀) :
    crossOpps elig B A = (crossOpps elig A B).image Prod.swap := by
  ext ⟨b, a⟩
  simp only [crossOpps, Finset.mem_filter, Finset.mem_product, Finset.mem_image, Prod.exists,
    Prod.swap_prod_mk, Prod.mk.injEq]
  constructor
  · rintro ⟨⟨hb, ha⟩, he⟩
    exact ⟨a, b, ⟨⟨ha, hb⟩, helig b a he⟩, rfl, rfl⟩
  · rintro ⟨a', b', ⟨⟨ha, hb⟩, he⟩, rfl, rfl⟩
    exact ⟨⟨hb, ha⟩, helig a' b' he⟩

private lemma ifaceDens_symm {V₀ : Type} [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ)
    (helig : ∀ u v, elig u v → elig v u) (hK : ∀ u v, K u v = K v u) (A B : Finset V₀) :
    ifaceDens elig K B A = ifaceDens elig K A B := by
  unfold ifaceDens
  rw [crossOpps_swap elig helig A B,
    Finset.card_image_of_injective _ Prod.swap_injective,
    Finset.sum_image (fun _ _ _ _ h => Prod.swap_injective h)]
  congr 1
  refine Finset.sum_congr rfl fun p _ => ?_
  exact hK p.2 p.1

private lemma activeIfaces_symm {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig]
    (helig : ∀ u v, elig u v → elig v u) (part : V₀ → Finset V₀)
    {A B : Finset V₀} (h : (A, B) ∈ activeIfaces elig part) :
    (B, A) ∈ activeIfaces elig part := by
  simp only [activeIfaces, Finset.mem_filter, Finset.mem_product] at h ⊢
  refine ⟨⟨h.1.2, h.1.1⟩, h.2.1.symm, ?_⟩
  rw [crossOpps_swap elig helig A B]
  exact h.2.2.image Prod.swap

private lemma excessEdge_symm {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t : ℝ)
    (helig : ∀ u v, elig u v → elig v u) (hK : ∀ u v, K u v = K v u)
    (part : V₀ → Finset V₀) {A B : Finset V₀}
    (h : excessEdge elig K t part A B) : excessEdge elig K t part B A := by
  refine ⟨activeIfaces_symm elig helig part h.1, ?_⟩
  rw [ifaceDens_symm elig K helig hK A B]
  exact h.2

private lemma excessEdge_supp {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t : ℝ)
    (part : V₀ → Finset V₀) {A B : Finset V₀}
    (h : excessEdge elig K t part A B) : A ∈ blocksOf part ∧ B ∈ blocksOf part := by
  exact Finset.mem_product.mp (Finset.mem_filter.mp h.1).1

private lemma nativeQuotEdge_symm {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig]
    (cosOk : Finset V₀ → Finset V₀ → Prop) (aff : Finset V₀ → Finset V₀ → ℝ) (τ : ℝ)
    (helig : ∀ u v, elig u v → elig v u)
    (hcos : ∀ A B, cosOk A B → cosOk B A)
    (haff : ∀ A B, aff A B = aff B A)
    (part : V₀ → Finset V₀) {A B : Finset V₀}
    (h : nativeQuotEdge elig cosOk aff τ part A B) :
    nativeQuotEdge elig cosOk aff τ part B A := by
  refine ⟨activeIfaces_symm elig helig part h.1, hcos A B h.2.1, ?_⟩
  rw [← haff A B]; exact h.2.2

private lemma nativeQuotEdge_supp {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig]
    (cosOk : Finset V₀ → Finset V₀ → Prop) (aff : Finset V₀ → Finset V₀ → ℝ) (τ : ℝ)
    (part : V₀ → Finset V₀) {A B : Finset V₀}
    (h : nativeQuotEdge elig cosOk aff τ part A B) :
    A ∈ blocksOf part ∧ B ∈ blocksOf part := by
  exact Finset.mem_product.mp (Finset.mem_filter.mp h.1).1

private lemma excessStepOf_isPartition {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    {e : Finset V₀ → Finset V₀ → Prop} {part : V₀ → Finset V₀}
    (hP : IsPartition part) (hsym : ∀ A B, e A B → e B A) :
    IsPartition (excessStepOf e part) := by
  unfold excessStepOf
  classical
  split_ifs with hstop
  · exact hP
  · constructor
    · intro u
      simp only [Finset.mem_biUnion]
      refine ⟨part u, Finset.mem_image_of_mem part (Finset.mem_univ u), ?_⟩
      have hrefl : link e (part u) (part u) := Relation.ReflTransGen.refl
      rw [if_pos hrefl]
      exact hP.1 u
    · intro u v hv
      simp only [Finset.mem_biUnion] at hv
      obtain ⟨B, hB, hvB⟩ := hv
      split_ifs at hvB with hlink_uB
      · obtain ⟨w, _, rfl⟩ := Finset.mem_image.mp hB
        have hpw : part v = part w := hP.2 w v hvB
        have huv : link e (part u) (part v) := hpw ▸ hlink_uB
        have hvu : link e (part v) (part u) := link_symm hsym huv
        ext x
        simp only [Finset.mem_biUnion]
        constructor <;> rintro ⟨C, hC, hxC⟩ <;> refine ⟨C, hC, ?_⟩
        · split_ifs at hxC with hvc
          · have huc : link e (part u) C := Relation.ReflTransGen.trans huv hvc
            rw [if_pos huc]; exact hxC
          · exact absurd hxC (Finset.notMem_empty x)
        · split_ifs at hxC with huc
          · have hvc : link e (part v) C := Relation.ReflTransGen.trans hvu huc
            rw [if_pos hvc]; exact hxC
          · exact absurd hxC (Finset.notMem_empty x)
      · exact absurd hvB (Finset.notMem_empty v)

private lemma excessSeq_isPartition {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t : ℝ)
    (helig : ∀ u v, elig u v → elig v u) (hK : ∀ u v, K u v = K v u) :
    ∀ n : ℕ, IsPartition (excessSeq elig K t n) := by
  intro n
  induction n with
  | zero =>
    exact ⟨fun u => Finset.mem_singleton_self u,
      fun u v hv => by rw [Finset.mem_singleton.mp hv]⟩
  | succ n ih =>
    exact excessStepOf_isPartition ih (fun A B h => excessEdge_symm elig K t helig hK _ h)

private lemma link_blocks_iff {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    {e : Finset V₀ → Finset V₀ → Prop} {part : V₀ → Finset V₀}
    (hsupp : ∀ A B, e A B → A ∈ blocksOf part ∧ B ∈ blocksOf part)
    (A B : {B : Finset V₀ // B ∈ blocksOf part}) :
    link (fun X Y : {B : Finset V₀ // B ∈ blocksOf part} => e X.1 Y.1) A B ↔
      link e A.1 B.1 := by
  constructor
  · intro h
    induction h with
    | refl => exact Relation.ReflTransGen.refl
    | @tail b c _ hbc ih => exact Relation.ReflTransGen.tail ih hbc
  · intro h
    have hgen : ∀ X Y : Finset V₀, link e X Y →
        ∀ (hX : X ∈ blocksOf part) (hY : Y ∈ blocksOf part),
          link (fun U W : {B : Finset V₀ // B ∈ blocksOf part} => e U.1 W.1) ⟨X, hX⟩ ⟨Y, hY⟩ := by
      intro X Y hl
      induction hl with
      | refl => intro _ _; exact Relation.ReflTransGen.refl
      | @tail b c _ hbc ih =>
        intro hX hY
        have hb : b ∈ blocksOf part := (hsupp b c hbc).1
        exact Relation.ReflTransGen.tail (ih hX hb) hbc
    exact hgen A.1 B.1 h A.2 B.2

private lemma isGlobalHalt_cut_iff {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    {e : Finset V₀ → Finset V₀ → Prop} {part : V₀ → Finset V₀}
    (hsym : ∀ A B, e A B → e B A)
    (hsupp : ∀ A B, e A B → A ∈ blocksOf part ∧ B ∈ blocksOf part) :
    isGlobalHalt e part ↔
      2 ≤ (blocksOf part).card ∧
      ∀ S : Set {B : Finset V₀ // B ∈ blocksOf part}, S.Nonempty → Sᶜ.Nonempty →
        ∃ A ∈ S, ∃ B ∉ S, e A.1 B.1 := by
  let e_blk : {B : Finset V₀ // B ∈ blocksOf part} → {B : Finset V₀ // B ∈ blocksOf part} → Prop :=
    fun A B => e A.1 B.1
  have hcut := cutSpec_holds e_blk (fun A B h => hsym A.1 B.1 h)
  unfold isGlobalHalt
  refine and_congr_right fun _ => ?_
  have hall : (∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, link e A B) ↔
      ∀ A B : {B : Finset V₀ // B ∈ blocksOf part}, link e_blk A B := by
    constructor
    · intro h A B; exact (link_blocks_iff hsupp A B).mpr (h A.1 A.2 B.1 B.2)
    · intro h A hA B hB; exact (link_blocks_iff hsupp ⟨A, hA⟩ ⟨B, hB⟩).mp (h ⟨A, hA⟩ ⟨B, hB⟩)
  exact hall.trans hcut

private lemma isNoMerge_link_iff {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    {e : Finset V₀ → Finset V₀ → Prop} {part : V₀ → Finset V₀}
    (hsupp : ∀ A B, e A B → A ∈ blocksOf part ∧ B ∈ blocksOf part) :
    isNoMerge e part ↔
      ∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, link e A B ↔ A = B := by
  let e_blk : {B : Finset V₀ // B ∈ blocksOf part} → {B : Finset V₀ // B ∈ blocksOf part} → Prop :=
    fun A B => e A.1 B.1
  have hnm := no_merge_iff e_blk
  constructor
  · intro h A hA B hB
    have h1 : ∀ X Y : {B : Finset V₀ // B ∈ blocksOf part}, X ≠ Y → ¬ e_blk X Y :=
      fun X Y hXY => h X.1 X.2 Y.1 Y.2 (fun heq => hXY (Subtype.ext heq))
    have h2 := (hnm.mpr h1) ⟨A, hA⟩ ⟨B, hB⟩
    rw [← link_blocks_iff hsupp ⟨A, hA⟩ ⟨B, hB⟩, h2, Subtype.mk.injEq]
  · intro h A hA B hB hne he
    exact hne ((h A hA B hB).mp (Relation.ReflTransGen.single he))

private lemma excessStepOf_strict_coarsen {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    {e : Finset V₀ → Finset V₀ → Prop} {part : V₀ → Finset V₀}
    (hP : IsPartition part) (h2 : 2 ≤ (blocksOf part).card)
    (hsym : ∀ A B, e A B → e B A)
    (hng : ¬ isGlobalHalt e part) (hnm : ¬ isNoMerge e part) :
    IsPartition (excessStepOf e part) ∧
    1 < (blocksOf (excessStepOf e part)).card ∧
    (blocksOf (excessStepOf e part)).card < (blocksOf part).card ∧
    acceptedIncrOf e part = 1 := by
  classical
  have hnot : ¬ (isGlobalHalt e part ∨ isNoMerge e part) := not_or.mpr ⟨hng, hnm⟩
  let Φ : Finset V₀ → Finset V₀ :=
    fun A => (blocksOf part).biUnion fun B => if link e A B then B else ∅
  have hstep_eq : excessStepOf e part = fun u => Φ (part u) := by
    funext u; unfold excessStepOf; rw [if_neg hnot]
  have hblks : blocksOf (excessStepOf e part) = (blocksOf part).image Φ := by
    rw [hstep_eq]; unfold blocksOf; rw [Finset.image_image]; rfl
  have hlt_prev : (blocksOf (excessStepOf e part)).card < (blocksOf part).card := by
    have hex : ∃ A ∈ blocksOf part, ∃ B ∈ blocksOf part, A ≠ B ∧ e A B := by
      by_contra hnone
      push Not at hnone
      exact hnm hnone
    obtain ⟨A, hA, B, hB, hAB, heAB⟩ := hex
    have hlinkAB : link e A B := Relation.ReflTransGen.single heAB
    have hlinkBA : link e B A := link_symm hsym hlinkAB
    have hΦAB : Φ A = Φ B := by
      ext x
      simp only [Φ, Finset.mem_biUnion]
      constructor <;> rintro ⟨C, hC, hxC⟩ <;> refine ⟨C, hC, ?_⟩
      · split_ifs at hxC with hac
        · have hbc : link e B C := Relation.ReflTransGen.trans hlinkBA hac
          rw [if_pos hbc]; exact hxC
        · exact absurd hxC (Finset.notMem_empty x)
      · split_ifs at hxC with hbc
        · have hac : link e A C := Relation.ReflTransGen.trans hlinkAB hbc
          rw [if_pos hac]; exact hxC
        · exact absurd hxC (Finset.notMem_empty x)
    have herase : ((blocksOf part).erase B).image Φ = (blocksOf part).image Φ := by
      ext X
      simp only [Finset.mem_image, Finset.mem_erase]
      constructor
      · rintro ⟨C, ⟨_, hC⟩, rfl⟩; exact ⟨C, hC, rfl⟩
      · rintro ⟨C, hC, rfl⟩
        by_cases hCB : C = B
        · subst hCB; exact ⟨A, ⟨hAB, hA⟩, hΦAB⟩
        · exact ⟨C, ⟨hCB, hC⟩, rfl⟩
    calc (blocksOf (excessStepOf e part)).card
        = ((blocksOf part).image Φ).card := by rw [hblks]
      _ = (((blocksOf part).erase B).image Φ).card := by rw [herase]
      _ ≤ ((blocksOf part).erase B).card := Finset.card_image_le
      _ < (blocksOf part).card := Finset.card_erase_lt_of_mem hB
  have hgt_one : 1 < (blocksOf (excessStepOf e part)).card := by
    have hex : ∃ A ∈ blocksOf part, ∃ B ∈ blocksOf part, ¬ link e A B := by
      by_contra hnone
      push Not at hnone
      exact hng ⟨h2, hnone⟩
    obtain ⟨A, hA, B, hB, hnotlink⟩ := hex
    have hΦne : Φ A ≠ Φ B := by
      intro heq
      obtain ⟨v, _, rfl⟩ := Finset.mem_image.mp hB
      have hvΦB : v ∈ Φ (part v) := by
        simp only [Φ, Finset.mem_biUnion]
        refine ⟨part v, Finset.mem_image_of_mem part (Finset.mem_univ v), ?_⟩
        have hrefl : link e (part v) (part v) := Relation.ReflTransGen.refl
        rw [if_pos hrefl]
        exact hP.1 v
      have hvΦA : v ∈ Φ A := heq.symm ▸ hvΦB
      simp only [Φ, Finset.mem_biUnion] at hvΦA
      obtain ⟨C, hC, hvC⟩ := hvΦA
      split_ifs at hvC with hAC
      · obtain ⟨w, _, rfl⟩ := Finset.mem_image.mp hC
        have hpw : part v = part w := hP.2 w v hvC
        exact hnotlink (hpw.symm ▸ hAC)
      · exact absurd hvC (Finset.notMem_empty v)
    rw [hblks, Finset.one_lt_card]
    exact ⟨Φ A, Finset.mem_image_of_mem Φ hA, Φ B, Finset.mem_image_of_mem Φ hB, hΦne⟩
  have hincr : acceptedIncrOf e part = 1 := by
    unfold acceptedIncrOf; rw [if_neg hnot]
  exact ⟨excessStepOf_isPartition hP hsym, hgt_one, hlt_prev, hincr⟩

private lemma excessStepOf_recovery_iff {V₀ Q : Type} [Fintype V₀] [DecidableEq V₀] [DecidableEq Q]
    {e : Finset V₀ → Finset V₀ → Prop} {part : V₀ → Finset V₀} (P : V₀ → Q)
    (hP : IsPartition part) (hsym : ∀ A B, e A B → e B A)
    (hsupp : ∀ A B, e A B → A ∈ blocksOf part ∧ B ∈ blocksOf part)
    (href : ∀ u v, part u = part v → P u = P v)
    (hstrict : ∃ u v, part u ≠ part v ∧ P u = P v)
    (hnontriv : ∃ u v, P u ≠ P v) :
    (excessStepOf e part = (fun u => Finset.univ.filter fun v => P v = P u) ∧
      acceptedIncrOf e part = 1) ↔
      ((∀ c : Q, ∀ S : Set {B : Finset V₀ // B ∈ blocksOf part},
          (∃ A ∈ S, ∀ u ∈ A.1, P u = c) → (∃ B ∉ S, ∀ u ∈ B.1, P u = c) →
            ∃ A ∈ S, ∃ B ∉ S, (∀ u ∈ A.1, P u = c) ∧ (∀ u ∈ B.1, P u = c) ∧ e A.1 B.1) ∧
       (∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, e A B → ∀ u ∈ A, ∀ v ∈ B, P u = P v)) := by
  classical
  let BType := {B : Finset V₀ // B ∈ blocksOf part}
  let e_blk : BType → BType → Prop := fun A B => e A.1 B.1
  let rep : BType → V₀ := fun A => Classical.choose (Finset.mem_image.mp A.2)
  have hrep : ∀ A : BType, part (rep A) = A.1 := fun A => (Classical.choose_spec (Finset.mem_image.mp A.2)).2
  let P_blk : BType → Q := fun A => P (rep A)
  have hP_const : ∀ (A : BType), ∀ u ∈ A.1, P u = P_blk A := by
    intro A u hu
    rw [← hrep A] at hu
    exact href u (rep A) (hP.2 (rep A) u hu)
  have hP_forall_iff : ∀ (A : BType) (c : Q), (∀ u ∈ A.1, P u = c) ↔ P_blk A = c := by
    intro A c
    constructor
    · intro h; exact h (rep A) (hrep A ▸ hP.1 (rep A))
    · intro h u hu; rw [hP_const A u hu, h]
  have hP_pair_iff : ∀ (A B : BType), (∀ u ∈ A.1, ∀ v ∈ B.1, P u = P v) ↔ P_blk A = P_blk B := by
    intro A B
    constructor
    · intro h; exact h (rep A) (hrep A ▸ hP.1 (rep A)) (rep B) (hrep B ▸ hP.1 (rep B))
    · intro h u hu v hv; rw [hP_const A u hu, hP_const B v hv, h]
  have hP_site : ∀ u : V₀, P_blk ⟨part u, Finset.mem_image_of_mem part (Finset.mem_univ u)⟩ = P u := by
    intro u
    exact (hP_const ⟨part u, Finset.mem_image_of_mem part (Finset.mem_univ u)⟩ u (hP.1 u)).symm
  have hrec_blk := exact_recovery_iff e_blk P_blk
  have hrhs_iff :
      ((∀ c : Q, ∀ S : Set BType,
          (∃ A ∈ S, ∀ u ∈ A.1, P u = c) → (∃ B ∉ S, ∀ u ∈ B.1, P u = c) →
            ∃ A ∈ S, ∃ B ∉ S, (∀ u ∈ A.1, P u = c) ∧ (∀ u ∈ B.1, P u = c) ∧ e A.1 B.1) ∧
       (∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, e A B → ∀ u ∈ A, ∀ v ∈ B, P u = P v)) ↔
      (∀ u v : V₀, link e (part u) (part v) ↔ P u = P v) := by
    have hcond_eq :
        ((∀ c : Q, ∀ S : Set BType,
            (∃ A ∈ S, ∀ u ∈ A.1, P u = c) → (∃ B ∉ S, ∀ u ∈ B.1, P u = c) →
              ∃ A ∈ S, ∃ B ∉ S, (∀ u ∈ A.1, P u = c) ∧ (∀ u ∈ B.1, P u = c) ∧ e A.1 B.1) ∧
         (∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, e A B → ∀ u ∈ A, ∀ v ∈ B, P u = P v)) ↔
        ((∀ c : Q, ∀ S : Set BType, (∃ A ∈ S, P_blk A = c) → (∃ B ∉ S, P_blk B = c) →
            ∃ A ∈ S, ∃ B ∉ S, P_blk A = c ∧ P_blk B = c ∧ e_blk A B) ∧
         (∀ A B : BType, e_blk A B → P_blk A = P_blk B)) := by
      refine and_congr ?_ ?_
      · constructor
        · intro h c S ⟨A, hAS, hPA⟩ ⟨B, hBS, hPB⟩
          obtain ⟨A', hA'S, B', hB'S, hPA', hPB', he'⟩ :=
            h c S ⟨A, hAS, (hP_forall_iff A c).mpr hPA⟩ ⟨B, hBS, (hP_forall_iff B c).mpr hPB⟩
          exact ⟨A', hA'S, B', hB'S, (hP_forall_iff A' c).mp hPA', (hP_forall_iff B' c).mp hPB', he'⟩
        · intro h c S ⟨A, hAS, hPA⟩ ⟨B, hBS, hPB⟩
          obtain ⟨A', hA'S, B', hB'S, hPA', hPB', he'⟩ :=
            h c S ⟨A, hAS, (hP_forall_iff A c).mp hPA⟩ ⟨B, hBS, (hP_forall_iff B c).mp hPB⟩
          exact ⟨A', hA'S, B', hB'S, (hP_forall_iff A' c).mpr hPA', (hP_forall_iff B' c).mpr hPB', he'⟩
      · constructor
        · intro h A B he; exact (hP_pair_iff A B).mp (h A.1 A.2 B.1 B.2 he)
        · intro h A hA B hB he; exact (hP_pair_iff ⟨A, hA⟩ ⟨B, hB⟩).mpr (h ⟨A, hA⟩ ⟨B, hB⟩ he)
    rw [hcond_eq, ← hrec_blk]
    constructor
    · intro h u v
      have h1 := h ⟨part u, Finset.mem_image_of_mem part (Finset.mem_univ u)⟩
        ⟨part v, Finset.mem_image_of_mem part (Finset.mem_univ v)⟩
      rw [link_blocks_iff hsupp, hP_site u, hP_site v] at h1
      exact h1
    · intro h A B
      rw [link_blocks_iff hsupp]
      have h1 := h (rep A) (rep B)
      rw [hrep A, hrep B] at h1
      exact h1
  rw [hrhs_iff]
  have hmem_Φ : ∀ u v : V₀,
      v ∈ ((blocksOf part).biUnion fun B => if link e (part u) B then B else ∅) ↔
        link e (part u) (part v) := by
    intro u v
    simp only [Finset.mem_biUnion]
    constructor
    · rintro ⟨B, hB, hvB⟩
      split_ifs at hvB with hl
      · obtain ⟨w, _, rfl⟩ := Finset.mem_image.mp hB
        rwa [hP.2 w v hvB]
      · exact absurd hvB (Finset.notMem_empty v)
    · intro hl
      refine ⟨part v, Finset.mem_image_of_mem part (Finset.mem_univ v), ?_⟩
      rw [if_pos hl]
      exact hP.1 v
  constructor
  · rintro ⟨hstep, hincr⟩ u v
    have hnot : ¬ (isGlobalHalt e part ∨ isNoMerge e part) := by
      intro hstop
      unfold acceptedIncrOf at hincr
      rw [if_pos hstop] at hincr
      exact Nat.zero_ne_one hincr
    have hv_iff : v ∈ excessStepOf e part u ↔ P v = P u := by
      rw [hstep]; simp
    unfold excessStepOf at hv_iff
    rw [if_neg hnot, hmem_Φ] at hv_iff
    exact hv_iff.trans eq_comm
  · intro hlink
    have hng : ¬ isGlobalHalt e part := by
      rintro ⟨_, hgl⟩
      obtain ⟨u, v, huv⟩ := hnontriv
      have h1 := hgl (part u) (Finset.mem_image_of_mem part (Finset.mem_univ u))
        (part v) (Finset.mem_image_of_mem part (Finset.mem_univ v))
      exact huv ((hlink u v).mp h1)
    have hnm : ¬ isNoMerge e part := by
      intro hnm_h
      obtain ⟨u, v, hne, hPeq⟩ := hstrict
      have h1 := (isNoMerge_link_iff hsupp).mp hnm_h
        (part u) (Finset.mem_image_of_mem part (Finset.mem_univ u))
        (part v) (Finset.mem_image_of_mem part (Finset.mem_univ v))
      exact hne (h1.mp ((hlink u v).mpr hPeq))
    have hnot : ¬ (isGlobalHalt e part ∨ isNoMerge e part) := not_or.mpr ⟨hng, hnm⟩
    have _ := hsym
    refine ⟨?_, ?_⟩
    · funext u
      unfold excessStepOf
      rw [if_neg hnot]
      ext v
      rw [hmem_Φ, Finset.mem_filter]
      simp only [Finset.mem_univ, true_and]
      exact (hlink u v).trans eq_comm
    · unfold acceptedIncrOf
      rw [if_neg hnot]

private lemma excessSeq_flat_abstain {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
    (elig : V₀ → V₀ → Prop) [DecidableRel elig] (c t : ℝ) :
    (∀ part : V₀ → Finset V₀, isNoMerge (excessEdge elig (fun _ _ => c) t part) part) ∧
    (∀ n : ℕ, excessSeq elig (fun _ _ => c) t n = (fun u => {u}) ∧
      acceptedDepth elig (fun _ _ => c) t n = 0) := by
  have hnm : ∀ part : V₀ → Finset V₀, isNoMerge (excessEdge elig (fun _ _ => c) t part) part := by
    intro part A _ B _ _ ⟨hmem, hlt, _⟩
    have hconst : ∀ p ∈ activeIfaces elig part, ifaceDens elig (fun _ _ => c) p.1 p.2 = c := by
      intro p hp
      have hne_c : (crossOpps elig p.1 p.2).Nonempty := (Finset.mem_filter.mp hp).2.2
      unfold ifaceDens
      rw [Finset.sum_const, nsmul_eq_mul, mul_div_cancel_left₀ _ (by exact_mod_cast hne_c.card_pos.ne')]
    have hne : (activeIfaces elig part).Nonempty := ⟨(A, B), hmem⟩
    have hlo : ifaceLo elig (fun _ _ => c) part = c := by
      unfold ifaceLo; rw [dif_pos hne]
      apply le_antisymm
      · rw [Finset.inf'_le_iff]; exact ⟨(A, B), hmem, (hconst (A, B) hmem).le⟩
      · rw [Finset.le_inf'_iff]; exact fun p hp => (hconst p hp).ge
    have hhi : ifaceHi elig (fun _ _ => c) part = c := by
      unfold ifaceHi; rw [dif_pos hne]
      apply le_antisymm
      · rw [Finset.sup'_le_iff]; exact fun p hp => (hconst p hp).le
      · rw [Finset.le_sup'_iff]; exact ⟨(A, B), hmem, (hconst (A, B) hmem).ge⟩
    linarith
  refine ⟨hnm, fun n => ?_⟩
  induction n with
  | zero => exact ⟨rfl, rfl⟩
  | succ n ih =>
    obtain ⟨hseq, hdep⟩ := ih
    constructor
    · simp only [excessSeq, excessStep, excessStepOf, hseq, if_pos (Or.inr (hnm _))]
    · simp only [acceptedDepth, acceptedIncrOf, hseq, hdep, if_pos (Or.inr (hnm _)), add_zero]

private def fin4Elig (i j : Fin 4) : Prop := i ≠ j
private instance : DecidableRel fin4Elig := fun i j => inferInstanceAs (Decidable (i ≠ j))
private def fin4Single (i : Fin 4) : Finset (Fin 4) := {i}

private lemma fin4_spanning_path_global_halt :
    let elig : Fin 4 → Fin 4 → Prop := fun i j => i ≠ j
    let single : Fin 4 → Finset (Fin 4) := fun i => {i}
    let K_path : Fin 4 → Fin 4 → ℝ := fun i j =>
      if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
         (i = 2 ∧ j = 3) ∨ (i = 3 ∧ j = 2) then 3 else 1
    ifaceLo elig K_path single = 1 ∧
    ifaceHi elig K_path single = 3 ∧
    keep 1 3 (1 / 2) 3 ∧ ¬ keep 1 3 (1 / 2) 1 ∧
    isGlobalHalt (excessEdge elig K_path (1 / 2) single) single ∧
    excessSeq elig K_path (1 / 2) 1 = single ∧
    acceptedDepth elig K_path (1 / 2) 1 = 0 := by
  dsimp only
  let K_path : Fin 4 → Fin 4 → ℝ := fun i j =>
    if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
       (i = 2 ∧ j = 3) ∨ (i = 3 ∧ j = 2) then 3 else 1
  have hact4 : ∀ A B : Finset (Fin 4),
      (A, B) ∈ activeIfaces fin4Elig fin4Single ↔ ∃ i j : Fin 4, A = {i} ∧ B = {j} ∧ i ≠ j := by
    intro A B
    simp only [activeIfaces, blocksOf, fin4Single, Finset.mem_filter, Finset.mem_product, Finset.mem_image,
      Finset.mem_univ, true_and]
    constructor
    · rintro ⟨⟨⟨i, rfl⟩, ⟨j, rfl⟩⟩, hne, _⟩
      exact ⟨i, j, rfl, rfl, fun h => hne (by rw [h])⟩
    · rintro ⟨i, j, rfl, rfl, hij⟩
      refine ⟨⟨⟨i, rfl⟩, ⟨j, rfl⟩⟩, fun h => hij (Finset.singleton_injective h), ⟨(i, j), ?_⟩⟩
      simp [crossOpps, fin4Elig, hij]
  have hdens4 : ∀ i j : Fin 4, i ≠ j → ifaceDens fin4Elig K_path {i} {j} = K_path i j := by
    intro i j hij
    unfold ifaceDens crossOpps
    have hf : (({i} : Finset (Fin 4)) ×ˢ ({j} : Finset (Fin 4))).filter (fun p => fin4Elig p.1 p.2) = {(i, j)} := by
      ext ⟨a, b⟩; simp [fin4Elig]; rintro rfl rfl; exact hij
    rw [hf]; simp
  have hm01 := (hact4 (fin4Single 0) (fin4Single 1)).mpr ⟨0, 1, rfl, rfl, by decide⟩
  have hm02 := (hact4 (fin4Single 0) (fin4Single 2)).mpr ⟨0, 2, rfl, rfl, by decide⟩
  have hne4 : (activeIfaces fin4Elig fin4Single).Nonempty := ⟨(fin4Single 0, fin4Single 1), hm01⟩
  have hval01 : ifaceDens fin4Elig K_path (fin4Single 0) (fin4Single 1) = 3 := by
    rw [show fin4Single 0 = {0} from rfl, show fin4Single 1 = {1} from rfl, hdens4 0 1 (by decide)]
    simp [K_path]
  have hval02 : ifaceDens fin4Elig K_path (fin4Single 0) (fin4Single 2) = 1 := by
    rw [show fin4Single 0 = {0} from rfl, show fin4Single 2 = {2} from rfl, hdens4 0 2 (by decide)]
    simp [K_path]
  have hlo4 : ifaceLo fin4Elig K_path fin4Single = 1 := by
    unfold ifaceLo; rw [dif_pos hne4]
    apply le_antisymm
    · rw [Finset.inf'_le_iff]
      exact ⟨(fin4Single 0, fin4Single 2), hm02, hval02.le⟩
    · rw [Finset.le_inf'_iff]
      intro p hp
      obtain ⟨i, j, hA, hB, hij⟩ := (hact4 p.1 p.2).mp hp
      rw [hA, hB, hdens4 i j hij]
      dsimp only [K_path]; split_ifs <;> norm_num
  have hhi4 : ifaceHi fin4Elig K_path fin4Single = 3 := by
    unfold ifaceHi; rw [dif_pos hne4]
    apply le_antisymm
    · rw [Finset.sup'_le_iff]
      intro p hp
      obtain ⟨i, j, hA, hB, hij⟩ := (hact4 p.1 p.2).mp hp
      rw [hA, hB, hdens4 i j hij]
      dsimp only [K_path]; split_ifs <;> norm_num
    · rw [Finset.le_sup'_iff]
      exact ⟨(fin4Single 0, fin4Single 1), hm01, hval01.ge⟩
  have hk3 : keep 1 3 (1 / 2) 3 := by unfold keep; norm_num
  have hnk1 : ¬ keep 1 3 (1 / 2) 1 := by unfold keep; norm_num
  have hedge : ∀ i j : Fin 4, i ≠ j → K_path i j = 3 →
      excessEdge fin4Elig K_path (1 / 2) fin4Single {i} {j} := by
    intro i j hij h3
    unfold excessEdge
    rw [hlo4, hhi4, hact4, hdens4 i j hij, h3]
    exact ⟨⟨i, j, rfl, rfl, hij⟩, hk3⟩
  have h01 : excessEdge fin4Elig K_path (1 / 2) fin4Single {0} {1} := hedge 0 1 (by decide) (by simp [K_path])
  have h10 : excessEdge fin4Elig K_path (1 / 2) fin4Single {1} {0} := hedge 1 0 (by decide) (by simp [K_path])
  have h12 : excessEdge fin4Elig K_path (1 / 2) fin4Single {1} {2} := hedge 1 2 (by decide) (by simp [K_path])
  have h21 : excessEdge fin4Elig K_path (1 / 2) fin4Single {2} {1} := hedge 2 1 (by decide) (by simp [K_path])
  have h23 : excessEdge fin4Elig K_path (1 / 2) fin4Single {2} {3} := hedge 2 3 (by decide) (by simp [K_path])
  have h32 : excessEdge fin4Elig K_path (1 / 2) fin4Single {3} {2} := hedge 3 2 (by decide) (by simp [K_path])
  have hconn : ∀ i j : Fin 4, link (excessEdge fin4Elig K_path (1 / 2) fin4Single) {i} {j} := by
    have hto0 : ∀ x : Fin 4, link (excessEdge fin4Elig K_path (1 / 2) fin4Single) {x} {0} := by
      intro x; fin_cases x
      · exact Relation.ReflTransGen.refl
      · exact Relation.ReflTransGen.single h10
      · exact Relation.ReflTransGen.head h21 (Relation.ReflTransGen.single h10)
      · exact Relation.ReflTransGen.head h32 (Relation.ReflTransGen.head h21 (Relation.ReflTransGen.single h10))
    have hfrom0 : ∀ y : Fin 4, link (excessEdge fin4Elig K_path (1 / 2) fin4Single) {0} {y} := by
      intro y; fin_cases y
      · exact Relation.ReflTransGen.refl
      · exact Relation.ReflTransGen.single h01
      · exact Relation.ReflTransGen.head h01 (Relation.ReflTransGen.single h12)
      · exact Relation.ReflTransGen.head h01 (Relation.ReflTransGen.head h12 (Relation.ReflTransGen.single h23))
    intro i j
    exact Relation.ReflTransGen.trans (hto0 i) (hfrom0 j)
  have hcard4 : (blocksOf fin4Single).card = 4 := by decide
  have hhalt : isGlobalHalt (excessEdge fin4Elig K_path (1 / 2) fin4Single) fin4Single := by
    refine ⟨by omega, ?_⟩
    intro A hA B hB
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hA
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hB
    exact hconn i j
  have hseq1 : excessSeq fin4Elig K_path (1 / 2) 1 = fin4Single := by
    change excessStepOf (excessEdge fin4Elig K_path (1 / 2) fin4Single) fin4Single = fin4Single
    unfold excessStepOf; classical rw [if_pos (Or.inl hhalt)]
  have hdep1 : acceptedDepth fin4Elig K_path (1 / 2) 1 = 0 := by
    change 0 + acceptedIncrOf (excessEdge fin4Elig K_path (1 / 2) fin4Single) fin4Single = 0
    unfold acceptedIncrOf; classical rw [if_pos (Or.inl hhalt)]
  exact ⟨hlo4, hhi4, hk3, hnk1, hhalt, hseq1, hdep1⟩

/-- **Target II (`living_threshold_connectivity_and_excess_separation`, §4.2, `.mathematics`):**
Establishes the native threshold-connectivity cut obstruction, partition-preserving affine-invariant
anisotropic excess separation across arbitrary quotient sequences, perturbation-margin robustness,
exact single-step quotient recovery connected directly to `excessStepOf`/`acceptedIncrOf`, the
concrete 8-site living `Spine.clr` witness (`8 → 4 → 2` at both `t = 0` and `t = 1`), and the
negative 4-site spanning-path global-halt boundary refuting universal collapse prevention by centering:
1. **Native Connectivity, Quotient Edges & Cut Obstruction (`cutSpec`, `nativeQuotEdge`):** Exact
   cut-crossing equivalence for symmetric finite graphs; no-merge characterization (`link ↔ eq` iff
   no distinct edge passes); spanning-subgraph sufficiency; `nativeQuotEdge` symmetry & support and
   exact `isGlobalHalt` cut-crossing & `isNoMerge` equivalences on `blocksOf part`; uniform-bulk
   dominance (`K_iso - ε ≥ τ` forces global connectivity); and a 4-site spanning-path witness
   globally connected at `τ = 3/4` while its scalar edge mean is `1/2 < 3/4`.
2. **Affine-Invariant Anisotropic Excess Criterion (`keep`, `affineSpec`, `IsPartition`) & Quotient
   Recovery:** Positive affine invariance of `keep` and `ifaceMean`-centered anisotropic excess
   equivalence on `excessEdge`; exact invariance of `excessSeq` and `acceptedDepth` under microscopic
   `K ↦ u * K + v` (`u > 0`); `IsPartition` preservation (nonempty, pairwise-disjoint covering blocks)
   and strict non-global coarsening (`1 < card_next < card_prev`, `acceptedIncrOf = 1`) on symmetric
   graphs; `> 2ε` perturbation-margin robustness (`0 ≤ t ≤ 1`); and exact iff fiber recovery both
   abstractly and directly for `excessStepOf e part = partP ∧ acceptedIncrOf e part = 1`.
3. **Concrete 8-Site Living `Spine.clr` Witness (`V₈ = Fin 2 × Fin 2 × Fin 2`, `η = 1/100, r = 2`):**
   Under common nonzero circular rotation (`ω ≠ 0`, unit states, identity transport, direct
   `RecursiveCoherenceBridge.gaugeAlign = 1` on every `BondGraph 8 m`, constant squared speed
   `ω² > 0`) and one explicit aligned Euler step of `Spine.clr`: every bond moves strictly downward
   by at most `0.06` and stays positive; raw threshold `0.6` triggers global connectivity at BOTH
   times; whereas excess fraction `1/2` (without using planted labels) produces the exact `8 → 4 → 2`
   hierarchy and stops with accepted depth `2` at BOTH `t = 0` and `t = 1`.
4. **Honest Negative Boundary Witnesses:** Four-site spanning path of `3`s (other edges `1`) proves
   actual `ifaceLo = 1`, `ifaceHi = 3`, `isGlobalHalt`, `excessSeq ... 1 = singletons`, and
   `acceptedDepth ... 1 = 0` under midpoint excess (`t = 1/2`); and flat graphs (`K ≡ c`) trigger
   `isNoMerge` and abstain (`excessSeq ... n = singletons`, `acceptedDepth ... n = 0`) for all `n`. -/
theorem living_threshold_connectivity_and_excess_separation :
    -- (1) cutSpec, nativeQuotEdge, quotient halt/no-merge equivalences, uniform-bulk dominance, & scalar-mean refutation
    ((∀ {V : Type} [Fintype V] (e : V → V → Prop),
        cutSpec e ∧
        ((∀ i j, link e i j ↔ i = j) ↔ ∀ i j, i ≠ j → ¬ e i j) ∧
        (∀ T : V → V → Prop, (∀ i j, T i j → e i j) → (∀ i j, link T i j) → ∀ i j, link e i j)) ∧
     (∀ {V₀ : Type} [Fintype V₀] [DecidableEq V₀] (part : V₀ → Finset V₀)
        (e : Finset V₀ → Finset V₀ → Prop),
        (∀ A B, e A B → e B A) →
        (∀ A B, e A B → A ∈ blocksOf part ∧ B ∈ blocksOf part) →
        (isGlobalHalt e part ↔
          2 ≤ (blocksOf part).card ∧
          ∀ S : Set {B : Finset V₀ // B ∈ blocksOf part}, S.Nonempty → Sᶜ.Nonempty →
            ∃ A ∈ S, ∃ B ∉ S, e A.1 B.1) ∧
        (isNoMerge e part ↔ ∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, link e A B ↔ A = B)) ∧
     (∀ {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
        (elig : V₀ → V₀ → Prop) [DecidableRel elig]
        (cosOk : Finset V₀ → Finset V₀ → Prop) (aff : Finset V₀ → Finset V₀ → ℝ) (τ : ℝ)
        (part : V₀ → Finset V₀),
        (∀ u v, elig u v → elig v u) → (∀ A B, cosOk A B → cosOk B A) → (∀ A B, aff A B = aff B A) →
        ∀ A B, nativeQuotEdge elig cosOk aff τ part A B →
          nativeQuotEdge elig cosOk aff τ part B A ∧ A ∈ blocksOf part ∧ B ∈ blocksOf part) ∧
     (∀ {V : Type} [Fintype V] (K D : V → V → ℝ) (K_iso ε τ : ℝ),
        (∀ i j, i ≠ j → K i j = K_iso + D i j ∧ |D i j| ≤ ε) → τ ≤ K_iso - ε →
        ∀ i j, link (fun a b => a ≠ b ∧ τ ≤ K a b) i j) ∧
     (let K_mean : Fin 4 → Fin 4 → ℝ := fun i j =>
        if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
           (i = 2 ∧ j = 3) ∨ (i = 3 ∧ j = 2) then 1 else 0
      (∀ i j : Fin 4, link (fun a b => a ≠ b ∧ (3 / 4 : ℝ) ≤ K_mean a b) i j) ∧
      (∑ p ∈ strictPairs 4, K_mean p.1 p.2) / ((strictPairs 4).card : ℝ) = 1 / 2 ∧
      ((1 / 2 : ℝ) < 3 / 4))) ∧
    -- (2) affineSpec, ifaceMean excess equivalence, partition invariance & strict coarsening, > 2ε robustness, & exact quotient recovery
    ((∀ lo hi t x u v K_iso : ℝ,
        affineSpec lo hi t x u v ∧
        (keep lo hi t x ↔ lo < hi ∧ (lo - K_iso) + t * (hi - lo) < x - K_iso) ∧
        (hi ≤ lo → ¬ keep lo hi t x)) ∧
     (∀ {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
        (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t : ℝ)
        (part : V₀ → Finset V₀) (A B : Finset V₀),
        excessEdge elig K t part A B ↔
          (A, B) ∈ activeIfaces elig part ∧
          ifaceLo elig K part < ifaceHi elig K part ∧
          (ifaceLo elig K part - ifaceMean elig K part) +
            t * (ifaceHi elig K part - ifaceLo elig K part) <
            ifaceDens elig K A B - ifaceMean elig K part) ∧
     (∀ {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
        (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t u v : ℝ),
        0 < u → ∀ n : ℕ,
          excessSeq elig (fun i j => u * K i j + v) t n = excessSeq elig K t n ∧
          acceptedDepth elig (fun i j => u * K i j + v) t n = acceptedDepth elig K t n) ∧
     (∀ {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
        (elig : V₀ → V₀ → Prop) [DecidableRel elig] (K : V₀ → V₀ → ℝ) (t : ℝ),
        (∀ a b, elig a b → elig b a) → (∀ a b, K a b = K b a) →
        ∀ n : ℕ,
          let part := excessSeq elig K t n
          IsPartition part ∧
          (∀ B ∈ blocksOf part, B.Nonempty) ∧
          (∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, A ≠ B → Disjoint A B) ∧
          (blocksOf part).biUnion id = Finset.univ) ∧
     (∀ {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
        (part : V₀ → Finset V₀) (e : Finset V₀ → Finset V₀ → Prop),
        IsPartition part → 2 ≤ (blocksOf part).card →
        (∀ A B, e A B → e B A) → ¬ isGlobalHalt e part → ¬ isNoMerge e part →
        IsPartition (excessStepOf e part) ∧
        1 < (blocksOf (excessStepOf e part)).card ∧
        (blocksOf (excessStepOf e part)).card < (blocksOf part).card ∧
        acceptedIncrOf e part = 1) ∧
     (∀ {ι : Type} (s : Finset ι) (hs : s.Nonempty) (x x' : ι → ℝ) (t ε : ℝ),
        0 ≤ t → t ≤ 1 → (∀ e ∈ s, |x' e - x e| ≤ ε) →
        s.inf' hs x < s.sup' hs x → s.inf' hs x' < s.sup' hs x' →
        ∀ e ∈ s, 2 * ε < |x e - (s.inf' hs x + t * (s.sup' hs x - s.inf' hs x))| →
          (keep (s.inf' hs x') (s.sup' hs x') t (x' e) ↔ keep (s.inf' hs x) (s.sup' hs x) t (x e))) ∧
     (∀ {V Q : Type} [Fintype V] (e : V → V → Prop) (P : V → Q),
        (∀ i j, e i j → e j i) →
        ((∀ i j, link e i j ↔ P i = P j) ↔
          ((∀ c : Q, ∀ S : Set V, (∃ i ∈ S, P i = c) → (∃ j ∉ S, P j = c) →
              ∃ i ∈ S, ∃ j ∉ S, P i = c ∧ P j = c ∧ e i j) ∧
           (∀ i j, e i j → P i = P j)))) ∧
     (∀ {V₀ Q : Type} [Fintype V₀] [DecidableEq V₀] [DecidableEq Q]
        (part : V₀ → Finset V₀) (e : Finset V₀ → Finset V₀ → Prop) (P : V₀ → Q),
        IsPartition part → (∀ A B, e A B → e B A) →
        (∀ A B, e A B → A ∈ blocksOf part ∧ B ∈ blocksOf part) →
        (∀ u v, part u = part v → P u = P v) →
        (∃ u v, part u ≠ part v ∧ P u = P v) →
        (∃ u v, P u ≠ P v) →
        ((excessStepOf e part = (fun u => Finset.univ.filter fun v => P v = P u) ∧
          acceptedIncrOf e part = 1) ↔
          ((∀ c : Q, ∀ S : Set {B : Finset V₀ // B ∈ blocksOf part},
              (∃ A ∈ S, ∀ u ∈ A.1, P u = c) → (∃ B ∉ S, ∀ u ∈ B.1, P u = c) →
                ∃ A ∈ S, ∃ B ∉ S, (∀ u ∈ A.1, P u = c) ∧ (∀ u ∈ B.1, P u = c) ∧ e A.1 B.1) ∧
           (∀ A ∈ blocksOf part, ∀ B ∈ blocksOf part, e A B → ∀ u ∈ A, ∀ v ∈ B, P u = P v))))) ∧
    -- (3) Concrete 8-site living Spine.clr witness (common rotation + gaugeAlign = 1 + Euler step: raw 0.6 collapses, excess 1/2 gives 8 → 4 → 2 at both times)
    ((∀ (ω t : ℝ),
        (∀ u v : V8,
          vecNormSq (livingAlignedSpin ω t u) = 1 ∧
          dotProduct (livingAlignedSpin ω t u) (livingAlignedSpin ω t v) = 1 ∧
          HasDerivAt (fun τ => livingAlignedSpin ω τ u)
            (![-ω * Real.sin (ω * t), ω * Real.cos (ω * t), 0]) t ∧
          vecNormSq (![-ω * Real.sin (ω * t), ω * Real.cos (ω * t), 0]) = ω ^ 2) ∧
        (∀ (e : Fin 8 ≃ V8) {m : ℕ} (g : Foundation.Rung0.JointCoherenceAscent.BondGraph 8 m) (b : Fin m),
          gaugeAlign g (fun _ => (1 : Matrix (Fin 3) (Fin 3) ℝ))
            (fun i => livingAlignedSpin ω t (e i)) b = 1)) ∧
     (∀ u v : V8, u ≠ v →
        livingK1 u v < livingK0 u v ∧ 0 < livingK1 u v ∧ livingK0 u v - livingK1 u v < 6 / 100) ∧
     (let elig : V8 → V8 → Prop := fun u v => u ≠ v
      let pairBlk : V8 → Finset V8 := fun u => Finset.univ.filter fun v => v.1 = u.1 ∧ v.2.1 = u.2.1
      let quartBlk : V8 → Finset V8 := fun u => Finset.univ.filter fun v => v.1 = u.1
      (∀ u v : V8, link (fun a b => a ≠ b ∧ (3 / 5 : ℝ) ≤ livingK0 a b) u v) ∧
      (∀ u v : V8, link (fun a b => a ≠ b ∧ (3 / 5 : ℝ) ≤ livingK1 a b) u v) ∧
      (blocksOf (excessSeq elig livingK0 (1 / 2) 0)).card = 8 ∧
      excessSeq elig livingK0 (1 / 2) 1 = pairBlk ∧
      (blocksOf (excessSeq elig livingK0 (1 / 2) 1)).card = 4 ∧
      excessSeq elig livingK0 (1 / 2) 2 = quartBlk ∧
      (blocksOf (excessSeq elig livingK0 (1 / 2) 2)).card = 2 ∧
      excessSeq elig livingK0 (1 / 2) 3 = quartBlk ∧
      acceptedDepth elig livingK0 (1 / 2) 3 = 2 ∧
      excessSeq elig livingK1 (1 / 2) 1 = pairBlk ∧
      (blocksOf (excessSeq elig livingK1 (1 / 2) 1)).card = 4 ∧
      excessSeq elig livingK1 (1 / 2) 2 = quartBlk ∧
      (blocksOf (excessSeq elig livingK1 (1 / 2) 2)).card = 2 ∧
      excessSeq elig livingK1 (1 / 2) 3 = quartBlk ∧
      acceptedDepth elig livingK1 (1 / 2) 3 = 2)) ∧
    -- (4) Negative boundary witnesses: 4-site spanning path triggers actual isGlobalHalt & depth 0; flat graphs abstain for all n
    ((let elig : Fin 4 → Fin 4 → Prop := fun i j => i ≠ j
      let single : Fin 4 → Finset (Fin 4) := fun i => {i}
      let K_path : Fin 4 → Fin 4 → ℝ := fun i j =>
        if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
           (i = 2 ∧ j = 3) ∨ (i = 3 ∧ j = 2) then 3 else 1
      ifaceLo elig K_path single = 1 ∧
      ifaceHi elig K_path single = 3 ∧
      keep 1 3 (1 / 2) 3 ∧ ¬ keep 1 3 (1 / 2) 1 ∧
      isGlobalHalt (excessEdge elig K_path (1 / 2) single) single ∧
      excessSeq elig K_path (1 / 2) 1 = single ∧
      acceptedDepth elig K_path (1 / 2) 1 = 0) ∧
     ((∀ (c t : ℝ), ¬ keep c c t c) ∧
      (∀ {V₀ : Type} [Fintype V₀] [DecidableEq V₀]
        (elig : V₀ → V₀ → Prop) [DecidableRel elig] (c t : ℝ),
        (∀ part : V₀ → Finset V₀, isNoMerge (excessEdge elig (fun _ _ => c) t part) part) ∧
        (∀ n : ℕ, excessSeq elig (fun _ _ => c) t n = (fun u => {u}) ∧
          acceptedDepth elig (fun _ _ => c) t n = 0)))) := by
  refine ⟨⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_⟩⟩
  · -- (1a) cutSpec, no-merge, spanning-subgraph sufficiency
    intro V _ e
    refine ⟨cutSpec_holds e, no_merge_iff e, fun T hTe hT i j => ?_⟩
    exact Relation.ReflTransGen.mono hTe (hT i j)
  · -- (1b) Exact isGlobalHalt cut-crossing & isNoMerge equivalences on blocksOf part
    intro V₀ _ _ part e hsym hsupp
    exact ⟨isGlobalHalt_cut_iff hsym hsupp, isNoMerge_link_iff hsupp⟩
  · -- (1c) nativeQuotEdge symmetry & support
    intro V₀ _ _ elig _ cosOk aff τ part helig hcos haff A B h
    have hs := nativeQuotEdge_supp elig cosOk aff τ part h
    exact ⟨nativeQuotEdge_symm elig cosOk aff τ helig hcos haff part h, hs.1, hs.2⟩
  · -- (1d) Uniform-bulk dominance
    intro V _ K D K_iso ε τ hKD hτ i j
    by_cases hij : i = j
    · rw [hij]; exact Relation.ReflTransGen.refl
    · obtain ⟨heq, hbd⟩ := hKD i j hij
      have hlow : -ε ≤ D i j := (abs_le.mp hbd).1
      exact Relation.ReflTransGen.single ⟨hij, by linarith⟩
  · -- (1e) 4-site spanning path scalar-mean refutation
    dsimp only
    let K_mean : Fin 4 → Fin 4 → ℝ := fun i j =>
      if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
         (i = 2 ∧ j = 3) ∨ (i = 3 ∧ j = 2) then 1 else 0
    let e_m : Fin 4 → Fin 4 → Prop := fun a b => a ≠ b ∧ (3 / 4 : ℝ) ≤ K_mean a b
    have h01 : e_m 0 1 := ⟨by decide, by simp [K_mean]; norm_num⟩
    have h10 : e_m 1 0 := ⟨by decide, by simp [K_mean]; norm_num⟩
    have h12 : e_m 1 2 := ⟨by decide, by simp [K_mean]; norm_num⟩
    have h21 : e_m 2 1 := ⟨by decide, by simp [K_mean]; norm_num⟩
    have h23 : e_m 2 3 := ⟨by decide, by simp [K_mean]; norm_num⟩
    have h32 : e_m 3 2 := ⟨by decide, by simp [K_mean]; norm_num⟩
    have hconn : ∀ i j : Fin 4, link e_m i j := by
      have hto0 : ∀ i : Fin 4, link e_m i 0 := by
        intro i; fin_cases i
        · exact Relation.ReflTransGen.refl
        · exact Relation.ReflTransGen.single h10
        · exact Relation.ReflTransGen.head h21 (Relation.ReflTransGen.single h10)
        · exact Relation.ReflTransGen.head h32 (Relation.ReflTransGen.head h21 (Relation.ReflTransGen.single h10))
      have hfrom0 : ∀ j : Fin 4, link e_m 0 j := by
        intro j; fin_cases j
        · exact Relation.ReflTransGen.refl
        · exact Relation.ReflTransGen.single h01
        · exact Relation.ReflTransGen.head h01 (Relation.ReflTransGen.single h12)
        · exact Relation.ReflTransGen.head h01 (Relation.ReflTransGen.head h12 (Relation.ReflTransGen.single h23))
      intro i j
      exact Relation.ReflTransGen.trans (hto0 i) (hfrom0 j)
    have hsp4 : strictPairs 4 = {(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)} := by decide
    have hcard4 : (strictPairs 4).card = 6 := by decide
    refine ⟨hconn, ?_, by norm_num⟩
    rw [hcard4, hsp4]
    have hsum : ∑ p ∈ ({(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)} : Finset (Fin 4 × Fin 4)),
        K_mean p.1 p.2 = 3 := by
      rw [Finset.sum_insert (by decide), Finset.sum_insert (by decide), Finset.sum_insert (by decide),
        Finset.sum_insert (by decide), Finset.sum_insert (by decide), Finset.sum_singleton]
      simp [K_mean]
      norm_num
    rw [hsum]; norm_num
  · -- (2a) affineSpec & anisotropic excess equivalence
    intro lo hi t x u v K_iso
    refine ⟨affineSpec_holds lo hi t x u v, ?_, fun hle ⟨hlt, _⟩ => by linarith⟩
    unfold keep
    constructor <;> rintro ⟨h1, h2⟩ <;> exact ⟨h1, by linarith⟩
  · -- (2b) ifaceMean-centered anisotropic excess equivalence directly on excessEdge
    intro V₀ _ _ elig _ K t part A B
    unfold excessEdge keep
    constructor <;> rintro ⟨h1, h2, h3⟩ <;> exact ⟨h1, h2, by linarith⟩
  · -- (2c) Full partition-sequence affine invariance
    intro V₀ _ _ elig _ K t u v hu n
    exact excessSeq_affine elig K t u v hu n
  · -- (2d) Symmetric excessSeq preserves IsPartition (nonempty, pairwise-disjoint covering blocks)
    intro V₀ _ _ elig _ K t helig hK n
    have hP := excessSeq_isPartition elig K t helig hK n
    have hprops := isPartition_props hP
    exact ⟨hP, hprops.1, hprops.2.1, hprops.2.2⟩
  · -- (2e) Strict non-global coarsening under excessStepOf
    intro V₀ _ _ part e hP h2 hsym hng hnm
    exact excessStepOf_strict_coarsen hP h2 hsym hng hnm
  · -- (2f) Perturbation-margin robustness (> 2ε)
    intro ι s hs x x' t ε ht0 ht1 hpert hsp hsp'
    exact keep_perturbation_robust s hs x x' t ε ht0 ht1 hpert hsp hsp'
  · -- (2g) Exact abstract graph recovery iff
    intro V Q _ e P _hsym
    exact exact_recovery_iff e P
  · -- (2h) Exact single-step quotient recovery iff on excessStepOf & acceptedIncrOf
    intro V₀ Q _ _ _ part e P hP hsym hsupp href hstrict hnontriv
    exact excessStepOf_recovery_iff P hP hsym hsupp href hstrict hnontriv
  · -- (3a) Common nonzero-speed aligned circular motion on V₈ & direct gaugeAlign = 1
    intro ω t
    have hcs := Real.cos_sq_add_sin_sq (ω * t)
    have hdot : ∀ u v : V8, dotProduct (livingAlignedSpin ω t u) (livingAlignedSpin ω t v) = 1 := by
      intro u v; simp [livingAlignedSpin, dotProduct, Fin.sum_univ_three]; nlinarith
    refine ⟨fun u v => ⟨?_, hdot u v, ?_, ?_⟩, fun e m g b => ?_⟩
    · simp [livingAlignedSpin, vecNormSq, dotProduct, Fin.sum_univ_three]; nlinarith
    · rw [hasDerivAt_pi]
      intro a
      fin_cases a
      · show HasDerivAt (fun τ => Real.cos (ω * τ)) (-ω * Real.sin (ω * t)) t
        convert (Real.hasDerivAt_cos (ω * t)).comp t ((hasDerivAt_id t).const_mul ω) using 1
        ring
      · show HasDerivAt (fun τ => Real.sin (ω * τ)) (ω * Real.cos (ω * t)) t
        convert (Real.hasDerivAt_sin (ω * t)).comp t ((hasDerivAt_id t).const_mul ω) using 1
        ring
      · show HasDerivAt (fun _ => (0 : ℝ)) 0 t
        exact hasDerivAt_const t (0 : ℝ)
    · simp [vecNormSq, dotProduct, Fin.sum_univ_three]
      nlinarith
    · unfold gaugeAlign
      rw [Matrix.one_mulVec]
      exact hdot (e (g.src b)) (e (g.dst b))
  · -- (3b) Living Spine.clr strict downward motion by at most 0.06 & positivity
    intro u v huv
    have hb := livingK1_bounds
    refine ⟨(hb.1 u v huv).1, (hb.1 u v huv).2, ?_⟩
    by_cases h1 : u.1 = v.1
    · by_cases h2 : u.2.1 = v.2.1
      · have hK0 : livingK0 u v = 6 := by unfold livingK0; rw [if_neg huv, if_pos ⟨h1, h2⟩]
        linarith [(hb.2.1 u v huv ⟨h1, h2⟩).1]
      · have hK0 : livingK0 u v = 3 := by unfold livingK0; rw [if_neg huv, if_neg (fun h => h2 h.2), if_pos h1]
        linarith [(hb.2.2.1 u v h1 h2).1]
    · have hK0 : livingK0 u v = 1 := by unfold livingK0; rw [if_neg huv, if_neg (fun h => h1 h.1), if_neg h1]
      linarith [(hb.2.2.2 u v h1).1]
  · -- (3c) Raw 0.6 collapses globally while excess 1/2 yields exact 8 → 4 → 2 at both times
    exact living8_excess_witness
  · -- (4a) Negative 4-site spanning-path witness (actual ifaceLo, ifaceHi, isGlobalHalt, excessSeq, acceptedDepth)
    exact fin4_spanning_path_global_halt
  · -- (4b) Flat graph abstains (¬ keep c c t c, isNoMerge, excessSeq = singletons, acceptedDepth = 0 for all n)
    refine ⟨fun c t ⟨hlt, _⟩ => lt_irrefl c hlt, fun elig _ c t => excessSeq_flat_abstain elig c t⟩

end Target2

/-! ## Section 3 — Private Helpers & Target III (`centered_eligibility_survival_and_selective_arbitration`) -/

section Target3

private lemma avg_live_formula {ι : Type} [Fintype ι] (w a : ι → ℝ) (η r θ k : ℝ)
    (h1 : avg w (fun _ => 1) = 1) :
    avg w (fun i => live η r θ k (a i)) =
      k + Spine.clr η r⁻¹ θ k +
        η * (avg w a * Foundation.Bessel.R0 k - avg w (fun i => |a i|) * (2 / r) * k) := by
  have heq : avg w (fun i => live η r θ k (a i)) =
      (k + Spine.clr η r⁻¹ θ k) * avg w (fun _ => 1) +
        η * (avg w a * Foundation.Bessel.R0 k - avg w (fun i => |a i|) * (2 / r) * k) := by
    unfold live avg
    rw [Finset.mul_sum, Finset.sum_mul, Finset.sum_mul, Finset.sum_mul,
      ← Finset.sum_sub_distrib, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    ring
  rw [heq, h1, mul_one]

private lemma centeredSpec_holds {ι : Type} [Fintype ι] (w a : ι → ℝ) (η r θ k : ℝ) :
    centeredSpec w a η r θ k := by
  intro h1 h0
  rw [avg_live_formula w a η r θ k h1, h0, zero_mul, zero_sub]
  ring

private lemma negative_streak_step (η r k : ℝ) :
    live η r 0 k (-1) = (1 - 4 * η / r) * k := by
  unfold live Spine.clr
  rw [Real.cos_zero, mul_one, abs_neg, abs_one]
  ring

private lemma stochTraj_band_invariant {Ξ : Type} (f : ℝ → ℝ) (ξ : ℝ → Ξ → ℝ)
    (k_star b q : ℝ) (hb : 0 < b) (hbk : b < k_star) (hq0 : 0 ≤ q) (hq1 : q < 1)
    (hcontr : ∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → |f k - k_star| ≤ q * |k - k_star|)
    (hnoise : ∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → ∀ s, |ξ k s| ≤ (1 - q) * b)
    (k₀ : ℝ) (hk₀ : k₀ ∈ Set.Icc (k_star - b) (k_star + b)) :
    ∀ (n : ℕ) (seq : Fin n → Ξ),
      let kn := stochTraj (fun k s => f k + ξ k s) k₀ n seq
      kn ∈ Set.Icc (k_star - b) (k_star + b) ∧ 0 < kn := by
  intro n
  induction n with
  | zero =>
    intro seq
    dsimp only [stochTraj]
    exact ⟨hk₀, by linarith [hk₀.1]⟩
  | succ n ih =>
    intro seq
    dsimp only [stochTraj]
    set k_prev := stochTraj (fun k s => f k + ξ k s) k₀ n (fun j => seq j.castSucc)
    have hprev : k_prev ∈ Set.Icc (k_star - b) (k_star + b) := (ih (fun j => seq j.castSucc)).1
    have hpb : |k_prev - k_star| ≤ b := abs_le.mpr ⟨by linarith [hprev.1], by linarith [hprev.2]⟩
    have hf := hcontr k_prev hprev
    have hξ := hnoise k_prev hprev (seq (Fin.last n))
    have htot : |(f k_prev + ξ k_prev (seq (Fin.last n))) - k_star| ≤ b := by
      calc |(f k_prev + ξ k_prev (seq (Fin.last n))) - k_star|
          = |(f k_prev - k_star) + ξ k_prev (seq (Fin.last n))| := by ring_nf
        _ ≤ |f k_prev - k_star| + |ξ k_prev (seq (Fin.last n))| := abs_add_le _ _
        _ ≤ q * |k_prev - k_star| + (1 - q) * b := add_le_add hf hξ
        _ ≤ q * b + (1 - q) * b := by nlinarith
        _ = b := by ring
    have hmem : f k_prev + ξ k_prev (seq (Fin.last n)) ∈ Set.Icc (k_star - b) (k_star + b) := by
      have hab := abs_le.mp htot
      exact ⟨by linarith, by linarith⟩
    have _ := hb
    have _ := hq1
    exact ⟨hmem, by linarith [hmem.1]⟩

private lemma prod_fin_snoc_sum {Ω₀ Ξ : Type} [Fintype Ω₀] [Fintype Ξ]
    (n : ℕ) (F : Ω₀ × (Fin (n + 1) → Ξ) → ℝ) :
    ∑ p : Ω₀ × (Fin (n + 1) → Ξ), F p =
      ∑ p : Ω₀ × (Fin n → Ξ), ∑ s : Ξ, F (p.1, Fin.snoc p.2 s) := by
  let e : (Ω₀ × (Fin n → Ξ)) × Ξ ≃ Ω₀ × (Fin (n + 1) → Ξ) :=
    { toFun := fun q => (q.1.1, Fin.snoc q.1.2 q.2)
      invFun := fun p => ((p.1, fun j => p.2 j.castSucc), p.2 (Fin.last n))
      left_inv := fun ⟨⟨ω, seq⟩, s⟩ => by
        ext
        · rfl
        · simp [Fin.snoc_castSucc]
        · simp [Fin.snoc_last]
      right_inv := fun ⟨ω, seq⟩ => by
        ext
        · rfl
        · rename_i i
          refine Fin.lastCases ?_ ?_ i
          · simp [Fin.snoc_last]
          · intro j; simp [Fin.snoc_castSucc] }
  rw [← Equiv.sum_comp e, Fintype.sum_prod_type]
  rfl

private lemma trajWeight_sum_one {Ω₀ Ξ : Type} [Fintype Ω₀] [Fintype Ξ]
    (w₀ : Ω₀ → ℝ) (ν : Ξ → ℝ) (hw₀ : avg w₀ (fun _ => 1) = 1) (hν : avg ν (fun _ => 1) = 1) :
    ∀ n : ℕ, ∑ p : Ω₀ × (Fin n → Ξ), trajWeight w₀ ν n p = 1 := by
  intro n
  induction n with
  | zero =>
    unfold trajWeight
    have hfin0 : Fintype.card (Fin 0 → Ξ) = 1 := by simp
    rw [Fintype.sum_prod_type]
    simp only [Finset.univ_eq_empty, Finset.prod_empty, mul_one, Finset.sum_const,
      Finset.card_univ, hfin0, one_smul]
    simpa [avg] using hw₀
  | succ n ih =>
    rw [prod_fin_snoc_sum]
    have hsplit : ∀ p : Ω₀ × (Fin n → Ξ), ∀ s : Ξ,
        trajWeight w₀ ν (n + 1) (p.1, Fin.snoc p.2 s) = trajWeight w₀ ν n p * ν s := by
      intro p s
      unfold trajWeight
      rw [Fin.prod_univ_castSucc]
      simp only [Fin.snoc_castSucc, Fin.snoc_last, mul_assoc]
    simp_rw [hsplit, ← Finset.mul_sum]
    have hν1 : ∑ s : Ξ, ν s = 1 := by simpa [avg] using hν
    simp_rw [hν1, mul_one]
    exact ih

private lemma trajWeight_nonneg {Ω₀ Ξ : Type} [Fintype Ω₀] [Fintype Ξ]
    (w₀ : Ω₀ → ℝ) (ν : Ξ → ℝ) (hw₀ : ∀ ω, 0 ≤ w₀ ω) (hν : ∀ s, 0 ≤ ν s)
    (n : ℕ) (p : Ω₀ × (Fin n → Ξ)) : 0 ≤ trajWeight w₀ ν n p :=
  mul_nonneg (hw₀ p.1) (Finset.prod_nonneg fun j _ => hν (p.2 j))

private lemma stochTraj_second_moment_bound {Ω₀ Ξ : Type} [Fintype Ω₀] [Fintype Ξ]
    (w₀ : Ω₀ → ℝ) (k₀ : Ω₀ → ℝ) (ν : Ξ → ℝ) (f : ℝ → ℝ) (ξ : ℝ → Ξ → ℝ)
    (k_star b q σsq : ℝ) (hb : 0 < b) (hbk : b < k_star) (hq0 : 0 ≤ q) (hq1 : q < 1)
    (hw₀nn : ∀ ω, 0 ≤ w₀ ω) (hw₀1 : avg w₀ (fun _ => 1) = 1)
    (hνnn : ∀ s, 0 ≤ ν s) (hν1 : avg ν (fun _ => 1) = 1)
    (hk₀ : ∀ ω, k₀ ω ∈ Set.Icc (k_star - b) (k_star + b))
    (hcontr : ∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → |f k - k_star| ≤ q * |k - k_star|)
    (hnoise_bd : ∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → ∀ s, |ξ k s| ≤ (1 - q) * b)
    (hnoise_mean : ∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → avg ν (ξ k) = 0)
    (hnoise_var : ∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → avg ν (fun s => (ξ k s) ^ 2) ≤ σsq) :
    ∀ n : ℕ,
      avg (trajWeight w₀ ν n) (fun p => (stochTraj (fun k s => f k + ξ k s) (k₀ p.1) n p.2 - k_star) ^ 2) ≤
        q ^ (2 * n) * avg w₀ (fun ω => (k₀ ω - k_star) ^ 2) +
          σsq * ∑ j ∈ Finset.range n, q ^ (2 * j) := by
  intro n
  induction n with
  | zero =>
    unfold avg trajWeight stochTraj
    have hfin0 : Fintype.card (Fin 0 → Ξ) = 1 := by simp
    rw [Fintype.sum_prod_type]
    simp only [Finset.univ_eq_empty, Finset.prod_empty, mul_one, Finset.sum_const,
      Finset.card_univ, hfin0, one_smul, pow_zero, one_mul,
      Finset.range_zero, Finset.sum_empty, mul_zero, add_zero, le_refl]
  | succ n ih =>
    unfold avg
    rw [prod_fin_snoc_sum]
    have hstep_rewrite : ∀ p : Ω₀ × (Fin n → Ξ),
        ∑ s : Ξ, trajWeight w₀ ν (n + 1) (p.1, Fin.snoc p.2 s) *
            (stochTraj (fun k s => f k + ξ k s) (k₀ p.1) (n + 1) (Fin.snoc p.2 s) - k_star) ^ 2 ≤
          trajWeight w₀ ν n p *
            (q ^ 2 * (stochTraj (fun k s => f k + ξ k s) (k₀ p.1) n p.2 - k_star) ^ 2 + σsq) := by
      intro p
      set kn := stochTraj (fun k s => f k + ξ k s) (k₀ p.1) n p.2
      have hkn : kn ∈ Set.Icc (k_star - b) (k_star + b) :=
        (stochTraj_band_invariant f ξ k_star b q hb hbk hq0 hq1 hcontr hnoise_bd (k₀ p.1) (hk₀ p.1) n p.2).1
      have hrew : ∀ s : Ξ,
          trajWeight w₀ ν (n + 1) (p.1, Fin.snoc p.2 s) *
            (stochTraj (fun k s => f k + ξ k s) (k₀ p.1) (n + 1) (Fin.snoc p.2 s) - k_star) ^ 2 =
          trajWeight w₀ ν n p * (ν s * (f kn + ξ kn s - k_star) ^ 2) := by
        intro s
        have htr : stochTraj (fun k s => f k + ξ k s) (k₀ p.1) (n + 1) (Fin.snoc p.2 s) = f kn + ξ kn s := by
          simp only [stochTraj, Fin.snoc_castSucc, Fin.snoc_last, kn]
        have htw : trajWeight w₀ ν (n + 1) (p.1, Fin.snoc p.2 s) = trajWeight w₀ ν n p * ν s := by
          unfold trajWeight
          rw [Fin.prod_univ_castSucc]
          simp only [Fin.snoc_castSucc, Fin.snoc_last, mul_assoc]
        rw [htr, htw]; ring
      simp_rw [hrew, ← Finset.mul_sum]
      refine mul_le_mul_of_nonneg_left ?_ (trajWeight_nonneg w₀ ν hw₀nn hνnn n p)
      have hexp : ∑ s : Ξ, ν s * (f kn + ξ kn s - k_star) ^ 2 =
          (f kn - k_star) ^ 2 * avg ν (fun _ => 1) +
            2 * (f kn - k_star) * avg ν (ξ kn) + avg ν (fun s => (ξ kn s) ^ 2) := by
        unfold avg
        rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun s _ => ?_
        ring
      rw [hexp, hν1, mul_one, hnoise_mean kn hkn, mul_zero, add_zero]
      have hsq : (f kn - k_star) ^ 2 ≤ q ^ 2 * (kn - k_star) ^ 2 := by
        have h1 := hcontr kn hkn
        have h2 : |f kn - k_star| ^ 2 ≤ (q * |kn - k_star|) ^ 2 :=
          pow_le_pow_left₀ (abs_nonneg _) h1 2
        simpa [sq_abs, mul_pow] using h2
      linarith [hnoise_var kn hkn]
    calc ∑ p : Ω₀ × (Fin n → Ξ), ∑ s : Ξ,
            trajWeight w₀ ν (n + 1) (p.1, Fin.snoc p.2 s) *
              (stochTraj (fun k s => f k + ξ k s) (k₀ p.1) (n + 1) (Fin.snoc p.2 s) - k_star) ^ 2
        ≤ ∑ p : Ω₀ × (Fin n → Ξ), trajWeight w₀ ν n p *
            (q ^ 2 * (stochTraj (fun k s => f k + ξ k s) (k₀ p.1) n p.2 - k_star) ^ 2 + σsq) :=
          Finset.sum_le_sum fun p _ => hstep_rewrite p
      _ = q ^ 2 * avg (trajWeight w₀ ν n)
            (fun p => (stochTraj (fun k s => f k + ξ k s) (k₀ p.1) n p.2 - k_star) ^ 2) +
            σsq * ∑ p : Ω₀ × (Fin n → Ξ), trajWeight w₀ ν n p := by
          unfold avg
          rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun p _ => ?_
          ring
      _ = q ^ 2 * avg (trajWeight w₀ ν n)
            (fun p => (stochTraj (fun k s => f k + ξ k s) (k₀ p.1) n p.2 - k_star) ^ 2) + σsq := by
          rw [trajWeight_sum_one w₀ ν hw₀1 hν1 n, mul_one]
      _ ≤ q ^ 2 * (q ^ (2 * n) * avg w₀ (fun ω => (k₀ ω - k_star) ^ 2) +
            σsq * ∑ j ∈ Finset.range n, q ^ (2 * j)) + σsq := by
          gcongr
      _ = q ^ (2 * (n + 1)) * avg w₀ (fun ω => (k₀ ω - k_star) ^ 2) +
            σsq * ∑ j ∈ Finset.range (n + 1), q ^ (2 * j) := by
          have hpow : q ^ 2 * q ^ (2 * n) = q ^ (2 * (n + 1)) := by
            rw [← pow_add]; congr 1; ring
          have hgeom : q ^ 2 * ∑ j ∈ Finset.range n, q ^ (2 * j) + 1 =
              ∑ j ∈ Finset.range (n + 1), q ^ (2 * j) := by
            rw [Finset.sum_range_succ']
            simp only [Nat.mul_zero, pow_zero]
            rw [Finset.mul_sum]
            congr 1
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [← pow_add]; congr 1; ring
          calc q ^ 2 * (q ^ (2 * n) * avg w₀ (fun ω => (k₀ ω - k_star) ^ 2) +
                  σsq * ∑ j ∈ Finset.range n, q ^ (2 * j)) + σsq
              = (q ^ 2 * q ^ (2 * n)) * avg w₀ (fun ω => (k₀ ω - k_star) ^ 2) +
                  σsq * (q ^ 2 * ∑ j ∈ Finset.range n, q ^ (2 * j) + 1) := by ring
            _ = q ^ (2 * (n + 1)) * avg w₀ (fun ω => (k₀ ω - k_star) ^ 2) +
                  σsq * ∑ j ∈ Finset.range (n + 1), q ^ (2 * j) := by rw [hpow, hgeom]

private lemma ctrlStep_eq (k : ℝ) (hk : 0 < k) (s : Bool) :
    ctrlStep k s = (1 + (k - 1) / 2) + (if s then (1 / 16 : ℝ) else -(1 / 16)) := by
  have hR0 : 0 < Foundation.Bessel.R0 k := R0_pos_of_pos k hk
  have hR0ne : Foundation.Bessel.R0 k ≠ 0 := hR0.ne'
  have habs : |ctrlDose k s| = 1 / (16 * Foundation.Bessel.R0 k) := by
    unfold ctrlDose
    cases s <;> simp [abs_div, abs_of_pos hR0]
  unfold ctrlStep live Spine.clr ctrlRegWork
  rw [Real.cos_zero, mul_one, habs]
  unfold ctrlDose
  cases s <;> simp only [↓reduceIte, Bool.false_eq_true] <;> field_simp <;> ring

private lemma gateSpec_holds {ι : Type} [Fintype ι] (w base alt cost : ι → ℝ) (g : ι → Bool) :
    gateSpec w base alt cost g := by
  unfold gateSpec avg
  dsimp only
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  cases g i
  · simp
  · simp; ring

/-- **Target III (`centered_eligibility_survival_and_selective_arbitration`, §4.3, `.mathematics`):**
Establishes the two-channel living `Spine.clr` + eligibility drift law, negative-streak decay vs.
centered one-step balance, forward-invariant positive band & second-moment contraction with an
explicitly declared controlled moving witness, cost-sensitive selective gating, and symmetric
two-sided counterfactual arbitration (with both positive and negative boundary witnesses):
1. **Two-Channel Living `Spine.clr` + Eligibility Drift (`live`, `centeredSpec`):**
   Exposes general finite-law `avg_live_formula` and `centeredSpec`; proves isolated centered
   eligibility still produces strictly negative expected drift `-η E|a| (2/r) k < 0` whenever
   `η, r, k, E|a| > 0`; proves exact combined interior conditional-mean equilibrium
   `(cos θ + E[a]) R₀(k) = (1 + E|a|)(2 k / r)`; proves both constant-baseline (`E[m - b] = 0 ↔ b = E[m]`)
   and cellwise conditional (`0 < cellMass w H c → (condMean (m - b ∘ H) H c = 0 ↔ b c = condMean m H c)`)
   previsible centering; and gives the `Fin 3` unit-clipping counterexample `(-1, -1, 2)`
   (`mean = 0`, clipped mean `= -1/3 < 0`).
2. **Concrete Negative Streak vs. Centered One-Step Mean Balance:**
   At aligned phase `θ = 0` with `a = -1`, `R₀(k)` cancels and `live η r 0 k (-1) = (1 - 4 η / r) k`,
   iterating geometrically to `0` for `0 < 4 η / r < 1`; by contrast at `k = 1, η = 1/10, r = 3 / R₀(1)`
   with equally likely `a = ±1/2`, `live = 1 ± R₀(1)/20` gives exact one-step mean balance `1` with
   strictly nonzero motion `R₀(1)/20 > 0`.
3. **Forward-Invariant Positive Band, Second-Moment Contraction & Controlled Moving Witness:**
   For initial states `k₀ ω ∈ [k* - b, k* + b] ⊂ (0, ∞)` and finite product-law `trajWeight w₀ ν n`,
   proves pathwise invariance in `[k* - b, k* + b] ⊂ (0, ∞)` and literal product-space `n`-step
   second-moment contraction `E[(K_n - k*)²] ≤ q^{2n} E[(K_0 - k*)²] + σ² ∑_{j < n} q^{2j}`.
   Constructs the explicit controlled witness `ctrlStep k s = live 1 8 0 k (ctrlDose k s) + ctrlRegWork k`
   on `[3/4, 5/4]` (`k* = 1, b = 1/4, q = 1/2, ±1/16`, conditional variance `1/256 > 0`), explicitly
   declaring its external regulating term `ctrlRegWork` (zero inference of unregulated contraction).
4. **Cost-Sensitive Selective Gate (`gateSpec`), Positive/Negative Witnesses & Symmetric Arbitration:**
   Proves `gateSpec`, `H`-measurable cell-level `gateSpec` (`∑ c, if g_H c then cellMass * condMean`),
   exact risk-reduction iff `0 < E[g D]`, sufficient lower-bound benefit, cutoff vs. `< 1/2` frequency
   separation; 4-state constructive witness (`selective 0 < base 1/4 < always-on 3/4`, activation
   `1/4 ∈ (0, 1/2)`) and reversed-loss refutation (`selective 1/4 > base 0`) BOTH driven directly by
   `gateRule m4 S4 dLo4 (1/2) (1/2)` (plus 8-state mirrored copy); general orbit equivariance of
   `gateRule` and `argmaxSet` AND general finite-sum role-balanced reindexing (`J : ι ≃ ι`,
   `S.map J.toEmbedding`) proving equal half-gain, half-chosen-loss, half-activation-rate, and
   `2 × half` full-space decomposition; antisymmetric two-sided paired advantage (`V(b) - V(a) = -(V(a) - V(b))`,
   `max(-f) = -min(f)`); and the `(1, -1)` vs `(0, 0)` opponent-weight flip `(3/4, 1/4) → (1/4, 3/4)`
   reversing advantage `+1/2 → -1/2`. -/
theorem centered_eligibility_survival_and_selective_arbitration :
    -- (1) Two-channel live / centeredSpec, general avg_live_formula, isolated negative upkeep, combined equilibrium iff, global & cellwise previsible centering, & clipping counterexample
    ((∀ {ι : Type} [Fintype ι] (w a : ι → ℝ) (η r θ k : ℝ),
        centeredSpec w a η r θ k ∧
        (avg w (fun _ => 1) = 1 →
          avg w (fun i => live η r θ k (a i)) =
            k + Spine.clr η r⁻¹ θ k +
              η * (avg w a * Foundation.Bessel.R0 k - avg w (fun i => |a i|) * (2 / r) * k)) ∧
        (avg w a = 0 →
          avg w (fun i => η * (a i * Foundation.Bessel.R0 k - |a i| * (2 / r) * k)) =
            -η * avg w (fun i => |a i|) * (2 / r) * k ∧
          (0 < η → 0 < r → 0 < k → 0 < avg w (fun i => |a i|) →
            avg w (fun i => η * (a i * Foundation.Bessel.R0 k - |a i| * (2 / r) * k)) < 0)) ∧
        (avg w (fun _ => 1) = 1 → 0 < η → 0 < r →
          (avg w (fun i => live η r θ k (a i)) = k ↔
            (Real.cos θ + avg w a) * Foundation.Bessel.R0 k =
              (1 + avg w (fun i => |a i|)) * (2 * k / r)))) ∧
     ((∀ {ι : Type} [Fintype ι] (w m : ι → ℝ) (b : ℝ),
        avg w (fun _ => 1) = 1 → (avg w (fun i => m i - b) = 0 ↔ b = avg w m)) ∧
      (∀ {ι κ : Type} [Fintype ι] [DecidableEq κ] (w m : ι → ℝ) (H : ι → κ) (b : κ → ℝ) (c : κ),
        0 < cellMass w H c →
        (condMean w (fun i => m i - b (H i)) H c = 0 ↔ b c = condMean w m H c))) ∧
     (let w3 : Fin 3 → ℝ := fun _ => 1 / 3
      let m3 : Fin 3 → ℝ := ![-1, -1, 2]
      avg w3 m3 = 0 ∧ avg w3 (fun i => clip1 (m3 i)) = -(1 / 3) ∧
        avg w3 (fun i => clip1 (m3 i)) < 0)) ∧
    -- (2) Concrete negative-streak geometric decay vs one-step centered mean balance with nonzero motion
    ((∀ (η r k₀ : ℝ), 0 < k₀ → 0 < 4 * η / r → 4 * η / r < 1 →
        let K : ℕ → ℝ := fun t => Nat.rec k₀ (fun _ prev => live η r 0 prev (-1)) t
        (∀ t, K t = (1 - 4 * η / r) ^ t * k₀) ∧
        (∀ t, 0 < K t ∧ K (t + 1) < K t) ∧
        Tendsto K atTop (nhds 0)) ∧
     (let r_bal : ℝ := 3 / Foundation.Bessel.R0 1
      let w2 : Fin 2 → ℝ := fun _ => 1 / 2
      let a2 : Fin 2 → ℝ := ![1 / 2, -(1 / 2)]
      0 < r_bal ∧
      live (1 / 10) r_bal 0 1 (1 / 2) = 1 + Foundation.Bessel.R0 1 / 20 ∧
      live (1 / 10) r_bal 0 1 (-(1 / 2)) = 1 - Foundation.Bessel.R0 1 / 20 ∧
      avg w2 (fun i => live (1 / 10) r_bal 0 1 (a2 i)) = 1 ∧
      0 < Foundation.Bessel.R0 1 / 20 ∧
      live (1 / 10) r_bal 0 1 (1 / 2) ≠ 1 ∧ live (1 / 10) r_bal 0 1 (-(1 / 2)) ≠ 1)) ∧
    -- (3) Forward-invariant positive band, n-step second-moment contraction, & controlled witness with declared external regWork
    ((∀ {Ω₀ Ξ : Type} [Fintype Ω₀] [Fintype Ξ]
        (w₀ : Ω₀ → ℝ) (k₀ : Ω₀ → ℝ) (ν : Ξ → ℝ) (f : ℝ → ℝ) (ξ : ℝ → Ξ → ℝ)
        (k_star b q σsq : ℝ),
        0 < b → b < k_star → 0 ≤ q → q < 1 →
        (∀ ω, 0 ≤ w₀ ω) → avg w₀ (fun _ => 1) = 1 →
        (∀ s, 0 ≤ ν s) → avg ν (fun _ => 1) = 1 →
        (∀ ω, k₀ ω ∈ Set.Icc (k_star - b) (k_star + b)) →
        (∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → |f k - k_star| ≤ q * |k - k_star|) →
        (∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → ∀ s, |ξ k s| ≤ (1 - q) * b) →
        (∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → avg ν (ξ k) = 0) →
        (∀ k, k ∈ Set.Icc (k_star - b) (k_star + b) → avg ν (fun s => (ξ k s) ^ 2) ≤ σsq) →
        (∀ (ω : Ω₀) (n : ℕ) (seq : Fin n → Ξ),
          let kn := stochTraj (fun k s => f k + ξ k s) (k₀ ω) n seq
          kn ∈ Set.Icc (k_star - b) (k_star + b) ∧ 0 < kn) ∧
        (∀ n : ℕ,
          avg (trajWeight w₀ ν n)
              (fun p => (stochTraj (fun k s => f k + ξ k s) (k₀ p.1) n p.2 - k_star) ^ 2) ≤
            q ^ (2 * n) * avg w₀ (fun ω => (k₀ ω - k_star) ^ 2) +
              σsq * ∑ j ∈ Finset.range n, q ^ (2 * j))) ∧
     (let ν_bool : Bool → ℝ := fun _ => 1 / 2
      (∀ k, k ∈ Set.Icc (3 / 4 : ℝ) (5 / 4) → ∀ s : Bool,
        ctrlStep k s = (1 + (k - 1) / 2) + (if s then (1 / 16 : ℝ) else -(1 / 16))) ∧
      (∀ k, k ∈ Set.Icc (3 / 4 : ℝ) (5 / 4) →
        avg ν_bool (fun s => (ctrlStep k s - (1 + (k - 1) / 2)) ^ 2) = 1 / 256) ∧
      (∀ k₀, k₀ ∈ Set.Icc (3 / 4 : ℝ) (5 / 4) → ∀ (n : ℕ) (seq : Fin n → Bool),
        stochTraj ctrlStep k₀ n seq ∈ Set.Icc (3 / 4 : ℝ) (5 / 4) ∧
        0 < stochTraj ctrlStep k₀ n seq) ∧
      (∀ {Ω₀ : Type} [Fintype Ω₀] (w₀ k₀ : Ω₀ → ℝ),
        (∀ ω, 0 ≤ w₀ ω) → avg w₀ (fun _ => 1) = 1 →
        (∀ ω, k₀ ω ∈ Set.Icc (3 / 4 : ℝ) (5 / 4)) → ∀ n : ℕ,
        avg (trajWeight w₀ ν_bool n) (fun p => (stochTraj ctrlStep (k₀ p.1) n p.2 - 1) ^ 2) ≤
          ((1 / 2 : ℝ) ^ (2 * n)) * avg w₀ (fun ω => (k₀ ω - 1) ^ 2) +
            (1 / 256 : ℝ) * ∑ j ∈ Finset.range n, (1 / 2 : ℝ) ^ (2 * j)))) ∧
    -- (4) Cost-sensitive selective gate, cellwise gateSpec, gateRule-driven 4-state & 8-state witnesses, general role-balanced reindexing, & symmetric two-sided arbitration
    ((∀ {ι : Type} [Fintype ι] (w base alt cost : ι → ℝ) (g : ι → Bool),
        let choose := fun i => if g i then alt i + cost i else base i
        let D := fun i => base i - alt i - cost i
        gateSpec w base alt cost g ∧
        (avg w choose < avg w base ↔ 0 < avg w (fun i => if g i then D i else 0)) ∧
        (∀ m S dLo m_star S_star,
          (∀ i, 0 ≤ w i) → (∀ i, dLo i ≤ D i) →
          (∃ i, 0 < w i ∧ gateRule m S dLo m_star S_star i = true) →
          avg w (fun i => if gateRule m S dLo m_star S_star i then alt i + cost i else base i) <
            avg w base) ∧
        (∀ {κ : Type} [Fintype κ] [DecidableEq κ] (H : ι → κ) (g_H : κ → Bool),
          (∀ i, 0 ≤ w i) →
          avg w (fun i => if g_H (H i) then alt i + cost i else base i) - avg w base =
            ∑ c : κ, if g_H c then
              cellMass w H c * condMean w (fun i => alt i + cost i - base i) H c else 0)) ∧
     -- 4-state positive & reversed-loss witnesses driven directly by gateRule, cutoff saturation, & 8-state role-swapped copy
     (let w4 : Fin 4 → ℝ := fun _ => 1 / 4
      let m4 : Fin 4 → ℝ := ![0, 1, 1, 1]
      let S4 : Fin 4 → ℝ := ![1, 0, 0, 0]
      let dLo4 : Fin 4 → ℝ := ![1, -1, -1, -1]
      let g4 : Fin 4 → Bool := gateRule m4 S4 dLo4 (1 / 2) (1 / 2)
      let base_pos : Fin 4 → ℝ := ![1, 0, 0, 0]
      let alt_pos : Fin 4 → ℝ := ![0, 1, 1, 1]
      let base_rev : Fin 4 → ℝ := ![0, 0, 0, 0]
      let alt_rev : Fin 4 → ℝ := ![1, 1, 1, 1]
      let w8 : Bool × Fin 4 → ℝ := fun _ => 1 / 8
      let g8 : Bool × Fin 4 → Bool := gateRule (fun p => m4 p.2) (fun p => S4 p.2) (fun p => dLo4 p.2) (1 / 2) (1 / 2)
      -- gateRule realizes ![true, false, false, false] with valid lower bound on pos & violated bound on rev
      g4 = ![true, false, false, false] ∧
      (∀ i, dLo4 i ≤ base_pos i - alt_pos i) ∧
      base_rev 0 - alt_rev 0 < dLo4 0 ∧
      -- Positive selective gate: 0 < 1/4 < 3/4 and 0 < E[g] = 1/4 < 1/2
      avg w4 (fun i => if g4 i then (1 : ℝ) else 0) = 1 / 4 ∧
      avg w4 (fun i => if g4 i then alt_pos i else base_pos i) = 0 ∧
      avg w4 base_pos = 1 / 4 ∧
      avg w4 alt_pos = 3 / 4 ∧
      -- Reversed-loss negative witness using the exact same gateRule: selective 1/4 > base 0
      avg w4 (fun i => if g4 i then alt_rev i else base_rev i) = 1 / 4 ∧
      avg w4 base_rev = 0 ∧
      -- Cutoff alone can saturate to rate 1 ≥ 1/2
      avg w4 (fun i => if gateRule (fun _ => 0) (fun _ => 1) (fun _ => 1) 1 0 i then (1 : ℝ) else 0) = 1 ∧
      -- 8-state equally weighted role-swapped copy driven by gateRule
      (∀ p : Bool × Fin 4, g8 (!p.1, p.2) = g8 p) ∧
      avg w8 (fun p => if g8 p then (1 : ℝ) else 0) = 1 / 4 ∧
      (∑ i : Fin 4, w8 (false, i) * (if g8 (false, i) then base_pos i - alt_pos i else 0)) =
        (∑ i : Fin 4, w8 (true, i) * (if g8 (true, i) then base_pos i - alt_pos i else 0))) ∧
     -- General orbit equivariance of gates & optimal action sets + general finite-sum role-balanced reindexing
     ((∀ {ι A : Type} (J : ι → ι) (π : A ≃ A)
        (m S dLo : ι → ℝ) (m_star S_star : ℝ)
        (U : ι → A → ℝ) (legal : ι → A → Prop),
        (∀ i, m (J i) = m i ∧ S (J i) = S i ∧ dLo (J i) = dLo i) →
        (∀ i a, U (J i) (π a) = U i a ∧ (legal (J i) (π a) ↔ legal i a)) →
        (∀ i, gateRule m S dLo m_star S_star (J i) = gateRule m S dLo m_star S_star i) ∧
        (∀ i a, a ∈ argmaxSet U legal i ↔ π a ∈ argmaxSet U legal (J i))) ∧
      (∀ {ι : Type} [Fintype ι] [DecidableEq ι] (J : ι ≃ ι) (S : Finset ι)
        (w base alt cost : ι → ℝ) (g : ι → Bool),
        (∀ i, w (J i) = w i ∧ base (J i) = base i ∧ alt (J i) = alt i ∧ cost (J i) = cost i ∧ g (J i) = g i) →
        let choose := fun i => if g i then alt i + cost i else base i
        let gain := fun i => if g i then base i - alt i - cost i else 0
        let act := fun i => if g i then (1 : ℝ) else 0
        (∑ i ∈ S.map J.toEmbedding, w i * gain i) = (∑ i ∈ S, w i * gain i) ∧
        (∑ i ∈ S.map J.toEmbedding, w i * choose i) = (∑ i ∈ S, w i * choose i) ∧
        (∑ i ∈ S.map J.toEmbedding, w i * act i) = (∑ i ∈ S, w i * act i) ∧
        (Disjoint S (S.map J.toEmbedding) → S ∪ S.map J.toEmbedding = Finset.univ →
          avg w gain = 2 * ∑ i ∈ S, w i * gain i ∧
          avg w choose = 2 * ∑ i ∈ S, w i * choose i ∧
          avg w act = 2 * ∑ i ∈ S, w i * act i))) ∧
     -- Symmetric two-sided counterfactual arbitration + max(-f) = -min(f) + opponent-weight flip counterexample
     ((∀ {A R : Type} [Fintype R] (ρ : R → ℝ) (U : A → R → ℝ) (a b : A),
        pairedAdv ρ U b a = -pairedAdv ρ U a b ∧ pairedAdv ρ U a a = 0) ∧
      (∀ {A : Type} (s : Finset A) (hs : s.Nonempty) (f : A → ℝ),
        s.sup' hs (fun a => -f a) = -(s.inf' hs f)) ∧
      (let U_opp : Fin 2 → Fin 2 → ℝ := fun a => if a = 0 then ![1, -1] else ![0, 0]
       let ρ₁ : Fin 2 → ℝ := ![3 / 4, 1 / 4]
       let ρ₂ : Fin 2 → ℝ := ![1 / 4, 3 / 4]
       pairedAdv ρ₁ U_opp 0 1 = 1 / 2 ∧
       pairedAdv ρ₂ U_opp 0 1 = -(1 / 2) ∧
       0 < pairedAdv ρ₁ U_opp 0 1 ∧ pairedAdv ρ₂ U_opp 0 1 < 0))) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_, ⟨?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩⟩
  · -- (1a) centeredSpec, general avg_live_formula, isolated eligibility negative upkeep, combined interior equilibrium iff
    intro ι _ w a η r θ k
    refine ⟨centeredSpec_holds w a η r θ k, avg_live_formula w a η r θ k, ?_, ?_⟩
    · intro ha0
      have hiso : avg w (fun i => η * (a i * Foundation.Bessel.R0 k - |a i| * (2 / r) * k)) =
          -η * avg w (fun i => |a i|) * (2 / r) * k := by
        have h1 : avg w (fun i => η * (a i * Foundation.Bessel.R0 k - |a i| * (2 / r) * k)) =
            η * (avg w a * Foundation.Bessel.R0 k - avg w (fun i => |a i|) * (2 / r) * k) := by
          unfold avg
          rw [Finset.sum_mul, Finset.sum_mul, Finset.sum_mul, ← Finset.sum_sub_distrib, Finset.mul_sum]
          refine Finset.sum_congr rfl fun i _ => ?_
          ring
        rw [h1, ha0, zero_mul, zero_sub]; ring
      refine ⟨hiso, fun hη hr hk haabs => ?_⟩
      rw [hiso]
      have hpos : 0 < η * avg w (fun i => |a i|) * (2 / r) * k := by positivity
      linarith
    · intro h1 hη hr
      rw [avg_live_formula w a η r θ k h1]
      unfold Spine.clr
      have hrne : r ≠ 0 := hr.ne'
      have hdiff : k + η * (Foundation.Bessel.R0 k * Real.cos θ - 2 * r⁻¹ * k) +
          η * (avg w a * Foundation.Bessel.R0 k - avg w (fun i => |a i|) * (2 / r) * k) - k =
          η * ((Real.cos θ + avg w a) * Foundation.Bessel.R0 k -
            (1 + avg w (fun i => |a i|)) * (2 * k / r)) := by
        field_simp; ring
      constructor
      · intro heq
        have h0 : η * ((Real.cos θ + avg w a) * Foundation.Bessel.R0 k -
            (1 + avg w (fun i => |a i|)) * (2 * k / r)) = 0 := by linarith
        rcases mul_eq_zero.mp h0 with hη0 | hbal
        · linarith
        · linarith
      · intro hbal
        have h0 : η * ((Real.cos θ + avg w a) * Foundation.Bessel.R0 k -
            (1 + avg w (fun i => |a i|)) * (2 * k / r)) = 0 := by rw [hbal, sub_self, mul_zero]
        linarith
  · -- (1b) Global & cellwise conditional previsible centering iff
    refine ⟨?_, ?_⟩
    · intro ι _ w m b h1
      rw [avg_sub, avg_const, h1, mul_one]
      constructor <;> intro h <;> linarith
    · intro ι κ _ _ w m H b c hmass
      have hne : cellMass w H c ≠ 0 := hmass.ne'
      have hnum : (∑ i, if H i = c then w i * (m i - b (H i)) else 0) =
          (∑ i, if H i = c then w i * m i else 0) - b c * cellMass w H c := by
        unfold cellMass
        rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        by_cases hic : H i = c
        · rw [if_pos hic, if_pos hic, if_pos hic, hic]; ring
        · rw [if_neg hic, if_neg hic, if_neg hic]; ring
      have hcm : condMean w (fun i => m i - b (H i)) H c = condMean w m H c - b c := by
        unfold condMean
        rw [if_neg hne, if_neg hne, hnum, sub_div, mul_div_cancel_right₀ _ hne]
      rw [hcm]
      constructor <;> intro h <;> linarith
  · -- (1c) Finite unit-clipping counterexample (-1, -1, 2)
    dsimp only
    unfold avg clip1
    simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
    norm_num
  · -- (2a) Negative-streak geometric decay
    intro η r k₀ hk₀ hlo hhi
    dsimp only
    let K : ℕ → ℝ := fun t => Nat.rec k₀ (fun _ prev => live η r 0 prev (-1)) t
    have hform : ∀ t : ℕ, K t = (1 - 4 * η / r) ^ t * k₀ := by
      intro t
      induction t with
      | zero => simp [K]
      | succ t ih =>
        show live η r 0 (K t) (-1) = (1 - 4 * η / r) ^ (t + 1) * k₀
        rw [negative_streak_step, ih, pow_succ']
        ring
    have hdec : ∀ t : ℕ, 0 < K t ∧ K (t + 1) < K t := by
      intro t
      rw [hform t, hform (t + 1)]
      have hpos : 0 < (1 - 4 * η / r) ^ t * k₀ := mul_pos (pow_pos (by linarith) t) hk₀
      refine ⟨hpos, ?_⟩
      rw [pow_succ']
      nlinarith
    have htend : Tendsto K atTop (nhds 0) := by
      have hrew : K = fun t => (1 - 4 * η / r) ^ t * k₀ := funext hform
      rw [hrew]
      have hpow : Tendsto (fun t : ℕ => (1 - 4 * η / r) ^ t) atTop (nhds 0) :=
        tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
      simpa [zero_mul] using hpow.mul_const k₀
    exact ⟨hform, hdec, htend⟩
  · -- (2b) Concrete one-step centered mean balance with strictly nonzero motion
    dsimp only
    have hR0 : 0 < Foundation.Bessel.R0 1 := R0_pos_of_pos 1 one_pos
    have hrpos : 0 < 3 / Foundation.Bessel.R0 1 := div_pos (by norm_num) hR0
    have hplus : live (1 / 10) (3 / Foundation.Bessel.R0 1) 0 1 (1 / 2) =
        1 + Foundation.Bessel.R0 1 / 20 := by
      unfold live Spine.clr
      rw [Real.cos_zero, mul_one, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]
      field_simp; ring
    have hminus : live (1 / 10) (3 / Foundation.Bessel.R0 1) 0 1 (-(1 / 2)) =
        1 - Foundation.Bessel.R0 1 / 20 := by
      unfold live Spine.clr
      rw [Real.cos_zero, mul_one, abs_neg, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]
      field_simp; ring
    have hmean : avg (fun _ : Fin 2 => (1 / 2 : ℝ))
        (fun i => live (1 / 10) (3 / Foundation.Bessel.R0 1) 0 1 ((![1 / 2, -(1 / 2)] : Fin 2 → ℝ) i)) = 1 := by
      unfold avg
      simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
        hplus, hminus]
      ring
    refine ⟨hrpos, hplus, hminus, hmean, by linarith, ?_, ?_⟩
    · rw [hplus]; linarith
    · rw [hminus]; linarith
  · -- (3a) Forward-invariant positive band & n-step second-moment contraction
    intro Ω₀ Ξ _ _ w₀ k₀ ν f ξ k_star b q σsq hb hbk hq0 hq1 hw₀nn hw₀1 hνnn hν1 hk₀
      hcontr hnoise_bd hnoise_mean hnoise_var
    exact ⟨fun ω n seq => stochTraj_band_invariant f ξ k_star b q hb hbk hq0 hq1 hcontr hnoise_bd (k₀ ω) (hk₀ ω) n seq,
      stochTraj_second_moment_bound w₀ k₀ ν f ξ k_star b q σsq hb hbk hq0 hq1 hw₀nn hw₀1 hνnn hν1 hk₀
        hcontr hnoise_bd hnoise_mean hnoise_var⟩
  · -- (3b) Explicit controlled moving witness on [3/4, 5/4] with declared external ctrlRegWork
    dsimp only
    let f_c : ℝ → ℝ := fun k => 1 + (k - 1) / 2
    let ξ_c : ℝ → Bool → ℝ := fun _ s => if s then 1 / 16 else -(1 / 16)
    have hceq : ∀ k, k ∈ Set.Icc (3 / 4 : ℝ) (5 / 4) → ∀ s : Bool, ctrlStep k s = f_c k + ξ_c k s :=
      fun k hk s => ctrlStep_eq k (by linarith [hk.1]) s
    have hvar_c : ∀ k, k ∈ Set.Icc (3 / 4 : ℝ) (5 / 4) →
        avg (fun _ : Bool => (1 / 2 : ℝ)) (fun s => (ctrlStep k s - f_c k) ^ 2) = 1 / 256 := by
      intro k hk
      unfold avg
      simp only [Fintype.sum_bool, hceq k hk, f_c, ξ_c]
      norm_num
    have hIcc : Set.Icc ((1 : ℝ) - 1 / 4) (1 + 1 / 4) = Set.Icc (3 / 4 : ℝ) (5 / 4) := by
      ext x; simp only [Set.mem_Icc]; constructor <;> rintro ⟨h1, h2⟩ <;> exact ⟨by linarith, by linarith⟩
    have hf_contr : ∀ k, k ∈ Set.Icc ((1 : ℝ) - 1 / 4) (1 + 1 / 4) → |f_c k - 1| ≤ (1 / 2) * |k - 1| := by
      intro k _
      show |1 + (k - 1) / 2 - 1| ≤ 1 / 2 * |k - 1|
      have : 1 + (k - 1) / 2 - 1 = (1 / 2) * (k - 1) := by ring
      rw [this, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]
    have hξ_bd : ∀ k, k ∈ Set.Icc ((1 : ℝ) - 1 / 4) (1 + 1 / 4) → ∀ s : Bool, |ξ_c k s| ≤ (1 - 1 / 2) * (1 / 4) := by
      intro _ _ s; cases s <;> norm_num [ξ_c]
    have hξ_mean : ∀ k, k ∈ Set.Icc ((1 : ℝ) - 1 / 4) (1 + 1 / 4) → avg (fun _ : Bool => (1 / 2 : ℝ)) (ξ_c k) = 0 := by
      intro _ _; unfold avg; simp [ξ_c]
    have hξ_var : ∀ k, k ∈ Set.Icc ((1 : ℝ) - 1 / 4) (1 + 1 / 4) →
        avg (fun _ : Bool => (1 / 2 : ℝ)) (fun s => (ξ_c k s) ^ 2) ≤ 1 / 256 := by
      intro _ _; unfold avg; simp [ξ_c]; norm_num
    have htraj_eq : ∀ k₀, k₀ ∈ Set.Icc (3 / 4 : ℝ) (5 / 4) → ∀ (n : ℕ) (seq : Fin n → Bool),
        stochTraj ctrlStep k₀ n seq = stochTraj (fun k s => f_c k + ξ_c k s) k₀ n seq := by
      intro k₀ hk₀ n
      induction n with
      | zero => intro _; rfl
      | succ n ih =>
        intro seq
        have hprev := ih (fun j => seq j.castSucc)
        have hmem := (stochTraj_band_invariant f_c ξ_c 1 (1 / 4) (1 / 2) (by norm_num) (by norm_num)
          (by norm_num) (by norm_num) hf_contr hξ_bd
          k₀ (hIcc.symm ▸ hk₀) n (fun j => seq j.castSucc)).1
        simp only [stochTraj, hprev]
        exact hceq _ (hIcc ▸ hmem) (seq (Fin.last n))
    refine ⟨hceq, hvar_c, fun k₀ hk₀ n seq => ?_, fun {Ω₀} _ w₀ k₀ hw₀nn hw₀1 hk₀ n => ?_⟩
    · rw [htraj_eq k₀ hk₀ n seq]
      have hinv := stochTraj_band_invariant f_c ξ_c 1 (1 / 4) (1 / 2) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) hf_contr hξ_bd k₀ (hIcc.symm ▸ hk₀) n seq
      exact ⟨hIcc ▸ hinv.1, hinv.2⟩
    · have hcongr : avg (trajWeight w₀ (fun _ : Bool => (1 / 2 : ℝ)) n)
          (fun p => (stochTraj ctrlStep (k₀ p.1) n p.2 - 1) ^ 2) =
          avg (trajWeight w₀ (fun _ : Bool => (1 / 2 : ℝ)) n)
          (fun p => (stochTraj (fun k s => f_c k + ξ_c k s) (k₀ p.1) n p.2 - 1) ^ 2) := by
        unfold avg
        refine Finset.sum_congr rfl fun p _ => by dsimp only; rw [htraj_eq (k₀ p.1) (hk₀ p.1) n p.2]
      rw [hcongr]
      exact stochTraj_second_moment_bound w₀ k₀ (fun _ : Bool => (1 / 2 : ℝ)) f_c ξ_c
        1 (1 / 4) (1 / 2) (1 / 256) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
        hw₀nn hw₀1 (fun _ => by norm_num) (by unfold avg; simp)
        (fun ω => hIcc.symm ▸ hk₀ ω) hf_contr hξ_bd hξ_mean hξ_var n
  · -- (4a) gateSpec, exact benefit iff, sufficient lower-bound rule, & H-measurable cellwise gateSpec
    intro ι _ w base alt cost g
    dsimp only
    have hgs := gateSpec_holds w base alt cost g
    have hneg : avg w (fun i => if g i then alt i + cost i - base i else 0) =
        -avg w (fun i => if g i then base i - alt i - cost i else 0) := by
      unfold avg
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      dsimp only
      cases g i
      · simp
      · simp; ring
    have hiff : avg w (fun i => if g i then alt i + cost i else base i) < avg w base ↔
        0 < avg w (fun i => if g i then base i - alt i - cost i else 0) := by
      unfold gateSpec at hgs
      dsimp only at hgs
      rw [hneg] at hgs
      constructor <;> intro h <;> linarith
    refine ⟨hgs, hiff, fun m S dLo m_star S_star hw hle ⟨i₀, hwi₀, hg₀⟩ => ?_,
      fun {κ} _ _ H g_H hw => ?_⟩
    · have hgs2 := gateSpec_holds w base alt cost (gateRule m S dLo m_star S_star)
      have hneg2 : avg w (fun i => if gateRule m S dLo m_star S_star i then alt i + cost i - base i else 0) =
          -avg w (fun i => if gateRule m S dLo m_star S_star i then base i - alt i - cost i else 0) := by
        unfold avg
        rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun i _ => ?_
        dsimp only
        cases gateRule m S dLo m_star S_star i
        · simp
        · simp; ring
      have hpos : 0 < avg w (fun i => if gateRule m S dLo m_star S_star i then base i - alt i - cost i else 0) := by
        unfold avg
        refine Finset.sum_pos' (fun i _ => ?_) ⟨i₀, Finset.mem_univ i₀, ?_⟩
        · dsimp only
          cases hgi : gateRule m S dLo m_star S_star i
          · simp
          · simp only [↓reduceIte]
            have hd : 0 < dLo i := by
              unfold gateRule at hgi
              classical
              exact (of_decide_eq_true hgi).2.2
            exact mul_nonneg (hw i) (by linarith [hle i])
        · dsimp only
          rw [hg₀]; simp only [↓reduceIte]
          have hd : 0 < dLo i₀ := by
            unfold gateRule at hg₀
            classical
            exact (of_decide_eq_true hg₀).2.2
          exact mul_pos hwi₀ (by linarith [hle i₀])
      unfold gateSpec at hgs2
      dsimp only at hgs2
      linarith
    · have hgs_H := gateSpec_holds w base alt cost (fun i => g_H (H i))
      unfold gateSpec at hgs_H
      dsimp only at hgs_H
      rw [hgs_H]
      have hcell_mul : ∀ c : κ,
          cellMass w H c * condMean w (fun i => alt i + cost i - base i) H c =
            ∑ i, if H i = c then w i * (alt i + cost i - base i) else 0 := by
        intro c
        by_cases hc : cellMass w H c = 0
        · rw [hc, zero_mul]
          symm
          refine Finset.sum_eq_zero fun i _ => ?_
          by_cases hic : H i = c
          · have hwi0 : w i = 0 := by
              have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => by
                split_ifs
                · exact hw j
                · exact le_refl 0)).mp hc i (Finset.mem_univ i)
              rwa [if_pos hic] at hall
            rw [if_pos hic, hwi0, zero_mul]
          · rw [if_neg hic]
        · unfold condMean
          rw [if_neg hc, mul_div_cancel₀ _ hc]
      have hcell_sum :
          (∑ c : κ, if g_H c then
              cellMass w H c * condMean w (fun i => alt i + cost i - base i) H c else 0) =
            ∑ c : κ, ∑ i : ι,
              if H i = c then (if g_H c then w i * (alt i + cost i - base i) else 0) else 0 := by
        refine Finset.sum_congr rfl fun c _ => ?_
        rw [hcell_mul c]
        cases g_H c
        · simp
        · simp
      rw [hcell_sum, Finset.sum_comm]
      unfold avg
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_ite_eq Finset.univ (H i)]
      simp only [Finset.mem_univ, ↓reduceIte]
      split_ifs <;> ring
  · -- (4b) gateRule-driven 4-state positive & reversed-loss witnesses, cutoff saturation, & 8-state role-swapped copy
    dsimp only
    have hg4_eq : gateRule (![0, 1, 1, 1] : Fin 4 → ℝ) ![1, 0, 0, 0] ![1, -1, -1, -1] (1 / 2) (1 / 2) =
        ![true, false, false, false] := by
      funext i
      fin_cases i <;> (unfold gateRule; classical simp; try norm_num)
    have hg8_eq : ∀ p : Bool × Fin 4,
        gateRule (fun q : Bool × Fin 4 => (![0, 1, 1, 1] : Fin 4 → ℝ) q.2)
          (fun q => (![1, 0, 0, 0] : Fin 4 → ℝ) q.2)
          (fun q => (![1, -1, -1, -1] : Fin 4 → ℝ) q.2) (1 / 2) (1 / 2) p =
          (![true, false, false, false] : Fin 4 → Bool) p.2 := by
      intro p
      have h := congrFun hg4_eq p.2
      simpa [gateRule] using h
    have hsat : ∀ i : Fin 4,
        gateRule (fun _ : Fin 4 => (0 : ℝ)) (fun _ => 1) (fun _ => 1) 1 0 i = true := by
      intro i
      unfold gateRule
      classical
      rw [decide_eq_true_iff]
      norm_num
    refine ⟨hg4_eq, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro i; fin_cases i <;> simp
    · norm_num
    · rw [hg4_eq]; unfold avg; simp [Fin.sum_univ_four]
    · rw [hg4_eq]; unfold avg; simp [Fin.sum_univ_four]
    · unfold avg; simp [Fin.sum_univ_four]
    · unfold avg; simp [Fin.sum_univ_four]; norm_num
    · rw [hg4_eq]; unfold avg; simp [Fin.sum_univ_four]
    · unfold avg; simp [Fin.sum_univ_four]
    · unfold avg; simp only [hsat, ↓reduceIte, Fin.sum_univ_four]; norm_num
    · intro p; rw [hg8_eq (!p.1, p.2), hg8_eq p]
    · unfold avg
      simp only [hg8_eq, Fintype.sum_prod_type, Fin.sum_univ_four,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val_three]
      norm_num
    · simp only [hg8_eq, Fin.sum_univ_four]
  · -- (4c-1) Orbit equivariance of gates & optimal action sets
    intro ι A J π m S dLo m_star S_star U legal hinv hU
    refine ⟨fun i => ?_, fun i a => ?_⟩
    · unfold gateRule
      classical
      simp only [(hinv i).1, (hinv i).2.1, (hinv i).2.2]
    · unfold argmaxSet
      simp only [Set.mem_setOf_eq]
      constructor
      · rintro ⟨hleg, hmax⟩
        refine ⟨(hU i a).2.mpr hleg, fun b hb => ?_⟩
        have hb' : legal i (π.symm b) := by
          have := (hU i (π.symm b)).2
          rw [Equiv.apply_symm_apply] at this
          exact this.mp hb
        have hval := hmax (π.symm b) hb'
        have heq1 := (hU i (π.symm b)).1
        rw [Equiv.apply_symm_apply] at heq1
        rw [heq1, (hU i a).1]
        exact hval
      · rintro ⟨hleg, hmax⟩
        refine ⟨(hU i a).2.mp hleg, fun b hb => ?_⟩
        have hval := hmax (π b) ((hU i b).2.mpr hb)
        rw [(hU i b).1, (hU i a).1] at hval
        exact hval
  · -- (4c-2) General finite-sum role-balanced reindexing (equal half-gain, half-chosen-loss, half-activation, & 2×half full-space decomposition)
    intro ι _ _ J S w base alt cost g hinv
    dsimp only
    have hreidx : ∀ f : ι → ℝ, (∀ i, f (J i) = f i) →
        (∑ i ∈ S.map J.toEmbedding, f i) = (∑ i ∈ S, f i) := by
      intro f hf
      rw [Finset.sum_map]
      refine Finset.sum_congr rfl fun i _ => ?_
      exact hf i
    have hgain : (∑ i ∈ S.map J.toEmbedding, w i * (if g i then base i - alt i - cost i else 0)) =
        (∑ i ∈ S, w i * (if g i then base i - alt i - cost i else 0)) :=
      hreidx _ fun i => by simp only [(hinv i).1, (hinv i).2.1, (hinv i).2.2.1, (hinv i).2.2.2.1, (hinv i).2.2.2.2]
    have hchoose : (∑ i ∈ S.map J.toEmbedding, w i * (if g i then alt i + cost i else base i)) =
        (∑ i ∈ S, w i * (if g i then alt i + cost i else base i)) :=
      hreidx _ fun i => by simp only [(hinv i).1, (hinv i).2.1, (hinv i).2.2.1, (hinv i).2.2.2.1, (hinv i).2.2.2.2]
    have hact : (∑ i ∈ S.map J.toEmbedding, w i * (if g i then (1 : ℝ) else 0)) =
        (∑ i ∈ S, w i * (if g i then (1 : ℝ) else 0)) :=
      hreidx _ fun i => by simp only [(hinv i).1, (hinv i).2.2.2.2]
    refine ⟨hgain, hchoose, hact, fun hdisj hcov => ?_⟩
    have hfull : ∀ f : ι → ℝ, (∑ i ∈ S.map J.toEmbedding, f i) = (∑ i ∈ S, f i) →
        ∑ i : ι, f i = 2 * ∑ i ∈ S, f i := by
      intro f heq
      calc ∑ i : ι, f i = ∑ i ∈ S ∪ S.map J.toEmbedding, f i := by rw [hcov]
        _ = (∑ i ∈ S, f i) + (∑ i ∈ S.map J.toEmbedding, f i) := Finset.sum_union hdisj
        _ = 2 * ∑ i ∈ S, f i := by rw [heq]; ring
    exact ⟨hfull _ hgain, hfull _ hchoose, hfull _ hact⟩
  · -- (4d-1) Paired advantage antisymmetry & self-zero
    intro A R _ ρ U a b
    unfold pairedAdv
    exact ⟨by ring, sub_self _⟩
  · -- (4d-2) Fixed-color negation flips max and min
    intro A s hs f
    apply le_antisymm
    · rw [Finset.sup'_le_iff]
      intro a ha
      exact neg_le_neg (Finset.inf'_le f ha)
    · obtain ⟨a, ha, hmin⟩ := Finset.exists_mem_eq_inf' hs f
      rw [hmin]
      exact Finset.le_sup' (f := fun x => -f x) ha
  · -- (4d-3) Concrete opponent-weight flip counterexample
    dsimp only
    have h1 : pairedAdv (![3 / 4, 1 / 4] : Fin 2 → ℝ)
        (fun a : Fin 2 => if a = 0 then ![1, -1] else ![0, 0]) 0 1 = 1 / 2 := by
      unfold pairedAdv expectedVal avg
      simp [Fin.sum_univ_two]; norm_num
    have h2 : pairedAdv (![1 / 4, 3 / 4] : Fin 2 → ℝ)
        (fun a : Fin 2 => if a = 0 then ![1, -1] else ![0, 0]) 0 1 = -(1 / 2) := by
      unfold pairedAdv expectedVal avg
      simp [Fin.sum_univ_two]; norm_num
    exact ⟨h1, h2, by linarith, by linarith⟩

end Target3

/-! ## Section 4 — Registered Rung-0 `NodeMeta` Entries (3 Nodes) -/

def node_coarse_return_obstruction_and_calibrated_transport : NodeMeta :=
  { decl := ``coarse_return_obstruction_and_calibrated_transport,
    rung := 0, kind := .proven, root := .mathematics,
    title := "COARSE RETURN OBSTRUCTION, CALIBRATED O(D) TRANSPORT & MURPHY JOINT RELIABILITY/RESOLUTION DECOMPOSITION: proves scalar returnSpec risk-change identity and full a > 0 sign trichotomy (<, =, >), B = 0 tie invariance, A ≤ 0 < B universal harm, optimal convex gain max 0 (min 1 (A/B)), vector risk-change identity with a > 0 strict-benefit iff, and varying-gain stratum test; local O(D) covariance (incl. reflections) of transported residual d_i = ∑ t_ij U_ij v_j - p_i, precision/correlation corollary (V_p/(V_p+V_b), zero-gain boundary C ≥ V_p), and idempotent projector complement invariance (I - P)(p + a P(b - p)) = (I - P) p; finite cell-constant risk difference, conditional-mean calibration, nested conditional-mean gain E[(μ_enr - μ_loc)²], Murphy identity L_v = Var(y) - D_v + C_v and exact joint reliability/loss iff C_p - C_q > max(0, D_p - D_q); plus all §4.1 finite witnesses (opposing-sign 1/16 vs 9/16 vs 1/4 vs 25/256 vs 1/64, mis-scaling A = 1/16, B = 5/32, four-event reliability vs loss contrast, balanced zero-gain control) and an embedded fixed-axis blockAvgRead evaluated directly on the living Spine.clr excessSeq pair partitions of BOTH livingK0 and livingK1",
    paper := "docs/RECURSIVE_COHERENCE_RETURN_LAWS.md (§1); docs/RECURSIVE_COHERENCE_RETURN_AND_CROSS_TRACK_DIAGNOSIS.md (§4.1)" }

def node_living_threshold_connectivity_and_excess_separation : NodeMeta :=
  { decl := ``living_threshold_connectivity_and_excess_separation,
    rung := 0, kind := .proven, root := .mathematics,
    title := "LIVING THRESHOLD CONNECTIVITY CUT OBSTRUCTION & AFFINE-INVARIANT ANISOTROPIC EXCESS SEPARATION: proves cutSpec (connectivity ↔ nontrivial cut crossing), no-merge iff no distinct passing edge, nativeQuotEdge symmetry/support and exact isGlobalHalt/isNoMerge equivalences on blocksOf part, uniform-bulk dominance (K_iso - ε ≥ τ), spanning-subgraph sufficiency, and 4-site spanning-path refutation of scalar-mean inference (connected at τ = 3/4 with mean 1/2); proves affineSpec and ifaceMean-centered anisotropic excess equivalence on excessEdge, full excessSeq and acceptedDepth invariance under microscopic u*K + v (u > 0), IsPartition preservation (nonempty disjoint covering blocks) and strict non-global coarsening (1 < card_next < card_prev, acceptedIncrOf = 1) on symmetric graphs, > 2ε perturbation-margin robustness, and exact iff fiber recovery both abstractly and directly on excessStepOf/acceptedIncrOf; constructs the 8-site living Spine.clr witness (Fin 2 × Fin 2 × Fin 2, η = 1/100, r = 2, aligned common nonzero rotation with direct gaugeAlign = 1, raw 0.6 collapses globally while excess 1/2 yields exact 8 → 4 → 2 at both t = 0 and t = 1 without planted labels); and preserves the negative 4-site spanning-path global-halt witness (ifaceLo = 1, ifaceHi = 3, isGlobalHalt, acceptedDepth = 0) and universal flat-graph abstention",
    paper := "docs/RECURSIVE_COHERENCE_RETURN_LAWS.md (§2); docs/RECURSIVE_COHERENCE_RETURN_AND_CROSS_TRACK_DIAGNOSIS.md (§4.2)" }

def node_centered_eligibility_survival_and_selective_arbitration : NodeMeta :=
  { decl := ``centered_eligibility_survival_and_selective_arbitration,
    rung := 0, kind := .proven, root := .mathematics,
    title := "CENTERED ELIGIBILITY SURVIVAL, CONTROLLED BAND CONTRACTION, COST-SENSITIVE SELECTIVE GATING & SYMMETRIC ARBITRATION: proves general avg_live_formula and centeredSpec on Spine.clr and Foundation.Bessel.R0 (showing E[a] = 0 leaves strictly negative unsigned upkeep -η E|a|(2/r)k < 0 on isolated eligibility whenever η, r, k, E|a| > 0, combined conditional-mean equilibrium (cos θ + E[a])R₀(k) = (1 + E|a|)(2k/r), global and cellwise conditional previsible centering iff, and (-1, -1, 2) unit-clipping mean -1/3 < 0); proves negative-streak geometric decay to 0 vs one-step centered balance at K = 1 with nonzero motion ±R₀(1)/20; proves pathwise positive-band invariance and literal product-space n-step second-moment contraction plus the explicit controlled moving witness on [3/4, 5/4] with declared external regulating work ctrlRegWork (zero claim of unregulated contraction); and proves gateSpec, H-measurable cellwise gateSpec, exact benefit iff E[g D] > 0, gateRule-driven 4-state positive (0 < 1/4 < 3/4, E[g] = 1/4) vs reversed-loss negative (1/4 > 0) and saturation witnesses, orbit equivariance of gateRule and argmaxSet plus general finite-sum role-balanced reindexing (equal half-gain, half-chosen-loss, half-activation, and 2×half full-space decomposition), antisymmetric paired advantage, and the (1, -1) vs (0, 0) opponent-weight flip counterexample",
    paper := "docs/RECURSIVE_COHERENCE_RETURN_LAWS.md (§3); docs/RECURSIVE_COHERENCE_RETURN_AND_CROSS_TRACK_DIAGNOSIS.md (§4.3)" }

end
end Foundation.Rung0.RecursiveCoherenceReturnLaws
