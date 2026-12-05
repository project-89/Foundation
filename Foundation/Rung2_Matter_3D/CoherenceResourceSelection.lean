/-
Rung 2 (matter / 3D) — RESOURCE-SELECTION ROUTE TO COORDINATION FOUR.

The existing coherence-response premises do not exclude coordination six: the octahedral star
`{±e₁, ±e₂, ±e₃}` is balanced, unit, isotropically tight, and spanning.  Consequently this file
does not attempt to manufacture the old `z < 6` corridor from those premises.

Instead it isolates a new, explicit conditional selection rule.  Under a fixed positive total coupling
budget `B`, define the homogeneous product score

    J_B(z) = R₀(B / z)^z.

The kernel already proves that `R₀` is strictly increasing on nonnegative coupling and lies strictly
between zero and one at positive coupling.  Splitting a fixed budget over more bonds therefore both
reduces every factor and adds further subunit factors: `J_B` is strictly decreasing in every positive
coordination.  Hence any admissible spanning star that maximizes this score must use the smallest
admissible coordination.  In three dimensions the Bravais rank theorem supplies the floor `z ≥ 4`.

HONEST SCOPE.  The mathematics below proves the strict decrease and the resulting optimizer theorem.
Reading `R₀(B/z)^z` as the selected physical objective requires a NEW PHYSICAL HYPOTHESIS BUNDLE:
a fixed dimensionless per-center budget, equal allocation, multiplicative composition, and topology
selection that maximizes this score.  `R₀` is an order parameter, not automatically an
independent-bond probability, and bonds sharing a center are correlated.  No BKT value, literal
upper ceiling, Living Mind rung, or empirical capability is derived here.
-/
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung2_Matter_3D.CoherenceSelection

open scoped RealInnerProductSpace

namespace Foundation.Rung2.CoherenceResourceSelection

open Foundation.Meta
open Foundation.Bessel

/-- Homogeneous product score under a fixed total coupling budget `B` split over `z` bonds.
The definition is total at `z = 0`; every physical theorem below requires positive coordination. -/
noncomputable def fixedBudgetProductScore (B : ℝ) (z : ℕ) : ℝ :=
  R0 (B / (z : ℝ)) ^ z

/-- At positive coupling the von Mises coherence lies strictly between zero and one. -/
theorem R0_mem_openUnitInterval {K : ℝ} (hK : 0 < K) : 0 < R0 K ∧ R0 K < 1 := by
  exact ⟨div_pos (I1_pos K hK) (I0_pos K), Foundation.Rung0.R0_lt_one K⟩

/-- **The fixed-budget product score strictly decreases with coordination.**  No special coupling,
BKT value, or coordination ceiling appears: positivity of `B`, positivity of the smaller count,
and `n < m` are sufficient. -/
theorem fixedBudgetProductScore_strictAnti {B : ℝ} (hB : 0 < B)
    {n m : ℕ} (hn : 0 < n) (hnm : n < m) :
    fixedBudgetProductScore B m < fixedBudgetProductScore B n := by
  have hm : 0 < m := lt_trans hn hnm
  have hnR : (0 : ℝ) < (n : ℝ) := by exact_mod_cast hn
  have hmR : (0 : ℝ) < (m : ℝ) := by exact_mod_cast hm
  have hnmR : (n : ℝ) < (m : ℝ) := by exact_mod_cast hnm
  have hcoupling : B / (m : ℝ) < B / (n : ℝ) := by
    rw [div_lt_div_iff₀ hmR hnR]
    exact mul_lt_mul_of_pos_left hnmR hB
  have hBm : 0 < B / (m : ℝ) := div_pos hB hmR
  have hBn : 0 < B / (n : ℝ) := div_pos hB hnR
  have hR : R0 (B / (m : ℝ)) < R0 (B / (n : ℝ)) :=
    R0_strictMonoOn hBm.le hBn.le hcoupling
  have ha := R0_mem_openUnitInterval hBm
  have hexponent : R0 (B / (m : ℝ)) ^ m < R0 (B / (m : ℝ)) ^ n :=
    pow_lt_pow_right_of_lt_one₀ ha.1 ha.2 hnm
  have hbase : R0 (B / (m : ℝ)) ^ n < R0 (B / (n : ℝ)) ^ n :=
    pow_lt_pow_left₀ hR ha.1.le (Nat.ne_of_gt hn)
  exact hexponent.trans hbase

/-! ### The feasible floor witness

The four vectors below are the diamond tetrahedron normalized to the unit shell.  Their geometry is
not assumed by the selector: the finite coordinate proofs certify unit norm, balance, and the exact
`(4/3) I` tight-frame response.
-/

/-- The normalized diamond tetrahedron, with coordinate magnitude `√3/3`. -/
noncomputable def unitDiamondStar : Fin 4 → CoherenceSelection.E3 :=
  ![!₂[Real.sqrt 3 / 3, Real.sqrt 3 / 3, Real.sqrt 3 / 3],
    !₂[Real.sqrt 3 / 3, -(Real.sqrt 3 / 3), -(Real.sqrt 3 / 3)],
    !₂[-(Real.sqrt 3 / 3), Real.sqrt 3 / 3, -(Real.sqrt 3 / 3)],
    !₂[-(Real.sqrt 3 / 3), -(Real.sqrt 3 / 3), Real.sqrt 3 / 3]]

theorem unitDiamondStar_unit (i : Fin 4) :
    (inner ℝ (unitDiamondStar i) (unitDiamondStar i) : ℝ) = 1 := by
  have hsqrt3 : Real.sqrt 3 ^ 2 = (3 : ℝ) := Real.sq_sqrt (by norm_num)
  fin_cases i <;>
    rw [PiLp.inner_apply] <;>
    simp [unitDiamondStar, Fin.sum_univ_three] <;>
    nlinarith

theorem unitDiamondStar_balanced : ∑ i, unitDiamondStar i = 0 := by
  rw [Fin.sum_univ_four]
  ext k
  fin_cases k <;> simp [unitDiamondStar]

theorem unitDiamondStar_tight (x : CoherenceSelection.E3) :
    ∑ i, (inner ℝ (unitDiamondStar i) x : ℝ) • unitDiamondStar i =
      ((4 : ℝ) / 3) • x := by
  have hsqrt3 : Real.sqrt 3 ^ 2 = (3 : ℝ) := Real.sq_sqrt (by norm_num)
  rw [Fin.sum_univ_four]
  ext k
  fin_cases k <;>
    simp [unitDiamondStar, PiLp.inner_apply, Fin.sum_univ_three] <;>
    ring_nf <;>
    rw [hsqrt3] <;>
    ring

theorem unitDiamondStar_isBalancedUnitTight :
    CoherenceSelection.IsBalancedUnitTight unitDiamondStar := by
  exact ⟨unitDiamondStar_unit, unitDiamondStar_balanced, unitDiamondStar_tight⟩

set_option linter.unnecessarySeqFocus false in
/-- The normalized tetrahedral star spans `ℝ³`; normalization does not destroy the three independent
bond differences.  The displayed coefficients are the scaled version of `diamond_tetrahedron_spans`. -/
theorem unitDiamondStar_spans :
    vectorSpan ℝ (Set.range (fun i => (unitDiamondStar i : Fin 3 → ℝ))) = ⊤ := by
  rw [vectorSpan_range_eq_span_range_vsub_right ℝ
    (fun i => (unitDiamondStar i : Fin 3 → ℝ)) 0]
  rw [eq_top_iff]
  rw [← (Pi.basisFun ℝ (Fin 3)).span_eq, Submodule.span_le]
  rintro _ ⟨i, rfl⟩
  set S := Submodule.span ℝ (Set.range fun i : Fin 4 =>
    (unitDiamondStar i : Fin 3 → ℝ) -ᵥ (unitDiamondStar 0 : Fin 3 → ℝ)) with hS
  have d1 : (fun i : Fin 4 =>
      (unitDiamondStar i : Fin 3 → ℝ) -ᵥ (unitDiamondStar 0 : Fin 3 → ℝ)) 1 ∈ S :=
    Submodule.subset_span ⟨1, rfl⟩
  have d2 : (fun i : Fin 4 =>
      (unitDiamondStar i : Fin 3 → ℝ) -ᵥ (unitDiamondStar 0 : Fin 3 → ℝ)) 2 ∈ S :=
    Submodule.subset_span ⟨2, rfl⟩
  have d3 : (fun i : Fin 4 =>
      (unitDiamondStar i : Fin 3 → ℝ) -ᵥ (unitDiamondStar 0 : Fin 3 → ℝ)) 3 ∈ S :=
    Submodule.subset_span ⟨3, rfl⟩
  have hsqrt3 : Real.sqrt 3 ^ 2 = (3 : ℝ) := Real.sq_sqrt (by norm_num)
  simp only [Pi.basisFun_apply]
  fin_cases i <;> simp only [Fin.isValue, Fin.mk_zero, Fin.mk_one]
  · have : Pi.single (0 : Fin 3) (1 : ℝ) = (-Real.sqrt 3 / 4 : ℝ) •
        ((fun i : Fin 4 => (unitDiamondStar i : Fin 3 → ℝ) -ᵥ
            (unitDiamondStar 0 : Fin 3 → ℝ)) 2 +
          (fun i : Fin 4 => (unitDiamondStar i : Fin 3 → ℝ) -ᵥ
            (unitDiamondStar 0 : Fin 3 → ℝ)) 3 -
          (fun i : Fin 4 => (unitDiamondStar i : Fin 3 → ℝ) -ᵥ
            (unitDiamondStar 0 : Fin 3 → ℝ)) 1) := by
      funext k
      fin_cases k <;>
        simp [unitDiamondStar, vsub_eq_sub, Pi.single, Function.update] <;>
        ring_nf <;> rw [hsqrt3] <;> ring
    rw [this]
    exact S.smul_mem _ (S.sub_mem (S.add_mem d2 d3) d1)
  · have : Pi.single (1 : Fin 3) (1 : ℝ) = (-Real.sqrt 3 / 4 : ℝ) •
        ((fun i : Fin 4 => (unitDiamondStar i : Fin 3 → ℝ) -ᵥ
            (unitDiamondStar 0 : Fin 3 → ℝ)) 1 +
          (fun i : Fin 4 => (unitDiamondStar i : Fin 3 → ℝ) -ᵥ
            (unitDiamondStar 0 : Fin 3 → ℝ)) 3 -
          (fun i : Fin 4 => (unitDiamondStar i : Fin 3 → ℝ) -ᵥ
            (unitDiamondStar 0 : Fin 3 → ℝ)) 2) := by
      funext k
      fin_cases k <;>
        simp [unitDiamondStar, vsub_eq_sub, Pi.single, Function.update] <;>
        ring_nf <;> rw [hsqrt3] <;> ring
    rw [this]
    exact S.smul_mem _ (S.sub_mem (S.add_mem d1 d3) d2)
  · show Pi.single (2 : Fin 3) (1 : ℝ) ∈ ↑S
    have : Pi.single (2 : Fin 3) (1 : ℝ) = (-Real.sqrt 3 / 4 : ℝ) •
        ((fun i : Fin 4 => (unitDiamondStar i : Fin 3 → ℝ) -ᵥ
            (unitDiamondStar 0 : Fin 3 → ℝ)) 1 +
          (fun i : Fin 4 => (unitDiamondStar i : Fin 3 → ℝ) -ᵥ
            (unitDiamondStar 0 : Fin 3 → ℝ)) 2 -
          (fun i : Fin 4 => (unitDiamondStar i : Fin 3 → ℝ) -ᵥ
            (unitDiamondStar 0 : Fin 3 → ℝ)) 3) := by
      funext k
      fin_cases k <;>
        simp [unitDiamondStar, vsub_eq_sub, Pi.single, Function.update] <;>
        ring_nf <;> rw [hsqrt3] <;> ring
    rw [this]
    exact S.smul_mem _ (S.sub_mem (S.add_mem d1 d2) d3)

/-- A coordination is geometrically admissible when one and the same homogeneous unit-shell star
is balanced, isotropically tight, nonempty, and spanning in three dimensions. -/
def IsCoherentSpanningCoordination (z : ℕ) : Prop :=
  ∃ δ : Fin z → CoherenceSelection.E3,
    CoherenceSelection.IsBalancedUnitTight δ ∧
    0 < z ∧
    vectorSpan ℝ (Set.range (fun i => (δ i : Fin 3 → ℝ))) = ⊤

/-- Coordination four is genuinely admissible: the same normalized tetrahedral star is unit,
balanced, tight, nonempty, and spanning. -/
theorem coherentSpanningCoordination_four : IsCoherentSpanningCoordination 4 := by
  exact ⟨unitDiamondStar, unitDiamondStar_isBalancedUnitTight, by norm_num,
    unitDiamondStar_spans⟩

/-! ### The six-arm falsifier

The octahedron below satisfies every geometric coherence-response condition.  It is the exact
counterexample preventing the new resource objective from being silently erased from the theorem.
-/

/-- The six coordinate-axis directions `±e₁, ±e₂, ±e₃`. -/
def octahedralStar : Fin 6 → CoherenceSelection.E3 :=
  ![!₂[(1 : ℝ), 0, 0], !₂[-1, 0, 0],
    !₂[0, 1, 0], !₂[0, -1, 0],
    !₂[0, 0, 1], !₂[0, 0, -1]]

theorem octahedralStar_unit (i : Fin 6) :
    (inner ℝ (octahedralStar i) (octahedralStar i) : ℝ) = 1 := by
  fin_cases i <;>
    rw [PiLp.inner_apply] <;>
    simp [octahedralStar, Fin.sum_univ_three]

theorem octahedralStar_balanced : ∑ i, octahedralStar i = 0 := by
  rw [Fin.sum_univ_six]
  ext k
  fin_cases k <;> simp [octahedralStar]

theorem octahedralStar_tight (x : CoherenceSelection.E3) :
    ∑ i, (inner ℝ (octahedralStar i) x : ℝ) • octahedralStar i =
      ((6 : ℝ) / 3) • x := by
  rw [Fin.sum_univ_six]
  ext k
  fin_cases k <;>
    simp [octahedralStar, PiLp.inner_apply, Fin.sum_univ_three] <;>
    ring

theorem octahedralStar_isBalancedUnitTight :
    CoherenceSelection.IsBalancedUnitTight octahedralStar := by
  exact ⟨octahedralStar_unit, octahedralStar_balanced, octahedralStar_tight⟩

set_option linter.unnecessarySeqFocus false in
/-- The octahedral star spans `ℝ³`. -/
theorem octahedralStar_spans :
    vectorSpan ℝ (Set.range (fun i => (octahedralStar i : Fin 3 → ℝ))) = ⊤ := by
  rw [vectorSpan_range_eq_span_range_vsub_right ℝ
    (fun i => (octahedralStar i : Fin 3 → ℝ)) 0]
  rw [eq_top_iff]
  rw [← (Pi.basisFun ℝ (Fin 3)).span_eq, Submodule.span_le]
  rintro _ ⟨i, rfl⟩
  set S := Submodule.span ℝ (Set.range fun i : Fin 6 =>
    (octahedralStar i : Fin 3 → ℝ) -ᵥ (octahedralStar 0 : Fin 3 → ℝ)) with hS
  have d1 : (fun i : Fin 6 =>
      (octahedralStar i : Fin 3 → ℝ) -ᵥ (octahedralStar 0 : Fin 3 → ℝ)) 1 ∈ S :=
    Submodule.subset_span ⟨1, rfl⟩
  have d2 : (fun i : Fin 6 =>
      (octahedralStar i : Fin 3 → ℝ) -ᵥ (octahedralStar 0 : Fin 3 → ℝ)) 2 ∈ S :=
    Submodule.subset_span ⟨2, rfl⟩
  have d3 : (fun i : Fin 6 =>
      (octahedralStar i : Fin 3 → ℝ) -ᵥ (octahedralStar 0 : Fin 3 → ℝ)) 3 ∈ S :=
    Submodule.subset_span ⟨3, rfl⟩
  have d4 : (fun i : Fin 6 =>
      (octahedralStar i : Fin 3 → ℝ) -ᵥ (octahedralStar 0 : Fin 3 → ℝ)) 4 ∈ S :=
    Submodule.subset_span ⟨4, rfl⟩
  have d5 : (fun i : Fin 6 =>
      (octahedralStar i : Fin 3 → ℝ) -ᵥ (octahedralStar 0 : Fin 3 → ℝ)) 5 ∈ S :=
    Submodule.subset_span ⟨5, rfl⟩
  simp only [Pi.basisFun_apply]
  fin_cases i <;> simp only [Fin.isValue, Fin.mk_zero, Fin.mk_one]
  · have : Pi.single (0 : Fin 3) (1 : ℝ) = (-1 / 2 : ℝ) •
        (fun i : Fin 6 => (octahedralStar i : Fin 3 → ℝ) -ᵥ
          (octahedralStar 0 : Fin 3 → ℝ)) 1 := by
      funext k
      fin_cases k <;>
        simp [octahedralStar, vsub_eq_sub, Pi.single, Function.update] <;>
        norm_num
    rw [this]
    exact S.smul_mem _ d1
  · have : Pi.single (1 : Fin 3) (1 : ℝ) = (1 / 2 : ℝ) •
        ((fun i : Fin 6 => (octahedralStar i : Fin 3 → ℝ) -ᵥ
            (octahedralStar 0 : Fin 3 → ℝ)) 2 -
          (fun i : Fin 6 => (octahedralStar i : Fin 3 → ℝ) -ᵥ
            (octahedralStar 0 : Fin 3 → ℝ)) 3) := by
      funext k
      fin_cases k <;>
        simp [octahedralStar, vsub_eq_sub, Pi.single, Function.update] <;>
        norm_num
    rw [this]
    exact S.smul_mem _ (S.sub_mem d2 d3)
  · show Pi.single (2 : Fin 3) (1 : ℝ) ∈ ↑S
    have : Pi.single (2 : Fin 3) (1 : ℝ) = (1 / 2 : ℝ) •
        ((fun i : Fin 6 => (octahedralStar i : Fin 3 → ℝ) -ᵥ
            (octahedralStar 0 : Fin 3 → ℝ)) 4 -
          (fun i : Fin 6 => (octahedralStar i : Fin 3 → ℝ) -ᵥ
            (octahedralStar 0 : Fin 3 → ℝ)) 5) := by
      funext k
      fin_cases k <;>
        simp [octahedralStar, vsub_eq_sub, Pi.single, Function.update] <;>
        norm_num
    rw [this]
    exact S.smul_mem _ (S.sub_mem d4 d5)

/-- Exact no-go against an unconditional selector: coordination six is geometrically admissible. -/
theorem coherentSpanningCoordination_six : IsCoherentSpanningCoordination 6 := by
  exact ⟨octahedralStar, octahedralStar_isBalancedUnitTight, by norm_num,
    octahedralStar_spans⟩

/-- Every admissible coherent spanning star in three dimensions has at least four bonds. -/
theorem coherentSpanningCoordination_ge_four {z : ℕ}
    (hz : IsCoherentSpanningCoordination z) : 4 ≤ z := by
  rcases hz with ⟨δ, _, hpos, hspan⟩
  exact Foundation.Rung2.diamond_z_ge_four hpos (fun i => (δ i : Fin 3 → ℝ)) hspan

/-- `z` maximizes the fixed-budget product score over every geometrically admissible
coordination.  This is the explicit selection hypothesis; it is not smuggled into `IsBalancedUnitTight`. -/
def IsFixedBudgetProductScoreOptimal (B : ℝ) (z : ℕ) : Prop :=
  IsCoherentSpanningCoordination z ∧
  ∀ m, IsCoherentSpanningCoordination m →
    fixedBudgetProductScore B m ≤ fixedBudgetProductScore B z

/-- Abstract selector: if coordination four is admissible, then any admissible maximizer of the
strictly decreasing fixed-budget product-score objective has coordination exactly four.

The separate tetrahedral witness theorem will discharge `hfour` for the concrete three-dimensional
model; keeping it explicit here makes the dependency visible during incremental construction. -/
theorem fixed_budget_product_score_optimal_forces_z4_of_four_admissible
    {B : ℝ} (hB : 0 < B) {z : ℕ}
    (hfour : IsCoherentSpanningCoordination 4)
    (hopt : IsFixedBudgetProductScoreOptimal B z) : z = 4 := by
  have hz4 : 4 ≤ z := coherentSpanningCoordination_ge_four hopt.1
  apply Nat.le_antisymm _ hz4
  by_contra hnot
  have h4z : 4 < z := lt_of_not_ge hnot
  have hstrict : fixedBudgetProductScore B z < fixedBudgetProductScore B 4 :=
    fixedBudgetProductScore_strictAnti hB (by norm_num) h4z
  have hmax : fixedBudgetProductScore B 4 ≤ fixedBudgetProductScore B z :=
    hopt.2 4 hfour
  exact (not_lt_of_ge hmax) hstrict

/-- **Conditionally selected coordination four, without an imported upper corridor.**  A positive
fixed budget, the explicit product-score optimality hypothesis bundle, and the existing geometric
admissibility conditions force `z = 4`.  The tetrahedral competitor is discharged internally rather
than assumed. -/
theorem fixed_budget_product_score_optimal_forces_z4
    {B : ℝ} (hB : 0 < B) {z : ℕ}
    (hopt : IsFixedBudgetProductScoreOptimal B z) : z = 4 :=
  fixed_budget_product_score_optimal_forces_z4_of_four_admissible
    hB coherentSpanningCoordination_four hopt

/-- The old `z < 6` corridor is now a corollary of the explicit resource-selection hypothesis
bundle, not a premise of the selector. -/
theorem fixed_budget_product_score_optimal_lt_six
    {B : ℝ} (hB : 0 < B) {z : ℕ}
    (hopt : IsFixedBudgetProductScoreOptimal B z) : z < 6 := by
  rw [fixed_budget_product_score_optimal_forces_z4 hB hopt]
  norm_num

/-! ### Auditable DAG records

The first two registered nodes are unconditional analytic/geometric facts.  The selector is a
kernel-proven implication whose physical antecedent remains explicitly unproved.
-/

def node_fixed_budget_product_score_strictAnti : NodeMeta :=
  { decl := ``fixedBudgetProductScore_strictAnti, rung := 2, kind := .proven, root := .mathematics,
    title := "Fixed-budget product score J_B(z)=R₀(B/z)^z strictly decreases for every positive coordination (no BKT value or z ceiling)",
    paper := "docs/Z4_COHERENCE_RESOURCE_SELECTION_2026-07-22.md §3" }

def node_octahedral_six_falsifier : NodeMeta :=
  { decl := ``coherentSpanningCoordination_six, rung := 2, kind := .proven, root := .mathematics,
    title := "Six-arm falsifier: the octahedral star is unit, balanced, isotropically tight, nonempty, and spanning, so coherence-response geometry alone does not force z=4",
    paper := "docs/Z4_COHERENCE_RESOURCE_SELECTION_2026-07-22.md §2" }

def node_conditional_resource_z4_selector : NodeMeta :=
  { decl := ``fixed_budget_product_score_optimal_forces_z4,
    rung := 2, kind := .proven, root := .mathematics,
    title := "CONDITIONAL resource selector: maximizing J_B over coherent spanning stars forces z=4 without z<6 (tetrahedral admissibility discharged internally)",
    paper := "docs/Z4_COHERENCE_RESOURCE_SELECTION_2026-07-22.md §4; product-score interpretation remains an explicit physical hypothesis bundle" }

end Foundation.Rung2.CoherenceResourceSelection
