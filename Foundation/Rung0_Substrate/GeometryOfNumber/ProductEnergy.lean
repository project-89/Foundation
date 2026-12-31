import Foundation.Rung0_Substrate.GeometryOfNumber.Triangle
import Foundation.Rung0_Substrate.GeometryOfNumber.PhaseResponse
import Foundation.Rung0_Substrate.ReinforcementGeometry
import Foundation.Rung0_Substrate.SpineOrganismBridge
import Foundation.Rung0_Substrate.SpineCoherenceAscent

/-!
# The product as a reciprocal bond and a moving triad

A row stores (result, first operand, second operand), exactly the order of
the conjugated and two ordinary slots in the triad law. At an instant one
may encode the first operand in a reciprocal complex coupling. Differentiating
with this link held fixed would lose its contribution when that site moves.
-/

namespace Foundation.GeometryOfNumber

open Foundation.Rung0 Foundation.Rung0.CliffordMotherPrimitive
open Foundation.Rung0.SpineGauge Foundation.Rung0.SpineOrganismBridge
open Foundation.Rung0.SpineTriad Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.ReinforcementGeometry (phasor)
open scoped Matrix

noncomputable section

variable {n m : ℕ}

/-- For a nonnegative weight and a unit first operand, each orientation carries
half the physical strength. Off the unit circle it also carries the amplitude. -/
theorem product_half_weight (k : ℝ) (hk : 0 ≤ k) (a : ℂ) (ha : ‖a‖ = 1) :
    Spine.Kr (complexCoupling (pairBond (k * a))) 0 1 = k / 2 ∧
    Spine.Kr (complexCoupling (pairBond (k * a))) 1 0 = k / 2 := by
  simp [Spine.Kr, complexCoupling, pairBond, ha, abs_of_nonneg hk]

/-- The two orientations, including the reverse link, contribute once. -/
theorem product_cartesian (k : ℝ) (a b c : ℂ) :
    cartesianEnergy (pairBond (k * a)) ![c,b] = -(k * productBond a b c) := by
  rw [cartesianEnergy_pairBond, productBond_eq_real]
  change -((star c) * ((↑k * a) * b)).re = _
  rw [show star c * ((↑k * a) * b) = ↑k * (star c * a * b) by ring,
    Complex.re_ofReal_mul]

/-- True products give exactly the same negative energy for every unit
cube root, even though the score of a wrong candidate can differ. -/
theorem cycle_cartesian {u : ℂ} (hc : u ^ 3 = 1) (hu : star u * u = 1)
    (i j : Fin 3) (k : ℝ) :
    cartesianEnergy (pairBond (k * phase u i)) ![phase u (i+j), phase u j] = -k := by
  rw [product_cartesian, cycle_bond_perfect hc hu, mul_one]

/-- A polar connection works for general complex couplings, including zero.
The equality is pointwise in the coupling, with no derivative assumption. -/
theorem clifford_polar_cartesian (C : Fin n → Fin n → ℂ) (w : Fin n → ℂ) :
    cliffordMotherEnergy traceCl02 (Spine.Kr (complexCoupling C))
      (fun i j => complexToCl02 ((complexTwist C i j).toCircle : ℂ))
      (fun i => complexToCl02 (w i)) = cartesianEnergy C w := by
  rw [← MotherSpine.motherEnergy_u1_eq_cartesianEnergy C w]
  unfold cliffordMotherEnergy motherEnergy MotherSpine.u1Connection
  simp only [cliffordBond_cl02_eq_matrixBond]

abbrev Rows (n m : ℕ) := Fin m → Fin n × Fin n × Fin n

def rowScore (T : Rows n m) (w : Fin n → ℂ) (e : Fin m) : ℝ :=
  productBond (w (T e).2.1) (w (T e).2.2) (w (T e).1)

/-- The sign follows from the negative real sum in the spine. -/
theorem triEnergy_eq_product (T : Rows n m) (w : Fin n → ℂ) (k : Fin m → ℝ) :
    triEnergy (fun e => (k e : ℂ)) T w = -∑ e, k e * rowScore T w e := by
  rw [triEnergy, Complex.re_sum]
  congr 1
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [rowScore, productBond_eq_triad, triTerm, triTerm, one_mul,
    mul_assoc, mul_assoc, Complex.re_ofReal_mul, mul_assoc]

def rowCoupling (T : Rows n m) (w : Fin n → ℂ) (k : Fin m → ℝ) (e : Fin m) :=
  pairBond (↑(k e) * w (T e).2.1)

def rowSites (T : Rows n m) (w : Fin n → ℂ) (e : Fin m) : Fin 2 → ℂ :=
  ![w (T e).1, w (T e).2.2]

/-- This is a sum of evaluations on tied site values, allowing arbitrary
repeated indices, multiple products of the same sites and empty tables. -/
theorem matrix_product_table (T : Rows n m) (w : Fin n → ℂ) (k : Fin m → ℝ) :
    (∑ e, motherEnergy (Spine.Kr (complexCoupling (rowCoupling T w k e)))
      (MotherSpine.u1Connection (complexTwist (rowCoupling T w k e)))
      (fun i => !![rowSites T w e i])) = triEnergy (fun e => (k e : ℂ)) T w := by
  rw [triEnergy_eq_product, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [MotherSpine.motherEnergy_u1_eq_cartesianEnergy]
  exact product_cartesian _ _ _ _

theorem clifford_product_table (T : Rows n m) (w : Fin n → ℂ) (k : Fin m → ℝ) :
    (∑ e, cliffordMotherEnergy traceCl02 (Spine.Kr (complexCoupling (rowCoupling T w k e)))
      (fun i j => complexToCl02 ((complexTwist (rowCoupling T w k e) i j).toCircle : ℂ))
      (fun i => complexToCl02 (rowSites T w e i))) = triEnergy (fun e => (k e : ℂ)) T w := by
  rw [← matrix_product_table]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [clifford_polar_cartesian, MotherSpine.motherEnergy_u1_eq_cartesianEnergy]

/-- The spine bond argument is result minus second operand minus twist.
The signed arithmetic row is its negative. Only cosine is even. -/
theorem product_phase (x y z : ℝ) :
    productBond (phasor x) (phasor y) (phasor z) = Real.cos (bondArg x z y) := by
  rw [productBond, cliffordBond_cl02_eq_matrixBond]
  exact matrixBond_scalar_eq_cos z y x

/-- A single edge from the composite operand site to the result site. -/
def productGraph : BondGraph 2 1 := ⟨fun _ => 0, fun _ => 1⟩

/-- Pay maintenance once, even for a square. -/
theorem product_freeCapital (r k x y z : ℝ) :
    freeCapital productGraph r ![x+y,z] (fun _ => k) =
      k * productBond (phasor x) (phasor y) (phasor z) - clrCost r k := by
  rw [product_phase, bondArg, show z - y - x = -(x + y - z) by ring, Real.cos_neg]
  simp [freeCapital, bondDiff, productGraph]

/-- A supplied prime direction cannot change the reciprocal product energy,
even when the states do not solve the table. -/
theorem factor_probe_energy (a b c : ℂ) {u v : ℕ} (hu : u ≠ 0) (hv : v ≠ 0)
    (p : ℕ) (k s : ℝ) :
    cartesianEnergy (pairBond (k * probePhase a (u.factorization p) s))
      ![probePhase c ((u*v).factorization p) s, probePhase b (v.factorization p) s] =
      cartesianEnergy (pairBond (k * a)) ![c,b] := by
  rw [product_cartesian, product_cartesian, productBond_eq_real, productBond_eq_real,
    Complex.star_def, probePhase_factorization a b c hu hv]

end
end Foundation.GeometryOfNumber
