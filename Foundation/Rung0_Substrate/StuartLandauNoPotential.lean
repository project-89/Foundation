import Foundation.Rung0_Substrate.StuartLandauReciprocalCLR

/-!
# Finite Cartesian no-potential boundaries for Stuart–Landau residuals

This file proves the preregistered LMFORMAL-0022 mixed-partial obstructions.  The conclusions are
only about global `C²` Euclidean scalar-gradient representations of the named vector fields.  They
do not exclude Lyapunov functions, integrating factors, other metrics, local restrictions, or the
already-proved gradient-plus-current split.
-/

namespace Foundation.Rung0

open Foundation.Meta

/-- One Cartesian coordinate of the full directed diffusive field. -/
noncomputable def slDirectedDiffusiveComponent {n : ℕ} (K : Fin n → Fin n → ℝ)
    (i : Fin n) (a : Fin 2) (z : SLState n) : ℝ :=
  ∑ j : Fin n, K i j * (z (j, a) - z (i, a))

/-- At zero, the `i` component differentiated along distinct site `j` is exactly `K i j`. -/
theorem slDirectedDiffusiveComponent_basisLine_hasDerivAt {n : ℕ}
    (K : Fin n → Fin n → ℝ) (i j : Fin n) (a : Fin 2) (hij : i ≠ j) :
    HasDerivAt
      (fun t : ℝ => slDirectedDiffusiveComponent K i a
        (t • EuclideanSpace.single (j, a) (1 : ℝ)))
      (K i j) 0 := by
  have hterm (k : Fin n) : HasDerivAt
      (fun t : ℝ => K i k *
        ((t • EuclideanSpace.single (j, a) (1 : ℝ)) (k, a) -
          (t • EuclideanSpace.single (j, a) (1 : ℝ)) (i, a)))
      (if k = j then K i k else 0) 0 := by
    by_cases hkj : k = j
    · subst k
      simpa [hij] using (hasDerivAt_id (x := (0 : ℝ))).const_mul (K i j)
    · simpa [hkj, hij] using (hasDerivAt_const (x := (0 : ℝ)) (c := (0 : ℝ)))
  have hsum : HasDerivAt
      (fun t : ℝ => ∑ k : Fin n, K i k *
        ((t • EuclideanSpace.single (j, a) (1 : ℝ)) (k, a) -
          (t • EuclideanSpace.single (j, a) (1 : ℝ)) (i, a)))
      (∑ k : Fin n, if k = j then K i k else 0) 0 :=
    HasDerivAt.fun_sum (fun k _ => hterm k)
  simpa [slDirectedDiffusiveComponent] using hsum

/-- Unequal directed off-diagonal blocks obstruct a global `C²` Euclidean scalar potential. -/
theorem slDirectedDiffusive_no_scalarPotential {n : ℕ}
    (K : Fin n → Fin n → ℝ) (i j : Fin n) (a : Fin 2)
    (hij : i ≠ j) (hasym : K i j ≠ K j i) :
    ¬ ∃ (Φ : SLState n → ℝ)
        (Φ' : SLState n → SLState n →L[ℝ] ℝ)
        (Φ'' : SLState n →L[ℝ] SLState n →L[ℝ] ℝ),
      (∀ z, HasFDerivAt Φ (Φ' z) z) ∧
      HasFDerivAt Φ' Φ'' 0 ∧
      (∀ (z : SLState n) (k : Fin n) (b : Fin 2),
        Φ' z (EuclideanSpace.single (k, b) (1 : ℝ)) =
          -slDirectedDiffusiveComponent K k b z) := by
  rintro ⟨Φ, Φ', Φ'', hΦ1, hΦ2, hpotential⟩
  let ei : SLState n := EuclideanSpace.single (i, a) (1 : ℝ)
  let ej : SLState n := EuclideanSpace.single (j, a) (1 : ℝ)
  have hline_i : HasDerivAt (fun t : ℝ => t • ei) ei 0 := by
    simpa using (hasDerivAt_id (x := (0 : ℝ))).smul_const ei
  have hline_j : HasDerivAt (fun t : ℝ => t • ej) ej 0 := by
    simpa using (hasDerivAt_id (x := (0 : ℝ))).smul_const ej
  have happly_i : HasFDerivAt (fun z => Φ' z ei) (Φ''.flip ei) 0 := by
    simpa using hΦ2.clm_apply (hasFDerivAt_const (x := (0 : SLState n)) ei)
  have happly_j : HasFDerivAt (fun z => Φ' z ej) (Φ''.flip ej) 0 := by
    simpa using hΦ2.clm_apply (hasFDerivAt_const (x := (0 : SLState n)) ej)
  have hmixed_ij_raw : HasDerivAt (fun t : ℝ => Φ' (t • ej) ei) (Φ'' ej ei) 0 := by
    simpa [Function.comp_def] using
      HasFDerivAt.comp_hasDerivAt_of_eq (x := (0 : ℝ))
        (f := fun t : ℝ => t • ej) happly_i hline_j (by simp)
  have hmixed_ji_raw : HasDerivAt (fun t : ℝ => Φ' (t • ei) ej) (Φ'' ei ej) 0 := by
    simpa [Function.comp_def] using
      HasFDerivAt.comp_hasDerivAt_of_eq (x := (0 : ℝ))
        (f := fun t : ℝ => t • ei) happly_j hline_i (by simp)
  have hmixed_ij : Φ'' ej ei = -(K i j) := by
    have hleft : HasDerivAt
        (fun t : ℝ => -slDirectedDiffusiveComponent K i a
          (t • EuclideanSpace.single (j, a) (1 : ℝ)))
        (Φ'' ej ei) 0 := by
      simpa [ei, ej, hpotential] using hmixed_ij_raw
    exact hleft.unique (slDirectedDiffusiveComponent_basisLine_hasDerivAt K i j a hij).neg
  have hmixed_ji : Φ'' ei ej = -(K j i) := by
    have hleft : HasDerivAt
        (fun t : ℝ => -slDirectedDiffusiveComponent K j a
          (t • EuclideanSpace.single (i, a) (1 : ℝ)))
        (Φ'' ei ej) 0 := by
      simpa [ei, ej, hpotential] using hmixed_ji_raw
    exact hleft.unique (slDirectedDiffusiveComponent_basisLine_hasDerivAt K j i a hij.symm).neg
  have hsym : Φ'' ej ei = Φ'' ei ej := second_derivative_symmetric hΦ1 hΦ2 ej ei
  apply hasym
  linarith

/-- The x-component of unit one-site rotation has cross derivative `-1` at zero. -/
theorem oneSiteRotation_x_along_y_hasDerivAt :
    HasDerivAt
      (fun t : ℝ => rotationResidual (fun _ : Fin 1 => 1) (fun _ => 0)
        (t • EuclideanSpace.single (0, 1) (1 : ℝ)) (0, 0))
      (-1) 0 := by
  convert (hasDerivAt_id (x := (0 : ℝ))).neg using 1
  funext t
  simp [rotationResidual, slJ, slNormSq]

/-- The y-component of unit one-site rotation has cross derivative `+1` at zero. -/
theorem oneSiteRotation_y_along_x_hasDerivAt :
    HasDerivAt
      (fun t : ℝ => rotationResidual (fun _ : Fin 1 => 1) (fun _ => 0)
        (t • EuclideanSpace.single (0, 0) (1 : ℝ)) (0, 1))
      1 0 := by
  convert hasDerivAt_id (x := (0 : ℝ)) using 1
  funext t
  simp [rotationResidual, slJ, slNormSq]

/-- Unit one-site rotation is not the negative gradient of any global `C²` Euclidean scalar. -/
theorem oneSiteRotation_no_scalarPotential :
    ¬ ∃ (Φ : SLState 1 → ℝ)
        (Φ' : SLState 1 → SLState 1 →L[ℝ] ℝ)
        (Φ'' : SLState 1 →L[ℝ] SLState 1 →L[ℝ] ℝ),
      (∀ z, HasFDerivAt Φ (Φ' z) z) ∧
      HasFDerivAt Φ' Φ'' 0 ∧
      (∀ (z : SLState 1) (a : Fin 2),
        Φ' z (EuclideanSpace.single (0, a) (1 : ℝ)) =
          -rotationResidual (fun _ => 1) (fun _ => 0) z (0, a)) := by
  rintro ⟨Φ, Φ', Φ'', hΦ1, hΦ2, hpotential⟩
  let ex : SLState 1 := EuclideanSpace.single (0, 0) (1 : ℝ)
  let ey : SLState 1 := EuclideanSpace.single (0, 1) (1 : ℝ)
  have hline_x : HasDerivAt (fun t : ℝ => t • ex) ex 0 := by
    simpa using (hasDerivAt_id (x := (0 : ℝ))).smul_const ex
  have hline_y : HasDerivAt (fun t : ℝ => t • ey) ey 0 := by
    simpa using (hasDerivAt_id (x := (0 : ℝ))).smul_const ey
  have happly_x : HasFDerivAt (fun z => Φ' z ex) (Φ''.flip ex) 0 := by
    simpa using hΦ2.clm_apply (hasFDerivAt_const (x := (0 : SLState 1)) ex)
  have happly_y : HasFDerivAt (fun z => Φ' z ey) (Φ''.flip ey) 0 := by
    simpa using hΦ2.clm_apply (hasFDerivAt_const (x := (0 : SLState 1)) ey)
  have hxy_raw : HasDerivAt (fun t : ℝ => Φ' (t • ey) ex) (Φ'' ey ex) 0 := by
    simpa [Function.comp_def] using
      HasFDerivAt.comp_hasDerivAt_of_eq (x := (0 : ℝ))
        (f := fun t : ℝ => t • ey) happly_x hline_y (by simp)
  have hyx_raw : HasDerivAt (fun t : ℝ => Φ' (t • ex) ey) (Φ'' ex ey) 0 := by
    simpa [Function.comp_def] using
      HasFDerivAt.comp_hasDerivAt_of_eq (x := (0 : ℝ))
        (f := fun t : ℝ => t • ex) happly_y hline_x (by simp)
  have hxy : Φ'' ey ex = 1 := by
    have hleft : HasDerivAt
        (fun t : ℝ => -rotationResidual (fun _ : Fin 1 => 1) (fun _ => 0)
          (t • EuclideanSpace.single (0, 1) (1 : ℝ)) (0, 0))
        (Φ'' ey ex) 0 := by
      simpa [ex, ey, hpotential] using hxy_raw
    have hright : HasDerivAt
        (fun t : ℝ => -rotationResidual (fun _ : Fin 1 => 1) (fun _ => 0)
          (t • EuclideanSpace.single (0, 1) (1 : ℝ)) (0, 0))
        1 0 := by
      convert oneSiteRotation_x_along_y_hasDerivAt.neg using 1 <;> simp
    exact hleft.unique hright
  have hyx : Φ'' ex ey = -1 := by
    have hleft : HasDerivAt
        (fun t : ℝ => -rotationResidual (fun _ : Fin 1 => 1) (fun _ => 0)
          (t • EuclideanSpace.single (0, 0) (1 : ℝ)) (0, 1))
        (Φ'' ex ey) 0 := by
      simpa [ex, ey, hpotential] using hyx_raw
    have hright : HasDerivAt
        (fun t : ℝ => -rotationResidual (fun _ : Fin 1 => 1) (fun _ => 0)
          (t • EuclideanSpace.single (0, 0) (1 : ℝ)) (0, 1))
        (-1) 0 := by
      convert oneSiteRotation_y_along_x_hasDerivAt.neg using 1 <;> simp
    exact hleft.unique hright
  have hsym : Φ'' ey ex = Φ'' ex ey := second_derivative_symmetric hΦ1 hΦ2 ey ex
  linarith

def node_slDirectedDiffusive_no_scalarPotential : NodeMeta :=
  { decl := ``slDirectedDiffusive_no_scalarPotential, rung := 0, kind := .proven, root := .unrooted,
    title := "DIRECTED CARTESIAN DIFFUSION OBSTRUCTION: unequal off-diagonal coupling blocks forbid a global C² Euclidean scalar-gradient representation of the named finite diffusive field; SCOPE: no claim about Lyapunov functions, other metrics, or local restrictions",
    paper := "LMFORMAL-0022; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §5" }

def node_oneSiteRotation_no_scalarPotential : NodeMeta :=
  { decl := ``oneSiteRotation_no_scalarPotential, rung := 0, kind := .proven, root := .unrooted,
    title := "ONE-SITE ROTATION OBSTRUCTION: explicit cross derivatives -1 and +1 at zero forbid a global C² Euclidean scalar potential for unit Cartesian rotation; SCOPE: named field and metric only",
    paper := "LMFORMAL-0022; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §5" }

end Foundation.Rung0
