import Foundation.Meta
import Foundation.Rung0_Substrate.GeometryOfNumber.Choice
import Foundation.Rung0_Substrate.GeometryOfNumber.Counterexample
import Foundation.Rung0_Substrate.GeometryOfNumber.Cutoff
import Foundation.Rung0_Substrate.GeometryOfNumber.FiniteDimension
import Foundation.Rung0_Substrate.GeometryOfNumber.Impulse
import Foundation.Rung0_Substrate.GeometryOfNumber.Operations
import Foundation.Rung0_Substrate.GeometryOfNumber.PhaseResponse
import Foundation.Rung0_Substrate.GeometryOfNumber.Position
import Foundation.Rung0_Substrate.GeometryOfNumber.Prime
import Foundation.Rung0_Substrate.GeometryOfNumber.PrimeSymmetry
import Foundation.Rung0_Substrate.GeometryOfNumber.ProductEnergy
import Foundation.Rung0_Substrate.GeometryOfNumber.ProductFlow
import Foundation.Rung0_Substrate.GeometryOfNumber.Readout
import Foundation.Rung0_Substrate.GeometryOfNumber.Reversal
import Foundation.Rung0_Substrate.GeometryOfNumber.RingContrast
import Foundation.Rung0_Substrate.GeometryOfNumber.ScaleRigidity
import Foundation.Rung0_Substrate.GeometryOfNumber.Triangle

/-! Public geometry-of-number declarations for the Foundation registry. -/

namespace Foundation.GeometryOfNumber

open Foundation.Meta

/-! ## Choice -/

def node_candidate_eq_gram : NodeMeta :=
  { decl := ``candidate_eq_gram, rung := 0, kind := .proven, root := .mathematics,
    title := "A candidate product reads a common-frame Gram entry" }

def node_collapsed_candidates : NodeMeta :=
  { decl := ``collapsed_candidates, rung := 0, kind := .proven, root := .mathematics,
    title := "A collapsed code ties every candidate" }

def node_triangle_candidates : NodeMeta :=
  { decl := ``triangle_candidates, rung := 0, kind := .proven, root := .mathematics,
    title := "An equilateral code separates correct and incorrect candidates" }

def node_equal_fit_different_margin : NodeMeta :=
  { decl := ``equal_fit_different_margin, rung := 0, kind := .proven, root := .mathematics,
    title := "Equal true fits can have distinct margins against every wrong candidate" }

/-! ## Counterexample -/

def node_box_reversal : NodeMeta :=
  { decl := ``box_reversal, rung := 0, kind := .proven, root := .mathematics,
    title := "A four-axis exchange reverses the operand-slot ordering" }

/-! ## Cutoff -/

def node_swap_product_le : NodeMeta :=
  { decl := ``swap_product_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Assigning the larger exponent to the smaller base cannot increase the product" }

def node_cutoff_card_le : NodeMeta :=
  { decl := ``cutoff_card_le, rung := 0, kind := .proven, root := .mathematics,
    title := "Single-exchange injection compares eligible partner counts" }

def node_cutoff_slots_le : NodeMeta :=
  { decl := ``cutoff_slots_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The single-exchange bound includes both operand slots of squares" }

def node_cutoff_slots_lt : NodeMeta :=
  { decl := ``cutoff_slots_lt, rung := 0, kind := .proven, root := .mathematics,
    title := "A square straddling the cutoff gives a strict slot inequality" }

/-! ## FiniteDimension -/

def node_distance_le_spread : NodeMeta :=
  { decl := ``distance_le_spread, rung := 0, kind := .proven, root := .mathematics,
    title := "A uniform spread bound controls distances in a proper metric space" }

def node_equal_prime_distances_collapse : NodeMeta :=
  { decl := ``equal_prime_distances_collapse, rung := 0, kind := .proven, root := .mathematics,
    title := "Equidistant primes collapse in finite dimension" }

/-! ## Impulse -/

def node_impulse_invariant : NodeMeta :=
  { decl := ``impulse_invariant, rung := 0, kind := .proven, root := .mathematics,
    title := "Signed corrections preserve additive coordinates" }

def node_additive_impulse_fixed : NodeMeta :=
  { decl := ``additive_impulse_fixed, rung := 0, kind := .proven, root := .mathematics,
    title := "An additive endpoint reached from an additive input by signed corrections is fixed" }

def node_impulse_rows_iff : NodeMeta :=
  { decl := ``impulse_rows_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Two endpoint conditions characterize rows invisible to every impulse" }

def node_single_product_impulse : NodeMeta :=
  { decl := ``single_product_impulse, rung := 0, kind := .proven, root := .mathematics,
    title := "One distinct-site product fixes the impulse under endpoint constraints" }

def node_power_chain_impulse : NodeMeta :=
  { decl := ``power_chain_impulse, rung := 0, kind := .proven, root := .mathematics,
    title := "A square and a product fix the three-site response under endpoint constraints" }

/-! ## Operations -/

def node_step_count_iff : NodeMeta :=
  { decl := ``step_count_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "Observing the dilated step once identifies its count" }

def node_dilate_successor : NodeMeta :=
  { decl := ``dilate_successor, rung := 0, kind := .proven, root := .mathematics,
    title := "Dilation intertwines successor with repeated successor" }

def node_unique_step_count : NodeMeta :=
  { decl := ``unique_step_count, rung := 0, kind := .proven, root := .mathematics,
    title := "The dilation step count is unique" }

def node_dilate_successor_ne : NodeMeta :=
  { decl := ``dilate_successor_ne, rung := 0, kind := .proven, root := .mathematics,
    title := "Dilation greater than one does not commute with successor" }

def node_shared_group_code_trivial : NodeMeta :=
  { decl := ``shared_group_code_trivial, rung := 0, kind := .proven, root := .mathematics,
    title := "One group operation for both laws collapses the positive-integer code" }

def node_shared_multiplier_square : NodeMeta :=
  { decl := ``shared_multiplier_square, rung := 0, kind := .proven, root := .mathematics,
    title := "Four exact multiplier actions close a path square" }

def node_shared_multipliers_commute : NodeMeta :=
  { decl := ``shared_multipliers_commute, rung := 0, kind := .proven, root := .mathematics,
    title := "Shared linear multipliers commute on a spanning family of complete starts" }

/-! ## PhaseResponse -/

def node_probePhase_tangent : NodeMeta :=
  { decl := ``probePhase_tangent, rung := 0, kind := .proven, root := .mathematics,
    title := "The tangent of the prescribed phase perturbation" }

def node_probePhase_recover : NodeMeta :=
  { decl := ``probePhase_recover, rung := 0, kind := .proven, root := .mathematics,
    title := "The unit-phase tangent readout recovers the supplied probe coefficient" }

def node_probePhase_triad : NodeMeta :=
  { decl := ``probePhase_triad, rung := 0, kind := .proven, root := .mathematics,
    title := "A coordinated phase probe preserves the full complex triad" }

def node_probePhase_factorization : NodeMeta :=
  { decl := ``probePhase_factorization, rung := 0, kind := .proven, root := .mathematics,
    title := "A supplied factorization column is invisible to the product check" }

def node_closed_step_tangent_zero : NodeMeta :=
  { decl := ``closed_step_tangent_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "A differentiable step closing at a fixed nonzero period has zero tangent" }

/-! ## Position -/

def node_pooled_permutation : NodeMeta :=
  { decl := ``pooled_permutation, rung := 0, kind := .proven, root := .mathematics,
    title := "Additive pooling cannot distinguish token permutations" }

def node_pooled_error_bound : NodeMeta :=
  { decl := ``pooled_error_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Permuted inputs incur at least half the target separation" }

def node_hundreds_units_error : NodeMeta :=
  { decl := ``hundreds_units_error, rung := 0, kind := .proven, root := .mathematics,
    title := "Two specified tokenizations force a worst error of at least 99" }

/-! ## Prime -/

def node_prime_cycle_separation : NodeMeta :=
  { decl := ``prime_cycle_separation, rung := 0, kind := .proven, root := .mathematics,
    title := "A nontrivial prime-period step separates every position before return" }

def node_closed_phase_sum_zero : NodeMeta :=
  { decl := ``closed_phase_sum_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "A nontrivial closed complex step has zero cycle sum" }

/-! ## PrimeSymmetry -/

def node_renameFactors_prime : NodeMeta :=
  { decl := ``renameFactors_prime, rung := 0, kind := .proven, root := .mathematics,
    title := "Renaming factors sends each prime to its designated image" }

def node_determined_by_primes : NodeMeta :=
  { decl := ``determined_by_primes, rung := 0, kind := .proven, root := .mathematics,
    title := "Prime images determine a multiplicative map preserving zero and one" }

def node_renameFactors_inverse : NodeMeta :=
  { decl := ``renameFactors_inverse, rung := 0, kind := .proven, root := .mathematics,
    title := "Undoing a prime permutation recovers every natural" }

def node_liftPrimes_prime : NodeMeta :=
  { decl := ``liftPrimes_prime, rung := 0, kind := .proven, root := .mathematics,
    title := "Lifting a prime permutation realizes its prescribed action on primes" }

def node_preserves_primality : NodeMeta :=
  { decl := ``preserves_primality, rung := 0, kind := .proven, root := .mathematics,
    title := "Multiplication symmetries preserve primality in both directions" }

def node_multiplication_symmetries : NodeMeta :=
  { decl := ``multiplication_symmetries, rung := 0, kind := .proven, root := .mathematics,
    title := "Multiplication symmetries correspond bijectively to permutations of primes" }

def node_swap_preserves_relations : NodeMeta :=
  { decl := ``swap_preserves_relations, rung := 0, kind := .proven, root := .mathematics,
    title := "Prime swaps preserve multiplication and divisibility" }

def node_swap_involutive : NodeMeta :=
  { decl := ``swap_involutive, rung := 0, kind := .proven, root := .mathematics,
    title := "A lifted prime swap is an involution" }

def node_swap_breaks_order : NodeMeta :=
  { decl := ``swap_breaks_order, rung := 0, kind := .proven, root := .mathematics,
    title := "Swapping distinct ordered primes violates monotonicity" }

def node_cutoff_breaks_swap : NodeMeta :=
  { decl := ``cutoff_breaks_swap, rung := 0, kind := .proven, root := .mathematics,
    title := "A cutoff between matching prime powers breaks a prime swap" }

def node_invariant_constant_on_primes : NodeMeta :=
  { decl := ``invariant_constant_on_primes, rung := 0, kind := .proven, root := .mathematics,
    title := "An invariant scalar assignment is constant across primes" }

def node_invariant_prime_pairs : NodeMeta :=
  { decl := ``invariant_prime_pairs, rung := 0, kind := .proven, root := .mathematics,
    title := "An invariant pair assignment is constant on distinct prime pairs" }

def node_order_rigid : NodeMeta :=
  { decl := ``order_rigid, rung := 0, kind := .proven, root := .mathematics,
    title := "A strictly increasing bijection of naturals is the identity" }

def node_successor_rigid : NodeMeta :=
  { decl := ``successor_rigid, rung := 0, kind := .proven, root := .mathematics,
    title := "A multiplication symmetry respecting successor is the identity" }

/-! ## ProductEnergy -/

def node_product_half_weight : NodeMeta :=
  { decl := ``product_half_weight, rung := 0, kind := .proven, root := .mathematics,
    title := "Each orientation of a unit product link carries half the nonnegative weight" }

def node_product_cartesian : NodeMeta :=
  { decl := ``product_cartesian, rung := 0, kind := .proven, root := .rooted,
    title := "A reciprocal Cartesian pair counts the negative weighted product once" }

def node_cycle_cartesian : NodeMeta :=
  { decl := ``cycle_cartesian, rung := 0, kind := .proven, root := .rooted,
    title := "Every unit cube root gives the same energy on true products" }

def node_clifford_polar_cartesian : NodeMeta :=
  { decl := ``clifford_polar_cartesian, rung := 0, kind := .proven, root := .rooted,
    title := "The polar Clifford graph equals the Cartesian spine energy through the matrix primitive" }

def node_triEnergy_eq_product : NodeMeta :=
  { decl := ``triEnergy_eq_product, rung := 0, kind := .proven, root := .rooted,
    title := "The triad energy is the negative weighted sum of arithmetic product bonds" }

def node_matrix_product_table : NodeMeta :=
  { decl := ``matrix_product_table, rung := 0, kind := .proven, root := .rooted,
    title := "Reciprocal matrix mother energies sum to the shared table triad energy" }

def node_clifford_product_table : NodeMeta :=
  { decl := ``clifford_product_table, rung := 0, kind := .proven, root := .rooted,
    title := "Reciprocal Clifford mother energies sum to the same table triad energy" }

def node_product_phase : NodeMeta :=
  { decl := ``product_phase, rung := 0, kind := .proven, root := .rooted,
    title := "The phase product has the cosine of the spine bond argument" }

def node_product_freeCapital : NodeMeta :=
  { decl := ``product_freeCapital, rung := 0, kind := .proven, root := .rooted,
    title := "The composite edge free capital subtracts one full maintenance cost" }

def node_factor_probe_energy : NodeMeta :=
  { decl := ``factor_probe_energy, rung := 0, kind := .proven, root := .rooted,
    title := "A coordinated factorization probe leaves the reciprocal pair energy unchanged" }

/-! ## ProductFlow -/

def node_incidence_apply : NodeMeta :=
  { decl := ``incidence_apply, rung := 0, kind := .proven, root := .mathematics,
    title := "Each row sums both operand occurrences and subtracts the result" }

def node_rowScore_cos : NodeMeta :=
  { decl := ``rowScore_cos, rung := 0, kind := .proven, root := .mathematics,
    title := "The table score is the cosine of the signed row angle" }

def node_additive_step : NodeMeta :=
  { decl := ``additive_step, rung := 0, kind := .proven, root := .mathematics,
    title := "An incidence gradient step preserves every additive coordinate" }

def node_triForce_phase : NodeMeta :=
  { decl := ``triForce_phase, rung := 0, kind := .proven, root := .mathematics,
    title := "The Cartesian triad force projects to the negative signed phase gradient" }

def node_triEnergy_phase_gradient : NodeMeta :=
  { decl := ``triEnergy_phase_gradient, rung := 0, kind := .proven, root := .rooted,
    title := "The signed incidence gradient gives the triad derivative along every phase tangent" }

def node_tableCapital_eq_sum : NodeMeta :=
  { decl := ``tableCapital_eq_sum, rung := 0, kind := .proven, root := .rooted,
    title := "Shared phase capital sums agreement less maintenance over physical rows" }

def node_tableCapital_eq_freeCapital : NodeMeta :=
  { decl := ``tableCapital_eq_freeCapital, rung := 0, kind := .proven, root := .rooted,
    title := "Triad capital pulls back the reference graph capital on each composite edge" }

def node_tableCapital_derivative : NodeMeta :=
  { decl := ``tableCapital_derivative, rung := 0, kind := .proven, root := .rooted,
    title := "Free capital chain rule for arbitrary phase and coupling velocities at positive strength" }

/-! ## Readout -/

def node_normalized_probe_deriv : NodeMeta :=
  { decl := ``normalized_probe_deriv, rung := 0, kind := .proven, root := .mathematics,
    title := "A normalized component derivative includes the mass correction" }

def node_siteRead_uniform : NodeMeta :=
  { decl := ``siteRead_uniform, rung := 0, kind := .proven, root := .mathematics,
    title := "The uniform input is fixed by the directed triangle" }

def node_first_site_read : NodeMeta :=
  { decl := ``first_site_read, rung := 0, kind := .proven, root := .mathematics,
    title := "The first directed site has an explicit affine response" }

def node_same_read_opposite_response : NodeMeta :=
  { decl := ``same_read_opposite_response, rung := 0, kind := .proven, root := .mathematics,
    title := "Equal baseline outputs can have opposite directed slopes" }

/-! ## Reversal -/

def node_reversed_credit : NodeMeta :=
  { decl := ``reversed_credit, rung := 0, kind := .proven, root := .mathematics,
    title := "Credit for complementary truths sums to one" }

def node_fixed_reversal_mean : NodeMeta :=
  { decl := ``fixed_reversal_mean, rung := 0, kind := .proven, root := .mathematics,
    title := "Fixed predictions average half credit under paired reversal" }

def node_reversal_gain : NodeMeta :=
  { decl := ``reversal_gain, rung := 0, kind := .proven, root := .mathematics,
    title := "Paired reversal gain is exactly the change on reversed cases" }

def node_reversal_change_bound : NodeMeta :=
  { decl := ``reversal_change_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Changed predictions bound the total reversal gain" }

def node_finite_positive_step : NodeMeta :=
  { decl := ``finite_positive_step, rung := 0, kind := .proven, root := .mathematics,
    title := "A finite family of strict inequalities survives small linear perturbations" }

def node_finite_order_nonunique : NodeMeta :=
  { decl := ``finite_order_nonunique, rung := 0, kind := .proven, root := .mathematics,
    title := "Independent product scores survive small perturbations under finite order constraints" }

/-! ## RingContrast -/

def node_matched_ring_cancel : NodeMeta :=
  { decl := ``matched_ring_cancel, rung := 0, kind := .proven, root := .mathematics,
    title := "A matched six-cycle cancels endpoint and absolute-gap terms" }

/-! ## ScaleRigidity -/

def node_power_sandwich_bound : NodeMeta :=
  { decl := ``power_sandwich_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Adjacent power bounds control the error of a logarithmic scale" }

def node_ordered_product_scale : NodeMeta :=
  { decl := ``ordered_product_scale, rung := 0, kind := .proven, root := .mathematics,
    title := "An ordered additive product scale on positive naturals is logarithmic" }

/-! ## Triangle -/

def node_productBond_eq_triad : NodeMeta :=
  { decl := ``productBond_eq_triad, rung := 0, kind := .proven, root := .mathematics,
    title := "The arithmetic Clifford bond equals the real unit triad term" }

def node_productBond_eq_real : NodeMeta :=
  { decl := ``productBond_eq_real, rung := 0, kind := .proven, root := .mathematics,
    title := "The arithmetic Clifford bond reads the real part of the conjugated product" }

def node_productBond_rephase : NodeMeta :=
  { decl := ``productBond_rephase, rung := 0, kind := .proven, root := .mathematics,
    title := "Multiplicative rephasing with unit output preserves the product bond" }

def node_residue_cycle : NodeMeta :=
  { decl := ``residue_cycle, rung := 0, kind := .proven, root := .mathematics,
    title := "Powers of two form an injective three-cycle modulo seven" }

def node_phase_product : NodeMeta :=
  { decl := ``phase_product, rung := 0, kind := .proven, root := .mathematics,
    title := "Cube-root phases respect addition modulo three" }

def node_phase_unit : NodeMeta :=
  { decl := ``phase_unit, rung := 0, kind := .proven, root := .mathematics,
    title := "Unit powers remain unit" }

def node_cycle_bond_perfect : NodeMeta :=
  { decl := ``cycle_bond_perfect, rung := 0, kind := .proven, root := .mathematics,
    title := "Unit cube-root phases satisfy every true product in the cycle" }

def node_turn_conditions : NodeMeta :=
  { decl := ``turn_conditions, rung := 0, kind := .proven, root := .mathematics,
    title := "The explicit turn is a nontrivial unit cube root" }

def node_phaseGram_collapsed : NodeMeta :=
  { decl := ``phaseGram_collapsed, rung := 0, kind := .proven, root := .mathematics,
    title := "The trivial character gives an all-ones Gram matrix" }

def node_phaseGram_triangle : NodeMeta :=
  { decl := ``phaseGram_triangle, rung := 0, kind := .proven, root := .mathematics,
    title := "A nontrivial unit cube root gives the equilateral Gram matrix" }

def node_effective_dimensions : NodeMeta :=
  { decl := ``effective_dimensions, rung := 0, kind := .proven, root := .mathematics,
    title := "Collapsed and triangular Gram matrices have participation ratios one and two" }

end Foundation.GeometryOfNumber
