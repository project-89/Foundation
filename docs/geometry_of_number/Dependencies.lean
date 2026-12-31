import Foundation

/-! Developer check on compiled proof terms. An import or a name in the
statement alone cannot satisfy any of these proof dependencies. -/

open Lean Foundation.GeometryOfNumber Foundation.Rung0
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

run_cmd do
  let env := (← getEnv).setExporting false
  let edges : List (Name × List Name) := [
    (``productBond_eq_triad, [``CliffordMotherPrimitive.reverse_complexToCl02,
      ``CliffordMotherPrimitive.traceCl02_complexToCl02]),
    (``product_cartesian, [``SpineOrganismBridge.cartesianEnergy_pairBond, ``productBond_eq_real]),
    (``matrix_product_table, [``MotherSpine.motherEnergy_u1_eq_cartesianEnergy,
      ``product_cartesian, ``triEnergy_eq_product]),
    (``clifford_polar_cartesian, [``CliffordMotherPrimitive.cliffordBond_cl02_eq_matrixBond,
      ``MotherSpine.motherEnergy_u1_eq_cartesianEnergy]),
    (``clifford_product_table, [``matrix_product_table, ``clifford_polar_cartesian]),
    (``triEnergy_eq_product, [``productBond_eq_triad]),
    (``product_phase, [``matrixBond_scalar_eq_cos,
      ``CliffordMotherPrimitive.cliffordBond_cl02_eq_matrixBond]),
    (``factor_probe_energy, [``probePhase_factorization, ``product_cartesian]),
    (``additive_step, [``impulse_invariant]),
    (``triForce_phase, [``SpineTriad.triEnergy_grad_eq_force, ``SpineTriad.triEnergy_hasDerivAt_line]),
    (``triEnergy_phase_gradient, [``triForce_phase, ``SpineTriad.triEnergy_grad_eq_force]),
    (``tableCapital_eq_freeCapital, [``product_freeCapital, ``triEnergy_eq_product]),
    (``tableCapital_derivative, [``tableCapital_eq_sum, ``JointCoherenceAscent.clrCost_hasDerivAt]),
    (``cycle_clr, [``cycle_bond_perfect, ``alignedCliffordCLR_U1_one_eq]),
    (``triangle_clr, [``triangle_rephase, ``alignedCliffordCLR_U1_eq_clrDrift]),
    (``product_clr, [``alignedCliffordCLR_U1_eq_clrDrift, ``Spine.clr_eq_clrDrift, ``rowScore_cos]),
    (``product_ascent, [``product_clr, ``tableCapital_derivative,
      ``JointCoherenceAscent.clrDrift_eq_mobility_form]),
    (``product_ascent_nonneg, [``product_ascent, ``JointCoherenceAscent.clrMobility_nonneg])]
  let mut count := 0
  for (name, required) in edges do
    let some (.thmInfo info) := env.find? name | throwError "missing theorem {name}"
    let used := info.value.getUsedConstants
    for dep in required do
      unless used.contains dep do throwError "missing proof edge from {name} to {dep}"
      count := count + 1
  logInfo m!"Checked {count} direct dependencies in {edges.length} proof bodies"
