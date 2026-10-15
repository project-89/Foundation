import Mathlib.Algebra.Order.Field.GeomSum
import Mathlib.Analysis.PSeries
import Foundation.Meta

/-!
# Power-law persistence horizons

This file isolates one honest mathematical consequence of a temporal correlation law.  It does
not identify temporal autocorrelation with task memory, PAS, protected rank, NPD, spatial QLRO,
or a BKT operating point.
-/

namespace Foundation.Rung0.PowerLawMemoryHorizon

open Foundation.Meta
open Filter Finset
open scoped BigOperators Topology

/-- The finite integrated persistence horizon of a discrete kernel. -/
def memoryHorizon (kernel : ℕ → ℝ) (N : ℕ) : ℝ :=
  ∑ k ∈ range N, kernel k

/-- Pointwise nonnegative persistence makes the finite horizon monotone in its cutoff. -/
theorem memoryHorizon_mono
    {kernel : ℕ → ℝ} (hkernel : ∀ k, 0 ≤ kernel k) :
    Monotone (memoryHorizon kernel) := by
  intro m n hmn
  exact sum_le_sum_of_subset_of_nonneg (range_mono hmn)
    (fun k _ _ => hkernel k)

/-- Pointwise dominance of two kernels orders every finite persistence horizon. -/
theorem memoryHorizon_le_of_pointwise
    {kernel₁ kernel₂ : ℕ → ℝ} (h : ∀ k, kernel₁ k ≤ kernel₂ k) (N : ℕ) :
    memoryHorizon kernel₁ N ≤ memoryHorizon kernel₂ N := by
  exact sum_le_sum fun k _ => h k

/-- A nonnegative geometrically decaying kernel has a horizon bounded uniformly in `N`. -/
theorem geometric_memoryHorizon_le
    {A q : ℝ} (hA : 0 ≤ A) (hq0 : 0 ≤ q) (hq1 : q < 1) (N : ℕ) :
    memoryHorizon (fun k => A * q ^ k) N ≤ A / (1 - q) := by
  have hgeom : (∑ k ∈ range N, q ^ k) ≤ 1 / (1 - q) := by
    simpa using (geom_sum_Ico_le_of_lt_one (x := q) (m := 0) (n := N) hq0 hq1)
  calc
    memoryHorizon (fun k => A * q ^ k) N = A * ∑ k ∈ range N, q ^ k := by
      simp [memoryHorizon, mul_sum]
    _ ≤ A * (1 / (1 - q)) := mul_le_mul_of_nonneg_left hgeom hA
    _ = A / (1 - q) := by ring

/-- A shifted power-law kernel avoids the singular index `0`. -/
noncomputable def powerLawKernel (A α : ℝ) (k : ℕ) : ℝ :=
  A / |(k : ℝ) + 1| ^ α

theorem powerLawKernel_nonneg
    {A α : ℝ} (hA : 0 ≤ A) (k : ℕ) :
    0 ≤ powerLawKernel A α k := by
  simp only [powerLawKernel]
  positivity

/-- Every term before cutoff `N` is at least the final-scale value, giving a quantitative lower
bound of order `N^(1-α)` without any continuum approximation. -/
theorem powerLaw_memoryHorizon_lower
    {A α : ℝ} (hA : 0 ≤ A) (hα : 0 ≤ α) (N : ℕ) :
    A * (N : ℝ) / (N : ℝ) ^ α ≤ memoryHorizon (powerLawKernel A α) N := by
  have hterm : ∀ k ∈ range N,
      A / (N : ℝ) ^ α ≤ powerLawKernel A α k := by
    intro k hk
    have hkN : k + 1 ≤ N := Nat.succ_le_iff.mpr (mem_range.mp hk)
    have hkpos : 0 < |(k : ℝ) + 1| := by positivity
    have hbase : |(k : ℝ) + 1| ≤ (N : ℝ) := by
      rw [abs_of_pos (by positivity : 0 < (k : ℝ) + 1)]
      exact_mod_cast hkN
    have hpow : |(k : ℝ) + 1| ^ α ≤ (N : ℝ) ^ α :=
      Real.rpow_le_rpow hkpos.le hbase hα
    exact div_le_div_of_nonneg_left hA (Real.rpow_pos_of_pos hkpos α) hpow
  calc
    A * (N : ℝ) / (N : ℝ) ^ α =
        (N : ℝ) * (A / (N : ℝ) ^ α) := by ring
    _ = ∑ _k ∈ range N, A / (N : ℝ) ^ α := by simp
    _ ≤ ∑ k ∈ range N, powerLawKernel A α k := sum_le_sum hterm
    _ = memoryHorizon (powerLawKernel A α) N := rfl

/-- For `A > 0` and `α ≤ 1`, the integrated power-law horizon tends to infinity.

This is a persistence statement only.  It does not increase the total linear memory capacity of a
finite-dimensional substrate and supplies no task-facing readout by itself. -/
theorem powerLaw_memoryHorizon_tendsto_atTop
    {A α : ℝ} (hA : 0 < A) (hα : α ≤ 1) :
    Tendsto (memoryHorizon (powerLawKernel A α)) atTop atTop := by
  let base : ℕ → ℝ := fun k => 1 / |(k : ℝ) + 1| ^ α
  have hbase_nonneg : ∀ k, 0 ≤ base k := fun k => by
    dsimp [base]
    positivity
  have hbase_not_summable : ¬Summable base := by
    dsimp [base]
    rw [Real.summable_one_div_nat_add_rpow]
    exact not_lt_of_ge hα
  have hbase_tendsto : Tendsto (memoryHorizon base) atTop atTop := by
    change Tendsto (fun n => ∑ i ∈ range n, base i) atTop atTop
    exact (not_summable_iff_tendsto_nat_atTop_of_nonneg hbase_nonneg).mp
      hbase_not_summable
  have hscaled : Tendsto (fun N => A * memoryHorizon base N) atTop atTop :=
    hbase_tendsto.const_mul_atTop hA
  convert hscaled using 1
  funext N
  simp only [memoryHorizon, powerLawKernel, base, div_eq_mul_inv, one_mul, mul_sum]

/-! ## Theorem-graph registration -/

def node_powerLaw_memoryHorizon_tendsto_atTop : NodeMeta :=
  { decl := ``powerLaw_memoryHorizon_tendsto_atTop
    rung := 0
    kind := .proven
    root := .mathematics
    title := "POWER-LAW PERSISTENCE HORIZON: a positive shifted power kernel with exponent at most one has a divergent integrated cutoff horizon; persistence only, not task memory or finite-substrate capacity"
    paper := "PowerLawMemoryHorizon.lean" }

end Foundation.Rung0.PowerLawMemoryHorizon
