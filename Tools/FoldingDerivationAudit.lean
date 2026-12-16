/-
Standalone audit of the Module 99/100 interface. No changes to the proof registry.
From the repository root after building Module 100:
  lake env lean -DwarningAsError=true Tools/FoldingDerivationAudit.lean
-/
import Foundation.Rung3_Biology.MultiScaleBlockRotorCoarseToFineFolding
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.ProjectedAscent

set_option autoImplicit false

namespace FoldingDerivationAudit

open Foundation.Bessel (I0 R0 hasDerivAt_log_I0)
open Foundation.Rung0 (clrDrift R0_lt_one)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1_eq_R0)
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing

/-- Both actual potentials generate the same scalar CLR velocity using their respective
mobilities. Compare their partial derivatives at unit energy scale under the *same*
alignment coordinate. No identification of microscopic phases with residue geometry. -/
theorem same_drift_distinct_alignment_response (η r c K : ℝ)
    (hη : 0 < η) (hr : 0 < r) (hK : 0 < K) :
    let A := fun a k => clrCost r k - a * k
    let B := edgeClrPotential r;
    -(clrMobility η K) * deriv (A c) K = alignedCliffordCLR_U1 η r c K ∧
    -η * deriv (B c) K = alignedCliffordCLR_U1 η r c K ∧
    deriv (fun a => A a K) c = -K ∧
    deriv (fun a => B a K) c = -Real.log (I0 K) ∧
    -K < -Real.log (I0 K) := by
  have hd : HasDerivAt (fun k => clrCost r k - c * k) (clrCostSlope r K - c) K := by
    have h := (clrCost_hasDerivAt r K hK).sub ((hasDerivAt_id' K).const_mul c)
    rw [mul_one] at h
    exact h
  have hclr : alignedCliffordCLR_U1 η r c K = clrDrift η r c K := by
    unfold alignedCliffordCLR_U1 clrDrift
    rw [R_U1_eq_R0]
  have hg (k : ℝ) : HasDerivAt (fun t => t - Real.log (I0 t)) (1 - R0 k) k :=
    (hasDerivAt_id' k).sub (hasDerivAt_log_I0 k)
  have hmono : StrictMono (fun t => t - Real.log (I0 t)) := by
    apply strictMono_of_deriv_pos
    intro k
    rw [(hg k).deriv]
    exact sub_pos.mpr (R0_lt_one k)
  dsimp only
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [hd.deriv, hclr, clrDrift_eq_mobility_form η r c K hK hr.ne']
  · rw [(edgeClrPotential_hasDerivAt_K hη.ne' r c K).deriv]
    field_simp
  · simp
  · simp [edgeClrPotential]
  · have h := hmono hK
    simp only [log_I0_zero] at h
    linarith

section Geometry
variable {d m : ℕ} (U : (Fin d → ℝ) → ℝ) (Λ r : Fin m → ℝ)
    (c : Fin m → (Fin d → ℝ) → ℝ)

/-- All fixed-shape energy differences between couplings survive arbitrary geometry
corrections. In particular the full ordering and set of minimizing couplings survive. -/
theorem fixed_shape_differences (H : (Fin d → ℝ) → ℝ) (x : Fin d → ℝ) (K L : Fin m → ℝ) :
    livingPolypeptideEnergy (fun z => U z + H z) Λ r c x K -
    livingPolypeptideEnergy (fun z => U z + H z) Λ r c x L =
    livingPolypeptideEnergy U Λ r c x K - livingPolypeptideEnergy U Λ r c x L := by
  unfold livingPolypeptideEnergy
  ring

/-- For any two different coordinate vectors, even a correction affine in one coordinate
can prescribe any signed energy gap while preserving the differences above. This is an
identifiability result for the unrestricted interface, not a proposed molecular potential. -/
theorem arbitrary_shape_gap (x y : Fin d → ℝ) (hne : x ≠ y) (K L : Fin m → ℝ) (gap : ℝ) :
    ∃ (i : Fin d) (b : ℝ),
      let V := fun z : Fin d → ℝ => U z + b * (z i - x i)
      livingPolypeptideEnergy V Λ r c y L - livingPolypeptideEnergy V Λ r c x K = gap := by
  obtain ⟨i, hi⟩ : ∃ i, y i ≠ x i := by
    by_contra! h
    exact hne (funext h).symm
  refine ⟨i, (gap - livingPolypeptideEnergy U Λ r c y L +
    livingPolypeptideEnergy U Λ r c x K) / (y i - x i), ?_⟩
  dsimp only [livingPolypeptideEnergy]
  rw [div_mul_cancel₀ _ (sub_ne_zero.mpr hi)]
  ring
end Geometry

#print axioms same_drift_distinct_alignment_response
#print axioms fixed_shape_differences
#print axioms arbitrary_shape_gap

end FoldingDerivationAudit

namespace FoldingDerivationAudit
open Lean

/-- Follow the compiled types and bodies of project constants, including auxiliaries.
A hit may be a type, a bundled result, or an actual use in a proof. -/
private def reachable (env : Environment) (modules : Array Name) (root : Name) : MetaM NameSet := do
  let mut todo := #[root]
  let mut seen := NameSet.empty.insert root
  let mut i := 0
  while i < todo.size do
    let n := todo[i]!
    i := i + 1
    let some info := env.find? n | throwError "Missing declaration {n}"
    for dep in info.getUsedConstantsAsSet.toList do
      if seen.contains dep then continue
      let some idx := env.getModuleIdxFor? dep | continue
      if (`Foundation).isPrefixOf modules[idx.toNat]! then
        seen := seen.insert dep
        todo := todo.push dep
  return seen

private def targets : Array Name := #[
  ``Foundation.Rung0.CliffordMotherPrimitive.R_U1,
  ``Foundation.Rung0.Spine.clr,
  ``Foundation.Rung0.capital,
  ``Foundation.Rung0.motherEnergy,
  ``Foundation.Rung0.CliffordMotherPrimitive.cliffordMotherEnergy,
  ``Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing.livingPolypeptideEnergy]

private def inventory : MetaM Unit := do
  let env := (← getEnv).setExporting false
  let modules := env.header.moduleNames
  let mut roots := #[]
  for (mod, ns) in #[
      (`Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing,
       `Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing),
      (`Foundation.Rung3_Biology.MultiScaleBlockRotorCoarseToFineFolding,
       `Foundation.Rung3.MultiScaleBlockRotorCoarseToFineFolding)] do
    let some idx := env.getModuleIdx? mod | throwError "Missing module {mod}"
    for decl in env.header.moduleData[idx.toNat]!.constants do
      if let .thmInfo t := decl then
        if t.name.getPrefix == ns && !t.name.isInternal then
          roots := roots.push t.name
  unless roots.size == 39 do throwError "Check public theorem scope, found {roots.size}"
  let allowed := #[`propext, `Classical.choice, `Quot.sound]
  for proof in #[``same_drift_distinct_alignment_response, ``fixed_shape_differences,
                 ``arbitrary_shape_gap] do
    for ax in ← Lean.collectAxioms proof do
      unless allowed.contains ax do throwError "Unexpected axiom {ax} for {proof}"
  IO.println ("theorem\t" ++ String.intercalate "\t" (targets.toList.map (·.getString!)))
  for root in roots.qsort Name.lt do
    for ax in ← Lean.collectAxioms root do
      unless allowed.contains ax do throwError "Unexpected axiom {ax} for {root}"
    let seen ← reachable env modules root
    let row := targets.toList.map fun n => if seen.contains n then "1" else "0"
    IO.println (root.toString ++ "\t" ++ String.intercalate "\t" row)

-- Unbounded heartbeats only for the read-only environment walk.
set_option maxHeartbeats 0 in
#eval inventory

end FoldingDerivationAudit
