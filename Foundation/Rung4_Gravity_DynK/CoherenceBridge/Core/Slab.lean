/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Slab`
- Milestone: `CB-003B` (Open 5D gauge-slab transverse spectrum & wall residues)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/Slab.lean`, sha256 `4e25c15ddcecb426e45f0e675ebfb263d14482b463d865dd6e250abe0f692c64`)
- Declarations: `12` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003B. Conditional transverse sector of an open slab. The layer index
runs from 0 to n inclusive. Only k 0, ..., k (n-1) and m 0, ..., m n
enter. This is a real, linearized normal-mode calculation at a specified
background. It does not derive a microscopic gauge action or its dynamics.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.Slab
noncomputable section
open Finset

/-- Flux across the cut immediately before layer i. The two exterior
cuts have zero flux, including when there is only one layer. -/
def flux (n : ℕ) (k u : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | i + 1 => if i < n then k i * (u (i+1) - u i) else 0

def laplacian (n : ℕ) (k u : ℕ → ℝ) (i : ℕ) :=
  flux n k u i - flux n k u (i+1)

/-- Generalized eigen-equation L u = t M u. Includes the trivial solution. -/
def Solves (n : ℕ) (k m : ℕ → ℝ) (t : ℝ) (u : ℕ → ℝ) : Prop :=
  ∀ i ≤ n, laplacian n k u i = t * m i * u i

def NontrivialOn (n : ℕ) (u : ℕ → ℝ) : Prop := ∃ i ≤ n, u i ≠ 0

def normSq (n : ℕ) (m u : ℕ → ℝ) := ∑ i ∈ range (n+1), m i * (u i)^2

/-- Squared overlap for a unit source and readout both at layer zero. -/
def wallResidue (n : ℕ) (m u : ℕ → ℝ) := (u 0)^2 / normSq n m u

variable {n : ℕ} {k m u v : ℕ → ℝ} {t : ℝ}

/-- For fixed t, the first row fixes the next amplitude, then each
interior row does the same. Values beyond the slab are unconstrained. -/
theorem wall_determines (hk : ∀ i < n, 0 < k i)
    (hu : Solves n k m t u) (hv : Solves n k m t v) (hw : u 0 = v 0) :
    ∀ i ≤ n, u i = v i := by
  have step : ∀ i ≤ n, u i = v i ∧ flux n k u i = flux n k v i := by
    intro i
    induction i with
    | zero => exact fun _ => ⟨hw, rfl⟩
    | succ i ih =>
      intro hi
      have h : i < n := hi
      obtain ⟨ha, hf⟩ := ih h.le
      have hf' : flux n k u (i+1) = flux n k v (i+1) := by
        have a := hu i h.le
        have b := hv i h.le
        unfold laplacian at a b
        rw [ha, hf] at a
        exact sub_right_injective (a.trans b.symm)
      refine ⟨?_, hf'⟩
      simp only [flux, if_pos h, ha] at hf'
      exact sub_left_injective (mul_left_cancel₀ (hk i h).ne' hf')
  exact fun i hi => (step i hi).1

theorem wall_ne_zero (hk : ∀ i < n, 0 < k i)
    (hu : Solves n k m t u) (hn : NontrivialOn n u) : u 0 ≠ 0 := by
  intro h
  have hz : Solves n k m t (fun _ => 0) := by
    have hf : ∀ i, flux n k (fun _ => 0) i = 0 := by
      intro i
      cases i <;> simp [flux]
    simp [Solves, laplacian, hf]
  obtain ⟨i, hi, ha⟩ := hn
  exact ha (wall_determines hk hu hz h i hi)

/-- Exactly the uniform profiles solve the zero-mode equation. -/
theorem kernel_iff (hk : ∀ i < n, 0 < k i) :
    Solves n k m 0 u ↔ ∀ i ≤ n, u i = u 0 := by
  have uniform : ∀ v : ℕ → ℝ, (∀ i ≤ n, v i = v 0) → Solves n k m 0 v := by
    intro v h
    have hf : ∀ i, flux n k v i = 0 := by
      intro i
      cases i with
      | zero => rfl
      | succ i =>
        by_cases hi : i < n
        · simp [flux, hi, h (i+1) hi, h i hi.le]
        · simp [flux, hi]
    simp [Solves, laplacian, hf]
  exact ⟨fun hu => wall_determines hk hu (uniform (fun _ => u 0) (by simp)) rfl,
    uniform u⟩

/-- Discrete integration by parts. Both boundary terms vanish. -/
theorem green_identity :
    ∑ i ∈ range (n+1), v i * laplacian n k u i =
      ∑ i ∈ range n, k i * (u (i+1) - u i) * (v (i+1) - v i) := by
  simp only [laplacian, mul_sub, sum_sub_distrib]
  rw [sum_range_succ', sum_range_succ (fun i => v i * flux n k u (i+1))]
  simp only [flux, lt_self_iff_false, if_false, mul_zero, add_zero]
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro i hi
  rw [if_pos (mem_range.mp hi)]
  ring

theorem energy_identity (hu : Solves n k m t u) :
    t * normSq n m u = ∑ i ∈ range n, k i * (u (i+1) - u i)^2 := by
  simp only [pow_two, ← mul_assoc (k _)]
  rw [← green_identity, normSq, mul_sum]
  refine sum_congr rfl ?_
  intro i hi
  rw [hu i (Nat.lt_succ_iff.mp (mem_range.mp hi))]
  ring

theorem normSq_pos (hm : ∀ i ≤ n, 0 < m i) (hn : NontrivialOn n u) :
    0 < normSq n m u := by
  obtain ⟨i, hi, ha⟩ := hn
  exact sum_pos' (fun j hj =>
    mul_nonneg (hm j (Nat.lt_succ_iff.mp (mem_range.mp hj))).le (sq_nonneg _))
    ⟨i, mem_range.mpr (Nat.lt_succ_iff.mpr hi), mul_pos (hm i hi) (sq_pos_of_ne_zero ha)⟩

theorem eigenvalue_nonneg (hk : ∀ i < n, 0 < k i) (hm : ∀ i ≤ n, 0 < m i)
    (hu : Solves n k m t u) (hn : NontrivialOn n u) : 0 ≤ t := by
  apply le_of_mul_le_mul_right _ (normSq_pos hm hn)
  rw [zero_mul, energy_identity hu]
  exact sum_nonneg fun i hi => mul_nonneg (hk i (mem_range.mp hi)).le (sq_nonneg _)

theorem nonuniform_pos (hk : ∀ i < n, 0 < k i) (hm : ∀ i ≤ n, 0 < m i)
    (hu : Solves n k m t u) (hn : NontrivialOn n u) (hd : ∃ i ≤ n, u i ≠ u 0) :
    0 < t := by
  refine lt_of_le_of_ne (eigenvalue_nonneg hk hm hu hn) ?_
  intro h
  subst t
  obtain ⟨i, hi, ha⟩ := hd
  exact ha ((kernel_iff hk).mp hu i hi)

theorem residue_pos (hk : ∀ i < n, 0 < k i) (hm : ∀ i ≤ n, 0 < m i)
    (hu : Solves n k m t u) (hn : NontrivialOn n u) : 0 < wallResidue n m u :=
  div_pos (sq_pos_of_ne_zero (wall_ne_zero hk hu hn)) (normSq_pos hm hn)

theorem zero_residue (hk : ∀ i < n, 0 < k i)
    (hu : Solves n k m 0 u) (hn : NontrivialOn n u) :
    wallResidue n m u = 1 / ∑ i ∈ range (n+1), m i := by
  have he : normSq n m u = (∑ i ∈ range (n+1), m i) * (u 0)^2 := by
    rw [normSq, sum_mul]
    refine sum_congr rfl ?_
    intro i hi
    rw [(kernel_iff hk).mp hu i (Nat.lt_succ_iff.mp (mem_range.mp hi))]
  rw [wallResidue, he]
  simpa only [one_mul] using mul_div_mul_right 1 (∑ i ∈ range (n+1), m i)
    (pow_ne_zero 2 (wall_ne_zero hk hu hn))

/-- A layer-independent positive lower bound on inertia suffices for this suppression bound. -/
theorem zero_residue_bound (hk : ∀ i < n, 0 < k i)
    (hu : Solves n k m 0 u) (hn : NontrivialOn n u)
    {a : ℝ} (ha : 0 < a) (hm : ∀ i ≤ n, a ≤ m i) :
    wallResidue n m u ≤ 1 / (((n : ℝ) + 1) * a) := by
  rw [zero_residue hk hu hn]
  apply one_div_le_one_div_of_le (by positivity)
  calc
    _ = ∑ _i ∈ range (n+1), a := by simp
    _ ≤ _ := sum_le_sum fun i hi => hm i (Nat.lt_succ_iff.mp (mem_range.mp hi))

/-- Each open vertical chain admits a gauge parameter anchored at the wall.
This additive statement applies componentwise to linearized connections and
does not say that mixed plaquette curvature vanishes. -/
theorem open_gauge {G : Type*} [AddCommGroup G] (n : ℕ) (A : ℕ → G) :
    ∃ χ : ℕ → G, χ 0 = 0 ∧ ∀ i < n, χ (i+1) - χ i = A i := by
  refine ⟨fun j => ∑ i ∈ range j, A i, by simp, ?_⟩
  intro i _
  simp [sum_range_succ]

#print axioms wall_determines
#print axioms wall_ne_zero
#print axioms kernel_iff
#print axioms green_identity
#print axioms energy_identity
#print axioms normSq_pos
#print axioms eigenvalue_nonneg
#print axioms nonuniform_pos
#print axioms residue_pos
#print axioms zero_residue
#print axioms zero_residue_bound
#print axioms open_gauge

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_wall_determines : NodeMeta :=
  { decl := ``wall_determines,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: quadratic open-slab transfer operator; SCOPE: boundary-value determination", "PROVENANCE: lock-introduced (CB-003B, sha256=4e25c15ddcecb426)"],
    title := "CB-003B [lock-introduced] — Open gauge-slab wall values determine interior mode",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Slab.lean" }

def node_energy_identity : NodeMeta :=
  { decl := ``energy_identity,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: open-slab symmetric quadratic form; SCOPE: nonnegativity of slab spectrum", "PROVENANCE: lock-introduced (CB-003B, sha256=4e25c15ddcecb426)"],
    title := "CB-003B [lock-introduced] — Quadratic open-slab Dirichlet energy identity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Slab.lean" }

def node_residue_pos : NodeMeta :=
  { decl := ``residue_pos,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: open-slab Green matrix; SCOPE: spectral weight positivity", "PROVENANCE: lock-introduced (CB-003B, sha256=4e25c15ddcecb426)"],
    title := "CB-003B [lock-introduced] — Positivity of open-slab wall spectral residues",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Slab.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.Slab
